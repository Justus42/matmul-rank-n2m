#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONSAFEPATH=1
python3 relation.py > relation.out
python3 relation.py --drop > negative.out
if python3 relation.py --falsified > falsified.out 2>&1; then
  echo 'Falsified test unexpectedly accepted' >&2
  exit 1
fi
grep -q 'deliberately false exclusion detected' falsified.out
python3 kernel.py > kernel.out
python3 masks.py > masks.out
c++ -O3 -std=c++17 cheap.cpp -o cheap
./cheap > cheap-masks.txt 2> cheap-count.txt
c++ -O3 -std=c++17 cheap-uone.cpp -o cheap-uone
./cheap-uone > cheap-uone-masks.txt 2> cheap-uone-count.txt
python3 intersect.py > intersect.out
python3 pencil.py > pencil.out
python3 uone.py > uone.out
python3 uone-bin.py > uone-bin.out
for f in relation.out negative.out kernel.out masks.out cheap-count.txt cheap-uone-count.txt intersect.out pencil.out uone.out uone-bin.out; do
  cmp "$f" "ref/$f"
done
sha256sum -c ref/generated.sha256
for f in bin.jsonl allcheap.jsonl nonbin-1.jsonl nonbin-2.jsonl uone-bin.jsonl uone-nonbin.jsonl uone-theta1.jsonl; do
 cmp "$f" "ref/$f"
done
echo 'All reference comparisons and negative controls passed.'
