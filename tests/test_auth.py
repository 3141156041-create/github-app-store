# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-f57d2a4b-86f2dc2a
import json
import os
import stat
import sys
import tempfile
import unittest
import urllib.error
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from github_app_store import auth  # noqa: E402

PROFILE = {"login": "octocat", "name": "Octo Cat",
           "avatar_url": "https://avatars.example/1",
           "html_url": "https://github.com/octocat",
           "public_repos": 8, "followers": 10}


class FakeResp:
    def __init__(self, payload, status=200):
        self._body = json.dumps(payload).encode()
        self.status = status

    def read(self):
        return self._body

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def opener_for(handler):
    def opener(req, timeout=20):
        return handler(req)
    return opener


class AuthTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        os.environ["GITHUB_APP_STORE_HOME"] = self.tmp.name
        os.environ.pop("GITHUB_TOKEN", None)
        os.environ.pop("GITHUB_APP_STORE_CLIENT_ID", None)

    def tearDown(self):
        os.environ.pop("GITHUB_APP_STORE_HOME", None)
        self.tmp.cleanup()

    def test_login_with_token_stores_owner_only(self):
        seen = {}

        def handler(req):
            seen["url"] = req.full_url
            seen["auth"] = req.headers.get("Authorization")
            return FakeResp(PROFILE)

        user = auth.login_with_token("ghp_secret", opener=opener_for(handler))
        self.assertEqual(user["login"], "octocat")
        self.assertEqual(seen["url"], "https://api.github.com/user")
        self.assertEqual(seen["auth"], "Bearer ghp_secret")
        self.assertEqual(auth.get_token(), "ghp_secret")
        self.assertEqual(auth.current_user()["login"], "octocat")
        mode = stat.S_IMODE(os.stat(auth._auth_path()).st_mode)
        self.assertEqual(mode, 0o600)
        # status for the UI never leaks the token
        self.assertNotIn("ghp_secret", json.dumps(auth.status()))
        self.assertTrue(auth.status()["logged_in"])

    def test_bad_token_rejected_and_not_saved(self):
        def handler(req):
            raise urllib.error.HTTPError(req.full_url, 401, "bad",
                                         None, None)
        with self.assertRaises(ValueError):
            auth.login_with_token("nope", opener=opener_for(handler))
        self.assertIsNone(auth.load_auth())

    def test_logout_deletes_token(self):
        auth.save_auth("ghp_x", auth._profile(PROFILE))
        auth.clear_auth()
        self.assertIsNone(auth.get_token())
        self.assertFalse(auth.status()["logged_in"])

    def test_env_token_wins(self):
        auth.save_auth("ghp_stored", auth._profile(PROFILE))
        os.environ["GITHUB_TOKEN"] = "ghp_env"
        try:
            self.assertEqual(auth.get_token(), "ghp_env")
            self.assertEqual(auth.auth_headers()["Authorization"],
                             "Bearer ghp_env")
        finally:
            os.environ.pop("GITHUB_TOKEN", None)

    def test_device_flow_pending_then_done(self):
        calls = []

        def handler(req):
            calls.append(req.full_url)
            body = (req.data or b"").decode()
            if "device/code" in req.full_url:
                self.assertIn("client_id=cid123", body)
                return FakeResp({"device_code": "dev1",
                                 "user_code": "ABCD-1234",
                                 "verification_uri":
                                     "https://github.com/login/device",
                                 "expires_in": 900, "interval": 5})
            if "access_token" in req.full_url:
                if calls.count(req.full_url) == 1:
                    return FakeResp({"error": "authorization_pending"})
                return FakeResp({"access_token": "gho_device"})
            return FakeResp(PROFILE)  # /user validation

        opener = opener_for(handler)
        flow = auth.start_device_flow("cid123", opener=opener)
        self.assertEqual(flow["user_code"], "ABCD-1234")
        state, user, _ = auth.poll_device_flow("dev1", "cid123",
                                               opener=opener)
        self.assertEqual(state, "pending")
        state, user, _ = auth.poll_device_flow("dev1", "cid123",
                                               opener=opener)
        self.assertEqual(state, "done")
        self.assertEqual(user["login"], "octocat")
        self.assertEqual(auth.get_token(), "gho_device")

    def test_device_flow_needs_client_id(self):
        with self.assertRaises(ValueError):
            auth.start_device_flow()

    def test_starred_and_my_repos_use_token(self):
        auth.save_auth("ghp_x", auth._profile(PROFILE))
        urls = []

        def handler(req):
            urls.append((req.full_url, req.get_method(),
                         req.headers.get("Authorization")))
            if req.get_method() in ("PUT", "DELETE"):
                return FakeResp({}, status=204)
            return FakeResp([{"full_name": "a/b"}])

        opener = opener_for(handler)
        self.assertEqual(auth.starred_repos(opener=opener)[0]["full_name"],
                         "a/b")
        self.assertIn("/user/starred", urls[0][0])
        self.assertEqual(urls[0][2], "Bearer ghp_x")
        auth.my_repos(opener=opener)
        self.assertIn("/user/repos", urls[1][0])
        self.assertTrue(auth.set_star("a/b", True, opener=opener))
        self.assertEqual(urls[2][1], "PUT")
        self.assertTrue(auth.set_star("a/b", False, opener=opener))
        self.assertEqual(urls[3][1], "DELETE")

    def test_webui_auth_endpoints(self):
        import threading
        from github_app_store import webui

        srv = webui.make_server()
        thread = threading.Thread(target=srv.serve_forever, daemon=True)
        thread.start()
        base = f"http://127.0.0.1:{srv.server_address[1]}"

        def post(path, payload=None):
            req = urllib.request.Request(
                base + path,
                data=json.dumps(payload or {}).encode(),
                headers={"Content-Type": "application/json"})
            try:
                with urllib.request.urlopen(req, timeout=10) as r:
                    return r.status, json.loads(r.read())
            except urllib.error.HTTPError as e:
                return e.code, json.loads(e.read())

        try:
            code, data = post("/api/auth/status")
            self.assertEqual(code, 200)
            self.assertFalse(data["logged_in"])
            self.assertIn("settings/tokens/new",
                          data["token_create_url"])
            # bad proxy target is refused (token must not leak elsewhere)
            code, _ = post("/api/gh-proxy",
                           {"url": "https://evil.example/x"})
            self.assertEqual(code, 400)
            # logout is idempotent
            code, data = post("/api/auth/logout")
            self.assertTrue(data["ok"])
            # starred without login errors cleanly
            code, _ = post("/api/auth/starred")
            self.assertEqual(code, 400)
        finally:
            srv.shutdown()
            srv.server_close()

    def test_store_page_has_login_ui(self):
        from github_app_store.webui import render_html
        html = render_html(desktop=True)
        for token in ("loginGithub", "openLogin", "loginWithToken",
                      "myStarred", "myRepos", "starBtn", "authUser",
                      "/api/auth/login-token", "/api/gh-proxy",
                      "gas-gh-token"):
            self.assertIn(token, html)


if __name__ == "__main__":
    unittest.main()
