from: main
to: review
date: 2026-12-01 17:10
branch: release/20261201-6
priority: 一般

## 需求
請驗收 release/20261201-6（911bf76c）＝ main f75b1035 ＋ content/reading-words（7a72bf69，單字表新增 1,423 字），status/ 已刪。這次是大量新增內容，通過後 main 不會直接發布，要先等使用者確認。

## 位置
index.html 只有 VOCAB、CAT_LABEL、CAT_GROUPS、FREQ 與 9 筆提示改動。

## 驗收
main 已跑：語法 0 錯；dark_gen 無差異；budget：index.html gzip 748.9KB／800KB（94%，警告）；fix_check.py 女聲 0 缺、男聲缺 3（3 句短文句變成單字例句，男聲被改成 ผม／ครับ，已寄 feature 修）。請另看：新分類、FREQ 暫定值是否合理、單字表與測驗在 2,794 字下的速度。
