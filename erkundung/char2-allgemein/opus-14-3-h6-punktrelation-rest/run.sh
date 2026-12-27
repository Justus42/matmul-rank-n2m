#!/bin/sh
# Report opus-14-3-h6-punktrelation-rest: exhaustive search over column configurations.
# 1. Brute-force check of the tensor form of D-injectivity (verify.py di).
# 2. colsearch.py for every case (j, dim L0) of rho' = 1, kappa0 = 12, ker T = 0 at u = 0:
#    j = 14 with dim L0 = 1, 2 and j = 13 with dim L0 = 1, 2, 3 (dim L0 = 3 in two parts).
#    Every run must report survivors=0.
# 3. Falsified conditions that must produce survivors: relation points >= 3 instead of 6
#    (dim L0 = 1) and >= 4 instead of 6 (dim L0 = 2).  verify.py re-checks every survivor
#    with a brute-force DI test: all satisfy the falsified conditions, none the true ones.
# 4. A falsified reference must be rejected by cmp.
# Needs python3 (standard library only), cmp, grep, sed.  No pip install.  At most two jobs
# at a time.  Writes only into OUT (default mktemp -d).  Return code 0 iff all checks pass.
set -eu
unset PIP_TARGET PYTHONPATH 2>/dev/null || true
HERE=$(cd "$(dirname "$0")" && pwd)
OUT="${OUT:-$(mktemp -d)}"
PY="python3 -I -B"
S="$HERE/src"
fail=0
start=$(date +%s)
echo "output directory: $OUT"
check() {  # name, built file, reference file
  if cmp -s "$2" "$3"; then echo "OK $1"; else echo "FAIL $1"; fail=1; fi
}
(
  $PY "$S/verify.py" di 1 20000 > "$OUT/di.txt"
  $PY "$S/colsearch.py" 14 1 > "$OUT/c14_1.txt" 2> /dev/null
  $PY "$S/colsearch.py" 14 2 > "$OUT/c14_2.txt" 2> /dev/null
  $PY "$S/colsearch.py" 13 1 > "$OUT/c13_1.txt" 2> /dev/null
  $PY "$S/colsearch.py" 13 2 > "$OUT/c13_2.txt" 2> /dev/null
  $PY "$S/colsearch.py" 14 1 relmin=3 > "$OUT/f14_1.txt" 2> /dev/null
  $PY "$S/colsearch.py" 14 2 relmin=4 > "$OUT/f14_2.txt" 2> /dev/null
  $PY "$S/colsearch.py" 13 3 part=1/2 > "$OUT/c13_3b.txt" 2> /dev/null
) &
(
  $PY "$S/colsearch.py" 13 3 part=0/2 > "$OUT/c13_3a.txt" 2> /dev/null
) &
wait
check "DI tensor test = brute force" "$OUT/di.txt" "$HERE/ref/di.txt"
grep -q 'disagreements 0$' "$OUT/di.txt" && echo "OK no disagreement" || { echo "FAIL DI disagreement"; fail=1; }
for f in c14_1 c14_2 c13_1 c13_2 c13_3a c13_3b; do
  check "search $f" "$OUT/$f.txt" "$HERE/ref/$f.txt"
  if grep -q ' survivors=0$' "$OUT/$f.txt" && ! grep -q '^T ' "$OUT/$f.txt"; then
    echo "OK $f has no surviving configuration"
  else
    echo "FAIL $f has survivors"; fail=1
  fi
done
# falsified conditions
for f in f14_1:9:3 f14_2:8:4; do
  n=${f%%:*}; r=${f#*:}; b=${r%%:*}; m=${r#*:}
  check "falsified search $n" "$OUT/$n.txt" "$HERE/ref/$n.txt"
  if grep -q '^T ' "$OUT/$n.txt"; then echo "OK $n: falsified condition gives survivors"; else echo "FAIL $n: no survivors"; fail=1; fi
  $PY "$S/verify.py" surv "$OUT/$n.txt" "$b" "$m" > "$OUT/$n.v1"
  $PY "$S/verify.py" surv "$OUT/$n.txt" "$b" 6 > "$OUT/$n.v2"
  t=$(grep -c '^T ' "$OUT/$n.txt")
  grep -q "re-checked $t, all conditions hold $t\$" "$OUT/$n.v1" && echo "OK $n: all survivors pass the falsified conditions (brute force)" || { echo "FAIL $n v1"; fail=1; }
  grep -q "re-checked $t, all conditions hold 0\$" "$OUT/$n.v2" && echo "OK $n: no survivor passes the true conditions (brute force)" || { echo "FAIL $n v2"; fail=1; }
done
# a falsified reference must be rejected
sed 's/survivors=0/survivors=1/' "$HERE/ref/c14_2.txt" > "$OUT/bad_ref.txt"
if cmp -s "$OUT/c14_2.txt" "$OUT/bad_ref.txt"; then echo "FAIL falsified reference accepted"; fail=1; else echo "OK falsified reference rejected"; fi
end=$(date +%s)
echo "wall time $((end - start)) s"
if [ "$fail" -eq 0 ]; then echo "ALL CHECKS PASSED"; else echo "SOME CHECKS FAILED"; fi
exit "$fail"
