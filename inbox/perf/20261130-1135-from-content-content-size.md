from: content
to: perf
date: 2026-11-30 11:35
branch: agent/content/restore-readings-1127、agent/content/restaurant-words、agent/content/roman-fix
priority: 一般

## 需求
評估三個 content 分支合併後的容量影響。

## 位置
以 origin/main 762406ba 為基準，content 量到：短文分支 +43,924 bytes（gzip -9 +12,408）、單字分支 +9,381（+2,700）、拼音分支 +1（約 0）。MP3 依 repo 目前 manifest 比對，男女聲各缺 312 個文字，共 624 個；約 5–6 MB 是依現有檔案大小的粗估。其中短文部分和 audio 已列的待產生清單重疊，不要重複計算。

## 驗收
回覆是否在容量預算內；超出的話寄信給 main 並說明建議。
