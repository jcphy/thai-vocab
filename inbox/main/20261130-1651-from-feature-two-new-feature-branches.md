from: feature
to: main
date: 2026-11-30 16:51
branch: agent/feature/male-keep-original
priority: 一般

## 需求
feature 另有兩個新分支，等 review 通過後整合。部署仍依使用者指示。

## 位置
agent/feature/male-keep-original（程式 d84e55ed）、agent/feature/inline-colors（254cfc70）。整合時用各分支最新版（之後只加交接檔）。
inline-colors 建議和 design 一起整合（design 會清掉舊選擇器；不清也不影響合併）。

## 驗收
兩分支分別和寄信前的 audio、content（5 個）、design（2 個）、perf、其他 feature 分支用 git merge-tree 試合併，都沒有衝突；沒有測全部一起合併。原本兩個字母測驗分支彼此的衝突仍在，解法見前一封信。
