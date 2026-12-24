#!/bin/sh
# Gegenlesung opus-gegenlesung-defekt-m15: runs Dot's run.sh, then the own checks of this folder,
# and compares their output with referenz.txt.  POSIX sh, Python 3 (standard library only), the
# compilers Dot's run.sh needs.  About six minutes on four cores.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
dot=$(cd "$here/../chatgpt-sechzehner-defekt-m15" && pwd)
PYTHON=${PYTHON:-python3}
export PYTHONSAFEPATH=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
echo "== Dot: run.sh"
sh "$dot/run.sh" > "$tmp/dot.txt" 2>&1
tail -n 1 "$tmp/dot.txt"
cd "$tmp"
{
    echo "== sechs.py"
    "$PYTHON" "$here/sechs.py"
    echo "== kontrolle.py"
    "$PYTHON" "$here/kontrolle.py"
    echo "== lokal.py"
    "$PYTHON" "$here/lokal.py"
    echo "== hebung.py (input: Dot's quotient register, checked above by Dot's run.sh)"
    "$PYTHON" "$here/hebung.py" "$dot/ref/quotient-register.json" 4
    echo "== hebung.py --no-classes (counter-check)"
    "$PYTHON" "$here/hebung.py" "$dot/ref/quotient-register.json" 4 --no-classes
} > out.txt
diff -u "$here/referenz.txt" out.txt
echo "Alle eigenen Läufe wie in referenz.txt, Rückgabecodes 0."
