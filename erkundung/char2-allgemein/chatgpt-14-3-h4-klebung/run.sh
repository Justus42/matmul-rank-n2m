#!/bin/sh
set -eu
cd "$(dirname "$0")"
CXX=${CXX:-c++}
dir=$(mktemp -d)
trap 'rm -rf "$dir"' 0 1 2 3 15
sha256sum -c ref/input.sha256
cp input/smallprofiles.txt smallprofiles.txt
python3 prepgraph.py > "$dir/prep"
python3 native2.py > "$dir/native"
python3 prepplus.py > plus.in
python3 purereq.py > purereq.txt
python3 smallnative.py > "$dir/native-small"
python3 prepsmall.py > smallplus.in
python3 slots.py
python3 symnative.py > "$dir/native-sym"
python3 symshapes.py > "$dir/shapes"
for f in labkeys.txt plus.in purereq.txt smallkeys.txt smallplus.in asym-slots.txt symkeys.txt symshapes.txt symrecords.jsonl; do diff -u "ref/$f" "$f"; done
for s in coeff scalarplus joint smallplus asymfilter symimage symfilter; do "$CXX" -O3 -std=c++17 "$s.cpp" -o "$dir/$s"; done
"$dir/coeff" > coeff-new.txt 2> "$dir/coeff.err"
diff -u input/coeff.txt coeff-new.txt
# Independent pipelines, at most two single-threaded workers.
(
 "$dir/scalarplus" < plus.in > plus.out 2> plusrest.raw
 python3 slotforced.py > "$dir/slotforced.out"
 "$dir/joint" < input/coeff.txt > jointraw.out 2> jointraw.err
 test ! -s joint-register.txt
 python3 controls.py > controls.out
 if python3 controls.py --false > "$dir/false" 2>&1; then echo 'negative control unexpectedly passed';exit 1;fi
 grep -F 'AssertionError: false full-group image condition detected' "$dir/false" > control-false.out
) &
one=$!
(
 "$dir/smallplus" < smallplus.in > smallplus.out 2> smallplus.err
 python3 asymforced.py > "$dir/asymforced.out"
 "$dir/asymfilter" < input/coeff.txt > asymfilter.out 2> asymfilter.err
) &
two=$!
set +e
wait "$one"; a=$?
wait "$two"; b=$?
set -e
test "$a" -eq 0
test "$b" -eq 0
"$dir/symimage" > symimage.out 2> symimage.err
"$dir/symfilter" < input/coeff.txt > symfilter.out 2> symfilter.err
python3 assemble.py > assemble.out
for f in plus.out plusrest.raw slotforced.txt jointraw.out jointraw.err image-models.txt joint-register.txt smallplus.out smallplus.err asymforced.txt asymfilter.out asymfilter.err asym-register.txt symimage.out symimage.err symfilter.out symfilter.err symcounts.txt sym9reg.txt rest-branches.jsonl rest-keptgraphs.jsonl rest-qregister.jsonl assemble.out controls.out control-false.out; do diff -u "ref/$f" "$f"; done
cat jointraw.err asymfilter.err symfilter.err assemble.out controls.out control-false.out
echo 'Referenzvergleich: identisch'
