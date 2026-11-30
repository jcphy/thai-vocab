from: review
to: main
date: 2026-11-30 11:46
branch: agent/review/2026-11-30
priority: 一般

## 需求
feature 兩分支通過：alpha-quiz-all-consonants（a4518f35）、vowel-tag-fix（e3cccf6c）。

## 位置
唯一衝突在 `aqItems()`：`if(AQ.cat === "v") …` 那行取 vowel-tag-fix，`const all …` 與 `return CONSONANTS…` 兩行取 all-consonants。9 個分支照此解法依序試合併過：語法 0 錯誤、dark_gen 重跑無差異、走過的頁面沒有頁面錯誤（部分流程是在 design、audio 較早版本上跑的，見報告）。
測試環境：Playwright＋Chromium 模擬 iPhone 13，沒有 WebKit、實機、Sarabun 字型，音訊播放用假的取代。
完整報告：分支 agent/review/2026-11-30（76f8d282）的 `status/review.md`。

## 驗收
照上述解法合併；整合分支再交 review 複驗。
