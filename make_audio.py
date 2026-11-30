#!/usr/bin/env python3
"""
用 Google Cloud Text-to-Speech 為 thai_vocab.html 產生泰語音檔（女聲、男聲各一套）。

使用方式（在 Thai 資料夾裡打開「終端機」執行）：
    python3 make_audio.py

預設會同時產生女聲（audio/）和男聲（audio/m/）兩套；
已經存在的音檔會跳過，所以重新執行只會補做缺少的部分。

第一次執行會請你貼上 API 金鑰（輸入時畫面不會顯示）。
也可以先設定環境變數，就不用每次貼：
    export GOOGLE_TTS_KEY="你的金鑰"

其他選項：
    python3 make_audio.py --gender f         只做女聲
    python3 make_audio.py --gender m         只做男聲
    python3 make_audio.py --list-voices      列出可用的泰語語音與性別
    python3 make_audio.py --gender m --voice th-TH-Chirp3-HD-Charon --redo
                                             指定語音並全部重做
    python3 make_audio.py --rate 0.9         語速（預設 0.9）
    python3 make_audio.py --list new.json --out out
                                             只做指定清單，輸出到 out/audio、out/audio/m
                                             （不動正式的 audio/）
只需要 macOS 內建的 Python 3，不用安裝任何套件。
"""
import argparse, base64, getpass, hashlib, json, os, shutil, sys, time, urllib.error, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
LIST = os.path.join(HERE, "audio_list.json")
API = "https://texttospeech.googleapis.com/v1"
SETS = {
    "f": {"dir": os.path.join(HERE, "audio"), "var": "AUDIO_MAP", "ssml": "FEMALE", "label": "女聲",
          "prefer": ["Chirp3-HD-Kore", "Chirp3-HD-Aoede", "Chirp3-HD-Leda"]},
    "m": {"dir": os.path.join(HERE, "audio", "m"), "var": "AUDIO_MAP_M", "ssml": "MALE", "label": "男聲",
          "prefer": ["Chirp3-HD-Charon", "Chirp3-HD-Puck", "Chirp3-HD-Orus", "Chirp3-HD-Fenrir"]},
}
TIERS = ["Chirp3-HD", "Neural2", "Wavenet", "Standard", ""]
# 語音引擎容易念錯的寫法：送去合成時換成實際念法；檔名仍用原文字的 md5，網頁不用改
SYNTH = {
    "ตลาดอ.ต.ก.": "ตลาด ออ ตอ กอ",
    "ไปตลาดอ.ต.ก.ยังไง": "ไปตลาด ออ ตอ กอ ยังไง",
}


def fname(text):
    return hashlib.md5(text.encode("utf-8")).hexdigest()[:12] + ".mp3"


def get_key():
    """讀環境變數或請使用者貼上；去掉前後空白與換行。"""
    return (os.environ.get("GOOGLE_TTS_KEY") or "").strip() or getpass.getpass("請貼上 Google Cloud API 金鑰（不會顯示）：").strip()


def mask(err, key):
    """錯誤訊息裡的金鑰換成 ***。"""
    s = str(err)
    return s.replace(key, "***") if key else s


def backup(path, root):
    """覆蓋正式音檔前，把舊檔複製到 root/f 或 root/m。"""
    if not os.path.isfile(path):
        return
    d = os.path.join(root, "m" if os.path.basename(os.path.dirname(path)) == "m" else "f")
    os.makedirs(d, exist_ok=True)
    dst = os.path.join(d, os.path.basename(path))
    if not os.path.exists(dst):          # 同一次執行只留最原始的版本
        shutil.copyfile(path, dst)


def call(url, body=None):
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        msg = e.read().decode("utf-8", "replace")
        try:
            msg = json.loads(msg)["error"]["message"]
        except Exception:
            pass
        raise RuntimeError(f"HTTP {e.code}: {msg}")


def thai_voices(key):
    res = call(f"{API}/voices?languageCode=th-TH&key={key}")
    return [(v["name"], v.get("ssmlGender", "")) for v in res.get("voices", [])]


def pick_voice(voices, cfg):
    names = [n for n, _ in voices]
    for p in cfg["prefer"]:
        for n in names:
            if p in n:
                return n
    same = sorted(n for n, g in voices if g == cfg["ssml"])
    for t in TIERS:
        for n in same:
            if t in n:
                return n
    return None


def write_manifest(texts, cfg):
    m = {t: fname(t) for t in texts if os.path.exists(os.path.join(cfg["dir"], fname(t)))}
    with open(os.path.join(cfg["dir"], "manifest.js"), "w", encoding="utf-8") as f:
        f.write(f"// 由 make_audio.py 自動產生：泰文 → 音檔（{cfg['label']}）\nwindow.{cfg['var']} = ")
        json.dump(m, f, ensure_ascii=False, indent=0)
        f.write(";\n")
    return len(m)


def run_set(key, voices, texts, cfg, voice, rate, redo):
    voice = voice or pick_voice(voices, cfg)
    if not voice:
        print(f"找不到可用的泰語{cfg['label']}，略過。")
        return
    os.makedirs(cfg["dir"], exist_ok=True)
    todo = [t for t in texts if redo or not os.path.exists(os.path.join(cfg["dir"], fname(t)))]
    print(f"\n【{cfg['label']}】語音：{voice}　語速：{rate}　共 {len(texts)} 句，需要產生 {len(todo)} 句。")
    done = fail = 0
    for i, t in enumerate(todo, 1):
        body = {"input": {"text": SYNTH.get(t, t)},
                "voice": {"languageCode": "th-TH", "name": voice},
                "audioConfig": {"audioEncoding": "MP3", "speakingRate": rate}}
        for attempt in range(3):
            try:
                res = call(f"{API}/text:synthesize?key={key}", body)
                with open(os.path.join(cfg["dir"], fname(t)), "wb") as f:
                    f.write(base64.b64decode(res["audioContent"]))
                done += 1
                break
            except Exception as e:
                if attempt == 2:
                    fail += 1
                    print(f"\n  失敗：{t}　{mask(e, key)}")
                else:
                    time.sleep(2 * (attempt + 1))
        print(f"\r  進度 {i}/{len(todo)}", end="", flush=True)
        time.sleep(0.05)
    n = write_manifest(texts, cfg)
    print(f"\n  完成：新產生 {done} 句，失敗 {fail} 句；共有 {n} 個{cfg['label']}音檔。")
    if fail:
        print("  失敗的部分可以直接重新執行一次，會只補做缺少的音檔。")


def main():
    ap = argparse.ArgumentParser(description="用 Google Cloud TTS 產生泰語音檔")
    ap.add_argument("--gender", choices=["f", "m", "both"], default="both", help="f＝女聲、m＝男聲、both＝兩套都做（預設）")
    ap.add_argument("--voice", help="指定語音名稱（搭配 --gender f 或 m 使用）")
    ap.add_argument("--rate", type=float, default=0.9, help="語速，1.0 為正常（預設 0.9）")
    ap.add_argument("--redo", action="store_true", help="全部重新產生")
    ap.add_argument("--list-voices", action="store_true", help="列出可用的泰語語音後結束")
    ap.add_argument("--list", default=LIST, help="要產生的文字清單（預設 audio_list.json）")
    ap.add_argument("--out", help="輸出資料夾；指定時寫到 <out>/audio 和 <out>/audio/m，不動正式音檔")
    a = ap.parse_args()
    if a.list != LIST and not a.out:
        sys.exit("用 --list 指定其他清單時，請同時給 --out，否則會把正式的 manifest.js 改成只剩這份清單。")
    if a.list != LIST and os.path.realpath(os.path.join(a.out or HERE, "audio")) == os.path.realpath(os.path.join(HERE, "audio")):
        sys.exit("--out 指到了正式的 audio/，會把 manifest.js 改成只剩這份清單。請換一個輸出資料夾，例如 --out out。")
    if a.out:
        for g, sub in (("f", "audio"), ("m", os.path.join("audio", "m"))):
            SETS[g]["dir"] = os.path.join(os.path.abspath(a.out), sub)
    if a.voice and a.gender == "both":
        sys.exit("指定 --voice 時，請同時用 --gender f 或 --gender m 說明是哪一套。")

    key = get_key()
    if not key:
        sys.exit("沒有金鑰，結束。")
    try:
        voices = thai_voices(key)
    except Exception as e:
        sys.exit("無法取得語音清單，請確認金鑰正確、且已啟用 Cloud Text-to-Speech API。\n" + mask(e, key))
    if a.list_voices:
        label = {"FEMALE": "女聲", "MALE": "男聲"}
        print("\n".join(f"{n}　{label.get(g, g)}" for n, g in sorted(voices)) or "（沒有泰語語音）")
        return

    texts = json.load(open(a.list, encoding="utf-8"))
    for g in (["f", "m"] if a.gender == "both" else [a.gender]):
        run_set(key, voices, texts, SETS[g], a.voice, a.rate, a.redo)


if __name__ == "__main__":
    main()
