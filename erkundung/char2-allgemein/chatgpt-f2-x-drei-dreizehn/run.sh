#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS >/dev/null
sha256sum -c cards.sha256 >/dev/null
BASE=$(pwd)
D=$(mktemp -d)
trap 'rm -rf "$D"' 0
trap 'exit 1' HUP INT TERM
cp ./*.py ./*.cpp ./*.txt ./*.json ./*.sha ./*.sha256 "$D/"
cp -r data "$D/"
cd "$D"
export PYTHONSAFEPATH=1 PYTHONHASHSEED=0 OMP_NUM_THREADS=1
check() { cmp "$1" "$BASE/ref/$1"; printf '%s OK\n' "$1"; }
g++ -O3 -std=c++20 xiii.cpp -o xiii
scan() {
 list=$1; dest=$2; cnt=$3; depth=$4; mode=$5
 mkdir -p "$dest"
 export dest cnt depth mode
 xargs -P2 -I@ sh -c './xiii 0 tree "$cnt" "$depth" "$mode" < "data/$1" > "$dest/$1"' _ @ < "$list"
 while IFS= read -r f; do cat "$dest/$f"; done < "$list"
}
scan remaining.txt roots 1 1 31 > root.txt; check root.txt
scan basicjobs.txt normal 1 1 4 > basic.txt; check basic.txt
scan singles.txt single 350 22 511 > single.txt; check single.txt
python3 independent13.py 106_2_0.txt 174_3_0.txt > independent13.txt; check independent13.txt
python3 gauge13.py 212_2_0.txt 224_0_0.txt 234_0_0.txt > gauge13.txt; check gauge13.txt
python3 probes13.py > probes13.txt; check probes13.txt
python3 positive12.py > positive12.txt; check positive12.txt
python3 summary13.py > summary13.txt; check summary13.txt
python3 structure13.py > structure13.txt; check structure13.txt
cat summary13.txt
printf 'all checks OK\n'
