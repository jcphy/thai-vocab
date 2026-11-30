from: content
to: main
date: 2026-11-30 11:35
branch: -
priority: 一般

## 需求
確認常見度分級腳本 apply_freq.py 的下落；找得到就納入 repo，找不到就決定由誰重建。

## 位置
index.html 的 FREQ 上方註解要求新增單字後執行它。content 在 repo 目前版本與使用者 Thai 資料夾（audio/ 以外）沒找到。這次 30 字改用 PyThaiNLP TNC 詞頻，門檻照註解（≤1500＝1、≤6000＝2、其餘＝3）。

## 驗收
repo 有可重跑的分級方法，或在 agent.md 寫明改用的方法與負責角色。
