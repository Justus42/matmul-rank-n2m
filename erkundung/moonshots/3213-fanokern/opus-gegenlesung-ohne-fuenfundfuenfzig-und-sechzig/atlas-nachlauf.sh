#!/bin/sh
# Runs the atlas checker run.sh with PYTHONSAFEPATH=1 and compares its copied
# inputs with the originals on main (ignoring whitespace and blank lines).
set -eu
here=$(cd "$(dirname "$0")" && pwd)
F="$here/.."
A="$F/chatgpt-13-3-ohne-fuenfundfuenfzig"
I="$A/input"
c() { if diff -q -B -w "$1" "$2" >/dev/null; then echo "gleich: $(basename "$1") = ${2#$F/}"; else echo "VERSCHIEDEN: $1 $2"; fi; }
c "$I/quot.cpp" "$F/chatgpt-13-3-pi-vier/quot.cpp"
c "$I/p1_budget.py" "$F/chatgpt-13-3-pi-eins/budget.py"
c "$I/p2_budgets.py" "$F/chatgpt-13-3-pi-zwei/budgets.py"
c "$I/p3_budget.py" "$F/chatgpt-13-3-pi-drei/budget.py"
c "$I/sk_budgets.py" "$F/chatgpt-straffe-kette-13-3/budgets.py"
for f in purecut edge788trans count gap1 six; do c "$I/pi2local/$f.py" "$F/chatgpt-13-3-pi-zwei-schluss/$f.py"; done
for f in one two pi3marked pi4marked onewide pi4thin; do c "$I/$f.txt" "$F/chatgpt-13-3-pi-drei/refs/$f.txt"; done
PYTHONSAFEPATH=1 "$A/run.sh"
echo "run.sh exit $?"
