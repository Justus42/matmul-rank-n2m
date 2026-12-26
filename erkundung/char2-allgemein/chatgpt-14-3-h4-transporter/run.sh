#!/bin/sh
set -eu
base=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
mkdir "$tmp/src" "$tmp/input" "$tmp/work"
cp "$base"/src/*.py "$base"/src/*.cpp "$base"/src/*.hpp "$tmp/src/"
cp "$base"/input/* "$tmp/input/"
cd "$tmp"
export PYTHONSAFEPATH=1
(cd input; sha256sum -c "$base/ref/input.sha256")
c++ -O3 -std=c++17 src/fastU.cpp -o work/fastU
# POSIX pipeline exit codes made explicit by writing the generated file first.
python3 src/fastU.py > work/U.in
work/fastU < work/U.in > work/fast-full.out
rm work/U.in
python3 src/assemble.py > work/assemble.out
python3 src/coherent.py > work/jointq.out
python3 src/relaxed7.py > work/relaxed7joint.out
python3 src/qregister.py > work/qregister.out
python3 src/fixedprep.py > work/prep-full.out
python3 src/orbitfilter.py > work/orbitfilter.out
python3 src/control.py > work/control.out
if python3 src/control.py --false > work/control-false.out 2>&1; then
 echo "false probe incorrectly accepted" >&2; exit 1
fi
grep -q 'AssertionError: false extra coefficient detected' work/control-false.out
# diagnostic only: no LIMIT may delete an input row.
c++ -O3 -std=c++17 src/transport.cpp -o work/transport
work/transport 2500 < work/fixed-orbit0.in > work/final0.out & p=$!
work/transport 2500 < work/fixed-orbit1.in > work/final1.out & q=$!
wait "$p"
wait "$q"
for f in fast-full.out assemble.out jointq.out relaxed7joint.out plane-rest.jsonl joint-rest.jsonl relaxed7-rest.jsonl prep-full.out orbitfilter.out keptgraphs.jsonl control.out qregister.out qregister.jsonl final0.out final1.out; do
 diff -u "$base/ref/$f" "work/$f"
done
cat work/assemble.out work/jointq.out work/relaxed7joint.out work/orbitfilter.out work/control.out
awk '{n[$2]++} END{for(k in n)print "Transporter",k,n[k]}' work/final0.out work/final1.out
echo 'Referenzvergleich: identisch'
