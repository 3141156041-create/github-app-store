# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-f57d2a4b-86f2dc2a
"""GitHub account login for the store (no password, ever).

Two ways in, both end with a token stored only on this computer
(``auth.json``, owner-only permissions) and sent only to api.github.com:

1. Personal access token: the user creates one on github.com (the store
   links to the pre-filled creation page) and pastes it here. We validate
   it against ``GET /user`` before saving anything.
2. OAuth device flow: when an OAuth app client id is configured
   (``GITHUB_APP_STORE_CLIENT_ID``), the user types a short code at
   github.com/login/device and approves there. No client secret needed.

Logged in, the GitHub API limit jumps (search ~10/min -> ~30/min, core
60/hour -> 5000/hour) and the store can show the user's starred repos
and own repos, and star/unstar from a detail page. Logout deletes the
stored token. The token is never returned to the store page.
"""
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://api.github.com"
DEVICE_CODE_URL = "https://github.com/login/device/code"
ACCESS_TOKEN_URL = "https://github.com/login/oauth/access_token"
# read:user = profile; public_repo = star/unstar public repos.
SCOPES = "read:user public_repo"
TOKEN_CREATE_URL = ("https://github.com/settings/tokens/new?scopes="
                    "read:user,public_repo&description="
                    "GitHub%20Software%20Store")
_UA = {"User-Agent": "github-app-store",
       "Accept": "application/vnd.github+json"}


def config_dir():
    override = os.environ.get("GITHUB_APP_STORE_HOME")
    if override:
        return Path(override).expanduser()
    if sys.platform.startswith("win"):
        base = os.environ.get("APPDATA") or str(Path.home())
        return Path(base) / "GitHubSoftwareStore"
    return Path.home() / ".config" / "github-app-store"


def _auth_path():
    return config_dir() / "auth.json"


def client_id():
    """OAuth app client id for the device flow, if one is configured."""
    return (os.environ.get("GITHUB_APP_STORE_CLIENT_ID") or "").strip()


def load_auth():
    """Stored {token, user, source, saved_at} or None."""
    try:
        data = json.loads(_auth_path().read_text(encoding="utf-8"))
    except Exception:
        return None
    if not isinstance(data, dict) or not data.get("token"):
        return None
    return data


def save_auth(token, user, source="token"):
    path = _auth_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps({"token": token, "user": user, "source": source,
                          "saved_at": int(time.time())},
                         ensure_ascii=False)
    # Owner-only file: the token is a credential.
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    try:
        os.write(fd, payload.encode("utf-8"))
    finally:
        os.close(fd)
    try:
        os.chmod(path, 0o600)
    except OSError:
        pass
    return load_auth()


def clear_auth():
    try:
        _auth_path().unlink()
    except OSError:
        pass


def get_token():
    """Env var wins (CI/power users), else the stored login token."""
    env = (os.environ.get("GITHUB_TOKEN") or "").strip()
    if env:
        return env
    data = load_auth()
    return data["token"] if data else None


def auth_headers(token=None):
    token = token or get_token()
    headers = dict(_UA)
    if token:
        headers["Authorization"] = "Bearer " + token
    return headers


def current_user():
    """Profile of the stored login (no network), or None."""
    data = load_auth()
    return data.get("user") if data else None


def _request(url, token=None, data=None, opener=None, method=None):
    headers = auth_headers(token) if token else dict(_UA)
    if "/login/" in url:  # OAuth endpoints want plain JSON
        headers["Accept"] = "application/json"
    body = None
    if data is not None:
        body = urllib.parse.urlencode(data).encode("utf-8")
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    req = urllib.request.Request(url, data=body, headers=headers,
                                 method=method)
    with (opener or urllib.request.urlopen)(req, timeout=20) as resp:
        raw = resp.read().decode("utf-8", "replace")
        return resp.status, (json.loads(raw) if raw.strip() else {})


def _profile(data):
    return {"login": data.get("login", ""), "name": data.get("name") or "",
            "avatar_url": data.get("avatar_url", ""),
            "html_url": data.get("html_url", ""),
            "public_repos": data.get("public_repos", 0),
            "followers": data.get("followers", 0)}


def validate_token(token, opener=None):
    """Return the profile for a token; raise ValueError if rejected."""
    token = (token or "").strip()
    if not token:
        raise ValueError("empty token")
    try:
        _status, data = _request(API + "/user", token=token, opener=opener)
    except urllib.error.HTTPError as exc:
        if exc.code in (401, 403):
            raise ValueError("token rejected by GitHub") from exc
        raise
    if not data.get("login"):
        raise ValueError("token rejected by GitHub")
    return _profile(data)


def login_with_token(token, opener=None):
    """Validate a pasted token, store it locally, return the profile."""
    token = (token or "").strip()
    user = validate_token(token, opener=opener)
    save_auth(token, user, source="token")
    return user


# ---- OAuth device flow (needs a configured OAuth app client id) ----
def start_device_flow(cid=None, opener=None):
    cid = (cid or client_id()).strip()
    if not cid:
        raise ValueError("device login not configured")
    _status, data = _request(DEVICE_CODE_URL, opener=opener,
                             data={"client_id": cid, "scope": SCOPES})
    if not data.get("device_code"):
        raise ValueError(data.get("error_description")
                         or "device flow failed to start")
    return {"device_code": data["device_code"],
            "user_code": data.get("user_code", ""),
            "verification_uri": data.get("verification_uri",
                                         "https://github.com/login/device"),
            "expires_in": data.get("expires_in", 900),
            "interval": data.get("interval", 5)}


def poll_device_flow(device_code, cid=None, opener=None):
    """One poll. Returns (state, user_or_None, interval).

    state: "pending" (keep waiting), "slow_down", "done" (logged in,
    token stored), "expired", "denied", "error".
    """
    cid = (cid or client_id()).strip()
    if not cid:
        raise ValueError("device login not configured")
    try:
        _status, data = _request(
            ACCESS_TOKEN_URL, opener=opener,
            data={"client_id": cid, "device_code": device_code,
                  "grant_type": "urn:ietf:params:oauth:grant-type:device_code"})
    except urllib.error.HTTPError as exc:
        try:
            data = json.loads(exc.read().decode("utf-8", "replace"))
        except Exception:
            return "error", None, 5
    if data.get("access_token"):
        user = validate_token(data["access_token"], opener=opener)
        save_auth(data["access_token"], user, source="device")
        return "done", user, 0
    error = data.get("error", "")
    if error == "authorization_pending":
        return "pending", None, 5
    if error == "slow_down":
        return "slow_down", None, int(data.get("interval") or 10)
    if error == "expired_token":
        return "expired", None, 0
    if error == "access_denied":
        return "denied", None, 0
    return "error", None, 5


# ---- logged-in data ----
def _get_list(path, opener=None):
    token = get_token()
    if not token:
        raise ValueError("not logged in")
    _status, data = _request(API + path, token=token, opener=opener)
    return data if isinstance(data, list) else []


def starred_repos(opener=None):
    return _get_list("/user/starred?per_page=100&sort=updated",
                     opener=opener)


def my_repos(opener=None):
    return _get_list("/user/repos?per_page=100&sort=updated&type=owner",
                     opener=opener)


def is_starred(full_name, opener=None):
    token = get_token()
    if not token:
        return False
    try:
        status, _data = _request(f"{API}/user/starred/{full_name}",
                                 token=token, opener=opener)
        return status == 204
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return False
        raise


def set_star(full_name, star=True, opener=None):
    token = get_token()
    if not token:
        raise ValueError("not logged in")
    status, _data = _request(f"{API}/user/starred/{full_name}",
                             token=token, opener=opener,
                             method="PUT" if star else "DELETE")
    return status in (204, 200)


def status():
    """Login state for the UI. Never includes the token."""
    user = current_user()
    return {"logged_in": bool(user), "user": user,
            "device_available": bool(client_id()),
            "token_create_url": TOKEN_CREATE_URL}
