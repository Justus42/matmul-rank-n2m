#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONPATH="$PWD${PYTHONPATH:+:$PYTHONPATH}"
export PYTHONDONTWRITEBYTECODE=1
out=$(mktemp)
trap 'rm -f "$out"' 0 HUP INT TERM
{
python3 mrd_certificate.py
python3 defect_certificate.py
python3 align_certificate.py
} > "$out"
sha256sum -c SHA256SUMS >/dev/null
diff -u reference.txt "$out"
cat "$out"
printf '\nPruefer: Referenz und SHA256SUMS stimmen.\n'
