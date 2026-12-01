# review（審核）交接 — 2026-11-30

分支：`agent/review/2026-11-30`（基準 `origin/main` 762406ba）。只新增、更新本檔，沒有改 `index.html`、資料、音檔。
**最新是「第六輪」（release/20261201 R1 複驗，通過）。** 其餘為紀錄。

## 第六輪：release/20261201（88056f2f）R1 複驗：通過

日期：2026-12-01。這次併入了 design 的 cd24e74c，深色模式下勾選膠囊的字改成 var(--bg)。
實際量測「先隱藏標準體」勾選後的膠囊：深色是 rgb(25,23,22) 配 rgb(240,133,114)，對比 7.06；淺色是白字配 rgb(181,58,43)，對比 5.83，和修改前一樣。截圖看起來清楚。
整合分支的 index.html 和 design 修正版完全相同，與 main 相比只改了 index.html，status/ 不在網站裡。
語法檢查 0 錯誤。用 iPhone 13 淺色、深色和 320×568 打開 12 個分頁，0 錯誤，沒有橫向溢出。
**結論：通過，可以發布。** 唯一還沒驗證的是 iOS Safari 的 :has()（這裡沒辦法實測，不支援時會退回原本的樣子）。

## 第五輪：整合分支 release/20261201（67d25ee9）：有條件通過，R1 修好再推

日期：2026-12-01。這個分支的 index.html 和 agent/design/less-small-print（d905d6a9）完全相同，所以第四輪的 8 項逐項驗收都適用。與 main 相比只改了 index.html，status/ 已經移除，網站檔都在。
語法檢查 0 錯誤。用 iPhone 13 淺色、深色和 320×568 三種尺寸打開 12 個分頁，都沒有錯誤、橫向溢出或重疊。
**條件**：第四輪的 R1（深色模式下「先隱藏標準體」勾選膠囊，白字配 accent 對比約 2.5 到 3.1）。design 修好、main 重新整合之後，我只要複驗這一處。如果使用者決定先上線，R1 只影響深色模式的這一顆膠囊，不影響功能。
:has() 在 iOS Safari 上沒有辦法實測，不支援時會退回原本的樣子。

## 第四輪：design/less-small-print（d905d6a9）驗收：有條件通過

日期：2026-12-01。基準是 `origin/main` 2bd500f4，也就是已發布的版本。

**範圍**：只改了 `index.html` 和 `status/design.md`。`index.html` 的改動只限設定頁、路線圖說明、`#mapInfo` 與 `#rgInfo` 的固定 HTML，另外新增 `<style id="designHints">`。JS 一行都沒改，全部在 design 的負責範圍內。main 整合時不要帶 `status/`。

**檢查**：語法 0 錯誤；重新產生深色模式後檔案沒有任何變化（138 條）。

**手機版實測**：用 Playwright（Chromium）的 iPhone 13 尺寸，淺色和深色各走一次。沒有頁面錯誤、橫向溢出或重疊，導覽列也沒有蓋住內容。

| # | 項目 | 結果 |
|---|---|---|
| 1 | 設定頁按鈕自帶說明（🐇／🐢、色塊、跟隨手機、單字＋例句、女聲 ค่ะ／男聲 ครับ） | 通過。🐇 在無頭 Chromium 是用替代字型畫的，iPhone 會顯示 Apple emoji |
| 2 | 黃色提醒卡（離線、備份） | 通過，淺色和深色都很醒目 |
| 3 | 路線圖圖例＋步行連通＋ⓘ | 通過。觀察：一打開地圖程式就會自動選 Phaya Thai，所以 `#mapInfo` 的手指空狀態實際上看不到。這不是錯誤，跟 main 的行為一樣 |
| 4 | 地區地圖空狀態（JS 產生的 `.rg-count` 套用手指圖示） | 通過 |
| 5 | 字卡膠囊「⤢ 點卡片放大」／全螢幕「⟲ 點一下翻面 ⇆ 滑動換卡」、右下角 ⟲；短文字卡 `.rd-hint` 膠囊 | 通過 |
| 6 | 招牌右上角 ⟲，標題旁說明隱藏；「先隱藏標準體」膠囊開關 | **有條件**，見 R1 |
| 7 | 測驗題型打勾方塊 | 通過，淺色和深色都看得出已選和未選 |
| 8 | 收藏空狀態大愛心 | 通過 |

**R1（負責：design）**：深色模式下，「先隱藏標準體」打勾後的膠囊是白字配 `--accent`（深色值大約是 #ea6a58 或 #f08572），對比只有約 2.5 到 3.1，比 4.5 低，13px 的字在晚上不好讀。建議深色時把字改成深色（例如 `--bg`），或改用較深的底色。淺色是白字配 #c0392b，對比 5.4，沒有問題。

**:has() 與 iOS Safari**：這個環境沒有 WebKit 和實機，**沒辦法實測**。Chromium 上 3 個 `:has()` 規則都有作用（備份提醒卡、隱藏招牌標題說明、勾選膠囊）。Safari 從 iOS 15.4 開始支援 `:has()`。如果手機不支援，只會退回原本的樣子（一般的 ⓘ 說明、標題旁的說明照常顯示、普通的勾選框），不會壞掉。請使用者用 iPhone 看一下設定頁最下方的備份提醒是不是黃色卡片。

**結論**：R1 修好後就可以整合；R1 只影響深色模式下的外觀，也可以先整合、之後再修。

## 第三輪：整合分支 release/20261130（2bd500f4）複驗 — 通過（附 1 個非阻擋建議）

日期：2026-11-30。審的是 main 推出的整合分支，基準 `origin/main` 762406ba。

**範圍**
- 14 支 agent 分支的最新頂端都已併入（逐一用 `merge-base --is-ancestor` 確認），包含 perf `51570833`。
- 與 main 相比，網站內容只動了 `index.html`、`sw.js`、兩份 `audio/*manifest.js`，以及新音檔。最後一個 commit 刪掉的開發檔（`status/`、`perf/`、`dark_gen.py`、`make_audio.py`、`fix_*.py`、`try_items.py`、`audio_list.json`、`fix_bad_list.csv`、`fix_check_hold.json`）本來就不在 main。`index.html` 和 `sw.js` 都沒有引用這些被刪的檔案，只有 CSS 註解提到 dark_gen。
- 留下的網站檔有 `index.html`、`sw.js`、`manifest.webmanifest`、3 個 icon、`.nojekyll`、`README.md`、`audio/`、`ocr/`，執行時需要的檔案都在。
- `comms/MAIN.md` 已不含使用者姓名與電腦路徑。

**正確性**
- `aqItems()`：母音用 vowel-tag-fix 版，子音用 all-consonants 版（`all`、`return CONSONANTS`），與指定解法相同。
- 例句已改成 `ขอไข่ดาวไม่สุกมาก`／「荷包蛋請不要煎太熟。」，拼音 `khɔ̌ɔ khài-daao mâi sùk mâak`。這句還沒有音檔，使用者已決定先上線。
- 兩份 manifest 各有 9240 筆，對應的 mp3 全部存在，也沒有多出來的孤兒檔。
- index.html 新增的行沒有簡體字。唯一符合的「里」出自「公里」，是正體用法。

**回歸**
- `perf/syntax.js`：4 段 script 加 sw.js，0 錯誤。
- perf P1 複驗：`node perf/sw-upgrade.js <main 的 sw.js> <release 的 sw.js>`，4 項全部通過，index.html 回 503 時與離線開 `/`、`/?v=2`、`/index.html` 都是新版。**P1 解除。**
- Playwright（Chromium）分別在 iPhone 13 淺色、iPhone 13 深色、320×568 三種情境，逐一打開 12 個分頁：單字、字卡、句型、字母、路線圖、旅遊、地區、短文、文化、測驗、收藏、設定。沒有頁面錯誤或 console 錯誤（Google Fonts 已擋掉），也沒有橫向溢出。看過的截圖包括首頁今日複習、字卡（還不熟／記得了）、短文初級列表、測驗範圍、深色的字母與單字表、320 寬的字母與設定。導覽列沒有蓋住內容。

**建議（不擋發布，負責：perf）**
- P2：sw.js 的離線快取沒處理網址參數。重現步驟：先用帶參數的網址開一次（例如分享連結常見的 `/?utm=line`），網站更新後從 `/` 開過新版，然後離線開 `/`、`/index.html` 或 `/?x`，拿到的都是帶參數那次存下的**舊版**。原因：`networkFirst` 會把帶參數的導覽請求另外存一份，用 `ignoreSearch` 比對時先找到這份較早存的舊版。**main 現行版也有同樣問題，不是這次造成的。** 建議修法：同源的導覽請求，存和取都用去掉參數的網址（根目錄與 index.html 一律存成 `./`）。重現腳本附在 comms 寄給 perf 的信裡。

**限制**：沒有測 WebKit 和實機，也沒有試聽音檔。發布前請使用者用 iPhone 看字卡頁、開場、發音和離線開啟。

**結論**：通過，可以等使用者說「推上去」。

## 第二輪總結：有條件通過

14 個尚未合併的分支依下表頂端試合併（暫存副本，沒有推出去）：4 段 `<script>` 與 `sw.js` 語法 0 錯誤，重跑 `dark_gen.py` 結果相同，沒有看到頁面錯誤。

整合與發布前的條件：
1. 唯一衝突仍是 `aqItems()`，解法同第一輪第 2 節（負責：main）。
2. 缺 `ขอไข่ดาวไม่สุกมาก` 的男女聲音檔，要使用者再跑一次生成（audio 準備指令）。
3. 請使用者用實體 iPhone 看字卡頁、開場、發音、離線開啟（本次沒有 WebKit、實機）。
4. main 整合出分支後，再叫 review 驗整合分支。

| 分支（頂端） | 判定 | 備註 |
|---|---|---|
| content/roman-unify `54acbf81`（含下面 4 支的程式） | 通過（附建議 N1） | |
| content/restore-readings-1127 `24f8f443`、restaurant-words `cc2b4c62`、roman-fix `8b69e9b2`、fix-phom-meaning `28a60104` | 通過 | C1 已修，原本的條件解除 |
| feature/male-keep-original `d5119010` | 通過 | |
| feature/inline-colors `d0f187b6` | 通過 | |
| feature/alpha-quiz-all-consonants `c7c45c7c`、vowel-tag-fix `e8f22ed5` | 通過 | 上次之後只改交接檔 |
| design/drop-style-selectors `c7b4ce53` | 通過 | |
| design/visual-unify `6d123f1d` | 有條件通過 | D1 已修；實機未驗 |
| design/reading-icons `ef78c9c6` | 通過 | 上次之後沒有變 |
| audio/missing-and-bad `960f520d` | 通過（腳本與檔案） | 沒有人試聽；缺 1 句男女聲 |
| perf/load-and-capacity `66c5e184`（程式同 `63e22b34`） | **有條件通過** | Safari／WebKit 未驗（perf 指定要驗的部分）；建議 P1 |

各分支沒有改寫歷史。金鑰樣式（字首加後續 30 字元以上）在各分支搜尋 0 筆，含新的 audio、perf commit。

### content
- C1：`READ_EX["ไข่ดาว"]` 現為 `ขอไข่ดาวไม่สุกมาก`／`khɔ̌ɔ khài-daao mâi sùk mâak`／「荷包蛋請不要煎太熟。」✓
- C2 `เดิน` 改 `dəən` ✓；C3 兩個詞拼法統一 ✓；C4 `พี่ คะ` 改「大哥／大姐～」 ✓；C5 `กรอบ`、`หอม` 常見度 1→2（content 的判斷，我沒有重算）；`ผม` 詞義改「我（男性自稱）」 ✓。
- 拼音統一 `ec5bdf41`：逐詞比對 102 處（30 種詞對、94 行），我讀到的轉換正確。我不是母語者，沒有試聽。

### feature
- 男聲保留原文：6 句（manners 第 4 句；language 第 27、28、29、31、37 句）男聲的文字與女聲相同，播放 `audio/m/<原句 md5>.mp3` 且檔案存在；抽查 motosai2 其他句子照常轉換。比對方式是整句完全相同，content 之後改到這些句子會失效。
- 顏色改 class：沒有殘留的 `[style*=color]` 選擇器（只剩不相關的 `.search[style*="hidden"]`）與行內類別色。量到的對比：淺色 4.7–7.26、深色最低 5.42。地圖點車站（上輪沒測）8 種路線組合淺深色已測。

### design
- D1 已修：320×568 開始鈕不固定、四個題型第一眼可見；390×664、375×600 固定，375×599 不固定。

### audio
- 相對 main：新增 888 個 mp3；只刪除指定的 6 個（`b03bb40c172e`、`743f28beaa6e`、`378e2a93a0a7`，`audio/` 與 `audio/m/`）；沒有修改既有 mp3。audio 信中說刪除是使用者指示，我無法查證。
- 888 個新檔：解碼失敗 0、沒有最大音量低於 -20dB 的檔、沒有多段長靜音、男女聲檔名一致、沒有男女聲內容完全相同的檔。**沒有人試聽。**
- 最終試合併版 `fix_check.py`：兩邊 manifest／mp3 各 9240、audio_list 9241；指到不存在的檔、md5 不符、沒登記、過小皆 0；女聲 7672 句、男聲 7679 句可唸；男女各缺 1（`ขอไข่ดาวไม่สุกมาก`）；暫緩 0；exit 1（預期）。
- 只併 audio（main＋audio）：女聲缺漏 0；男聲缺 3、另暫緩 3，缺的是 male-keep-original 的原句，符合 audio 說明。
- A1 備份在暫存副本實測；A2 保護實測（`--list fix_check_hold.json --out .` 被拒絕）；A3 讀程式確認。沒有呼叫真的 Google API。
- `fix_check_hold.json`（3 筆）在 male-keep-original 併入後已過時，請 audio 清掉。
- audio 交接檔回報、我沒有驗證：`แกร็บ` 偏短、`สบายๆ` 唸兩次、男聲 `ค่าส่ง`／`เสื้อกั๊ก` 有停頓。壞檔挑選頁 `Thai/audio_agent/fix_work/pick.html` 尚未套用；同名換檔的快取問題要在換壞檔前解決。

### perf
- `sw.js`（localhost，main → 試合併版）：舊版升級後第一次重新整理就是新版（1371 字、manifest 9240）；`audio-v1` 快取保留；全部回 503 時，`/` 與 `?v=` 用快取的新版；回應全部延遲 10 秒時 6.8 秒可用；關掉伺服器可開新版；新訪客開一次後可離線。
- 例外：只有 `index.html` 回 503 時拿到**舊版**（同 P1 的舊快取項目）。
- 開場：男、女聲從首次繪製到淡出 800–827ms；先抓自己聲音的 manifest；另一份延遲 8 秒也正常。進站後點 `กิน` 抓自己聲音資料夾的檔，女聲模式的 ครับ 句抓 `audio/m/`，檔案都存在。**播放用假的取代，沒有聽到聲音。**
- 離線面板（localhost）：「下載女聲全部音檔（約 79MB）」「下載女聲＋男聲（約 159MB）」，與實際 mp3 總量（約 159 MiB）相符。
- 沒有重量 perf 的載入時間。perf 回報整合版首次切頁較慢，我沒有驗證。

### 回歸
- 環境：Playwright＋Chromium，iPhone 13（390×664）與指定尺寸。擋掉外部連線（沒有 Sarabun）、一般頁面測試擋 service worker、音訊用假的。沒有 WebKit（安裝時下載失敗）、實機、試聽。
- 最終試合併版（audio `960f520d`、perf `63e22b34`）：語法、`dark_gen.py`、13 頁淺深色 390（無水平溢出，console 只有被擋的 Google Fonts）、`fix_check.py`、`sw.js` 升級與離線、開場、離線面板。13 頁淺色 320 是在換這兩個頂端前跑的。
- 換這兩個頂端**之前**的試合併版跑過、之後沒重跑：字卡全螢幕與自動播放、4 篇新短文、搜尋、10 題測驗、主題切換、字母面板與各範圍 × 題型、拼寫與聽寫鍵盤、描寫重描提示、字卡按鈕重疊（都是 0；390×600、320×568 第一眼按鈕有 38px／92px 在導覽列下方，捲動後可按）、點擊區遮字（0）。沒有發現問題。

### 未解決的建議（不擋整合）

| 編號 | 負責 | 位置 | 問題與建議 | 重現 |
|---|---|---|---|---|
| N1 | content | roman-unify `index.html`：VOCAB `ดื่ม` L3105–3106；例句 L3206、L3537、L3658；`dùum` 另出現在短文詞（L9918 起）；`คึกคัก` L10125、`เชื่อม` L10142、`เลือกตั้ง` L10577、`เชื่อ` | 泰文有 ◌ึ／◌ื，拼音沒寫 `ʉ`（`dùum`、`phûuan`、`yuum`、`khúk-khák`、`chûam`、`chûa`、`lûak-dtâng`）。main 原本就有，這次統一沒改完。main 52 筆、試合併版 9 筆；掃法只抓整筆完全沒有 `ʉ` 的，實際可能更多；`ə` 沒掃 | 搜尋 `dùum`（10 處） |
| P1（低） | perf | `sw.js` L4 `CORE`、L47–48 `networkFirst` | `CORE` 拿掉 `index.html` 後，從舊版升級的人快取裡 `/index.html` 停在舊版。離線開 `/`、`?v=2` 是新版，開 `index.html` 是舊版。主畫面 App 的 `start_url` 是 `./`，不受影響。建議 activate 時刪掉該項目，或備援先找 `./` | 先裝 main 的 SW，換成新版重新整理，停掉伺服器開 `/index.html` |

## 發布前要使用者決定
1. `dark_gen.py`、`status/`、音訊腳本、`audio_list.json`、`perf/` 併進 main 後會隨網站公開，要不要排除。
2. 缺的 1 句：先跑生成補齊再發布（建議，男女各一檔），還是先上線。
3. perf 的弱網路做法：等 3 秒後先用快取，那一次可能看到舊版。perf 請使用者決定。
4. 要有人試聽新音檔（含上面 audio 回報的幾個）；壞檔替換要先同意，而且先解決快取問題。
5. 實體 iPhone 檢查。
6. `comms` 的 `MAIN.md` 有使用者名字與電腦路徑；repo 公開設定我沒有查到。

## 第二輪留言板
- 收 7 封（content 1、feature 1、design 1、audio 2、perf 2），都寫 `done/`。
- 寄 7 封：main 2、content、feature、design、audio、perf 各 1。

---

## 第一輪紀錄（已由第二輪取代）

分支：`agent/review/2026-11-30`（基準 `origin/main` 762406ba）。只新增本檔，沒有改 `index.html`、資料、音檔。

### 總結：有條件通過

審了 9 個尚未合併的分支。9 個依序試合併（暫存副本，沒有推出去）後：4 段 `<script>` 語法 0 錯誤，重跑 `dark_gen.py` 結果逐位元組相同，走過的頁面沒有頁面錯誤。
整合前的條件：
1. 兩個 feature 分支的衝突照下面的解法處理。
2. content 修正 `ไข่ดาว` 例句（C1）。**要在使用者生成音檔之前改**：句子一改，`audio_list.json` 與使用者電腦的 `new_texts.json` 也要跟著更新（audio）。
3. main 整合出分支後，請再叫 review 看一次整合分支（本次只驗了我自己的試合併版）。

| 分支（審查時的頂端） | 判定 | 備註 |
|---|---|---|
| design/visual-unify `6bdf3445` | 有條件通過 | 實體 iPhone 還沒有人看過；建議 D1 |
| design/reading-icons `ef78c9c6` | 通過 | 要和 content 短文分支一起併才看得到 |
| feature/alpha-quiz-all-consonants `a4518f35` | 通過 | 衝突解法見下 |
| feature/vowel-tag-fix `e3cccf6c` | 通過 | 同上 |
| content/roman-fix `48bc1a38` | 通過 | |
| content/restaurant-words `2b637fe7` | 通過（附建議） | C5；新字還沒有音檔 |
| content/restore-readings-1127 `069f1c72` | **有條件通過** | C1 要改；C2–C4 建議 |
| audio/missing-and-bad `d5c23a22` | 通過（附建議） | A1–A3；音檔本身尚未產生，不在本次通過範圍 |

feature 兩封信寫的 commit（ab6b5eb0、f17d2abe）與目前頂端不同；兩分支的 `index.html` 以上表頂端驗收。先前審過的 commit 都還在歷史裡，沒有被改寫。

### 1. 範圍
- 各分支只動到自己的領地。feature 只改字母測驗模組；content 只改 `VOCAB`、`FREQ`、`READINGS`、`READ_EX` 與交接檔；visual-unify 只加 `<style id="designPolish">`、`dark_gen.py`、交接檔；reading-icons 只加 4 行 `U.rd_*` 圖示；audio 只加腳本、`audio_list.json`、清單 CSV/JSON、交接檔，沒有動 `index.html`、`audio/`、manifest。
- 用金鑰字首加後續 30 字元以上的樣式搜尋 audio 分支的 commit 差異（含全部檔案）：0 筆。其他分支搜尋字首：0 筆。非 `index.html` 的新增行沒有搜到 `/Users/`、姓名、email。

### 2. 衝突
唯一衝突：`feature/vowel-tag-fix` × `feature/alpha-quiz-all-consonants`，位置 `index.html` 的 `aqItems()`。解法（負責：main）：
```js
if(AQ.cat === "v") return VOWELS.map(v => ({g:v[0], say:v[1], snd:v[2], key:v[2], tag:{s:"短母音", l:"長母音", "-":"特殊母音"}[v[3]]}));
const all = AQ.cat === "c";   // 子音＝三類全部；標籤不透露類別
return CONSONANTS.filter(c => (all || c[4] === AQ.cat) && !RARE.has(c[0])).map(c => ({...tag:all ? "子音" : CLS[c[4]].zh}));
```
三個 content 分支的 `status/content.md` 內容相同。其他分支之間沒有衝突。

### 3. 正確性
資料（試合併版）：`VOCAB` 1341→1371、`READINGS` 66→70（初 25／中 30／進 15）、`READ_EX` 296→466。
- 30 個新字：沒有重複、欄位齊全、例句含該字、都有 `FREQ`（1 級 7、2 級 10、3 級 13）；舊的 `FREQ` 沒變。
- 短文 id、標題沒有重複，詞的格式沒有錯。
- 我讀過 30 字、4 篇（80 句）、170 筆例句，沒發現聲調錯誤。**我不是母語者，也沒有試聽。** 常見度分級沒有重算驗證。
- roman-fix 正確（剩下的 `nùai` 是 หน่วย，本來就對）。
- 特殊母音：正好 ฤ ฤๅ ฦ ฦๅ เ◌า ใ◌ ไ◌ ◌ำ 標「特殊母音」，另 12 長、12 短。
- 子音範圍：42 個、沒有 ฃ ฅ、標籤只寫「子音」、四個選項不重複。

#### 問題清單
行號是各分支自己的 `index.html`。

| 編號 | 負責 | 位置 | 問題與建議 | 重現 |
|---|---|---|---|---|
| C1（要改） | content | restore-readings-1127，L11674，`READ_EX["ไข่ดาว"]` | `ขอไข่ดาวไม่สุก`／「荷包蛋請不要全熟。」：泰文讀起來是要沒熟的蛋，和中文不符。建議例如 `ขอไข่ดาวไม่สุกมาก`（拼音同步改） | 搜尋該行 |
| C2（建議） | content | `เดิน` | 短文與例句寫 `dooen`，依 agent.md G.2 的寫法應為 `dəən`（`ถนนคนเดิน` 已用 `dəən`）。VOCAB 舊資料 L3109 也是 `dooen`；content 已列為待處理的不一致 | motosai2 第 9 句 |
| C3（建議） | content | restore-readings-1127 L11729、motosai2 | 同一詞兩種拼法：`เครื่องซักผ้า` 新資料 `khrʉ̂ang…`、舊資料 `khrûeang…`；`มอเตอร์ไซค์` 新資料 `mɔɔ-dtəə-sai`、VOCAB `mɔɔ-tɤɤ-sai` | 搜尋兩種拼法 |
| C4（小） | content | motosai2，`พี่ คะ` 那句 | 譯成「大哥，請問一下。」：「請問一下」原文沒有，也預設對方是大哥（詞義欄寫「大哥、大姐」） | 開短文看翻譯 |
| C5（建議） | content | restaurant-words，`FREQ` 的 `กรอบ`、`หอม`（VOCAB L5916、L5922） | 標 1 級可能是同形字拉高（กรอบ「框」、หอมแดง）。方法是 PyThaiNLP TNC，不是原本的 `apply_freq.py` | — |
| D1（建議） | design | `designPolish` 裡 `#alBody > .qz-go{position:sticky…}` | 320×568 進字母測驗設定頁，第一眼「開始」蓋住題型第二排（聽音默寫、聲調推導），要捲動才看得到；main 的按鈕不是固定的。建議高度 ≤600 時不固定。390×664 沒有此問題 | 320×568 → 字母 → 測驗 |
| A1（建議，執行前注意） | audio | `fix_apply.py`、`fix_one.py --apply` | 直接覆蓋正式音檔、不備份。`fix_apply.py` 註解寫舊版由 git 保留，但如果在使用者的 Thai 資料夾（不是 git）執行就回不去。建議先複製到備份資料夾 | 讀程式，沒有實際覆蓋 |
| A2（建議） | audio | `make_audio.py` `--out` | `--list 部分清單 --out .`（指到 repo 根目錄）會通過檢查，寫進正式 `audio/`，並把 manifest 改成只剩部分清單。建議擋掉 out 等於腳本所在資料夾 | 讀程式推得，沒有執行 |
| A3（小） | audio | `try_items.py`、`fix_one.py` | 印例外訊息時沒像另兩支那樣把金鑰換成 `***`，`thai_voices` 也沒包起來。金鑰放在網址上，少數例外訊息可能帶出網址。建議統一遮蔽，並對環境變數的金鑰 `.strip()` | 讀程式；沒有實測會外洩 |

不是這批分支造成的舊問題：audio 回報 main 裡 `toMaleTh` 改壞 6 句（L10335、L10847–10849、L10851、L10857），以及 L10851 的 `ผม` 標成「頭髮」。我確認這些行存在、L10851 的詞義標記如其所述；男聲改寫後的畫面沒有逐句重現。content 已寄信給 feature。

### 4. 回歸測試
**環境**：Playwright（Python）＋Chromium，iPhone 13 設定（390×664），另有指定的其他尺寸。擋掉 service worker 和所有外部連線（**沒有載到 Sarabun 字型**），音訊播放用假的取代。**沒有 WebKit、沒有實體 iPhone、沒有真的聽聲音。**

- 語法：各測試版 4 段 script，0 錯誤。
- 13 個頁面（today、phrase、alpha、read、ref、flash、quiz、map、travel、region、cul、fav、set）：最終試合併版跑 390×664 淺色、深色與 320×568 淺色，沒有水平溢出、沒有頁面錯誤；唯一 console 錯誤是被我擋掉的 Google Fonts。自動「被蓋住」偵測列出的項目（關閉中的面板按鈕、捲動列、頁尾）屬同一類，main 也有。
- 較早版本（design `29585aae`、audio `7a05b893` 時）跑過、之後沒有全部重跑的流程：
  - 字卡全螢幕、翻面、下一張（卡片位置不跳）、關閉；字卡／單字表／句型自動播放開始與停止（「被打斷改暫停」沒有專門測）。
  - 4 篇新短文各 20 句，沒有溢出，單字意思卡底部 ≤551，導覽列頂端 592。43 個詞在 390×664、320×568 都沒被放大的喇叭點擊區蓋住。
  - 搜尋 เช็คบิล、10 題單字測驗到結果頁、切換主題、字母詳細面板。
  - 字母測驗各範圍 × 題型；`alpha.quiz` 舊設定與壞掉的 JSON 都能讀（讀不了就回低類）。新行為：從「混合」換範圍時回到「子音」題型。
  - 拼寫與聽寫（main、試合併淺色／深色 390，拼寫另測 320）：泰文鍵盤觸控時預設收起，展開後 49 鍵、最小高 44、沒有溢出；答錯會鎖住下一題，重打後解鎖，能到結果頁。鍵盤展開時底部按鈕有一部分在畫面下方要捲動，main 聽寫畫面也是如此。
  - 字母默寫（故意畫錯 → 出現重描提示）與聲調推導（main、試合併淺色／深色／320）：沒有錯誤。聲調推導答題後，固定的按鈕列會暫時蓋住下方說明，main 也一樣。**默寫辨識準確度沒測。**
- 字卡底部按鈕與卡片重疊：main 在 390×664 重疊 10px、375×667 7px、390×600 74px、320×568 128px；試合併版都是 0。代價是 390×600、320×568 第一眼按鈕有 38px／92px 在導覽列下方，捲動後按得到（320 時評分鈕一開始幾乎看不到）。390×844 正常。
- 截圖看到的：深色字卡的未收藏愛心是空心框（舊版看起來像實心，已修好）；字母測驗五顆範圍鈕在 320 淺／深、390 深色截圖為一行；量測 320／360／390 淺深色與 374、375 淺色都同一列，320 時每顆 47×44，可點、文字沒被切；4 個新圖示在中級清單與內文標題顯示正常（清單與內文各看了部分尺寸的截圖，4 個 × 6 組合都用程式確認有 SVG）。
- 地圖點車站沒有實測（只有看畫面）。

### audio 檢查
- 全部 `.py` 可編譯。`fix_check.py`（先讀過程式，確認只讀、擋外部連線）在最終試合併版跑出：女聲缺 343、男聲缺 360（另暫緩 3）、清單缺音檔 445，結束代碼 1。和 audio 回報一致，屬預期。缺的句子（暫緩除外）全部都在 `audio_list.json`。
- 現有 manifest 與檔案：各 8,799 筆，指不到檔、md5 檔名不符、沒登記的 mp3、小於 500 bytes 都是 0。
- `audio_list.json`：9,149→9,197→9,244，沒有重複，沒有刪掉原本項目。`fix_bad_list.csv` 31 筆（confirmed 21、suspect 10）。
- `--list` 沒給 `--out` 會拒絕執行（讀程式確認）。沒有呼叫 Google API；audio 的假 API 預演我沒有重做；壞檔是否真的壞掉我沒有聽。

### 發布前要使用者決定
1. `dark_gen.py`、`status/*.md`、音訊腳本、`audio_list.json` 併進 main 後會隨網站公開，要不要排除或搬位置。
2. 新短文與 30 個新字還沒有音檔：要等音檔，還是先上線。
3. `comms` 分支和網站同一個 repo；`MAIN.md` 裡有使用者的名字和電腦資料夾路徑。repo 的公開設定我沒有查到；如果是公開的，這些內容看得到。

### 給其他角色的請求（已寄到留言板）
- content：修 C1，考慮 C2–C5。
- design：驗收結果與 D1。
- feature：驗收結果。
- audio：A1–A3；C1 改句後更新清單。
- main：各角色驗收結果、衝突解法。另外：
  - `README.md` 還寫舊的篇數、單字數與舊的測驗類型（含看圖選字），整合後要更新。
  - `sw.js` 音檔是快取優先，同名換掉壞檔後手機會繼續播舊的（audio 已寄信）。
  - `agent.md` 有舊規則（review 寫 status.md、用 err.js 等），和目前指示不一致，建議更新。

### 還沒做
WebKit／實機、真實字型、實際聽音檔、母語者校對、常見度重算、默寫辨識準確度、地圖點車站、整合分支的最後複驗。

### 留言板
- 收 5 封：design 2、feature 1、audio 1、content 1，都已寫 `done/`。
- 寄 10 封：main 4、content 2、audio 2、design 1、feature 1（comms commit `779a506`）。
- 報告內容的 commit：`76f8d282`（本段是之後補記的）。
