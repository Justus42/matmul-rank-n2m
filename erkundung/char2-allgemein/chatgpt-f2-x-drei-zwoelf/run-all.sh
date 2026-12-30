#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS >/dev/null
BASE=$(pwd)
D=$(mktemp -d)
trap 'rm -rf "$D"' 0
trap 'exit 1' HUP INT TERM
cp ./*.py ./*.cpp ./*.txt ./*.json "$D/"
cp inherited/rest.txt inherited/summary.txt inherited/gaugeall.txt inherited/moresearch.txt inherited/lastsearch.txt inherited/finalsearch.txt inherited/slot.txt "$D/"
cd "$D"
export PYTHONHASHSEED=0 PYTHONSAFEPATH=1
check() { cmp "$1" "$BASE/ref/$1"; printf '%s OK\n' "$1"; }
python3 prep.py > prepare3.txt
cmp prepare3.txt "$BASE/inherited/prepare3.txt"
sha256sum -c "$BASE/ref/cards.sha256" >/dev/null
python3 listjobs.py > jobs.txt; check jobs.txt
python3 normal12.py > normal12.txt; check normal12.txt
python3 audit12.py > audit12.txt; check audit12.txt
python3 positive12.py > positive12.txt; check positive12.txt
g++ -O3 -std=c++20 solve.cpp -o solve
g++ -O3 -std=c++20 treesolve.cpp -o treesolve
g++ -O3 -std=c++20 symsolve.cpp -o symsolve
g++ -O3 -std=c++20 matchsolve.cpp -o matchsolve
g++ -O3 -std=c++20 complete.cpp -o complete
# Use no more than two concurrent processes, retaining deterministic order.
scan() {
    input=$1
    dest=$2
    exe=$3
    cnt=$4
    depth=$5
    mkdir -p "$dest"
    export dest exe cnt depth
    xargs -P2 -I@ sh -c './"$exe" 0 tree "$cnt" "$depth" < "data/$1" > "$dest/$1"' _ @ < "$input"
    while IFS= read -r f; do cat "$dest/$f"; done < "$input"
}
while read -r f u; do
    if [ "$u" != 0 ]; then ./solve 0 fixed "$u" < "data/$f"; fi
done < jobs.txt > fixed.txt; check fixed.txt
python3 - <<'PY' > fixedjobs.txt
A=dict(l.split()for l in open('jobs.txt'))
for l in open('fixed.txt'):
 if l.startswith('CASE')and 'k=0' in l and 'pass=1' in l:
  a=l.split();f='_'.join(a[1:4])+'.txt';print(f,A[f])
PY
check fixedjobs.txt
head -8 fixedjobs.txt | while read -r f u; do ./complete 0 complete 5000 "$u" < "data/$f"; done > fixedcomplete.txt
check fixedcomplete.txt
tail -n +9 fixedjobs.txt | while read -r f u; do ./complete 0 complete 5000 "$u" < "data/$f"; done > fixedcomplete2.txt
check fixedcomplete2.txt
awk '{print $1}' jobs.txt > treejobs.txt
scan treejobs.txt tree treesolve 50 3 > tree50.txt; check tree50.txt
python3 normalclauses.py > normalclauses.txt; check normalclauses.txt
python3 moreclauses.py > moreclauses.txt; check moreclauses.txt
# The listed follow-up rows are derived by stages.py; verify each list.
python3 stages.py deeper > deeperjobs.txt; check deeperjobs.txt
scan deeperjobs.txt deeper treesolve 350 10 > deeper.txt; check deeper.txt
python3 stages.py deeper2 > deeper2jobs.txt; check deeper2jobs.txt
scan deeper2jobs.txt deeper2 treesolve 2000 21 > deeper2.txt; check deeper2.txt
python3 stages.py sym > symjobs.txt; check symjobs.txt
scan symjobs.txt symscan symsolve 150 10 > sym150.txt; check sym150.txt
python3 stages.py match > matchjobs.txt; check matchjobs.txt
scan matchjobs.txt match matchsolve 2000 21 > match2000.txt; check match2000.txt
python3 summarize12.py > summary12.txt; check summary12.txt
tail -3 summary12.txt
cat positive12.txt
printf 'all checks OK\n'
