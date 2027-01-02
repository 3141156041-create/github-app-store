import io, json, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from github_app_store import cli
from github_app_store.catalog_data import CATALOG

EXPECTED = ["github-app-store", "liyu-agent","local-ai-studio","ai-sheet-maker","social-radar","win-optimizer","sign-guard",
            "agent-skill-auditor","hackintosh-helper","local-llm-helper","ai-wallet-guard",
            "agent-guard","memory-vault","ai-anti-scam","ai-privacy-scrub","agent-undo"]

class FakeResp(io.BytesIO):
    def __enter__(self): return self
    def __exit__(self, *a): self.close()

def fake_opener(payload):
    return lambda req, timeout=15: FakeResp(json.dumps(payload).encode())

class TestCatalog(unittest.TestCase):
    def test_all_apps_pinned(self):
        self.assertEqual(sorted(a["id"] for a in CATALOG["apps"]), sorted(EXPECTED))
    def test_urls(self):
        for a in CATALOG["apps"]:
            self.assertEqual(a["repo"], f"https://github.com/3141156041-create/{a['id']}")
            self.assertTrue(a["releases"].endswith("/releases"))
            self.assertTrue(a["zip"].endswith("/archive/refs/heads/main.zip"))
            self.assertIn(a["cat"], {"security","ai","productivity","system"})
    def test_ten_languages_complete(self):
        self.assertEqual(len(CATALOG["langs"]), 10)
        keys = set(CATALOG["ui"]["en"])
        for lang in CATALOG["langs"]:
            self.assertEqual(set(CATALOG["ui"][lang]), keys, lang)
            for a in CATALOG["apps"]:
                self.assertEqual(len(a["tag"]), 10, a["id"])
                self.assertTrue(all(a["tag"]))
    def test_desc_feat_ten_languages(self):
        # desc[10] / feat[10][3] in CATALOG.langs order, all non-empty,
        # with desc_zh/desc_en/feat_zh/feat_en kept for compatibility.
        self.assertEqual(CATALOG["langs"],
                         ["zh-CN","en","ja","ko","es","fr","de","pt","ru","ar"])
        self.assertEqual(len(CATALOG["apps"]), 16)
        for a in CATALOG["apps"]:
            self.assertEqual(len(a["desc"]), 10, a["id"])
            self.assertTrue(all(isinstance(d, str) and d.strip()
                                for d in a["desc"]), a["id"])
            self.assertEqual(len(a["feat"]), 10, a["id"])
            for feats in a["feat"]:
                self.assertEqual(len(feats), 3, a["id"])
                self.assertTrue(all(isinstance(f, str) and f.strip()
                                    for f in feats), a["id"])
            self.assertEqual(a["desc"][0], a["desc_zh"], a["id"])
            self.assertEqual(a["desc"][1], a["desc_en"], a["id"])
            self.assertEqual(a["feat"][0], a["feat_zh"], a["id"])
            self.assertEqual(a["feat"][1], a["feat_en"], a["id"])
            # every language actually localized, not a copy of English
            for i in range(2, 10):
                self.assertNotEqual(a["desc"][i], a["desc_en"],
                                    (a["id"], CATALOG["langs"][i]))
    def test_desc_feat_by_language_and_fallback(self):
        a = cli.find("agent-guard")
        for i, lang in enumerate(CATALOG["langs"]):
            self.assertEqual(cli.app_desc(a, lang), a["desc"][i], lang)
            self.assertEqual(cli.app_feat(a, lang), a["feat"][i], lang)
        self.assertEqual(cli.app_desc(a, "xx"), a["desc_en"])  # fallback: en
        self.assertEqual(cli.app_feat(a, "xx"), a["feat_en"])
        self.assertEqual(cli.main(["--lang","ja","show","agent-guard"]), 0)
        self.assertEqual(cli.main(["--lang","ar","show","agent-guard"]), 0)
    def test_catalog_json_matches(self):
        on_disk = json.loads((ROOT/"catalog.json").read_text(encoding="utf-8"))
        self.assertEqual(on_disk, CATALOG)
    def test_html_single_file(self):
        html = (ROOT/"index.html").read_text(encoding="utf-8")
        self.assertEqual(html, (ROOT/"docs/index.html").read_text(encoding="utf-8"))
        for app_id in EXPECTED: self.assertIn(app_id, html)
        for token in ["releases/latest","/contents/","browser_download_url","localStorage","rtl"]:
            self.assertIn(token, html)
        self.assertNotIn("__CATALOG__", html)
    def test_readmes_ten(self):
        for suffix in ["md","zh-CN.md","ja.md","ko.md","es.md","fr.md","de.md","pt.md","ru.md","ar.md"]:
            self.assertTrue((ROOT/f"README.{suffix}").exists(), suffix)

class TestCli(unittest.TestCase):
    def test_normalize_lang(self):
        self.assertEqual(cli.normalize_lang("zh"), "zh-CN")
        self.assertEqual(cli.normalize_lang("en_US.UTF-8"), "en")
        self.assertEqual(cli.normalize_lang("jp"), "ja")
        self.assertEqual(cli.normalize_lang("xx"), "en")
    def test_list_and_show(self):
        self.assertEqual(cli.main(["--lang","en","list"]), 0)
        self.assertEqual(cli.main(["show","agent-guard"]), 0)
        self.assertEqual(cli.main(["show","nope"]), 2)
    def test_pick_asset_and_fallback(self):
        assets=[{"name":"x-windows.exe","url":"u1","size":1},{"name":"x-linux","url":"u2","size":1}]
        self.assertEqual(cli.pick_asset(assets,"linux")["url"],"u2")
        self.assertIsNone(cli.pick_asset(assets,"macos"))
        a=cli.find("agent-guard")
        url,name,tag=cli.download_url(a,"windows",opener=fake_opener(
            {"tag_name":"v0.1.0","assets":[{"name":"agent-guard-windows.exe",
             "browser_download_url":"https://example.com/a.exe","size":3}]}))
        self.assertEqual((url,tag),("https://example.com/a.exe","v0.1.0"))
        url,name,tag=cli.download_url(a,"windows",opener=lambda req,timeout=15:(_ for _ in ()).throw(OSError()))
        self.assertEqual(url,a["zip"])
    def test_download_dry_run(self):
        # dry-run still queries API; offline falls back to zip, must not crash
        self.assertEqual(cli.main(["download","memory-vault","--os","linux","--dry-run"]),0)
    def test_open_no_open(self):
        self.assertEqual(cli.main(["open","--no-open"]),0)

if __name__ == "__main__":
    unittest.main()

class TestAllGithub(unittest.TestCase):
    def test_charts_catalog(self):
        ids=[c["id"] for c in CATALOG["charts"]]
        self.assertEqual(ids,["top","ai","security","productivity","system","dev","game","media","rising"])
        for lang in CATALOG["langs"]:
            for cid in ids: self.assertTrue(CATALOG["ui"][lang]["chart_"+cid])
        import datetime
        q=cli.chart_query("rising", today=datetime.date(2026,12,31))
        self.assertIn("created:>2026-12-01", q)
        self.assertIsNone(cli.chart_query("nope"))
    def test_search_url_and_parse(self):
        url=cli.search_url("video downloader language:python", sort="stars", limit=5, page=2)
        self.assertIn("api.github.com/search/repositories", url)
        self.assertIn("sort=stars", url); self.assertIn("per_page=5", url); self.assertIn("page=2", url)
        self.assertNotIn("sort=", cli.search_url("x", sort=""))
        seen={}
        def opener(req, timeout=20):
            seen["url"]=req.full_url
            return FakeResp(json.dumps({"total_count":42,"items":[
                {"full_name":"yt-dlp/yt-dlp","html_url":"https://github.com/yt-dlp/yt-dlp",
                 "stargazers_count":1,"forks_count":2,"description":"d"}]}).encode())
        total,items=cli.search_repositories("yt-dlp", opener=opener)
        self.assertEqual((total,items[0]["full_name"]),(42,"yt-dlp/yt-dlp"))
        self.assertIn("q=yt-dlp", seen["url"])
    def test_resolve_external(self):
        a=cli.resolve_app("yt-dlp/yt-dlp")
        self.assertEqual(a["api"],"https://api.github.com/repos/yt-dlp/yt-dlp")
        self.assertEqual(a["releases"],"https://github.com/yt-dlp/yt-dlp/releases")
        self.assertEqual(cli.resolve_app("agent-guard")["id"],"agent-guard")  # pinned wins
        self.assertIsNone(cli.resolve_app("nope"))
        self.assertIsNone(cli.resolve_app("a/b/c"))
    def test_pick_asset_real_world_names(self):
        assets=[{"name":n,"url":n,"size":1} for n in
            ["app-1.0-darwin-arm64.tar.gz","app-1.0-windows-x64.zip","app-1.0-linux-amd64.tar.gz",
             "app-1.0-windows-x64.zip.sha256","checksums.txt"]]
        self.assertEqual(cli.pick_asset(assets,"windows")["name"],"app-1.0-windows-x64.zip")
        self.assertEqual(cli.pick_asset(assets,"macos")["name"],"app-1.0-darwin-arm64.tar.gz")
        self.assertEqual(cli.pick_asset(assets,"linux")["name"],"app-1.0-linux-amd64.tar.gz")
        dmgs=[{"name":"App.dmg","url":"d","size":1},{"name":"App-Setup.exe","url":"e","size":1},
              {"name":"App.AppImage","url":"a","size":1}]
        self.assertEqual(cli.pick_asset(dmgs,"macos")["url"],"d")
        self.assertEqual(cli.pick_asset(dmgs,"windows")["url"],"e")
        self.assertEqual(cli.pick_asset(dmgs,"linux")["url"],"a")
        self.assertIsNone(cli.pick_asset([{"name":"notes.txt","url":"n","size":1}],"windows"))
    def test_external_download_and_code(self):
        a=cli.resolve_app("o/r")
        url,name,tag=cli.download_url(a,"linux",opener=fake_opener(
            {"tag_name":"v2","assets":[{"name":"r-linux-x64.tar.gz",
             "browser_download_url":"https://example.com/r.tgz","size":3}]}))
        self.assertEqual((url,tag),("https://example.com/r.tgz","v2"))
        self.assertEqual(cli.main(["charts"]),0)
        self.assertEqual(cli.main(["search"]),2)
        self.assertEqual(cli.main(["show","a/b/c"]),2)
    def test_html_all_github(self):
        html=(ROOT/"index.html").read_text(encoding="utf-8")
        for token in ["search/repositories","chartQuery","data-chart","loadMore",
                      "pinned","pickAsset","assetScore","gas-search:",
                      "motion system","animatePage","prefers-reduced-motion",
                      "enter-detail","cubic-bezier(.32,.72,0,1)"]:
            self.assertIn(token,html)
