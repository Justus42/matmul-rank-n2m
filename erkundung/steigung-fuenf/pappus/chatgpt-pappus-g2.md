Außerhalb der Stufen, ungeprüft, kein Status.

# G2 – dichter Viergewichtsblock mit 133 Produkten über GF(7)

**Gerechnet.** Treffer `(ell,m,e,D,Dtilde,etilde,x,sigma)=(29,27,4,35,70,12,0,0)`. Vollständiges bilineares Verfahren der Länge 133; 324 Matrixeinheitenpaare bzw. 26244 Brent-Gleichungen fehlerfrei, mit unabhängiger skalarer Kontrolle. Daraus R_GF(7)(<3,2,27>) <= 133 und obere asymptotische Steigung <= 133/27. Kein exakter Rang behauptet.

## Lesestand

Repo Justus42/matmul-rank-n2m, main @ [1d8802111fd9ae588da694fb7a0eb8dac891b205](https://github.com/Justus42/matmul-rank-n2m/commit/1d8802111fd9ae588da694fb7a0eb8dac891b205). Lesebasis: `erkundung/steigung-fuenf/pappus/claude/fable-dichte.md` (§1 Satz 7, Bilanz, H; §4 Satz 10 und Umgehungen; §6 G2), `antigravity-gegenlese-satz8.md`, `chatgpt-pappus-m7-vier.md` (Code), ergänzend `claude/fable-pappus-mechanismus.md` §§1–2. Die letzten drei Pfade liegen ebenfalls unter `erkundung/steigung-fuenf/pappus/`. Keine Repo-Änderung. Satz 8 und Satz 10 sind keine Voraussetzungen der Rangprüfung.

## 1. Suchklasse und Abdeckung

Die Gewichtsbasis wird als 4 x ell Matrix A vorgegeben. Jede Spalte hat mindestens zwei von null verschiedene Einträge; der Rang von A ist vier. Zu jedem farbigen Punkt c wird der lokale Fächerraum als Zeilenraum der Restriktion A|Omega_c konstruiert. Die rechte Seite ist der Quotient der 2ell formalen Eckzeilen durch die erzeugten Fächerrelationen. Der tatsächlich entstehende Gewichtsraum wird als Schnitt der lokalen Bedingungen nachgerechnet; e muss genau vier sein. Lokale Ranggrenzen 2 dim N_c <= |Omega_c| und D=ell+6 dienen als Vorfilter; damit ist die verlangte Bilanz erfüllt. Die Produktcodes werden aus den tatsächlichen Geradenkoordinaten gebildet. Für gespeicherte Kandidaten wird auch der Blockquotient unmittelbar gemessen.

- A (`g2.py`): 1200 Ziehungen je Feld. Vollständiges Pappus-L9 (mit 9 geometrischen Tripeln statt 8) mit wiederholten, formal getrennten Termen; balancierte und gestörte Multiplizitäten; zusätzlich Stichproben auf affinen und Dreiecksnetzen. ell im Bereich 18–29. Lokale Rangbeschränkungen durch Koordinatenräume oder zufällige Unterräume.
- B (`net4.py`): 8000 Ziehungen je Feld. 4x4-Netze mit jeder der 16 Zellen mindestens einmal, weitere Zellen höchstens einmal dupliziert. GF(4) affine Parallelgeraden; GF(5) drei Seiten eines Dreiecks; GF(7) Kreis x^2+y^2=1 mit zwei Vierermengen und deren Schnittpunkten auf der Ferngeraden. ell 24–29. Lokale Codes über zufällige Hyperflächen.
- C (`mutate.py`): Start von L9 mit getrennten Wiederholungen, ell 25–29. Bis zu drei Paare ausgewählter Terme werden an je einer Farbe durch den Schnittpunkt ihrer geometrischen Geraden umgehängt. Diese beiden Terme bilden an einem neuen farbigen Punkt einen [2,1]-Fächer; ihre Gewichtsspalten stimmen überein. Alte lokale Räume werden über Hyperflächen eingeschränkt. 4000 Ziehungen je GF(4), GF(5); GF(7) Abbruch beim Treffer (0-basierter Index 2259, also 2260 Ziehungen).

| Feld | Ziehungen A/B/C | A: e=4 nach D-Filter | B | C | Kleinster x nach D-Filter | bester H-geprüfter (x, tatsächliche U-Kodimension) |
|---|---:|---:|---:|---:|---:|---:|
| GF(4) | 1200/8000/4000 | 770 | 7 | 3456 | 1 | (1,1) |
| GF(5) | 1200/8000/4000 | 772 | 2 | 3521 | 1 | (1,1) |
| GF(7) | 1200/8000/2260 | 785 | 0 | 2017 | 0 | (0,0) |

Die Ziehungen sind keine Isomorphieklassen und nicht erschöpfend; H wurde nicht für alle Vorfilterkandidaten ausgeführt, sondern vollständig für einen Rang-80-Block je Feld sowie den GF(7)-Treffer. Dadurch geht kein x=0-Treffer der durchlaufenen Stichproben verloren. Die gespeicherten Rang-80-Blöcke haben e=4, ell=29, m=27, D=Dtilde/2=35, etilde=13, x=1; formales sigma=0 und tatsächliche U-Kodimension=1. Keine Untergrenzenaussage für GF(4) oder GF(5). Abbruch vor dem 45-Minuten-Limit wegen Erfolg; kein Anspruch auf eine vollständige Suche bis ell=29.

## 2. Der Treffer

Aus `candidate-7-mutate-0-0.json`, Punktnummern lexikographisch nach normierten Projektivkoordinaten. 29 Terme auf 11 verschiedenen gefärbten Tripeln; 10 farbige Punkte. Die Basisgewichte haben Trägergrößen 23, 27, 24, 24. Vier Terme liegen in genau zwei, zehn in genau drei und fünfzehn in allen vier Trägern. Die Eigenschaft bezieht sich auf die konkret ausgegebene Gewichtsbasis.

| Farbe (1-basiert) | Punkt (0-basierte Nummer) | Koordinaten | Grad | dim N_c | dim Ntilde_c | delta_c |
|---:|---:|---|---:|---:|---:|---:|
| 1 | 8 | (1, 0, 0) | 9 | 4 | 8 | 1 |
| 2 | 1 | (0, 1, 0) | 8 | 3 | 6 | 2 |
| 3 | 15 | (1, 1, 0) | 10 | 4 | 8 | 2 |
| 2 | 30 | (1, 3, 1) | 11 | 4 | 8 | 3 |
| 3 | 6 | (0, 1, 5) | 9 | 4 | 8 | 1 |
| 2 | 18 | (1, 1, 3) | 8 | 3 | 6 | 2 |
| 3 | 31 | (1, 3, 2) | 10 | 4 | 8 | 2 |
| 1 | 0 | (0, 0, 1) | 10 | 4 | 8 | 2 |
| 1 | 45 | (1, 5, 2) | 10 | 4 | 8 | 2 |
| 2 | 17 | (1, 1, 2) | 2 | 1 | 2 | 0 |

Summe D=35, Dtilde=70, Summe delta=17=29−12. Rang N=31, somit m=58−31=27. Farbränge (17,18,17), dim W=52, Q liefert 29 unabhängige Richtungen modulo W. Alle rechten Termräume haben Rang 2. x=0, formales und tatsächliches sigma=0. Tatsächlicher D-Wert ist ebenfalls 35; es fehlen keine lokalen Fächerrelationen. Alle vier Gewichte sind unabhängig; Schnittdimension der lokalen Codes genau vier.

### Termtabelle und Gewichtskoeffizienten

Jede Zeile ist ein eigener Term, selbst bei identischem gefärbtem Tripel. Keine Identifikation bloß aufgrund gleicher Geometrie.

| Term (0-basiert) | gefärbtes Tripel | Gewichtsspalte |
|---:|---|---|
| 0 | (8, 1, 15) | (0, 3, 6, 5) |
| 1 | (8, 30, 6) | (5, 4, 3, 1) |
| 2 | (8, 18, 31) | (0, 2, 0, 4) |
| 3 | (0, 1, 6) | (4, 6, 2, 3) |
| 4 | (0, 30, 31) | (2, 5, 6, 3) |
| 5 | (0, 18, 15) | (6, 4, 6, 0) |
| 6 | (45, 1, 31) | (5, 3, 4, 5) |
| 7 | (45, 30, 15) | (1, 4, 2, 2) |
| 8 | (45, 18, 6) | (2, 2, 1, 0) |
| 9 | (8, 1, 15) | (2, 1, 1, 0) |
| 10 | (8, 30, 6) | (6, 4, 6, 6) |
| 11 | (8, 18, 31) | (2, 2, 3, 5) |
| 12 | (0, 1, 6) | (6, 0, 0, 6) |
| 13 | (0, 30, 31) | (0, 2, 2, 1) |
| 14 | (0, 17, 15) | (3, 5, 0, 3) |
| 15 | (45, 17, 31) | (3, 5, 0, 3) |
| 16 | (45, 30, 15) | (3, 6, 2, 4) |
| 17 | (45, 18, 6) | (1, 6, 2, 5) |
| 18 | (8, 1, 15) | (0, 2, 2, 3) |
| 19 | (8, 30, 6) | (6, 1, 4, 4) |
| 20 | (8, 18, 31) | (6, 1, 0, 0) |
| 21 | (0, 1, 6) | (3, 6, 6, 5) |
| 22 | (0, 30, 31) | (3, 5, 2, 0) |
| 23 | (0, 18, 15) | (3, 1, 6, 2) |
| 24 | (45, 1, 31) | (3, 5, 2, 3) |
| 25 | (45, 30, 15) | (4, 6, 5, 2) |
| 26 | (45, 18, 6) | (0, 0, 5, 2) |
| 27 | (0, 30, 31) | (0, 4, 6, 4) |
| 28 | (45, 30, 15) | (2, 3, 2, 1) |

## 3. Vollständige Prüfung von H

Der C++-Prüfer enumeriert alle Komplementmengen C=Omega\Omega' in Gray-Code-Reihenfolge. Für die Restriktionen der vier Gewichte gilt D(Omega')=D−sum_c rk(A|_(C intersect Omega_c)), e(Omega')=4−rk(A|_C). Der Test von 2D(Omega') <= 2|Omega'|+3e(Omega') ist bei D=ell+6 exakt der Test `2 sum_c rk(A|_(C intersect Omega_c)) − 2|C| − 3rk(A|_C) >= 0`. Lokale Ränge werden in Tabellen exakt vorberechnet. Zuerst wird rk(A|_C)<=4 benutzt; nur wenn die resultierende untere Schranke negativ ist, wird der globale Rang exakt bestimmt. Die leere Menge wird mitgerechnet. Beim Treffer alle 2^29 Teilmengen bestanden, minimale Differenz 0.

## 4. Ergänzung und unabhängige Kontrolle

Die Routine `complete` aus dem Vierkeim-Code ist angepasst: Aus Q und einer Farbbasis wird die 81-dimensionale Basis des Ausgaberaums aufgebaut; ihre duale Basis liefert die 29 Rang-zwei- und 104 Rang-eins-Produkte. Das erzeugte JSON wird direkt mit den Matrixeinheitenpaaren geprüft. Ein zweiter Prüfer (`independent.py`) importiert keine Sucharithmetik, arbeitet mit skalaren Restklassen modulo 7 und misst Blockränge im formalen Raum modulo den Relationen (ohne die berechnete Quotientenbasis). Auch die Brent-Gleichungen werden aus dem JSON erneut unabhängig berechnet.

Unveränderte Rohausgaben:

```text
candidate-7-mutate-0-0.json H_PASS subsets 536870912 min_nonempty_slack 0 exact_rank_calls 489
SCALAR BLOCK ell 29 D 35 rankN 31 m 27 Dactual 35 P [17, 18, 17] W 52 U 81 min_term_rank 2 x 0 sigma_actual 0
SCALAR BRENT pairs 324 failed_pairs 0 equations 26244 errors 0 sha256 2b6c5e7e0f7178b84f8f9ad9e4e9872dee2906544ce63048fc7bbdd62dabd010
```

```text
CANDIDATE 7 2259 (29, 35, 4, 70, 12, 0, 0) {'m': 27, 'Dactual': 35, 'P': [17, 18, 17], 'W': 52, 'U': 81, 'sig_actual': 0, 'x_actual': 0, 'min_term_rank': 2} candidate-7-mutate-0-0.json
FULL_RANK_PENDING_H candidate-7-mutate-0-0.json
JSON 3x2x27-r133-gf7-g2.json pairs 324 failed_pairs 0 Brent 26244 errors 0
```

SHA-256 Verfahren: `2b6c5e7e0f7178b84f8f9ad9e4e9872dee2906544ce63048fc7bbdd62dabd010`.

SHA-256 Kern: `9adc1b472602a3eef8be37a14244be9ef7856d317cbeaadfa2b307a7f4c6f491`.

## 5. Reproduktion

Alle Programme und unveränderten Laufausgaben sowie Kandidaten und Tensorzertifikat liegen im ZIP. Python 3 mit NumPy; C++17-Compiler für H. Die drei Suchprogramme verwenden feste NumPy-Seeds. GF(4) ist F2[X]/(X²+X+1), GF(5) und GF(7) Restklassenarithmetik.

```sh
for q in 4 5 7; do python g2.py "$q" 1200; done
for q in 4 5 7; do python net4.py "$q" 8000; done
for q in 4 5 7; do python mutate.py "$q" 4000; done
g++ -std=c++17 -O3 -march=native hcheck.cpp -o hcheck
python runh.py candidate-4-L9-1-0.json candidate-5-L9-1-0.json candidate-7-L9-1-0.json candidate-7-mutate-0-0.json
python independent.py
```

Die Auswahl der drei Suchklassen, Laufumfänge und Zufallsseeds ist eine eigene Entscheidung. Kein neuer Beweis, keine Lean-Formalisation, kein Statuswechsel, keine Repo-Änderung. Keine Übertragung auf andere Körper behauptet. G2 erfüllt; Abbruch.
