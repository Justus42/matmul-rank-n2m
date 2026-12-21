#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cxx=${CXX:-c++}
lo=${FIRST:-1}
hi=${LAST:-96}
jobs=${JOBS:-4}
[[ $jobs =~ ^[1-9][0-9]*$ ]]
"$cxx" -std=c++17 -O3 kappa.cpp -o "$tmp/kappa"
for s in 8 9;do
 pids=()
 for ((i=0;i<jobs;++i));do
   "$tmp/kappa" "$s" "$tmp/$s-$i.hit" "$lo" "$hi" "$i" "$jobs" > "$tmp/$s-$i.raw" &
   pids+=("$!")
 done
 for pid in "${pids[@]}";do wait "$pid";done
 awk '/^[0-9]+ /' "$tmp/$s-"*.raw | sort -n > "$tmp/kappa$s.txt"
 test "$(grep -hc '^load orbits total 96$' "$tmp/$s-"*.raw | awk '{n+=$1}END{print n}')" -eq "$jobs"
 cat "$tmp/kappa$s.txt"
done
python3 decode.py "$tmp/"*.hit | tee "$tmp/brent.txt"
for s in 8 9;do
 awk -v lo="$lo" -v hi="$hi" '$1 >= lo && $1 <= hi' "referenz/kappa$s.txt" > "$tmp/expected$s.txt"
 diff -u "$tmp/expected$s.txt" "$tmp/kappa$s.txt"
done
diff -u referenz/brent.txt "$tmp/brent.txt"
python3 pi2.py | tee "$tmp/pi2.txt"
diff -u referenz/pi2.txt "$tmp/pi2.txt"
echo "Alle Ausgaben stimmen mit den beigelegten Referenzen überein."
