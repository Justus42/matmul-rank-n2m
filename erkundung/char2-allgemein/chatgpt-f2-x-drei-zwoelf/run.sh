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
python3 normalclauses.py > normalclauses.txt; check normalclauses.txt
python3 certificate.py "$BASE" > certificate.txt; check certificate.txt
mkdir -p certout
# Re-run every tree certificate actually needed for a closed row. No costly
# re-run of an open/capped row is needed to verify a negative result.
xargs -P2 -n4 sh -c './"$2" 0 tree "$3" "$4" < "data/$1" > "certout/$1"' _ < certjobs.txt
while read -r f exe cap depth; do cat "certout/$f"; done < certjobs.txt > certout.txt
cmp certout.txt certref.txt
printf 'all necessary tree certificates OK\n'
# All exploratory reference logs remain available; use the optional
# run-all.sh to repeat the open/capped stages as well.
for f in tree50 deeper deeper2 sym150 match2000 moreclauses; do cp "$BASE/ref/$f.txt" .; done
python3 summarize12.py > summary12.txt; check summary12.txt
tail -3 summary12.txt
cat positive12.txt
printf 'all checks OK\n'
