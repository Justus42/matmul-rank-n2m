#!/bin/sh
set -eu
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
(cd "$HERE"; sha256sum -c SHA256SUMS >/dev/null)
export PYTHONSAFEPATH=1
export LC_ALL=C
LEAN=${LEAN:-lean}
if ! command -v "$LEAN" >/dev/null 2>&1; then
  printf '%s\n' 'Lean 4.36.0 is required (set LEAN to its executable).' >&2; exit 1
fi
# Resolve a relative executable path before switching to the temporary directory.
case "$LEAN" in /*) : ;; */*) LEAN="$(pwd)/$LEAN";; esac
"$LEAN" --version | grep -q 'version 4.36.0,'
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT HUP INT TERM
cp "$HERE"/*.lean "$HERE"/*.py "$HERE"/scalars.txt "$HERE"/cards-upstream.sha256 "$TMP"/
cp -R "$HERE/cards" "$TMP/"
cd "$TMP"
export LEAN_PATH="$TMP"
python3 -I -B generate.py > result.txt
python3 -I -B controls.py >> result.txt
python3 -I -B audit_scalar.py scalars.txt cards >> result.txt
"$LEAN" -o Check.olean Check.lean >> result.txt
"$LEAN" -o Span.olean Span.lean >> result.txt
"$LEAN" -o Affine.olean Affine.lean >> result.txt
"$LEAN" -o Quotient.olean Quotient.lean >> result.txt
"$LEAN" -o Shape.olean Shape.lean >> result.txt
awk 'NR%2' batches.txt > odd.txt
awk '!(NR%2)' batches.txt > even.txt
worker() {
  while IFS= read -r batch; do
    "$LEAN" -o "Generated/$batch.olean" "Generated/$batch.lean" > "Generated/$batch.log" 2>&1 || { cat "Generated/$batch.log" >&2; return 1; }
  done < "$1"
}
worker odd.txt & a=$!
worker even.txt & b=$!
wait "$a"; wait "$b"
# Never hide warnings. In the expected output every batch log is empty.
while IFS= read -r batch; do cat "Generated/$batch.log" >> result.txt; done < batches.txt
printf 'kernel batches: %s\n' "$(wc -l < batches.txt | tr -d ' ')" >> result.txt
"$LEAN" -o All.olean All.lean >> result.txt
"$LEAN" -o Meta.olean Meta.lean >> result.txt
"$LEAN" -o Controls.olean Controls.lean >> result.txt
printf '%s\n' '8 positive controls and 2 explicit weakened-rule counterprobes: kernel checked' >> result.txt
cmp result.txt "$HERE/expected.txt"
cat result.txt
