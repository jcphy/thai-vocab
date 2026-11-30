#!/usr/bin/env python3
"""
音檔缺漏檢查（只讀）。用瀏覽器載入 index.html，列出網頁實際可能唸出的泰文（男女聲各一遍），
再檢查 manifest.js、音檔、audio_list.json 是否一致。
用法：python3 fix_check.py [--json 報告.json]　（需要 playwright 和 chromium）
有任何缺漏或不一致時結束代碼為 1。fix_check_hold.json 裡的句子（等 content 修正）只列出、不算失敗。
"""
import argparse, functools, hashlib, http.server, json, os, sys, threading
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
# 聲調推導的字在 ALPHA 模組內部，檢查時在記憶體裡多開一個出口（不改檔案）
ANCHOR = "return {init, render, allTexts, closeSheet, cons: consDetail"
INJECT = '_tone:()=>{const o=[];CONSONANTS.filter(c=>!RARE.has(c[0])).forEach(c=>AQ_TPL.forEach(tp=>(tp.nomark?[""]:["","","\u0e48","\u0e49"]).forEach(m=>{const g=tp.b(c[0],m); if(aqMean(g)) o.push(g)})));return [...new Set(o)]}, '

JS=r"""(v)=>{
 setVoice(v);
 const S={}; const add=(src,t)=>{ if(t&&/[ก-๛]/.test(t)) (S[t]=S[t]||new Set()).add(src); };
 VOCAB.forEach(x=>{add('單字',x.thai); if(x.ex){add('單字例句',exTh(x.ex));}});
 TIME_ROWS.forEach(r=>{add('時間表',r.sp);add('時間表',r.fm)});
 MAP.nodes().forEach(n=>{add('車站',n.th);add('車站',n.aliasTh);add('問路','ไป'+n.th+'ยังไง');add('下車','ลงที่สถานี'+n.th)});
 const walk=(o)=>{ if(Array.isArray(o)) o.forEach(walk); else if(o&&typeof o==='object'){ if(typeof o.th==='string'&&o.zh){add('景點',o.th);add('景點問路','ไป'+o.th+'ยังไง')} Object.values(o).forEach(walk);} };
 walk(TRAVEL.MAPS);
 PHR.allTexts().forEach(t=>add('句型(兩種語尾)',t));
 ALPHA.allTexts().forEach(t=>add('字母',t));
 REG.allTexts().forEach(t=>add('地區府',t));
 CUL.allTexts().forEach(t=>add('文化',t));
 READ.allTexts().forEach(t=>add('短文',t));
 ALPHA._tone&&ALPHA._tone().forEach(t=>add('聲調推導',t));
 add('切換聲音','สวัสดี'+(v==='m'?'ครับ':'ค่ะ'));
 return Object.entries(S).map(([t,s])=>[t,[...s]]);
}"""
MISS=r"""(items)=>items.map(([t,s])=>{const k=sayText(t),a=k.replace(/\s+/g,'');const has=m=>!!(m&&(m[k]||m[a]));return {t,s,f:has(window.AUDIO_MAP),m:has(window.AUDIO_MAP_M),src:audioFor(t)}})"""

def static_checks():
    bad = []
    L = json.load(open(os.path.join(HERE, "audio_list.json"), encoding="utf-8"))
    fn = lambda t: hashlib.md5(t.encode("utf-8")).hexdigest()[:12] + ".mp3"
    if len(L) != len(set(L)): bad.append("audio_list.json 有重複項目")
    maps = []
    for d in ("audio", os.path.join("audio", "m")):
        s = open(os.path.join(HERE, d, "manifest.js"), encoding="utf-8").read()
        m = json.loads(s[s.index("{"):s.rindex("}") + 1]); maps.append(m)
        files = {f for f in os.listdir(os.path.join(HERE, d)) if f.endswith(".mp3")}
        n = [sum(v not in files for v in m.values()), sum(v != fn(k) for k, v in m.items()),
             len(files - set(m.values())), sum(fn(t) not in files for t in L),
             sum(os.path.getsize(os.path.join(HERE, d, f)) < 500 for f in files)]
        names = ["清單指到不存在的檔", "檔名不是 md5", "沒登記的 mp3", "audio_list 缺音檔", "小於 500 bytes 的檔"]
        print(f"{d}: manifest {len(m)}、mp3 {len(files)}、audio_list {len(L)}；" + "、".join(f"{a} {b}" for a, b in zip(names, n)))
        bad += [f"{d} {a}: {b}" for a, b in zip(names, n) if b]
    if maps[0] != maps[1]: bad.append("男女聲 manifest 內容不一致")
    return bad


def page_checks():
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory=HERE))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{srv.server_port}/"
    html = open(os.path.join(HERE, "index.html"), encoding="utf-8").read()
    if html.count(ANCHOR) != 1:
        sys.exit("index.html 的 ALPHA 模組出口改了，請更新 fix_check.py 的 ANCHOR。")
    html = html.replace(ANCHOR, "return {" + INJECT + ANCHOR[len("return {"):])
    def route(r):
        u = r.request.url
        if u == base + "index.html": r.fulfill(body=html, content_type="text/html; charset=utf-8")
        elif u.startswith(base): r.continue_()
        else: r.abort()
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(service_workers="block"); errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.route("**/*", route)
        pg.goto(base + "index.html"); pg.wait_for_function("window.AUDIO_MAP&&window.AUDIO_MAP_M", timeout=60000); pg.wait_for_timeout(1500)
        res = {}
        for v in "fm":
            items = pg.evaluate(JS, v)
            pg.evaluate("document.getElementById('culBtn').click()")
            extra = set()
            for tid in pg.evaluate("[...document.querySelectorAll('#culBody .cu-chips [data-t]')].map(e=>e.dataset.t)"):
                pg.evaluate("id=>document.querySelector('#culBody .cu-chips [data-t=\"'+id+'\"]').click()", tid)
                extra |= set(pg.evaluate("[...document.querySelectorAll('#culBody [data-th]')].map(e=>e.dataset.th)"))
            have = {t for t, _ in items}
            items += [[t, ["文化內文點字"]] for t in sorted(extra) if t not in have]
            res[v] = {r["t"]: r for r in pg.evaluate(MISS, items)}
        b.close()
    srv.shutdown()
    return res, errs


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--json"); a = ap.parse_args()
    bad = static_checks()
    res, errs = page_checks()
    hp = os.path.join(HERE, "fix_check_hold.json")
    hold = set(json.load(open(hp, encoding="utf-8"))) if os.path.exists(hp) else set()
    report = {}
    for v, label in (("f", "女聲"), ("m", "男聲")):
        miss = [r for r in res[v].values() if not r[v]]
        real = [r for r in miss if r["t"] not in hold]
        report[v] = miss
        print(f"{label}：網頁可唸 {len(res[v])} 句；缺漏 {len(real)}；暫緩（等內容修正）{len(miss) - len(real)}")
        for r in real: print("   缺", r["t"], "、".join(r["s"]))
        if real: bad.append(f"{label}缺漏 {len(real)}")
    if errs: bad.append(f"頁面錯誤: {errs}")
    if a.json: json.dump(report, open(a.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("結果：" + ("通過" if not bad else "未通過 — " + "；".join(bad)))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
