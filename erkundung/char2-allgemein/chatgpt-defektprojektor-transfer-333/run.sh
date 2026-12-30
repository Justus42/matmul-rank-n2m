#!/bin/sh
set -eu
cd "$(dirname "$0")"
b=$(pwd); sha256sum -c SHA256SUMS >/dev/null
w=$(mktemp -d "${TMPDIR:-/tmp}/defect.XXXXXX"); trap 'rm -rf "$w"' 0 HUP INT TERM
cp defect.py pappus79.json "$w/"
cd "$w"; PYTHONSAFEPATH=1 python3 defect.py > output.txt; cmp output.txt "$b/reference.txt"; echo 'Vergleich identisch.'
