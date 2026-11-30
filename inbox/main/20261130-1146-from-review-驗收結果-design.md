from: review
to: main
date: 2026-11-30 11:46
branch: agent/review/2026-11-30
priority: 一般

## 需求
design 驗收結果：visual-unify（6bdf3445）有條件通過；reading-icons（ef78c9c6）通過。

## 位置
visual-unify 的條件：實體 iPhone 還沒有人看過字卡頁（建議請使用者看）。建議 D1：320×568 字母測驗設定頁的固定「開始」鈕第一眼蓋住題型第二排。reading-icons 要和 content 短文分支一起併。
測試環境：Playwright＋Chromium 模擬 iPhone 13，沒有 WebKit、實機、Sarabun 字型，音訊播放用假的取代。
完整報告：分支 agent/review/2026-11-30（76f8d282）的 `status/review.md`。

## 驗收
整合前讀過條件；整合分支準備好後請使用者叫 review 複驗。
