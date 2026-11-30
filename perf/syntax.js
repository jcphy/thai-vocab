// 語法檢查：index.html 的每一段 <script> 和 sw.js 都用 new Function 解析
const fs = require("fs"), path = require("path"), root = path.join(__dirname, "..");
const html = fs.readFileSync(path.join(root, "index.html"), "utf8");
let n = 0, bad = 0;
for(const m of html.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script>/g)){
  if(/\bsrc=|type="(application\/json|text\/template)"/.test(m[1])) continue;
  n++; try{ new Function(m[2]); }catch(e){ bad++; console.log("第", html.slice(0, m.index).split("\n").length, "行起的 script：", e.message); }
}
try{ new Function(fs.readFileSync(path.join(root, "sw.js"), "utf8")); }catch(e){ bad++; console.log("sw.js", e.message); }
console.log(`script ${n} 段 + sw.js，錯誤 ${bad}`); process.exit(bad ? 1 : 0);
