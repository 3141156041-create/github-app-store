# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-f57d2a4b-86f2dc2a
"""GitHub 软件商店 图形界面：深色科技风 + 玻璃拟态商店窗口。

双击 exe 打开窗口；带参数运行时仍走命令行（见 pack_entry.py）。
视觉：深空蓝底、玻璃卡片（多层阴影/高光边）、渐变图标与榜单横幅、
发光点缀、骨架屏加载、下载进度。启动只读本地目录、不联网，
搜索/榜单/下载在后台线程跑，异常弹窗+写日志，窗口不闪退。
"""
from __future__ import annotations

import contextlib
import io
import queue
import sys
import threading
import time
import webbrowser
from pathlib import Path

from .cli import main as _cli_main

TITLE = 'GitHub 软件商店'
SUBTITLE = '搜全 GitHub 软件、看榜单与代码、一键下载适合本机系统的最新版；我们的 15 个软件置顶。下载到 Downloads 文件夹。'
FIELDS = [{'key': 'query', 'label': '搜索关键词', 'hint': '如 yt-dlp、ai chat'}, {'key': 'app', 'label': '软件名 / owner/repo', 'default': 'agent-guard', 'hint': '置顶软件名或 owner/repo'}, {'key': 'chart', 'label': '榜单', 'kind': 'combo', 'choices': ['top', 'ai', 'security', 'productivity', 'system', 'dev', 'game', 'media', 'rising'], 'default': 'top'}, {'key': 'code_path', 'label': '代码路径（可空）', 'hint': '如 README.md、src'}]
ACTIONS = [('pinned', '📌 我们的软件', False), ('charts', '🏆 榜单列表', False), ('chart', '看榜单', False), ('search', '🔍 搜索全 GitHub', False), ('show', '软件详情', False), ('code', '看代码', False), ('download', '⬇️ 一键下载最新版', True), ('online', '🌐 打开在线商店', False)]  # (id, 按钮文字, 是否需确认)
SPECIAL_URLS = {'online': 'https://3141156041-create.github.io/github-app-store/'}
LANGS = ["zh-CN", "en", "ja", "ko", "es", "fr", "de", "pt", "ru", "ar"]


def _need(values, key, label):
    value = str(values.get(key) or "").strip()
    if not value:
        raise ValueError(f"请先填写：{label}")
    return value


def build_argv(action, values, lang):
    base = ["--lang", lang]
    if action == "pinned":
        return base + ["list"]
    if action == "charts":
        return base + ["charts"]
    if action == "chart":
        return base + ["search", "--chart", values.get("chart") or "top", "--limit", "30"]
    if action == "search":
        return base + ["search", _need(values, "query", "搜索关键词"), "--limit", "30"]
    app = _need(values, "app", "软件名 / owner/repo")
    if action == "show":
        return base + ["show", app]
    if action == "code":
        argv = base + ["code", app]
        if str(values.get("code_path") or "").strip():
            argv.append(str(values["code_path"]).strip())
        return argv
    if action == "download":
        return base + ["install", app]
    raise ValueError(f"未知操作：{action}")


def run_cli(argv):
    """在窗口内运行原命令行逻辑，返回 (退出码, 输出文本)。"""
    out, err = io.StringIO(), io.StringIO()
    code = 0
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            old_stdin = sys.stdin
            sys.stdin = io.StringIO("")
            try:
                code = _cli_main(list(argv)) or 0
            finally:
                sys.stdin = old_stdin
    except SystemExit as exc:  # argparse --help / 错误退出
        code = exc.code if isinstance(exc.code, int) else 0
    except Exception as exc:  # 窗口里显示错误，不闪退
        err.write(f"\n错误：{type(exc).__name__}: {exc}\n")
        code = 1
    text = out.getvalue()
    if err.getvalue():
        text += ("\n" if text and not text.endswith("\n") else "") + err.getvalue()
    return code, text


# ---------------- 卡片数据 ----------------
from .cli import (app_desc as _app_desc, app_feat as _app_feat,
                  app_name as _app_name, apps as _pinned_apps,
                  tagline as _tagline)

# 深色科技风调色板
BG = "#060913"          # 深空底
BG2 = "#0a101f"         # 侧边栏
GLASS = "#111a2e"       # 玻璃卡面
GLASS_HI = "#16223c"    # 玻璃高光面
BORDER = "#263453"      # 玻璃描边
BORDER_HI = "#3d5a8f"
TEXT = "#f4f7ff"
MUTED = "#9fb0cf"
FAINT = "#64769c"
ACCENT = "#38bdf8"
VIOLET = "#818cf8"
MAGENTA = "#e879f9"
GOLD = "#fbbf24"

NAV = [("discover", "发现", "◎"), ("charts", "榜单", "♛"),
       ("security", "安全防护", "⛨"), ("ai", "AI 工具", "✦"),
       ("productivity", "效率生活", "⚡"), ("system", "系统工具", "⌘"),
       ("online", "在线商店", "↗")]
CHART_LABELS = [("top", "热门总榜"), ("ai", "AI"), ("security", "安全"),
                ("productivity", "效率"), ("system", "系统命令行"),
                ("dev", "开发工具"), ("game", "游戏"), ("media", "影音"),
                ("rising", "近30天新星")]
CAT_LABELS = {"security": "安全防护", "ai": "AI 工具",
              "productivity": "效率生活", "system": "系统工具"}
# 每个分区/榜单的横幅主题：(渐变起, 渐变止, 眉题, 大标题, 副标题)
BANNERS = {
    "discover": ("#312e81", "#0369a1", "DISCOVER · 精选推荐",
                 "发现好软件", "我们的 15 个工具置顶 · 全 GitHub 数百万开源软件，一搜即达"),
    "charts": ("#713f12", "#9a3412", "CHARTS · 实时榜单",
               "GitHub 榜单", "按星标实时排名 · 看看全世界开发者都在用什么"),
    "security": ("#134e4a", "#155e75", "SECURITY · 安全防护",
                 "先体检，再安装", "审计、拦截、脱敏、撤销——给 AI 工具上保险"),
    "ai": ("#4c1d95", "#9d174d", "AI TOOLS · AI 工具",
           "AI 工具专区", "本地大模型、AI 钱包——把 AI 用得明白、花得清楚"),
    "productivity": ("#7c2d12", "#a16207", "PRODUCTIVITY · 效率生活",
                     "效率生活", "第二大脑与防骗助手，日常小事快人一步"),
    "system": ("#1e293b", "#155e75", "SYSTEM · 系统工具",
               "系统工具", "兼容适配、硬件检测——折腾之前先摸清底细"),
    "search": ("#0c4a6e", "#4c1d95", "SEARCH · 全 GitHub",
               "搜索结果", "点卡片看详情与代码 · 点「获取」下载适合本机系统的最新版"),
}
CHART_BANNERS = {
    "top": ("#713f12", "#b45309"), "ai": ("#4c1d95", "#9d174d"),
    "security": ("#134e4a", "#0f766e"), "productivity": ("#7c2d12", "#c2410c"),
    "system": ("#164e63", "#155e75"), "dev": ("#1e3a8a", "#0369a1"),
    "game": ("#581c87", "#be185d"), "media": ("#831843", "#9a3412"),
    "rising": ("#14532d", "#0f766e"),
}
_PALETTE = ["#7c5cff", "#0ea5e9", "#22c55e", "#f59e0b", "#f43f5e",
            "#06b6d4", "#a855f7", "#eab308", "#38bdf8"]
# 置顶软件图标符号（几何/字母徽章，跨平台字体可渲染）
SYMBOLS = {"agent-skill-auditor": "◈", "agent-guard": "⛨",
           "agent-undo": "↩", "ai-privacy-scrub": "◐",
           "ai-wallet-guard": "▣", "local-llm-helper": "⬡",
           "memory-vault": "▦", "ai-anti-scam": "⚠",
           "hackintosh-helper": "⌘"}


def format_count(n):
    n = int(n or 0)
    if n >= 100000:
        return f"{n / 10000:.0f}万"
    if n >= 10000:
        return f"{n / 10000:.1f}万"
    if n >= 1000:
        return f"{n / 1000:.1f}k"
    return str(n)


def truncate(text, limit):
    text = " ".join(str(text or "").split())
    return text if len(text) <= limit else text[:limit - 1] + "…"


def pinned_cards(lang="zh-CN", category=None):
    """本地置顶软件 -> 统一卡片数据（不联网，启动即显示）。"""
    cards = []
    for a in _pinned_apps():
        if category and a["cat"] != category:
            continue
        cards.append({
            "id": a["id"], "name": _app_name(a, lang), "glyph": a.get("glyph", "App"),
            "symbol": SYMBOLS.get(a["id"], "✦"),
            "color": a.get("color", ACCENT), "tagline": _tagline(a, lang),
            "desc": _app_desc(a, lang),
            "features": _app_feat(a, lang),
            "cat": a["cat"], "repo": a["repo"], "releases": a["releases"],
            "meta": "3141156041-create 出品", "pinned": True, "rank": None})
    return cards


def card_from_repo(r, rank=None, desc=None, name=None):
    """GitHub Search API 仓库 -> 统一卡片数据（name/desc 为已翻译名称/简介）。"""
    full_name = r.get("full_name", "?")
    from .translate import repo_display_name
    shown_name = name or repo_display_name(r) or full_name
    lic = (r.get("license") or {}).get("spdx_id") or ""
    meta = " · ".join(x for x in [full_name if shown_name != full_name else "",
                                   f"★ {format_count(r.get('stargazers_count'))}",
                                   f"⑂ {format_count(r.get('forks_count'))}",
                                   r.get("language") or "", lic] if x)
    return {"id": full_name, "name": shown_name, "original_name": full_name,
            "glyph": "".join(w[0].upper() for w in full_name.split("/")[-1]
                             .replace("-", " ").replace("_", " ").split()[:2]) or "App",
            "symbol": "✦",
            "color": _PALETTE[abs(hash(full_name)) % len(_PALETTE)],
            "tagline": desc or r.get("description") or "（暂无简介）",
            "desc": desc or r.get("description") or "（暂无简介）",
            "features": (["话题：" + ", ".join(r["topics"])] if r.get("topics") else []),
            "cat": "", "repo": r.get("html_url", ""),
            "releases": (r.get("html_url", "") + "/releases"),
            "meta": meta, "pinned": False, "rank": rank,
            "stars": r.get("stargazers_count", 0)}


# ---------------- 绘图原语（渐变 / 玻璃 / 阴影 / 图标）----------------
def _rgb(hex_color):
    h = hex_color.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def mix(c1, c2, t):
    """两色线性混合，t=0 取 c1，t=1 取 c2。"""
    a, b = _rgb(c1), _rgb(c2)
    return "#%02x%02x%02x" % tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


def _round_rect(cv, x1, y1, x2, y2, r, **kw):
    r = max(0, min(r, (x2 - x1) / 2, (y2 - y1) / 2))
    pts = [x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r, x2, y2 - r, x2, y2,
           x2 - r, y2, x1 + r, y2, x1, y2, x1, y2 - r, x1, y1 + r, x1, y1]
    return cv.create_polygon(pts, smooth=True, **kw)


def _gradient(cv, x1, y1, x2, y2, r, c1, c2, diagonal=True, step=3):
    """圆角矩形内斜向渐变：逐列竖线 + 圆角裁剪近似。"""
    import math
    w, h = x2 - x1, y2 - y1
    for i in range(0, int(w) + step, step):
        x = x1 + i
        t = i / max(w, 1)
        if diagonal:
            t = t * 0.72 + 0.14
        # 圆角处上下内缩
        inset = 0
        for cx in (x1 + r, x2 - r):
            d = abs(x - cx)
            if d < r:
                inset = max(inset, r - math.sqrt(max(r * r - d * d, 0)))
        if x < x1 + r or x > x2 - r:
            pass
        else:
            inset = 0
        cv.create_line(x, y1 + inset, x, y2 - inset,
                       fill=mix(c1, c2, min(max(t, 0), 1)), width=step + 1)
    _round_rect(cv, x1, y1, x2, y2, r, outline="", fill="")


def ease_out(t):
    """丝滑减速曲线（入场/翻页/滚动共用）。"""
    t = min(max(t, 0.0), 1.0)
    return 1 - (1 - t) ** 3


def _fade(color, alpha):
    """把颜色向背景淡出，模拟透明度（Tk 无 alpha 通道）。"""
    return mix(BG, color, min(max(alpha, 0.0), 1.0))


def _glass(cv, x1, y1, x2, y2, r=18, hover=False, glow=None, alpha=1.0,
           sheen=None):
    """毛玻璃面板：外发光/投影 + 磨砂面（噪点+内高光）+ 斜面流光 + 描边。"""
    if glow:
        for i, t in ((7, 0.16), (4, 0.24)):
            _round_rect(cv, x1 - i, y1 - i + 3, x2 + i, y2 + i + 3, r + i,
                        fill=mix(BG, glow, t), outline="")
    for dy, t in ((6, 0.55), (3, 0.75)):  # 投影
        _round_rect(cv, x1 + 1, y1 + dy, x2 - 1, y2 + dy, r,
                    fill=mix(BG, "#000000", t), outline="")
    face = GLASS_HI if hover else GLASS
    _round_rect(cv, x1, y1, x2, y2, r, fill=_fade(face, alpha),
                outline=_fade(BORDER_HI if hover else BORDER, alpha), width=1)
    # 磨砂噪点：确定性伪随机微粒，营造毛玻璃颗粒感
    seed = int(x1 * 7 + y1 * 13 + (x2 - x1))
    for i in range(46):
        seed = (seed * 1103515245 + 12345) % (2 ** 31)
        px = x1 + 8 + seed % max(int(x2 - x1 - 16), 1)
        seed = (seed * 1103515245 + 12345) % (2 ** 31)
        py = y1 + 6 + seed % max(int(y2 - y1 - 12), 1)
        cv.create_oval(px, py, px + 1.6, py + 1.6,
                       fill=_fade(mix(face, "#ffffff", 0.16), alpha), outline="")
    # 内层玻璃边（双层描边 = 厚度感）
    _round_rect(cv, x1 + 1.5, y1 + 1.5, x2 - 1.5, y2 - 1.5, max(r - 2, 4),
                outline=_fade(mix(face, "#ffffff", 0.10), alpha), fill="")
    # 斜面流光（hover 时扫过，sheen=0..1 为扫光位置）
    if sheen is not None:
        sx = x1 - 70 + sheen * ((x2 - x1) + 140)
        cv.create_polygon(sx, y2 - 3, sx + 34, y1 + 3, sx + 62, y1 + 3,
                          sx + 28, y2 - 3,
                          fill=_fade(mix(face, "#ffffff", 0.13), alpha),
                          outline="")
    # 顶部玻璃高光
    cv.create_line(x1 + r, y1 + 1, x2 - r, y1 + 1,
                   fill=_fade(mix(GLASS_HI, "#ffffff", 0.35), alpha), width=1)
    cv.create_line(x1 + r, y2 - 1, x2 - r, y2 - 1,
                   fill=_fade(mix(GLASS, "#000000", 0.35), alpha), width=1)


def _draw_icon(cv, x, y, size, color, glyph, symbol="✦", font="", alpha=1.0):
    """精美应用图标：发光投影 + 斜向渐变 + 玻璃高光 + 字母 + 符号徽章。"""
    r = size * 0.26
    for i, t in ((6, 0.20), (3, 0.32)):  # 彩色外发光
        _round_rect(cv, x - i, y - i + 4, x + size + i, y + size + i + 4,
                    r + i, fill=mix(BG, color, t), outline="")
    _gradient(cv, x, y, x + size, y + size, r,
              _fade(mix(color, "#ffffff", 0.22), alpha),
              _fade(mix(color, "#1e1b4b", 0.38), alpha))
    # 玻璃斜面高光（上半部半透明白，逐行变淡）
    for i in range(int(size * 0.52)):
        t = 1 - i / max(size * 0.52, 1)
        inset = r * 0.55 * (1 - min(i / max(r, 1), 1)) if i < r else 0
        cv.create_line(x + 3 + inset, y + 3 + i, x + size - 3 - inset, y + 3 + i,
                       fill=mix(color, "#ffffff", 0.10 + 0.20 * t), width=1)
    # 装饰光圈（收在图标内，不溢出）
    cv.create_oval(x + size * 0.60, y + size * 0.06,
                   x + size * 0.94, y + size * 0.40,
                   outline=_fade(mix(color, "#ffffff", 0.45), alpha), width=1)
    cv.create_oval(x + size * 0.70, y + size * 0.16,
                   x + size * 0.84, y + size * 0.30,
                   outline=_fade(mix(color, "#ffffff", 0.30), alpha), width=1)
    cv.create_text(x + size / 2, y + size / 2 + 1, text=glyph, fill=_fade("#ffffff", alpha),
                   font=(font, max(int(size * 0.30), 10), "bold"))
    # 右下符号徽章
    bx, by, br = x + size - 3, y + size - 3, size * 0.17
    cv.create_oval(bx - br, by - br, bx + br, by + br,
                   fill="#0b1220", outline=mix(color, "#ffffff", 0.55), width=1)
    cv.create_text(bx, by + 1, text=symbol, fill=mix(color, "#ffffff", 0.65),
                   font=(font, max(int(size * 0.20), 8), "bold"))
    _round_rect(cv, x, y, x + size, y + size, r,
                outline=mix(color, "#ffffff", 0.35), fill="", width=1)


class App:
    """深色科技风商店窗口：侧边栏 / 横幅 / 玻璃卡片网格 / 详情页。"""

    def __init__(self, root):
        import tkinter as tk
        from tkinter import font as tkfont, messagebox, ttk

        self.tk, self.ttk, self.messagebox = tk, ttk, messagebox
        self.root = root
        families = set(tkfont.families(root))
        self.font = next((f for f in ("Microsoft YaHei UI", 
                                      "Noto Sans CJK SC", "Segoe UI",
                                      "DejaVu Sans") if f in families), "")
        root.title(TITLE)
        root.minsize(1080, 680)
        root.geometry("1280x820")
        root.configure(bg=BG)
        self.queue = queue.Queue()
        self.busy = False
        self.cards = []
        self.current = None
        self.nav_items = {}
        self.chip_items = {}
        self._cache = {}
        self._page = 1
        self._mode = ("discover", None)   # (类型, 参数) 供加载更多
        self._total = 0
        self._skeleton_job = None
        self._progress = None             # None=隐藏, -1=不确定, 0..1
        self._card_canvases = []
        self._resize_job = None
        self._phase = 0.0            # 全局动画时钟
        self._page_name = "list"
        self._scroll_target = None
        self._toast = None
        self._build_sidebar()
        main = tk.Frame(root, bg=BG)
        main.pack(side="left", fill="both", expand=True)
        self.list_page = tk.Frame(main, bg=BG)
        self.detail_page = tk.Frame(main, bg=BG)
        for page in (self.list_page, self.detail_page):
            page.place(relx=0, rely=0, relwidth=1, relheight=1)
        self._build_list_page()
        self._build_detail_page()
        self._build_statusbar(main)
        self.list_page.tkraise()
        self._nav("discover")
        self.root.after(100, self._poll)
        self.root.after(50, self._animate)

    def _f(self, size, bold=False):
        return (self.font, size, "bold") if bold else (self.font, size)

    # ---------- 侧边栏 ----------
    def _build_sidebar(self):
        tk = self.tk
        side = tk.Frame(self.root, bg=BG2, width=252)
        side.pack(side="left", fill="y")
        side.pack_propagate(False)
        tk.Frame(self.root, bg=BORDER, width=1).pack(side="left", fill="y")
        logo = tk.Canvas(side, width=220, height=86, bg=BG2,
                         highlightthickness=0)
        logo.pack(padx=16, pady=(20, 8))
        _draw_icon(logo, 2, 8, 56, "#6366f1", "G", "✦", self.font)
        logo.create_text(72, 26, text="GitHub", anchor="w", fill=TEXT,
                         font=self._f(19, True))
        logo.create_text(73, 50, text="A P P   S T O R E", anchor="w",
                         fill=ACCENT, font=self._f(9, True))
        logo.create_text(73, 68, text="开源软件 · 一键获取", anchor="w",
                         fill=FAINT, font=self._f(10))
        for key, label, icon in NAV:
            cv = tk.Canvas(side, width=220, height=46, bg=BG2,
                           highlightthickness=0, cursor="hand2")
            cv.pack(padx=16, pady=2)
            cv.bind("<Button-1>", lambda _e, k=key: self._nav(k))
            cv.bind("<Enter>", lambda _e, k=key: self._draw_nav(k, True))
            cv.bind("<Leave>", lambda _e, k=key: self._draw_nav(k, False))
            self.nav_items[key] = (cv, label, icon)
        self._nav_key = "discover"
        for key in self.nav_items:
            self._draw_nav(key)
        # 底部玻璃统计卡
        stats = tk.Canvas(side, width=220, height=104, bg=BG2,
                          highlightthickness=0)
        stats.pack(padx=16, pady=(18, 6))
        _glass(stats, 2, 4, 218, 100, 16, glow=VIOLET)
        stats.create_text(18, 24, text="✦  商店规模", anchor="w", fill=TEXT,
                          font=self._f(12, True))
        stats.create_text(18, 48, text="15 个置顶应用 · 全 GitHub 搜索",
                          anchor="w", fill=MUTED, font=self._f(10))
        stats.create_text(18, 68, text="榜单实时排名 · 代码可预览",
                          anchor="w", fill=MUTED, font=self._f(10))
        stats.create_text(18, 88, text="一键下载本机系统最新版",
                          anchor="w", fill=ACCENT, font=self._f(10, True))
        tk.Label(side, text="语言 / Language", bg=BG2, fg=FAINT,
                 font=self._f(10)).pack(anchor="w", padx=20, pady=(10, 3))
        style = self.ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass
        style.configure("Dark.TCombobox", fieldbackground=GLASS,
                        background=GLASS, foreground=TEXT, arrowcolor=MUTED,
                        bordercolor=BORDER, lightcolor=BORDER,
                        darkcolor=BORDER, selectbackground=GLASS,
                        selectforeground=TEXT, padding=4)
        style.map("Dark.TCombobox",
                  fieldbackground=[("readonly", GLASS), ("disabled", GLASS)],
                  foreground=[("readonly", TEXT)],
                  selectbackground=[("readonly", GLASS)],
                  selectforeground=[("readonly", TEXT)])
        style.configure("Dark.Vertical.TScrollbar", background=GLASS_HI,
                        troughcolor=BG, bordercolor=BG, arrowcolor=FAINT,
                        relief="flat")
        style.map("Dark.Vertical.TScrollbar",
                  background=[("active", BORDER_HI)])
        self.root.option_add("*TCombobox*Listbox.background", GLASS)
        self.root.option_add("*TCombobox*Listbox.foreground", TEXT)
        self.root.option_add("*TCombobox*Listbox.selectBackground", "#1e3a5f")
        self.root.option_add("*TCombobox*Listbox.selectForeground", TEXT)
        self.lang_var = tk.StringVar(value="zh-CN")
        lang_box = self.ttk.Combobox(side, textvariable=self.lang_var,
                                     values=LANGS, state="readonly", width=16,
                                     style="Dark.TCombobox")
        lang_box.pack(anchor="w", padx=20)
        lang_box.bind("<<ComboboxSelected>>", lambda _e: self._nav("discover"))

    def _draw_nav(self, key, hover=False):
        cv, label, icon = self.nav_items[key]
        cv.delete("all")
        active = key == getattr(self, "_nav_key", "")
        if active:
            _gradient(cv, 2, 3, 218, 43, 13, "#1e2a4a", "#123a5c")
            _round_rect(cv, 2, 3, 218, 43, 13, outline=BORDER_HI, fill="")
            cv.create_rectangle(2, 14, 5, 32, fill=ACCENT, outline="")
        elif hover:
            _round_rect(cv, 2, 3, 218, 43, 13, fill="#101a2e", outline="")
        cv.create_oval(16, 12, 38, 34,
                       fill=mix(GLASS_HI, ACCENT, 0.35) if active else GLASS,
                       outline=BORDER_HI if active else BORDER)
        cv.create_text(27, 24, text=icon, fill=ACCENT if active else MUTED,
                       font=self._f(12, True))
        cv.create_text(50, 24, text=label, anchor="w",
                       fill=TEXT if active else MUTED,
                       font=self._f(13, active))
        if active:
            cv.create_text(204, 24, text="›", fill=ACCENT, font=self._f(15, True))

    # ---------- 通用小组件 ----------
    def _pill(self, parent, text, command, primary=False, width=None):
        """玻璃/渐变胶囊按钮（Canvas 绘制，带 hover）。"""
        tk = self.tk
        w = width or max(76, 30 + len(text) * 15)
        cv = tk.Canvas(parent, width=w, height=36, bg=BG,
                       highlightthickness=0, cursor="hand2")
        state = {"hover": False}

        def draw():
            cv.delete("all")
            if primary:
                _gradient(cv, 2, 3, w - 2, 33, 15,
                          mix("#0284c7", "#ffffff", 0.12) if state["hover"] else "#0284c7",
                          "#6d28d9")
                _round_rect(cv, 2, 3, w - 2, 33, 15,
                            outline=mix(ACCENT, "#ffffff", 0.4), fill="")
                fg = "#ffffff"
            else:
                _round_rect(cv, 2, 3, w - 2, 33, 15,
                            fill=GLASS_HI if state["hover"] else GLASS,
                            outline=BORDER_HI if state["hover"] else BORDER)
                fg = ACCENT if state["hover"] else TEXT
            cv.create_text(w / 2, 19, text=text, fill=fg, font=self._f(12, True))

        draw()
        cv.bind("<Button-1>", lambda _e: command())
        cv.bind("<Enter>", lambda _e: (state.update(hover=True), draw()))
        cv.bind("<Leave>", lambda _e: (state.update(hover=False), draw()))
        return cv

    def _build_statusbar(self, main):
        tk = self.tk
        bar = tk.Frame(main, bg=BG)
        bar.place(relx=0, rely=1, relwidth=1, height=34, anchor="sw")
        self.status_dot = tk.Label(bar, text="●", bg=BG, fg="#22c55e",
                                   font=self._f(9))
        self.status_dot.pack(side="left", padx=(26, 5), pady=7)
        self.status = tk.Label(bar, text="就绪", bg=BG, fg=MUTED,
                               font=self._f(11))
        self.status.pack(side="left", pady=7)
        self.progress_cv = tk.Canvas(bar, width=260, height=10, bg=BG,
                                     highlightthickness=0)
        self.progress_cv.pack(side="right", padx=26, pady=12)

    def _set_status(self, text, busy=False):
        self.status.config(text=text)
        self.status_dot.config(fg=ACCENT if busy else "#22c55e")
        if hasattr(self, "d_status"):
            self.d_status.config(text=text)

    def _animate(self):
        """全局动画时钟：横幅流光/漂浮图标、详情光晕、进度条、平滑滚动。"""
        self._phase += 0.05
        try:
            if self._page_name == "list" and hasattr(self, "_banner_data"):
                self._draw_banner()
            elif self._page_name == "detail" and self.current:
                self._draw_hero()
            cv = self.progress_cv
            cv.delete("all")
            if self._progress is not None:
                _round_rect(cv, 1, 2, 259, 8, 3, fill=GLASS, outline=BORDER)
                if self._progress < 0:
                    t = (time.time() * 0.55) % 1.3
                    x = -60 + t * 320
                    _round_rect(cv, max(x, 1), 2, min(x + 64, 259), 8, 3,
                                fill=ACCENT, outline="")
                else:
                    w = 2 + 256 * min(max(self._progress, 0), 1)
                    _gradient(cv, 1, 2, max(w, 8), 8, 3, ACCENT, VIOLET)
            if self._scroll_target is not None:  # 惯性平滑滚动
                cur = self.canvas.yview()[0]
                nxt = cur + (self._scroll_target - cur) * 0.32
                if abs(self._scroll_target - nxt) < 0.0015:
                    nxt, self._scroll_target = self._scroll_target, None
                self.canvas.yview_moveto(nxt)
        except Exception:
            pass
        self.root.after(50, self._animate)

    def _toast_msg(self, text, ok=True):
        """右下角玻璃 Toast：滑入停留滑出，替代打断式弹窗。"""
        tk = self.tk
        if self._toast is not None:
            try:
                self._toast.destroy()
            except Exception:
                pass
        w = max(300, 60 + len(text) * 13)
        cv = tk.Canvas(self.root, width=w, height=54, bg=BG,
                       highlightthickness=0)
        self._toast = cv

        def draw(alpha):
            cv.delete("all")
            _glass(cv, 4, 4, w - 4, 50, 16, glow="#22c55e" if ok else "#f43f5e",
                   alpha=alpha)
            cv.create_oval(18, 17, 40, 39,
                           fill=_fade("#22c55e" if ok else "#f43f5e", alpha),
                           outline="")
            cv.create_text(29, 29, text="✓" if ok else "!",
                           fill=_fade("#ffffff", alpha), font=self._f(12, True))
            cv.create_text(52, 28, text=text, anchor="w",
                           fill=_fade(TEXT, alpha), font=self._f(12, True))

        def step(i, total, rising):
            if self._toast is not cv:
                return
            t = ease_out(i / total)
            alpha = t if rising else 1 - t
            y = 1.0 - (0.085 * alpha)
            cv.place(relx=1.0, rely=y, x=-26, anchor="se")
            draw(alpha)
            if i < total:
                self.root.after(24, lambda: step(i + 1, total, rising))
            elif rising:
                self.root.after(2600, lambda: step(0, 12, False))
            else:
                cv.destroy()
                if self._toast is cv:
                    self._toast = None

        step(0, 14, True)

    def _goto(self, page_name):
        """页面丝滑切换：新页从右侧滑入（缓出）。"""
        self._page_name = page_name
        page = self.detail_page if page_name == "detail" else self.list_page
        page.tkraise()
        start = 0.045 if page_name == "detail" else -0.045

        def step(i):
            t = ease_out(i / 12)
            page.place(relx=start * (1 - t), rely=0, relwidth=1, relheight=1)
            if i < 12:
                self.root.after(20, lambda: step(i + 1))
            else:
                page.place(relx=0, rely=0, relwidth=1, relheight=1)

        step(0)

    # ---------- 列表页 ----------
    def _build_list_page(self):
        tk = self.tk
        head = tk.Frame(self.list_page, bg=BG)
        head.pack(fill="x", padx=30, pady=(22, 4))
        left = tk.Frame(head, bg=BG)
        left.pack(side="left")
        self.eyebrow = tk.Label(left, text="DISCOVER · 精选推荐", bg=BG,
                                fg=ACCENT, font=self._f(10, True))
        self.eyebrow.pack(anchor="w")
        self.heading = tk.Label(left, text="发现", bg=BG, fg=TEXT,
                                font=self._f(29, True))
        self.heading.pack(anchor="w")
        # 搜索玻璃框
        search = tk.Frame(head, bg=GLASS, highlightthickness=1,
                          highlightbackground=BORDER, highlightcolor=ACCENT)
        search.pack(side="right", pady=8)
        tk.Label(search, text="⌕", bg=GLASS, fg=ACCENT,
                 font=self._f(16, True)).pack(side="left", padx=(12, 2))
        self.search_var = tk.StringVar()
        self.search_entry = tk.Entry(
            search, textvariable=self.search_var, width=30, relief="flat",
            bg=GLASS, fg=TEXT, font=self._f(12), insertbackground=ACCENT)
        self.search_entry.pack(side="left", ipady=8)
        self.search_entry.bind("<Return>", lambda _e: self._search())
        self._placeholder = "搜索全 GitHub 软件…"
        self._show_placeholder()
        self.search_entry.bind("<FocusIn>", lambda _e: self._hide_placeholder())
        self.search_entry.bind("<FocusOut>", lambda _e: self._show_placeholder())
        clear = tk.Label(search, text="✕", bg=GLASS, fg=FAINT, cursor="hand2",
                         font=self._f(11))
        clear.pack(side="left", padx=(2, 10))
        clear.bind("<Button-1>", lambda _e: self._clear_search())
        self.sort_var = tk.StringVar(value="★ 星标")
        sort_box = self.ttk.Combobox(
            head, textvariable=self.sort_var, state="readonly", width=9,
            values=["★ 星标", "⑂ Fork", "◷ 更新"], style="Dark.TCombobox")
        sort_box.pack(side="right", padx=(0, 10), pady=8)
        self._pill(head, "搜索", self._search, primary=True,
                   width=84).pack(side="right", padx=(0, 10), pady=8)
        # 热门搜索词
        hot = tk.Frame(self.list_page, bg=BG)
        hot.pack(fill="x", padx=30, pady=(2, 0))
        tk.Label(hot, text="热门", bg=BG, fg=FAINT,
                 font=self._f(10, True)).pack(side="left", padx=(0, 8))
        for word in ("ai agent", "yt-dlp", "chatgpt", "downloader", "editor"):
            lbl = tk.Label(hot, text=word, bg=GLASS, fg=MUTED, cursor="hand2",
                           font=self._f(10), padx=9, pady=2)
            lbl.pack(side="left", padx=3)
            lbl.bind("<Button-1>", lambda _e, w=word: self._hot(w))
            lbl.bind("<Enter>", lambda _e, l=lbl: l.config(fg=ACCENT))
            lbl.bind("<Leave>", lambda _e, l=lbl: l.config(fg=MUTED))
        # 横幅
        self.banner = tk.Canvas(self.list_page, height=158, bg=BG,
                                highlightthickness=0)
        self.banner.pack(fill="x", padx=30, pady=(14, 4))
        self.banner.bind("<Configure>", lambda _e: self._draw_banner())
        self.chips = tk.Frame(self.list_page, bg=BG)
        self.chips.pack(fill="x", padx=30, pady=(8, 0))
        self.subheading = tk.Label(self.list_page, text="", bg=BG, fg=MUTED,
                                   font=self._f(11))
        self.subheading.pack(anchor="w", padx=30, pady=(6, 0))
        # 可滚动卡片网格
        wrap = tk.Frame(self.list_page, bg=BG)
        wrap.pack(fill="both", expand=True, padx=22, pady=(6, 40))
        self.canvas = tk.Canvas(wrap, bg=BG, highlightthickness=0)
        bar = self.ttk.Scrollbar(wrap, orient="vertical",
                                 command=self.canvas.yview,
                                 style="Dark.Vertical.TScrollbar")
        self.canvas.configure(yscrollcommand=bar.set)
        bar.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)
        self.card_box = tk.Frame(self.canvas, bg=BG)
        self._win = self.canvas.create_window((0, 0), window=self.card_box,
                                              anchor="nw")
        self.card_box.bind("<Configure>", lambda _e: self.canvas.configure(
            scrollregion=self.canvas.bbox("all")))
        self.canvas.bind("<Configure>", self._on_canvas_resize)
        self.canvas.bind_all("<MouseWheel>", self._wheel)
        self.canvas.bind_all("<Button-4>", lambda _e: self._wheel_steps(-2))
        self.canvas.bind_all("<Button-5>", lambda _e: self._wheel_steps(2))

    def _on_canvas_resize(self, event):
        self.canvas.itemconfigure(self._win, width=event.width)
        if self._resize_job:
            self.root.after_cancel(self._resize_job)
        self._resize_job = self.root.after(120, self._relayout)

    def _relayout(self):
        self._resize_job = None
        if self.cards and not self.busy:
            self._render_cards(self.cards, keep_scroll=True)

    def _wheel(self, event):
        self._wheel_steps(-2 if event.delta > 0 else 2)

    def _wheel_steps(self, steps):
        try:
            if self._page_name != "list":
                return
            cur = self._scroll_target
            if cur is None:
                cur = self.canvas.yview()[0]
            span = max(self.canvas.yview()[1] - self.canvas.yview()[0], 0.05)
            self._scroll_target = min(max(cur + steps * span * 0.16, 0), 1)
        except Exception:
            pass

    # 搜索框占位
    def _show_placeholder(self):
        if not self.search_var.get():
            self.search_var.set(self._placeholder)
            self.search_entry.config(fg=FAINT)

    def _hide_placeholder(self):
        if self.search_var.get() == self._placeholder:
            self.search_var.set("")
        self.search_entry.config(fg=TEXT)

    def _clear_search(self):
        self.search_var.set("")
        self._show_placeholder()
        self._nav("discover")

    def _hot(self, word):
        self.search_entry.config(fg=TEXT)
        self.search_var.set(word)
        self._search()

    def _query(self):
        q = self.search_var.get().strip()
        return "" if q == self._placeholder else q

    # 横幅
    def _set_banner(self, key, title=None, sub=None, colors=None):
        c1, c2, eyebrow, btitle, bsub = BANNERS.get(key, BANNERS["discover"])
        if colors:
            c1, c2 = colors
        self._banner_data = (c1, c2, eyebrow, title or btitle, sub or bsub)
        self.eyebrow.config(text=eyebrow)
        self._draw_banner()

    def _draw_banner(self):
        if not hasattr(self, "_banner_data"):
            return
        cv = self.banner
        w = cv.winfo_width()
        if w < 50:
            return
        h = 158
        c1, c2, eyebrow, title, sub = self._banner_data
        cv.delete("all")
        for i, t in ((8, 0.18), (4, 0.28)):  # 横幅外发光
            _round_rect(cv, 2, 6 + i, w - 2, h - 4 + i, 24,
                        fill=mix(BG, c2, t), outline="")
        _gradient(cv, 2, 4, w - 2, h - 6, 24, c1, c2, step=6)
        # 玻璃高光 + 网格点 + 光晕
        base = mix(c1, c2, 0.35)
        for i in range(46):
            t = 1 - i / 46
            cv.create_line(26, 8 + i, w - 26, 8 + i,
                           fill=mix(base, "#ffffff", 0.10 * t * t), width=1)
        # 流光扫过（周期性）
        sweep = ((self._phase * 0.14) % 1.6) / 1.6
        sx = -160 + sweep * (w + 320)
        cv.create_polygon(sx, h - 8, sx + 90, 6, sx + 170, 6, sx + 80, h - 8,
                          fill=mix(base, "#ffffff", 0.07), outline="")
        for gx in range(int(w * 0.52), w - 30, 26):
            for gy in range(22, h - 24, 26):
                cv.create_oval(gx, gy, gx + 3, gy + 3,
                               fill=mix(c2, "#ffffff", 0.35), outline="")
        import math as _math
        pulse = 1 + 0.05 * _math.sin(self._phase * 1.6)
        for r, t in ((120, 0.16), (84, 0.22), (52, 0.30)):
            rr = r * pulse
            cv.create_oval(w - 190 - rr, 70 - rr, w - 190 + rr, 70 + rr,
                           outline=mix(c2, "#ffffff", t), width=1)
        # 右侧漂浮图标组
        tiles = [("#7c5cff", "SA", "◈", w - 252, 34, 58),
                 ("#0ea5e9", "AG", "⛨", w - 176, 62, 66),
                 ("#ec4899", "PS", "◐", w - 94, 26, 50)]
        for idx, (color, glyph, symbol, tx, ty, size) in enumerate(tiles):
            bob = _math.sin(self._phase * 1.8 + idx * 1.4) * 5
            _draw_icon(cv, tx, ty + bob, size, color, glyph, symbol, self.font)
        cv.create_text(34, 36, text=eyebrow, anchor="w",
                       fill=mix(c2, "#ffffff", 0.75), font=self._f(10, True))
        cv.create_text(34, 74, text=title, anchor="w", fill="#ffffff",
                       font=self._f(30, True))
        cv.create_text(34, 108, text=truncate(sub, 52), anchor="w",
                       fill=mix(c2, "#ffffff", 0.82), font=self._f(12))
        # 底部信息胶囊
        for i, text in enumerate(("✦ 精选置顶", "♛ 实时榜单", "⬇ 一键下载")):
            x = 34 + i * 118
            _round_rect(cv, x, 126, x + 106, 148, 11,
                        fill=mix(c1, "#000000", 0.28),
                        outline=mix(c2, "#ffffff", 0.35))
            cv.create_text(x + 53, 138, text=text, fill="#ffffff",
                           font=self._f(10, True))
        _round_rect(cv, 2, 4, w - 2, h - 6, 24,
                    outline=mix(c2, "#ffffff", 0.35), fill="")

    # 卡片网格
    def _show_cards(self, cards, heading, sub="", append=False):
        self.heading.config(text=heading)
        self.subheading.config(text=sub)
        self.cards = (self.cards + cards) if append else cards
        self._render_cards(self.cards)
        self.canvas.yview_moveto(0 if not append else 0.999)
        self._scroll_target = None
        if append:
            self.list_page.tkraise()
        else:
            self._goto("list")

    def _render_cards(self, cards, keep_scroll=False):
        tk = self.tk
        pos = self.canvas.yview()[0] if keep_scroll else 0
        for child in self.card_box.winfo_children():
            child.destroy()
        self._card_canvases = []
        width = max(self.canvas.winfo_width(), 640)
        cols = 2 if width >= 760 else 1
        for c in range(cols):
            self.card_box.columnconfigure(c, weight=1, uniform="cards")
        if not cards:
            tk.Label(self.card_box, text="没有找到软件，换个关键词试试。",
                     bg=BG, fg=MUTED, font=self._f(13)).grid(
                         row=0, column=0, pady=48, padx=30)
        for i, card in enumerate(cards):
            cv = tk.Canvas(self.card_box, height=148, bg=BG,
                           highlightthickness=0, cursor="hand2")
            cv.grid(row=i // cols, column=i % cols, sticky="ew",
                    padx=8, pady=7)
            state = {"hover": False, "alpha": 0.0, "dy": 16.0, "sheen": None}

            def redraw(c=card, v=cv, st=state):
                self._draw_card(v, c, v.winfo_width(), st["hover"],
                                alpha=st["alpha"], dy=st["dy"],
                                sheen=st["sheen"])

            cv.bind("<Configure>", lambda _e, rd=redraw: rd())
            cv.bind("<Enter>", lambda _e, st=state, rd=redraw:
                    self._card_hover(st, rd, True))
            cv.bind("<Leave>", lambda _e, st=state, rd=redraw:
                    self._card_hover(st, rd, False))
            cv.bind("<Button-1>", lambda e, c=card, v=cv:
                    self._card_click(e, c, v))
            self._card_canvases.append(cv)
            # 入场：逐卡错峰上浮淡入
            self.root.after(40 + i * 55,
                            lambda st=state, rd=redraw:
                            self._card_enter(st, rd, 0))
        # 加载更多
        if self._mode[0] in ("search", "chart") and \
                len(cards) < self._total and cards:
            more = self._pill(self.card_box, "加载更多 ↓",
                              self._load_more, width=150)
            more.grid(row=(len(cards) + cols - 1) // cols, column=0,
                      columnspan=cols, pady=14)
        if keep_scroll:
            self.root.after(30, lambda: self.canvas.yview_moveto(pos))

    def _card_enter(self, state, redraw, step_i):
        t = ease_out(step_i / 11)
        state["alpha"], state["dy"] = t, 16 * (1 - t)
        try:
            redraw()
        except Exception:
            return
        if step_i < 11:
            self.root.after(26, lambda: self._card_enter(
                state, redraw, step_i + 1))

    def _card_hover(self, state, redraw, on):
        """hover 浮起 + 毛玻璃流光扫过。"""
        state["hover"] = on

        def step(i):
            t = ease_out(i / 8)
            state["dy"] = -3 * t if on else -3 * (1 - t)
            state["sheen"] = t if on else None
            try:
                redraw()
            except Exception:
                return
            if i < 8:
                self.root.after(22, lambda: step(i + 1))
            elif on:
                state["sheen"] = None
                redraw()

        step(0)

    def _card_click(self, event, card, cv):
        w = cv.winfo_width()
        if event.x >= w - 118 and event.y >= 96:  # 「获取」按钮区
            self._download(card)
        else:
            self.show_detail(card)

    def _draw_card(self, cv, card, w, hover=False, alpha=1.0, dy=0.0, sheen=None):
        if w < 80:
            return
        h = 148
        cv.delete("all")
        _glass(cv, 3, 3 + dy, w - 3, h - 8 + dy, 20, hover=hover,
               glow=card["color"] if hover else None, alpha=alpha,
               sheen=sheen)
        _draw_icon(cv, 20, 22 + dy, 66, card["color"], card["glyph"],
                   card.get("symbol", "✦"), self.font, alpha=alpha)
        tx = 104
        # 排名徽章
        if card.get("rank"):
            rank = card["rank"]
            medal = {1: GOLD, 2: "#cbd5e1", 3: "#d97706"}.get(rank, GLASS_HI)
            cv.create_oval(tx, 18 + dy, tx + 26, 44 + dy, fill=_fade(medal, alpha),
                           outline=mix(medal, "#ffffff", 0.4))
            cv.create_text(tx + 13, 32 + dy, text=str(rank),
                           fill=_fade("#111827" if rank <= 3 else TEXT, alpha),
                           font=self._f(11, True))
            tx += 34
        cv.create_text(tx, 31 + dy, text=truncate(card["name"], 34), anchor="w",
                       fill=_fade(TEXT, alpha), font=self._f(15, True))
        cv.create_text(104, 58 + dy, text=truncate(card["tagline"], 38),
                       anchor="nw", fill=_fade(MUTED, alpha), font=self._f(11),
                       width=max(w - 140, 160))
        cv.create_text(104, 96 + dy, text=truncate(card["meta"], 46), anchor="w",
                       fill=_fade(FAINT, alpha), font=self._f(10))
        # 左下标签
        tag = "📌 置顶" if card["pinned"] else (
            CAT_LABELS.get(card["cat"], "GitHub 开源"))
        _round_rect(cv, 20, 104 + dy, 20 + 22 + len(tag) * 13, 128 + dy, 12,
                    fill=_fade(mix(GLASS_HI, card["color"], 0.28), alpha),
                    outline=mix(BORDER, card["color"], 0.5))
        cv.create_text(31 + len(tag) * 6.5, 117 + dy, text=tag,
                       fill=_fade(mix(card["color"], "#ffffff", 0.55), alpha),
                       font=self._f(10, True))
        # 获取按钮（渐变胶囊）
        gx1, gy1, gx2, gy2 = w - 108, 100 + dy, w - 22, 132 + dy
        _gradient(cv, gx1, gy1, gx2, gy2, 16,
                  _fade(mix("#0284c7", "#ffffff", 0.15) if hover else "#0284c7", alpha),
                  _fade("#6d28d9", alpha))
        _round_rect(cv, gx1, gy1, gx2, gy2, 16,
                    outline=mix(ACCENT, "#ffffff", 0.45), fill="")
        cv.create_text((gx1 + gx2) / 2, (gy1 + gy2) / 2 + 1, text="⬇ 获取",
                       fill=_fade("#ffffff", alpha), font=self._f(12, True))
        cv.create_text(w - 24, 30 + dy, text="›", fill=_fade(FAINT, alpha), font=self._f(17, True))

    def _skeleton(self, heading):
        """骨架屏：玻璃卡 + 微光条，加载时不空白。"""
        tk = self.tk
        self.heading.config(text=heading)
        self.subheading.config(text="正在从 GitHub 加载…")
        for child in self.card_box.winfo_children():
            child.destroy()
        width = max(self.canvas.winfo_width(), 640)
        cols = 2 if width >= 760 else 1
        for c in range(cols):
            self.card_box.columnconfigure(c, weight=1, uniform="cards")
        self._skeleton_cvs = []
        for i in range(6):
            cv = tk.Canvas(self.card_box, height=148, bg=BG,
                           highlightthickness=0)
            cv.grid(row=i // cols, column=i % cols, sticky="ew", padx=8, pady=7)
            self._skeleton_cvs.append(cv)
        self._page_name = "list"
        self.list_page.tkraise()
        self._skeleton_tick(0)

    def _skeleton_tick(self, phase):
        if not self.busy or not getattr(self, "_skeleton_cvs", None):
            return
        for cv in self._skeleton_cvs:
            w = cv.winfo_width()
            if w < 80:
                continue
            cv.delete("all")
            _glass(cv, 3, 3, w - 3, 140, 20)
            shimmer = mix(GLASS_HI, "#ffffff", 0.06 + 0.07 * (
                0.5 + 0.5 * __import__("math").sin(phase / 3)))
            _round_rect(cv, 20, 22, 86, 88, 17, fill=shimmer, outline="")
            for j, (y, frac) in enumerate(((26, 0.52), (54, 0.78), (76, 0.42))):
                _round_rect(cv, 104, y, 104 + (w - 150) * frac, y + 13, 6,
                            fill=shimmer, outline="")
            _round_rect(cv, w - 108, 100, w - 22, 132, 16,
                        fill=shimmer, outline="")
            band = ((phase * 0.09) % 1.4) / 1.4
            bx = -80 + band * (w + 160)
            cv.create_polygon(bx, 138, bx + 46, 6, bx + 86, 6, bx + 40, 138,
                              fill=mix(GLASS, "#ffffff", 0.07), outline="")
        self._skeleton_job = self.root.after(
            90, lambda: self._skeleton_tick(phase + 1))

    # ---------- 详情页 ----------
    def _build_detail_page(self):
        tk = self.tk
        page = self.detail_page
        top = tk.Frame(page, bg=BG)
        top.pack(fill="x", padx=30, pady=(20, 2))
        self._pill(top, "‹ 返回商店",
                   lambda: self._goto("list"), width=116).pack(side="left")
        tk.Label(top, text="APP 详情", bg=BG, fg=FAINT,
                 font=self._f(10, True)).pack(side="right")
        self.hero = tk.Canvas(page, height=196, bg=BG, highlightthickness=0)
        self.hero.pack(fill="x", padx=30, pady=(12, 4))
        self.hero.bind("<Configure>", lambda _e: self._draw_hero())
        actions = tk.Frame(page, bg=BG)
        actions.pack(fill="x", padx=30, pady=10)
        self._pill(actions, "⬇  下载最新版",
                   lambda: self._download(self.current),
                   primary=True, width=168).pack(side="left")
        self._pill(actions, "看代码", self._show_code,
                   width=104).pack(side="left", padx=10)
        self._pill(actions, "打开仓库", lambda: self._open(
            (self.current or {}).get("repo")), width=116).pack(side="left")
        self._pill(actions, "全部版本", lambda: self._open(
            (self.current or {}).get("releases")),
            width=116).pack(side="left", padx=10)
        body = tk.Frame(page, bg=GLASS, highlightthickness=1,
                        highlightbackground=BORDER)
        body.pack(fill="x", padx=30, pady=(6, 0))
        tk.Label(body, text="简介", bg=GLASS, fg=TEXT,
                 font=self._f(15, True)).pack(anchor="w", padx=20, pady=(14, 4))
        self.d_desc = tk.Label(body, text="", bg=GLASS, fg=MUTED,
                               font=self._f(12), anchor="w", wraplength=980,
                               justify="left")
        self.d_desc.pack(fill="x", padx=20)
        self.d_feat = tk.Label(body, text="", bg=GLASS, fg=FAINT,
                               font=self._f(11), anchor="w", wraplength=980,
                               justify="left")
        self.d_feat.pack(fill="x", padx=20, pady=(8, 14))
        tk.Label(page, text="代码 / 下载输出", bg=BG, fg=TEXT,
                 font=self._f(13, True)).pack(anchor="w", padx=30, pady=(16, 4))
        self.d_output = tk.Text(page, wrap="word", height=8, relief="flat",
                                bg="#0a1120", fg="#a5f3fc", font=self._f(11),
                                insertbackground=ACCENT, padx=14, pady=10,
                                highlightthickness=1,
                                highlightbackground=BORDER)
        self.d_output.pack(fill="both", expand=True, padx=30, pady=(0, 44))
        self.d_output.insert(
            "1.0", "点「看代码」在这里浏览源码文件；"
                   "点「下载最新版」下载到 Downloads 文件夹，进度见底部。\n")
        self.d_status = tk.Label(page, text="", bg=BG, fg=MUTED,
                                 font=self._f(11))

    def _draw_hero(self):
        card = self.current
        cv = self.hero
        w = cv.winfo_width()
        if not card or w < 80:
            return
        h = 196
        cv.delete("all")
        c1 = mix(card["color"], "#0f172a", 0.55)
        c2 = mix(card["color"], "#312e81", 0.45)
        for i, t in ((8, 0.20), (4, 0.30)):
            _round_rect(cv, 2, 6 + i, w - 2, h - 6 + i, 26,
                        fill=mix(BG, card["color"], t), outline="")
        _gradient(cv, 2, 4, w - 2, h - 8, 26, c1, c2, step=6)
        base = mix(c1, c2, 0.35)
        for i in range(52):
            t = 1 - i / 52
            cv.create_line(28, 8 + i, w - 28, 8 + i,
                           fill=mix(base, "#ffffff", 0.09 * t * t), width=1)
        sweep = ((self._phase * 0.12) % 1.6) / 1.6
        sx = -160 + sweep * (w + 320)
        cv.create_polygon(sx, h - 10, sx + 90, 6, sx + 170, 6, sx + 80, h - 10,
                          fill=mix(base, "#ffffff", 0.06), outline="")
        for gx in range(int(w * 0.62), w - 34, 26):
            for gy in range(24, h - 30, 26):
                cv.create_oval(gx, gy, gx + 3, gy + 3,
                               fill=mix(card["color"], "#ffffff", 0.4),
                               outline="")
        for r, t in ((130, 0.15), (92, 0.20), (58, 0.28)):
            cv.create_oval(w - 150 - r, 92 - r, w - 150 + r, 92 + r,
                           outline=mix(card["color"], "#ffffff", t), width=1)
        import math as _math
        _draw_icon(cv, 36, 42 + _math.sin(self._phase * 1.8) * 4, 108,
                   card["color"], card["glyph"],
                   card.get("symbol", "✦"), self.font)
        tx = 176
        tag = "📌 置顶应用" if card["pinned"] else "GitHub 开源"
        _round_rect(cv, tx, 36, tx + 30 + len(tag) * 13, 60, 12,
                    fill=mix(c1, "#000000", 0.3),
                    outline=mix(card["color"], "#ffffff", 0.45))
        cv.create_text(tx + 15 + len(tag) * 6.5, 49, text=tag, fill="#ffffff",
                       font=self._f(10, True))
        cv.create_text(tx, 88, text=truncate(card["name"], 44), anchor="w",
                       fill="#ffffff", font=self._f(27, True))
        cv.create_text(tx, 122, text=truncate(card["tagline"], 72), anchor="w",
                       fill=mix(c2, "#ffffff", 0.85), font=self._f(13),
                       width=max(w - tx - 60, 200))
        cv.create_text(tx, 156, text=card["meta"], anchor="w",
                       fill=mix(c2, "#ffffff", 0.65), font=self._f(11))
        _round_rect(cv, 2, 4, w - 2, h - 8, 26,
                    outline=mix(card["color"], "#ffffff", 0.35), fill="")

    def show_detail(self, card):
        if not card:
            return
        self.current = card
        self.d_desc.config(text=card["desc"])
        self.d_feat.config(text="\n".join("✦ " + f for f in card["features"]))
        self._draw_hero()
        self._goto("detail")

    # ---------- 导航 / 搜索 / 榜单 ----------
    def _nav(self, key):
        if key == "online":
            self._open(SPECIAL_URLS["online"])
            return
        self._nav_key = key
        for k in self.nav_items:
            self._draw_nav(k)
        for child in self.chips.winfo_children():
            child.destroy()
        self.chip_items = {}
        lang = self.lang_var.get()
        label = dict((k, v) for k, v, _i in NAV)[key]
        if key == "discover":
            self._mode, self._total = ("discover", None), 9
            self._set_banner("discover")
            self._show_cards(pinned_cards(lang), "发现",
                             "我们的 15 个软件置顶 · 点卡片看详情，点「获取」直接下载")
            self._set_status("就绪")
        elif key == "charts":
            self._build_chips("top")
            self._chart("top")
        else:
            cards = pinned_cards(lang, key)
            self._mode, self._total = (key, None), len(cards)
            self._set_banner(key)
            self._show_cards(cards, label, "点卡片看详情，点「获取」直接下载")
            self._set_status("就绪")

    def _build_chips(self, active):
        for child in self.chips.winfo_children():
            child.destroy()
        self.chip_items = {}
        for chart_id, label in CHART_LABELS:
            cv = self.tk.Canvas(self.chips, width=34 + len(label) * 15,
                                height=36, bg=BG, highlightthickness=0,
                                cursor="hand2")
            cv.pack(side="left", padx=(0, 8))
            cv.bind("<Button-1>", lambda _e, c=chart_id: self._chart(c))
            self.chip_items[chart_id] = (cv, label)
        self._draw_chips(active)

    def _draw_chips(self, active):
        for chart_id, (cv, label) in self.chip_items.items():
            w = 34 + len(label) * 15
            cv.delete("all")
            if chart_id == active:
                c1, c2 = CHART_BANNERS.get(chart_id, ("#713f12", "#b45309"))
                _gradient(cv, 2, 3, w - 2, 33, 15, mix(c1, "#ffffff", 0.12), c2)
                _round_rect(cv, 2, 3, w - 2, 33, 15,
                            outline=mix(c2, "#ffffff", 0.45), fill="")
                fg = "#ffffff"
            else:
                _round_rect(cv, 2, 3, w - 2, 33, 15, fill=GLASS, outline=BORDER)
                fg = MUTED
            cv.create_text(w / 2, 19, text=label, fill=fg,
                           font=self._f(11, chart_id == active))

    def _search(self):
        query = self._query()
        if not query:
            self._nav("discover")
            return
        self._nav_key = ""
        for k in self.nav_items:
            self._draw_nav(k)
        for child in self.chips.winfo_children():
            child.destroy()
        self._mode, self._page = ("search", query), 1
        self._set_banner("search", title=f"“{truncate(query, 26)}”")
        self._fetch(f"搜索：{truncate(query, 30)}",
                    lambda: self._api_search(query, 1))

    def _chart(self, chart_id):
        label = dict(CHART_LABELS).get(chart_id, chart_id)
        self._mode, self._page = ("chart", chart_id), 1
        self._draw_chips(chart_id)
        self._set_banner("charts", title=f"{label}榜",
                         sub="按星标实时排名 · 点卡片看详情，点「获取」直接下载",
                         colors=CHART_BANNERS.get(chart_id))
        self._fetch(f"榜单 · {label}", lambda: self._api_chart(chart_id, 1))

    def _load_more(self):
        kind, arg = self._mode
        if self.busy or kind not in ("search", "chart"):
            return
        self._page += 1
        page = self._page
        fn = (lambda: self._api_search(arg, page)) if kind == "search" \
            else (lambda: self._api_chart(arg, page))
        self._fetch(self.heading.cget("text"), fn, append=True)

    def _api_search(self, query, page):
        from .cli import search_repositories
        sort = {"★ 星标": "stars", "⑂ Fork": "forks",
                "◷ 更新": "updated"}.get(self.sort_var.get(), "stars")
        key = ("s", query, sort, page)
        hit = self._cache.get(key)
        if hit and time.time() - hit[0] < 600:
            return hit[1]
        total, items = search_repositories(
            query, sort=sort, limit=30, page=page)
        base = (page - 1) * 30
        from .translate import translate_repo_names_and_descriptions
        names, descs = translate_repo_names_and_descriptions(
            items, self.lang_var.get())
        result = (total, [card_from_repo(r, base + i + 1, desc=d, name=n)
                           for i, (r, n, d) in enumerate(zip(items, names, descs))])
        self._cache[key] = (time.time(), result)
        return result

    def _api_chart(self, chart_id, page):
        from .cli import chart_query, search_repositories
        key = ("c", chart_id, page)
        hit = self._cache.get(key)
        if hit and time.time() - hit[0] < 600:
            return hit[1]
        total, items = search_repositories(chart_query(chart_id),
                                           limit=30, page=page)
        base = (page - 1) * 30
        from .translate import translate_repo_names_and_descriptions
        names, descs = translate_repo_names_and_descriptions(
            items, self.lang_var.get())
        result = (total, [card_from_repo(r, base + i + 1, desc=d, name=n)
                           for i, (r, n, d) in enumerate(zip(items, names, descs))])
        self._cache[key] = (time.time(), result)
        return result

    def _fetch(self, heading, fn, append=False):
        if self.busy:
            return
        self.busy = True
        self._progress = -1
        if append:
            self._set_status("正在加载更多…", busy=True)
        else:
            self._skeleton(heading)
            self._set_status("加载中…", busy=True)

        def work():
            try:
                self.queue.put(("cards", heading, fn(), append))
            except Exception as exc:  # 网络/限流：弹窗说明，窗口不关
                self.queue.put(("error", heading, exc, append))

        threading.Thread(target=work, daemon=True).start()

    # ---------- 下载 / 代码 / 打开 ----------
    def _open(self, url):
        if url:
            webbrowser.open(url)
            self._set_status("已在浏览器打开")

    def _download(self, card):
        if not card or self.busy:
            return
        if not self.messagebox.askyesno(
                TITLE, f"下载并安装 {card['name']} 的最新版到本地（桌面/开始菜单快捷方式）？"):
            return
        self.busy = True
        self._progress = -1
        self._set_status(f"正在准备下载 {card['name']}…", busy=True)
        threading.Thread(target=self._download_work, args=(card,),
                         daemon=True).start()

    def _download_work(self, card):
        """流式下载并汇报进度；无 Release 包时回退源码 ZIP。"""
        import os
        import urllib.request

        from .cli import (audit_app, detect_os, latest_assets, pick_asset,
                          resolve_app)
        try:
            app = resolve_app(card["id"])
            if not app:
                raise ValueError(f"无法识别软件：{card['id']}")
            audit = audit_app(app)
            if not audit["can_download"]:
                raise ValueError(
                    f"安全审核 {audit['score']}/100 高风险，已拦截安装")
            tag, assets = latest_assets(app)
            asset = pick_asset(assets, detect_os())
            if asset:
                url, name = asset["url"], asset["name"]
            else:
                url = app["zip"]
                name = card["id"].split("/")[-1] + "-source.zip"
            dest = Path.home() / "Downloads"
            dest.mkdir(parents=True, exist_ok=True)
            out = dest / name
            headers = {"User-Agent": "github-app-store"}
            from . import auth as _auth
            _token = _auth.get_token()
            if _token and "api.github.com" in url:
                headers["Authorization"] = "Bearer " + _token
            req = urllib.request.Request(url, headers=headers)
            done = 0
            with urllib.request.urlopen(req, timeout=300) as resp, \
                    open(out, "wb") as fh:
                total = int(resp.headers.get("Content-Length") or 0)
                last = 0.0
                while True:
                    chunk = resp.read(1 << 16)
                    if not chunk:
                        break
                    fh.write(chunk)
                    done += len(chunk)
                    now = time.time()
                    if now - last > 0.12:
                        last = now
                        self.queue.put(("progress", card["name"],
                                        (done, total), False))
            from . import updates
            if name.endswith("-source.zip"):
                raise ValueError("该软件暂无本机安装包，只有源码包，不能安装")
            result = updates.install_package(
                card["id"], card["name"], out,
                version=(tag or "").lstrip("v"))
            where = ("已打开系统安装程序，按提示完成安装"
                     if result.get("installer_launched")
                     else f"已安装到本地：{result['path']}")
            text = (f"{card['name']} {tag or ''}\n{url}\n"
                    f"已下载：{out}（{done / 1048576:.1f} MB）\n{where}\n")
            self.queue.put(("download", card["name"], (0, text), False))
        except Exception as exc:
            self.queue.put(("download", card["name"],
                            (1, f"下载失败：{type(exc).__name__}: {exc}\n"),
                            False))

    def _show_code(self):
        card = self.current
        if not card or self.busy:
            return
        self.busy = True
        self._progress = -1
        self._set_status("正在加载代码列表…", busy=True)
        argv = build_argv("code", {"app": card["id"], "code_path": ""},
                          self.lang_var.get())

        def work():
            self.queue.put(("code", card["name"], run_cli(argv), False))

        threading.Thread(target=work, daemon=True).start()

    def _poll(self):
        try:
            kind, title, payload, append = self.queue.get_nowait()
        except queue.Empty:
            pass
        else:
            if kind == "progress":
                done, total = payload
                if total:
                    self._progress = done / total
                    self._set_status(
                        f"下载中 {title}：{done / 1048576:.1f} / "
                        f"{total / 1048576:.1f} MB（{done * 100 // total}%）",
                        busy=True)
                else:
                    self._set_status(
                        f"下载中 {title}：{done / 1048576:.1f} MB", busy=True)
            else:
                self.busy = False
                self._progress = None
                self._skeleton_cvs = []
                if kind == "cards":
                    total, cards = payload
                    self._total = total
                    shown = len(self.cards) + len(cards) if append else len(cards)
                    self._show_cards(
                        cards, title,
                        f"共 {format_count(total)} 个结果 · 已显示 {shown} 个"
                        " · 点卡片看详情", append=append)
                    self._set_status("就绪")
                elif kind == "error":
                    if not append:
                        self._show_cards([], title, "加载失败")
                    self._set_status("加载失败，检查网络后重试")
                    self.messagebox.showwarning(
                        TITLE, "从 GitHub 加载失败（可能是网络或 API 限流，"
                               f"稍等一分钟再试）：\n{payload}")
                elif kind in ("download", "code"):
                    code, text = payload
                    self.d_output.delete("1.0", "end")
                    self.d_output.insert("1.0", text or "（无输出）\n")
                    if self.current and self.current["name"] == title:
                        self._goto("detail")
                    self._set_status(
                        "下载完成，去 Downloads 文件夹查看"
                        if kind == "download" and code == 0
                        else f"完成（退出码 {code}）")
                    if kind == "download":
                        self._toast_msg(
                            "下载完成 · 已保存到 Downloads" if code == 0
                            else "下载未完成，请看输出区", ok=code == 0)
        self.root.after(100, self._poll)

    # 兼容旧接口
    def values(self):
        return {"query": self._query(),
                "app": (self.current or {}).get("id", ""),
                "chart": "top", "code_path": ""}


def _log_exception(exc_type, exc, tb):
    """窗口内回调异常写日志并弹窗，不让整个窗口闪退消失。"""
    import datetime
    import os
    import tempfile
    import traceback

    text = "".join(traceback.format_exception(exc_type, exc, tb))
    log = None
    for d in (os.getcwd(), os.path.expanduser("~"), tempfile.gettempdir()):
        try:
            log = os.path.join(d, "github-app-store.log")
            with open(log, "a", encoding="utf-8", errors="replace") as f:
                f.write(f"[{datetime.datetime.now().isoformat(timespec='seconds')}] "
                        f"窗口内错误:\n{text}\n")
            break
        except Exception:
            log = None
    try:
        from tkinter import messagebox

        messagebox.showerror(
            TITLE, f"出错了，窗口不会关闭，可继续使用。\n\n{exc_type.__name__}: {exc}\n"
                   f"日志：{log or '（未能写入日志）'}")
    except Exception:
        pass


def create_app(root=None):
    import tkinter as tk

    root = root or tk.Tk()
    root.report_callback_exception = _log_exception
    return App(root)


def main():
    app = create_app()
    app.root.mainloop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
