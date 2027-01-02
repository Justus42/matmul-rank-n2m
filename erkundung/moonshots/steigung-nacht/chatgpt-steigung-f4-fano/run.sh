#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' 0 HUP INT TERM
PYTHONSAFEPATH=1 python3 -c 'import sys;sys.path.insert(0,".");import check;check.main()' > "$tmp/check.out"
PYTHONSAFEPATH=1 python3 -c 'import sys;sys.path.insert(0,".");import two_relation' > "$tmp/scalar.out"
PYTHONSAFEPATH=1 python3 certificate.py > "$tmp/certificate.out"
for tag in check scalar certificate; do diff -u "$tag.ref" "$tmp/$tag.out"; cat "$tmp/$tag.out"; done
printf '%s\n' 'all 3 exact reference comparisons OK'
