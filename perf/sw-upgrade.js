// 驗證 service worker 從舊版升級後，"index.html" 和 "./" 離線時都拿到新版網頁
// 用法：node perf/sw-upgrade.js <舊版 sw.js> [新版 sw.js，預設本 repo 的 sw.js]
// 步驟：裝舊版 SW 並開過 / 與 /index.html → 換成新網頁＋新 SW 重新整理 → 檢查
//   (a) 只有 index.html 回 503 時開 /index.html；(b) 離線開 /、/?v=2、/index.html。全部應是新版。
const http = require("http"), fs = require("fs"), path = require("path"), { chromium } = require("playwright");
const oldSw = fs.readFileSync(process.argv[2], "utf8");
const newSw = fs.readFileSync(process.argv[3] || path.join(__dirname, "..", "sw.js"), "utf8");
const page = v => `<!doctype html><meta charset="utf-8"><title>t</title><body>VERSION-${v}<script>navigator.serviceWorker.register("sw.js")</script>`;
const site = { html: page(1), sw: oldSw, fail503: false };

const srv = http.createServer((req, res) => {
  const p = req.url.split("?")[0];
  const send = (type, body) => { res.writeHead(200, { "Content-Type": type, "Cache-Control": "no-cache" }); res.end(body); };
  if(p === "/" || p === "/index.html"){
    if(p === "/index.html" && site.fail503){ res.writeHead(503); res.end("down"); return; }
    return send("text/html; charset=utf-8", site.html);
  }
  if(p === "/sw.js") return send("application/javascript", site.sw);
  if(p === "/manifest.webmanifest") return send("application/manifest+json", "{}");
  if(/^\/icon-\d+\.png$/.test(p)) return send("image/png", Buffer.alloc(10));
  res.writeHead(404); res.end();
});

(async () => {
  await new Promise(ok => srv.listen(0, "127.0.0.1", ok));
  const base = `http://127.0.0.1:${srv.address().port}/`;
  const browser = await chromium.launch(), ctx = await browser.newContext(), pg = await ctx.newPage();
  const controlled = () => pg.waitForFunction(() => navigator.serviceWorker.controller, null, { timeout: 10000 });
  const body = async u => { await pg.goto(base + u); return (await pg.textContent("body")).match(/VERSION-\d/)?.[0] || "（打不開）"; };

  // 1. 舊版 SW
  await pg.goto(base); await pg.evaluate(() => navigator.serviceWorker.ready); await pg.reload(); await controlled();
  await body("index.html"); await body("");
  // 2. 換新版網頁與 SW，等新 SW 接手
  site.html = page(2); site.sw = newSw;
  await pg.evaluate(async () => { const r = await navigator.serviceWorker.getRegistration(); await r.update(); });
  await pg.waitForFunction(async () => { const r = await navigator.serviceWorker.getRegistration(); return r.active && !r.installing && !r.waiting; }, null, { timeout: 10000 });
  await pg.waitForTimeout(500);
  await body(""); await body("");
  // 3. 檢查
  const results = [];
  site.fail503 = true; results.push(["index.html 回 503，開 /index.html", await body("index.html")]); site.fail503 = false;
  await ctx.setOffline(true);
  for(const u of ["", "?v=2", "index.html"]) results.push([`離線開 /${u}`, await body(u).catch(() => "（打不開）")]);
  let ok = true;
  for(const [k, v] of results){ const pass = v === "VERSION-2"; ok = ok && pass; console.log(`${pass ? "✓" : "✗"} ${k}：${v}`); }
  await browser.close(); srv.close();
  process.exit(ok ? 0 : 1);
})().catch(e => { console.error(e); process.exit(2); });
