#!/bin/sh
# POSIX verifier for antigravity-14-3-h6-u-eins-zwei.
# Runs with at most 2 parallel jobs, well under 30 minutes on 2 cores.
# Set FULL=1 to also run the full 37,396-model s_* = 0 Brent sweeps for u=1 and u=2.
set -eu

unset PIP_TARGET
unset PYTHONPATH

DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
SAT="$DIR/../opus-14-3-h6-saettigt"
BUILD="$DIR/build"
REF="$DIR/ref"
CXX="${CXX:-g++}"
PY="python3 -I -B"

rm -rf "$BUILD"
mkdir -p "$BUILD"

echo "[1/7] Compiling C++ programs..."
"$CXX" -O3 -std=c++17 "$DIR/src/brent_u12.cpp" -o "$BUILD/brent_u12"
"$CXX" -O3 -std=c++17 "$DIR/src/t1_fast.cpp" -o "$BUILD/t1_fast"
"$CXX" -O3 -std=c++17 "$DIR/src/t1_filter.cpp" -o "$BUILD/t1_filter"

echo "[2/7] Rebuilding saturated s_* = 0 inactive models (SHA-256 check)..."
$PY "$SAT/src/stage_bc.py" "$SAT/ref/A9.txt" "$SAT/ref/A10.txt" "$SAT/ref/A11.txt" "$SAT/ref/A12.txt" > "$BUILD/models.txt" 2> "$BUILD/stage_bc.err"
MSHA=$(sha256sum "$BUILD/models.txt" | awk '{print $1}')
ESHA=$(cat "$SAT/ref/models.sha256")
if [ "$MSHA" != "$ESHA" ]; then
  echo "FAIL: models.txt sha256 mismatch: $MSHA != $ESHA" >&2
  exit 1
fi
echo "models.txt sha256 OK: $MSHA"

echo "[3/7] Checking Q_z splitting (s_* = 1) and analytical rho'=1,2 bounds..."
$PY "$DIR/src/verify_qz_s1.py" > "$BUILD/qz_s1.txt"
cmp "$BUILD/qz_s1.txt" "$REF/qz_s1.txt"
$PY "$DIR/src/verify_rho12.py" > "$BUILD/rho12.txt"
cmp "$BUILD/rho12.txt" "$REF/rho12.txt"
echo "qz_s1.txt and rho12.txt OK"

echo "[4/7] Width-zero Brent tests (s_* = 0): cross-check u=0, samples u=1,2, Python ref..."
"$BUILD/brent_u12" "$BUILD/models.txt" 0 5 0 100 > "$BUILD/s0_u0_sample.txt"
cmp "$BUILD/s0_u0_sample.txt" "$REF/s0_u0_sample.txt"
"$BUILD/brent_u12" "$BUILD/models.txt" 1 5 0 20 > "$BUILD/s0_u1_sample.txt" &
PID1=$!
"$BUILD/brent_u12" "$BUILD/models.txt" 2 5 0 20 > "$BUILD/s0_u2_sample.txt" &
PID2=$!
wait "$PID1" "$PID2"
cmp "$BUILD/s0_u1_sample.txt" "$REF/s0_u1_sample.txt"
cmp "$BUILD/s0_u2_sample.txt" "$REF/s0_u2_sample.txt"
$PY "$DIR/src/brent_u12_ref.py" "$BUILD/models.txt" > "$BUILD/brent_ref.txt"
cmp "$BUILD/brent_ref.txt" "$REF/brent_ref.txt"
echo "Brent samples and Python ref OK"

if [ "${FULL:-0}" = "1" ]; then
  echo "[4b] FULL=1: running full 37,396-model s_* = 0 sweeps for u=1 and u=2 (2 jobs at a time)..."
  : > "$BUILD/s0_u2.parts.txt"
  "$BUILD/brent_u12" "$BUILD/models.txt" 2 5 0 4 > "$BUILD/u2.0" & P0=$!
  "$BUILD/brent_u12" "$BUILD/models.txt" 2 5 1 4 > "$BUILD/u2.1" & P1=$!
  wait "$P0" "$P1"
  "$BUILD/brent_u12" "$BUILD/models.txt" 2 5 2 4 > "$BUILD/u2.2" & P0=$!
  "$BUILD/brent_u12" "$BUILD/models.txt" 2 5 3 4 > "$BUILD/u2.3" & P1=$!
  wait "$P0" "$P1"
  cat "$BUILD/u2.0" "$BUILD/u2.1" "$BUILD/u2.2" "$BUILD/u2.3" > "$BUILD/s0_u2.parts.txt"
  cmp "$BUILD/s0_u2.parts.txt" "$REF/s0_u2.parts.txt"

  "$BUILD/brent_u12" "$BUILD/models.txt" 1 5 0 4 > "$BUILD/u1.0" & P0=$!
  "$BUILD/brent_u12" "$BUILD/models.txt" 1 5 1 4 > "$BUILD/u1.1" & P1=$!
  wait "$P0" "$P1"
  "$BUILD/brent_u12" "$BUILD/models.txt" 1 5 2 4 > "$BUILD/u1.2" & P0=$!
  "$BUILD/brent_u12" "$BUILD/models.txt" 1 5 3 4 > "$BUILD/u1.3" & P1=$!
  wait "$P0" "$P1"
  cat "$BUILD/u1.0" "$BUILD/u1.1" "$BUILD/u1.2" "$BUILD/u1.3" > "$BUILD/s0_u1.parts.txt"
  cmp "$BUILD/s0_u1.parts.txt" "$REF/s0_u1.parts.txt"
  echo "FULL u=1 and u=2 s_* = 0 sweeps match ref byte-for-byte!"
fi

echo "[5/7] T1 budget capacity test with tightened kappa0 bounds (11, 13, 14, 12)..."
$PY "$DIR/src/feed_t1.py" 1 | "$BUILD/t1_fast" | grep "^T1 " > "$BUILD/t1_u1.txt" & P0=$!
$PY "$DIR/src/feed_t1.py" 2 | "$BUILD/t1_fast" | grep "^T1 " > "$BUILD/t1_u2.txt" & P1=$!
wait "$P0" "$P1"
cmp "$BUILD/t1_u1.txt" "$REF/t1_u1.txt"
cmp "$BUILD/t1_u2.txt" "$REF/t1_u2.txt"

$PY "$DIR/src/feed_t1.py" 1 | "$BUILD/t1_fast" --k12-rho0 | grep "^T1 " > "$BUILD/t1_u1_k12.txt" & P0=$!
$PY "$DIR/src/feed_t1.py" 2 | "$BUILD/t1_fast" --k12-rho0 | grep "^T1 " > "$BUILD/t1_u2_k12.txt" & P1=$!
wait "$P0" "$P1"
cmp "$BUILD/t1_u1_k12.txt" "$REF/t1_u1_k12.txt"
cmp "$BUILD/t1_u2_k12.txt" "$REF/t1_u2_k12.txt"
echo "t1_u1, t1_u2, and rho'=1,2 isolation tables OK"

echo "[6/7] Intersecting T1_new with UC1 (n=1) and KMC (n>=2)..."
$PY "$DIR/src/feed_t1.py" 1 | "$BUILD/t1_filter" > "$BUILD/surv_u1.txt" & P0=$!
$PY "$DIR/src/feed_t1.py" 2 | "$BUILD/t1_filter" > "$BUILD/surv_u2.txt" & P1=$!
wait "$P0" "$P1"
$PY "$DIR/src/intersect_kmc.py" 1 "$BUILD/surv_u1.txt" > "$BUILD/t1_kmc_u1.txt" & P0=$!
$PY "$DIR/src/intersect_kmc.py" 2 "$BUILD/surv_u2.txt" > "$BUILD/t1_kmc_u2.txt" & P1=$!
wait "$P0" "$P1"
cmp "$BUILD/t1_kmc_u1.txt" "$REF/t1_kmc_u1.txt"
cmp "$BUILD/t1_kmc_u2.txt" "$REF/t1_kmc_u2.txt"
echo "T1_new intersect (UC1/KMC) OK"

echo "[7/7] Falsified counter-tests..."
# (a) Q_z with p == q allowed must produce false solutions at u=2 (40/882) and break uniqueness at u=1
$PY "$DIR/src/verify_qz_s1.py" --false-pq > "$BUILD/false_pq.txt"
grep -q "u2=40/882" "$BUILD/false_pq.txt"
grep -q "forced_unique=False" "$BUILD/false_pq.txt"
# (b) Q_z dropping c != c* equations must pass every config
$PY "$DIR/src/verify_qz_s1.py" --false-drop > "$BUILD/false_drop.txt"
grep -q "u2=882/882" "$BUILD/false_drop.txt"
# (c) Affine overlap bound fails at k = 5 (min_nonzero_overlap=0), showing k <= 4 is required
$PY "$DIR/src/verify_rho12.py" --false-k5 > "$BUILD/false_k5.txt"
grep -q "k=5: subs=155 min_nonzero_overlap=0" "$BUILD/false_k5.txt"
# (d) Weakened Brent target 2 finds solutions in Python ref (already checked in brent_ref.txt)
grep -q "tgt=2 res=FOUND" "$BUILD/brent_ref.txt"
# (e) Tampered reference summary (replacing other=0 with other=1) must be rejected by cmp
sed 's/other=0/other=1/' "$REF/s0_u2_sample.txt" > "$BUILD/tampered.txt"
if cmp -s "$BUILD/s0_u2_sample.txt" "$BUILD/tampered.txt"; then
  echo "FAIL: tampered reference was not detected!" >&2
  exit 1
fi
echo "All falsified counter-tests detected as expected."
echo "ALL CHECKS PASSED."
