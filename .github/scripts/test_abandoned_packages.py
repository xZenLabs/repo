#!/usr/bin/env python3
"""Tests for excluding and removing abandoned packages."""

import datetime
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

import scrape_common
import scrape_kopatches
import scrape_koplugins


def pushed(days_ago):
    when = datetime.datetime.now(datetime.UTC) - datetime.timedelta(days=days_ago, hours=1)
    return when.strftime("%Y-%m-%dT%H:%M:%SZ")


class AbandonedPackageTests(unittest.TestCase):
    def test_abandoned_rule_boundaries(self):
        cases = (
            ({}, False),
            ({"archived": True, "pushed_at": pushed(1)}, True),
            ({"pushed_at": pushed(731)}, True),
            ({"pushed_at": pushed(730)}, False),
            ({"pushed_at": pushed(366), "open_issues_count": 5}, True),
            ({"pushed_at": pushed(366), "open_issues_count": 4}, False),
            ({"pushed_at": pushed(365), "open_issues_count": 50}, False),
            ({"pushed_at": "invalid", "open_issues_count": 50}, False),
        )
        for repo, abandoned in cases:
            with self.subTest(repo=repo):
                self.assertEqual(bool(scrape_common.abandoned_reason(repo)), abandoned)

    def test_abandoned_repositories_are_not_added(self):
        stale = {"stargazers_count": 5, "pushed_at": pushed(366), "open_issues_count": 5}
        self.assertFalse(scrape_koplugins.is_eligible_koplugin(stale | {"name": "a.koplugin"}, False))
        self.assertFalse(scrape_kopatches.is_eligible_patch_repo(stale | {"name": "KOReader.patches"}, False))

    def run_scraper(self, scraper, category, repo, status=200, dry_run=False, marker=True):
        """Return whether the package survived, the updated list, and retired IDs."""
        with tempfile.TemporaryDirectory() as temp_dir:
            koreader_dir = os.path.join(temp_dir, "packages", "koreader")
            package_dir = os.path.join(koreader_dir, "example.koplugin")
            os.makedirs(package_dir)
            with open(os.path.join(package_dir, ".meta"), "w", encoding="utf-8") as fh:
                fh.write(
                    ("# zenpm:auto-scraped\n" if marker else "")
                    + f"id=example\nname=Example\ncategory={category}\n"
                    "source=https://github.com/owner/example\n"
                )
            for name in ("README.md", "versions.json"):
                with open(os.path.join(package_dir, name), "w", encoding="utf-8") as fh:
                    fh.write("{}\n")
            patches = {
                "discover": mock.Mock(return_value={}),
                "fetch_repo": mock.Mock(return_value=repo),
                # Stops a kept package before any further network access.
                "fetch_releases": mock.Mock(return_value=None),
                "load_blacklist": mock.Mock(return_value=set()),
                "write_results": mock.DEFAULT,
            }
            if scraper is scrape_koplugins:
                patches |= {"EXTRA_PLUGIN_REPOS": {}, "save_category_cache": mock.Mock()}
            else:
                patches["patch_assets"] = mock.Mock(return_value=[])
            argv = ["scraper"] + (["--dry-run"] if dry_run else [])
            retired_path = os.path.join(temp_dir, "retired_ids.json")
            with mock.patch.multiple(
                scrape_common, REPO_ROOT=temp_dir, KOREADER_DIR=koreader_dir,
                RETIRED_IDS=retired_path,
                http_json=mock.Mock(return_value=(status, None, {})),
            ), mock.patch.multiple(scraper, **patches) as mocks, mock.patch.object(sys, "argv", argv):
                self.assertEqual(scraper.main(), 0)
            retired = {}
            if os.path.exists(retired_path):
                with open(retired_path, encoding="utf-8") as fh:
                    retired = json.load(fh)
            return os.path.exists(package_dir), mocks["write_results"].call_args.args[1], retired

    def test_cataloged_packages_are_removed_only_when_abandoned_or_gone(self):
        active = {"name": "example", "full_name": "owner/example", "pushed_at": pushed(1)}
        archived = active | {"archived": True}
        cases = (
            ("archived", {"repo": archived}, False, True),
            ("deleted", {"repo": None, "status": 404}, False, True),
            ("active", {"repo": active}, True, False),
            ("rate limited", {"repo": None, "status": 403}, True, False),
            ("GitHub outage", {"repo": None, "status": 503}, True, False),
            ("dry run", {"repo": archived, "dry_run": True}, True, True),
            ("hand-added", {"repo": archived, "marker": False}, True, False),
        )
        for scraper, category in ((scrape_koplugins, "utility"), (scrape_kopatches, "patches")):
            for label, options, kept, reported in cases:
                with self.subTest(scraper=scraper.__name__, case=label):
                    exists, updated, retired = self.run_scraper(scraper, category, **options)
                    self.assertEqual(exists, kept)
                    self.assertEqual([item.get("removed") for item in updated], [True] if reported else [])
                    self.assertEqual(retired, {} if kept else {"example": "owner/example"})

    def test_retired_ids_are_only_reused_by_their_original_repository(self):
        existing = {"koreader"}
        retired = {"koreader-2": "original/koreader.patches", "gone": "original/gone.koplugin"}
        cases = (
            ("KOReader.patches", "other/koreader.patches", "koreader-3"),
            ("KOReader.patches", "original/koreader.patches", "koreader-2"),
            ("gone.koplugin", "other/gone.koplugin", "gone-2"),
            ("gone.koplugin", "original/gone.koplugin", "gone"),
        )
        for name, ref, expected in cases:
            with self.subTest(ref=ref):
                self.assertEqual(scrape_common.make_id(name, existing, retired, ref), expected)

    def test_retiring_keeps_other_entries_and_refuses_an_unreadable_list(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            path = os.path.join(temp_dir, "retired_ids.json")
            with mock.patch.object(scrape_common, "RETIRED_IDS", path):
                self.assertEqual(scrape_common.load_retired_ids(), {})
                scrape_common.retire_id("b", "owner/b")
                scrape_common.retire_id("a", "owner/a")
                self.assertEqual(scrape_common.load_retired_ids(), {"a": "owner/a", "b": "owner/b"})
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write("{broken")
                with self.assertRaises(ValueError):
                    scrape_common.retire_id("c", "owner/c")


if __name__ == "__main__":
    unittest.main()
