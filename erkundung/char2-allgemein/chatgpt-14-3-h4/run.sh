#!/bin/sh
set -eu
cd "$(dirname "$0")"
base=$(pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' 0
trap 'exit 1' HUP INT TERM
cp "$base"/*.py "$base"/cheap.cpp "$tmp/"
cd "$tmp"
py() {
    python3 -I -c 'import sys,runpy,os;sys.path.insert(0,os.getcwd());sys.argv=sys.argv[1:];runpy.run_path(sys.argv[0],run_name="__main__")' "$@"
}
compare() {
    diff -u "$base/ref/$1" "$1"
    echo "reference $1 matches"
}
py structural.py > structural.txt; compare structural.txt; cat structural.txt
py structural.py --controls > controls.txt; compare controls.txt; cat controls.txt
if py structural.py --falsified > falsified.txt 2> falsified.err; then
    echo "ERROR: falsified hypothesis accepted" >&2; exit 1
fi
compare falsified.txt
grep -q 'deliberately false inner-label price detected' falsified.err
echo "falsified inner-label price rejected as expected"
${CXX:-c++} -O3 -std=c++17 cheap.cpp -o cheap
./cheap > cheap-masks.txt 2> cheap.txt; compare cheap.txt; cat cheap.txt
py cheap_filter.py > cheap_filter.txt; compare cheap_filter.txt
py keil.py > keil.txt; compare keil.txt
py dp_filter.py > dp.txt; compare dp.txt; cat dp.txt
py final_filter.py > final.txt; compare final.txt
py final_filter.py --allcheap > allcheap.txt; compare allcheap.txt
diff -u "$base/ref/rest.jsonl" rest.jsonl
diff -u "$base/ref/rest-allcheap.jsonl" rest-allcheap.jsonl
sha256sum -c "$base/ref/generated.sha256"
echo "all three counterprobes and all reference comparisons passed"
