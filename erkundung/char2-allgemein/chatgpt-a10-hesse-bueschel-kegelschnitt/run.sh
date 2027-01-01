#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT HUP INT TERM
export PYTHONSAFEPATH=1
for p in b3 cap5 conic_moments conic_six two_lines active_check; do
 python3 "$p.py" > "$work/$p.out"
 diff -u "$p.ref" "$work/$p.out"
 printf '%s: reference identical\n' "$p"
done
c++ -O3 -std=c++17 marks5.cpp -o "$work/marks5"
"$work/marks5" > "$work/marks5.out"
diff -u marks5.ref "$work/marks5.out"
printf '%s\n' 'marks5: reference identical'
"$work/marks5" base > "$work/base.out"
diff -u marks5_base.ref "$work/base.out"
printf '%s\n' 'marks5_base: reference identical'
