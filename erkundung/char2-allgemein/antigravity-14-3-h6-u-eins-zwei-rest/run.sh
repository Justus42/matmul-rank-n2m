#!/bin/sh
# POSIX verifier for antigravity-14-3-h6-u-eins-zwei-rest.
# Writes ONLY to a temporary directory (never into this folder).
# Runs with at most 2 parallel jobs, well under 30 minutes on 2 cores.
set -eu

unset PIP_TARGET
unset PYTHONPATH

DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
PREV="$DIR/../antigravity-14-3-h6-u-eins-zwei"
SRC="$DIR/src"
REF="$DIR/ref"
CXX="${CXX:-g++}"
PY="python3 -I -B"

BUILD=$(mktemp -d)
trap 'rm -rf "$BUILD"' EXIT

echo "[1/5] Compiling t1_satzp.cpp..."
"$CXX" -O3 -std=c++17 "$SRC/t1_satzp.cpp" -o "$BUILD/t1_satzp"

echo "[2/5] Verifying (rho'=1, kappa0=13) exclusion, kappa0=14 b_in nuance, and Q_z splitting..."
$PY "$SRC/verify_rho1_k13.py" > "$BUILD/rho1_k13.txt"
cmp "$BUILD/rho1_k13.txt" "$REF/rho1_k13.txt"
$PY "$PREV/src/verify_qz_s1.py" > "$BUILD/qz_s1.txt"
cmp "$BUILD/qz_s1.txt" "$PREV/ref/qz_s1.txt"
echo "rho1_k13.txt and qz_s1.txt OK"

echo "[3/5] Verifying Satz P on u=2, theta=2 (120 masks) and u=2, theta=4 (with counter-test in parallel)..."
$PY "$SRC/verify_satzp_120.py" > "$BUILD/satzp_120.txt"
cmp "$BUILD/satzp_120.txt" "$REF/satzp_120.txt"
$PY "$SRC/verify_u2_th4.py" > "$BUILD/u2_th4.txt" & P0=$!
$PY "$SRC/verify_u2_th4.py" --false-no-k6 > "$BUILD/false_nok6.txt" & P1=$!
wait "$P0" "$P1"
cmp "$BUILD/u2_th4.txt" "$REF/u2_th4.txt"
echo "satzp_120.txt and u2_th4.txt OK"

echo "[4/5] Running T1 + Satz P (single pass) with kappa0max=(11,12,14,12) for u=1 and u=2..."
$PY "$SRC/feed_t1_p.py" 1 | "$BUILD/t1_satzp" --dump-file "$BUILD/surv_u1.txt" > "$BUILD/t1p_u1.all" & P0=$!
$PY "$SRC/feed_t1_p.py" 2 | "$BUILD/t1_satzp" --dump-file "$BUILD/surv_u2.txt" > "$BUILD/t1p_u2.all" & P1=$!
wait "$P0" "$P1"
grep "^T1P " "$BUILD/t1p_u1.all" > "$BUILD/t1p_u1.txt"
grep "^T1P " "$BUILD/t1p_u2.all" > "$BUILD/t1p_u2.txt"
cmp "$BUILD/t1p_u1.txt" "$REF/t1p_u1.txt"
cmp "$BUILD/t1p_u2.txt" "$REF/t1p_u2.txt"
$PY "$SRC/intersect_kmc_det.py" 1 "$BUILD/surv_u1.txt" > "$BUILD/t1p_kmc_u1.txt" & P0=$!
$PY "$SRC/intersect_kmc_det.py" 2 "$BUILD/surv_u2.txt" > "$BUILD/t1p_kmc_u2.txt" & P1=$!
wait "$P0" "$P1"
cmp "$BUILD/t1p_kmc_u1.txt" "$REF/t1p_kmc_u1.txt"
cmp "$BUILD/t1p_kmc_u2.txt" "$REF/t1p_kmc_u2.txt"
echo "t1p_u1.txt, t1p_u2.txt, t1p_kmc_u1.txt, and t1p_kmc_u2.txt OK"

echo "[5/5] Checking falsified counter-tests..."
# (a) Relaxing n=(3,3,3) to n=(3,4,3) at m=9 must yield a raw-K4 passer
$PY "$SRC/verify_rho1_k13.py" --false-n343 > "$BUILD/false_n343.txt"
grep -q "ok=True" "$BUILD/false_n343.txt"
# (b) Skipping lower-bit GF(2) reduction must corrupt rB (18 -> 19..22)
$PY "$SRC/verify_rho1_k13.py" --false-badred > "$BUILD/false_badred.txt"
grep -q "(False, 19," "$BUILD/false_badred.txt"
# (c) Allowing q = p1^p2 in Satz P (P-d) must let all 120 masks at u=2, theta=2 survive
$PY "$SRC/verify_satzp_120.py" --false-allow-third > "$BUILD/false_third.txt"
grep -q "surviving_SatzP=120" "$BUILD/false_third.txt"
# (d) Dropping K6 in Row B at u=2, theta=4 (already computed in step 3) must yield 64 spurious survivors
grep -q "rowB_surviving=64" "$BUILD/false_nok6.txt"
# (e) Flipping Satz P (P-a) on u=1, theta=2 must keep all 1404 masks at n=1 instead of 828
$PY "$SRC/feed_t1_p.py" 1 0 2 | "$BUILD/t1_satzp" --false-pa > "$BUILD/false_pa.txt"
grep -q "T1P u=1 th=2 n=1 prev=1 new=1 masks=1404" "$BUILD/false_pa.txt"
# (f) Disabling Satz P on u=2, theta=2 must keep all 120 masks at n=1 instead of 0
$PY "$SRC/feed_t1_p.py" 2 0 2 | "$BUILD/t1_satzp" --no-satzp > "$BUILD/false_nosatzp.txt"
grep -q "T1P u=2 th=2 n=1 prev=1 new=1 masks=120" "$BUILD/false_nosatzp.txt"
# (g) Tampered reference must be rejected by cmp
sed 's/rowB_surviving=0/rowB_surviving=1/' "$REF/u2_th4.txt" > "$BUILD/tampered.txt"
if cmp -s "$REF/u2_th4.txt" "$BUILD/tampered.txt"; then
  echo "FAIL: tampered reference was not detected!" >&2
  exit 1
fi
echo "All falsified counter-tests detected as expected."
echo "ALL CHECKS PASSED."
