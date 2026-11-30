// 容量上限檢查：node perf/budget.js [網站根目錄]
// 使用者 2026-11-30 採用的上限：
//   index.html gzip ≤ 800 KB；網站總量 ≤ 500 MB；repo 打包後（git pack）≤ 600 MB
// 超過任一上限時結束代碼為 1；達到上限 90% 時印出警告。
// 網站總量＝工作目錄裡除了 .git 以外的所有檔案（會略多於實際發布的大小，偏保守）。
// 淺層 clone（--depth）量不到完整 repo 大小，會略過 repo 那一項。
const fs = require("fs"), path = require("path"), zlib = require("zlib"), { execFileSync } = require("child_process");
const root = path.resolve(process.argv[2] || path.join(__dirname, ".."));
const KB = 1024, MB = 1024 * 1024;
const BUDGET = { html: 800 * KB, site: 500 * MB, repo: 600 * MB };
const WARN = 0.9;

const fmt = b => b >= MB ? (b / MB).toFixed(1) + " MB" : (b / KB).toFixed(1) + " KB";
function dirBytes(d){
  let t = 0;
  for(const e of fs.readdirSync(d, { withFileTypes: true })){
    if(e.name === ".git") continue;
    const p = path.join(d, e.name);
    if(e.isDirectory()) t += dirBytes(p); else if(e.isFile()) t += fs.statSync(p).size;
  }
  return t;
}
function git(args){ return execFileSync("git", ["-C", root, ...args], { encoding: "utf8" }).trim(); }

const rows = [];
// 1. index.html 壓縮後（gzip -9，接近 GitHub Pages 實際傳輸）
const html = fs.readFileSync(path.join(root, "index.html"));
rows.push({ name: "index.html（gzip）", used: zlib.gzipSync(html, { level: 9 }).length, limit: BUDGET.html });
// 2. 網站總量（沒有 audio/ 資料夾時無法量）
if(fs.existsSync(path.join(root, "audio", "manifest.js"))) rows.push({ name: "網站總量", used: dirBytes(root), limit: BUDGET.site });
else rows.push({ name: "網站總量", skip: "找不到 audio/，略過" });
// 3. repo 打包後大小
try{
  if(git(["rev-parse", "--is-shallow-repository"]) === "true") rows.push({ name: "repo 打包後", skip: "淺層 clone，略過" });
  else{
    const v = Object.fromEntries(git(["count-objects", "-v"]).split("\n").map(l => l.split(": ")));
    rows.push({ name: "repo 打包後", used: (+v["size-pack"] + +(v["size-garbage"] || 0) + +v.size) * KB, limit: BUDGET.repo });
  }
}catch(e){ rows.push({ name: "repo 打包後", skip: "不是 git 資料夾，略過" }); }

let fail = false;
for(const r of rows){
  if(r.skip){ console.log(`－ ${r.name}：${r.skip}`); continue; }
  const pct = r.used / r.limit, mark = pct > 1 ? "✗ 超過上限" : pct >= WARN ? "! 接近上限" : "✓";
  if(pct > 1) fail = true;
  console.log(`${mark} ${r.name}：${fmt(r.used)}／${fmt(r.limit)}（${(pct * 100).toFixed(0)}%）`);
}
process.exit(fail ? 1 : 0);
