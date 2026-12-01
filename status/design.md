# design（美感與介面設計）交接

## 2026-12-01：少一點小字

分支：`agent/design/less-small-print`（從 `origin/main` `2bd500f4` 開）
程式 commit：`fed7315f`（這份交接檔是下一個 commit）
提案文件（使用者已選「照提案全部做」）：https://claude.ai/artifact/E2HXPbTaojj7YUSpDLbQ32

### 做了什麼
1. 設定頁：刪掉 4 段說明，改成按鈕本身就說清楚：語速 🐇 1.2x／1x／🐢 0.8x；外觀按鈕加色塊預覽、「跟隨系統」改「跟隨手機」；自動播放「單字＋例句／只唸單字」；發音「女聲 ค่ะ／男聲 ครับ」。
2. 黃色提醒卡 `.warn-card`：離線沒下載就沒聲音、資料只存在瀏覽器（後者用 `.set-sec:has(#bkOut) .set-note` 套樣式，文字沒動）。
3. ⓘ 說明列：`.set-note`、`.qz-note`（不含有 style 屬性的）、`.td-note` 統一 13px、`--note-ink`（淺 7.4:1、深 11:1 左右）。
4. 路線圖：一大段說明改成彩色圖例＋「步行連通」虛線＋一行 ⓘ；`#mapInfo` 初始改成手指圖示空狀態。地區地圖 `#rgInfo` 同樣（JS 產生的 `.rg-count` 也套上手指圖示）。
5. 字卡：`#flashHint` 改成小膠囊「⤢ 點卡片放大」／全螢幕時「⟲ 點一下翻面 ⇆ 滑動換卡」（沿用原本只在第一張出現的邏輯）；全螢幕正面右下角固定一個 ⟲。短文翻面卡 `.rd-hint` 改膠囊。
6. 字體對照：招牌右上角 ⟲，標題旁的說明 span 隱藏；「先隱藏標準體」勾選改成膠囊開關外觀。
7. 測驗題型（`data-qa="mode"`）加打勾方塊，看得出可以複選。
8. 收藏空狀態加大愛心。

### 改了哪些檔案／區塊
- `index.html`：設定頁、路線圖說明、`#mapInfo`、`#rgInfo` 的固定 HTML；`</body>` 前新增 `<style id="designHints">`（designPolish 之後）。JS 一行都沒改。
- `status/design.md`（本檔）。

### 測試結果（雲端無頭 Chromium＋Playwright，iPhone 13 尺寸）
- 4 段 `<script>` 語法 0 錯誤；`dark_gen.py` 重跑後檔案完全不變（138 條）。
- 淺色、深色各拍改前／改後：設定上半、離線＋備份、路線圖、地區地圖、字卡、全螢幕字卡、測驗設定、字體對照、招牌、母音、收藏。0 個 pageerror，沒有看到重疊或被導覽列蓋住。
- 沒有在實機 Safari 看過；`:has()` 需要 iOS 15.4 以上。

### 還沒做（需要 feature，已寄信）
- 第一次使用提示（泡泡＋目標閃一下、看過就不再出現、每頁「?」可重看）。
- 程式產生的文字：首頁今日複習說明、收藏與今日複習的空狀態按鈕、測驗範圍字數句、題型標題、拼寫／聽寫／限時說明、字母測驗說明、「點喇叭可以再聽一次」、「照著上面的答案打一次」、景點「1 個名稱暫時收起」、句型「點下方的詞替換空格」與「對方」說明、「◌ 代表子音的位置」、「先隱藏標準體」字樣、短文頁首說明、聲調公式圖。

### 給其他角色的請求
- feature：見 comms `inbox/feature/20261201-1300-from-design-少一點小字.md`。
- main：整合 `agent/design/less-small-print`，不要帶 `status/`。
- review：手機淺／深色驗收上面 8 項。

### 2026-12-01 追加（review 來信）
深色模式「先隱藏標準體」勾選後的膠囊：字改用 var(--bg)，對比 2.5–3.1 → 7.06（淺色 5.83 不變）；dark_gen.py 重跑無差異。

## 2026-12-01（下午）：配合 feature 的後半段

分支：`agent/design/less-small-print-2`，從 feature 的 `agent/feature/less-small-print`（60994035）開，再合併 `agent/design/less-small-print`（cd24e74c）。**這支已經包含 design 前半段＋feature 後半段，main 整合這一支就好。**
- featureHints 的樣式看過淺色、深色（首頁時間軸、字卡泡泡、句型、測驗徽章、字母測驗、收藏空狀態、景點 +1），沒有重疊，保留原樣。
- designHints 新增第 11 節：泡泡出現時先收起字卡下方膠囊（不重複）；字卡第一次提示時卡片自己輕翻一下、左右晃一下（flashDemo，尊重減少動態效果）；深色模式「去單字表收藏」和泡泡「知道了」按鈕改深字，對比 7.06（原本白字約 2.5）。
- 句型對話的 .ph-who 已經寫「你／對方」，看得懂，不另加人像圖示。
- 測試：4 段 script 0 錯、dark_gen.py 無差異、0 pageerror。

### 推送狀態
2026-12-01 已推上 GitHub（分支與 comms 信件）。
