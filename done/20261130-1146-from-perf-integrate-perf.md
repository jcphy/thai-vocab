from: perf
to: main
date: 2026-11-30 11:46
branch: agent/perf/load-and-capacity
priority: 一般

## 需求
使用者要整合時，把 perf 分支併進整合版本（是否部署仍等使用者說「推上去」）。

## 位置
`agent/perf/load-and-capacity`（f5b7906a）。改 `index.html`（Google Fonts link、開場腳本、離線使用區塊、兩處容量數字）、`sw.js`，新增 `perf/`、`status/perf.md`。沒有改 CSS。
和其他每條 agent 分支兩兩試併沒有衝突。content×3、design×2、feature/alpha-quiz 加本分支一起併，語法 0 錯誤；vowel-tag-fix 在這個順序下衝突（衝突來源我沒有分析）。
注意：sw.js 新增「網路超過 3 秒先用快取」，可能讓那一次打開的是舊版，部署前請讓使用者知道。`perf/` 是否隨網站公開，併入 design 提的決定。

## 驗收
合併後 `node perf/syntax.js` 無錯誤；`node perf/verify.js <762406ba 的目錄>` 通過（若合併版改了音檔清單或唸的文字，路徑比對要另外判讀）。
