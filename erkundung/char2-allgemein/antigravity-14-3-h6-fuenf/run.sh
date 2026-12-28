#!/bin/sh
set -eu

unset PIP_TARGET
unset PYTHONPATH

DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
SRC="$DIR/src"
REF="$DIR/ref"
ENDREST_SRC="$DIR/../antigravity-14-3-h6-endrest/src"
H6N1_SRC="$DIR/../antigravity-14-3-h6-n-eins/src"
H5SAT_REF="$DIR/../chatgpt-14-3-h5-saettigung/ref"

WRITE_REF=0
if [ "${1:-}" = "--write-ref" ]; then
  WRITE_REF=1
  mkdir -p "$REF"
fi

TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT HUP INT TERM

echo "[setup] compiling C++17 programs into $TMP"
g++ -O3 -std=c++17 -I"$H6N1_SRC" "$SRC/u0_n2_dj0_dual.cpp" -o "$TMP/u0_n2_dj0_dual"
g++ -O3 -std=c++17 -I"$H6N1_SRC" "$SRC/u0_n2_dj1_fast.cpp" -o "$TMP/u0_n2_dj1_fast"
g++ -O3 -std=c++17 "$SRC/rel_h6.cpp" -o "$TMP/rel_h6"
g++ -O3 -std=c++17 "$SRC/h6_sat_enum.cpp" -o "$TMP/h6_sat_enum"

echo "[setup] generating u=0 n=2 feeds"
python3 -I -B "$ENDREST_SRC/feed_u0_full.py" n2 --delta 022 --same-y 0 > "$TMP/feed_022.txt"
python3 -I -B "$ENDREST_SRC/feed_u0_full.py" n2 --delta 112 --same-y 0 > "$TMP/feed_112.txt"

echo "[wave 1] u=0 n=2 dim J=0 id=24 (delta=112, max_exam=0, 2 cores)"
"$TMP/u0_n2_dj0_dual" --only-id 24 --sel-mod 2 --sel-rem 0 --max-exam 0 < "$TMP/feed_112.txt" > "$TMP/dj0_112_id24_r0.txt" &
P1=$!
"$TMP/u0_n2_dj0_dual" --only-id 24 --sel-mod 2 --sel-rem 1 --max-exam 0 < "$TMP/feed_112.txt" > "$TMP/dj0_112_id24_r1.txt" &
P2=$!
wait "$P1"
wait "$P2"

echo "[wave 2] u=0 n=2 dim J=1 id=24 (delta=112, all 6 J types, max_exam=0, 2 cores)"
(
  "$TMP/u0_n2_dj1_fast" --only-id 24 --only-j 13 --max-exam 0 < "$TMP/feed_112.txt"
  "$TMP/u0_n2_dj1_fast" --only-id 24 --only-j 6  --max-exam 0 < "$TMP/feed_112.txt"
  "$TMP/u0_n2_dj1_fast" --only-id 24 --only-j 11 --max-exam 0 < "$TMP/feed_112.txt"
) > "$TMP/dj1_112_id24_a.txt" &
P1=$!
(
  "$TMP/u0_n2_dj1_fast" --only-id 24 --only-j 14 --max-exam 0 < "$TMP/feed_112.txt"
  "$TMP/u0_n2_dj1_fast" --only-id 24 --only-j 7  --max-exam 0 < "$TMP/feed_112.txt"
  "$TMP/u0_n2_dj1_fast" --only-id 24 --only-j 9  --max-exam 0 < "$TMP/feed_112.txt"
) > "$TMP/dj1_112_id24_b.txt" &
P2=$!
wait "$P1"
wait "$P2"

echo "[wave 3] H6 S*-saturation (rel_h6 12 + h6_sat_enum k<=2) || dj0_022 + rest + sym + h6_quot_s1 + probes e/f"
(
  "$TMP/rel_h6" 12 > "$TMP/rel12_sum.txt" 2> "$TMP/rel12_full.txt"
  "$TMP/h6_sat_enum" "$H5SAT_REF/pattern9.txt" "$H5SAT_REF/pattern10.txt" "$H5SAT_REF/pattern11.txt" "$TMP/rel12_full.txt" > "$TMP/h6_sat_enum.txt" 2> "$TMP/h6_sat_enum.err"
) &
P1=$!
(
  "$TMP/u0_n2_dj0_dual" --max-exam 0 < "$TMP/feed_022.txt" > "$TMP/dj0_022.txt"
  (
    "$TMP/u0_n2_dj0_dual" --only-id 26 --max-exam 0 < "$TMP/feed_112.txt"
    "$TMP/u0_n2_dj0_dual" --only-id 30 --max-exam 0 < "$TMP/feed_112.txt"
  ) > "$TMP/dj0_112_26_30.txt"
  (
    "$TMP/u0_n2_dj1_fast" --only-id 26 --max-exam 0 < "$TMP/feed_112.txt"
    "$TMP/u0_n2_dj1_fast" --only-id 30 --max-exam 0 < "$TMP/feed_112.txt"
    "$TMP/u0_n2_dj1_fast" --only-id 76 --max-exam 0 < "$TMP/feed_112.txt"
    "$TMP/u0_n2_dj1_fast" --only-id 80 --max-exam 0 < "$TMP/feed_112.txt"
  ) > "$TMP/dj1_112_rest.txt"
  python3 -I -B "$SRC/verify_n2_sym.py" > "$TMP/verify_n2_sym.txt"
  python3 -I -B "$ENDREST_SRC/verify_color_sym.py" > "$TMP/verify_color_sym.txt"
  python3 -I -B "$SRC/h6_quot_s1.py" > "$TMP/h6_quot_s1.txt"
  python3 -I -B "$SRC/h6_quot_s1.py" --no-target > "$TMP/cp_s1_notgt.txt"
  python3 -I -B "$SRC/h6_quot_s1.py" --min-act 3 > "$TMP/cp_s1_ma3.txt"
) &
P2=$!
wait "$P1"
wait "$P2"

echo "[wave 4] verifying results and running counter-probes"
FILES="dj0_112_id24_r0.txt dj0_112_id24_r1.txt dj1_112_id24_a.txt dj1_112_id24_b.txt rel12_sum.txt h6_sat_enum.txt dj0_022.txt dj0_112_26_30.txt dj1_112_rest.txt verify_n2_sym.txt verify_color_sym.txt h6_quot_s1.txt"

if [ "$WRITE_REF" -eq 1 ]; then
  for f in $FILES; do
    cp "$TMP/$f" "$REF/$f"
  done
  echo "[write-ref] wrote references to $REF"
fi

for f in $FILES; do
  cmp "$TMP/$f" "$REF/$f"
done
echo "[ok] all reference files match byte-for-byte"

# Assert zero survivors and zero limits on u=0, n=2
grep -q "TOTAL in=1 kmcf=1 uc1=1 fx=1 surv=0 lim=0" "$TMP/dj0_112_id24_r0.txt"
grep -q "TOTAL in=1 kmcf=1 uc1=1 fx=1 surv=0 lim=0" "$TMP/dj0_112_id24_r1.txt"
grep -q "TOTAL in=28 kmcf=8 uc1=4 fx=4 surv=0 lim=0" "$TMP/dj0_022.txt"
test "$(grep -c "surv=0 lim=0" "$TMP/dj1_112_id24_a.txt")" -eq 6
test "$(grep -c "surv=0 lim=0" "$TMP/dj1_112_id24_b.txt")" -eq 6
test "$(grep -c "uc1=0 fx=0 surv=0 lim=0" "$TMP/dj0_112_26_30.txt")" -eq 4
test "$(grep -c "surv=0 lim=0" "$TMP/dj1_112_rest.txt")" -eq 8

# Assert H6 S*-saturation dc=(0,0,0) and zero skips across all k in {0,1,2}
grep -q "skipped_e=0" "$TMP/h6_sat_enum.txt"
! grep "^HIST " "$TMP/h6_sat_enum.txt" | grep -v -q "dc=(0,0,0)"
grep -q "U0_NEQ TOTAL in=72 surv=0" "$TMP/h6_quot_s1.txt"
grep -q "U1_TH2 REP_TOTAL in=468 surv=0" "$TMP/h6_quot_s1.txt"

# Run C++ counter-probes (a, b) || (c, d) in parallel (2 cores)
(
  "$TMP/u0_n2_dj0_dual" --no-brent --max-exam 50000 < "$TMP/feed_022.txt" > "$TMP/cp_dj0_nobrent.txt"
  grep -q "surv=4 lim=4" "$TMP/cp_dj0_nobrent.txt"
  echo "[probe a] dj0 --no-brent -> surv=4 lim=4 (falsified condition detected)"

  "$TMP/u0_n2_dj0_dual" --no-d1 --max-exam 50000 < "$TMP/feed_022.txt" > "$TMP/cp_dj0_nod1.txt"
  grep -q "TOTAL in=28 kmcf=12 uc1=12 fx=12 surv=12 lim=12" "$TMP/cp_dj0_nod1.txt"
  echo "[probe b] dj0 --no-d1 -> kmcf=12 uc1=12 fx=12 surv=12 lim=12 (falsified condition detected)"
) &
P1=$!
(
  "$TMP/u0_n2_dj1_fast" --no-brent --only-id 24 --only-j 13 --max-exam 50000 < "$TMP/feed_112.txt" > "$TMP/cp_dj1_nobrent.txt"
  grep -q "surv=1 lim=1" "$TMP/cp_dj1_nobrent.txt"
  echo "[probe c] dj1 --no-brent -> surv=1 lim=1 (falsified condition detected)"

  "$TMP/u0_n2_dj1_fast" --no-d1 --only-id 24 --only-j 13 --max-exam 50000 < "$TMP/feed_112.txt" > "$TMP/cp_dj1_nod1.txt"
  grep -q "surv=1 lim=1" "$TMP/cp_dj1_nod1.txt"
  echo "[probe d] dj1 --no-d1 -> surv=1 lim=1 (falsified condition detected)"
) &
P2=$!
wait "$P1"
wait "$P2"

# Counter-probe (e): h6_quot_s1 --no-target must pass all masks
grep -q "U0_NEQ TOTAL in=72 surv=72" "$TMP/cp_s1_notgt.txt"
grep -q "U1_TH2 REP_TOTAL in=468 surv=468" "$TMP/cp_s1_notgt.txt"
echo "[probe e] h6_quot_s1 --no-target -> 72/72 and 468/468 (falsified condition detected)"

# Counter-probe (f): h6_quot_s1 --min-act 3 must pass partial survivors
grep -q "U0_NEQ TOTAL in=72 surv=35" "$TMP/cp_s1_ma3.txt"
grep -q "U1_TH2 REP_TOTAL in=468 surv=19" "$TMP/cp_s1_ma3.txt"
echo "[probe f] h6_quot_s1 --min-act 3 -> 35/72 and 19/468 (falsified condition detected)"

# Counter-probe (g): tampered reference must be rejected by cmp
sed 's/surv=0/surv=1/' "$REF/dj0_022.txt" > "$TMP/tampered.txt"
if cmp -s "$TMP/dj0_022.txt" "$TMP/tampered.txt"; then
  echo "[FAIL] tampered reference was not rejected" >&2
  exit 1
fi
echo "[probe g] tampered ref/dj0_022.txt rejected by cmp"

echo "[DONE] all checks and counter-probes passed"
