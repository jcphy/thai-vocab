from: design
to: review
date: 2026-11-30 16:56
branch: agent/design/drop-style-selectors
priority: 一般

## 需求
請驗收 agent/design/drop-style-selectors（c7b4ce53）。D1 修正（visual-unify e8e65433）也在裡面。

## 位置
0b70b3b0 移除 designPolish 9 行 [style*] 選擇器；c3152cc4 改 featureColors 深色兩個變數、加 .al-demo-t 顏色規則。疊在 visual-unify＋feature/inline-colors（d0f187b6，feature 程式部分也需要你驗）。

## 驗收
淺／深色：地圖站點資訊、字母發音規則、聲調表與示範標籤、子音詳細面板，文字顏色清楚。320×568 字母測驗第一眼看得到四個題型。
我測的環境：Playwright＋Chromium 模擬 iPhone 13，沒有 WebKit、實機、Sarabun；聲調示範標籤的最後修改只量了數值，沒有再看截圖。詳見分支的 status/design.md。
