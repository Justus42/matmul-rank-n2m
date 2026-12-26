#!/bin/sh
set -eu
cd "$(dirname "$0")"
CXX=${CXX:-c++}
dir=$(mktemp -d)
trap 'rm -rf "$dir"' 0 1 2 3 15
sha256sum -c ref/input.sha256
# Every included input is read-only. Work files are generated beside the checker.
python3 prepgraph.py > prepgraph.out
python3 native2.py > native.out
python3 scalarprep.py > scalar9.in
python3 smallprep.py > smallprep.out
for f in labkeys.txt scalar9.in smallprofiles.txt smallprep.out rest-branches.jsonl rest-qregister.jsonl rest-keptgraphs.jsonl; do diff -u "ref/$f" "$f"; done
for s in group9 canon labelkeys brentlift coeff codefilter codecouple codesmall scalareg; do "$CXX" -O3 -std=c++17 "$s.cpp" -o "$dir/$s"; done
"$dir/group9" > rest9a.txt 2> group9a.out
sha256sum -c ref/model.sha256
"$dir/canon" < rest9a.txt > orbitmap.txt 2> canon.out
"$dir/labelkeys" < orbitmodels.txt > orbitpass.txt 2> orbitpass.out
"$dir/brentlift" < orbitmodels.txt > brentpass.txt 2> brentfull.out
test ! -s brentpass.txt
python3 controls.py > controls.out
if python3 controls.py --false > "$dir/false" 2>&1; then echo 'negative control unexpectedly passed'; exit 1;fi
grep -F 'AssertionError: false T(ker E)=0 detected' "$dir/false" > control-false.out
"$dir/coeff" > coeff.txt 2> coeff.err
"$dir/codefilter" < coeff.txt > codefilter.out 2> codefilter.err
"$dir/codesmall" < coeff.txt > codesmall.out 2> codesmall.err
"$dir/scalareg" < scalar9.in > scalarfull.out 2> scalarrest.txt
python3 forcedprep.py > forcedprep.out
"$dir/codecouple" < coeff.txt > codecouple.out 2> codecouple.err
for f in group9a.out canon.out orbitmap.txt orbitmodels.txt orbitpass.txt orbitpass.out brentfull.out controls.out control-false.out coeff.txt codefilter.out codefilter.err codesmall.out codesmall.err scalarfull.out scalarrest.txt forced.txt codecouple.out codecouple.err; do diff -u "ref/$f" "$f";done
cat smallprep.out group9a.out canon.out orbitpass.out brentfull.out controls.out control-false.out codesmall.err scalarfull.out codecouple.err
echo 'Referenzvergleich: identisch'
