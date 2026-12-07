Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: Opus-Gegenlesung des Z7-Ausschlusses der Dreipunkt-Familie von A₁₀

Gegenstand: `opus-gegenlesung-a10-z7.md` (Claude Code, Opus, PR #626, Auftrag `auftrag-opus-gegenlesung-a10-z7.md`), Gegenlesung von `../chatgpt-a10-z7-kern.md` (kurz Z).

**übernommen (Quelle)** — Urteile je Kontrollpunkt:

| Kontrollpunkt | Urteil |
|---|---|
| 1 W₂, lokale Tabelle, Komplementregel (C) | trägt; Tabelle und (C) über GF(3) und GF(5) erschöpfend nachgerechnet |
| 2 T1 bis T3 | trägt |
| 3 T4, T5, Doppelgruppe | trägt, mit Korrektur der Begründung in T4 (zweiter Paarort scheitert an K3 bei anderem Partner, an K1 bei demselben) |
| 4 `active-final.cpp` | trägt; eigenes, unabhängig aus der Prosa geschriebenes Programm (Python, dann C++) für H = 5 bis 8 leer; Zählungen in allen 21 vergleichbaren Zeilen gleich |
| 5 `double2.cpp` | trägt; gelesen und mit Gegenproben kontrolliert, nicht neu gerechnet |
| 6 K₀, Fall n = 15 | trägt; Eingänge aus K, F, AF, U richtig übernommen |
| 7 Nachlauf | beide Programme aus Z zeichengleich |

Leseumfang wie beauftragt; keine eingeblendeten Prüfurteile gemeldet.

**hergeleitet (Prosa)** — Was die Gegenlesung über die Tragweite sagt:
- **Der Ausschluss für n = 11 bis 14 hängt an T5.** Das ist die Rangzählung 19 ≤ 2H + p + 3(11 − M) aus der Spannbedingung AF (26). Ohne T5 überleben genau (H, M, p) = (5, 10, 5) und (7, 11, 3). Den ersten Fall beschreibt Opus konkret: die zehn Kanten des vollständigen Graphen auf fünf hohen Punkten. T5 hängt an AF (26), an der Reinheit und an den Dreipunktträgern. Damit ist AF (26) ein tragender Eingang, nicht nur ein Hilfssatz.
- **Die Leere der drei n = 13-Doppelfälle hängt an K4.** Ohne K4 findet eine Kopie von `double2.cpp` Blätter, die K1 bis K3 erfüllen. K4 stammt aus K §2.1 und ist in der ersten Opus-Gegenlesung (O §6) gegengelesen.
- **Die Korrektur in T4** ändert kein Ergebnis.

**hergeleitet (Prosa)** — Stand der Dreipunkt-Familie von A₁₀: Der Z7-Kern ist jetzt von zwei Modellfamilien gelesen (ChatGPT schreibt, Opus liest gegen), Programme doppelt gerechnet. Übernommen und nicht von Opus gegengelesen bleiben der Fall n = 10 (Anhang A und F von K, `pilot.cpp`) sowie die Eingänge AF (26), U (7), (9) und das Dreipunkt-Lemma. Die Sonderfälle mit P_*-Rohgeraden sind nicht Gegenstand von Z.

**offen** — Der Chat hat die Programme von Opus nicht ausgeführt (Laufzeit bis zu 30 Minuten je Block). Kein Status; A₁₀ bleibt offen, bis die übrigen Teilfamilien und die Sonderfälle zusammengeführt sind.
