#!/bin/sh
set -eu
cd "$(dirname "$0")"
base=$(pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
cp fano.py typen.py marked.py quotient.py lift.py coverage.py gegen.c six.cpp "$tmp/"
cd "$tmp"
export PYTHONSAFEPATH=1
CC=${CC:-cc}
CXX=${CXX:-c++}
PYTHON=${PYTHON:-python3}
"$CC" -O3 -std=gnu11 gegen.c -o gegen
"$CXX" -O3 -std=c++17 six.cpp -o six
./gegen relaxed > pairs.txt
"$PYTHON" marked.py > marked.txt
"$PYTHON" quotient.py S1planes > quotient.txt
"$PYTHON" coverage.py > coverage.txt
"$PYTHON" lift.py 1 > lift1.txt
"$PYTHON" lift.py 3 > lift3.txt
./six > six.txt
for f in pairs.txt marked.txt marked-register.json quotient.txt quotient-register.json coverage.txt lift1.txt lift3.txt six.txt; do
    diff -u "$base/ref/$f" "$f"
    printf '%s: OK\n' "$f"
done
"$PYTHON" marked.py no-relative > mutation-no-relative.txt
if cmp -s mutation-no-relative.txt "$base/ref/marked.txt"; then
    echo "Fehler: entfernte relative Bilanz unerkannt" >&2; exit 1
fi
echo "Gegenprobe 1 (relative Bilanz entfernt): erkannt"
"$PYTHON" marked.py --mutation=class-endpoint > mutation-class.txt
if cmp -s mutation-class.txt "$base/ref/marked.txt"; then
    echo "Fehler: Klassenvertreter verfälscht unerkannt" >&2; exit 1
fi
echo "Gegenprobe 2 (Klassenvertreter durch Endpunkt ersetzt): erkannt"
echo "Alle Referenzvergleiche und Gegenproben OK."
