// 驗證網址帶參數（分享連結 ?utm=… 等）開過之後，離線仍拿到最新網頁（review P2）
// 用法：node perf/sw-query.js [新版 sw.js，預設本 repo 的 sw.js] [舊版 sw.js（選填，測升級）]
// 情境：從 /?utm=line 開過一次（v1）→ 網站更新成 v2，從主畫面開兩次 →（有舊版時：這時才換成新版 SW）
//       → 離線開 /、/index.html、/?v=9 都應是 v2；快取裡只留一份網頁；
//       非導覽請求（ocr/x.js?v=1、?v=2）照原網址分開存。
const http = require("http"), fs = require("fs"), path = require("path"), { chromium } = require("playwright");
const newSw = fs.readFileSync(process.argv[2] || path.join(__dirname, "..", "sw.js"), "utf8");
const oldSw = process.argv[3] ? fs.readFileSync(process.argv[3], "utf8") : null;
const page = v => `<!doctype html><meta charset="utf-8"><body>VERSION-${v}<script>navigator.serviceWorker.register("sw.js")</script>`;
const site = { v: 1, sw: oldSw || newSw };
const srv = http.createServer((q, r) => {
  const p = q.url.split("?")[0], send = (t, b) => { r.writeHead(200, { "Content-Type": t, "Cache-Control": "no-cache" }); r.end(b); };
  if(p === "/" || p === "/index.html") return send("text/html; charset=utf-8", page(site.v));
  if(p === "/sw.js") return send("application/javascript", site.sw);
  if(p === "/ocr/x.js") return send("application/javascript", "// " + q.url);
  r.writeHead(404); r.end();
});
(async () => {
  await new Promise(o => srv.listen(0, "127.0.0.1", o));
  const base = `http://127.0.0.1:${srv.address().port}/`;
  const b = await chromium.launch(), ctx = await b.newContext(), pg = await ctx.newPage();
  const body = async u => { await pg.goto(base + u); await pg.waitForTimeout(300); return (await pg.textContent("body")).match(/VERSION-\d/)?.[0]; };
  await pg.goto(base); await pg.evaluate(() => navigator.serviceWorker.ready); await pg.reload();
  await body("?utm=line");
  site.v = 2; await body(""); await body("");
  if(oldSw){
    site.sw = newSw;
    await pg.evaluate(async () => (await navigator.serviceWorker.getRegistration()).update());
    await pg.waitForFunction(async () => { const r = await navigator.serviceWorker.getRegistration(); return r.active && !r.installing && !r.waiting; }, null, { timeout: 10000 });
    await pg.waitForTimeout(500);
  }
  await pg.evaluate(async () => { await fetch("ocr/x.js?v=1"); await fetch("ocr/x.js?v=2"); });
  await pg.waitForTimeout(300);
  await ctx.setOffline(true);
  let ok = true;
  for(const u of ["", "index.html", "?v=9"]){
    const v = await body(u).catch(() => "打不開"), pass = v === "VERSION-2"; ok = ok && pass;
    console.log(`${pass ? "✓" : "✗"} 離線開 /${u}：${v}`);
  }
  const keys = await pg.evaluate(async () => { const n = (await caches.keys()).find(k => k.startsWith("shell")); return (await (await caches.open(n)).keys()).map(r => r.url); });
  const rel = keys.map(k => k.replace(base, "/"));
  const pages = rel.filter(k => /^\/(index\.html)?(\?|$)/.test(k)), ocr = rel.filter(k => k.startsWith("/ocr/"));
  const pagesOk = pages.length === 1 && pages[0] === "/", ocrOk = ocr.includes("/ocr/x.js?v=1") && ocr.includes("/ocr/x.js?v=2");
  console.log(`${pagesOk ? "✓" : "✗"} 快取裡的網頁：${pages.join("、")}`);
  console.log(`${ocrOk ? "✓" : "✗"} 非導覽請求照原網址：${ocr.join("、")}`);
  ok = ok && pagesOk && ocrOk;
  await b.close(); srv.close(); process.exit(ok ? 0 : 1);
})().catch(e => { console.error(e); process.exit(2); });
