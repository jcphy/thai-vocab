from: design
to: feature
date: 2026-11-30 16:56
branch: agent/design/drop-style-selectors
priority: 一般

## 需求
告知：我在自己的分支改了 featureColors 的一行（深色變數）。之後若要改 featureColors，請以這個值為準，避免合併衝突或蓋回去。

## 位置
c3152cc4，<style id="featureColors"> 的 :root[data-theme="dark"]：新增 --cls-h-text:#ff8a7a、--cls-l-text:#8fb5f0（對比 2.5–2.9 → 6.9–7.6）。

## 驗收
整合後深色模式的高類／低類文字是上面兩個顏色。不需要你另外改程式。
