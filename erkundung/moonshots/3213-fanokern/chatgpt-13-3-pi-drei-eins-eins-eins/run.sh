#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
ROOT=$(cd -- "$(dirname -- "$0")" && pwd)
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
cp "$ROOT"/{prepare.py,verify_inputs.py,summarize.py,models.jsonl,rows.jsonl,test.cpp,hyper.cpp} "$TMP"/
cd "$TMP"
python3 prepare.py > prepare.txt
g++ -O3 -std=c++17 test.cpp -o joint
g++ -O3 -std=c++17 hyper.cpp -o hyper
for d in 2 3 4; do ./joint model.txt shapes.txt "$d" > "test$d.txt" 2> "joint$d.log"; done
python3 verify_inputs.py test4.txt > verify.txt
# Four independent model groups. Collect all failures explicitly.
pids=()
for m in 1 2 5 6; do
  (./hyper model.txt test4.txt "$m" > "hyper-$m.txt" 2> "hyper-$m.log"; ./hyper model.txt test4.txt "$m" point-first > "early-$m.txt" 2> "early-$m.log") &
  pids+=("$!")
done
for pid in "${pids[@]}"; do wait "$pid"; done
python3 summarize.py "$TMP" > summary.txt
files=(prepare.txt model.txt shapes.txt test2.txt test3.txt test4.txt verify.txt hyper-1.txt hyper-2.txt hyper-5.txt hyper-6.txt early-1.txt early-2.txt early-5.txt early-6.txt rest.jsonl summary.txt)
if [[ "${1:-}" == "--record" ]]; then
 for f in "${files[@]}"; do cp -- "$f" "$ROOT/ref/$f"; done
else
 for f in "${files[@]}"; do cmp -- "$f" "$ROOT/ref/$f"; done
fi
cat summary.txt
echo "Alle ${#files[@]} Referenzausgaben stimmen."
