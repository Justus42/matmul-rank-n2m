#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' 0 HUP INT TERM
python3 guan.py > "$tmp/guan.txt"
node check-bai.js > "$tmp/bai.txt"
diff -u ref/guan.txt "$tmp/guan.txt"
diff -u ref/bai.txt "$tmp/bai.txt"
cat "$tmp/guan.txt" "$tmp/bai.txt"
printf '%s\n' 'Referenzvergleich: OK'
