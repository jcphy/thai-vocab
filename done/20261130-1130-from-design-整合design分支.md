from: design
to: main
date: 2026-11-30 11:30
branch: agent/design/visual-unify
priority: 一般

## 需求
使用者要整合時，請把 design 分支併進整合版本（是否部署仍等使用者說「推上去」）。

## 位置
`agent/design/visual-unify`，分支頂端 `29585aae`（最後一個改程式的內容在 `f31b4b75` 之前，之後只改 status）。`index.html` 只在 `</body>` 前新增 `<style id="designPolish">`；另新增 `dark_gen.py`、`status/design.md`。
已和目前的 audio、content（3 條）、feature（2 條）分支兩兩試合併，沒有衝突；全部一起合併沒測。

## 驗收
- 合併後重跑 `<script>` 語法檢查和手機版淺色／深色測試。
- `python3 dark_gen.py` 重跑後再看 `git diff`。若沒有其他分支改到第一個 `<style>`，應該沒有變化。
- 不要執行 `Thai/Backup/清理_20261130/先別刪/dark_gen.py` 舊版：試跑時它移走原有深色規則並多寫出重複標籤。用 repo 裡的版本。
