"""图形界面入口测试：窗口配置与按钮参数构造（不打开真窗口）。"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from github_app_store import gui  # noqa: E402

SAMPLE = {
    "path": "/tmp/example", "text": "hello 13812345678", "query": "yt-dlp",
    "app": "agent-guard", "chart": "top", "code_path": "README.md",
    "label": "test", "snapshot_id": "abc123", "command": "rm -rf /tmp/x",
    "parents": True, "mode": "placeholder", "map_out": "",
    "tool": "chat", "model": "deepseek-chat", "cost": "1.5",
    "daily": "20", "monthly": "300", "cpu": "i7-12700H", "gpu": "UHD 770",
    "wifi": "", "laptop": True, "out": "~/hackintosh-report",
    "use": "chinese", "ram": "16", "vram": "8", "tag": "qwen2.5:7b",
    "vault": "~/memory-vault", "import_path": "/tmp/note.md",
    "title": "标题", "content": "内容",
}


class GuiTest(unittest.TestCase):
    def test_window_config(self):
        self.assertTrue(gui.TITLE)
        self.assertTrue(gui.FIELDS)
        self.assertGreaterEqual(len(gui.ACTIONS), 2)
        self.assertEqual(len(gui.LANGS), 10)

    def test_every_button_builds_cli_argv(self):
        for action_id, _label, _confirm in gui.ACTIONS:
            if action_id in gui.SPECIAL_URLS:
                continue
            argv = gui.build_argv(action_id, dict(SAMPLE), "zh-CN")
            self.assertIsInstance(argv, list, action_id)
            self.assertTrue(argv, action_id)
            self.assertTrue(all(isinstance(x, str) for x in argv), action_id)

    def test_run_cli_captures_output(self):
        code, text = gui.run_cli(["--help"])
        self.assertEqual(code, 0)
        self.assertTrue(text.strip())


if __name__ == "__main__":
    unittest.main()


class StoreCardsTest(unittest.TestCase):
    def test_pinned_cards_all(self):
        cards = gui.pinned_cards("zh-CN")
        self.assertEqual(len(cards), 16)
        for c in cards:
            self.assertTrue(c["name"] and c["tagline"] and c["repo"])
            self.assertTrue(c["pinned"])

    def test_pinned_cards_desc_feat_by_language(self):
        from github_app_store.catalog_data import CATALOG
        by_id = {a["id"]: a for a in CATALOG["apps"]}
        for i, lang in enumerate(CATALOG["langs"]):
            for card in gui.pinned_cards(lang):
                app = by_id[card["id"]]
                self.assertEqual(card["desc"], app["desc"][i], (lang, card["id"]))
                self.assertEqual(card["features"], app["feat"][i],
                                 (lang, card["id"]))
                self.assertTrue(card["desc"].strip())
                self.assertEqual(len(card["features"]), 3)

    def test_category_filter(self):
        cards = gui.pinned_cards("zh-CN", "security")
        self.assertTrue(cards)
        self.assertTrue(all(c["cat"] == "security" for c in cards))

    def test_card_from_repo(self):
        c = gui.card_from_repo({
            "full_name": "yt-dlp/yt-dlp", "description": "downloader",
            "stargazers_count": 10, "forks_count": 2, "language": "Python",
            "license": {"spdx_id": "Unlicense"},
            "html_url": "https://github.com/yt-dlp/yt-dlp", "topics": ["cli"]})
        self.assertEqual(c["id"], "yt-dlp/yt-dlp")
        self.assertIn("★ 10", c["meta"])
        self.assertTrue(c["releases"].endswith("/releases"))


class DarkStoreVisualTest(unittest.TestCase):
    def test_color_mix_and_gradient_endpoints(self):
        self.assertEqual(gui.mix("#000000", "#ffffff", 0), "#000000")
        self.assertEqual(gui.mix("#000000", "#ffffff", 1), "#ffffff")
        self.assertEqual(gui.mix("#000000", "#ffffff", 0.5), "#808080")

    def test_format_count_and_truncate(self):
        self.assertEqual(gui.format_count(999), "999")
        self.assertEqual(gui.format_count(12345), "1.2万")
        self.assertTrue(gui.truncate("a" * 50, 10).endswith("…"))

    def test_banners_and_symbols_cover_store(self):
        for key in ("discover", "charts", "security", "ai",
                    "productivity", "system", "search"):
            self.assertIn(key, gui.BANNERS)
        self.assertEqual(set(gui.CHART_BANNERS),
                         {c for c, _ in gui.CHART_LABELS})
        for card in gui.pinned_cards("zh-CN"):
            self.assertTrue(card["symbol"])

    def test_ranked_repo_card(self):
        c = gui.card_from_repo({
            "full_name": "a/b", "description": "d", "stargazers_count": 25000,
            "forks_count": 10, "language": "Go", "license": None,
            "html_url": "https://github.com/a/b"}, rank=1)
        self.assertEqual(c["rank"], 1)
        self.assertIn("2.5万", c["meta"])


class AnimationTest(unittest.TestCase):
    def test_ease_out_curve(self):
        self.assertEqual(gui.ease_out(0), 0)
        self.assertEqual(gui.ease_out(1), 1)
        self.assertGreater(gui.ease_out(0.5), 0.5)  # 先快后慢
        self.assertEqual(gui.ease_out(2), 1)

    def test_fade_toward_background(self):
        self.assertEqual(gui._fade("#ffffff", 0), gui.BG)
        self.assertEqual(gui._fade("#ffffff", 1), "#ffffff")
