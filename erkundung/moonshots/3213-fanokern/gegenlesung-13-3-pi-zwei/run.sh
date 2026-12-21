#!/bin/sh
# Reproduces the spot checks of gegenlesung-13-3-pi-zwei.md; compares nothing,
# prints everything (output stored in stichproben.txt).
set -eu
here="$(cd "$(dirname "$0")" && pwd)"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
cd "$here/../chatgpt-13-3-pi-zwei"
echo "== e_positiv_ymx.py"
python3 budgets.py "$tmp/zw.tsv" >/dev/null
PYTHONDONTWRITEBYTECODE=1 python3 "$here/e_positiv_ymx.py" "$tmp/zw.tsv"
cd "$here/../chatgpt-13-3-pi-zwei-rest"
echo "== count_ohne_streichungen.py"
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 "$here/count_ohne_streichungen.py" input.jsonl
cd "$here"
echo "== budget_b.py"
python3 budget_b.py
echo "== einrelation_unabhaengig.py"
python3 einrelation_unabhaengig.py
