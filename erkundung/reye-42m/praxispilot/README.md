# Reye 89 vs. zweimal AlphaEvolve 45, F5[x]

Nur ein CPU-Pilot, kein Bibliotheksbenchmark. Beide Transformationen sind exakt
über F5. Die aus Lille geladene 45er-Datei wird durch Transposition der
Multiplikation und Spaltenkachelung in das Zielformat 4×2×14 gebracht.
89er-Quelle: Justus42/matmul-rank-n2m, Commit ae8d46feab3b80fe171a34149635131e03a61995,
erkundung/steigung-fuenf/pappus/claude/fable-pappus-p3/reye_4x2x14_r89_gf5.json.
Lille: https://fmm.univ-lille.fr/2x4x7.html
Lille-Übersicht: https://fmm.univ-lille.fr/algo_32.html

    python3 gentab.py
    cc -O3 -march=native generic.c -o generic
    ./generic

gentab.py importiert pilot.py: Dabei werden vor der Generierung alle 12.544
Brent-Koeffizienten je Schema verifiziert. Die vier C-Läufe werden zusätzlich
pro Breite gegen klassische Polynommatrixmultiplikation geprüft.
Der gleiche deterministische Greedy-Algorithmus dedupliziert normalisierte
zweigliedrige Ausdrücke in den drei linearen Abbildungen. ±1 zählen nicht als
nichttriviale Skalarmultiplikationen; Vorzeichen sind nicht separat gezählt.
Nach Optimierung Reye: 1174 Additionen, 533 Skalierungen durch ±2; 90er:
300 Additionen, keine Skalierung durch ±2. Die genauen Koeffizientenzahlen
hängen von Polynomlänge und Abbildung ab.

Zeitspalten (Mikrosekunden, neun Mediane pro Konfiguration, Reihenfolge rotiert):
Polynomlänge d (Grad höchstens d-1), Reye roh, Lille roh, Reye CSE, Lille CSE.
generic.tsv und generic2.tsv sind die zwei Messläufe. Einfache gefaltete
Polynommultiplikation, gemeinsame Software-Implementierung, AMD EPYC 9V74,
GCC 14.2.0. Kein gemessener Crossover bis d=512. Die Referenz zum Prüfen
wurde nicht als eigener Benchmark gemessen. Keine Prognose für FLINT.
