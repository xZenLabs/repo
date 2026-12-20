#!/usr/bin/env python3
"""Tests for leaving packages untouched when only the scrape time differs."""

import os
import sys
import tempfile
import unittest
from unittest import mock

import scrape_common
import scrape_fonts
import scrape_kopatches
import scrape_koplugins

REPO = {
    "owner": {"login": "owner"}, "name": "example", "full_name": "owner/example",
    "html_url": "https://github.com/owner/example", "default_branch": "main",
    "stargazers_count": 10, "description": "Example", "topics": [],
}


class UnchangedPackageTests(unittest.TestCase):
    def scrape(self, scraper, meta_path, repo, scraped_at):
        """Run one refresh and return the .meta text and the updated list."""
        koreader_dir = os.path.dirname(os.path.dirname(meta_path))
        patches = {
            "discover": mock.Mock(return_value={}),
            "fetch_repo": mock.Mock(return_value=repo),
            "fetch_releases": mock.Mock(return_value=[]),
            "cache_readme": mock.Mock(return_value=(None, None, False, True)),
            "cache_release_notes": mock.Mock(return_value=(None, None, False, True)),
            "load_blacklist": mock.Mock(return_value=set()),
            "scraper_timestamp": mock.Mock(return_value=scraped_at),
            "write_results": mock.DEFAULT,
        }
        if scraper is scrape_koplugins:
            patches |= {"EXTRA_PLUGIN_REPOS": {}, "save_category_cache": mock.Mock()}
        else:
            patches["patch_assets"] = mock.Mock(return_value=[{
                "name": "2-a.lua", "url": "https://example.com/2-a.lua", "size": 1,
            }])
        with mock.patch.multiple(
            scrape_common, REPO_ROOT=os.path.dirname(os.path.dirname(koreader_dir)),
            KOREADER_DIR=koreader_dir,
        ), mock.patch.multiple(scraper, **patches) as mocks, mock.patch.object(sys, "argv", ["scraper"]):
            self.assertEqual(scraper.main(), 0)
        with open(meta_path, encoding="utf-8") as fh:
            return fh.read(), mocks["write_results"].call_args.args[1]

    def test_scrapes_only_rewrite_packages_that_changed(self):
        for scraper, category in ((scrape_koplugins, "utility"), (scrape_kopatches, "patches")):
            with self.subTest(scraper=scraper.__name__), tempfile.TemporaryDirectory() as temp_dir:
                meta_path = os.path.join(temp_dir, "packages", "koreader", "example.koplugin", ".meta")
                os.makedirs(os.path.dirname(meta_path))
                with open(meta_path, "w", encoding="utf-8") as fh:
                    fh.write(
                        f"# zenpm:auto-scraped\nid=example\nname=Example\ncategory={category}\n"
                        "source=https://github.com/owner/example\n"
                    )
                first, updated = self.scrape(scraper, meta_path, REPO, "2026-01-01T00:00:00Z")
                self.assertIn("updated_at=2026-01-01T00:00:00Z\n", first)
                self.assertEqual(len(updated), 1)

                second, updated = self.scrape(scraper, meta_path, REPO, "2026-01-01T01:00:00Z")
                self.assertEqual(second, first)
                self.assertEqual(updated, [])

                third, updated = self.scrape(
                    scraper, meta_path, REPO | {"stargazers_count": 11}, "2026-01-01T02:00:00Z"
                )
                self.assertIn("stars=11\n", third)
                self.assertIn("updated_at=2026-01-01T02:00:00Z\n", third)
                self.assertEqual(len(updated), 1)

    def test_font_metadata_keeps_its_timestamp_until_the_package_changes(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            path = os.path.join(temp_dir, "bitter", ".meta")

            def write(version, updated_at):
                meta = scrape_fonts.package_meta(
                    "font-bitter", "Bitter", version, "v1", "2026-01-01T00:00:00Z", updated_at, 1
                )
                return scrape_fonts.write_if_changed(path, scrape_fonts.refreshed_meta(path, meta))

            self.assertTrue(write("1", "2026-01-01T00:00:00Z"))
            self.assertFalse(write("1", "2026-01-01T01:00:00Z"))
            self.assertTrue(write("2", "2026-01-01T02:00:00Z"))
            with open(path, encoding="utf-8") as fh:
                self.assertIn("updated_at=2026-01-01T02:00:00Z\n", fh.read())

    def test_cached_text_with_windows_line_endings_is_not_reported_as_changed(self):
        text = "line one\r\nline two\r\n"
        releases = [{"tag_name": "v1", "published_at": "2026-01-01T00:00:00Z", "body": text}]
        with tempfile.TemporaryDirectory() as temp_dir, mock.patch.object(
            scrape_common, "REPO_ROOT", temp_dir
        ), mock.patch.object(scrape_common, "fetch_readme", return_value=(text, "sha", True)):
            for expected in (True, False):
                self.assertEqual(scrape_common.cache_readme("owner/example", temp_dir)[2], expected)
                self.assertEqual(scrape_common.cache_release_notes(releases, temp_dir)[2], expected)


if __name__ == "__main__":
    unittest.main()
