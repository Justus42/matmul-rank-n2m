#!/bin/sh
set -eu
export LC_ALL=C PYTHONSAFEPATH=1
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT HUP INT TERM
cd "$TMP"
ln -s "$ROOT/input" input
mkdir out rest
for p in test coupled budget general saturation sat19; do
 c++ -std=c++17 -O3 "$ROOT/src/$p.cpp" -o "$p"
done
if grep -qm1 pclmulqdq /proc/cpuinfo 2>/dev/null; then
 c++ -std=c++17 -O3 -mpclmul -msse2 "$ROOT/src/yrank.cpp" -o yrank
else
 c++ -std=c++17 -O3 "$ROOT/src/yrank.cpp" -o yrank
fi
python3 -I "$ROOT/src/module.py" > module.txt
cmp module.txt "$ROOT/ref/module.txt"
python3 -I "$ROOT/src/makeu3.py"
for u in 1 2 3; do
 for r in 14 15; do
  f=input/r${r}u${u}.txt
  if [ "$u" = 3 ]; then f=out/r${r}u${u}.txt; fi
  ./test "$r" "$u" "$f" > test-${r}-${u}.txt
 done
done
# D=3: old input register, all common polynomial masks; B*=26 is also admissible
# for the two B=25 lines. Check each full slot budget separately.
for r in 14 15; do
 for u in 1 2; do
  awk '$2<=2' test-${r}-${u}.txt > tmp-${r}-${u}.txt
  for B in 24 25 26; do
   if [ "$r" = 14 ] && [ "$B" != 24 ]; then continue; fi
   if [ "$r" = 15 ] && [ "$B" = 24 ]; then continue; fi
   ./coupled "$r" "$u" tmp-${r}-${u}.txt "$B" > c-${r}-${u}-${B}.txt
  done
 done
done
d3() {
 nr=$1 r=$2 u=$3 B=$4 e=$5 l=$6 dOm=$7
 ./budget "$r" "$u" c-${r}-${u}-${B}.txt "$B" "$e" "$l" > b-${nr}-${r}-${B}.txt
 ./yrank "$r" "$u" "$dOm" b-${nr}-${r}-${B}.txt > rest/${nr}-r${r}-B${B}.txt
}
d3 11 14 1 24 4 2 1
d3 11 15 1 25 4 2 1
d3 11 15 1 26 4 2 1
d3 13 15 1 26 2 2 2
d3 17 14 2 24 3 1 1
d3 17 15 2 25 3 1 1
d3 17 15 2 26 3 1 1
d3 19 15 2 26 1 1 2
./saturation rest/13-r15-B26.txt > rest/13-cuts.txt
./sat19 rest/19-r15-B26.txt > rest/19-cuts.txt
# D=4 only the linear six-space branch, without importing an unproved bound on dim K1.
# Use the product-register and formal xi for u=3, not the u=2 register.
for u in 1 2 3; do
 case "$u" in
  1) nr=14 l=3 e=3;;
  2) nr=20 l=2 e=2;;
  3) nr=23 l=1 e=1;;
 esac
 for r in 14 15; do
  sed 's/^/PASS /' test-${r}-${u}.txt > d-${r}-${u}.txt
  for B in 24 25 26; do
   if [ "$r" = 14 ] && [ "$B" != 24 ]; then continue; fi
   if [ "$r" = 15 ] && [ "$B" = 24 ]; then continue; fi
   ./general "$r" "$u" d-${r}-${u}.txt "$B" "$e" "$l" > d-${nr}-${r}-${B}.txt
   ./yrank "$r" "$u" 2 d-${nr}-${r}-${B}.txt > rest/${nr}-r${r}-B${B}.txt
  done
 done
done
python3 -I "$ROOT/src/independent.py" > independent.txt
cmp independent.txt "$ROOT/ref/independent.txt"
for f in "$ROOT"/ref/rest/*.txt; do
 name=$(basename "$f")
 cmp "$f" "rest/$name"
 echo "$name: $(wc -l < "rest/$name")"
done
if grep -q '^CAP ' rest/*.txt; then
 echo "CAP present; consult rest register" >&2
 exit 3
fi
echo 'Reference comparisons OK'
