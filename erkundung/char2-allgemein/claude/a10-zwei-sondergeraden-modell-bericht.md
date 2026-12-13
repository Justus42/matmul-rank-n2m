Außerhalb der Stufen, ungeprüft, kein Status.

# Unabhängiger Nachbau des notwendigen Modells aus §5.2 (A₁₀, zwei einfache Sondergeraden)

Gegenstand: `chatgpt-a10-zwei-sondergeraden-global.md`, §5.2 (Modell) und §6 (Enumeration). Programme in diesem Verzeichnis:

- `a10-zwei-sondergeraden-modell.py`: Generator und Hauptlauf (Python 3, nur Standardbibliothek)
- `a10-zwei-sondergeraden-modell-kontrolle.py`: naive Brute-Force-Gegenrechnung auf kleinen Profilen
- `a10-zwei-sondergeraden-modell-normierung.py`: Umzählung der nichtleeren Profile in die Zählweise von §6, nur für den Vergleich

Den C++-Generator aus Anhang A habe ich nicht verwendet. Ich habe ihn erst gelesen, als mein Programm fertig gelaufen war.

## 1. Quelle und Lesestand

- Die Datei `erkundung/char2-allgemein/chatgpt-a10-zwei-sondergeraden-global.md` liegt **nicht auf `main`** (Stand `050952b`). Ich habe sie auf dem Zweig `begleitchat-a10-m12` gelesen (Commit `28eacc8c`). Auf den Zweigen `begleitchat-exakte-raenge` und `begleitchat-kleine-raenge` liegt sie in gleichem Wortlaut (`git diff` leer).
- Vor und während der eigenen Rechnung habe ich nur §2 und §5.2 gelesen, dazu die Kopfzeile der Datei. §6, Anhang A und Anhang B habe ich erst nach dem Hauptlauf und der Brute-Force-Kontrolle gelesen. Vorher hatte ich nur die Zahlen aus dem Auftrag: vier nichtleere Profile, kein Überlebender.
- Ich habe nicht geprüft, ob §5.2 eine korrekte notwendige Reduktion der Geometrie aus §2 ist. Ich habe nur das Modell aus §5.2 nachgebaut und durchgerechnet.

## 2. Umgesetztes Modell (meine Lesart von §5.2)

1. **Parameter (B):** 9 ≤ M ≤ 11, 5 ≤ H ≤ 9, 0 ≤ p ≤ min(⌊M/2⌋, 19−2H), a = 3M−2p, 3H ≤ a ≤ 4H, 19 ≤ 2H+p+3(11−M). Es gibt n₄ = a−3H hohe Punkte vom Grad 4 und n₃ = 4H−a vom Grad 3. Die Punkte vom Grad 4 haben die Nummern 0,…,n₄−1.
2. **Stellen:** Jede der M aktiven Stellen ist eine 2- oder 3-Teilmenge der H hohen Punkte. Die 2p niedrigen Stellen tragen 2-Mengen, die übrigen M−2p Stellen tragen 3-Mengen. Die Gesamtzahl der Inzidenzen ist dann a.
3. **Rohgruppen:** Jede Rohgruppe ist eine Menge mit Vielfachheit 1 (einfach) oder 2 (doppelt). Es gibt höchstens eine doppelte Rohgruppe. Grade werden mit Vielfachheit gezählt. Jede Stelle einer doppelten Rohgruppe ist eine eigene Stelle mit eigener f-Klasse.
   - Die doppelte Menge darf eine 3-Menge (Fall „double=3“) oder eine 2-Menge (Fall „double=2“) sein. Im zweiten Fall sind beide Stellen niedrig.
   - Diese Fallunterscheidung habe ich selbst gewählt. §5.2 schließt keinen der beiden Fälle aus.
4. **Packung:** Jedes Paar hoher Punkte liegt in höchstens einer Rohgruppe, auch zwischen der doppelten und den einfachen Rohgruppen. Insbesondere kommt keine 2-Menge zweimal als einfache Rohgruppe vor.
5. **Dreierklassen:** An jedem Punkt vom Grad 3 werden die f-Klassen seiner drei Stellen vereinigt. Liegt die doppelte Rohgruppe an einem solchen Punkt, sind ihre beiden Stellen zwei der drei. An Punkten vom Grad 4 wird nichts vereinigt.
   - Jede Klasse hat höchstens M−6 Stellen.
   - Das Programm prüft die Schranke, sobald ein Punkt vom Grad 3 vollständig besetzt ist. Das ist monoton, liefert also dieselbe Endmenge wie eine spätere Prüfung.
6. **Matching:** Die 2p niedrigen Stellen müssen ein perfektes Matching zulassen. Partner liegen in verschiedenen Rohgruppen und haben disjunkte hohe Mengen. Gepaarte Stellen werden in ihrer f-Klasse vereinigt, und die Schranke M−6 muss danach weiter gelten.
   - Die beiden Stellen einer doppelten 2-Menge können also nicht miteinander gepaart werden.
   - Ein Muster überlebt, sobald ein zulässiges Matching existiert.
7. **Sonst nichts:** keine h-Klassen, keine Komplementärregel, keine Geometrie.

**Generator:**

- Rückverfolgung über einfache Rohgruppen in strikt lexikographisch aufsteigender Reihenfolge. Jede neue Menge muss den kleinsten Punkt mit Restgrad enthalten. Dadurch wird jede Familie genau einmal erzeugt.
- Die doppelte Rohgruppe wird vorab über alle 2- bzw. 3-Mengen gewählt. Das Programm nutzt keine Symmetrie aus, außer der Nummerierung nach Grad.
- Die f-Klassen führt eine Union-Find-Struktur mit Rücknahme.
- Für die Isomorphieklassen kanonisiert das Programm vollständig über alle Permutationen, die die Gradklassen erhalten (Brute Force).

## 3. Ergebnis

Genau **25 Profile (M,H,p)** erfüllen (B). Für jedes Profil habe ich die Fälle „ohne doppelte Menge“, „doppelte 3-Menge“ und „doppelte 2-Menge“ vollständig durchlaufen, zusammen 75 Fälle. Der Hauptlauf dauerte etwa 461 s, ohne Abbruch.

**Nichtleere Profile nach dem Dreierklassenfilter:**

| M | H | p | a | Grade | doppelte Menge | Muster (gelabelt) | Isomorphieklassen | Überlebende |
|---:|---:|---:|---:|---|---|---:|---:|---:|
| 10 | 6 | 4 | 22 | 444433 | keine | 6 | 1 | 0 |
| 10 | 6 | 4 | 22 | 444433 | 3-Menge | 72 | 2 | 0 |
| 11 | 7 | 5 | 23 | 4433333 | 2-Menge | 120 | 1 | 0 |
| 11 | 8 | 3 | 27 | 44433333 | 3-Menge | 3960 | 11 | 0 |

- Alle anderen 71 Fälle sind nach dem Dreierklassenfilter leer.
- Kein Muster in keinem Profil besitzt ein zulässiges Matching. Es gibt **keinen Überlebenden**.
- In der Zählung „ein Profil = (M,H,p, doppelt ja/nein)“ sind es vier nichtleere Profile: (10,6,4,0), (10,6,4,1), (11,7,5,1) und (11,8,3,1).

Vertreter der Isomorphieklassen (Punkte vom Grad 4 vorn, `x2` = doppelte Rohgruppe, in Klammern die Zahl gelabelter Muster):

```
M=10 H=6 p=4 double=None (deg4 points 0..3):
   01 02 034 05 125 13 14 23 24 35 [6 labelled]
M=10 H=6 p=4 double=3 (deg4 points 0..3):
   01 02 03 04 12 135x2 24 25 34 [48 labelled]
   01 02 04 05 123x2 14 25 34 35 [24 labelled]
M=11 H=7 p=5 double=2 (deg4 points 0..1):
   01 02 03 04 12 13 145 23 46 56x2 [120 labelled]
M=11 H=8 p=3 double=3 (deg4 points 0..2):
   01 02 03 045 12 13 146 23 247 567x2 [120 labelled]
   01 023 04 05 124 13 156 267x2 34 57 [720 labelled]
   01 023 04 05 124 136 15 267x2 37 45 [720 labelled]
   01 023 04 05 126 14 15 245 27 367x2 [180 labelled]
   01 023 04 05 126 145 17 24 25 367x2 [360 labelled]
   01 023 04 05 136 14 15 245 267x2 37 [360 labelled]
   01 023 04 056 13 14 157 25 267x2 34 [720 labelled]
   01 03 04 056 13 14 157 234 25 267x2 [180 labelled]
   012 03 04 05 13 14 156 234 267x2 57 [360 labelled]
   012 03 04 056 13 14 157 25 267x2 34 [180 labelled]
   013 024 05 06 127 15 16 25 26 347x2 [60 labelled]
```

**Ohne Dreierklassenfilter** (Schranke auf 99 gesetzt, Aufruf `--ohne-filter`, etwa 1083 s) sind 51 der 75 Fälle nichtleer, mit zusammen 10 949 940 gelabelten Mustern. Der Filter M−6 trägt den Ausschluss also wesentlich.

## 4. Kontrolle

`a10-zwei-sondergeraden-modell-kontrolle.py` zählt auf kleinen Profilen unabhängig vom Generator nach:

- Es zählt naiv über alle Kombinationen von 2- und 3-Mengen ab.
- Packung, Grade, Klassen und alle perfekten Matchings prüft es erst nachträglich.

Geprüft habe ich die Profile (9,5,4), (10,6,4), (10,6,5), (9,6,3) und (9,6,4), jeweils in allen drei Fällen der doppelten Menge, mit Schranke M−6 und mit Schranke 99. Alle 30 Vergleiche stimmen überein, sowohl in der Musterzahl als auch in der Zahl der Überlebenden (Laufzeit etwa 178 s).

Darunter ist das nichtleere Profil (10,6,4) mit 6 bzw. 72 Mustern. Ohne Schranke gibt es dort auch Muster, die das Matching bestehen, und solche, die es nicht bestehen, zum Beispiel (9,6,3) mit doppelter 3-Menge: 186 Muster, 114 mit Matching. Die Matching-Prüfung ist also nicht trivial leer.

Ein erster Kontrolllauf enthielt zusätzlich (9,7,3). Er erreichte die Zeitgrenze von 30 Minuten und wurde abgebrochen. Diesen Fall habe ich aus der Kontrolle genommen; er ist **nicht** gegengerechnet.

## 5. Vergleich mit §6 (erst nach dem eigenen Lauf gelesen)

- **Profilmenge:** Die 25 Profile, die (B) erfüllen, sind genau die 25 Profile, die Anhang B je D-Wert mit `result=complete` ausweist (maschinell verglichen). Die 9 Profile mit `rank-budget` schließt meine Bedingung (B) schon vorab aus. Die Zahl 68 in §6 zählt jedes Profil zweimal (D = 0 und D = 1): 68 = 2·(25+9).
- **Nichtleere Profile:** Es sind dieselben vier, nämlich (H,D,M,p) = (6,0,10,4), (6,1,10,4), (7,1,11,5) und (8,1,11,3), mit denselben Gradprofilen. Meine Fallteilung zeigt zusätzlich die Größe der doppelten Menge: bei (6,1,10,4) und (8,1,11,3) eine 3-Menge, bei (7,1,11,5) eine 2-Menge. Jede andere Kombination aus Profil und Größe ist leer.
- **Musterzahlen:** Die Zahlen in §6 (6, 10, 12, 180; Summe 208) sind laut §6 weder gelabelt noch Isomorphieklassen. Bei D=1 wird die doppelte Menge innerhalb jeder Gradklasse nach vorn geschoben. `a10-zwei-sondergeraden-modell-normierung.py` behält von meinen gelabelten Mustern nur die mit dieser Normierung (Laufzeit etwa 451 s). Das ergibt **6, 10, 12, 180**, genau die Tabelle in §6. Ohne doppelte Menge stimmen gelabelt und §6 direkt überein (6 = 6).
- **Überlebende:** In beiden Rechnungen 0. In §6 steht dafür `valid_matchings=0` und `survivors=0`.
- **Abweichungen im Ergebnis:** keine.
- **Unterschiede, die das Ergebnis nicht berühren:**
  1. §6 nummeriert die Punkte vom Grad 3 zuerst, ich die vom Grad 4.
  2. §6 setzt die Klassengleichheiten schon an teilweise besetzten Punkten vom Grad 3 (`partial_classes`), ich erst am vollständig besetzten Punkt. Wegen der Monotonie bleibt die Menge der Muster gleich, die die Matching-Prüfung erreichen. Die übereinstimmenden Zahlen bestätigen das.
  3. Meine Zählungen sind gelabelt bzw. Isomorphieklassen, die von §6 halbnormiert.
  4. §6 bricht ein Profil mit `D=1` nach `TIME LIMIT` ab; im Schlusslauf kam das nicht vor. Mein Lauf hat keine Zeitgrenze innerhalb eines Profils und lief vollständig durch.

Das Ergebnis aus §6 (vier nichtleere Profile, kein Überlebender) reproduziere ich unter meiner Lesart von §5.2. Die Zahlen stimmen auch im Einzelnen überein.

## 6. Grenzen

- Der Nachbau ist unabhängig im Code, nicht in der Modellierung: Das Modell aus §5.2 ist übernommen, nicht hergeleitet.
- Ob die Bedingungen (B), die Klassenschranke M−6, die Packung und die Matching-Bedingung aus der Geometrie in §2 folgen, habe ich nicht geprüft.
- Die Auslegungspunkte in Abschnitt 2 (doppelte 2-Menge zulässig, Partner aus anderer Rohgruppe, Klassen nur an Punkten vom Grad 3) stimmen nach dem Zahlenvergleich mit dem C++-Programm überein. Sie sind dennoch eine Lesart.
- Die Kontrolle in Abschnitt 4 deckt nur kleine Profile ab, nicht die Profile mit H ≥ 7.

## Anhang — Rohausgabe des Hauptlaufs

`python3 a10-zwei-sondergeraden-modell.py` (zweiter, identischer Lauf nach Ergänzung der Optionen; die Ausgabe ist zeilengleich mit dem ersten Lauf):

```
M=9 H=5 p=4 a=19 deg4=4 deg3=1 double=None: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=5 p=4 a=19 deg4=4 deg3=1 double=3: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=5 p=4 a=19 deg4=4 deg3=1 double=2: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=6 p=2 a=23 deg4=5 deg3=1 double=None: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=6 p=2 a=23 deg4=5 deg3=1 double=3: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=6 p=2 a=23 deg4=5 deg3=1 double=2: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=6 p=3 a=21 deg4=3 deg3=3 double=None: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=6 p=3 a=21 deg4=3 deg3=3 double=3: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=6 p=3 a=21 deg4=3 deg3=3 double=2: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=6 p=4 a=19 deg4=1 deg3=5 double=None: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=6 p=4 a=19 deg4=1 deg3=5 double=3: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=6 p=4 a=19 deg4=1 deg3=5 double=2: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=7 p=0 a=27 deg4=6 deg3=1 double=None: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=7 p=0 a=27 deg4=6 deg3=1 double=3: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=7 p=0 a=27 deg4=6 deg3=1 double=2: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=7 p=1 a=25 deg4=4 deg3=3 double=None: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=7 p=1 a=25 deg4=4 deg3=3 double=3: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=7 p=1 a=25 deg4=4 deg3=3 double=2: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=7 p=2 a=23 deg4=2 deg3=5 double=None: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=7 p=2 a=23 deg4=2 deg3=5 double=3: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=7 p=2 a=23 deg4=2 deg3=5 double=2: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=7 p=3 a=21 deg4=0 deg3=7 double=None: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=7 p=3 a=21 deg4=0 deg3=7 double=3: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=7 p=3 a=21 deg4=0 deg3=7 double=2: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=8 p=0 a=27 deg4=3 deg3=5 double=None: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=8 p=0 a=27 deg4=3 deg3=5 double=3: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=8 p=0 a=27 deg4=3 deg3=5 double=2: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=8 p=1 a=25 deg4=1 deg3=7 double=None: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=8 p=1 a=25 deg4=1 deg3=7 double=3: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=8 p=1 a=25 deg4=1 deg3=7 double=2: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=9 p=0 a=27 deg4=0 deg3=9 double=None: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=9 p=0 a=27 deg4=0 deg3=9 double=3: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=9 H=9 p=0 a=27 deg4=0 deg3=9 double=2: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=6 p=4 a=22 deg4=4 deg3=2 double=None: after3filter labelled=6 iso=1 survivors labelled=0 iso=0
M=10 H=6 p=4 a=22 deg4=4 deg3=2 double=3: after3filter labelled=72 iso=2 survivors labelled=0 iso=0
M=10 H=6 p=4 a=22 deg4=4 deg3=2 double=2: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=6 p=5 a=20 deg4=2 deg3=4 double=None: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=6 p=5 a=20 deg4=2 deg3=4 double=3: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=6 p=5 a=20 deg4=2 deg3=4 double=2: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=7 p=2 a=26 deg4=5 deg3=2 double=None: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=7 p=2 a=26 deg4=5 deg3=2 double=3: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=7 p=2 a=26 deg4=5 deg3=2 double=2: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=7 p=3 a=24 deg4=3 deg3=4 double=None: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=7 p=3 a=24 deg4=3 deg3=4 double=3: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=7 p=3 a=24 deg4=3 deg3=4 double=2: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=7 p=4 a=22 deg4=1 deg3=6 double=None: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=7 p=4 a=22 deg4=1 deg3=6 double=3: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=7 p=4 a=22 deg4=1 deg3=6 double=2: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=8 p=0 a=30 deg4=6 deg3=2 double=None: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=8 p=0 a=30 deg4=6 deg3=2 double=3: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=8 p=0 a=30 deg4=6 deg3=2 double=2: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=8 p=1 a=28 deg4=4 deg3=4 double=None: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=8 p=1 a=28 deg4=4 deg3=4 double=3: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=8 p=1 a=28 deg4=4 deg3=4 double=2: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=8 p=2 a=26 deg4=2 deg3=6 double=None: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=8 p=2 a=26 deg4=2 deg3=6 double=3: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=8 p=2 a=26 deg4=2 deg3=6 double=2: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=8 p=3 a=24 deg4=0 deg3=8 double=None: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=8 p=3 a=24 deg4=0 deg3=8 double=3: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=8 p=3 a=24 deg4=0 deg3=8 double=2: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=9 p=0 a=30 deg4=3 deg3=6 double=None: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=9 p=0 a=30 deg4=3 deg3=6 double=3: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=9 p=0 a=30 deg4=3 deg3=6 double=2: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=9 p=1 a=28 deg4=1 deg3=8 double=None: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=9 p=1 a=28 deg4=1 deg3=8 double=3: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=10 H=9 p=1 a=28 deg4=1 deg3=8 double=2: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=11 H=7 p=5 a=23 deg4=2 deg3=5 double=None: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=11 H=7 p=5 a=23 deg4=2 deg3=5 double=3: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=11 H=7 p=5 a=23 deg4=2 deg3=5 double=2: after3filter labelled=120 iso=1 survivors labelled=0 iso=0
M=11 H=8 p=3 a=27 deg4=3 deg3=5 double=None: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=11 H=8 p=3 a=27 deg4=3 deg3=5 double=3: after3filter labelled=3960 iso=11 survivors labelled=0 iso=0
M=11 H=8 p=3 a=27 deg4=3 deg3=5 double=2: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=11 H=9 p=1 a=31 deg4=4 deg3=5 double=None: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=11 H=9 p=1 a=31 deg4=4 deg3=5 double=3: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
M=11 H=9 p=1 a=31 deg4=4 deg3=5 double=2: after3filter labelled=0 iso=0 survivors labelled=0 iso=0
profiles (M,H,p) satisfying (B): 25
time 460.9s

real	7m40.948s
user	7m37.551s
sys	0m0.012s
```

Ausgabe von `a10-zwei-sondergeraden-modell-normierung.py`:

```
M=10 H=6 p=4 double=None: labelled=6 normalised=6 survivors=0
M=10 H=6 p=4 double=3: labelled=72 normalised=10 survivors=0
M=11 H=7 p=5 double=2: labelled=120 normalised=12 survivors=0
M=11 H=8 p=3 double=3: labelled=3960 normalised=180 survivors=0
```

Ausgabe von `a10-zwei-sondergeraden-modell-kontrolle.py`:

```
M=9 H=5 p=4 double=None bound=3: brute=(0, 0) generator=(0, 0) ok
M=9 H=5 p=4 double=None bound=99: brute=(0, 0) generator=(0, 0) ok
M=9 H=5 p=4 double=3 bound=3: brute=(0, 0) generator=(0, 0) ok
M=9 H=5 p=4 double=3 bound=99: brute=(0, 0) generator=(0, 0) ok
M=9 H=5 p=4 double=2 bound=3: brute=(0, 0) generator=(0, 0) ok
M=9 H=5 p=4 double=2 bound=99: brute=(0, 0) generator=(0, 0) ok
M=10 H=6 p=4 double=None bound=4: brute=(6, 0) generator=(6, 0) ok
M=10 H=6 p=4 double=None bound=99: brute=(30, 30) generator=(30, 30) ok
M=10 H=6 p=4 double=3 bound=4: brute=(72, 0) generator=(72, 0) ok
M=10 H=6 p=4 double=3 bound=99: brute=(108, 108) generator=(108, 108) ok
M=10 H=6 p=4 double=2 bound=4: brute=(0, 0) generator=(0, 0) ok
M=10 H=6 p=4 double=2 bound=99: brute=(132, 132) generator=(132, 132) ok
M=10 H=6 p=5 double=None bound=4: brute=(0, 0) generator=(0, 0) ok
M=10 H=6 p=5 double=None bound=99: brute=(31, 31) generator=(31, 31) ok
M=10 H=6 p=5 double=3 bound=4: brute=(0, 0) generator=(0, 0) ok
M=10 H=6 p=5 double=3 bound=99: brute=(0, 0) generator=(0, 0) ok
M=10 H=6 p=5 double=2 bound=4: brute=(0, 0) generator=(0, 0) ok
M=10 H=6 p=5 double=2 bound=99: brute=(150, 150) generator=(150, 150) ok
M=9 H=6 p=3 double=None bound=3: brute=(0, 0) generator=(0, 0) ok
M=9 H=6 p=3 double=None bound=99: brute=(6, 6) generator=(6, 6) ok
M=9 H=6 p=3 double=3 bound=3: brute=(0, 0) generator=(0, 0) ok
M=9 H=6 p=3 double=3 bound=99: brute=(186, 114) generator=(186, 114) ok
M=9 H=6 p=3 double=2 bound=3: brute=(0, 0) generator=(0, 0) ok
M=9 H=6 p=3 double=2 bound=99: brute=(36, 36) generator=(36, 36) ok
M=9 H=6 p=4 double=None bound=3: brute=(0, 0) generator=(0, 0) ok
M=9 H=6 p=4 double=None bound=99: brute=(180, 180) generator=(180, 180) ok
M=9 H=6 p=4 double=3 bound=3: brute=(0, 0) generator=(0, 0) ok
M=9 H=6 p=4 double=3 bound=99: brute=(0, 0) generator=(0, 0) ok
M=9 H=6 p=4 double=2 bound=3: brute=(0, 0) generator=(0, 0) ok
M=9 H=6 p=4 double=2 bound=99: brute=(510, 510) generator=(510, 510) ok
ALL OK

real	2m58.445s
user	2m57.153s
sys	0m0.009s
```
