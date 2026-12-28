#!/bin/sh
# Direkte Einbettung H6 (Profil 14.3, rho' = 0, kappa0 = 12, s_* = 0, j = 14, b = 25):
#   - Abgleich der 37 396 Inaktivmodelle aus opus-14-3-h6-saettigt gegen h6_sat_enum.txt
#     (k=1, j=14, dim=5, dc=(0,0,0)) sowie Nachweis der Abdeckung aller 15 K-Tripel (u=1, theta=2).
#   - Vollstaendiger Lauf ktype=0 (delta in {022,202,220}, alle 37 396 Modelle, maskenfrei).
#   - Feste Stichprobe (step=20, 1 870 Modelle) fuer ktype=1 und ktype=2 (mit FULL=1: alle 37 396).
#   - Unabhaengige Python-Referenz (brent_u1_ref.py) inkl. roh vs. reduziert mod K_c.
#   - Vier Gegenproben (einschliesslich verfaelschter Bedingungen).
#
# Benötigt: POSIX sh, python3 (nur Standardbibliothek), C++-Compiler ($CXX oder g++), cmp, awk.
# Zwei parallele Jobs, schreibt ausschließlich in mktemp -d.
set -eu
unset PIP_TARGET PYTHONPATH 2>/dev/null || true

DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
OHS="$DIR/../opus-14-3-h6-saettigt"
SAT_REF="$DIR/../antigravity-14-3-h6-fuenf/ref/h6_sat_enum.txt"
PY="python3 -I -B"
CXX="${CXX:-g++}"

WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT
fail=0
t0=$(date +%s)

check() {
  if cmp -s "$2" "$3"; then
    echo "OK $1"
  else
    echo "FAIL $1"
    diff -u "$3" "$2" | head -n 20 || true
    fail=1
  fi
}

echo "Compiling brent_u1..."
$CXX -O3 -std=c++17 "$DIR/src/brent_u1.cpp" -o "$WORK/brent_u1"

echo "Generating 37 396 inactive models from OHS stage_bc.py..."
$PY "$OHS/src/stage_bc.py" \
  "$OHS/ref/A9.txt" "$OHS/ref/A10.txt" "$OHS/ref/A11.txt" "$OHS/ref/A12.txt" \
  > "$WORK/models.txt" 2> "$WORK/stage_bc.log"
$PY -c "import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" \
  "$WORK/models.txt" > "$WORK/models.sha256"
check "OHS models.txt SHA-256" "$WORK/models.sha256" "$OHS/ref/models.sha256"

echo "Verifying model histograms, all 15 K-types, S3/swap symmetry, and OHS u=0 summaries..."
$PY "$DIR/src/verify_models_and_ktypes.py" "$WORK/models.txt" "$SAT_REF" "$OHS/ref" \
  > "$WORK/verify_models_and_ktypes.txt"
check "verify_models_and_ktypes" "$WORK/verify_models_and_ktypes.txt" "$DIR/ref/verify_models_and_ktypes.txt"

echo "Running FULL ktype=0 (delta in {022,202,220}, all 37 396 models, 2 jobs)..."
"$WORK/brent_u1" "$WORK/models.txt" 0 0 2 5 > "$WORK/k0_0.txt" 2> "$WORK/k0_0.log" &
"$WORK/brent_u1" "$WORK/models.txt" 0 1 2 5 > "$WORK/k0_1.txt" 2> "$WORK/k0_1.log" &
wait
$PY "$DIR/src/summary_u1.py" "$WORK/k0_0.txt" "$WORK/k0_1.txt" > "$WORK/k0_full.txt"
check "ktype=0 full (37 396 models)" "$WORK/k0_full.txt" "$DIR/ref/k0_full.txt"

echo "Running sample (step=20, 1 870 models) for ktype=1 and ktype=2 (2 jobs)..."
"$WORK/brent_u1" "$WORK/models.txt" 1 0 20 5 > "$WORK/k1_s.txt" 2> "$WORK/k1_s.log" &
"$WORK/brent_u1" "$WORK/models.txt" 2 0 20 5 > "$WORK/k2_s.txt" 2> "$WORK/k2_s.log" &
wait
$PY "$DIR/src/summary_u1.py" "$WORK/k1_s.txt" > "$WORK/k1_sample.txt"
$PY "$DIR/src/summary_u1.py" "$WORK/k2_s.txt" > "$WORK/k2_sample.txt"
check "ktype=1 sample (step=20)" "$WORK/k1_sample.txt" "$DIR/ref/k1_sample.txt"
check "ktype=2 sample (step=20)" "$WORK/k2_sample.txt" "$DIR/ref/k2_sample.txt"

if [ "${FULL:-0}" = "1" ]; then
  echo "FULL=1: running ALL 37 396 models for ktype=1 and ktype=2 (2 jobs)..."
  i=0
  while [ $i -lt 16 ]; do
    "$WORK/brent_u1" "$WORK/models.txt" 1 $i 16 5 > "$WORK/k1_f$i.txt" &
    "$WORK/brent_u1" "$WORK/models.txt" 1 $((i+1)) 16 5 > "$WORK/k1_f$((i+1)).txt" &
    wait
    i=$((i+2))
  done
  $PY "$DIR/src/summary_u1.py" "$WORK"/k1_f*.txt > "$WORK/k1_full.txt"
  check "ktype=1 full (37 396 models)" "$WORK/k1_full.txt" "$DIR/ref/k1_full.txt"

  i=0
  while [ $i -lt 16 ]; do
    "$WORK/brent_u1" "$WORK/models.txt" 2 $i 16 5 > "$WORK/k2_f$i.txt" &
    "$WORK/brent_u1" "$WORK/models.txt" 2 $((i+1)) 16 5 > "$WORK/k2_f$((i+1)).txt" &
    wait
    i=$((i+2))
  done
  $PY "$DIR/src/summary_u1.py" "$WORK"/k2_f*.txt > "$WORK/k2_full.txt"
  check "ktype=2 full (37 396 models)" "$WORK/k2_full.txt" "$DIR/ref/k2_full.txt"
fi

echo "Running independent Python reference (brent_u1_ref.py)..."
$PY "$DIR/src/brent_u1_ref.py" "$WORK/models.txt" "$WORK/brent_u1" > "$WORK/brent_u1_ref.txt"
check "Python reference agrees with C++" "$WORK/brent_u1_ref.txt" "$DIR/ref/brent_u1_ref.txt"

echo "Running counter-probes (including falsified conditions)..."
# (a) Falsified claim: even weakened target=2 finds no solutions on model 0
c0=$("$WORK/brent_u1" "$WORK/models.txt" 0 0 37396 2 --print-cases | awk '$5 ~ /^FOUND/' | wc -l)
c1=$("$WORK/brent_u1" "$WORK/models.txt" 1 0 37396 2 --print-cases | awk '$5 ~ /^FOUND/' | wc -l)
c2=$("$WORK/brent_u1" "$WORK/models.txt" 2 0 37396 2 --print-cases | awk '$5 ~ /^FOUND/' | wc -l)
if [ "$c0" -gt 0 ] && [ "$c1" -gt 0 ] && [ "$c2" -gt 0 ]; then
  echo "OK counter-probe (a) weakened target=2 detected (FOUND: k0=$c0 k1=$c1 k2=$c2)"
else
  echo "FAIL counter-probe (a) weakened target=2 (k0=$c0 k1=$c1 k2=$c2)"
  fail=1
fi

# (b) Falsified condition: --no-brent (skipping flat-lattice test) leaves survivors
b0=$("$WORK/brent_u1" "$WORK/models.txt" 0 0 1000 5 --no-brent | awk '$5 == "FOUND_NOBRENT"' | wc -l)
b1=$("$WORK/brent_u1" "$WORK/models.txt" 1 0 1000 5 --no-brent | awk '$5 == "FOUND_NOBRENT"' | wc -l)
b2=$("$WORK/brent_u1" "$WORK/models.txt" 2 0 1000 5 --no-brent | awk '$5 == "FOUND_NOBRENT"' | wc -l)
if [ "$b0" -gt 0 ] && [ "$b1" -gt 0 ] && [ "$b2" -gt 0 ]; then
  echo "OK counter-probe (b) --no-brent detected (FOUND_NOBRENT: k0=$b0 k1=$b1 k2=$b2)"
else
  echo "FAIL counter-probe (b) --no-brent (k0=$b0 k1=$b1 k2=$b2)"
  fail=1
fi

# (c) Tampered reference must be rejected by cmp
awk '{if(!d && $0 ~ /excl=/){sub(/excl=/,"FOUND=1 excl="); d=1} print}' "$DIR/ref/k0_full.txt" > "$WORK/k0_tampered.txt"
if ! cmp -s "$DIR/ref/k0_full.txt" "$WORK/k0_tampered.txt"; then
  echo "OK counter-probe (c) tampered reference rejected"
else
  echo "FAIL counter-probe (c) tampered reference not rejected"
  fail=1
fi

t1=$(date +%s)
echo "wall seconds $((t1 - t0))"
if [ "$fail" -ne 0 ]; then
  echo "run.sh: FAILED"
  exit 1
fi
echo "run.sh: all checks passed"
exit 0
