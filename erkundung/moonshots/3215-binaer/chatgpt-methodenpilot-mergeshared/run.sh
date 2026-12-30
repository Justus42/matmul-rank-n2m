#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS >/dev/null
OUT=$(mktemp -d)
trap 'rm -rf "$OUT"' 0
trap 'exit 1' HUP INT TERM
run_one() {
    name=$1
    PYTHONSAFEPATH=1 python3 "$name.py" > "$OUT/$name.txt"
    cmp "$OUT/$name.txt" "ref/$2.txt"
}
# Two bounded worker chains. Each reference is compared independently.
(run_one pilot pilot; run_one aftertwo aftertwo) &
P1=$!
(run_one neutral neutral; run_one planes planes; run_one rigidity rigidity; run_one purewindows pure; run_one extension extension; run_one ext2 ext2; run_one ext4 ext4; run_one ext4def2 ext4def2; run_one witness witness) &
P2=$!
S=0
wait "$P1" || S=1
wait "$P2" || S=1
[ "$S" -eq 0 ]
printf '%s\n' 'all checks OK (11 reference files)'
