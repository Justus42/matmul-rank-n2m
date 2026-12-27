#!/bin/sh
# POSIX verifier for antigravity-14-3-h6-rho-null.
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

echo "[1/5] Compiling kmcf_n23, uc123_n2, t3_satzp_n1..."
"$CXX" -O3 -std=c++17 "$SRC/kmcf_n23.cpp" -o "$BUILD/kmcf_n23"
"$CXX" -O3 -std=c++17 "$SRC/uc123_n2.cpp" -o "$BUILD/uc123_n2"
"$CXX" -O3 -std=c++17 "$SRC/t3_satzp_n1.cpp" -o "$BUILD/t3_satzp_n1"

echo "[2/5] Generating rho'=0 streams (all delta types, n=3, n=2, n=1)..."
$PY "$SRC/feed_rho0_raw.py" n3 > "$BUILD/raw_n3.txt" & P0=$!
$PY "$SRC/feed_rho0_raw.py" n2 > "$BUILD/raw_n2.txt" & P1=$!
wait "$P0" "$P1"
$PY "$SRC/feed_rho0_raw.py" n1 > "$BUILD/raw_n1.txt" & P0=$!
$PY "$SRC/verify_indep_py.py" > "$BUILD/indep_py.txt" & P1=$!
wait "$P0" "$P1"
cmp "$BUILD/indep_py.txt" "$REF/indep_py.txt"
echo "indep_py.txt OK"

echo "[3/5] Verifying KMC-f (n=3, n=2)..."
"$BUILD/kmcf_n23" < "$BUILD/raw_n3.txt" > "$BUILD/kmcf_n3.txt" & P0=$!
"$BUILD/kmcf_n23" < "$BUILD/raw_n2.txt" > "$BUILD/kmcf_n2.txt" & P1=$!
wait "$P0" "$P1"
cmp "$BUILD/kmcf_n3.txt" "$REF/kmcf_n3.txt"
cmp "$BUILD/kmcf_n2.txt" "$REF/kmcf_n2.txt"
echo "kmcf_n3.txt and kmcf_n2.txt OK"

echo "[4/5] Verifying UC123 (n=2) and T3+SatzP (n=1)..."
"$BUILD/uc123_n2" < "$BUILD/raw_n2.txt" > "$BUILD/uc123_n2.txt" & P0=$!
"$BUILD/t3_satzp_n1" < "$BUILD/raw_n1.txt" > "$BUILD/t3_satzp_n1.txt" & P1=$!
wait "$P0" "$P1"
cmp "$BUILD/uc123_n2.txt" "$REF/uc123_n2.txt"
cmp "$BUILD/t3_satzp_n1.txt" "$REF/t3_satzp_n1.txt"
echo "uc123_n2.txt and t3_satzp_n1.txt OK"

echo "[5/5] Checking falsified counter-tests..."
# Prepare single-delta slices (delta=122) for fast counter-tests
$PY "$SRC/feed_rho0_raw.py" n2 --delta 122 > "$BUILD/raw_n2_122.txt" & P0=$!
$PY "$SRC/feed_rho0_raw.py" th3n1 --delta 122 > "$BUILD/raw_th3n1_122.txt" & P1=$!
wait "$P0" "$P1"

# (a) Dropping f-contraction in KMC-f on n=3 must leave all 234 per delta surviving
"$BUILD/kmcf_n23" --no-f < "$BUILD/raw_n3.txt" > "$BUILD/false_nof.txt" & P0=$!
# (b) Dropping C0 intersection in KMC-f on n=3 must leave all 234 per delta at dimJ=2
"$BUILD/kmcf_n23" --no-c0 < "$BUILD/raw_n3.txt" > "$BUILD/false_noc0.txt" & P1=$!
wait "$P0" "$P1"
grep -q "KMCF th=3 delta=122 n=3 kmc_in=612 satzp=234 surv=234 " "$BUILD/false_nof.txt"
grep -q "KMCF th=3 delta=122 n=3 kmc_in=612 satzp=234 surv=234 by_dJ=(0,0,234)" "$BUILD/false_noc0.txt"

# (c) Pure-Python --false-no-f must let concrete n=3 mask #1 pass
$PY "$SRC/verify_indep_py.py" --false-no-f > "$BUILD/false_py_nof.txt" & P0=$!
# (d) Dropping UC3 on n=2 (delta=122) must leave 396 spurious survivors instead of 0
"$BUILD/uc123_n2" --no-uc3 < "$BUILD/raw_n2_122.txt" > "$BUILD/false_nouc3.txt" & P1=$!
wait "$P0" "$P1"
grep -q "n3_cert_mask1 use_f=False pass=True" "$BUILD/false_py_nof.txt"
grep -q "UC123_N2 th=3 delta=122 kmc_in=4362 satzp=3420 kmcf_dJ1=2772 surv=396 skipped=0" "$BUILD/false_nouc3.txt"

# (e) Disabling Satz P on th=3, delta=122, n=1 must change survival count (828 -> 756 when enabled)
"$BUILD/t3_satzp_n1" --no-satzp < "$BUILD/raw_th3n1_122.txt" > "$BUILD/false_nosp.txt" & P0=$!
# (f) Lowering need from 7 to 6 on th=3, delta=122, n=1 must change survival count
"$BUILD/t3_satzp_n1" --need 6 < "$BUILD/raw_th3n1_122.txt" > "$BUILD/false_need6.txt" & P1=$!
wait "$P0" "$P1"
if grep -q "T3P th=3 delta=122 uc1_in=828 satzp=828 surv=756" "$BUILD/false_nosp.txt"; then
  echo "FAIL: --no-satzp matched exact count 756!" >&2
  exit 1
fi
if grep -q "T3P th=3 delta=122 uc1_in=828 satzp=828 surv=756" "$BUILD/false_need6.txt"; then
  echo "FAIL: --need 6 matched exact count 756!" >&2
  exit 1
fi
echo "false_nosp: $(head -n 1 "$BUILD/false_nosp.txt")"
echo "false_need6: $(head -n 1 "$BUILD/false_need6.txt")"

# (g) Tampered reference must be rejected by cmp
sed 's/surv=0/surv=1/' "$REF/kmcf_n3.txt" > "$BUILD/tampered.txt"
if cmp -s "$REF/kmcf_n3.txt" "$BUILD/tampered.txt"; then
  echo "FAIL: tampered reference was not detected!" >&2
  exit 1
fi
echo "All falsified counter-tests detected as expected."
echo "ALL CHECKS PASSED."
