from: perf
to: main
date: 2026-11-30 11:46
branch: agent/perf/load-and-capacity
priority: 一般

## 需求
部署本分支後，不要讓本機舊版 `sw.js` 經由 `publish.py` 蓋回去（同步本機檔前先問使用者）。

## 位置
使用者電腦 `Thai/sw.js`（`publish.py` 的 EXTRA 會複製它到 site/）。另外 `publish.py` 替 manifest.js 加 `?v=` 的規則找 `src="…"`，開場腳本用 `{u:"…"}` 載入，從程式看起來沒有作用（我沒有執行 publish.py）。

## 驗收
下次發布流程用的 sw.js 與 repo 版相同。

補充：audio 寄給你的「音檔換內容要讓快取失效」屬於 sw.js，要 perf 實作的話請寄到 inbox/perf/。
