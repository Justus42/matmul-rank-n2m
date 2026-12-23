#!/usr/bin/env bash
# Reproduces every number of opus-gegenlesung-m19-abschluss.md.
# Needs python3, rustc (any recent stable), g++ (C++17). Runtime about 40 s on 4 cores.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
dot="$here/../chatgpt-m19-f2-kopplungspreis-abschluss"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

python3 -I "$here/profile_budget.py" > "$tmp/profile_budget.txt"
python3 -I "$here/fenster.py" > "$tmp/fenster.txt"
rustc -O --edition 2021 "$here/check.rs" -o "$tmp/check"
"$tmp/check" > "$tmp/check.txt"

# Dot's programs, run unchanged outside Dot's folder (its run.sh needs image.out and
# profiles.out, which are not in the repository).
g++ -O3 -std=c++17 "$dot/image.cpp" -o "$tmp/dot_image"
"$tmp/dot_image" > "$tmp/dot_image.txt"
(cd "$tmp" && PYTHONSAFEPATH=1 python3 "$dot/profiles.py") > "$tmp/dot_profiles.txt"
python3 -I "$here/compare.py" "$tmp/dot_image.txt" "$tmp/check.txt" > "$tmp/compare.txt"

for f in profile_budget fenster check dot_image dot_profiles compare; do
  diff -u "$here/ausgabe-$f.txt" "$tmp/$f.txt"
done
echo "All outputs match the stored ausgabe-*.txt."
