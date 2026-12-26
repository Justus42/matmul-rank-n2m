#!/bin/sh
set -eu
cd "$(dirname "$0")"
export LC_ALL=C PYTHONSAFEPATH=1
unset PIP_TARGET || true

mkdir -p work
sha256sum -c ref/input.sha256

c++ -O3 -std=c++17 -pthread src/p25_decide.cpp -o work/p25_decide

python3 check/verify_raw.py >work/verify_raw.out
cat work/verify_raw.out

work/p25_decide --input ../chatgpt-m15-u-vier/ref/p27-remaining.txt \
  --threads 1 --stride 3680 --limit 100 --verify-b29 >work/verify_b29.out
cat work/verify_b29.out

# Three deliberate falsification counterprobes; each must exit with code 7.
if work/p25_decide --input ../chatgpt-m15-u-vier/ref/p27-remaining.txt \
  --false-r4 >work/false_r4.out; then
  echo "error: --false-r4 relaxation was not detected" >&2
  exit 1
else
  rc=$?
  [ "$rc" -eq 7 ] || exit "$rc"
fi
cat work/false_r4.out

if work/p25_decide --input ../chatgpt-m15-u-vier/ref/p27-remaining.txt \
  --false-r4 --false-direct >work/false_r4_direct.out; then
  echo "error: --false-r4 --false-direct relaxation was not detected" >&2
  exit 1
else
  rc=$?
  [ "$rc" -eq 7 ] || exit "$rc"
fi
cat work/false_r4_direct.out

if work/p25_decide --input ../chatgpt-m15-u-vier/ref/p27-remaining.txt \
  --false-sig >work/false_sig.out; then
  echo "error: --false-sig relaxation was not detected" >&2
  exit 1
else
  rc=$?
  [ "$rc" -eq 7 ] || exit "$rc"
fi
cat work/false_sig.out

# Full exact run over all 154,926 GL3(I) orbits from p27-remaining.txt (368,293 masks).
THREADS="${THREADS:-2}"
work/p25_decide --input ../chatgpt-m15-u-vier/ref/p27-remaining.txt \
  --threads "$THREADS" >work/full.out
cat work/full.out

echo "all checks, deliberate counterprobes (7), and full run passed"
