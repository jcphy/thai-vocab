// 離線快取：網頁本體「網路優先；失敗或超過 3 秒沒回應就先用快取」，音檔「快取優先」（iOS 需要支援 Range 請求，所以自己切片回應）
const SHELL = "shell-v2", AUDIO = "audio-v1";
// "./" 和 "index.html" 是同一個檔，只列 "./"，免得第一次安裝時把整個網頁多下載一次（index.html 的請求也存取 "./" 那一份）
const ROOT_URL = new URL("./", location).href, INDEX_URL = new URL("index.html", location).href;
const CORE = ["./", "manifest.webmanifest", "icon-180.png", "icon-192.png", "icon-512.png"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(SHELL).then(c => Promise.all(CORE.map(u => c.add(u).catch(() => {})))).then(() => self.skipWaiting()));
});
async function dropStalePages(){
  const c = await caches.open(SHELL);
  for(const r of await c.keys()){
    const u = new URL(r.url), bare = u.origin + u.pathname;
    if(r.url === INDEX_URL || ((bare === ROOT_URL || bare === INDEX_URL) && u.search)) await c.delete(r);
  }
}
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== SHELL && k !== AUDIO).map(k => caches.delete(k))))
    // 舊版 sw.js 會另外存一份 "index.html"，升級後它不再更新，刪掉以免離線時拿到舊版
    // 舊版 sw.js 還會把帶參數的網址（"./?utm=…"）另存一份，也一併刪掉
    .then(dropStalePages)
    .then(() => self.clients.claim()));
});

async function rangeResponse(full, rangeHdr){
  const m = /bytes=(\d*)-(\d*)/.exec(rangeHdr || "");
  if(!m) return full;
  const buf = await full.arrayBuffer();
  const size = buf.byteLength;
  let start = m[1] === "" ? Math.max(0, size - parseInt(m[2], 10)) : parseInt(m[1], 10);
  let end = m[1] === "" || m[2] === "" ? size - 1 : Math.min(parseInt(m[2], 10), size - 1);
  if(start >= size) return new Response(null, {status: 416, headers: {"Content-Range": "bytes */" + size}});
  return new Response(buf.slice(start, end + 1), {status: 206, headers: {
    "Content-Type": full.headers.get("Content-Type") || "audio/mpeg",
    "Content-Length": String(end - start + 1),
    "Content-Range": `bytes ${start}-${end}/${size}`,
    "Accept-Ranges": "bytes"
  }});
}

async function audioFetch(req){
  const cache = await caches.open(AUDIO);
  let hit = await cache.match(req.url);
  if(!hit){
    const net = await fetch(req.url);          // 不帶 Range，抓完整檔
    if(net.ok) cache.put(req.url, net.clone()).catch(() => {});
    hit = net;
  }
  return rangeResponse(hit, req.headers.get("range"));
}

// 網路很慢（有訊號但傳不動）時不要一直轉圈：有快取的話最多等 NET_WAIT，之後先用快取；網路回應到了仍會存起來，下次開就是新版
const NET_WAIT = 3000;
// 網頁的快取位置：同源的頁面導覽去掉網址參數（?utm=… 這類分享連結不另存一份）；
// "index.html" 和 "./" 是同一個檔，一律存在 "./" 底下。只留一份，才不會有一份停在舊版。
// 其他請求（例如 ocr/*.js?v=…）照原網址存取，參數代表版本，不能去掉。
function pageKey(req){
  const u = new URL(req.url);
  const bare = u.origin + u.pathname;
  if(bare === INDEX_URL) return ROOT_URL;
  if(req.mode === "navigate" && u.origin === location.origin) return bare;
  return req;
}
async function networkFirst(e){
  const req = e.request, cache = await caches.open(SHELL);
  const good = r => r.ok || r.type === "opaque";
  const key = pageKey(req);
  const net = fetch(req);
  e.waitUntil(net.then(r => good(r) ? cache.put(key, r.clone()) : null).catch(() => {}));
  const hit = await cache.match(key) || (req.mode === "navigate" ? await cache.match(ROOT_URL) : null);
  if(!hit) return net;
  return new Promise(resolve => {
    const timer = setTimeout(() => resolve(hit), NET_WAIT);
    const done = r => { clearTimeout(timer); resolve(r); };
    net.then(r => done(good(r) ? r : hit), () => done(hit));
  });
}

self.addEventListener("fetch", e => {
  const req = e.request;
  if(req.method !== "GET") return;
  const u = new URL(req.url);
  if(u.origin === location.origin && /\.mp3$/i.test(u.pathname)){ e.respondWith(audioFetch(req)); return; }
  if(u.origin === location.origin || /(^|\.)(googleapis|gstatic)\.com$/.test(u.hostname)) e.respondWith(networkFirst(e));
});
