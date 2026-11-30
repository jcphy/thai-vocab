#!/usr/bin/env python3
"""
替「念起來不對」的單字產生幾種不同念法的試聽版，挑好之後直接換掉正式音檔。

步驟一：產生試聽版（在 Thai 資料夾裡執行）
    python3 fix_one.py ต้นไม้
  會做出 fixone/index.html，用瀏覽器打開，女聲、男聲各有好幾種念法可以聽。

步驟二：挑好之後套用（女聲選 B、男聲選 C 的例子）
    python3 fix_one.py ต้นไม้ --apply f=B m=C
  會把你選的版本複製成正式音檔（audio/ 和 audio/m/），網頁重新整理就會用新的。

金鑰同 make_audio.py：先 export GOOGLE_TTS_KEY="你的金鑰"，或執行時貼上（只有步驟一需要）。
"""
import argparse, base64, hashlib, os, shutil, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_audio as M

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "fixone")


def variants(w):
    syl = " ".join(w) if False else w
    return {
        "A": ("原本念法（單念）", {"text": w}, 0.9),
        "B": ("連念兩次", {"text": f"{w}, {w}"}, 0.9),
        "C": ("連念三次（取中間）", {"text": f"{w}, {w}, {w}"}, 0.9),
        "D": ("放慢單念", {"text": w}, 0.7),
        "E": ("加停頓標記", {"markup": f"[pause short] {w} [pause short] {w}"}, 0.9),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("word")
    ap.add_argument("--apply", nargs="*", help="例：f=B m=C")
    ap.add_argument("--split", help="音節拆開的寫法，例如 'ต้น ไม้'（會多出 S、T 兩個版本）")
    a = ap.parse_args()
    w = a.word
    os.makedirs(OUT, exist_ok=True)
    fn = hashlib.md5(w.encode("utf-8")).hexdigest()[:12] + ".mp3"

    if a.apply:
        bk = os.path.join(OUT, "backup", time.strftime("%Y%m%d-%H%M%S"))
        for item in a.apply:
            g, code = item.split("=")
            src = os.path.join(OUT, f"{g}_{code}.mp3")
            dst = os.path.join(HERE, "audio" if g == "f" else os.path.join("audio", "m"), fn)
            M.backup(dst, bk)
            shutil.copyfile(src, dst)
            print("已換：", "女聲" if g == "f" else "男聲", code, "→", dst)
        return

    V = variants(w)
    if a.split:
        V["S"] = ("音節拆開", {"text": a.split}, 0.9)
        V["T"] = ("音節拆開加逗號", {"text": a.split.replace(" ", ", ")}, 0.9)
    key = M.get_key()
    try:
        voices = M.thai_voices(key)
    except Exception as e:
        sys.exit("無法取得語音清單：" + M.mask(e, key))
    base = {g: M.pick_voice(voices, M.SETS[g]) for g in "fm"}
    for g in "fm":
        for code, (desc, inp, rate) in V.items():
            body = {"input": inp, "voice": {"languageCode": "th-TH", "name": base[g]},
                    "audioConfig": {"audioEncoding": "MP3", "speakingRate": rate}}
            try:
                res = M.call(f"{M.API}/text:synthesize?key={key}", body)
                open(os.path.join(OUT, f"{g}_{code}.mp3"), "wb").write(base64.b64decode(res["audioContent"]))
            except Exception as e:
                print(f"  略過 {g}-{code}：{M.mask(e, key)}")
            time.sleep(0.05)
    btn = lambda g, c: f'<button onclick="new Audio(\'{g}_{c}.mp3\').play()">{"女" if g == "f" else "男"}{c}</button>'
    rows = "".join(f"<tr><td><b>{c}</b></td><td>{d}</td><td>{btn('f', c)} {btn('m', c)}</td></tr>" for c, (d, _, _) in V.items())
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(
        f"""<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>試聽</title>
<style>body{{font-family:-apple-system,sans-serif;max-width:640px;margin:20px auto;padding:0 12px}}td{{padding:8px;border-bottom:1px solid #ddd}}
button{{padding:8px 14px;font-size:15px;margin-right:6px;border-radius:8px;border:1px solid #bbb;background:#fff}}</style>
<h2>{w}</h2><table>{rows}</table>""")
    print("完成，請用瀏覽器打開 fixone/index.html 試聽。")


if __name__ == "__main__":
    main()
