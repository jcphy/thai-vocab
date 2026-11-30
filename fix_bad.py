#!/usr/bin/env python3
"""
替念錯的音檔產生多種「候選版本」。只寫進 fix_work/raw/，不會動任何正式音檔。
清單在 fix_bad_list.csv（confirmed＝已試聽確認有錯；suspect＝波形可疑、還沒試聽）。

執行（金鑰用環境變數，或執行時貼上，畫面不會顯示）：
    python3 fix_bad.py
已經產生過的會跳過，中斷或失敗時重跑即可。只需要 macOS 內建的 Python 3。
下一步（剪輯、做挑選頁面）由 fix_cut.py 完成，需要 ffmpeg 和 numpy。
"""
import base64, csv, getpass, json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_audio as M

BAD = os.path.join(HERE, "fix_bad_list.csv")
WORK = os.path.join(HERE, "fix_work")
RAW = os.path.join(WORK, "raw")


def other_voices(voices, g, base):
    """同性別的其他語音：兩個 Chirp3-HD，加一個其他系列。"""
    same = sorted(n for n, s in voices if s == M.SETS[g]["ssml"] and n != base)
    chirp = [n for p in M.SETS[g]["prefer"] for n in same if n.endswith(p)]
    chirp += [n for n in same if "Chirp3-HD" in n and n not in chirp]
    rest = [n for t in ("Neural2", "Wavenet", "Standard") for n in same if t in n]
    return chirp[:2] + rest[:1]


def variants(w, sentence, base, others):
    """代號, 說明, 要送出的文字, 語速, 語音, 剪法"""
    V = [("A", "原語音・單念", w, 0.9, base, "none"),
         ("B", "原語音・放慢", w, 0.75, base, "none"),
         ("C", "原語音・加句點", w + " .", 0.9, base, "none")]
    if not sentence:
        V += [("D", "原語音・念三次取中間", f"{w}, {w}, {w}", 0.9, base, "mid3"),
              ("E", "原語音・放慢念三次取中間", f"{w}, {w}, {w}", 0.75, base, "mid3"),
              ("F", "原語音・「คำว่า」後面那段", f"คำว่า, {w}", 0.9, base, "last")]
    for i, v in enumerate(others, 1):
        V.append((f"V{i}", f"換語音 {v}・單念", w, 0.9, v, "none"))
        if not sentence:
            V.append((f"V{i}T", f"換語音 {v}・念三次取中間", f"{w}, {w}, {w}", 0.9, v, "mid3"))
    return V


def main():
    rows = list(csv.DictReader(open(BAD, encoding="utf-8-sig")))
    key = os.environ.get("GOOGLE_TTS_KEY") or getpass.getpass("請貼上 Google Cloud API 金鑰（不會顯示）：").strip()
    if not key:
        sys.exit("沒有金鑰，結束。")
    try:
        voices = M.thai_voices(key)
    except Exception as e:
        sys.exit("無法取得語音清單：" + str(e).replace(key, "***"))
    os.makedirs(RAW, exist_ok=True)
    meta, fails = [], []
    for i, r in enumerate(rows, 1):
        g, w = r["voice"], r["text"]
        base = M.pick_voice(voices, M.SETS[g])
        for code, desc, text, rate, voice, cut in variants(w, len(w) > 12, base, other_voices(voices, g, base)):
            name = f"{g}_{M.fname(w)[:-4]}__{code}.mp3"
            path = os.path.join(RAW, name)
            if not os.path.exists(path):
                body = {"input": {"text": text}, "voice": {"languageCode": "th-TH", "name": voice},
                        "audioConfig": {"audioEncoding": "MP3", "speakingRate": rate}}
                for attempt in range(3):
                    try:
                        res = M.call(f"{M.API}/text:synthesize?key={key}", body)
                        with open(path, "wb") as f:
                            f.write(base64.b64decode(res["audioContent"]))
                        break
                    except Exception as e:
                        if attempt == 2:
                            fails.append(f"{g} {w} {code}: {str(e).replace(key, '***')}")
                        else:
                            time.sleep(2 * (attempt + 1))
                time.sleep(0.05)
            if os.path.exists(path):
                meta.append({"g": g, "text": w, "file": M.fname(w), "status": r["status"], "code": code,
                             "desc": desc, "voice": voice, "cut": cut, "raw": name})
        print(f"\r  進度 {i}/{len(rows)}", end="", flush=True)
    with open(os.path.join(WORK, "meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=1)
    print(f"\n完成：共 {len(meta)} 個候選檔，失敗 {len(fails)} 個。")
    for x in fails:
        print("  ", x)
    print("跑完跟 Claude 說一聲，接著剪輯並做挑選頁面。")


if __name__ == "__main__":
    main()
