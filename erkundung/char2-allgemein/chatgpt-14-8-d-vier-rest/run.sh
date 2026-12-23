#!/bin/sh
set -eu
src=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
cp -R "$src/h6" "$src/h7" "$tmp/"
compare() {
 if [ "${MAKE_REF-0}" = 1 ]; then cp "$2" "$src/ref/$1/$2"; else diff -u "$src/ref/$1/$2" "$2"; fi
}
cd "$tmp/h6"
awk 'NR>1 {print $1,$2,$3,$4}' h6-filter.tsv > product-reps.txt
python3 orbits.py > orbits.txt
compare h6 orbits.txt
for f in block point colorhidden; do c++ -O3 -std=c++17 "$f.cpp" -o "$f"; done
./block > block-out.txt
compare h6 block-out.txt
cut -d' ' -f1-4 block-rest.txt > point-input.txt
./point > point-out.txt
compare h6 point-out.txt
cut -d' ' -f1-4 point-rest.txt > color-input.txt
./colorhidden > colorhidden-out.txt
compare h6 colorhidden-out.txt
test ! -s colorhidden-rest.txt
cd "$tmp/h7"
export PYTHONPATH="$tmp/h7"
python3 classify3.py > classify3.out
compare h7 classify3.out
for f in checkcut pencil pencil-lift pencil-point rank1 rank1-lift rank1-point rank1-color rank1-color-check; do c++ -O3 -std=c++17 "$f.cpp" -o "$f"; done
# Optional projection diagnostics, also checked against references.
for stage in cut colors cubic; do
 python3 "gen-$stage.py" > "$stage-gen.out"
 compare h7 "$stage-gen.out"
 for i in 0 1 2; do ./checkcut "$i" > "$stage$i.out"; compare h7 "$stage$i.out"; done
done
python3 pencil-gen.py > pencil-gen.out
compare h7 pencil-gen.out
./pencil > pencilall.out
compare h7 pencilall.out
./pencil-lift > pencil-lift.out
compare h7 pencil-lift.out
./pencil-point > pencil-point.out
compare h7 pencil-point.out
if grep -q '^LIFT PASS' pencil-point.out; then echo 'Rank-two Y rest nonempty'; exit 1; fi
python3 actual-cut.py > actual-cut-gen.out
compare h7 actual-cut-gen.out
./checkcut 3 > actual-cut.out
compare h7 actual-cut.out
python3 rank1-seeds.py > rank1-seeds.out
compare h7 rank1-seeds.out
./rank1 > rank1-all.out
compare h7 rank1-all.out
./rank1-lift > rank1-lift.out
compare h7 rank1-lift.out
python3 rank1-orbits.py > rank1-orbits.out
compare h7 rank1-orbits.out
compare h7 rank1-point-input.txt
./rank1-point > rank1-point.out
compare h7 rank1-point.out
./rank1-color > rank1-color.out
compare h7 rank1-color.out
./rank1-color-check > rank1-color-check.out
compare h7 rank1-color-check.out
if grep -q "^LIFT PASS" rank1-color-check.out; then echo "Control rest nonempty"; exit 1; fi
if grep -q '^LIFT PASS' rank1-color.out; then echo 'Rank-one Y rest nonempty'; exit 1; fi
if grep -E '^LARGE|^SMALL|relaxed' pencil-point.out rank1-point.out rank1-color.out rank1-color-check.out "$tmp/h6/colorhidden-out.txt" 2>/dev/null | grep -q 'LARGE\|SMALL\|relaxed'; then echo 'Unexpected conservative cutoff'; exit 1; fi
printf '%s\n' 'Referenzvergleich identisch; (2,2,3): h=6 und h=7 Rest leer.'
