#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 pruefer.py > lauf.txt
for f in lauf.txt removed.jsonl rest.jsonl emptyrows.jsonl models-rest.jsonl; do
    cmp "$f" "ref/$f"
done
cat lauf.txt
echo 'Referenzvergleich: alle 5 Dateien identisch.'
