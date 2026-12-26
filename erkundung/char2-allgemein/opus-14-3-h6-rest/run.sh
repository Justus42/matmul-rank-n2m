#!/bin/sh
# Rest of H6 at theta >= 2 (profile 14.3, pi' = 2).
# 1. The corrected search (dominance check and cache key, see README) reruns the
#    312 rows with theta <= 3 of the old survivor list and reproduces the old
#    result file byte for byte.
# 2. With Lemma R (environment variable R1STRICT) all 321 rows of the old
#    survivor list, the 9 rows with theta = 4 included, are excluded.
# 3. Type-level scalar filter of H6 at breadth one (non-binary part).
# 4. Deliberately falsified counter-checks that must be detected.
# Optional (FULL=1): incidence tables, line facts and element types as in
# opus-14-3-h6-ungesaettigt (about five more minutes).
# Needs: python3 (standard library only), g++ with C++17, awk, sort, sha256sum.
# No pip install.
set -eu
unset PIP_TARGET PYTHONPATH 2>/dev/null || true
cd "$(dirname "$0")"
mkdir -p build
start=$(date +%s)
fail=0
old=../opus-14-3-h6-theta-zwei/ref/survivors.txt

g++ -O2 -std=c++17 -o build/search src/search.cpp

# 0. Rows (same generator as opus-14-3-h6-theta-zwei) and the old survivors.
python3 -I src/gen.py > build/rows.txt 2> build/gen.log
if sha256sum -c ref/sha256-rows.txt; then echo "OK rows equal to opus-14-3-h6-theta-zwei"; else echo "FAIL rows"; fail=1; fi
awk '{print $1}' "$old" > build/old.ids
awk 'NR==FNR{w[$1]=1;next} ($1 in w)' build/old.ids build/rows.txt > build/old.rows
awk '$3<4' build/old.rows > build/run.rows
awk '$3>=4' build/old.rows > build/keep.rows
echo "old survivors $(wc -l < build/old.rows): theta <= 3 $(wc -l < build/run.rows), theta = 4 $(wc -l < build/keep.rows)"

# 1. Corrected search without Lemma R on the theta <= 3 rows.
sh src/par2.sh ./build/search build/run.rows build/result.txt 0 0 0
grep ' SURV ' build/result.txt > build/survivors.txt || true
if cmp -s build/survivors.txt ref/survivors.txt; then echo "OK survivor list (24 rows at theta = 3)"; else echo "FAIL survivor list"; fail=1; fi
python3 -I src/regsub.py build/result.txt > build/register.txt
if cmp -s build/register.txt ref/register.txt; then echo "OK register"; else echo "FAIL register"; fail=1; fi
if sha256sum -c ref/sha256-result.txt; then echo "OK result hash equal to opus-14-3-h6-ungesaettigt"; else echo "FAIL result hash"; fail=1; fi

# 2. With Lemma R on all old survivors (theta = 2, 3, 4).
R1STRICT=1 sh src/par2.sh ./build/search build/old.rows build/strict.txt 0 0 0
n=$(grep -c ' EXCL ' build/strict.txt || true)
k=$(grep -c ' SURV ' build/strict.txt || true)
if [ "$n" -eq "$(wc -l < build/old.rows)" ] && [ "$k" -eq 0 ]; then echo "OK Lemma R: all $n rows excluded"; else echo "FAIL Lemma R run: $n excluded, $k survive"; fail=1; fi
m=$(awk 'NR==FNR{w[$1]=1;next} ($1 in w) && / EXCL /' build/keep.rows build/strict.txt | wc -l)
if [ "$m" -eq "$(wc -l < build/keep.rows)" ]; then echo "OK all $m rows at theta = 4 excluded"; else echo "FAIL theta = 4"; fail=1; fi
if sha256sum -c ref/sha256-strict.txt; then echo "OK strict result hash"; else echo "FAIL strict result hash"; fail=1; fi

# 3. Scalar filter of H6 (type level, breadth one).
python3 -I src/scalar_h6.py > build/scalar.txt
if cmp -s build/scalar.txt ref/scalar.txt; then echo "OK scalar filter table"; else echo "FAIL scalar filter table"; fail=1; fi
z=$(awk '$5=="Y11" && $7!=0' build/scalar.txt | wc -l)
if [ "$z" -eq 0 ]; then echo "OK no single slot word when both Y share their point"; else echo "FAIL single slot words at Y11"; fail=1; fi

# 4. Falsified counter-checks.
# (a) Claim: "Lemma R alone excludes the 24 theta = 3 rows, without B''".
#     Run them with R1STRICT and the old acceptance of unsaturated witnesses.
awk 'NR==FNR{w[$1]=1;next} ($1 in w)' ref/survivors.txt build/run.rows > build/neg.rows
R1STRICT=1 sh src/par2.sh ./build/search build/neg.rows build/neg.txt 0 0 1
k=$(grep -c ' SURV ' build/neg.txt || true)
if [ "$k" -gt 0 ]; then echo "OK falsified claim (a) detected ($k of $(wc -l < build/neg.rows) survive)"; else echo "FAIL falsified claim (a) not detected"; fail=1; fi
# (b) Claim: "the scalar filter needs only the targets t = 1, 2".
python3 -I src/scalar_h6.py --drop-tau4 > build/scalar.neg.txt
z=$(awk '$5=="Y11" && $7!=0' build/scalar.neg.txt | wc -l)
if ! cmp -s build/scalar.neg.txt ref/scalar.txt && [ "$z" -gt 0 ]; then echo "OK falsified claim (b) detected ($z types gain single slots)"; else echo "FAIL falsified claim (b) not detected"; fail=1; fi
# (c) Claim: "the 24 theta = 3 rows fall without Lemma R" (see step 1).
k=$(wc -l < build/survivors.txt)
if [ "$k" -gt 0 ]; then echo "OK falsified claim (c) detected ($k survive without Lemma R)"; else echo "FAIL falsified claim (c) not detected"; fail=1; fi

# 5. Optional: tables and line facts of opus-14-3-h6-ungesaettigt.
if [ "${FULL:-0}" = 1 ]; then
  g++ -O2 -std=c++17 -o build/evtab src/evtab.cpp
  ./build/evtab 4 > build/evtab.txt 2> build/evtab.err
  if cmp -s build/evtab.txt ref/evtab.txt; then echo "OK incidence tables"; else echo "FAIL incidence tables"; fail=1; fi
  python3 -I src/mkev.py build/evtab.txt build/ev.hpp
  if cmp -s build/ev.hpp src/ev.hpp; then echo "OK header from tables"; else echo "FAIL header"; fail=1; fi
  python3 -I src/lines.py > build/lines.txt
  if cmp -s build/lines.txt ref/lines.txt; then echo "OK line facts"; else echo "FAIL line facts"; fail=1; fi
  python3 -I src/types.py build/types.txt > /dev/null
  if cmp -s build/types.txt ref/types.txt; then echo "OK element types"; else echo "FAIL element types"; fail=1; fi
fi

end=$(date +%s)
echo "wall seconds $((end-start))"
if [ "$fail" -ne 0 ]; then echo "run.sh: FAILED"; exit 1; fi
echo "run.sh: all checks passed"
exit 0
