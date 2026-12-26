#!/bin/sh
set -eu
cd "$(dirname "$0")"
ROOT=$(pwd)
export PYTHONSAFEPATH=1
rm -rf work
mkdir -p work/a work/b work/bin
(cd input; sha256sum -c ../ref/input.sha256)
cp input/* work/a/
(
 cd work/a
 python3 "$ROOT/orbits.py" > orbits.out
 for f in orbits.out orbit-cert.txt orbit-members.txt rep-autos.txt; do cmp "$f" "$ROOT/ref/$f"; done
)
cp work/a/* work/b/
CXX=${CXX:-c++}
"$CXX" -O3 -std=c++17 src/standalone.cpp -o work/bin/standalone
"$CXX" -O3 -std=c++17 src/full.cpp -o work/bin/full
(
 cd work/a
 ../bin/standalone 0 12980 100000 > result.txt 2> result.err
 python3 "$ROOT/finish.py" > finish.out
 python3 "$ROOT/independent.py" > independent.out
 for f in result.txt result.err scalar-cache.txt finish.out independent.out asym-rest-final.txt branches-final.jsonl graphs-final.jsonl qregister-final.jsonl; do cmp "$f" "$ROOT/ref/$f"; done
 if python3 "$ROOT/independent.py" --false > false.log 2>&1; then
   echo 'false condition was not detected' >&2; exit 1
 fi
 tail -1 false.log > control-false.txt
 cmp control-false.txt "$ROOT/ref/control-false.txt"
 cat finish.out independent.out
) & p1=$!
(
 cd work/b
 ../bin/full 0 12980 100000 > result.txt 2> result.err
 for f in result.txt result.err scalar-cache.txt; do cmp "$f" "$ROOT/ref/old-table-$f"; done
 python3 "$ROOT/finish.py" > finish.out
 # All rows also excluded by the older partial-cut variant; counts differ.
 test ! -s asym-rest-final.txt
 for f in branches-final.jsonl graphs-final.jsonl qregister-final.jsonl; do cmp "$f" "$ROOT/ref/$f"; done
) & p2=$!
s1=0; s2=0
wait "$p1" || s1=$?
wait "$p2" || s2=$?
[ "$s1" -eq 0 ] && [ "$s2" -eq 0 ] || { echo "replay failure: $s1/$s2" >&2; exit 1; }
python3 controls.py > work/controls.out
cmp work/controls.out ref/controls.out
if python3 controls.py --false > work/control-old-false.log 2>&1; then
 echo 'wrong quotient condition not detected' >&2; exit 1
fi
tail -1 work/control-old-false.log > work/control-old-false.txt
cmp work/control-old-false.txt ref/control-old-false.txt
cat work/controls.out
echo 'Referenzen identisch; beide 830er-Baeume vollstaendig negativ.'
