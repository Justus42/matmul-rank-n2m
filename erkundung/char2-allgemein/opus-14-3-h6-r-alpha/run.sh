#!/bin/sh
# Order opus-14-3-h6-r-alpha.  Two parts:
#  Part 1: corrected stage B/C for rho' = 1, kappa0 = 13 (src/stage_bc13_fix.py): canonical
#          reduction modulo K and the point relation counted per colour.
#  Part 2: inactive models in A (x) X_in with K = K_loc + <r_alpha> (src/ralpha.py) for the rows
#          (12,1,0,I,12), (12,1,1,I,13), (11,1,1,I,12), and the remainder register (Lemma F).
# Steps:
#  1. stage A (C++, copied unchanged): supports with sum_c n_c <= 13 for m = 9, 10 equal the
#     supports of ../opus-14-3-h6-saettigt.
#  2. regression: with BUGGY=1 the corrected copy reproduces the old statistics of
#     ../opus-14-3-h6-u-null-gesaettigt-b (s = 0, m = 9) byte for byte.
#  3. corrected runs s = 0 (m = 9, 10) and s = 1 (m = 11) in full, s = 1 (m = 9, 10) as the
#     sample PARTS=8 PART=0, against ref/; no model.  (Full s = 1, m = 9, 10: README.md.)
#  4. the corrected copy reproduces stage B/C of ../opus-14-3-h6-saettigt (17236 and 14631 models).
#  5. ralpha.py: (12,1,0,I,12) for m = 9, 10, 11, (12,1,1,I,13) and (11,1,1,I,12) for m = 9, 10;
#     second implementation of (12,1,0,I,12) with stage_bc13_fix.py (m = 9, 10, 11);
#     second implementation of kappa0 = 13, s = 0, m = 9 with ralpha.py;
#     (12,1,0,I,12) without the filters of Hilfssatz 1 and 2 for m = 12 (supports ref/A12_13.txt,
#     stage A with sum_c n_c <= 13; m = 9, 10, 11 without filters: README.md).
#  6. counter-checks: positive control of the relation test (control.py); falsified conditions
#     (no relation demanded: models appear; dim K/K_loc free: genuine point relations appear;
#     a falsified reference is told apart).
#  7. remainder register against ref/register.txt; SHA256SUMS.
# Needs python3 (standard library only), g++ (or $CXX), cmp, grep, sed, sha256sum.
# No pip install.  At most two jobs at a time.  Writes only into a temporary directory
# (OUT, default mktemp -d).  Return code 0 iff all checks pass.
set -eu
unset PIP_TARGET PYTHONPATH 2>/dev/null || true
HERE=$(cd "$(dirname "$0")" && pwd)
SAT="$HERE/../opus-14-3-h6-saettigt/ref"
OLD="$HERE/../opus-14-3-h6-u-null-gesaettigt-b/ref"
SLOT="$HERE/../opus-14-3-h6-slot/ref"
OUT="${OUT:-$(mktemp -d)}"
PY="python3 -I -B"
CXX="${CXX:-g++}"
fail=0
start=$(date +%s)
echo "output directory: $OUT"
check() {  # name, built file, reference file
  if cmp -s "$2" "$3"; then echo "OK $1"; else echo "FAIL $1"; fail=1; fi
}
nomodel() {  # name, model file
  if [ -s "$2" ]; then echo "FAIL $1: model found"; fail=1; else echo "OK $1: no model"; fi
}
(cd "$HERE" && sha256sum -c --quiet SHA256SUMS) && echo "OK SHA256SUMS" || { echo "FAIL SHA256SUMS"; fail=1; }
$CXX -O2 -o "$OUT/stage_a" "$HERE/src/stage_a.cpp"
BC="$PY $HERE/src/stage_bc13_fix.py"
RA="$PY $HERE/src/ralpha.py"

(
  # job 1
  for m in 9 10; do "$OUT/stage_a" $m "$OUT/A${m}_13.txt" 13 > "$OUT/sa_$m.log"; done
  BUGGY=1 $BC 0 "$SAT/A9.txt" > "$OUT/bug_0_9.txt" 2> "$OUT/bug_0_9.err"
  $BC 0 "$SAT/A9.txt" > "$OUT/fix_0_9.txt" 2> "$OUT/fix_0_9.err"
  $BC 0 "$SAT/A10.txt" > "$OUT/fix_0_10.txt" 2> "$OUT/fix_0_10.err"
  NIN=12 RHO=0 SUML=11 $BC 0 "$SAT/A9.txt" "$SAT/A10.txt" > "$OUT/val12.txt" 2> "$OUT/val12.err"
  for m in 9 10 11; do NIN=12 R=0 J=12 $RA "$SAT/A$m.txt" > "$OUT/k12_r0_$m.txt" 2> "$OUT/k12_r0_$m.err"; done
  for m in 9 10; do NIN=12 R=1 J=13 $RA "$SAT/A$m.txt" > "$OUT/k12_r1_$m.txt" 2> "$OUT/k12_r1_$m.err"; done
  for m in 9 10; do NIN=11 R=1 J=12 $RA "$SAT/A$m.txt" > "$OUT/k11_r1_$m.txt" 2> "$OUT/k11_r1_$m.err"; done
  NOFILTER=1 NIN=12 R=0 J=12 $RA "$HERE/ref/A12_13.txt" > "$OUT/nf_k12_r0_12.txt" 2> "$OUT/nf_k12_r0_12.err"
  $PY "$HERE/src/control.py" > "$OUT/control.txt"
  NOREL=1 NIN=12 R=0 J=12 $RA "$SAT/A9.txt" > "$OUT/fal_norel.txt" 2> "$OUT/fal_norel.err"
  RFREE=1 NIN=11 R=1 J=12 $RA "$SAT/A9.txt" > "$OUT/fal_rfree.txt" 2> "$OUT/fal_rfree.err"
  for m in 9 10 11; do NIN=12 SUML=13 CAP=5 $BC 2 "$SAT/A$m.txt" > "$OUT/k12_bc_$m.txt" 2> "$OUT/k12_bc_$m.err"; done
) &
(
  # job 2
  $BC 1 "$SAT/A11.txt" > "$OUT/fix_1_11.txt" 2> "$OUT/fix_1_11.err"
  PARTS=8 PART=0 $BC 1 "$SAT/A9.txt" > "$OUT/fix_1_9_s.txt" 2> "$OUT/fix_1_9_s.err"
  PARTS=8 PART=0 $BC 1 "$SAT/A10.txt" > "$OUT/fix_1_10_s.txt" 2> "$OUT/fix_1_10_s.err"
  NIN=13 R=0 J=14 $RA "$SAT/A9.txt" > "$OUT/r13_0_9.txt" 2> "$OUT/r13_0_9.err"
) &
wait

# 1. stage A
check "stage A m = 9, sum n_c <= 13 equals A9 of opus-14-3-h6-saettigt" "$OUT/A9_13.txt" "$SAT/A9.txt"
check "stage A m = 10, sum n_c <= 13 equals A10 of opus-14-3-h6-saettigt" "$OUT/A10_13.txt" "$SAT/A10.txt"
# 2. regression
check "regression BUGGY=1 = old statistics s = 0, m = 9" "$OUT/bug_0_9.err" "$OLD/m13_0_9.err"
# 3. corrected kappa0 = 13
for f in fix_0_9 fix_0_10 fix_1_11 fix_1_9_s fix_1_10_s; do
  check "corrected stage B/C $f statistics" "$OUT/$f.err" "$HERE/ref/$f.err"
  nomodel "corrected stage B/C $f" "$OUT/$f.txt"
done
# 4. reproduction of opus-14-3-h6-saettigt
grep '^s=0 m=9 ' "$OUT/val12.err" | grep -q ' ok=17236' && echo "OK corrected copy reproduces m = 9 of opus-14-3-h6-saettigt (17236 models)" || { echo "FAIL reproduction m = 9"; fail=1; }
grep '^s=0 m=10 ' "$OUT/val12.err" | grep -q ' ok=14631' && echo "OK corrected copy reproduces m = 10 of opus-14-3-h6-saettigt (14631 models)" || { echo "FAIL reproduction m = 10"; fail=1; }
check "reproduction statistics" "$OUT/val12.err" "$HERE/ref/val12.err"
# 5. inactive models with r_alpha
check "(12,1,0,I,12) without filters, m = 12 (supports ref/A12_13.txt)" "$OUT/nf_k12_r0_12.err" "$HERE/ref/full_nofilter_k12_r0_12.err"
nomodel "(12,1,0,I,12) without filters, m = 12" "$OUT/nf_k12_r0_12.txt"
for f in k12_r0_9 k12_r0_10 k12_r0_11 k12_r1_9 k12_r1_10 k11_r1_9 k11_r1_10 k12_bc_9 k12_bc_10 k12_bc_11 r13_0_9; do
  check "inactive models $f statistics" "$OUT/$f.err" "$HERE/ref/$f.err"
  nomodel "inactive models $f" "$OUT/$f.txt"
done
# second implementation: the candidates without point relation agree (relc0 + locrel = relc0)
for m in 9 10; do
  a=$(sed -n 's/.* locrel=\([0-9]*\) .* relc0=\([0-9]*\) .*/\1 \2/p' "$OUT/k12_r0_$m.err" | head -n 1 | awk '{print $1 + $2}')
  b=$(sed -n 's/.* relc0=\([0-9]*\) .*/\1/p' "$OUT/k12_bc_$m.err" | head -n 1)
  if [ "$a" = "$b" ]; then echo "OK two implementations agree on (12,1,0,I,12), m = $m: $a candidates without point relation"; else echo "FAIL implementations differ m = $m ($a, $b)"; fail=1; fi
done
a=$(sed -n 's/.* locrel=\([0-9]*\) .* relc0=\([0-9]*\).*/\1 \2/p' "$OUT/r13_0_9.err" | head -n 1 | awk '{print $1 + $2}')
b=$(sed -n 's/.* relc0=\([0-9]*\).*/\1/p' "$OUT/fix_0_9.err" | head -n 1)
if [ "$a" = "$b" ]; then echo "OK two implementations agree on kappa0 = 13, s = 0, m = 9: $a candidates without point relation"; else echo "FAIL implementations differ kappa0 = 13 ($a, $b)"; fail=1; fi
# 6. counter-checks
check "positive control of the relation test" "$OUT/control.txt" "$HERE/ref/control.txt"
grep -q 'yes .*point relations per colour \[1, 0, 0\]' "$OUT/control.txt" && echo "OK positive control: exactly one point relation, in colour 0" || { echo "FAIL positive control"; fail=1; }
check "falsified: no relation demanded (statistics)" "$OUT/fal_norel.err" "$HERE/ref/fal_norel.err"
if [ -s "$OUT/fal_norel.txt" ]; then echo "OK falsified condition detected: without the point relation $(wc -l < "$OUT/fal_norel.txt") models of (12,1,0,I,12), m = 9 pass all other checks"; else echo "FAIL falsified (no relation) not detected"; fail=1; fi
check "falsified: dim K/K_loc free (statistics)" "$OUT/fal_rfree.err" "$HERE/ref/fal_rfree.err"
k4=$(sed -n 's/.* K4=\([0-9]*\) .*/\1/p' "$OUT/fal_rfree.err" | head -n 1)
if [ "${k4:-0}" -gt 0 ]; then echo "OK falsified condition detected: with dim K/K_loc free, $k4 choices of S at (11,1,1,I,12) carry a genuine point relation (all violate K4)"; else echo "FAIL falsified (rfree) not detected"; fail=1; fi
sed 's/relc0=/relcx=/' "$HERE/ref/k12_r0_9.err" > "$OUT/fal_ref.err"
if cmp -s "$OUT/k12_r0_9.err" "$OUT/fal_ref.err"; then echo "FAIL falsified reference not detected"; fail=1; else echo "OK falsified reference detected"; fi
# 7. register
$PY "$HERE/src/register.py" "$SLOT/register.txt" "$OUT/k12_r0_9.err" "$OUT/k12_r0_10.err" "$OUT/k12_r0_11.err" "$OUT/k12_r1_9.err" "$OUT/k11_r1_9.err" > "$OUT/register.txt"
check "remainder register" "$OUT/register.txt" "$HERE/ref/register.txt"

end=$(date +%s)
echo "wall time $((end - start)) s"
if [ "$fail" = 0 ]; then echo "ALL CHECKS PASSED"; else echo "SOME CHECK FAILED"; fi
exit $fail
