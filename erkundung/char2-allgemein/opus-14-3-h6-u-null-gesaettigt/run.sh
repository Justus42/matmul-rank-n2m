#!/bin/sh
# H6 at u = 0 (profile 14.3, pi' = 2), saturated situations with one point relation
# (rho' = 1, kappa0 = 13): all inactive models, in both parts j = 14 and j = 13.
# 1. Stage A: supports of the unique group relation M, weights 9, 10, 11, limit
#    sum_c n_c <= 14 (C++); compared with ../opus-14-3-h6-saettigt/ref/A*.txt.
# 2. Stage B/C, j = 14 (mode rho1, two-colour filter) and j = 13 (mode rho1s).
# 3. Stage B/C, j = 14, without the filter (mode rho1full): every candidate in full.
# 4. Controls and deliberately falsified counter-checks.
# Needs: python3 (standard library only), a C++ compiler (g++ or $CXX), cmp, awk.
# No pip install.  At most two jobs at a time.
set -eu
unset PIP_TARGET PYTHONPATH 2>/dev/null || true
cd "$(dirname "$0")"
mkdir -p build
start=$(date +%s)
fail=0
PY="python3 -I -B"
CXX="${CXX:-g++}"
BC="$PY src/stage_bcg.py"

check() {  # name, built file, reference file
  if cmp -s "$2" "$3"; then echo "OK $1"; else echo "FAIL $1"; fail=1; fi
}

$CXX -O2 -o build/stage_a src/stage_a.cpp

# 1. Stage A (two jobs), limit sum_c n_c <= 14.
build/stage_a 11 build/A11.txt 14 > build/stage_a.11.log &
( build/stage_a 9 build/A9.txt 14 > build/stage_a.9.log
  build/stage_a 10 build/A10.txt 14 > build/stage_a.10.log ) &
wait
cat build/stage_a.9.log build/stage_a.10.log build/stage_a.11.log > build/stage_a.txt
check "stage A counts" build/stage_a.txt ref/stage_a.txt
for m in 9 10 11; do check "stage A supports m = $m (same as for rho' = 0)" build/A$m.txt ../opus-14-3-h6-saettigt/ref/A$m.txt; done

# 2. Stage B/C with the two-colour filter (two jobs).
( $BC rho1s 13 14 6 build/A9.txt > build/s9.txt 2> build/s9.err ) &
( $BC rho1 13 13 6 build/A9.txt > build/r9.txt 2> build/r9.err
  $BC rho1 13 13 6 build/A10.txt > build/r10.txt 2> build/r10.err
  $BC rho1s 13 14 6 build/A10.txt > build/s10.txt 2> build/s10.err
  $BC rho1s 13 14 6 build/A11.txt > build/s11.txt 2> build/s11.err ) &
wait
for f in r9 r10 s9 s10 s11; do grep '^m=' build/$f.err | sed "s/^/$f /"; done > build/bc.txt
check "stage B/C counts (j = 14 and j = 13)" build/bc.txt ref/bc.txt
n=$(cat build/r9.txt build/r10.txt build/s9.txt build/s10.txt build/s11.txt | wc -l)
if [ "$n" -eq 0 ]; then echo "OK no inactive model for rho' = 1, kappa0 = 13 (j = 14 and j = 13)"; else echo "FAIL $n models"; fail=1; fi

# 3. Stage B/C, j = 14, every candidate checked in full (two jobs).
$BC rho1full 13 13 6 build/A9.txt > build/f9.txt 2> build/f9.err &
$BC rho1full 13 13 6 build/A10.txt > build/f10.txt 2> build/f10.err &
wait
for f in f9 f10; do grep '^m=' build/$f.err | sed "s/^/$f /"; done > build/full.txt
check "stage B/C without filter (counts)" build/full.txt ref/full.txt
n=$(cat build/f9.txt build/f10.txt | wc -l)
if [ "$n" -eq 0 ]; then echo "OK no model without the filter either"; else echo "FAIL $n models without filter"; fail=1; fi
if awk '{for(i=1;i<=NF;i++) if($i ~ /^relprof_/ && $i !~ /^relprof_00=/) bad=1} END{exit bad}' build/full.txt; then
  echo "OK no candidate has any point relation (j = 14)"; else echo "FAIL some candidate has a point relation"; fail=1; fi
if awk '{for(i=1;i<=NF;i++) if($i ~ /^inter[4-9]=/) bad=1} END{exit bad}' build/full.txt; then
  echo "OK no candidate reaches dim(L_c' cap L_c'') >= 4 (j = 14)"; else echo "FAIL two-colour bound reached"; fail=1; fi

# 4. Controls and falsified counter-checks.
$PY src/control.py > build/control.txt
check "controls (point relation seen, column types of [14,2,9])" build/control.txt ref/control.txt
# (a) Claim: "the enumeration finds no model at all" (mode rho0 on the support of weight 9
#     of ../opus-14-3-h6-saettigt must give its 17 236 models, as in its ref/stage_bc.txt).
$BC rho0 12 11 0 ../opus-14-3-h6-saettigt/ref/A9.txt > build/o9.txt 2> build/o9.err
a=$(grep '^m=9' build/o9.err | sed 's/.* ok=//')
b=$(grep '^m=9' ../opus-14-3-h6-saettigt/ref/stage_bc.txt | sed 's/.* ok=//')
if [ "$a" = "$b" ] && [ "$a" -gt 0 ]; then echo "OK falsified claim (a) detected ($a models, as in the earlier report)"; else echo "FAIL falsified claim (a): $a vs $b"; fail=1; fi
# (b) Claim: "a two-colour intersection of dimension two never occurs" (filter bound 2):
#     candidates must appear and all must fail the full check.
awk '{for(i=1;i<=NF;i++) if($i ~ /^inter2=/){split($i,x,"="); s+=x[2]}} END{print s+0}' build/full.txt > build/inter2.txt
n=$(cat build/inter2.txt)
if [ "$n" -gt 0 ]; then echo "OK falsified claim (b) detected ($n candidates with dimension two)"; else echo "FAIL falsified claim (b) not detected"; fail=1; fi
# (c) Tampered reference: one stage B/C count changed must be detected by cmp.
awk '{if(!d && $0 ~ /twocol=/){sub(/twocol=[0-9]+/, "twocol=1"); d=1} print}' ref/bc.txt > build/bc.tampered.txt
if ! cmp -s build/bc.txt build/bc.tampered.txt; then echo "OK falsified claim (c) detected"; else echo "FAIL falsified claim (c) not detected"; fail=1; fi
# (d) Plane form of K4 against the direct check on random candidates.
$PY src/plane_check.py > build/plane.txt
check "plane form of K4 (random candidates)" build/plane.txt ref/plane.txt

end=$(date +%s)
echo "wall seconds $((end-start))"
if [ "$fail" -ne 0 ]; then echo "run.sh: FAILED"; exit 1; fi
echo "run.sh: all checks passed"
exit 0
