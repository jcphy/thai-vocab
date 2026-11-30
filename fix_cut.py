#!/usr/bin/env python3
"""讀 fix_work/meta.json 和 fix_work/raw/，剪出候選檔到 fix_work/cand/，做出挑選頁面 fix_work/pick.html。
需要 ffmpeg 和 numpy。用法：python3 fix_cut.py"""
import csv, html, json, os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import fix_cutter as C
WORK = os.path.join(HERE, "fix_work")
meta = json.load(open(os.path.join(WORK, "meta.json"), encoding="utf-8"))
for d in ("cand", "old"):
    os.makedirs(os.path.join(WORK, d), exist_ok=True)
items, skipped, warned, log = {}, [], 0, []
for m in meta:
    src, dst = os.path.join(WORK, "raw", m["raw"]), os.path.join(WORK, "cand", m["raw"])
    x = C.load(src); warn = []; a = b = None
    if m["cut"] == "none":
        shutil.copyfile(src, dst)
        if not C.segments(x): warn = ["幾乎沒有聲音"]
    else:
        a, b, g, warn = C.cut(x, m["cut"])
        if a is None:
            skipped.append((m["g"], m["text"], m["code"], warn)); continue
        C.save(x, a, b, dst)
    dur = len(C.load(dst)) / C.SR
    warned += bool(warn); log.append([m["g"], m["text"], m["code"], m["cut"], a, b, round(dur, 2), "；".join(warn)])
    items.setdefault((m["g"], m["text"], m["file"], m["status"]), []).append(dict(m, warn="；".join(warn), dur=dur))
with open(os.path.join(WORK, "cut_log.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow("voice text code cut start end seconds warning".split()); w.writerows(log)
E = html.escape; blocks = []
play = lambda p: f'<button type="button" onclick="new Audio(\'{p}\').play()">▶</button>'
for n, ((g, text, file, status), cs) in enumerate(items.items(), 1):
    cs.sort(key=lambda c: (c["code"].startswith("V"), bool(c["warn"])))
    shutil.copyfile(os.path.join(HERE, "audio" if g == "f" else os.path.join("audio", "m"), file),
                    os.path.join(WORK, "old", f"{g}_{file}"))
    rows = "".join(
        f'<div class="c">{play("cand/"+c["raw"])}<label><input type="radio" name="q{n}" value="{c["code"]}"> '
        f'<b>{c["code"]}</b> {E(c["desc"])} <small>{c["dur"]:.2f}s{" ⚠ "+E(c["warn"]) if c["warn"] else ""}</small></label></div>' for c in cs)
    note = "已確認有錯" if status == "confirmed" else "可疑，請先聽目前的版本"
    blocks.append(f'<section data-g="{g}" data-file="{file}" data-text="{E(text)}"><h3>{n}. {"女聲" if g=="f" else "男聲"}　{E(text)}　<small>{note}</small></h3>'
                  f'<div class="c old">{play(f"old/{g}_{file}")}<label><input type="radio" name="q{n}" value="KEEP"> 目前的版本（沒問題就選這個，不更換）</label></div>{rows}'
                  f'<div class="c"><label><input type="radio" name="q{n}" value="NONE"> 全部都不行</label></div></section>')
page = '''<!doctype html><html lang="zh-Hant"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>挑選重做的音檔</title>
<style>body{font-family:-apple-system,sans-serif;max-width:760px;margin:20px auto;padding:0 12px}section{border-bottom:1px solid #ddd;padding:8px 0}
.c{display:flex;gap:8px;align-items:center;padding:4px 0}.old{color:#a33}button{padding:7px 13px;border:1px solid #bbb;border-radius:8px;background:#fff}small{color:#777}
#bar{position:sticky;bottom:0;background:#fff;padding:10px 0;border-top:1px solid #ccc}textarea{width:100%;height:90px}</style>
<h2>挑選重做的音檔</h2><p>每題選一個念得對的版本。原本語音的排在前面；V 開頭是換了語音，聽起來會跟其他音檔不一樣。⚠ 表示自動剪輯沒把握，請聽有沒有切到字或混到前後的聲音。</p>
__BLOCKS__
<div id="bar"><span id="count"></span> <button id="copy" type="button">複製回報結果</button><textarea id="out" readonly></textarea></div>
<script>
const KEY="pick_fix_v6", S=[...document.querySelectorAll("section")];
let saved={};try{saved=JSON.parse(localStorage.getItem(KEY)||"{}")}catch(e){}
function update(){let n=0;const lines=[];S.forEach(s=>{const r=s.querySelector("input:checked");if(!r)return;n++;
lines.push(["PICK",s.dataset.g,s.dataset.file,r.value,s.dataset.text].join(" "));saved[s.dataset.g+s.dataset.file]=r.value});
document.getElementById("count").textContent="已選 "+n+" / "+S.length;document.getElementById("out").value=lines.join("\\n");
try{localStorage.setItem(KEY,JSON.stringify(saved))}catch(e){}}
S.forEach(s=>{const v=saved[s.dataset.g+s.dataset.file];const r=v&&s.querySelector('input[value="'+v+'"]');if(r)r.checked=true});
document.addEventListener("change",update);update();
document.getElementById("copy").onclick=()=>{const o=document.getElementById("out");o.select();(navigator.clipboard?navigator.clipboard.writeText(o.value):Promise.reject()).catch(()=>document.execCommand("copy"))};
</script></html>'''
open(os.path.join(WORK, "pick.html"), "w", encoding="utf-8").write(page.replace("__BLOCKS__", "\n".join(blocks)))
print(f"題目 {len(items)}；候選 {len(log)}；其中有警告 {warned}；剪不出來而略過 {len(skipped)}")
for s in skipped: print("  略過", *s)
