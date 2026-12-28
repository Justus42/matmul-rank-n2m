#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c input.sha256
for p in f4 orbit curve coarse blocks continue; do
  g++ -std=c++17 -O3 "src/$p.cpp" -o "$p"
done
python3 src/aut.py > aut.log
./f4 > f4.log
./orbit > orbit.log
sha256sum -c ref/f4.sha256
(
  ./curve > L.log
  ./coarse L > Lcoarse.log
  ./blocks L > Lblocks.log
  ./curve linear delta > Ldelta.log
) &
a=$!
(
  ./curve quad > Q.log
  ./coarse Q > Qcoarse.log
  ./blocks Q > Qblocks.log
  ./curve quad delta > Qdelta.log
) &
b=$!
wait "$a"
wait "$b"
python3 src/compress.py > compress.log
python3 src/probes.py > probes.log
python3 src/finalize.py prepare
./continue
python3 src/finalize.py finish > continuation.log
for f in aut.txt f4.log orbits.txt L.log Q.log Lrest.txt Qrest.txt Lcoarse.log Qcoarse.log Lcoarse-rest.txt Qcoarse-rest.txt Lblocks.log Qblocks.log Lblocks-rest.txt Qblocks-rest.txt compressed.jsonl compress.log probes.log Ldelta.txt Ldelta.log Qdelta.txt Qdelta.log continue-input.txt continue.txt final-compressed.jsonl continuation.log; do
  cmp "$f" "ref/$f"
done
printf '%s\n' 'Alle Referenzvergleiche und Gegenproben OK.'
