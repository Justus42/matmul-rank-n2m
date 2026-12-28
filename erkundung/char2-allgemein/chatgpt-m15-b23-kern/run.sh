#!/bin/sh
set -eu
cd "$(dirname "$0")"
here=$(pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' 0 1 2 15
cp "$here"/*.py "$tmp"
cp -R "$here/data" "$tmp/data"
cd "$tmp"
(cd data && sha256sum -c SHA256SUMS)
python3 extend.py > universal.log
python3 fullblocks.py > fullblocks.log
python3 dedup.py > dedup.log
python3 dual.py > dual.log
for f in paired3 saturation extra; do
    python3 "$f.py" 0 2 > "$f-0.log" & p0=$!
    python3 "$f.py" 1 2 > "$f-1.log" & p1=$!
    wait "$p0"
    wait "$p1"
done
python3 endu2.py > endu2.log
python3 summary.py > summary.log
python3 probes.py > probes.log
for f in "$here"/ref/*; do
    case "$(basename "$f")" in full-run.txt) continue;; esac
    cmp "$f" "$(basename "$f")"
done
cat summary.log
cat probes.log
echo "Alle Referenzdateien identisch. Kein Rest. Code 0."
