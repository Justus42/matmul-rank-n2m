#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS >/dev/null
D=$(mktemp -d)
trap 'rm -rf "$D"' EXIT HUP INT TERM
cp ./*.py ./*.cpp ./*.sh ./*.txt ./*.json "$D/"
BASE=$(pwd)
cd "$D"
export PYTHONHASHSEED=0
export PYTHONSAFEPATH=1
check() { cmp "$1" "$BASE/ref/$1"; printf '%s OK\n' "$1"; }
python3 slot.py > slot.txt; check slot.txt
python3 rest.py > rest.txt; check rest.txt
python3 closure.py > closure.txt; check closure.txt
python3 audit_xi.py > audit_xi.txt; check audit_xi.txt
python3 prep.py > prepare3.txt; check prepare3.txt
g++ -O3 -std=c++20 ranksearch.cpp -o ranksearch
sh gaugesearch.sh > gaugeall.txt; check gaugeall.txt
# Extend only the capped rows of forms without a witness in the first round.
python3 - <<'PY' > morejobs.txt
import re,collections
d=collections.defaultdict(list)
for l in open('gaugeall.txt'):
 m=re.match(r'CASE (\d+) (\d+) (\d+) k=(\d+) .*?pass=(\d+) cap=(\d+)',l)
 if m:
  i,j,h,k,p,c=map(int,m.groups());d[i].append((j,h,p,c))
for i,v in sorted(d.items()):
 if not any(p for j,h,p,c in v):
  for j,h,p,c in v:
   if c:print(f'{i}_{j}_{h}.txt')
PY
check morejobs.txt
while IFS= read -r p; do ./ranksearch 10000000 < "data/$p"; done < morejobs.txt > moresearch.txt
check moresearch.txt
awk '/cap=1/{print $2 "_" $3 "_" $4 ".txt"}' moresearch.txt > lastjobs.txt
check lastjobs.txt
while IFS= read -r p; do ./ranksearch 100000000 < "data/$p"; done < lastjobs.txt > lastsearch.txt
check lastsearch.txt
./ranksearch 1000000000 < data/227_0_0.txt > finalsearch.txt; check finalsearch.txt
python3 summary.py > summary.txt; check summary.txt
./ranksearch 0 nogauge < data/181_0_0.txt > ungauge.txt; check ungauge.txt
python3 witness.py > witness.txt; check witness.txt
python3 positive.py > positive.txt; check positive.txt
tail -2 summary.txt
cat audit_xi.txt
printf 'all checks OK\n'
