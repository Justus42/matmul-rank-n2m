Außerhalb der Stufen, ungeprüft, kein Status.

# Epsilon-Kalkül und Suche zu Frage Q

**C7 · gerechnet (Programm)** — Auf die Frage aus Fable §6 „Kann ein Teilkern total redundant sein, mit ε = 1?“ ergibt die Rechnung **ja**. Über F₃ und F₄ gibt es je ein Beispiel mit acht und mit neun Termen. Die acht vollständigen Datensätze stehen unter `HIT` in der Rohausgabe.

Lauf auf Basis von `45f1270` mit Python 3.12.14 und NumPy 2.3.5 im Verzeichnis dieser Datei, mit `timeout 1700 python3 -B codex-epsilon.py`. Einzelaufrufe mit Argument `C5`, `C1` oder `C7`. Alle Ränge sind Körperränge. Im Folgenden sind R und W in Zahlenspalten die Dimensionen der jeweiligen Summen.

## C5 · gerechnet (Programm)

| Körper | Terme | Brent | Δ_A | Δ_B | n₁₁, n₁₂, n₂₁, n₂₂ nach Rängen | s | θ | (U) verletzt | ε | σ |
|---|---:|---|---:|---:|---|---:|---:|---|---:|---:|
| F₂ | 27 | 900/900 | 0 | 0 | 24, 0, 0, 3 | 0 | 1 | ja | 0 | 4 |
| F₃ | 27 | 900/900 | 0 | 0 | 24, 0, 0, 3 | 0 | 1 | ja | 0 | 4 |
| F₁₀₁ | 27 | 900/900 | 0 | 0 | 24, 0, 0, 3 | 0 | 1 | ja | 0 | 4 |

Aus den Daten von Fable §2 wählt das Programm zuerst die drei q, dann je Farbe unabhängige Ecken und schließlich vier Matrixeinheiten. Die ersten drei Dualvektoren liefern die C-Koeffizienten der Kernterme. Für die übrigen Basisvektoren zerlegt das Programm die Spurform in zwei Rang-eins-Formen. Bei den Ecken verwendet es dazu die Formen M₁₂−M₂₂, M₂₁+M₂₂ und −M₂₂ und korrigiert die Ausgabekoeffizienten mit den Kerndualen. Der Brent-Test erfasst alle 2×2×15×15 Einträge.

Δ_A und Δ_B sind die jeweiligen Rangsummen minus 30. Zusätzlich zählt `points` die 24 Y-Terme nach (ker A, Bild B) in der Reihenfolge e₁, e₂, e₁+e₂. Die Zeilen lauten in allen Körpern (0,7,3), (7,0,2), (3,2,0). Bei R = 5 und W = 8 haben alle drei R-Paarschnitte Dimension null. Der Schnitt von Wᵤ mit der Summe der beiden anderen Räume hat für jedes u Dimension eins, der Spann geteilter Elemente Dimension null.

## C1 · gerechnet (Programm)

| Objekt | Körper | ℓ | R | W | ε | σ | ρ_W | ρ_R | (aᵤ,bᵤ) gegen den Rest |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| HK3 bis HK8 | F₃, F₁₀₁ | m | m | 2m | 0 | 0 | m | m | alle (2,2) |
| S0 bis S29 | F₂ | 6 | 6 | 11 | 1 | 1 | 7 | 6 | alle (2,3) |
| Kern 24 | F₂ | 25 | 24 | 47 | 2 | 0 | 28 | 26 | 0–23 (2,3), 24 (2,0) |
| ⟨4,2,5⟩ (AE) | F₃ | 8 | 5 | 12 | 1 | 0 | 12 | 11 | alle (2,3) |

Lader und Termreihenfolge wie in `codex-schnittgraph.py`. Bei Verfahren zuerst Brent, danach für die ausgewählten Rangpaare (2,2) ebenso wie bei den Kernen alle Blockgleichungen. Die zweistelligen Codes geben aᵤ und bᵤ in dieser Reihenfolge an. Berechnet wurden ε = ℓ + R − W, σ = nR − W − ℓ, ρ_W = 3ℓ − W und ρ_R = 2ℓ − R.

Je Sechserkern ist unter allen 64 Teilmengen allein {0,1,2,3,4,5} positiv und damit minimal. Alle sechs Terme sind total redundant. Die Suche unter den 18 binären Konikelementen nach gleichen linken Faktoren und rechter Summe null ergibt je drei Paare und vier Tripel. In den zwölf formalen Zeilenkoordinaten haben diese sieben R-Relationen Rang sechs.

## C7 · gerechnet (Programm)

| Körper | Anordnung | ℓ | R | dim P₁, P₂, P₃ | dim Q | W | dim(W + Q) | ε | σ | (aᵤ,bᵤ) |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|---|
| F₃ | Pappus | 9 | 10 | 6,6,6 | 9 | 18 | 27 | 1 | 3 | alle (2,3) |
| F₃ | ohne letzte Gerade | 8 | 8 | 5,5,5 | 8 | 15 | 23 | 1 | 1 | alle (2,3) |
| F₄ | Pappus | 9 | 10 | 6,6,6 | 9 | 18 | 27 | 1 | 3 | alle (2,3) |
| F₄ | ohne letzte Gerade | 8 | 8 | 5,5,5 | 8 | 15 | 23 | 1 | 1 | alle (2,3) |
| F₃ | Zufall und Vorlauf | 8 | 8 | 5,5,5 | 8 | 15 | 23 | 1 | 1 | alle (2,3) |
| F₃ | Zufall | 9 | 10 | 6,6,6 | 9 | 18 | 27 | 1 | 3 | alle (2,3) |
| F₃ | Vorlauf | 9 | 9 | 6,5,6 | 9 | 17 | 26 | 1 | 1 | alle (2,3) |

**Suchraum.** Die Geraden tragen die drei markierten Punkte Aᵢ, Bⱼ, Cᵢ₊ⱼ mit Indizes modulo drei. A₀, B₀, C₀ sind auf (100), (010), (110) festgelegt. Die Suche nach neun verschiedenen Punkten und neun verschiedenen Geraden zählt 0, 18 und 192 beschriftete Einbettungen über F₂, F₃ und F₄. Über F₃ und F₄ wurde jeweils die erste für die Tabelle ausgewertet. Für die kürzere Variante wurde die Gerade (2,2) entfernt und die rechte Seite neu berechnet.

**Rechte Seite.** Für jedes Tripel skaliert das Programm die linken Vertreter auf g, h, g+h. Es beginnt rechts mit zwei formalen Basisvektoren pro Term für σₜ und −ρₜ. Der dritte Vektor ist ρₜ−σₜ. Für jeden Punkt einer Farbe setzt es die Summe der dort auftretenden rechten Vektoren gleich null. Die freien Spalten nach Gauß liefern die Koordinaten im Quotienten.

**Kontrollen.** Die vier Matrizen je Term sind g⊗σₜ, h⊗ρₜ, (g+h)⊗(ρₜ−σₜ) und g⊗ρₜ. In jeder Tabellenzeile erreicht der Gesamtrang die Summe der drei Farbränge plus ℓ. Das Programm löst für die zu Q dualen, auf W verschwindenden Funktionale und rechnet anschließend jedes BᵤCₜAᵤ = δᵤₜ I₂ direkt nach. Für F₄ nutzt diese Kontrolle Polynommultiplikation modulo X²+X+1. Nach Entnahme jedes einzelnen Terms bleiben R, W und die drei Farbränge unverändert. Unter allen 512 bzw. 256 Teilmengen einschließlich der leeren hat jeweils nur die volle Menge positives ε.

**Leseschlüssel.** Jede Datenzeile nach `HIT` enthält t, gₜ, hₜ, ρₜ, σₜ mit einer Ziffer pro Koordinate. In F₄ bedeuten 2 und 3 die Elemente X und X+1. Aₜ hat die Spalten gₜ, hₜ und Bₜ die Zeilen ρₜ, σₜ. Die inneren Punkte sind stets e₁, e₂ und e₁+e₂.

**Zufallssuche.** Pro Körper und ℓ von 1 bis 9 höchstens 10 000 Ziehungen bis zum ersten Treffer, Startwert 513 + ℓ. Jedes neue Tripel trifft ein schon verwendetes Paar aus Farbe und Punkt, bevorzugt eines mit bisher nur einem Vorkommen. Wiederholte Geraden sind zugelassen. Nach dem Aufbau entfallen Konfigurationen mit einfach vorkommenden Paaren und Duplikate bis auf Termreihenfolge. Die Tabelle zählt die verbleibenden Konfigurationen vor dem Rangtest. In der Ausgabe bedeutet `degenerate`, dass mindestens ein Rₜ Rang kleiner zwei hat, und `rejected`, dass der Test auf Direktheit mit vollem Q-Rang und positivem ε für den gesamten Kandidaten scheitert.

| Körper | ℓ=1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | Treffer im Zufallslauf |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| F₂ | 0 | 42 | 42 | 395 | 800 | 2121 | 3379 | 4428 | 5230 | keine |
| F₃ | 0 | 312 | 312 | 2248 | 1825 | 2112 | 2169 | 81 | 1973 | je einer bei ℓ=8,9 |
| F₄ | 0 | 1212 | 425 | 1159 | 591 | 752 | 694 | 787 | 825 | keine |

**Offen** — Über F₂ kein Fund bei 16 437 Konfigurationen, darunter 15 880 mit allen Rₜ vom Rang zwei. Die Suche erfasst nur die beschriebene Wahl der rechten Seite. Die Treffer sind einzelne Datensätze, ohne Klassifikation bis auf Äquivalenz. Zwei weitere F₃-Datensätze aus einem Vorlauf sind über die linken Vertreter in `replay` reproduzierbar.

C2, C4, C3 und C6 bleiben offen.

## Unveränderte Rohausgabe

### Standardlauf

```text
C5 2 Brent OK 27 0 0 n11,12,21,22 [24, 0, 0, 3] points [[0, 7, 3], [7, 0, 2], [3, 2, 0]] cuts [0, 0, 0] s theta U_bad eps sig 0 1 True 0 4
C5 3 Brent OK 27 0 0 n11,12,21,22 [24, 0, 0, 3] points [[0, 7, 3], [7, 0, 2], [3, 2, 0]] cuts [0, 0, 0] s theta U_bad eps sig 0 1 True 0 4
C5 101 Brent OK 27 0 0 n11,12,21,22 [24, 0, 0, 3] points [[0, 7, 3], [7, 0, 2], [3, 2, 0]] cuts [0, 0, 0] s theta U_bad eps sig 0 1 True 0 4
C1 name field checks ell R W eps sig rhoW rhoR ab...
HK3 3 Brent+blocks 3 3 6 0 0 3 3 22 22 22
HK3 101 Brent+blocks 3 3 6 0 0 3 3 22 22 22
HK4 3 Brent+blocks 4 4 8 0 0 4 4 22 22 22 22
HK4 101 Brent+blocks 4 4 8 0 0 4 4 22 22 22 22
HK5 3 Brent+blocks 5 5 10 0 0 5 5 22 22 22 22 22
HK5 101 Brent+blocks 5 5 10 0 0 5 5 22 22 22 22 22
HK6 3 Brent+blocks 6 6 12 0 0 6 6 22 22 22 22 22 22
HK6 101 Brent+blocks 6 6 12 0 0 6 6 22 22 22 22 22 22
HK7 3 Brent+blocks 7 7 14 0 0 7 7 22 22 22 22 22 22 22
HK7 101 Brent+blocks 7 7 14 0 0 7 7 22 22 22 22 22 22 22
HK8 3 Brent+blocks 8 8 16 0 0 8 8 22 22 22 22 22 22 22 22
HK8 101 Brent+blocks 8 8 16 0 0 8 8 22 22 22 22 22 22 22 22
S0 2 blocks 6 6 11 1 1 7 6 23 23 23 23 23 23 subsets 64 [((0, 1, 2, 3, 4, 5), True)] edge/fan/rank 3 4 6
S1 2 blocks 6 6 11 1 1 7 6 23 23 23 23 23 23 subsets 64 [((0, 1, 2, 3, 4, 5), True)] edge/fan/rank 3 4 6
S2 2 blocks 6 6 11 1 1 7 6 23 23 23 23 23 23 subsets 64 [((0, 1, 2, 3, 4, 5), True)] edge/fan/rank 3 4 6
S3 2 blocks 6 6 11 1 1 7 6 23 23 23 23 23 23 subsets 64 [((0, 1, 2, 3, 4, 5), True)] edge/fan/rank 3 4 6
S4 2 blocks 6 6 11 1 1 7 6 23 23 23 23 23 23 subsets 64 [((0, 1, 2, 3, 4, 5), True)] edge/fan/rank 3 4 6
S5 2 blocks 6 6 11 1 1 7 6 23 23 23 23 23 23 subsets 64 [((0, 1, 2, 3, 4, 5), True)] edge/fan/rank 3 4 6
S6 2 blocks 6 6 11 1 1 7 6 23 23 23 23 23 23 subsets 64 [((0, 1, 2, 3, 4, 5), True)] edge/fan/rank 3 4 6
S7 2 blocks 6 6 11 1 1 7 6 23 23 23 23 23 23 subsets 64 [((0, 1, 2, 3, 4, 5), True)] edge/fan/rank 3 4 6
S8 2 blocks 6 6 11 1 1 7 6 23 23 23 23 23 23 subsets 64 [((0, 1, 2, 3, 4, 5), True)] edge/fan/rank 3 4 6
S9 2 blocks 6 6 11 1 1 7 6 23 23 23 23 23 23 subsets 64 [((0, 1, 2, 3, 4, 5), True)] edge/fan/rank 3 4 6
S10 2 blocks 6 6 11 1 1 7 6 23 23 23 23 23 23 subsets 64 [((0, 1, 2, 3, 4, 5), True)] edge/fan/rank 3 4 6
S11 2 blocks 6 6 11 1 1 7 6 23 23 23 23 23 23 subsets 64 [((0, 1, 2, 3, 4, 5), True)] edge/fan/rank 3 4 6
S12 2 blocks 6 6 11 1 1 7 6 23 23 23 23 23 23 subsets 64 [((0, 1, 2, 3, 4, 5), True)] edge/fan/rank 3 4 6
S13 2 blocks 6 6 11 1 1 7 6 23 23 23 23 23 23 subsets 64 [((0, 1, 2, 3, 4, 5), True)] edge/fan/rank 3 4 6
S14 2 blocks 6 6 11 1 1 7 6 23 23 23 23 23 23 subsets 64 [((0, 1, 2, 3, 4, 5), True)] edge/fan/rank 3 4 6
S15 2 blocks 6 6 11 1 1 7 6 23 23 23 23 23 23 subsets 64 [((0, 1, 2, 3, 4, 5), True)] edge/fan/rank 3 4 6
S16 2 blocks 6 6 11 1 1 7 6 23 23 23 23 23 23 subsets 64 [((0, 1, 2, 3, 4, 5), True)] edge/fan/rank 3 4 6
S17 2 blocks 6 6 11 1 1 7 6 23 23 23 23 23 23 subsets 64 [((0, 1, 2, 3, 4, 5), True)] edge/fan/rank 3 4 6
S18 2 blocks 6 6 11 1 1 7 6 23 23 23 23 23 23 subsets 64 [((0, 1, 2, 3, 4, 5), True)] edge/fan/rank 3 4 6
S19 2 blocks 6 6 11 1 1 7 6 23 23 23 23 23 23 subsets 64 [((0, 1, 2, 3, 4, 5), True)] edge/fan/rank 3 4 6
S20 2 blocks 6 6 11 1 1 7 6 23 23 23 23 23 23 subsets 64 [((0, 1, 2, 3, 4, 5), True)] edge/fan/rank 3 4 6
S21 2 blocks 6 6 11 1 1 7 6 23 23 23 23 23 23 subsets 64 [((0, 1, 2, 3, 4, 5), True)] edge/fan/rank 3 4 6
S22 2 blocks 6 6 11 1 1 7 6 23 23 23 23 23 23 subsets 64 [((0, 1, 2, 3, 4, 5), True)] edge/fan/rank 3 4 6
S23 2 blocks 6 6 11 1 1 7 6 23 23 23 23 23 23 subsets 64 [((0, 1, 2, 3, 4, 5), True)] edge/fan/rank 3 4 6
S24 2 blocks 6 6 11 1 1 7 6 23 23 23 23 23 23 subsets 64 [((0, 1, 2, 3, 4, 5), True)] edge/fan/rank 3 4 6
S25 2 blocks 6 6 11 1 1 7 6 23 23 23 23 23 23 subsets 64 [((0, 1, 2, 3, 4, 5), True)] edge/fan/rank 3 4 6
S26 2 blocks 6 6 11 1 1 7 6 23 23 23 23 23 23 subsets 64 [((0, 1, 2, 3, 4, 5), True)] edge/fan/rank 3 4 6
S27 2 blocks 6 6 11 1 1 7 6 23 23 23 23 23 23 subsets 64 [((0, 1, 2, 3, 4, 5), True)] edge/fan/rank 3 4 6
S28 2 blocks 6 6 11 1 1 7 6 23 23 23 23 23 23 subsets 64 [((0, 1, 2, 3, 4, 5), True)] edge/fan/rank 3 4 6
S29 2 blocks 6 6 11 1 1 7 6 23 23 23 23 23 23 subsets 64 [((0, 1, 2, 3, 4, 5), True)] edge/fan/rank 3 4 6
K24 2 blocks 25 24 47 2 0 28 26 23 23 23 23 23 23 23 23 23 23 23 23 23 23 23 23 23 23 23 23 23 23 23 23 20
AE 3 Brent+blocks 8 5 12 1 0 12 11 23 23 23 23 23 23 23 23
Pappus F 2 layouts 0
Pappus F 3 layouts 18
positive subsets by size {9: 1}
HIT F 3 ell m P W T eps sig 9 10 [6, 6, 6] 18 27 1 3 blocks OK all ab=23
0 100 010 1000010000 1002212200
1 100 212 0010000100 2111000122
2 100 111 0000100001 0220121011
3 001 020 2000000000 0202000000
4 001 121 0020000000 0100000000
5 001 222 0000200000 0001000000
6 102 020 0000020000 0000002020
7 102 121 0000000200 0000001000
8 102 222 0000000002 0000000010
tested 1 then omit last line
positive subsets by size {8: 1}
HIT F 3 ell m P W T eps sig 8 8 [5, 5, 5] 15 23 1 1 blocks OK all ab=23
0 100 010 10000100 10022122
1 100 212 00100001 21110001
2 100 111 00001000 02201210
3 001 020 20000000 02020000
4 001 121 00200000 01000000
5 001 222 00002000 00010000
6 102 020 00000200 00000020
7 102 121 00000002 00000010
Pappus F 4 layouts 192
positive subsets by size {9: 1}
HIT F 4 ell m P W T eps sig 9 10 [6, 6, 6] 18 27 1 3 blocks OK all ab=23
0 100 010 1000010000 1001111100
1 100 131 0010000100 1111000111
2 100 222 0000100001 0110111011
3 001 030 1000000000 0101000000
4 001 323 0010000000 0100000000
5 001 111 0000100000 0001000000
6 103 030 0000010000 0000001010
7 103 323 0000000100 0000001000
8 103 111 0000000001 0000000010
tested 1 then omit last line
positive subsets by size {8: 1}
HIT F 4 ell m P W T eps sig 8 8 [5, 5, 5] 15 23 1 1 blocks OK all ab=23
0 100 010 10000100 10011111
1 100 131 00100001 11110001
2 100 222 00001000 01101110
3 001 030 10000000 01010000
4 001 323 00100000 01000000
5 001 111 00001000 00010000
6 103 030 00000100 00000010
7 103 323 00000001 00000010
random F 2 ell draws unique 1 10000 0 {}
random F 2 ell draws unique 2 10000 42 {'rejected': 42}
random F 2 ell draws unique 3 10000 42 {'rejected': 42}
random F 2 ell draws unique 4 10000 395 {'rejected': 395}
random F 2 ell draws unique 5 10000 800 {'rejected': 800}
random F 2 ell draws unique 6 10000 2121 {'rejected': 2121}
random F 2 ell draws unique 7 10000 3379 {'rejected': 3239, 'degenerate': 140}
random F 2 ell draws unique 8 10000 4428 {'rejected': 4259, 'degenerate': 169}
random F 2 ell draws unique 9 10000 5230 {'rejected': 4982, 'degenerate': 248}
random F 3 ell draws unique 1 10000 0 {}
random F 3 ell draws unique 2 10000 312 {'rejected': 312}
random F 3 ell draws unique 3 10000 312 {'rejected': 312}
random F 3 ell draws unique 4 10000 2248 {'rejected': 2248}
random F 3 ell draws unique 5 10000 1825 {'rejected': 1342, 'degenerate': 483}
random F 3 ell draws unique 6 10000 2112 {'degenerate': 458, 'rejected': 1654}
random F 3 ell draws unique 7 10000 2169 {'degenerate': 788, 'rejected': 1381}
positive subsets by size {8: 1}
HIT F 3 ell m P W T eps sig 8 8 [5, 5, 5] 15 23 1 1 blocks OK all ab=23
0 102 202 10110022 02112222
1 102 220 01000100 01221111
2 111 202 20200011 20200000
3 111 220 02000000 10000000
4 111 211 00000001 00100000
5 112 202 00020000 00002020
6 112 220 00000200 00001000
7 112 211 00000002 00000010
random F 3 ell draws unique 8 324 81 {'rejected': 56, 'degenerate': 24, 'hit': 1}
positive subsets by size {9: 1}
HIT F 3 ell m P W T eps sig 9 10 [6, 6, 6] 18 27 1 3 blocks OK all ab=23
0 101 011 0000010000 0000012222
1 101 021 0110000100 2012200100
2 101 021 0200000000 1000000000
3 101 100 0000100001 0021121011
4 111 021 0020000000 0002000000
5 111 100 0000200000 0001000000
6 121 011 0000020000 0000002020
7 121 021 0000000200 0000001000
8 121 100 0000000002 0000000010
random F 3 ell draws unique 9 8803 1973 {'rejected': 1313, 'degenerate': 659, 'hit': 1}
random F 4 ell draws unique 1 10000 0 {}
random F 4 ell draws unique 2 10000 1212 {'rejected': 1212}
random F 4 ell draws unique 3 10000 425 {'rejected': 425}
random F 4 ell draws unique 4 10000 1159 {'rejected': 1159}
random F 4 ell draws unique 5 10000 591 {'rejected': 374, 'degenerate': 217}
random F 4 ell draws unique 6 10000 752 {'rejected': 551, 'degenerate': 201}
random F 4 ell draws unique 7 10000 694 {'degenerate': 334, 'rejected': 360}
random F 4 ell draws unique 8 10000 787 {'rejected': 465, 'degenerate': 322}
random F 4 ell draws unique 9 10000 825 {'rejected': 474, 'degenerate': 351}
```

### Vorlauftreffer mit dem Zusatzargument replay

```text
C7 pilot replay F 3
positive subsets by size {8: 1}
HIT F 3 ell m P W T eps sig 8 8 [5, 5, 5] 15 23 1 1 blocks OK all ab=23
0 001 011 10100000 10122000
1 001 102 00001100 21011122
2 001 121 00000001 02200211
3 111 022 20000000 02020000
4 111 011 00200000 01000000
5 111 201 00002000 00010000
6 112 102 00000200 00000020
7 112 121 00000002 00000010
positive subsets by size {9: 1}
HIT F 3 ell m P W T eps sig 9 9 [6, 5, 6] 17 26 1 1 blocks OK all ab=23
0 010 022 010000000 012200022
1 010 100 000100000 000122210
2 010 102 000000100 221011101
3 010 211 000001001 100000000
4 101 011 020000000 002020000
5 101 200 000200000 001000000
6 101 122 000002000 000010000
7 121 102 000000200 000000020
8 121 211 000000002 000000010
```
