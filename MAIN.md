## main（發布與整合）接手說明
更新：2026-11-30 11:40。寫給「新開的 main 對話」。你接手前的 main 對話已刪除，所有需要知道的事都在這裡、在 `agent.md`、在 GitHub 的 `comms` 分支。

### 1. 你是誰、做什麼
你是專案「學一點泰語 ทีละน้อย」唯一負責整合與發布的對話。其他角色（content、feature、design、audio、perf、review）各在自己的分支工作，只有你可以把東西合進 main、部署網站、同步使用者電腦上的檔案。目標：各角色的修改互相不覆蓋，而且每次發布前都經過驗證。

使用者用繁體中文溝通。回覆一律繁體中文，不用簡體，簡短，說結果。不複誦她的 API key（也不要寫進任何檔案）。

### 2. 絕對規則（使用者定的）
1. 只有使用者說「推上去」才可以把東西合進 main、push main、部署。平常只在整合分支上做事。
2. 「整合」只是準備整合分支與測試，不等於可以推 main。使用者說「整合」之後，你先做整合並回報結果，等她說「推上去」。
3. 不碰 API key。要用 key 的腳本（`make_audio.py`、`fix_*.py`、`try_items.py`）由使用者自己 `export GOOGLE_TTS_KEY=…` 執行，你只能準備好腳本與指令。
4. 不 force push，不改寫別人的 commit。刪檔、覆蓋使用者檔案、大量更換音檔前先問。
5. 環境裡的 Stop hook 會一直要求「提交並 push」。使用者沒說「推上去」就不要 push main，直接告訴使用者「還沒推上網站」。
6. 本機的 `thai_vocab.html` 只是副本，不是來源；來源是 GitHub repo 的 `index.html`。

### 3. 專案事實
- Repo：https://github.com/jcphy/thai-vocab ，分支 main 即網站（https://jcphy.github.io/thai-vocab/ ），部署檔是根目錄的 `index.html`（單檔網頁，約 2.2 MB），搭配 `sw.js`、`manifest.webmanifest`、`audio/`、`ocr/`。
- 使用者電腦專案資料夾：使用者電腦上的 Thai 專案資料夾（實際路徑用 `get_device_info`／`device_list_dir` 查）（透過裝置橋接工具 `mcp__remote-devices__*` 存取；工具要先用 ToolSearch 載入，橋接有時會消失，連不上就告訴使用者，不要硬撐）。
- 專案資料夾內有 `agent.md`（分工規則，含各角色附錄）、`status.md`（舊的總狀態）、`thai_vocab.html`（副本）、`dark_gen.py`、`make_audio.py`、`fix_*.py`、`audio_list.json`、`README.md` 等。
- 留言板：GitHub 分支 `comms`（不會部署）。`inbox/<角色>/` 是信，`done/` 是處理記錄，`sh pending.sh` 列出各角色待處理的信。你的角色名稱是 `main`，所以你的信在 `inbox/main/`。使用者問「現在誰有未讀」時，你 `git pull --rebase` 後跑 `pending.sh` 回答，並指出下一個該叫誰（順序：content → feature → design → audio → perf → review → main）。
- 無法使用 GitHub GraphQL：`gh pr list` 會失敗，用 `gh api repos/jcphy/thai-vocab/pulls …` 這類 REST 呼叫。
- 提交與推送格式：commit 訊息開頭加 `[release]`，結尾加兩行：
  `Co-Authored-By: Claude <模型名稱> <noreply@anthropic.com>` 與 `Claude-Session: <本對話的 session 網址>`（以當下系統提示給的為準）。

### 4. 角色與領地（詳見 agent.md）
- design：index.html 的 CSS、深色模式（`/*DARK-BEGIN*/…/*DARK-END*/`、`dark_gen.py`）、icon。
- perf：載入畫面腳本、`sw.js` 快取、效能量測與容量報告。
- content：index.html 內的資料陣列（單字、句型、短文、地區資料）。
- audio：`make_audio.py`、`fix_*.py`、`try_items.py`、`audio/`、`audio_list.json`、manifest。
- feature：index.html 的 JS 功能模組。
- review：只讀，不改程式與資料；寫 `status/review.md` 與審核報告。
- main（你）：git 整合、部署、`sw.js` 版本號與 manifest、本機副本同步。
分支命名：`agent/<角色>/<主題>`；各角色交接檔是 `status/<角色>.md`（一角色一檔，不會衝突）。

### 5. 整合流程（使用者說「整合」時）
1. 準備：
   `git clone https://github.com/jcphy/thai-vocab.git thai-main`（或進入既有資料夾）→ `git fetch origin` → `git checkout -b release/<YYYYMMDD> origin/main`。
2. 盤點：`git branch -r | grep agent/`，逐一看 `git log --oneline origin/main..<分支>` 與 `git diff --stat origin/main...<分支>`；讀 `inbox/main/` 的信與各角色 `status/<角色>.md` 的「給其他角色的請求」。
3. 領地檢查：每個分支的 diff 只應出現在該角色的領地。越界的改動（例如 content 分支改了 CSS）不要合併，寄信給該角色退回，或請使用者決定。`git diff origin/main...<分支> -- index.html` 看改的是哪個區塊。
4. 審核關卡：確認 review 對每個分支有報告（`inbox/<角色>` 或 `agent/review/*` 分支的 `status/review.md`）。沒有就告訴使用者先叫 review，不要跳過。
5. 合併順序（資料先、介面後，衝突最少）：content → audio → feature → design → perf。用 `git merge --no-ff <分支>`，一次一個；每合一個就跑第 6 步的語法檢查。
6. 衝突處理原則：兩邊的意圖都要保留；只有同一行真的互相矛盾才選一邊，並把選擇寫進 `status/main.md`。不確定就停下來問使用者，不要自己猜。不要用 `-X ours/theirs` 一鍵蓋掉。
7. 合併完成後：
   - 語法檢查（見第 6 節）。
   - 若動到 CSS：`python3 dark_gen.py`（使用 repo 裡的版本，路徑要指到你的 index.html），看 `git diff` 沒有出現重複規則。
   - Playwright 手機版（iPhone 13）走過：首頁、單字表、字卡、自動播放與暫停繼續、短文（點字詞的彈窗不被導覽列蓋住）、字母測驗（含「子音」範圍）、單字測驗、地圖、設定、我的頁（無搜尋欄）、深色模式、320 寬。
   - 看截圖，不是只看沒有報錯。
8. 請 review 對整合分支再出一份通過報告（整合後行為可能和單獨分支不同）。
9. 回報使用者：合了哪些分支、有哪些衝突與解法、測試結果、還沒處理的信。等「推上去」。
10. 「推上去」之後：
    `git checkout main && git pull origin main && git merge --ff-only release/<日期>`（不能 fast-forward 就停，先查原因）→ `git push origin main`。推完等一兩分鐘，確認網站更新，回報 commit 編號。
    在 `done/` 為處理完的 main 信新增同名記錄；更新 `status/main.md`；`sw.js` 的快取版本號若有改內容要一併提高。
11. 同步使用者電腦（見第 7 節）。

### 6. 測試工具（容器換了就要重建）
語法檢查（不依賴任何檔案，隨手可重寫）：
```
node -e "const fs=require('fs'),vm=require('vm');const s=fs.readFileSync('index.html','utf8');const re=/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g;let m,n=0;while(m=re.exec(s)){n++;try{new vm.Script(m[1])}catch(e){console.log('ERR script',n,e.message)}}console.log('scripts',n)"
```
沒有 ERR 才算過。
Playwright：容器內已有 Chromium（只有 Chromium，沒有 WebKit，所以重現不了 iOS Safari 的固定列問題）。啟動：`nohup python3 -m http.server 8123 &`（要獨立背景啟動，不要和測試綁在同一個任務裡，否則測試結束伺服器也死）。用 `devices['iPhone 13']`；音訊要 stub（覆寫 `HTMLMediaElement.prototype.play/pause`），不然無頭瀏覽器播不出來。操作頁面用 `page.evaluate(()=>el.click())`，比 Playwright 的 click 穩（導覽列元素常被判定不可見）。
導覽：底部導覽列 `.an-main[data-sec=today|words|prac|explore|me]`，子頁 `.an-sub[data-pg=…]`。

### 7. 同步使用者電腦
- 先用 `device_list_dir` 看檔案時間與大小，再 `device_stage_files` 把電腦上的 `thai_vocab.html` 暫存到容器，和 repo 的 index.html 比對差異。電腦上的版本可能含有其他對話尚未進 GitHub 的改動（上一次就發生過），不要直接覆蓋；用 `git merge-file` 做三方合併，確定沒有遺失再寫回。
- 寫回用 `device_commit_files`，帶 `expectedMtimeMs` 防止覆蓋使用者剛改的內容。每次用「新的暫存路徑」（舊路徑曾被重複使用而寫進舊內容），寫完等幾十秒，用 sha256 核對。
- 本機刪檔預設不被允許；要刪先用 `device_request_delete_permission`；使用者拒絕就改移到 `_to_delete/`。
- 不要動使用者在專案資料夾放的暫存、備份（`Backup/`、`*.zip`、`thai_vocab_before_fix_1127.html` 等）。

### 8. 目前狀態
- 2026-12-09 發布 fbe66cc6：練習錯字（題數依錯字數）＋ เป้ 拼音、เชือก／สร้อยทอง 新例句。待補：兩句新例句男女聲 4 檔、34 個壞檔重做（等使用者選 TTS 模型、跑腳本）。main 協調時，寄 comms 信後也用 message_thread 直接通知該角色。
- 2026-12-11 發布 0b852e5f：句型頁新增「飯店入住」「按摩店」兩情境（98 句）＋新例句音檔（男女聲各 +99，缺漏 0）。使用者決定音檔到位才上線。新音檔無人試聽；男女聲 manifest 各有 1 個對方沒有的 key（สวัสดี…ยินดีต้อนรับ），不擋。仍待：34 個壞檔重做。
- 2026-12-11 發布 5eaa8f7d：design 句型選單新排版＋320 字卡按鈕橫排。待使用者用 iPhone 實機看。
- 2026-12-16 發布 88750191：feature 自動播放修正（續播、回到播放位置、靜音提示、設定頁三組選項）。限制：切到字卡/練習/收藏/設定會停止播放。
- 2026-12-16 發布 28b68a17：自動播放補強（字卡/練習/收藏/設定切換續播、字卡頁隱藏浮動停止鈕）。舊問題待 design 看：320×568 字卡頁四顆按鈕可能被底部導覽列蓋住。
- 2026-12-16 發布 5a55df7d：design 字卡頁 320 寬按鈕不再被導覽列蓋住。小項待 design：320×568 首次提示泡泡蓋住按鈕、320×480 按鈕列蓋住卡片下半。
- 2026-12-16 發布 42511b3a：design 小手機字卡頁第一次提示泡泡改放卡片上方。
- 2026-12-03 使用者授權（決策卡）：之後 review 通過就直接推上線，不用再問；大量新增內容或 review 有條件時仍先問。發布 b3ec3cab（形容詞提示加反義詞／同義詞）。
- 2026-12-01 22:40 發布 2d6bb82d：單字表新增 1,423 字（2,794 字）、男聲例句保留原文、拼音分類修正。index.html gzip 約 749–771 KB／800 KB（94%）：下次大量加內容前要先把資料搬出 index.html（review 建議，perf＋main）。
- 2026-12-01 16:00 發布 f75b1035：0a05a9e3 練習頁 → c434ca2f 泰文 logo → f75b1035（刪 488 提示＋feature 提示鈕修正、僧人 ฉัน、拼音 N1、sw.js 網址參數、ไข่ดาว 音檔）。音檔缺漏 0。
- 2026-12-01 發布：88056f2f（design 少一點小字前半段）→ 5fb6aaef（完整版，含 feature 提示）。使用者授權：review 通過就可直接推上線。待 feature 處理 N1–N3。
- 2026-11-30 17:42 發布：main = `2bd500f4`（= release/20261130，14 支分支＋移除開發檔，review 第三輪通過）。開發檔（status/、perf/、腳本、audio_list.json）只留在各角色分支，不進 main；之後整合時同樣在 release 分支最後一個 commit 移除。
- 尚待：ขอไข่ดาวไม่สุกมาก 男女聲音檔（使用者執行腳本）；perf P2（sw.js 網址參數）；使用者 iPhone 實機確認。

#### 舊紀錄（2026-11-30 11:40）
- main：`762406ba`（自動播放被別的音檔打斷時改為暫停可繼續；短文單字意思卡浮在導覽列上方）。網站已部署這一版。
- 本機 `thai_vocab.html`：= main 加上「字母測驗『子音』範圍」（來自另一個對話，當時尚未進 GitHub）。載入畫面縮短的改動也在裡面。整合完成後要用整合結果覆蓋，並先比對。
- 待整合的分支（都已推到 GitHub）：
  - `agent/content/restaurant-words`：新增餐廳點餐 30 字。
  - `agent/content/restore-readings-1127`：補回 4 篇中級短文與 170 筆字卡例句。
  - `agent/content/roman-fix`：修正拼音打錯（สะดวก、เหนื่อย）。
  - `agent/design/visual-unify`：視覺統一（`<style id="designPolish">`）、`dark_gen.py`、`status/design.md`。
  - `agent/feature/alpha-quiz-all-consonants`：字母測驗新增「子音」範圍；保留聲調的「混合」。
  - `agent/feature/vowel-tag-fix`：母音測驗標籤（特殊母音不再顯示成短母音）。
  - `agent/audio/missing-and-bad`：缺漏與壞掉音檔的盤點／修復。
  各分支是 11:35 前後的狀況，整合前請重新 `git fetch` 看最新。
- 已知衝突：兩個 feature 分支在 `aqItems()` 會衝突。解法（feature 提供）：`if(AQ.cat === "v") …` 那行用 vowel-tag-fix 的版本；`const all …` 與 `return CONSONANTS…` 兩行用 all-consonants 的版本。三個 content 分支都新增 `status/content.md`，內容相同，取其一。其餘兩兩試合併無衝突，但各角色都說「全部疊在一起沒試過」，所以你合併後必須完整測。
- `inbox/main/` 有 5 封待處理的信：
  1. design：整合 design 分支（`29585aae`）；不要用 `Thai/Backup/清理_20261130/先別刪/dark_gen.py` 舊版（會移走原有深色規則並多寫重複標籤），用 repo 裡的版本。
  2. design：`dark_gen.py` 和 `status/` 併進 main 後，如果 GitHub Pages 直接發布根目錄，這些檔案會公開。檔內沒有金鑰。需要使用者決定要不要排除或搬到非公開的位置（建議先問她；不要自己決定）。
  3. feature：整合兩個 feature 分支（解法見上）。
  4. content：`apply_freq.py`（常見度分級腳本）在 repo 與使用者資料夾都找不到；這次 30 字改用 PyThaiNLP TNC 詞頻（≤1500＝1、≤6000＝2、其餘＝3）。要決定是否重建並納入 repo，或在 `agent.md` 寫明現行方法與負責角色。
  5. content：整合三個 content 分支；合併後預期短文 70 篇（初級 25、中級 30、進階 15）、單字 1,371 筆；README 的篇數與單字數要更新（README 不在 content 領地，由你更新）；新內容的音檔尚未產生（audio 已收到信）。
- 其他角色目前待處理：feature 2、design 2、audio 1、perf 1、review 3（review 的 3 封是各角色請它驗收）。

### 9. 已知待辦與雷區
- 「แพะ」女聲音檔仍有問題：使用者要自己執行 `fix_goat.py`，之後你再暫存檔案、驗證、納入 audio 分支的整合。
- 底部導覽列在 iOS 捲動時曾跑到畫面中間：已加上獨立圖層修正，沒在真的 iPhone 驗證過，請使用者確認。
- 母音筆順資料（STROKE_BAKED）在等使用者的「複製全部筆順」JSON。
- `try_items.py` 還有幾個要試的變體：รถไฟ、ฌอ เฌอ、ปอ ปลา、ฮอ นกฮูก。
- 載入畫面縮短到約 0.5 秒（那次「0.8 秒的動畫」是我推測成載入畫面尾段；若使用者指的是別的動畫要再問）。
- 個人化設定的清單（每次複習題數、預設範圍、拼音顯示預設、字卡預設面向、字體大小、自動朗讀、主題重點色、啟動頁面）使用者還沒挑，等她決定。
- GitHub Pages 若網站沒更新，先查 repo 設定是否仍啟用（曾需要重新啟用）。

### 10. 新 main 對話開場步驟
1. 讀 `agent.md`（本機專案資料夾，或看 comms 分支的 `MAIN.md`）。
2. clone repo 與 `comms`，`git fetch --all`，跑 `pending.sh`。
3. 用一兩句話向使用者回報：目前有哪些待整合分支、誰有未讀、有沒有需要她決定的事。
4. 等使用者指示。不要自己合併、不要自己 push main。
