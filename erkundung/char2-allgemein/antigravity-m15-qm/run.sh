#!/bin/sh
set -eu

LC_ALL=C
export LC_ALL
unset PYTHONPATH || true
unset PIP_TARGET || true
PYTHONSAFEPATH=1
export PYTHONSAFEPATH

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
SRC_DIR="$SCRIPT_DIR/src"
REF_FILE="$SCRIPT_DIR/ref/expected.txt"
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT INT TERM

WRITE_REF=0
if [ "${1:-}" = "--write-ref" ]; then
  WRITE_REF=1
fi

OUT="$WORK/out.txt"
: > "$OUT"

run_expect_fail() {
  label="$1"
  expected_rc="$2"
  shift 2
  set +e
  "$@" > "$WORK/cc.out" 2> "$WORK/cc.err"
  rc=$?
  set -e
  if [ "$rc" -ne "$expected_rc" ]; then
    echo "COUNTERCHECK_UNEXPECTED_RC $label got=$rc expected=$expected_rc" >&2
    cat "$WORK/cc.err" >&2
    exit 1
  fi
  printf '=== COUNTERCHECK %s (rc=%d) ===\n' "$label" "$rc" >> "$OUT"
  tail -n 3 "$WORK/cc.out" >> "$OUT"
}

printf '=== 1. QM_AUDIT ===\n' >> "$OUT"
python3 -I "$SRC_DIR/qm_audit.py" >> "$OUT"
run_expect_fail "qm_audit_false_f14" 7 python3 -I "$SRC_DIR/qm_audit.py" --false-f14

printf '=== 2. SATZ_D_CHECK ===\n' >> "$OUT"
python3 -I "$SRC_DIR/qm_satz_d_check.py" >> "$OUT"
run_expect_fail "satz_d_no_group_eqs" 7 python3 -I "$SRC_DIR/qm_satz_d_check.py" --no-group-eqs

printf '=== 3. COMPILE_QM_LINEAR6 ===\n' >> "$OUT"
g++ -O2 -std=c++17 "$SRC_DIR/qm_linear6.cpp" -o "$WORK/qm_linear6"

printf '=== 4. QM_LINEAR6_FULL_B25 ===\n' >> "$OUT"
"$WORK/qm_linear6" 25 0 >> "$OUT" 2>> "$OUT"

printf '=== 5. QM_LINEAR6_NR38_U1_PAIRS ===\n' >> "$OUT"
"$WORK/qm_linear6" 27 5 >> "$OUT" 2>> "$OUT"

printf '=== 6. QM_LINEAR6_GL2_CHECK ===\n' >> "$OUT"
"$WORK/qm_linear6" 27 4 >> "$OUT" 2>> "$OUT"

printf '=== 7. QM_LINEAR6_COUNTERCHECKS_B27 ===\n' >> "$OUT"
"$WORK/qm_linear6" 27 1 >> "$OUT" 2>> "$OUT"
"$WORK/qm_linear6" 27 2 >> "$OUT" 2>> "$OUT"
"$WORK/qm_linear6" 27 3 >> "$OUT" 2>> "$OUT"

printf '=== 8. QM_VERIFY_INDEPENDENT ===\n' >> "$OUT"
python3 -I "$SRC_DIR/qm_verify.py" >> "$OUT"
run_expect_fail "qm_verify_false_u1_relax" 7 python3 -I "$SRC_DIR/qm_verify.py" --false-u1-relax

printf '=== 9. QM_U1_R4_GAMMA ===\n' >> "$OUT"
python3 -I "$SRC_DIR/qm_u1_r4.py" >> "$OUT"
run_expect_fail "qm_u1_r4_false_44" 7 python3 -I "$SRC_DIR/qm_u1_r4.py" --false-r4-44

printf '=== 10. QM_CONST_PENCIL_B27 ===\n' >> "$OUT"
python3 -I "$SRC_DIR/qm_const_pencil.py" --min-b 27 >> "$OUT"
run_expect_fail "qm_const_pencil_false_polar2" 7 python3 -I "$SRC_DIR/qm_const_pencil.py" --min-b 27 --false-polar2

if [ "$WRITE_REF" -eq 1 ]; then
  mkdir -p "$SCRIPT_DIR/ref"
  cp "$OUT" "$REF_FILE"
  echo "REFERENCE_WRITTEN $REF_FILE"
  exit 0
fi

diff -u "$REF_FILE" "$OUT"
echo "REFERENCE_MATCH_OK"
