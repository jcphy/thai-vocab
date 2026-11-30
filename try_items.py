#!/usr/bin/env python3
"""รถไฟ / ฌอ เฌอ / ปอ ปลา / ฮอ นกฮูก 每個字用幾種寫法各產生一份試聽檔（男女聲），存到 items_try/，不會動到 audio。
用法：export GOOGLE_TTS_KEY="你的金鑰"; python3 try_items.py"""
import os, base64, getpass
import make_audio as M
key = os.environ.get("GOOGLE_TTS_KEY") or getpass.getpass("請貼上 Google Cloud API 金鑰（不會顯示）：").strip()
voices = M.thai_voices(key)
OUT = os.path.join(M.HERE, "items_try"); os.makedirs(OUT, exist_ok=True)
def letter_vars(t):
    a, b = t.split(" ")
    return {"1_nospace": {"text": a+b}, "2_space": {"text": t}, "3_comma": {"text": f"{a}, {b}"},
            "4_ssml": {"ssml": f'<speak>{a}<break time="250ms"/>{b}</speak>'}}
def word_vars(t):
    return {"1_plain": {"text": t}, "2_ssml": {"ssml": f'<speak><break time="150ms"/>{t}<break time="300ms"/></speak>'},
            "3_slow": {"ssml": f'<speak><prosody rate="slow">{t}</prosody></speak>'}, "4_space": {"text": t+" "}}
ITEMS = {"rotfai": ("รถไฟ", word_vars), "chooer": ("ฌอ เฌอ", letter_vars), "bpoplaa": ("ปอ ปลา", letter_vars), "hoonokhuuk": ("ฮอ นกฮูก", letter_vars)}
for g in ("f", "m"):
    cfg = M.SETS[g]; voice = M.pick_voice(voices, cfg)
    for tag, (t, vf) in ITEMS.items():
        for name, inp in vf(t).items():
            try:
                res = M.call(f"{M.API}/text:synthesize?key={key}", {"input": inp, "voice": {"languageCode": "th-TH", "name": voice},
                    "audioConfig": {"audioEncoding": "MP3", "speakingRate": 1.0}})
                data = base64.b64decode(res["audioContent"])
                open(os.path.join(OUT, f"{g}_{tag}_{name}.mp3"), "wb").write(data); print(g, tag, name, len(data))
            except Exception as e: print(g, tag, name, "失敗", e)
