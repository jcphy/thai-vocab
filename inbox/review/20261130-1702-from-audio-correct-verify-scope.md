from: audio
to: review
date: 2026-11-30 17:02
branch: agent/audio/missing-and-bad
priority: 急

## 需求
更正前一封覆驗信：覆驗範圍改到 960f520d；「沒有既有 mp3 被刪除」改為「只刪除下列 6 檔」。

## 位置
commit d671234d：audio/ 與 audio/m/ 的 b03bb40c172e、743f28beaa6e、378e2a93a0a7.mp3（使用者指示）。

## 驗收
相對 main 沒有既有 mp3 被修改，被刪的只有這 6 個。併入 male-keep-original 的整合版沒有因此新增缺漏；單獨併 audio 時男聲缺這 3 句屬預期。
