#!/bin/sh
# Checks for opus-14-3-normalen.md.  POSIX sh, python3 standard library only.
# Exit code 0 iff the output equals ausgabe.txt and every counter-check bites.
set -eu
HERE=$(cd "$(dirname "$0")" && pwd)
PY=${PYTHON:-python3}
export PYTHONDONTWRITEBYTECODE=1
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT INT TERM

cd "$TMP"
"$PY" "$HERE/normalen.py" > "$TMP/out.txt"
if ! cmp -s "$TMP/out.txt" "$HERE/ausgabe.txt"; then
    echo "FEHLER: Ausgabe weicht von ausgabe.txt ab"
    diff "$HERE/ausgabe.txt" "$TMP/out.txt" || true
    exit 1
fi
echo "Hauptlauf: Ausgabe gleich ausgabe.txt"

fail=0
check() {  # $1 = description, $2 = file, $3 = pattern that must occur
    if grep -q -- "$3" "$2"; then
        echo "Gegenprobe greift: $1"
    else
        echo "FEHLER: Gegenprobe greift nicht: $1"
        fail=1
    fi
}
nocheck() {  # pattern must not occur
    if grep -q -- "$3" "$2"; then
        echo "FEHLER: Gegenprobe greift nicht: $1"
        fail=1
    else
        echo "Gegenprobe greift: $1"
    fi
}

"$PY" "$HERE/normalen.py" zweige --counter-check > "$TMP/z.txt"
nocheck "ohne K-Anteil der Kollisionen wird keine Zeile ausgeschlossen" "$TMP/z.txt" "ausgeschlossen"
check "ohne K-Anteil fehlt die Direktheit" "$TMP/z.txt" "nicht direkt erzwungen"

"$PY" "$HERE/normalen.py" inj --counter-check > "$TMP/i.txt"
check "gleiche Kerngerade in beiden billigen Farben gibt Omega-foermige Vektoren" "$TMP/i.txt" \
    "H2(b) k1 = k2 *configurations *63 *with Omega-shaped K-vector 63"
check "drei Kerngeraden ueber einem Punktepaar gibt Omega-foermige Vektoren" "$TMP/out.txt" \
    "drei billige Farben ueber allen drei Kerngeraden: 6 "

"$PY" "$HERE/normalen.py" variante --counter-check > "$TMP/v.txt"
nocheck "ohne Direktheitsfilter gibt es nicht-injektive Zeilen" "$TMP/v.txt" \
    "without directness filter: rows with non-injective F: 0$"
check "ausdrueckliches nicht-direktes Modell hat eine nicht-injektive Zeile" "$TMP/out.txt" \
    "rows with non-injective F: \[(0, 1)\]"

"$PY" "$HERE/normalen.py" kappa --counter-check > "$TMP/k.txt"
if cmp -s "$TMP/k.txt" "$TMP/out.txt"; then fail=1; fi
check "Zufallsmodelle ohne Direktheit verletzen die Punktpreisschranke" "$TMP/out.txt" \
    "with O > 2 min(u+s): [1-9]"

if [ "$fail" -ne 0 ]; then
    echo "FEHLER in den Gegenproben"
    exit 1
fi
echo "alle Gegenproben greifen"
exit 0
