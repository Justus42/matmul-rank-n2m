#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 pruefer.py > lauf.txt
for f in lauf.txt rest.jsonl removed.jsonl emptyrows.jsonl models.jsonl surviving-signatures.jsonl; do
    cmp "$f" "ref/$f"
done
cat lauf.txt
echo 'Referenzvergleich: alle 6 Dateien identisch.'
