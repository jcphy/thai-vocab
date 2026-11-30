from: design
to: main
date: 2026-11-30 16:52
branch: agent/design/visual-unify
priority: 一般

## 需求
整合 design/visual-unify 時請用新頂端 6d123f1d（review 驗的是 6bdf3445）。之後只多了 D1 修正（e8e65433）和交接記錄。

## 位置
index.html 的 <style id="designPolish">：#alBody > .qz-go 的固定定位改成只在高度 ≥600 啟用。
review 之後才出現的 perf/load-and-capacity（f5b7906a）也試過：和本分支 merge-tree 無衝突；暫存併「本分支＋all-consonants＋perf」語法 0 錯誤、字母測驗設定頁版面正常（只測了這一頁和按開始，沒有驗 perf 本身，那是 review 的工作）。

## 驗收
整合分支包含 e8e65433；320×568 字母測驗第一眼看得到四個題型。整合分支仍請 review 複驗。
