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
  --bg:#232325; --side:#333335; --text:#f5f5f7; --sub:#a1a1a6; --line:#3d3d40;
  --blue:#0a84ff; --link:#2997ff; --pill:#3a3a3c; --hover:#3f3f42; --sel:#4a4a4d;
  --search:#3d3d40; --card:#2e2e30;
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
#side{width:252px;flex:0 0 252px;background:var(--side);border-right:1px solid #1b1b1d;
  padding:14px 12px;display:flex;flex-direction:column;gap:2px;overflow-y:auto}
.lights{display:flex;gap:8px;padding:2px 6px 16px}
.lights i{width:13px;height:13px;border-radius:50%;display:block}
.lights .lr{background:#ff5f57}.lights .ly{background:#febc2e}.lights .lg{background:#28c840}
#side .brand{display:flex;gap:10px;align-items:center;padding:10px 8px 4px}
#side .brand .bicon{width:36px;height:36px;border-radius:50%;overflow:hidden;flex:0 0 36px}
#side .brand .bicon svg{width:100%;height:100%;display:block}
#side .brand b{font-size:14px;font-weight:700;letter-spacing:-.01em;display:block;white-space:nowrap}
#side .brand span{display:block;font-size:11px;font-weight:400;color:var(--sub);margin-top:1px}
.sidebtn{display:block;width:100%;text-align:left;padding:6px 10px;border-radius:7px;
  font-size:13px;color:var(--link)}
.sidebtn:hover{background:var(--hover)}
.sidebtn:disabled{color:var(--sub)}
.nav .badge{margin-inline-start:auto;background:#5a5a5e;color:#fff;font-size:11px;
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
.searchbox{position:relative;margin:0 2px 14px}
.searchbox svg{position:absolute;left:9px;top:50%;transform:translateY(-50%);opacity:.45}
.searchbox input{width:100%;border:0;outline:0;background:var(--search);border-radius:8px;
  padding:7px 10px 7px 30px;font-size:14px;color:var(--text);border-radius:6px}
.searchbox input::placeholder{color:var(--sub)}
.nav{display:flex;align-items:center;gap:11px;width:100%;text-align:left;padding:7px 10px;
  border-radius:6px;font-size:15px;color:var(--text)}
.nav:hover{background:var(--hover)}
.nav.on{background:var(--sel);font-weight:500}
.nav svg{flex:0 0 auto;color:var(--blue)}
.nav.on svg{color:var(--blue)}
.sidehead{font-size:11px;font-weight:600;color:var(--sub);padding:16px 10px 5px}
#side .spacer{flex:1}
#lang{width:100%;border:1px solid var(--line);background:var(--bg);color:var(--text);
  border-radius:8px;padding:6px 8px;font-size:13px;outline:0}
.sidefoot{font-size:11px;color:var(--sub);padding:10px 10px 0;line-height:1.5}
/* ---------- main ---------- */
#main{flex:1;overflow-y:auto;scroll-behavior:smooth}
.page{max-width:1180px;margin:0 auto;padding:26px 34px 64px;animation:fade .18s ease}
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
.tr-pending{opacity:.45}
.rtag{font-size:13px;color:var(--sub);margin-top:2px;display:-webkit-box;-webkit-line-clamp:2;
  -webkit-box-orient:vertical;overflow:hidden;line-height:1.35}
.rmeta{font-size:12px;color:var(--sub);margin-top:3px}
.trnote{font-size:12px;color:var(--sub);margin-top:10px}
.trnote button{color:var(--link);font-size:12px}
.btns{display:flex;gap:6px;flex:none}.get{flex:0 0 auto;background:var(--pill);color:var(--link);font-weight:700;font-size:13px;
  border-radius:999px;padding:6px 20px;min-width:74px}
.get:hover{background:var(--hover)}
.get:disabled{color:var(--sub);cursor:default}
.get.armed{background:var(--link);color:#fff}
.get .ring{display:inline-block;width:20px;height:20px;border-radius:50%;vertical-align:-5px;margin-inline-end:7px;background:conic-gradient(var(--link) calc(var(--p,0)*1%),var(--pill) 0);-webkit-mask:radial-gradient(farthest-side,transparent calc(100% - 3px),#000 calc(100% - 2px));mask:radial-gradient(farthest-side,transparent calc(100% - 3px),#000 calc(100% - 2px))}
.rank{width:26px;flex:0 0 26px;text-align:center;font-size:17px;font-weight:600;color:var(--sub)}
.tabs{display:flex;flex-wrap:wrap;gap:8px;margin-top:20px}
.tab{padding:6px 15px;border-radius:999px;background:var(--pill);font-size:13px;font-weight:500}
.tab:hover{background:var(--hover)}
.tab.on{background:#f5f5f7;color:#1d1d1f}
.note{color:var(--sub);font-size:13px;padding:26px 2px;text-align:center}
.more[hidden]{display:none}
.more{display:block;margin:22px auto 0;color:var(--link);font-size:14px;font-weight:500}
footer{color:var(--sub);font-size:12px;border-top:1px solid var(--line);
  margin-top:48px;padding-top:16px}

/* ---------- discover hero (reference layout) ---------- */
.eyebrow{font-size:13px;font-weight:500;letter-spacing:.02em;color:#d6d6da}
.hero{position:relative;overflow:hidden;border-radius:10px;color:#fff;
  background:linear-gradient(100deg,#241b3d 0%,#453366 26%,#8f7cc4 46%,#c9bce8 60%,#efeaf8 71%,#f5d90a 71.4%,#f7e733 100%);
  padding:40px 42px;min-height:368px;display:flex;align-items:flex-start;margin-top:2px}
.hero::before{content:"";position:absolute;inset:0;
  background:linear-gradient(115deg,rgba(20,12,45,.55) 0%,rgba(20,12,45,.18) 42%,transparent 62%)}
.hero>div{position:relative;z-index:1}
.hero .eyebrow{color:#fff;font-size:14px}
.hero h2{font-size:44px;font-weight:700;letter-spacing:-.01em;line-height:1.18;margin-top:14px;max-width:460px;
  text-shadow:0 1px 12px rgba(20,12,45,.35)}
.hero p{color:#f2eefc;font-size:17px;line-height:1.55;margin-top:14px;max-width:420px;
  text-shadow:0 1px 8px rgba(20,12,45,.4)}
.hero .tiles{position:absolute;right:72px;bottom:44px;z-index:1;
  display:grid;grid-template-columns:repeat(3,96px);gap:20px;align-items:end}
.hero .tiles .icon{width:96px;height:96px;flex:none;border-radius:6px;font-size:22px;
  border:7px solid #fff;box-shadow:0 14px 30px rgba(20,12,45,.35)}
.hero .tiles .icon:nth-child(1){transform:rotate(-7deg) translateY(14px)}
.hero .tiles .icon:nth-child(2){transform:rotate(3deg) translateY(-16px)}
.hero .tiles .icon:nth-child(3){transform:rotate(8deg)}
.hero .tiles .icon:nth-child(4){transform:rotate(5deg) translateY(10px)}
.hero .tiles .icon:nth-child(5){transform:rotate(-4deg) translateY(-8px)}
.hero .tiles .icon:nth-child(6){transform:rotate(-8deg) translateY(16px)}
@media(max-width:1080px){.hero .tiles{grid-template-columns:repeat(3,72px);right:36px}
  .hero .tiles .icon{width:72px;height:72px}}
@media(max-width:900px){.hero .tiles{display:none}.hero{min-height:300px}.hero h2{font-size:36px}}
.cards{position:relative;display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:18px}
.cards::before,.cards::after{position:absolute;top:50%;transform:translateY(-50%);
  font-size:34px;font-weight:300;color:var(--link);z-index:2;pointer-events:none}
.cards::before{content:"\2039";left:-24px}
.cards::after{content:"\203A";right:-24px}
@media(max-width:820px){.cards{grid-template-columns:1fr}.cards::before,.cards::after{display:none}}
.ecard{position:relative;overflow:hidden;text-align:left;background:var(--card);border:0;border-radius:10px;
  padding:28px 30px;min-height:216px;display:flex;gap:18px;align-items:center;width:100%}
.ecard .eyebrow{color:#d6d6da;font-size:13px}
.ecard h3{font-size:30px;font-weight:700;letter-spacing:-.01em;line-height:1.25;margin-top:10px;max-width:58%}
.ecard p{color:var(--sub);font-size:15px;line-height:1.55;margin-top:10px;max-width:56%}
.ecard .eicons{position:absolute;right:26px;top:50%;transform:translateY(-50%);
  width:176px;height:176px;border-radius:50%;flex:none;display:flex;align-items:center;justify-content:center;
  background:radial-gradient(circle at 32% 30%,#7ee787,#1db954 42%,#6d28d9 100%)}
.ecard.alt .eicons{background:radial-gradient(circle at 32% 30%,#ffd60a,#ff7a1a 42%,#0a84ff 100%)}
.ecard .eicons .icon{width:56px;height:56px;flex:none;border-radius:14px;font-size:14px;margin-inline-start:-14px;
  border:3px solid rgba(255,255,255,.85);box-shadow:0 8px 20px rgba(0,0,0,.3)}
.ecard .eicons .icon:first-child{margin-inline-start:0}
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
.platbar button.on{background:#5a5a5e;color:#fff;box-shadow:0 1px 4px rgba(0,0,0,.25)}
.catgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:24px}
.cattile{background:var(--card);border-radius:12px;padding:22px;text-align:left;min-height:118px}
.cattile:hover{background:var(--hover)} .cattile b{font-size:19px;display:block}
.cattile span{color:var(--sub);font-size:13px;display:block;margin-top:8px;line-height:1.5}
.preview{display:flex;gap:16px;overflow-x:auto;padding:4px 2px 14px;scroll-snap-type:x mandatory}
.pcard{flex:0 0 300px;scroll-snap-align:start;background:var(--card);border-radius:12px;padding:22px;min-height:190px}
.pcard .icon{margin-bottom:18px}.pcard b{font-size:17px;line-height:1.4;display:block}
.pcard p{color:var(--sub);font-size:13px;line-height:1.55;margin-top:8px}
.desc.clamp{display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.morebtn{color:var(--link);font-size:13px;margin-top:8px}
.acctbtn{width:100%;text-align:left;border-radius:8px}.acctbtn:hover{background:var(--hover)}
.switchrow{display:flex;align-items:center;gap:10px;margin-top:16px;color:var(--sub);font-size:13px}
.switchrow input{width:18px;height:18px;accent-color:var(--blue)}
@media(max-width:900px){.catgrid{grid-template-columns:1fr 1fr}}
.platbadge{display:inline-block;background:var(--pill);color:var(--sub);font-size:11px;
  font-weight:600;border-radius:999px;padding:1px 8px;margin-inline-end:4px}

/* ---------- account page / switch account ---------- */
.accthero{display:flex;align-items:center;gap:20px;margin:8px 0 6px}
.accthero img,.accthero .noavatar{width:92px;height:92px;border-radius:50%;flex:0 0 92px;background:var(--pill)}
.accthero .noavatar{background:var(--pill);color:var(--sub);display:flex;align-items:center;justify-content:center}
.accthero h1{margin:0}.accthero .lede{margin-top:4px}
.acctactions{display:flex;gap:10px;flex-wrap:wrap;margin-top:18px}
.acctrow{display:flex;align-items:center;gap:12px;width:100%;text-align:left;
  padding:13px 4px;border-bottom:1px solid var(--line);font-size:15px}
.acctrow img{width:36px;height:36px;border-radius:50%}
.acctrow .grow{flex:1}.acctrow .sub{color:var(--sub);font-size:13px;display:block;margin-top:2px}
.acctrow .chev{color:var(--sub);font-size:18px}
/* ---------- GitHub account ---------- */
#account{margin:14px 2px 10px;border-top:1px solid var(--line);padding-top:12px}
.acct{display:flex;align-items:center;gap:9px;padding:2px 8px 8px}
.acct img{width:34px;height:34px;border-radius:50%;flex:0 0 34px}
.acct b{display:block;font-size:13px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:150px}
.acct span{display:block;font-size:11px;color:var(--sub)}
.loginbtn{display:flex;align-items:center;justify-content:center;gap:8px;width:100%;
  background:#f5f5f7;color:#1d1d1f;font-weight:600;font-size:13px;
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

/* ---------- motion system (fluid, interruptible, spring-feel) ----------
   One shared vocabulary: instant press feedback, ~0.22s micro motion,
   ~0.36s page motion, long feather settle, no bounce on navigation. */
:root{--ease:cubic-bezier(.32,.72,0,1);--ease-out:cubic-bezier(.22,1,.36,1);
  --ease-spring:cubic-bezier(.34,1.25,.64,1);--dur-press:.1s;--dur-micro:.22s;--dur-page:.36s}
@property --p{syntax:"<number>";inherits:false;initial-value:0}
#main{overscroll-behavior:contain;scrollbar-width:thin;scrollbar-color:#55555a transparent}
#main::-webkit-scrollbar,#side::-webkit-scrollbar{width:8px}
#main::-webkit-scrollbar-thumb,#side::-webkit-scrollbar-thumb{background:#55555a;border-radius:99px}
.page{animation:none}
@keyframes pageIn{from{opacity:0;transform:translateY(12px) scale(.997)}to{opacity:1;transform:none}}
@keyframes detailIn{from{opacity:0;transform:translateX(26px)}to{opacity:1;transform:none}}
@keyframes riseIn{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
.page.enter{animation:pageIn var(--dur-page) var(--ease)}
.page.enter-detail{animation:detailIn var(--dur-page) var(--ease)}
.page.enter .stagger,.page.enter-detail .stagger{animation:riseIn .42s var(--ease) both;
  animation-delay:calc(var(--i,0)*32ms)}
/* sidebar */
.nav,.sidebtn,.acctbtn{transition:background var(--dur-micro) var(--ease),color var(--dur-micro) var(--ease),transform var(--dur-press) var(--ease-out)}
.nav svg{transition:transform var(--dur-micro) var(--ease-spring)}
.nav:hover svg{transform:scale(1.12)}
.nav:active,.sidebtn:active,.acctbtn:active{transform:scale(.975)}
.nav .badge{animation:pop .3s var(--ease-spring)}
@keyframes pop{0%{transform:scale(.4)}70%{transform:scale(1.18)}100%{transform:scale(1)}}
.searchbox input{transition:box-shadow var(--dur-micro) var(--ease),background var(--dur-micro) var(--ease)}
.searchbox:focus-within input{box-shadow:0 0 0 3px rgba(10,132,255,.45);background:#45454a}
.searchbox svg{transition:opacity var(--dur-micro) var(--ease),color var(--dur-micro) var(--ease)}
.searchbox:focus-within svg{opacity:1;color:var(--link)}
.lights i{transition:transform var(--dur-micro) var(--ease-spring)}
.lights:hover i{transform:scale(1.18)}
/* buttons: respond on press, settle with spring */
.get,.tab,.platbar button,.starpill,.ghost,.loginbtn,.more,.back,.morebtn{
  transition:background var(--dur-micro) var(--ease),color var(--dur-micro) var(--ease),
  opacity var(--dur-micro) var(--ease),transform var(--dur-press) var(--ease-out),
  box-shadow var(--dur-micro) var(--ease),border-color var(--dur-micro) var(--ease)}
.get:active,.tab:active,.platbar button:active,.starpill:active,.ghost:active,.loginbtn:active{transform:scale(.93)}
.get.armed{animation:pop .32s var(--ease-spring)}
.get .ring{transition:--p .35s var(--ease-out)}
.tab.on,.platbar button.on{animation:pop .28s var(--ease-spring)}
.star-pick button{transition:transform var(--dur-micro) var(--ease-spring),color var(--dur-micro) var(--ease)}
.star-pick button:hover{transform:scale(1.3) rotate(-8deg)}
.star-pick button:active{transform:scale(.9)}
/* rows + cards lift toward the pointer, press back down */
.row{transition:background var(--dur-micro) var(--ease);border-radius:10px}
.row:hover{background:rgba(255,255,255,.035)}
.row .icon{transition:transform var(--dur-micro) var(--ease-spring),box-shadow var(--dur-micro) var(--ease)}
.row:hover .icon{transform:scale(1.055);box-shadow:0 6px 16px rgba(0,0,0,.35)}
.row:active .icon{transform:scale(.97)}
.ecard,.cattile,.pcard,.acctrow{transition:transform var(--dur-micro) var(--ease),background var(--dur-micro) var(--ease),box-shadow var(--dur-micro) var(--ease)}
.ecard:hover,.cattile:hover,.pcard:hover{transform:translateY(-3px) scale(1.004);box-shadow:0 14px 34px rgba(0,0,0,.38)}
.ecard:active,.cattile:active,.pcard:active{transform:translateY(0) scale(.99)}
.ecard .eicons{transition:transform .45s var(--ease)}
.ecard:hover .eicons{transform:translateY(-50%) scale(1.045) rotate(-2deg)}
.hero .tiles .icon{transition:transform .5s var(--ease)}
.hero:hover .tiles .icon:nth-child(1){transform:rotate(-3deg) translateY(2px)}
.hero:hover .tiles .icon:nth-child(2){transform:rotate(1deg) translateY(-26px)}
.hero:hover .tiles .icon:nth-child(3){transform:rotate(4deg) translateY(-10px)}
.hero:hover .tiles .icon:nth-child(4){transform:rotate(2deg) translateY(0)}
.hero:hover .tiles .icon:nth-child(5){transform:rotate(-2deg) translateY(-18px)}
.hero:hover .tiles .icon:nth-child(6){transform:rotate(-4deg) translateY(4px)}
.preview{scroll-behavior:smooth;overscroll-behavior-x:contain}
.dicon{animation:pop .45s var(--ease-spring)}
.safebar i{transition:width .7s var(--ease)}
.banner.show{animation:riseIn .35s var(--ease)}
/* sheet + toast present from their trigger, spring settle */
.modal{display:flex;opacity:0;visibility:hidden;transition:opacity .24s var(--ease),visibility 0s linear .24s}
.modal.show{opacity:1;visibility:visible;transition:opacity .24s var(--ease)}
.modal .sheet{transform:translateY(22px) scale(.965);opacity:.6;
  transition:transform .38s var(--ease),opacity .24s var(--ease)}
.modal.show .sheet{transform:none;opacity:1}
#toast{transition:opacity .24s var(--ease),transform .34s var(--ease-spring)}
/* loading shimmer */
.note{animation:notePulse 1.4s var(--ease) infinite}
@keyframes notePulse{0%,100%{opacity:.55}50%{opacity:1}}
/* honour system reduce-motion: crossfade only, no travel */
@media(prefers-reduced-motion:reduce){
  *,*::before,*::after{animation-duration:.01ms!important;animation-delay:0ms!important;
    transition-duration:.01ms!important;scroll-behavior:auto!important}
  .page.enter .stagger,.page.enter-detail .stagger{animation:none}
}
@media(max-width:820px){#side{display:none}.grid{grid-template-columns:1fr}
  .page{padding:24px 20px 48px}.info{grid-template-columns:1fr 1fr}}
</style>
</head>
<body>
<div id="app">
  <aside id="side">
    <div class="lights" aria-hidden="true"><i class="lr"></i><i class="ly"></i><i class="lg"></i></div>
    <div class="searchbox">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
      <input id="q" type="search" autocomplete="off">
    </div>
    <div id="nav"></div>
    <div class="spacer"></div>
    <div class="brand"><div class="bicon">__ICON_SVG__</div>
      <div><b id="btitle"></b><span id="bsub"></span></div></div>
    <div id="account"></div>
    <button class="sidebtn" id="updsw"></button>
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
  unknownVer:{"zh-CN":"已安装（版本未知）","en":"Installed (version unknown)","ja":"インストール済み（バージョン不明）","ko":"설치됨(버전 알 수 없음)","es":"Instalado (versión desconocida)","fr":"Installé (version inconnue)","de":"Installiert (Version unbekannt)","pt":"Instalado (versão desconhecida)","ru":"Установлено (версия неизвестна)","ar":"مثبّت (الإصدار غير معروف)"},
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
  navExplore:{"zh-CN":"探索","en":"Discover","ja":"見つける","ko":"탐색","es":"Descubrir","fr":"Découvrir","de":"Entdecken","pt":"Descobrir","ru":"Обзор","ar":"اكتشف"},
  navCreate:{"zh-CN":"创作","en":"Create","ja":"制作","ko":"창작","es":"Crear","fr":"Créer","de":"Erstellen","pt":"Criar","ru":"Творчество","ar":"إنشاء"},
  navWork:{"zh-CN":"工作","en":"Work","ja":"仕事","ko":"업무","es":"Trabajo","fr":"Travail","de":"Arbeit","pt":"Trabalho","ru":"Работа","ar":"العمل"},
  navGame:{"zh-CN":"游戏","en":"Play","ja":"ゲーム","ko":"게임","es":"Jugar","fr":"Jeux","de":"Spiele","pt":"Jogos","ru":"Игры","ar":"الألعاب"},
  navDev:{"zh-CN":"开发","en":"Develop","ja":"開発","ko":"개발","es":"Desarrollar","fr":"Développer","de":"Entwickeln","pt":"Desenvolver","ru":"Разработка","ar":"التطوير"},
  navCats:{"zh-CN":"类别","en":"Categories","ja":"カテゴリ","ko":"카테고리","es":"Categorías","fr":"Catégories","de":"Kategorien","pt":"Categorias","ru":"Категории","ar":"الفئات"},
  navUpdates:{"zh-CN":"更新","en":"Updates","ja":"アップデート","ko":"업데이트","es":"Actualizaciones","fr":"Mises à jour","de":"Updates","pt":"Atualizações","ru":"Обновления","ar":"التحديثات"},
  searchWord:{"zh-CN":"搜索","en":"Search","ja":"検索","ko":"검색","es":"Buscar","fr":"Rechercher","de":"Suchen","pt":"Pesquisar","ru":"Поиск","ar":"بحث"},
  heroEyebrow:{"zh-CN":"精选 APP","en":"Featured","ja":"おすすめ","ko":"추천","es":"Destacado","fr":"À la une","de":"Empfohlen","pt":"Destaque","ru":"Выбор редакции","ar":"مميز"},
  heroTitle:{"zh-CN":"好软件，一处装齐","en":"Great software, all in one place","ja":"良いソフトを、ここに全部","ko":"좋은 소프트웨어를 한곳에","es":"Buen software, todo en un sitio","fr":"Les bons logiciels, au même endroit","de":"Gute Software an einem Ort","pt":"Bons programas num só lugar","ru":"Хорошие программы в одном месте","ar":"برامج رائعة في مكان واحد"},
  heroSub:{"zh-CN":"我们的 16 款软件置顶，全球热门开源软件也能搜、能审、能装，名称和介绍自动翻译成你的语言。","en":"Our 16 apps pinned up top, plus the world's popular open source — searchable, safety-checked, installable, auto-translated into your language.","ja":"自作16アプリを固定表示。世界の人気オープンソースも検索・安全確認・インストールでき、名前と説明は自動翻訳。","ko":"우리 앱 16개 고정, 전 세계 인기 오픈소스도 검색·안전 확인·설치 가능, 이름과 소개는 자동 번역.","es":"Nuestras 16 apps fijadas y el open source popular del mundo: buscar, revisar seguridad e instalar, con traducción automática.","fr":"Nos 16 applis épinglées, plus l'open source populaire : recherche, contrôle de sécurité, installation, traduction automatique.","de":"Unsere 16 Apps angeheftet, dazu beliebte Open Source weltweit — suchen, Sicherheit prüfen, installieren, automatisch übersetzt.","pt":"As nossas 16 apps fixadas e o open source popular do mundo: pesquisar, verificar segurança e instalar, com tradução automática.","ru":"Наши 16 приложений закреплены, плюс популярный open source со всего мира: поиск, проверка безопасности, установка, автоперевод.","ar":"تطبيقاتنا الـ16 مثبّتة، إضافة إلى أشهر البرامج مفتوحة المصدر: بحث وفحص أمان وتثبيت وترجمة تلقائية."},
  editors:{"zh-CN":"精选 APP","en":"From the editors","ja":"編集部のおすすめ","ko":"편집자 추천","es":"De los editores","fr":"Choix de la rédaction","de":"Von der Redaktion","pt":"Dos editores","ru":"Выбор редакции","ar":"من المحررين"},
  editorsTitle:{"zh-CN":"AI 工具精选","en":"AI tools, hand-picked","ja":"AIツール厳選","ko":"AI 도구 엄선","es":"Herramientas de IA selectas","fr":"Outils IA sélectionnés","de":"KI-Tools, handverlesen","pt":"Ferramentas de IA selecionadas","ru":"ИИ-инструменты, отбор вручную","ar":"أدوات ذكاء اصطناعي مختارة"},
  editorsSub:{"zh-CN":"本地大模型、AI 表格、隐私脱敏……装之前先看安全评分。","en":"Local models, AI sheets, privacy scrubbing — check the safety score before you install.","ja":"ローカルモデル、AI表、プライバシー保護。入れる前に安全スコアを確認。","ko":"로컬 모델, AI 표, 개인정보 보호. 설치 전에 안전 점수를 확인하세요.","es":"Modelos locales, hojas con IA, privacidad: mira la puntuación de seguridad antes de instalar.","fr":"Modèles locaux, tableurs IA, vie privée : vérifiez le score de sécurité avant d'installer.","de":"Lokale Modelle, KI-Tabellen, Datenschutz — vor dem Installieren den Sicherheitswert prüfen.","pt":"Modelos locais, planilhas com IA, privacidade: veja a pontuação de segurança antes de instalar.","ru":"Локальные модели, ИИ-таблицы, приватность — проверьте оценку безопасности перед установкой.","ar":"نماذج محلية وجداول ذكية وحماية خصوصية — تحقق من درجة الأمان قبل التثبيت."},
  tips:{"zh-CN":"入门","en":"Life hack","ja":"使い方のコツ","ko":"사용 팁","es":"Truco útil","fr":"Astuce","de":"Tipp","pt":"Dica útil","ru":"Лайфхак","ar":"نصيحة مفيدة"},
  tipsTitle:{"zh-CN":"全球热门榜","en":"Global top charts","ja":"世界の人気ランキング","ko":"글로벌 인기 차트","es":"Listas globales","fr":"Classements mondiaux","de":"Globale Charts","pt":"Paradas globais","ru":"Мировые чарты","ar":"التصنيفات العالمية"},
  tipsSub:{"zh-CN":"按星数看全球最受欢迎的开源软件，点星、评论、安装都在这里。","en":"The world's most-starred open source — star it, review it, install it, all here.","ja":"星の数で見る世界の人気オープンソース。スター、レビュー、インストールまでここで。","ko":"별 개수로 보는 전 세계 인기 오픈소스. 별점·리뷰·설치까지 여기서.","es":"El open source con más estrellas del mundo: puntúa, comenta e instala aquí.","fr":"L'open source le plus étoilé au monde : notez, commentez, installez ici.","de":"Die meistgesternte Open Source der Welt — bewerten, kommentieren, installieren.","pt":"O open source com mais estrelas do mundo: avalie, comente e instale aqui.","ru":"Самый звёздный open source мира: оценивайте, комментируйте, устанавливайте здесь.","ar":"أشهر البرامج مفتوحة المصدر عالميًا — قيّم وعلّق وثبّت من هنا."},
  library:{"zh-CN":"我的软件库","en":"My library","ja":"マイライブラリ","ko":"내 라이브러리","es":"Mi biblioteca","fr":"Ma bibliothèque","de":"Meine Bibliothek","pt":"Minha biblioteca","ru":"Моя библиотека","ar":"مكتبتي"},
  librarySub:{"zh-CN":"已安装、已下载、点星和我的仓库都在这里","en":"Installed, downloaded, starred and your repos","ja":"インストール済み・ダウンロード済み・スター・自分のリポジトリ","ko":"설치·다운로드·별표·내 저장소","es":"Instaladas, descargadas, favoritas y tus repos","fr":"Installées, téléchargées, étoilées et vos dépôts","de":"Installiert, geladen, Sterne und deine Repos","pt":"Instalados, baixados, favoritos e seus repos","ru":"Установлено, скачано, звёзды и ваши репозитории","ar":"المثبّت والمنزّل والمفضلة ومستودعاتك"},
  categoriesSub:{"zh-CN":"按主题浏览软件","en":"Browse apps by topic","ja":"テーマ別に探す","ko":"주제별로 탐색","es":"Explora por tema","fr":"Parcourir par thème","de":"Nach Thema stöbern","pt":"Explorar por tema","ru":"Обзор по темам","ar":"تصفح حسب الموضوع"},
  featuredIn:{"zh-CN":"精选推荐","en":"Featured","ja":"おすすめ","ko":"추천","es":"Destacadas","fr":"À la une","de":"Empfohlen","pt":"Destaques","ru":"Рекомендуем","ar":"مميز"},
  topApps:{"zh-CN":"热门软件","en":"Top apps","ja":"人気アプリ","ko":"인기 앱","es":"Apps populares","fr":"Applis populaires","de":"Top-Apps","pt":"Apps populares","ru":"Популярные приложения","ar":"أشهر التطبيقات"},
  preview:{"zh-CN":"预览","en":"Preview","ja":"プレビュー","ko":"미리보기","es":"Vista previa","fr":"Aperçu","de":"Vorschau","pt":"Pré-visualização","ru":"Предпросмотр","ar":"معاينة"},
  whatsNew:{"zh-CN":"最新动态","en":"What’s new","ja":"新着情報","ko":"새로운 소식","es":"Novedades","fr":"Nouveautés","de":"Neuigkeiten","pt":"Novidades","ru":"Что нового","ar":"الجديد"},
  information:{"zh-CN":"信息","en":"Information","ja":"情報","ko":"정보","es":"Información","fr":"Informations","de":"Informationen","pt":"Informações","ru":"Информация","ar":"معلومات"},
  developer:{"zh-CN":"开发者","en":"Developer","ja":"開発者","ko":"개발자","es":"Desarrollador","fr":"Développeur","de":"Entwickler","pt":"Desenvolvedor","ru":"Разработчик","ar":"المطوّر"},
  compatibility:{"zh-CN":"兼容性","en":"Compatibility","ja":"互換性","ko":"호환성","es":"Compatibilidad","fr":"Compatibilité","de":"Kompatibilität","pt":"Compatibilidade","ru":"Совместимость","ar":"التوافق"},
  size:{"zh-CN":"大小","en":"Size","ja":"サイズ","ko":"크기","es":"Tamaño","fr":"Taille","de":"Größe","pt":"Tamanho","ru":"Размер","ar":"الحجم"},
  moreWord:{"zh-CN":"更多","en":"More","ja":"もっと見る","ko":"더 보기","es":"Más","fr":"Plus","de":"Mehr","pt":"Mais","ru":"Ещё","ar":"المزيد"},
  lessWord:{"zh-CN":"收起","en":"Less","ja":"閉じる","ko":"접기","es":"Menos","fr":"Moins","de":"Weniger","pt":"Menos","ru":"Свернуть","ar":"أقل"},
  autoCheck:{"zh-CN":"自动检查更新","en":"Automatically check for updates","ja":"更新を自動確認","ko":"업데이트 자동 확인","es":"Buscar actualizaciones automáticamente","fr":"Rechercher automatiquement les mises à jour","de":"Automatisch nach Updates suchen","pt":"Verificar atualizações automaticamente","ru":"Автоматически проверять обновления","ar":"التحقق تلقائيًا من التحديثات"},
  account:{"zh-CN":"账户","en":"Account","ja":"アカウント","ko":"계정","es":"Cuenta","fr":"Compte","de":"Konto","pt":"Conta","ru":"Аккаунт","ar":"الحساب"},
  myApps:{"zh-CN":"我的软件","en":"My apps","ja":"マイアプリ","ko":"내 앱","es":"Mis apps","fr":"Mes applis","de":"Meine Apps","pt":"Meus apps","ru":"Мои приложения","ar":"تطبيقاتي"},
  pinnedResults:{"zh-CN":"我们的软件","en":"Our apps","ja":"自作アプリ","ko":"우리 앱","es":"Nuestras apps","fr":"Nos applis","de":"Unsere Apps","pt":"Nossos apps","ru":"Наши приложения","ar":"تطبيقاتنا"},
  onlineResults:{"zh-CN":"全球软件","en":"Apps worldwide","ja":"世界のアプリ","ko":"전 세계 앱","es":"Apps del mundo","fr":"Applis du monde entier","de":"Apps weltweit","pt":"Apps do mundo","ru":"Приложения со всего мира","ar":"تطبيقات العالم"},
  switchAccount:{"zh-CN":"切换账户", "en":"Switch account", "ja":"アカウントを切り替え", "ko":"계정 전환", "es":"Cambiar de cuenta", "fr":"Changer de compte", "de":"Konto wechseln", "pt":"Trocar de conta", "ru":"Сменить аккаунт", "ar":"تبديل الحساب"},
  loginOther:{"zh-CN":"登录其他账户", "en":"Sign in with another account", "ja":"別のアカウントでログイン", "ko":"다른 계정으로 로그인", "es":"Iniciar sesión con otra cuenta", "fr":"Se connecter avec un autre compte", "de":"Mit anderem Konto anmelden", "pt":"Entrar com outra conta", "ru":"Войти с другим аккаунтом", "ar":"تسجيل الدخول بحساب آخر"},
  switchTitle:{"zh-CN":"切换商店账户", "en":"Switch store account", "ja":"ストアアカウントを切り替え", "ko":"스토어 계정 전환", "es":"Cambiar la cuenta de la tienda", "fr":"Changer le compte de la boutique", "de":"Store-Konto wechseln", "pt":"Trocar a conta da loja", "ru":"Смена аккаунта магазина", "ar":"تبديل حساب المتجر"},
  switchStep1:{"zh-CN":"1. 先退出当前账户", "en":"1. Sign out of the current account first", "ja":"1. まず現在のアカウントからログアウト", "ko":"1. 먼저 현재 계정에서 로그아웃", "es":"1. Cierra sesión de la cuenta actual", "fr":"1. Déconnectez d'abord le compte actuel", "de":"1. Zuerst vom aktuellen Konto abmelden", "pt":"1. Saia da conta atual primeiro", "ru":"1. Сначала выйдите из текущего аккаунта", "ar":"1. سجّل الخروج من الحساب الحالي أولًا"},
  switchStep2:{"zh-CN":"2. 再登录另一个 GitHub 账户（点星、评论、我的仓库随新账户）", "en":"2. Then sign in with another GitHub account (stars, reviews and your repos follow the new account)", "ja":"2. 別のGitHubアカウントでログイン（スター・レビュー・自分のリポジトリは新しいアカウントに従います）", "ko":"2. 다른 GitHub 계정으로 로그인(별표·리뷰·내 저장소는 새 계정을 따릅니다)", "es":"2. Inicia sesión con otra cuenta de GitHub (favoritos, reseñas y tus repos siguen a la nueva cuenta)", "fr":"2. Connectez-vous avec un autre compte GitHub (étoiles, avis et vos dépôts suivent le nouveau compte)", "de":"2. Mit anderem GitHub-Konto anmelden (Sterne, Bewertungen und deine Repos folgen dem neuen Konto)", "pt":"2. Entre com outra conta do GitHub (favoritos, avaliações e seus repos seguem a nova conta)", "ru":"2. Войдите с другим аккаунтом GitHub (звёзды, отзывы и ваши репозитории — за новым аккаунтом)", "ar":"2. سجّل الدخول بحساب GitHub آخر (النجوم والتقييمات ومستودعاتك تتبع الحساب الجديد)"},
  switchNote:{"zh-CN":"已安装、已下载的软件不会被删除，更新检测照常。商店只切换登录账户，不会要你的密码。", "en":"Installed and downloaded apps stay on this computer and update checks keep working. Only the signed-in account changes; the store never asks for your password.", "ja":"インストール済み・ダウンロード済みアプリは削除されず、更新確認もそのままです。切り替わるのはログインアカウントだけ。パスワードは決して聞きません。", "ko":"설치·다운로드한 앱은 삭제되지 않고 업데이트 확인도 그대로입니다. 로그인 계정만 바뀌며 비밀번호는 절대 묻지 않습니다.", "es":"Las apps instaladas y descargadas no se borran y las actualizaciones siguen igual. Solo cambia la cuenta; nunca pedimos tu contraseña.", "fr":"Les applis installées et téléchargées restent en place et les mises à jour continuent. Seul le compte change ; nous ne demandons jamais votre mot de passe.", "de":"Installierte und heruntergeladene Apps bleiben erhalten, Update-Prüfung läuft weiter. Nur das Konto wechselt; dein Passwort fragen wir nie.", "pt":"Apps instalados e baixados não são apagados e as atualizações continuam. Só a conta muda; nunca pedimos sua senha.", "ru":"Установленные и скачанные приложения не удаляются, проверка обновлений работает как прежде. Меняется только аккаунт; пароль мы никогда не спрашиваем.", "ar":"التطبيقات المثبّتة والمنزّلة لا تُحذف ويستمر التحقق من التحديثات. يتغيّر الحساب فقط؛ لا نطلب كلمة المرور أبدًا."},
  switchConfirm:{"zh-CN":"退出并登录其他账户", "en":"Sign out and switch account", "ja":"ログアウトして切り替え", "ko":"로그아웃하고 전환", "es":"Cerrar sesión y cambiar", "fr":"Se déconnecter et changer", "de":"Abmelden und wechseln", "pt":"Sair e trocar de conta", "ru":"Выйти и сменить аккаунт", "ar":"تسجيل الخروج والتبديل"},
  currentAccount:{"zh-CN":"当前账户", "en":"Current account", "ja":"現在のアカウント", "ko":"현재 계정", "es":"Cuenta actual", "fr":"Compte actuel", "de":"Aktuelles Konto", "pt":"Conta atual", "ru":"Текущий аккаунт", "ar":"الحساب الحالي"},
  recentAccounts:{"zh-CN":"最近用过的账户", "en":"Recently used accounts", "ja":"最近使ったアカウント", "ko":"최근 사용한 계정", "es":"Cuentas recientes", "fr":"Comptes récents", "de":"Zuletzt verwendete Konten", "pt":"Contas recentes", "ru":"Недавние аккаунты", "ar":"الحسابات المستخدمة مؤخرًا"},
  notSignedIn:{"zh-CN":"未登录", "en":"Not signed in", "ja":"未ログイン", "ko":"로그인 안 됨", "es":"Sin iniciar sesión", "fr":"Non connecté", "de":"Nicht angemeldet", "pt":"Não conectado", "ru":"Вы не вошли", "ar":"غير مسجّل الدخول"},
  accountHint:{"zh-CN":"点左下角账户可查看账户页；切换账户先退出、再登录另一个。", "en":"Tap the account at bottom-left for the account page; to switch, sign out, then sign in with another account.", "ja":"左下のアカウントでアカウントページへ。切り替えはログアウトして別アカウントでログイン。", "ko":"왼쪽 아래 계정을 눌러 계정 페이지로. 전환은 로그아웃 후 다른 계정 로그인.", "es":"Toca la cuenta abajo a la izquierda para ver la página de cuenta; para cambiar, cierra sesión e inicia con otra.", "fr":"Touchez le compte en bas à gauche pour la page du compte ; pour changer, déconnectez-vous puis connectez un autre compte.", "de":"Unten links aufs Konto tippen für die Kontoseite; zum Wechseln abmelden und mit anderem Konto anmelden.", "pt":"Toque na conta no canto inferior esquerdo para a página da conta; para trocar, saia e entre com outra.", "ru":"Нажмите аккаунт внизу слева для страницы аккаунта; для смены выйдите и войдите с другим.", "ar":"اضغط الحساب أسفل اليسار لصفحة الحساب؛ للتبديل سجّل الخروج ثم ادخل بحساب آخر."},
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
/* Pre-translated seed for the all-time chart (top 100 zh-CN, top 30 other
   languages) so the first screen is already in the UI language even when
   every live translation endpoint is unreachable from the user's network
   (translate.googleapis.com is blocked in mainland China, which left the
   chart in English on a real machine). Live results overlay the seed. */
const TR_SEED = {"zh-CN\nBuild Your Own X":"自己动手造 X","zh-CN\nMaster programming by recreating your favorite technologies from scratch.":"通过从头开始重新创建您最喜欢的技术来掌握编程。","zh-CN\nAwesome":"精选资源大全","zh-CN\n😎 Awesome lists about all kinds of interesting topics [NOTE: Pull requests are temporarily disabled until I have a chance to catch up with the existing ones]":"😎 关于各种有趣主题的精彩列表 [注意：拉取请求暂时被禁用，直到我有机会赶上现有的请求为止]","zh-CN\nRea":"Rea 逆向工程","zh-CN\nReverse engineer anything, Reimagine everything. RE anything from app behavior down to native binaries.   Discord:                  https://discord.gg/reatools":"对任何事物进行逆向工程，重新构想一切。 RE 从应用程序行为到本机二进制文件的任何内容。   不和谐：https://discord.gg/reatools","zh-CN\nPublic Apis":"公共 API 大全","zh-CN\nA collective list of free APIs":"免费 API 集合列表","zh-CN\nFree Code Camp":"免费编程营","zh-CN\nfreeCodeCamp.org's open-source codebase and curriculum. Learn math, programming, and computer science for free.":"freeCodeCamp.org 的开源代码库和课程。免费学习数学、编程和计算机科学。","zh-CN\nFree Programming Books":"免费编程书籍","zh-CN\n:books: Freely available programming books":"：书籍：免费提供的编程书籍","zh-CN\nOpenclaw":"OpenClaw 智能体","zh-CN\nThe AI that really does things. Any OS. Any Platform. The lobster way. 🦞":"真正做事的人工智能。任何操作系统。任何平台。龙虾方式。 🦞","zh-CN\nSystem Design Primer":"系统设计入门","zh-CN\nLearn how to design large-scale systems. Prep for the system design interview.  Includes Anki flashcards.":"了解如何设计大型系统。准备系统设计面试。  包括 Anki 抽认卡。","zh-CN\nDeveloper Roadmap":"开发者路线图","zh-CN\nInteractive roadmaps, guides and other educational content to help developers grow in their careers.":"交互式路线图、指南和其他教育内容可帮助开发人员在职业生涯中成长。","zh-CN\nCoding Interview University":"编程面试大学","zh-CN\nA complete computer science study plan to become a software engineer.":"成为软件工程师的完整计算机科学研究计划。","zh-CN\nSkills":"技能","zh-CN\nSkills for Real Engineers. Straight from my .agents directory.":"真正工程师的技能。直接来自我的 .agents 目录。","zh-CN\nAwesome Selfhosted":"很棒的自托管","zh-CN\nA list of Free Software network services and web applications which can be hosted on your own servers":"可以在您自己的服务器上托管的自由软件网络服务和 Web 应用程序的列表","zh-CN\nSuperpowers":"超能力","zh-CN\nAn agentic skills framework & software development methodology that works.":"有效的代理技能框架和软件开发方法。","zh-CN\nAwesome Python":"很棒的Python","zh-CN\nThe definitive list that answers \"I want to do X in Python, which tool should I use?\"":"回答“我想用 Python 做 X，我应该使用哪个工具？”的最终列表。","zh-CN\nThe agent harness performance optimization system. Skills, instincts, memory, security, and research-first development for Claude Code, Codex, Opencode, Cursor and beyond.":"代理利用性能优化系统。 Claude Code、Codex、Opencode、Cursor 等的技能、直觉、记忆、安全性和研究优先的开发。","zh-CN\nDeepseek Harness":"深潜安全带","zh-CN\nDeepSeek Harness: Everything is a Plugin.":"DeepSeek Harness：一切都是插件。","zh-CN\nProject Based Learning":"基于项目的学习","zh-CN\nCurated list of project-based tutorials":"基于项目的教程精选列表","zh-CN\nHermes Agent":"爱马仕代理","zh-CN\nThe agent that grows with you":"与您共同成长的代理商","zh-CN\n996 ICU":"996 重症监护室","zh-CN\nRepo for counting stars and contributing. Press F to pay respect to glorious developers.":"用于计算星星和贡献的仓库。按 F 向光荣的开发者致敬。","zh-CN\nThe Book Of Secret Knowledge":"秘密知识之书","zh-CN\nA collection of inspiring lists, manuals, cheatsheets, blogs, hacks, one-liners, cli/web tools and more.":"一系列鼓舞人心的列表、手册、备忘单、博客、黑客、单行话、cli/web 工具等。","zh-CN\nLinux kernel source tree":"Linux 内核源码树","zh-CN\nReact":"反应","zh-CN\nThe library for web and native user interfaces.":"Web 和本机用户界面的库。","zh-CN\nAndrej Karpathy Skills":"安德烈·卡帕蒂技能","zh-CN\nA single CLAUDE.md file to improve Claude Code behavior, derived from Andrej Karpathy's observations on LLM coding pitfalls.":"用于改进 Claude 代码行为的单个 CLAUDE.md 文件，源自 Andrej Karpathy 对 LLM 编码陷阱的观察。","zh-CN\nOpencode":"开放代码","zh-CN\nThe open source coding agent.":"开源编码代理。","zh-CN\nOrca":"虎鲸","zh-CN\nOrca lets you run a fleet of bots with your own subscription (e.g. Claude Code, Grok, Agy, Codex). Available on desktop, mobile and remote runtime.":"Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。可在桌面、移动和远程运行时使用。","zh-CN\nFirecrawl":"火行","zh-CN\nFirecrawl is the knowledge infrastructure to make your agents smarter. It connects your agents to the web, and to Alexandria, our library of everything else.":"Firecrawl 是让您的座席变得更聪明的知识基础设施。它将您的代理连接到网络以及我们的图书馆 Alexandria。","zh-CN\nAll Algorithms implemented in Python":"所有算法均用Python实现","zh-CN\nPonytail":"马尾辫","zh-CN\nMakes your AI agent think like the laziest senior dev in the room. The best code is the code you never wrote.":"让你的人工智能代理像房间里最懒的高级开发人员一样思考。最好的代码是你从未编写过的代码。","zh-CN\nA feature-rich command-line audio/video downloader":"功能丰富的命令行音频/视频下载器","zh-CN\nFair-code workflow automation platform with native AI capabilities. Combine visual building with custom code, self-host or cloud, 400+ integrations.":"具有原生 AI 功能的公平代码工作流程自动化平台。将可视化构建与自定义代码、自托管或云、400 多个集成相结合。","zh-CN\nPublic repository for Agent Skills":"代理技能的公共存储库","zh-CN\nComputer Science":"计算机科学","zh-CN\n🎓 Path to a free self-taught education in Computer Science!":"🎓 计算机科学免费自学教育之路！","zh-CN\nFree Domain":"免费域名","zh-CN\nFree domain registration and practical DNS learning resources for everyone.":"为所有人提供免费域名注册和实用的 DNS 学习资源。","zh-CN\nVue":"维埃","zh-CN\nThis is the repo for Vue 2. For Vue 3, go to https://github.com/vuejs/core":"这是 Vue 2 的存储库。对于 Vue 3，请访问 https://github.com/vuejs/core","zh-CN\nMarkitdown":"降价","zh-CN\nPython tool for converting files and office documents to Markdown.":"用于将文件和 Office 文档转换为 Markdown 的 Python 工具。","zh-CN\nMicrosoft Activation Scripts":"微软激活脚本","zh-CN\nOpen-source Windows and Office activator featuring HWID, Ohook, TSforge, and Online KMS activation methods, along with advanced troubleshooting.":"开源 Windows 和 Office 激活器，具有 HWID、Ohook、TSforge 和在线 KMS 激活方法，以及高级故障排除功能。","zh-CN\nAwesome Go":"很棒的围棋","zh-CN\nA curated list of awesome Go frameworks, libraries and software":"精选的精彩 Go 框架、库和软件列表","zh-CN\nTensorflow":"张量流","zh-CN\nAn Open Source Machine Learning Framework for Everyone":"适合所有人的开源机器学习框架","zh-CN\nHello Git Hub":"你好 Git 中心","zh-CN\nJavascript Algorithms":"JavaScript 算法","zh-CN\n📝 Algorithms and data structures implemented in JavaScript with explanations and links to further readings":"📝 用 Ja​​vaScript 实现的算法和数据结构，并附有解释和进一步阅读的链接","zh-CN\nVscode":"VS代码","zh-CN\nVisual Studio Code":"视觉工作室代码","zh-CN\nClaw Code":"爪码","zh-CN\nAn agent-managed museum exhibit, built in Rust with Gajae-Code / LazyCodex — developed and maintained with no human intervention.":"一个由代理管理的博物馆展览，使用 Rust 和 Gajae-Code / LazyCodex 构建 - 无需人工干预即可开发和维护。","zh-CN\nOllama":"成为","zh-CN\nGet up and running with Inkling, Kimi, GLM, MiniMax, DeepSeek, gpt-oss, Qwen, Gemma and other models.":"启动并运行 Inkling、Kimi、GLM、MiniMax、DeepSeek、gpt-oss、Qwen、Gemma 和其他模型。","zh-CN\nOhmyzsh":"奥梅兹什","zh-CN\n🙃 A delightful, community-driven framework for managing your zsh configuration. Built by 2,600+ contributors, with hundreds of plugins (git, rails, laravel, node, python, docker, kubectl, aws, and more), themes to spice up your terminal, and automatic updates to keep your command line feeling like home.":"🙃 一个令人愉快的、社区驱动的框架，用于管理您的 zsh 配置。由 2,600 多名贡献者构建，拥有数百个插件（git、rails、laravel、node、python、docker、kubectl、aws 等）、为您的终端增添趣味的主题，以及让您的命令行感觉像在家里一样的自动更新。","zh-CN\nAuto GPT":"自动GPT","zh-CN\nAutoGPT gives you a team of AI experts for research, content, sales, and operations. Use the managed platform or self-host with your own infrastructure and model access.":"AutoGPT 为您提供一支由 AI 专家组成的团队，负责研究、内容、销售和运营。使用具有您自己的基础设施和模型访问权限的托管平台或自托管平台。","zh-CN\nPython 100 Days":"Python 100 天","zh-CN\nCS Notes":"CS笔记","zh-CN\nYou Dont Know JS":"你不懂JS","zh-CN\nA book series (2 published editions) on the JS language.":"关于 JS 语言的系列书籍（已出版 2 版）。","zh-CN\nFlutter":"扑","zh-CN\nFlutter makes it easy and fast to build beautiful apps for mobile and beyond":"Flutter 让您可以轻松快速地为移动设备及其他领域构建精美的应用程序","zh-CN\nPrompts Chat":"提示聊天","zh-CN\nf.k.a. Awesome ChatGPT Prompts. Share, discover, and collect prompts from the community. Free and open source — self-host for your organization with complete privacy.":"F.K.A.很棒的 ChatGPT 提示。分享、发现并收集社区中的提示。免费和开源——为您的组织自行托管，并具有完全的隐私。","zh-CN\nAgency Agents":"代理代理商","zh-CN\nA complete AI agency at your fingertips - From frontend wizards to Reddit community ninjas, from whimsy injectors to reality checkers. Each agent is a specialized expert with personality, processes, and proven deliverables.":"触手可及的完整人工智能机构 - 从前端向导到 Reddit 社区忍者，从奇思妙想的注入者到现实检查者。每个代理都是一位具有个性、流程和经过验证的可交付成果的专业专家。","zh-CN\nUI Ux Pro Max Skill":"UI Ux Pro Max 技能","zh-CN\nAn AI skill that provides design intelligence for building professional UI/UX across multiple platforms.":"一种人工智能技能，为跨多个平台构建专业的 UI/UX 提供设计智能。","zh-CN\nGitignore":"吉蒂诺尔","zh-CN\nA collection of useful .gitignore templates":"有用的 .gitignore 模板集合","zh-CN\nBootstrap":"引导程序","zh-CN\nThe most popular HTML, CSS, and JavaScript framework for developing responsive, mobile first projects on the web.":"最流行的 HTML、CSS 和 JavaScript 框架，用于在 Web 上开发响应式、移动优先的项目。","zh-CN\nTransformers":"变形金刚","zh-CN\n🤗 Transformers: the model-definition framework for state-of-the-art machine learning models in text, vision, audio, and multimodal models, for both inference and training.":"🤗 Transformers：文本、视觉、音频和多模态模型中最先进的机器学习模型的模型定义框架，用于推理和训练。","zh-CN\nClash Verge Rev":"冲突边缘修订版","zh-CN\nA modern GUI client based on Tauri, designed to run in Windows, macOS and Linux for tailored proxy experience. DESKTOP devices only.":"基于 Tauri 的现代 GUI 客户端，设计用于在 Windows、macOS 和 Linux 中运行，以提供定制的代理体验。仅限桌面设备。","zh-CN\nGraphify":"图形化","zh-CN\nTurn any codebase, with its docs, SQL schemas, configs, and PDFs, into a queryable knowledge graph. A /graphify skill for Claude Code, Cursor, Codex, and Gemini CLI: local deterministic AST parsing, every edge explained, no vector store.":"将任何代码库及其文档、SQL 架构、配置和 PDF 转换为可查询的知识图。适用于 Claude Code、Cursor、Codex 和 Gemini CLI 的 /graphify 技能：本地确定性 AST 解析，每条边均已解释，无向量存储。","zh-CN\nCC Switch":"恒流开关","zh-CN\nA cross-platform desktop All-in-One assistant for Claude Code, Codex, OpenCode,DeepSeek Harness and more. Only official website: ccswitch.io":"一款跨平台桌面一体式助手，适用于 Claude Code、Codex、OpenCode、DeepSeek Harness 等。唯一官方网站：ccswitch.io","zh-CN\nStable Diffusion Webui":"稳定扩散Webui","zh-CN\nStable Diffusion web UI":"稳定的扩散网页用户界面","zh-CN\nDify":"差异","zh-CN\nBuild Agentic workflows, RAG pipelines, with rich AI model and tool support on one collaborative workspace. Deploy on cloud, VPC, or self-hosted, so teams move from prototype to production without rebuilding the stack.":"在一个协作工作空间上构建 Agentic 工作流程、RAG 管道，并提供丰富的 AI 模型和工具支持。在云、VPC 或自托管上部署，因此团队无需重建堆栈即可从原型转向生产。","zh-CN\nThe Art Of Command Line":"命令行的艺术","zh-CN\nMaster the command line, in one page":"一页掌握命令行","zh-CN\nOpen Webui":"打开网页界面","zh-CN\nUser-friendly AI Interface (Supports Ollama, OpenAI API, ...)":"用户友好的 AI 界面（支持 Ollama、OpenAI API...）","zh-CN\nClaude Code":"克劳德·科德","zh-CN\nClaude Code is an agentic coding tool that lives in your terminal, understands your codebase, and helps you code faster by executing routine tasks, explaining complex code, and handling git workflows - all through natural language commands.":"Claude Code 是一种代理编码工具，它位于您的终端中，了解您的代码库，并通过执行例行任务、解释复杂代码和处理 git 工作流程来帮助您更快地编码 - 所有这些都通过自然语言命令进行。","zh-CN\nJava Guide":"Java指南","zh-CN\nScrcpy":"抄袭","zh-CN\nDisplay and control your Android device":"显示和控制您的 Android 设备","zh-CN\nSpec Kit":"规格套件","zh-CN\n💫 Toolkit to help you get started with SDD or any other process!":"💫 帮助您开始使用 SDD 或任何其他流程的工具包！","zh-CN\nLangflow":"朗弗洛","zh-CN\nLangflow is a powerful tool for building and deploying AI-powered agents and workflows.":"Langflow 是一个强大的工具，用于构建和部署人工智能驱动的代理和工作流程。","zh-CN\nComfy UI":"舒适的用户界面","zh-CN\nThe most powerful and modular diffusion model GUI, api and backend with a graph/nodes interface. The fastest local inference engine in the world.":"最强大的模块化扩散模型 GUI、API 和带有图形/节点接口的后端。世界上最快的本地推理引擎。","zh-CN\nMoney Printer Turbo":"印钞机涡轮增压","zh-CN\nLangchain":"朗查恩","zh-CN\nThe agent engineering platform.":"代理工程平台。","zh-CN\nAwesome Design MD":"很棒的设计MD","zh-CN\nA collection of DESIGN.md files analysis by popular brand design systems. Drop one into your project and let coding agents generate a matching UI.":"流行品牌设计系统的 DESIGN.md 文件分析集合。将一个项目放入您的项目中，让编码代理生成匹配的 UI。","zh-CN\nAwesome LLM Apps":"很棒的法学硕士应用程序","zh-CN\n100+ AI Agents, Agent Skills and RAG Apps - Free and Open Source.":"100 多个 AI 代理、代理技能和 RAG 应用程序 - 免费且开源。","zh-CN\nIptv":"网络电视","zh-CN\nCollection of publicly available IPTV channels from all over the world":"来自世界各地的公开 IPTV 频道集合","zh-CN\nJavascript":"JavaScript","zh-CN\nJavaScript Style Guide":"JavaScript 风格指南","zh-CN\nGstack":"堆栈","zh-CN\nShip agent-written code you can trust: review, QA, a destructive-command guard and PRs that carry their own evidence, for Claude Code and other coding agents.":"交付您可以信任的代理编写的代码：针对 Claude Code 和其他编码代理的审查、QA、破坏性命令警卫和带有自己证据的 PR。","zh-CN\nA list of SaaS, PaaS and IaaS offerings that have free tiers of interest to devops and infradev":"具有 devops 和 infradev 感兴趣的免费级别的 SaaS、PaaS 和 IaaS 产品列表","zh-CN\nSystem Prompts And Models Of AI Tools":"AI工具的系统提示及型号","zh-CN\nFULL Augment Code, Claude Code, Cluely, CodeBuddy, Comet, Cursor, Devin AI, Junie, Kiro, Leap.new, Lovable, Manus, NotionAI, Orchids.app, Perplexity, Poke, Qoder, Replit, Same.dev, Trae, Traycer AI, VSCode Agent, Warp.dev, Windsurf, Xcode, Z.ai Code, Dia & v0. (And other Open Sourced) System Prompts, Internal Tools & AI Models":"完整增强代码、Claude Code、Cluely、CodeBuddy、Comet、Cursor、Devin AI、Junie、Kiro、Leap.new、Lovable、Manus、NotionAI、Orchids.app、Perplexity、Poke、Qoder、Replit、Same.dev、Trae、Traycer AI、VSCode Agent、Warp.dev、Windsurf、Xcode、Z.ai Code、Dia 和 v0。 （和其他开源）系统提示、内部工具和人工智能模型","zh-CN\nCurated coding interview preparation materials for busy software engineers":"为忙碌的软件工程师精心策划的编码面试准备材料","zh-CN\nThe React Framework":"反应框架","zh-CN\nMicrosoft PowerToys is a collection of utilities that supercharge productivity and customization on Windows":"Microsoft PowerToys 是一系列实用程序，可提高 Windows 上的工作效率和自定义功能","zh-CN\nCommand-line program to download videos from YouTube.com and other video sites":"用于从 YouTube.com 和其他视频网站下载视频的命令行程序","zh-CN\nLlama CPP":"致电 CPP","zh-CN\nLLM inference in C/C++":"C/C++ 中的 LLM 推理","zh-CN\nCodex":"法典","zh-CN\nCoding agent that runs in your terminal":"在您的终端中运行的编码代理","zh-CN\nVoiceStudio is the open-source, fully-local ElevenLabs alternative — voice cloning, voice design, video dubbing, dictation, transcription & audiobook creation in 646 languages.":"VoiceStudio 是 ElevenLabs 的开源、完全本地化替代方案 — 提供 646 种语言的语音克隆、语音设计、视频配音、听写、转录和有声读物创建。","zh-CN\nAn open-source remote desktop application designed for self-hosting, as an alternative to TeamViewer.":"一款专为自托管而设计的开源远程桌面应用程序，作为 TeamViewer 的替代品。","zh-CN\nGo":"去","zh-CN\nThe Go programming language":"Go 编程语言","zh-CN\nVirtual whiteboard for sketching hand-drawn like diagrams":"用于绘制手绘图的虚拟白板","zh-CN\nAgent skills that give coding agents taste: art direction, reference images and a browser check instead of generic AI pages":"赋予编码代理品味的代理技能：艺术指导、参考图像和浏览器检查，而不是通用的 AI 页面","zh-CN\nCrack LeetCode, not only how, but also why.":"破解 LeetCode，不仅要知道如何破解，还要知道为什么破解。","zh-CN\nThe design vocabulary for your coding agent. Steer with polish and bolder, review with critique and audit, catch AI slop before it ships.":"编码代理的设计词汇。更加优雅和大胆地进行引导，通过批评和审计进行审查，在人工智能发布之前抓住它。","zh-CN\nHello Algo":"你好，某事","zh-CN\n《Hello 算法》：动画图解、一键运行的数据结构与算法教程。支持简中、繁中、English、日本語、Русский、한국어，提供 Python, Java, C++, C, C#, JS, Go, Swift, Rust, Ruby, Kotlin, TS, Dart 等代码实现":"《Hello 算法》：动画图解、一键运行的数据结构与算法教程。支持简中、繁中、English、日本语、Русский、한국어，提供 Python, Java, C++, C, C#, JS, Go, Swift, Rust, Ruby, Kotlin, TS, Dart 等代码实现","zh-CN\nAgent Reach":"代理范围","zh-CN\nGive your AI agent eyes to see the entire internet. Read & search Twitter, Reddit, YouTube, GitHub, Bilibili, XiaoHongShu — one CLI, zero API fees.":"让您的人工智能代理有一双能够看到整个互联网的眼睛。阅读和搜索 Twitter、Reddit、YouTube、GitHub、Bilibili、小红书 — 一个 CLI，零 API 费用。","zh-CN\nUI":"用户界面","zh-CN\nComposable, accessible components with thoughtful defaults. Build your own component library with code you can customize, extend, and make your own.":"可组合、可访问的组件，具有周到的默认值。使用您可以自定义、扩展和制作自己的代码构建您自己的组件库。","zh-CN\nPi":"圆周率","zh-CN\nAI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI":"AI代理工具包：统一LLM API、代理循环、TUI、编码代理CLI","zh-CN\nCaveman":"穴居人","zh-CN\nwhy use many token when few token do trick. Skill + local proxy for coding agents: shorter answers, smaller tool output, every original recoverable.":"当很少的令牌可以欺骗时为什么要使用很多令牌。编码代理的技能+本地代理：更短的答案，更小的工具输出，每个原始可恢复。","zh-CN\n30 Seconds Of Code":"30 秒代码","zh-CN\nCoding articles to level up your development skills":"编写文章以提高您的开发技能","zh-CN\nAwesome Hacking":"很棒的黑客攻击","zh-CN\nA collection of various awesome lists for hackers, pentesters and security researchers":"为黑客、渗透测试人员和安全研究人员提供的各种精彩列表的集合","zh-CN\nTrading Agents":"贸易代理","zh-CN\nTradingAgents: Towards Agentic Finance Research":"TradingAgents：迈向代理金融研究","zh-CN\nKubernetes":"库伯内斯","zh-CN\nProduction-Grade Container Scheduling and Management":"生产级容器调度和管理","zh-CN\nAgent Skills":"代理技巧","zh-CN\nProduction-grade engineering skills for AI coding agents.":"AI 编码代理的生产级工程技能。","ja\nBuild Your Own X":"独自の X を構築する","ja\nMaster programming by recreating your favorite technologies from scratch.":"お気に入りのテクノロジーを一から再作成してプログラミングをマスターします。","ja\nAwesome":"素晴らしい","ja\n😎 Awesome lists about all kinds of interesting topics [NOTE: Pull requests are temporarily disabled until I have a chance to catch up with the existing ones]":"😎 あらゆる種類の興味深いトピックに関する素晴らしいリスト [注: プル リクエストは、既存のリクエストに追いつくまで一時的に無効になっています]","ja\nRea":"レア","ja\nReverse engineer anything, Reimagine everything. RE anything from app behavior down to native binaries.   Discord:                  https://discord.gg/reatools":"あらゆるものをリバースエンジニアリングし、すべてを再考します。アプリの動作からネイティブ バイナリに至るまで、あらゆるものを RE します。   Discord: https://discord.gg/reatools","ja\nPublic Apis":"パブリックAPI","ja\nA collective list of free APIs":"無料 API の集合リスト","ja\nFree Code Camp":"無料コードキャンプ","ja\nfreeCodeCamp.org's open-source codebase and curriculum. Learn math, programming, and computer science for free.":"freeCodeCamp.org のオープンソース コードベースとカリキュラム。数学、プログラミング、コンピューター サイエンスを無料で学びましょう。","ja\nFree Programming Books":"無料のプログラミング書籍","ja\n:books: Freely available programming books":":books: 無料で入手できるプログラミング書籍","ja\nOpenclaw":"オープンクロー","ja\nThe AI that really does things. Any OS. Any Platform. The lobster way. 🦞":"本当に何かをするAI。あらゆるOS。あらゆるプラットフォーム。ロブスターのやり方。 🦞","ja\nSystem Design Primer":"システム設計入門書","ja\nLearn how to design large-scale systems. Prep for the system design interview.  Includes Anki flashcards.":"大規模なシステムを設計する方法を学びます。システム設計面接の準備をします。  Anki フラッシュカードが含まれています。","ja\nDeveloper Roadmap":"開発者ロードマップ","ja\nInteractive roadmaps, guides and other educational content to help developers grow in their careers.":"開発者のキャリアの成長を支援するインタラクティブなロードマップ、ガイド、その他の教育コンテンツ。","ja\nCoding Interview University":"コーディング面接大学","ja\nA complete computer science study plan to become a software engineer.":"ソフトウェア エンジニアになるための完全なコンピューター サイエンスの学習計画。","ja\nSkills":"スキル","ja\nSkills for Real Engineers. Straight from my .agents directory.":"本物のエンジニアのためのスキル。私の .agents ディレクトリから直接。","ja\nAwesome Selfhosted":"素晴らしいセルフホスト型","ja\nA list of Free Software network services and web applications which can be hosted on your own servers":"独自のサーバーでホストできるフリー ソフトウェア ネットワーク サービスと Web アプリケーションのリスト","ja\nSuperpowers":"超大国","ja\nAn agentic skills framework & software development methodology that works.":"機能するエージェント スキル フレームワークとソフトウェア開発方法論。","ja\nAwesome Python":"素晴らしいパイソン","ja\nThe definitive list that answers \"I want to do X in Python, which tool should I use?\"":"「Python で X を実行したいのですが、どのツールを使用すればよいですか?」に答える決定的なリストです。","ja\nThe agent harness performance optimization system. Skills, instincts, memory, security, and research-first development for Claude Code, Codex, Opencode, Cursor and beyond.":"エージェントハーネスパフォーマンス最適化システム。クロード コード、コーデックス、オープンコード、カーソルなどのスキル、本能、記憶力、セキュリティ、研究優先の開発。","ja\nDeepseek Harness":"ディープシーク ハーネス","ja\nDeepSeek Harness: Everything is a Plugin.":"DeepSeek ハーネス: すべてはプラグインです。","ja\nProject Based Learning":"プロジェクトベースの学習","ja\nCurated list of project-based tutorials":"プロジェクトベースのチュートリアルの厳選されたリスト","ja\nHermes Agent":"ヘルメスエージェント","ja\nThe agent that grows with you":"あなたとともに成長するエージェント","ja\nRepo for counting stars and contributing. Press F to pay respect to glorious developers.":"星の数を数えて貢献するためのリポジトリ。輝かしい開発者に敬意を表するには F を押してください。","ja\nThe Book Of Secret Knowledge":"秘密の知識の本","ja\nA collection of inspiring lists, manuals, cheatsheets, blogs, hacks, one-liners, cli/web tools and more.":"インスピレーションを与えるリスト、マニュアル、チートシート、ブログ、ハック、ワンライナー、CLI/Web ツールなどのコレクション。","ja\nLinux kernel source tree":"Linuxカーネルソースツリー","ja\nReact":"反応する","ja\nThe library for web and native user interfaces.":"Web およびネイティブ ユーザー インターフェイス用のライブラリ。","ja\nAndrej Karpathy Skills":"アンドレイ・カルパシーのスキル","ja\nA single CLAUDE.md file to improve Claude Code behavior, derived from Andrej Karpathy's observations on LLM coding pitfalls.":"クロード コードの動作を改善する単一の CLAUDE.md ファイル。LLM コーディングの落とし穴に関する Andrej Karpathy の観察から派生しました。","ja\nOpencode":"オープンコード","ja\nThe open source coding agent.":"オープンソースのコーディング エージェント。","ja\nOrca":"シャチ","ja\nOrca lets you run a fleet of bots with your own subscription (e.g. Claude Code, Grok, Agy, Codex). Available on desktop, mobile and remote runtime.":"Orca を使用すると、独自のサブスクリプションでボットのフリートを実行できます (Claude Code、Grok、Agy、Codex など)。デスクトップ、モバイル、リモート ランタイムで利用可能です。","ja\nFirecrawl":"ファイアクロール","ja\nFirecrawl is the knowledge infrastructure to make your agents smarter. It connects your agents to the web, and to Alexandria, our library of everything else.":"Firecrawl は、エージェントをより賢くするためのナレッジ インフラストラクチャです。エージェントを Web に接続し、その他すべてのライブラリである Alexandria に接続します。","ja\nPython":"パイソン","ja\nAll Algorithms implemented in Python":"すべてのアルゴリズムは Python で実装されています","ja\nPonytail":"ポニーテール","ja\nMakes your AI agent think like the laziest senior dev in the room. The best code is the code you never wrote.":"AI エージェントに、その部屋で最も怠惰な上級開発者のように考えさせます。最良のコードは、一度も書いたことのないコードです。","ja\nA feature-rich command-line audio/video downloader":"機能豊富なコマンドラインのオーディオ/ビデオ ダウンローダー","ja\nFair-code workflow automation platform with native AI capabilities. Combine visual building with custom code, self-host or cloud, 400+ integrations.":"ネイティブ AI 機能を備えたフェアコード ワークフロー自動化プラットフォーム。ビジュアルな構築とカスタム コード、セルフホストまたはクラウド、400 以上の統合を組み合わせます。","ko\nBuild Your Own X":"나만의 X 만들기","ko\nMaster programming by recreating your favorite technologies from scratch.":"좋아하는 기술을 처음부터 다시 만들어 프로그래밍을 마스터하세요.","ko\nAwesome":"엄청난","ko\n😎 Awesome lists about all kinds of interesting topics [NOTE: Pull requests are temporarily disabled until I have a chance to catch up with the existing ones]":"8 모든 종류의 흥미로운 주제에 대한 멋진 목록 [참고: 기존 항목을 따라잡을 기회가 있을 때까지 끌어오기 요청이 일시적으로 비활성화됩니다.]","ko\nRea":"레아","ko\nReverse engineer anything, Reimagine everything. RE anything from app behavior down to native binaries.   Discord:                  https://discord.gg/reatools":"무엇이든 리버스 엔지니어링하고 모든 것을 재구상해 보세요. 앱 동작부터 기본 바이너리까지 모든 것을 RE.   디스코드: https://discord.gg/reatools","ko\nPublic Apis":"공개 API","ko\nA collective list of free APIs":"무료 API의 전체 목록","ko\nFree Code Camp":"무료 코드 캠프","ko\nfreeCodeCamp.org's open-source codebase and curriculum. Learn math, programming, and computer science for free.":"freeCodeCamp.org의 오픈 소스 코드베이스 및 커리큘럼. 수학, 프로그래밍, 컴퓨터 과학을 무료로 배우세요.","ko\nFree Programming Books":"무료 프로그래밍 서적","ko\n:books: Freely available programming books":":books: 무료로 제공되는 프로그래밍 서적","ko\nOpenclaw":"오픈클로","ko\nThe AI that really does things. Any OS. Any Platform. The lobster way. 🦞":"실제로 일을 하는 AI. 모든 OS. 모든 플랫폼. 랍스터 방식. 🦞","ko\nSystem Design Primer":"시스템 설계 입문서","ko\nLearn how to design large-scale systems. Prep for the system design interview.  Includes Anki flashcards.":"대규모 시스템을 설계하는 방법을 알아보세요. 시스템 설계 인터뷰를 준비하세요.  Anki 플래시카드가 포함되어 있습니다.","ko\nDeveloper Roadmap":"개발자 로드맵","ko\nInteractive roadmaps, guides and other educational content to help developers grow in their careers.":"개발자의 경력 성장을 돕는 대화형 로드맵, 가이드 및 기타 교육 콘텐츠입니다.","ko\nCoding Interview University":"코딩 인터뷰 대학","ko\nA complete computer science study plan to become a software engineer.":"소프트웨어 엔지니어가 되기 위한 완벽한 컴퓨터 과학 학습 계획입니다.","ko\nSkills":"기술","ko\nSkills for Real Engineers. Straight from my .agents directory.":"실제 엔지니어를 위한 기술. 내 .agents 디렉토리에서 바로.","ko\nAwesome Selfhosted":"멋진 셀프호스팅","ko\nA list of Free Software network services and web applications which can be hosted on your own servers":"자신의 서버에서 호스팅할 수 있는 자유 소프트웨어 네트워크 서비스 및 웹 응용 프로그램 목록","ko\nSuperpowers":"초능력","ko\nAn agentic skills framework & software development methodology that works.":"효과적인 에이전트 기술 프레임워크 및 소프트웨어 개발 방법론.","ko\nAwesome Python":"멋진 파이썬","ko\nThe definitive list that answers \"I want to do X in Python, which tool should I use?\"":"\"Python에서 X를 하고 싶은데 어떤 도구를 사용해야 하나요?\"라고 대답하는 최종 목록입니다.","ko\nThe agent harness performance optimization system. Skills, instincts, memory, security, and research-first development for Claude Code, Codex, Opencode, Cursor and beyond.":"에이전트 하네스 성능 최적화 시스템. Claude Code, Codex, Opencode, Cursor 등을 위한 기술, 본능, 기억, 보안 및 연구 우선 개발.","ko\nDeepseek Harness":"심해탐색 마구","ko\nDeepSeek Harness: Everything is a Plugin.":"DeepSeek Harness: 모든 것이 플러그인입니다.","ko\nProject Based Learning":"프로젝트 기반 학습","ko\nCurated list of project-based tutorials":"프로젝트 기반 튜토리얼의 선별된 목록","ko\nHermes Agent":"헤르메스 에이전트","ko\nThe agent that grows with you":"당신과 함께 성장하는 에이전트","ko\n996 ICU":"996 중환자실","ko\nRepo for counting stars and contributing. Press F to pay respect to glorious developers.":"별을 세고 기여하는 저장소입니다. 영광스러운 개발자들에게 경의를 표하려면 F를 누르세요.","ko\nThe Book Of Secret Knowledge":"비밀 지식의 책","ko\nA collection of inspiring lists, manuals, cheatsheets, blogs, hacks, one-liners, cli/web tools and more.":"영감을 주는 목록, 매뉴얼, 치트 시트, 블로그, 해킹, 한 줄짜리 설명, cli/웹 도구 등의 모음입니다.","ko\nLinux":"리눅스","ko\nLinux kernel source tree":"Linux 커널 소스 트리","ko\nReact":"반응하다","ko\nThe library for web and native user interfaces.":"웹 및 기본 사용자 인터페이스용 라이브러리입니다.","ko\nAndrej Karpathy Skills":"안드레이 카르파티 스킬","ko\nA single CLAUDE.md file to improve Claude Code behavior, derived from Andrej Karpathy's observations on LLM coding pitfalls.":"LLM 코딩 함정에 대한 Andrej Karpathy의 관찰에서 파생된 Claude 코드 동작을 개선하기 위한 단일 CLAUDE.md 파일입니다.","ko\nOpencode":"오픈코드","ko\nThe open source coding agent.":"오픈소스 코딩 에이전트.","ko\nOrca":"오르카","ko\nOrca lets you run a fleet of bots with your own subscription (e.g. Claude Code, Grok, Agy, Codex). Available on desktop, mobile and remote runtime.":"Orca를 사용하면 자신만의 구독으로 다양한 봇을 실행할 수 있습니다(예: Claude Code, Grok, Agy, Codex). 데스크톱, 모바일 및 원격 런타임에서 사용할 수 있습니다.","ko\nFirecrawl":"파이어 크롤링","ko\nFirecrawl is the knowledge infrastructure to make your agents smarter. It connects your agents to the web, and to Alexandria, our library of everything else.":"Firecrawl은 에이전트를 더욱 스마트하게 만드는 지식 인프라입니다. 이는 귀하의 에이전트를 웹과 다른 모든 라이브러리인 알렉산드리아에 연결합니다.","ko\nPython":"파이썬","ko\nAll Algorithms implemented in Python":"Python으로 구현된 모든 알고리즘","ko\nPonytail":"포니테일","ko\nMakes your AI agent think like the laziest senior dev in the room. The best code is the code you never wrote.":"AI 에이전트가 방에서 가장 게으른 선임 개발자처럼 생각하게 만듭니다. 최고의 코드는 한번도 작성하지 않은 코드입니다.","ko\nA feature-rich command-line audio/video downloader":"다양한 기능을 갖춘 명령줄 오디오/비디오 다운로더","ko\nFair-code workflow automation platform with native AI capabilities. Combine visual building with custom code, self-host or cloud, 400+ integrations.":"기본 AI 기능을 갖춘 공정한 코드 워크플로 자동화 플랫폼입니다. 시각적 구축을 사용자 정의 코드, 자체 호스트 또는 클라우드, 400개 이상의 통합과 결합합니다.","es\nBuild Your Own X":"Construye tu propia X","es\nMaster programming by recreating your favorite technologies from scratch.":"Domina la programación recreando tus tecnologías favoritas desde cero.","es\nAwesome":"Impresionante","es\n😎 Awesome lists about all kinds of interesting topics [NOTE: Pull requests are temporarily disabled until I have a chance to catch up with the existing ones]":"😎 Listas increíbles sobre todo tipo de temas interesantes [NOTA: las solicitudes de extracción están deshabilitadas temporalmente hasta que tenga la oportunidad de ponerme al día con las existentes]","es\nRea":"rea","es\nReverse engineer anything, Reimagine everything. RE anything from app behavior down to native binaries.   Discord:                  https://discord.gg/reatools":"Realiza ingeniería inversa en cualquier cosa, reimagínalo todo. RE cualquier cosa, desde el comportamiento de la aplicación hasta los binarios nativos.   Discordia: https://discord.gg/reatools","es\nPublic Apis":"API públicas","es\nA collective list of free APIs":"Una lista colectiva de API gratuitas","es\nFree Code Camp":"Campamento de código gratuito","es\nfreeCodeCamp.org's open-source codebase and curriculum. Learn math, programming, and computer science for free.":"Plan de estudios y código base de código abierto de freeCodeCamp.org. Aprenda matemáticas, programación e informática de forma gratuita.","es\nFree Programming Books":"Libros de programación gratuitos","es\n:books: Freely available programming books":":libros: libros de programación disponibles gratuitamente","es\nOpenclaw":"garra abierta","es\nThe AI that really does things. Any OS. Any Platform. The lobster way. 🦞":"La IA que realmente hace las cosas. Cualquier sistema operativo. Cualquier plataforma. A la manera de la langosta. 🦞","es\nSystem Design Primer":"Introducción al diseño de sistemas","es\nLearn how to design large-scale systems. Prep for the system design interview.  Includes Anki flashcards.":"Aprenda a diseñar sistemas a gran escala. Prepárese para la entrevista de diseño del sistema.  Incluye tarjetas de Anki.","es\nDeveloper Roadmap":"Hoja de ruta del desarrollador","es\nInteractive roadmaps, guides and other educational content to help developers grow in their careers.":"Hojas de ruta interactivas, guías y otro contenido educativo para ayudar a los desarrolladores a crecer en sus carreras.","es\nCoding Interview University":"Universidad de entrevistas de codificación","es\nA complete computer science study plan to become a software engineer.":"Un completo plan de estudios de informática para convertirte en ingeniero de software.","es\nSkills":"Habilidades","es\nSkills for Real Engineers. Straight from my .agents directory.":"Habilidades para ingenieros reales. Directamente desde mi directorio .agents.","es\nAwesome Selfhosted":"Impresionante autohospedado","es\nA list of Free Software network services and web applications which can be hosted on your own servers":"Una lista de servicios de red y aplicaciones web de Software Libre que pueden alojarse en sus propios servidores","es\nSuperpowers":"Superpoderes","es\nAn agentic skills framework & software development methodology that works.":"Un marco de habilidades de agente y una metodología de desarrollo de software que funciona.","es\nAwesome Python":"Impresionante pitón","es\nThe definitive list that answers \"I want to do X in Python, which tool should I use?\"":"La lista definitiva que responde \"Quiero hacer X en Python, ¿qué herramienta debo usar?\"","es\nThe agent harness performance optimization system. Skills, instincts, memory, security, and research-first development for Claude Code, Codex, Opencode, Cursor and beyond.":"El agente aprovecha el sistema de optimización del rendimiento. Habilidades, instintos, memoria, seguridad y desarrollo de investigación para Claude Code, Codex, Opencode, Cursor y más.","es\nDeepseek Harness":"Arnés de búsqueda profunda","es\nDeepSeek Harness: Everything is a Plugin.":"Arnés DeepSeek: todo es un complemento.","es\nProject Based Learning":"Aprendizaje basado en proyectos","es\nCurated list of project-based tutorials":"Lista seleccionada de tutoriales basados ​​en proyectos","es\nHermes Agent":"Agente Hermes","es\nThe agent that grows with you":"El agente que crece contigo","es\n996 ICU":"996 UCI","es\nRepo for counting stars and contributing. Press F to pay respect to glorious developers.":"Repo para contar estrellas y contribuir. Presione F para presentar sus respetos a los gloriosos desarrolladores.","es\nThe Book Of Secret Knowledge":"El libro del conocimiento secreto","es\nA collection of inspiring lists, manuals, cheatsheets, blogs, hacks, one-liners, cli/web tools and more.":"Una colección de listas inspiradoras, manuales, hojas de trucos, blogs, trucos, frases ingeniosas, herramientas cli/web y más.","es\nLinux":"linux","es\nLinux kernel source tree":"Árbol de fuentes del kernel de Linux","es\nReact":"Reaccionar","es\nThe library for web and native user interfaces.":"La biblioteca para interfaces de usuario web y nativas.","es\nAndrej Karpathy Skills":"Habilidades de Andrej Karpathy","es\nA single CLAUDE.md file to improve Claude Code behavior, derived from Andrej Karpathy's observations on LLM coding pitfalls.":"Un único archivo CLAUDE.md para mejorar el comportamiento de Claude Code, derivado de las observaciones de Andrej Karpathy sobre los errores de codificación LLM.","es\nOpencode":"código abierto","es\nThe open source coding agent.":"El agente de codificación de código abierto.","es\nOrca lets you run a fleet of bots with your own subscription (e.g. Claude Code, Grok, Agy, Codex). Available on desktop, mobile and remote runtime.":"Orca te permite ejecutar una flota de bots con tu propia suscripción (por ejemplo, Claude Code, Grok, Agy, Codex). Disponible en escritorio, móvil y en tiempo de ejecución remoto.","es\nFirecrawl":"rastreo de fuego","es\nFirecrawl is the knowledge infrastructure to make your agents smarter. It connects your agents to the web, and to Alexandria, our library of everything else.":"Firecrawl es la infraestructura de conocimiento para hacer que sus agentes sean más inteligentes. Conecta a sus agentes a la web y a Alexandria, nuestra biblioteca de todo lo demás.","es\nPython":"Pitón","es\nAll Algorithms implemented in Python":"Todos los algoritmos implementados en Python","es\nPonytail":"cola de caballo","es\nMakes your AI agent think like the laziest senior dev in the room. The best code is the code you never wrote.":"Hace que su agente de IA piense como el desarrollador senior más vago de la sala. El mejor código es el código que nunca escribiste.","es\nYT DLP":"YouTube DLP","es\nA feature-rich command-line audio/video downloader":"Un descargador de audio/vídeo de línea de comandos rico en funciones","es\nFair-code workflow automation platform with native AI capabilities. Combine visual building with custom code, self-host or cloud, 400+ integrations.":"Plataforma de automatización del flujo de trabajo de código justo con capacidades nativas de IA. Combine la construcción visual con código personalizado, autohospedaje o nube, más de 400 integraciones.","fr\nBuild Your Own X":"Construisez votre propre X","fr\nMaster programming by recreating your favorite technologies from scratch.":"Maîtrisez la programmation en recréant vos technologies préférées à partir de zéro.","fr\nAwesome":"Génial","fr\n😎 Awesome lists about all kinds of interesting topics [NOTE: Pull requests are temporarily disabled until I have a chance to catch up with the existing ones]":"😎 Des listes impressionnantes sur toutes sortes de sujets intéressants [REMARQUE : les demandes de tirage sont temporairement désactivées jusqu'à ce que j'aie la possibilité de rattraper celles existantes]","fr\nRea":"Réa","fr\nReverse engineer anything, Reimagine everything. RE anything from app behavior down to native binaries.   Discord:                  https://discord.gg/reatools":"Faites de l'ingénierie inverse, réinventez tout. RE n'importe quoi, du comportement de l'application jusqu'aux binaires natifs.   Discorde : https://discord.gg/reatools","fr\nPublic Apis":"API publiques","fr\nA collective list of free APIs":"Une liste collective d'API gratuites","fr\nFree Code Camp":"Camp de code gratuit","fr\nfreeCodeCamp.org's open-source codebase and curriculum. Learn math, programming, and computer science for free.":"Base de code et programme open source de freeCodeCamp.org. Apprenez gratuitement les mathématiques, la programmation et l'informatique.","fr\nFree Programming Books":"Livres de programmation gratuits","fr\n:books: Freely available programming books":":books : livres de programmation disponibles gratuitement","fr\nOpenclaw":"Griffe ouverte","fr\nThe AI that really does things. Any OS. Any Platform. The lobster way. 🦞":"L'IA qui fait vraiment les choses. N’importe quel système d’exploitation. N'importe quelle plateforme. À la manière du homard. 🦞","fr\nSystem Design Primer":"Introduction à la conception du système","fr\nLearn how to design large-scale systems. Prep for the system design interview.  Includes Anki flashcards.":"Apprenez à concevoir des systèmes à grande échelle. Préparation à l'entretien de conception du système.  Comprend des flashcards Anki.","fr\nDeveloper Roadmap":"Feuille de route du développeur","fr\nInteractive roadmaps, guides and other educational content to help developers grow in their careers.":"Feuilles de route interactives, guides et autres contenus éducatifs pour aider les développeurs à évoluer dans leur carrière.","fr\nCoding Interview University":"Codage Interview Université","fr\nA complete computer science study plan to become a software engineer.":"Un plan d'études complet en informatique pour devenir ingénieur logiciel.","fr\nSkills":"Compétences","fr\nSkills for Real Engineers. Straight from my .agents directory.":"Compétences pour de vrais ingénieurs. Directement depuis mon répertoire .agents.","fr\nAwesome Selfhosted":"Génial auto-hébergé","fr\nA list of Free Software network services and web applications which can be hosted on your own servers":"Une liste de services réseau et d'applications Web de logiciels libres pouvant être hébergés sur vos propres serveurs","fr\nSuperpowers":"Superpouvoirs","fr\nAn agentic skills framework & software development methodology that works.":"Un cadre de compétences agentiques et une méthodologie de développement logiciel qui fonctionnent.","fr\nAwesome Python":"Python génial","fr\nThe definitive list that answers \"I want to do X in Python, which tool should I use?\"":"La liste définitive qui répond « Je veux faire X en Python, quel outil dois-je utiliser ?","fr\nECC":"CEC","fr\nThe agent harness performance optimization system. Skills, instincts, memory, security, and research-first development for Claude Code, Codex, Opencode, Cursor and beyond.":"L’agent exploite le système d’optimisation des performances. Compétences, instincts, mémoire, sécurité et développement axé sur la recherche pour Claude Code, Codex, Opencode, Cursor et au-delà.","fr\nDeepseek Harness":"Harnais de recherche profonde","fr\nDeepSeek Harness: Everything is a Plugin.":"DeepSeek Harness : tout est un plugin.","fr\nProject Based Learning":"Apprentissage par projet","fr\nCurated list of project-based tutorials":"Liste organisée de didacticiels basés sur des projets","fr\nHermes Agent":"Agent Hermès","fr\nThe agent that grows with you":"L'agent qui grandit avec vous","fr\n996 ICU":"996 USI","fr\nRepo for counting stars and contributing. Press F to pay respect to glorious developers.":"Repo pour compter les étoiles et contribuer. Appuyez sur F pour rendre hommage aux glorieux développeurs.","fr\nThe Book Of Secret Knowledge":"Le livre de la connaissance secrète","fr\nA collection of inspiring lists, manuals, cheatsheets, blogs, hacks, one-liners, cli/web tools and more.":"Une collection de listes inspirantes, de manuels, d'aide-mémoire, de blogs, de hacks, de one-liners, d'outils cli/web et bien plus encore.","fr\nLinux kernel source tree":"Arborescence des sources du noyau Linux","fr\nReact":"Réagir","fr\nThe library for web and native user interfaces.":"La bibliothèque pour les interfaces utilisateur Web et natives.","fr\nAndrej Karpathy Skills":"Compétences d'Andrej Karpathy","fr\nA single CLAUDE.md file to improve Claude Code behavior, derived from Andrej Karpathy's observations on LLM coding pitfalls.":"Un seul fichier CLAUDE.md pour améliorer le comportement de Claude Code, dérivé des observations d'Andrej Karpathy sur les pièges du codage LLM.","fr\nOpencode":"Code ouvert","fr\nThe open source coding agent.":"L'agent de codage open source.","fr\nOrca":"Orque","fr\nOrca lets you run a fleet of bots with your own subscription (e.g. Claude Code, Grok, Agy, Codex). Available on desktop, mobile and remote runtime.":"Orca vous permet d'exécuter une flotte de robots avec votre propre abonnement (par exemple Claude Code, Grok, Agy, Codex). Disponible sur ordinateur, mobile et exécution à distance.","fr\nFirecrawl":"Feu d'artifice","fr\nFirecrawl is the knowledge infrastructure to make your agents smarter. It connects your agents to the web, and to Alexandria, our library of everything else.":"Firecrawl est l'infrastructure de connaissances qui rend vos agents plus intelligents. Il connecte vos agents au Web et à Alexandria, notre bibliothèque de tout le reste.","fr\nAll Algorithms implemented in Python":"Tous les algorithmes implémentés en Python","fr\nPonytail":"Queue de cheval","fr\nMakes your AI agent think like the laziest senior dev in the room. The best code is the code you never wrote.":"Permet à votre agent IA de penser comme le développeur senior le plus paresseux de la pièce. Le meilleur code est celui que vous n’avez jamais écrit.","fr\nYT DLP":"YouTube DLP","fr\nA feature-rich command-line audio/video downloader":"Un téléchargeur audio/vidéo en ligne de commande riche en fonctionnalités","fr\nFair-code workflow automation platform with native AI capabilities. Combine visual building with custom code, self-host or cloud, 400+ integrations.":"Plateforme d'automatisation des flux de travail Fair-Code avec des capacités d'IA natives. Combinez la création visuelle avec du code personnalisé, auto-hébergé ou cloud, plus de 400 intégrations.","de\nBuild Your Own X":"Bauen Sie Ihr eigenes X","de\nMaster programming by recreating your favorite technologies from scratch.":"Meistern Sie die Programmierung, indem Sie Ihre Lieblingstechnologien von Grund auf neu erstellen.","de\nAwesome":"Eindrucksvoll","de\n😎 Awesome lists about all kinds of interesting topics [NOTE: Pull requests are temporarily disabled until I have a chance to catch up with the existing ones]":"😎 Tolle Listen zu allen möglichen interessanten Themen [HINWEIS: Pull-Anfragen sind vorübergehend deaktiviert, bis ich die Chance habe, die bestehenden nachzuholen]","de\nReverse engineer anything, Reimagine everything. RE anything from app behavior down to native binaries.   Discord:                  https://discord.gg/reatools":"Alles rückentwickeln, alles neu erfinden. RE alles vom App-Verhalten bis hin zu nativen Binärdateien.   Discord: https://discord.gg/reatools","de\nPublic Apis":"Öffentliche Apis","de\nA collective list of free APIs":"Eine kollektive Liste kostenloser APIs","de\nFree Code Camp":"Kostenloses Code Camp","de\nfreeCodeCamp.org's open-source codebase and curriculum. Learn math, programming, and computer science for free.":"Die Open-Source-Codebasis und der Lehrplan von freeCodeCamp.org. Lernen Sie kostenlos Mathematik, Programmieren und Informatik.","de\nFree Programming Books":"Kostenlose Programmierbücher","de\n:books: Freely available programming books":":books: Frei verfügbare Programmierbücher","de\nOpenclaw":"Offene Klaue","de\nThe AI that really does things. Any OS. Any Platform. The lobster way. 🦞":"Die KI, die wirklich Dinge tut. Jedes Betriebssystem. Jede Plattform. Die Hummerart. 🦞","de\nSystem Design Primer":"Systemdesign-Grundierung","de\nLearn how to design large-scale systems. Prep for the system design interview.  Includes Anki flashcards.":"Erfahren Sie, wie Sie große Systeme entwerfen. Bereiten Sie sich auf das Systemdesign-Interview vor.  Enthält Anki-Lernkarten.","de\nDeveloper Roadmap":"Entwickler-Roadmap","de\nInteractive roadmaps, guides and other educational content to help developers grow in their careers.":"Interaktive Roadmaps, Leitfäden und andere Bildungsinhalte, die Entwicklern dabei helfen, ihre Karriere voranzutreiben.","de\nCoding Interview University":"Coding-Interview-Universität","de\nA complete computer science study plan to become a software engineer.":"Ein vollständiger Informatik-Studienplan, um Software-Ingenieur zu werden.","de\nSkills":"Fähigkeiten","de\nSkills for Real Engineers. Straight from my .agents directory.":"Fähigkeiten für echte Ingenieure. Direkt aus meinem .agents-Verzeichnis.","de\nAwesome Selfhosted":"Fantastisch, selbst gehostet","de\nA list of Free Software network services and web applications which can be hosted on your own servers":"Eine Liste freier Software-Netzwerkdienste und Webanwendungen, die auf Ihren eigenen Servern gehostet werden können","de\nSuperpowers":"Superkräfte","de\nAn agentic skills framework & software development methodology that works.":"Ein Framework für Agentenfähigkeiten und eine Softwareentwicklungsmethodik, die funktioniert.","de\nAwesome Python":"Tolles Python","de\nThe definitive list that answers \"I want to do X in Python, which tool should I use?\"":"Die endgültige Liste mit der Antwort „Ich möchte X in Python ausführen, welches Tool soll ich verwenden?“","de\nThe agent harness performance optimization system. Skills, instincts, memory, security, and research-first development for Claude Code, Codex, Opencode, Cursor and beyond.":"Das System zur Leistungsoptimierung des Agenten nutzt. Fähigkeiten, Instinkte, Gedächtnis, Sicherheit und forschungsorientierte Entwicklung für Claude Code, Codex, Opencode, Cursor und darüber hinaus.","de\nDeepseek Harness":"Deepseek-Geschirr","de\nDeepSeek Harness: Everything is a Plugin.":"DeepSeek Harness: Alles ist ein Plugin.","de\nProject Based Learning":"Projektbasiertes Lernen","de\nCurated list of project-based tutorials":"Kuratierte Liste projektbasierter Tutorials","de\nHermes Agent":"Hermes-Agent","de\nThe agent that grows with you":"Der Agent, der mit Ihnen wächst","de\n996 ICU":"996 Intensivstation","de\nRepo for counting stars and contributing. Press F to pay respect to glorious developers.":"Repo zum Zählen von Sternen und zum Mitmachen. Drücken Sie F, um ruhmreichen Entwicklern Respekt zu zollen.","de\nThe Book Of Secret Knowledge":"Das Buch des geheimen Wissens","de\nA collection of inspiring lists, manuals, cheatsheets, blogs, hacks, one-liners, cli/web tools and more.":"Eine Sammlung inspirierender Listen, Handbücher, Cheatsheets, Blogs, Hacks, Einzeiler, CLI-/Web-Tools und mehr.","de\nLinux kernel source tree":"Quellbaum des Linux-Kernels","de\nReact":"Reagieren","de\nThe library for web and native user interfaces.":"Die Bibliothek für Web- und native Benutzeroberflächen.","de\nAndrej Karpathy Skills":"Andrej Karpathy Fähigkeiten","de\nA single CLAUDE.md file to improve Claude Code behavior, derived from Andrej Karpathy's observations on LLM coding pitfalls.":"Eine einzelne CLAUDE.md-Datei zur Verbesserung des Claude-Code-Verhaltens, abgeleitet aus Andrej Karpathys Beobachtungen zu den Fallstricken der LLM-Codierung.","de\nThe open source coding agent.":"Der Open-Source-Coding-Agent.","de\nOrca lets you run a fleet of bots with your own subscription (e.g. Claude Code, Grok, Agy, Codex). Available on desktop, mobile and remote runtime.":"Mit Orca können Sie eine Flotte von Bots mit Ihrem eigenen Abonnement betreiben (z. B. Claude Code, Grok, Agy, Codex). Verfügbar auf Desktop, Mobilgeräten und Remote-Laufzeit.","de\nFirecrawl":"Feuerkriechen","de\nFirecrawl is the knowledge infrastructure to make your agents smarter. It connects your agents to the web, and to Alexandria, our library of everything else.":"Firecrawl ist die Wissensinfrastruktur, die Ihre Agenten intelligenter macht. Es verbindet Ihre Agenten mit dem Internet und mit Alexandria, unserer Bibliothek für alles andere.","de\nAll Algorithms implemented in Python":"Alle Algorithmen in Python implementiert","de\nPonytail":"Pferdeschwanz","de\nMakes your AI agent think like the laziest senior dev in the room. The best code is the code you never wrote.":"Lässt Ihren KI-Agenten wie den faulsten Senior-Entwickler im Raum denken. Der beste Code ist der Code, den Sie nie geschrieben haben.","de\nA feature-rich command-line audio/video downloader":"Ein funktionsreicher Befehlszeilen-Audio-/Video-Downloader","de\nFair-code workflow automation platform with native AI capabilities. Combine visual building with custom code, self-host or cloud, 400+ integrations.":"Fair-Code-Workflow-Automatisierungsplattform mit nativen KI-Funktionen. Kombinieren Sie visuelle Erstellung mit benutzerdefiniertem Code, Self-Host oder Cloud, über 400 Integrationen.","pt\nBuild Your Own X":"Construa seu próprio X","pt\nMaster programming by recreating your favorite technologies from scratch.":"Domine a programação recriando suas tecnologias favoritas do zero.","pt\nAwesome":"Incrível","pt\n😎 Awesome lists about all kinds of interesting topics [NOTE: Pull requests are temporarily disabled until I have a chance to catch up with the existing ones]":"😎 Listas incríveis sobre todos os tipos de tópicos interessantes [NOTA: solicitações pull estão temporariamente desativadas até que eu tenha a chance de atualizar as existentes]","pt\nReverse engineer anything, Reimagine everything. RE anything from app behavior down to native binaries.   Discord:                  https://discord.gg/reatools":"Faça engenharia reversa de qualquer coisa, reimagine tudo. RE tudo, desde o comportamento do aplicativo até binários nativos.   Discord: https://discord.gg/reatools","pt\nPublic Apis":"APIs públicas","pt\nA collective list of free APIs":"Uma lista coletiva de APIs gratuitas","pt\nFree Code Camp":"Acampamento de código grátis","pt\nfreeCodeCamp.org's open-source codebase and curriculum. Learn math, programming, and computer science for free.":"Base de código e currículo de código aberto do freeCodeCamp.org. Aprenda matemática, programação e ciência da computação gratuitamente.","pt\nFree Programming Books":"Livros de programação gratuitos","pt\n:books: Freely available programming books":":books: Livros de programação disponíveis gratuitamente","pt\nOpenclaw":"Garra Aberta","pt\nThe AI that really does things. Any OS. Any Platform. The lobster way. 🦞":"A IA que realmente faz as coisas. Qualquer sistema operacional. Qualquer plataforma. O jeito da lagosta. 🦞","pt\nSystem Design Primer":"Cartilha de design de sistema","pt\nLearn how to design large-scale systems. Prep for the system design interview.  Includes Anki flashcards.":"Aprenda como projetar sistemas em grande escala. Prepare-se para a entrevista de design do sistema.  Inclui flashcards Anki.","pt\nDeveloper Roadmap":"Roteiro do desenvolvedor","pt\nInteractive roadmaps, guides and other educational content to help developers grow in their careers.":"Roteiros interativos, guias e outros conteúdos educacionais para ajudar os desenvolvedores a crescer em suas carreiras.","pt\nCoding Interview University":"Universidade de entrevista de codificação","pt\nA complete computer science study plan to become a software engineer.":"Um plano completo de estudo de ciência da computação para se tornar um engenheiro de software.","pt\nSkills":"Habilidades","pt\nSkills for Real Engineers. Straight from my .agents directory.":"Habilidades para engenheiros reais. Direto do meu diretório .agents.","pt\nAwesome Selfhosted":"Incrível auto-hospedado","pt\nA list of Free Software network services and web applications which can be hosted on your own servers":"Uma lista de serviços de rede de Software Livre e aplicações web que podem ser hospedadas em seus próprios servidores","pt\nSuperpowers":"Superpoderes","pt\nAn agentic skills framework & software development methodology that works.":"Uma estrutura de habilidades de agente e metodologia de desenvolvimento de software que funciona.","pt\nAwesome Python":"Impressionante Python","pt\nThe definitive list that answers \"I want to do X in Python, which tool should I use?\"":"A lista definitiva que responde \"Quero fazer X em Python, qual ferramenta devo usar?\"","pt\nThe agent harness performance optimization system. Skills, instincts, memory, security, and research-first development for Claude Code, Codex, Opencode, Cursor and beyond.":"O agente aproveita o sistema de otimização de desempenho. Habilidades, instintos, memória, segurança e desenvolvimento de pesquisa para Claude Code, Codex, Opencode, Cursor e muito mais.","pt\nDeepseek Harness":"Arnês de busca profunda","pt\nDeepSeek Harness: Everything is a Plugin.":"DeepSeek Harness: tudo é um plugin.","pt\nProject Based Learning":"Aprendizagem Baseada em Projetos","pt\nCurated list of project-based tutorials":"Lista selecionada de tutoriais baseados em projetos","pt\nHermes Agent":"Agente Hermes","pt\nThe agent that grows with you":"O agente que cresce com você","pt\n996 ICU":"996 UTI","pt\nRepo for counting stars and contributing. Press F to pay respect to glorious developers.":"Repo para contar estrelas e contribuir. Pressione F para prestar homenagem aos desenvolvedores gloriosos.","pt\nThe Book Of Secret Knowledge":"O Livro do Conhecimento Secreto","pt\nA collection of inspiring lists, manuals, cheatsheets, blogs, hacks, one-liners, cli/web tools and more.":"Uma coleção de listas inspiradoras, manuais, cheatsheets, blogs, hacks, one-liners, ferramentas cli/web e muito mais.","pt\nLinux kernel source tree":"Árvore de origem do kernel Linux","pt\nReact":"Reagir","pt\nThe library for web and native user interfaces.":"A biblioteca para interfaces de usuário web e nativas.","pt\nAndrej Karpathy Skills":"Habilidades de Andrej Karpatia","pt\nA single CLAUDE.md file to improve Claude Code behavior, derived from Andrej Karpathy's observations on LLM coding pitfalls.":"Um único arquivo CLAUDE.md para melhorar o comportamento do Claude Code, derivado das observações de Andrej Karpathy sobre as armadilhas da codificação LLM.","pt\nOpencode":"Código aberto","pt\nThe open source coding agent.":"O agente de codificação de código aberto.","pt\nOrca":"orca","pt\nOrca lets you run a fleet of bots with your own subscription (e.g. Claude Code, Grok, Agy, Codex). Available on desktop, mobile and remote runtime.":"Orca permite que você execute uma frota de bots com sua própria assinatura (por exemplo, Claude Code, Grok, Agy, Codex). Disponível em desktop, dispositivos móveis e tempo de execução remoto.","pt\nFirecrawl":"Fogo de artifício","pt\nFirecrawl is the knowledge infrastructure to make your agents smarter. It connects your agents to the web, and to Alexandria, our library of everything else.":"Firecrawl é a infraestrutura de conhecimento para tornar seus agentes mais inteligentes. Ele conecta seus agentes à web e a Alexandria, nossa biblioteca de todo o resto.","pt\nPython":"Pitão","pt\nAll Algorithms implemented in Python":"Todos os algoritmos implementados em Python","pt\nPonytail":"Rabo de cavalo","pt\nMakes your AI agent think like the laziest senior dev in the room. The best code is the code you never wrote.":"Faz seu agente de IA pensar como o desenvolvedor sênior mais preguiçoso da sala. O melhor código é aquele que você nunca escreveu.","pt\nYT DLP":"DLP do YT","pt\nA feature-rich command-line audio/video downloader":"Um downloader de áudio/vídeo de linha de comando rico em recursos","pt\nFair-code workflow automation platform with native AI capabilities. Combine visual building with custom code, self-host or cloud, 400+ integrations.":"Plataforma de automação de fluxo de trabalho de código justo com recursos nativos de IA. Combine construção visual com código personalizado, auto-hospedagem ou nuvem, mais de 400 integrações.","ru\nBuild Your Own X":"Создайте свой собственный X","ru\nMaster programming by recreating your favorite technologies from scratch.":"Овладейте программированием, воссоздавая свои любимые технологии с нуля.","ru\nAwesome":"Потрясающий","ru\n😎 Awesome lists about all kinds of interesting topics [NOTE: Pull requests are temporarily disabled until I have a chance to catch up with the existing ones]":"😎 Потрясающие списки на самые разные интересные темы [ПРИМЕЧАНИЕ: запросы на включение временно отключены, пока у меня не будет возможности просмотреть существующие]","ru\nRea":"Ри","ru\nReverse engineer anything, Reimagine everything. RE anything from app behavior down to native binaries.   Discord:                  https://discord.gg/reatools":"Перепроектируйте что угодно, переосмыслите все. RE что угодно, от поведения приложений до собственных двоичных файлов.   Дискорд: https://discord.gg/reatools","ru\nPublic Apis":"Публичные API","ru\nA collective list of free APIs":"Общий список бесплатных API","ru\nFree Code Camp":"Лагерь бесплатного кода","ru\nfreeCodeCamp.org's open-source codebase and curriculum. Learn math, programming, and computer science for free.":"База кода и учебная программа с открытым исходным кодом freeCodeCamp.org. Изучите математику, программирование и информатику бесплатно.","ru\nFree Programming Books":"Бесплатные книги по программированию","ru\n:books: Freely available programming books":":books: Бесплатные книги по программированию.","ru\nOpenclaw":"Открытый коготь","ru\nThe AI that really does things. Any OS. Any Platform. The lobster way. 🦞":"ИИ, который действительно что-то делает. Любая ОС. Любая платформа. Путь лобстера. 🦞","ru\nSystem Design Primer":"Учебник по проектированию системы","ru\nLearn how to design large-scale systems. Prep for the system design interview.  Includes Anki flashcards.":"Научитесь проектировать крупномасштабные системы. Подготовка к собеседованию по проектированию системы.  Включает карточки Anki.","ru\nDeveloper Roadmap":"Дорожная карта разработчика","ru\nInteractive roadmaps, guides and other educational content to help developers grow in their careers.":"Интерактивные дорожные карты, руководства и другой образовательный контент, который поможет разработчикам расти в карьере.","ru\nCoding Interview University":"Интервью по программированию Университет","ru\nA complete computer science study plan to become a software engineer.":"Полный план обучения информатике, чтобы стать инженером-программистом.","ru\nSkills":"Навыки","ru\nSkills for Real Engineers. Straight from my .agents directory.":"Навыки для настоящих инженеров. Прямо из моего каталога .agents.","ru\nAwesome Selfhosted":"Потрясающий автономный хостинг","ru\nA list of Free Software network services and web applications which can be hosted on your own servers":"Список сетевых служб и веб-приложений бесплатного программного обеспечения, которые можно разместить на ваших собственных серверах.","ru\nSuperpowers":"Суперспособности","ru\nAn agentic skills framework & software development methodology that works.":"Система агентских навыков и методология разработки программного обеспечения, которая работает.","ru\nAwesome Python":"Потрясающий питон","ru\nThe definitive list that answers \"I want to do X in Python, which tool should I use?\"":"Полный список ответов на вопросы: «Я хочу сделать X на Python, какой инструмент мне следует использовать?»","ru\nECC":"ЕСС","ru\nThe agent harness performance optimization system. Skills, instincts, memory, security, and research-first development for Claude Code, Codex, Opencode, Cursor and beyond.":"Агент использует систему оптимизации производительности. Навыки, инстинкты, память, безопасность и первая исследовательская разработка для Claude Code, Codex, Opencode, Cursor и других программ.","ru\nDeepseek Harness":"Ремень глубинного поиска","ru\nDeepSeek Harness: Everything is a Plugin.":"DeepSeek Harness: все — это плагин.","ru\nProject Based Learning":"Проектное обучение","ru\nCurated list of project-based tutorials":"Кураторский список учебных пособий, основанных на проектах","ru\nHermes Agent":"Агент Гермеса","ru\nThe agent that grows with you":"Агент, который растет вместе с вами","ru\n996 ICU":"996 отделение интенсивной терапии","ru\nRepo for counting stars and contributing. Press F to pay respect to glorious developers.":"Репо для подсчета звезд и внесения вклада. Нажмите F, чтобы отдать дань уважения славным разработчикам.","ru\nThe Book Of Secret Knowledge":"Книга Тайных Знаний","ru\nA collection of inspiring lists, manuals, cheatsheets, blogs, hacks, one-liners, cli/web tools and more.":"Коллекция вдохновляющих списков, руководств, шпаргалок, блогов, хаков, острот, инструментов командной строки и веб-интерфейса и многого другого.","ru\nLinux":"Линукс","ru\nLinux kernel source tree":"Дерево исходного кода ядра Linux","ru\nReact":"Реагировать","ru\nThe library for web and native user interfaces.":"Библиотека для веб-интерфейсов и собственных пользовательских интерфейсов.","ru\nAndrej Karpathy Skills":"Андрей Карпаты Навыки","ru\nA single CLAUDE.md file to improve Claude Code behavior, derived from Andrej Karpathy's observations on LLM coding pitfalls.":"Единый файл CLAUDE.md для улучшения поведения Claude Code, созданный на основе наблюдений Андрея Карпати о подводных камнях кодирования LLM.","ru\nOpencode":"Открытый код","ru\nThe open source coding agent.":"Агент кодирования с открытым исходным кодом.","ru\nOrca":"Орка","ru\nOrca lets you run a fleet of bots with your own subscription (e.g. Claude Code, Grok, Agy, Codex). Available on desktop, mobile and remote runtime.":"Orca позволяет вам управлять множеством ботов по вашей собственной подписке (например, Claude Code, Grok, Agy, Codex). Доступно для настольных компьютеров, мобильных устройств и удаленного выполнения.","ru\nFirecrawl":"Огненное ползание","ru\nFirecrawl is the knowledge infrastructure to make your agents smarter. It connects your agents to the web, and to Alexandria, our library of everything else.":"Firecrawl — это инфраструктура знаний, которая сделает ваших агентов умнее. Он соединяет ваших агентов с Интернетом и с Александрией, нашей библиотекой всего остального.","ru\nPython":"Питон","ru\nAll Algorithms implemented in Python":"Все алгоритмы реализованы на Python","ru\nPonytail":"хвостик","ru\nMakes your AI agent think like the laziest senior dev in the room. The best code is the code you never wrote.":"Заставит вашего ИИ-агента думать как самый ленивый старший разработчик в комнате. Лучший код — это код, который вы никогда не писали.","ru\nYT DLP":"Платформа для YouTube","ru\nA feature-rich command-line audio/video downloader":"Многофункциональный загрузчик аудио/видео из командной строки.","ru\nn8n":"н8н","ru\nFair-code workflow automation platform with native AI capabilities. Combine visual building with custom code, self-host or cloud, 400+ integrations.":"Платформа автоматизации рабочих процессов, основанная на честном коде, со встроенными возможностями искусственного интеллекта. Объедините визуальное создание с пользовательским кодом, самостоятельным размещением или облаком, более 400 интеграций.","ar\nBuild Your Own X":"قم ببناء X الخاص بك","ar\nMaster programming by recreating your favorite technologies from scratch.":"أتقن البرمجة من خلال إعادة إنشاء تقنياتك المفضلة من الصفر.","ar\nAwesome":"مذهل","ar\n😎 Awesome lists about all kinds of interesting topics [NOTE: Pull requests are temporarily disabled until I have a chance to catch up with the existing ones]":"😎 قوائم رائعة حول جميع أنواع المواضيع المثيرة للاهتمام [ملاحظة: يتم تعطيل طلبات السحب مؤقتًا حتى تتاح لي الفرصة لمتابعة الطلبات الحالية]","ar\nRea":"ريا","ar\nReverse engineer anything, Reimagine everything. RE anything from app behavior down to native binaries.   Discord:                  https://discord.gg/reatools":"عكس هندسة أي شيء، إعادة تصور كل شيء. أعد أي شيء بدءًا من سلوك التطبيق وصولاً إلى الثنائيات الأصلية.   الديسكورد: https://discord.gg/reatools","ar\nPublic Apis":"أبيس العامة","ar\nA collective list of free APIs":"قائمة جماعية لواجهات برمجة التطبيقات المجانية","ar\nFree Code Camp":"معسكر الكود المجاني","ar\nfreeCodeCamp.org's open-source codebase and curriculum. Learn math, programming, and computer science for free.":"قاعدة التعليمات البرمجية والمناهج الدراسية مفتوحة المصدر لـ freeCodeCamp.org. تعلم الرياضيات والبرمجة وعلوم الكمبيوتر مجانًا.","ar\nFree Programming Books":"كتب برمجة مجانية","ar\n:books: Freely available programming books":":books: كتب البرمجة المتاحة مجانا","ar\nOpenclaw":"مخلب مفتوح","ar\nThe AI that really does things. Any OS. Any Platform. The lobster way. 🦞":"الذكاء الاصطناعي الذي يفعل الأشياء حقًا. أي نظام تشغيل. أي منصة. طريقة جراد البحر. 🦞","ar\nSystem Design Primer":"التمهيدي لتصميم النظام","ar\nLearn how to design large-scale systems. Prep for the system design interview.  Includes Anki flashcards.":"تعلم كيفية تصميم الأنظمة واسعة النطاق. الإعداد لمقابلة تصميم النظام.  تتضمن بطاقات Anki التعليمية.","ar\nDeveloper Roadmap":"خريطة طريق المطور","ar\nInteractive roadmaps, guides and other educational content to help developers grow in their careers.":"خرائط طريق تفاعلية وأدلة ومحتويات تعليمية أخرى لمساعدة المطورين على النمو في حياتهم المهنية.","ar\nCoding Interview University":"جامعة مقابلة الترميز","ar\nA complete computer science study plan to become a software engineer.":"خطة دراسية كاملة لعلوم الكمبيوتر لتصبح مهندس برمجيات.","ar\nSkills":"مهارات","ar\nSkills for Real Engineers. Straight from my .agents directory.":"مهارات للمهندسين الحقيقيين. مباشرة من دليل .agents الخاص بي.","ar\nAwesome Selfhosted":"رهيبة استضافة ذاتية","ar\nA list of Free Software network services and web applications which can be hosted on your own servers":"قائمة بخدمات شبكة البرمجيات المجانية وتطبيقات الويب التي يمكن استضافتها على خوادمك الخاصة","ar\nSuperpowers":"القوى العظمى","ar\nAn agentic skills framework & software development methodology that works.":"إطار مهارات وكيل ومنهجية تطوير البرمجيات التي تعمل.","ar\nAwesome Python":"بايثون رهيبة","ar\nThe definitive list that answers \"I want to do X in Python, which tool should I use?\"":"القائمة النهائية التي تجيب \"أريد تنفيذ X في Python، ما هي الأداة التي يجب أن أستخدمها؟\"","ar\nECC":"إي سي سي","ar\nThe agent harness performance optimization system. Skills, instincts, memory, security, and research-first development for Claude Code, Codex, Opencode, Cursor and beyond.":"نظام تحسين أداء وكيل تسخير. المهارات والغرائز والذاكرة والأمن والتطوير البحثي الأول لـ Claude Code وCodex وOpencode وCursor وما بعده.","ar\nDeepseek Harness":"تسخير ديبسيك","ar\nDeepSeek Harness: Everything is a Plugin.":"أداة DeepSeek Harness: كل شيء عبارة عن مكون إضافي.","ar\nProject Based Learning":"التعلم القائم على المشاريع","ar\nCurated list of project-based tutorials":"قائمة منسقة من البرامج التعليمية القائمة على المشاريع","ar\nHermes Agent":"وكيل هيرميس","ar\nThe agent that grows with you":"الوكيل الذي ينمو معك","ar\n996 ICU":"996 وحدة العناية المركزة","ar\nRepo for counting stars and contributing. Press F to pay respect to glorious developers.":"الريبو لحساب النجوم والمساهمة. اضغط على F لتكريم المطورين المجيدين.","ar\nThe Book Of Secret Knowledge":"كتاب سر المعرفة","ar\nA collection of inspiring lists, manuals, cheatsheets, blogs, hacks, one-liners, cli/web tools and more.":"مجموعة من القوائم الملهمة، والأدلة، وأوراق الغش، والمدونات، والاختراقات، والسطور الواحدة، وأدوات cli/web والمزيد.","ar\nLinux":"لينكس","ar\nLinux kernel source tree":"شجرة مصدر نواة لينكس","ar\nReact":"رد فعل","ar\nThe library for web and native user interfaces.":"مكتبة الويب وواجهات المستخدم الأصلية.","ar\nAndrej Karpathy Skills":"مهارات أندريه كارباثي","ar\nA single CLAUDE.md file to improve Claude Code behavior, derived from Andrej Karpathy's observations on LLM coding pitfalls.":"ملف CLAUDE.md واحد لتحسين سلوك Claude Code، مستمد من ملاحظات Andrej Karpathy حول مخاطر البرمجة في LLM.","ar\nOpencode":"كود مفتوح","ar\nThe open source coding agent.":"وكيل الترميز مفتوح المصدر.","ar\nOrca":"أوركا","ar\nOrca lets you run a fleet of bots with your own subscription (e.g. Claude Code, Grok, Agy, Codex). Available on desktop, mobile and remote runtime.":"يتيح لك Orca تشغيل أسطول من الروبوتات من خلال اشتراكك الخاص (مثل Claude Code وGrok وAgy وCodex). متاح على سطح المكتب والجوال ووقت التشغيل عن بعد.","ar\nFirecrawl":"الزحف الناري","ar\nFirecrawl is the knowledge infrastructure to make your agents smarter. It connects your agents to the web, and to Alexandria, our library of everything else.":"Firecrawl هو البنية التحتية للمعرفة التي تجعل عملائك أكثر ذكاءً. فهو يربط عملائك بالويب، وبمكتبتنا بالإسكندرية التي تحتوي على كل شيء آخر.","ar\nPython":"بايثون","ar\nAll Algorithms implemented in Python":"جميع الخوارزميات المطبقة في بايثون","ar\nPonytail":"ذيل حصان","ar\nMakes your AI agent think like the laziest senior dev in the room. The best code is the code you never wrote.":"يجعل وكيل الذكاء الاصطناعي الخاص بك يفكر وكأنه أكثر المطورين كسلاً في الغرفة. أفضل كود هو الكود الذي لم تكتبه أبدًا.","ar\nA feature-rich command-line audio/video downloader":"أداة تنزيل الصوت/الفيديو الغنية بالميزات من سطر الأوامر","ar\nFair-code workflow automation platform with native AI capabilities. Combine visual building with custom code, self-host or cloud, 400+ integrations.":"منصة أتمتة سير العمل ذات الكود العادل مع إمكانات الذكاء الاصطناعي الأصلية. اجمع بين البناء المرئي والتعليمات البرمجية المخصصة أو المضيف الذاتي أو السحابي، وأكثر من 400 عملية تكامل."};
Object.assign(trCache, TR_SEED);
try { Object.assign(trCache, JSON.parse(localStorage.getItem("gas-tr") || "{}")); } catch(e){}
function saveTrCache(){
  try { const keys = Object.keys(trCache);
    if (keys.length > 2500) keys.slice(0, keys.length - 2500).forEach(k => delete trCache[k]);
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
  if (r.description) ONLINE_DESC[r.full_name] = r.description.trim();
}
function nameFor(full){
  const orig = ONLINE_NAME[full] || repoDisplayName(full);
  return trCache[trKey(orig)] || orig;
}
/* Translation endpoints, raced with hard timeouts: a single endpoint
   hanging (blocked network) must never stall the fallback chain — that
   was the real-machine bug: fetch() to translate.googleapis.com hung
   with no timeout in mainland China, so nothing ever translated.
   Desktop goes through the local store process (/api/translate), which
   tries the same endpoints server-side with no CORS in the way. */
async function fetchT(url, opts, ms){
  const ctl = new AbortController();
  const timer = setTimeout(() => ctl.abort(), ms || 6000);
  try { return await fetch(url, Object.assign({}, opts, {signal: ctl.signal})); }
  finally { clearTimeout(timer); }
}
async function trClients5(texts){
  const qs = texts.map(t => "q=" + encodeURIComponent(t.replace(/\s*\n\s*/g, " "))).join("&");
  const url = "https://clients5.google.com/translate_a/t?client=dict-chrome-ex&sl=auto"
    + "&tl=" + encodeURIComponent(lang) + "&" + qs;
  const r = await fetchT(url);
  if (!r.ok) throw new Error(r.status);
  let d = await r.json();
  if (d && typeof d[0] === "string") d = [d];
  if (!Array.isArray(d) || d.length !== texts.length) throw new Error("batch mismatch");
  return d.map((x, i) => (x && x[0] && x[0].trim()) || texts[i]);
}
async function trGoogle(texts){
  const joined = texts.map(t => t.replace(/\s*\n\s*/g, " ")).join("\n");
  const url = "https://translate.googleapis.com/translate_a/single?client=gtx&sl=auto&dt=t"
    + "&tl=" + encodeURIComponent(lang) + "&q=" + encodeURIComponent(joined);
  const r = await fetchT(url);
  if (!r.ok) throw new Error(r.status);
  const d = await r.json();
  const lines = (d[0] || []).map(seg => seg[0] || "").join("").split("\n");
  if (lines.length !== texts.length) throw new Error("batch mismatch");
  return lines.map((line, i) => line.trim() || texts[i]);
}
async function trMyMemory(text){
  const url = "https://api.mymemory.translated.net/get?q=" + encodeURIComponent(text.slice(0, 450))
    + "&langpair=" + encodeURIComponent("autodetect|" + lang);
  const r = await fetchT(url);
  if (!r.ok) throw new Error(r.status);
  const d = await r.json();
  const out = (d.responseData || {}).translatedText || "";
  if (!out || /INVALID|QUERY LENGTH|MYMEMORY WARNING/.test(out)) throw new Error("translate failed");
  return out;
}
async function trBatch(texts){
  if (DESKTOP){
    try {
      const d = await authPost("/api/translate", {texts, lang});
      if (Array.isArray(d.texts) && d.texts.length === texts.length
          && d.texts.some((x, i) => x && x !== texts[i])) return d.texts;
    } catch(e){}
  }
  try { return await Promise.any([trClients5(texts), trGoogle(texts)]); }
  catch(e){}
  return Promise.all(texts.map(async t => {
    try { return await trMyMemory(t); } catch(e){ return t; } }));
}
async function trOne(text){ return (await trBatch([text]))[0]; }
async function translateOnline(items, attempt){
  attempt = attempt || 0;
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
  document.querySelectorAll("[data-tr-desc],[data-tr-name]").forEach(el => {
    const full = el.dataset.trDesc || el.dataset.trName;
    const orig = el.dataset.trDesc ? (ONLINE_DESC[full] || "") : (ONLINE_NAME[full] || "");
    if (todo.includes(orig)) el.classList.add("tr-pending");
  });
  const chunks = []; let chunk = [], size = 0;
  for (const t of todo){
    if (chunk.length && (chunk.length >= 15 || size + t.length > 3500)){
      chunks.push(chunk); chunk = []; size = 0; }
    chunk.push(t); size += t.length;
  }
  if (chunk.length) chunks.push(chunk);
  await Promise.all(chunks.map(async c => {
    let outs;
    try { outs = await trBatch(c); }
    catch(e){ outs = c; }
    c.forEach((t, i) => { if (outs[i] && outs[i] !== t) trCache[forLang + "\n" + t] = outs[i]; });
  }));
  saveTrCache();
  if (lang !== forLang) return;  // language switched meanwhile; next render uses cache
  document.querySelectorAll("[data-tr-desc]").forEach(el => {
    const full = el.dataset.trDesc, orig = ONLINE_DESC[full] || "";
    const out = trCache[trKey(orig)];
    el.classList.remove("tr-pending");
    if (out && out !== orig && !el.dataset.showingOrig) el.textContent = out;
  });
  document.querySelectorAll("[data-tr-name]").forEach(el => {
    const full = el.dataset.trName, orig = ONLINE_NAME[full] || "";
    const out = trCache[trKey(orig)];
    el.classList.remove("tr-pending");
    if (out && out !== orig && !el.dataset.showingOrig) el.textContent = out;
  });
  /* Anything still untranslated (all endpoints unreachable just now)
     retries twice with backoff instead of staying English forever. */
  if (attempt < 2 && todo.some(t => !trCache[forLang + "\n" + t]))
    setTimeout(() => { if (lang === forLang) translateOnline(items, attempt + 1); },
               4000 * (attempt + 1));
}
const fmt = n => n >= 1000 ? (n/1000).toFixed(n >= 10000 ? 0 : 1).replace(/\.0$/,"") + "k" : String(n ?? 0);
let toastTimer;
function animatePage(detail){
  const page = $("#page"); if(!page) return;
  page.classList.remove("enter","enter-detail"); void page.offsetWidth;
  const targets = page.querySelectorAll(".hero,.ecard,.dhead,section,.cattile,.pcard");
  targets.forEach((el,i)=>{ el.classList.add("stagger");
    el.style.setProperty("--i", Math.min(i,12)); });
  page.classList.add(detail ? "enter-detail" : "enter");
}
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
  if (authUser) rememberAccount(authUser);
  renderSide();
  if (["account","library","starred","myrepos"].includes(view.kind)) render();
  loadStarredSet();
}
function avatarUrl(u, size){
  const a = (u && u.avatar_url) || "";
  return a.startsWith("http") ? a + (a.includes("?") ? "&" : "?") + "s=" + size : a;
}
function rememberAccount(u){
  if (!u || !u.login) return;
  try {
    let list = JSON.parse(localStorage.getItem("gas-recent-accounts") || "[]");
    list = list.filter(x => x.login !== u.login);
    list.unshift({login:u.login, name:u.name || "", avatar_url:u.avatar_url || ""});
    localStorage.setItem("gas-recent-accounts", JSON.stringify(list.slice(0,5)));
  } catch(e){}
}
function recentAccounts(){
  try { return JSON.parse(localStorage.getItem("gas-recent-accounts") || "[]"); }
  catch(e){ return []; }
}
function renderAccount(){
  const box = $("#account"); if (!box) return;
  if (authUser){
    box.innerHTML = `<button class="acctbtn" id="accountBtn"><div class="acct">
      <img src="${esc(avatarUrl(authUser,68))}" alt="" onerror="this.style.visibility='hidden'">
      <div><b>${esc(authUser.name || authUser.login)}</b>
      <span>@${esc(authUser.login)}</span></div></div></button>`;
    $("#accountBtn").onclick = () => { view = {kind:"account"}; render(); };
  } else {
    box.innerHTML = `<button class="acctbtn" id="accountBtn"><div class="acct">
      <img src="" alt="" style="display:none">
      <span class="noavatar" style="width:34px;height:34px;border-radius:50%;background:var(--pill);color:var(--sub);display:flex;align-items:center;justify-content:center;flex:0 0 34px">${GH_ICON}</span>
      <div><b>${esc(extra("loginGithub"))}</b>
      <span>${esc(extra("notSignedIn"))}</span></div></div></button>`;
    $("#accountBtn").onclick = () => { view = {kind:"account"}; render(); };
  }
}
let switchingAccount = false;
function openLogin(){
  const m = $("#loginModal"), sh = $("#loginSheet");
  sh.innerHTML = `<h2>${esc(extra(switchingAccount ? "loginOther" : "loginTitle"))}</h2>
    ${switchingAccount ? `<p>${esc(extra("switchNote"))}</p>` : ""}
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
function closeLogin(){ $("#loginModal").classList.remove("show"); switchingAccount = false; }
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
    rememberAccount(authUser); toast(extra("loginOk") + " · @" + authUser.login);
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
    rememberAccount(authUser); toast(extra("loginOk") + " · @" + authUser.login); return;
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
async function logoutGithub(silent){
  if (authUser) rememberAccount(authUser);
  try { if (DESKTOP) await authPost("/api/auth/logout"); } catch(e){}
  localStorage.removeItem("gas-gh-token");
  localStorage.removeItem("gas-gh-user");
  authUser = null; starredSet = null;
  if (view.kind === "starred" || view.kind === "myrepos")
    view = {kind:"discover"};
  render(); if (!silent) toast(extra("loggedOut"));
}
/* Switch account, store-style: account page -> confirm sheet ->
   sign out current -> sign in with another account. Installed and
   downloaded apps are untouched. */
function openSwitchAccount(){
  const m = $("#loginModal"), sh = $("#loginSheet");
  const cur = authUser ? (authUser.name || authUser.login) + " · @" + authUser.login : "";
  sh.innerHTML = `<h2>${esc(extra("switchTitle"))}</h2>
    <p>${esc(extra("currentAccount"))}：${esc(cur)}</p>
    <div class="step">${esc(extra("switchStep1"))}</div>
    <div class="step">${esc(extra("switchStep2"))}</div>
    <p>${esc(extra("switchNote"))}</p>
    <div class="rowbtns">
      <button class="get big" id="switchGo">${esc(extra("switchConfirm"))}</button>
      <button class="ghost" id="switchCancel">${esc(extra("cancelBtn"))}</button>
    </div>`;
  m.classList.add("show");
  $("#switchCancel").onclick = closeLogin;
  m.onclick = e => { if (e.target === m) closeLogin(); };
  $("#switchGo").onclick = async () => {
    await logoutGithub(true);
    switchingAccount = true;
    view = {kind:"account"}; render();
    openLogin();
  };
}
function pageAccount(){
  const mine = CATALOG.apps.filter(a => isInstalled(a.id) || isDownloaded(a.id));
  const recent = recentAccounts().filter(u => !authUser || u.login !== authUser.login);
  const hero = authUser
    ? `<div class="accthero"><img src="${esc(avatarUrl(authUser,184))}" alt="" onerror="this.style.visibility='hidden'">
        <div><h1>${esc(authUser.name || authUser.login)}</h1>
        <p class="lede">@${esc(authUser.login)} · GitHub</p></div></div>
      <div class="acctactions">
        <button class="get big" id="switchBtn">${esc(extra("switchAccount"))}</button>
        <button class="ghost" id="logoutBtn2">${esc(extra("logout"))}</button>
      </div>`
    : `<div class="accthero"><span class="noavatar">${GH_ICON}</span>
        <div><h1>${esc(extra("notSignedIn"))}</h1>
        <p class="lede">${esc(extra("accountHint"))}</p></div></div>
      <div class="acctactions">
        <button class="get big" id="accountLogin">${esc(extra("loginGithub"))}</button>
      </div>`;
  const rows = `
    <button class="acctrow" data-go="library"><span class="grow">${esc(extra("library"))}
      <span class="sub">${esc(extra("librarySub"))}</span></span>
      <span class="sub">${mine.length}</span><span class="chev">›</span></button>
    ${authUser ? `<button class="acctrow" data-go="starred"><span class="grow">${esc(extra("myStarred"))}</span><span class="chev">›</span></button>
    <button class="acctrow" data-go="myrepos"><span class="grow">${esc(extra("myRepos"))}</span><span class="chev">›</span></button>` : ""}
    <button class="acctrow" data-go="updates"><span class="grow">${esc(extra("navUpdates"))}</span><span class="chev">›</span></button>`;
  const recentHtml = recent.length ? `<section><div class="sec-head"><h2>${esc(extra("recentAccounts"))}</h2></div>
    ${recent.map(u => `<button class="acctrow" data-recent="${esc(u.login)}">
      <img src="${esc(avatarUrl(u,72))}" alt="" onerror="this.style.visibility='hidden'">
      <span class="grow">${esc(u.name || u.login)}<span class="sub">@${esc(u.login)}</span></span>
      <span class="sub">${esc(extra("loginOther"))}</span><span class="chev">›</span></button>`).join("")}
    </section>` : "";
  return `<h1>${esc(extra("account"))}</h1>${hero}
    <section>${rows}</section>${recentHtml}
    <p class="note" style="margin-top:18px">${esc(extra("switchNote"))}</p>${footer()}`;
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
  explore:'<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="m12 3.5 2.6 5.3 5.9.9-4.3 4.1 1 5.8-5.2-2.7-5.2 2.7 1-5.8L3.5 9.7l5.9-.9z"/></svg>',
  create:'<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="M14.5 4.5c2.8-1.8 6-1.6 6-1.6s.2 3.2-1.6 6c-1.5 2.3-4.4 3.4-6.4 3.4l-1.6-1.6c0-2 1.3-4.7 3.6-6.2Z"/><path d="m10.9 10.7-5.4 5.4c-.8.8-2.2 4-2.2 4s3.2-1.4 4-2.2l5.4-5.4"/></svg>',
  work:'<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="M21 3 10.5 13.5M21 3l-6.8 18-3.7-7.5L3 9.8z"/></svg>',
  game:'<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="M12 15c5-3.5 7-8.5 7-12-3.5 0-8.5 2-12 7l-2.5 6L12 15Z"/><circle cx="14.5" cy="9.5" r="1.8"/><path d="M5 15c-1.5.5-2.5 2-3 5 3-.5 4.5-1.5 5-3M9 19c-.5 1.5-2 2.5-5 3 .5-3 1.5-4.5 3-5"/></svg>',
  dev:'<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="m14.5 6.5 3-3 4 4-3 3M13 8l3 3M12.5 8.5 4 17l3 3 8.5-8.5M15 4l5 5"/></svg>',
  cats:'<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3.5" y="3.5" width="7" height="7" rx="1.6"/><rect x="13.5" y="3.5" width="7" height="7" rx="1.6"/><rect x="3.5" y="13.5" width="7" height="7" rx="1.6"/><rect x="13.5" y="13.5" width="7" height="7" rx="1.6"/></svg>',
  updates:'<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v10m0 0 4-4m-4 4-4-4"/><path d="M4 17v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-2"/></svg>',
  cat:'<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="8.5"/></svg>'};
function renderSide(){
  const u = ui();
  document.documentElement.lang = lang;
  document.documentElement.dir = lang === "ar" ? "rtl" : "ltr";
  document.title = u.title;
  $("#btitle").textContent = u.title;
  $("#bsub").textContent = extra("versionLabel") + " " + VERSION;
  const us = $("#updsw"); us.textContent = "↓ " + extra("checkStoreUpdate");
  us.onclick = () => checkStoreUpdate(true);
  $("#q").placeholder = extra("searchWord");
  const item = (kind, key, label, icon) =>
    `<button class="nav ${view.kind===kind && (view.key||"")===key ? "on":""}"
       data-nav="${kind}" data-key="${key}">${icon}${esc(label)}</button>`;
  const prevNav = document.querySelector("#nav .nav.on");
  const prevRect = prevNav ? prevNav.getBoundingClientRect() : null;
  $("#nav").innerHTML =
    item("discover","",extra("navExplore"),ICONS.explore) +
    item("section","ai",extra("navCreate"),ICONS.create) +
    item("section","productivity",extra("navWork"),ICONS.work) +
    item("section","game",extra("navGame"),ICONS.game) +
    item("section","dev",extra("navDev"),ICONS.dev) +
    item("categories","",extra("navCats"),ICONS.cats) +
    `<button class="nav ${view.kind==="updates"?"on":""}" data-nav="updates" data-key="">${ICONS.updates}${esc(extra("navUpdates"))}${updateCount()?`<span class="badge">${updateCount()}</span>`:""}</button>` +
    (authUser ? item("starred","",extra("myStarred"),ICONS.explore) +
                item("myrepos","",extra("myRepos"),ICONS.cats) : "");
  const curNav = document.querySelector("#nav .nav.on");
  if(prevRect && curNav && !matchMedia("(prefers-reduced-motion: reduce)").matches){
    const dy = prevRect.top - curNav.getBoundingClientRect().top;
    if(dy) curNav.animate([{transform:`translateY(${dy}px)`},{transform:"none"}],
      {duration:280, easing:"cubic-bezier(.32,.72,0,1)"});
  }
  document.querySelectorAll("[data-nav]").forEach(b => b.onclick = () => {
    if (b.dataset.nav === "charts" || b.dataset.nav === "section") chartId = b.dataset.key || "top";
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
let localApps = {}, localLoaded = false;
let detailReopen = null;
function isDownloaded(id){ return !!(localApps[id] && localApps[id].path) || !!downloadedMap()[id]; }
function isInstalled(id){ return !!(localApps[id] && localApps[id].installed); }
function installLabel(){ return extra("get"); }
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
  if (DESKTOP && isInstalled(full)){
    const st = appStatus(full);
    const main = st.has ? `<button class="get upd" data-getrepo="${esc(full)}">${esc(extra("updateBtn"))}</button>`
      : `<button class="get ghostbtn" data-uninstall="${esc(full)}">${esc(extra("uninstallBtn"))}</button>`;
    return `<span class="btns"><button class="get" data-openapp="${esc(full)}">${esc(extra("openBtn"))}</button>${main}</span>`;
  }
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
  if (!DESKTOP){ localLoaded = true; return; }
  try {
    const r = await fetch("/api/local-apps", {method:"POST",
      headers:{"Content-Type":"application/json"}, body:"{}"});
    const d = await r.json(); localApps = d.apps || {};
  } catch(e){}
  localLoaded = true;
  if (!detailOpen) render(); else renderSide();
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
  const tiles = CATALOG.apps.slice(0,6).map(a => iconHTML(a)).join("");
  const aiIcons = CATALOG.apps.filter(a => a.cat === "ai").slice(0,3).map(a => iconHTML(a)).join("");
  return `<div class="hero">
      <div><div class="eyebrow">${esc(extra("heroEyebrow"))}</div>
      <h2>${esc(extra("heroTitle"))}</h2><p>${esc(extra("heroSub"))}</p></div>
      <div class="tiles">${tiles}</div></div>
    <div class="cards">
      <button class="ecard" data-navcat="ai"><div style="flex:1">
        <div class="eyebrow">${esc(extra("editors"))}</div>
        <h3>${esc(extra("editorsTitle"))}</h3><p>${esc(extra("editorsSub"))}</p></div>
        <div class="eicons">${aiIcons}</div></button>
      <button class="ecard alt" data-chart="top"><div style="flex:1">
        <div class="eyebrow">${esc(extra("tips"))}</div>
        <h3>${esc(extra("tipsTitle"))}</h3><p>${esc(extra("tipsSub"))}</p></div>
        <div class="eicons">${CATALOG.apps.slice(6,9).map(a => iconHTML(a)).join("")}</div></button>
    </div>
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
function updateMeta(st){
  return st.error && !st.latest ? extra("checkFailed")
    : !st.latest ? extra("updating")
    : `${st.current ? extra("downloadedVer")+" v"+st.current+" · "
        : st.present ? extra("unknownVer")+" · "
        : extra("notDownloaded")+" · "}${extra("latestVer")} v${st.latest}${st.has ? " · "+extra("hasUpdate") : st.current ? " · "+extra("upToDate") : ""}`;
}

function sectionTitle(key){ return extra({ai:"navCreate",productivity:"navWork",game:"navGame",dev:"navDev"}[key] || "navExplore"); }
function pageSection(key){
  const u = ui();
  const cats = key === "dev" ? ["security","system"] : [key];
  const featured = CATALOG.apps.filter(a => cats.includes(a.cat)).slice(0,6);
  return `<h1>${esc(sectionTitle(key))}</h1><p class="lede">${esc(extra("categoriesSub"))}</p>
    ${platBar()}
    ${featured.length ? `<section><div class="sec-head"><h2>${esc(extra("featuredIn"))}</h2></div>
      <div class="grid">${featured.map(pinnedRow).join("")}</div></section>` : ""}
    <section><div class="sec-head"><h2>${esc(extra("topApps"))}</h2>
      <span class="hint">${esc(clean(u.explore))}</span></div>
      <div id="chartList"><p class="note">${esc(u.loading)}</p></div>
      <button class="more" id="chartMore" hidden>${esc(u.loadMore)}</button></section>${footer()}`;
}
function pageCategories(){
  const u = ui();
  const tiles = CATALOG.charts.map(c => `<button class="cattile" data-chart="${c.id}">
      <b>${esc(clean(u["chart_"+c.id] || c.id))}</b><span>${esc(extra("topApps"))}</span></button>`).join("")
    + ["security","ai","productivity","system"].map(c => `<button class="cattile" data-navcat="${c}">
      <b>${esc(u[c])}</b><span>${esc(extra("ours"))}</span></button>`).join("");
  return `<h1>${esc(extra("navCats"))}</h1><p class="lede">${esc(extra("categoriesSub"))}</p>
    <div class="catgrid">${tiles}</div>${footer()}`;
}
function pageLibrary(){
  const mine = CATALOG.apps.filter(a => isInstalled(a.id) || isDownloaded(a.id));
  const online = installedOnlineRepos();
  return `<h1>${esc(extra("library"))}</h1>
    <p class="lede">${authUser ? "@"+esc(authUser.login)+" · " : ""}${esc(extra("librarySub"))}</p>
    ${authUser ? `<div class="tabs"><button class="tab" data-library="starred">${esc(extra("myStarred"))}</button>
      <button class="tab" data-library="myrepos">${esc(extra("myRepos"))}</button></div>`
      : `<div class="updbar"><button class="get big" id="libraryLogin">${esc(extra("loginGithub"))}</button></div>`}
    <section><div class="sec-head"><h2>${esc(extra("myApps"))}</h2></div>
      ${mine.length ? `<div class="grid">${mine.map(pinnedRow).join("")}</div>` : `<p class="note">${esc(ui().empty)}</p>`}
      ${online.length ? online.map(full => `<div class="row" data-repo="${esc(full)}" role="button" tabindex="0">
        <div class="icon">${esc(full.split("/")[1].slice(0,2).toUpperCase())}</div>
        <div class="rmid"><div class="rname" data-tr-name="${esc(full)}">${esc(nameFor(full))}</div>
        <div class="rtag">${esc(full)}</div><div class="rmeta">${esc(extra("installedLabel"))}</div></div>${repoButtons(full)}</div>`).join("") : ""}
    </section>${footer()}`;
}
function pageUpdates(){
  const n = updateCount();
  const rows = CATALOG.apps.map(a => {
    const st = appStatus(a.id);
    const btn = appButtons(a.id, st);
    return `<div class="row" data-open="${esc(a.id)}" role="button" tabindex="0">
      ${iconHTML(a)}
      <div class="rmid"><div class="rname">${esc(appName(a))}</div>
        <div class="rtag">${esc(tagline(a))}</div>
        <div class="rmeta ${st.has?"st-upd":""}">${safetyBadge(pinnedSafety(a.id))} ${esc(updateMeta(st))}</div></div>${btn}</div>`;
  }).join("") + installedOnlineRepos().map(full => {
    const st = appStatus(full);
    return `<div class="row" data-repo="${esc(full)}" role="button" tabindex="0">
      <div class="icon">${esc(full.split("/")[1].slice(0,2).toUpperCase())}</div>
      <div class="rmid"><div class="rname" data-tr-name="${esc(full)}">${esc(nameFor(full))}</div>
        <div class="rtag">${esc(full)}</div>
        <div class="rmeta ${st.has?"st-upd":""}">${esc(updateMeta(st))}</div></div>${repoButtons(full)}</div>`;
  }).join("");
  return `<h1>${esc(extra("updates"))}</h1><p class="lede">${esc(extra("updatesNote"))}</p>
    <label class="switchrow"><input type="checkbox" id="autoCheck" ${localStorage.getItem("gas-auto-check") === "0" ? "" : "checked"}>${esc(extra("autoCheck"))}</label>
    <div class="updbar">
      <button class="get big" id="checkAll">${esc(extra("checkAppUpdates"))}</button>
      ${n?`<button class="ghost" id="updateAll">${esc(extra("updateAll"))} (${n})</button>`:""}
    </div>
    <section><div>${rows}</div></section>${footer()}`;
}
function pageSearch(){
  const u = ui(), q = searchState.q.toLowerCase();
  const mine = CATALOG.apps.filter(a => [a.id, appName(a), tagline(a), appDesc(a)].join(" ").toLowerCase().includes(q));
  return `<h1>${esc(u.searchBtn)}</h1><p class="lede">“${esc(searchState.q)}” · ${esc(u.searchHint)}</p>
    ${platBar()}
    ${mine.length ? `<section><div class="sec-head"><h2>${esc(extra("pinnedResults"))}</h2></div>
      <div class="grid">${mine.map(pinnedRow).join("")}</div></section>` : ""}
    <section><div class="sec-head"><h2>${esc(extra("onlineResults"))}</h2></div>
    <div id="searchList"><p class="note">${esc(u.loading)}</p></div>
    <button class="more" id="searchMore" hidden>${esc(u.loadMore)}</button></section>${footer()}`;
}
function render(){
  detailOpen = false;
  renderSide();
  const page = $("#page");
  page.innerHTML = storeBanner() + (view.kind === "section" ? pageSection(view.key)
    : view.kind === "categories" ? pageCategories()
    : view.kind === "library" ? pageLibrary()
    : view.kind === "account" ? pageAccount()
    : view.kind === "cat" ? pageCat(view.key)
    : view.kind === "updates" ? pageUpdates()
    : view.kind === "charts" ? pageCharts()
    : view.kind === "search" ? pageSearch()
    : view.kind === "starred" ? pageMine("starred")
    : view.kind === "myrepos" ? pageMine("myrepos")
    : pageDiscover());
  $("#main").scrollTop = 0;
  animatePage(false);
  bindStoreBanner(page);
  bindPlatBar(page);
  bindRows(page);
  page.querySelectorAll("[data-chart]").forEach(b => b.onclick = () => {
    chartId = b.dataset.chart; view = {kind:"charts"}; render(); });
  page.querySelectorAll("[data-navcat]").forEach(b => b.onclick = () => {
    view = {kind:"cat", key:b.dataset.navcat}; render(); });
  page.querySelectorAll("[data-library]").forEach(b => b.onclick = () => { view = {kind:b.dataset.library}; render(); });
  const ll = $("#libraryLogin"); if (ll) ll.onclick = openLogin;
  if (view.kind === "account"){
    const sw = $("#switchBtn"); if (sw) sw.onclick = openSwitchAccount;
    const lo = $("#logoutBtn2"); if (lo) lo.onclick = () => logoutGithub();
    const al = $("#accountLogin"); if (al) al.onclick = openLogin;
    page.querySelectorAll("[data-go]").forEach(b => b.onclick = () => {
      view = {kind:b.dataset.go}; render(); });
    page.querySelectorAll("[data-recent]").forEach(b => b.onclick = async () => {
      if (authUser) await logoutGithub(true);
      switchingAccount = true; view = {kind:"account"}; render(); openLogin();
    });
  }
  if (view.kind === "updates"){
    const ac = $("#autoCheck");
    if (ac) ac.onchange = () => localStorage.setItem("gas-auto-check", ac.checked ? "1" : "0");
    const ca = $("#checkAll"); if (ca) ca.onclick = () => checkAppUpdates(true, true);
    const ua = $("#updateAll"); if (ua) ua.onclick = () => updateAllApps(ua);
    if (!appChecked && localLoaded && localStorage.getItem("gas-auto-check") !== "0") checkAppUpdates(false, false);
  }
  if (view.kind === "starred" || view.kind === "myrepos")
    loadMine(view.kind);
  if (view.kind === "charts" || view.kind === "section") loadChart(1, false);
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
  animatePage(true);
  $("#backBtn").onclick = render;
  bindRows($("#page"));
}
function infoGrid(pairs){
  return `<section><div class="sec-head"><h2>${esc(extra("information"))}</h2></div>
    <dl class="info">${pairs.filter(p=>p[1]).map(p =>
    `<div><dt>${esc(p[0])}</dt><dd ${p[2] ? `id="${esc(p[2])}"` : ""}>${esc(p[1])}</dd></div>`).join("")}</dl></section>`;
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

function previewSection(cards){
  if (!cards.length) return "";
  return `<section><div class="sec-head"><h2>${esc(extra("preview"))}</h2></div>
    <div class="preview">${cards.join("")}</div></section>`;
}
function whatsNewSection(){
  return `<section><div class="sec-head"><h2>${esc(extra("whatsNew"))}</h2>
    <span class="hint" id="releaseHint"></span></div>
    <div id="releaseBox"><p class="note">${esc(ui().loading)}</p></div></section>`;
}
async function loadReleaseInfo(full){
  const box = $("#releaseBox"); if (!box) return;
  try {
    const rel = await gh(`${API}/repos/${full}/releases/latest`);
    if (!$("#releaseBox")) return;
    const asset = pickAsset(rel.assets, detectOS());
    const size = asset && asset.size ? (asset.size / 1048576).toFixed(1) + " MB" : "";
    const hint = $("#releaseHint");
    if (hint) hint.textContent = [rel.tag_name, (rel.published_at || "").slice(0,10), size].filter(Boolean).join(" · ");
    const body = String(rel.body || rel.name || "").trim().slice(0, 1200);
    box.innerHTML = body ? `<p class="desc">${esc(body)}</p>` : `<p class="note">${esc(ui().empty)}</p>`;
    const sizeEl = $("#infoSize"); if (sizeEl && size) sizeEl.textContent = size;
  } catch(e){ if ($("#releaseBox")) box.innerHTML = `<p class="note">${esc(ui().noRelease)}</p>`; }
}
function descSection(text){
  const long = String(text || "").length > 220;
  return `<section><p class="desc ${long ? "clamp" : ""}" id="detailDesc">${esc(text)}</p>
    ${long ? `<button class="morebtn" id="descMore">${esc(extra("moreWord"))}</button>` : ""}</section>`;
}
function bindDescMore(){
  const b = $("#descMore"); if (!b) return;
  b.onclick = () => { const d = $("#detailDesc"), on = d.classList.toggle("clamp");
    b.textContent = extra(on ? "moreWord" : "lessWord"); };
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
    `${previewSection(appFeat(a).slice(0,6).map(f => `<div class="pcard">${iconHTML(a)}<b>${esc(f)}</b><p>${esc(tagline(a))}</p></div>`))}
     ${descSection(appDesc(a))}
     <section><div class="sec-head"><h2>${esc(u.features)}</h2></div>
       <ul class="feats">${appFeat(a).map(f=>`<li>${esc(f)}</li>`).join("")}</ul></section>
     ${commentsSection(full)}
     ${whatsNewSection()}
     ${safetyPanel(pinnedSafety(a.id))}
     ${infoGrid([[extra("developer"), CATALOG.owner],[extra("compatibility"), pinnedPlatforms(a).join(" · ")],
       [extra("size"), "—", "infoSize"],[u.license,"MIT"],[u.lang,"10"],[extra("ours"), u[a.cat]]])}
     ${codeSection(full)}`);
  bindStarBtn(full); bindDescMore();
  loadComments(full); loadReleaseInfo(full);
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
      `${previewSection([
         [fmt(r.stargazers_count), u.stars],[fmt(r.forks_count), u.forks],
         [r.language || "—", u.language],[(r.license||{}).spdx_id || "—", u.license]
       ].map(x => `<div class="pcard"><div class="icon"><img src="${esc(r.owner.avatar_url)}&s=124" alt=""></div><b>${esc(x[0])}</b><p>${esc(x[1])}</p></div>`))}
       ${descSection(descFor(full) || r.description || u.noDesc)}
       ${commentsSection(full)}
       ${whatsNewSection()}
       ${safetyPanel(audit)}
       ${infoGrid([[extra("developer"), r.owner.login],[extra("compatibility"), repoPlatforms(r).join(" · ")],
         [extra("size"), "—", "infoSize"],[u.stars, fmt(r.stargazers_count)],[u.forks, fmt(r.forks_count)],
         [u.language, r.language||""],[u.license, (r.license||{}).spdx_id||""],
         [u.updated, (r.updated_at||"").slice(0,10)]])}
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
    bindStarBtn(full); bindDescMore();
    loadComments(full); loadReleaseInfo(full);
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
  await Promise.all(chunks.map(async c => {
    let outs;
    try { outs = await trBatch(c); } catch(e){ outs = c; }
    c.forEach((t, i) => { if (outs[i] && outs[i] !== t)
      trCache[forLang + "\n" + t] = outs[i]; });
  }));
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
  // Video flow: first click "Get", button turns into "Install",
  // second click actually downloads/installs (updates skip this).
  if (!btn.dataset.mode && !btn.dataset.armed && btn.isConnected){
    btn.dataset.armed = "1"; btn.classList.add("armed");
    btn.textContent = extra("installBtn");
    setTimeout(() => { if (btn.isConnected && !btn.disabled){
      delete btn.dataset.armed; btn.classList.remove("armed");
      btn.textContent = extra("get"); } }, 8000);
    return;
  }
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
          if (pd.pct != null) btn.innerHTML =
            `<span class="ring" style="--p:${pd.pct}"></span>${pd.pct}%`;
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
      recordDownload(pinned ? id : full, d.latest || d.version);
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
function installedOnlineRepos(){
  return Object.keys(localApps).filter(k => k.includes("/")
    && localApps[k] && localApps[k].installed);
}
function appStatus(id){
  const info = appLatest[id] || {};
  const current = id === "github-app-store" ? VERSION
    : ((localApps[id] && localApps[id].version) || downloadedMap()[id] || "");
  const latest = info.latest || "";
  const present = id === "github-app-store" || isDownloaded(id);
  // Installed/downloaded but its version could not be determined (e.g.
  // installed from a manually downloaded exe): offer the update instead
  // of silently claiming nothing — after updating, the version is
  // recorded and later checks are exact.
  const has = !!latest && (current ? verNewer(latest, current) : present);
  return {current, latest, present, error: info.error || "", has};
}
function updateCount(){
  return CATALOG.apps.filter(a => appStatus(a.id).has).length
    + installedOnlineRepos().filter(full => appStatus(full).has).length;
}
async function checkAppUpdates(manual, force){
  if (appChecking) return;
  // Desktop checks go through the local server, which reads the newest
  // tag from github.com's redirect (no API budget), so always check
  // fresh: a 10-minute cache hid versions released minutes earlier.
  // The web version still calls the API directly, so it keeps a short
  // cache — but failed entries are never cached, or one rate-limited
  // check would hide updates for the whole cache window.
  if (!DESKTOP && !force){
    try {
      const hit = JSON.parse(localStorage.getItem("gas-latest") || "null");
      if (hit && Date.now() - hit.t < 12e4 && hit.d
          && CATALOG.apps.every(a => hit.d[a.id] && hit.d[a.id].latest)){
        appLatest = hit.d; appChecked = true;
        renderSide(); if (view.kind === "updates") render();
        if (manual) toast(updateCount() ? updateCount() + " " + extra("updatesFound")
                                         : extra("noUpdates"));
        return;
      }
    } catch(e){}
  }
  appChecking = true;
  const btn = $("#checkAll");
  if (btn){ btn.disabled = true; btn.textContent = extra("updating"); }
  try {
    if (DESKTOP){
      const r = await fetch("/api/check-app-updates", {method:"POST",
        headers:{"Content-Type":"application/json"},
        body: JSON.stringify({repos: installedOnlineRepos()})});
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
    if (!DESKTOP){
      const okOnly = {};
      Object.keys(appLatest).forEach(k => {
        if (appLatest[k] && appLatest[k].latest) okOnly[k] = appLatest[k]; });
      try { localStorage.setItem("gas-latest",
        JSON.stringify({t: Date.now(), d: okOnly})); } catch(e){}
    }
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
  const todo = CATALOG.apps.filter(a => appStatus(a.id).has)
    .map(a => ({id: a.id, label: appName(a)}))
    .concat(installedOnlineRepos().filter(full => appStatus(full).has)
      .map(full => ({id: full, label: nameFor(full)})));
  btn.disabled = true;
  if (DESKTOP){
    // 3 apps at once; each download itself is multi-connection
    let i = 0;
    const worker = async () => {
      while (i < todo.length){
        const a = todo[i++];
        btn.textContent = extra("updating") + " " + a.label;
        await download(a.id, document.createElement("button"));
      }
    };
    await Promise.all([worker(), worker(), worker()]);
  } else {
    for (const a of todo){
      btn.textContent = extra("updating") + " " + a.label;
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
if (["charts","updates","categories","library","account"].includes(_params.get("view")))
  view = {kind:_params.get("view")};
if (_params.get("view") === "section")
  view = {kind:"section", key:_params.get("section") || "ai"};
if (_params.get("chart")) chartId = _params.get("chart");
if (view.kind === "section") chartId = view.key;
render();
if (_params.get("detail")) openPinned(_params.get("detail"));
if (DESKTOP) setInterval(() => fetch("/__ping").catch(()=>{}), 4000);
checkStoreUpdate(false);  // auto-check on open; offline never blocks
// local installed/downloaded state first, then compare with latest —
// checking before localApps loaded made installed apps look absent
loadLocalApps().then(() => { if (localStorage.getItem("gas-auto-check") !== "0") checkAppUpdates(false, false); });
loadAuth();  // restore GitHub login (sidebar + reviews)
</script>
</body>
</html>
"""
