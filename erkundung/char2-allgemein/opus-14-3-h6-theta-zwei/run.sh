#!/bin/sh
# Binary part of H6 for theta >= 2 (profile 14.3, pi' = 2).
# Generates the binary rows, runs the label-mask search with dominance on two
# processes, compares with the reference, and runs a deliberately falsified
# counter-check (point price B' switched off) that must change the result.
# Needs: python3 (standard library only), g++ with C++17.  No pip install.
set -eu
unset PIP_TARGET PYTHONPATH 2>/dev/null || true
cd "$(dirname "$0")"
mkdir -p build
start=$(date +%s)
fail=0

g++ -O2 -std=c++17 -o build/search src/search.cpp

python3 -I src/gen.py > build/rows.txt 2> build/gen.log
cat build/gen.log
python3 -I src/drive.py ./build/search build/rows.txt build/result.txt 2 | tee build/drive.log

if sha256sum -c ref/sha256.txt; then echo "OK reference hashes"; else echo "FAIL reference hashes"; fail=1; fi
grep ' SURV ' build/result.txt > build/survivors.txt || true
if cmp -s build/survivors.txt ref/survivors.txt; then echo "OK survivor list"; else echo "FAIL survivor list"; fail=1; fi
python3 -I src/summary.py build/result.txt > build/register.txt
if cmp -s build/register.txt ref/register.txt; then echo "OK register"; else echo "FAIL register"; fail=1; fi

# Known positive: every binary row of u=2, theta=2, delta=(0,2,2) is excluded.
python3 -I src/select.py 2 2 0 2 2 > build/sel.ids
awk 'NR==FNR{want[$1]=1;next} ($1 in want)' build/sel.ids build/rows.txt > build/sel.rows
n=$(awk 'NR==FNR{want[$1]=1;next} ($1 in want) && / SURV /' build/sel.ids build/result.txt | wc -l)
if [ "$n" -eq 0 ]; then echo "OK u=2 theta=2 delta=(0,2,2) excluded"; else echo "FAIL u=2 theta=2 delta=(0,2,2) has $n survivors"; fail=1; fi

# Falsified counter-check: claim "the exclusion of u=2, theta=2, delta=(0,2,2)
# does not need the point price B'".  Run these rows with B' switched off
# (pointmode 1).  The claim is false iff survivors appear; the check passes
# only if they do.
python3 -I src/drive.py ./build/search build/sel.rows build/neg.result.txt 2 1 | tee build/neg.log
m=$(grep -c ' SURV ' build/neg.result.txt || true)
if [ "$m" -gt 0 ]; then echo "OK falsified counter-check detected ($m survivors without B')"; else echo "FAIL falsified counter-check not detected"; fail=1; fi

end=$(date +%s)
echo "wall seconds $((end-start))"
if [ "$fail" -ne 0 ]; then echo "run.sh: FAILED"; exit 1; fi
echo "run.sh: all checks passed"
exit 0
