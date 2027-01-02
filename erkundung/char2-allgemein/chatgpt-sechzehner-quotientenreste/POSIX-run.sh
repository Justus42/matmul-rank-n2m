#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
(cd round-x && PYTHONSAFEPATH=1 ./POSIX-run.sh >/dev/null)
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT HUP INT TERM
./run-new.sh > "$tmp"
diff -u reference.txt "$tmp"
cat "$tmp"
