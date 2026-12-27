#!/bin/sh
# Report opus-14-3-h6-punktrelation: checks of the computational parts.
# 1. Point-line step of Satz 1 and the case register (twolines.py).
# 2. Random check of Lemma L and Lemma W, with a positive control (lemma_check.py).
# 3. Re-analysis of the kappa0 = 13 candidates of opus-14-3-h6-u-null-gesaettigt-b that
#    have "exactly one relation" (s = 0, supports m = 9 and 10): a copy of its stage_bc13.py
#    with one extra output line writes them out, k13_reanalyse.py classifies them.
# 4. The same stage B/C with a canonical reduction modulo K (s = 0, m = 9): statistics must
#    equal those of the unchanged program.
# 5. Deliberately falsified counter-checks that must be detected.
# FULL=1 also runs step 3 for s = 1, m = 9 (long).
# Needs python3 (standard library only), a C++ compiler (g++ or $CXX), sed, cmp, grep.
# No pip install.  At most two jobs at a time.  Writes only into OUT (default mktemp -d).
# Return code 0 iff all checks pass.
set -eu
unset PIP_TARGET PYTHONPATH 2>/dev/null || true
HERE=$(cd "$(dirname "$0")" && pwd)
B="$HERE/../opus-14-3-h6-u-null-gesaettigt-b"
OUT="${OUT:-$(mktemp -d)}"
PY="python3 -I -B"
CXX="${CXX:-g++}"
FULL="${FULL:-0}"
fail=0
start=$(date +%s)
echo "output directory: $OUT"
check() {  # name, built file, reference file
  if cmp -s "$2" "$3"; then echo "OK $1"; else echo "FAIL $1"; fail=1; fi
}
# copies of stage_bc13.py: (a) one extra output line before the K4 return, (b) canonical reduction
sed 's/^    if cr != NIN: return .K4., None$/    if cr != NIN:\n        sys.stdout.write("K4FAIL %r %r\\n" % (Tp, L)); return "K4", None/' \
  "$B/src/stage_bc13.py" > "$OUT/bc_dump.py"
sed 's/^    red = lambda v: K.red(v)$/    def red(v):\n        for h in sorted(K.piv, reverse=True):\n            if v >> h \& 1: v ^= K.piv[h]\n        return v/' \
  "$B/src/stage_bc13.py" > "$OUT/bc_canon.py"
cp "$B/src/common.py" "$OUT/common.py"
grep -q 'K4FAIL' "$OUT/bc_dump.py" || { echo "FAIL patch (a)"; fail=1; }
grep -q 'sorted(K.piv, reverse=True)' "$OUT/bc_canon.py" || { echo "FAIL patch (b)"; fail=1; }
$CXX -O2 -o "$OUT/stage_a" "$B/src/stage_a.cpp"
"$OUT/stage_a" 9 "$OUT/A9_L13.txt" 13 > /dev/null
"$OUT/stage_a" 10 "$OUT/A10_L13.txt" 13 > /dev/null

# 1. + 2.
$PY "$HERE/src/twolines.py" > "$OUT/twolines.txt"
check "point-line step (twolines)" "$OUT/twolines.txt" "$HERE/ref/twolines.txt"
(
  $PY "$OUT/bc_dump.py" 0 "$OUT/A9_L13.txt" > "$OUT/dump_0_9.txt" 2> "$OUT/dump_0_9.err"
  $PY "$OUT/bc_canon.py" 0 "$OUT/A9_L13.txt" > "$OUT/canon_0_9.txt" 2> "$OUT/canon_0_9.err"
) &
(
  $PY "$OUT/bc_dump.py" 0 "$OUT/A10_L13.txt" > "$OUT/dump_0_10.txt" 2> "$OUT/dump_0_10.err"
  $PY "$HERE/src/lemma_check.py" 1 200000 > "$OUT/lemma_check.txt"
) &
wait
check "Lemma L and Lemma W, random check" "$OUT/lemma_check.txt" "$HERE/ref/lemma_check.txt"
if grep -q 'FAILS' "$OUT/lemma_check.txt"; then echo "FAIL lemma violated"; fail=1; else echo "OK no lemma violated"; fi

# 3. re-analysis kappa0 = 13
check "dump copy s=0 m=9 has the statistics of the original" "$OUT/dump_0_9.err" "$B/ref/m13_0_9.err"
check "dump copy s=0 m=10 has the statistics of the original" "$OUT/dump_0_10.err" "$B/ref/m13_0_10.err"
for f in 0_9 0_10; do
  $PY "$HERE/src/k13_reanalyse.py" "$OUT/dump_$f.txt" > "$OUT/reanalyse_$f.txt"
  check "re-analysis s,m=$f" "$OUT/reanalyse_$f.txt" "$HERE/ref/reanalyse_$f.txt"
done
if [ "$FULL" = 1 ]; then
  "$OUT/stage_a" 9 "$OUT/A9_L14.txt" 14 > /dev/null
  $PY "$OUT/bc_dump.py" 1 "$OUT/A9_L14.txt" > "$OUT/dump_1_9.txt" 2> "$OUT/dump_1_9.err"
  check "dump copy s=1 m=9 has the statistics of the original" "$OUT/dump_1_9.err" "$B/ref/m13_1_9.err"
  $PY "$HERE/src/k13_reanalyse.py" "$OUT/dump_1_9.txt" > "$OUT/reanalyse_1_9.txt"
  check "re-analysis s,m=1_9" "$OUT/reanalyse_1_9.txt" "$HERE/ref/reanalyse_1_9.txt"
fi

# 4. canonical reduction
check "canonical reduction s=0 m=9: same statistics" "$OUT/canon_0_9.err" "$B/ref/m13_0_9.err"

# 5. falsified counter-checks
# (a) claim: every "one relation" candidate has a point relation in one colour
$PY "$HERE/src/k13_reanalyse.py" "$OUT/dump_0_9.txt" FALSIFY > "$OUT/fal_a.txt"
if grep -q 'refuted' "$OUT/fal_a.txt"; then echo "OK falsified claim (a) detected"; else echo "FAIL falsified claim (a) not detected"; fail=1; fi
# (b) claim: with D-inactives on all three lines through one special point, at most two
#     non-special points are reachable (the bound of Satz 1 without its hypothesis)
if grep -q 'D on three lines): max reachable = 2$' "$OUT/twolines.txt"; then echo "FAIL falsified claim (b) not detected"; fail=1; else echo "OK falsified claim (b) detected"; fi
# (c) a falsified reference is detected by cmp
sed 's/delta=1 114/delta=1 115/' "$HERE/ref/reanalyse_0_9.txt" > "$OUT/fal_ref.txt"
if cmp -s "$OUT/reanalyse_0_9.txt" "$OUT/fal_ref.txt"; then echo "FAIL falsified reference not detected"; fail=1; else echo "OK falsified reference detected"; fi

end=$(date +%s)
echo "wall time $((end - start)) s"
if [ "$fail" = 0 ]; then echo "ALL CHECKS PASSED"; else echo "SOME CHECKS FAILED"; fi
exit $fail
