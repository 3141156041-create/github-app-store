# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT
"""Platform categories (android/apple/desktop) + tap-to-star everywhere."""
import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from github_app_store import cli
from github_app_store.catalog_data import CATALOG
from github_app_store.store_html import HTML
from github_app_store.webui import render_html


class TestPlatforms(unittest.TestCase):
    def test_pinned_platforms(self):
        for a in CATALOG["apps"]:
            self.assertTrue(a["platforms"], a["id"])
            self.assertTrue(set(a["platforms"]) <= set(cli.PLATFORMS))
        by = {a["id"]: a["platforms"] for a in CATALOG["apps"]}
        self.assertIn("android", by["liyu-agent"])       # has APK
        self.assertEqual(by["win-optimizer"], ["desktop"])  # Windows only
        self.assertTrue(all("desktop" in p for p in by.values()))

    def test_repo_platforms(self):
        self.assertIn("android", cli.repo_platforms(
            {"full_name": "x/y", "topics": ["android"], "language": "Kotlin"}))
        self.assertIn("apple", cli.repo_platforms(
            {"full_name": "x/y", "description": "iOS app", "language": "Swift"}))
        self.assertIn("desktop", cli.repo_platforms(
            {"full_name": "x/y", "description": "Windows desktop", "language": "C#"}))
        self.assertEqual(cli.repo_platforms({"full_name": "x/y"}), ["desktop"])

    def test_platform_query_and_list_filter(self):
        self.assertTrue(cli.platform_query("q", "android").endswith("topic:android"))
        self.assertTrue(cli.platform_query("q", "apple").endswith("topic:ios"))
        self.assertTrue(cli.platform_query("q", "desktop").endswith("topic:desktop"))
        self.assertEqual(cli.platform_query("q", None), "q")
        self.assertEqual(cli.main(["list", "--platform", "android"]), 0)
        self.assertEqual(cli.main(["list", "--platform", "apple"]), 0)

    def test_page_no_platform_bar_but_badges_and_star_pills(self):
        page = render_html(desktop=True)
        # platform filter bar removed (user: 没有意义); badges stay
        for token in ("platBar", "platbar", "data-plat", "platformFilter",
                      "platNote", "按系统分类"):
            self.assertNotIn(token, page)
        for token in ("platAndroid", "platApple", "platDesktop",
                      "安卓软件", "苹果软件", "电脑软件", "starPill",
                      "data-starbtn", "toggleStar", "starredSet",
                      "点星", "已点星", "platQuery", "repoPlatforms",
                      'localStorage.removeItem("gas-platform")'):
            self.assertIn(token, page)
        # every row type carries a star pill
        self.assertIn('starPill(CATALOG.owner + "/" + a.id', HTML)
        self.assertIn("starPill(r.full_name, r.stargazers_count", HTML)

    def test_star_command_needs_login(self):
        # no stored login in test env -> clean failure, not a crash;
        # unknown app -> usage error
        self.assertEqual(cli.main(["star", "nope-nope"]), 2)
        from unittest.mock import patch
        with patch("github_app_store.auth.set_star", return_value=True) as m:
            self.assertEqual(cli.main(["star", "agent-guard"]), 0)
            m.assert_called_once_with("3141156041-create/agent-guard", star=True)
            self.assertEqual(cli.main(["star", "yt-dlp/yt-dlp", "--unstar"]), 0)
            m.assert_called_with("yt-dlp/yt-dlp", star=False)


if __name__ == "__main__":
    unittest.main()
