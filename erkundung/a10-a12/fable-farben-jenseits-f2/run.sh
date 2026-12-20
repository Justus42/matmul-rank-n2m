#!/bin/sh
# Repeats all runs of fable-farben-jenseits-f2.md.  Python 3, standard library only.
# Every block stays far below 30 minutes (longest: about 4 minutes).
set -e
cd "$(dirname "$0")"
PAPPUS=../../steigung-fuenf/pappus
PY="timeout 1700 python3 -I"
$PY fano_k.py                                   > lauf-allgemein.txt
{ $PY fano_k.py --max-classes 3 --no-zero
  $PY fano_k.py --max-classes 3 --no-zero --weak-colour; } > lauf-f2-und-kontrolle.txt
$PY fano_k.py --max-classes 4 --no-zero         > lauf-klassen4.txt
$PY fano_k.py --max-classes 4                   > lauf-klassen4-mit-null.txt
$PY fano_k.py --max-classes 5                   > lauf-klassen5.txt
$PY fano_k.py --no-tensor                       > lauf-ohne-x.txt
$PY fano_k.py --no-g --max-classes 4            > lauf-ohne-g.txt
{ $PY fano_k.py --max-classes 3 --weak-colour --examples 0
  $PY fano_k.py --max-classes 3 --weak-colour --raw-labels --examples 0; } > lauf-symmetrie-klassen3.txt
$PY selbsttest_x.py                             > selbsttest_x-ausgabe.txt
for f in 3x2x16-r79-gf2 3x2x16-r79-gf2-codex 3x2x17-r84-gf2 3x2x18-r89-gf2; do
  $PY muster_binaer.py $PAPPUS/$f.json
done                                            > muster_binaer-ausgabe.txt
for f in 3x2x16-r79-gf2 3x2x16-r79-gf2-codex 3x2x17-r84-gf2 3x2x18-r89-gf2 \
         3x2x13-r64-gf3-new 3x2x13-r64-q-from13 3x2x13-r64-q-from3 3x2x14-r69-q-m7 \
         3x2x15-r74-q 3x2x16-r79-q 3x2x13-r64-gf5-new 3x2x16-r79-gf3; do
  $PY farbkontrolle.py $PAPPUS/$f.json
done                                            > farbkontrolle-ausgabe.txt
$PY wurzelscan.py $PAPPUS ../../../verfahren      > wurzelscan-ausgabe.txt
$PY wurzelprofile.py                            > wurzelprofile-ausgabe.txt
