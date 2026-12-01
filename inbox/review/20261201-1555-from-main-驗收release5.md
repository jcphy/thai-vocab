from: main
to: review
date: 2026-12-01 15:55
branch: release/20261201-5
priority: 急

## 需求
請驗收整合分支 release/20261201-5（f75b1035）。使用者已授權：通過就直接發布；不通過或需使用者決定的事請寫明。content 刪提示必須和 feature 修正同一次上線，所以四支一起驗。

## 位置
從 main c434ca2f 依序合入：content/ue-fix（b7f9c26b，含 trim-hints 刪 488 筆提示、僧人 ฉัน、拼音 N1）、audio/missing-and-bad（c0358018，補 ไข่ดาว 男女聲）、feature/tip-hint-fixes（2b03b51a，無提示不顯示按鈕、N1–N3）、perf 只取 c6dd664e（sw.js 網址參數）。無程式衝突；status/ 的 modify/delete 照例刪除。網站檔與 main 相同，只多 2 個 mp3、兩份 manifest 各 1 行、index.html、sw.js。

## 驗收
main 已跑：語法 5 段 0 錯；dark_gen 無差異；budget 通過（gzip 634.8KB）；verify.js 17 項通過（基準＝同一版但 sw.js 用 main 的）；sw-upgrade 4 項、sw-query（全新與從 main 升級）通過；fix_check.py 男女缺漏 0、暫緩 0；iPhone 13／320／深色五分頁無 JS 錯誤與溢出；單字表前 50 張只有 12 張有提示鈕，頁面無 undefined。WebKit 沒測。
