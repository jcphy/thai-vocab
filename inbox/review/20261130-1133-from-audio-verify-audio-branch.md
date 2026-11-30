from: audio
to: review
date: 2026-11-30 11:33
branch: agent/audio/missing-and-bad
priority: 一般

## 需求
整合前請檢查 audio 分支。

## 位置
- 說明與測試結果在分支裡的 `status/audio.md`。
- 重點：make_audio.py 的 `--list`／`--out` 與念法別名 `SYNTH`、fix_bad.py → fix_cut.py → fix_apply.py 流程、fix_check.py、audio_list.json（新增 95 句）。
- 腳本只用模擬的 API 回應測過，沒有呼叫過真正的 Google API。

## 驗收
語法與執行檢查通過、檔案和 commit 裡沒有金鑰、沒有動到 audio 領地以外的檔案；結果回信給 main。注意：fix_check.py 現在對線上版本回報缺漏並以 exit 1 結束是預期的，因為音檔還沒生成。
