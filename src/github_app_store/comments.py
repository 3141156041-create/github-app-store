# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-f57d2a4b-86f2dc2a
"""App comments/reviews for every app in the store, auto-translated.

Storage is public and global without running our own server: each app
(pinned or any online ``owner/repo``) gets one issue in the store repo
titled ``[评论] owner/repo`` and the issue comments are the app reviews.
Reading needs no login; posting uses the user's own GitHub login token
(see auth.py) and the comment appears under their GitHub name. Nothing
is posted to the reviewed app's own repo, so online apps are never
spammed. A star rating rides as the first line of the comment body.

Whatever language a comment was written in, the UI shows it translated
into the current interface language (translate.py, batched + cached,
original kept on failure and always one tap away).
"""
import json
import re
import urllib.parse
import urllib.request

from . import auth, translate

STORE_REPO = "3141156041-create/github-app-store"
API = "https://api.github.com"
TITLE_PREFIX = "[评论] "
_REPO_RE = re.compile(r"^[\w.-]+/[\w.-]+$")
_STARS_RE = re.compile(r"^([★☆]{5})\s*\n+")


def issue_title(full_name):
    return TITLE_PREFIX + full_name.strip()


def _request(url, method="GET", body=None, opener=None, token=None):
    headers = auth.auth_headers(token)
    data = None
    if body is not None:
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers,
                                 method=method)
    with (opener or urllib.request.urlopen)(req, timeout=20) as resp:
        raw = resp.read().decode("utf-8", "replace")
        return json.loads(raw) if raw.strip() else {}


def find_issue(full_name, opener=None, token=None):
    """The store-repo issue holding this app's comments, or None."""
    if not _REPO_RE.fullmatch(full_name or ""):
        raise ValueError("bad repo")
    title = issue_title(full_name)
    # List (not search): new issues are visible immediately, no index lag.
    for page in (1, 2, 3):
        url = (f"{API}/repos/{STORE_REPO}/issues?state=all"
               f"&per_page=100&page={page}")
        items = _request(url, opener=opener, token=token)
        if not isinstance(items, list) or not items:
            return None
        for item in items:
            if item.get("title") == title and "pull_request" not in item:
                return item
        if len(items) < 100:
            return None
    return None


def parse_comment(item):
    """GitHub issue comment -> {author, avatar, rating, body, created}."""
    body = (item.get("body") or "").strip()
    rating = 0
    m = _STARS_RE.match(body)
    if m:
        rating = m.group(1).count("★")
        body = body[m.end():].strip()
    user = item.get("user") or {}
    return {"id": item.get("id"), "author": user.get("login", ""),
            "avatar_url": user.get("avatar_url", ""),
            "rating": rating, "body": body,
            "created_at": item.get("created_at", ""),
            "html_url": item.get("html_url", "")}


def list_comments(full_name, lang=None, opener=None, token=None):
    """Comments for an app; bodies translated into ``lang`` if given.

    Each entry keeps ``body`` (original) and gains ``body_translated``
    (== original when already in the language or translation fails).
    """
    issue = find_issue(full_name, opener=opener, token=token)
    if not issue:
        return {"issue": None, "comments": [], "average": 0, "count": 0}
    url = (f"{API}/repos/{STORE_REPO}/issues/{issue['number']}"
           "/comments?per_page=100")
    items = _request(url, opener=opener, token=token)
    comments = [parse_comment(i) for i in items if isinstance(i, dict)]
    if lang:
        bodies = [c["body"].replace("\n", " ") for c in comments]
        for comment, out in zip(
                comments, translate.translate_texts(bodies, lang, opener)):
            comment["body_translated"] = out
    rated = [c["rating"] for c in comments if c["rating"]]
    return {"issue": issue["number"], "comments": comments,
            "average": round(sum(rated) / len(rated), 1) if rated else 0,
            "count": len(comments)}


def format_body(text, rating=0):
    text = (text or "").strip()
    if not text:
        raise ValueError("empty comment")
    if len(text) > 2000:
        raise ValueError("comment too long")
    rating = max(0, min(5, int(rating or 0)))
    if rating:
        return "★" * rating + "☆" * (5 - rating) + "\n\n" + text
    return text


def post_comment(full_name, text, rating=0, opener=None, token=None):
    """Post a review as the logged-in user; creates the app's comment
    issue in the store repo on first use. Returns the parsed comment."""
    token = token or auth.get_token()
    if not token:
        raise ValueError("not logged in")
    body = format_body(text, rating)
    issue = find_issue(full_name, opener=opener, token=token)
    if not issue:
        issue = _request(
            f"{API}/repos/{STORE_REPO}/issues", method="POST",
            body={"title": issue_title(full_name),
                  "body": ("软件商店评论区 · Store reviews for "
                           f"`{full_name}`\n\n"
                           "每条评论是一条用户评价，商店界面会自动翻译成"
                           "阅读者的语言。Comments here are app reviews; "
                           "the store auto-translates them for readers.")},
            opener=opener, token=token)
    item = _request(
        f"{API}/repos/{STORE_REPO}/issues/{issue['number']}/comments",
        method="POST", body={"body": body}, opener=opener, token=token)
    return parse_comment(item)
