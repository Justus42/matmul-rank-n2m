#!/bin/sh
set -eu
cd "$(dirname "$0")"
# Verify inputs, then regenerate in temporary copy so original references remain unchanged.
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' 0 HUP INT TERM
cp ./*.py ./*.txt ./*.json "$tmp"/
cd "$tmp"
export PYTHONSAFEPATH=1
check() {
 python3 "$1.py" > "$1.actual"
 cmp "$1.actual" "$2"
 printf '%s: OK\n' "$1"
}
check pilot pilot-ref.txt
check night preliminary-ref.txt
check alternating alternating-ref.txt
check closure closure-ref.txt
check cubic cubic-ref.txt
check eval_generic generic-ref.txt
check cubic_profile cubic-profile-ref.txt
check cubic_controls cubic-controls-ref.txt
check lift lift-ref.txt
check contract contract-ref.txt
# Preserve original generated survivor registers for exact comparison.
for f in *survivors.txt; do cp "$f" "$f.reference"; done
check joint joint-ref.txt
check saturation saturation-ref.txt
check satlocal satlocal-ref.txt
check omegalift omegalift-ref.txt
check spectrum spectrum-ref.txt
check lift_controls lift-controls-ref.txt
check quotient quotient-ref.txt
check exterior exterior-ref.txt
check exterior_price exterior-price-ref.txt
check exterior_verify exterior-verify-ref.txt
check exterior_controls exterior-controls-ref.txt
check exterior_spectrum exterior-spectrum-ref.txt
check exterior_support exterior-support-ref.txt
check exterior_max exterior-max-ref.txt
check exterior_sat exterior-sat-ref.txt
check exterior_merge exterior-merge-ref.txt
check all_moments all-moments-ref.txt
check moment_spectrum moment-spectrum-ref.txt
for f in *survivors.txt.reference; do cmp "${f%.reference}" "$f"; done
printf '%s\n' 'all checks OK'
