#!/bin/sh
set -eu
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' 0 1 2 15
cp -R "$HERE/src" "$HERE/input" "$TMP/"
mkdir "$TMP/work"
cd "$TMP"
export PYTHONSAFEPATH=1
export PYTHONHASHSEED=0
sha256sum -c "$HERE/ref/input.sha256"
CXX=${CXX:-c++}
compile() { "$CXX" -O3 -std=c++17 "src/$1.cpp" -o "work/$1"; }
# POSIX wrapper, avoid nonportable argument slicing.
python3 src/prep.py
compile scalar; compile single; compile relorient
work/scalar <work/scalar.in >work/scalar.out
work/single <work/scalar.in >work/single.out
work/relorient 9 >work/rel9.out 2>work/pat9.txt
work/relorient 10 >work/rel10.out 2>work/pat10.txt
python3 src/control.py >work/control.out
head -n 1 work/scalar.in | work/scalar false >work/false-scalar.out
rc=0
python3 src/control.py --false >work/false-control.out || rc=$?
test "$rc" -eq 1
python3 src/slot.py
python3 src/priceprep.py
compile price
work/price 0 <work/price.in >work/price-fast.out
python3 src/controls2.py prepare
work/price 0 <work/control-price.in >work/control-price.out
work/price 0 false <work/control-price.in >work/control-price-nod.out
python3 src/controls2.py price >work/control2.out
python3 src/pick.py
work/price 3000 <work/joint-0.in >work/joint-0.out & p=$!
work/price 3000 <work/joint-1.in >work/joint-1.out & q=$!
wait "$p"
wait "$q"
cat work/joint-0.out work/joint-1.out | sort -n >work/joint.out
python3 src/summarize.py 1 >work/summary1.out
python3 src/quot.py >work/quot.out
python3 src/rep.py
python3 src/refineprep.py
compile refine
work/refine 5000 <work/refine.in >work/refine.out
python3 src/summarize.py 2 >work/summary2.out
python3 src/rawprep.py
compile raw
work/raw 8000 <work/raw.in >work/raw.out
python3 src/summarize.py 3 >work/summary3.out
python3 src/planespilot.py >work/planepilot.out
cp work/plane-rest.jsonl work/plane-pilot1.jsonl
python3 src/fixedprep.py
compile fixed
work/fixed 20000 <work/fixed.in >work/fixed.out
python3 src/controls2.py fixed >work/fixed-control.out
compile fixedexact
work/fixedexact 200 <work/fixedexact.in >work/fixedexact-diagnostic.out
for f in scalar.out single.out rel9.out rel10.out pat9.txt pat10.txt slot-rest.jsonl price-fast.out joint.out quot-rest.jsonl quot.out summary1.out summary2.out summary3.out refine.out raw.out rest.jsonl rest-branches.jsonl raw-reps.jsonl rep-map.jsonl refine-reps.jsonl control.out false-control.out false-scalar.out control-price.out control-price-nod.out control2.out planepilot.out plane-pilot1.jsonl fixed.out fixed-map.jsonl fixed-control.out fixedexact-diagnostic.out; do
 cmp "work/$f" "$HERE/ref/$f"
done
(cd work && sha256sum -c "$HERE/ref/generated.sha256")
cat work/summary1.out work/summary2.out work/summary3.out work/planepilot.out work/fixed-control.out work/fixedexact-diagnostic.out
printf '%s\n' 'Referenzvergleich: identisch'
