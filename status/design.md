# design（美感與介面設計）交接

## 2026-11-30

分支：`agent/design/visual-unify`（從 `origin/main` `762406ba` 開；收尾時 fetch／rebase，main 沒有新 commit）
最後一個程式 commit：`5157a563`（這份交接檔是它之後的下一個 commit）

### 做了什麼
1. `dark_gen.py` 收進 repo（原檔在使用者電腦 `Thai/Backup/清理_20261130/先別刪/`，原檔沒動）。
   - ⚠️ **原版不能用**：前面多了 `<style id="fontThai">` 後，它抓錯 `</style>`，讀到空的 CSS，在副本上試跑得到 0 條規則，原深色區塊被移走且多出重複標籤。
   - 已修正；在現在的 `index.html` 上重跑 = 138 條、和原有深色區塊完全相同。
   - 用法：`python3 dark_gen.py`（預設同資料夾 `index.html`，也可傳路徑）。
2. 圓角分三級（卡片 18／控制項 14／小元件 12），分段按鈕高度統一 44，短文難度標籤間距、收藏空白頁中文換行。
3. 底部導覽列、短文意思卡、浮動工具列改得更實；手機版導覽列周圍加漸層淡出。
4. 觸控裝置點擊目標放大到 44px。「女聲／男聲」和短文句子前的小喇叭外觀維持小尺寸，用透明區域擴大可點範圍；核取方塊改為整列標籤可點。
5. 字卡頁：375×667、390×664 時底部按鈕原本壓住卡片約 17–20px，現在不重疊。高度 600 以下改成按鈕排在卡片下面（需捲動），不再蓋在卡片上。
6. 字母測驗「開始」鈕比照單字測驗固定在導覽列上方；寬 320 的字母分頁維持一行。
7. 對比：淺色模式全螢幕字卡張數（原本深字壓深底）、深色模式路線名稱與站名、短文次要文字、中類綠字、BTS Sukhumvit 標籤字色。
8. 按鈕按下回饋（用 `scale`，尊重「減少動態效果」）。
9. 深色模式：未收藏的愛心原本看起來是實心白色，改回空心。

### 改了哪些檔案／區塊
- `index.html`：**只在 `</body>` 前新增一個 `<style id="designPolish">` 區塊**（最後一次主題 commit 後又加了 3 行愛心修正，都在區塊內）。JS、HTML 結構、單字與文字內容、音檔、DARK 區塊都沒改。
- 新增 `dark_gen.py`、`status/design.md`。
- `icon-*.png` 沒改。
- 之後的設計修改請寫在 `designPolish` 裡；`dark_gen.py` 不處理這段，深色值要自己寫。

### 測試結果（雲端無頭 Chromium，Playwright）
- 語法：4 段 `<script>` 用 `new Function` 解析，0 錯誤。
- iPhone 13 設定（390×664），淺色與深色：13 個分頁＋範圍選單、展開單字卡、收藏、字卡全螢幕正反面、短文內文與意思卡、單字測驗作答、字母詳情。沒有 pageerror、沒有水平溢出。
- 另測 320×568、375×667、390×664、390×844、1100×800：字卡、單字表、字母、字母默寫、拼寫題、地區地圖、短文；沒有 pageerror、沒有水平溢出訊息。
- 自寫的對比掃描（只算文字和純色背景，漸層、圖片、SVG 不算）：不合格項目由改前 14 筆（淺深合計）變成 0。
- 尺寸掃描剩下小於 44 的外框：核取方塊（整列標籤可點）、`.rd-say.sm` 與聲音切換（可點範圍已用 ::after 擴大，掃描只量外框）、路線圖 SVG 的車站（34×36，沒改）。掃描只涵蓋上面列出的畫面。
- 看過的截圖：首頁、單字表、字卡、短文、測驗、地圖、我的（收藏／設定）改前改後。改後沒看到字卡重疊；導覽列後面的文字不再干擾標籤；捲到底時最後的內容在導覽列上方。固定的「開始」鈕在捲動途中仍會蓋住它後面的設定內容（設計如此，捲到底可看全）。

### 還沒做／沒驗證
- 沒在實體 iPhone Safari 上看過（毛玻璃、safe area、`:active` 回饋、翻面）。
- 測試時擋掉外部連線，Google Fonts 的 Sarabun 沒載入。
- 沒有逐一測：聲調推導、聽寫、拼寫答錯重打、測驗結果頁、泰文鍵盤展開。
- 景點地圖有圖釘名稱在右緣被切到（改之前就有）；右側縮放鈕放大到 44 後佔的範圍稍大。
- CSS 仍是多層疊加（base／skin／ux／designPolish，很多 `!important`），這次沒有整併。
- 舊待辦「分析字型」「字卡分類方式是否直觀」還沒做。

### 給其他角色的請求
- **發布**：
  - 和 `agent/feature/alpha-quiz-all-consonants`（`5abf9643`）、`agent/feature/vowel-tag-fix`（`7d3a89af`）分別用 `git merge-tree` 試合併，沒有衝突（沒測三者同時合併；整合後請重跑語法與手機測試）。
  - 請不要再跑 Backup 裡的舊版 `dark_gen.py`。
  - `dark_gen.py`、`status/` 在 repo 根目錄，若 Pages 直接發布根目錄就會公開（檔案裡沒有金鑰）。是否保留由發布決定。
  - `agent.md` 附錄 H.1／H.5 可補上 `designPolish` 和 `dark_gen.py` 的位置。
- **功能開發**：有些顏色寫死在 inline style（路線圖圖例與站名 `#6cb33f`、`#00704a`、`#1e56a0`、`#d6001c`、`#c0392b`，中類 `#2e8b4a`）。我暫時用 `[style*="…"]` 選擇器蓋掉，字串一改就失效；有空請改成 class 或 CSS 變數。
- **審核**：請用實機驗收亮／暗色，特別是字卡頁、短文意思卡、聲音切換和句子喇叭好不好點。

## 2026-11-30 11:30（啟用留言板 comms）

- 收信：`sh pending.sh design` 待處理 0 封。
- 寄信：main 2 封（整合 design 分支；`dark_gen.py`、`status/` 是否公開）、feature 1 封（寫死的顏色改 class／CSS 變數）、review 1 封（驗收 design 分支）。上面「給其他角色的請求」以這些信為準。
- 沒有改程式。`origin/main` 仍是 `762406ba`。
- 唯讀試合併（`git merge-tree`，design 對各分支**兩兩**比對，都沒有衝突）：audio/missing-and-bad `bc3a3683`、content/restaurant-words `5a104cd7`、content/restore-readings-1127 `4dea01a3`、content/roman-fix `4225d81c`、feature/alpha-quiz-all-consonants `ab6b5eb0`、feature/vowel-tag-fix `f17d2abe`。全部一起合併沒有測。
- 在別人交接檔看到、但沒有寄信給 design 的事項（這次沒做）：
  - content：4 篇短文缺 SVG 圖示 `U.rd_delivery2`、`U.rd_rent2`、`U.rd_motosai2`、`U.rd_sabai2`（目前顯示 emoji）。這段在 JS 裡，不在目前列給 design 的領地內，等使用者決定。
  - feature：寬 320 時字母測驗「母音」範圍鈕換到第二行；SVG 重複 ID（`aol205` 等）。
- 更正：`agent.md` 附錄 H 由設計維護，補上 `designPolish`、`dark_gen.py` 位置是設計的待辦（上面寫成請發布補，作廢）。這次沒有改使用者電腦上的 `agent.md`。

## 2026-11-30（收信處理：2 封）

design 的交接只寫在 `agent/design/visual-unify` 的這個檔（`reading-icons` 分支不放同名檔，避免合併衝突）。上一節寫的「content 圖示、feature 320 換行沒做」已在這次處理。

1. **feature：寬 320 範圍鈕換行** → `30f47374`。寬 374 以下，字母測驗範圍鈕等分排成一行（`designPolish` 內的 CSS）。
   - 在用完即丟的工作副本裡併入 all-consonants `ab6b5eb0` 測：修改前 320、360 換成兩行；修改後淺色／深色 320、360、375、390 都是一行（320 時每顆 47×44），能點選「母音」，聲調模式 4 顆也是一行，沒有水平溢出與 pageerror。只有 design 分支（4 顆）時淺色四種寬度也正常。
   - 看過截圖：320 淺色改前（母音掉到第二行）、改後淺色與深色（五顆一行）、390 淺色。
   - `dark_gen.py` 重跑無變化，語法 0 錯誤。
2. **content：4 篇短文圖示** → 分支 `agent/design/reading-icons`，`ef78c9c6`（從 main `762406ba` 開）。
   - `index.html` 只加 4 行 `U.rd_delivery2`／`rd_rent2`／`rd_motosai2`／`rd_sabai2`（插在 `U.timer` 前），濾鏡 `aol301`–`aol304`，各只定義一次。
   - 圖形取自舊版 `icon.py`：用 Python 語法樹只讀出字串，沒有執行該腳本；只有 `rect`／`path`／`circle`。`audio_list.json`、README、備份都沒動。使用者電腦上的檔案只讀。
   - 測試：套在 content `069f1c72` ＋ design CSS 的工作副本上（沒 commit），iPhone 13 淺色／深色，4 篇的清單與內文標題都有 SVG，沒有 pageerror，語法 0 錯誤。看過 16 張局部截圖：都顯示；深色下外送車的深色外框不明顯，圖形仍可辨認。
   - 沒測：SVG 重複 ID 在實機 Safari 的影響。
- `reading-icons` `ef78c9c6` 和 visual-unify `30f47374`、content 三條（`069f1c72`、`48bc1a38`、`2b637fe7`）、feature 兩條（`a4518f35`、`e3cccf6c`）、audio `d5c23a22` 兩兩試合併沒有衝突；全部一起沒測。
- 寄信：main 2 封（visual-unify 有新 commit；整合 reading-icons）、review 1 封（補充驗收範圍）。

## 收信處理：review「驗收結果與建議」（2026-11-30）
- 修 D1（commit e8e65433）：`designPolish` 裡字母測驗「開始」的固定定位，改成只在視窗高度 ≥600 時啟用。
- 界線沒有用建議的「≤600 不固定」：量測 360×600、390×600 固定時沒有蓋住題型；取消固定的話，按鈕原位置（top 540）會在導覽列（528）下面。
- 量測 8 個尺寸（320×568、360×600、360×640、375×667、390×600、390×664、390×844、1100×600）× 淺深色：只有 320×568 改變，其餘 14 組數值與修改前相同（含 390×664）。
- 320×568：第一眼四個題型都沒被蓋住（第二排底部 462，導覽列頂 496）；「開始」要捲動才看得到（和 main 一樣），捲到底完整在導覽列上方；四種題型都能 tap 後按開始進入下一畫面，沒有頁面錯誤。看過 320×568 淺／深的前後截圖。
- 語法 4 段 0 錯誤；dark_gen 重跑無差異；與其他 8 個 agent 分支兩兩 merge-tree 無衝突（含新的 perf f5b7906a；feature 兩分支彼此的衝突不在此列）。
- 暫存副本（本分支＋all-consonants a4518f35＋perf f5b7906a，未推送）：版面量測相同，五顆範圍鈕在 320／360／375／390 淺深色都是一行。
- 沒測：WebKit、實體 iPhone、Sarabun 字型（高度剛好在 600 附近的機型，換字型後間距可能略有不同）。

## 疊起來的分支 agent/design/drop-style-selectors（2026-11-30）
= visual-unify（6d123f1d）＋併入 feature/inline-colors（d0f187b6）＋以下 design 修改。因為舊選擇器一定要和 inline-colors 一起才能拿掉，所以另開分支；單併 visual-unify 仍然成立。
- 0b70b3b0：移除 designPolish 裡 9 行 `[style*=…]` 顏色選擇器（回覆 feature 來信）。
- c3152cc4：featureColors 深色的 --cls-h-text 改 #ff8a7a、--cls-l-text 改 #8fb5f0（原 2.5–2.9 → 6.9–7.6）；designPolish 加 .al-demo-t 的顏色（color-mix，深色原 2.8–4.2、淺色中類 3.8 → 兩模式都 ≥5.0）。
- 測試（Playwright＋Chromium，390×664，淺深色）：地圖站點資訊（含 Phaya Thai 與另外幾站）、發音規則、聲調表、子音分頁、ก ข ค 詳細面板，各 47 筆文字顏色；移除選擇器前後完全相同；改深色值後只有深色的高類／低類 8 筆改變，清單內沒有低於 4.5 的。沒有頁面錯誤。看過發音規則、聲調表、ข／ค 詳細、地圖資訊的淺深色截圖（聲調標籤的最後修改只做量測，沒有再截圖檢查）。
- 語法 4 段 0 錯誤；dark_gen 重跑無差異。
- 沒測：WebKit、實機、Sarabun 字型。
- 還沒處理：手寫板「✓ 完成」提示的顏色寫在 JS 的 inline style，不在這次範圍。
