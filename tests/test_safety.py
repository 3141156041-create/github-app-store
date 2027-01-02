"""Download safety audit tests: scoring, verdicts, download gate."""
import datetime
import io
import json
import os
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from github_app_store import cli, safety, webui  # noqa: E402

TODAY = datetime.date(2027, 1, 2)
RELEASE = {"tag_name": "v1.0.0", "assets": [
    {"name": "app-windows.exe"},
    {"name": "app-windows.exe.sha256"}]}


def repo(**kw):
    base = {"full_name": "someone/app", "name": "app",
            "stargazers_count": 0, "license": None,
            "pushed_at": "2026-12-20", "created_at": "2026-12-25",
            "description": "a tool", "fork": False,
            "owner": {"login": "someone"}}
    base.update(kw)
    return base


class SafetyScoreTest(unittest.TestCase):
    def test_pinned_ours_is_safe(self):
        r = safety.score_repo({}, None, pinned=True, today=TODAY)
        self.assertGreaterEqual(r["score"], 90)
        self.assertEqual(r["level"], "safe")
        self.assertTrue(r["can_download"])

    def test_mature_popular_is_safe(self):
        r = safety.score_repo(
            repo(stargazers_count=50000, license={"spdx_id": "MIT"},
                 created_at="2020-01-01"), RELEASE, today=TODAY)
        self.assertEqual(r["score"], 100)
        self.assertEqual(r["level"], "safe")

    def test_new_unknown_no_license_no_release_is_risky(self):
        r = safety.score_repo(repo(), None, today=TODAY)
        self.assertEqual(r["level"], "risky")
        self.assertFalse(r["can_download"])

    def test_no_checksum_and_small_is_caution(self):
        r = safety.score_repo(
            repo(stargazers_count=20, license={"spdx_id": "MIT"},
                 created_at="2026-09-01"),
            {"tag_name": "v1", "assets": [{"name": "app.exe"}]},
            today=TODAY)
        self.assertEqual(r["level"], "caution")
        self.assertTrue(r["can_download"])

    def test_suspicious_keywords_blocked(self):
        r = safety.score_repo(
            repo(full_name="x/free-crack", description="keygen inside",
                 stargazers_count=99999, license={"spdx_id": "MIT"},
                 created_at="2020-01-01"), RELEASE, today=TODAY)
        self.assertTrue(r["blocked"])
        self.assertEqual(r["level"], "risky")
        self.assertLessEqual(r["score"], 30)

    def test_archived_capped_risky(self):
        r = safety.score_repo(
            repo(archived=True, stargazers_count=99999,
                 license={"spdx_id": "MIT"}, created_at="2020-01-01"),
            RELEASE, today=TODAY)
        self.assertEqual(r["level"], "risky")

    def test_risky_script_asset_capped(self):
        r = safety.score_repo(
            repo(stargazers_count=50000, license={"spdx_id": "MIT"},
                 created_at="2020-01-01"),
            {"tag_name": "v1", "assets": [{"name": "setup.bat"},
                                          {"name": "setup.bat.sha256"}]},
            today=TODAY)
        self.assertLessEqual(r["score"], 44)
        self.assertEqual(r["level"], "risky")

    def test_partial_list_score(self):
        mature = safety.score_repo(
            repo(stargazers_count=100000, license={"spdx_id": "MIT"},
                 created_at="2021-01-01"), partial=True, today=TODAY)
        self.assertEqual(mature["score"], 100)
        new = safety.score_repo(repo(), partial=True, today=TODAY)
        self.assertEqual(new["level"], "risky")
        self.assertIn("releasePending",
                      [c["key"] for c in new["checks"]])

    def test_checks_cover_all_signals(self):
        r = safety.score_repo(repo(), RELEASE, today=TODAY)
        keys = [c["key"] for c in r["checks"]]
        for key in ("popularity", "license", "maintenance", "age",
                    "release", "checksum", "description", "original"):
            self.assertIn(key, keys)


class SafetyCliTest(unittest.TestCase):
    def test_audit_pinned(self):
        out = io.StringIO()
        with redirect_stdout(out):
            rc = cli.main(["audit", "agent-guard"])
        self.assertEqual(rc, 0)
        self.assertIn("安全评分", out.getvalue())
        self.assertIn("可以下载", out.getvalue())

    def test_download_risky_blocked_without_force(self):
        risky = {"score": 20, "level": "risky", "blocked": True,
                 "can_download": False, "checks": [], "repo": "x/y"}
        err = io.StringIO()
        with mock.patch.object(cli, "audit_app", return_value=risky), \
                redirect_stdout(io.StringIO()), redirect_stderr(err):
            rc = cli.main(["download", "x/y"])
        self.assertEqual(rc, 3)
        self.assertIn("blocked", err.getvalue())

    def test_download_audit_failure_blocked(self):
        with mock.patch.object(cli, "audit_app",
                               side_effect=OSError("offline")), \
                redirect_stdout(io.StringIO()), \
                redirect_stderr(io.StringIO()):
            rc = cli.main(["download", "x/y"])
        self.assertEqual(rc, 3)

    def test_store_html_has_safety_ui(self):
        html = webui.render_html()
        for token in ("safetyScore", "safetyBadge", "safetyPanel",
                      "auditGate", "安全审核", "safetyConfirm",
                      "ckChecksum", "releasePending"):
            self.assertIn(token, html)


if __name__ == "__main__":
    unittest.main()
