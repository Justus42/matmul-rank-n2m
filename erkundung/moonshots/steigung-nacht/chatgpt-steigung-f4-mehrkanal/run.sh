#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' 0 HUP INT TERM
PYTHONSAFEPATH=1 python3 -c 'import sys;sys.path.insert(0,".");import gluing_verify' > "$tmp/glue.out"
PYTHONSAFEPATH=1 python3 -c 'import sys;sys.path.insert(0,".");import sectorcon' > "$tmp/conductor.out"
PYTHONSAFEPATH=1 python3 -c 'import sys;sys.path.insert(0,".");import duality_verify' > "$tmp/duality.out"
PYTHONSAFEPATH=1 python3 -c 'import sys;sys.path.insert(0,".");import exact_t2_m' > "$tmp/t2.out"
diff -u duality.ref "$tmp/duality.out"
diff -u t2.ref "$tmp/t2.out"
cat "$tmp/duality.out" "$tmp/t2.out"
diff -u glue.ref "$tmp/glue.out"
diff -u conductor.ref "$tmp/conductor.out"
cat "$tmp/glue.out" "$tmp/conductor.out"
echo 'all four reference comparisons OK'
