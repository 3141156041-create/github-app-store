"""App comments: store-repo issues as reviews, auto-translated."""
import io
import json
import os
import sys
import unittest
import urllib.parse

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from github_app_store import comments, translate, webui  # noqa: E402


class FakeGitHub:
    """In-memory GitHub API: issues + comments in the store repo."""

    def __init__(self):
        self.issues = []
        self.comments = {}  # issue number -> [comment]
        self.calls = []

    def opener(self, req, timeout=None):
        url, method = req.full_url, req.get_method()
        self.calls.append((method, url))
        if "translate.googleapis.com" in url:
            q = urllib.parse.parse_qs(
                urllib.parse.urlparse(url).query)["q"][0]
            lines = ["译:" + line for line in q.split("\n")]
            return io.BytesIO(json.dumps(
                [[["\n".join(lines), q]]]).encode())
        body = json.loads(req.data.decode()) if req.data else {}
        if url.endswith("/issues?state=all&per_page=100&page=1") \
                or "/issues?state=all" in url:
            return io.BytesIO(json.dumps(self.issues).encode())
        if method == "POST" and url.endswith("/issues"):
            issue = {"number": len(self.issues) + 1,
                     "title": body["title"]}
            self.issues.append(issue)
            self.comments[issue["number"]] = []
            return io.BytesIO(json.dumps(issue).encode())
        if "/comments" in url:
            number = int(url.split("/issues/")[1].split("/")[0])
            if method == "POST":
                item = {"id": len(self.comments[number]) + 1,
                        "body": body["body"],
                        "user": {"login": "tester", "avatar_url": ""},
                        "created_at": "2027-01-02T00:00:00Z"}
                self.comments[number].append(item)
                return io.BytesIO(json.dumps(item).encode())
            return io.BytesIO(json.dumps(self.comments[number]).encode())
        raise AssertionError("unexpected " + method + " " + url)


class CommentsTest(unittest.TestCase):
    def setUp(self):
        translate._CACHE.clear()
        self.gh = FakeGitHub()

    def test_post_creates_issue_then_reuses_it(self):
        c1 = comments.post_comment("obsproject/obs-studio", "很好用",
                                   rating=5, opener=self.gh.opener,
                                   token="t")
        self.assertEqual(c1["rating"], 5)
        self.assertEqual(c1["body"], "很好用")
        comments.post_comment("obsproject/obs-studio", "Great app",
                              rating=4, opener=self.gh.opener, token="t")
        self.assertEqual(len(self.gh.issues), 1)  # one issue per app
        self.assertEqual(self.gh.issues[0]["title"],
                         "[评论] obsproject/obs-studio")

    def test_list_translates_any_language_to_ui_language(self):
        comments.post_comment("a/b", "很好用", 5,
                              opener=self.gh.opener, token="t")
        comments.post_comment("a/b", "素晴らしいアプリです", 4,
                              opener=self.gh.opener, token="t")
        comments.post_comment("a/b", "Très bonne application", 3,
                              opener=self.gh.opener, token="t")
        out = comments.list_comments("a/b", lang="zh-CN",
                                     opener=self.gh.opener)
        self.assertEqual(out["count"], 3)
        self.assertEqual(out["average"], 4.0)
        bodies = [c["body_translated"] for c in out["comments"]]
        self.assertEqual(bodies[0], "很好用")          # already Chinese
        self.assertTrue(bodies[1].startswith("译:"))  # Japanese -> zh
        self.assertTrue(bodies[2].startswith("译:"))  # French -> zh
        # originals are always kept for the 查看原文 toggle
        self.assertEqual(out["comments"][1]["body"], "素晴らしいアプリです")

    def test_no_comments_yet_and_login_required(self):
        out = comments.list_comments("nobody/nothing",
                                     opener=self.gh.opener)
        self.assertEqual(out["count"], 0)
        self.assertIsNone(out["issue"])
        with self.assertRaises(ValueError):
            comments.post_comment("a/b", "hi", opener=self.gh.opener,
                                  token="")
        with self.assertRaises(ValueError):
            comments.format_body("   ")
        with self.assertRaises(ValueError):
            comments.find_issue("not-a-repo", opener=self.gh.opener)

    def test_page_has_comments_ui(self):
        html = webui.render_html(desktop=True)
        for needle in ("commentsSection", "loadComments", "postComment",
                       "data-comment-body", "/api/gh-proxy"):
            self.assertIn(needle, html)


if __name__ == "__main__":
    unittest.main()
