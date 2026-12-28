#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' 0 HUP INT TERM
python3 check.py > "$tmp/main.txt"
python3 non_direct.py > "$tmp/outer.txt"
python3 inner_loss.py > "$tmp/inner.txt"
for f in main outer inner; do
    diff -u "ref/$f.txt" "$tmp/$f.txt"
    cat "$tmp/$f.txt"
done
printf '%s\n' 'Referenzvergleich: alle identisch'
