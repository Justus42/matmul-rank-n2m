#!/bin/sh
set -eu
export LC_ALL=C
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' 0 HUP INT TERM
mkdir "$tmp/rank14" "$tmp/rank15"
cd "$tmp"
for c in old-check rank15 general c3 orbits models3 lift feature direct mixed pure; do
  c++ -std=c++17 -O3 "$here/$c.cpp" -o "$tmp/bin-$c"
done
python3 "$here/module-check.py" >module.txt
# First generate both model registers independently. No dependence on previous output files.
(
 cd rank14
 python3 "$here/old-search.py" >search.txt
 "$tmp/bin-old-check" >check.txt
 python3 "$here/rank14/all.py" >all.txt
 "$tmp/bin-general" 4 24 >general.txt
 "$tmp/bin-orbits" 4 >Q3.txt 2>orbits.txt
 "$tmp/bin-models3" 4 <Q3.txt >c3-models.txt 2>c3-gen.txt
 "$tmp/bin-c3" 4 24 >c3.txt
 "$tmp/bin-pure" 4 24 >pure.txt
 "$tmp/bin-mixed" 4 1 >mixed1.txt
 "$tmp/bin-mixed" 4 2 >mixed2.txt
 python3 "$here/paths.py" >paths.txt
) &
p1=$!
(
 cd rank15
 python3 "$here/rank15.py" >search.txt
 "$tmp/bin-rank15" >check.txt
 python3 "$here/rank15/all.py" >all.txt
 "$tmp/bin-general" 3 25 >general.txt
 "$tmp/bin-orbits" 3 >Q3.txt 2>orbits.txt
 "$tmp/bin-models3" 3 <Q3.txt >c3-models.txt 2>c3-gen.txt
 "$tmp/bin-c3" 3 25 >c3.txt
 "$tmp/bin-lift" >lift.txt
 "$tmp/bin-feature" >feature.txt
 "$tmp/bin-direct" 3 >direct3.txt
 "$tmp/bin-direct" 4 >direct4.txt
 "$tmp/bin-direct" 5 >direct5.txt
 "$tmp/bin-pure" 3 25 >pure.txt
 "$tmp/bin-mixed" 3 1 >mixed1.txt
 "$tmp/bin-mixed" 3 2 >mixed2.txt
 python3 "$here/paths.py" >paths.txt
) &
p2=$!
wait "$p1"
wait "$p2"
cat module.txt
python3 "$here/summarize.py" >summary.txt
cat summary.txt
diff -u "$here/module-reference.txt" module.txt
diff -u "$here/reference.txt" summary.txt
printf 'Reference comparison: OK\n'
