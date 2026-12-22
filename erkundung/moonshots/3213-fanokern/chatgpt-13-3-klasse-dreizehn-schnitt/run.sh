#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 pruefer.py > lauf.txt
for f in lauf.txt removed-signatures.jsonl model-rest.jsonl removed-rows.jsonl rest-new.jsonl emptyrows.jsonl; do
    cmp "$f" "ref/$f"
done
cat lauf.txt
echo 'Referenzvergleich: alle 6 Dateien identisch.'
