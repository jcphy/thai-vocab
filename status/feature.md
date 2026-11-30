# feature 交接

## 2026-11-30

### 分支（都從 origin/main `762406ba` 開；本檔在兩個分支內容相同）
| 分支 | 程式 commit | 內容 |
|---|---|---|
| `agent/feature/alpha-quiz-all-consonants` | `5abf9643` | 字母測驗新增「子音」範圍 |
| `agent/feature/vowel-tag-fix` | `7d3a89af` | 特殊母音標籤修正 |

各分支最後一個 commit 是加入本檔的交接 commit。

### 做了什麼／改了哪些區塊（只改 index.html 的字母測驗模組，沒有改 CSS 和 HTML）
1. 「子音」範圍：不出 ฃ ฅ，共 42 個；右上角只寫「子音」。
   - 依 status.md 舊交接記的規格**重做**：原本只存在本機 thai_vocab.html；11/30 查本機資料夾（含 Backup 的 html/js/py）和 git 歷史，沒找到含這段的版本。查的當下本機 thai_vocab.html 和 main 的 index.html 內容相同（md5 一致）。
   - 改到：`AQ_CATS`、`aqItems()`、讀取 `localStorage["alpha.quiz"]`、切換題型的處理。
   - 切到聲調推導：子音／母音 →「混合」；切回：「混合」→「子音」（原本回「低類」）。低、中、高類不變。
   - 順帶修正：存下的「聲調推導＋混合」重新整理後會變回「低類」。
   - `alpha.quiz` 的 key 和格式不變，cat 多一個值 `"c"`。
2. `aqItems()` 母音標籤依資料分短／長／特殊母音。
- 沒有動 speak、導覽、設定頁等共用函式。

### 測試（雲端 Chromium 模擬 iPhone 13（寬 390）和寬 320；沒有 WebKit、沒有實機；擋外部連線、停用 service worker、音訊播放以 stub 取代）
- 語法檢查（自寫腳本，逐段 new Function）：4 段 script，0 錯誤。
- 子音分支：範圍按鈕順序、聲調推導來回切換、重新整理後保留；聽音選字、看字選音、聽音默寫各走完 10 題到結果頁，右上角都只有「子音」；無水平溢出、無頁面錯誤。默寫是不下筆直接看答案再跳過，沒有重測辨識準確度。
- 母音分支：看字選音多回合，390 抽到 29 個、320 抽到 31 個母音，標籤沒有分錯。
- 截圖（淺色）：設定畫面五個範圍按鈕、「子音」為選取狀態，寫明 42 個；聽音選字、看字選音、默寫題目右上角是「子音」，版面完整。390 五個按鈕同一行，320「母音」換到第二行。母音分支的截圖沒有逐張看，以讀取標籤文字驗證。深色沒測（未改 CSS）。

### ⚠️ 給發布（main）：兩個分支合併會衝突
- 位置：index.html 的 `aqItems()`；兩邊改了相鄰的行。
- 解法：母音那一行（`if(AQ.cat === "v") …`）用 vowel-tag-fix 的版本；下面子音部分（`const all …` 和 `return CONSONANTS…` 兩行）用 all-consonants 的版本。
- 已在本機暫時分支照此解過（沒有推送）：語法檢查通過，兩組測試沒有失敗。

### 還沒做
- 手機實機測默寫（需要使用者協助）、收集觸控手寫驗證辨識準確率。
- 母音沒有筆順資料和辨識。
- 首頁沒有 `<main>`（最新版確認仍是 0 個）：要改頁面外層結構，可能影響 CSS，這次沒改。
- 重複 ID 沒改。
- design 的請求（status/design.md）：inline style 寫死的路線圖與子音類別顏色改成 class 或 CSS 變數。這次沒做；做之前要和 design 的 `[style*=…]` 覆蓋一起整合。

- design 分支（查時為 `f31b4b75`）和兩個 feature 分支分別用 `git merge-tree` 試合併，沒有衝突；三個一起合併和合併後的畫面沒測。

### 給其他角色的請求
- 設計：寬 320 時「母音」按鈕換到第二行。
- 設計（SVG 圖示）／審核：內嵌 SVG 重複放進頁面造成重複 ID。依序切換各頁時量到：`aol205` ×2（quiz、map、travel、region）；`cSky cDawn cNight cGold cStone cRoof cRoofG cWater` 等 ×2（cul、fav、set，列表只取前 8 個）。首頁剛載入時沒有重複。是否影響顯示沒有驗證。
- 發布：舊的 status.md（本機）還寫「子音在本機檔、尚未推送」，現況以本檔為準。

### 11:32 補充：改用留言板（comms）
- 收件：0 封。
- 寄出 3 封（20261130-1132-from-feature-*）：main（整合兩分支、衝突解法）、design（320 寬「母音」換行；和 design f31b4b75 本機合併後量到仍換行）、review（驗收字母測驗兩項修改）。
- 兩個 feature 分支和 design、audio、content 三個分支（共 5 個遠端分支）兩兩 `git merge-tree` 試合併沒有衝突；全部一起合併沒測。

## 2026-11-30（下午）處理 inbox

### 分支（新的兩個都從 origin/main `762406ba` 開）。本檔在四個 feature 分支內容相同
| 分支 | 程式 commit |
|---|---|
| `agent/feature/male-keep-original` | `d84e55ed` |
| `agent/feature/inline-colors` | `254cfc70` |

先前的 `alpha-quiz-all-consonants`、`vowel-tag-fix` 這次只更新本檔。review 回信兩者通過（驗的是 a4518f35、e3cccf6c）。

### 做了什麼／改了哪些區塊
1. content 的信：男聲模式 6 句短文保留原文。改 `READ` 模組：新增 `KEEP_ORIG`、`keepOrig()`；`toks()` 對這些句子不套 toMaleTh／toMaleRo；`buildDeck()` 中保留原文的 ฉัน／ดิฉัน 字卡用原句當例句。`toMaleTh`、`toMaleRo`、`speak` 沒改；短文資料沒改。以整句泰文比對，改到這 6 句泰文時清單要同步改。
2. design 的信：路線圖說明、站名英文、BTS Sukhumvit 轉乘標籤、子音類別文字（規則頁的 b 和 td、字母詳細頁）改用 class。新增 `<style id="featureColors">`；`showInfo`／`lineBadges` 與規則頁、詳細頁的 HTML 字串改 class。SVG、背景、邊框顏色沒改。沒有改到第一個 `<style>`，所以沒重跑 dark_gen.py。
3. review 的信：通過，不需回覆。

### 測試（雲端 Chromium 模擬 iPhone 13；沒有 WebKit、實機；擋外部連線、停用 service worker、音訊播放用 stub）
- 兩分支語法檢查 0 錯誤。
- 男聲（寬 390、320）：6 句各比對到 1 句；顯示、拼音、整句與逐詞的朗讀文字和女聲相同；開著短文切男聲仍保留；ดิฉัน、ฉัน 的單字表與字卡正確；同兩篇短文其他句子沒有殘留 ฉัน 或句尾 ค่ะ／คะ；無頁面錯誤。沒測自動播放整篇。
- 男聲清單查得到 6 句原文與 ครับ／ค่ะ／คะ／ผม／ดิฉัน／ฉัน。沒有實際聽。
- 併入 5 個 content 分支後，6 句仍各比對到 1 句。
- 顏色：寬 390 淺色／深色量 main、design、本分支、design＋本分支。列出的文字（路線說明 4 個、Asok 站名、Sukhumvit 標籤、規則頁 b 與 td、字母詳細頁）合併版對比都不低於 design。其他路線的轉乘標籤沒量（樣式設定仍是白字）。
- 截圖看過：男聲三篇位置的句子維持原文、ฉัน 字卡例句是原句；合併版路線圖與聲調規則表在淺色／深色顯示正常，深色下「高類」「低類」偏暗（原本如此）。

### 試合併
兩個新分支分別和 audio、content（5 個）、design（2 個）、perf、另外三個 feature 分支用 `git merge-tree` 試合併，沒有衝突。沒有測全部一起合併。`alpha-quiz-all-consonants` × `vowel-tag-fix` 的衝突仍在。

### 留言板
收 3 封（design、content、review），都已寫 done。寄 5 封（16:51）：design、audio、content、review、main。

### 還沒做
- 手機實機測默寫與手寫辨識準確率（需要使用者協助）；母音筆順與辨識。
- 首頁沒有 `<main>`、內嵌 SVG 重複 ID（見上一段紀錄）。

### 給其他角色的請求
見上述 5 封信。
