# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-f57d2a4b-86f2dc2a
"""Clean Clean minimal store page (single-file HTML template).

White, quiet, lots of whitespace: light sidebar, hairline separators,
rounded app icons and pill "Get" buttons. No flashy effects.
``__CATALOG_JSON__`` is replaced with the built-in catalog at render time.
"""

HTML = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>GitHub 软件商店</title>
<link rel="preconnect" href="https://api.github.com">
<link rel="preconnect" href="https://github.com">
<link rel="dns-prefetch" href="https://objects.githubusercontent.com">
<link rel="dns-prefetch" href="https://release-assets.githubusercontent.com">
<link rel="icon" href="data:image/svg+xml,__ICON_URI__">
<style>
:root{
  --bg:#fff; --side:#f5f5f7; --text:#1d1d1f; --sub:#86868b; --line:#e8e8ed;
  --blue:#0071e3; --link:#0066cc; --pill:#f0f0f5; --hover:#ececf1; --sel:#e3e3ea;
  --search:#e8e8ed; --card:#fbfbfd;
}
@media (prefers-color-scheme:dark){
  :root{--bg:#1c1c1e;--side:#242426;--text:#f5f5f7;--sub:#98989f;--line:#38383a;
  --link:#2997ff;--pill:#3a3a3c;--hover:#323234;--sel:#3a3a3c;--search:#3a3a3c;--card:#242426}
}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%}
body{font-family:system-ui,"Segoe UI","Microsoft YaHei",sans-serif;
  background:var(--bg);color:var(--text);-webkit-font-smoothing:antialiased;font-size:14px}
button{font:inherit;cursor:pointer;background:none;border:0;color:inherit}
a{color:var(--link);text-decoration:none}
a:hover{text-decoration:underline}
#app{display:flex;height:100vh;overflow:hidden}

/* ---------- sidebar ---------- */
#side{width:236px;flex:0 0 236px;background:var(--side);border-right:1px solid var(--line);
  padding:18px 14px;display:flex;flex-direction:column;gap:2px;overflow-y:auto}
#side .brand{display:flex;gap:11px;align-items:center;padding:2px 8px 16px}
#side .brand .bicon{width:44px;height:44px;border-radius:10px;overflow:hidden;flex:0 0 44px}
#side .brand .bicon svg{width:100%;height:100%;display:block}
#side .brand b{font-size:15px;font-weight:700;letter-spacing:-.01em;display:block}
#side .brand span{display:block;font-size:11px;font-weight:400;color:var(--sub);margin-top:2px}
.sidebtn{display:block;width:100%;text-align:left;padding:6px 10px;border-radius:7px;
  font-size:13px;color:var(--link)}
.sidebtn:hover{background:var(--hover)}
.sidebtn:disabled{color:var(--sub)}
.nav .badge{margin-inline-start:auto;background:var(--blue);color:#fff;font-size:11px;
  font-weight:700;border-radius:999px;padding:1px 8px}
.get.upd{background:var(--blue);color:#fff}
.get.upd:hover{opacity:.88}
.get.ghostbtn{background:transparent;color:var(--sub);box-shadow:inset 0 0 0 1px var(--line)}
.st-upd{color:var(--link);font-weight:700}
.updbar{display:flex;gap:10px;margin-top:18px;flex-wrap:wrap}
.banner{display:none;background:var(--pill);border-radius:12px;padding:12px 16px;
  margin-bottom:22px;font-size:13px;align-items:center;gap:12px}
.banner.show{display:flex}
.banner b{flex:1}
.searchbox{position:relative;margin:0 2px 16px}
.searchbox svg{position:absolute;left:9px;top:50%;transform:translateY(-50%);opacity:.45}
.searchbox input{width:100%;border:0;outline:0;background:var(--search);border-radius:8px;
  padding:7px 10px 7px 30px;font-size:13px;color:var(--text)}
.searchbox input::placeholder{color:var(--sub)}
.nav{display:flex;align-items:center;gap:9px;width:100%;text-align:left;padding:6px 10px;
  border-radius:7px;font-size:14px;color:var(--text)}
.nav:hover{background:var(--hover)}
.nav.on{background:var(--sel);font-weight:600}
.nav svg{flex:0 0 auto;opacity:.75}
.sidehead{font-size:11px;font-weight:600;color:var(--sub);padding:16px 10px 5px}
#side .spacer{flex:1}
#lang{width:100%;border:1px solid var(--line);background:var(--bg);color:var(--text);
  border-radius:8px;padding:6px 8px;font-size:13px;outline:0}
.sidefoot{font-size:11px;color:var(--sub);padding:10px 10px 0;line-height:1.5}
/* ---------- main ---------- */
#main{flex:1;overflow-y:auto;scroll-behavior:smooth}
.page{max-width:1020px;margin:0 auto;padding:36px 44px 64px;animation:fade .18s ease}
@keyframes fade{from{opacity:0}to{opacity:1}}
h1{font-size:32px;font-weight:700;letter-spacing:-.02em}
.lede{color:var(--sub);font-size:15px;margin-top:6px}
section{margin-top:38px}
.sec-head{display:flex;align-items:baseline;justify-content:space-between;
  border-bottom:1px solid var(--line);padding-bottom:10px;margin-bottom:6px}
.sec-head h2{font-size:21px;font-weight:700;letter-spacing:-.01em}
.sec-head .hint{font-size:12px;color:var(--sub)}
.grid{display:grid;grid-template-columns:1fr 1fr;column-gap:44px}
.row{display:flex;align-items:center;gap:14px;padding:14px 2px;border-bottom:1px solid var(--line);
  text-align:left;width:100%}
.row:hover .rname{color:var(--link)}
.icon{width:62px;height:62px;flex:0 0 62px;border-radius:14px;display:flex;align-items:center;
  justify-content:center;color:#fff;font-weight:700;font-size:19px;letter-spacing:.02em;
  box-shadow:inset 0 0 0 1px rgba(0,0,0,.06);overflow:hidden}
.icon img{width:100%;height:100%;object-fit:cover}
.rmid{flex:1;min-width:0}
.rname{font-size:15px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.rtag{font-size:13px;color:var(--sub);margin-top:2px;display:-webkit-box;-webkit-line-clamp:2;
  -webkit-box-orient:vertical;overflow:hidden;line-height:1.35}
.rmeta{font-size:12px;color:var(--sub);margin-top:3px}
.trnote{font-size:12px;color:var(--sub);margin-top:10px}
.trnote button{color:var(--link);font-size:12px}
.btns{display:flex;gap:6px;flex:none}.get{flex:0 0 auto;background:var(--pill);color:var(--link);font-weight:700;font-size:13px;
  border-radius:999px;padding:6px 20px;min-width:74px}
.get:hover{background:var(--hover)}
.get:disabled{color:var(--sub);cursor:default}
.rank{width:26px;flex:0 0 26px;text-align:center;font-size:17px;font-weight:600;color:var(--sub)}
.tabs{display:flex;flex-wrap:wrap;gap:8px;margin-top:20px}
.tab{padding:6px 15px;border-radius:999px;background:var(--pill);font-size:13px;font-weight:500}
.tab:hover{background:var(--hover)}
.tab.on{background:var(--text);color:var(--bg)}
.note{color:var(--sub);font-size:13px;padding:26px 2px;text-align:center}
.more[hidden]{display:none}
.more{display:block;margin:22px auto 0;color:var(--link);font-size:14px;font-weight:500}
footer{color:var(--sub);font-size:12px;border-top:1px solid var(--line);
  margin-top:48px;padding-top:16px}
/* ---------- detail ---------- */
.back{color:var(--link);font-size:14px;margin-bottom:22px;display:inline-block}
.dhead{display:flex;gap:24px;align-items:center}
.dicon{width:124px;height:124px;flex:0 0 124px;border-radius:27px;font-size:38px}
.dhead h1{font-size:28px}
.dhead .lede{margin-top:4px}
.dactions{display:flex;gap:10px;margin-top:16px;align-items:center}
.get.big{background:var(--blue);color:#fff;padding:8px 30px;font-size:14px}
.get.big:hover{opacity:.88}
.ghost{border:1px solid var(--line);border-radius:999px;padding:7px 18px;font-size:13px;font-weight:500}
.ghost:hover{background:var(--hover)}
.desc{font-size:15px;line-height:1.65;margin-top:8px;max-width:760px}
.feats{list-style:none;margin-top:6px}
.feats li{padding:9px 2px;border-bottom:1px solid var(--line);font-size:14px}
.info{display:grid;grid-template-columns:repeat(4,1fr);gap:0;margin-top:8px}
.info div{padding:12px 14px 12px 0;border-bottom:1px solid var(--line)}
.info dt{font-size:11px;color:var(--sub);text-transform:uppercase;letter-spacing:.04em}
.info dd{font-size:14px;font-weight:600;margin-top:3px;word-break:break-all}
.safety{display:inline-flex;align-items:center;gap:4px;font-size:11.5px;font-weight:700;
  border-radius:999px;padding:2px 9px;vertical-align:1px}
.safety.safe{background:rgba(36,138,61,.13);color:#248a3d}
.safety.caution{background:rgba(217,119,6,.14);color:#b45309}
.safety.risky{background:rgba(215,0,21,.12);color:#d70015}
@media(prefers-color-scheme:dark){.safety.safe{color:#30d158}.safety.caution{color:#ff9f0a}.safety.risky{color:#ff453a}}
.safebar{height:8px;border-radius:999px;background:var(--pill);overflow:hidden;margin:10px 0 4px;max-width:520px}
.safebar i{display:block;height:100%;border-radius:999px}
.safebar .safe{background:#30d158}.safebar .caution{background:#ff9f0a}.safebar .risky{background:#ff453a}
.safechecks{list-style:none;margin-top:6px;max-width:760px}
.safechecks li{display:flex;gap:8px;padding:7px 2px;border-bottom:1px solid var(--line);font-size:13.5px}
.safechecks .mk{flex:0 0 18px;text-align:center;font-weight:700}
.safechecks .ok{color:#248a3d}.safechecks .bad{color:#d70015}.safechecks .warn{color:#b45309}
.safechecks .pts{margin-left:auto;color:var(--sub);font-size:12px}
.safenote{color:var(--sub);font-size:12px;margin-top:10px;max-width:760px}
.files{list-style:none}
.files li{border-bottom:1px solid var(--line)}
.files button,.files span{display:block;width:100%;text-align:left;padding:9px 2px;font-size:13.5px}
.files button{color:var(--link)}
pre.code{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px;
  font:12.5px/1.55 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;overflow:auto;
  max-height:520px;white-space:pre;margin-top:12px}
/* ---------- app comments / reviews ---------- */
.review{display:flex;gap:12px;padding:14px 2px;border-bottom:1px solid var(--line)}
.review img{width:36px;height:36px;border-radius:50%;flex:0 0 36px}
.review .rbody{flex:1;min-width:0}
.review .rhead{display:flex;gap:8px;align-items:baseline;flex-wrap:wrap}
.review .rhead b{font-size:13.5px}
.review .rhead span{font-size:12px;color:var(--sub)}
.review .rstars{color:#f5a623;font-size:13px;letter-spacing:1px}
.review .rtext{font-size:14px;line-height:1.6;margin-top:3px;white-space:pre-wrap;word-break:break-word}
.review .rtr{font-size:12px;color:var(--sub);margin-top:5px}
.review .rtr button{color:var(--link);font-size:12px}
.rsummary{display:flex;gap:10px;align-items:baseline;margin:4px 0 6px}
.rsummary .ravg{font-size:26px;font-weight:700}
.rsummary .rstars{color:#f5a623;letter-spacing:1px}
.rsummary span{color:var(--sub);font-size:12.5px}
.rform{margin-top:16px;max-width:760px}
.rform textarea{width:100%;border:1px solid var(--line);background:var(--card);
  color:var(--text);border-radius:12px;padding:11px 13px;font:inherit;font-size:14px;
  outline:0;resize:vertical;min-height:76px}
.rform .rrow{display:flex;gap:10px;align-items:center;margin-top:10px;flex-wrap:wrap}
.star-pick{display:flex;gap:2px}
.star-pick button{font-size:22px;color:var(--line);line-height:1;padding:2px}
.star-pick button.on{color:#f5a623}
.starpill{flex:0 0 auto;border:1px solid var(--line);border-radius:999px;
  padding:6px 14px;font-size:13px;font-weight:600;color:var(--sub);background:var(--bg)}
.starpill:hover{border-color:#f5a623;color:#f5a623}
.starpill.on{color:#f5a623;border-color:#f5a623;background:rgba(245,166,35,.1)}
.platbar{display:flex;gap:4px;background:var(--pill);border-radius:999px;
  padding:4px;margin-top:20px;width:max-content;max-width:100%;flex-wrap:wrap}
.platbar button{padding:6px 18px;border-radius:999px;font-size:13.5px;font-weight:600;color:var(--sub)}
.platbar button.on{background:var(--bg);color:var(--text);box-shadow:0 1px 4px rgba(0,0,0,.12)}
.platbadge{display:inline-block;background:var(--pill);color:var(--sub);font-size:11px;
  font-weight:600;border-radius:999px;padding:1px 8px;margin-inline-end:4px}
/* ---------- GitHub account ---------- */
#account{margin:14px 2px 10px;border-top:1px solid var(--line);padding-top:12px}
.acct{display:flex;align-items:center;gap:9px;padding:2px 8px 8px}
.acct img{width:34px;height:34px;border-radius:50%;flex:0 0 34px}
.acct b{display:block;font-size:13px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:150px}
.acct span{display:block;font-size:11px;color:var(--sub)}
.loginbtn{display:flex;align-items:center;justify-content:center;gap:8px;width:100%;
  background:var(--text);color:var(--bg);font-weight:600;font-size:13px;
  border-radius:9px;padding:8px 10px}
.loginbtn:hover{opacity:.88}
.modal{position:fixed;inset:0;background:rgba(0,0,0,.42);display:none;
  align-items:center;justify-content:center;z-index:20;padding:20px}
.modal.show{display:flex}
.sheet{background:var(--bg);color:var(--text);border-radius:16px;max-width:440px;
  width:100%;padding:26px 26px 22px;box-shadow:0 18px 50px rgba(0,0,0,.25);
  max-height:90vh;overflow-y:auto}
.sheet h2{font-size:20px;font-weight:700;letter-spacing:-.01em}
.sheet p{font-size:13.5px;line-height:1.6;color:var(--sub);margin-top:10px}
.sheet .step{margin-top:16px;font-size:13.5px;line-height:1.6}
.sheet input[type=password]{width:100%;border:1px solid var(--line);background:var(--card);
  color:var(--text);border-radius:9px;padding:9px 11px;font-size:13px;outline:0;margin-top:8px}
.sheet .rowbtns{display:flex;gap:9px;margin-top:18px;flex-wrap:wrap}
.sheet .code{font-size:26px;font-weight:700;letter-spacing:.18em;text-align:center;
  background:var(--pill);border-radius:12px;padding:14px;margin-top:14px}
#toast{position:fixed;left:50%;bottom:28px;transform:translate(-50%,16px);background:rgba(29,29,31,.92);
  color:#fff;font-size:13px;padding:10px 18px;border-radius:999px;opacity:0;pointer-events:none;
  transition:.22s ease;max-width:82vw;text-align:center;z-index:9}
#toast.show{opacity:1;transform:translate(-50%,0)}
@media(max-width:820px){#side{display:none}.grid{grid-template-columns:1fr}
  .page{padding:24px 20px 48px}.info{grid-template-columns:1fr 1fr}}
</style>
</head>
<body>
<div id="app">
  <aside id="side">
    <div class="brand"><div class="bicon">__ICON_SVG__</div>
      <div><b id="btitle"></b><span id="bsub"></span></div></div>
    <div class="searchbox">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
      <input id="q" type="search" autocomplete="off">
    </div>
    <div id="nav"></div>
    <button class="sidebtn" id="updsw"></button>
    <div class="spacer"></div>
    <div id="account"></div>
    <select id="lang" aria-label="Language"></select>
    <div class="sidefoot" id="sidefoot"></div>
  </aside>
  <main id="main"><div class="page" id="page"></div></main>
</div>
<div class="modal" id="loginModal"><div class="sheet" id="loginSheet"></div></div>
<div id="toast"></div>
<script>
"use strict";
const CATALOG = __CATALOG_JSON__;
const DESKTOP = __DESKTOP__;
const VERSION = "__VERSION__";
const STORE_REPO = "3141156041-create/github-app-store";
const API = "https://api.github.com";
const LANG_NAMES = {"zh-CN":"简体中文","en":"English","ja":"日本語","ko":"한국어","es":"Español",
  "fr":"Français","de":"Deutsch","pt":"Português","ru":"Русский","ar":"العربية"};
const EXTRA = {
  discover:{"zh-CN":"发现","en":"Discover","ja":"見つける","ko":"둘러보기","es":"Descubrir","fr":"Découvrir","de":"Entdecken","pt":"Descobrir","ru":"Обзор","ar":"اكتشف"},
  get:{"zh-CN":"获取","en":"GET","ja":"入手","ko":"받기","es":"OBTENER","fr":"OBTENIR","de":"LADEN","pt":"OBTER","ru":"СКАЧАТЬ","ar":"احصل"},
  installBtn:{"zh-CN": "安装", "en": "INSTALL", "ja": "インストール", "ko": "설치", "es": "INSTALAR", "fr": "INSTALLER", "de": "INSTALLIEREN", "pt": "INSTALAR", "ru": "УСТАНОВИТЬ", "ar": "تثبيت"},
  installedLabel:{"zh-CN": "已安装", "en": "Installed", "ja": "インストール済み", "ko": "설치됨", "es": "Instalado", "fr": "Installé", "de": "Installiert", "pt": "Instalado", "ru": "Установлено", "ar": "مثبّت"},
  installing:{"zh-CN": "正在安装到本地…", "en": "Installing on this computer…", "ja": "このパソコンにインストール中…", "ko": "이 컴퓨터에 설치 중…", "es": "Instalando en este equipo…", "fr": "Installation sur cet ordinateur…", "de": "Wird auf diesem Computer installiert…", "pt": "Instalando neste computador…", "ru": "Установка на этот компьютер…", "ar": "جارٍ التثبيت على هذا الكمبيوتر…"},
  installedTo:{"zh-CN": "已安装到本地，可从桌面或开始菜单打开", "en": "Installed — open it from the desktop or Start menu", "ja": "インストール完了。デスクトップやスタートメニューから開けます", "ko": "설치 완료. 바탕화면이나 시작 메뉴에서 여세요", "es": "Instalado: ábrelo desde el escritorio o el menú Inicio", "fr": "Installé : ouvrez-le depuis le bureau ou le menu Démarrer", "de": "Installiert — über Desktop oder Startmenü öffnen", "pt": "Instalado: abra pela área de trabalho ou menu Iniciar", "ru": "Установлено — открывайте с рабочего стола или из меню «Пуск»", "ar": "تم التثبيت — افتحه من سطح المكتب أو قائمة ابدأ"},
  uninstallBtn:{"zh-CN": "卸载", "en": "UNINSTALL", "ja": "アンインストール", "ko": "제거", "es": "DESINSTALAR", "fr": "DÉSINSTALLER", "de": "DEINSTALLIEREN", "pt": "DESINSTALAR", "ru": "УДАЛИТЬ", "ar": "إلغاء التثبيت"},
  uninstallConfirm:{"zh-CN": "卸载这个软件？本地安装文件和快捷方式会被删除。", "en": "Uninstall this app? Its local files and shortcuts will be removed.", "ja": "このアプリをアンインストールしますか？ローカルファイルとショートカットが削除されます。", "ko": "이 앱을 제거할까요? 로컬 파일과 바로가기가 삭제됩니다.", "es": "¿Desinstalar esta app? Se borrarán sus archivos locales y accesos directos.", "fr": "Désinstaller cette appli ? Ses fichiers locaux et raccourcis seront supprimés.", "de": "Diese App deinstallieren? Lokale Dateien und Verknüpfungen werden entfernt.", "pt": "Desinstalar este app? Arquivos locais e atalhos serão removidos.", "ru": "Удалить это приложение? Локальные файлы и ярлыки будут удалены.", "ar": "إلغاء تثبيت هذا التطبيق؟ ستُحذف ملفاته المحلية واختصاراته."},
  uninstalled:{"zh-CN": "已卸载", "en": "Uninstalled", "ja": "アンインストールしました", "ko": "제거했습니다", "es": "Desinstalado", "fr": "Désinstallé", "de": "Deinstalliert", "pt": "Desinstalado", "ru": "Удалено", "ar": "تم إلغاء التثبيت"},
  installerLaunched:{"zh-CN": "已打开系统安装程序，按提示完成安装", "en": "System installer opened — follow its prompts to finish", "ja": "システムのインストーラーを開きました。案内に従ってください", "ko": "시스템 설치 프로그램을 열었습니다. 안내를 따라 완료하세요", "es": "Instalador del sistema abierto: sigue sus pasos", "fr": "Programme d'installation ouvert : suivez ses étapes", "de": "System-Installer geöffnet — den Anweisungen folgen", "pt": "Instalador do sistema aberto: siga as instruções", "ru": "Открыт системный установщик — следуйте его подсказкам", "ar": "تم فتح مثبّت النظام — اتبع خطواته للإنهاء"},
  installInApp:{"zh-CN": "网页版只能下载；用商店桌面版可一键安装到本地", "en": "Web version downloads only; the desktop store installs locally in one click", "ja": "ウェブ版はダウンロードのみ。デスクトップ版ならワンクリックでインストール", "ko": "웹 버전은 다운로드만 됩니다. 데스크톱 스토어에서 원클릭 설치하세요", "es": "La web solo descarga; la tienda de escritorio instala en un clic", "fr": "Le web télécharge seulement ; la boutique bureau installe en un clic", "de": "Web lädt nur herunter; der Desktop-Store installiert per Klick", "pt": "A web só baixa; a loja desktop instala em um clique", "ru": "Веб-версия только скачивает; настольный магазин устанавливает в один клик", "ar": "الويب للتنزيل فقط؛ متجر سطح المكتب يثبّت بنقرة واحدة"},
  ours:{"zh-CN":"我们的软件","en":"Our apps","ja":"自作アプリ","ko":"우리 앱","es":"Nuestras apps","fr":"Nos applis","de":"Unsere Apps","pt":"Nossos apps","ru":"Наши приложения","ar":"تطبيقاتنا"},
  checkStoreUpdate:{"zh-CN":"检查商店自身更新","en":"Check for store updates","ja":"ストア自体の更新を確認","ko":"스토어 자체 업데이트 확인","es":"Buscar actualizaciones de la tienda","fr":"Mises à jour de la boutique","de":"Store-Updates prüfen","pt":"Verificar atualizações da loja","ru":"Проверить обновления магазина","ar":"التحقق من تحديثات المتجر"},
  storeNewVersion:{"zh-CN":"商店自身有新版（不是商店里的软件）","en":"A new version of the store itself is available (not an app in the store)","ja":"ストア自体の新バージョンがあります（ストア内のアプリではありません）","ko":"스토어 자체의 새 버전이 있습니다(스토어 안 앱이 아님)","es":"Hay una nueva versión de la tienda misma (no de una app)","fr":"Nouvelle version de la boutique elle-même (pas d'une appli)","de":"Neue Version des Stores selbst verfügbar (keine App im Store)","pt":"Nova versão da própria loja disponível (não de um app)","ru":"Доступна новая версия самого магазина (не приложения в нём)","ar":"يتوفر إصدار جديد من المتجر نفسه (ليس تطبيقًا فيه)"},
  downloadStoreUpdate:{"zh-CN":"下载商店新版","en":"Download store update","ja":"ストア新版をダウンロード","ko":"스토어 새 버전 다운로드","es":"Descargar la tienda nueva","fr":"Télécharger la boutique","de":"Store-Update herunterladen","pt":"Baixar a loja nova","ru":"Скачать обновление магазина","ar":"تنزيل تحديث المتجر"},
  storeUpToDate:{"zh-CN":"商店已是最新版","en":"The store is up to date","ja":"ストアは最新版です","ko":"스토어가 최신 버전입니다","es":"La tienda está actualizada","fr":"La boutique est à jour","de":"Der Store ist aktuell","pt":"A loja está atualizada","ru":"Магазин уже последней версии","ar":"المتجر على أحدث إصدار"},
  storeUpdateFailed:{"zh-CN":"商店更新检查失败（可能离线）","en":"Store update check failed (offline?)","ja":"ストア更新の確認に失敗（オフライン？）","ko":"스토어 업데이트 확인 실패(오프라인?)","es":"Falló la comprobación de la tienda (¿sin conexión?)","fr":"Échec de la vérification de la boutique (hors ligne ?)","de":"Store-Update-Prüfung fehlgeschlagen (offline?)","pt":"Falha ao verificar a loja (offline?)","ru":"Проверка обновлений магазина не удалась (нет сети?)","ar":"فشل التحقق من تحديث المتجر (غير متصل؟)"},
  updating:{"zh-CN":"正在更新…","en":"Updating…","ja":"更新中…","ko":"업데이트 중…","es":"Actualizando…","fr":"Mise à jour…","de":"Aktualisiert…","pt":"Atualizando…","ru":"Обновление…","ar":"جارٍ التحديث…"},
  versionLabel:{"zh-CN":"版本","en":"Version","ja":"バージョン","ko":"버전","es":"Versión","fr":"Version","de":"Version","pt":"Versão","ru":"Версия","ar":"الإصدار"},
  updates:{"zh-CN":"软件更新","en":"Updates","ja":"アップデート","ko":"업데이트","es":"Actualizaciones","fr":"Mises à jour","de":"Updates","pt":"Atualizações","ru":"Обновления","ar":"التحديثات"},
  checkAppUpdates:{"zh-CN":"检查全部更新","en":"Check all for updates","ja":"すべて確認","ko":"모두 확인","es":"Buscar actualizaciones","fr":"Tout vérifier","de":"Alle prüfen","pt":"Verificar tudo","ru":"Проверить все","ar":"التحقق من الكل"},
  updateBtn:{"zh-CN":"更新","en":"UPDATE","ja":"更新","ko":"업데이트","es":"ACTUALIZAR","fr":"METTRE À JOUR","de":"UPDATE","pt":"ATUALIZAR","ru":"ОБНОВИТЬ","ar":"حدّث"},
  updateAll:{"zh-CN":"全部更新","en":"Update all","ja":"すべて更新","ko":"모두 업데이트","es":"Actualizar todo","fr":"Tout mettre à jour","de":"Alle aktualisieren","pt":"Atualizar tudo","ru":"Обновить все","ar":"تحديث الكل"},
  hasUpdate:{"zh-CN":"有新版","en":"Update available","ja":"新バージョンあり","ko":"새 버전 있음","es":"Actualización disponible","fr":"Mise à jour dispo","de":"Update verfügbar","pt":"Atualização disponível","ru":"Есть обновление","ar":"يتوفر تحديث"},
  upToDate:{"zh-CN":"已是最新","en":"Up to date","ja":"最新です","ko":"최신 버전","es":"Actualizado","fr":"À jour","de":"Aktuell","pt":"Atualizado","ru":"Последняя версия","ar":"محدّث"},
  notDownloaded:{"zh-CN":"未下载","en":"Not downloaded","ja":"未ダウンロード","ko":"미다운로드","es":"Sin descargar","fr":"Non téléchargé","de":"Nicht geladen","pt":"Não baixado","ru":"Не скачано","ar":"غير منزّل"},
  downloadedVer:{"zh-CN":"已下载","en":"Downloaded","ja":"ダウンロード済み","ko":"다운로드됨","es":"Descargado","fr":"Téléchargé","de":"Geladen","pt":"Baixado","ru":"Скачано","ar":"تم تنزيله"},
  latestVer:{"zh-CN":"最新","en":"Latest","ja":"最新","ko":"최신","es":"Última","fr":"Dernière","de":"Neueste","pt":"Última","ru":"Последняя","ar":"الأحدث"},
  updatesNote:{"zh-CN":"自动对比你已安装的版本和每个软件的最新版，有新版点「更新」，新版会自动安装并替换本地旧版，快捷方式不变。","en":"Compares the version you downloaded with each app's latest release. Tap Update to download the new package, then run it to replace the old one.","ja":"ダウンロード済みと最新版を比較します。「更新」で新版を入手し、実行して置き換えてください。","ko":"다운로드한 버전과 최신 버전을 비교합니다. 업데이트를 눌러 새 패키지를 받아 실행하세요.","es":"Compara tu versión descargada con la última de cada app. Pulsa Actualizar y ejecuta el paquete nuevo.","fr":"Compare votre version téléchargée à la dernière de chaque appli. Cliquez Mettre à jour puis lancez le nouveau paquet.","de":"Vergleicht deine geladene Version mit der neuesten jeder App. Update lädt das neue Paket; ausführen ersetzt die alte.","pt":"Compara sua versão baixada com a última de cada app. Toque Atualizar e execute o pacote novo.","ru":"Сравнивает скачанную версию с последней у каждого приложения. Обновить скачает новый пакет — запустите его.","ar":"يقارن إصدارك المنزّل بأحدث إصدار لكل تطبيق. اضغط تحديث ثم شغّل الحزمة الجديدة."},
  noUpdates:{"zh-CN":"全部已是最新版","en":"Everything is up to date","ja":"すべて最新です","ko":"모두 최신입니다","es":"Todo está actualizado","fr":"Tout est à jour","de":"Alles aktuell","pt":"Tudo atualizado","ru":"Всё обновлено","ar":"الكل محدّث"},
  updatesFound:{"zh-CN":"个软件有新版","en":"app(s) have updates","ja":"件の更新があります","ko":"개 업데이트 있음","es":"app(s) con actualización","fr":"appli(s) à mettre à jour","de":"App(s) mit Update","pt":"app(s) com atualização","ru":"приложений с обновлением","ar":"تطبيق لديه تحديث"},
  checkFailed:{"zh-CN":"检查失败（可能离线）","en":"Check failed (offline?)","ja":"確認失敗（オフライン？）","ko":"확인 실패(오프라인?)","es":"Falló la comprobación (¿sin conexión?)","fr":"Échec (hors ligne ?)","de":"Prüfung fehlgeschlagen (offline?)","pt":"Falha (offline?)","ru":"Проверка не удалась (нет сети?)","ar":"فشل التحقق (غير متصل؟)"},
  openBtn:{"zh-CN":"打开","en":"OPEN","ja":"開く","ko":"열기","es":"ABRIR","fr":"OUVRIR","de":"ÖFFNEN","pt":"ABRIR","ru":"ОТКРЫТЬ","ar":"افتح"},
  redownload:{"zh-CN":"重新下载","en":"RE-DOWNLOAD","ja":"再入手","ko":"다시 받기","es":"DESCARGAR","fr":"RETÉLÉCHARGER","de":"NEU LADEN","pt":"BAIXAR","ru":"СКАЧАТЬ","ar":"إعادة تنزيل"},
  downloadedTo:{"zh-CN":"已下载到「下载」文件夹，运行它即可更新","en":"Downloaded to Downloads — run it to update","ja":"ダウンロードフォルダに保存。実行して更新","ko":"다운로드 폴더에 저장됨. 실행해 업데이트","es":"Descargado en Descargas: ejecútalo para actualizar","fr":"Téléchargé dans Téléchargements : lancez-le","de":"In Downloads geladen — ausführen zum Aktualisieren","pt":"Baixado em Downloads: execute para atualizar","ru":"Скачано в «Загрузки» — запустите для обновления","ar":"تم التنزيل في التنزيلات — شغّله للتحديث"},
  autoTranslated:{"zh-CN":"名称与介绍已自动翻译","en":"Names & descriptions auto-translated","ja":"名前と紹介は自動翻訳","ko":"이름과 소개 자동 번역됨","es":"Nombres y descripciones traducidos automáticamente","fr":"Noms et descriptions traduits automatiquement","de":"Namen & Beschreibungen automatisch übersetzt","pt":"Nomes e descrições traduzidos automaticamente","ru":"Названия и описания переведены автоматически","ar":"تمت ترجمة الأسماء والأوصاف تلقائيًا"},
  showOriginal:{"zh-CN":"查看原文","en":"Show original","ja":"原文を見る","ko":"원문 보기","es":"Ver original","fr":"Voir l'original","de":"Original anzeigen","pt":"Ver original","ru":"Показать оригинал","ar":"عرض الأصل"},
  showTranslated:{"zh-CN":"查看译文","en":"Show translation","ja":"翻訳を見る","ko":"번역 보기","es":"Ver traducción","fr":"Voir la traduction","de":"Übersetzung anzeigen","pt":"Ver tradução","ru":"Показать перевод","ar":"عرض الترجمة"},
  safety:{"zh-CN": "安全审核", "en": "Safety audit", "ja": "安全審査", "ko": "안전 심사", "es": "Auditoría de seguridad", "fr": "Audit de sécurité", "de": "Sicherheitsprüfung", "pt": "Auditoria de segurança", "ru": "Проверка безопасности", "ar": "تدقيق السلامة"},
  safetySafe:{"zh-CN": "安全 · 可以下载", "en": "Safe · OK to download", "ja": "安全 · ダウンロード可", "ko": "안전 · 다운로드 가능", "es": "Seguro · se puede descargar", "fr": "Sûr · téléchargeable", "de": "Sicher · Download ok", "pt": "Seguro · pode baixar", "ru": "Безопасно · можно скачивать", "ar": "آمن · يمكن التنزيل"},
  safetyCaution:{"zh-CN": "谨慎 · 核对后再下载", "en": "Caution · verify first", "ja": "注意 · 確認してから", "ko": "주의 · 확인 후 다운로드", "es": "Precaución · verifica antes", "fr": "Prudence · vérifiez d'abord", "de": "Vorsicht · erst prüfen", "pt": "Cuidado · verifique antes", "ru": "Осторожно · проверьте сначала", "ar": "حذر · تحقق أولًا"},
  safetyRisky:{"zh-CN": "高风险 · 不建议下载", "en": "Risky · not recommended", "ja": "高リスク · 非推奨", "ko": "고위험 · 비추천", "es": "Riesgo alto · no recomendado", "fr": "Risqué · déconseillé", "de": "Riskant · nicht empfohlen", "pt": "Risco alto · não recomendado", "ru": "Высокий риск · не рекомендуется", "ar": "خطر عالٍ · لا يُنصح"},
  safetyNote:{"zh-CN": "基于公开信号审核（许可证/热度/维护/发布包校验），不是杀毒保证。", "en": "Public-signal review (license/popularity/maintenance/release checksums), not an antivirus guarantee.", "ja": "公開シグナル審査（ライセンス/人気/保守/チェックサム）。ウイルス保証ではありません。", "ko": "공개 신호 심사(라이선스/인기/유지보수/체크섬). 백신 보장은 아닙니다.", "es": "Revisión de señales públicas (licencia/popularidad/mantenimiento/checksums), no es garantía antivirus.", "fr": "Revue de signaux publics (licence/popularité/maintenance/checksums), pas une garantie antivirus.", "de": "Prüfung öffentlicher Signale (Lizenz/Beliebtheit/Pflege/Prüfsummen), keine Antivirus-Garantie.", "pt": "Revisão de sinais públicos (licença/popularidade/manutenção/checksums), não é garantia antivírus.", "ru": "Проверка по публичным сигналам (лицензия/популярность/поддержка/контрольные суммы), не гарантия антивируса.", "ar": "مراجعة إشارات عامة (الترخيص/الشعبية/الصيانة/المجاميع الاختبارية)، ليست ضمان مكافحة فيروسات."},
  safetyConfirm:{"zh-CN": "安全评分 {score}/100（{level}）。仍要下载吗？", "en": "Safety score {score}/100 ({level}). Download anyway?", "ja": "安全スコア {score}/100（{level}）。それでもダウンロードしますか？", "ko": "안전 점수 {score}/100({level}). 그래도 다운로드할까요?", "es": "Puntuación de seguridad {score}/100 ({level}). ¿Descargar igualmente?", "fr": "Score de sécurité {score}/100 ({level}). Télécharger quand même ?", "de": "Sicherheitswert {score}/100 ({level}). Trotzdem herunterladen?", "pt": "Pontuação de segurança {score}/100 ({level}). Baixar mesmo assim?", "ru": "Оценка безопасности {score}/100 ({level}). Всё равно скачать?", "ar": "درجة السلامة {score}/100 ({level}). التنزيل على أي حال؟"},
  safetyUnknown:{"zh-CN": "安全审核失败（可能离线或限流），无法确认安全。仍要下载吗？", "en": "Safety audit failed (offline/rate-limited); safety unconfirmed. Download anyway?", "ja": "安全審査に失敗（オフライン/制限）。それでもダウンロードしますか？", "ko": "안전 심사 실패(오프라인/제한). 그래도 다운로드할까요?", "es": "La auditoría falló (sin conexión/límite); seguridad sin confirmar. ¿Descargar igualmente?", "fr": "Audit échoué (hors ligne/limite) ; sécurité non confirmée. Télécharger quand même ?", "de": "Sicherheitsprüfung fehlgeschlagen (offline/Limit); Sicherheit unbestätigt. Trotzdem laden?", "pt": "Auditoria falhou (offline/limite); segurança não confirmada. Baixar mesmo assim?", "ru": "Проверка не удалась (нет сети/лимит); безопасность не подтверждена. Всё равно скачать?", "ar": "فشل تدقيق السلامة (غير متصل/حدّ)؛ السلامة غير مؤكدة. التنزيل على أي حال؟"},
  ckPublisher:{"zh-CN": "自研软件，发布者可信", "en": "Our own app, trusted publisher", "ja": "自作アプリ、信頼できる発行者", "ko": "자체 앱, 신뢰할 수 있는 게시자", "es": "App propia, editor de confianza", "fr": "Notre appli, éditeur de confiance", "de": "Eigene App, vertrauenswürdiger Herausgeber", "pt": "App próprio, editor confiável", "ru": "Наше приложение, надёжный издатель", "ar": "تطبيقنا، ناشر موثوق"},
  ckPopularity:{"zh-CN": "社区热度（星数）", "en": "Community popularity (stars)", "ja": "コミュニティ人気（スター）", "ko": "커뮤니티 인기(별)", "es": "Popularidad (estrellas)", "fr": "Popularité (étoiles)", "de": "Beliebtheit (Sterne)", "pt": "Popularidade (estrelas)", "ru": "Популярность (звёзды)", "ar": "الشعبية (النجوم)"},
  ckLicense:{"zh-CN": "开源许可证", "en": "Open-source license", "ja": "オープンソースライセンス", "ko": "오픈소스 라이선스", "es": "Licencia de código abierto", "fr": "Licence open source", "de": "Open-Source-Lizenz", "pt": "Licença de código aberto", "ru": "Открытая лицензия", "ar": "ترخيص مفتوح المصدر"},
  ckMaintenance:{"zh-CN": "近期维护", "en": "Recently maintained", "ja": "最近も保守中", "ko": "최근 유지보수", "es": "Mantenimiento reciente", "fr": "Maintenance récente", "de": "Kürzlich gepflegt", "pt": "Manutenção recente", "ru": "Недавняя поддержка", "ar": "صيانة حديثة"},
  ckAge:{"zh-CN": "仓库年龄", "en": "Repository age", "ja": "リポジトリの年齢", "ko": "저장소 나이", "es": "Antigüedad del repo", "fr": "Âge du dépôt", "de": "Repo-Alter", "pt": "Idade do repositório", "ru": "Возраст репозитория", "ar": "عمر المستودع"},
  ckRelease:{"zh-CN": "正式发布包", "en": "Official release package", "ja": "公式リリース", "ko": "공식 릴리스 패키지", "es": "Paquete oficial", "fr": "Paquet officiel", "de": "Offizielles Release-Paket", "pt": "Pacote oficial", "ru": "Официальный релиз", "ar": "حزمة إصدار رسمية"},
  ckChecksum:{"zh-CN": "校验文件（SHA256/签名）", "en": "Checksum file (SHA256/signature)", "ja": "チェックサム（SHA256/署名）", "ko": "체크섬 파일(SHA256/서명)", "es": "Checksum (SHA256/firma)", "fr": "Checksum (SHA256/signature)", "de": "Prüfsumme (SHA256/Signatur)", "pt": "Checksum (SHA256/assinatura)", "ru": "Контрольная сумма (SHA256/подпись)", "ar": "ملف المجموع الاختباري (SHA256/توقيع)"},
  ckDescription:{"zh-CN": "有项目说明", "en": "Has a project description", "ja": "説明あり", "ko": "프로젝트 설명 있음", "es": "Tiene descripción", "fr": "A une description", "de": "Hat eine Beschreibung", "pt": "Tem descrição", "ru": "Есть описание", "ar": "يوجد وصف للمشروع"},
  ckOriginal:{"zh-CN": "原创仓库（非 Fork）", "en": "Original repo (not a fork)", "ja": "オリジナル（非Fork）", "ko": "원본 저장소(Fork 아님)", "es": "Repo original (no fork)", "fr": "Dépôt original (pas un fork)", "de": "Original-Repo (kein Fork)", "pt": "Repo original (não é fork)", "ru": "Оригинальный репозиторий (не форк)", "ar": "مستودع أصلي (ليس نسخة)"},
  ckSuspicious:{"zh-CN": "命中可疑关键词", "en": "Suspicious keywords found", "ja": "不審なキーワード", "ko": "의심스러운 키워드", "es": "Palabras sospechosas", "fr": "Mots-clés suspects", "de": "Verdächtige Stichwörter", "pt": "Palavras suspeitas", "ru": "Подозрительные слова", "ar": "كلمات مشبوهة"},
  ckRiskyAsset:{"zh-CN": "安装包是脚本类文件", "en": "Package is a script-type file", "ja": "スクリプト形式のパッケージ", "ko": "스크립트형 패키지", "es": "El paquete es un script", "fr": "Le paquet est un script", "de": "Paket ist eine Skriptdatei", "pt": "Pacote é um script", "ru": "Пакет — скриптовый файл", "ar": "الحزمة ملف نصي برمجي"},
  ckArchived:{"zh-CN": "仓库已归档/停用", "en": "Repository archived/disabled", "ja": "アーカイブ/無効化済み", "ko": "보관/비활성화됨", "es": "Repo archivado/deshabilitado", "fr": "Dépôt archivé/désactivé", "de": "Repo archiviert/deaktiviert", "pt": "Repo arquivado/desativado", "ru": "Репозиторий в архиве/отключён", "ar": "المستودع مؤرشف/معطّل"},
  ckReleasePending:{"zh-CN": "发布包待详情页核查", "en": "Release checked on detail page", "ja": "リリースは詳細で確認", "ko": "릴리스는 상세에서 확인", "es": "Release se verifica en detalle", "fr": "Release vérifiée en détail", "de": "Release wird im Detail geprüft", "pt": "Release verificado no detalhe", "ru": "Релиз проверяется в деталях", "ar": "يُتحقق من الإصدار في التفاصيل"},
  loginGithub:{"zh-CN":"使用 GitHub 登录","en":"Sign in with GitHub","ja":"GitHubでログイン","ko":"GitHub로 로그인","es":"Iniciar sesión con GitHub","fr":"Se connecter avec GitHub","de":"Mit GitHub anmelden","pt":"Entrar com GitHub","ru":"Войти через GitHub","ar":"تسجيل الدخول عبر GitHub"},
  logout:{"zh-CN":"退出登录","en":"Sign out","ja":"ログアウト","ko":"로그아웃","es":"Cerrar sesión","fr":"Se déconnecter","de":"Abmelden","pt":"Sair","ru":"Выйти","ar":"تسجيل الخروج"},
  myStarred:{"zh-CN":"我点星的","en":"My starred","ja":"スター済み","ko":"내 즐겨찾기","es":"Mis favoritos","fr":"Mes favoris","de":"Meine Sterne","pt":"Meus favoritos","ru":"Мои звёзды","ar":"المفضلة لدي"},
  myRepos:{"zh-CN":"我的仓库","en":"My repositories","ja":"自分のリポジトリ","ko":"내 저장소","es":"Mis repositorios","fr":"Mes dépôts","de":"Meine Repos","pt":"Meus repositórios","ru":"Мои репозитории","ar":"مستودعاتي"},
  loginTitle:{"zh-CN":"登录自己的 GitHub 账号","en":"Sign in to your GitHub account","ja":"自分のGitHubアカウントでログイン","ko":"내 GitHub 계정으로 로그인","es":"Inicia sesión en tu cuenta de GitHub","fr":"Connectez-vous à votre compte GitHub","de":"Mit deinem GitHub-Konto anmelden","pt":"Entre na sua conta do GitHub","ru":"Вход в ваш аккаунт GitHub","ar":"سجّل الدخول إلى حساب GitHub الخاص بك"},
  loginWhy:{"zh-CN":"登录后搜索/榜单限流大幅放宽（核心接口 60 次/小时 → 5000 次/小时），还能看你的收藏和自己的仓库、在详情页收藏软件。商店永远不会要你的密码。","en":"Signing in raises GitHub rate limits a lot (core API 60/hour → 5000/hour) and shows your starred and own repos; you can also star apps from detail pages. The store never asks for your password.","ja":"ログインすると制限が大幅に緩和され（60回/時→5000回/時）、スター済みと自分のリポジトリが見られます。パスワードは決して聞きません。","ko":"로그인하면 제한이 크게 완화되고(시간당 60회→5000회) 즐겨찾기와 내 저장소를 볼 수 있습니다. 비밀번호는 절대 묻지 않습니다.","es":"Al iniciar sesión, los límites suben mucho (60/hora → 5000/hora) y ves tus favoritos y repos. Nunca pedimos tu contraseña.","fr":"La connexion relève fortement les limites (60/h → 5000/h) et affiche vos favoris et dépôts. Nous ne demandons jamais votre mot de passe.","de":"Anmeldung hebt die Limits stark an (60/Stunde → 5000/Stunde) und zeigt deine Sterne und Repos. Dein Passwort fragen wir nie.","pt":"Entrar eleva muito os limites (60/hora → 5000/hora) e mostra favoritos e seus repos. Nunca pedimos sua senha.","ru":"Вход сильно поднимает лимиты (60/час → 5000/час) и показывает ваши звёзды и репозитории. Пароль мы никогда не спрашиваем.","ar":"تسجيل الدخول يرفع الحدود كثيرًا (60/ساعة ← 5000/ساعة) ويعرض مفضلتك ومستودعاتك. لا نطلب كلمة المرور أبدًا."},
  loginStep1:{"zh-CN":"1. 点下面按钮，在 GitHub 官网创建令牌（权限已预选：读资料 + 收藏公开仓库），复制生成的令牌。","en":"1. Tap below to create a token on github.com (scopes pre-selected: read profile + star public repos), then copy it.","ja":"1. 下のボタンでGitHub公式にトークンを作成し（権限は選択済み）、コピーしてください。","ko":"1. 아래 버튼으로 GitHub에서 토큰을 만들고(권한 미리 선택됨) 복사하세요.","es":"1. Toca abajo para crear un token en github.com (permisos preseleccionados) y cópialo.","fr":"1. Touchez ci-dessous pour créer un jeton sur github.com (droits présélectionnés), puis copiez-le.","de":"1. Unten auf github.com ein Token erstellen (Rechte vorausgewählt) und kopieren.","pt":"1. Toque abaixo para criar um token no github.com (permissões pré-selecionadas) e copie.","ru":"1. Нажмите ниже, создайте токен на github.com (права уже выбраны) и скопируйте его.","ar":"1. اضغط أدناه لإنشاء رمز على github.com (الصلاحيات محددة مسبقًا) ثم انسخه."},
  createToken:{"zh-CN":"去 GitHub 创建令牌","en":"Create token on GitHub","ja":"GitHubでトークン作成","ko":"GitHub에서 토큰 만들기","es":"Crear token en GitHub","fr":"Créer le jeton sur GitHub","de":"Token auf GitHub erstellen","pt":"Criar token no GitHub","ru":"Создать токен на GitHub","ar":"إنشاء رمز على GitHub"},
  loginStep2:{"zh-CN":"2. 把令牌粘贴到这里登录。令牌只保存在这台电脑上，只发给 GitHub 官方接口，退出登录即删除。","en":"2. Paste the token here to sign in. It is stored only on this computer, sent only to GitHub's API, and deleted on sign-out.","ja":"2. トークンを貼ってログイン。保存はこのパソコンのみ、送信先はGitHub公式APIのみ、ログアウトで削除。","ko":"2. 토큰을 붙여넣어 로그인하세요. 이 컴퓨터에만 저장되고 GitHub API로만 전송되며 로그아웃 시 삭제됩니다.","es":"2. Pega el token para entrar. Solo se guarda en este equipo, solo va a la API de GitHub y se borra al salir.","fr":"2. Collez le jeton pour vous connecter. Stocké uniquement ici, envoyé seulement à l'API GitHub, supprimé à la déconnexion.","de":"2. Token hier einfügen. Nur auf diesem Computer gespeichert, nur an die GitHub-API gesendet, bei Abmeldung gelöscht.","pt":"2. Cole o token para entrar. Guardado só neste computador, enviado só à API do GitHub, apagado ao sair.","ru":"2. Вставьте токен для входа. Хранится только на этом компьютере, отправляется только в API GitHub, удаляется при выходе.","ar":"2. الصق الرمز هنا للدخول. يُحفظ على هذا الكمبيوتر فقط، ويُرسل إلى واجهة GitHub فقط، ويُحذف عند الخروج."},
  pasteToken:{"zh-CN":"粘贴 GitHub 令牌…","en":"Paste GitHub token…","ja":"GitHubトークンを貼る…","ko":"GitHub 토큰 붙여넣기…","es":"Pega el token de GitHub…","fr":"Collez le jeton GitHub…","de":"GitHub-Token einfügen…","pt":"Cole o token do GitHub…","ru":"Вставьте токен GitHub…","ar":"الصق رمز GitHub…"},
  loginBtn:{"zh-CN":"登录","en":"Sign in","ja":"ログイン","ko":"로그인","es":"Entrar","fr":"Se connecter","de":"Anmelden","pt":"Entrar","ru":"Войти","ar":"دخول"},
  cancelBtn:{"zh-CN":"取消","en":"Cancel","ja":"キャンセル","ko":"취소","es":"Cancelar","fr":"Annuler","de":"Abbrechen","pt":"Cancelar","ru":"Отмена","ar":"إلغاء"},
  loggingIn:{"zh-CN":"正在登录…","en":"Signing in…","ja":"ログイン中…","ko":"로그인 중…","es":"Iniciando sesión…","fr":"Connexion…","de":"Anmeldung läuft…","pt":"Entrando…","ru":"Вход…","ar":"جارٍ الدخول…"},
  loginOk:{"zh-CN":"已登录 GitHub","en":"Signed in to GitHub","ja":"GitHubにログインしました","ko":"GitHub에 로그인했습니다","es":"Sesión iniciada en GitHub","fr":"Connecté à GitHub","de":"Bei GitHub angemeldet","pt":"Conectado ao GitHub","ru":"Вы вошли в GitHub","ar":"تم الدخول إلى GitHub"},
  loginFailed:{"zh-CN":"登录失败：令牌不对或已过期，重新创建一个再试","en":"Sign-in failed: token wrong or expired — create a new one and retry","ja":"ログイン失敗：トークンが違うか期限切れです","ko":"로그인 실패: 토큰이 틀렸거나 만료됐습니다","es":"Fallo al entrar: token incorrecto o caducado","fr":"Échec : jeton incorrect ou expiré","de":"Anmeldung fehlgeschlagen: Token falsch oder abgelaufen","pt":"Falha ao entrar: token errado ou expirado","ru":"Не удалось войти: токен неверен или истёк","ar":"فشل الدخول: الرمز غير صحيح أو منتهٍ"},
  loggedOut:{"zh-CN":"已退出登录","en":"Signed out","ja":"ログアウトしました","ko":"로그아웃했습니다","es":"Sesión cerrada","fr":"Déconnecté","de":"Abgemeldet","pt":"Saiu","ru":"Вы вышли","ar":"تم الخروج"},
  deviceLogin:{"zh-CN":"用设备码登录","en":"Sign in with a device code","ja":"デバイスコードでログイン","ko":"기기 코드로 로그인","es":"Entrar con código de dispositivo","fr":"Connexion par code d'appareil","de":"Mit Gerätecode anmelden","pt":"Entrar com código do dispositivo","ru":"Вход по коду устройства","ar":"الدخول برمز الجهاز"},
  deviceHint:{"zh-CN":"在 GitHub 页面输入这个代码并批准，商店会自动登录：","en":"Enter this code on GitHub and approve; the store signs in automatically:","ja":"GitHubでこのコードを入力して承認すると自動ログインします：","ko":"GitHub에서 이 코드를 입력하고 승인하면 자동 로그인됩니다:","es":"Introduce este código en GitHub y aprueba; entrarás automáticamente:","fr":"Entrez ce code sur GitHub et approuvez ; connexion automatique :","de":"Diesen Code auf GitHub eingeben und bestätigen; Anmeldung erfolgt automatisch:","pt":"Digite este código no GitHub e aprove; o login é automático:","ru":"Введите этот код на GitHub и подтвердите — вход выполнится сам:","ar":"أدخل هذا الرمز على GitHub ووافق؛ سيتم الدخول تلقائيًا:"},
  starBtn:{"zh-CN":"☆ 点星","en":"☆ Star","ja":"☆ スター","ko":"☆ 즐겨찾기","es":"☆ Favorito","fr":"☆ Favori","de":"☆ Stern","pt":"☆ Favoritar","ru":"☆ В звёзды","ar":"☆ المفضلة"},
  starredBtn:{"zh-CN":"★ 已点星","en":"★ Starred","ja":"★ スター済み","ko":"★ 즐겨찾기됨","es":"★ Favorito","fr":"★ Favori","de":"★ Markiert","pt":"★ Favoritado","ru":"★ В звёздах","ar":"★ في المفضلة"},
  platAll:{"zh-CN":"全部","en":"All","ja":"すべて","ko":"전체","es":"Todo","fr":"Tout","de":"Alle","pt":"Tudo","ru":"Все","ar":"الكل"},
  platAndroid:{"zh-CN":"安卓软件","en":"Android apps","ja":"Androidアプリ","ko":"안드로이드 앱","es":"Apps Android","fr":"Applis Android","de":"Android-Apps","pt":"Apps Android","ru":"Приложения Android","ar":"تطبيقات أندرويد"},
  platApple:{"zh-CN":"苹果软件","en":"Apple apps","ja":"Appleアプリ","ko":"Apple 앱","es":"Apps Apple","fr":"Applis Apple","de":"Apple-Apps","pt":"Apps Apple","ru":"Приложения Apple","ar":"تطبيقات Apple"},
  platDesktop:{"zh-CN":"电脑软件","en":"Computer apps","ja":"パソコンアプリ","ko":"컴퓨터 앱","es":"Apps de ordenador","fr":"Applis ordinateur","de":"Computer-Apps","pt":"Apps de computador","ru":"Программы для компьютера","ar":"تطبيقات الكمبيوتر"},
  platNote:{"zh-CN":"按系统分类：安卓 / 苹果（iPhone·iPad·Mac）/ 电脑（Windows·Mac·Linux）","en":"By system: Android / Apple (iPhone·iPad·Mac) / Computer (Windows·Mac·Linux)","ja":"システム別：Android / Apple（iPhone・iPad・Mac）/ パソコン（Windows・Mac・Linux）","ko":"시스템별: 안드로이드 / Apple(iPhone·iPad·Mac) / 컴퓨터(Windows·Mac·Linux)","es":"Por sistema: Android / Apple (iPhone·iPad·Mac) / Ordenador (Windows·Mac·Linux)","fr":"Par système : Android / Apple (iPhone·iPad·Mac) / Ordinateur (Windows·Mac·Linux)","de":"Nach System: Android / Apple (iPhone·iPad·Mac) / Computer (Windows·Mac·Linux)","pt":"Por sistema: Android / Apple (iPhone·iPad·Mac) / Computador (Windows·Mac·Linux)","ru":"По системе: Android / Apple (iPhone·iPad·Mac) / Компьютер (Windows·Mac·Linux)","ar":"حسب النظام: أندرويد / Apple (iPhone·iPad·Mac) / الكمبيوتر (Windows·Mac·Linux)"},
  starTap:{"zh-CN":"点星","en":"Star","ja":"スター","ko":"별표","es":"Estrella","fr":"Étoile","de":"Stern","pt":"Estrela","ru":"Звезда","ar":"نجمة"},
  starDone:{"zh-CN":"已点星 ★","en":"Starred ★","ja":"スターしました ★","ko":"별표 완료 ★","es":"Estrella añadida ★","fr":"Étoile ajoutée ★","de":"Stern vergeben ★","pt":"Estrela adicionada ★","ru":"Звезда поставлена ★","ar":"تمت إضافة النجمة ★"},
  unstarDone:{"zh-CN":"已取消点星","en":"Star removed","ja":"スターを取り消しました","ko":"별표 취소됨","es":"Estrella quitada","fr":"Étoile retirée","de":"Stern entfernt","pt":"Estrela removida","ru":"Звезда убрана","ar":"أُزيلت النجمة"},
  needLogin:{"zh-CN":"先登录 GitHub 账号","en":"Sign in to GitHub first","ja":"まずGitHubにログイン","ko":"먼저 GitHub에 로그인하세요","es":"Primero inicia sesión en GitHub","fr":"Connectez-vous d'abord à GitHub","de":"Bitte zuerst bei GitHub anmelden","pt":"Entre no GitHub primeiro","ru":"Сначала войдите в GitHub","ar":"سجّل الدخول إلى GitHub أولًا"},
  commentTranslated:{"zh-CN":"评论已自动翻译","en":"Comment auto-translated","ja":"コメント自動翻訳済み","ko":"댓글 자동 번역됨","es":"Comentario traducido automáticamente","fr":"Commentaire traduit automatiquement","de":"Kommentar automatisch übersetzt","pt":"Comentário traduzido automaticamente","ru":"Комментарий переведён автоматически","ar":"تمت ترجمة التعليق تلقائيًا"},
  reviews:{"zh-CN":"评论","en":"Reviews","ja":"レビュー","ko":"리뷰","es":"Reseñas","fr":"Avis","de":"Bewertungen","pt":"Avaliações","ru":"Отзывы","ar":"التقييمات"},
  writeReview:{"zh-CN":"写评论","en":"Write a review","ja":"レビューを書く","ko":"리뷰 쓰기","es":"Escribir reseña","fr":"Écrire un avis","de":"Bewertung schreiben","pt":"Escrever avaliação","ru":"Написать отзыв","ar":"اكتب تقييمًا"},
  reviewPlaceholder:{"zh-CN":"用任何语言写都可以，别人看到时会自动翻译成他的语言…","en":"Write in any language — readers see it auto-translated into theirs…","ja":"どの言語でもOK。読む人の言語に自動翻訳されます…","ko":"어떤 언어로 써도 읽는 사람 언어로 자동 번역됩니다…","es":"Escribe en cualquier idioma: se traducirá automáticamente…","fr":"Écrivez dans n'importe quelle langue, traduction automatique…","de":"In jeder Sprache schreiben — wird automatisch übersetzt…","pt":"Escreva em qualquer idioma, tradução automática…","ru":"Пишите на любом языке — переведётся автоматически…","ar":"اكتب بأي لغة وستُترجم تلقائيًا للقارئ…"},
  postReview:{"zh-CN":"发表评论","en":"Post review","ja":"投稿","ko":"게시","es":"Publicar","fr":"Publier","de":"Veröffentlichen","pt":"Publicar","ru":"Опубликовать","ar":"نشر"},
  loginToReview:{"zh-CN":"登录 GitHub 后就能评论","en":"Sign in with GitHub to review","ja":"GitHubにログインしてレビュー","ko":"GitHub 로그인 후 리뷰","es":"Inicia sesión para reseñar","fr":"Connectez-vous pour commenter","de":"Mit GitHub anmelden zum Bewerten","pt":"Entre com GitHub para avaliar","ru":"Войдите через GitHub, чтобы оценить","ar":"سجّل الدخول عبر GitHub للتعليق"},
  noReviews:{"zh-CN":"还没有评论，来写第一条","en":"No reviews yet — write the first","ja":"レビューはまだありません","ko":"아직 리뷰가 없습니다","es":"Aún no hay reseñas","fr":"Aucun avis pour le moment","de":"Noch keine Bewertungen","pt":"Ainda sem avaliações","ru":"Отзывов пока нет","ar":"لا تقييمات بعد"},
  reviewsNote:{"zh-CN":"所有应用都能评论；评论不管什么语言，都会自动翻译成你选择的语言。评论公开保存在商店仓库的 Issues 里，以你的 GitHub 账号发表。","en":"Every app can be reviewed; comments in any language auto-translate into your language. Reviews are public in the store repo's Issues, posted as your GitHub account.","ja":"全アプリにレビュー可能。どの言語のコメントもあなたの言語に自動翻訳されます。レビューはストアリポジトリのIssuesに公開されます。","ko":"모든 앱에 리뷰 가능. 어떤 언어든 선택한 언어로 자동 번역됩니다. 리뷰는 스토어 저장소 Issues에 공개됩니다.","es":"Todas las apps admiten reseñas; todo comentario se traduce a tu idioma. Las reseñas son públicas en los Issues del repo de la tienda.","fr":"Toutes les applis sont commentables ; tout commentaire est traduit dans votre langue. Avis publics dans les Issues du dépôt de la boutique.","de":"Jede App ist bewertbar; Kommentare werden in deine Sprache übersetzt. Bewertungen sind öffentlich in den Issues des Store-Repos.","pt":"Todos os apps aceitam avaliações; comentários são traduzidos para o seu idioma. Avaliações públicas nas Issues do repo da loja.","ru":"Оценивать можно все приложения; комментарии переводятся на ваш язык. Отзывы публичны в Issues репозитория магазина.","ar":"كل التطبيقات قابلة للتعليق؛ تُترجم التعليقات تلقائيًا إلى لغتك. التقييمات علنية في Issues مستودع المتجر."},
  reviewPosted:{"zh-CN":"评论已发表","en":"Review posted","ja":"レビューを投稿しました","ko":"리뷰가 게시됐습니다","es":"Reseña publicada","fr":"Avis publié","de":"Bewertung veröffentlicht","pt":"Avaliação publicada","ru":"Отзыв опубликован","ar":"تم نشر التقييم"},
  reviewFailed:{"zh-CN":"发表失败（可能离线或限流），稍后再试","en":"Posting failed (offline/rate-limited), retry later","ja":"投稿失敗、後で再試行","ko":"게시 실패, 나중에 다시 시도","es":"Error al publicar, reintenta luego","fr":"Échec de publication, réessayez","de":"Veröffentlichen fehlgeschlagen, später erneut","pt":"Falha ao publicar, tente depois","ru":"Не удалось опубликовать, повторите позже","ar":"فشل النشر، حاول لاحقًا"},
  reviewsCount:{"zh-CN":"条评论","en":"reviews","ja":"件のレビュー","ko":"개 리뷰","es":"reseñas","fr":"avis","de":"Bewertungen","pt":"avaliações","ru":"отзывов","ar":"تقييم"},
  pinnedNote:{"zh-CN":"置顶 · 以后上传的软件都会更新到这里","en":"Pinned · every app we ship lands here","ja":"固定 · 新作はここに追加","ko":"고정 · 새 앱은 여기에 추가","es":"Fijado · cada app nueva llega aquí","fr":"Épinglé · chaque nouveauté arrive ici","de":"Angeheftet · jede neue App landet hier","pt":"Fixado · cada app novo chega aqui","ru":"Закреплено · каждое новое приложение — сюда","ar":"مثبّت · كل تطبيق جديد يصل هنا"}
};
let lang = localStorage.getItem("gas-lang") || "zh-CN";
if (!CATALOG.langs.includes(lang)) lang = "zh-CN";
let view = {kind:"discover"};
let detailOpen = false;
let chartId = "top", searchState = null;
let platformFilter = localStorage.getItem("gas-platform") || "all";
let starredSet = null;  // full_names the signed-in user starred (null=unknown)
const $ = s => document.querySelector(s);
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const ui = () => CATALOG.ui[lang] || CATALOG.ui.en;
const extra = k => (EXTRA[k] && (EXTRA[k][lang] || EXTRA[k].en)) || k;
const clean = s => String(s || "").replace(/[\u{1F000}-\u{1FAFF}\u2600-\u27BF\uFE0F]/gu, "").trim();
const tagline = a => a.tag[CATALOG.langs.indexOf(lang)] || a.tag[1] || "";
const appName = a => (a.name && (a.name[CATALOG.langs.indexOf(lang)] || a.name[0])) || a.id;
const appDesc = a => (a.desc && (a.desc[CATALOG.langs.indexOf(lang)] || a.desc[1]))
  || (lang === "zh-CN" ? a.desc_zh : a.desc_en) || "";
const appFeat = a => (a.feat && (a.feat[CATALOG.langs.indexOf(lang)] || a.feat[1]))
  || (lang === "zh-CN" ? a.feat_zh : a.feat_en) || [];
/* ---------- online app names/descriptions: auto-translate to UI language --
   Pinned apps ship hand-written text in 10 languages; online apps (charts /
   search / any repo) only carry the author's original repo name/description,
   so translate both on the fly (shared batched request): cached, original
   kept on any failure, and owner/repo stays visible for exact identification. */
const ONLINE_DESC = {};  // full_name -> original description
const ONLINE_NAME = {};  // full_name -> humanised original app name
const trCache = {};      // lang + "\n" + original -> translated
try { Object.assign(trCache, JSON.parse(localStorage.getItem("gas-tr") || "{}")); } catch(e){}
function saveTrCache(){
  try { const keys = Object.keys(trCache);
    if (keys.length > 600) keys.slice(0, keys.length - 600).forEach(k => delete trCache[k]);
    localStorage.setItem("gas-tr", JSON.stringify(trCache)); } catch(e){}
}
function alreadyIn(text){
  if (lang === "en") return /^[\x00-\x7F]*$/.test(text);
  if (lang === "zh-CN") return /[一-鿿]/.test(text) && !/[぀-ヿ]/.test(text);
  if (lang === "ja") return /[぀-ヿ]/.test(text);
  if (lang === "ko") return /[가-힯]/.test(text);
  if (lang === "ru") return /[Ѐ-ӿ]/.test(text);
  if (lang === "ar") return /[؀-ۿ]/.test(text);
  return false;
}
const trKey = text => lang + "\n" + text;
function descFor(full){
  const orig = ONLINE_DESC[full] || "";
  return trCache[trKey(orig)] || orig;
}
function repoDisplayName(full){
  const raw = String(full || "").split("/").pop().trim();
  if (!raw || /[^\x00-\x7F]/.test(raw)) return raw;
  const spaced = raw.replace(/[-_.]+/g, " ")
    .replace(/([a-z0-9])([A-Z])/g, "$1 $2")
    .replace(/([A-Z])([A-Z][a-z])/g, "$1 $2");
  const acronyms = new Set(["ai","api","cli","cpu","css","gpu","gui","html",
    "ide","json","obs","pdf","sdk","sql","ui","url","usb","vpn","xml"]);
  return spaced.split(/\s+/).filter(Boolean).map(w =>
    (acronyms.has(w.toLowerCase()) || /^[bcdfghjklmnpqrstvwxyz]{2,4}$/i.test(w)) ? w.toUpperCase()
    : (/^[A-Z0-9+#]+$/.test(w) || /\d/.test(w)) ? w
      : w.charAt(0).toUpperCase() + w.slice(1)).join(" ") || raw;
}
function registerOnline(r){
  if (!r || !r.full_name) return;
  ONLINE_NAME[r.full_name] = repoDisplayName(r.name || r.full_name);
  if (r.description) ONLINE_DESC[r.full_name] = r.description;
}
function nameFor(full){
  const orig = ONLINE_NAME[full] || repoDisplayName(full);
  return trCache[trKey(orig)] || orig;
}
async function trBatch(texts){
  const joined = texts.map(t => t.replace(/\s*\n\s*/g, " ")).join("\n");
  const url = "https://translate.googleapis.com/translate_a/single?client=gtx&sl=auto&dt=t"
    + "&tl=" + encodeURIComponent(lang) + "&q=" + encodeURIComponent(joined);
  const r = await fetch(url);
  if (!r.ok) throw new Error(r.status);
  const d = await r.json();
  const lines = (d[0] || []).map(seg => seg[0] || "").join("").split("\n");
  if (lines.length !== texts.length) throw new Error("batch mismatch");
  return lines.map((line, i) => line.trim() || texts[i]);
}
async function trOne(text){
  try { return (await trBatch([text]))[0]; } catch(e){}
  const url = "https://api.mymemory.translated.net/get?q=" + encodeURIComponent(text.slice(0, 450))
    + "&langpair=" + encodeURIComponent("autodetect|" + lang);
  const r = await fetch(url);
  if (!r.ok) throw new Error(r.status);
  const d = await r.json();
  const out = (d.responseData || {}).translatedText || "";
  if (!out || /INVALID|QUERY LENGTH/.test(out)) throw new Error("translate failed");
  return out;
}
async function translateOnline(items){
  const forLang = lang;
  const todo = [];
  for (const r of items || []){
    registerOnline(r);
    for (const orig of [ONLINE_NAME[r.full_name] || "",
                        (r.description || "").trim()]){
      if (!orig || alreadyIn(orig) || trCache[trKey(orig)]) continue;
      if (!todo.includes(orig)) todo.push(orig);
    }
  }
  if (!todo.length) return;
  const chunks = []; let chunk = [], size = 0;
  for (const t of todo){
    if (chunk.length && (chunk.length >= 15 || size + t.length > 3500)){
      chunks.push(chunk); chunk = []; size = 0; }
    chunk.push(t); size += t.length;
  }
  if (chunk.length) chunks.push(chunk);
  for (const c of chunks){
    let outs;
    try { outs = await trBatch(c); }
    catch(e){ outs = [];
      for (const t of c){ try { outs.push(await trOne(t)); } catch(e2){ outs.push(t); } } }
    c.forEach((t, i) => { if (outs[i] && outs[i] !== t) trCache[forLang + "\n" + t] = outs[i]; });
  }
  saveTrCache();
  if (lang !== forLang) return;  // language switched meanwhile; next render uses cache
  document.querySelectorAll("[data-tr-desc]").forEach(el => {
    const full = el.dataset.trDesc, orig = ONLINE_DESC[full] || "";
    const out = trCache[trKey(orig)];
    if (out && out !== orig && !el.dataset.showingOrig) el.textContent = out;
  });
  document.querySelectorAll("[data-tr-name]").forEach(el => {
    const full = el.dataset.trName, orig = ONLINE_NAME[full] || "";
    const out = trCache[trKey(orig)];
    if (out && out !== orig && !el.dataset.showingOrig) el.textContent = out;
  });
}
const fmt = n => n >= 1000 ? (n/1000).toFixed(n >= 10000 ? 0 : 1).replace(/\.0$/,"") + "k" : String(n ?? 0);
let toastTimer;
function toast(msg){ const t=$("#toast"); t.textContent=msg; t.classList.add("show");
  clearTimeout(toastTimer); toastTimer=setTimeout(()=>t.classList.remove("show"),3200); }
function detectOS(){ const p=(navigator.platform+" "+navigator.userAgent).toLowerCase();
  return p.includes("win")?"windows":(p.includes("mac")?"macos":"linux"); }

/* ---------- GitHub account login ----------
   Desktop: token lives in the local store process (auth.json on this
   computer); page API calls go through /api/gh-proxy so the token
   never reaches page JS. Web: token pasted here is kept in this
   browser's localStorage and sent only to api.github.com.
   Never a password. */
let authUser = null, deviceAvailable = false;
let tokenCreateUrl = "https://github.com/settings/tokens/new?scopes=read:user,public_repo&description=GitHub%20Software%20Store";
const GH_ICON = '<svg width="16" height="16" viewBox="0 0 16 16" fill="currentColor"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27s1.36.09 2 .27c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.01 8.01 0 0 0 16 8c0-4.42-3.58-8-8-8Z"/></svg>';
async function authPost(path, body){
  const r = await fetch(path, {method:"POST",
    headers:{"Content-Type":"application/json"},
    body: JSON.stringify(body || {})});
  const d = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(d.error || r.status);
  return d;
}
async function loadAuth(){
  try {
    if (DESKTOP){
      const d = await authPost("/api/auth/status");
      authUser = d.user || null;
      deviceAvailable = !!d.device_available;
      if (d.token_create_url) tokenCreateUrl = d.token_create_url;
    } else {
      authUser = JSON.parse(localStorage.getItem("gas-gh-user") || "null");
    }
  } catch(e){ authUser = null; }
  renderSide();
  loadStarredSet();
}
function renderAccount(){
  const box = $("#account"); if (!box) return;
  if (authUser){
    box.innerHTML = `<div class="acct">
      <img src="${esc(authUser.avatar_url)}${(authUser.avatar_url||"").startsWith("http") ? ((authUser.avatar_url).includes("?") ? "&" : "?") + "s=68" : ""}" alt="">
      <div><b>${esc(authUser.name || authUser.login)}</b>
      <span>@${esc(authUser.login)}</span></div></div>
      <button class="sidebtn" id="logoutBtn">${esc(extra("logout"))}</button>`;
    $("#logoutBtn").onclick = logoutGithub;
  } else {
    box.innerHTML = `<button class="loginbtn" id="loginBtn">${GH_ICON}${esc(extra("loginGithub"))}</button>`;
    $("#loginBtn").onclick = openLogin;
  }
}
function openLogin(){
  const m = $("#loginModal"), sh = $("#loginSheet");
  sh.innerHTML = `<h2>${esc(extra("loginTitle"))}</h2>
    <p>${esc(extra("loginWhy"))}</p>
    <div class="step">${esc(extra("loginStep1"))}</div>
    <div class="rowbtns"><a class="get big" style="text-decoration:none"
      href="${esc(tokenCreateUrl)}" target="_blank" rel="noopener">${esc(extra("createToken"))}</a>
      ${DESKTOP && deviceAvailable ? `<button class="ghost" id="deviceBtn">${esc(extra("deviceLogin"))}</button>` : ""}</div>
    <div class="step">${esc(extra("loginStep2"))}</div>
    <input type="password" id="tokenInput" autocomplete="off"
      placeholder="${esc(extra("pasteToken"))}">
    <div class="rowbtns">
      <button class="get big" id="tokenLoginBtn">${esc(extra("loginBtn"))}</button>
      <button class="ghost" id="loginCancel">${esc(extra("cancelBtn"))}</button>
    </div><div id="deviceBox"></div>`;
  m.classList.add("show");
  $("#loginCancel").onclick = closeLogin;
  m.onclick = e => { if (e.target === m) closeLogin(); };
  $("#tokenLoginBtn").onclick = loginWithToken;
  $("#tokenInput").addEventListener("keydown", e => {
    if (e.key === "Enter") loginWithToken(); });
  const db = $("#deviceBtn");
  if (db) db.onclick = startDeviceLogin;
  setTimeout(() => { const i = $("#tokenInput"); if (i) i.focus(); }, 60);
}
function closeLogin(){ $("#loginModal").classList.remove("show"); }
async function loginWithToken(){
  const input = $("#tokenInput"), btn = $("#tokenLoginBtn");
  const token = (input.value || "").trim();
  if (!token){ input.focus(); return; }
  btn.disabled = true; btn.textContent = extra("loggingIn");
  try {
    if (DESKTOP){
      const d = await authPost("/api/auth/login-token", {token});
      authUser = d.user;
    } else {
      const r = await fetch(API + "/user", {headers:{
        Accept:"application/vnd.github+json",
        Authorization:"Bearer " + token}});
      if (!r.ok) throw new Error(r.status);
      const u = await r.json();
      authUser = {login:u.login, name:u.name || "",
        avatar_url:u.avatar_url, html_url:u.html_url};
      localStorage.setItem("gas-gh-token", token);
      localStorage.setItem("gas-gh-user", JSON.stringify(authUser));
    }
    input.value = "";
    closeLogin();
    if (detailOpen && detailReopen) detailReopen(); else render();
    loadStarredSet();
    toast(extra("loginOk") + " · @" + authUser.login);
  } catch(e){
    btn.disabled = false; btn.textContent = extra("loginBtn");
    toast(extra("loginFailed"));
  }
}
async function startDeviceLogin(){
  const box = $("#deviceBox");
  try {
    const d = await authPost("/api/auth/device-start");
    box.innerHTML = `<p>${esc(extra("deviceHint"))}</p>
      <div class="code">${esc(d.user_code)}</div>
      <div class="rowbtns"><a class="get big" style="text-decoration:none"
        href="${esc(d.verification_uri)}" target="_blank" rel="noopener">github.com/login/device</a></div>`;
    const deadline = Date.now() + (d.expires_in || 900) * 1000;
    let interval = (d.interval || 5) * 1000;
    const poll = async () => {
      if (Date.now() > deadline || !$("#loginModal").classList.contains("show")) return;
      try {
        const r = await authPost("/api/auth/device-poll",
                                 {device_code: d.device_code});
        if (r.state === "done"){
          authUser = r.user; closeLogin();
          if (detailOpen && detailReopen) detailReopen(); else render();
          loadStarredSet();
    toast(extra("loginOk") + " · @" + authUser.login); return;
        }
        if (r.state === "expired" || r.state === "denied" || r.state === "error"){
          toast(extra("loginFailed")); return;
        }
        interval = Math.max(interval, (r.interval || 5) * 1000);
      } catch(e){}
      setTimeout(poll, interval);
    };
    setTimeout(poll, interval);
  } catch(e){ toast(extra("loginFailed")); }
}
async function logoutGithub(){
  try { if (DESKTOP) await authPost("/api/auth/logout"); } catch(e){}
  localStorage.removeItem("gas-gh-token");
  localStorage.removeItem("gas-gh-user");
  authUser = null; starredSet = null;
  if (view.kind === "starred" || view.kind === "myrepos")
    view = {kind:"discover"};
  render(); toast(extra("loggedOut"));
}
async function myRepoList(kind){
  if (DESKTOP){
    const d = await authPost(kind === "starred" ? "/api/auth/starred"
                                                : "/api/auth/my-repos");
    return d.repos || [];
  }
  const token = localStorage.getItem("gas-gh-token") || "";
  const path = kind === "starred"
    ? "/user/starred?per_page=100&sort=updated"
    : "/user/repos?per_page=100&sort=updated&type=owner";
  const r = await fetch(API + path, {headers:{
    Accept:"application/vnd.github+json",
    Authorization:"Bearer " + token}});
  if (!r.ok) throw new Error(r.status);
  return r.json();
}
function pageMine(kind){
  return `<h1>${esc(extra(kind === "starred" ? "myStarred" : "myRepos"))}</h1>
    <p class="lede">@${esc(authUser ? authUser.login : "")}</p>
    <section><div id="mineList"><p class="note">${esc(ui().loading)}</p></div></section>
    ${footer()}`;
}
async function loadMine(kind){
  const box = $("#mineList"); if (!box) return;
  try {
    const repos = await myRepoList(kind);
    box.innerHTML = repos.length
      ? repos.map((r, i) => repoRow(r, i + 1)).join("")
      : `<p class="note">${esc(ui().empty)}</p>`;
    bindRows(box);
    translateOnline(repos);
  } catch(e){ box.innerHTML = apiError(e); }
}
async function starAction(full, action){
  if (DESKTOP){
    return authPost("/api/auth/star", {repo: full, action});
  }
  const token = localStorage.getItem("gas-gh-token") || "";
  const r = await fetch(`${API}/user/starred/${full}`, {
    method: action === "check" ? "GET" : action === "star" ? "PUT" : "DELETE",
    headers:{Accept:"application/vnd.github+json",
             Authorization:"Bearer " + token}});
  if (action === "check") return {starred: r.status === 204};
  if (!r.ok && r.status !== 204) throw new Error(r.status);
  return {starred: action === "star"};
}
async function bindStarBtn(full){
  detailFull = full;
  const btn = $("#starBtn"); if (!btn) return;
  if (!authUser){ btn.onclick = () => { toast(extra("needLogin")); openLogin(); }; return; }
  if (starredSet){
    const on = starredSet.has(full);
    btn.dataset.starred = on ? "1" : "";
    btn.textContent = extra(on ? "starredBtn" : "starBtn");
  } else {
    try {
      const d = await starAction(full, "check");
      btn.dataset.starred = d.starred ? "1" : "";
      btn.textContent = extra(d.starred ? "starredBtn" : "starBtn");
      if (!starredSet) starredSet = new Set();
      if (d.starred) starredSet.add(full);
    } catch(e){}
  }
  btn.onclick = () => toggleStar(full, btn);
}

/* ---------- platform categories + tap-to-star ----------
   Categories: android / apple (iPhone·iPad·Mac) / desktop
   (Windows·Mac·Linux). Pinned apps carry catalog `platforms`;
   online repos are classified from topics/name/description/language
   and the search/chart queries get platform terms appended. */
const PLATFORMS = ["all","android","apple","desktop"];
function platLabel(p){ return extra(p==="all"?"platAll":p==="android"?"platAndroid"
  :p==="apple"?"platApple":"platDesktop"); }
function platBar(){
  return `<div class="platbar" role="tablist">${PLATFORMS.map(p =>
    `<button data-plat="${p}" class="${platformFilter===p?"on":""}">${esc(platLabel(p))}</button>`).join("")}</div>
    <p class="trnote">${esc(extra("platNote"))}</p>`;
}
function bindPlatBar(scope){
  scope.querySelectorAll("[data-plat]").forEach(b => b.onclick = () => {
    platformFilter = b.dataset.plat;
    localStorage.setItem("gas-platform", platformFilter); render(); });
}
function pinnedPlatforms(a){ return a.platforms || ["desktop"]; }
function repoPlatforms(r){
  const hay = ((r.topics||[]).join(" ") + " " + (r.full_name||"") + " " +
    (r.description||"")).toLowerCase(), lang = (r.language||"").toLowerCase();
  const out = new Set();
  if (/android|apk\b/.test(hay) || lang === "kotlin") out.add("android");
  if (/\bios\b|iphone|ipad|macos|mac-app|swiftui|cocoa|darwin/.test(hay)
      || lang === "swift" || lang === "objective-c") out.add("apple");
  if (/windows|linux|desktop|electron|tauri|win32|gtk|qt\b/.test(hay)
      || ["c#","c++","rust","go"].includes(lang)) out.add("desktop");
  if (!out.size) out.add("desktop");
  return [...out];
}
function platBadges(plats){
  return plats.map(p => `<span class="platbadge">${esc(platLabel(p))}</span>`).join("");
}
function platQuery(q){
  if (platformFilter === "android") return q + " topic:android";
  if (platformFilter === "apple") return q + " topic:ios";
  if (platformFilter === "desktop") return q + " topic:desktop";
  return q;
}
function starPill(full, count){
  const on = starredSet && starredSet.has(full);
  const label = count == null ? (on ? "★ " + extra("starTap") : "☆ " + extra("starTap"))
    : (on ? "★ " : "☆ ") + fmt(count + (on && !starPillCounted(full) ? 0 : 0));
  return `<button class="starpill ${on?"on":""}" data-starbtn="${esc(full)}"
    data-count="${count == null ? "" : count}" title="${esc(extra("starTap"))}">${esc(label)}</button>`;
}
const starDelta = {};
function starPillCounted(){ return false; }
async function loadStarredSet(){
  if (!authUser){ starredSet = null; return; }
  try {
    const repos = await myRepoList("starred");
    starredSet = new Set(repos.map(r => r.full_name));
    document.querySelectorAll("[data-starbtn]").forEach(paintStarPill);
  } catch(e){}
}
function paintStarPill(btn){
  const full = btn.dataset.starbtn, on = starredSet && starredSet.has(full);
  btn.classList.toggle("on", !!on);
  const base = btn.dataset.count === "" ? null : Number(btn.dataset.count);
  btn.textContent = base == null
    ? (on ? "★ " : "☆ ") + extra("starTap")
    : (on ? "★ " : "☆ ") + fmt(base + (starDelta[full] || 0));
}
async function toggleStar(full, btn){
  if (!authUser){ toast(extra("needLogin")); openLogin(); return; }
  const was = starredSet ? starredSet.has(full)
    : btn.classList.contains("on") || btn.dataset.starred === "1";
  btn.disabled = true;
  try {
    const d = await starAction(full, was ? "unstar" : "star");
    if (!starredSet) starredSet = new Set();
    if (d.starred) starredSet.add(full); else starredSet.delete(full);
    starDelta[full] = (starDelta[full] || 0) + (d.starred ? 1 : -1);
    document.querySelectorAll(`[data-starbtn="${CSS.escape(full)}"]`)
      .forEach(paintStarPill);
    const db = $("#starBtn");
    if (db && detailFull === full){
      db.dataset.starred = d.starred ? "1" : "";
      db.textContent = extra(d.starred ? "starredBtn" : "starBtn");
    }
    toast(extra(d.starred ? "starDone" : "unstarDone"));
  } catch(e){ toast(extra("loginFailed")); }
  btn.disabled = false;
}
let detailFull = "";

const ICONS = {
  discover:'<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="3" width="7.5" height="7.5" rx="2"/><rect x="13.5" y="3" width="7.5" height="7.5" rx="2"/><rect x="3" y="13.5" width="7.5" height="7.5" rx="2"/><rect x="13.5" y="13.5" width="7.5" height="7.5" rx="2"/></svg>',
  charts:'<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 20V10M10 20V4M16 20v-8M22 20H2"/></svg>',
  updates:'<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M20 12a8 8 0 1 1-2.3-5.6M20 3v4h-4"/></svg>',
  cat:'<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="8.5"/></svg>'};
function renderSide(){
  const u = ui();
  document.documentElement.lang = lang;
  document.documentElement.dir = lang === "ar" ? "rtl" : "ltr";
  document.title = u.title;
  $("#btitle").textContent = u.title;
  $("#bsub").textContent = extra("versionLabel") + " " + VERSION;
  const us = $("#updsw"); us.textContent = "↓ " + extra("checkStoreUpdate");
  us.onclick = () => checkStoreUpdate(true);
  $("#q").placeholder = clean(u.globalSearch).split("，")[0].split(",")[0];
  const item = (kind, key, label, icon) =>
    `<button class="nav ${view.kind===kind && (view.key||"")===key ? "on":""}"
       data-nav="${kind}" data-key="${key}">${icon}${esc(label)}</button>`;
  $("#nav").innerHTML =
    item("discover","",""+extra("discover"),ICONS.discover) +
    item("charts","",""+clean(u.charts),ICONS.charts) +
    `<button class="nav ${view.kind==="updates"?"on":""}" data-nav="updates" data-key="">${ICONS.updates}${esc(extra("updates"))}${updateCount()?`<span class="badge">${updateCount()}</span>`:""}</button>` +
    (authUser ? item("starred","",extra("myStarred"),ICONS.cat) +
                item("myrepos","",extra("myRepos"),ICONS.cat) : "") +
    `<div class="sidehead">${esc(extra("ours"))}</div>` +
    ["security","ai","productivity","system"].map(c =>
      item("cat",c,u[c],ICONS.cat)).join("");
  document.querySelectorAll("[data-nav]").forEach(b => b.onclick = () => {
    view = {kind:b.dataset.nav, key:b.dataset.key}; render(); });
  const sel = $("#lang");
  sel.innerHTML = CATALOG.langs.map(l =>
    `<option value="${l}" ${l===lang?"selected":""}>${LANG_NAMES[l]||l}</option>`).join("");
  sel.onchange = () => { lang = sel.value; localStorage.setItem("gas-lang", lang); render(); };
  $("#sidefoot").textContent = u.footer;
  renderAccount();
}


/* ---------- download safety audit ----------
   Public-signal review (license / popularity / maintenance / age /
   release + checksum / archived & suspicious flags), NOT antivirus.
   Mirrors safety.py; list rows use partial scores, detail + download
   run the full audit. Risky/caution downloads ask before proceeding. */
const SUSPICIOUS = /\b(crack(ed|er)?|keygen|serial[\s_-]?key|warez|nulled|license[\s_-]?bypass|activation[\s_-]?bypass|aimbot|wallhack|game[\s_-]?cheat|stealer|rat[\s_-]?tool|phishing[\s_-]?kit)\b/i;
const CHECKSUM_RE = /sha256|sha512|checksum|\.sig$|\.asc$|sbom/i;
function daysSince(iso){
  if (!iso) return null;
  const t = Date.parse(String(iso).slice(0,10));
  return isNaN(t) ? null : Math.floor((Date.now() - t) / 864e5);
}
function safetyScore(repo, release, pinned, partial){
  repo = repo || {};
  const checks = [];
  const add = (key, ok, points, max, detail) =>
    checks.push({key, ok, points, max, detail: detail || ""});
  const stars = repo.stargazers_count || 0;
  const owner = ((repo.owner || {}).login || "").toLowerCase();
  if (pinned || owner === CATALOG.owner.toLowerCase()) add("publisher", true, 25, 25, "ours");
  else if (stars >= 10000) add("popularity", true, 25, 25, String(stars));
  else if (stars >= 1000) add("popularity", true, 21, 25, String(stars));
  else if (stars >= 100) add("popularity", true, 16, 25, String(stars));
  else if (stars >= 10) add("popularity", null, 8, 25, String(stars));
  else if (stars >= 1) add("popularity", null, 5, 25, String(stars));
  else add("popularity", false, 0, 25, "0");
  const lic = (repo.license || {}).spdx_id || "";
  if (lic && lic !== "NOASSERTION") add("license", true, 15, 15, lic);
  else if (pinned) add("license", true, 15, 15, "MIT");
  else add("license", false, 0, 15, lic || "none");
  const pushed = daysSince(repo.pushed_at || repo.updated_at);
  if (pinned && pushed === null) add("maintenance", true, 15, 15, "ours");
  else if (pushed === null) add("maintenance", null, 4, 15, "unknown");
  else if (pushed <= 90) add("maintenance", true, 15, 15, pushed + "d");
  else if (pushed <= 365) add("maintenance", true, 11, 15, pushed + "d");
  else if (pushed <= 730) add("maintenance", null, 6, 15, pushed + "d");
  else add("maintenance", false, 0, 15, pushed + "d");
  const age = daysSince(repo.created_at);
  if (pinned && age === null) add("age", true, 8, 10, "ours");
  else if (age === null) add("age", null, 3, 10, "unknown");
  else if (age >= 730) add("age", true, 10, 10, age + "d");
  else if (age >= 365) add("age", true, 8, 10, age + "d");
  else if (age >= 90) add("age", null, 4, 10, age + "d");
  else if (age >= 30) add("age", null, 2, 10, age + "d");
  else add("age", false, 0, 10, age + "d");
  const assets = (release && release.assets) || [];
  const binaries = assets.filter(a => !CHECKSUM_RE.test(a.name || ""));
  const sums = assets.filter(a => CHECKSUM_RE.test(a.name || ""));
  if (partial) add("releasePending", null, 0, 0, "pending");
  else if (release && binaries.length){
    add("release", true, 15, 15, release.tag_name || "");
    if (sums.length) add("checksum", true, 10, 10, sums[0].name || "");
    else add("checksum", false, 0, 10, "none");
  } else if (pinned){
    add("release", true, 15, 15, "ours");
    add("checksum", true, 10, 10, "ours");
  } else if (release){
    add("release", null, 6, 15, "no-binary");
    add("checksum", false, 0, 10, "none");
  } else {
    add("release", false, 0, 15, "none");
    add("checksum", false, 0, 10, "none");
  }
  const desc = (repo.description || "").trim();
  add("description", !!(desc || pinned), desc || pinned ? 6 : 0, 6, desc || pinned ? "" : "none");
  if (repo.fork) add("original", null, 1, 4, "fork");
  else add("original", true, 4, 4, "");
  let score = checks.reduce((n, c) => n + c.points, 0);
  const byKey = {}; checks.forEach(c => byKey[c.key] = c);
  if (!pinned){
    if (!byKey.license.ok) score = Math.min(score, 69);
    if (!partial && !(byKey.release && byKey.release.ok)) score = Math.min(score, 69);
  }
  const hay = [repo.full_name || "", repo.name || "", desc,
               (repo.topics || []).join(" ")].join(" ");
  const suspicious = !pinned && SUSPICIOUS.test(hay);
  const riskyAsset = !pinned && binaries.some(a =>
    /\.(scr|bat|cmd|ps1|vbs|js|jse|wsf|hta|jar|com|pif)$/i.test(a.name || "") ||
    /\.[a-z0-9]{2,4}\.(exe|msi|dmg|pkg)$/i.test(a.name || ""));
  let blocked = !!(repo.archived || repo.disabled);
  if (suspicious){ add("suspicious", false, 0, 0, "keyword"); score = Math.min(score, 30); blocked = true; }
  if (riskyAsset){ add("riskyAsset", false, 0, 0, "script-ext"); score = Math.min(score, 44); }
  if (repo.archived){ add("archived", false, 0, 0, "archived"); score = Math.min(score, 30); }
  if (repo.disabled){ add("archived", false, 0, 0, "disabled"); score = Math.min(score, 10); }
  if (partial){
    score = Math.round(score * 100 / 75);
    if (suspicious || repo.archived || repo.disabled) score = Math.min(score, 30);
  }
  score = Math.max(0, Math.min(100, score));
  const level = blocked || score < 45 ? "risky" : score >= 70 ? "safe" : "caution";
  return {score, level, blocked, can_download: level !== "risky", checks};
}
const ckLabel = key => extra("ck" + key.charAt(0).toUpperCase() + key.slice(1));
const levelLabel = level => extra(level === "safe" ? "safetySafe"
  : level === "caution" ? "safetyCaution" : "safetyRisky");
function safetyBadge(audit){
  if (!audit) return "";
  return `<span class="safety ${audit.level}" title="${esc(extra("safety"))} · ${esc(levelLabel(audit.level))}">🛡 ${audit.score}</span>`;
}
function pinnedSafety(id){
  const known = (typeof appLatest !== "undefined" && appLatest[id]) || {};
  return known.safety || safetyScore({owner:{login:CATALOG.owner}}, null, true, false);
}
function safetyPanel(audit){
  if (!audit) return "";
  const rows = audit.checks.map(c => {
    const mk = c.ok === true ? ["✓","ok"] : c.ok === false ? ["✗","bad"] : ["!","warn"];
    const detail = c.detail && c.detail !== "ours" ? ` · ${esc(c.detail)}` : "";
    return `<li><span class="mk ${mk[1]}">${mk[0]}</span><span>${esc(ckLabel(c.key))}${detail}</span>${c.max?`<span class="pts">${c.points}/${c.max}</span>`:""}</li>`;
  }).join("");
  return `<section><div class="sec-head"><h2>🛡 ${esc(extra("safety"))}</h2>
    <span class="hint">${esc(levelLabel(audit.level))}</span></div>
    <div class="safebar"><i class="${audit.level}" style="width:${audit.score}%"></i></div>
    <b>${audit.score}/100</b>
    <ul class="safechecks">${rows}</ul>
    <p class="safenote">${esc(extra("safetyNote"))}</p></section>`;
}
const auditCache = {};
async function auditGate(full, pinnedId){
  let audit = null;
  if (pinnedId) audit = pinnedSafety(pinnedId);
  else {
    try {
      if (!auditCache[full]){
        const [repo, release] = await Promise.all([
          gh(`${API}/repos/${full}`),
          gh(`${API}/repos/${full}/releases/latest`).catch(() => null)]);
        auditCache[full] = safetyScore(repo, release, false, false);
      }
      audit = auditCache[full];
    } catch(e){
      return confirm(extra("safetyUnknown"));
    }
  }
  if (audit.level === "safe") return true;
  const bad = audit.checks.filter(c => c.ok === false)
    .map(c => "✗ " + ckLabel(c.key)).join("\n");
  return confirm(extra("safetyConfirm")
    .replace("{score}", audit.score).replace("{level}", levelLabel(audit.level))
    + (bad ? "\n" + bad : ""));
}

/* ---------- rows ---------- */
const APP_GLYPHS = {"agent-skill-auditor": "<rect x=\"302\" y=\"262\" width=\"420\" height=\"528\" rx=\"52\" fill=\"none\"/><rect x=\"412\" y=\"208\" width=\"200\" height=\"136\" rx=\"48\" fill=\"#fff\" stroke=\"none\"/><path d=\"M420 548 L492 620 L618 486\" fill=\"none\"/>", "agent-guard": "<path d=\"M300 276 H724 C724 560 640 700 512 800 C384 700 300 560 300 276Z\" fill=\"none\"/><path d=\"M424 528 L496 600 L618 462\" fill=\"none\"/>", "agent-undo": "<path d=\"M380 728 A230 230 0 1 0 324 408\" fill=\"none\"/><path d=\"M324 252 V408 H480\" fill=\"none\"/>", "ai-privacy-scrub": "<path d=\"M372 452 V405 A140 140 0 0 1 652 405 V452\" fill=\"none\"/><rect x=\"322\" y=\"452\" width=\"380\" height=\"340\" rx=\"56\" fill=\"none\"/><circle cx=\"512\" cy=\"586\" r=\"36\" fill=\"#fff\" stroke=\"none\"/><path d=\"M512 600 V676\" stroke-width=\"48\"/>", "ai-wallet-guard": "<rect x=\"262\" y=\"336\" width=\"500\" height=\"376\" rx=\"64\" fill=\"none\"/><path d=\"M306 452 H700\"/><rect x=\"592\" y=\"512\" width=\"132\" height=\"124\" rx=\"48\" fill=\"none\"/><circle cx=\"658\" cy=\"574\" r=\"28\" fill=\"#fff\" stroke=\"none\"/>", "local-llm-helper": "<rect x=\"342\" y=\"342\" width=\"340\" height=\"340\" rx=\"64\" fill=\"none\"/><rect x=\"452\" y=\"452\" width=\"120\" height=\"120\" rx=\"36\" fill=\"#fff\" stroke=\"none\"/><path d=\"M412 342 V252 M512 342 V252 M612 342 V252 M412 682 V772 M512 682 V772 M612 682 V772 M342 412 H252 M342 512 H252 M342 612 H252 M682 412 H772 M682 512 H772 M682 612 H772\" stroke-width=\"48\"/>", "memory-vault": "<rect x=\"252\" y=\"302\" width=\"520\" height=\"150\" rx=\"44\" fill=\"none\"/><path d=\"M332 452 V762 H692 V452\" fill=\"none\"/><path d=\"M452 572 H572\" stroke-width=\"52\"/>", "ai-anti-scam": "<path d=\"M300 276 H724 C724 560 640 700 512 800 C384 700 300 560 300 276Z\" fill=\"none\"/><path d=\"M512 424 V568\"/><circle cx=\"512\" cy=\"642\" r=\"34\" fill=\"#fff\" stroke=\"none\"/>", "hackintosh-helper": "<circle cx=\"430\" cy=\"380\" r=\"130\" fill=\"none\"/><path d=\"M512 512 L742 742\" stroke-width=\"86\"/>"};
function iconHTML(a, big){
  const g = APP_GLYPHS[a.id];
  if (g) return `<div class="icon ${big?"dicon":""}" style="background:${esc(a.color||"#8e8e93")}"><svg viewBox="0 0 1024 1024" width="72%" height="72%" stroke="#fff" stroke-width="62" stroke-linecap="round" stroke-linejoin="round">${g}</svg></div>`;
  const color = a.color || "#8e8e93", glyph = a.glyph || (a.id||"?").slice(0,2).toUpperCase();
  return `<div class="icon ${big?"dicon":""}" style="background:${esc(color)}">${esc(glyph)}</div>`;
}
let localApps = {};
let detailReopen = null;
function isDownloaded(id){ return !!(localApps[id] && localApps[id].path) || !!downloadedMap()[id]; }
function isInstalled(id){ return !!(localApps[id] && localApps[id].installed); }
function installLabel(){ return DESKTOP ? extra("installBtn") : extra("get"); }
function appButtons(id, st){
  if (isInstalled(id)){
    const main = st.has ? `<button class="get upd" data-get="${esc(id)}" data-mode="update">${esc(extra("updateBtn"))}</button>`
      : `<button class="get ghostbtn" data-uninstall="${esc(id)}">${esc(extra("uninstallBtn"))}</button>`;
    return `<span class="btns"><button class="get" data-openapp="${esc(id)}">${esc(extra("openBtn"))}</button>${main}</span>`;
  }
  if (DESKTOP && isDownloaded(id))
    return `<span class="btns"><button class="get" data-get="${esc(id)}" data-mode="install-downloaded">${esc(extra("installBtn"))}</button><button class="get ghostbtn" data-openapp="${esc(id)}">${esc(extra("openBtn"))}</button></span>`;
  return `<span class="btns"><button class="get" data-get="${esc(id)}">${esc(installLabel())}</button></span>`;
}
function repoButtons(full){
  if (DESKTOP && isInstalled(full))
    return `<span class="btns"><button class="get" data-openapp="${esc(full)}">${esc(extra("openBtn"))}</button><button class="get ghostbtn" data-uninstall="${esc(full)}">${esc(extra("uninstallBtn"))}</button></span>`;
  return `<button class="get" data-getrepo="${esc(full)}">${esc(installLabel())}</button>`;
}
async function uninstallApp(id, btn){
  if (!confirm(extra("uninstallConfirm"))) return;
  btn.disabled = true;
  try {
    const r = await fetch("/api/uninstall-app", {method:"POST",
      headers:{"Content-Type":"application/json"}, body: JSON.stringify({id})});
    const d = await r.json().catch(()=>({}));
    if (!d.ok) throw new Error(d.error || r.status);
    localApps[id] = {path:"", installed:false};
    toast(extra("uninstalled"));
    await loadLocalApps();
    if (detailOpen && detailReopen) detailReopen(); else render();
  } catch(e){ toast(String(e.message || e)); btn.disabled = false; }
}
async function openApp(id, btn){
  if (!DESKTOP){ toast(extra("downloadedTo")); return; }
  btn.disabled = true;
  try {
    const r = await fetch("/api/open-app", {method:"POST",
      headers:{"Content-Type":"application/json"}, body: JSON.stringify({id})});
    const d = await r.json().catch(()=>({}));
    if (!d.ok) toast(extra("notDownloaded"));
  } catch(e){ toast(String(e.message || e)); }
  btn.disabled = false;
}
async function loadLocalApps(){
  if (!DESKTOP) return;
  try {
    const r = await fetch("/api/local-apps", {method:"POST",
      headers:{"Content-Type":"application/json"}, body:"{}"});
    const d = await r.json(); localApps = d.apps || {};
    if (!detailOpen) render();
  } catch(e){}
}
function pinnedRow(a){
  const u = ui(), st = appStatus(a.id);
  return `<div class="row" data-open="${esc(a.id)}" role="button" tabindex="0">
    ${iconHTML(a)}
    <div class="rmid"><div class="rname">${esc(appName(a))}</div>
      <div class="rtag">${esc(tagline(a))}</div>
      <div class="rmeta">${safetyBadge(pinnedSafety(a.id))} ${platBadges(pinnedPlatforms(a))} ${esc(u[a.cat]||"")} · ${esc(u.pinnedBadge)}${isInstalled(a.id)?` · ${esc(extra("installedLabel"))}`:""}${st.latest?` · v${esc(st.latest)}`:""}${st.has?` · <span class="st-upd">${esc(extra("hasUpdate"))}</span>`:""}</div></div>
    <span class="btns">${starPill(CATALOG.owner + "/" + a.id, null)}${appButtons(a.id, st)}</span></div>`;
}
function repoRow(r, rank){
  const u = ui();
  registerOnline(r);
  const meta = [r.full_name, r.language,
                (r.license||{}).spdx_id].filter(Boolean).join(" · ");
  return `<div class="row" data-repo="${esc(r.full_name)}" role="button" tabindex="0">
    ${rank ? `<div class="rank">${rank}</div>` : ""}
    <div class="icon"><img src="${esc(r.owner.avatar_url)}&s=124" alt="" loading="lazy"></div>
    <div class="rmid"><div class="rname" data-tr-name="${esc(r.full_name)}" title="${esc(r.full_name)}">${esc(nameFor(r.full_name))}</div>
      <div class="rtag" data-tr-desc="${esc(r.full_name)}">${esc(descFor(r.full_name) || u.noDesc)}</div>
      <div class="rmeta">${safetyBadge(safetyScore(r, null, false, true))} ${platBadges(repoPlatforms(r))} ${esc(meta)}</div></div>
    <span class="btns">${starPill(r.full_name, r.stargazers_count || 0)}${repoButtons(r.full_name)}</span></div>`;
}
function bindRows(scope){
  scope.querySelectorAll("[data-open]").forEach(el => el.onclick = e => {
    if (e.target.closest("[data-get],[data-openapp],[data-uninstall],[data-starbtn]")) return; openPinned(el.dataset.open); });
  scope.querySelectorAll("[data-repo]").forEach(el => el.onclick = e => {
    if (e.target.closest("[data-getrepo],[data-openapp],[data-uninstall],[data-starbtn]")) return; openRepo(el.dataset.repo); });
  scope.querySelectorAll("[data-get]").forEach(b => b.onclick = () => download(b.dataset.get, b));
  scope.querySelectorAll("[data-openapp]").forEach(b => b.onclick = () => openApp(b.dataset.openapp, b));
  scope.querySelectorAll("[data-getrepo]").forEach(b => b.onclick = () => download(b.dataset.getrepo, b));
  scope.querySelectorAll("[data-starbtn]").forEach(b => b.onclick = e => { e.stopPropagation(); toggleStar(b.dataset.starbtn, b); });
  scope.querySelectorAll("[data-uninstall]").forEach(b => b.onclick = () => uninstallApp(b.dataset.uninstall, b));
}
const footer = () => `<footer>${esc(ui().footer)}</footer>`;

/* ---------- pages ---------- */
function pageDiscover(){
  const u = ui();
  const cats = ["security","ai","productivity","system"];
  const ours = CATALOG.apps.filter(a => platformFilter === "all"
    || pinnedPlatforms(a).includes(platformFilter));
  return `<h1>${esc(extra("discover"))}</h1><p class="lede">${esc(clean(u.sub))}</p>
    ${platBar()}
    <section><div class="sec-head"><h2>${esc(extra("ours"))}</h2>
      <span class="hint">${esc(extra("pinnedNote"))}</span></div>
      <div class="grid">${ours.length ? ours.map(pinnedRow).join("")
        : `<p class="note">${esc(u.empty)}</p>`}</div></section>
    <section><div class="sec-head"><h2>${esc(clean(u.charts))}</h2></div>
      <div class="tabs">${CATALOG.charts.map(c =>
        `<button class="tab" data-chart="${c.id}">${esc(clean(u["chart_"+c.id]||c.id))}</button>`).join("")}</div>
    </section>${footer()}`;
}
function pageCat(cat){
  const u = ui(), apps = CATALOG.apps.filter(a => a.cat === cat);
  return `<h1>${esc(u[cat])}</h1><p class="lede">${esc(extra("pinnedNote"))}</p>
    <section><div class="grid">${apps.map(pinnedRow).join("")}</div></section>${footer()}`;
}
function pageCharts(){
  const u = ui();
  return `<h1>${esc(clean(u.charts))}</h1><p class="lede">${esc(clean(u.explore))}</p>
    ${platBar()}
    <div class="tabs">${CATALOG.charts.map(c =>
      `<button class="tab ${c.id===chartId?"on":""}" data-chart="${c.id}">${esc(clean(u["chart_"+c.id]||c.id))}</button>`).join("")}</div>
    <section><div id="chartList"><p class="note">${esc(u.loading)}</p></div>
    <button class="more" id="chartMore" hidden>${esc(u.loadMore)}</button></section>${footer()}`;
}
function pageUpdates(){
  const n = updateCount();
  const rows = CATALOG.apps.map(a => {
    const st = appStatus(a.id);
    const meta = st.error ? extra("checkFailed")
      : !st.latest ? extra("updating")
      : `${st.current ? extra("downloadedVer")+" v"+st.current+" · " : extra("notDownloaded")+" · "}${extra("latestVer")} v${st.latest}${st.has ? " · "+extra("hasUpdate") : st.current ? " · "+extra("upToDate") : ""}`;
    const btn = appButtons(a.id, st);
    return `<div class="row" data-open="${esc(a.id)}" role="button" tabindex="0">
      ${iconHTML(a)}
      <div class="rmid"><div class="rname">${esc(appName(a))}</div>
        <div class="rtag">${esc(tagline(a))}</div>
        <div class="rmeta ${st.has?"st-upd":""}">${safetyBadge(pinnedSafety(a.id))} ${esc(meta)}</div></div>${btn}</div>`;
  }).join("");
  return `<h1>${esc(extra("updates"))}</h1><p class="lede">${esc(extra("updatesNote"))}</p>
    <div class="updbar">
      <button class="get big" id="checkAll">${esc(extra("checkAppUpdates"))}</button>
      ${n?`<button class="ghost" id="updateAll">${esc(extra("updateAll"))} (${n})</button>`:""}
    </div>
    <section><div>${rows}</div></section>${footer()}`;
}
function pageSearch(){
  const u = ui();
  return `<h1>${esc(u.searchBtn)}</h1><p class="lede">“${esc(searchState.q)}” · ${esc(u.searchHint)}</p>
    ${platBar()}
    <section><div id="searchList"><p class="note">${esc(u.loading)}</p></div>
    <button class="more" id="searchMore" hidden>${esc(u.loadMore)}</button></section>${footer()}`;
}
function render(){
  detailOpen = false;
  renderSide();
  const page = $("#page");
  page.innerHTML = storeBanner() + (view.kind === "cat" ? pageCat(view.key)
    : view.kind === "updates" ? pageUpdates()
    : view.kind === "charts" ? pageCharts()
    : view.kind === "search" ? pageSearch()
    : view.kind === "starred" ? pageMine("starred")
    : view.kind === "myrepos" ? pageMine("myrepos")
    : pageDiscover());
  $("#main").scrollTop = 0;
  bindStoreBanner(page);
  bindPlatBar(page);
  bindRows(page);
  page.querySelectorAll("[data-chart]").forEach(b => b.onclick = () => {
    chartId = b.dataset.chart; view = {kind:"charts"}; render(); });
  if (view.kind === "updates"){
    const ca = $("#checkAll"); if (ca) ca.onclick = () => checkAppUpdates(true, true);
    const ua = $("#updateAll"); if (ua) ua.onclick = () => updateAllApps(ua);
    if (!appChecked) checkAppUpdates(false, false);
  }
  if (view.kind === "starred" || view.kind === "myrepos")
    loadMine(view.kind);
  if (view.kind === "charts") loadChart(1, false);
  if (view.kind === "search") loadSearch(1, false);
}

/* ---------- GitHub API ---------- */
async function gh(url){
  if (DESKTOP && authUser){
    const d = await authPost("/api/gh-proxy", {url});
    return d.data;
  }
  const headers = {Accept:"application/vnd.github+json"};
  const token = DESKTOP ? "" : (localStorage.getItem("gas-gh-token") || "");
  if (token) headers.Authorization = "Bearer " + token;
  const r = await fetch(url, {headers});
  if (!r.ok) throw new Error(r.status);
  return r.json();
}
function chartQuery(id){
  const c = CATALOG.charts.find(x => x.id === id);
  const since = new Date(Date.now() - 30*864e5).toISOString().slice(0,10);
  return c ? c.query.replace("{since30}", since) : "";
}
async function searchRepos(q, page){
  const key = "gas-search:" + q + ":" + page;
  try { const hit = JSON.parse(sessionStorage.getItem(key) || "null");
    if (hit && Date.now() - hit.t < 6e5) return hit.d; } catch(e){}
  const d = await gh(`${API}/search/repositories?q=${encodeURIComponent(q)}&sort=stars&order=desc&per_page=30&page=${page}`);
  try { sessionStorage.setItem(key, JSON.stringify({t:Date.now(), d})); } catch(e){}
  return d;
}
function apiError(e){ const u = ui();
  return `<p class="note">${esc(String(e.message)==="403"||String(e.message)==="429" ? u.rateLimit : u.offline)}</p>`; }
let chartPage = 1;
async function loadChart(page, append){
  const box = $("#chartList"); if (!box) return;
  chartPage = page;
  try {
    const d = await searchRepos(platQuery(chartQuery(chartId)), page);
    const items = d.items.filter(r => platformFilter === "all" || repoPlatforms(r).includes(platformFilter));
    const html = items.map((r,i) => repoRow(r, (page-1)*30 + i + 1)).join("");
    if (append) box.insertAdjacentHTML("beforeend", html); else box.innerHTML = html || `<p class="note">${esc(ui().empty)}</p>`;
    bindRows(box);
    translateOnline(items);
    const more = $("#chartMore");
    more.hidden = page * 30 >= Math.min(d.total_count, 1000);
    more.onclick = () => loadChart(page + 1, true);
  } catch(e){ if (!append) box.innerHTML = apiError(e); else toast(ui().rateLimit); }
}
async function loadSearch(page, append){
  const box = $("#searchList"); if (!box) return;
  try {
    const d = await searchRepos(platQuery(searchState.q), page);
    const items = d.items.filter(r => platformFilter === "all" || repoPlatforms(r).includes(platformFilter));
    const html = items.map(r => repoRow(r)).join("");
    if (append) box.insertAdjacentHTML("beforeend", html); else box.innerHTML = html || `<p class="note">${esc(ui().empty)}</p>`;
    bindRows(box);
    translateOnline(items);
    const more = $("#searchMore");
    more.hidden = page * 30 >= Math.min(d.total_count, 1000);
    more.onclick = () => loadSearch(page + 1, true);
  } catch(e){ if (!append) box.innerHTML = apiError(e); else toast(ui().rateLimit); }
}
$("#q").addEventListener("keydown", e => {
  if (e.key !== "Enter") return;
  const q = e.target.value.trim(); if (!q) return;
  searchState = {q}; view = {kind:"search"}; render();
});

/* ---------- detail ---------- */
function detailShell(head, body){
  detailOpen = true;
  $("#page").innerHTML = storeBanner() + `<button class="back" id="backBtn">‹ ${esc(ui().back)}</button>${head}${body}${footer()}`;
  bindStoreBanner($("#page"));
  $("#main").scrollTop = 0;
  $("#backBtn").onclick = render;
  bindRows($("#page"));
}
function infoGrid(pairs){
  return `<section><dl class="info">${pairs.filter(p=>p[1]).map(p =>
    `<div><dt>${esc(p[0])}</dt><dd>${esc(p[1])}</dd></div>`).join("")}</dl></section>`;
}
function codeSection(full){
  return `<section><div class="sec-head"><h2>${esc(ui().files)}</h2></div>
    <div id="codeBox"><p class="note">${esc(ui().loading)}</p></div></section>`;
}
async function loadCode(full, path){
  const box = $("#codeBox"); if (!box) return;
  box.innerHTML = `<p class="note">${esc(ui().loading)}</p>`;
  try {
    const d = await gh(`${API}/repos/${full}/contents/${path.split("/").map(encodeURIComponent).join("/")}`);
    if (Array.isArray(d)) {
      const items = d.sort((a,b) => (a.type!=="dir")-(b.type!=="dir") || a.name.localeCompare(b.name));
      box.innerHTML = (path ? `<button class="back" id="codeUp">‹ ${esc(path)}</button>` : "") +
        `<ul class="files">${items.map(x => x.type === "dir"
          ? `<li><button data-dir="${esc(x.path)}">${esc(x.name)}/</button></li>`
          : `<li><button data-file="${esc(x.path)}">${esc(x.name)}</button></li>`).join("")}</ul>`;
      const up = $("#codeUp"); if (up) up.onclick = () => loadCode(full, path.split("/").slice(0,-1).join("/"));
      box.querySelectorAll("[data-dir]").forEach(b => b.onclick = () => loadCode(full, b.dataset.dir));
      box.querySelectorAll("[data-file]").forEach(b => b.onclick = () => loadCode(full, b.dataset.file));
    } else {
      let text = "";
      if (d.encoding === "base64" && d.content)
        text = new TextDecoder().decode(Uint8Array.from(atob(d.content.replace(/\n/g,"")), c => c.charCodeAt(0)));
      box.innerHTML = `<button class="back" id="codeUp">‹ ${esc(path)}</button>
        <pre class="code">${esc(text.slice(0,60000) || d.download_url || "")}</pre>`;
      $("#codeUp").onclick = () => loadCode(full, path.split("/").slice(0,-1).join("/"));
    }
  } catch(e){ box.innerHTML = apiError(e); }
}
function openPinned(id){
  detailReopen = () => openPinned(id);
  const a = CATALOG.apps.find(x => x.id === id); if (!a) return;
  const u = ui(), full = CATALOG.owner + "/" + a.id;
  detailShell(
    `<div class="dhead">${iconHTML(a, true)}<div><h1>${esc(appName(a))}</h1>
      <p class="lede">${esc(tagline(a))}</p>
      <p style="margin-top:8px">${platBadges(pinnedPlatforms(a))}</p>
      <div class="dactions">${appButtons(a.id, appStatus(a.id))}
      <a class="ghost" href="${esc(a.repo)}" target="_blank" rel="noopener">${esc(u.repo)}</a>
      <a class="ghost" href="${esc(a.releases)}" target="_blank" rel="noopener">${esc(u.releases)}</a>
      <button class="ghost" id="starBtn">${esc(extra("starBtn"))}</button></div>
    </div></div>`,
    `<section><p class="desc">${esc(appDesc(a))}</p></section>
     <section><div class="sec-head"><h2>${esc(u.features)}</h2></div>
       <ul class="feats">${appFeat(a).map(f=>`<li>${esc(f)}</li>`).join("")}</ul></section>
     ${safetyPanel(pinnedSafety(a.id))}
     ${infoGrid([[extra("ours"), u[a.cat]],[u.license,"MIT"],[u.lang,"10"],[u.pinnedBadge, extra("ours")]])}
     ${commentsSection(full)}
     ${codeSection(full)}`);
  bindStarBtn(full);
  loadComments(full);
  loadCode(full, "");
}
async function openRepo(full){
  detailReopen = () => openRepo(full);
  const u = ui();
  detailShell(`<p class="note">${esc(u.loading)}</p>`, "");
  try {
    const r = await gh(`${API}/repos/${full}`);
    const rel = await gh(`${API}/repos/${full}/releases/latest`).catch(() => null);
    const audit = safetyScore(r, rel, false, false);
    auditCache[full] = audit;
    registerOnline(r);
    detailShell(
      `<div class="dhead"><div class="icon dicon"><img src="${esc(r.owner.avatar_url)}&s=248" alt=""></div>
       <div><h1 data-tr-name="${esc(full)}" title="${esc(full)}">${esc(nameFor(full))}</h1>
       <p class="trnote">${esc(full)}</p>
       <p class="lede" data-tr-desc="${esc(full)}">${esc(descFor(full) || u.noDesc)}</p>
       <p style="margin-top:8px">${platBadges(repoPlatforms(r))}</p>
       ${((ONLINE_NAME[full] && !alreadyIn(ONLINE_NAME[full])) ||
          (r.description && !alreadyIn(r.description))) ? `<p class="trnote">${esc(extra("autoTranslated"))} · <button id="trToggle">${esc(extra("showOriginal"))}</button></p>` : ""}
       <div class="dactions">${repoButtons(full)}
       <a class="ghost" href="${esc(r.html_url)}" target="_blank" rel="noopener">${esc(u.repo)}</a>
       <a class="ghost" href="${esc(r.html_url)}/releases" target="_blank" rel="noopener">${esc(u.releases)}</a>
       <button class="ghost" id="starBtn">${esc(extra("starBtn"))}</button></div>
       </div></div>`,
      `${safetyPanel(audit)}
       ${infoGrid([[u.stars, fmt(r.stargazers_count)],[u.forks, fmt(r.forks_count)],
        [u.language, r.language||""],[u.license, (r.license||{}).spdx_id||""],
        [u.updated, (r.updated_at||"").slice(0,10)]])}
       ${commentsSection(full)}
     ${codeSection(full)}`);
    const tg = $("#trToggle");
    if (tg){ let showingOrig = false;
      tg.onclick = () => { showingOrig = !showingOrig;
        const el = document.querySelector("[data-tr-desc]");
        if (el){ el.dataset.showingOrig = showingOrig ? "1" : "";
          el.textContent = showingOrig ? (ONLINE_DESC[full] || "")
                                             : (descFor(full) || ""); }
        const nameEl = document.querySelector("[data-tr-name]");
        if (nameEl){ nameEl.dataset.showingOrig = showingOrig ? "1" : "";
          nameEl.textContent = showingOrig ? (ONLINE_NAME[full] || full)
                                           : nameFor(full); }
        tg.textContent = extra(showingOrig ? "showTranslated" : "showOriginal"); }; }
    bindStarBtn(full);
    loadComments(full);
    translateOnline([r]);
    loadCode(full, "");
  } catch(e){ detailShell(apiError(e), ""); }
}


/* ---------- app comments / reviews (all apps, auto-translated) ----------
   Storage: one issue per app in the store repo ("[评论] owner/repo"),
   issue comments are the reviews — public, global, no own server, and
   nothing is posted to the reviewed app's repo. Reading needs no login;
   posting uses the user's GitHub login. A star rating rides as the
   first line. Whatever language a comment is in, it is shown translated
   into the current UI language (batched, cached, original one tap away). */
const REVIEW_REPO = STORE_REPO;
let reviewRating = 5;
function starsText(n){ return "★".repeat(n) + "☆".repeat(5 - n); }
function commentsSection(full){
  return `<section><div class="sec-head"><h2>${esc(extra("reviews"))}</h2>
    <span class="hint" id="reviewHint"></span></div>
    <div id="reviewBox"><p class="note">${esc(ui().loading)}</p></div>
    <div class="rform" id="reviewForm"></div>
    <p class="safenote">${esc(extra("reviewsNote"))}</p></section>`;
}
async function ghWrite(url, body){
  if (DESKTOP){
    const d = await authPost("/api/gh-proxy", {url, method:"POST", body});
    return d.data;
  }
  const token = localStorage.getItem("gas-gh-token") || "";
  const r = await fetch(url, {method:"POST", headers:{
    Accept:"application/vnd.github+json",
    "Content-Type":"application/json",
    Authorization:"Bearer " + token},
    body: JSON.stringify(body)});
  if (!r.ok) throw new Error(r.status);
  return r.json();
}
async function findReviewIssue(full){
  const title = "[评论] " + full;
  for (let page = 1; page <= 3; page++){
    const items = await gh(`${API}/repos/${REVIEW_REPO}/issues?state=all&per_page=100&page=${page}`);
    if (!Array.isArray(items) || !items.length) return null;
    const hit = items.find(i => i.title === title && !i.pull_request);
    if (hit) return hit;
    if (items.length < 100) return null;
  }
  return null;
}
function parseReview(item){
  let body = (item.body || "").trim(), rating = 0;
  const m = body.match(/^([★☆]{5})\s*\n+/);
  if (m){ rating = (m[1].match(/★/g) || []).length;
          body = body.slice(m[0].length).trim(); }
  return {author:(item.user || {}).login || "",
          avatar:(item.user || {}).avatar_url || "",
          rating, body, date:(item.created_at || "").slice(0, 10)};
}
async function translateReviews(reviews){
  const forLang = lang;
  const todo = [...new Set(reviews.map(r => r.body.replace(/\n/g, " "))
    .filter(t => t && !alreadyIn(t) && !trCache[forLang + "\n" + t]))];
  // group by script: one auto-detected source language per request,
  // so mixed-language comments must not share a batch
  const scriptOf = t => /[぀-ヿ]/.test(t) ? "kana"
    : /[가-힯]/.test(t) ? "hangul" : /[Ѐ-ӿ]/.test(t) ? "cyrillic"
    : /[؀-ۿ]/.test(t) ? "arabic" : /[一-鿿]/.test(t) ? "cjk" : "latin";
  todo.sort((a, b) => scriptOf(a).localeCompare(scriptOf(b)));
  const chunks = []; let chunk = [], size = 0;
  for (const t of todo){
    if (chunk.length && (chunk.length >= 15 || size + t.length > 3500
        || scriptOf(chunk[0]) !== scriptOf(t))){
      chunks.push(chunk); chunk = []; size = 0; }
    chunk.push(t); size += t.length;
  }
  if (chunk.length) chunks.push(chunk);
  for (const c of chunks){
    let outs;
    try { outs = await trBatch(c); }
    catch(e){ outs = [];
      for (const t of c){ try { outs.push(await trOne(t)); }
                          catch(e2){ outs.push(t); } } }
    c.forEach((t, i) => { if (outs[i] && outs[i] !== t)
      trCache[forLang + "\n" + t] = outs[i]; });
  }
  if (todo.length) saveTrCache();
  return reviews.map(r => {
    const flat = r.body.replace(/\n/g, " ");
    return trCache[forLang + "\n" + flat] || r.body;
  });
}
function renderReviewForm(full){
  const box = $("#reviewForm"); if (!box) return;
  if (!authUser){
    box.innerHTML = `<button class="get big" id="reviewLoginBtn">${esc(extra("loginToReview"))}</button>`;
    $("#reviewLoginBtn").onclick = openLogin;
    return;
  }
  reviewRating = 5;
  box.innerHTML = `<div class="star-pick" id="starPick">${[1,2,3,4,5].map(n =>
      `<button data-star="${n}" class="${n <= reviewRating ? "on" : ""}">★</button>`).join("")}
    </div>
    <textarea id="reviewText" maxlength="2000"
      placeholder="${esc(extra("reviewPlaceholder"))}"></textarea>
    <div class="rrow"><button class="get big" id="postReviewBtn">${esc(extra("postReview"))}</button>
    <span class="hint">@${esc(authUser.login)}</span></div>`;
  box.querySelectorAll("[data-star]").forEach(b => b.onclick = () => {
    reviewRating = Number(b.dataset.star);
    box.querySelectorAll("[data-star]").forEach(x =>
      x.classList.toggle("on", Number(x.dataset.star) <= reviewRating));
  });
  $("#postReviewBtn").onclick = () => postComment(full);
}
async function loadComments(full){
  const box = $("#reviewBox"); if (!box) return;
  renderReviewForm(full);
  try {
    const issue = await findReviewIssue(full);
    let reviews = [];
    if (issue){
      const items = await gh(`${API}/repos/${REVIEW_REPO}/issues/${issue.number}/comments?per_page=100`);
      reviews = (Array.isArray(items) ? items : []).map(parseReview);
    }
    if (!$("#reviewBox")) return;
    if (!reviews.length){
      box.innerHTML = `<p class="note">${esc(extra("noReviews"))}</p>`;
      return;
    }
    const rated = reviews.filter(r => r.rating);
    const avg = rated.length
      ? (rated.reduce((a, r) => a + r.rating, 0) / rated.length) : 0;
    const hint = $("#reviewHint");
    if (hint) hint.textContent = reviews.length + " " + extra("reviewsCount");
    const shown = await translateReviews(reviews);
    if (!$("#reviewBox")) return;
    box.innerHTML =
      (avg ? `<div class="rsummary"><span class="ravg">${avg.toFixed(1)}</span>
        <span class="rstars">${starsText(Math.round(avg))}</span>
        <span>${reviews.length} ${esc(extra("reviewsCount"))}</span></div>` : "") +
      reviews.map((r, i) => `<div class="review">
        <img src="${esc(r.avatar)}&s=72" alt="">
        <div class="rbody"><div class="rhead"><b>@${esc(r.author)}</b>
          ${r.rating ? `<span class="rstars">${starsText(r.rating)}</span>` : ""}
          <span>${esc(r.date)}</span></div>
        <div class="rtext" data-comment-body="${i}">${esc(shown[i])}</div>
        ${shown[i] !== r.body ? `<div class="rtr">${esc(extra("commentTranslated"))} ·
          <button data-comment-toggle="${i}">${esc(extra("showOriginal"))}</button></div>` : ""}
        </div></div>`).join("");
    box.querySelectorAll("[data-comment-toggle]").forEach(btn => {
      let orig = false;
      btn.onclick = () => { orig = !orig;
        const i = Number(btn.dataset.commentToggle);
        const el = box.querySelector(`[data-comment-body="${i}"]`);
        if (el) el.textContent = orig ? reviews[i].body : shown[i];
        btn.textContent = extra(orig ? "showTranslated" : "showOriginal");
      };
    });
  } catch(e){ if ($("#reviewBox")) box.innerHTML = apiError(e); }
}
async function postComment(full){
  const textEl = $("#reviewText"), btn = $("#postReviewBtn");
  const text = (textEl.value || "").trim();
  if (!text){ textEl.focus(); return; }
  btn.disabled = true;
  try {
    let issue = await findReviewIssue(full);
    if (!issue){
      issue = await ghWrite(`${API}/repos/${REVIEW_REPO}/issues`, {
        title: "[评论] " + full,
        body: "软件商店评论区 · Store reviews for `" + full + "`\n\n" +
          "每条评论是一条用户评价，商店界面会自动翻译成阅读者的语言。" +
          "Comments here are app reviews; the store auto-translates " +
          "them for readers."});
    }
    await ghWrite(
      `${API}/repos/${REVIEW_REPO}/issues/${issue.number}/comments`,
      {body: starsText(reviewRating) + "\n\n" + text});
    textEl.value = "";
    toast(extra("reviewPosted"));
    await loadComments(full);
  } catch(e){ toast(extra("reviewFailed")); }
  if ($("#postReviewBtn")) $("#postReviewBtn").disabled = false;
}

/* ---------- download ---------- */
function assetScore(name, os){
  const n = name.toLowerCase();
  if (/sha256|sha512|checksum|\.sig$|\.asc$|sbom|source/.test(n)) return -1;
  let s = 0;
  if (os === "windows"){ if (/darwin|macos|linux|android/.test(n)) return -1;
    if (/windows|win32|win64|[-_]win[-_.]/.test(n)) s += 4;
    if (/\.(exe|msi)$/.test(n)) s += 5; }
  else if (os === "macos"){ if (/windows|win32|win64|linux|android/.test(n)) return -1;
    if (/darwin|macos|[-_]mac[-_.]/.test(n)) s += 4;
    if (/\.(dmg|pkg)$/.test(n)) s += 5; }
  else { if (/windows|win32|win64|darwin|macos|android/.test(n)) return -1;
    if (n.includes("linux")) s += 4;
    if (/\.(appimage|deb|rpm)$/.test(n)) s += 5; }
  if (/x86_64|amd64|x64|universal/.test(n)) s += 1;
  if (/\.(zip|tar\.gz|tgz)$/.test(n)) s += 1;
  return s;
}
function pickAsset(assets, os){
  let best = null, bs = 0;
  for (const x of assets || []){ const s = assetScore(x.name, os);
    if (s > bs){ best = x; bs = s; } }
  return best;
}
async function download(id, btn){
  const u = ui(), pinned = CATALOG.apps.find(a => a.id === id);
  const full = pinned ? CATALOG.owner + "/" + id : id;
  const old = btn.textContent; btn.disabled = true; btn.textContent = "…";
  toast(extra("safety") + "…");
  if (!(await auditGate(full, pinned ? id : null))){
    btn.disabled = false; btn.textContent = old; return;
  }
  try {
    if (DESKTOP){
      // desktop store: download, then install to this computer with
      // shortcuts — the package no longer just sits in Downloads
      const mode = btn.dataset.mode || "";
      const displayName = pinned ? appName(pinned) : nameFor(full);
      toast(mode === "install-downloaded" ? extra("installing") : u.checking);
      const progressId = pinned ? id : full;
      const poll = setInterval(async () => {
        try {
          const pr = await fetch("/api/download-progress", {method:"POST",
            headers:{"Content-Type":"application/json"},
            body: JSON.stringify({id: progressId})});
          const pd = await pr.json();
          if (pd.pct != null) btn.textContent = pd.pct + "%";
        } catch(e){}
      }, 400);
      let r, d;
      try {
        const endpoint = mode === "install-downloaded"
          ? "/api/install-downloaded"
          : pinned ? "/api/download-app" : "/api/install-repo";
        const payload = pinned
          ? {id, name: displayName,
             version: downloadedMap()[id] || ""}
          : {repo: full, name: displayName};
        r = await fetch(endpoint, {method:"POST",
          headers:{"Content-Type":"application/json"},
          body: JSON.stringify(payload)});
        d = await r.json().catch(()=>({}));
      } finally { clearInterval(poll); }
      if (!r.ok) throw new Error(d.error || r.status);
      if (pinned) recordDownload(id, d.latest || d.version);
      localApps[pinned ? id : full] = {path: d.path,
        installed: !!d.installed, version: d.version || d.latest || ""};
      toast(d.installer_launched ? extra("installerLaunched")
                                 : extra("installedTo"));
      await loadLocalApps();
      if (detailOpen && detailReopen) detailReopen();
      else if (view.kind === "updates") render(); else render();
      return;
    }
    // web version can only download; local install needs the desktop store
    const cached = pinned && appLatest[id];
    if (cached && cached.asset && cached.asset.url
        && Date.now() - (cached.t || 0) < 6e5){
      recordDownload(id, cached.latest);
      location.href = cached.asset.url; toast(extra("installInApp"));
      if (view.kind === "updates") render(); else renderSide();
      return;
    }
    toast(u.checking);
    const rel = await gh(`${API}/repos/${full}/releases/latest`);
    const asset = pickAsset(rel.assets, detectOS());
    if (asset){ if (pinned) recordDownload(id, rel.tag_name);
      location.href = asset.browser_download_url; toast(extra("installInApp"));
      if (view.kind === "updates") render(); else renderSide(); }
    else { window.open(`https://github.com/${full}/releases`, "_blank"); toast(u.noAsset); }
  } catch(e){
    if (DESKTOP){ toast(String(e.message || e)); return; }
    location.href = pinned ? pinned.zip : `${API}/repos/${full}/zipball`;
    toast(u.noRelease);
  } finally { btn.disabled = false; btn.textContent = old; }
}

/* ---------- pinned apps update check ---------- */
let appLatest = {}, appChecked = false, appChecking = false;
function downloadedMap(){
  try { return JSON.parse(localStorage.getItem("gas-downloaded") || "{}"); }
  catch(e){ return {}; }
}
function recordDownload(id, version){
  if (!id || !version) return;
  const m = downloadedMap();
  m[id] = String(version).replace(/^v/, "");
  try { localStorage.setItem("gas-downloaded", JSON.stringify(m)); } catch(e){}
}
function appStatus(id){
  const info = appLatest[id] || {};
  const current = id === "github-app-store" ? VERSION
    : ((localApps[id] && localApps[id].version) || downloadedMap()[id] || "");
  const latest = info.latest || "";
  return {current, latest, error: info.error || "",
    has: !!(current && latest && verNewer(latest, current))};
}
function updateCount(){
  return CATALOG.apps.filter(a => appStatus(a.id).has).length;
}
async function checkAppUpdates(manual, force){
  if (appChecking) return;
  // 10-minute cache keeps the unauthenticated API budget safe
  try {
    const hit = JSON.parse(localStorage.getItem("gas-latest") || "null");
    if (!force && hit && Date.now() - hit.t < 6e5 && hit.d){
      appLatest = hit.d; appChecked = true;
      renderSide(); if (view.kind === "updates") render();
      if (manual) toast(updateCount() ? updateCount() + " " + extra("updatesFound")
                                       : extra("noUpdates"));
      return;
    }
  } catch(e){}
  appChecking = true;
  const btn = $("#checkAll");
  if (btn){ btn.disabled = true; btn.textContent = extra("updating"); }
  try {
    if (DESKTOP){
      const r = await fetch("/api/check-app-updates", {method:"POST",
        headers:{"Content-Type":"application/json"}, body:"{}"});
      const d = await r.json();
      (d.apps || []).forEach(x => { appLatest[x.id] =
        {latest: x.latest || "", error: x.error || "",
         asset: x.asset || null, safety: x.safety || null, t: Date.now()}; });
    } else {
      await Promise.all(CATALOG.apps.map(async a => {
        try {
          const rel = await gh(`${API}/repos/${CATALOG.owner}/${a.id}/releases/latest`);
          const asset = pickAsset(rel.assets, detectOS());
          appLatest[a.id] = {latest: String(rel.tag_name || "").replace(/^v/, ""),
            asset: asset ? {name: asset.name, url: asset.browser_download_url} : null,
            safety: safetyScore({owner:{login:CATALOG.owner}}, rel, true, false),
            t: Date.now(), error: ""};
        } catch(e){ appLatest[a.id] = {latest: "", error: String(e.message || e)}; }
      }));
    }
    appChecked = true;
    try { localStorage.setItem("gas-latest",
      JSON.stringify({t: Date.now(), d: appLatest})); } catch(e){}
    const failed = CATALOG.apps.every(a => appLatest[a.id] && appLatest[a.id].error);
    if (manual) toast(failed ? extra("checkFailed")
      : updateCount() ? updateCount() + " " + extra("updatesFound")
      : extra("noUpdates"));
  } catch(e){ if (manual) toast(extra("checkFailed")); }
  appChecking = false;
  renderSide();
  if (view.kind === "updates" && !detailOpen) render();
  else if (!detailOpen && view.kind === "discover") render();
}
async function updateAllApps(btn){
  const todo = CATALOG.apps.filter(a => appStatus(a.id).has);
  btn.disabled = true;
  if (DESKTOP){
    // 3 apps at once; each download itself is multi-connection
    let i = 0;
    const worker = async () => {
      while (i < todo.length){
        const a = todo[i++];
        btn.textContent = extra("updating") + " " + appName(a);
        await download(a.id, document.createElement("button"));
      }
    };
    await Promise.all([worker(), worker(), worker()]);
  } else {
    for (const a of todo){
      btn.textContent = extra("updating") + " " + appName(a);
      await download(a.id, document.createElement("button"));
      await new Promise(r => setTimeout(r, 900));
    }
  }
  btn.disabled = false;
  if (view.kind === "updates") render();
}

/* ---------- store self-update (not the apps in the store) ---------- */
let storeUpdate = null;
function parseVer(t){ return String(t||"").replace(/^v/,"").split(".")
  .map(x => parseInt(x, 10) || 0); }
function verNewer(a, b){ const x = parseVer(a), y = parseVer(b);
  for (let i = 0; i < 3; i++){ if ((x[i]||0) !== (y[i]||0)) return (x[i]||0) > (y[i]||0); }
  return false; }
function storeBanner(){
  if (!storeUpdate || !storeUpdate.update) return "";
  return `<div class="banner show"><b>${esc(extra("storeNewVersion"))} ${esc(storeUpdate.latest)}</b>
    <button class="get" id="dlstoreupd">${esc(extra("downloadStoreUpdate"))}</button></div>`;
}
function bindStoreBanner(scope){
  const dl = scope.querySelector("#dlstoreupd"); if (!dl) return;
  dl.onclick = async () => { dl.disabled = true; dl.textContent = extra("updating");
    try {
      if (DESKTOP){
        const r = await fetch("/api/download-update", {method:"POST",
          headers:{"Content-Type":"application/json"}, body:"{}"});
        const d = await r.json().catch(()=>({}));
        if (!r.ok) throw new Error(d.error || r.status);
        toast(d.path || extra("downloadStoreUpdate"));
      } else if (storeUpdate.asset && storeUpdate.asset.url){
        location.href = storeUpdate.asset.url; toast(storeUpdate.asset.name);
      }
    } catch(e){ toast(String(e.message || e)); }
    dl.disabled = false; dl.textContent = extra("downloadStoreUpdate"); };
}
async function checkStoreUpdate(manual){
  const btn = $("#updsw");
  if (manual && btn){ btn.disabled = true; btn.textContent = extra("updating"); }
  try {
    if (DESKTOP){
      const r = await fetch("/api/check-update", {method:"POST",
        headers:{"Content-Type":"application/json"}, body:"{}"});
      storeUpdate = await r.json();
    } else {
      const rel = await gh(`${API}/repos/${STORE_REPO}/releases/latest`);
      const asset = pickAsset(rel.assets, detectOS());
      storeUpdate = {current: VERSION,
        latest: String(rel.tag_name || "").replace(/^v/, ""),
        update: verNewer(rel.tag_name, VERSION),
        asset: asset ? {name: asset.name, url: asset.browser_download_url} : null,
        error: ""};
    }
    if (storeUpdate.update){ if (!detailOpen) render();
      if (manual) toast(extra("storeNewVersion") + " " + storeUpdate.latest); }
    else if (manual)
      toast(storeUpdate.error ? extra("storeUpdateFailed") : extra("storeUpToDate"));
  } catch(e){ if (manual) toast(extra("storeUpdateFailed")); }
  if (btn){ btn.disabled = false;
    btn.textContent = "↓ " + extra("checkStoreUpdate"); }
}

const _params = new URLSearchParams(location.search);
if (_params.get("view") === "charts") view = {kind:"charts"};
if (_params.get("view") === "updates") view = {kind:"updates"};
if (_params.get("chart")) chartId = _params.get("chart");
render();
if (_params.get("detail")) openPinned(_params.get("detail"));
if (DESKTOP) setInterval(() => fetch("/__ping").catch(()=>{}), 4000);
checkStoreUpdate(false);  // auto-check on open; offline never blocks
checkAppUpdates(false, false);  // pinned apps too; cached 10 min
loadLocalApps();
loadAuth();  // restore GitHub login (sidebar + reviews)
</script>
</body>
</html>
"""
