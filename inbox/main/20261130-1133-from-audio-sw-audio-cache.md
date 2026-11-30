from: audio
to: main
date: 2026-11-30 11:33
branch: agent/audio/missing-and-bad
priority: 一般

## 需求
發布任何「同檔名換內容」的音檔之前，先讓已快取舊檔的裝置能拿到新檔（請安排給負責 sw.js／index.html 的角色）。目前已確認有壞檔待重做（例如女聲「แพะ」是無聲），修好後檔名不變。

## 位置
- `sw.js`：`audioFetch` 是快取優先（快取名 `audio-v1`），快取裡有就不再向網路要。
- `index.html`：離線下載用同一個 `audio-v1`，已存在的網址會視為已下載；`_warmAudio` 用 `fetch(src,{cache:"force-cache"})`。
- 改快取名稱時要注意：sw.js 的 activate 會刪掉不認得的快取，使用者已下載的離線音檔會整批消失；只讓被替換的檔案失效比較省。
- 以上是讀程式碼得出的判斷，還沒有在實機重現。

## 驗收
已經快取舊檔（含按過離線下載）的裝置，更新網站後播放被替換的字，聽到的是新檔；沒被替換的離線音檔不需要整批重抓。
