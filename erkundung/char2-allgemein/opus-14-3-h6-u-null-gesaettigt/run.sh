#!/bin/sh
# H6 at u = 0 (profile 14.3, pi' = 2): the saturated rest situations.
# 1. Stage A (C++): supports of M with sum_c n_c <= 13 and <= 14 (m = 9, 10, 11).
# 2. z-test with one slot (C++ and an independent Python version), same and different
#    Y points.
# 3. Stage B/C for rho' = 1, kappa0 = 13: s = 0 (m = 9, 10) and s = 1 (m = 9; with FULL=1
#    also m = 10 and 11).  Expected: no model.
# 4. Check of the stage B/C program: with NIN=12 RHO=0 SUML=11 it must reproduce the
#    counts of ../opus-14-3-h6-saettigt (m = 9, 10).
# 5. Deliberately falsified counter-checks that must be detected.
# 6. Size estimate for rho' = 0, kappa0 = 11 without group relation (random sample).
# Needs python3 (standard library only), a C++ compiler (g++ or $CXX), cmp, grep.
# No pip install.  At most two jobs at a time.  Writes only into a temporary directory
# (OUT, default mktemp -d).  Return code 0 iff all checks pass.
set -eu
unset PIP_TARGET PYTHONPATH 2>/dev/null || true
HERE=$(cd "$(dirname "$0")" && pwd)
SAT="$HERE/../opus-14-3-h6-saettigt/ref"
OUT="${OUT:-$(mktemp -d)}"
PY="python3 -I -B"
CXX="${CXX:-g++}"
FULL="${FULL:-0}"
fail=0
start=$(date +%s)
echo "output directory: $OUT"
check() {  # name, built file, reference file
  if cmp -s "$2" "$3"; then echo "OK $1"; else echo "FAIL $1"; fail=1; fi
}
$CXX -O2 -o "$OUT/stage_a" "$HERE/src/stage_a.cpp"
$CXX -O2 -o "$OUT/zslots" "$HERE/src/zslots.cpp"
BC="$PY $HERE/src/stage_bc13.py"

# 1. Stage A (two jobs).
( "$OUT/stage_a" 11 "$OUT/A11_L14.txt" 14 > "$OUT/sa_11_14.log" ) &
( for m in 9 10; do for L in 13 14; do "$OUT/stage_a" $m "$OUT/A${m}_L$L.txt" $L > "$OUT/sa_${m}_$L.log"; done; done ) &
wait
cat "$OUT/sa_9_13.log" "$OUT/sa_9_14.log" "$OUT/sa_10_13.log" "$OUT/sa_10_14.log" "$OUT/sa_11_14.log" > "$OUT/stage_a.txt"
check "stage A counts" "$OUT/stage_a.txt" "$HERE/ref/stage_a.txt"
for f in A9_L13 A9_L14; do check "stage A $f = A9 of opus-14-3-h6-saettigt" "$OUT/$f.txt" "$SAT/A9.txt"; done
for f in A10_L13 A10_L14; do check "stage A $f = A10 of opus-14-3-h6-saettigt" "$OUT/$f.txt" "$SAT/A10.txt"; done
check "stage A A11_L14 = A11 of opus-14-3-h6-saettigt" "$OUT/A11_L14.txt" "$SAT/A11.txt"

# 2. + 3. + 4. + 5. + 6. in two jobs.
(
  $BC 1 "$OUT/A9_L14.txt" > "$OUT/m13_1_9.txt" 2> "$OUT/m13_1_9.err"
  if [ "$FULL" = 1 ]; then
    $BC 1 "$OUT/A10_L14.txt" > "$OUT/m13_1_10.txt" 2> "$OUT/m13_1_10.err"
  fi
) &
(
  "$OUT/zslots" 1 same > "$OUT/z1_same.txt"
  "$OUT/zslots" 1 diff > "$OUT/z1_diff.txt"
  $PY "$HERE/src/zslots.py" 1 same > "$OUT/z1_same_py.txt"
  $PY "$HERE/src/zslots.py" 1 diff > "$OUT/z1_diff_py.txt"
  $BC 0 "$OUT/A9_L13.txt" > "$OUT/m13_0_9.txt" 2> "$OUT/m13_0_9.err"
  $BC 0 "$OUT/A10_L13.txt" > "$OUT/m13_0_10.txt" 2> "$OUT/m13_0_10.err"
  NIN=12 RHO=0 SUML=11 $BC 0 "$SAT/A9.txt" "$SAT/A10.txt" > "$OUT/val12.txt" 2> "$OUT/val12.err"
  "$OUT/zslots" 1 same 1 > "$OUT/fal_z.txt"
  $PY "$HERE/src/estimate_k11.py" 100 1 > "$OUT/estimate.txt"
  if [ "$FULL" = 1 ]; then
    $BC 1 "$OUT/A11_L14.txt" > "$OUT/m13_1_11.txt" 2> "$OUT/m13_1_11.err"
  fi
) &
wait

# 2. z-test
check "z-test one slot, same Y point (C++)" "$OUT/z1_same.txt" "$HERE/ref/z1_same.txt"
check "z-test one slot, different Y points (C++)" "$OUT/z1_diff.txt" "$HERE/ref/z1_diff.txt"
tail -n 1 "$OUT/z1_same.txt" | sed 's/ target=2s-0//' > "$OUT/z1_same_tot.txt"
grep '^s=' "$OUT/z1_same_py.txt" > "$OUT/z1_same_py_tot.txt"
check "z-test same Y point: Python = C++" "$OUT/z1_same_py_tot.txt" "$OUT/z1_same_tot.txt"
tail -n 1 "$OUT/z1_diff.txt" | sed 's/ target=2s-0//' > "$OUT/z1_diff_tot.txt"
grep '^s=' "$OUT/z1_diff_py.txt" > "$OUT/z1_diff_py_tot.txt"
check "z-test different Y points: Python = C++" "$OUT/z1_diff_py_tot.txt" "$OUT/z1_diff_tot.txt"

# 3. kappa0 = 13
for f in m13_0_9 m13_0_10 m13_1_9; do
  check "stage B/C $f statistics" "$OUT/$f.err" "$HERE/ref/$f.err"
  if [ -s "$OUT/$f.txt" ]; then echo "FAIL $f: model found"; fail=1; else echo "OK $f: no model"; fi
done
if [ "$FULL" = 1 ]; then
  for f in m13_1_10 m13_1_11; do
    check "stage B/C $f statistics" "$OUT/$f.err" "$HERE/ref/$f.err"
    if [ -s "$OUT/$f.txt" ]; then echo "FAIL $f: model found"; fail=1; else echo "OK $f: no model"; fi
  done
fi

# 4. the program reproduces stage B/C of opus-14-3-h6-saettigt (m = 9, 10)
grep '^s=0 m=9 ' "$OUT/val12.err" | grep -q 'K4=14208 candidates=31444 .*ok=17236' && echo "OK reproduces m = 9 of opus-14-3-h6-saettigt (17236 models)" || { echo "FAIL reproduction m = 9"; fail=1; }
grep '^s=0 m=10 ' "$OUT/val12.err" | grep -q 'K4=11229 candidates=25860 .*ok=14631' && echo "OK reproduces m = 10 of opus-14-3-h6-saettigt (14631 models)" || { echo "FAIL reproduction m = 10"; fail=1; }

# 5. falsified counter-checks
# (a) claim: "no candidate at kappa0 = 13 has exactly one point relation" (the relation test
#     never fires): the candidates with one relation are counted as K4 failures
k4=$(sed -n 's/.* K4=\([0-9]*\) .*/\1/p' "$OUT/m13_0_9.err" | head -n 1)
if [ "${k4:-0}" -gt 0 ]; then echo "OK falsified (a) detected: $k4 candidates with exactly one point relation (all violate K4)"; else echo "FAIL falsified (a) not detected"; fail=1; fi
# (b) claim: "with one slot at one Y point even the weaker target 2s - 1 is never reached"
if grep -q 'passing 0 of' "$OUT/fal_z.txt"; then echo "FAIL falsified (b) not detected"; fail=1; else echo "OK falsified (b) detected: $(tail -n 1 "$OUT/fal_z.txt")"; fi
# (c) a reference claiming a model is told apart by cmp
sed 's/rel0=/rel0x=/' "$HERE/ref/m13_0_9.err" > "$OUT/fal_ref.err"
if cmp -s "$OUT/m13_0_9.err" "$OUT/fal_ref.err"; then echo "FAIL falsified (c) not detected"; fail=1; else echo "OK falsified (c) detected"; fi

# 6. estimate
check "size estimate kappa0 = 11 (sample)" "$OUT/estimate.txt" "$HERE/ref/estimate.txt"

end=$(date +%s)
echo "wall time $((end - start)) s"
if [ "$fail" = 0 ]; then echo "ALL CHECKS PASSED"; else echo "SOME CHECK FAILED"; fi
exit $fail
