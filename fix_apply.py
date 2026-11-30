#!/usr/bin/env python3
"""用法：python3 fix_apply.py picks.txt　（把挑選頁面複製出的內容存成 picks.txt）。
把選中的候選檔換進 audio/、audio/m/，換完比對 md5。覆蓋前舊檔會備份到 fix_work/backup/<時間>/。檔名不變，所以 manifest.js 不用改。
注意：大量替換音檔前要先得到使用者同意。"""
import hashlib, os, shutil, sys, time
import make_audio as M
HERE = os.path.dirname(os.path.abspath(__file__)); WORK = os.path.join(HERE, "fix_work")
md5 = lambda p: hashlib.md5(open(p, "rb").read()).hexdigest()
jobs, none, keep = [], [], []
for line in open(sys.argv[1], encoding="utf-8"):
    if not line.startswith("PICK "): continue
    _, g, file, code, text = line.rstrip("\n").split(" ", 4)
    if code == "NONE": none.append((g, text)); continue
    if code == "KEEP": keep.append((g, text)); continue
    src = os.path.join(WORK, "cand", f"{g}_{file[:-4]}__{code}.mp3")
    dst = os.path.join(HERE, "audio" if g == "f" else os.path.join("audio", "m"), file)
    if not (os.path.isfile(src) and os.path.isfile(dst)): sys.exit(f"找不到檔案，全部不套用：{src} / {dst}")
    jobs.append((g, text, code, src, dst))
BACKUP = os.path.join(WORK, "backup", time.strftime("%Y%m%d-%H%M%S"))
for *_, dst in jobs:
    M.backup(dst, BACKUP)          # 全部備份好才開始覆蓋
if jobs: print("舊檔已備份到", BACKUP)
for g, text, code, src, dst in jobs:
    shutil.copyfile(src, dst); assert md5(src) == md5(dst); print("已換", g, text, code)
print(f"換了 {len(jobs)} 個；維持原樣 {len(keep)} 個；都不行 {len(none)} 個：", none)
