# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-f57d2a4b-86f2dc2a
"""在线更新：商店自身 + 商店里 16 个置顶软件的更新检查。

商店自身查本项目 Releases；置顶软件逐个查各自仓库的最新 Release，
和用户已下载版本对比（已下载版本由界面记录），有新版一键下载
对应系统的安装包到「下载」文件夹。

下载后自动安装到本地程序目录（Windows 为当前用户 Programs 目录，
无需管理员权限），创建桌面/开始菜单等快捷方式，并登记版本以便在
商店里打开、更新与卸载；只有真正的安装程序包（MSI/DMG/PKG/DEB/RPM
或带 setup/installer 字样的 exe）才交给系统安装向导。离线/失败时
只返回 error，绝不影响窗口打开。
"""
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tarfile
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

from . import __version__

REPO = "3141156041-create/github-app-store"
RELEASES_API = f"https://api.github.com/repos/{REPO}/releases/latest"
RELEASES_PAGE = f"https://github.com/{REPO}/releases/latest"
_UA = {"User-Agent": "github-app-store",
       "Accept": "application/vnd.github+json"}


def _fetch_json(url, timeout=12):
    headers = dict(_UA)
    if "api.github.com" in url:  # logged-in token raises the rate limit
        try:
            from . import auth
            token = auth.get_token()
        except Exception:
            token = None
        if token:
            headers["Authorization"] = "Bearer " + token
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _latest_tag_via_redirect(repo, timeout=12):
    """Latest release tag from github.com's /releases/latest redirect.

    This is the fix for "new version exists but no update shown": the
    REST API allows only 60 unauthenticated calls/hour, and checking 16
    pinned apps plus charts/search burned that budget, after which every
    check silently failed and the UI kept showing the old state. The web
    redirect is not counted against the API budget, so the update check
    keeps working without a login. Returns '' when unknown.
    """
    url = f"https://github.com/{repo}/releases/latest"
    req = urllib.request.Request(url, headers=_UA, method="HEAD")
    opener = urllib.request.build_opener(_NoRedirect)
    try:
        with opener.open(req, timeout=timeout) as resp:
            location = resp.headers.get("Location", "")
    except urllib.error.HTTPError as exc:
        location = exc.headers.get("Location", "") if exc.headers else ""
    except Exception:
        return ""
    match = re.search(r"/releases/tag/([^/?#]+)", location or "")
    if not match:
        return ""
    return urllib.parse.unquote(match.group(1)).lstrip("v")


def _candidate_asset(repo, tag, system=None):
    """Release asset guessed from our naming, verified to exist.

    Used only when the API is unavailable (rate limit); the download URL
    pattern is stable, and a HEAD request confirms the file is really
    there before we offer it.
    """
    system = system or platform.system()
    name = repo.split("/")[-1]
    if system == "Windows":
        candidates = [f"{name}-windows-setup.exe",
                      f"{name}-windows.exe", f"{name}-windows.zip"]
    elif system == "Darwin":
        candidates = [f"{name}-macos.zip", f"{name}-macos.dmg"]
    else:
        candidates = [f"{name}-linux", f"{name}-linux.tar.gz"]
    for candidate in candidates:
        url = (f"https://github.com/{repo}/releases/download/"
               f"v{tag}/{candidate}")
        req = urllib.request.Request(url, headers=_UA, method="HEAD")
        try:
            with urllib.request.urlopen(req, timeout=12) as resp:
                if resp.status < 400:
                    return {"name": candidate, "url": url}
        except Exception:
            continue
    return None


def parse_version(text):
    nums = re.findall(r"\d+", str(text or ""))
    return tuple(int(n) for n in nums[:3]) or (0,)


def is_newer(latest, current=__version__):
    a, b = parse_version(latest), parse_version(current)
    return a + (0,) * (3 - len(a)) > b + (0,) * (3 - len(b))


def pick_asset(assets, system=None):
    """Choose the download for this OS from release assets.

    Asset names look like ``github-app-store-windows-setup.exe`` /
    ``github-app-store-macos.zip`` / ``github-app-store-linux``; never hand
    another system's package to the user. On Windows a real installer
    (setup/installer) always beats a portable exe.
    """
    system = system or platform.system()
    names = [(a.get("name", ""), a.get("browser_download_url", ""))
             for a in assets or []]
    if system == "Windows":
        prefs = [lambda n: "windows" in n and n.endswith(".exe")
                 and ("setup" in n or "installer" in n),
                 lambda n: "windows" in n and n.endswith(".exe"),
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
        # API rate-limited/offline: the web redirect still tells us the
        # newest tag, so a new store version is never hidden.
        tag = _latest_tag_via_redirect(REPO, timeout=timeout)
        if not tag:
            result["error"] = str(exc)
            return result
        result["latest"] = tag
        result["url"] = f"https://github.com/{REPO}/releases/tag/v{tag}"
        result["asset"] = _candidate_asset(REPO, tag)
        result["update"] = is_newer(tag)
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
        if re.search(r"(^|[-_. ])(setup|installer|install)([-_. ]|$)", n):
            score += 3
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


def _safety_for(repo, release):
    from .safety import score_repo
    owner = repo.split("/")[0]
    return score_repo({"full_name": repo, "owner": {"login": owner}},
                      release, pinned=(owner == "3141156041-create"))


def check_app_update(repo, timeout=12):
    """Latest release of one app repo. Never raises.

    API first (asset list + safety signals); when the API is rate
    limited the web redirect still yields the newest tag and a verified
    download candidate, so updates never silently disappear.
    """
    result = {"repo": repo, "latest": "", "url": f"https://github.com/{repo}/releases",
              "asset": None, "error": ""}
    if not _REPO_RE.fullmatch(repo or "") or ".." in repo:
        result["error"] = "bad repo"
        return result
    try:
        data = _fetch_json(f"https://api.github.com/repos/{repo}/releases/latest",
                           timeout=timeout)
    except Exception as exc:
        tag = _latest_tag_via_redirect(repo, timeout=timeout)
        if not tag:
            result["error"] = str(exc)
            return result
        result["latest"] = tag
        result["url"] = f"https://github.com/{repo}/releases/tag/v{tag}"
        result["asset"] = _candidate_asset(repo, tag)
        assets = ([{"name": result["asset"]["name"]}]
                  if result["asset"] else [])
        result["safety"] = _safety_for(
            repo, {"tag_name": f"v{tag}", "assets": assets})
        return result
    result["latest"] = str(data.get("tag_name", "")).lstrip("v")
    result["url"] = data.get("html_url") or result["url"]
    result["asset"] = pick_app_asset(data.get("assets"))
    result["safety"] = _safety_for(repo, data)
    return result


def _check_app_latest_light(repo, timeout=12):
    """Newest tag only, via the web redirect (no API budget spent).

    The bulk check runs for every pinned/installed app on each launch;
    doing that through the REST API exhausted the 60/hour unauthenticated
    budget and updates stopped showing. Asset/safety detail is fetched
    on demand when the user actually downloads (check_app_update).
    """
    result = {"repo": repo, "latest": "",
              "url": f"https://github.com/{repo}/releases",
              "asset": None, "error": ""}
    if not _REPO_RE.fullmatch(repo or "") or ".." in repo:
        result["error"] = "bad repo"
        return result
    tag = _latest_tag_via_redirect(repo, timeout=timeout)
    if tag:
        result["latest"] = tag
        result["url"] = f"https://github.com/{repo}/releases/tag/v{tag}"
        # pinned apps keep their full score without asset detail; other
        # repos are re-audited with the real release at download time
        result["safety"] = _safety_for(
            repo, {"tag_name": f"v{tag}", "assets": []})
        return result
    return check_app_update(repo, timeout=timeout)


def check_app_updates(repos, timeout=12):
    """Latest releases for many repos, concurrently. Never raises."""
    from concurrent.futures import ThreadPoolExecutor
    repos = list(repos or [])
    if not repos:
        return []
    with ThreadPoolExecutor(max_workers=min(8, len(repos))) as pool:
        return list(pool.map(
            lambda r: _check_app_latest_light(r, timeout), repos))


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
def _state_dir():
    override = os.environ.get("GITHUB_APP_STORE_STATE_DIR")
    return Path(override) if override else Path.home() / ".github-app-store"


def _registry_path():
    return _state_dir() / "downloads.json"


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


def version_from_name(path):
    """Version embedded in a file/folder name, e.g. app-v1.2.3.exe."""
    match = re.search(r"v?(\d+\.\d+(?:\.\d+)?)",
                      Path(str(path or "")).name)
    return match.group(1) if match else ""


def _windows_uninstall_entries():
    """(display_name, version, install_location) from the Windows
    uninstall registry — how the store sees software that was installed
    on this computer outside the store. Empty elsewhere."""
    try:
        import winreg
    except ImportError:
        return []
    entries = []
    roots = [(winreg.HKEY_CURRENT_USER, ""),
             (winreg.HKEY_LOCAL_MACHINE, ""),
             (winreg.HKEY_LOCAL_MACHINE, r"\WOW6432Node")]
    for hive, extra in roots:
        base = (r"Software" + extra
                + r"\Microsoft\Windows\CurrentVersion\Uninstall")
        try:
            with winreg.OpenKey(hive, base) as key:
                count = winreg.QueryInfoKey(key)[0]
                for i in range(count):
                    try:
                        sub = winreg.EnumKey(key, i)
                        with winreg.OpenKey(key, sub) as entry:
                            def read(name):
                                try:
                                    return str(winreg.QueryValueEx(
                                        entry, name)[0] or "")
                                except OSError:
                                    return ""
                            entries.append((sub, read("DisplayName"),
                                            read("DisplayVersion"),
                                            read("InstallLocation")))
                    except OSError:
                        continue
        except OSError:
            continue
    return entries


def _system_version(app_id, names, entries):
    """Version of an app as installed on this computer, from the system
    uninstall list (matches our own registration key, the repo id, or
    any localized display name)."""
    wanted = {str(app_id).lower(),
              str(app_id).split("/")[-1].lower(),
              ("githubsoftwarestore-" + _safe_key(app_id)).lower()}
    wanted |= {str(n).strip().lower() for n in names if n}
    for sub, display, version, _loc in entries:
        if not version:
            continue
        if sub.lower() in wanted or display.strip().lower() in wanted:
            return version.lstrip("v")
    return ""


def _catalog_names():
    try:
        from .catalog_data import CATALOG
        return {a["id"]: list(a.get("name") or [])
                for a in CATALOG.get("apps", [])}
    except Exception:
        return {}


def _scan_install_root(app_id):
    """Installed copy under the store's programs folder even when the
    registry record was lost (older store versions, manual cleanup)."""
    folder = install_root() / _safe_key(app_id)
    if not folder.is_dir():
        return None
    main = _find_main_executable(folder, app_id, platform.system())
    if main is None:
        return None
    return {"path": str(main), "install_dir": str(folder),
            "version": version_from_name(main)}


def local_apps(app_ids):
    """Per-app local state with the best version we can determine.

    Version sources, in order: store install record, Windows uninstall
    registry (software installed on this computer by any route), store
    download record, version in the file name. Before this, an app
    installed from a manually downloaded exe had version "" and the
    update check could never flag it — "has a new version but the
    store shows no update".
    """
    names = _catalog_names()
    entries = _windows_uninstall_entries()
    downloads = _load_registry()
    out = {}

    def describe(app_id, rec, installed):
        path = (rec or {}).get("path", "")
        version = str((rec or {}).get("version") or "").lstrip("v")
        if not version:
            version = _system_version(
                app_id, names.get(app_id, [])
                + [(rec or {}).get("name", "")], entries)
        if not version:
            version = str((downloads.get(app_id) or {})
                          .get("version") or "").lstrip("v")
        if not version and path:
            version = version_from_name(path)
        mtime = 0
        try:
            if path:
                mtime = int(Path(path).stat().st_mtime)
        except OSError:
            pass
        return {"path": path, "installed": bool(installed),
                "version": version,
                "install_dir": (rec or {}).get("install_dir", ""),
                "mtime": mtime}

    for app_id in app_ids:
        rec = find_installed(app_id) or _scan_install_root(app_id)
        if rec:
            out[app_id] = describe(app_id, rec, True)
        else:
            path = find_local_app(app_id)
            out[app_id] = describe(
                app_id, {"path": path} if path else None, False)
    # online apps installed through the store are not in the pinned list
    for app_id, rec in installed_apps().items():
        if app_id not in out:
            out[app_id] = describe(app_id, rec, True)
    return out


def open_app(app_id):
    """Launch a downloaded app directly. Only files in Downloads whose
    name starts with the app id (or the registered path) are launched."""
    rec = find_installed(app_id)
    path = rec["path"] if rec else find_local_app(app_id)
    if not path:
        return {"ok": False, "error": "not downloaded"}
    p = Path(path)
    if p.suffix.lower() in (".exe", ".msi", ".appimage", ".dmg", ".pkg",
                            ".app") or os.access(p, os.X_OK):
        return {"ok": open_path(path), "path": path}
    # zip etc.: open the folder so the user can extract/run it
    return {"ok": open_path(str(p.parent)), "path": path, "folder": True}


# ---------- install to this computer ----------
# Downloaded portable packages used to just sit in Downloads and run from
# there. The store now installs them properly for the current user (no
# admin rights needed): files live in a per-app folder under the local
# programs directory, desktop / start-menu shortcuts point at the
# installed copy, and the store records version + location so the app can
# be opened, updated in place and uninstalled from the store. Real
# installer packages (MSI/DMG/PKG/DEB/RPM, setup*.exe) are handed to the
# system installer instead of being copied.
_INSTALLER_SUFFIXES = (".msi", ".dmg", ".pkg", ".deb", ".rpm")


def install_root(system=None):
    """Per-user programs folder the store installs apps into."""
    override = os.environ.get("GITHUB_APP_STORE_INSTALL_ROOT")
    if override:
        return Path(override)
    system = system or platform.system()
    if system == "Windows":
        base = os.environ.get("LOCALAPPDATA") or str(
            Path.home() / "AppData" / "Local")
        return Path(base) / "Programs" / "GitHubSoftwareStore"
    if system == "Darwin":
        return Path.home() / "Applications" / "GitHubSoftwareStore"
    return Path.home() / ".local" / "share" / "github-software-store" / "apps"


def _safe_key(app_id):
    key = re.sub(r"[^A-Za-z0-9_.-]+", "-", str(app_id or "")).strip(".-")
    return key or "app"


def _safe_display_name(name, fallback):
    cleaned = re.sub(r'[<>:"/\\|?*\x00-\x1f]', " ", str(name or ""))
    cleaned = re.sub(r"\s+", " ", cleaned).strip(" .")
    return cleaned[:80] or fallback


def _installed_registry_path():
    return _state_dir() / "installed.json"


def _load_installed():
    try:
        data = json.loads(_installed_registry_path().read_text(
            encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def _save_installed(reg):
    try:
        _installed_registry_path().parent.mkdir(parents=True, exist_ok=True)
        _installed_registry_path().write_text(
            json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")
    except OSError:
        pass


def find_installed(app_id):
    """Installed record for an app, or None if not installed / gone."""
    rec = _load_installed().get(str(app_id))
    if rec and rec.get("path") and Path(rec["path"]).exists():
        return rec
    return None


def installed_apps():
    return {app_id: rec for app_id, rec in _load_installed().items()
            if rec.get("path") and Path(rec["path"]).exists()}


def _is_installer_package(path):
    name = Path(path).name.lower()
    if name.endswith(_INSTALLER_SUFFIXES):
        return True
    return name.endswith(".exe") and bool(
        re.search(r"(^|[-_. ])(setup|installer|install)([-_. ]|$)", name))


def _extract_archive(package, dest):
    """Extract zip/tar into dest, refusing entries that escape dest."""
    dest = Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    root = dest.resolve()

    def safe_target(member_name):
        target = (dest / member_name).resolve()
        if target != root and root not in target.parents:
            raise ValueError(f"unsafe archive entry: {member_name}")
        return target

    if zipfile.is_zipfile(package):
        with zipfile.ZipFile(package) as zf:
            for info in zf.infolist():
                target = safe_target(info.filename)
                if info.is_dir():
                    target.mkdir(parents=True, exist_ok=True)
                    continue
                target.parent.mkdir(parents=True, exist_ok=True)
                with zf.open(info) as src, open(target, "wb") as out:
                    shutil.copyfileobj(src, out)
                mode = info.external_attr >> 16
                if mode:
                    try:
                        os.chmod(target, mode)
                    except OSError:
                        pass
        return True
    if tarfile.is_tarfile(package):
        with tarfile.open(package) as tf:
            for member in tf.getmembers():
                target = safe_target(member.name)
                if member.isdir():
                    target.mkdir(parents=True, exist_ok=True)
                elif member.isfile():
                    target.parent.mkdir(parents=True, exist_ok=True)
                    src = tf.extractfile(member)
                    if src is not None:
                        with src, open(target, "wb") as out:
                            shutil.copyfileobj(src, out)
                    try:
                        os.chmod(target, member.mode)
                    except OSError:
                        pass
        return True
    return False


def _find_main_executable(folder, app_id, system):
    """Best launchable file inside an extracted package."""
    folder = Path(folder)
    repo = str(app_id).split("/")[-1].lower()
    cands = []
    for path in folder.rglob("*"):
        if path.is_dir() and path.suffix == ".app":
            cands.append(path)
            continue
        if not path.is_file():
            continue
        name = path.name.lower()
        if re.search(r"uninstall|unins|helper|crash|update|setup", name):
            continue
        if system == "Windows" and not name.endswith(".exe"):
            continue
        if system != "Windows" and name.endswith(
                (".dll", ".so", ".dylib", ".txt", ".md", ".json")):
            continue
        if system != "Windows" and not (
                name.endswith(".appimage") or os.access(path, os.X_OK)
                or "." not in path.name):
            continue
        depth = len(path.relative_to(folder).parts)
        score = (0 if repo and repo in name else 1, depth,
                 -path.stat().st_size if path.is_file() else 0)
        cands.append((score, path))
    plain = [c[1] if isinstance(c, tuple) else c for c in cands]
    if not plain:
        return None
    scored = sorted((c for c in cands if isinstance(c, tuple)),
                    key=lambda c: c[0])
    if scored:
        return scored[0][1]
    return plain[0]


def _ps_quote(text):
    return "'" + str(text).replace("'", "''") + "'"


def _create_shortcuts(display_name, target, workdir, system):
    """Desktop + start-menu shortcuts (Windows), .desktop entry (Linux).
    Returns list of created shortcut paths; failures are non-fatal."""
    created = []
    if system == "Windows":
        desktop = Path(os.environ.get("USERPROFILE") or Path.home()) / "Desktop"
        start_menu = (Path(os.environ.get("APPDATA") or
                           Path.home() / "AppData" / "Roaming")
                      / "Microsoft" / "Windows" / "Start Menu" / "Programs")
        for folder in (desktop, start_menu):
            link = folder / f"{display_name}.lnk"
            script = (
                "$s=(New-Object -ComObject WScript.Shell)."
                f"CreateShortcut({_ps_quote(link)});"
                f"$s.TargetPath={_ps_quote(target)};"
                f"$s.WorkingDirectory={_ps_quote(workdir)};"
                f"$s.IconLocation={_ps_quote(str(target) + ',0')};"
                "$s.Save()")
            try:
                folder.mkdir(parents=True, exist_ok=True)
                subprocess.run(
                    ["powershell", "-NoProfile", "-NonInteractive",
                     "-Command", script],
                    check=True, timeout=30,
                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                if link.exists():
                    created.append(str(link))
            except Exception:
                pass
    elif system == "Linux":
        folder = Path.home() / ".local" / "share" / "applications"
        entry = folder / f"github-software-store-{_safe_key(display_name)}.desktop"
        try:
            folder.mkdir(parents=True, exist_ok=True)
            entry.write_text(
                "[Desktop Entry]\nType=Application\n"
                f"Name={display_name}\nExec=\"{target}\"\n"
                f"Path={workdir}\nTerminal=false\nCategories=Utility;\n",
                encoding="utf-8")
            os.chmod(entry, 0o755)
            created.append(str(entry))
        except OSError:
            pass
    return created


def _register_windows_uninstall(app_id, display_name, version, install_dir):
    """Add an entry to Windows Settings > Apps (current user only)."""
    try:
        import winreg
    except ImportError:
        return False
    if getattr(sys, "frozen", False):
        uninstall = f'"{sys.executable}" uninstall "{app_id}"'
    else:
        uninstall = (f'"{sys.executable}" -m github_app_store '
                     f'uninstall "{app_id}"')
    try:
        key_path = (r"Software\Microsoft\Windows\CurrentVersion"
                    r"\Uninstall\GitHubSoftwareStore-" + _safe_key(app_id))
        with winreg.CreateKey(winreg.HKEY_CURRENT_USER, key_path) as key:
            values = {
                "DisplayName": display_name,
                "DisplayVersion": str(version or ""),
                "Publisher": "GitHub Software Store",
                "InstallLocation": str(install_dir),
                "UninstallString": uninstall,
                "NoModify": 1, "NoRepair": 1,
            }
            for name, value in values.items():
                kind = winreg.REG_DWORD if isinstance(value, int) \
                    else winreg.REG_SZ
                winreg.SetValueEx(key, name, 0, kind, value)
        return True
    except OSError:
        return False


def _remove_windows_uninstall(app_id):
    try:
        import winreg
        winreg.DeleteKey(
            winreg.HKEY_CURRENT_USER,
            r"Software\Microsoft\Windows\CurrentVersion"
            r"\Uninstall\GitHubSoftwareStore-" + _safe_key(app_id))
        return True
    except Exception:
        return False


def install_package(app_id, display_name, package_path, version="",
                    system=None):
    """Install a downloaded package on this computer.

    Portable exe/binary/AppImage: copied into the per-app install folder.
    Zip/tar: extracted there and the main program located. Installer
    packages are opened with the system installer (``installer_launched``)
    because only they know where they put files. Returns a result dict;
    raises ValueError/OSError on failure so the UI can report honestly.
    """
    system = system or platform.system()
    package = Path(package_path)
    if not package.is_file():
        raise ValueError(f"package not found: {package_path}")
    if not version:
        version = version_from_name(package)
    display = _safe_display_name(display_name, _safe_key(app_id))
    if _is_installer_package(package):
        if not open_path(str(package)):
            raise OSError(f"could not open installer: {package.name}")
        return {"ok": True, "installed": False, "installer_launched": True,
                "path": str(package), "name": display,
                "version": str(version or "")}
    root = install_root(system)
    root.mkdir(parents=True, exist_ok=True)
    target_dir = root / _safe_key(app_id)
    staging = root / f".installing-{_safe_key(app_id)}"
    shutil.rmtree(staging, ignore_errors=True)
    staging.mkdir(parents=True)
    try:
        if _extract_archive(package, staging):
            main = _find_main_executable(staging, app_id, system)
            if main is None:
                raise ValueError("no launchable program inside package")
            rel_main = main.relative_to(staging)
        else:
            # single-file program (portable exe / binary / AppImage)
            dest_name = package.name
            shutil.copy2(package, staging / dest_name)
            rel_main = Path(dest_name)
        # swap staging into place (update replaces the old install)
        backup = root / f".old-{_safe_key(app_id)}"
        shutil.rmtree(backup, ignore_errors=True)
        if target_dir.exists():
            os.replace(target_dir, backup)
        try:
            os.replace(staging, target_dir)
        except OSError:
            if backup.exists() and not target_dir.exists():
                os.replace(backup, target_dir)
            raise
        shutil.rmtree(backup, ignore_errors=True)
    finally:
        shutil.rmtree(staging, ignore_errors=True)
    installed_path = target_dir / rel_main
    if system != "Windows" and installed_path.is_file():
        try:
            os.chmod(installed_path,
                     installed_path.stat().st_mode | 0o755)
        except OSError:
            pass
    shortcuts = _create_shortcuts(display, installed_path, target_dir,
                                  system)
    if system == "Windows":
        _register_windows_uninstall(app_id, display, version, target_dir)
    record = {"path": str(installed_path), "install_dir": str(target_dir),
              "name": display, "version": str(version or ""),
              "shortcuts": shortcuts, "package": str(package)}
    reg = _load_installed()
    reg[str(app_id)] = record
    _save_installed(reg)
    return {"ok": True, "installed": True, "installer_launched": False,
            **record}


def uninstall_app(app_id, system=None):
    """Remove a store-installed app: files, shortcuts, registry entry.
    Only folders the store itself created under install_root are removed."""
    system = system or platform.system()
    reg = _load_installed()
    record = reg.get(str(app_id))
    if not record:
        return {"ok": False, "error": "not installed"}
    root = install_root(system).resolve()
    install_dir = Path(record.get("install_dir") or "").resolve()
    if install_dir != root and root not in install_dir.parents:
        return {"ok": False, "error": "install folder outside store root"}
    shutil.rmtree(install_dir, ignore_errors=True)
    for shortcut in record.get("shortcuts") or []:
        try:
            Path(shortcut).unlink()
        except OSError:
            pass
    if system == "Windows":
        _remove_windows_uninstall(app_id)
    reg.pop(str(app_id), None)
    _save_installed(reg)
    return {"ok": True, "name": record.get("name", str(app_id))}


def download_and_install(repo, app_id, display_name, progress=None):
    """Download an app's newest package, then install it locally."""
    done = download_app_update(repo, progress=progress)
    register_download(app_id, done["path"], done.get("latest", ""))
    result = install_package(app_id, display_name, done["path"],
                             version=done.get("latest", ""))
    return {**done, **result}
