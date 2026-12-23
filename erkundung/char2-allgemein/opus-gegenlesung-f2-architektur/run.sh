#!/usr/bin/env bash
# Reproduces all computations of opus-gegenlesung-f2-architektur.md and compares
# them with the stored reference outputs. Option --quick skips the positive
# control (about 2.5 minutes).
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONSAFEPATH=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
gcc -O2 -Wall -o "$tmp/a10_images" a10_images.c
python3 -I profile.py > "$tmp/ausgabe-profile.txt"
"$tmp/a10_images" 4 > "$tmp/ausgabe-a10-images.txt"
python3 -I a10_color.py "$tmp/ausgabe-a10-images.txt" > "$tmp/ausgabe-a10-color.txt"
diff -u ausgabe-profile.txt "$tmp/ausgabe-profile.txt"
diff -u ausgabe-a10-images.txt "$tmp/ausgabe-a10-images.txt"
diff -u ausgabe-a10-color.txt "$tmp/ausgabe-a10-color.txt"
if [ "${1:-}" != "--quick" ]; then
  python3 -I a10_control.py "$tmp/ausgabe-a10-images.txt" > "$tmp/ausgabe-a10-control.txt"
  diff -u ausgabe-a10-control.txt "$tmp/ausgabe-a10-control.txt"
fi
echo "All reference outputs match."
