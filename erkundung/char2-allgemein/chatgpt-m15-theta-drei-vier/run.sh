#!/bin/sh
set -eu
export LC_ALL=C PYTHONSAFEPATH=1
root=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' 0 HUP INT TERM
cd "$tmp"
for f in product mixed test coupled budget general yrank orbits models3 c3 puregeneral purefeature coreF4; do
  ${CXX:-c++} -std=c++17 -O3 "$root/src/$f.cpp" -o "$f"
done
python3 "$root/src/generate23.py" >gen.txt
./product >prod.txt
./mixed 4 1 >mix1.txt
./mixed 4 2 >mix2.txt
python3 "$root/src/makeu3-new.py"
./test 14 1 mixed1-rest.txt >test1.txt
./test 14 2 mixed2-rest.txt >test2.txt
./test 14 3 u3.txt >test3.txt
awk '$2==1' test2.txt >target2.txt
sed 's/^/PASS /' test3.txt >target3.txt
for B in 23 24; do
  ./coupled 14 2 target2.txt "$B" >"c17-$B.txt" 2>"c17-$B.log"
  ./budget 14 2 "c17-$B.txt" "$B" 3 1 >"b17-$B.txt" 2>"b17-$B.log"
  ./yrank 14 2 1 "b17-$B.txt" >"final17-$B.txt" 2>"final17-$B.log"
  ./general 14 3 target3.txt "$B" 1 1 >"g23-$B.txt" 2>"g23-$B.log"
  ./yrank 14 3 2 "g23-$B.txt" >"final23-$B.txt" 2>"final23-$B.log"
done
if grep -q '^CAP ' final*.txt; then echo 'CAP: open, no exclusion'; exit 2; fi
python3 "$root/src/generatedall.py" >all.txt
./puregeneral 4 23 >puregeneral.txt
./orbits 4 >Q3.txt 2>orbits.txt
./models3 4 23 <Q3.txt >c3-models.txt 2>models3.txt
./c3 4 23 >c3.txt
./purefeature >purefeature.txt
python3 "$root/src/audit.py" >audit.txt
python3 "$root/src/liftmodel.py" >liftmodel.txt
python3 "$root/src/h7register.py" >h7register.txt
python3 "$root/src/diag3.py" >diag3.txt
python3 "$root/src/coremodels.py" >coremodels.txt
./coreF4 >coreF4.txt
python3 "$root/src/summary.py" >summary.txt
for f in "$root"/ref/out/*; do name=$(basename "$f"); cmp "$f" "$name"; done
cat summary.txt audit.txt h7register.txt diag3.txt coreF4.txt
echo 'Reference comparisons OK'
