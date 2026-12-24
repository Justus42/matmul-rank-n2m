#!/bin/sh
# Reproduction for opus-14-3-kappa.
#
# Block 1 (standard library, ~30 s): farbe2.py, colour-2 classes of H2 row (a);
#          counter-check --falsch-rang must change the output.
# Block 2 (standard library, <1 s): zaehlung.py, counts for H3a and H6;
#          counter-check --kappa0 must change the output.
# Blocks 3-5 need python-sat (module pysat), tested with python-sat 1.9.dev27:
# Block 3 (~10 s): encoding test of kopplung.py against a direct computation.
# Block 4 (~4 min with JOBS=2): H2 row (a), all 14 colour-2 classes, bounds (8,7,5):
#          every class must be UNSAT.
# Block 5 (~4 min): controls.  One unit of slack in colour 2 (8,7,6) without class
#          fixing must be SAT; H2 row (b) at (8,8,8) must be SAT, also with the
#          Lemma-S clauses.  Every model is re-checked by pruefe_modell.py
#          (standard library).
# Block 6 (optional, ZWEITER_LOESER=1, ~13 min with JOBS=2): block 4 with glucose4.
#
# pysat: if 'import pysat' fails, the script creates a temporary venv and installs
# python-sat==1.9.dev27 with pip; if that fails it stops with exit code 3.
# Exits 0 only if every block succeeds.  Works with PYTHONSAFEPATH=1 (the programs
# import nothing from this folder; the block-5 control loads kopplung.py by explicit path).
# Block 5 also has a counter-check: a model with a falsified bound must be rejected.
set -eu
DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "$DIR"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT INT TERM
JOBS=${JOBS:-4}
export PYTHONDONTWRITEBYTECODE=1

fail() { echo "FAILED: $*" >&2; exit 1; }

# ---- Block 1
python3 farbe2.py --out "$TMP/klassen.txt" > "$TMP/farbe2.txt"
cmp "$TMP/farbe2.txt" farbe2-referenz.txt || fail "farbe2 output"
cmp "$TMP/klassen.txt" farbe2-klassen.txt || fail "farbe2 classes"
python3 farbe2.py --falsch-rang > "$TMP/falsch.txt"
if cmp -s "$TMP/falsch.txt" farbe2-referenz.txt; then fail "counter-check farbe2 --falsch-rang not detected"; fi
echo "block 1: colour-2 classes reproduced; counter-check detected"

# ---- Block 2
python3 zaehlung.py > "$TMP/zaehlung.txt"
cmp "$TMP/zaehlung.txt" zaehlung-referenz.txt || fail "zaehlung output"
python3 zaehlung.py --kappa0 > "$TMP/falsch.txt"
if cmp -s "$TMP/falsch.txt" zaehlung-referenz.txt; then fail "counter-check zaehlung --kappa0 not detected"; fi
echo "block 2: counts reproduced; counter-check detected"

# ---- pysat
PY=python3
if ! python3 -c 'import pysat' 2>/dev/null; then
    echo "pysat not found, installing python-sat==1.9.dev27 into a temporary venv"
    if python3 -m venv "$TMP/venv" && "$TMP/venv/bin/python" -m pip install -q 'python-sat==1.9.dev27'; then
        PY="$TMP/venv/bin/python"
    else
        echo "cannot provide pysat; blocks 3-6 not run" >&2
        exit 3
    fi
fi

# ---- Block 3
"$PY" kopplung.py fest 1 > "$TMP/fest.txt"
cmp "$TMP/fest.txt" fest-referenz.txt || fail "encoding test output"
grep -q '^encoding test: 40 cases, 0 mismatches$' "$TMP/fest.txt" || fail "encoding test"
echo "block 3: encoding test reproduced (40 cases, 0 mismatches)"

# ---- Block 4
loeser_lauf() {
    # $1 = solver, $2 = output file
    i=0
    : > "$TMP/jobs.txt"
    while [ $i -lt 14 ]; do echo $i >> "$TMP/jobs.txt"; i=$((i + 1)); done
    # simple POSIX job pool: JOBS background workers, each takes every JOBS-th class
    w=0
    while [ $w -lt "$JOBS" ]; do
        (
            j=$w
            while [ $j -lt 14 ]; do
                "$PY" kopplung.py voll farbe2-klassen.txt $j 8 7 5 "$1" > "$TMP/klasse-$1-$j.txt"
                j=$((j + JOBS))
            done
        ) &
        w=$((w + 1))
    done
    wait
    j=0
    : > "$2"
    while [ $j -lt 14 ]; do cat "$TMP/klasse-$1-$j.txt" >> "$2"; j=$((j + 1)); done
}
loeser_lauf cadical153 "$TMP/zeile-a.txt"
cmp "$TMP/zeile-a.txt" zeile-a-referenz.txt || fail "row (a) output"
[ "$(grep -c ' UNSAT$' "$TMP/zeile-a.txt")" -eq 14 ] || fail "row (a): not all classes UNSAT"
echo "block 4: H2 row (a): all 14 colour-2 classes UNSAT (cadical153)"

# ---- Block 5
"$PY" - "$DIR" > "$TMP/k876.txt" <<'EOF'
import sys, json
sys.path.insert(0, sys.argv[1])
from kopplung import build, solve
cnf, pool = build([8, 7, 6], True)
res = solve(cnf, pool, True, "cadical153")
print("voll frei schranken [8, 7, 6] cadical153", "SAT" if res else "UNSAT")
if res:
    res["schranken"] = [8, 7, 6]
    print("MODELL", json.dumps(res, separators=(",", ":")))
EOF
"$PY" kopplung.py ohne 8 8 8 --fix > "$TMP/k888.txt"
"$PY" kopplung.py ohne 8 8 8 --fix --lemma-s > "$TMP/k888s.txt"
grep -h -v '^MODELL' "$TMP/k876.txt" "$TMP/k888.txt" "$TMP/k888s.txt" > "$TMP/kontrollen.txt"
cmp "$TMP/kontrollen.txt" kontrollen-referenz.txt || fail "controls output"
python3 pruefe_modell.py "$TMP/k876.txt" "$TMP/k888.txt" "$TMP/k888s.txt" > "$TMP/pruef.txt" || fail "model check"
cat "$TMP/pruef.txt"
grep -q 'lemma-S familien: 990 Teilraeume, [0-9]* mit Gleichheit, 0 verletzt' "$TMP/pruef.txt" || fail "model check lemma-S"
# counter-check: the (8,8,8) model with a falsified bound (7,8,8) must be rejected
sed 's/"schranken":\[8,8,8\]/"schranken":[7,8,8]/' "$TMP/k888.txt" > "$TMP/k888-falsch.txt"
if python3 pruefe_modell.py "$TMP/k888-falsch.txt" > /dev/null; then
    fail "counter-check pruefe_modell: falsified bound not detected"
fi
echo "block 5: controls SAT, models verified by pruefe_modell.py; counter-check detected"

# ---- Block 6 (optional)
if [ "${ZWEITER_LOESER:-0}" = 1 ]; then
    loeser_lauf glucose4 "$TMP/zeile-a-g.txt"
    [ "$(grep -c ' UNSAT$' "$TMP/zeile-a-g.txt")" -eq 14 ] || fail "row (a) glucose4: not all UNSAT"
    echo "block 6: H2 row (a): all 14 classes UNSAT (glucose4)"
fi
echo "opus-14-3-kappa: all checks passed"
