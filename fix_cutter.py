"""從「w, w, w」取中間那次，或從「คำว่า, w」取後段。切點看能量包絡的停頓。需要 ffmpeg 和 numpy。"""
import subprocess, numpy as np
SR, HOP = 24000, 240   # 10 ms

def load(p):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(b, np.int16).astype(np.float32) / 32768

def segments(x, rel_db=-35, min_len=0.04):
    n = len(x) // HOP
    rms = np.sqrt((x[:n*HOP].reshape(n, HOP) ** 2).mean(1) + 1e-12)
    on = 20*np.log10(rms) > max(20*np.log10(rms.max()) + rel_db, -55)
    edges = np.flatnonzero(np.diff(np.r_[0, on.astype(int), 0]))
    peak = rms.max()   # 丟掉太短或太弱的雜點（峰值低於全檔 -20 dB）
    return [(a*HOP/SR, b*HOP/SR) for a, b in zip(edges[::2], edges[1::2])
            if (b-a)*HOP/SR >= min_len and rms[a:b].max() > 0.1*peak]

def groups(seg, k):
    """用最長的 k-1 個停頓分成 k 組，回傳 (各組起迄, 選中的最短停頓, 沒選中的最長停頓)。"""
    gaps = [seg[i+1][0] - seg[i][1] for i in range(len(seg)-1)]
    order = sorted(range(len(gaps)), key=lambda i: -gaps[i])
    split = sorted(order[:k-1]); out, s = [], 0
    for i in split + [len(seg)-1]:
        out.append((seg[s][0], seg[i][1])); s = i+1
    return out, min(gaps[i] for i in split), max([gaps[i] for i in order[k-1:]], default=0.0)

def attempt(x, mode, db):
    seg = segments(x, db); k = {"mid3": 3, "last": 2}[mode]
    if len(seg) < k:
        return None, [f"只找到 {len(seg)} 段聲音"]
    g, gmin, other = groups(seg, k); warn = []
    if gmin < 0.06: warn.append(f"停頓太短 {gmin:.2f}s")
    if other > 0.7*gmin: warn.append("字內停頓和分隔停頓差不多長")
    if mode == "mid3":   # 最後一次通常拖長，所以主要拿中間和第一次比
        d = [b-a for a, b in g]
        if not (0.65 <= d[1]/d[0] <= 1.55 and 0.6 <= d[2]/d[1] <= 2.5):
            warn.append("三次長度不一致 " + "/".join(f"{v:.2f}" for v in d))
    return g, warn

def cut(x, mode):
    """回傳 (起, 迄, 各組, 警告清單)；切不出來時起迄為 None。分不開時逐步提高靜音門檻。"""
    first = None
    for db in (-35, -28, -22):
        g, warn = attempt(x, mode, db)
        if first is None: first = (g, warn)
        if g is not None and not warn: break
    else:
        g, warn = first if first[0] is not None else (g, warn)
    if g is None:
        return None, None, [], warn
    lo = (g[0][1] + g[1][0])/2
    hi = (g[1][1] + g[2][0])/2 if mode == "mid3" else len(x)/SR
    inner = segments(x[int(lo*SR):int(hi*SR)], -42, 0.02)   # 在這一塊裡修掉頭尾靜音
    if not inner:
        return None, None, g, ["切出來沒有聲音"]
    return lo + max(0, inner[0][0]-0.08), min(hi, lo+inner[-1][1]+0.18), g, warn

def save(x, a, b, path):
    y = x[int(a*SR):int(b*SR)].copy(); f = int(0.008*SR)
    y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-",
                    "-b:a", "32k", path], input=(np.clip(y, -1, 1)*32767).astype(np.int16).tobytes(), check=True)
