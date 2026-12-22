#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
export PYTHONSAFEPATH=1
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
cp "$here/"*.py "$here/input.jsonl" "$tmp/"
cp "$here/ref/slot7-new.out" "$tmp/"
cd "$tmp"
python3 newfilter.py > newfilter.out
python3 code4.py > code4.out
python3 tightone.py > tightone.out
python3 tightgeneral.py > tightgeneral.out
python3 summarize.py > summary.out
python3 support777.py > support777.out
python3 support777_more.py > support777_more.out
python3 support777_exact.py > support777_exact.out
python3 support678.py > support678.out
python3 fullpicked.py > fullpicked-new.out
for f in newfilter.out rest-new.jsonl code4.out rest-code4.jsonl tightone.out rest-tightone.jsonl tightgeneral.out rest-general.jsonl summary.out support777.out support777_more.out support777_exact.out support678.out fullpicked-new.out; do
    diff -u "$here/ref/$f" "$tmp/$f"
done
cat summary.out support777.out support777_more.out support777_exact.out support678.out fullpicked-new.out
echo 'Alle 14 Referenzvergleiche stimmen.'
