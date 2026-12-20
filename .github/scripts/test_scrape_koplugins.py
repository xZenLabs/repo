#!/usr/bin/env python3
"""Tests for reconciling manually added KOReader plugins."""

import io
import json
import os
import sys
import tempfile
import unittest
import urllib.error
import zipfile
from unittest import mock

import scrape_common
import scrape_koplugins
import scrape_kopatches


class PluginScraperTests(unittest.TestCase):
    def test_icon_pack_colors_come_from_each_release_zip(self):
        for color in (True, False, None, "false", 1):
            with self.subTest(color=color):
                data = io.BytesIO()
                with zipfile.ZipFile(data, "w") as archive:
                    archive.writestr("solar/pack.json", json.dumps({} if color is None else {"color": color}))
                asset = {"name": "unrelated-name.zip", "browser_download_url": "https://example.com/pack.zip", "digest": "sha256:abc"}
                response = mock.MagicMock()
                response.__enter__.return_value.read.return_value = data.getvalue()
                with mock.patch.object(scrape_koplugins.urllib.request, "urlopen", return_value=response):
                    colors = scrape_koplugins.fetch_icon_pack_colors([{"assets": [asset]}])
                if isinstance(color, bool):
                    self.assertIs(asset["color"], color)
                else:
                    self.assertNotIn("color", asset)
                fields = {"icon_pack_colors": json.dumps(colors)}
                unchanged = {key: value for key, value in asset.items() if key != "color"}
                with mock.patch.object(scrape_koplugins.urllib.request, "urlopen") as urlopen:
                    scrape_koplugins.fetch_icon_pack_colors([{"assets": [unchanged]}], fields)
                    urlopen.assert_not_called()
                if isinstance(color, bool):
                    self.assertIs(unchanged["color"], color)
                else:
                    self.assertNotIn("color", unchanged)
                changed = unchanged | {"digest": "sha256:changed"}
                with mock.patch.object(scrape_koplugins.urllib.request, "urlopen", return_value=response) as urlopen:
                    scrape_koplugins.fetch_icon_pack_colors([{"assets": [changed]}], fields)
                    urlopen.assert_called_once()

    def test_unreadable_icon_pack_does_not_invent_a_color(self):
        for result in (b"not a ZIP", urllib.error.URLError("unavailable")):
            with self.subTest(result=result):
                asset = {"name": "pack.zip", "browser_download_url": "https://example.com/pack.zip"}
                response = mock.MagicMock()
                response.__enter__.return_value.read.return_value = result
                with mock.patch.object(
                    scrape_koplugins.urllib.request, "urlopen",
                    side_effect=result if isinstance(result, Exception) else None,
                    return_value=response,
                ):
                    scrape_koplugins.fetch_icon_pack_colors([{"assets": [asset]}])
                self.assertNotIn("color", asset)

    def test_icon_pack_topic_discovers_release_zips_and_reclassifies_plugins(self):
        repo = {
            "owner": {"login": "owner"}, "name": "solar.koplugin",
            "full_name": "owner/solar.koplugin",
            "html_url": "https://github.com/owner/solar.koplugin",
            "topics": ["Zen-Icon-Pack"], "stargazers_count": 0,
        }
        self.assertIn("topic:zen-icon-pack fork:true", scrape_koplugins.PLUGIN_QUERIES)
        self.assertTrue(scrape_koplugins.is_eligible_koplugin(repo, False))
        mixed = repo | {"topics": ["zen-icon-pack", "koreader-user-patch"], "stargazers_count": 5}
        self.assertTrue(scrape_koplugins.is_eligible_koplugin(mixed, False))
        self.assertFalse(scrape_kopatches.is_eligible_patch_repo(mixed, False))
        self.assertFalse(scrape_koplugins.is_eligible_koplugin(repo | {"archived": True}, False))
        release = {
            "tag_name": "v1.0.0", "assets": [{
                "name": "solar-arm.zip", "size": 123,
                "browser_download_url": "https://example.com/solar-arm.zip",
            }],
        }
        cases = (
            (False, [release], False, False), (True, [release], False, False),
            (False, [], False, False), (False, [release], True, False),
            (True, [], False, False), (True, None, False, False),
            (True, [release | {"assets": []}], False, False),
            (True, [release | {"prerelease": True}], False, False),
            (True, [], False, True),
        )
        for existing, releases, collision, dry_run in cases:
            with self.subTest(existing=existing, releases=releases, dry_run=dry_run), tempfile.TemporaryDirectory() as temp_dir:
                koreader_dir = os.path.join(temp_dir, "packages", "koreader")
                folder = "solar.koplugin" if existing else "solar-2.iconpack" if collision else "solar.iconpack"
                meta_path = os.path.join(koreader_dir, folder, ".meta")
                if existing:
                    os.makedirs(os.path.dirname(meta_path))
                    with open(meta_path, "w", encoding="utf-8") as meta:
                        meta.write(
                            "# zenpm:auto-scraped\nid=solar\nname=Solar\nversion=source\n"
                            "category=utility\nplatforms=koreader\n"
                            "source=https://github.com/owner/solar.koplugin\n"
                        )
                    with open(os.path.join(os.path.dirname(meta_path), "versions.json"), "w") as versions:
                        versions.write('{"releases": []}')
                retired_path = os.path.join(temp_dir, "retired_ids.json")
                with mock.patch.object(scrape_common, "REPO_ROOT", temp_dir), mock.patch.object(
                    scrape_common, "KOREADER_DIR", koreader_dir
                ), mock.patch.object(scrape_common, "RETIRED_IDS", retired_path), mock.patch.multiple(
                    scrape_koplugins, KOREADER_DIR=koreader_dir, EXTRA_PLUGIN_REPOS={},
                    discover=mock.Mock(return_value={repo["full_name"]: repo}),
                    existing_repo_refs=mock.Mock(return_value=(set(), {"solar"} if collision else set())),
                    fetch_repo=mock.Mock(return_value=repo),
                    fetch_releases=mock.Mock(return_value=releases),
                    fetch_icon_pack_colors=mock.Mock(return_value={}),
                    cache_readme=mock.Mock(return_value=(None, None, False, True)),
                    cache_release_notes=mock.Mock(return_value=(None, None, False, True)),
                    load_blacklist=mock.Mock(return_value=set()),
                    load_category_cache=mock.Mock(return_value={"owner/solar.koplugin": "utility"}),
                    save_category_cache=mock.Mock(), write_results=mock.DEFAULT,
                ) as mocks, mock.patch.object(sys, "argv", ["scrape_koplugins.py"] + (["--dry-run"] if dry_run else [])):
                    self.assertEqual(scrape_koplugins.main(), 0)
                if releases is None:
                    self.assertTrue(os.path.exists(meta_path))
                    continue
                if not scrape_common.newest_stable_release(releases).get("assets"):
                    self.assertEqual(os.path.exists(meta_path), existing and dry_run)
                    self.assertEqual(os.path.exists(retired_path), existing and not dry_run)
                    self.assertEqual(os.path.exists(os.path.join(os.path.dirname(meta_path), "versions.json")), existing and dry_run)
                    self.assertEqual(len(mocks["write_results"].call_args.args[1]), int(existing))
                    continue
                with open(meta_path, encoding="utf-8") as meta:
                    content = meta.read()
                self.assertIn("category=iconpacks\n", content)
                self.assertIn("tags=zen-icon-pack,zenos\n", content)
                self.assertIn("source_type=release\n", content)
                self.assertIn("assets.0.arch=any\n", content)
                self.assertIn("assets.0.asset=solar-arm.zip\n", content)
                self.assertIn("assets.0.url=https://example.com/solar-arm.zip\n", content)
                self.assertNotIn("source_url=", content)

    def test_five_star_minimum_for_plugins_and_patches(self):
        repo = {"name": "myclippings.koplugin", "stargazers_count": 5}
        self.assertTrue(scrape_koplugins.is_eligible_koplugin(repo, False))
        self.assertTrue(scrape_kopatches.is_eligible_patch_repo(
            {"name": "KOReader.patches", "stargazers_count": 5}, False
        ))
        self.assertFalse(scrape_koplugins.is_eligible_koplugin(repo | {"stargazers_count": 4}, False))
        self.assertFalse(scrape_kopatches.is_eligible_patch_repo(
            {"name": "KOReader.patches", "stargazers_count": 4}, False
        ))
        for fields in ({"archived": True}, {"pushed_at": "2000-01-01T00:00:00Z"}):
            with self.subTest(fields=fields):
                self.assertFalse(scrape_koplugins.is_eligible_koplugin(repo | fields, False))
        self.assertTrue(scrape_koplugins.is_eligible_koplugin(repo | {"fork": True}, False))
        self.assertFalse(scrape_koplugins.is_eligible_koplugin(repo | {"fork": True}, True))

    def test_koreader_plugin_topic_variants_are_discovered_and_eligible(self):
        for topic in ("koreader-plugin", "koreader-plugins"):
            with self.subTest(topic=topic):
                repo = {
                    "name": "example",
                    "full_name": "owner/example",
                    "topics": [topic],
                }
                self.assertTrue(scrape_koplugins.is_koplugin(repo))

        self.assertIn(
            f"topic:koreader-plugin stars:>={scrape_common.MIN_STARS} fork:true",
            scrape_koplugins.PLUGIN_QUERIES,
        )
        self.assertIn(
            f"topic:koreader-plugins stars:>={scrape_common.MIN_STARS} fork:true",
            scrape_koplugins.PLUGIN_QUERIES,
        )

    def test_patch_repository_with_plugin_metadata_is_not_eligible(self):
        repo = {
            "name": "page_scrubber.koplugin",
            "full_name": "owner/page_scrubber.koplugin",
            "topics": ["koreader-plugin", "koreader-user-patch"],
            "stargazers_count": 26,
            "archived": False,
            "fork": False,
        }

        self.assertFalse(scrape_koplugins.is_eligible_koplugin(repo, False))

    def test_extra_repo_is_added_below_threshold_with_fixed_id(self):
        repo = {
            "owner": {"login": "xZenLabs"},
            "name": "zen-fm",
            "full_name": "xZenLabs/zen-fm",
            "html_url": "https://github.com/xZenLabs/zen-fm",
            "default_branch": "main",
            "stargazers_count": 7,
            "description": "ZenFM",
            "topics": [],
            "archived": False,
            "fork": False,
        }
        releases = [{
            "tag_name": "v1.1.0",
            "published_at": "2026-07-25T12:00:00Z",
            "assets": [],
        }]

        with tempfile.TemporaryDirectory() as temp_dir:
            original_root = scrape_common.REPO_ROOT
            original_common_koreader_dir = scrape_common.KOREADER_DIR
            original_plugin_koreader_dir = scrape_koplugins.KOREADER_DIR
            scrape_common.REPO_ROOT = temp_dir
            scrape_common.KOREADER_DIR = os.path.join(
                temp_dir, "packages", "koreader"
            )
            scrape_koplugins.KOREADER_DIR = scrape_common.KOREADER_DIR
            try:
                with mock.patch.object(scrape_koplugins, "discover", return_value={}), mock.patch.object(
                    scrape_koplugins, "fetch_repo", return_value=repo
                ), mock.patch.object(
                    scrape_koplugins, "fetch_releases", return_value=releases
                ), mock.patch.object(
                    scrape_koplugins, "cache_release_notes",
                    return_value=(None, None, False, True),
                ), mock.patch.object(
                    scrape_koplugins, "cache_readme",
                    return_value=(None, None, False, True),
                ), mock.patch.object(
                    scrape_koplugins, "load_blacklist", return_value=set()
                ), mock.patch.object(
                    scrape_koplugins, "load_category_cache", return_value={}
                ), mock.patch.object(
                    scrape_koplugins, "save_category_cache"
                ), mock.patch.object(
                    scrape_koplugins, "scraper_timestamp",
                    return_value="2026-07-26T12:00:00Z",
                ), mock.patch.object(scrape_koplugins, "write_results"), mock.patch.object(
                    sys, "argv", ["scrape_koplugins.py"]
                ):
                    self.assertEqual(scrape_koplugins.main(), 0)
            finally:
                scrape_common.REPO_ROOT = original_root
                scrape_common.KOREADER_DIR = original_common_koreader_dir
                scrape_koplugins.KOREADER_DIR = original_plugin_koreader_dir

            meta_path = os.path.join(
                temp_dir, "packages", "koreader", "zenfm.koplugin", ".meta"
            )
            with open(meta_path, encoding="utf-8") as fh:
                meta = fh.read()
            self.assertIn("id=zenfm\n", meta)
            self.assertIn("name=ZenFM\n", meta)
            self.assertIn("version=1.1.0\n", meta)
            self.assertIn("source=https://github.com/xZenLabs/zen-fm\n", meta)

    def test_colliding_plugin_ids_receive_a_numeric_suffix(self):
        def make_repo(owner, name="example.koplugin"):
            return {
                "owner": {"login": owner}, "name": name,
                "full_name": f"{owner}/{name}",
                "html_url": f"https://github.com/{owner}/{name}",
                "default_branch": "main", "stargazers_count": 10, "topics": [],
            }

        repos = [
            make_repo("first"), make_repo("second"), make_repo("blocked"),
            # Same owner and normalized name as a cataloged package.
            make_repo("listed", "ex-ample.koplugin"),
        ]
        with tempfile.TemporaryDirectory() as temp_dir:
            koreader_dir = os.path.join(temp_dir, "packages", "koreader")
            listed_dir = os.path.join(koreader_dir, "example.koplugin")
            os.makedirs(listed_dir)
            listed_meta = (
                "id=example\nname=Example\nversion=source\ncategory=utility\n"
                "source=https://github.com/listed/example.koplugin\n"
            )
            with open(os.path.join(listed_dir, ".meta"), "w", encoding="utf-8") as meta:
                meta.write(listed_meta)
            with mock.patch.object(scrape_common, "REPO_ROOT", temp_dir), mock.patch.object(
                scrape_common, "KOREADER_DIR", koreader_dir
            ), mock.patch.multiple(
                scrape_koplugins, KOREADER_DIR=koreader_dir, EXTRA_PLUGIN_REPOS={},
                discover=mock.Mock(return_value={repo["full_name"]: repo for repo in repos}),
                fetch_releases=mock.Mock(return_value=[]),
                cache_readme=mock.Mock(return_value=(None, None, False, True)),
                cache_release_notes=mock.Mock(return_value=(None, None, False, True)),
                load_blacklist=mock.Mock(return_value={"blocked/example.koplugin"}),
                load_retired_ids=mock.Mock(return_value={"example-2": "gone/example.koplugin"}),
                load_category_cache=mock.Mock(return_value={}),
                save_category_cache=mock.Mock(), write_results=mock.DEFAULT,
            ) as mocks, mock.patch.object(sys, "argv", ["scrape_koplugins.py"]):
                self.assertEqual(scrape_koplugins.main(), 0)
            with open(os.path.join(listed_dir, ".meta"), encoding="utf-8") as meta:
                self.assertEqual(meta.read(), listed_meta)
            added = mocks["write_results"].call_args.args[0]
            self.assertEqual(
                [(item["id"], item["repo"]) for item in added],
                [("example-3", "first/example.koplugin"),
                 ("example-4", "second/example.koplugin")],
            )
            for item in added:
                self.assertTrue(os.path.isfile(os.path.join(temp_dir, item["path"])))

    def test_eligible_manual_package_is_refreshed_in_place(self):
        repo = {
            "owner": {"login": "owner"},
            "name": "manual.koplugin",
            "full_name": "owner/manual.koplugin",
            "html_url": "https://github.com/owner/manual.koplugin",
            "default_branch": "main",
            "stargazers_count": 15,
            "description": "Refreshed plugin",
            "topics": ["koplugin"],
            "archived": False,
            "fork": False,
        }
        releases = [{
            "tag_name": "v1.1.0",
            "published_at": "2026-07-25T12:00:00Z",
            "assets": [],
        }]

        with tempfile.TemporaryDirectory() as temp_dir:
            original_root = scrape_common.REPO_ROOT
            original_koreader_dir = scrape_common.KOREADER_DIR
            scrape_common.REPO_ROOT = temp_dir
            scrape_common.KOREADER_DIR = os.path.join(
                temp_dir, "packages", "koreader"
            )
            package_dir = os.path.join(scrape_common.KOREADER_DIR, "manual.koplugin")
            os.makedirs(package_dir)
            meta_path = os.path.join(package_dir, ".meta")
            with open(meta_path, "w", encoding="utf-8") as fh:
                fh.write(
                    "id=manual\n"
                    "name=Manual Plugin\n"
                    "version=1.0.0\n"
                    "description=Manual description\n"
                    "author=owner\n"
                    "category=utility\n"
                    "platforms=koreader\n"
                    "dependencies=manual-dependency\n"
                    "install_url=packages/manual/install.sh\n"
                    "source=https://github.com/owner/manual.koplugin\n"
                )
            try:
                with mock.patch.object(scrape_koplugins, "discover", return_value={
                    repo["full_name"]: repo,
                }), mock.patch.object(
                    scrape_koplugins, "fetch_repo", return_value=repo
                ), mock.patch.object(
                    scrape_koplugins, "fetch_releases", return_value=releases
                ), mock.patch.object(
                    scrape_koplugins, "cache_release_notes",
                    return_value=(None, None, False, True),
                ), mock.patch.object(
                    scrape_koplugins, "cache_readme",
                    return_value=(None, None, False, True),
                ), mock.patch.object(
                    scrape_koplugins, "load_blacklist", return_value=set()
                ), mock.patch.object(
                    scrape_koplugins, "load_category_cache", return_value={}
                ), mock.patch.object(
                    scrape_koplugins, "save_category_cache"
                ), mock.patch.object(
                    scrape_koplugins, "scraper_timestamp",
                    return_value="2026-07-26T12:00:00Z",
                ), mock.patch.object(scrape_koplugins, "write_results") as write_results, mock.patch.object(
                    sys, "argv", ["scrape_koplugins.py"]
                ):
                    self.assertEqual(scrape_koplugins.main(), 0)
            finally:
                scrape_common.REPO_ROOT = original_root
                scrape_common.KOREADER_DIR = original_koreader_dir

            with open(meta_path, encoding="utf-8") as fh:
                meta = fh.read()
            self.assertIn("# zenpm:auto-scraped\n", meta)
            self.assertIn("version=1.1.0\n", meta)
            self.assertIn("dependencies=manual-dependency\n", meta)
            self.assertIn("install_url=packages/manual/install.sh\n", meta)
            self.assertIn("updated_at=2026-07-26T12:00:00Z\n", meta)
            write_results.assert_called_once()
            _added, updated = write_results.call_args.args
            self.assertEqual(len(updated), 1)

    def test_package_filter_refreshes_only_the_requested_plugin(self):
        repo = {
            "owner": {"login": "xZenLabs"},
            "name": "zen-os",
            "full_name": "xZenLabs/zen-os",
            "html_url": "https://github.com/xZenLabs/zen-os",
            "default_branch": "main",
            "stargazers_count": 446,
            "description": "A clean, minimal UI for KOReader",
            "topics": ["koplugin"],
            "archived": False,
            "fork": False,
        }
        releases = [{
            "tag_name": "v2.0.0",
            "published_at": "2026-08-13T12:00:00Z",
            "assets": [],
        }, {
            "tag_name": "v2.1.0-beta1",
            "published_at": "2026-08-14T12:00:00Z",
            "prerelease": True,
            "assets": [],
        }, {
            "tag_name": "v2.1.0-alpha2",
            "published_at": "2026-08-15T12:00:00Z",
            "prerelease": True,
            "assets": [],
        }]

        with tempfile.TemporaryDirectory() as temp_dir:
            original_root = scrape_common.REPO_ROOT
            original_common_koreader_dir = scrape_common.KOREADER_DIR
            original_plugin_koreader_dir = scrape_koplugins.KOREADER_DIR
            scrape_common.REPO_ROOT = temp_dir
            scrape_common.KOREADER_DIR = os.path.join(
                temp_dir, "packages", "koreader"
            )
            scrape_koplugins.KOREADER_DIR = scrape_common.KOREADER_DIR

            target_dir = os.path.join(
                scrape_common.KOREADER_DIR, "zen-ui.koplugin"
            )
            other_dir = os.path.join(
                scrape_common.KOREADER_DIR, "other.koplugin"
            )
            os.makedirs(target_dir)
            os.makedirs(other_dir)
            target_meta_path = os.path.join(target_dir, ".meta")
            other_meta_path = os.path.join(other_dir, ".meta")
            with open(target_meta_path, "w", encoding="utf-8") as fh:
                fh.write(
                    "# zenpm:auto-scraped\n"
                    "id=zen-ui\n"
                    "name=Zen UI\n"
                    "version=1.0.0\n"
                    "description=Old description\n"
                    "author=AnthonyGress\n"
                    "category=theme\n"
                    "platforms=koreader\n"
                    "dependencies=\n"
                    "source=https://github.com/AnthonyGress/zen_ui.koplugin\n"
                )
            with open(other_meta_path, "w", encoding="utf-8") as fh:
                fh.write(
                    "# zenpm:auto-scraped\n"
                    "id=other\n"
                    "name=Other\n"
                    "version=1.0.0\n"
                    "description=Other plugin\n"
                    "author=owner\n"
                    "category=utility\n"
                    "platforms=koreader\n"
                    "dependencies=\n"
                    "source=https://github.com/owner/other.koplugin\n"
                )

            try:
                with mock.patch.object(scrape_koplugins, "discover") as discover, mock.patch.object(
                    scrape_koplugins, "fetch_repo", return_value=repo
                ) as fetch_repo, mock.patch.object(
                    scrape_koplugins, "fetch_releases", return_value=releases
                ), mock.patch.object(
                    scrape_koplugins, "cache_release_notes",
                    return_value=(None, None, False, True),
                ) as cache_release_notes, mock.patch.object(
                    scrape_koplugins, "cache_readme",
                    return_value=(None, None, False, True),
                ), mock.patch.object(
                    scrape_koplugins, "load_blacklist", return_value=set()
                ), mock.patch.object(
                    scrape_koplugins, "load_category_cache", return_value={}
                ), mock.patch.object(
                    scrape_koplugins, "save_category_cache"
                ), mock.patch.object(
                    scrape_koplugins, "scraper_timestamp",
                    return_value="2026-08-13T12:01:00Z",
                ), mock.patch.object(
                    scrape_koplugins, "write_results"
                ) as write_results, mock.patch.object(
                    sys, "argv", ["scrape_koplugins.py", "--package", "zen-ui"]
                ):
                    self.assertEqual(scrape_koplugins.main(), 0)
            finally:
                scrape_common.REPO_ROOT = original_root
                scrape_common.KOREADER_DIR = original_common_koreader_dir
                scrape_koplugins.KOREADER_DIR = original_plugin_koreader_dir

            discover.assert_not_called()
            fetch_repo.assert_called_once_with("anthonygress/zen_ui.koplugin")
            self.assertEqual(cache_release_notes.call_args_list, [
                mock.call(releases, target_dir, False),
                mock.call(
                    releases, target_dir, False, "PRERELEASE_NOTES.md",
                    prerelease=True,
                ),
            ])
            with open(target_meta_path, encoding="utf-8") as fh:
                meta = fh.read()
            self.assertIn("version=2.0.0\n", meta)
            self.assertIn("prerelease_version=2.1.0-beta1\n", meta)
            self.assertIn("alpha_version=2.1.0-alpha2\n", meta)
            self.assertIn("source=https://github.com/xZenLabs/zen-os\n", meta)
            self.assertIn("id=zen-ui\n", meta)
            self.assertIn("name=Zen UI\n", meta)
            with open(other_meta_path, encoding="utf-8") as fh:
                self.assertIn("version=1.0.0\n", fh.read())
            added, updated = write_results.call_args.args
            self.assertEqual(added, [])
            self.assertEqual([item["id"] for item in updated], ["zen-ui"])

    def test_derived_name_follows_an_upstream_repository_rename(self):
        repo = {
            "owner": {"login": "owner"},
            "name": "new-name.koplugin",
            "full_name": "owner/new-name.koplugin",
            "html_url": "https://github.com/owner/new-name.koplugin",
            "default_branch": "main",
            "stargazers_count": 15,
            "description": "Renamed plugin",
            "topics": ["koplugin"],
        }

        with tempfile.TemporaryDirectory() as temp_dir:
            original_root = scrape_common.REPO_ROOT
            original_koreader_dir = scrape_common.KOREADER_DIR
            scrape_common.REPO_ROOT = temp_dir
            scrape_common.KOREADER_DIR = os.path.join(
                temp_dir, "packages", "koreader"
            )
            package_dir = os.path.join(scrape_common.KOREADER_DIR, "old-name.koplugin")
            os.makedirs(package_dir)
            meta_path = os.path.join(package_dir, ".meta")
            with open(meta_path, "w", encoding="utf-8") as fh:
                fh.write(
                    "# zenpm:auto-scraped\n"
                    "id=old-name\n"
                    "name=Old Name\n"
                    "version=source\n"
                    "description=Plugin\n"
                    "author=owner\n"
                    "category=utility\n"
                    "platforms=koreader\n"
                    "dependencies=\n"
                    "source=https://github.com/owner/old-name.koplugin\n"
                )
            try:
                with mock.patch.object(
                    scrape_koplugins, "fetch_repo", return_value=repo
                ), mock.patch.object(
                    scrape_koplugins, "fetch_releases", return_value=[]
                ), mock.patch.object(
                    scrape_koplugins, "cache_release_notes",
                    return_value=(None, None, False, True),
                ), mock.patch.object(
                    scrape_koplugins, "cache_readme",
                    return_value=(None, None, False, True),
                ), mock.patch.object(
                    scrape_koplugins, "load_blacklist", return_value=set()
                ), mock.patch.object(
                    scrape_koplugins, "load_category_cache", return_value={}
                ), mock.patch.object(
                    scrape_koplugins, "save_category_cache"
                ), mock.patch.object(
                    scrape_koplugins, "write_results"
                ), mock.patch.object(
                    sys, "argv", ["scrape_koplugins.py", "--package", "old-name"]
                ):
                    self.assertEqual(scrape_koplugins.main(), 0)
            finally:
                scrape_common.REPO_ROOT = original_root
                scrape_common.KOREADER_DIR = original_koreader_dir

            with open(meta_path, encoding="utf-8") as fh:
                meta = fh.read()
            self.assertIn("# New Name plugin for KOReader\n", meta)
            self.assertIn("id=old-name\n", meta)
            self.assertIn("name=New Name\n", meta)
            self.assertIn("source=https://github.com/owner/new-name.koplugin\n", meta)

    def test_renamed_repository_is_not_added_as_a_second_package(self):
        repo = {
            "owner": {"login": "owner"},
            "name": "new-name.koplugin",
            "full_name": "owner/new-name.koplugin",
            "html_url": "https://github.com/owner/new-name.koplugin",
            "default_branch": "main",
            "stargazers_count": 15,
            "description": "Renamed plugin",
            "topics": ["koplugin"],
            "archived": False,
            "fork": False,
        }

        with tempfile.TemporaryDirectory() as temp_dir:
            original_root = scrape_common.REPO_ROOT
            original_common_koreader_dir = scrape_common.KOREADER_DIR
            original_plugin_koreader_dir = scrape_koplugins.KOREADER_DIR
            scrape_common.REPO_ROOT = temp_dir
            scrape_common.KOREADER_DIR = os.path.join(
                temp_dir, "packages", "koreader"
            )
            scrape_koplugins.KOREADER_DIR = scrape_common.KOREADER_DIR
            package_dir = os.path.join(scrape_common.KOREADER_DIR, "old-name.koplugin")
            os.makedirs(package_dir)
            meta_path = os.path.join(package_dir, ".meta")
            with open(meta_path, "w", encoding="utf-8") as fh:
                fh.write(
                    "# zenpm:auto-scraped\n"
                    "id=old-name\n"
                    "name=Old Name\n"
                    "version=source\n"
                    "description=Plugin\n"
                    "author=owner\n"
                    "category=utility\n"
                    "platforms=koreader\n"
                    "dependencies=\n"
                    "source=https://github.com/owner/old-name\n"
                )
            try:
                # The old name redirects to the renamed repository, which
                # discovery also returns under its new name.
                with mock.patch.object(scrape_koplugins, "discover", return_value={
                    repo["full_name"]: repo,
                }), mock.patch.object(
                    scrape_koplugins, "fetch_repo", return_value=repo
                ), mock.patch.object(
                    scrape_koplugins, "fetch_releases", return_value=[]
                ), mock.patch.object(
                    scrape_koplugins, "cache_release_notes",
                    return_value=(None, None, False, True),
                ), mock.patch.object(
                    scrape_koplugins, "cache_readme",
                    return_value=(None, None, False, True),
                ), mock.patch.object(
                    scrape_koplugins, "load_blacklist", return_value=set()
                ), mock.patch.object(
                    scrape_koplugins, "load_category_cache", return_value={}
                ), mock.patch.object(
                    scrape_koplugins, "save_category_cache"
                ), mock.patch.object(
                    scrape_koplugins, "write_results"
                ) as write_results, mock.patch.object(
                    sys, "argv", ["scrape_koplugins.py"]
                ):
                    self.assertEqual(scrape_koplugins.main(), 0)
            finally:
                scrape_common.REPO_ROOT = original_root
                scrape_common.KOREADER_DIR = original_common_koreader_dir
                scrape_koplugins.KOREADER_DIR = original_plugin_koreader_dir

            self.assertEqual(
                os.listdir(os.path.join(temp_dir, "packages", "koreader")),
                ["old-name.koplugin"],
            )
            with open(meta_path, encoding="utf-8") as fh:
                meta = fh.read()
            self.assertIn("id=old-name\n", meta)
            self.assertIn("source=https://github.com/owner/new-name.koplugin\n", meta)
            added, updated = write_results.call_args.args
            self.assertEqual(added, [])
            self.assertEqual([item["id"] for item in updated], ["old-name"])


if __name__ == "__main__":
    unittest.main()
