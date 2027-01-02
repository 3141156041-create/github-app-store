"""Online app names/descriptions auto-translate into the UI language."""
import io
import json
import os
import sys
import unittest
import urllib.parse

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from github_app_store import cli, gui, translate, webui  # noqa: E402


def fake_opener_factory(calls):
    def opener(req, timeout=None):
        url = req.full_url
        calls.append(url)
        if "translate.googleapis.com" in url:
            q = urllib.parse.parse_qs(
                urllib.parse.urlparse(url).query)["q"][0]
            lines = ["译:" + line for line in q.split("\n")]
            body = json.dumps([[["\n".join(lines), q]]]).encode()
        else:
            body = json.dumps({"responseData": {
                "translatedText": "备用译文"}}).encode()
        return io.BytesIO(body)
    return opener


class TranslateTest(unittest.TestCase):
    def setUp(self):
        translate._CACHE.clear()

    def test_batch_translate_and_cache(self):
        calls = []
        opener = fake_opener_factory(calls)
        out = translate.translate_texts(
            ["Fast downloader", "Video player"], "zh-CN", opener)
        self.assertEqual(out, ["译:Fast downloader", "译:Video player"])
        self.assertEqual(len(calls), 1)  # one batched request
        out2 = translate.translate_texts(["Fast downloader"], "zh-CN", opener)
        self.assertEqual(out2, ["译:Fast downloader"])
        self.assertEqual(len(calls), 1)  # cache hit, no new request

    def test_already_in_target_skips_request(self):
        calls = []
        opener = fake_opener_factory(calls)
        self.assertEqual(
            translate.translate_texts(["已经是中文简介"], "zh-CN", opener),
            ["已经是中文简介"])
        self.assertEqual(
            translate.translate_texts(["Already English"], "en", opener),
            ["Already English"])
        self.assertEqual(calls, [])

    def test_failure_falls_back_to_original(self):
        def boom(req, timeout=None):
            raise OSError("offline")
        self.assertEqual(
            translate.translate_texts(["Fast downloader"], "ja", boom),
            ["Fast downloader"])

    def test_repo_name_humanised_and_translated_with_desc(self):
        self.assertEqual(translate.repo_display_name(
            "obsproject/obs-studio"), "OBS Studio")
        self.assertEqual(translate.repo_display_name(
            {"name": "freeCodeCamp", "full_name": "freeCodeCamp/freeCodeCamp"}),
            "Free Code Camp")
        self.assertEqual(translate.repo_display_name(
            "microsoft/vscode"), "Vscode")
        self.assertEqual(translate.repo_display_name(
            "yt-dlp/yt-dlp"), "YT DLP")
        calls = []
        opener = fake_opener_factory(calls)
        names, descs = translate.translate_repo_names_and_descriptions(
            [{"name": "video-player", "full_name": "a/video-player",
              "description": "Fast downloader"}], "zh-CN", opener)
        self.assertEqual(names, ["译:Video Player"])
        self.assertEqual(descs, ["译:Fast downloader"])
        self.assertEqual(len(calls), 1)  # name + desc share one request

    def test_cli_and_gui_use_translated_name_and_desc(self):
        repo = {"name": "video-player", "full_name": "a/video-player",
                "description": "Fast downloader",
                "html_url": "https://github.com/a/video-player",
                "stargazers_count": 1, "forks_count": 0}
        card = gui.card_from_repo(repo, 1, desc="快速下载器", name="视频播放器")
        self.assertEqual(card["name"], "视频播放器")
        self.assertEqual(card["original_name"], "a/video-player")
        self.assertEqual(card["id"], "a/video-player")
        self.assertIn("a/video-player", card["meta"])
        self.assertEqual(card["desc"], "快速下载器")
        self.assertEqual(card["tagline"], "快速下载器")
        buf = io.StringIO()
        old = sys.stdout
        try:
            sys.stdout = buf
            cli.print_repo(repo, 1, desc="快速下载器", name="视频播放器")
        finally:
            sys.stdout = old
        self.assertIn("视频播放器 (a/video-player)", buf.getvalue())
        self.assertIn("快速下载器", buf.getvalue())

    def test_web_page_translates_online_apps(self):
        html = webui.render_html()
        for token in ("translateOnline", "data-tr-desc", "data-tr-name",
                      "repoDisplayName", "nameFor", "registerOnline",
                      "autoTranslated", "showOriginal",
                      "translate.googleapis.com", "名称与介绍已自动翻译"):
            self.assertIn(token, html)


if __name__ == "__main__":
    unittest.main()
