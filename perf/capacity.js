// 容量估算：node perf/capacity.js   → 目前大小，以及每新增 100 個單字（含例句、男女聲音檔）會增加多少
const fs = require("fs"), path = require("path"), zlib = require("zlib"), vm = require("vm");
const root = path.join(__dirname, ".."), rd = f => fs.readFileSync(path.join(root, f), "utf8"), gz = s => zlib.gzipSync(s, {level:6}).length;
const html = rd("index.html");
const start = html.indexOf("const VOCAB = ["), end = html.indexOf("\n];", start) + 3;
const src = html.slice(start, end), VOCAB = vm.runInNewContext(src + "; VOCAB");
const freqLine = (html.match(/^const FREQ = .*$/m) || [""])[0];
const maps = ["audio", "audio/m"].map(d => { const w = {}; vm.runInNewContext(rd(d + "/manifest.js"), {window:w}); return {d, map:w.AUDIO_MAP || w.AUDIO_MAP_M, text:rd(d + "/manifest.js")}; });
const dirSize = d => fs.readdirSync(path.join(root, d)).filter(f => f.endsWith(".mp3")).reduce((a, f) => { a.n++; a.b += fs.statSync(path.join(root, d, f)).size; return a; }, {n:0, b:0});
const MB = b => (b / 1048576).toFixed(1) + " MB", KB = b => (b / 1024).toFixed(1) + " KB";
console.log(`index.html ${KB(Buffer.byteLength(html))}（gzip ${KB(gz(html))}）；單字 ${VOCAB.length} 筆`);
let audio = 0;
for(const m of maps){ const s = dirSize(m.d); audio += s.b; console.log(`${m.d}: ${s.n} 個 mp3，${MB(s.b)}；manifest.js ${KB(Buffer.byteLength(m.text))}（gzip ${KB(gz(m.text))}），${Object.keys(m.map).length} 筆`); }
// 每個單字：HTML 資料
const per = Buffer.byteLength(src) / VOCAB.length, perGz = gz(src) / VOCAB.length;
const fq = Object.keys(vm.runInNewContext("(" + freqLine.replace(/^const FREQ = /, "").replace(/;\s*$/, "") + ")")).length;
const h100 = per * 100 + Buffer.byteLength(freqLine) / fq * 100, h100gz = perGz * 100 + gz(freqLine) / fq * 100;
// 每個單字：音檔（單字 + 例句，男女各一）
let mp3 = 0, keys = 0, mbytes = 0, found = 0;
for(const m of maps){
  for(const v of VOCAB){ for(const t of [v.thai, v.ex && v.ex.th]){ const f = t && (m.map[t] || m.map[t.replace(/\s+/g, "")]); if(!f) continue; mp3 += fs.statSync(path.join(root, m.d, f)).size; found++; mbytes += Buffer.byteLength(`${JSON.stringify(t)}: "${f}",\n`); } }
  keys = found;
}
const a100 = mp3 / VOCAB.length * 100, man100 = mbytes / 2 / VOCAB.length * 100;
const gzRatio = gz(maps[0].text) / Buffer.byteLength(maps[0].text);
console.log(`單字音檔對得到 ${found}／${VOCAB.length * 4}（單字＋例句 × 男女）`);
console.log(`每 +100 單字：index.html +${KB(h100)}（gzip +${KB(h100gz)}）；每份 manifest +${KB(man100)}（gzip 約 +${KB(man100 * gzRatio)}）；mp3 +${found / VOCAB.length * 100 | 0} 個、+${MB(a100)}（男女合計）`);
console.log(`整個網站（HTML + 音檔）約 ${MB(Buffer.byteLength(html) + audio)}`);
