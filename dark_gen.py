#!/usr/bin/env python3
"""由現有的淺色 CSS 自動產生深色模式覆蓋規則，寫進 index.html 的 /*DARK-BEGIN*/ … /*DARK-END*/ 之間。
CSS 有改動之後重跑一次即可：python3 dark_gen.py [index.html 路徑]"""
import re, colorsys, sys
import os
P = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "index.html")
s = open(P, encoding="utf-8").read()
B, E = "/*DARK-BEGIN*/", "/*DARK-END*/"
if B in s:
    a = s.index(B); b = s.index(E) + len(E)
    s = s[:a].rstrip() + "\n" + s[b:].lstrip("\n")
a = s.index("<style>") + 7; b = s.index("</style>", a)   # 前面還有 fontThai 區塊，要從 a 往後找
css = s[a:b]

def hex2rgb(h):
    h = h.lstrip("#")
    if len(h) in (3, 4): h = "".join(c * 2 for c in h[:3])
    return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4))
def rgb2hex(r, g, b): return "#%02x%02x%02x" % tuple(max(0, min(255, round(x * 255))) for x in (r, g, b))
def hls(h): r, g, b = hex2rgb(h); return colorsys.rgb_to_hls(r, g, b)

def dark_bg(h):
    H, L, S = hls(h)
    if L < .30 or L > .985 and False: return None
    if L < .62:        # 中間色（紅按鈕、綠標籤…）保留
        return None
    L2 = 0.105 + (1 - L) * 0.62
    r, g, b = colorsys.hls_to_rgb(H, L2, S * .55)
    return rgb2hex(r, g, b)
def dark_fg(h):
    H, L, S = hls(h)
    if L > .62: return None
    L2 = min(.88, 1.02 - L * .72) if L < .5 else .68
    if S > .35 and L >= .3: L2 = max(L2, .66)      # 紅、綠、藍字：提亮
    r, g, b = colorsys.hls_to_rgb(H, L2, min(S, .55) if S > .35 else S * .6)
    return rgb2hex(r, g, b)
def dark_bd(h):
    H, L, S = hls(h)
    if L < .55: return None
    L2 = 0.2 + (1 - L) * 0.7
    r, g, b = colorsys.hls_to_rgb(H, L2, S * .5)
    return rgb2hex(r, g, b)

HEX = re.compile(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b")
def conv(val, fn):
    ch = [False]
    def r(m):
        n = fn(m.group(0))
        if n: ch[0] = True; return n
        return m.group(0)
    out = HEX.sub(r, val)
    return out, ch[0]

def decl_dark(prop, val):
    p = prop.strip().lower()
    if re.search(r"var\(--", val) and not HEX.search(val): return None
    if p in ("color", "fill", "stroke", "caret-color", "-webkit-text-fill-color", "text-decoration-color") : fn = dark_fg
    elif p.startswith("background"): fn = dark_bg
    elif p.startswith("border") or p == "outline" or p == "outline-color": fn = dark_bd
    elif p == "box-shadow": return None
    else: return None
    if p == "fill" or p == "stroke":
        fn = dark_bg if p == "fill" else dark_bd
    out, ch = conv(val, fn)
    if p.startswith("background"):
        o2 = re.sub(r"rgba\(\s*255\s*,\s*255\s*,\s*255\s*,\s*(\.?\d*\.?\d+)\s*\)", lambda m: "rgba(44,39,36,%s)" % m.group(1) if float(m.group(1)) >= .5 else m.group(0), out)
        if o2 != out: out, ch = o2, True
    if p.startswith("border") and ch is False: return None
    # 白色 rgba 的半透明白（亮面）→ 半透明暗
    return out if ch else None

# --- 簡單 CSS 解析：收集 (context, selector, declarations)
rules = []
def parse(text, ctx):
    i = 0; n = len(text)
    while i < n:
        m = re.compile(r"\s*").match(text, i); i = m.end()
        if i >= n: break
        if text.startswith("/*", i):
            j = text.find("*/", i); i = (j + 2) if j >= 0 else n; continue
        j = text.find("{", i)
        if j < 0: break
        head = text[i:j].strip()
        depth = 1; k = j + 1
        while k < n and depth:
            c = text[k]
            if c == "{": depth += 1
            elif c == "}": depth -= 1
            elif text.startswith("/*", k):
                kk = text.find("*/", k); k = (kk + 1) if kk >= 0 else n
            k += 1
        inner = text[j+1:k-1]
        if head.startswith("@media") or head.startswith("@supports"): parse(inner, ctx + [head])
        elif head.startswith("@"): pass   # keyframes / font-face 略過
        else: rules.append((tuple(ctx), head, inner))
        i = k
parse(css, [])

PRE = 'html[data-theme="dark"] '
def prefix_sel(sel):
    parts = []
    for p in re.split(r",(?![^()]*\))", sel):
        p = p.strip()
        if not p or p.startswith(":root"): continue
        if p.startswith("html"): p = p[4:].lstrip() or "body"; parts.append('html[data-theme="dark"] ' + p) if p != "body" else parts.append('html[data-theme="dark"] body')
        else: parts.append(PRE + p)
    return ", ".join(parts)

out = []; cur = None
for ctx, sel, inner in rules:
    decls = []
    for d in re.split(r";(?![^()]*\))", inner):
        if ":" not in d: continue
        prop, val = d.split(":", 1)
        imp = "!important" in val
        v = val.replace("!important", "").strip()
        nv = decl_dark(prop, v)
        if nv: decls.append(f"{prop.strip()}:{nv} !important")
    if not decls: continue
    ps = prefix_sel(sel)
    if not ps: continue
    if ctx != cur:
        if cur: out.append("}" * len(cur))
        for c in ctx: out.append(c + "{")
        cur = ctx
    out.append(f"{ps}{{{';'.join(decls)}}}")
if cur: out.append("}" * len(cur))

BASE = r'''
html[data-theme="dark"]{
  color-scheme:dark;
  --bg:#1b1815; --card:#262220; --ink:#ece5db; --muted:#a49a8e;
  --accent:#ea6a58; --accent2:#4fbf94; --gold:#dcb25c; --border:#3b3530;
  --shadow:0 2px 12px rgba(0,0,0,.45);
}
html[data-theme="dark"] body{ background:var(--bg); color:var(--ink); }
html[data-theme="dark"] input, html[data-theme="dark"] textarea, html[data-theme="dark"] select{ background:#201c1a; color:var(--ink); border-color:var(--border); }
html[data-theme="dark"] ::placeholder{ color:#80766c; }
html[data-theme="dark"] img{ opacity:.92; }
html[data-theme="dark"] ::-webkit-scrollbar-thumb{ background:#4a423b; }
'''
block = B + "\n" + BASE + "\n".join(out) + "\n" + E + "\n"
css2 = css.rstrip() + "\n  " + block
s = s[:a] + css2 + s[b:]
open(P, "w", encoding="utf-8").write(s)
print("rules:", len(out), "bytes:", len(block))
