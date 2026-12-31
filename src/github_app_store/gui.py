"""GitHub 应用商店 图形界面：双击 exe 打开窗口；带参数运行时仍走命令行（见 pack_entry.py）。"""
from __future__ import annotations

import contextlib
import io
import queue
import sys
import threading
import webbrowser
from pathlib import Path

from .cli import main as _cli_main

TITLE = 'GitHub 应用商店'
SUBTITLE = '搜全 GitHub 软件、看榜单与代码、一键下载适合本机系统的最新版；我们的 9 个软件置顶。下载到当前文件夹。'
FIELDS = [{'key': 'query', 'label': '搜索关键词', 'hint': '如 yt-dlp、ai chat'}, {'key': 'app', 'label': '软件名 / owner/repo', 'default': 'agent-guard', 'hint': '置顶软件名或 owner/repo'}, {'key': 'chart', 'label': '榜单', 'kind': 'combo', 'choices': ['top', 'ai', 'security', 'productivity', 'system', 'dev', 'game', 'media', 'rising'], 'default': 'top'}, {'key': 'code_path', 'label': '代码路径（可空）', 'hint': '如 README.md、src'}]
ACTIONS = [('pinned', '📌 我们的软件', False), ('charts', '🏆 榜单列表', False), ('chart', '看榜单', False), ('search', '🔍 搜索全 GitHub', False), ('show', '软件详情', False), ('code', '看代码', False), ('download', '⬇️ 一键下载最新版', True), ('online', '🌐 打开在线商店', False)]  # (id, 按钮文字, 是否需确认)
SPECIAL_URLS = {'online': 'https://3141156041-create.github.io/github-app-store/'}
LANGS = ["zh-CN", "en", "ja", "ko", "es", "fr", "de", "pt", "ru", "ar"]


def _lang(lang, zh="zh-CN"):
    return zh if lang == "zh-CN" else lang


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
        return base + ["download", app, "--dest", str(Path.home() / "Downloads")]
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


# ---------------- Mac App Store 式商店界面 ----------------
# 侧边栏导航 + 卡片列表 + 详情页 + 下载按钮；启动只读本地目录、不联网，
# 搜索/榜单/下载在后台线程跑，异常弹窗+写日志，窗口不闪退。

from .cli import apps as _pinned_apps, tagline as _tagline, ui as _ui

ACCENT = "#0071e3"
SIDEBAR_BG = "#ececf0"
MAIN_BG = "#ffffff"
CARD_BG = "#ffffff"
TEXT = "#1d1d1f"
MUTED = "#6e6e73"
LINE = "#e3e3e8"
NAV = [("discover", "🧭  发现"), ("charts", "🏆  榜单"),
       ("security", "🛡  安全防护"), ("ai", "🤖  AI 工具"),
       ("productivity", "⚡  效率生活"), ("system", "🖥  系统工具"),
       ("online", "🌐  在线商店")]
CHART_LABELS = [("top", "热门总榜"), ("ai", "AI"), ("security", "安全"),
                ("productivity", "效率"), ("system", "系统命令行"),
                ("dev", "开发工具"), ("game", "游戏"), ("media", "影音"),
                ("rising", "近30天新星")]
_PALETTE = ["#7c5cff", "#0071e3", "#34c759", "#ff9500", "#ff2d55",
            "#5ac8fa", "#af52de", "#ffcc00", "#64d2ff"]


def pinned_cards(lang="zh-CN", category=None):
    """本地置顶软件 -> 统一卡片数据（不联网，启动即显示）。"""
    cards = []
    for a in _pinned_apps():
        if category and a["cat"] != category:
            continue
        cards.append({
            "id": a["id"], "name": a["id"], "glyph": a.get("glyph", "App"),
            "color": a.get("color", ACCENT), "tagline": _tagline(a, lang),
            "desc": a["desc_zh"] if lang == "zh-CN" else a["desc_en"],
            "features": a["feat_zh"] if lang == "zh-CN" else a["feat_en"],
            "cat": a["cat"], "repo": a["repo"], "releases": a["releases"],
            "meta": "📌 置顶 · 3141156041-create", "pinned": True})
    return cards


def card_from_repo(r):
    """GitHub Search API 仓库 -> 统一卡片数据。"""
    name = r.get("full_name", "?")
    lic = (r.get("license") or {}).get("spdx_id") or ""
    meta = " · ".join(x for x in [f"★ {r.get('stargazers_count', 0)}",
                                   f"⑂ {r.get('forks_count', 0)}",
                                   r.get("language") or "", lic] if x)
    return {"id": name, "name": name,
            "glyph": "".join(w[0].upper() for w in name.split("/")[-1]
                             .replace("-", " ").replace("_", " ").split()[:2]) or "App",
            "color": _PALETTE[abs(hash(name)) % len(_PALETTE)],
            "tagline": r.get("description") or "（暂无简介）",
            "desc": r.get("description") or "（暂无简介）",
            "features": (["话题：" + ", ".join(r["topics"])] if r.get("topics") else []),
            "cat": "", "repo": r.get("html_url", ""),
            "releases": (r.get("html_url", "") + "/releases"),
            "meta": meta, "pinned": False}


class App:
    """Mac App Store 式窗口：侧边栏 / 卡片列表 / 详情页。"""

    def __init__(self, root):
        import tkinter as tk
        from tkinter import messagebox, ttk

        self.tk, self.ttk, self.messagebox = tk, ttk, messagebox
        self.root = root
        root.title(TITLE)
        root.minsize(920, 600)
        root.geometry("1120x740")
        root.configure(bg=MAIN_BG)
        self.queue = queue.Queue()
        self.busy = False
        self.cards = []
        self.current = None
        self.nav_buttons = {}

        # ---- 左侧边栏 ----
        side = tk.Frame(root, bg=SIDEBAR_BG, width=212)
        side.pack(side="left", fill="y")
        side.pack_propagate(False)
        tk.Label(side, text="App Store", bg=SIDEBAR_BG, fg=TEXT,
                 font=("", 20, "bold")).pack(anchor="w", padx=18, pady=(18, 0))
        tk.Label(side, text="GitHub 软件商店", bg=SIDEBAR_BG, fg=MUTED,
                 font=("", 11)).pack(anchor="w", padx=18, pady=(0, 14))
        for key, label in NAV:
            btn = tk.Label(side, text=label, bg=SIDEBAR_BG, fg=TEXT,
                           font=("", 13), anchor="w", padx=12, pady=7,
                           cursor="hand2")
            btn.pack(fill="x", padx=10, pady=1)
            btn.bind("<Button-1>", lambda _e, k=key: self._nav(k))
            self.nav_buttons[key] = btn
        tk.Label(side, text="语言 / Language", bg=SIDEBAR_BG, fg=MUTED,
                 font=("", 10)).pack(anchor="w", padx=18, pady=(18, 2))
        self.lang_var = tk.StringVar(value="zh-CN")
        lang_box = ttk.Combobox(side, textvariable=self.lang_var, values=LANGS,
                                state="readonly", width=12)
        lang_box.pack(anchor="w", padx=18)
        lang_box.bind("<<ComboboxSelected>>", lambda _e: self._nav("discover"))
        tk.Label(side, text="我们的 9 个软件置顶\n可搜全 GitHub", bg=SIDEBAR_BG,
                 fg=MUTED, font=("", 10), justify="left").pack(
                     anchor="w", padx=18, pady=16)

        # ---- 右侧主区（列表页 / 详情页叠放切换）----
        main = tk.Frame(root, bg=MAIN_BG)
        main.pack(side="left", fill="both", expand=True)
        self.list_page = tk.Frame(main, bg=MAIN_BG)
        self.detail_page = tk.Frame(main, bg=MAIN_BG)
        for page in (self.list_page, self.detail_page):
            page.place(relx=0, rely=0, relwidth=1, relheight=1)
        self._build_list_page()
        self._build_detail_page()
        self.list_page.tkraise()
        self._nav("discover")
        self.root.after(120, self._poll)

    # ---------- 列表页 ----------
    def _build_list_page(self):
        tk = self.tk
        head = tk.Frame(self.list_page, bg=MAIN_BG)
        head.pack(fill="x", padx=26, pady=(20, 6))
        self.heading = tk.Label(head, text="发现", bg=MAIN_BG, fg=TEXT,
                                font=("", 26, "bold"))
        self.heading.pack(side="left")
        search = tk.Frame(head, bg="#f0f0f4", highlightthickness=1,
                          highlightbackground=LINE)
        search.pack(side="right")
        tk.Label(search, text="🔍", bg="#f0f0f4", fg=MUTED).pack(side="left", padx=(8, 0))
        self.search_var = tk.StringVar()
        entry = tk.Entry(search, textvariable=self.search_var, width=26,
                         relief="flat", bg="#f0f0f4", fg=TEXT, font=("", 12),
                         insertbackground=TEXT)
        entry.pack(side="left", ipady=6, padx=(2, 8))
        entry.bind("<Return>", lambda _e: self._search())
        self._pill(head, "搜索全 GitHub", self._search).pack(side="right", padx=(0, 10))
        self.subheading = tk.Label(self.list_page, text="", bg=MAIN_BG, fg=MUTED,
                                   font=("", 12))
        self.subheading.pack(anchor="w", padx=26)
        self.chips = tk.Frame(self.list_page, bg=MAIN_BG)
        self.chips.pack(fill="x", padx=26, pady=(8, 0))
        # 可滚动卡片区
        wrap = tk.Frame(self.list_page, bg=MAIN_BG)
        wrap.pack(fill="both", expand=True, padx=18, pady=10)
        self.canvas = tk.Canvas(wrap, bg=MAIN_BG, highlightthickness=0)
        bar = self.ttk.Scrollbar(wrap, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=bar.set)
        bar.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)
        self.card_box = tk.Frame(self.canvas, bg=MAIN_BG)
        self._win = self.canvas.create_window((0, 0), window=self.card_box, anchor="nw")
        self.card_box.bind("<Configure>", lambda _e: self.canvas.configure(
            scrollregion=self.canvas.bbox("all")))
        self.canvas.bind("<Configure>", lambda e: self.canvas.itemconfigure(
            self._win, width=e.width))
        self.canvas.bind_all("<MouseWheel>", self._wheel)
        self.status = tk.Label(self.list_page, text="就绪", bg=MAIN_BG, fg=MUTED,
                               font=("", 11))
        self.status.pack(anchor="w", padx=26, pady=(0, 12))

    def _wheel(self, event):
        try:
            self.canvas.yview_scroll(-1 if event.delta > 0 else 1, "units")
        except Exception:
            pass

    def _pill(self, parent, text, command, primary=False):
        btn = self.tk.Label(parent, text=text, cursor="hand2",
                            bg=ACCENT if primary else "#f0f0f4",
                            fg="#ffffff" if primary else ACCENT,
                            font=("", 12, "bold"), padx=16, pady=5)
        btn.bind("<Button-1>", lambda _e: command())
        return btn

    def _show_cards(self, cards, heading, sub=""):
        tk = self.tk
        self.cards = cards
        self.heading.config(text=heading)
        self.subheading.config(text=sub)
        for child in self.card_box.winfo_children():
            child.destroy()
        if not cards:
            tk.Label(self.card_box, text="没有找到软件，换个关键词试试。",
                     bg=MAIN_BG, fg=MUTED, font=("", 13)).pack(pady=40)
        for card in cards:
            self._card_row(card)
        self.canvas.yview_moveto(0)
        self.list_page.tkraise()

    def _card_row(self, card):
        tk = self.tk
        row = tk.Frame(self.card_box, bg=CARD_BG, cursor="hand2")
        row.pack(fill="x", padx=8, pady=6)
        icon = tk.Label(row, text=card["glyph"], bg=card["color"], fg="#ffffff",
                        font=("", 17, "bold"), width=4, height=2)
        icon.pack(side="left", padx=(8, 14), pady=8)
        mid = tk.Frame(row, bg=CARD_BG)
        mid.pack(side="left", fill="x", expand=True)
        tk.Label(mid, text=card["name"], bg=CARD_BG, fg=TEXT,
                 font=("", 15, "bold"), anchor="w").pack(fill="x")
        tk.Label(mid, text=card["tagline"], bg=CARD_BG, fg=MUTED,
                 font=("", 12), anchor="w", wraplength=560,
                 justify="left").pack(fill="x")
        tk.Label(mid, text=card["meta"], bg=CARD_BG, fg=MUTED,
                 font=("", 11), anchor="w").pack(fill="x", pady=(2, 0))
        get = self._pill(row, "获取", lambda c=card: self._download(c))
        get.pack(side="right", padx=12)
        detail = self._pill(row, "详情 ›", lambda c=card: self.show_detail(c))
        detail.pack(side="right")
        for widget in (row, icon, mid, *mid.winfo_children()):
            widget.bind("<Button-1>", lambda _e, c=card: self.show_detail(c))
        tk.Frame(self.card_box, bg=LINE, height=1).pack(fill="x", padx=16)

    # ---------- 详情页 ----------
    def _build_detail_page(self):
        tk = self.tk
        page = self.detail_page
        top = tk.Frame(page, bg=MAIN_BG)
        top.pack(fill="x", padx=26, pady=(18, 4))
        self._pill(top, "‹ 返回", lambda: self.list_page.tkraise()).pack(side="left")
        hero = tk.Frame(page, bg=MAIN_BG)
        hero.pack(fill="x", padx=26, pady=14)
        self.d_icon = tk.Label(hero, text="App", fg="#ffffff",
                               font=("", 26, "bold"), width=5, height=3)
        self.d_icon.pack(side="left", padx=(0, 20))
        info = tk.Frame(hero, bg=MAIN_BG)
        info.pack(side="left", fill="x", expand=True)
        self.d_name = tk.Label(info, text="", bg=MAIN_BG, fg=TEXT,
                               font=("", 24, "bold"), anchor="w")
        self.d_name.pack(fill="x")
        self.d_tag = tk.Label(info, text="", bg=MAIN_BG, fg=MUTED,
                              font=("", 13), anchor="w", wraplength=640,
                              justify="left")
        self.d_tag.pack(fill="x", pady=(2, 4))
        self.d_meta = tk.Label(info, text="", bg=MAIN_BG, fg=MUTED,
                               font=("", 12), anchor="w")
        self.d_meta.pack(fill="x")
        actions = tk.Frame(page, bg=MAIN_BG)
        actions.pack(fill="x", padx=26, pady=6)
        self._pill(actions, "⬇  下载最新版", lambda: self._download(self.current),
                   primary=True).pack(side="left")
        self._pill(actions, "看代码", self._show_code).pack(side="left", padx=10)
        self._pill(actions, "打开仓库", lambda: self._open(
            (self.current or {}).get("repo"))).pack(side="left")
        self._pill(actions, "全部版本", lambda: self._open(
            (self.current or {}).get("releases"))).pack(side="left", padx=10)
        tk.Label(page, text="简介", bg=MAIN_BG, fg=TEXT,
                 font=("", 16, "bold")).pack(anchor="w", padx=26, pady=(14, 4))
        self.d_desc = tk.Label(page, text="", bg=MAIN_BG, fg=TEXT,
                               font=("", 13), anchor="w", wraplength=820,
                               justify="left")
        self.d_desc.pack(fill="x", padx=26)
        self.d_feat = tk.Label(page, text="", bg=MAIN_BG, fg=MUTED,
                               font=("", 12), anchor="w", wraplength=820,
                               justify="left")
        self.d_feat.pack(fill="x", padx=26, pady=(8, 0))
        self.d_output = tk.Text(page, wrap="word", height=9, relief="flat",
                                bg="#f5f5f7", fg=TEXT, font=("", 11))
        self.d_output.pack(fill="both", expand=True, padx=26, pady=16)
        self.d_output.insert("1.0", "点「看代码」在这里浏览源码文件；点「下载最新版」下载到 Downloads 文件夹。\n")
        self.d_status = tk.Label(page, text="", bg=MAIN_BG, fg=MUTED,
                                 font=("", 11))
        self.d_status.pack(anchor="w", padx=26, pady=(0, 12))

    def show_detail(self, card):
        if not card:
            return
        self.current = card
        self.d_icon.config(text=card["glyph"], bg=card["color"])
        self.d_name.config(text=card["name"])
        self.d_tag.config(text=card["tagline"])
        self.d_meta.config(text=card["meta"])
        self.d_desc.config(text=card["desc"])
        self.d_feat.config(text="\n".join("• " + f for f in card["features"]))
        self.d_status.config(text="")
        self.detail_page.tkraise()

    # ---------- 导航 / 搜索 / 榜单 ----------
    def _mark_nav(self, key):
        for k, btn in self.nav_buttons.items():
            btn.config(bg="#d8d8de" if k == key else SIDEBAR_BG,
                       font=("", 13, "bold" if k == key else "normal"))

    def _nav(self, key):
        if key == "online":
            self._open(SPECIAL_URLS["online"])
            return
        self._mark_nav(key)
        for child in self.chips.winfo_children():
            child.destroy()
        lang = self.lang_var.get()
        if key == "discover":
            self._show_cards(pinned_cards(lang), "发现",
                             "我们的 9 个软件置顶 · 点卡片看详情，点「获取」直接下载")
            self._set_status("就绪")
        elif key == "charts":
            for chart_id, label in CHART_LABELS:
                self._pill(self.chips, label,
                           lambda c=chart_id: self._chart(c)).pack(
                               side="left", padx=(0, 8))
            self._chart("top")
        else:
            label = dict(NAV)[key].split()[-1]
            self._show_cards(pinned_cards(lang, key), label,
                             "点卡片看详情，点「获取」直接下载")
            self._set_status("就绪")

    def _search(self):
        query = self.search_var.get().strip()
        if not query:
            self._nav("discover")
            return
        self._mark_nav("")
        self._fetch(f"搜索：{query}",
                    lambda: self._api_search(query))

    def _chart(self, chart_id):
        label = dict(CHART_LABELS).get(chart_id, chart_id)
        self._fetch(f"榜单 · {label}", lambda: self._api_chart(chart_id))

    def _api_search(self, query):
        from .cli import search_repositories

        _total, items = search_repositories(query, limit=30)
        return [card_from_repo(r) for r in items]

    def _api_chart(self, chart_id):
        from .cli import chart_query, search_repositories

        _total, items = search_repositories(chart_query(chart_id), limit=30)
        return [card_from_repo(r) for r in items]

    def _fetch(self, heading, fn):
        if self.busy:
            return
        self.busy = True
        self._show_cards([], heading, "正在从 GitHub 加载…")
        self._set_status("加载中…")

        def work():
            try:
                self.queue.put(("cards", heading, fn()))
            except Exception as exc:  # 网络/限流：弹窗说明，窗口不关
                self.queue.put(("error", heading, exc))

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
                TITLE, f"下载 {card['name']} 的最新版到 Downloads 文件夹？"):
            return
        self.busy = True
        self._set_status(f"正在下载 {card['name']}…（大文件可能较久）")
        argv = build_argv("download", {"app": card["id"]}, self.lang_var.get())

        def work():
            self.queue.put(("download", card["name"], run_cli(argv)))

        threading.Thread(target=work, daemon=True).start()

    def _show_code(self):
        card = self.current
        if not card or self.busy:
            return
        self.busy = True
        self.d_status.config(text="正在加载代码列表…")
        argv = build_argv("code", {"app": card["id"], "code_path": ""},
                          self.lang_var.get())

        def work():
            self.queue.put(("code", card["name"], run_cli(argv)))

        threading.Thread(target=work, daemon=True).start()

    def _set_status(self, text):
        self.status.config(text=text)
        if hasattr(self, "d_status"):
            self.d_status.config(text=text)

    def _poll(self):
        try:
            kind, title, payload = self.queue.get_nowait()
        except queue.Empty:
            pass
        else:
            self.busy = False
            if kind == "cards":
                self._show_cards(payload, title,
                                 f"共 {len(payload)} 个软件 · 点卡片看详情")
                self._set_status("就绪")
            elif kind == "error":
                self._show_cards([], title, "加载失败")
                self._set_status("加载失败，检查网络后重试")
                self.messagebox.showwarning(
                    TITLE, f"从 GitHub 加载失败（可能是网络或 API 限流，"
                           f"稍等一分钟再试）：\n{payload}")
            elif kind in ("download", "code"):
                code, text = payload
                self.d_output.delete("1.0", "end")
                self.d_output.insert("1.0", text or "（无输出）\n")
                self.detail_page.tkraise()
                self._set_status("下载完成，去 Downloads 文件夹查看"
                                 if kind == "download" and code == 0
                                 else f"完成（退出码 {code}）")
                if kind == "download":
                    self.messagebox.showinfo(
                        TITLE, "下载完成，已保存到 Downloads 文件夹。"
                        if code == 0 else f"下载未完成：\n{text[-400:]}")
        self.root.after(120, self._poll)

    # 兼容旧接口
    def values(self):
        return {"query": self.search_var.get(),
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
