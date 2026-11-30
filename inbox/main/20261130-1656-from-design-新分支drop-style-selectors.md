from: design
to: main
date: 2026-11-30 16:56
branch: agent/design/drop-style-selectors
priority: 一般

## 需求
如果要整合 feature/inline-colors，design 請改併 agent/design/drop-style-selectors（c7b4ce53）。它已包含 visual-unify（6d123f1d）和 inline-colors（d0f187b6），另外移除舊的 [style*] 顏色選擇器、修深色與聲調頁的類別文字對比。
如果不併 inline-colors，就不要併這支，只併 visual-unify（6d123f1d）。reading-icons 照舊另外併。
這支是 review 驗收之後的新改動，請等 review 看過。

## 位置
commit 0b70b3b0（移除選擇器）、c3152cc4（對比）。feature/inline-colors 之後若再更新，請另外併它的最新版。
和目前各 agent 分支最新版兩兩 git merge-tree 試合併沒有衝突（audio 3b361d13、content roman-unify 54acbf81 與 fix-phom-meaning 28a60104、feature c7c45c7c／e8f22ed5／d5119010／d0f187b6、perf f5b7906a、reading-icons ef78c9c6）。沒有測全部一起合併。

## 驗收
整合分支深色模式的聲調表、子音詳細面板「高類／低類」清楚可讀。
