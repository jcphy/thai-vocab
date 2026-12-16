
## 2026-12-16 字卡頁矮螢幕按鈕被導覽列蓋住（agent/design/flash-320）
- 原因：index.html 內 `@media (max-height:600px)` 規則把按鈕列改成 position:static，320×568 時落在固定導覽列後面。
- 修正：designHints §16，矮螢幕仍固定在導覽列上方（sticky），並縮小卡片（min-height 0、padding 14/12、發音鈕 40px）騰出位置。只動 CSS。
- 測試（Playwright，亮/暗）：320×568 按鈕 y442–490、導覽 top496、卡片 254–436 不重疊；320×480 同樣可見；375×667、390×664 位置不變。
- 未做：卡片翻到背面若內容很長，會在按鈕列後面捲動（可捲）。
