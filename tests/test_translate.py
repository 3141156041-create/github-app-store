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
        if "clients5.google.com" in url:
            qs = urllib.parse.parse_qs(
                urllib.parse.urlparse(url).query)["q"]
            body = json.dumps([["译:" + q, "en"] for q in qs]).encode()
        elif "translate.googleapis.com" in url:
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
        self.assertTrue(1 <= len(calls) <= 2)  # batch endpoints raced
        before = len(calls)
        out2 = translate.translate_texts(["Fast downloader"], "zh-CN", opener)
        self.assertEqual(out2, ["译:Fast downloader"])
        self.assertEqual(len(calls), before)  # cache hit, no new request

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
        self.assertTrue(1 <= len(calls) <= 2)  # name+desc share the batch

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

    def test_blocked_google_endpoint_still_translates(self):
        # Real-machine bug: translate.googleapis.com unreachable
        # (mainland China) left the chart in English. The clients5
        # endpoint is raced against it, so translation still lands.
        def opener(req, timeout=None):
            if "translate.googleapis.com" in req.full_url:
                raise OSError("blocked")
            qs = urllib.parse.parse_qs(
                urllib.parse.urlparse(req.full_url).query)["q"]
            return io.BytesIO(json.dumps(
                [["译:" + q, "en"] for q in qs]).encode())
        out = translate.translate_texts(
            ["Build Your Own X", "Fast downloader"], "zh-CN", opener)
        self.assertEqual(out, ["译:Build Your Own X", "译:Fast downloader"])

    def test_desktop_translate_endpoint_and_seed(self):
        import threading
        import urllib.request
        html = webui.render_html(desktop=True)
        self.assertIn("/api/translate", html)
        self.assertIn("clients5.google.com", html)
        self.assertIn("TR_SEED", html)
        self.assertIn("自己动手造 X", html)  # chart seed, zh-CN
        self.assertIn("fetchT", html)  # hard timeouts, no hanging fetch
        orig = webui.translate.translate_texts
        webui.translate.translate_texts = (
            lambda texts, lang: ["译:" + t for t in texts])
        srv = webui.make_server()
        thread = threading.Thread(target=srv.serve_forever, daemon=True)
        thread.start()
        try:
            req = urllib.request.Request(
                f"http://127.0.0.1:{srv.server_address[1]}/api/translate",
                data=json.dumps(
                    {"texts": ["Fast downloader"], "lang": "zh-CN"}
                ).encode(),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=10) as resp:
                data = json.loads(resp.read().decode())
            self.assertEqual(data, {"texts": ["译:Fast downloader"]})
        finally:
            srv.shutdown()
            srv.server_close()
            webui.translate.translate_texts = orig

    def test_web_page_translates_online_apps(self):
        html = webui.render_html()
        for token in ("translateOnline", "data-tr-desc", "data-tr-name",
                      "repoDisplayName", "nameFor", "registerOnline",
                      "autoTranslated", "showOriginal",
                      "translate.googleapis.com", "名称与介绍已自动翻译"):
            self.assertIn(token, html)


if __name__ == "__main__":
    unittest.main()
