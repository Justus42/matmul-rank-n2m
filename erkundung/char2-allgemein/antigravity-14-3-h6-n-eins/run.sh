#!/bin/sh
# POSIX verifier for antigravity-14-3-h6-n-eins.
# Writes ONLY to a temporary directory (never into this folder).
# Runs with at most 2 parallel jobs, well under 30 minutes on 2 cores.
set -eu

unset PIP_TARGET
unset PYTHONPATH

DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
SRC="$DIR/src"
REF="$DIR/ref"
CXX="${CXX:-g++}"
PY="python3 -I -B"

BUILD=$(mktemp -d)
trap 'rm -rf "$BUILD"' EXIT

echo "[1/5] Compiling coupled_u1_n1, u0_n2, u0_n1..."
"$CXX" -O3 -std=c++17 "$SRC/coupled_u1_n1.cpp" -o "$BUILD/coupled_u1_n1"
"$CXX" -O3 -std=c++17 "$SRC/u0_n2.cpp" -o "$BUILD/u0_n2"
"$CXX" -O3 -std=c++17 "$SRC/u0_n1.cpp" -o "$BUILD/u0_n1"

echo "[2/5] Generating streams and verifying independent pure-Python certificates..."
$PY "$SRC/feed_u1_n1.py" --theta 3 > "$BUILD/u1_th3.txt" & P0=$!
$PY "$SRC/feed_u1_n1.py" --theta 2 > "$BUILD/u1_th2.txt" & P1=$!
wait "$P0" "$P1"
$PY "$SRC/feed_u0.py" n2 > "$BUILD/u0_n2.txt" & P0=$!
$PY "$SRC/feed_u0.py" n1 > "$BUILD/u0_n1.txt" & P1=$!
wait "$P0" "$P1"
$PY "$SRC/verify_indep_py.py" > "$BUILD/indep_py.txt"
cmp "$BUILD/indep_py.txt" "$REF/indep_py.txt"
echo "indep_py.txt OK"

echo "[3/5] Verifying coupled image-space lift (u=1, rho'=0, n=1)..."
"$BUILD/coupled_u1_n1" < "$BUILD/u1_th3.txt" > "$BUILD/coupled_u1_th3.txt" & P0=$!
"$BUILD/coupled_u1_n1" < "$BUILD/u1_th2.txt" > "$BUILD/coupled_u1_th2.txt" & P1=$!
wait "$P0" "$P1"
cmp "$BUILD/coupled_u1_th3.txt" "$REF/coupled_u1_th3.txt"
cmp "$BUILD/coupled_u1_th2.txt" "$REF/coupled_u1_th2.txt"
echo "coupled_u1_th3.txt and coupled_u1_th2.txt OK"

echo "[4/5] Verifying u=0 (n=2 KMC-f/SatzP/D1/UC1-3, n=1 T3+SatzP/D1)..."
"$BUILD/u0_n2" --no-uc < "$BUILD/u0_n2.txt" > "$BUILD/u0_n2_kmcf.txt" & P0=$!
"$BUILD/u0_n2" --no-uc --d1 < "$BUILD/u0_n2.txt" > "$BUILD/u0_n2_kmcf_d1.txt" & P1=$!
wait "$P0" "$P1"
"$BUILD/u0_n2" --only-dj1 --d1 < "$BUILD/u0_n2.txt" > "$BUILD/u0_n2_dj1_d1.txt" & P0=$!
(
  "$BUILD/u0_n1" < "$BUILD/u0_n1.txt" > "$BUILD/u0_n1_t3.txt"
  "$BUILD/u0_n1" --d1 < "$BUILD/u0_n1.txt" > "$BUILD/u0_n1_t3_d1.txt"
) & P1=$!
wait "$P0" "$P1"
cmp "$BUILD/u0_n2_kmcf.txt" "$REF/u0_n2_kmcf.txt"
cmp "$BUILD/u0_n2_kmcf_d1.txt" "$REF/u0_n2_kmcf_d1.txt"
cmp "$BUILD/u0_n2_dj1_d1.txt" "$REF/u0_n2_dj1_d1.txt"
cmp "$BUILD/u0_n1_t3.txt" "$REF/u0_n1_t3.txt"
cmp "$BUILD/u0_n1_t3_d1.txt" "$REF/u0_n1_t3_d1.txt"
echo "u0_n2 and u0_n1 references OK"

echo "[5/5] Checking falsified counter-tests..."
$PY "$SRC/feed_u1_n1.py" --theta 3 --delta 122 > "$BUILD/u1_th3_122.txt"
# (a) Dropping Brent check on u=1, theta=3, delta=122 must leave 756 spurious survivors
"$BUILD/coupled_u1_n1" --no-brent < "$BUILD/u1_th3_122.txt" > "$BUILD/false_nobrent.txt" & P0=$!
# (b) Dropping f-contraction on u=0, n=2 must leave 459 survivors instead of 174
"$BUILD/u0_n2" --no-uc --no-f < "$BUILD/u0_n2.txt" > "$BUILD/false_u0_nof.txt" & P1=$!
wait "$P0" "$P1"
grep -q "COUPLED th=3 delta=122 in=828 surv=756 lim=0" "$BUILD/false_nobrent.txt"
grep -q "TOTAL in=465 satzp=459 kmcf=459 dJ0=459 dJ1=459 surv=459" "$BUILD/false_u0_nof.txt"

# (c) Disabling Satz P on u=0, n=1 must keep 90 (1,4,1) instances instead of 54
"$BUILD/u0_n1" --no-satzp < "$BUILD/u0_n1.txt" > "$BUILD/false_u0n1_nosp.txt" & P0=$!
# (d) Pure-Python --false-no-f must let u=0, n=2 mask id=0 pass
$PY "$SRC/verify_indep_py.py" --false-no-f > "$BUILD/false_py_nof.txt" & P1=$!
wait "$P0" "$P1"
N141=$(grep -c "PAT (1,4,1):" "$BUILD/false_u0n1_nosp.txt" || true)
[ "$N141" -eq 9 ]
grep -q "u0_n2_cert_id0 delta=220 pl=(1, 1) nk=6 use_f=False surv_dJ=\[1, 1, 1, 1, 1, 0, 1\]" "$BUILD/false_py_nof.txt"

# (e) Pure-Python --false-no-d1 must let u=0, n=2 mask id=411 pass
$PY "$SRC/verify_indep_py.py" --false-no-d1 > "$BUILD/false_py_nod1.txt"
grep -q "u0_n2_cert_d1_id411 delta=022 pl=(1, 1) nsels=8 pass_no_d1=8 use_d1=False pass_d1=8" "$BUILD/false_py_nod1.txt"

# (f) Tampered reference must be rejected by cmp
sed 's/surv=0/surv=1/' "$REF/coupled_u1_th3.txt" > "$BUILD/tampered.txt"
if cmp -s "$REF/coupled_u1_th3.txt" "$BUILD/tampered.txt"; then
  echo "FAIL: tampered reference was not detected!" >&2
  exit 1
fi
echo "All falsified counter-tests detected as expected."
echo "ALL CHECKS PASSED."
