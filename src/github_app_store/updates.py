# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-f57d2a4b-86f2dc2a
"""在线更新：商店自身 + 商店里 16 个置顶软件的更新检查。

商店自身查本项目 Releases；置顶软件逐个查各自仓库的最新 Release，
和用户已下载版本对比（已下载版本由界面记录），有新版一键下载
对应系统的安装包到「下载」文件夹。

有新版时一键下载对应系统的安装包到「下载」文件夹并打开所在文件夹
（不静默替换正在运行的程序，避免损坏）。离线/失败时只返回 error，
绝不抛异常、绝不影响窗口打开。
"""
import json
import os
import platform
import re
import subprocess
import urllib.request
from pathlib import Path

from . import __version__

REPO = "3141156041-create/github-app-store"
RELEASES_API = f"https://api.github.com/repos/{REPO}/releases/latest"
RELEASES_PAGE = f"https://github.com/{REPO}/releases/latest"
_UA = {"User-Agent": "github-app-store",
       "Accept": "application/vnd.github+json"}


def _fetch_json(url, timeout=12):
    req = urllib.request.Request(url, headers=_UA)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def parse_version(text):
    nums = re.findall(r"\d+", str(text or ""))
    return tuple(int(n) for n in nums[:3]) or (0,)


def is_newer(latest, current=__version__):
    a, b = parse_version(latest), parse_version(current)
    return a + (0,) * (3 - len(a)) > b + (0,) * (3 - len(b))


def pick_asset(assets, system=None):
    """Choose the download for this OS from release assets.

    Asset names look like ``github-app-store-windows.exe`` /
    ``github-app-store-macos.zip`` / ``github-app-store-linux``; never hand
    another system's package to the user.
    """
    system = system or platform.system()
    names = [(a.get("name", ""), a.get("browser_download_url", ""))
             for a in assets or []]
    if system == "Windows":
        prefs = [lambda n: "windows" in n and n.endswith(".exe"),
                 lambda n: n.endswith(".exe")]
        bad = ("macos", "linux")
    elif system == "Darwin":
        prefs = [lambda n: "macos" in n, lambda n: n.endswith(".zip")]
        bad = ("windows", "linux")
    else:
        prefs = [lambda n: "linux" in n]
        bad = ("windows", "macos")
    for pred in prefs:
        for name, url in names:
            low = name.lower()
            if url and not any(b in low for b in bad) and pred(low):
                return {"name": name, "url": url}
    return None


def check_software_update(timeout=12):
    """Latest release info vs this version. Never raises."""
    result = {"current": __version__, "latest": "", "update": False,
              "url": RELEASES_PAGE, "asset": None, "error": ""}
    try:
        data = _fetch_json(RELEASES_API, timeout=timeout)
    except Exception as exc:
        result["error"] = str(exc)
        return result
    result["latest"] = str(data.get("tag_name", "")).lstrip("v")
    result["url"] = data.get("html_url") or RELEASES_PAGE
    result["asset"] = pick_asset(data.get("assets"))
    result["update"] = bool(result["latest"]) and is_newer(result["latest"])
    return result


def downloads_dir():
    path = Path.home() / "Downloads"
    try:
        path.mkdir(parents=True, exist_ok=True)
    except OSError:
        return Path.home()
    return path


def _range_total(url):
    """(total_bytes, supports_range) via a 1-byte ranged GET; (0, False)
    when unknown. GitHub release assets are served with range support."""
    req = urllib.request.Request(
        url, headers={**_UA, "Range": "bytes=0-0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            if resp.status == 206:
                cr = resp.headers.get("Content-Range", "")
                total = int(cr.rsplit("/", 1)[-1]) if "/" in cr else 0
                return total, total > 0
            return int(resp.headers.get("Content-Length") or 0), False
    except Exception:
        return 0, False


def download_update(asset, progress=None, dest_dir=None, workers=8):
    """Download a package into Downloads, fast.

    Large files use parallel ranged connections (up to ``workers``),
    which is several times faster on slow links than one stream;
    servers without range support fall back to a single stream.
    Writes to ``<name>.part`` and renames on success, so a failed or
    interrupted download never leaves a corrupt installer behind.
    Returns the file path; the user runs it to replace the old version.
    """
    import threading
    from concurrent.futures import ThreadPoolExecutor
    name = os.path.basename(asset["name"])
    dest = Path(dest_dir or downloads_dir()) / name
    part = dest.with_name(dest.name + ".part")
    total, ranged = _range_total(asset["url"])
    done = [0]
    lock = threading.Lock()

    def bump(n):
        with lock:
            done[0] += n
            if progress and total:
                progress(min(99, int(done[0] * 100 / total)))

    if ranged and total >= 4 * 1024 * 1024 and workers > 1:
        seg = (total + workers - 1) // workers
        ranges = [(i * seg, min(total, (i + 1) * seg) - 1)
                  for i in range(workers) if i * seg < total]
        with open(part, "wb") as f:
            f.truncate(total)

        def fetch(start_end):
            start, end = start_end
            req = urllib.request.Request(
                asset["url"],
                headers={**_UA, "Range": f"bytes={start}-{end}"})
            with urllib.request.urlopen(req, timeout=120) as resp, \
                    open(part, "r+b") as f:
                f.seek(start)
                while True:
                    chunk = resp.read(1024 * 1024)
                    if not chunk:
                        break
                    f.write(chunk)
                    bump(len(chunk))

        with ThreadPoolExecutor(max_workers=len(ranges)) as pool:
            list(pool.map(fetch, ranges))
    else:
        req = urllib.request.Request(asset["url"], headers=_UA)
        with urllib.request.urlopen(req, timeout=120) as resp, \
                open(part, "wb") as f:
            if not total:
                total = int(resp.headers.get("Content-Length") or 0)
            while True:
                chunk = resp.read(1024 * 1024)
                if not chunk:
                    break
                f.write(chunk)
                bump(len(chunk))
    if total and part.stat().st_size != total:
        raise RuntimeError("download incomplete: "
                           f"{part.stat().st_size}/{total} bytes")
    os.replace(part, dest)
    if progress:
        progress(100)
    return str(dest)


def open_path(path):
    """Open a downloaded file / folder with the OS default handler."""
    try:
        if os.name == "nt":
            os.startfile(path)  # noqa: S606 - user-confirmed download
        elif platform.system() == "Darwin":
            subprocess.Popen(["open", path], stdin=subprocess.DEVNULL)
        else:
            subprocess.Popen(["xdg-open", path], stdin=subprocess.DEVNULL)
        return True
    except Exception:
        return False


# ---------- pinned apps update check ----------
_REPO_RE = re.compile(r"^[\w][\w.-]*/[\w][\w.-]*$")


def _asset_score(name, system):
    n = name.lower()
    if re.search(r"sha256|sha512|checksum|\.sig$|\.asc$|sbom|source", n):
        return -1
    score = 0
    if system == "Windows":
        if re.search(r"darwin|macos|linux|android", n):
            return -1
        if re.search(r"windows|win32|win64|[-_]win[-_.]", n):
            score += 4
        if n.endswith((".exe", ".msi")):
            score += 5
    elif system == "Darwin":
        if re.search(r"windows|win32|win64|linux|android", n):
            return -1
        if re.search(r"darwin|macos|[-_]mac[-_.]", n):
            score += 4
        if n.endswith((".dmg", ".pkg")):
            score += 5
    else:
        if re.search(r"windows|win32|win64|darwin|macos|android", n):
            return -1
        if "linux" in n:
            score += 4
        if n.endswith((".appimage", ".deb", ".rpm")):
            score += 5
    if re.search(r"x86_64|amd64|x64|universal", n):
        score += 1
    if n.endswith((".zip", ".tar.gz", ".tgz")):
        score += 1
    return score


def pick_app_asset(assets, system=None):
    """Best installer for this OS from any app's release assets."""
    system = system or platform.system()
    best, best_score = None, 0
    for a in assets or []:
        name, url = a.get("name", ""), a.get("browser_download_url", "")
        if not url:
            continue
        score = _asset_score(name, system)
        if score > best_score:
            best, best_score = {"name": name, "url": url}, score
    return best


def check_app_update(repo, timeout=12):
    """Latest release of one app repo. Never raises."""
    result = {"repo": repo, "latest": "", "url": f"https://github.com/{repo}/releases",
              "asset": None, "error": ""}
    if not _REPO_RE.fullmatch(repo or "") or ".." in repo:
        result["error"] = "bad repo"
        return result
    try:
        data = _fetch_json(f"https://api.github.com/repos/{repo}/releases/latest",
                           timeout=timeout)
    except Exception as exc:
        result["error"] = str(exc)
        return result
    result["latest"] = str(data.get("tag_name", "")).lstrip("v")
    result["url"] = data.get("html_url") or result["url"]
    result["asset"] = pick_app_asset(data.get("assets"))
    from .safety import score_repo
    owner = repo.split("/")[0]
    result["safety"] = score_repo(
        {"full_name": repo, "owner": {"login": owner}}, data,
        pinned=(owner == "3141156041-create"))
    return result


def check_app_updates(repos, timeout=12):
    """Latest releases for many repos, concurrently. Never raises."""
    from concurrent.futures import ThreadPoolExecutor
    repos = list(repos or [])
    if not repos:
        return []
    with ThreadPoolExecutor(max_workers=min(8, len(repos))) as pool:
        return list(pool.map(lambda r: check_app_update(r, timeout), repos))


def download_app_update(repo, dest_dir=None, progress=None):
    """Download one app's newest installer into Downloads.

    Returns {path, latest, name}; raises on failure so the UI can report.
    Never overwrites a running program in place: the user runs the
    downloaded package to update.
    """
    info = check_app_update(repo)
    if info["error"]:
        raise RuntimeError(info["error"])
    if not info["asset"]:
        raise RuntimeError("no asset for this system")
    path = download_update(info["asset"], dest_dir=dest_dir,
                           progress=progress)
    return {"path": path, "latest": info["latest"],
            "name": info["asset"]["name"], "repo": repo}


# ---------- downloaded apps: open / update ----------
def _registry_path():
    return Path.home() / ".github-app-store" / "downloads.json"


def _load_registry():
    try:
        return json.loads(_registry_path().read_text(encoding="utf-8"))
    except Exception:
        return {}


def register_download(app_id, path, version=""):
    reg = _load_registry()
    reg[app_id] = {"path": str(path), "version": str(version or "")}
    try:
        _registry_path().parent.mkdir(parents=True, exist_ok=True)
        _registry_path().write_text(json.dumps(reg, ensure_ascii=False),
                                    encoding="utf-8")
    except OSError:
        pass
    return reg[app_id]


def find_local_app(app_id):
    """Downloaded file for an app: registry first, else scan Downloads
    for '<app>-windows.exe' style names (covers downloads made before
    the registry existed). Returns path or ''."""
    reg = _load_registry().get(app_id) or {}
    if reg.get("path") and Path(reg["path"]).is_file():
        return reg["path"]
    folder = downloads_dir()
    try:
        cands = [p for p in folder.iterdir()
                 if p.is_file() and p.name.lower().startswith(app_id.lower())
                 and not p.name.endswith((".part", ".sha256"))]
    except OSError:
        return ""
    if not cands:
        return ""
    cands.sort(key=lambda p: p.stat().st_mtime, reverse=True)
    return str(cands[0])


def local_apps(app_ids):
    return {i: {"path": find_local_app(i)} for i in app_ids}


def open_app(app_id):
    """Launch a downloaded app directly. Only files in Downloads whose
    name starts with the app id (or the registered path) are launched."""
    path = find_local_app(app_id)
    if not path:
        return {"ok": False, "error": "not downloaded"}
    p = Path(path)
    if p.suffix.lower() in (".exe", ".msi", ".appimage", ".dmg", ".pkg") \
            or os.access(p, os.X_OK):
        return {"ok": open_path(path), "path": path}
    # zip etc.: open the folder so the user can extract/run it
    return {"ok": open_path(str(p.parent)), "path": path, "folder": True}
