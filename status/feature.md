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
