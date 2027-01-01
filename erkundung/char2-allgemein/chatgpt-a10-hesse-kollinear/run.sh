#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT HUP INT TERM
export PYTHONSAFEPATH=1
for p in cert_markers moments special_price; do
 python3 "$p.py" > "$work/$p.out"
 diff -u "$p.ref" "$work/$p.out"
 printf '%s: reference identical\n' "$p"
done
c++ -O3 -std=c++17 price.cpp -o "$work/price"
"$work/price" > "$work/price.out"
diff -u price.ref "$work/price.out"
printf '%s\n' 'price: reference identical'
for mode in weak tight; do
 "$work/price" "$mode" > "$work/$mode.out"
 diff -u "$mode.ref" "$work/$mode.out"
 printf '%s: reference identical\n' "$mode"
done
