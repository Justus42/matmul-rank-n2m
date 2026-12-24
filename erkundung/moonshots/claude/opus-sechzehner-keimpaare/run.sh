#!/bin/sh
# Runs all programs of this folder and compares the output with referenz.txt.  Then runs the
# counter-checks: each mutation falsifies one filter stage; the comparison with the reference must
# detect it.  Needs python3 (standard library) and a C compiler (cc).  Works with PYTHONSAFEPATH=1.
set -eu
dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cc -O2 -o "$tmp/gegen" "$dir/gegen.c"

{
    echo "== typen.py"
    python3 "$dir/typen.py" || echo "exit status $?"
    echo "== paare.py"
    python3 "$dir/paare.py" || echo "exit status $?"
    echo "== kontrolle.py"
    python3 "$dir/kontrolle.py" || echo "exit status $?"
    echo "== abgleich_fable.py"
    python3 "$dir/abgleich_fable.py" || echo "exit status $?"
    echo "== gegen E"
    "$tmp/gegen" E || echo "exit status $?"
    echo "== gegen relaxed"
    "$tmp/gegen" relaxed || echo "exit status $?"
} > "$tmp/out"

if cmp -s "$tmp/out" "$dir/referenz.txt"; then
    echo "run.sh: output equals referenz.txt"
else
    echo "run.sh: output differs from referenz.txt" >&2
    diff "$tmp/out" "$dir/referenz.txt" >&2 || true
    exit 1
fi

# section of the reference that belongs to one program
section() {
    awk -v h="== $1" '$0 == h {on = 1; next} /^== / {on = 0} on' "$dir/referenz.txt"
}

status=0
for case in typen.py:G3 typen.py:L7 paare.py:G3 paare.py:L7 paare.py:pattern-noABC \
            paare.py:rank-no-colour3 paare.py:bound-16 paare.py:class-endpoint \
            kontrolle.py:rank-no-colour3 kontrolle.py:class-endpoint; do
    prog=${case%%:*}
    mut=${case#*:}
    python3 "$dir/$prog" --mutation="$mut" > "$tmp/mut" || true
    section "$prog" > "$tmp/ref"
    if cmp -s "$tmp/mut" "$tmp/ref"; then
        echo "mutation $mut in $prog: NOT DETECTED" >&2
        status=1
    else
        line=$(cmp "$tmp/mut" "$tmp/ref" 2>/dev/null | sed -n 's/.* line \([0-9]*\).*/\1/p')
        [ -n "$line" ] || line=$(( $(wc -l < "$tmp/ref") + 1 ))
        echo "mutation $mut in $prog: detected, first difference in line $line; last line of the mutant: $(tail -n 1 "$tmp/mut")"
    fi
done
exit $status
