#!/bin/sh
# Non-binary part of H6 at theta >= 2 (profile 14.3, pi' = 2).
# 1. Relation types J of Dot for n = 1, 2, 3 (expected 1 7 225) and point
#    directness at k = 4.
# 2. Mask register (label masks, keys, coefficient dimension n) and the KMC
#    short test, with the capacity filter |Omega| - 15 and without any filter.
# 3. UC1 test (contraction with every f in A*) for n = 1, with and without
#    the F-rank condition.
# 4. Deliberately falsified counter-checks that must be detected.
# Needs: python3 (standard library only), cmp, awk. No pip install.
set -eu
unset PIP_TARGET PYTHONPATH 2>/dev/null || true
cd "$(dirname "$0")"
mkdir -p build
start=$(date +%s)
fail=0
PY="python3 -I"

# 1. Relation types.
j=$($PY src/jcount.py)
if [ "$j" = "1 7 225" ]; then echo "OK relation types $j"; else echo "FAIL relation types $j"; fail=1; fi

# Point directness at k = 4: every non-zero affine point relation inside the
# kernel K = F2^4 with pairwise distinct non-zero values has excess >= 2.
x=$($PY src/p1k4.py)
if [ "$x" = "maps 40320 min excess 2" ]; then echo "OK point directness at k = 4 ($x)"; else echo "FAIL point directness $x"; fail=1; fi

# 2. and 3. Two jobs at a time.
$PY src/kmcrun.py > build/kmc.txt &
$PY src/uc1run.py > build/uc1.txt &
wait
$PY src/kmcrun.py --slack 100 > build/kmc.free.txt &
$PY src/uc1run.py --no-frank > build/uc1.nofrank.txt &
wait
for f in kmc kmc.free uc1; do
  if cmp -s build/$f.txt ref/$f.txt; then echo "OK $f"; else echo "FAIL $f"; fail=1; fi
done
# u = 0: masks with n >= 3 fall without the capacity filter as well,
# the survivors with n = 1, 2 are the same with and without the filter.
a=$(awk '$1=="u=0" && $5=="SURV"' build/kmc.txt | sort)
b=$(awk '$1=="u=0" && $5=="SURV"' build/kmc.free.txt | sort)
c=$(awk '$1=="u=0" && $4!="n=1" && $4!="n=2" && $5=="SURV"' build/kmc.free.txt | wc -l)
if [ "$a" = "$b" ] && [ "$c" -eq 0 ]; then echo "OK u = 0 independent of the capacity filter"; else echo "FAIL u = 0 capacity"; fail=1; fi
if [ "$(grep -v pattern build/uc1.txt)" = "$(grep -v pattern build/uc1.nofrank.txt)" ]; then echo "OK F-rank condition carries no exclusion"; else echo "FAIL F-rank comparison"; fail=1; fi

# 4. Falsified counter-checks.
# (a) Claim: "UC1 excludes the same masks with Delta in place of Delta_f".
$PY src/uc1run.py --delta-full > build/uc1.neg.txt &
# (b) Claim: "masks with a common binary normal fall by the KMC short test".
$PY src/kmcrun.py --with-common-normal --part 0 > build/kmc.neg.txt &
wait
e0=$(grep -v pattern build/uc1.txt | awk '$5=="EXCL"{s+=$6} END{print s+0}')
e1=$(grep -v pattern build/uc1.neg.txt | awk '$5=="EXCL"{s+=$6} END{print s+0}')
if [ "$e1" -lt "$e0" ]; then echo "OK falsified claim (a) detected ($e0 versus $e1 excluded)"; else echo "FAIL falsified claim (a) not detected"; fail=1; fi
s0=$(awk '$1=="u=0" && $5=="SURV"{s+=$7} END{print s+0}' build/kmc.txt)
s1=$(awk '$1=="u=0" && $5=="SURV"{s+=$7} END{print s+0}' build/kmc.neg.txt)
if [ "$s1" -gt "$s0" ]; then echo "OK falsified claim (b) detected ($s1 versus $s0 survive at u = 0)"; else echo "FAIL falsified claim (b) not detected"; fail=1; fi
# (c) Claim: "the KMC short test excludes all of u = 0" (tampered reference).
sed 's/ SURV / EXCL /' ref/kmc.txt > build/kmc.tampered.txt
if ! cmp -s build/kmc.txt build/kmc.tampered.txt && [ "$(awk '$1=="u=0" && $5=="SURV"' build/kmc.txt | wc -l)" -gt 0 ]; then echo "OK falsified claim (c) detected"; else echo "FAIL falsified claim (c) not detected"; fail=1; fi

end=$(date +%s)
echo "wall seconds $((end-start))"
if [ "$fail" -ne 0 ]; then echo "run.sh: FAILED"; exit 1; fi
echo "run.sh: all checks passed"
exit 0
