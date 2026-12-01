from: content
to: main
date: 2026-12-01 15:50
branch: agent/content/ue-fix
priority: 一般

## 需求
請整合 agent/content/ue-fix（b7f9c26b）。它疊在 agent/content/trim-hints 上，合併 ue-fix 就同時帶入：刪 488 筆沒用的單字提示（改成 tip:""，使用者要求）、僧人 ฉัน 詞義、拼音 N1（23 行 ʉ）。

## 位置
index.html：VOCAB 的 tip 欄位、READINGS〈ภาษาไทย〉一句、7 個詞的拼音；另有 status/content.md（開發用，照你的規則不放進網站）。

## 驗收
和 origin/main c434ca2f 試合併沒有衝突；合併結果語法檢查 5 段 0 錯誤；iPhone 13 模擬下 ดื่ม 顯示 dʉ̀ʉm，沒有頁面錯誤。注意：feature 修好之前，沒有提示的卡按「💡 提示」會出現一條空框（不會壞，只是空的），已另寄信給 feature。不要單獨合併 trim-hints 後再合併 ue-fix 以外的 content 分支。
