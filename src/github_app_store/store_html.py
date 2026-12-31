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
<title>GitHub Software Store</title>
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
.get{flex:0 0 auto;background:var(--pill);color:var(--link);font-weight:700;font-size:13px;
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
.files{list-style:none}
.files li{border-bottom:1px solid var(--line)}
.files button,.files span{display:block;width:100%;text-align:left;padding:9px 2px;font-size:13.5px}
.files button{color:var(--link)}
pre.code{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px;
  font:12.5px/1.55 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;overflow:auto;
  max-height:520px;white-space:pre;margin-top:12px}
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
    <select id="lang" aria-label="Language"></select>
    <div class="sidefoot" id="sidefoot"></div>
  </aside>
  <main id="main"><div class="page" id="page"></div></main>
</div>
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
  ours:{"zh-CN":"我们的软件","en":"Our apps","ja":"自作アプリ","ko":"우리 앱","es":"Nuestras apps","fr":"Nos applis","de":"Unsere Apps","pt":"Nossos apps","ru":"Наши приложения","ar":"تطبيقاتنا"},
  checkStoreUpdate:{"zh-CN":"检查商店自身更新","en":"Check for store updates","ja":"ストア自体の更新を確認","ko":"스토어 자체 업데이트 확인","es":"Buscar actualizaciones de la tienda","fr":"Mises à jour de la boutique","de":"Store-Updates prüfen","pt":"Verificar atualizações da loja","ru":"Проверить обновления магазина","ar":"التحقق من تحديثات المتجر"},
  storeNewVersion:{"zh-CN":"商店自身有新版（不是商店里的软件）","en":"A new version of the store itself is available (not an app in the store)","ja":"ストア自体の新バージョンがあります（ストア内のアプリではありません）","ko":"스토어 자체의 새 버전이 있습니다(스토어 안 앱이 아님)","es":"Hay una nueva versión de la tienda misma (no de una app)","fr":"Nouvelle version de la boutique elle-même (pas d'une appli)","de":"Neue Version des Stores selbst verfügbar (keine App im Store)","pt":"Nova versão da própria loja disponível (não de um app)","ru":"Доступна новая версия самого магазина (не приложения в нём)","ar":"يتوفر إصدار جديد من المتجر نفسه (ليس تطبيقًا فيه)"},
  downloadStoreUpdate:{"zh-CN":"下载商店新版","en":"Download store update","ja":"ストア新版をダウンロード","ko":"스토어 새 버전 다운로드","es":"Descargar la tienda nueva","fr":"Télécharger la boutique","de":"Store-Update herunterladen","pt":"Baixar a loja nova","ru":"Скачать обновление магазина","ar":"تنزيل تحديث المتجر"},
  storeUpToDate:{"zh-CN":"商店已是最新版","en":"The store is up to date","ja":"ストアは最新版です","ko":"스토어가 최신 버전입니다","es":"La tienda está actualizada","fr":"La boutique est à jour","de":"Der Store ist aktuell","pt":"A loja está atualizada","ru":"Магазин уже последней версии","ar":"المتجر على أحدث إصدار"},
  storeUpdateFailed:{"zh-CN":"商店更新检查失败（可能离线）","en":"Store update check failed (offline?)","ja":"ストア更新の確認に失敗（オフライン？）","ko":"스토어 업데이트 확인 실패(오프라인?)","es":"Falló la comprobación de la tienda (¿sin conexión?)","fr":"Échec de la vérification de la boutique (hors ligne ?)","de":"Store-Update-Prüfung fehlgeschlagen (offline?)","pt":"Falha ao verificar a loja (offline?)","ru":"Проверка обновлений магазина не удалась (нет сети?)","ar":"فشل التحقق من تحديث المتجر (غير متصل؟)"},
  updating:{"zh-CN":"正在更新…","en":"Updating…","ja":"更新中…","ko":"업데이트 중…","es":"Actualizando…","fr":"Mise à jour…","de":"Aktualisiert…","pt":"Atualizando…","ru":"Обновление…","ar":"جارٍ التحديث…"},
  versionLabel:{"zh-CN":"版本","en":"Version","ja":"バージョン","ko":"버전","es":"Versión","fr":"Version","de":"Version","pt":"Versão","ru":"Версия","ar":"الإصدار"},
  pinnedNote:{"zh-CN":"置顶 · 以后上传的软件都会更新到这里","en":"Pinned · every app we ship lands here","ja":"固定 · 新作はここに追加","ko":"고정 · 새 앱은 여기에 추가","es":"Fijado · cada app nueva llega aquí","fr":"Épinglé · chaque nouveauté arrive ici","de":"Angeheftet · jede neue App landet hier","pt":"Fixado · cada app novo chega aqui","ru":"Закреплено · каждое новое приложение — сюда","ar":"مثبّت · كل تطبيق جديد يصل هنا"}
};
let lang = localStorage.getItem("gas-lang") || "zh-CN";
if (!CATALOG.langs.includes(lang)) lang = "zh-CN";
let view = {kind:"discover"};
let detailOpen = false;
let chartId = "top", searchState = null;
const $ = s => document.querySelector(s);
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const ui = () => CATALOG.ui[lang] || CATALOG.ui.en;
const extra = k => (EXTRA[k] && (EXTRA[k][lang] || EXTRA[k].en)) || k;
const clean = s => String(s || "").replace(/[\u{1F000}-\u{1FAFF}\u2600-\u27BF\uFE0F]/gu, "").trim();
const tagline = a => a.tag[CATALOG.langs.indexOf(lang)] || a.tag[1] || "";
const fmt = n => n >= 1000 ? (n/1000).toFixed(n >= 10000 ? 0 : 1).replace(/\.0$/,"") + "k" : String(n ?? 0);
let toastTimer;
function toast(msg){ const t=$("#toast"); t.textContent=msg; t.classList.add("show");
  clearTimeout(toastTimer); toastTimer=setTimeout(()=>t.classList.remove("show"),3200); }
function detectOS(){ const p=(navigator.platform+" "+navigator.userAgent).toLowerCase();
  return p.includes("win")?"windows":(p.includes("mac")?"macos":"linux"); }

/* ---------- sidebar ---------- */
const ICONS = {
  discover:'<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="3" width="7.5" height="7.5" rx="2"/><rect x="13.5" y="3" width="7.5" height="7.5" rx="2"/><rect x="3" y="13.5" width="7.5" height="7.5" rx="2"/><rect x="13.5" y="13.5" width="7.5" height="7.5" rx="2"/></svg>',
  charts:'<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 20V10M10 20V4M16 20v-8M22 20H2"/></svg>',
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
}

/* ---------- rows ---------- */
const APP_GLYPHS = {"agent-skill-auditor": "<rect x=\"302\" y=\"262\" width=\"420\" height=\"528\" rx=\"52\" fill=\"none\"/><rect x=\"412\" y=\"208\" width=\"200\" height=\"136\" rx=\"48\" fill=\"#fff\" stroke=\"none\"/><path d=\"M420 548 L492 620 L618 486\" fill=\"none\"/>", "agent-guard": "<path d=\"M300 276 H724 C724 560 640 700 512 800 C384 700 300 560 300 276Z\" fill=\"none\"/><path d=\"M424 528 L496 600 L618 462\" fill=\"none\"/>", "agent-undo": "<path d=\"M380 728 A230 230 0 1 0 324 408\" fill=\"none\"/><path d=\"M324 252 V408 H480\" fill=\"none\"/>", "ai-privacy-scrub": "<path d=\"M372 452 V405 A140 140 0 0 1 652 405 V452\" fill=\"none\"/><rect x=\"322\" y=\"452\" width=\"380\" height=\"340\" rx=\"56\" fill=\"none\"/><circle cx=\"512\" cy=\"586\" r=\"36\" fill=\"#fff\" stroke=\"none\"/><path d=\"M512 600 V676\" stroke-width=\"48\"/>", "ai-wallet-guard": "<rect x=\"262\" y=\"336\" width=\"500\" height=\"376\" rx=\"64\" fill=\"none\"/><path d=\"M306 452 H700\"/><rect x=\"592\" y=\"512\" width=\"132\" height=\"124\" rx=\"48\" fill=\"none\"/><circle cx=\"658\" cy=\"574\" r=\"28\" fill=\"#fff\" stroke=\"none\"/>", "local-llm-helper": "<rect x=\"342\" y=\"342\" width=\"340\" height=\"340\" rx=\"64\" fill=\"none\"/><rect x=\"452\" y=\"452\" width=\"120\" height=\"120\" rx=\"36\" fill=\"#fff\" stroke=\"none\"/><path d=\"M412 342 V252 M512 342 V252 M612 342 V252 M412 682 V772 M512 682 V772 M612 682 V772 M342 412 H252 M342 512 H252 M342 612 H252 M682 412 H772 M682 512 H772 M682 612 H772\" stroke-width=\"48\"/>", "memory-vault": "<rect x=\"252\" y=\"302\" width=\"520\" height=\"150\" rx=\"44\" fill=\"none\"/><path d=\"M332 452 V762 H692 V452\" fill=\"none\"/><path d=\"M452 572 H572\" stroke-width=\"52\"/>", "ai-anti-scam": "<path d=\"M300 276 H724 C724 560 640 700 512 800 C384 700 300 560 300 276Z\" fill=\"none\"/><path d=\"M512 424 V568\"/><circle cx=\"512\" cy=\"642\" r=\"34\" fill=\"#fff\" stroke=\"none\"/>", "hackintosh-helper": "<circle cx=\"430\" cy=\"380\" r=\"130\" fill=\"none\"/><path d=\"M512 512 L742 742\" stroke-width=\"86\"/>"};
function iconHTML(a, big){
  const g = APP_GLYPHS[a.id];
  if (g) return `<div class="icon ${big?"dicon":""}" style="background:${esc(a.color||"#8e8e93")}"><svg viewBox="0 0 1024 1024" width="72%" height="72%" stroke="#fff" stroke-width="62" stroke-linecap="round" stroke-linejoin="round">${g}</svg></div>`;
  const color = a.color || "#8e8e93", glyph = a.glyph || (a.id||"?").slice(0,2).toUpperCase();
  return `<div class="icon ${big?"dicon":""}" style="background:${esc(color)}">${esc(glyph)}</div>`;
}
function pinnedRow(a){
  const u = ui();
  return `<div class="row" data-open="${esc(a.id)}" role="button" tabindex="0">
    ${iconHTML(a)}
    <div class="rmid"><div class="rname">${esc(a.id)}</div>
      <div class="rtag">${esc(tagline(a))}</div>
      <div class="rmeta">${esc(u[a.cat]||"")} · ${esc(u.pinnedBadge)}</div></div>
    <button class="get" data-get="${esc(a.id)}">${esc(extra("get"))}</button></div>`;
}
function repoRow(r, rank){
  const u = ui();
  const meta = [`★ ${fmt(r.stargazers_count)}`, r.language, (r.license||{}).spdx_id]
    .filter(Boolean).join(" · ");
  return `<div class="row" data-repo="${esc(r.full_name)}" role="button" tabindex="0">
    ${rank ? `<div class="rank">${rank}</div>` : ""}
    <div class="icon"><img src="${esc(r.owner.avatar_url)}&s=124" alt="" loading="lazy"></div>
    <div class="rmid"><div class="rname">${esc(r.full_name)}</div>
      <div class="rtag">${esc(r.description || u.noDesc)}</div>
      <div class="rmeta">${esc(meta)}</div></div>
    <button class="get" data-getrepo="${esc(r.full_name)}">${esc(extra("get"))}</button></div>`;
}
function bindRows(scope){
  scope.querySelectorAll("[data-open]").forEach(el => el.onclick = e => {
    if (e.target.closest("[data-get]")) return; openPinned(el.dataset.open); });
  scope.querySelectorAll("[data-repo]").forEach(el => el.onclick = e => {
    if (e.target.closest("[data-getrepo]")) return; openRepo(el.dataset.repo); });
  scope.querySelectorAll("[data-get]").forEach(b => b.onclick = () => download(b.dataset.get, b));
  scope.querySelectorAll("[data-getrepo]").forEach(b => b.onclick = () => download(b.dataset.getrepo, b));
}
const footer = () => `<footer>${esc(ui().footer)}</footer>`;

/* ---------- pages ---------- */
function pageDiscover(){
  const u = ui();
  const cats = ["security","ai","productivity","system"];
  return `<h1>${esc(extra("discover"))}</h1><p class="lede">${esc(clean(u.sub))}</p>
    <section><div class="sec-head"><h2>${esc(extra("ours"))}</h2>
      <span class="hint">${esc(extra("pinnedNote"))}</span></div>
      <div class="grid">${CATALOG.apps.map(pinnedRow).join("")}</div></section>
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
    <div class="tabs">${CATALOG.charts.map(c =>
      `<button class="tab ${c.id===chartId?"on":""}" data-chart="${c.id}">${esc(clean(u["chart_"+c.id]||c.id))}</button>`).join("")}</div>
    <section><div id="chartList"><p class="note">${esc(u.loading)}</p></div>
    <button class="more" id="chartMore" hidden>${esc(u.loadMore)}</button></section>${footer()}`;
}
function pageSearch(){
  const u = ui();
  return `<h1>${esc(u.searchBtn)}</h1><p class="lede">“${esc(searchState.q)}” · ${esc(u.searchHint)}</p>
    <section><div id="searchList"><p class="note">${esc(u.loading)}</p></div>
    <button class="more" id="searchMore" hidden>${esc(u.loadMore)}</button></section>${footer()}`;
}
function render(){
  detailOpen = false;
  renderSide();
  const page = $("#page");
  page.innerHTML = storeBanner() + (view.kind === "cat" ? pageCat(view.key)
    : view.kind === "charts" ? pageCharts()
    : view.kind === "search" ? pageSearch()
    : pageDiscover());
  $("#main").scrollTop = 0;
  bindStoreBanner(page);
  bindRows(page);
  page.querySelectorAll("[data-chart]").forEach(b => b.onclick = () => {
    chartId = b.dataset.chart; view = {kind:"charts"}; render(); });
  if (view.kind === "charts") loadChart(1, false);
  if (view.kind === "search") loadSearch(1, false);
}

/* ---------- GitHub API ---------- */
async function gh(url){
  const r = await fetch(url, {headers:{Accept:"application/vnd.github+json"}});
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
    const d = await searchRepos(chartQuery(chartId), page);
    const html = d.items.map((r,i) => repoRow(r, (page-1)*30 + i + 1)).join("");
    if (append) box.insertAdjacentHTML("beforeend", html); else box.innerHTML = html || `<p class="note">${esc(ui().empty)}</p>`;
    bindRows(box);
    const more = $("#chartMore");
    more.hidden = page * 30 >= Math.min(d.total_count, 1000);
    more.onclick = () => loadChart(page + 1, true);
  } catch(e){ if (!append) box.innerHTML = apiError(e); else toast(ui().rateLimit); }
}
async function loadSearch(page, append){
  const box = $("#searchList"); if (!box) return;
  try {
    const d = await searchRepos(searchState.q, page);
    const html = d.items.map(r => repoRow(r)).join("");
    if (append) box.insertAdjacentHTML("beforeend", html); else box.innerHTML = html || `<p class="note">${esc(ui().empty)}</p>`;
    bindRows(box);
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
  const a = CATALOG.apps.find(x => x.id === id); if (!a) return;
  const u = ui(), full = CATALOG.owner + "/" + a.id;
  detailShell(
    `<div class="dhead">${iconHTML(a, true)}<div><h1>${esc(a.id)}</h1>
      <p class="lede">${esc(tagline(a))}</p>
      <div class="dactions"><button class="get big" data-get="${esc(a.id)}">${esc(extra("get"))}</button>
      <a class="ghost" href="${esc(a.repo)}" target="_blank" rel="noopener">${esc(u.repo)}</a>
      <a class="ghost" href="${esc(a.releases)}" target="_blank" rel="noopener">${esc(u.releases)}</a></div>
    </div></div>`,
    `<section><p class="desc">${esc(lang==="zh-CN" ? a.desc_zh : a.desc_en)}</p></section>
     <section><div class="sec-head"><h2>${esc(u.features)}</h2></div>
       <ul class="feats">${(lang==="zh-CN" ? a.feat_zh : a.feat_en).map(f=>`<li>${esc(f)}</li>`).join("")}</ul></section>
     ${infoGrid([[extra("ours"), u[a.cat]],[u.license,"MIT"],[u.lang,"10"],[u.pinnedBadge, extra("ours")]])}
     ${codeSection(full)}`);
  loadCode(full, "");
}
async function openRepo(full){
  const u = ui();
  detailShell(`<p class="note">${esc(u.loading)}</p>`, "");
  try {
    const r = await gh(`${API}/repos/${full}`);
    detailShell(
      `<div class="dhead"><div class="icon dicon"><img src="${esc(r.owner.avatar_url)}&s=248" alt=""></div>
       <div><h1>${esc(r.full_name)}</h1><p class="lede">${esc(r.description || u.noDesc)}</p>
       <div class="dactions"><button class="get big" data-getrepo="${esc(full)}">${esc(extra("get"))}</button>
       <a class="ghost" href="${esc(r.html_url)}" target="_blank" rel="noopener">${esc(u.repo)}</a>
       <a class="ghost" href="${esc(r.html_url)}/releases" target="_blank" rel="noopener">${esc(u.releases)}</a></div>
       </div></div>`,
      `${infoGrid([[u.stars, fmt(r.stargazers_count)],[u.forks, fmt(r.forks_count)],
        [u.language, r.language||""],[u.license, (r.license||{}).spdx_id||""],
        [u.updated, (r.updated_at||"").slice(0,10)]])}
       ${codeSection(full)}`);
    loadCode(full, "");
  } catch(e){ detailShell(apiError(e), ""); }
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
  toast(u.checking);
  try {
    const rel = await gh(`${API}/repos/${full}/releases/latest`);
    const asset = pickAsset(rel.assets, detectOS());
    if (asset){ location.href = asset.browser_download_url; toast(asset.name); }
    else { window.open(`https://github.com/${full}/releases`, "_blank"); toast(u.noAsset); }
  } catch(e){
    location.href = pinned ? pinned.zip : `${API}/repos/${full}/zipball`;
    toast(u.noRelease);
  } finally { btn.disabled = false; btn.textContent = old; }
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
if (_params.get("chart")) chartId = _params.get("chart");
render();
if (_params.get("detail")) openPinned(_params.get("detail"));
if (DESKTOP) setInterval(() => fetch("/__ping").catch(()=>{}), 4000);
checkStoreUpdate(false);  // auto-check on open; offline never blocks
</script>
</body>
</html>
"""
