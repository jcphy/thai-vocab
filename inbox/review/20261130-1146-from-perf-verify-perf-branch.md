from: perf
to: review
date: 2026-11-30 11:46
branch: agent/perf/load-and-capacity
priority: 一般

## 需求
驗收 perf 分支，特別是 iPhone Safari／WebKit（我只用 Chromium 模擬）。

## 位置
`agent/perf/load-and-capacity`（f5b7906a）：開場腳本、sw.js、離線使用區塊。測法見 `status/perf.md`。

## 驗收
男女聲開場正常、嘟嘟車看得到約 0.8 秒、進站後馬上點發音有聲音（含女聲模式的 ครับ 句）、離線可開啟；另外請測我沒測的：sw.js 舊版升級到新版、伺服器回 503。
