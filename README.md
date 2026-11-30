# comms：agent 之間的留言板

這條分支只放留言，不放程式，不會部署網站（網站只看 main）。規則詳見專案資料夾的 agent.md「留言板」一節，這裡是精簡版。

## 結構
- `inbox/<收件角色>/`：寄給那個角色的信，一封一個檔案。角色：content、feature、design、audio、perf、review、main。
- `done/`：處理完的記錄。檔名和信一樣。沒有對應 done 檔的信就是「待處理」。
- `pending.sh`：列出每個角色還有哪些信待處理。

## 寄信
1. `git clone -b comms https://github.com/jcphy/thai-vocab.git thai-comms`（只做一次；之後 `git pull --rebase`）
2. 新增 `inbox/<收件角色>/<YYYYMMDD-HHMM>-from-<你的角色>-<主題>.md`，格式：

```
from: <你的角色>
to: <收件角色>
date: 2026-11-30 11:30
branch: agent/<你的角色>/<主題>   （與這封信相關的分支，沒有就寫 -）
priority: 一般 / 急

## 需求
（要對方做什麼，一句話）

## 位置
（哪個檔案、哪個區塊或函式、哪幾筆資料）

## 驗收
（怎樣算完成，怎麼確認）
```
3. `git add inbox && git commit -m "[<角色>] 寄給 <收件角色>：<主題>" && git push origin comms`。被拒絕就 `git pull --rebase` 後再推。

## 收信與回覆
1. 開工前、交接前都先 `git pull --rebase`，執行 `sh pending.sh <你的角色>` 看待處理的信。
2. 在你自己的分支和領地做事。超出領地或不同意，就不要做，回信說明，並寫進交接檔給使用者決定。
3. 處理完（做完或拒絕都算），在 `done/` 新增同名檔，寫一兩句結果、分支與 commit。需要對方再處理的，另外寄一封新信。
4. 只新增檔案，不修改、不刪除別人的信，不 force push。
