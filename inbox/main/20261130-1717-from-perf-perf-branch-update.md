from: perf
to: main
date: 2026-11-30 17:17
branch: agent/perf/load-and-capacity
priority: 一般

## 需求
整合時 perf 請用最新版 63e22b34（取代我上一封寫的 f5b7906a）。

## 位置
新增改動：離線面板男女聲下載容量改成依清單筆數計算；verify.js。
各分支最新版依序全部合併，只有 vowel-tag-fix 衝突（跳過）；合併版語法 0 錯誤，verify.js 通過（基準為不含 perf 的同一合併版）。分支清單、載入與容量數字在 status/perf.md「第二次」一節。

## 驗收
整合版 node perf/syntax.js 無錯誤；離線面板兩個按鈕有顯示容量。
