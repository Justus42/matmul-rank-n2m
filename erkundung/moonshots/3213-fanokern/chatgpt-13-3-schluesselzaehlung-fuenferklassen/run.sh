#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 pruefer.py > catalogue.txt
python3 finish.py > carrier.txt
python3 dirty.py > pencil.txt
python3 -c 'import sys; sys.path.insert(0,"."); import pruefer; pruefer.register()' > register.txt
for f in catalogue.txt carrier.txt pencil.txt register.txt models-stage1.jsonl carrier-proof.jsonl dirty-pencils.jsonl rest-new.jsonl removed.jsonl removed-signatures.jsonl emptyrows.jsonl; do
  cmp "$f" "ref/$f"
done
echo "All 11 reference comparisons identical."
