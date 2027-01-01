#!/bin/sh
set -eu
cd "$(dirname "$0")"
export LC_ALL=C PYTHONSAFEPATH=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
sha256sum -c SHA256SUMS
for name in cheaprel cheap_all cheap_no_f2 independent affine3_strong affine3_relax scan; do
    g++ -O3 -std=c++17 "$name.cpp" -o "$tmp/$name"
    if [ "$name" = scan ]; then
        "$tmp/$name" > "$tmp/scan-old.out"
        diff -u scan-old.ref "$tmp/scan-old.out"
        "$tmp/$name" new > "$tmp/scan-new.out"
        diff -u scan-new.ref "$tmp/scan-new.out"
    else
        "$tmp/$name" > "$tmp/$name.out"
        diff -u "$name.ref" "$tmp/$name.out"
        cat "$tmp/$name.out"
    fi
done
python3 summarize.py > "$tmp/summary.out"
diff -u summary.ref "$tmp/summary.out"
cat "$tmp/summary.out"
printf '%s\n' 'All references identical.'
