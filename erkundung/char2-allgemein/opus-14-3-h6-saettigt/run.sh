#!/bin/sh
# Saturated H6 situation at u = 0 (profile 14.3, pi' = 2, kappa0 = 12, s_* = 0):
# all inactive models and the width-zero Brent test with labels.
# 1. Stage A: supports of the unique group relation M (C++).
# 2. Stage B/C: all inactive models (Python); their colour data.
# 3. Stage E, both Y at one point P: every model, every P, every Y type (C++, two jobs).
# 4. Stage E, Y points P < Q: a fixed sample of the models (with FULL=1: all models).
# 5. Independent Python reference on fixed models, compared with the C++ results.
# 6. Deliberately falsified counter-checks that must be detected.
# Needs: python3 (standard library only), a C++ compiler (g++ or $CXX), cmp, awk.
# No pip install.
set -eu
unset PIP_TARGET PYTHONPATH 2>/dev/null || true
cd "$(dirname "$0")"
mkdir -p build
start=$(date +%s)
fail=0
PY="python3 -I -B"
CXX="${CXX:-g++}"

check() {  # name, built file, reference file
  if cmp -s "$2" "$3"; then echo "OK $1"; else echo "FAIL $1"; fail=1; fi
}

$CXX -O2 -o build/stage_a src/stage_a.cpp
$CXX -O2 -o build/brent src/brent.cpp

# 1. Stage A (two jobs).
build/stage_a 12 build/A12.txt > build/stage_a.12.log &
( build/stage_a 9 build/A9.txt > build/stage_a.9.log
  build/stage_a 10 build/A10.txt > build/stage_a.10.log
  build/stage_a 11 build/A11.txt > build/stage_a.11.log ) &
wait
cat build/stage_a.9.log build/stage_a.10.log build/stage_a.11.log build/stage_a.12.log > build/stage_a.txt
check "stage A counts" build/stage_a.txt ref/stage_a.txt
for m in 9 10 11 12; do check "stage A supports m = $m" build/A$m.txt ref/A$m.txt; done

# 2. Stage B/C.
$PY src/stage_bc.py build/A9.txt build/A10.txt build/A11.txt build/A12.txt > build/models.txt 2> build/stage_bc.txt
check "stage B/C counts" build/stage_bc.txt ref/stage_bc.txt
$PY -c "import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" build/models.txt > build/models.sha256
check "stage B/C models (SHA-256)" build/models.sha256 ref/models.sha256
$PY src/betas.py build/models.txt > build/betas.txt
check "colour data of the models" build/betas.txt ref/betas.txt

# 3. Stage E, both Y at one point, all models (two jobs).
build/brent build/models.txt 5 0 2 0 > build/e0.0.txt 2> build/e0.0.log &
build/brent build/models.txt 5 1 2 0 > build/e0.1.txt 2> build/e0.1.log &
wait
$PY src/summary.py build/e0.0.txt build/e0.1.txt > build/e0.summary.txt
check "stage E, one Y point, all models" build/e0.summary.txt ref/e0.summary.txt
if grep -q '^every instance excluded: yes$' build/e0.summary.txt; then echo "OK every instance excluded (one Y point)"; else echo "FAIL not every instance excluded (one Y point)"; fail=1; fi

# 4. Stage E, Y points P < Q, models with running number = 0 mod 100 (two jobs).
build/brent build/models.txt 5 0 200 1 > build/e1s.0.txt 2> build/e1s.0.log &
build/brent build/models.txt 5 100 200 1 > build/e1s.1.txt 2> build/e1s.1.log &
wait
$PY src/summary.py build/e1s.0.txt build/e1s.1.txt > build/e1.sample.summary.txt
check "stage E, two Y points, sample" build/e1.sample.summary.txt ref/e1.sample.summary.txt

# 5. Python reference: four models at one Y point, one model at two Y points.
$PY src/brent_ref.py build/models.txt 5 0 0 20000 > build/ref0a.txt &
$PY src/brent_ref.py build/models.txt 5 0 32000 37000 > build/ref0b.txt &
wait
$PY src/brent_ref.py build/models.txt 5 1 25000 > build/ref1.txt &
build/brent build/models.txt 5 25000 37396 1 > build/ref1.cpp.txt 2> /dev/null &
wait
cat build/ref0a.txt build/ref0b.txt build/ref1.txt | awk '{print $1, $5, $6, $7}' | sort > build/ref.py.txt
{ cat build/e0.0.txt build/e0.1.txt | awk '$1==0||$1==20000||$1==32000||$1==37000'; cat build/ref1.cpp.txt; } | awk '{print $1, $4, $5, $6}' | sort > build/ref.cpp.txt
check "Python reference agrees with C++" build/ref.py.txt build/ref.cpp.txt

# 6. Falsified counter-checks.
# (a) Claim: "even the weakened target (span three instead of five) is never reached".
#     Detected if the C++ test and the Python reference both find a solution.
awk 'NR==10001||NR==15001||NR==30001' build/models.txt > build/three.txt
build/brent build/three.txt 3 0 1 0 > build/t3.cpp.txt 2> /dev/null
$PY src/brent_ref.py build/three.txt 3 0 0 1 2 > build/t3.py.txt
a=$(awk '$6 ~ /^FOUND/' build/t3.cpp.txt | wc -l)
b=$(awk '$7 ~ /^FOUND/' build/t3.py.txt | wc -l)
if [ "$a" -gt 0 ] && [ "$b" -gt 0 ]; then echo "OK falsified claim (a) detected (span three reached: C++ $a, Python $b instances)"; else echo "FAIL falsified claim (a) not detected"; fail=1; fi
awk '{print $1, $4, $5, ($6 ~ /^FOUND/ ? "FOUND" : $6)}' build/t3.cpp.txt | sort > build/t3.cpp.cmp
awk '{print $1, $5, $6, ($7 ~ /^FOUND/ ? "FOUND" : $7)}' build/t3.py.txt | sort > build/t3.py.cmp
check "weakened target: Python reference agrees with C++" build/t3.cpp.cmp build/t3.py.cmp
# (b) Claim: "one instance at one Y point survives" (tampered reference).
awk '{if(!d && $0 ~ /excl/){sub(/excl/,"FOUND"); d=1} print}' ref/e0.summary.txt > build/e0.tampered.txt
if ! cmp -s build/e0.summary.txt build/e0.tampered.txt; then echo "OK falsified claim (b) detected"; else echo "FAIL falsified claim (b) not detected"; fail=1; fi

# Optional (FULL=1): stage E at two Y points for all models, in 32 parts, two jobs
# at a time; each job well below 30 minutes, about 80 minutes in total on two cores.
if [ "${FULL:-0}" = "1" ]; then
  i=0
  while [ $i -lt 32 ]; do
    build/brent build/models.txt 5 $i 32 1 > build/e1.$i.txt 2> /dev/null &
    build/brent build/models.txt 5 $((i+1)) 32 1 > build/e1.$((i+1)).txt 2> /dev/null &
    wait
    i=$((i+2))
  done
  $PY src/summary.py build/e1.[0-9]*.txt > build/e1.summary.txt
  check "stage E, two Y points, all models" build/e1.summary.txt ref/e1.summary.txt
fi

end=$(date +%s)
echo "wall seconds $((end-start))"
if [ "$fail" -ne 0 ]; then echo "run.sh: FAILED"; exit 1; fi
echo "run.sh: all checks passed"
exit 0
