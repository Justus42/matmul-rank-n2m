#!/bin/sh
# H6 at u = 0, saturated situation with one missing pure path (profile 14.3, pi' = 2,
# rho' = 0, kappa0 = 12, s_* = 1, j = 13, b = 24, Y points P < Q):
# all inactive models and the width-zero Brent test with labels, plus the budget rows
# at u = 0 used for the occurrence of rho' >= 1.
# 1. Stage A: supports of the unique group relation M, now with sum_c n_c <= 12 (C++).
# 2. Stage B/C: all inactive models with sum_c dim L_c = 12, dim X_in = 13 (Python).
# 3. Budget rows at u = 0: colour gaps, rho' bound, kappa0max (Python); the z-pre-test
#    in an independent Python version.
# 4. Stage E (brent1, production mode): models with running number = 0 mod 100
#    (with FULL=1: all models, in parts).
# 5. Independent Python reference (full 56-bit search, no z-pre-test, no in-projection)
#    on three fixed models, compared with the C++ results.
# 6. Deliberately falsified counter-checks that must be detected.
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

check() {  # name, built file, reference file
  if cmp -s "$2" "$3"; then echo "OK $1"; else echo "FAIL $1"; fail=1; fi
}

$CXX -O2 -o build/stage_a src/stage_a.cpp
$CXX -O2 -o build/brent1 src/brent1.cpp

# 1. Stage A (two jobs), limit sum_c n_c <= 12.
build/stage_a 12 build/A12.txt 12 > build/stage_a.12.log &
( build/stage_a 9 build/A9.txt 12 > build/stage_a.9.log
  build/stage_a 10 build/A10.txt 12 > build/stage_a.10.log
  build/stage_a 11 build/A11.txt 12 > build/stage_a.11.log ) &
wait
cat build/stage_a.9.log build/stage_a.10.log build/stage_a.11.log build/stage_a.12.log > build/stage_a.txt
check "stage A counts" build/stage_a.txt ref/stage_a.txt
for m in 9 10 11 12; do check "stage A supports m = $m (same as for s_* = 0)" build/A$m.txt ../opus-14-3-h6-saettigt/ref/A$m.txt; done

# 2. Stage B/C (two jobs).
( $PY src/stage_bc1.py build/A9.txt > build/m1_9.txt 2> build/m1_9.err
  $PY src/stage_bc1.py build/A12.txt > build/m1_12.txt 2> build/m1_12.err ) &
( $PY src/stage_bc1.py build/A10.txt > build/m1_10.txt 2> build/m1_10.err
  $PY src/stage_bc1.py build/A11.txt > build/m1_11.txt 2> build/m1_11.err ) &
wait
cat build/m1_9.err build/m1_10.err build/m1_11.err build/m1_12.err | grep '^m=' > build/stage_bc1.txt
check "stage B/C counts" build/stage_bc1.txt ref/stage_bc1.txt
cat build/m1_9.txt build/m1_10.txt build/m1_11.txt build/m1_12.txt > build/models1.txt
$PY -c "import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" build/models1.txt > build/models1.sha256
check "stage B/C models (SHA-256)" build/models1.sha256 ref/models1.sha256

# 3. Budget rows at u = 0.
$PY src/rows_u0.py > build/rows_u0.txt
check "budget rows at u = 0" build/rows_u0.txt ref/rows_u0.txt

# 3b. z-pre-test, independent Python version (model independent); the C++ count is
#     printed by brent1 on stderr ("zpre cases 3969 survive N").
$PY src/zpre_ref.py > build/zpre.txt
check "z-pre-test (Python)" build/zpre.txt ref/zpre.txt

# 4. Stage E, models with running number = 0 mod 100 (two jobs).
build/brent1 build/models1.txt 5 0 200 -3 > build/e1s.0.txt 2> build/e1s.0.log &
build/brent1 build/models1.txt 5 100 200 -3 > build/e1s.1.txt 2> build/e1s.1.log &
wait
$PY src/summary1.py build/e1s.0.txt build/e1s.1.txt > build/e1.sample.summary.txt
check "stage E, sample" build/e1.sample.summary.txt ref/e1.sample.summary.txt
if grep -q '^every instance excluded: yes$' build/e1.sample.summary.txt; then echo "OK every instance of the sample excluded"; else echo "FAIL not every instance of the sample excluded"; fail=1; fi
cat build/e1s.0.txt build/e1s.1.txt > build/e1s.txt
a=$(awk '/^zpre cases/{print $5}' build/e1s.0.log)
b=$(awk '/^passing total/{print $3}' build/zpre.txt)
if [ "$a" = "$b" ]; then echo "OK z-pre-test: C++ and Python agree ($a of 3969 pass)"; else echo "FAIL z-pre-test: C++ $a, Python $b"; fail=1; fi

# 5. Python reference on the models 0, 30000, 50000 (two jobs).
$PY src/refcheck.py build/models1.txt build/e1s.txt 0 30000 > build/refcheck.a.txt &
$PY src/refcheck.py build/models1.txt build/e1s.txt 50000 > build/refcheck.b.txt &
wait
if grep -q '^refcheck agree: yes$' build/refcheck.a.txt && grep -q '^refcheck agree: yes$' build/refcheck.b.txt; then
  echo "OK Python reference agrees with C++ ($(grep -c ' py ' build/refcheck.a.txt build/refcheck.b.txt | awk -F: '{s+=$2} END{print s}') placement-instances)"
else echo "FAIL Python reference disagrees with C++"; fail=1; fi

# 6. Falsified counter-checks.
# (a) Claim: "even the weakened target (span three instead of five) is never reached".
#     Model 0, placement c_* = 0, p_* = 1, Y points (4, 7) and (5, 7); z-pre-test off
#     for target 3.
build/brent1 build/models1.txt 3 0 100000 0 > build/t3.cpp.all.txt 2> /dev/null
awk '$4=="47" || $4=="57"' build/t3.cpp.all.txt > build/t3.cpp.txt
cases=$(awk '{printf "%s %s %s %s ", substr($4,1,1), substr($4,2,1), substr($5,1,1), substr($5,2,1)}' build/t3.cpp.txt)
# shellcheck disable=SC2086
$PY src/brent_ref1.py build/models1.txt 3 0 0 $cases > build/t3.py.txt
a=$(awk '$7 ~ /^FOUND/' build/t3.cpp.txt | wc -l)
b=$(awk '$8 ~ /^FOUND/' build/t3.py.txt | wc -l)
if [ "$a" -gt 0 ] && [ "$b" -gt 0 ]; then echo "OK falsified claim (a) detected (span three reached: C++ $a, Python $b instances)"; else echo "FAIL falsified claim (a) not detected"; fail=1; fi
awk '{print $1, $4, $5, $6, ($7 ~ /^FOUND/ ? "FOUND" : "excluded")}' build/t3.cpp.txt | sort > build/t3.cpp.cmp
awk '{print $1, $5, $6, $7, ($8 ~ /^FOUND/ ? "FOUND" : "excluded")}' build/t3.py.txt | sort > build/t3.py.cmp
check "weakened target: Python reference agrees with C++" build/t3.cpp.cmp build/t3.py.cmp
# (b) Claim: "one instance of the sample survives" (tampered reference).
awk '{if(!d && $0 ~ /^every instance excluded: yes$/){$0="every instance excluded: no (1)"; d=1} print}' ref/e1.sample.summary.txt > build/e1.tampered.txt
if ! cmp -s build/e1.sample.summary.txt build/e1.tampered.txt; then echo "OK falsified claim (b) detected"; else echo "FAIL falsified claim (b) not detected"; fail=1; fi
# (c) Claim: "the in-projection alone excludes every instance".
n=$(awk '$2=="in_survive"{s+=$3} END{print s+0}' build/e1.sample.summary.txt)
if [ "$n" -gt 0 ]; then echo "OK falsified claim (c) detected ($n instances survive the in-projection)"; else echo "FAIL falsified claim (c) not detected"; fail=1; fi
# (d) Claim: "the z-pre-test alone excludes every placement of the survivors".
n=$(awk '$2=="placement_x"{s+=$3} END{print s+0}' build/e1.sample.summary.txt)
if [ "$n" -gt 0 ]; then echo "OK falsified claim (d) detected ($n placement-instances need the flat lattice)"; else echo "FAIL falsified claim (d) not detected"; fail=1; fi

# Optional (FULL=1): stage E for all models, in 62 parts of 1000 model lines, two jobs
# at a time; every job below 30 minutes on one core.
if [ "${FULL:-0}" = "1" ]; then
  lo=0
  while [ $lo -lt 61914 ]; do
    build/brent1 build/models1.txt 5 0 1 -3 $lo $((lo+1000)) > build/e1.$lo.txt 2> /dev/null &
    build/brent1 build/models1.txt 5 0 1 -3 $((lo+1000)) $((lo+2000)) > build/e1.$((lo+1000)).txt 2> /dev/null &
    wait
    lo=$((lo+2000))
  done
  $PY src/summary1.py build/e1.[0-9]*.txt > build/e1.summary.txt
  check "stage E, all models" build/e1.summary.txt ref/e1.summary.txt
  if grep -q '^every instance excluded: yes$' build/e1.summary.txt; then echo "OK every instance excluded (all models)"; else echo "FAIL not every instance excluded (all models)"; fail=1; fi
fi

end=$(date +%s)
echo "wall seconds $((end-start))"
if [ "$fail" -ne 0 ]; then echo "run.sh: FAILED"; exit 1; fi
echo "run.sh: all checks passed"
exit 0
