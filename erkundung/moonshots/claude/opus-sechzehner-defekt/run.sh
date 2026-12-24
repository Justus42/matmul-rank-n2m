#!/bin/sh
# Runs all programs of this folder and compares the output with referenz.txt.  Then runs the
# counter-checks: each mutation falsifies one filter stage; the comparison with the reference must
# detect it.  Needs python3 (standard library), a C compiler (cc) and the folder
# ../opus-sechzehner-keimpaare (typen.py) and ../../../steigung-fuenf/pappus (the four schemes).
# Works with PYTHONSAFEPATH=1.  Running time about 11 minutes.
set -eu
dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cc -O2 -o "$tmp/bsuche" "$dir/bsuche.c"
for m in 13 14 15; do
    python3 "$dir/tlisten.py" "$m" > "$tmp/t$m"
done

{
    echo "== kontrolle.py"
    python3 "$dir/kontrolle.py" || echo "exit status $?"
    for m in 13 14 15; do
        echo "== bsuche $m"
        "$tmp/bsuche" none < "$tmp/t$m" 2> /dev/null || echo "exit status $?"
    done
    echo "== braum.py 13"
    python3 "$dir/braum.py" < "$tmp/t13" 2> /dev/null || echo "exit status $?"
    echo "== suche.py 13"
    python3 "$dir/suche.py" 13 2> /dev/null || echo "exit status $?"
} > "$tmp/out"

if cmp -s "$tmp/out" "$dir/referenz.txt"; then
    echo "run.sh: output equals referenz.txt"
else
    echo "run.sh: output differs from referenz.txt" >&2
    diff "$tmp/out" "$dir/referenz.txt" >&2 || true
    exit 1
fi

# section of the reference that belongs to one run
section() {
    awk -v h="== $1" '$0 == h {on = 1; next} /^== / {on = 0} on' "$dir/referenz.txt"
}

status=0
for case in bsuche:coloop-off bsuche:budget+1 bsuche:w5 bsuche:excess+1 braum.py:coloop-off \
            kontrolle.py:class-wrong; do
    prog=${case%%:*}
    mut=${case#*:}
    case $prog in
        bsuche)
            "$tmp/bsuche" "$mut" < "$tmp/t13" > "$tmp/mut" 2> /dev/null || true
            section "bsuche 13" > "$tmp/ref" ;;
        braum.py)
            python3 "$dir/braum.py" --mutation="$mut" < "$tmp/t13" > "$tmp/mut" 2> /dev/null || true
            section "braum.py 13" > "$tmp/ref" ;;
        *)
            python3 "$dir/$prog" --mutation="$mut" > "$tmp/mut" 2> /dev/null || true
            section "$prog" > "$tmp/ref" ;;
    esac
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
