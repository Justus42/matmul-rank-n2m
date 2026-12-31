#!/bin/sh
set -eu
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT HUP INT TERM
export LC_ALL=C PYTHONSAFEPATH=1
unset PYTHONPATH PIP_TARGET
(cd "$HERE"; sha256sum -c SHA256SUMS >/dev/null)
cd "$TMP"
PY=python3
check() { cmp "$1" "$HERE/ref/$2"; }
echo "1 input and normalized lift"
for d in 022 112 202 220 121 211; do
 "$PY" -I -B "$HERE/upstream/antigravity-14-3-h6-n-eins/src/feed_u1_n1.py" --theta 2 --delta "$d" > "in$d.txt"
 cmp "in$d.txt" "$HERE/inputs/in$d.txt"
done
"$PY" -I -B "$HERE/audit_masks.py" in022.txt in112.txt in202.txt in220.txt in121.txt in211.txt > maskaudit.txt
check maskaudit.txt maskaudit.txt
g++ -O3 -std=c++17 "$HERE/lift.cpp" -o lift
g++ -O3 -std=c++20 "$HERE/solver_base.cpp" -o solver
g++ -O3 -std=c++20 "$HERE/solver.cpp" -o solver_new
(./lift --mode 7 < in022.txt > lift022.txt) & a=$!
(./lift --mode 7 < in112.txt > lift112.txt) & b=$!
wait "$a";wait "$b"
check lift022.txt lift022.txt;check lift112.txt lift112.txt
./lift --mode 0 < in022.txt > mutant022.txt
check mutant022.txt mutant022.txt
grep -q 'PAT (1,3,4): 84 (lim=0)' mutant022.txt
grep -q 'PAT (1,3,4): 36 (lim=0)' lift022.txt
echo "2 common cards and root bounds"
"$PY" -I -B "$HERE/makecards.py" cards lift022.txt lift112.txt > cards.txt
check cards.txt cards.txt
(cd cards; sha256sum -c "$HERE/ref/cards.sha256" >/dev/null)
test "$(find cards -name '*.txt' | wc -l)" -eq 1020
find cards -name '*.txt' | sort -V | xargs -P 2 -I{} sh -c 'o=$(./solver 0 root 0 0 1023 < "$1"); printf "%s\n" "$o" | tail -1' _ {} | sort -k2,2n -k3,3n > roots.txt
check roots.txt roots.txt
grep 'pass=1' roots.txt | awk '{print "cards/"$2"_"$3".txt"}' > rjobs.txt
"$PY" -I -B "$HERE/scalar.py" $(cat rjobs.txt) > scalars.txt
check scalars.txt scalars.txt
"$PY" -I -B "$HERE/audit_scalar.py" scalars.txt cards > audit_scalar.txt
check audit_scalar.txt audit_scalar.txt
grep 'skip' scalars.txt | awk '{print $1}' | xargs -P 1 -I{} sh -c 'o=$(./solver 0 tree 1500 21 1023 < "cards/$1.txt"); printf "%s\n" "$o" | tail -1' _ {} > rank3.txt
check rank3.txt rank3.txt
echo "3 scalar support and real inactive seeds"
grep 'pass' scalars.txt | awk '{print "cards/"$1".txt"}' > pjobs.txt
"$PY" -I -B "$HERE/patterns.py" $(cat pjobs.txt) > patterns.txt
check patterns.txt patterns.txt
"$PY" -I -B "$HERE/equiv.py" lift022.txt lift112.txt > equiv.txt
check equiv.txt equiv.txt
"$PY" -I -B "$HERE/gauge.py" gaugecards $(cat pjobs.txt) > gauge.txt
check gauge.txt gauge.txt
test "$(find gaugecards -name '*.txt' | wc -l)" -eq 8
"$PY" -I -B "$HERE/seeds.py" patterns.txt gaugecards > seeds.txt 2> seedcounts.txt
check seeds.txt seeds.txt;check seedcounts.txt seedcounts.txt
cat > worker.sh <<'EOF'
#!/bin/sh
set -eu
bin=$1; kind=$2; cap=$3; mode=$4; list=$5
while read -r f eta E S vec; do
  out=$(./"$bin" 0 "$kind" "$cap" 21 "$mode" "$eta" "$E" "$S" $vec < "gaugecards/$f.txt")
  printf '%s %s %s %s %s | %s\n' "$f" "$eta" "$E" "$S" "$vec" "$(printf '%s\n' "$out"|tail -1)"
done < "$list"
EOF
two() {
 awk 'NR%2' "$1" > list_a
 awk '!(NR%2)' "$1" > list_b
 sh worker.sh "$2" "$3" "$4" "$5" list_a > part_a & a=$!
 sh worker.sh "$2" "$3" "$4" "$5" list_b > part_b & b=$!
 wait "$a";wait "$b"
 cat part_a part_b | sort > "$6"
}
two seeds.txt solver root 0 1023 seedroots.txt
check seedroots.txt seedroots.txt
grep 'pass=1' seedroots.txt | cut -d'|' -f1 | sed 's/ *$//' | grep -E '^10[45]_' > treesjobs.txt
test "$(wc -l < treesjobs.txt)" -eq 160
two treesjobs.txt solver tree 400 1023 trees400.txt
check trees400.txt trees400.txt
grep 'pass=1' trees400.txt | cut -d'|' -f1 | sed 's/ *$//' > capjobs.txt
test "$(wc -l < capjobs.txt)" -eq 28
two capjobs.txt solver_new tree 1500 3071 trees1500.txt
check trees1500.txt trees1500.txt
test "$(grep -c 'pass=0' rank3.txt)" -eq 8
test "$(grep -c 'pass=0' trees1500.txt)" -eq 28
if grep -q 'pass=1\|cap=[1-9]' trees1500.txt; then exit 1; fi
"$PY" -I -B "$HERE/probes.py" > probes.txt
check probes.txt probes.txt
"$PY" -I -B "$HERE/summary.py" > summary.txt
check summary.txt summary.txt
echo "all checks OK"
