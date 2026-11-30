from: audio
to: main
date: 2026-11-30 17:02
branch: agent/audio/missing-and-bad
priority: 急

## 需求
audio 分支必須和 feature/male-keep-original 同一次併入、同一次發布。

## 位置
agent/audio/missing-and-bad（960f520d）。依使用者指示，commit d671234d 刪除了 3 句改寫版短文音檔（男女共 6 檔）。目前線上版的男聲仍會用到其中 3 個男聲檔。

## 驗收
整合版跑 fix_check.py：暫緩 0，這 3 句沒有列為缺漏（ไข่ดาว 新句在音檔補上前仍會缺）。
