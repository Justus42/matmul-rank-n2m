#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONSAFEPATH=1
mkdir -p work
sha256sum -c ref/input.sha256
python3 -B src/check.py 0 > work/check0.out & p=$!
python3 -B src/check.py 1 > work/check1.out & q=$!
wait "$p"
wait "$q"
python3 -B src/common.py > work/common.out 2> work/common.log & p=$!
python3 -B src/uone.py > work/common1.out 2> work/common1.log & q=$!
wait "$p"
wait "$q"
python3 -B src/plane.py 0 > work/plane0.out & p=$!
python3 -B src/plane.py 1 > work/plane1.out & q=$!
wait "$p"
wait "$q"
python3 -B src/independent.py > work/independent.out
if python3 -B src/independent.py --false > work/false.out 2>&1; then
 echo "ERROR: deliberate false condition not recognised" >&2
 exit 1
fi
python3 -B src/summary.py > work/summary.out
for n in check0 common check1 common1 plane0 plane1 independent false summary
do
 cmp "work/$n.out" "ref/$n.out"
done
sha256sum -c ref/generated.sha256
cmp work/plane-u0.jsonl ref/rest-u0.jsonl
cmp work/plane-u1.jsonl ref/rest-u1.jsonl
cat work/summary.out
echo 'reference comparison OK; deliberate counterprobe recognised'
