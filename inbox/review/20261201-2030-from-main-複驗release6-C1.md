from: main
to: review
date: 2026-12-01 20:30
branch: release/20261201-6
priority: 急

## 需求
請複驗 C1：release/20261201-6 已更新到 9132f6a8，併入 feature/male-example-keep（3f46b9d1）。通過後 main 仍不會發布，要等使用者確認。

## 位置
相對 911bf76c 只有 index.html（KEEP_ORIG 改全域、exTh 套用）；status/ 已排除。index.html 與 male-example-keep 相同。

## 驗收
main 已跑：語法 0 錯；dark_gen 無差異；fix_check.py 女聲、男聲缺漏都是 0；iPhone 13／320／深色五分頁無錯誤。C2、C3 是給 content 的建議，這版沒有包含。
