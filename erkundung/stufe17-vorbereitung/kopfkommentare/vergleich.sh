#!/usr/bin/env bash
# Compare the package at two git revisions with all comments and docstrings removed.
# Usage: vergleich.sh <old-rev> <new-rev>   (run from the repository root)
set -euo pipefail
old=$1; new=$2
dir=erkundung/stufe17-vorbereitung/lean/paket-plus-eins
here=$(dirname "$0")
tmp=$(mktemp -d)
mkdir -p "$tmp/alt" "$tmp/neu"
for rev in alt neu; do
  r=$old; [ $rev = neu ] && r=$new
  git ls-tree --name-only "$r" "$dir/" | while read -r f; do
    b=$(basename "$f")
    git show "$r:$f" > "$tmp/$rev/$b.orig"
    case $b in
      *.lean) python3 "$here/strip_comments.py" "$tmp/$rev/$b.orig" > "$tmp/$rev/$b" ;;
      *) cp "$tmp/$rev/$b.orig" "$tmp/$rev/$b" ;;
    esac
    rm "$tmp/$rev/$b.orig"
  done
done
echo "old: $(git rev-parse "$old")  new: $(git rev-parse "$new")"
echo "files old: $(ls "$tmp/alt" | wc -l)  files new: $(ls "$tmp/neu" | wc -l)"
echo "files with changed text (comments included): $(git diff --name-only "$old" "$new" -- "$dir" | wc -l)"
if diff -r "$tmp/alt" "$tmp/neu"; then echo "DIFF-OHNE-KOMMENTARE|leer"; else echo "DIFF-OHNE-KOMMENTARE|nicht leer"; exit 1; fi
rm -rf "$tmp"
