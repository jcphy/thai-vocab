// 效能量測：node perf/bench.js <網站根目錄> [次數=5] [輸出.json]
// UI_ONLY=1 只量操作。
// iPhone 13 畫面尺寸（Chromium）、CPU 降速 4 倍、兩種網路；Google Fonts 一律擋掉（量測環境連不到，另用 fontblock.js 測）
const path = require("path"), fs = require("fs");
const { chromium, devices } = require("playwright");
const serve = require("./serve");
const ROOT = path.resolve(process.argv[2] || path.join(__dirname, "..")), RUNS = +(process.argv[3] || 5), OUT = process.argv[4];
const NETS = { fast4g:{latency:150, downloadThroughput:9e6/8, uploadThroughput:1.5e6/8}, slow4g:{latency:150, downloadThroughput:1.6e6/8, uploadThroughput:750e3/8} };
const CPU = 4;
const INIT = () => {
  window.__p = {long:[]};
  try{ new PerformanceObserver(l => l.getEntries().forEach(e => __p.long.push([e.startTime, e.duration]))).observe({type:"longtask", buffered:true}); }catch(e){}
  try{ new PerformanceObserver(l => l.getEntries().forEach(e => { if(e.name === "first-contentful-paint") __p.fcp = e.startTime; })).observe({type:"paint", buffered:true}); }catch(e){}
  let seen = false;
  new MutationObserver(() => { const l = document.getElementById("loader"); if(l && !__p.tap && l.classList.contains("out")) __p.tap = performance.now(); if(l){ seen = true; if(!__p.loaderIn) __p.loaderIn = performance.now(); } else if(seen && !__p.ready) __p.ready = performance.now(); }).observe(document, {childList:true, subtree:true, attributes:true, attributeFilter:["class"]});
};
const med = a => { const s = a.filter(x => x != null).sort((x, y) => x - y); if(!s.length) return null; const m = s.length >> 1; return Math.round(s.length % 2 ? s[m] : (s[m-1] + s[m]) / 2); };

async function loadOnce(page){
  await page.waitForFunction(() => window.__p && __p.ready, null, {timeout:90000});
  const ready = await page.evaluate(() => __p.ready);
  await page.waitForFunction(() => window.AUDIO_MAP && window.AUDIO_MAP_M, null, {timeout:90000});
  return page.evaluate(ready => {
    const nav = performance.getEntriesByType("navigation")[0];
    const lt = __p.long.filter(x => x[0] < ready);
    return { fcp:__p.fcp, loaderIn:__p.loaderIn, dcl:nav.domContentLoadedEventEnd, tappable:__p.tap, visibleBeforeFade:__p.tap - __p.fcp, ready, loaderShown:ready - __p.loaderIn,
      longMax:Math.max(0, ...lt.map(x => x[1])), blocking:lt.reduce((s, x) => s + Math.max(0, x[1] - 50), 0) };
  }, ready);
}
// 點下去 → 下一個畫面畫完（兩個 animation frame）的時間
const tap = (page, sel) => page.evaluate(sel => new Promise((ok, no) => {
  const el = document.querySelector(sel); if(!el){ no(new Error("找不到 " + sel)); return; }
  const t = performance.now(); el.click();
  requestAnimationFrame(() => requestAnimationFrame(() => ok(performance.now() - t)));
}), sel);

(async () => {
  const srv = await serve(ROOT);
  const browser = await chromium.launch();
  const result = {root:ROOT, runs:RUNS, cpu:CPU, load:{}, bytes:{}, ui:{}};
  const errors = [];
  for(const [name, net] of Object.entries(process.env.UI_ONLY ? {} : NETS)){
    const cold = [], warm = [];
    for(let r = 0; r < RUNS; r++){
      const ctx = await browser.newContext({...devices["iPhone 13"], serviceWorkers:"block"});
      const page = await ctx.newPage(); page.on("pageerror", e => errors.push(e.message));
      const cdp = await ctx.newCDPSession(page);
      await cdp.send("Network.enable"); await cdp.send("Network.setBlockedURLs", {urls:["*fonts.googleapis.com*", "*fonts.gstatic.com*"]});
      await cdp.send("Network.emulateNetworkConditions", {offline:false, ...net});
      await cdp.send("Emulation.setCPUThrottlingRate", {rate:CPU});
      await page.addInitScript(INIT);
      const n0 = srv.log.length;
      await page.goto(srv.url, {waitUntil:"commit"}); cold.push(await loadOnce(page));
      if(r === 0) result.bytes.cold = srv.log.slice(n0);
      await page.waitForTimeout(500);
      const n1 = srv.log.length;
      await page.reload({waitUntil:"commit"}); warm.push(await loadOnce(page));
      if(r === 0) result.bytes.reload = srv.log.slice(n1);
      await ctx.close();
    }
    for(const [k, a] of [["cold", cold], ["reload", warm]]){
      result.load[name + "/" + k] = Object.fromEntries(Object.keys(a[0]).map(f => [f, med(a.map(x => x[f]))]));
    }
  }
  // 操作：不限網速，只降 CPU
  const ui = {};
  const add = (k, v) => (ui[k] = ui[k] || []).push(v);
  for(let r = 0; r < RUNS; r++){
    const ctx = await browser.newContext({...devices["iPhone 13"], serviceWorkers:"block"});
    const page = await ctx.newPage(); page.on("pageerror", e => errors.push(e.message));
    const cdp = await ctx.newCDPSession(page);
    await cdp.send("Network.enable"); await cdp.send("Network.setBlockedURLs", {urls:["*fonts.googleapis.com*", "*fonts.gstatic.com*"]});
    await page.addInitScript(INIT);
    await page.goto(srv.url); await loadOnce(page);
    await cdp.send("Emulation.setCPUThrottlingRate", {rate:CPU});
    await page.waitForTimeout(2000);
    for(const round of ["第一次", "再次"]){
      for(const id of ["flash","phrase","alpha","map","travel","region","read","cul","quiz","fav","set","ref"]){
        add(`換頁 ${id}（${round}）`, await tap(page, `#${id}Btn`)); await page.waitForTimeout(250);
      }
    }
    await tap(page, "#flashBtn"); await page.waitForTimeout(400);
    await tap(page, "#flashcard"); await page.waitForTimeout(500);       // 第一下：進全螢幕
    for(let i = 0; i < 6; i++){ add("字卡翻面", await tap(page, "#flashcard")); await page.waitForTimeout(450); }
    for(let i = 0; i < 6; i++){ add("字卡下一張", await tap(page, "#nextBtn")); await page.waitForTimeout(450); }
    await page.evaluate(() => document.querySelector("#flashClose").click()); await page.waitForTimeout(300);
    await tap(page, "#quizBtn"); await page.waitForTimeout(400);
    await page.evaluate(() => { const c = [...document.querySelectorAll('[data-qa="game"]')].find(b => /10 ?題/.test(b.textContent)); if(!c) throw new Error("找不到 10 題玩法"); c.click(); });
    await page.waitForTimeout(300);
    add("測驗開始", await tap(page, "#qzStart")); await page.waitForTimeout(500);
    for(let i = 0; i < 6; i++){
      const kind = await page.evaluate(() => document.querySelector("#qzOpts .qz-opt") ? "opt" : "type");
      add("測驗作答", await tap(page, kind === "opt" ? "#qzOpts .qz-opt" : "#qzSkip")); await page.waitForTimeout(350);
      const nx = await page.evaluate(() => { const b = document.querySelector("#qzNext"); if(b && !b.disabled) return "#qzNext"; return document.querySelector("#qzPrSkip") ? "#qzPrSkip" : null; });
      if(!nx) break;
      add("測驗換題", await tap(page, nx)); await page.waitForTimeout(450);
    }
    await page.evaluate(() => document.querySelector("#qzQuit") && document.querySelector("#qzQuit").click()); await page.waitForTimeout(300);
    await tap(page, "#refBtn"); await page.waitForTimeout(500);
    for(const q of ["a", "ข", "飯"]){
      add("搜尋輸入一個字", await page.evaluate(q => new Promise(ok => { const i = document.querySelector("#searchInput"), t = performance.now(); i.value = q; i.dispatchEvent(new Event("input", {bubbles:true})); requestAnimationFrame(() => requestAnimationFrame(() => ok(performance.now() - t))); }), q));
      await page.waitForTimeout(700);
    }
    // 閒置 5 秒內的長任務
    await page.evaluate(() => { const i = document.querySelector("#searchInput"); i.value = ""; i.dispatchEvent(new Event("input", {bubbles:true})); });
    await page.waitForTimeout(1000);
    const t0 = await page.evaluate(() => performance.now()); await page.waitForTimeout(5000);
    add("閒置 5 秒內長任務數", await page.evaluate(t0 => __p.long.filter(x => x[0] > t0).length, t0));
    await ctx.close();
  }
  for(const k in ui) result.ui[k] = med(ui[k]);
  // service worker：第一次造訪實際向伺服器抓了什麼（CDP 節流管不到 SW，只看 bytes）
  {
    const ctx = await browser.newContext({...devices["iPhone 13"]});
    const page = await ctx.newPage(); await page.addInitScript(INIT);
    let n = srv.log.length;
    await page.goto(srv.url); await loadOnce(page); await page.evaluate(() => navigator.serviceWorker.ready); await page.waitForTimeout(2500);
    result.bytes.swFirst = srv.log.slice(n); n = srv.log.length;
    await page.reload(); await loadOnce(page); await page.waitForTimeout(2500);
    result.bytes.swSecond = srv.log.slice(n);
    await ctx.close();
  }
  result.errors = [...new Set(errors)];
  await browser.close(); srv.close();
  const sum = a => a.reduce((s, x) => s + x.bytes, 0);
  console.log(JSON.stringify({load:result.load, ui:result.ui, errors:result.errors}, null, 1));
  for(const k in result.bytes) console.log(k, (sum(result.bytes[k]) / 1024).toFixed(0) + " KB", result.bytes[k].map(x => `${x.p}:${x.status}:${(x.bytes/1024).toFixed(0)}K`).join("  "));
  if(OUT) fs.writeFileSync(OUT, JSON.stringify(result, null, 1));
})();
