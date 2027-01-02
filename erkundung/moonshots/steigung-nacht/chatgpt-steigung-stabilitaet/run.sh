#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONPATH="$PWD${PYTHONPATH:+:$PYTHONPATH}"
export PYTHONDONTWRITEBYTECODE=1
out=$(mktemp)
trap 'rm -f "$out"' 0 HUP INT TERM
for p in projector_test all108 halfmodel dualcap actual_tests gauge_full find_width1 all_width1 quotient_probe fullc_test completion_gate reconstruct_gate price saturation_st counterchecks; do
  printf '\n-- %s --\n' "$p"
  python3 "$p.py"
done > "$out"
if [ "${1:-}" = "--reference" ]; then
  cat "$out"
else
  sha256sum -c SHA256SUMS >/dev/null
  diff -u reference.txt "$out"
  cat "$out"
  printf '\nPruefer: Referenz und SHA256SUMS stimmen.\n'
fi
