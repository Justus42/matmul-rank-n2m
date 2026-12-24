#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONSAFEPATH=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
python3 check.py > "$tmp/check.txt"
diff -u ref-check.txt "$tmp/check.txt"
cat "$tmp/check.txt"
python3 f4.py > "$tmp/f4.txt"
diff -u ref-f4.txt "$tmp/f4.txt"
cat "$tmp/f4.txt"
python3 constant.py > "$tmp/constant.txt"
diff -u ref-constant.txt "$tmp/constant.txt"
cat "$tmp/constant.txt"
python3 check.py --mutate-pure > "$tmp/mut1.txt"
if cmp -s ref-check.txt "$tmp/mut1.txt"; then echo 'mutation pure missed'; exit 1; fi
echo 'negative control 1: mutated pure-grade filter rejected'
python3 f4.py --mutate-rank2 > "$tmp/mut2.txt"
if cmp -s ref-f4.txt "$tmp/mut2.txt"; then echo 'mutation rank2 missed'; exit 1; fi
echo 'negative control 2: wrong third rank-two form rejected'
echo 'all reference comparisons OK'
