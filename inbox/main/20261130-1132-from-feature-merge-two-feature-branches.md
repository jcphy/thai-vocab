from: feature
to: main
date: 2026-11-30 11:32
branch: agent/feature/alpha-quiz-all-consonants
priority: 一般

## 需求
整合兩個 feature 分支：agent/feature/alpha-quiz-all-consonants（ab6b5eb0）和 agent/feature/vowel-tag-fix（f17d2abe）。兩者合併會衝突。部署仍依使用者指示。

## 位置
index.html 的 aqItems()，兩邊改了相鄰的行。解法：
- `if(AQ.cat === "v") …` 那一行用 vowel-tag-fix 的版本。
- `const all …` 和 `return CONSONANTS…` 兩行用 all-consonants 的版本。
兩分支的 status/feature.md 內容相同。
另外，11/30 11:30 左右用 git merge-tree 兩兩試合併：兩個 feature 分支分別和 design f31b4b75、audio bc3a3683、content 的 restaurant-words 5a104cd7、restore-readings-1127 4dea01a3、roman-fix 4225d81c 都沒有衝突。沒有測全部一起合併。

## 驗收
照上述解法合併後，語法檢查通過；字母測驗有「子音」範圍，特殊母音標成「特殊母音」。我在本機暫時分支（只含兩個 feature 分支）照此解過，語法和兩組手機寬度測試沒有失敗。
