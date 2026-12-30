#!/bin/sh
# Reproduction for opus-omega-inaktivseite (POSIX sh, Python 3 stdlib, g++).
# Writes only to a temporary directory.  Exit code 0 iff all checks pass.
set -eu
DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
REF="$DIR/ref"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
PY="python3 -B"
CXX="${CXX:-g++}"

echo "[1/6] register translation (AGU, AG2)"
$PY "$DIR/register.py" > "$TMP/register.txt"
cmp "$TMP/register.txt" "$REF/register.txt"
$PY "$DIR/register.py" --lemma-k > "$TMP/register-lemmak.txt"
cmp "$TMP/register-lemmak.txt" "$REF/register-lemmak.txt"

echo "[2/6] identity sum d^in = 7j - 4b + sum r^in on random models"
$PY "$DIR/identity.py" 1 400 > "$TMP/identity.txt"
cmp "$TMP/identity.txt" "$REF/identity.txt"

echo "[3/6] counter-models A, B, C"
for m in a b c; do
  $PY "$DIR/model.py" "$REF/model-$m.txt" > "$TMP/model-$m.out"
  cmp "$TMP/model-$m.out" "$REF/model-$m.out"
done

echo "[4/6] Lemma S at j = 1, 2 (f_1, f_2) for A, B, C"
"$CXX" -O2 -o "$TMP/f2" "$DIR/f2.cpp" 2>/dev/null
for m in a b c; do
  $PY "$DIR/f2dump.py" "$REF/model-$m.txt" | "$TMP/f2" > "$TMP/f2-$m.out"
  cmp "$TMP/f2-$m.out" "$REF/f2-$m.out"
done

echo "[5/6] normal relaxation C-Omega for model A"
$PY "$DIR/relax.py" "$REF/model-a.txt" > "$TMP/relax-a.out"
cmp "$TMP/relax-a.out" "$REF/relax-a.out"

echo "[6/6] deliberately falsified counter-checks"
# (a) falsified Klein bound (one rank per dependency): model A violates it
$PY "$DIR/model.py" "$REF/model-a.txt" --false-klein > "$TMP/false-klein.txt"
grep -q "klein_violated=True" "$TMP/false-klein.txt"
# (b) falsified identity (coefficient 3): fails on every model
$PY "$DIR/identity.py" 1 100 --false > "$TMP/false-id.txt"
grep -q "identity holds=0 fails=100" "$TMP/false-id.txt"
# (c) falsified d-vector with D_N >= 7: relaxation fails at every placement
$PY "$DIR/relax.py" "$REF/model-a.txt" --false-d > "$TMP/false-d.txt"
grep -q "passing=0 " "$TMP/false-d.txt"
# (d) tampered reference is rejected
sed 's/sum_d_in=1/sum_d_in=7/' "$REF/model-a.out" > "$TMP/tampered.txt"
if cmp -s "$REF/model-a.out" "$TMP/tampered.txt"; then
  echo "FAIL: tampered reference not detected" >&2
  exit 1
fi
echo "ALL CHECKS PASSED"
