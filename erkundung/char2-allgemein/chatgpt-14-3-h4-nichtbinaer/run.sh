#!/bin/sh
set -eu
cd "$(dirname "$0")"
export LC_ALL=C PYTHONSAFEPATH=1
mkdir -p work
sha256sum -c ref/input.sha256
python3 src/relations.py >work/local.out
python3 src/defect.py >work/defect.out
python3 src/globaltest.py >work/global.out
python3 src/prepare_lift.py >work/prepare.out
c++ -O3 -std=c++17 src/lift.cpp -o work/lift
if [ "${FULL:-0}" = 1 ]; then python3 src/recheck.py --full; else python3 src/recheck.py; fi
work/lift <work/lift-0.txt >work/lift2-0.out & p0=$!
work/lift <work/lift-1.txt >work/lift2-1.out & p1=$!
wait "$p0"
wait "$p1"
python3 src/summarize.py >work/summary.out
if [ "${FULL:-0}" = 1 ]; then
  cmp work/lift-all.out ref/pilot-full.out
else
  cmp work/lift-all.out ref/recheck.out
fi
python3 src/independent.py >work/independent.out
if python3 src/independent.py --false >work/false-full.out 2>&1; then
  echo 'false threshold not recognised' >&2; exit 1
else
  rc=$?; [ "$rc" -eq 1 ] || exit "$rc"
fi
tail -n 1 work/false-full.out >work/false.out
sha256sum -c ref/generated.sha256
cat work/summary.out work/independent.out work/false.out
echo 'All reference checks and counterprobes passed.'
