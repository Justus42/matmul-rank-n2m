#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
root="$(pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp"/{coarse,local,normal,contract,stars,rels,slices,carrier,pencilout,final}
{
python3 pruefer.py "$tmp/coarse"
python3 refine.py "$tmp/coarse" "$tmp/local"
python3 normal.py "$tmp/local" "$tmp/normal"
python3 contract.py "$tmp/normal" "$tmp/contract"
python3 stars.py "$tmp/contract" "$tmp/stars"
python3 relations.py "$tmp/stars" "$tmp/rels"
python3 slices.py "$tmp/rels" "$tmp/slices"
python3 carrier.py "$tmp/slices" "$tmp/carrier"
g++ -O3 -std=c++17 pencil.cpp -o "$tmp/pencil"
"$tmp/pencil" > "$tmp/pencil.txt"
# Independent full pencil enumeration must exclude full output rank 33.
awk 'NR>1 && $2>=33{exit 1}' "$tmp/pencil.txt"
python3 pencilapply.py "$tmp/carrier" "$tmp/pencilout"
python3 jointinput.py "$tmp/pencilout/contract-0.jsonl" "$tmp/jointinput.txt"
python3 keyinput.py "$tmp/pencilout/contract-0.jsonl" "$tmp/keyinput.txt"
g++ -O3 -std=c++17 jointbudget.cpp -o "$tmp/joint"
"$tmp/joint" "$tmp/jointinput.txt" "$tmp/keyinput.txt" > "$tmp/final/jointbudget.txt"
python3 register.py "$tmp/pencilout" "$tmp/final"
} | tee "$tmp/lauf.txt"
# reference includes all model records at the surviving stage, full final register and joint witnesses
files=(lauf.txt pencil.txt jointinput.txt keyinput.txt pencilout/contract-0.jsonl pencilout/contract-1.jsonl final/jointbudget.txt final/final-0.jsonl final/final-1.jsonl)
if [[ "${1:-}" == "--make-ref" ]]; then
 for f in "${files[@]}"; do mkdir -p "ref/$(dirname "$f")"; cp "$tmp/$f" "ref/$f"; done
else
 for f in "${files[@]}"; do cmp "$tmp/$f" "ref/$f"; done
 echo "Alle neun Referenzausgaben stimmen."
fi
