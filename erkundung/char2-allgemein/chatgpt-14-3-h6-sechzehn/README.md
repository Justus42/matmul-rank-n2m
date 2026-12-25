# Prüfer: H6-Sechzehnerrand (Dot, 25.12.2026)

Lesestand fe7595fd022a2ce2e17c255bea2bc72af4b01d02.
Alle Programme sind eigene Prüfer, keine fremden Berichte im Archiv.

Reproduzieren: sh run.sh (beliebiges Arbeitsverzeichnis).
Benötigt POSIX-sh, Python 3 Standardbibliothek, C++17-Compiler (CXX optional).
Referenzen liegen in ref/. Das Skript übersetzt in ein temporäres Verzeichnis, vergleicht alle Ausgaben und verlangt für die absichtlich falsche Paritätsbedingung Code 7. Bei Erfolg endet das Skript mit Code 0.

- four.cpp: vollständige S16-Klassifikation, einschließlich Orbitgewicht und Rekonstruktion aus vier simultanen Koeffizientenrichtungen; 3.510 reduzierte Tripel, alle zerlegbar.
- two.cpp, three.cpp: kleinere, separate Klassifikationen a=2,3.
- block.py: 42 skalare Zyklen in zwei verschiedenen Kodierungen; Rang 15 und Summe null; vollständige rohe 5D-Liftingrechnung über die sechs λ-Bits, gemeinsame K-Residuen modulo denselben Paarprodukten und einer Y. Zwei reine Farbkernpunkte: 45 Nullsummenfälle. Ohne gleiche Parität wächst der Residuumsrang von 2 auf 5, Fehler wird mit Code 7 erkannt.

Voller Lauf aus /tmp, zwei Kerne, PYTHONSAFEPATH=1 sh run.sh: 20,209 s (einschließlich Kompilieren), Code 0. Die drei C++-Programme schreiben Fortschritt nach stderr; dieser ist nicht Teil des Referenzvergleichs.
