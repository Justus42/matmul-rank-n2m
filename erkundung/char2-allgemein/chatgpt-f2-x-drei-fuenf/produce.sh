#!/bin/sh
set -eu
cd "$(dirname "$0")"
out=$1
mkdir -p "$out"
out=$(cd "$out" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' 0 HUP INT TERM
unset PYTHONSAFEPATH PYTHONPATH
export LC_ALL=C
g++ -O3 -std=c++17 fano.cpp -o "$tmp/fano"
g++ -O3 -std=c++17 support.cpp -o "$tmp/support"
python3 -B independent.py > "$out/independent.txt"
python3 -B keil_full.py > "$out/masks.txt"
# The normal tests are complete for each indicated high D_N threshold.
for spec in '5 5' '4 9' '4 10' '3 11' '3 12' '2 13' '2 14' '1 15'; do
 set -- $spec
 python3 -B joint.py joint-signatures "$1" "$2" > "$out/normal-cap$2.txt"
done
python3 -B joint.py loose 7 5 > "$out/counter-normal.txt"
"$tmp/fano" 3 12 7 total=12 list=100000 > "$tmp/r1"
grep -E '^(W=|H |scalarpass=|S total=|L total=)' "$tmp/r1" > "$out/fano-r1.txt"
"$tmp/support" 3 12 1 12 < "$tmp/r1" > "$out/r1-k1.txt"
"$tmp/support" 3 10 1 < "$tmp/r1" > "$out/r1-cap10.txt"
"$tmp/support" 3 10 0 < "$tmp/r1" > "$out/counter-k4.txt"
for spec in '6 5' '7 6' '8 7' '9 6'; do
 set -- $spec
 "$tmp/fano" 15 "$1" 7 "total=$2" list=100000 > "$tmp/r2-$1"
 grep -E '^(W=|H |scalarpass=|S total=|L total=)' "$tmp/r2-$1" > "$out/fano-r2-$1.txt"
done
"$tmp/support" 15 6 1 -1 2 4 < "$tmp/r2-6" > "$out/r2-six.txt"
"$tmp/support" 15 7 1 -1 1 < "$tmp/r2-7" > "$out/r2-seven-t1.txt"
"$tmp/support" 15 7 1 -1 2 4 < "$tmp/r2-7" > "$out/r2-seven-loss4.txt"
"$tmp/support" 15 7 1 -1 2 5 "$out/normal-cap10.txt" < "$tmp/r2-7" > "$out/r2-seven-eq.txt"
# t=1 at kappa=8 actually costs <=5; using <=7 only makes test stronger
# if necessary use the tighter universal budget here.
"$tmp/fano" 15 8 7 total=6 list=100000 > "$tmp/r2-8-t1"
"$tmp/support" 15 8 1 -1 1 7 < "$tmp/r2-8-t1" > "$out/r2-eight-t1.txt"
"$tmp/support" 15 8 1 -1 2 5 < "$tmp/r2-8" > "$out/r2-eight-t2.txt"
"$tmp/support" 15 9 1 -1 1 7 < "$tmp/r2-9" > "$out/r2-nine-t1.txt"
