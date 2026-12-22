#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C PYTHONSAFEPATH=1
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
cp "$here/"*.py "$tmp/"
cd "$tmp"
python3 slot7.py > slot7-new.out
diff -u "$here/ref/slot7-new.out" slot7-new.out
cat slot7-new.out
