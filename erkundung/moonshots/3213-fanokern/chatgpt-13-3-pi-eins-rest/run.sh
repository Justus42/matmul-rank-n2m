#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
w=$(mktemp -d)
trap 'rm -rf "$w"' EXIT
export PYTHONPATH="$PWD"
for s in sat_cut cutwide markedreps reps10 reps10wide elf_opt elf10 pre10 crossblock trans_verify trans_verify_generic overlap; do
  "${CXX:-g++}" -std=c++17 -O3 "$s.cpp" -o "$w/$s"
done
cp overlap_local.py "$w/"
cd "$w"
src="${PYTHONPATH}"
python "$src/ledger.py"
python - <<'PY' >cut-args
from budget import *
z=set()
for k in (10,9):
 for j,b,r,bt in numeric(k):
  if not 10<=j<=12 or sum(r)!=f(j):continue
  for T,N,y in opts(bt,bt,16-k,1,True):
   ix=sorted(range(3),key=lambda q:bt[q])
   z.add((13-j,int(T is not None),k,*(bt[i]-r[i] for i in ix)))
for v in sorted(z):print(*v)
PY
xargs -P "${JOBS:-6}" -n6 ./sat_cut <cut-args
./sat_cut 1 1 9 1 0 1
./sat_cut 1 1 9 0 1 1
./cutwide 3 1 9 0 1 5
./cutwide 1 1 9 1 0 2
./cutwide 1 1 9 0 1 2
./cutwide 1 1 9 0 0 3
./markedreps >gamma.txt
mkdir ef
seq 1 "$(wc -l <gamma.txt)" |xargs -P "${JOBS:-6}" -n1 bash -c './elf_opt ef/"$0".pass "$0" "$0" <gamma.txt >ef/"$0".txt'
sort -n -k2,2 ef/*.txt
./reps10 4 2 >gamma-689.txt
./reps10 3 3 >gamma-779.txt
./elf10 extra689.pass 0 <gamma-689.txt
./elf10 extra779.pass 1 <gamma-779.txt
./reps10wide 3 2 >gamma-78.txt
./pre10 unused 8 <gamma-78.txt
./pre10 unused 9 <gamma-78.txt
./crossblock 1 5 emit >cross15.txt
./crossblock 2 6 emit >cross26.txt
grep -v '^DATA' cross15.txt cross26.txt
python "$src/trans10_descr.py" cross15.txt >trans15.txt
python "$src/trans_descr.py" cross26.txt >trans26.txt
./trans_verify_generic 6 10 <trans15.txt
./trans_verify 5 <trans26.txt
./trans_verify 6 <trans26.txt
./overlap 3 6 emit >overlap.txt
grep -v '^DATA' overlap.txt
python "$src/overlap_local.py"
python "$src/overlap_cside.py"
