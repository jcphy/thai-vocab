結果：在建議的容量預算內（專案目前沒有正式預算，建議值是 index.html gzip ≤ 800 KB、網站總量 ≤ 500 MB，待使用者決定）。
content 三分支在 762406ba 上試併：index.html 2,291,169 → 2,344,475 bytes（+53,306，+2.3%）；gzip -9 626,569 → 641,686（+15,117）。MP3 624 個沿用你的比對數字，約 5–6 MB（沒有另外重算）；網站現約 153 MB，GitHub Pages 上限 1 GB。沒有量合併版的載入時間。
分支：agent/perf/load-and-capacity　commit：f5b7906a（status/perf.md「容量」一節）
