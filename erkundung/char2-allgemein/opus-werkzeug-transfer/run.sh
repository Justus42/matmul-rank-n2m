#!/bin/sh
# Pilot calculations of opus-werkzeug-transfer. POSIX sh, Python 3 standard library.
# Runs both pilots, compares with the reference outputs in ref/, exit code 0 on success.
set -eu
cd "$(dirname "$0")"
tmp="${TMPDIR:-/tmp}/owt.$$"
mkdir -p "$tmp"
trap 'rm -rf "$tmp"' EXIT INT TERM
status=0
for p in profile ph_fs; do
  if ! python3 -I "$p.py" > "$tmp/$p.txt"; then
    echo "$p: Programm meldet FEHLER"; status=1
  fi
  if cmp -s "$tmp/$p.txt" "ref/$p.txt"; then
    echo "$p: gleich der Referenz"
  else
    echo "$p: weicht von ref/$p.txt ab"; status=1
  fi
done
exit $status
