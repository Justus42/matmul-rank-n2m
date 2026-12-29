#!/bin/sh
# Order opus-14-3-h6-fall-zwei.  H6 at 14.3, u = 0, rho' = 1: k = 0 in Fall I and Fall II.
# Steps:
#  1. SHA256SUMS over sources and references.
#  2. brent_n.cpp (generalisation of ../opus-14-3-h6-saettigt/src/brent.cpp to kappa0 inactives and
#     dim Q <= 8) gives byte for byte the output of the original on a sample of the saturated models
#     (one and two Y points, target 5 and the weakened target 3).
#  3. Fall II, row (12,1,1,II,13): fall2.py over all supports m = 9, ..., 12 (Lemma Z2 of the report):
#     no inactive model; statistics against ref/.  Falsified conditions (only one alpha with
#     alpha(P1) = 0 imposed; Hilfssatz 2 dropped) against ref/; positive control of the relation test.
#  4. k = 0, Fall I: samples of inactive models (kzero.py) for (8,0,3,I,12), (8,0,3,I,13),
#     (9,0,3,I,13), (10,0,2,I,13) reproduced against ref/; the stored sample for (10,0,2,I,13)
#     re-checked model by model.  Lemma P: rows (6,0,3,I,9) and (7,0,3,I,11) sampled with and
#     without K4 (falsified: without K4 models appear).
#  5. Full Brent test with one slot (tobrent.py, brent_n) on the samples for (9,0,3,I,13) and
#     (10,0,2,I,13): no instance passes; counts against ref/.  Falsified target 3 instead of 7:
#     solutions appear.
#  6. Remainder register against ref/register.txt; a falsified reference is told apart.
# Needs python3 (standard library only), g++ (or $CXX), cmp, awk, sed, sort, uniq, sha256sum.
# No pip install.  At most two jobs at a time.  Writes only into a temporary directory
# (OUT, default mktemp -d).  Return code 0 iff all checks pass.
set -eu
unset PIP_TARGET PYTHONPATH 2>/dev/null || true
HERE=$(cd "$(dirname "$0")" && pwd)
SAT="$HERE/../opus-14-3-h6-saettigt"
RA="$HERE/../opus-14-3-h6-r-alpha"
OUT="${OUT:-$(mktemp -d)}"
PY="python3 -I -B"
CXX="${CXX:-g++}"
fail=0
start=$(date +%s)
echo "output directory: $OUT"
check() {  # name, built file, reference file
  if cmp -s "$2" "$3"; then echo "OK $1"; else echo "FAIL $1"; fail=1; fi
}
(cd "$HERE" && sha256sum -c --quiet SHA256SUMS) && echo "OK SHA256SUMS" || { echo "FAIL SHA256SUMS"; fail=1; }
$CXX -O2 -o "$OUT/brent_n" "$HERE/src/brent_n.cpp"
$CXX -O2 -o "$OUT/brent_o" "$SAT/src/brent.cpp"

# 2. regression of brent_n against the original
(cd "$SAT" && $PY src/stage_bc.py ref/A9.txt > "$OUT/ost9.txt" 2> "$OUT/ost9.err")
"$OUT/brent_o" "$OUT/ost9.txt" 5 0 500 0 > "$OUT/o0.txt" 2> /dev/null &
QD=5 "$OUT/brent_n" "$OUT/ost9.txt" 5 0 500 0 > "$OUT/n0.txt" 2> /dev/null
wait
"$OUT/brent_o" "$OUT/ost9.txt" 5 0 2000 1 > "$OUT/o1.txt" 2> /dev/null &
QD=5 "$OUT/brent_n" "$OUT/ost9.txt" 5 0 2000 1 > "$OUT/n1.txt" 2> /dev/null
wait
"$OUT/brent_o" "$OUT/ost9.txt" 3 0 700 0 > "$OUT/o3.txt" 2> /dev/null &
QD=5 "$OUT/brent_n" "$OUT/ost9.txt" 3 0 700 0 > "$OUT/n3.txt" 2> /dev/null
wait
check "brent_n = brent (one Y point, target 5)" "$OUT/n0.txt" "$OUT/o0.txt"
check "brent_n = brent (two Y points, target 5)" "$OUT/n1.txt" "$OUT/o1.txt"
check "brent_n = brent (one Y point, target 3)" "$OUT/n3.txt" "$OUT/o3.txt"

# 3. Fall II, (12,1,1,II,13)
$PY "$HERE/src/fall2.py" "$SAT/ref/A9.txt" "$SAT/ref/A10.txt" > "$OUT/f2a.txt" 2> "$OUT/fall2_9_10.err" &
$PY "$HERE/src/fall2.py" "$SAT/ref/A11.txt" "$RA/ref/A12_13.txt" > "$OUT/f2b.txt" 2> "$OUT/fall2_11_12.err"
wait
check "fall2 m = 9, 10" "$OUT/fall2_9_10.err" "$HERE/ref/fall2_9_10.err"
check "fall2 m = 11, 12" "$OUT/fall2_11_12.err" "$HERE/ref/fall2_11_12.err"
if [ -s "$OUT/f2a.txt" ] || [ -s "$OUT/f2b.txt" ]; then echo "FAIL fall2: model found"; fail=1; else echo "OK fall2: no inactive model"; fi
NA=1 PARTS=10 PART=0 $PY "$HERE/src/fall2.py" "$SAT/ref/A9.txt" > "$OUT/x1.txt" 2> "$OUT/fal_na1.err" &
WMIN=0 PARTS=10 PART=0 $PY "$HERE/src/fall2.py" "$SAT/ref/A9.txt" > "$OUT/x2.txt" 2> "$OUT/fal_wmin0.err"
wait
check "falsified: one alpha only" "$OUT/fal_na1.err" "$HERE/ref/fal_na1.err"
check "falsified: Hilfssatz 2 dropped" "$OUT/fal_wmin0.err" "$HERE/ref/fal_wmin0.err"
$PY "$HERE/src/control_f2.py" > "$OUT/control_f2.txt"
check "positive control of the relation test with s1" "$OUT/control_f2.txt" "$HERE/ref/control_f2.txt"

# 4. k = 0, Fall I: samples
KZ="$PY $HERE/src/kzero.py"
( NIN=9 R=3 J=13 TRIALS=4000 SEED=1 MAXOUT=100000 $KZ > "$OUT/models_9_0_3.txt"
  NIN=8 R=3 J=13 TRIALS=300 SEED=1 $KZ > "$OUT/models_8_0_3_13.txt"
  NIN=8 R=3 J=12 TRIALS=300 SEED=1 $KZ > "$OUT/models_8_0_3_12.txt" ) &
( NIN=10 R=2 J=13 MODE=target TRIALS=3000000 SEED=1 $KZ > "$OUT/k10_seed1.txt"
  for row in "6 3 9" "7 3 11"; do
    set -- $row
    NIN=$1 R=$2 J=$3 TRIALS=300 SEED=1 MAXOUT=0 $KZ
    NOK4=1 NIN=$1 R=$2 J=$3 TRIALS=300 SEED=1 MAXOUT=0 $KZ
  done > "$OUT/lemma_p_samples.txt" )
wait
for f in models_9_0_3 models_8_0_3_13 models_8_0_3_12 k10_seed1 lemma_p_samples; do
  check "sample $f" "$OUT/$f.txt" "$HERE/ref/$f.txt"
done
if NIN=10 R=2 J=13 CHECK="$HERE/ref/models_10_0_2.txt" $KZ > "$OUT/check10.txt"; then echo "OK stored sample (10,0,2,I,13): $(cat "$OUT/check10.txt")"; else echo "FAIL stored sample (10,0,2,I,13)"; fail=1; fi

# 5. full Brent test with one slot
NIN=9 R=3 $PY "$HERE/src/tobrent.py" "$HERE/ref/models_9_0_3.txt" > "$OUT/bm9.txt"
NIN=10 R=2 $PY "$HERE/src/tobrent.py" "$HERE/ref/models_10_0_2.txt" > "$OUT/bm10.txt"
QD=8 "$OUT/brent_n" "$OUT/bm9.txt" 8 0 1 0 > "$OUT/e9_0.txt" 2> /dev/null &
QD=8 "$OUT/brent_n" "$OUT/bm9.txt" 8 0 1 1 > "$OUT/e9_1.txt" 2> /dev/null
wait
QD=7 "$OUT/brent_n" "$OUT/bm10.txt" 7 0 1 0 > "$OUT/e10_0.txt" 2> /dev/null &
QD=7 "$OUT/brent_n" "$OUT/bm10.txt" 7 0 1 1 > "$OUT/e10_1.txt" 2> /dev/null
wait
awk '{print $6}' "$OUT/e9_0.txt" "$OUT/e9_1.txt" | sed 's/^sup.*/sup/' | sort | uniq -c > "$OUT/brent_9_0_3.txt"
awk '{print $6}' "$OUT/e10_0.txt" "$OUT/e10_1.txt" | sed 's/^sup.*/sup/' | sort | uniq -c > "$OUT/brent_10_0_2.txt"
check "Brent with slot, sample (9,0,3,I,13)" "$OUT/brent_9_0_3.txt" "$HERE/ref/brent_9_0_3.txt"
check "Brent with slot, sample (10,0,2,I,13)" "$OUT/brent_10_0_2.txt" "$HERE/ref/brent_10_0_2.txt"
if awk '$6 !~ /^(sup|excl)/ {bad=1} END {exit bad}' "$OUT/e9_0.txt" "$OUT/e9_1.txt" "$OUT/e10_0.txt" "$OUT/e10_1.txt"; then echo "OK no sampled instance passes the Brent test"; else echo "FAIL an instance passes or aborts"; fail=1; fi
QD=7 "$OUT/brent_n" "$OUT/bm10.txt" 3 0 20 0 > "$OUT/t3.txt" 2> /dev/null
n3=$(awk '$6 ~ /^FOUND/' "$OUT/t3.txt" | wc -l)
if [ "$n3" -gt 0 ]; then echo "OK falsified target 3 (instead of 7): $n3 instances pass"; else echo "FAIL falsified target 3 not detected"; fail=1; fi

# 6. register
$PY "$HERE/src/register.py" "$RA/ref/register.txt" "$OUT/fall2_9_10.err" "$OUT/fall2_11_12.err" > "$OUT/register.txt"
check "remainder register" "$OUT/register.txt" "$HERE/ref/register.txt"
sed 's/^open rows: 82$/open rows: 81/' "$HERE/ref/register.txt" > "$OUT/register_bad.txt"
if cmp -s "$OUT/register.txt" "$OUT/register_bad.txt"; then echo "FAIL falsified reference not detected"; fail=1; else echo "OK falsified reference detected"; fi

end=$(date +%s)
echo "wall time $((end - start)) s"
if [ $fail -eq 0 ]; then echo "ALL CHECKS PASSED"; else echo "SOME CHECKS FAILED"; fi
exit $fail
