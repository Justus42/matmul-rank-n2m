#!/bin/sh
set -eu
cap=${1:-1000000}
for k in 1 0; do
 awk -v k="$k" '$4==k { print $1 "_" $2 "_" $3 ".txt" }' prepare3.txt |
 while IFS= read -r p; do ./ranksearch "$cap" < "data/$p"; done
done
