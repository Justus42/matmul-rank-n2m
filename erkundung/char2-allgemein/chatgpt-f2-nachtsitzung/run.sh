#!/bin/sh
set -eu
cd "$(dirname "$0")"
base=$(pwd)
sha256sum -c SHA256SUMS >/dev/null
w=$(mktemp -d "${TMPDIR:-/tmp}/n2m-night.XXXXXX")
trap 'rm -rf "$w"' 0 HUP INT TERM
cp "$base"/*.py "$base"/*.cpp "$base"/*.json "$base"/*.txt "$w/"
cd "$w"
export PYTHONSAFEPATH=1
export PYTHONPATH="$w"
mkdir -p stage1 stage3
CXX=${CXX:-g++}
"$CXX" -std=c++17 -O3 colour1.cpp -o cstage1
"$CXX" -std=c++17 -O3 colour.cpp -o cstage3
run(){ n=$1;shift;"$@" > "$n.txt";cmp "$n.txt" "$base/ref/$n.txt";printf '%s OK\n' "$n"; }
run slot python3 slot.py
run fibres-new python3 fibres.py new
run prepare-new python3 prepare.py
# exactly two simultaneous workers, no search budget.
for group in 0 1; do
  (
    for i in $(seq "$group" 2 23); do
      ./cstage1 0 < "data/new$i.txt" > "stage1/$i.txt"
      cmp "stage1/$i.txt" "$base/ref/stage1/$i.txt"
    done
  ) &
  if [ "$group" = 0 ]; then pid0=$!;else pid1=$!;fi
done
wait "$pid0";wait "$pid1"
python3 filter.py
for group in 0 1;do
  (
    for i in $(seq "$group" 2 7);do
     ./cstage3 0 < "data/small$i.txt" > "stage3/$i.txt"
     cmp "stage3/$i.txt" "$base/ref/stage3/$i.txt"
    done
  ) &
  if [ "$group" = 0 ];then pid0=$!;else pid1=$!;fi
done
wait "$pid0";wait "$pid1"
run old2_strata python3 old2_strata.py
run twist python3 twist.py
run twist_rankone python3 twist_rankone.py
run twist_hyper python3 twist_hyper.py
run twist_plane1 python3 twist_plane1.py
run twist_output python3 twist_output.py
run twist_plane2 python3 twist_plane2.py
run twist_h1 python3 twist_h1.py
run twist_normalize python3 twist_normalize.py
run twist_audit python3 twist_audit.py
run fibre_audit python3 fibre_audit.py
run out_x3_pilot python3 out_x3_pilot.py
run jquot python3 jquot.py
run jvp_pilot python3 jvp_pilot.py
python3 summary.py
printf 'Alle Referenzen identisch.\n'
