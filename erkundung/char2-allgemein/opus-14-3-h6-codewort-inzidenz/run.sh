#!/bin/sh
# Reproduce all references of opus-14-3-h6-codewort-inzidenz.
# Needs g++ (C++17), python3 (standard library only), cmp, diff, sed, sort, grep.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT INT TERM
g++ -O2 -std=c++17 -o "$tmp/support" "$here/src/support.cpp"
fail=0
check() { # name
  if cmp -s "$tmp/$1" "$here/ref/$1"; then echo "ok   $1"; else echo "DIFF $1"; fail=1; fi
}
# 1. supports of M with raw K4 (GL3, colours fixed) and with GL3 x S3
"$tmp/support" 9 11 11 > "$tmp/support-k4.txt"; check support-k4.txt
"$tmp/support" 9 11 11 s3 > "$tmp/support-k4-s3.txt"; check support-k4-s3.txt
# 2. cost 9 is never reached; Lemma L adds nothing to K4 (header lines only)
{ "$tmp/support" 9 11 9 | sed -n 1,2p; "$tmp/support" 9 11 11 nolines | sed -n 1,2p; } > "$tmp/support-bounds.txt"; check support-bounds.txt
# 3. falsified condition: K4 dropped
"$tmp/support" 9 11 11 nok4 > "$tmp/support-nok4.txt"; check support-nok4.txt
# 4. independent K4 (second formulation, Python) selects exactly the K4 classes
python3 -I "$here/src/k4check.py" "$tmp/support-nok4.txt" > "$tmp/k4check.txt"; check k4check.txt
grep '^C ' "$tmp/k4check.txt" | sed 's/ orbit=[0-9]*//' | sort > "$tmp/a"
grep '^C ' "$tmp/support-k4.txt" | sed 's/ orbit=[0-9]*//' | sort > "$tmp/b"
if diff "$tmp/a" "$tmp/b" > /dev/null; then echo "ok   K4 C++ = K4 Python"; else echo "DIFF K4 C++ vs Python"; fail=1; fi
# 5. rows, and the rows under falsified conditions
python3 -I "$here/src/rows.py" "$tmp/support-k4.txt" > "$tmp/rows.txt"; check rows.txt
python3 -I "$here/src/rows.py" "$tmp/support-k4.txt" noSP > "$tmp/rows-noSP.txt"; check rows-noSP.txt
python3 -I "$here/src/rows.py" "$tmp/support-k4.txt" nocover > "$tmp/rows-nocover.txt"; check rows-nocover.txt
python3 -I "$here/src/rows.py" "$tmp/support-nok4.txt" > "$tmp/rows-nok4.txt"; check rows-nok4.txt
# 6. checksums of sources and references
( cd "$here" && sha256sum -c SHA256SUMS > /dev/null ) && echo "ok   SHA256SUMS" || { echo "DIFF SHA256SUMS"; fail=1; }
if [ "$fail" -ne 0 ]; then echo "FAILED"; exit 1; fi
echo "all checks passed"
