#!/bin/sh
set -eu

# Reproducible verification script for antigravity-14-3-h6-endrest.
# Runs on at most 2 parallel worker jobs, writes only into a mktemp -d directory,
# and compares all outputs byte-for-byte against ref/.
# Usage:
#   taskset -c 0,1 sh erkundung/char2-allgemein/antigravity-14-3-h6-endrest/run.sh
#   (optional: --write-ref to regenerate ref/ files; default verifies against ref/)

HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
SRC="$HERE/src"
REF="$HERE/ref"
FEED_U1="$HERE/../antigravity-14-3-h6-n-eins/src/feed_u1_n1.py"
FEED_U0_OLD="$HERE/../antigravity-14-3-h6-n-eins/src/feed_u0.py"

WRITE_REF=0
if [ "${1:-}" = "--write-ref" ]; then
  WRITE_REF=1
  mkdir -p "$REF"
fi

unset PIP_TARGET PYTHONPATH
PY="python3 -I -B"

TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

echo "[1/5] Compiling C++17 verifiers..."
g++ -O3 -std=c++17 "$SRC/part1_u1_022_nolim.cpp" -o "$TMP/part1_u1_022_nolim"
g++ -O3 -std=c++17 "$SRC/coupled_u0_n1.cpp" -o "$TMP/coupled_u0_n1"
g++ -O3 -std=c++17 "$SRC/coupled_u0_n2.cpp" -o "$TMP/coupled_u0_n2"
g++ -O3 -std=c++17 "$SRC/u0_n2_dj0_uc1.cpp" -o "$TMP/u0_n2_dj0_uc1"

echo "[2/5] Running independent Python checks (D1, pure-width lemma, colour symmetry)..."
$PY "$SRC/verify_d1_h6.py" > "$TMP/verify_d1_h6.txt" &
p1=$!
$PY "$SRC/verify_indep_endrest.py" > "$TMP/verify_indep_endrest.txt" &
p2=$!
wait "$p1" "$p2"
$PY "$SRC/verify_color_sym.py" > "$TMP/verify_color_sym.txt"

echo "[3/5] Wave 1: Part 1 delta=022 zero-limit & Part 3a u=0 n=1 delta=112 zero-limit..."
($PY "$FEED_U1" --theta 2 --delta 022 | "$TMP/part1_u1_022_nolim" --only-141-233 > "$TMP/part1_022_nolim.txt") &
p1=$!
($PY "$SRC/feed_u0_full.py" n1 --delta 112 | "$TMP/coupled_u0_n1" > "$TMP/u0_n1_112.txt") &
p2=$!
wait "$p1" "$p2"

echo "[4/5] Wave 2: Part 3a u=0 n=1 delta=022 + Part 3b {112,121,211} & Part 3b dim J=1 {022,202,220}..."
(
  $PY "$SRC/feed_u0_full.py" n1 --delta 022 | "$TMP/coupled_u0_n1" > "$TMP/u0_n1_022.txt"
  (
    $PY "$FEED_U1" --theta 2 --delta 112 | "$TMP/part1_u1_022_nolim"
    $PY "$FEED_U1" --theta 2 --delta 121 | "$TMP/part1_u1_022_nolim"
    $PY "$FEED_U1" --theta 2 --delta 211 | "$TMP/part1_u1_022_nolim"
  ) > "$TMP/part1_112fam.txt"
  $PY "$FEED_U0_OLD" n2 | "$TMP/u0_n2_dj0_uc1" --max-exam 5000000 > "$TMP/u0_n2_dj0_uc1.txt"
) &
p1=$!
(
  (
    $PY "$SRC/feed_u0_full.py" n2 --delta 022 --same-y 0 | "$TMP/coupled_u0_n2" --max-exam 0
    $PY "$SRC/feed_u0_full.py" n2 --delta 202 --same-y 0 | "$TMP/coupled_u0_n2" --max-exam 0
    $PY "$SRC/feed_u0_full.py" n2 --delta 220 --same-y 0 | "$TMP/coupled_u0_n2" --max-exam 0
  ) > "$TMP/u0_n2_dj1_022fam.txt"
  (
    $PY "$SRC/feed_u0_full.py" n2 --delta 112 --same-y 0 | "$TMP/coupled_u0_n2" --max-exam 50000
    $PY "$SRC/feed_u0_full.py" n2 --delta 121 --same-y 0 | "$TMP/coupled_u0_n2" --max-exam 50000
    $PY "$SRC/feed_u0_full.py" n2 --delta 211 --same-y 0 | "$TMP/coupled_u0_n2" --max-exam 50000
  ) > "$TMP/u0_n2_dj1_112fam_50k.txt"
) &
p2=$!
wait "$p1" "$p2"

echo "[5/5] Running counter-checks (including falsified conditions)..."
# (a) Ablation of pure_red on delta=112 must agree with 0/360
$PY "$FEED_U1" --theta 2 --delta 112 | "$TMP/part1_u1_022_nolim" --only-141-233 --no-pure-red > "$TMP/cc_no_pure_red.txt"
grep -q "COUPLED th=2 delta=112 in=360 surv=0 lim=0" "$TMP/cc_no_pure_red.txt"

# (b) Falsified: dropping Brent lets 144/360 false survivors through in (2,3,3) on delta=112
$PY "$FEED_U1" --theta 2 --delta 112 | "$TMP/part1_u1_022_nolim" --only-141-233 --no-brent > "$TMP/cc_no_brent.txt"
grep -q "COUPLED th=2 delta=112 in=360 surv=144 lim=0" "$TMP/cc_no_brent.txt"

# (c) Falsified (in verify_indep_endrest.py): is_uc_pure shortcut has counterexamples
grep -q "nonpure_uc_with_full_pureU=4" "$TMP/verify_indep_endrest.txt"

# (d) Falsified: dropping D1 on u=0, n=1, delta=022 brings (1,4,1) and sameY=1,(2,3,3) back (lim=10)
$PY "$SRC/feed_u0_full.py" n1 --delta 022 | "$TMP/coupled_u0_n1" --no-d1 --max-exam 50000 > "$TMP/cc_u0_n1_nod1.txt"
grep -q "TOTAL in=14 surv=14 lim=10" "$TMP/cc_u0_n1_nod1.txt"

# (e) Falsified: dropping D1 on u=0, n=2, dim J=0 restores 174/465 survivors (instead of 36/465)
$PY "$FEED_U0_OLD" n2 | "$TMP/u0_n2_dj0_uc1" --no-d1 --max-exam 50000 > "$TMP/cc_dj0_nod1.txt"
grep -q "TOTAL in=465 kmcf=174 surv=174" "$TMP/cc_dj0_nod1.txt"

# (f) Falsified: dropping Brent on u=0, n=2, dim J=1, delta=220 restores 4/8 survivors at 50k
$PY "$SRC/feed_u0_full.py" n2 --delta 220 --same-y 0 | "$TMP/coupled_u0_n2" --no-brent --max-exam 50000 > "$TMP/cc_dj1_nobrent.txt"
grep -q "COUPLED_N2_DJ1 delta=220 sameY=0 in=28 dj1_kmcf=8 surv=4 lim=4" "$TMP/cc_dj1_nobrent.txt"

FILES="verify_d1_h6.txt verify_indep_endrest.txt verify_color_sym.txt part1_022_nolim.txt part1_112fam.txt u0_n1_022.txt u0_n1_112.txt u0_n2_dj0_uc1.txt u0_n2_dj1_022fam.txt u0_n2_dj1_112fam_50k.txt"

if [ "$WRITE_REF" = "1" ]; then
  for f in $FILES; do
    cp "$TMP/$f" "$REF/$f"
  done
  echo "Wrote reference files to $REF"
  exit 0
fi

for f in $FILES; do
  cmp -s "$TMP/$f" "$REF/$f" || { echo "MISMATCH: $f" >&2; diff -u "$REF/$f" "$TMP/$f" >&2 || true; exit 1; }
done

# (g) Tampered reference must be rejected by cmp
sed 's/surv=0/surv=1/' "$REF/part1_022_nolim.txt" > "$TMP/bad_ref.txt"
if cmp -s "$TMP/part1_022_nolim.txt" "$TMP/bad_ref.txt"; then
  echo "ERROR: tampered reference was not rejected!" >&2
  exit 1
fi

echo "ALL CHECKS AND COUNTER-CHECKS PASSED."
