#!/bin/sh
set -eu
cd "$(dirname "$0")"
export LC_ALL=C
export PYTHONSAFEPATH=1
mkdir -p work
sha256sum -c ref/input.sha256
python3 src/prepare.py
c++ -O3 -std=c++17 src/filter.cpp -o work/filter
c++ -O3 -std=c++17 src/direct.cpp -o work/direct
for k in h4 h5 u1; do
  work/filter "$k" work 0 > "work/$k.out" 2> "work/$k.log"
  cmp "work/$k.out" "ref/$k.out"
  cmp "work/$k.rest" "ref/$k.rest"
  cp "work/$k.rest" "work/$k.final.rest"
  LC_ALL=C sort "work/$k.cert" > "work/$k.sorted"
  cmp "work/$k.sorted" "ref/$k.cert"
  cat "work/$k.out"
  python3 src/check_empty.py "work/$k.final.rest"
  work/filter "$k" work 3 > "work/$k.unpruned.out" 2> "work/$k.unpruned.log"
  cmp "work/$k.unpruned.out" "ref/$k.out"
  LC_ALL=C sort "work/$k.unpruned.cert" > "work/$k.unpruned.sorted"
  cmp "work/$k.unpruned.sorted" "ref/$k.cert"
  cmp "work/$k.rest" "ref/$k.rest"
done
python3 src/check_cert.py > work/independent.out
cmp work/independent.out ref/independent.out
work/direct work/h4.fixtures work/h5.fixtures work/u1.fixtures > work/direct.out
cmp work/direct.out ref/direct.out
cat work/direct.out
# Deliberate negative tests: claiming emptiness after deleting an essential condition must fail.
for k in h4 h5 u1; do
 for mode in 1 2; do
  if [ "$mode" = 1 ]; then tag=nopoint; else tag=nojoint; fi
  work/filter "$k" work "$mode" > "work/$k.$tag.out" 2> "work/$k.$tag.log"
  cmp "work/$k.$tag.out" "ref/$k.$tag.out"
  cmp "work/$k.rest" "ref/$k.$tag.rest"
  cp "work/$k.rest" "work/$k.$tag.rest"
  cat "work/$k.$tag.out"
  if python3 src/check_empty.py "work/$k.$tag.rest"; then
    echo "ERROR: deliberate false conclusion was not detected" >&2; exit 1
  else
    rc=$?
    [ "$rc" -eq 7 ] || exit "$rc"
    echo "counterprobe $k $tag detected (7)"
  fi
 done
done
echo "all reference comparisons and negative controls passed"
