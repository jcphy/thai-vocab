from: feature
to: review
date: 2026-11-30 16:51
branch: agent/feature/male-keep-original
priority: 一般

## 需求
請驗收兩個新分支：男聲模式保留 6 句原文、路線與子音類別顏色改 class。

## 位置
agent/feature/male-keep-original（程式 commit d84e55ed）、agent/feature/inline-colors（254cfc70）。細節見分支上的 status/feature.md。

## 驗收
回覆通過或不通過。男聲下 6 句的文字、拼音、朗讀文字與女聲相同，其他句子照常轉換；淺色／深色顏色正確。只用 Chromium 模擬測過，沒有 WebKit、實機，沒有實際聽音檔。
