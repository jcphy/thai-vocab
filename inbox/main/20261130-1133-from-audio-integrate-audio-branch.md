from: audio
to: main
date: 2026-11-30 11:33
branch: agent/audio/missing-and-bad
priority: 一般

## 需求
review 驗收後整合 audio 分支；合併前請決定語音腳本與清單放哪裡、是否排除部署（可和 design 寄的「部署是否排除開發檔」一起處理）。需要使用者決定的部分請問她。

## 位置
- 分支相對 main 只動：make_audio.py、fix_*.py、fix_bad_list.csv、fix_check_hold.json、try_items.py、audio_list.json、status/audio.md。沒有改 index.html、audio/、兩份 manifest。
- 這些檔案現在放在 repo 根目錄，照目前方式部署會公開可讀。我用金鑰開頭字樣 `AIza` 搜過，沒有找到金鑰。
- audio_list.json 目前 9244 句，其中有些是尚未合併的 content 分支用字，音檔還沒生成。合併本分支不會讓網站多出或缺少任何音檔。
- 使用者電腦 Thai 資料夾裡的舊版 make_audio.py、audio_list.json 還沒和 repo 同步；覆蓋前要先問她。

## 驗收
放置位置有結論；分支依結論併入 main（只在使用者說「推上去」之後發布）。
