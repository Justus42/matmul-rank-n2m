#!/bin/sh
set -eu

LC_ALL=C
export LC_ALL
PYTHONSAFEPATH=1
export PYTHONSAFEPATH

HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
REPO_CA=$(CDPATH= cd -- "$HERE/.." && pwd)

MODELS="$REPO_CA/fable-m15-q-merkmal/ref/models.txt"
DIRECT4="$REPO_CA/chatgpt-m15-theta-drei/ref/rank15/direct4-rest.txt"
ROWS="$REPO_CA/chatgpt-m15-theta/rows.json"

TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

g++ -O3 -std=c++17 "$HERE/src/r3h_422_close.cpp" -o "$TMP/r3h_422_close"

OUT="$TMP/run.out"
: > "$OUT"

echo "== audit_rows ==" >> "$OUT"
python3 -I "$HERE/src/audit_rows.py" "$ROWS" >> "$OUT"

echo "== one_normal ==" >> "$OUT"
python3 -I "$HERE/src/one_normal.py" >> "$OUT"

echo "== r3h_422_close (normal) ==" >> "$OUT"
"$TMP/r3h_422_close" "$DIRECT4" --verify-row >> "$OUT"

echo "== u3_eps_ks + independent r3h_422 check ==" >> "$OUT"
python3 -I "$HERE/src/u3_eps_ks.py" "$MODELS" "$DIRECT4" >> "$OUT"

echo "== counter-probes (must all return exit 7) ==" >> "$OUT"
for flag in --false-u5 --false-r4-44; do
    set +e
    "$TMP/r3h_422_close" "$DIRECT4" "$flag" > "$TMP/cp.out" 2>&1
    rc=$?
    set -e
    if [ "$rc" -ne 7 ]; then
        echo "ERROR: counter-probe $flag exited with $rc (expected 7)" >&2
        cat "$TMP/cp.out" >&2
        exit 1
    fi
    tail -n 1 "$TMP/cp.out" >> "$OUT"
done

set +e
python3 -I "$HERE/src/u3_eps_ks.py" "$MODELS" "$DIRECT4" --false-u4 > "$TMP/cp_u4.out" 2>&1
rc=$?
set -e
if [ "$rc" -ne 7 ]; then
    echo "ERROR: counter-probe --false-u4 exited with $rc (expected 7)" >&2
    cat "$TMP/cp_u4.out" >&2
    exit 1
fi
cat "$TMP/cp_u4.out" >> "$OUT"

set +e
python3 -I "$HERE/src/one_normal.py" --false-u2 > "$TMP/cp_u2.out" 2>&1
rc=$?
set -e
if [ "$rc" -ne 7 ]; then
    echo "ERROR: counter-probe --false-u2 exited with $rc (expected 7)" >&2
    cat "$TMP/cp_u2.out" >&2
    exit 1
fi
cat "$TMP/cp_u2.out" >> "$OUT"

echo "ALL_CHECKS_PASSED" >> "$OUT"

if [ "${1:-}" = "--write-ref" ]; then
    cp "$OUT" "$HERE/ref/expected.txt"
    echo "Wrote $HERE/ref/expected.txt"
else
    diff -u "$HERE/ref/expected.txt" "$OUT"
    echo "REFERENCE_MATCH_OK"
fi
