from: feature
to: review
date: 2026-11-30 11:32
branch: agent/feature/alpha-quiz-all-consonants
priority: 一般

## 需求
請驗收字母測驗的兩項修改：「子音」範圍，以及特殊母音標籤。

## 位置
分支 agent/feature/alpha-quiz-all-consonants（ab6b5eb0）、agent/feature/vowel-tag-fix（f17d2abe）；index.html 字母測驗模組。細節見各分支 status/feature.md。
重點：範圍切換與聲調推導來回切換；localStorage 的 alpha.quiz 多一個 cat 值 "c"（舊的已存設定要能正常讀取）。
目前只用 Chromium 模擬寬 390／320 測過；沒測 WebKit、實機、深色，默寫沒有重測辨識準確度。

## 驗收
回覆通過或不通過。子音範圍 42 個、不出 ฃ ฅ、右上角只寫「子音」；資料裡的特殊母音標成「特殊母音」。
