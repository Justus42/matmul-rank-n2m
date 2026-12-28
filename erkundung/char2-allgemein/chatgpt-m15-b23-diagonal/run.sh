#!/bin/sh
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' 0
trap 'exit 1' 1 2 3 15
export PYTHONSAFEPATH=1
export PYTHONOPTIMIZE=0
cd "$work"
python3 "$root/allpairs.py" > allpairs.log
c++ -std=c++17 -O3 -Wall -Wextra "$root/audit.cpp" -o audit
./audit D < D-all.txt > D-direct.log
cmp D-direct.log D-expected.log
python3 "$root/verify.py" > verify.log
./audit raw < raw-positives.txt > raw-full.log
python3 "$root/verify.py" summary > summary.log
./audit < allpairs.txt > direct8.log
./audit cert < allpairs.txt > certificates.txt
grep '^id ' certificates.txt > cert-hist.log
cmp cert-hist.log direct8.log
python3 "$root/projected.py" > projected8.log 2> cert-check.log
cmp projected8.log direct8.log
printf '%s\n' '0 1 0 1 1 0 1 0 1' | ./audit probe > probes.log
for f in allpairs.log allpairs.jsonl allpairs.txt D-all.txt D-expected.log D-direct.log verify.log raw-positives.txt raw-full.log summary.log direct8.log certificates.txt cert-hist.log projected8.log cert-check.log probes.log rest.jsonl
do
  cmp "$f" "$root/ref/$f"
  printf '%s\n' "Referenz identisch: $f"
done
cat allpairs.log summary.log cert-check.log
printf '%s\n' 'Alle 17 Referenzen identisch; Rest leer.'
