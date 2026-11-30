// 量測用靜態伺服器：模擬 GitHub Pages（文字檔 gzip、ETag、Cache-Control: max-age=600），並記錄每個請求實際傳了幾 bytes
const http = require("http"), fs = require("fs"), path = require("path"), zlib = require("zlib"), crypto = require("crypto");
const TYPES = {".html":"text/html; charset=utf-8", ".js":"application/javascript; charset=utf-8", ".webmanifest":"application/manifest+json", ".png":"image/png", ".mp3":"audio/mpeg"};
module.exports = function serve(root){
  const log = [], memo = new Map(), delay = {};   // delay: {路徑: 毫秒}，用來模擬某個檔案很慢
  const srv = http.createServer((req, res) => {
    let p = decodeURIComponent(req.url.split("?")[0]); if(p.endsWith("/")) p += "index.html";
    const file = path.join(root, p), ext = path.extname(file);
    if(!file.startsWith(root + path.sep) || !fs.existsSync(file) || !fs.statSync(file).isFile()){ res.writeHead(404); res.end(); log.push({p, status:404, bytes:0}); return; }
    let m = memo.get(file);
    if(!m){ const raw = fs.readFileSync(file), gz = /\.(html|js|webmanifest)$/.test(file) ? zlib.gzipSync(raw, {level:6}) : null;
      m = {raw, gz, etag:'"' + crypto.createHash("md5").update(raw).digest("hex") + '"'}; memo.set(file, m); }
    const h = {"Content-Type":TYPES[ext] || "application/octet-stream", "ETag":m.etag, "Cache-Control":"max-age=600"};
    const later = fn => setTimeout(fn, delay[p] || 0);   // 304 也要套用延遲
    if(req.headers["if-none-match"] === m.etag){ log.push({p, status:304, bytes:0}); later(() => { res.writeHead(304, h); res.end(); }); return; }
    const body = m.gz || m.raw; if(m.gz) h["Content-Encoding"] = "gzip"; h["Content-Length"] = body.length;
    log.push({p, status:200, bytes:body.length});
    later(() => { res.writeHead(200, h); res.end(body); });
  });
  return new Promise(ok => srv.listen(0, "127.0.0.1", () => ok({url:`http://127.0.0.1:${srv.address().port}/`, log, delay, close:() => { srv.closeAllConnections(); srv.close(); }})));
};
