#!/bin/sh
# Binary residue of H6 at theta >= 2 (profile 14.3, pi' = 2): point price B''
# for non-direct colour hulls.
# Input: the survivor list of opus-14-3-h6-theta-zwei (ref/survivors.txt there).
# Reruns its rows with theta <= 3 with the new joint test (B'' with the exact
# incidence tables of ref/evtab.txt), compares with the reference, recomputes
# the incidence tables and the line facts, and runs a deliberately falsified
# counter-check that must change the result.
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
g++ -O2 -std=c++17 -o build/evtab src/evtab.cpp

# 1. Rows (same generator as opus-14-3-h6-theta-zwei) and the old survivors.
python3 -I src/gen.py > build/rows.txt 2> build/gen.log
if sha256sum -c ref/sha256-rows.txt; then echo "OK rows equal to opus-14-3-h6-theta-zwei"; else echo "FAIL rows"; fail=1; fi
awk '{print $1}' "$old" > build/old.ids
awk 'NR==FNR{w[$1]=1;next} ($1 in w)' build/old.ids build/rows.txt > build/old.rows
awk '$3<4' build/old.rows > build/run.rows
awk '$3>=4' build/old.rows > build/keep.rows
echo "old survivors $(wc -l < build/old.rows), rerun (theta <= 3) $(wc -l < build/run.rows), kept (theta = 4) $(wc -l < build/keep.rows)"

# 2. Incidence tables: the scalar tables up to eps = 4 are recomputed in the
# background and compared with ref/evtab.txt (the header src/ev.hpp is made
# from that file by src/mkev.py).
./build/evtab 4 > build/evtab.txt 2> build/evtab.err &
evpid=$!

# 3. Main run.
sh src/par2.sh ./build/search build/run.rows build/result.txt 0 0 0
grep ' SURV ' build/result.txt > build/survivors.txt || true
if cmp -s build/survivors.txt ref/survivors.txt; then echo "OK survivor list"; else echo "FAIL survivor list"; fail=1; fi
python3 -I src/regsub.py build/result.txt > build/register.txt
if cmp -s build/register.txt ref/register.txt; then echo "OK register"; else echo "FAIL register"; fail=1; fi
if sha256sum -c ref/sha256-result.txt; then echo "OK result hash"; else echo "FAIL result hash"; fail=1; fi
m=$(awk 'NR==FNR{w[$1]=1;next} ($1 in w) && $3==2' build/survivors.txt build/rows.txt | wc -l)
if [ "$m" -eq 0 ]; then echo "OK no survivor at theta = 2"; else echo "FAIL $m survivors at theta = 2"; fail=1; fi

wait $evpid
if cmp -s build/evtab.txt ref/evtab.txt; then echo "OK incidence tables"; else echo "FAIL incidence tables"; fail=1; fi
python3 -I src/mkev.py build/evtab.txt build/ev.hpp
if cmp -s build/ev.hpp src/ev.hpp; then echo "OK header from tables"; else echo "FAIL header"; fail=1; fi

# 4. Line facts (section 2.3 of the report).
python3 -I src/lines.py > build/lines.txt
if cmp -s build/lines.txt ref/lines.txt; then echo "OK line facts"; else echo "FAIL line facts"; fail=1; fi
python3 -I src/types.py build/types.txt > /dev/null
if cmp -s build/types.txt ref/types.txt; then echo "OK element types"; else echo "FAIL element types"; fail=1; fi

# 5. Falsified counter-check: claim "the theta = 2, u = 0 rows of the old
# register are excluded even without B''".  Run them with the old acceptance
# of unsaturated witnesses (b2mode 1).  The claim is false iff survivors
# appear; the check passes only if they do.
awk '$2==0 && $3==2' build/run.rows > build/neg.rows
sh src/par2.sh ./build/search build/neg.rows build/neg.result.txt 0 0 1
k=$(grep -c ' SURV ' build/neg.result.txt || true)
if [ "$k" -gt 0 ]; then echo "OK falsified counter-check detected ($k of $(wc -l < build/neg.rows) survive without B'')"; else echo "FAIL falsified counter-check not detected"; fail=1; fi

end=$(date +%s)
echo "wall seconds $((end-start))"
if [ "$fail" -ne 0 ]; then echo "run.sh: FAILED"; exit 1; fi
echo "run.sh: all checks passed"
exit 0
