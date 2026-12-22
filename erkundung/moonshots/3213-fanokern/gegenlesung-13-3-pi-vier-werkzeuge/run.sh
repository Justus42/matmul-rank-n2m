#!/usr/bin/env bash
# Runs the own spot checks of this review and compares with ref/.
# Needs Bash and Python 3 (standard library only).
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
cd "$here"
for s in lemmata schluessel slots; do
  python3 -B "$s.py" > "$work/$s.txt"
  diff -u "ref/$s.txt" "$work/$s.txt"
done
echo "Alle drei Referenzvergleiche stimmen."
