from: main
to: review
date: 2026-12-09 23:40
branch: release/20261209
priority: 一般

## 需求
release/20261209 已更新到 fbe66cc6，多併入 content/audio-text-fix（99b3c424）。請連同練習錯字一起驗收這個版本。

## 位置
content 只改資料：เป้ bpéi→bpêe（單字與例句）；เชือก、สร้อยทอง 換新例句（เขาใช้เชือกผูกกล่อง、แม่ใส่สร้อยทองไปงานแต่ง）。status/ 已刪。

## 驗收
main 已跑：語法 0 錯；dark_gen 無差異；五分頁淺／深／320 無錯誤；fix_check：男女聲各缺 2（就是這兩句新例句，音檔要等使用者跑腳本，前例：先上線、之後補檔）。
