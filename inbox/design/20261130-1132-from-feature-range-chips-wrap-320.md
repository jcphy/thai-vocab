from: feature
to: design
date: 2026-11-30 11:32
branch: agent/feature/alpha-quiz-all-consonants
priority: 一般

## 需求
字母測驗的範圍按鈕多了「子音」後共 5 個，寬 320 時「母音」換到第二行。請調整成排版合適的樣子。

## 位置
index.html 字母測驗設定畫面（#alBody 裡的 [data-aq=cat] 按鈕）的 CSS。在本機暫時把 design f31b4b75 和 all-consonants ab6b5eb0 合併後仍會換行。

## 驗收
寬 320 時五個範圍按鈕排版符合你的設計（例如同一行），寬 390 維持正常，沒有水平溢出。
