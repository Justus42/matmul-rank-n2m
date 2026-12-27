#!/bin/sh
set -eu
LC_ALL=C
export LC_ALL
PYTHONSAFEPATH=1
export PYTHONSAFEPATH

HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT HUP INT TERM

OUT="$TMP/actual.txt"
DUMP="$TMP/tables_dump.txt"

g++ -O2 -std=c++17 "$HERE/src/qm_d2_tables.cpp" -o "$TMP/qm_d2_tables"
g++ -O2 -std=c++17 "$HERE/src/qm_d2_satz_r.cpp" -o "$TMP/qm_d2_satz_r"
g++ -O2 -std=c++17 "$HERE/src/qm_d2_theta.cpp" -o "$TMP/qm_d2_theta"

{
  echo "=== 1. TABLES (c=4, h=6, K0=0, dim K1=1, B*>=25) ==="
  "$TMP/qm_d2_tables" 25 5 > "$DUMP"
  grep -E "^(c=4|STATS|BY_B_)" "$DUMP"

  echo "=== 2. SATZ R (all 295 u=1 pairs & all 404 u=0 tables) ==="
  "$TMP/qm_d2_satz_r" < "$DUMP"

  echo "=== 3. THETA + Q + SATZ R (nr 38 B*=28, nr 38 B*=27 triple, nr 30 B*=28) ==="
  "$TMP/qm_d2_theta"

  echo "=== 4. INDEPENDENT PYTHON VERIFIER (B_alt/F8, Q-filter B*=27, GL2, Theta brute) ==="
  python3 -I "$HERE/src/qm_d2_qfilter.py" < "$DUMP"

  echo "=== 5. COUNTERCHECKS (expect exit code 7) ==="
  set +e
  "$TMP/qm_d2_satz_r" --false-r4-44 < "$DUMP"
  rc1=$?
  "$TMP/qm_d2_theta" --false-r4-44
  rc2=$?
  "$TMP/qm_d2_theta" --false-no-q
  rc3=$?
  python3 -I "$HERE/src/qm_d2_qfilter.py" --false-drop-q < "$DUMP"
  rc4=$?
  set -e
  echo "COUNTERCHECK_RCS satz_r44=$rc1 theta_r44=$rc2 theta_noq=$rc3 qfilter_dropq=$rc4"
  if [ "$rc1" -ne 7 ] || [ "$rc2" -ne 7 ] || [ "$rc3" -ne 7 ] || [ "$rc4" -ne 7 ]; then
    echo "COUNTERCHECK_FAIL" >&2
    exit 1
  fi
} > "$OUT"

if [ "${1:-}" = "--update-ref" ]; then
  cp "$OUT" "$HERE/ref/expected.txt"
  cat "$OUT"
  echo "REFERENCE_UPDATED"
  exit 0
fi

diff -u "$HERE/ref/expected.txt" "$OUT"
echo "REFERENCE_MATCH_OK"
