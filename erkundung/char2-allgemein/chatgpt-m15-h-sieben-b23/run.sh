#!/bin/sh
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
cp "$root"/diag.py "$root"/diag2.py "$root"/joint.py "$root"/endom.py "$root"/tangent.py "$root"/tangent_orbit.py "$root"/coreorbit.py "$root"/corepoly.cpp "$root"/corefinal.py "$root"/coregroup.py "$root"/coreblocks.py "$root"/colors.py "$root"/controls.py "$root"/continue_u3.py "$root"/continue_u12.py "$root"/merge_rest.py "$tmp"/
cp -R "$root/data" "$tmp/data"
cd "$tmp"
export PYTHONSAFEPATH=1
(cd data; sha256sum -c numerical-sha256.txt)
python3 -u diag2.py >diag2.log
python3 -u joint.py >jointfinal.log
python3 -u endom.py >endom.log
python3 -u tangent.py >tangent.log
python3 -u tangent_orbit.py >tangent-orbit.log
python3 -u coreorbit.py >coreorbit.log
c++ -O3 -std=c++17 corepoly.cpp -o corepoly
./corepoly quad >corepoly.log
python3 -u coreblocks.py >coreblocks.log
python3 -u colors.py >colors.log
python3 controls.py >controls.log
python3 -u continue_u3.py >u3.log
python3 -u continue_u12.py >u12.log
python3 merge_rest.py >merge.log
for f in diag2.log jointfinal.log endom.log tangent.log tangent-orbit.log coreorbit.log corepoly.log coreblocks.log colors.log controls.log u3.log u12.log merge.log orbitF4.txt core-polynomial-rest.txt core-block-rest.jsonl core-mark-rest.jsonl core-color-rest.jsonl core-color-rest-u3.jsonl core-color-rest-u12.jsonl core-final-rest.jsonl diag-rest.jsonl; do
  cmp "$root/ref/$f" "$f"
  printf '%s: OK\n' "$f"
done
mkdir tangent
cp diag.py diag2.py endom.py tangent.py coreorbit.py corepoly.cpp corefinal.py coregroup.py coreblocks.py colors.py tangent/
cp "$root"/tangent-src/*.py tangent/
cp -R "$root/data" tangent/data
cd tangent
python3 prepare.py >prepare.log
python3 -u coreorbit.py >orbit.log
../corepoly quad >poly.log
python3 -u coreblocks.py >blocks.log
python3 -u colors.py >colors.log
for f in prepare.log orbit.log poly.log blocks.log colors.log orbitF4.txt core-polynomial-rest.txt core-block-rest.jsonl core-mark-rest.jsonl core-color-rest.jsonl; do
  cmp "$root/ref/tangent/$f" "$f"
  printf 'tangent/%s: OK\n' "$f"
done
printf 'Alle Referenzen identisch.\n' 
