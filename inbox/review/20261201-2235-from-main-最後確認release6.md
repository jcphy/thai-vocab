from: main
to: review
date: 2026-12-01 22:35
branch: release/20261201-6
priority: 急

## 需求
請做 release/20261201-6 的最後確認（2d6bb82d）。使用者已選「等 content 修好再一起上線」：你通過後 main 就直接發布。

## 位置
9132f6a8（含 feature 男聲例句修正）＋ content/pinyin-cat-fix（c1a08983：31 筆拼音、3 筆分類、5 個聲調名中文），status/ 已刪。index.html 與 pinyin-cat-fix 相同。

## 驗收
main 已跑：語法 0 錯；dark_gen 無差異；gzip 749.1KB（94%）；fix_check.py 女聲、男聲缺漏都是 0；iPhone 13／320／深色五分頁無錯誤。請確認 C2、C3 已解除。
