#!/bin/sh
# Reproduction for opus-14-3-acht.
#
# Block 1 (standard library, ~1 s): pruefe_hebung.py on the reference model
#          modell-888.txt (lifted model of H2 (b) at (8,8,8)); output must equal
#          pruefe-referenz.txt.  The rank-one span is 65 < 69, so --erwarte-voll must
#          fail.  Counter-checks: --falsche-formel (inverted parity in (Z)) must be
#          detected; a model with one lambda changed must be rejected.
# Blocks 2-5 need python-sat (module pysat), tested with python-sat 1.9.dev27.
# Block 2 (~1 min): hebung.py 8 8 8 finds a lifted model; first line equals
#          hebung-referenz.txt; pruefe_hebung.py checks it (encoding check (Z) against
#          the direct kernel computation, dimensions, Lemma S j=1, normal rank 12).
# Block 2b (~10 s): the M-level model of kappa (kopplung.py ohne 8 8 8 --fix, unchanged,
#          must equal kappa-modell-888.txt) has sum dim Z = 16; with the hyperplane
#          condition of (Z) the maximum over all (P, Q) and hyperplanes is 14.
# Block 3 (~1 min): hebung.py 8 8 8 --anzahl=4: four lifted models with pairwise
#          different (M, H); all pass pruefe_hebung.py, all have rank-one span 65 < 69,
#          and in all of them span + tau(A (x) K) = R (output equals viele-referenz.txt).
# Block 4 (~1 min): control.  Without the normal condition, the Omega balance
#          (sum dim Z >= 16) is satisfiable (--omega=16 --ohne-n); the model has
#          sum dim Z = 16 but normal rank < 12, so pruefe_hebung.py must reject it.
# Block 5 (~1 min): cpsat_hebung.py with (N) and sum dim Z >= 14 in the normal-form case
#          (1, 1, 0) (--norm --norm-gl --gl-fall=1,1,0) must find a model (CP-SAT with
#          several threads is not deterministic, so only the status is compared); the
#          model must pass pruefe_hebung.py and have sum dim Z >= 14 and span < 69.
#
# Python packages: if 'import pysat' (or 'import ortools' for block 5) fails, the
# script creates a temporary venv under $TMPDIR and installs python-sat==1.9.dev27 and
# ortools==9.15.6755 with pip (without an inherited PIP_TARGET), then calls its
# bin/python.  If that fails it stops with exit code 3.
# Exits 0 only if every block succeeds.  Works with PYTHONSAFEPATH=1: the programs are
# called by path and add their own folder to sys.path.
set -eu
DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "$DIR"
TMP=$(mktemp -d "${TMPDIR:-/tmp}/acht.XXXXXX")
trap 'rm -rf "$TMP"' EXIT INT TERM
export PYTHONDONTWRITEBYTECODE=1

fail() { echo "FAILED: $*" >&2; exit 1; }

# ---- Block 1
python3 "$DIR/pruefe_hebung.py" modell-888.txt > "$TMP/pruef.txt" || fail "reference model rejected"
cmp "$TMP/pruef.txt" pruefe-referenz.txt || fail "pruefe_hebung output"
if python3 "$DIR/pruefe_hebung.py" --erwarte-voll modell-888.txt > /dev/null; then
    fail "rank-one span of the reference model is 69"
fi
if python3 "$DIR/pruefe_hebung.py" --falsche-formel modell-888.txt > /dev/null; then
    fail "counter-check --falsche-formel not detected"
fi
python3 - "$DIR/modell-888.txt" "$TMP/falsch.txt" <<'EOF'
import sys, json
line = open(sys.argv[1]).read().split("MODELL ")[1]
m = json.loads(line)
# toggle the k1-coordinate of lambda_{6,1} on all alpha with odd first coordinate (stays linear)
m["L"][1][5] = [[a, k ^ (1 if a & 1 else 0)] for a, k in m["L"][1][5]]
open(sys.argv[2], "w").write("MODELL " + json.dumps(m, separators=(",", ":")) + "\n")
EOF
if python3 "$DIR/pruefe_hebung.py" "$TMP/falsch.txt" > /dev/null; then
    fail "counter-check: changed lambda not detected"
fi
echo "block 1: reference model verified, rank-one span 65 < 69; counter-checks detected"

# ---- Python packages
PY=python3
if ! python3 -c 'import pysat, ortools' 2>/dev/null; then
    echo "pysat or ortools not found, installing into a temporary venv"
    if python3 -m venv "$TMP/venv" \
        && (unset PIP_TARGET; "$TMP/venv/bin/python" -m pip install -q 'python-sat==1.9.dev27' 'ortools==9.15.6755'); then
        PY="$TMP/venv/bin/python"
    else
        echo "cannot provide pysat and ortools; blocks 2-5 not run" >&2
        exit 3
    fi
fi

# ---- Block 2
"$PY" "$DIR/hebung.py" 8 8 8 > "$TMP/h888.txt"
head -n 1 "$TMP/h888.txt" > "$TMP/h888-kopf.txt"
cmp "$TMP/h888-kopf.txt" hebung-referenz.txt || fail "hebung.py output"
python3 "$DIR/pruefe_hebung.py" "$TMP/h888.txt" > "$TMP/pruef2.txt" || fail "model of block 2 rejected"
cat "$TMP/pruef2.txt"
grep -q 'rang_eins_spann=6[0-8] ' "$TMP/pruef2.txt" || fail "block 2: rank-one span not < 69"
echo "block 2: lifted model found and verified"

# ---- Block 2b (~10 s): the hyperplane condition on the M-level model of kappa
"$PY" "$DIR/../opus-14-3-kappa/kopplung.py" ohne 8 8 8 --fix > "$TMP/kappa.txt"
cmp "$TMP/kappa.txt" kappa-modell-888.txt || fail "kappa model differs"
python3 "$DIR/kappa_hyperebene.py" "$TMP/kappa.txt" > "$TMP/hyp.txt"
cmp "$TMP/hyp.txt" kappa-hyperebene-referenz.txt || fail "hyperplane output"
grep -q '^M-Ebene ohne Hyperebenenbedingung: sum dim Z = 16$' "$TMP/hyp.txt" || fail "kappa model: not 16"
grep -q '^Maximum mit Hyperebenenbedingung: 14$' "$TMP/hyp.txt" || fail "hyperplane maximum not 14"
echo "block 2b: kappa model 16 at the M-level, at most 14 with the hyperplane condition"

# ---- Block 3
"$PY" "$DIR/hebung.py" 8 8 8 --anzahl=4 > "$TMP/viele.txt"
python3 "$DIR/pruefe_hebung.py" "$TMP/viele.txt" > "$TMP/pruef3.txt" || fail "a model of block 3 rejected"
cat "$TMP/pruef3.txt"
cmp "$TMP/pruef3.txt" viele-referenz.txt || fail "block 3 output"
[ "$(grep -c '^modell ' "$TMP/pruef3.txt")" -eq 4 ] || fail "block 3: not four models"
[ "$(grep -c 'rang_eins_spann=6[0-8] ' "$TMP/pruef3.txt")" -eq 4 ] || fail "block 3: a rank-one span is not < 69"
echo "block 3: four lifted models, all with rank-one span < 69"

# ---- Block 4
"$PY" "$DIR/hebung.py" 8 8 8 --omega=16 --ohne-n > "$TMP/o16n.txt"
head -n 1 "$TMP/o16n.txt" > "$TMP/o16n-kopf.txt"
cmp "$TMP/o16n-kopf.txt" kontrolle-referenz.txt || fail "control output"
if python3 "$DIR/pruefe_hebung.py" "$TMP/o16n.txt" > "$TMP/pruef4.txt"; then
    fail "block 4: model without (N) accepted"
fi
cat "$TMP/pruef4.txt"
grep -q 'sum_dim_Y_Omega=1[6-9] ' "$TMP/pruef4.txt" || fail "block 4: Omega balance not met"
echo "block 4: control: (O) alone satisfiable, model rejected by the normal rank"

# ---- Block 5
"$PY" "$DIR/cpsat_hebung.py" 8 8 8 --omega=14 --norm --norm-gl --gl-fall=1,1,0 --threads=2 --zeit=600 > "$TMP/cp14.txt"
head -n 1 "$TMP/cp14.txt" | grep -q ' OPTIMAL$' || fail "block 5: CP-SAT found no model"
python3 "$DIR/pruefe_hebung.py" "$TMP/cp14.txt" > "$TMP/pruef5.txt" || fail "block 5: model rejected"
cat "$TMP/pruef5.txt"
grep -q 'sum_dim_Y_Omega=1[4-9] ' "$TMP/pruef5.txt" || fail "block 5: sum dim Z < 14"
grep -q 'rang_eins_spann=6[0-8] ' "$TMP/pruef5.txt" || fail "block 5: span not < 69"
echo "block 5: with (N), sum dim Z >= 14 is satisfiable (CP-SAT); model verified, span < 69"

echo "opus-14-3-acht: all checks passed"
