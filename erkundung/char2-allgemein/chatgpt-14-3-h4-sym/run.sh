#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c ref/input.sha256 >/dev/null
mkdir -p work
cp input/* work/
g++ -std=c++17 -O3 src/actualimage.cpp -o work/image
g++ -std=c++17 -O3 src/main.cpp -o work/main
cd work
PYTHONSAFEPATH=1 python3 ../prep.py >prep.out
./image >actualimage.txt 2>image.err
PYTHONSAFEPATH=1 python3 ../controls.py >controls.out
if PYTHONSAFEPATH=1 python3 ../controls.py --false >control-false.out 2>control-false.err; then
  echo 'negative control unexpectedly passed' >&2; exit 1
fi
tail -n 1 control-false.err >control-false.txt
./main 9 9 0 17284 300000 >nine.txt 2>nine.err
(./main 11 13 0 17284 300000 >eight.txt 2>eight.err && ./main 14 14 0 17284 300000 >fourteen.txt 2>fourteen.err && ./main 14 14 12199 12200 100000 old >tail.txt 2>tail.err) & p=$!
(./main 6 8 0 17284 100000 >six-eight.txt 2>six-eight.err && ./main 0 5 0 17284 500000 >seven.txt 2>seven.err) & q=$!
wait "$p"
wait "$q"
PYTHONSAFEPATH=1 python3 ../finish.py >finish.out
for f in prep.out controls.out control-false.txt nine.txt eight.txt fourteen.txt tail.txt six-eight.txt seven.txt finish.out branches-after-sym.jsonl graphs-after-sym.jsonl qregister-after-sym.jsonl; do
 cmp "$f" "../ref/$f"
done
cat finish.out
echo 'reference comparison OK'
