#!/bin/sh
set -eu
cd "$(dirname "$0")"
ROOT=$(pwd)
export PYTHONSAFEPATH=1
rm -rf work
mkdir -p work/bin work/common work/asym work/static work/deep work/seven work/sevenAll work/assemble
CXX=${CXX:-c++}
compile() { "$CXX" -O3 -std=c++17 "$ROOT/src/$1" -o "$ROOT/work/bin/$2"; }
for p in common asym static deep seven sevenAll assemble; do cp input/* "work/$p/"; done
compile deep/actualimage.cpp actualimage
(cd work/common; ../bin/actualimage > actualimage.txt 2> actualimage.err)
for p in deep seven sevenAll; do cp work/common/actualimage.txt "work/$p/"; done
# Independent jobs: at most two single-process computations at any time.
(
 compile deep/symfilter.cpp deep
 cd work/deep
 ../bin/deep 11 14 < coeff.txt > symB.out 2> deep.err
 grep -E '^NEW|^profile ' deep.err > deep-summary.txt
 cmp symB.out "$ROOT/ref/symB.out"
 cmp deep-summary.txt "$ROOT/ref/deep-summary.txt"
) & p1=$!
(
 compile asym0/rankonly.cpp rankonly
 compile asym0/direct.cpp direct
 compile witness/witness.cpp witness
 compile model/model.cpp model
 cd work/asym
 ../bin/rankonly 0 10000 20000 > rankonly.out 2> rankonly.err
 cmp rankonly.out "$ROOT/ref/rankonly.out"; cmp rankonly.err "$ROOT/ref/rankonly.err"
 ../bin/direct 0 12980 5000 > direct.out 2> direct.err
 cmp direct.out "$ROOT/ref/direct.out"; cmp direct.err "$ROOT/ref/direct.err"
 cp direct.out direction-rest.txt
 ../bin/witness 0 12980 5000 > witness.out 2> witness.err
 cmp witness.out "$ROOT/ref/witness.out"; cmp witness.err "$ROOT/ref/witness.err"
 cmp slot-witnesses.txt "$ROOT/ref/slot-witnesses.txt"
 python3 "$ROOT/witnesscheck.py" > witnesscheck.out
 cmp witnesscheck.out "$ROOT/ref/witnesscheck.out"
 ../bin/model 0 12980 5000 > model2.out 2> model2.err
 cmp model2.out "$ROOT/ref/model2.out"; cmp model2.err "$ROOT/ref/model2.err"
 cd "$ROOT"
 compile static/symfilter.cpp static
 cd work/static
 ../bin/static 0 14 < coeff.txt > static.out 2> static.err
 grep -E '^STATIC|^NEW|^profile ' static.err > static-summary.txt
 cmp static.out "$ROOT/ref/static.out"; cmp static-summary.txt "$ROOT/ref/static-summary.txt"
 cmp symcounts.txt "$ROOT/input/symcounts.txt"
 cd "$ROOT"
 compile seven/seven3.cpp seven3
 cd work/seven
 python3 "$ROOT/seveninput.py" > seven-scalar.in
 ../bin/seven3 > seven3.out 2> seven3.err
 cmp seven3.out "$ROOT/ref/seven3.out"; cmp seven3.err "$ROOT/ref/seven3.err"
 cd "$ROOT"
 compile sevenAll/seven.cpp sevenAll
 cd work/sevenAll
 python3 "$ROOT/seveninput.py" > seven-scalar.in
 ../bin/sevenAll > sevenAll.out 2> sevenAll.err
 cmp sevenAll.out "$ROOT/ref/sevenAll.out"; cmp sevenAll.err "$ROOT/ref/sevenAll.err"
 cmp leaf-models.txt "$ROOT/ref/leaf-models.txt"
 python3 "$ROOT/sevenorbits.py" > sevenorbits.out
 cmp sevenorbits.out "$ROOT/ref/sevenorbits.out"; cmp orbit-models.txt "$ROOT/ref/orbit-models.txt"
 python3 "$ROOT/sevenrawall.py" > sevenrawall.out
 cmp sevenrawall.out "$ROOT/ref/sevenrawall.out"
) & p2=$!
s1=0; s2=0
wait "$p1" || s1=$?
wait "$p2" || s2=$?
[ "$s1" -eq 0 ] && [ "$s2" -eq 0 ] || { echo "replay failure: $s1/$s2" >&2; exit 1; }
python3 controls.py > work/controls.out
cmp work/controls.out ref/controls.out
if python3 controls.py --false > work/control-false.out 2>&1; then
 echo "false condition was not detected" >&2; exit 1
fi
tail -1 work/control-false.out > work/control-false.txt
cmp work/control-false.txt ref/control-false.txt
cp work/asym/rankonly.out work/asym/direct.out work/assemble/
cp work/static/static.out work/deep/symB.out work/seven/seven3.out work/sevenAll/sevenAll.out work/sevenAll/sevenrawall.out work/assemble/
(cd work/assemble; python3 "$ROOT/assemble.py" > assemble.out; cmp assemble.out "$ROOT/ref/assemble.out"; for f in asym-rest-new.txt sym-rest-new.txt rest-branches-new.jsonl rest-keptgraphs-new.jsonl rest-qregister-new.jsonl; do cmp "$f" "$ROOT/ref/$f"; done; cat assemble.out)
echo 'Referenzvergleich: identisch'
