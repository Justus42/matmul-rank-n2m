#!/bin/sh
set -eu

DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

PYTHONSAFEPATH=1 python3 -I "$DIR/verify.py" > "$TMP/verify.out"
cmp -s "$TMP/verify.out" "$DIR/ref/verify.out" || {
  echo "Mismatch against ref/verify.out" >&2
  diff -u "$DIR/ref/verify.out" "$TMP/verify.out" >&2 || true
  exit 1
}

set +e
PYTHONSAFEPATH=1 python3 -I "$DIR/verify.py" --false > "$TMP/false.out"
RC=$?
set -e
if [ "$RC" -ne 1 ]; then
  echo "Expected exit code 1 from --false counter-test, got $RC" >&2
  exit 1
fi
cmp -s "$TMP/false.out" "$DIR/ref/false.out" || {
  echo "Mismatch against ref/false.out" >&2
  diff -u "$DIR/ref/false.out" "$TMP/false.out" >&2 || true
  exit 1
}

cat "$TMP/verify.out"
cat "$TMP/false.out"
echo "All checks and falsified counter-test passed."
