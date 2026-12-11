Außerhalb der Stufen, ungeprüft, kein Status.

# Defektmessung an echten Verfahren

**gerechnet (Programm)** — **Ja.** Über F₂ hatten vier der sieben verschiedenen gefundenen Verfahren für ⟨3,2,3⟩ bei r = 15 die Defekte Δ_A = Δ_B = 1. Sie enthalten je elf Terme vom Typ (1,1) und vier vom Typ (2,2). Die Rohausgabe enthält drei vollständige Vertreter W1–W3. Für ⟨3,2,4⟩ hatten alle 441 Funde bei r = 20 beide Defekte null.

## Flip-Graph

**gerechnet (Programm)** — Verteilung nach vollständiger Brent-Kontrolle. Die Schlüsseltupel sind sortierte Listen der Termtripel in fester Basis. Basiswechsel werden nicht herausgerechnet. Die Häufigkeiten zählen verschiedene Listen, keine Besuche.

| m | r | Δ_A | Δ_B | n₁₂ | n₂₁ | Anzahl |
|---|---|---|---|---|---|---|
| 3 | 15 | 0 | 0 | 0 | 0 | 3 |
| 3 | 15 | 1 | 1 | 0 | 0 | 4 |
| 4 | 20 | 0 | 0 | 0 | 0 | 441 |

**gerechnet (Programm)** — Je m liefen 250 000 Schritte ab HK und 3 000 000 ab dem Standardverfahren (Seed 7100+m je Lauf). HK3 verwendet die ersten 15 Produkte und drei Spalten von HK6, HK4 die Konstruktion aus M2, Anhang A. Bei gemeinsamem erstem Faktor wird (b,c),(b′,c′) zu (b+b′,c),(b′,c′+c), auch mit vertauschten Rollen der Faktoren. Plus-Schritte spalten vorher die Differenz der ersten Faktoren ab. Reduktionen verwenden lineare Abhängigkeiten innerhalb einer Gruppe mit gleichem Faktor. Neustarts und Ranggrenzen stehen in `search`. Der Standardlauf bei m = 4 erreichte keinen Rang 20.

**gerechnet (Programm)** — Zur direkten Wiederholung eines Zeugen sind die Tripel (A,B,C) zeilenweise gepackt, beginnend mit Bit 0 links oben. `unpack(tripel, 3)` liefert die drei Arrays. Vor der Zählung vergleicht das Programm das bitweise XOR aller Tensorprodukte mit dem Standardtensor. Vor der Messung vergleicht es unabhängig davon alle vier Brent-Blöcke mit δᵢⱼ I. Die Netzrechnung über GF(256) nutzt das Polynom x⁸+x⁴+x³+x+1.

## Messwerte

**gerechnet (Programm)** — Jede Zeile fasst nur übereinstimmende Messwerte zusammen. A und B enthalten jeweils (ℓ, Δ, u), J enthält (ρ×, z×, ρ₁₁). K gibt die drei Konikränge in der Reihenfolge der Rohausgabe an, S den Rang für die gezogene spurfreie Matrix. Das sind Stichproben, insbesondere über F₃. Für alle fünf Matrizen je Verfahren war D_M E = 0. Die Spalte p bezeichnet die Charakteristik.

| Verfahren | p | r | n₁₁, n₁₂, n₂₁, n₂₂ | A | B | J | K | S |
|---|---|---|---|---|---|---|---|---|
| m=3, vier positive (inkl. W1–W3) | 2 | 15 | 11,0,0,4 | 4,1,0 | 4,1,0 | 4,4,4 | 6,6,6 | 6 |
| m=3, drei übrige (inkl. HK3) | 2 | 15 | 12,0,0,3 | 3,0,0 | 3,0,0 | 4,4,4 | 6,6,6 | 6 |
| m=4, alle (inkl. HK4) | 2 | 20 | 16,0,0,4 | 4,0,0 | 4,0,0 | 4,8,4 | 8,8,8 | 8 |
| HK5 | 2 | 25 | 20,0,0,5 | 5,0,0 | 5,0,0 | 6,8,6 | 10,10,10 | 10 |
| HK6 | 2 | 30 | 24,0,0,6 | 6,0,0 | 6,0,0 | 8,8,8 | 12,12,12 | 12 |
| HK7 | 2 | 35 | 28,0,0,7 | 7,0,0 | 7,0,0 | 8,12,8 | 14,14,14 | 14 |
| HK8 | 2 | 40 | 32,0,0,8 | 8,0,0 | 8,0,0 | 8,16,8 | 16,16,16 | 16 |
| AE | 3 | 32 | 24,0,0,8 | 8,0,0 | 8,0,0 | 8,8,8 | 8,4,8 | 10 |
| AE | 101 | 32 | 24,0,0,8 | 8,0,0 | 8,0,0 | 8,8,8 | 12,12,12 | 12 |
| HK33 | 3 | 33 | 26,0,0,7 | 7,0,0 | 7,0,0 | 7,12,7 | 3,6,13 | 7 |
| HK33 | 101 | 33 | 26,0,0,7 | 7,0,0 | 7,0,0 | 7,12,7 | 13,13,13 | 13 |
| KM | 3 | 56 | 39,0,1,16 | 17,1,0 | 16,0,0 | 13,14,13 | 6,7,20 | 13 |
| KM | 101 | 56 | 39,0,1,16 | 17,1,0 | 16,0,0 | 13,14,13 | 20,20,20 | 20 |
| R1 | 3 | 30 | 22,1,0,7 | 7,7,0 | 8,8,0 | 8,6,8 | 8,4,7 | 10 |
| R1, R2 | 101 | 30 | 22,1,0,7 | 7,7,0 | 8,8,0 | 8,6,8 | 11,11,11 | 11 |
| R2 | 3 | 28 | 20,2,0,6 | 6,4,0 | 8,6,0 | 7,6,7 | 7,3,8 | 9 |

## AlphaEvolve und Vergleich

**gerechnet (Programm)** — AE stammt aus [Google DeepMind, Novikov et al., AlphaEvolve (2025)](https://github.com/google-deepmind/alphaevolve_results/blob/master/mathematical_results.ipynb), Daten unter [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Die JSON-Datei enthält die drei verdoppelten Koeffizientenfelder. Nach Division durch zwei und Umordnung (Uᵀ,Wᵀ,V) ergibt sich ⟨4,2,5⟩. In beiden Körpern ist ℓ_A − Δ_A = 40 − 32 = 8 gegenüber 40 − 33 = 7 bei HK33.

**gerechnet (Programm)** — HK33 verwendet die vier Einheitszeilen und ihre Summe mit HK3-Diagonaltypen 1,1,2,2,3. Sieben Paare verschiedener Typen liefern je drei weitere Produkte. Ausgenommen ist das Paar der ersten und letzten Zeile. Für die letzte Zeile und erste Spalte kommen zwei Einzelprodukte hinzu. Je Spalte löst das Programm aus vier Zeilen zurück.

## Kauers–Moosbauer

**gerechnet (Programm)** — KM ist das als ⟨6,2,6⟩ gelesene [Zertifikat von Daniel Munro](https://github.com/daniel-munro/leaps-in-bounds/blob/c933f2a8d8eeacc8bd5b7a03ffaa865ef402f826/certificates/matmul-rank/matmul-rank-2-6-6-upper-56.yml) nach dem Katalog von Sedoglavic, dort Kauers und Moosbauer (2023) zugeschrieben. Die JSON-Datei enthält die Zertifikatszeilen und die MIT-Lizenz des Quellrepos einschließlich Copyright-Vermerk.

## Zusatzgrößen und gestörtes Büschel

**gerechnet (Programm)** — Nach der Scherung a → a + s b, q → q − s p wird A durch g(a) geteilt und C entsprechend skaliert. Das Programm kontrolliert nochmals Brent. Für die Zusatzgrößen in Charakteristik drei arbeitet es über GF(81) mit x⁴+x+2. Feldzahlen kodieren die Koeffizienten ab dem konstanten Glied als niedrigste Stelle. Scherparameter und g stehen am Ende jeder extra-Zeile.

| Verfahren | p | ρ_C | δ_Y | γ | ε₁ | ρ_q | Δ_A = 2ρ_C + δ_Y + γ | ρ_q ≤ ρ_C |
|---|---|---|---|---|---|---|---|---|
| W1, W2, W3 | 2 | 0 | 0 | 1 | 1 | 0 | 1 = 0+0+1 | 0 ≤ 0 |
| R1 | 3 | 0 | 2 | 5 | 3 | 0 | 7 = 0+2+5 | 0 ≤ 0 |
| R1, R2 | 101 | 0 | 2 | 5 | 3 | 0 | 7 = 0+2+5 | 0 ≤ 0 |
| R2 | 3 | 0 | 1 | 3 | 2 | 0 | 4 = 0+1+3 | 0 ≤ 0 |

**gerechnet (Programm)** — Für W1–W3 verwendet das Programm Fable §5 mit f(t) = e₁* + t e₂* und den ersten zwei von g(b) verschiedenen Etiketten aus 2,3,4. Es summiert M⁺ und Err über die gespaltenen Stücke. Die Rangmessung nimmt das Maximum an fünf verschiedenen Stellen bei vier Spalten. Zweite Differenzen der Kerndimensionen der Koeffizientenmatrizen für Polynomvektoren bis Grad d liefern die Anzahlen der Minimalindizes.

| Vertreter | ℓ | Rang | h | h₀, h₁, h₂ | weitere rechte Indizes | (2h₀+h₁)/Δ_A | X/Δ_A |
|---|---|---|---|---|---|---|---|
| W1 | 4 | 4 | 0 | 0,0,0 | keine | 0 < 1,625 | 3 |
| W2 | 4 | 4 | 0 | 0,0,0 | keine | 0 < 1,625 | 3 |
| W3 | 4 | 4 | 0 | 0,0,0 | keine | 0 < 1,625 | 3 |

**offen** — Die zugelassenen Abschnitte legen U′, Σ_W und Σ_W^f für das Urbild in η_Δ nicht eindeutig fest. Für alle drei Zeugen bleibt aus der Ungleichung a ≥ 2 + η_Δ. Der kleinste verträgliche Verlust ist damit 2 + η_Δ. Der Tabellenwert X/Δ_A aus Fable ist eine separate Größe.

## Restriktionen

**gerechnet (Programm)** — Mit Seed 50 wurde die vierte Eingabezeile als Linearkombination der ersten drei gesetzt, für R1 mit (0,−2,1), für R2 mit (−2,0,3). Nach Projektion auf die ersten drei Ausgabezeilen und Streichen aller Nullterme bestanden beide Restriktionen die Brent-Kontrolle. Bei R2 entfallen in Charakteristik drei vier Produkte, in Charakteristik 101 zwei.

## Rohausgabe

**gerechnet (Programm)** — Aufruf mit Python 3.12 und NumPy aus diesem Verzeichnis über `python claudecode-reale-verfahren.py`. Die Suche hat eine gemeinsame Zeitgrenze von 20 Minuten. Hier endeten alle Läufe beim Schrittlimit.

```text
walk 3 HK 250000 2
walk 3 standard 3000000 5
walk 4 HK 250000 441
walk 4 standard 3000000 0
Brent and D_M E enforced; group: m count; named rows: label p
r n11 n12 n21 n22 ellA DA uA ellB DB uB rhoX zX rho11 conic[3] sl2
extra: rhoC deltaY gamma eps1 rhoQ shear g
M 2 [[0, 1, 1, 0], [60, 1, 39, 60], [163, 1, 243, 163], [52, 1, 103, 52], [114, 215, 251, 114]]
M 3 [[0, 1, 2, 0], [0, 1, 0, 0], [2, 1, 2, 1], [1, 1, 2, 2], [0, 2, 2, 0]]
M 101 [[0, 1, 100, 0], [86, 1, 78, 15], [61, 1, 16, 40], [37, 1, 45, 64], [65, 82, 13, 36]]
witness 1 ((2, 9, 159), (3, 1, 65), (4, 27, 178), (5, 2, 130), (6, 25, 154), (10, 16, 152), (12, 24, 8), (16, 4, 260), (17, 45, 132), (19, 41, 68), (32, 32, 352), (40, 63, 160), (44, 31, 32), (51, 40, 64), (57, 47, 128))
W1 2 15 11 0 0 4 4 1 0 4 1 0 4 4 4 6 6 6 6
extra 0 0 1 1 0 117 [233, 221, 33] Z OK, rho_q <= rho_C OK
witness 2 ((1, 1, 105), (2, 8, 5), (5, 36, 430), (8, 45, 30), (12, 5, 32), (13, 37, 40), (17, 63, 86), (21, 2, 406), (25, 61, 22), (32, 54, 198), (37, 38, 390), (42, 16, 6), (48, 6, 260), (49, 62, 68), (51, 56, 4))
W2 2 15 11 0 0 4 4 1 0 4 1 0 4 4 4 6 6 6 6
extra 0 0 1 1 0 117 [233, 221, 33] Z OK, rho_q <= rho_C OK
witness 3 ((2, 9, 453), (3, 1, 1), (8, 27, 168), (12, 3, 8), (16, 45, 286), (17, 4, 62), (18, 41, 454), (20, 6, 26), (21, 63, 58), (23, 57, 2), (24, 43, 152), (29, 59, 56), (34, 32, 448), (40, 48, 128), (48, 40, 64))
W3 2 15 11 0 0 4 4 1 0 4 1 0 4 4 4 6 6 6 6
extra 0 0 1 1 0 117 [233, 221, 33] Z OK, rho_q <= rho_C OK
distribution 3 [((0, 0, 0, 0), 3), ((1, 1, 0, 0), 4)]
group 3 4 15 11 0 0 4 4 1 0 4 1 0 4 4 4 6 6 6 6
group 3 3 15 12 0 0 3 3 0 0 3 0 0 4 4 4 6 6 6 6
distribution 4 [((0, 0, 0, 0), 441)]
group 4 441 20 16 0 0 4 4 0 0 4 0 0 4 8 4 8 8 8 8
HK3 2 15 12 0 0 3 3 0 0 3 0 0 4 4 4 6 6 6 6
HK4 2 20 16 0 0 4 4 0 0 4 0 0 4 8 4 8 8 8 8
HK5 2 25 20 0 0 5 5 0 0 5 0 0 6 8 6 10 10 10 10
HK6 2 30 24 0 0 6 6 0 0 6 0 0 8 8 8 12 12 12 12
HK7 2 35 28 0 0 7 7 0 0 7 0 0 8 12 8 14 14 14 14
HK8 2 40 32 0 0 8 8 0 0 8 0 0 8 16 8 16 16 16 16
AE 3 32 24 0 0 8 8 0 0 8 0 0 8 8 8 8 4 8 10
HK33 3 33 26 0 0 7 7 0 0 7 0 0 7 12 7 3 6 13 7
AE 101 32 24 0 0 8 8 0 0 8 0 0 8 8 8 12 12 12 12
HK33 101 33 26 0 0 7 7 0 0 7 0 0 7 12 7 13 13 13 13
KM 3 56 39 0 1 16 17 1 0 16 0 0 13 14 13 6 7 20 13
KM 101 56 39 0 1 16 17 1 0 16 0 0 13 14 13 20 20 20 20
W1 h 0 indices [0, 0, 0] short 0.0 X/Delta 3.0 a >= 2 + eta, Delta=1
W2 h 0 indices [0, 0, 0] short 0.0 X/Delta 3.0 a >= 2 + eta, Delta=1
W3 h 0 indices [0, 0, 0] short 0.0 X/Delta 3.0 a >= 2 + eta, Delta=1
row [0, -2, 1]
R1 3 30 22 1 0 7 7 7 0 8 8 0 8 6 8 8 4 7 10
extra 0 2 5 3 0 37 [73, 70, 10] Z OK, rho_q <= rho_C OK
R1 101 30 22 1 0 7 7 7 0 8 8 0 8 6 8 11 11 11 11
extra 0 2 5 3 0 46 [92, 87, 13] Z OK, rho_q <= rho_C OK
row [-2, 0, 3]
R2 3 28 20 2 0 6 6 4 0 8 6 0 7 6 7 7 3 8 9
extra 0 1 3 2 0 37 [73, 70, 10] Z OK, rho_q <= rho_C OK
R2 101 30 22 1 0 7 7 7 0 8 8 0 8 6 8 11 11 11 11
extra 0 2 5 3 0 46 [92, 87, 13] Z OK, rho_q <= rho_C OK
```
