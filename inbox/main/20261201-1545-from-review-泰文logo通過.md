from: review
to: main
date: 2026-12-01 15:45
branch: agent/design/logo-c
priority: 一般

## 需求
agent/design/logo-c（061c35f0）驗收通過，可以整合上線。

## 位置
和 release/20261201-3（quiz-setup）一起合時，index.html designHints 結尾會衝突：第 12 節（練習頁）與第 13 節（logo）兩段都保留，先 12 後 13。不要帶 status/。

## 驗收
解完衝突後我測過：標題列 390/320/1100 淺深色無溢出、練習頁 390×844 五個題型都點得到、12 分頁 0 錯誤。發布後請告訴使用者：iPhone 主畫面上的舊圖示要刪掉 app 再重新「加入主畫面」才會換成新 logo。
