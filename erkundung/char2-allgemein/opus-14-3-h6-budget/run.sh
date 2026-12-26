#!/bin/sh
# Non-binary part of H6 at theta >= 2 (profile 14.3, pi' = 2): budget rows joined
# with the mask register.
# 1. Lemma B, case of two kernel relations (rel2.py).
# 2. T1 budget capacity, T2 UC1 with selections, T3 UC1-UC3 and C in N with
#    selections (n = 1), T4 KMC with selections and mixed terms (n >= 2), at u = 0.
# 3. T3 on a fixed sample of the masks at u = 1 and u = 2.
# 4. Deliberately falsified counter-checks that must be detected.
# The full runs for u = 1, 2 take longer than 30 minutes on two cores; they are
# started only with FULL=1 (see README) and compared with ref/.
# Needs: python3 (standard library only), cmp, awk, grep. No pip install.
set -eu
unset PIP_TARGET PYTHONPATH 2>/dev/null || true
cd "$(dirname "$0")"
mkdir -p build
start=$(date +%s)
fail=0
PY="python3 -I"

check() {  # name, built file, reference file
  if cmp -s "$2" "$3"; then echo "OK $1"; else echo "FAIL $1"; fail=1; fi
}

# 1. Lemma B.
$PY src/rel2.py > build/rel2.txt
check "Lemma B kernel relations" build/rel2.txt ref/rel2.txt

# 2. u = 0, two jobs at a time.
$PY src/t1.py 0 > build/t1.u0.txt &
$PY src/t3.py 0 > build/t3.u0.res.txt 2> build/t3.u0.log &
wait
$PY src/t2.py 0 > build/t2.u0.txt &
$PY src/t4.py 0 > build/t4.u0.txt &
wait
$PY src/agg.py 0 build/t3.u0.log > build/t3.u0.txt
check "T1 u = 0" build/t1.u0.txt ref/t1.u0.txt
check "T2 u = 0" build/t2.u0.txt ref/t2.u0.txt
check "T3 u = 0" build/t3.u0.txt ref/t3.u0.txt
check "T3 u = 0 totals" build/t3.u0.res.txt ref/t3.u0.res.txt
check "T4 u = 0" build/t4.u0.txt ref/t4.u0.txt
# Pattern (2,4,0) survives in no mask at u = 0.
if grep -q 'pattern=(2,4,0)' build/t3.u0.txt; then echo "FAIL (2,4,0) at u = 0"; fail=1; else echo "OK pattern (2,4,0) excluded at u = 0"; fi

# 3. Sample at u = 1 and u = 2 (masks with running number = 0 mod 32).
$PY src/t3.py 1 --part 0/32 > /dev/null 2> build/t3.u1.s.log &
$PY src/t3.py 2 --part 0/32 > /dev/null 2> build/t3.u2.s.log &
wait
$PY src/agg.py 1 build/t3.u1.s.log > build/t3.u1.sample.txt
$PY src/agg.py 2 build/t3.u2.s.log > build/t3.u2.sample.txt
check "T3 u = 1 sample" build/t3.u1.sample.txt ref/t3.u1.sample.txt
check "T3 u = 2 sample" build/t3.u2.sample.txt ref/t3.u2.sample.txt
# The F-rank condition at v = 3 carries no exclusion in the u = 1 sample
# (at u = 2 it is empty: dim U_C >= 1 gives F-rank >= 1).
$PY src/t3.py 1 --part 0/32 --no-frank > /dev/null 2> build/t3.u1.snf.log
$PY src/agg.py 1 build/t3.u1.snf.log > build/t3.u1.snf.txt
check "F-rank condition without effect in the u = 1 sample" build/t3.u1.snf.txt build/t3.u1.sample.txt

# 4. Falsified counter-checks.
# (a) Claim: "with all allowed keys instead of the budget selections the pattern
#     (2,4,0) falls as well".  Detected if (2,4,0) survives in some mask.
$PY src/t3.py 0 --all-keys > /dev/null 2> build/t3.u0.all.log &
# (b) Claim: "the test C in N alone excludes (2,4,0) at u = 0".  Detected if
#     (2,4,0) survives in some mask without UC3.
$PY src/t3.py 0 --no-uc3 > /dev/null 2> build/t3.u0.nouc3.log &
wait
$PY src/agg.py 0 build/t3.u0.all.log > build/t3.u0.all.txt
$PY src/agg.py 0 build/t3.u0.nouc3.log > build/t3.u0.nouc3.txt
a=$(grep 'pattern=(2,4,0)' build/t3.u0.all.txt | awk -F'masks=' '{s+=$2} END{print s+0}')
b=$(grep 'pattern=(2,4,0)' build/t3.u0.nouc3.txt | awk -F'masks=' '{s+=$2} END{print s+0}')
if [ "$a" -gt 0 ]; then echo "OK falsified claim (a) detected ((2,4,0) survives in $a masks with all keys)"; else echo "FAIL falsified claim (a) not detected"; fail=1; fi
if [ "$b" -gt 0 ]; then echo "OK falsified claim (b) detected ((2,4,0) survives in $b masks without UC3)"; else echo "FAIL falsified claim (b) not detected"; fail=1; fi
# (c) Claim: "(2,4,0) survives in every mask at u = 0" (tampered reference).
awk '{print} /pattern=\(1,3,4\)/{x=$0; sub(/\(1,3,4\)/,"(2,4,0)",x); print x}' ref/t3.u0.txt > build/t3.u0.tampered.txt
if ! cmp -s build/t3.u0.txt build/t3.u0.tampered.txt; then echo "OK falsified claim (c) detected"; else echo "FAIL falsified claim (c) not detected"; fail=1; fi

# Optional full runs (FULL=1), every single job below 30 minutes; in total several
# hours on two cores.  T3 at u = 1, 2 in 16 parts, T1 at u = 1, T4 at u = 1, 2.
if [ "${FULL:-0}" = "1" ]; then
  for U in 1 2; do
    i=0
    while [ $i -lt 16 ]; do
      $PY src/t3.py $U --part $i/16 > /dev/null 2> build/t3.u$U.f$i.log &
      $PY src/t3.py $U --part $((i+1))/16 > /dev/null 2> build/t3.u$U.f$((i+1)).log &
      wait
      i=$((i+2))
    done
    $PY src/agg.py $U build/t3.u$U.f*.log > build/t3.u$U.txt
    check "T3 u = $U full" build/t3.u$U.txt ref/t3.u$U.txt
  done
  $PY src/t1.py 1 > build/t1.u1.txt &
  $PY src/t4.py 1 > build/t4.u1.txt &
  wait
  check "T1 u = 1" build/t1.u1.txt ref/t1.u1.txt
  check "T4 u = 1" build/t4.u1.txt ref/t4.u1.txt
  for i in 0 2; do
    $PY src/t4.py 2 --part $i/4 > build/t4.u2.f$i.txt &
    $PY src/t4.py 2 --part $((i+1))/4 > build/t4.u2.f$((i+1)).txt &
    wait
  done
  $PY src/sumres.py build/t4.u2.f*.txt > build/t4.u2.txt
  check "T4 u = 2" build/t4.u2.txt ref/t4.u2.txt
fi

end=$(date +%s)
echo "wall seconds $((end-start))"
if [ "$fail" -ne 0 ]; then echo "run.sh: FAILED"; exit 1; fi
echo "run.sh: all checks passed"
exit 0
