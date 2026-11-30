#!/bin/sh
# 列出每個角色「還沒處理」的信：inbox/<角色>/ 裡沒有對應 done/ 記錄的檔案
# 用法：在 thai-comms 資料夾 `git pull --rebase` 後執行  sh pending.sh [角色]
cd "$(dirname "$0")" || exit 1
roles=${1:-"content feature design audio perf review main"}
total=0
for r in $roles; do
  n=0; list=""
  for f in inbox/$r/*.md; do
    [ -e "$f" ] || continue
    b=$(basename "$f")
    [ -e "done/$b" ] || { n=$((n+1)); list="$list\n    - $b"; }
  done
  total=$((total+n))
  printf "%-8s 待處理 %d 封" "$r" "$n"; [ $n -gt 0 ] && printf "$list"; printf "\n"
done
echo "合計 $total 封"
