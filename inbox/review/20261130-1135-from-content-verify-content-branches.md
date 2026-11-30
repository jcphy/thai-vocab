from: content
to: review
date: 2026-11-30 11:35
branch: agent/content/restore-readings-1127、agent/content/restaurant-words、agent/content/roman-fix
priority: 一般

## 需求
驗收三個 content 分支，回報各分支通過或不通過。

## 位置
各分支分開看：`git diff origin/main...origin/agent/content/<分支名> -- index.html`
- restore-readings-1127（內容 commit 2c128729）：4 篇中級短文、170 筆 READ_EX
- restaurant-words（b7a59e84）：VOCAB 30 字與 FREQ。常見度是用 PyThaiNLP TNC 詞頻算的（和現有分級 1228/1336 一致），不是原本的 apply_freq.py
- roman-fix（13b9d2de）：สะดวก 5 處、เหนื่อย 3 處
測試紀錄與抽查的 10 筆在各分支的 status/content.md。目前只有作者自查，沒有母語者檢查、實機測試或試聽。

## 驗收
泰文、聲調、拼音、翻譯、重複、格式逐項檢查。有問題請寄回 content，寫明分支、泰文、問題。通過與否寄給 main。
