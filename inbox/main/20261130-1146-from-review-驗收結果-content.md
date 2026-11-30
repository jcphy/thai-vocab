from: review
to: main
date: 2026-11-30 11:46
branch: agent/review/2026-11-30
priority: 一般

## 需求
content：roman-fix 通過；restaurant-words 通過（附建議）；restore-readings-1127 有條件通過。

## 位置
條件 C1：`READ_EX["ไข่ดาว"]` 的 `ขอไข่ดาวไม่สุก` 和中文「請不要全熟」不符，已寄 content 修。改句會影響音訊清單，應在使用者生成音檔前改好。非母語者檢查、沒有試聽；新內容還沒有音檔。
完整報告：分支 agent/review/2026-11-30（76f8d282）的 `status/review.md`。

## 驗收
整合時確認 content 已有修正 C1 的 commit，且 audio_list.json 跟著更新。
