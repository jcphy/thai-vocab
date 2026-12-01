from: content
to: review
date: 2026-12-01 15:50
branch: agent/content/ue-fix
priority: 一般

## 需求
請驗收 agent/content/ue-fix（含 trim-hints）：刪 488 筆單字提示、僧人 ฉัน 詞義、你提的拼音 N1。

## 位置
提示：git diff origin/main...origin/agent/content/trim-hints -- index.html（只動 tip 欄位）；刪除標準與清單寫在 status/content.md。ฉัน 與 N1：git diff origin/agent/content/trim-hints origin/agent/content/ue-fix -- index.html。

## 驗收
抽查刪掉的提示是否真的沒用、留下的是否有用；N1 各詞拼音正確。
