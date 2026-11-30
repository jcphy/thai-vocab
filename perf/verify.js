// 功能驗證：node perf/verify.js <改動前的網站根目錄> [截圖資料夾]
const path = require("path"), fs = require("fs");
const { chromium, devices } = require("playwright");
const serve = require("./serve");
const NEW = path.join(__dirname, ".."), BASE = path.resolve(process.argv[2]), SHOT = process.argv[3] || "/tmp/shots";
fs.mkdirSync(SHOT, {recursive:true});
let fail = 0; const check = (ok, name, extra="") => { console.log((ok ? "通過 " : "失敗 ") + name + (extra ? "｜" + extra : "")); if(!ok) fail++; };
// 要等整份網頁解析完、清單到了、載入畫面移除，才算可用（只看「沒有 #loader」會在網頁還沒解析到時誤判）
const gone = p => p.waitForFunction(() => document.readyState !== "loading" && window.AUDIO_MAP && !document.getElementById("loader"), null, {timeout:60000});
(async () => {
  const b = await chromium.launch(), a = await serve(BASE), n = await serve(NEW);
  const errors = [];
  async function open(srv, o = {}){
    const ctx = await b.newContext({...devices["iPhone 13"], serviceWorkers:o.sw ? "allow" : "block", colorScheme:o.dark ? "dark" : "light"});
    if(o.voice) await ctx.addInitScript(v => localStorage.setItem("voice", v), o.voice);
    if(o.route) await o.route(ctx);
    const p = await ctx.newPage(); p.on("pageerror", e => errors.push(e.message));
    if(!o.fonts && !o.route){ const c = await ctx.newCDPSession(p); await c.send("Network.enable"); await c.send("Network.setBlockedURLs", {urls:["*fonts.googleapis.com*"]}); }
    const t = Date.now(); await p.goto(srv.url, {waitUntil:"commit"}); return {ctx, p, t};
  }
  const paths = p => p.evaluate(() => {
    const keys = Object.keys(window.AUDIO_MAP), out = {};
    for(const v of ["f","m"]){ setVoice(v); out[v] = keys.map(k => audioFor(k)).join("|"); }
    return {n:keys.length, ...out, krap:(setVoice("f"), audioFor(keys.find(k => /ครับ$/.test(k))))};
  });
  // 1. 音檔路徑：改動前 vs 改動後（兩份都到齊）vs 第二份還沒到（暫代期間）
  const x = await open(a); await gone(x.p); const before = await paths(x.p); await x.ctx.close();
  const y = await open(n); await gone(y.p); await y.p.evaluate(() => manifestsReady); const after = await paths(y.p); await y.ctx.close();
  check(before.n > 0 && before.f === after.f && before.m === after.m, "音檔路徑與改動前相同（兩份都到齊）", before.n + " 句 × 男女聲");
  for(const voice of ["f","m"]){
    const other = voice === "f" ? "/audio/m/manifest.js" : "/audio/manifest.js", main = voice === "f" ? "/audio/manifest.js" : "/audio/m/manifest.js";
    n.delay[other] = 8000; const n0 = n.log.length;
    const z = await open(n, {voice}); await gone(z.p); const ms = Date.now() - z.t;
    const order = n.log.slice(n0).map(l => l.p).filter(s => s.endsWith("manifest.js"));
    const mid = await paths(z.p);
    check(ms < 5000 && order[0] === main, `${voice === "f" ? "女" : "男"}聲：先載自己的清單，另一份慢 8 秒也不擋開場`, ms + "ms，順序 " + order.join(" → "));
    check(mid.f === before.f && mid.m === before.m && mid.krap.startsWith("audio/m/"), "  暫代期間音檔路徑與改動前相同，女聲模式 ครับ 句仍指向男聲", mid.krap);
    await z.p.evaluate(() => manifestsReady);
    check(await z.p.evaluate(() => AUDIO_MAP !== AUDIO_MAP_M), "  另一份下載完後蓋掉暫代的清單");
    await z.ctx.close(); delete n.delay[other];
  }
  // 2. 第二份清單下載失敗
  { const z = await open(n, {route: c => c.route("**/audio/m/manifest.js", r => r.abort())}); await gone(z.p); await z.p.evaluate(() => manifestsReady);
    const r = await paths(z.p); check(r.f === before.f, "第二份清單下載失敗：網站照常、離線面板不會卡住"); await z.ctx.close(); }
  // 3. Google Fonts 很慢（3 秒）
  for(const [label, srv] of [["改動前", a], ["改動後", n]]){
    const res = [];
    for(let i = 0; i < 3; i++){
      const z = await open(srv, {route: c => c.route(/fonts\.googleapis\.com/, r => setTimeout(() => r.fulfill({contentType:"text/css", body:""}).catch(() => {}), 3000))});
      await gone(z.p); const ready = Date.now() - z.t;
      res.push([Math.round(await z.p.evaluate(() => performance.getEntriesByName("first-contentful-paint")[0].startTime)), ready]); await z.ctx.close();
    }
    res.sort((p, q) => p[0] - q[0]); console.log(`Google Fonts 延遲 3 秒（${label}，3 次中位）：首次出現畫面 ${res[1][0]}ms，載入畫面移除 ${res.map(r => r[1]).sort((p,q)=>p-q)[1]}ms`);
  }
  // 4. service worker：離線、網路卡住、伺服器錯誤
  for(const [label, srv] of [["改動前", a], ["改動後", n]]){
    const z = await open(srv, {sw:true}); await gone(z.p); await z.p.evaluate(() => navigator.serviceWorker.ready);
    await z.p.reload(); await gone(z.p); await z.p.waitForTimeout(2500);
    srv.delay["/index.html"] = 10000;
    let t = Date.now(); await z.p.reload({waitUntil:"commit", timeout:30000}); await gone(z.p); const slow = Date.now() - t;
    console.log(`網路卡住（網頁本體延遲 10 秒），${label}：${slow}ms 可用`);
    if(srv === n) check(slow < 6500, "弱網時改用快取");
    delete srv.delay["/index.html"];
    await z.p.waitForTimeout(8000);
    if(srv === n){
      const panel = await z.p.evaluate(async () => { document.getElementById("setBtn").click(); document.getElementById("offBtn").click(); await new Promise(r => setTimeout(r, 800)); return ["offMsg", "offDlCur", "offDlAll"].map(i => document.getElementById(i).textContent).join("｜"); });
      check(/女聲 \d+\/[1-9]\d{3,}.*男聲 \d+\/[1-9]\d{3,}/.test(panel), "離線面板男女聲數量正確", panel);
      await z.p.screenshot({path:SHOT + "/offline-panel.png"});
    }
    await z.ctx.setOffline(true); srv.close();
    t = Date.now(); await z.p.reload({timeout:30000}); await gone(z.p);
    check(await z.p.evaluate(() => document.querySelectorAll("#referenceView .word-card, #todayBody .td-card").length > 0), `完全離線（伺服器關掉）仍打得開：${label}`, (Date.now() - t) + "ms");
    await z.ctx.close();
  }
  // 5. 深淺色實際操作與截圖
  const m = await serve(NEW);
  for(const dark of [false, true]){
    const tag = dark ? "dark" : "light";
    m.delay["/audio/manifest.js"] = 2500;
    const z = await open(m, {dark, fonts:false}); await z.p.waitForSelector("#ldBar"); await z.p.waitForTimeout(1500); await z.p.screenshot({path:`${SHOT}/${tag}-1-loader.png`});
    await gone(z.p); delete m.delay["/audio/manifest.js"]; await z.p.waitForTimeout(500); await z.p.screenshot({path:`${SHOT}/${tag}-2-home.png`});
    await z.p.locator('#flashBtn').evaluate(e => e.click()); await z.p.waitForTimeout(600);
    await z.p.locator('#flashcard').click(); await z.p.waitForTimeout(600); await z.p.locator('#flashcard').click(); await z.p.waitForTimeout(800);
    check(await z.p.evaluate(() => document.getElementById("flashcard").classList.contains("flipped")), tag + "：字卡能翻面"); await z.p.screenshot({path:`${SHOT}/${tag}-3-flash.png`});
    await z.p.evaluate(() => { document.getElementById("flashClose").click(); document.getElementById("quizBtn").click(); }); await z.p.waitForTimeout(600);
    await z.p.locator("#qzStart").click(); await z.p.waitForTimeout(700);
    if(await z.p.locator("#qzOpts .qz-opt").count()) await z.p.locator("#qzOpts .qz-opt").first().click(); else await z.p.locator("#qzSkip").click();
    await z.p.waitForTimeout(350); check(   // 限時模式答對 0.7 秒後就換題，要在那之前檢查
      await z.p.locator("#qzFb .qz-fb").count() > 0 || await z.p.locator("#qzOpts .qz-opt.ok").count() > 0, tag + "：測驗能作答（預設限時模式，答完自動換題）"); await z.p.screenshot({path:`${SHOT}/${tag}-4-quiz.png`});
    await z.ctx.close();
  }
  check(errors.length === 0, "頁面沒有 JavaScript 錯誤", errors.join("; "));
  await b.close(); m.close(); process.exit(fail ? 1 : 0);
})();
