#!/bin/sh
set -eu
cd "$(dirname "$0")"
base=$(pwd)
sha256sum -c SHA256SUMS >/dev/null
w=$(mktemp -d "${TMPDIR:-/tmp}/x10.XXXXXX")
trap 'rm -rf "$w"' 0 HUP INT TERM
cp ./*.py ./*.txt ./*.json "$w/"
cd "$w"
export PYTHONSAFEPATH=1
export PYTHONDONTWRITEBYTECODE=1
export PYTHONHASHSEED=0
python3 slot.py > slot.txt
cmp slot.txt "$base/ref/slot.txt"
for p in inactive_dims budget_unfiltered pairgap directforce normgap support audit combined rest probes positive; do
  python3 "$p.py" > "$p.txt"
  cmp "$p.txt" "$base/ref/$p.txt"
  echo "$p: identisch"
done
