#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
ROOT=$(cd -- "$(dirname -- "$0")" && pwd)
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
cp "$ROOT"/{prepare.py,verify_inputs.py,scalar.py,visible_config.py,canonconf.py,verify_witnesses.py,lift.py,models.jsonl,rows.jsonl,priorshapes.txt,priorbudget.txt,first.cpp,quotient.cpp,hyper_pilot.cpp} "$TMP"/
cd "$TMP"
python3 prepare.py > prepare.txt
g++ -O3 -std=c++17 first.cpp -o first
g++ -O3 -std=c++17 quotient.cpp -o quotient
g++ -O3 -std=c++17 hyper_pilot.cpp -o hyper-pilot
./first model.txt shapes.txt > first.txt
python3 verify_inputs.py > verify.txt
python3 scalar.py > scalar.txt
python3 canonconf.py > canon.txt
./quotient projections.txt > quotient.txt
python3 verify_witnesses.py > witnesses.txt
# The last two pilot computations are not used to exclude any row.
# Run in parallel; the hyper-pilot tests one representative original model,
# the lift test uses one explicit quotient solution per passing map.
(./hyper-pilot model.txt first.txt 0 > hyper-pilot.txt) & p1=$!
(python3 lift.py > lift.txt) & p2=$!
wait "$p1";wait "$p2"
files=(prepare.txt model.txt shapes.txt first.txt verify.txt scalar.txt configs.json scalarrest.json canon.txt projections.txt projectionmap.jsonl quotient.txt witnesses.txt rest.jsonl rest-models.jsonl hyper-pilot.txt lift.txt lift-witnesses.jsonl)
if [[ "${1:-}" == "--record" ]]; then
 for f in "${files[@]}"; do cp -- "$f" "$ROOT/ref/$f"; done
else
 for f in "${files[@]}"; do cmp -- "$f" "$ROOT/ref/$f"; done
fi
tail -3 scalar.txt
cat canon.txt witnesses.txt lift.txt
echo "Alle ${#files[@]} Referenzausgaben stimmen."
