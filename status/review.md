# review（審核）交接 — 2026-11-30

分支：`agent/review/2026-11-30`（基準 `origin/main` 762406ba）。只新增本檔，沒有改 `index.html`、資料、音檔。

## 總結：有條件通過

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

## 1. 範圍
- 各分支只動到自己的領地。feature 只改字母測驗模組；content 只改 `VOCAB`、`FREQ`、`READINGS`、`READ_EX` 與交接檔；visual-unify 只加 `<style id="designPolish">`、`dark_gen.py`、交接檔；reading-icons 只加 4 行 `U.rd_*` 圖示；audio 只加腳本、`audio_list.json`、清單 CSV/JSON、交接檔，沒有動 `index.html`、`audio/`、manifest。
- 用金鑰字首加後續 30 字元以上的樣式搜尋 audio 分支的 commit 差異（含全部檔案）：0 筆。其他分支搜尋字首：0 筆。非 `index.html` 的新增行沒有搜到 `/Users/`、姓名、email。

## 2. 衝突
唯一衝突：`feature/vowel-tag-fix` × `feature/alpha-quiz-all-consonants`，位置 `index.html` 的 `aqItems()`。解法（負責：main）：
```js
if(AQ.cat === "v") return VOWELS.map(v => ({g:v[0], say:v[1], snd:v[2], key:v[2], tag:{s:"短母音", l:"長母音", "-":"特殊母音"}[v[3]]}));
const all = AQ.cat === "c";   // 子音＝三類全部；標籤不透露類別
return CONSONANTS.filter(c => (all || c[4] === AQ.cat) && !RARE.has(c[0])).map(c => ({...tag:all ? "子音" : CLS[c[4]].zh}));
```
三個 content 分支的 `status/content.md` 內容相同。其他分支之間沒有衝突。

## 3. 正確性
資料（試合併版）：`VOCAB` 1341→1371、`READINGS` 66→70（初 25／中 30／進 15）、`READ_EX` 296→466。
- 30 個新字：沒有重複、欄位齊全、例句含該字、都有 `FREQ`（1 級 7、2 級 10、3 級 13）；舊的 `FREQ` 沒變。
- 短文 id、標題沒有重複，詞的格式沒有錯。
- 我讀過 30 字、4 篇（80 句）、170 筆例句，沒發現聲調錯誤。**我不是母語者，也沒有試聽。** 常見度分級沒有重算驗證。
- roman-fix 正確（剩下的 `nùai` 是 หน่วย，本來就對）。
- 特殊母音：正好 ฤ ฤๅ ฦ ฦๅ เ◌า ใ◌ ไ◌ ◌ำ 標「特殊母音」，另 12 長、12 短。
- 子音範圍：42 個、沒有 ฃ ฅ、標籤只寫「子音」、四個選項不重複。

### 問題清單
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

## 4. 回歸測試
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

## audio 檢查
- 全部 `.py` 可編譯。`fix_check.py`（先讀過程式，確認只讀、擋外部連線）在最終試合併版跑出：女聲缺 343、男聲缺 360（另暫緩 3）、清單缺音檔 445，結束代碼 1。和 audio 回報一致，屬預期。缺的句子（暫緩除外）全部都在 `audio_list.json`。
- 現有 manifest 與檔案：各 8,799 筆，指不到檔、md5 檔名不符、沒登記的 mp3、小於 500 bytes 都是 0。
- `audio_list.json`：9,149→9,197→9,244，沒有重複，沒有刪掉原本項目。`fix_bad_list.csv` 31 筆（confirmed 21、suspect 10）。
- `--list` 沒給 `--out` 會拒絕執行（讀程式確認）。沒有呼叫 Google API；audio 的假 API 預演我沒有重做；壞檔是否真的壞掉我沒有聽。

## 發布前要使用者決定
1. `dark_gen.py`、`status/*.md`、音訊腳本、`audio_list.json` 併進 main 後會隨網站公開，要不要排除或搬位置。
2. 新短文與 30 個新字還沒有音檔：要等音檔，還是先上線。
3. `comms` 分支和網站同一個 repo；`MAIN.md` 裡有使用者的名字和電腦資料夾路徑。repo 的公開設定我沒有查到；如果是公開的，這些內容看得到。

## 給其他角色的請求（已寄到留言板）
- content：修 C1，考慮 C2–C5。
- design：驗收結果與 D1。
- feature：驗收結果。
- audio：A1–A3；C1 改句後更新清單。
- main：各角色驗收結果、衝突解法。另外：
  - `README.md` 還寫舊的篇數、單字數與舊的測驗類型（含看圖選字），整合後要更新。
  - `sw.js` 音檔是快取優先，同名換掉壞檔後手機會繼續播舊的（audio 已寄信）。
  - `agent.md` 有舊規則（review 寫 status.md、用 err.js 等），和目前指示不一致，建議更新。

## 還沒做
WebKit／實機、真實字型、實際聽音檔、母語者校對、常見度重算、默寫辨識準確度、地圖點車站、整合分支的最後複驗。

## 留言板
- 收 5 封：design 2、feature 1、audio 1、content 1，都已寫 `done/`。
- 寄 10 封：main 4、content 2、audio 2、design 1、feature 1（comms commit `779a506`）。
- 報告內容的 commit：`76f8d282`（本段是之後補記的）。
