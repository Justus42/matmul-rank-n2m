#!/bin/sh
# Reproduction for opus-14-3-h3.
#
# Block 1 (standard library, <2 s): h3a.py, blocks 1-4 (tau/W checks, completion lemma,
#          aligned models, counts for H3a, H3b, H4); output must equal h3a-referenz.txt.
#          Counter-checks: --kosten-eins and --nur-spannen must change the block-4 output;
#          the non-aligned-path counter-check of block 3 is part of the reference output.
# Blocks 2-4 need python-sat (module pysat), tested with python-sat 1.9.dev27.
#          They reuse ../opus-14-3-kappa/kopplung.py and ../opus-14-3-kappa/pruefe_modell.py
#          unchanged (called by path, nothing is written into that folder).
# Block 2 (~10 s): encoding test of kopplung.py against a direct computation
#          (must equal ../opus-14-3-kappa/fest-referenz.txt, 40 cases, 0 mismatches).
# Block 3 (~4 min with JOBS=4): H3b row "voll c0 / billig d": up to a permutation of the
#          colours this is the coupling model of H2 row (a), bounds (8,7,5) with the full
#          colour modulo alpha*; all 14 colour classes must be UNSAT (cadical153); output
#          must equal ../opus-14-3-kappa/zeile-a-referenz.txt.
# Block 4 (~5 s): control for the H3b rows "billig / billig": bounds (8,8,8) are satisfiable;
#          the model is re-checked by pruefe_modell.py (standard library).  Counter-check:
#          the model with a falsified bound must be rejected.
#
# pysat: if 'import pysat' fails for python3, the script creates its own venv under
# $TMPDIR (default /tmp), installs python-sat==1.9.dev27 with pip and calls that venv's
# bin/python; if that fails it stops with exit code 3.
# Exits 0 only if every block succeeds.  Works with PYTHONSAFEPATH=1 and from any
# working directory.
set -eu
DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
KAPPA="$DIR/../opus-14-3-kappa"
TMP=$(mktemp -d "${TMPDIR:-/tmp}/opus-14-3-h3.XXXXXX")
trap 'rm -rf "$TMP"' EXIT INT TERM
JOBS=${JOBS:-4}
export PYTHONDONTWRITEBYTECODE=1

fail() { echo "FAILED: $*" >&2; exit 1; }

# ---- Block 1
python3 "$DIR/h3a.py" > "$TMP/h3a.txt" || fail "h3a.py exit code"
cmp "$TMP/h3a.txt" "$DIR/h3a-referenz.txt" || fail "h3a.py output"
grep -q '^block 3 counter-check (non-aligned path) detected: True$' "$TMP/h3a.txt" || fail "block 3 counter-check"
sed -n '/^block 4: H3a counts$/,$p' "$DIR/h3a-referenz.txt" > "$TMP/b4.txt"
for opt in --kosten-eins --nur-spannen; do
    python3 "$DIR/h3a.py" "$opt" > "$TMP/gegen.txt"
    if cmp -s "$TMP/gegen.txt" "$TMP/b4.txt"; then fail "counter-check $opt not detected"; fi
done
echo "block 1: h3a.py reproduced; counter-checks --kosten-eins, --nur-spannen detected"

# ---- pysat
PY=python3
if ! python3 -c 'import pysat' 2>/dev/null; then
    echo "pysat not found, installing python-sat==1.9.dev27 into a venv under ${TMPDIR:-/tmp}"
    if python3 -m venv "$TMP/venv" && "$TMP/venv/bin/python" -m pip install -q 'python-sat==1.9.dev27'; then
        PY="$TMP/venv/bin/python"
    else
        echo "cannot provide pysat; blocks 2-4 not run" >&2
        exit 3
    fi
fi

# ---- Block 2
"$PY" "$KAPPA/kopplung.py" fest 1 > "$TMP/fest.txt"
cmp "$TMP/fest.txt" "$KAPPA/fest-referenz.txt" || fail "encoding test output"
grep -q '^encoding test: 40 cases, 0 mismatches$' "$TMP/fest.txt" || fail "encoding test"
echo "block 2: encoding test of kopplung.py reproduced (40 cases, 0 mismatches)"

# ---- Block 3
w=0
while [ $w -lt "$JOBS" ]; do
    (
        j=$w
        while [ $j -lt 14 ]; do
            "$PY" "$KAPPA/kopplung.py" voll "$KAPPA/farbe2-klassen.txt" $j 8 7 5 cadical153 > "$TMP/klasse-$j.txt"
            j=$((j + JOBS))
        done
    ) &
    w=$((w + 1))
done
wait
j=0
: > "$TMP/zeile.txt"
while [ $j -lt 14 ]; do cat "$TMP/klasse-$j.txt" >> "$TMP/zeile.txt"; j=$((j + 1)); done
cmp "$TMP/zeile.txt" "$KAPPA/zeile-a-referenz.txt" || fail "H3b row voll/billig output"
[ "$(grep -c ' UNSAT$' "$TMP/zeile.txt")" -eq 14 ] || fail "H3b row voll/billig: not all classes UNSAT"
echo "block 3: H3b row voll c0 / billig d (= H2 row (a) up to colour permutation): all 14 classes UNSAT"

# ---- Block 4
"$PY" "$KAPPA/kopplung.py" ohne 8 8 8 --fix > "$TMP/k888.txt"
head -n 1 "$TMP/k888.txt" | grep -q 'schranken \[8, 8, 8\] cadical153 SAT$' || fail "control (8,8,8) not SAT"
python3 "$KAPPA/pruefe_modell.py" "$TMP/k888.txt" > "$TMP/pruef.txt" || fail "model check"
cat "$TMP/pruef.txt"
sed 's/"schranken":\[8,8,8\]/"schranken":[7,8,8]/' "$TMP/k888.txt" > "$TMP/k888-falsch.txt"
if python3 "$KAPPA/pruefe_modell.py" "$TMP/k888-falsch.txt" > /dev/null; then
    fail "counter-check pruefe_modell: falsified bound not detected"
fi
echo "block 4: control (8,8,8) SAT, model verified; counter-check detected"
echo "opus-14-3-h3: all checks passed"
