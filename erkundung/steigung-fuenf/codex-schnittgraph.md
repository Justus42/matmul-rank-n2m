Außerhalb der Stufen, ungeprüft, kein Status.

# Schnittgraph und Hypothese (U) an Blockkernen

**gerechnet (Programm)** — Bei allen 30 Sechserkernen und beim Blockkern m = 24 ist die kleinste Verletzung ein **Fächer aus drei Termen**. Für jedes getestete Paar (u, S) stimmt die Differenz zwischen der Schnittdimension und der Dimension des geteilten Spanns genau mit der Anzahl der Fächer durch u in S ∪ {u} überein. Kein zusätzlicher Relationstyp war nötig.

## HK3 bis HK8

**gerechnet (Programm)** — Aufruf mit Python 3 und NumPy im Repo über `python3 -B erkundung/steigung-fuenf/codex-schnittgraph.py`. HK3 stammt aus dem ersten Teil von HK6, HK4 aus dem ganzzahligen Kontrolllader `load_hk(4)` in `claudecode-kern-24-schritt3.py`. Für die übrigen HK-Daten und AlphaEvolve verwendet das Programm `claudecode-reale-verfahren.py`. Alle angeforderten Objekte waren über die Dateien verfügbar. Vor den Messungen liefen bei den Verfahren die vollständige Brent-Kontrolle und bei sämtlichen Objekten die Blockkontrolle Bₜ Cᵤ Aₜ = δₜᵤ I₂.

**gerechnet (Programm)** — Die HK-Graphen sind Kreise, bei HK6 zwei Dreiecke. Jede Komponente füllt ihren Spaltenblock. Die Spalte „Komponente“ nennt pro Typ (ℓ_c, s_c, dim R_c, dim W_c, dim Σ T_c). „U“ zählt Verletzungen / Fälle einschließlich S = ∅. Für S mit allen übrigen Termen stehen bei jedem HK-Term 2 gegen 2 Dimensionen.

### HK3

| Körper | Komponente | W₀ / X | θ | U | N |
|---|---|---|---|---|---|
| F_3 | 1 × (3, 3, 3, 6, 9) | 6 / 6 | 0 | 0 / 12 | 3 |
| F_101 | 1 × (3, 3, 3, 6, 9) | 6 / 6 | 0 | 0 / 12 | 3 |

### HK4

| Körper | Komponente | W₀ / X | θ | U | N |
|---|---|---|---|---|---|
| F_3 | 1 × (4, 4, 4, 8, 12) | 8 / 8 | 0 | 0 / 32 | 4 |
| F_101 | 1 × (4, 4, 4, 8, 12) | 8 / 8 | 0 | 0 / 32 | 4 |

### HK5

| Körper | Komponente | W₀ / X | θ | U | N |
|---|---|---|---|---|---|
| F_3 | 1 × (5, 5, 5, 10, 15) | 10 / 10 | 0 | 0 / 80 | 5 |
| F_101 | 1 × (5, 5, 5, 10, 15) | 10 / 10 | 0 | 0 / 80 | 5 |

### HK6

| Körper | Komponente | W₀ / X | θ | U | N |
|---|---|---|---|---|---|
| F_3 | 2 × (3, 3, 3, 6, 9) | 12 / 12 | 0 | 0 / 192 | 6 |
| F_101 | 2 × (3, 3, 3, 6, 9) | 12 / 12 | 0 | 0 / 192 | 6 |

### HK7

| Körper | Komponente | W₀ / X | θ | U | N |
|---|---|---|---|---|---|
| F_3 | 1 × (7, 7, 7, 14, 21) | 14 / 14 | 0 | 0 / 448 | 7 |
| F_101 | 1 × (7, 7, 7, 14, 21) | 14 / 14 | 0 | 0 / 448 | 7 |

### HK8

| Körper | Komponente | W₀ / X | θ | U | N |
|---|---|---|---|---|---|
| F_3 | 1 × (8, 8, 8, 16, 24) | 16 / 16 | 0 | 0 / 1024 | 8 |
| F_101 | 1 × (8, 8, 8, 16, 24) | 16 / 16 | 0 | 0 / 1024 | 8 |

## F₂-Sechserkerne

**gerechnet (Programm)** — S0 bis S29 folgen der Dateireihenfolge von `w0_m6_f2.txt` im Lader von `claudecode-kern-24.py`. Für sie und K24 wurden nur Blockgleichungen verlangt. Jeder Sechserkern hat drei disjunkte Kanten, je (2, 1, 3, 5, 7), ohne Blockfüllung. Bei voller Restmenge beträgt die Schnittdimension 3, der geteilte Spann hat Dimension 1. Je u gibt es für die Größen 0 bis 5 von S genau 0, 0, 2, 6, 5, 1 Verletzungen.

**gerechnet (Programm)** — Beispiel S0 mit u = 0 und S = {2, 3}. Der gemeinsame linke Punkt ist x = (0,1,0). Rechts stehen in Termreihenfolge 0, 2, 3 die Vektoren (0,1,0,0,0,0), (0,0,0,0,1,0) und (0,1,0,0,1,0). Ihre Summe ist null. Das Programm misst eine Dimension im Schnitt und null im geteilten Spann. Zwischen diesen drei Termen gibt es keine Kante.

**gerechnet (Programm)** — Die vermutete Relation Σ AₜBₜ = 0 tritt bei jedem Sechserkern auf. In den je drei binären Konikelementen als Basis von Wₜ hat AₜBₜ die Koordinaten (1,1,1). Im Raum der 18 formalen Koeffizienten hat der Relationsraum Dimension 7. Die drei Paarrelationen der Kanten und die vier Fächerrelationen haben zusammen Rang 7. Ihre Summe ist der Vektor aus 18 Einsen, also genau die genannte Relation. Die vier Fächer bleiben als unabhängige Relationen modulo den Paaren.

**gerechnet (Programm)** — In den Tabellen ist jeweils der lexikographisch erste kleinste Fächer angegeben, mit u an erster Stelle. Alle vier Fächer je Kern stehen mit beiden Faktoren in der Rohausgabe.

### S0

| Kanten | W₀ / X | θ | U | Fächer | N |
|---|---|---|---|---|---|
| (0, 1), (2, 5), (3, 4) | 11 / 12 | 4 | 84 / 192 | [0, 2, 3] | 9 |

### S1

| Kanten | W₀ / X | θ | U | Fächer | N |
|---|---|---|---|---|---|
| (0, 1), (2, 4), (3, 5) | 11 / 12 | 4 | 84 / 192 | [0, 2, 3] | 9 |

### S2

| Kanten | W₀ / X | θ | U | Fächer | N |
|---|---|---|---|---|---|
| (0, 1), (2, 5), (3, 4) | 11 / 12 | 4 | 84 / 192 | [0, 2, 4] | 9 |

### S3

| Kanten | W₀ / X | θ | U | Fächer | N |
|---|---|---|---|---|---|
| (0, 1), (2, 4), (3, 5) | 11 / 12 | 4 | 84 / 192 | [0, 2, 5] | 9 |

### S4

| Kanten | W₀ / X | θ | U | Fächer | N |
|---|---|---|---|---|---|
| (0, 1), (2, 3), (4, 5) | 11 / 12 | 4 | 84 / 192 | [0, 2, 4] | 9 |

### S5

| Kanten | W₀ / X | θ | U | Fächer | N |
|---|---|---|---|---|---|
| (0, 1), (2, 3), (4, 5) | 11 / 12 | 4 | 84 / 192 | [0, 2, 5] | 9 |

### S6

| Kanten | W₀ / X | θ | U | Fächer | N |
|---|---|---|---|---|---|
| (0, 3), (1, 5), (2, 4) | 11 / 12 | 4 | 84 / 192 | [0, 1, 2] | 9 |

### S7

| Kanten | W₀ / X | θ | U | Fächer | N |
|---|---|---|---|---|---|
| (0, 3), (1, 4), (2, 5) | 11 / 12 | 4 | 84 / 192 | [0, 1, 2] | 9 |

### S8

| Kanten | W₀ / X | θ | U | Fächer | N |
|---|---|---|---|---|---|
| (0, 5), (1, 3), (2, 4) | 11 / 12 | 4 | 84 / 192 | [0, 1, 2] | 9 |

### S9

| Kanten | W₀ / X | θ | U | Fächer | N |
|---|---|---|---|---|---|
| (0, 4), (1, 3), (2, 5) | 11 / 12 | 4 | 84 / 192 | [0, 1, 2] | 9 |

### S10

| Kanten | W₀ / X | θ | U | Fächer | N |
|---|---|---|---|---|---|
| (0, 5), (1, 4), (2, 3) | 11 / 12 | 4 | 84 / 192 | [0, 1, 2] | 9 |

### S11

| Kanten | W₀ / X | θ | U | Fächer | N |
|---|---|---|---|---|---|
| (0, 4), (1, 5), (2, 3) | 11 / 12 | 4 | 84 / 192 | [0, 1, 2] | 9 |

### S12

| Kanten | W₀ / X | θ | U | Fächer | N |
|---|---|---|---|---|---|
| (0, 2), (1, 5), (3, 4) | 11 / 12 | 4 | 84 / 192 | [0, 1, 3] | 9 |

### S13

| Kanten | W₀ / X | θ | U | Fächer | N |
|---|---|---|---|---|---|
| (0, 2), (1, 4), (3, 5) | 11 / 12 | 4 | 84 / 192 | [0, 1, 3] | 9 |

### S14

| Kanten | W₀ / X | θ | U | Fächer | N |
|---|---|---|---|---|---|
| (0, 2), (1, 5), (3, 4) | 11 / 12 | 4 | 84 / 192 | [0, 1, 4] | 9 |

### S15

| Kanten | W₀ / X | θ | U | Fächer | N |
|---|---|---|---|---|---|
| (0, 2), (1, 4), (3, 5) | 11 / 12 | 4 | 84 / 192 | [0, 1, 5] | 9 |

### S16

| Kanten | W₀ / X | θ | U | Fächer | N |
|---|---|---|---|---|---|
| (0, 2), (1, 3), (4, 5) | 11 / 12 | 4 | 84 / 192 | [0, 1, 4] | 9 |

### S17

| Kanten | W₀ / X | θ | U | Fächer | N |
|---|---|---|---|---|---|
| (0, 2), (1, 3), (4, 5) | 11 / 12 | 4 | 84 / 192 | [0, 1, 5] | 9 |

### S18

| Kanten | W₀ / X | θ | U | Fächer | N |
|---|---|---|---|---|---|
| (0, 5), (1, 2), (3, 4) | 11 / 12 | 4 | 84 / 192 | [0, 1, 3] | 9 |

### S19

| Kanten | W₀ / X | θ | U | Fächer | N |
|---|---|---|---|---|---|
| (0, 4), (1, 2), (3, 5) | 11 / 12 | 4 | 84 / 192 | [0, 1, 3] | 9 |

### S20

| Kanten | W₀ / X | θ | U | Fächer | N |
|---|---|---|---|---|---|
| (0, 5), (1, 2), (3, 4) | 11 / 12 | 4 | 84 / 192 | [0, 1, 4] | 9 |

### S21

| Kanten | W₀ / X | θ | U | Fächer | N |
|---|---|---|---|---|---|
| (0, 4), (1, 2), (3, 5) | 11 / 12 | 4 | 84 / 192 | [0, 1, 5] | 9 |

### S22

| Kanten | W₀ / X | θ | U | Fächer | N |
|---|---|---|---|---|---|
| (0, 3), (1, 2), (4, 5) | 11 / 12 | 4 | 84 / 192 | [0, 1, 4] | 9 |

### S23

| Kanten | W₀ / X | θ | U | Fächer | N |
|---|---|---|---|---|---|
| (0, 3), (1, 2), (4, 5) | 11 / 12 | 4 | 84 / 192 | [0, 1, 5] | 9 |

### S24

| Kanten | W₀ / X | θ | U | Fächer | N |
|---|---|---|---|---|---|
| (0, 5), (1, 4), (2, 3) | 11 / 12 | 4 | 84 / 192 | [0, 1, 3] | 9 |

### S25

| Kanten | W₀ / X | θ | U | Fächer | N |
|---|---|---|---|---|---|
| (0, 4), (1, 5), (2, 3) | 11 / 12 | 4 | 84 / 192 | [0, 1, 3] | 9 |

### S26

| Kanten | W₀ / X | θ | U | Fächer | N |
|---|---|---|---|---|---|
| (0, 5), (1, 3), (2, 4) | 11 / 12 | 4 | 84 / 192 | [0, 1, 4] | 9 |

### S27

| Kanten | W₀ / X | θ | U | Fächer | N |
|---|---|---|---|---|---|
| (0, 4), (1, 3), (2, 5) | 11 / 12 | 4 | 84 / 192 | [0, 1, 5] | 9 |

### S28

| Kanten | W₀ / X | θ | U | Fächer | N |
|---|---|---|---|---|---|
| (0, 3), (1, 5), (2, 4) | 11 / 12 | 4 | 84 / 192 | [0, 1, 4] | 9 |

### S29

| Kanten | W₀ / X | θ | U | Fächer | N |
|---|---|---|---|---|---|
| (0, 3), (1, 4), (2, 5) | 11 / 12 | 4 | 84 / 192 | [0, 1, 5] | 9 |

## Blockkern m = 24, ℓ = 25 über F₂

**gerechnet (Programm)** — Verwendet wurde der in `claudecode-kern-24-f4.md` benannte Aufbau `build` aus S0 mit vier gedrehten Kopien und dem Anbau. Die Nummern laufen von 0 bis 24.

| Komponenten | gefüllt | W₀ / X | s | θ | U | N |
|---|---|---|---|---|---|---|
| 12 × (2, 1, 3, 5, 7) und 1 × (1, 0, 2, 3, 4) | keine | 47 / 47 | 12 | 16 | 176 160 768 / 419 430 400 | 38 |

**gerechnet (Programm)** — Die vier Gruppen 0–5, 6–11, 12–17 und 18–23 liefern jeweils dieselben vier Fächer wie S0 mit versetzten Indizes. Im kleinsten Beispiel (0, 2, 3) ist x jetzt (0,0,1), rechts sind die Vektoren aus S0 um 18 Nullen verlängert. Der angebaute Term 24 ist isoliert und hat auch gegen die volle Restmenge Schnittdimension 0. Die anderen Terme haben jeweils 3 gegen 1 wie in S0. Alle 16 zusätzlichen unabhängigen Relationen stammen aus den vier Kopien.

**gerechnet (Programm)** — Vollständige Zählung mit Vielfachheiten. Der gemessene Gesamtrang der W-Räume ist 47, gleich der Summe der Gruppenränge 11 + 11 + 11 + 11 + 3. Es gibt keine gruppenübergreifenden geteilten Elemente. Bei dieser direkten Summe verwendet das Programm für beide Dimensionen nur den Teil von S in der Gruppe von u. Jede lokale Teilmenge in einer Sechsergruppe zählt mit 2¹⁹ freien Außenwahlen, bei Term 24 mit 2²⁴. Die Verletzungen zählen damit 4 · 84 · 2¹⁹. Die Graphkomponenten sind kleiner als die für diese Rechnung verwendeten Gruppen.

## Kontrolle ⟨4,2,5⟩ über F₃

**gerechnet (Programm)** — Wie bei der F₁₀₁-Kontrolle in `pruefung-fable-n3-zutat.md` ist der Graph dreiregulär und zusammenhängend. Jeder Term hat bei voller Restmenge 3 gegen 3 Dimensionen. Ohne die leere Teilmenge ergeben sich die dort gezählten 1016 Fälle.

| Komponente | gefüllt | W₀ / X | θ | U | N |
|---|---|---|---|---|---|
| (8, 12, 5, 12, 20) | ja | 12 / 12 | 0 | 0 / 1024 | 8 |

## Messwerte und Rohausgabe

**gerechnet (Programm)** — Alle rechten Schnittpunkte sind geteilte Zweifachpunkte mit Faserdimension und Faktorenrang jeweils 1. (F) hielt auf beiden Seiten an sämtlichen Punkten der Geraden und je 100 Zufallspunkten mit Zurücklegen (Startwert 2026). Für N durchsucht das Programm die Teilmengen der Schnittpunkte und ergänzt fehlende Treffer mit verfügbaren Punkten auf jeweils nur einer Geraden.

**gerechnet (Programm)** — Alle Indizes beginnen bei 0. `products` ordnet den lokalen Ω-Nummern die ursprünglichen Produktnummern zu. `pair t` gibt für u > t in aufsteigender Folge die beiden Ziffern dim(Rₜ ∩ Rᵤ) und dim(Hₜ ∩ Hᵤ) aus. Bei `y` folgen auf den Punkt die Anzahl der Terme, der Auswertungsrang, die Faserdimension, der Faktorenrang, die Klasse und die linken Faktoren nach Term. Bei `x` sind die Seiten vertauscht. `full cap/shared` vergleicht Schnitt und geteilten Spann bei voller Restmenge. θ = 3ℓ − s − dim W₀.

```text

=== HK3 F 3 ===
Brent OK products [6, 11, 14]
blocks OK n,m,ell 3 3 3
y (0, 0, 1) k,rE,dX,rFac 2 2 1 1 geteilt {1: (0, 0, 1), 2: (0, 0, 1)}
y (0, 1, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (0, 1, 0), 1: (0, 1, 0)}
y (1, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 0, 0), 2: (1, 0, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 2 2 1 1 geteilt {1: (0, 0, 1), 2: (0, 0, 1)}
x (0, 1, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (0, 1, 0), 1: (0, 1, 0)}
x (1, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 0, 0), 2: (1, 0, 0)}
x F OK lines + 100 random
pair 0 11 11
pair 1 11
edges [(0, 1), (0, 2), (1, 2)]
component (0, 1, 2) ell,s,R,W,T,filled 3 3 3 6 9 True
W0,X,s,theta 6 6 3 0
u 0 full cap/shared 2 2 local bad by size [0, 0, 0] weight 1
u 1 full cap/shared 2 2 local bad by size [0, 0, 0] weight 1
u 2 full cap/shared 2 2 local bad by size [0, 0, 0] weight 1
U total/bad 12 0 min(k,u,S,cap,shared) None
N 3

=== HK3 F 101 ===
Brent OK products [6, 11, 14]
blocks OK n,m,ell 3 3 3
y (0, 0, 1) k,rE,dX,rFac 2 2 1 1 geteilt {1: (0, 0, 1), 2: (0, 0, 1)}
y (0, 1, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (0, 1, 0), 1: (0, 1, 0)}
y (1, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 0, 0), 2: (1, 0, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 2 2 1 1 geteilt {1: (0, 0, 1), 2: (0, 0, 1)}
x (0, 1, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (0, 1, 0), 1: (0, 1, 0)}
x (1, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 0, 0), 2: (1, 0, 0)}
x F OK lines + 100 random
pair 0 11 11
pair 1 11
edges [(0, 1), (0, 2), (1, 2)]
component (0, 1, 2) ell,s,R,W,T,filled 3 3 3 6 9 True
W0,X,s,theta 6 6 3 0
u 0 full cap/shared 2 2 local bad by size [0, 0, 0] weight 1
u 1 full cap/shared 2 2 local bad by size [0, 0, 0] weight 1
u 2 full cap/shared 2 2 local bad by size [0, 0, 0] weight 1
U total/bad 12 0 min(k,u,S,cap,shared) None
N 3

=== HK4 F 3 ===
Brent OK products [8, 13, 14, 19]
blocks OK n,m,ell 3 4 4
y (0, 0, 0, 1) k,rE,dX,rFac 2 2 1 1 geteilt {2: (1, 1, 1), 3: (1, 1, 1)}
y (0, 0, 1, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (0, 0, 1), 2: (0, 0, 1)}
y (0, 1, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (0, 1, 0), 1: (0, 1, 0)}
y (1, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 0, 0), 3: (1, 0, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 2 3 1 1 geteilt {1: (0, 0, 1, 0), 2: (0, 0, 1, 0)}
x (0, 1, 0) k,rE,dX,rFac 2 3 1 1 geteilt {0: (0, 1, 0, 0), 1: (0, 1, 0, 0)}
x (0, 1, 1) k,rE,dX,rFac 2 2 2 2 windschiefe Kreuzung {1: (0, 1, 1, 0), 3: (1, 0, 0, 2)}
x (1, 0, 0) k,rE,dX,rFac 2 3 1 1 geteilt {0: (1, 0, 0, 0), 3: (1, 0, 0, 0)}
x (1, 1, 0) k,rE,dX,rFac 2 2 2 2 windschiefe Kreuzung {0: (1, 2, 0, 0), 2: (0, 0, 1, 1)}
x (1, 1, 1) k,rE,dX,rFac 2 3 1 1 geteilt {2: (0, 0, 0, 1), 3: (0, 0, 0, 1)}
x F OK lines + 100 random
pair 0 11 01 11
pair 1 11 01
pair 2 11
edges [(0, 1), (0, 3), (1, 2), (2, 3)]
component (0, 1, 2, 3) ell,s,R,W,T,filled 4 4 4 8 12 True
W0,X,s,theta 8 8 4 0
u 0 full cap/shared 2 2 local bad by size [0, 0, 0, 0] weight 1
u 1 full cap/shared 2 2 local bad by size [0, 0, 0, 0] weight 1
u 2 full cap/shared 2 2 local bad by size [0, 0, 0, 0] weight 1
u 3 full cap/shared 2 2 local bad by size [0, 0, 0, 0] weight 1
U total/bad 32 0 min(k,u,S,cap,shared) None
N 4

=== HK4 F 101 ===
Brent OK products [8, 13, 14, 19]
blocks OK n,m,ell 3 4 4
y (0, 0, 0, 1) k,rE,dX,rFac 2 2 1 1 geteilt {2: (1, 1, 1), 3: (1, 1, 1)}
y (0, 0, 1, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (0, 0, 1), 2: (0, 0, 1)}
y (0, 1, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (0, 1, 0), 1: (0, 1, 0)}
y (1, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 0, 0), 3: (1, 0, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 2 3 1 1 geteilt {1: (0, 0, 1, 0), 2: (0, 0, 1, 0)}
x (0, 1, 0) k,rE,dX,rFac 2 3 1 1 geteilt {0: (0, 1, 0, 0), 1: (0, 1, 0, 0)}
x (0, 1, 1) k,rE,dX,rFac 2 2 2 2 windschiefe Kreuzung {1: (0, 1, 1, 0), 3: (1, 0, 0, 100)}
x (1, 0, 0) k,rE,dX,rFac 2 3 1 1 geteilt {0: (1, 0, 0, 0), 3: (1, 0, 0, 0)}
x (1, 1, 0) k,rE,dX,rFac 2 2 2 2 windschiefe Kreuzung {0: (1, 100, 0, 0), 2: (0, 0, 1, 1)}
x (1, 1, 1) k,rE,dX,rFac 2 3 1 1 geteilt {2: (0, 0, 0, 1), 3: (0, 0, 0, 1)}
x F OK lines + 100 random
pair 0 11 01 11
pair 1 11 01
pair 2 11
edges [(0, 1), (0, 3), (1, 2), (2, 3)]
component (0, 1, 2, 3) ell,s,R,W,T,filled 4 4 4 8 12 True
W0,X,s,theta 8 8 4 0
u 0 full cap/shared 2 2 local bad by size [0, 0, 0, 0] weight 1
u 1 full cap/shared 2 2 local bad by size [0, 0, 0, 0] weight 1
u 2 full cap/shared 2 2 local bad by size [0, 0, 0, 0] weight 1
u 3 full cap/shared 2 2 local bad by size [0, 0, 0, 0] weight 1
U total/bad 32 0 min(k,u,S,cap,shared) None
N 4

=== HK5 F 3 ===
Brent OK products [10, 15, 16, 21, 24]
blocks OK n,m,ell 3 5 5
y (0, 0, 0, 0, 1) k,rE,dX,rFac 2 2 1 1 geteilt {3: (0, 1, 1), 4: (0, 1, 1)}
y (0, 0, 0, 1, 0) k,rE,dX,rFac 2 2 1 1 geteilt {2: (1, 1, 0), 3: (1, 1, 0)}
y (0, 0, 1, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (0, 0, 1), 2: (0, 0, 1)}
y (0, 1, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (0, 1, 0), 1: (0, 1, 0)}
y (1, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 0, 0), 4: (1, 0, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 2 4 1 1 geteilt {1: (0, 0, 1, 0, 0), 2: (0, 0, 1, 0, 0)}
x (0, 1, 0) k,rE,dX,rFac 2 4 1 1 geteilt {0: (0, 1, 0, 0, 0), 1: (0, 1, 0, 0, 0)}
x (0, 1, 1) k,rE,dX,rFac 3 3 2 2 Dreifachpunkt {1: (0, 1, 1, 0, 0), 3: (0, 0, 0, 0, 1), 4: (0, 0, 0, 0, 1)}
x (1, 0, 0) k,rE,dX,rFac 2 4 1 1 geteilt {0: (1, 0, 0, 0, 0), 4: (1, 0, 0, 0, 0)}
x (1, 1, 0) k,rE,dX,rFac 3 3 2 2 Dreifachpunkt {0: (1, 2, 0, 0, 0), 2: (0, 0, 0, 1, 0), 3: (0, 0, 0, 1, 0)}
x (1, 1, 1) k,rE,dX,rFac 2 3 2 2 windschiefe Kreuzung {2: (0, 0, 1, 2, 0), 4: (1, 0, 0, 0, 1)}
x F OK lines + 100 random
pair 0 11 01 01 11
pair 1 11 01 01
pair 2 11 01
pair 3 11
edges [(0, 1), (0, 4), (1, 2), (2, 3), (3, 4)]
component (0, 1, 2, 3, 4) ell,s,R,W,T,filled 5 5 5 10 15 True
W0,X,s,theta 10 10 5 0
u 0 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0] weight 1
u 1 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0] weight 1
u 2 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0] weight 1
u 3 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0] weight 1
u 4 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0] weight 1
U total/bad 80 0 min(k,u,S,cap,shared) None
N 5

=== HK5 F 101 ===
Brent OK products [10, 15, 16, 21, 24]
blocks OK n,m,ell 3 5 5
y (0, 0, 0, 0, 1) k,rE,dX,rFac 2 2 1 1 geteilt {3: (0, 1, 1), 4: (0, 1, 1)}
y (0, 0, 0, 1, 0) k,rE,dX,rFac 2 2 1 1 geteilt {2: (1, 1, 0), 3: (1, 1, 0)}
y (0, 0, 1, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (0, 0, 1), 2: (0, 0, 1)}
y (0, 1, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (0, 1, 0), 1: (0, 1, 0)}
y (1, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 0, 0), 4: (1, 0, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 2 4 1 1 geteilt {1: (0, 0, 1, 0, 0), 2: (0, 0, 1, 0, 0)}
x (0, 1, 0) k,rE,dX,rFac 2 4 1 1 geteilt {0: (0, 1, 0, 0, 0), 1: (0, 1, 0, 0, 0)}
x (0, 1, 1) k,rE,dX,rFac 3 3 2 2 Dreifachpunkt {1: (0, 1, 1, 0, 0), 3: (0, 0, 0, 0, 1), 4: (0, 0, 0, 0, 1)}
x (1, 0, 0) k,rE,dX,rFac 2 4 1 1 geteilt {0: (1, 0, 0, 0, 0), 4: (1, 0, 0, 0, 0)}
x (1, 1, 0) k,rE,dX,rFac 3 3 2 2 Dreifachpunkt {0: (1, 100, 0, 0, 0), 2: (0, 0, 0, 1, 0), 3: (0, 0, 0, 1, 0)}
x (1, 1, 1) k,rE,dX,rFac 2 3 2 2 windschiefe Kreuzung {2: (0, 0, 1, 100, 0), 4: (1, 0, 0, 0, 1)}
x F OK lines + 100 random
pair 0 11 01 01 11
pair 1 11 01 01
pair 2 11 01
pair 3 11
edges [(0, 1), (0, 4), (1, 2), (2, 3), (3, 4)]
component (0, 1, 2, 3, 4) ell,s,R,W,T,filled 5 5 5 10 15 True
W0,X,s,theta 10 10 5 0
u 0 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0] weight 1
u 1 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0] weight 1
u 2 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0] weight 1
u 3 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0] weight 1
u 4 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0] weight 1
U total/bad 80 0 min(k,u,S,cap,shared) None
N 5

=== HK6 F 3 ===
Brent OK products [6, 11, 14, 21, 26, 29]
blocks OK n,m,ell 3 6 6
y (0, 0, 0, 0, 0, 1) k,rE,dX,rFac 2 2 1 1 geteilt {4: (0, 0, 1), 5: (0, 0, 1)}
y (0, 0, 0, 0, 1, 0) k,rE,dX,rFac 2 2 1 1 geteilt {3: (0, 1, 0), 4: (0, 1, 0)}
y (0, 0, 0, 1, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {3: (1, 0, 0), 5: (1, 0, 0)}
y (0, 0, 1, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (0, 0, 1), 2: (0, 0, 1)}
y (0, 1, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (0, 1, 0), 1: (0, 1, 0)}
y (1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 0, 0), 2: (1, 0, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 4 4 2 2 Mehrfachpunkt {1: (0, 0, 1, 0, 0, 0), 2: (0, 0, 1, 0, 0, 0), 4: (0, 0, 0, 0, 0, 1), 5: (0, 0, 0, 0, 0, 1)}
x (0, 1, 0) k,rE,dX,rFac 4 4 2 2 Mehrfachpunkt {0: (0, 1, 0, 0, 0, 0), 1: (0, 1, 0, 0, 0, 0), 3: (0, 0, 0, 0, 1, 0), 4: (0, 0, 0, 0, 1, 0)}
x (0, 1, 1) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 1, 0, 0, 0), 4: (0, 0, 0, 0, 1, 1)}
x (0, 1, 2) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 2, 0, 0, 0), 4: (0, 0, 0, 0, 1, 2)}
x (1, 0, 0) k,rE,dX,rFac 4 4 2 2 Mehrfachpunkt {0: (1, 0, 0, 0, 0, 0), 2: (1, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 0, 0), 5: (0, 0, 0, 1, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 1, 0, 0, 0), 5: (0, 0, 0, 1, 0, 1)}
x (1, 0, 2) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 2, 0, 0, 0), 5: (0, 0, 0, 1, 0, 2)}
x (1, 1, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 2, 0, 0, 0, 0), 3: (0, 0, 0, 1, 2, 0)}
x (1, 2, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 1, 0, 0, 0, 0), 3: (0, 0, 0, 1, 1, 0)}
x F OK lines + 100 random
pair 0 11 11 02 01 01
pair 1 11 01 02 01
pair 2 01 01 02
pair 3 11 11
pair 4 11
edges [(0, 1), (0, 2), (1, 2), (3, 4), (3, 5), (4, 5)]
component (0, 1, 2) ell,s,R,W,T,filled 3 3 3 6 9 True
component (3, 4, 5) ell,s,R,W,T,filled 3 3 3 6 9 True
W0,X,s,theta 12 12 6 0
u 0 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0] weight 1
u 1 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0] weight 1
u 2 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0] weight 1
u 3 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0] weight 1
u 4 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0] weight 1
u 5 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0] weight 1
U total/bad 192 0 min(k,u,S,cap,shared) None
N 6

=== HK6 F 101 ===
Brent OK products [6, 11, 14, 21, 26, 29]
blocks OK n,m,ell 3 6 6
y (0, 0, 0, 0, 0, 1) k,rE,dX,rFac 2 2 1 1 geteilt {4: (0, 0, 1), 5: (0, 0, 1)}
y (0, 0, 0, 0, 1, 0) k,rE,dX,rFac 2 2 1 1 geteilt {3: (0, 1, 0), 4: (0, 1, 0)}
y (0, 0, 0, 1, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {3: (1, 0, 0), 5: (1, 0, 0)}
y (0, 0, 1, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (0, 0, 1), 2: (0, 0, 1)}
y (0, 1, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (0, 1, 0), 1: (0, 1, 0)}
y (1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 0, 0), 2: (1, 0, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 4 4 2 2 Mehrfachpunkt {1: (0, 0, 1, 0, 0, 0), 2: (0, 0, 1, 0, 0, 0), 4: (0, 0, 0, 0, 0, 1), 5: (0, 0, 0, 0, 0, 1)}
x (0, 1, 0) k,rE,dX,rFac 4 4 2 2 Mehrfachpunkt {0: (0, 1, 0, 0, 0, 0), 1: (0, 1, 0, 0, 0, 0), 3: (0, 0, 0, 0, 1, 0), 4: (0, 0, 0, 0, 1, 0)}
x (0, 1, 1) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 1, 0, 0, 0), 4: (0, 0, 0, 0, 1, 1)}
x (0, 1, 2) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 2, 0, 0, 0), 4: (0, 0, 0, 0, 1, 2)}
x (0, 1, 3) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 3, 0, 0, 0), 4: (0, 0, 0, 0, 1, 3)}
x (0, 1, 4) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 4, 0, 0, 0), 4: (0, 0, 0, 0, 1, 4)}
x (0, 1, 5) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 5, 0, 0, 0), 4: (0, 0, 0, 0, 1, 5)}
x (0, 1, 6) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 6, 0, 0, 0), 4: (0, 0, 0, 0, 1, 6)}
x (0, 1, 7) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 7, 0, 0, 0), 4: (0, 0, 0, 0, 1, 7)}
x (0, 1, 8) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 8, 0, 0, 0), 4: (0, 0, 0, 0, 1, 8)}
x (0, 1, 9) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 9, 0, 0, 0), 4: (0, 0, 0, 0, 1, 9)}
x (0, 1, 10) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 10, 0, 0, 0), 4: (0, 0, 0, 0, 1, 10)}
x (0, 1, 11) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 11, 0, 0, 0), 4: (0, 0, 0, 0, 1, 11)}
x (0, 1, 12) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 12, 0, 0, 0), 4: (0, 0, 0, 0, 1, 12)}
x (0, 1, 13) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 13, 0, 0, 0), 4: (0, 0, 0, 0, 1, 13)}
x (0, 1, 14) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 14, 0, 0, 0), 4: (0, 0, 0, 0, 1, 14)}
x (0, 1, 15) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 15, 0, 0, 0), 4: (0, 0, 0, 0, 1, 15)}
x (0, 1, 16) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 16, 0, 0, 0), 4: (0, 0, 0, 0, 1, 16)}
x (0, 1, 17) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 17, 0, 0, 0), 4: (0, 0, 0, 0, 1, 17)}
x (0, 1, 18) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 18, 0, 0, 0), 4: (0, 0, 0, 0, 1, 18)}
x (0, 1, 19) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 19, 0, 0, 0), 4: (0, 0, 0, 0, 1, 19)}
x (0, 1, 20) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 20, 0, 0, 0), 4: (0, 0, 0, 0, 1, 20)}
x (0, 1, 21) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 21, 0, 0, 0), 4: (0, 0, 0, 0, 1, 21)}
x (0, 1, 22) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 22, 0, 0, 0), 4: (0, 0, 0, 0, 1, 22)}
x (0, 1, 23) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 23, 0, 0, 0), 4: (0, 0, 0, 0, 1, 23)}
x (0, 1, 24) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 24, 0, 0, 0), 4: (0, 0, 0, 0, 1, 24)}
x (0, 1, 25) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 25, 0, 0, 0), 4: (0, 0, 0, 0, 1, 25)}
x (0, 1, 26) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 26, 0, 0, 0), 4: (0, 0, 0, 0, 1, 26)}
x (0, 1, 27) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 27, 0, 0, 0), 4: (0, 0, 0, 0, 1, 27)}
x (0, 1, 28) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 28, 0, 0, 0), 4: (0, 0, 0, 0, 1, 28)}
x (0, 1, 29) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 29, 0, 0, 0), 4: (0, 0, 0, 0, 1, 29)}
x (0, 1, 30) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 30, 0, 0, 0), 4: (0, 0, 0, 0, 1, 30)}
x (0, 1, 31) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 31, 0, 0, 0), 4: (0, 0, 0, 0, 1, 31)}
x (0, 1, 32) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 32, 0, 0, 0), 4: (0, 0, 0, 0, 1, 32)}
x (0, 1, 33) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 33, 0, 0, 0), 4: (0, 0, 0, 0, 1, 33)}
x (0, 1, 34) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 34, 0, 0, 0), 4: (0, 0, 0, 0, 1, 34)}
x (0, 1, 35) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 35, 0, 0, 0), 4: (0, 0, 0, 0, 1, 35)}
x (0, 1, 36) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 36, 0, 0, 0), 4: (0, 0, 0, 0, 1, 36)}
x (0, 1, 37) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 37, 0, 0, 0), 4: (0, 0, 0, 0, 1, 37)}
x (0, 1, 38) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 38, 0, 0, 0), 4: (0, 0, 0, 0, 1, 38)}
x (0, 1, 39) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 39, 0, 0, 0), 4: (0, 0, 0, 0, 1, 39)}
x (0, 1, 40) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 40, 0, 0, 0), 4: (0, 0, 0, 0, 1, 40)}
x (0, 1, 41) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 41, 0, 0, 0), 4: (0, 0, 0, 0, 1, 41)}
x (0, 1, 42) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 42, 0, 0, 0), 4: (0, 0, 0, 0, 1, 42)}
x (0, 1, 43) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 43, 0, 0, 0), 4: (0, 0, 0, 0, 1, 43)}
x (0, 1, 44) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 44, 0, 0, 0), 4: (0, 0, 0, 0, 1, 44)}
x (0, 1, 45) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 45, 0, 0, 0), 4: (0, 0, 0, 0, 1, 45)}
x (0, 1, 46) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 46, 0, 0, 0), 4: (0, 0, 0, 0, 1, 46)}
x (0, 1, 47) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 47, 0, 0, 0), 4: (0, 0, 0, 0, 1, 47)}
x (0, 1, 48) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 48, 0, 0, 0), 4: (0, 0, 0, 0, 1, 48)}
x (0, 1, 49) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 49, 0, 0, 0), 4: (0, 0, 0, 0, 1, 49)}
x (0, 1, 50) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 50, 0, 0, 0), 4: (0, 0, 0, 0, 1, 50)}
x (0, 1, 51) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 51, 0, 0, 0), 4: (0, 0, 0, 0, 1, 51)}
x (0, 1, 52) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 52, 0, 0, 0), 4: (0, 0, 0, 0, 1, 52)}
x (0, 1, 53) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 53, 0, 0, 0), 4: (0, 0, 0, 0, 1, 53)}
x (0, 1, 54) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 54, 0, 0, 0), 4: (0, 0, 0, 0, 1, 54)}
x (0, 1, 55) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 55, 0, 0, 0), 4: (0, 0, 0, 0, 1, 55)}
x (0, 1, 56) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 56, 0, 0, 0), 4: (0, 0, 0, 0, 1, 56)}
x (0, 1, 57) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 57, 0, 0, 0), 4: (0, 0, 0, 0, 1, 57)}
x (0, 1, 58) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 58, 0, 0, 0), 4: (0, 0, 0, 0, 1, 58)}
x (0, 1, 59) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 59, 0, 0, 0), 4: (0, 0, 0, 0, 1, 59)}
x (0, 1, 60) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 60, 0, 0, 0), 4: (0, 0, 0, 0, 1, 60)}
x (0, 1, 61) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 61, 0, 0, 0), 4: (0, 0, 0, 0, 1, 61)}
x (0, 1, 62) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 62, 0, 0, 0), 4: (0, 0, 0, 0, 1, 62)}
x (0, 1, 63) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 63, 0, 0, 0), 4: (0, 0, 0, 0, 1, 63)}
x (0, 1, 64) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 64, 0, 0, 0), 4: (0, 0, 0, 0, 1, 64)}
x (0, 1, 65) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 65, 0, 0, 0), 4: (0, 0, 0, 0, 1, 65)}
x (0, 1, 66) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 66, 0, 0, 0), 4: (0, 0, 0, 0, 1, 66)}
x (0, 1, 67) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 67, 0, 0, 0), 4: (0, 0, 0, 0, 1, 67)}
x (0, 1, 68) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 68, 0, 0, 0), 4: (0, 0, 0, 0, 1, 68)}
x (0, 1, 69) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 69, 0, 0, 0), 4: (0, 0, 0, 0, 1, 69)}
x (0, 1, 70) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 70, 0, 0, 0), 4: (0, 0, 0, 0, 1, 70)}
x (0, 1, 71) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 71, 0, 0, 0), 4: (0, 0, 0, 0, 1, 71)}
x (0, 1, 72) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 72, 0, 0, 0), 4: (0, 0, 0, 0, 1, 72)}
x (0, 1, 73) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 73, 0, 0, 0), 4: (0, 0, 0, 0, 1, 73)}
x (0, 1, 74) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 74, 0, 0, 0), 4: (0, 0, 0, 0, 1, 74)}
x (0, 1, 75) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 75, 0, 0, 0), 4: (0, 0, 0, 0, 1, 75)}
x (0, 1, 76) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 76, 0, 0, 0), 4: (0, 0, 0, 0, 1, 76)}
x (0, 1, 77) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 77, 0, 0, 0), 4: (0, 0, 0, 0, 1, 77)}
x (0, 1, 78) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 78, 0, 0, 0), 4: (0, 0, 0, 0, 1, 78)}
x (0, 1, 79) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 79, 0, 0, 0), 4: (0, 0, 0, 0, 1, 79)}
x (0, 1, 80) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 80, 0, 0, 0), 4: (0, 0, 0, 0, 1, 80)}
x (0, 1, 81) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 81, 0, 0, 0), 4: (0, 0, 0, 0, 1, 81)}
x (0, 1, 82) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 82, 0, 0, 0), 4: (0, 0, 0, 0, 1, 82)}
x (0, 1, 83) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 83, 0, 0, 0), 4: (0, 0, 0, 0, 1, 83)}
x (0, 1, 84) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 84, 0, 0, 0), 4: (0, 0, 0, 0, 1, 84)}
x (0, 1, 85) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 85, 0, 0, 0), 4: (0, 0, 0, 0, 1, 85)}
x (0, 1, 86) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 86, 0, 0, 0), 4: (0, 0, 0, 0, 1, 86)}
x (0, 1, 87) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 87, 0, 0, 0), 4: (0, 0, 0, 0, 1, 87)}
x (0, 1, 88) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 88, 0, 0, 0), 4: (0, 0, 0, 0, 1, 88)}
x (0, 1, 89) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 89, 0, 0, 0), 4: (0, 0, 0, 0, 1, 89)}
x (0, 1, 90) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 90, 0, 0, 0), 4: (0, 0, 0, 0, 1, 90)}
x (0, 1, 91) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 91, 0, 0, 0), 4: (0, 0, 0, 0, 1, 91)}
x (0, 1, 92) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 92, 0, 0, 0), 4: (0, 0, 0, 0, 1, 92)}
x (0, 1, 93) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 93, 0, 0, 0), 4: (0, 0, 0, 0, 1, 93)}
x (0, 1, 94) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 94, 0, 0, 0), 4: (0, 0, 0, 0, 1, 94)}
x (0, 1, 95) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 95, 0, 0, 0), 4: (0, 0, 0, 0, 1, 95)}
x (0, 1, 96) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 96, 0, 0, 0), 4: (0, 0, 0, 0, 1, 96)}
x (0, 1, 97) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 97, 0, 0, 0), 4: (0, 0, 0, 0, 1, 97)}
x (0, 1, 98) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 98, 0, 0, 0), 4: (0, 0, 0, 0, 1, 98)}
x (0, 1, 99) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 99, 0, 0, 0), 4: (0, 0, 0, 0, 1, 99)}
x (0, 1, 100) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {1: (0, 1, 100, 0, 0, 0), 4: (0, 0, 0, 0, 1, 100)}
x (1, 0, 0) k,rE,dX,rFac 4 4 2 2 Mehrfachpunkt {0: (1, 0, 0, 0, 0, 0), 2: (1, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 0, 0), 5: (0, 0, 0, 1, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 1, 0, 0, 0), 5: (0, 0, 0, 1, 0, 1)}
x (1, 0, 2) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 2, 0, 0, 0), 5: (0, 0, 0, 1, 0, 2)}
x (1, 0, 3) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 3, 0, 0, 0), 5: (0, 0, 0, 1, 0, 3)}
x (1, 0, 4) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 4, 0, 0, 0), 5: (0, 0, 0, 1, 0, 4)}
x (1, 0, 5) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 5, 0, 0, 0), 5: (0, 0, 0, 1, 0, 5)}
x (1, 0, 6) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 6, 0, 0, 0), 5: (0, 0, 0, 1, 0, 6)}
x (1, 0, 7) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 7, 0, 0, 0), 5: (0, 0, 0, 1, 0, 7)}
x (1, 0, 8) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 8, 0, 0, 0), 5: (0, 0, 0, 1, 0, 8)}
x (1, 0, 9) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 9, 0, 0, 0), 5: (0, 0, 0, 1, 0, 9)}
x (1, 0, 10) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 10, 0, 0, 0), 5: (0, 0, 0, 1, 0, 10)}
x (1, 0, 11) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 11, 0, 0, 0), 5: (0, 0, 0, 1, 0, 11)}
x (1, 0, 12) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 12, 0, 0, 0), 5: (0, 0, 0, 1, 0, 12)}
x (1, 0, 13) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 13, 0, 0, 0), 5: (0, 0, 0, 1, 0, 13)}
x (1, 0, 14) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 14, 0, 0, 0), 5: (0, 0, 0, 1, 0, 14)}
x (1, 0, 15) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 15, 0, 0, 0), 5: (0, 0, 0, 1, 0, 15)}
x (1, 0, 16) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 16, 0, 0, 0), 5: (0, 0, 0, 1, 0, 16)}
x (1, 0, 17) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 17, 0, 0, 0), 5: (0, 0, 0, 1, 0, 17)}
x (1, 0, 18) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 18, 0, 0, 0), 5: (0, 0, 0, 1, 0, 18)}
x (1, 0, 19) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 19, 0, 0, 0), 5: (0, 0, 0, 1, 0, 19)}
x (1, 0, 20) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 20, 0, 0, 0), 5: (0, 0, 0, 1, 0, 20)}
x (1, 0, 21) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 21, 0, 0, 0), 5: (0, 0, 0, 1, 0, 21)}
x (1, 0, 22) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 22, 0, 0, 0), 5: (0, 0, 0, 1, 0, 22)}
x (1, 0, 23) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 23, 0, 0, 0), 5: (0, 0, 0, 1, 0, 23)}
x (1, 0, 24) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 24, 0, 0, 0), 5: (0, 0, 0, 1, 0, 24)}
x (1, 0, 25) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 25, 0, 0, 0), 5: (0, 0, 0, 1, 0, 25)}
x (1, 0, 26) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 26, 0, 0, 0), 5: (0, 0, 0, 1, 0, 26)}
x (1, 0, 27) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 27, 0, 0, 0), 5: (0, 0, 0, 1, 0, 27)}
x (1, 0, 28) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 28, 0, 0, 0), 5: (0, 0, 0, 1, 0, 28)}
x (1, 0, 29) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 29, 0, 0, 0), 5: (0, 0, 0, 1, 0, 29)}
x (1, 0, 30) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 30, 0, 0, 0), 5: (0, 0, 0, 1, 0, 30)}
x (1, 0, 31) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 31, 0, 0, 0), 5: (0, 0, 0, 1, 0, 31)}
x (1, 0, 32) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 32, 0, 0, 0), 5: (0, 0, 0, 1, 0, 32)}
x (1, 0, 33) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 33, 0, 0, 0), 5: (0, 0, 0, 1, 0, 33)}
x (1, 0, 34) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 34, 0, 0, 0), 5: (0, 0, 0, 1, 0, 34)}
x (1, 0, 35) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 35, 0, 0, 0), 5: (0, 0, 0, 1, 0, 35)}
x (1, 0, 36) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 36, 0, 0, 0), 5: (0, 0, 0, 1, 0, 36)}
x (1, 0, 37) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 37, 0, 0, 0), 5: (0, 0, 0, 1, 0, 37)}
x (1, 0, 38) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 38, 0, 0, 0), 5: (0, 0, 0, 1, 0, 38)}
x (1, 0, 39) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 39, 0, 0, 0), 5: (0, 0, 0, 1, 0, 39)}
x (1, 0, 40) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 40, 0, 0, 0), 5: (0, 0, 0, 1, 0, 40)}
x (1, 0, 41) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 41, 0, 0, 0), 5: (0, 0, 0, 1, 0, 41)}
x (1, 0, 42) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 42, 0, 0, 0), 5: (0, 0, 0, 1, 0, 42)}
x (1, 0, 43) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 43, 0, 0, 0), 5: (0, 0, 0, 1, 0, 43)}
x (1, 0, 44) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 44, 0, 0, 0), 5: (0, 0, 0, 1, 0, 44)}
x (1, 0, 45) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 45, 0, 0, 0), 5: (0, 0, 0, 1, 0, 45)}
x (1, 0, 46) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 46, 0, 0, 0), 5: (0, 0, 0, 1, 0, 46)}
x (1, 0, 47) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 47, 0, 0, 0), 5: (0, 0, 0, 1, 0, 47)}
x (1, 0, 48) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 48, 0, 0, 0), 5: (0, 0, 0, 1, 0, 48)}
x (1, 0, 49) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 49, 0, 0, 0), 5: (0, 0, 0, 1, 0, 49)}
x (1, 0, 50) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 50, 0, 0, 0), 5: (0, 0, 0, 1, 0, 50)}
x (1, 0, 51) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 51, 0, 0, 0), 5: (0, 0, 0, 1, 0, 51)}
x (1, 0, 52) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 52, 0, 0, 0), 5: (0, 0, 0, 1, 0, 52)}
x (1, 0, 53) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 53, 0, 0, 0), 5: (0, 0, 0, 1, 0, 53)}
x (1, 0, 54) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 54, 0, 0, 0), 5: (0, 0, 0, 1, 0, 54)}
x (1, 0, 55) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 55, 0, 0, 0), 5: (0, 0, 0, 1, 0, 55)}
x (1, 0, 56) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 56, 0, 0, 0), 5: (0, 0, 0, 1, 0, 56)}
x (1, 0, 57) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 57, 0, 0, 0), 5: (0, 0, 0, 1, 0, 57)}
x (1, 0, 58) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 58, 0, 0, 0), 5: (0, 0, 0, 1, 0, 58)}
x (1, 0, 59) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 59, 0, 0, 0), 5: (0, 0, 0, 1, 0, 59)}
x (1, 0, 60) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 60, 0, 0, 0), 5: (0, 0, 0, 1, 0, 60)}
x (1, 0, 61) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 61, 0, 0, 0), 5: (0, 0, 0, 1, 0, 61)}
x (1, 0, 62) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 62, 0, 0, 0), 5: (0, 0, 0, 1, 0, 62)}
x (1, 0, 63) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 63, 0, 0, 0), 5: (0, 0, 0, 1, 0, 63)}
x (1, 0, 64) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 64, 0, 0, 0), 5: (0, 0, 0, 1, 0, 64)}
x (1, 0, 65) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 65, 0, 0, 0), 5: (0, 0, 0, 1, 0, 65)}
x (1, 0, 66) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 66, 0, 0, 0), 5: (0, 0, 0, 1, 0, 66)}
x (1, 0, 67) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 67, 0, 0, 0), 5: (0, 0, 0, 1, 0, 67)}
x (1, 0, 68) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 68, 0, 0, 0), 5: (0, 0, 0, 1, 0, 68)}
x (1, 0, 69) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 69, 0, 0, 0), 5: (0, 0, 0, 1, 0, 69)}
x (1, 0, 70) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 70, 0, 0, 0), 5: (0, 0, 0, 1, 0, 70)}
x (1, 0, 71) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 71, 0, 0, 0), 5: (0, 0, 0, 1, 0, 71)}
x (1, 0, 72) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 72, 0, 0, 0), 5: (0, 0, 0, 1, 0, 72)}
x (1, 0, 73) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 73, 0, 0, 0), 5: (0, 0, 0, 1, 0, 73)}
x (1, 0, 74) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 74, 0, 0, 0), 5: (0, 0, 0, 1, 0, 74)}
x (1, 0, 75) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 75, 0, 0, 0), 5: (0, 0, 0, 1, 0, 75)}
x (1, 0, 76) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 76, 0, 0, 0), 5: (0, 0, 0, 1, 0, 76)}
x (1, 0, 77) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 77, 0, 0, 0), 5: (0, 0, 0, 1, 0, 77)}
x (1, 0, 78) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 78, 0, 0, 0), 5: (0, 0, 0, 1, 0, 78)}
x (1, 0, 79) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 79, 0, 0, 0), 5: (0, 0, 0, 1, 0, 79)}
x (1, 0, 80) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 80, 0, 0, 0), 5: (0, 0, 0, 1, 0, 80)}
x (1, 0, 81) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 81, 0, 0, 0), 5: (0, 0, 0, 1, 0, 81)}
x (1, 0, 82) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 82, 0, 0, 0), 5: (0, 0, 0, 1, 0, 82)}
x (1, 0, 83) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 83, 0, 0, 0), 5: (0, 0, 0, 1, 0, 83)}
x (1, 0, 84) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 84, 0, 0, 0), 5: (0, 0, 0, 1, 0, 84)}
x (1, 0, 85) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 85, 0, 0, 0), 5: (0, 0, 0, 1, 0, 85)}
x (1, 0, 86) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 86, 0, 0, 0), 5: (0, 0, 0, 1, 0, 86)}
x (1, 0, 87) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 87, 0, 0, 0), 5: (0, 0, 0, 1, 0, 87)}
x (1, 0, 88) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 88, 0, 0, 0), 5: (0, 0, 0, 1, 0, 88)}
x (1, 0, 89) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 89, 0, 0, 0), 5: (0, 0, 0, 1, 0, 89)}
x (1, 0, 90) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 90, 0, 0, 0), 5: (0, 0, 0, 1, 0, 90)}
x (1, 0, 91) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 91, 0, 0, 0), 5: (0, 0, 0, 1, 0, 91)}
x (1, 0, 92) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 92, 0, 0, 0), 5: (0, 0, 0, 1, 0, 92)}
x (1, 0, 93) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 93, 0, 0, 0), 5: (0, 0, 0, 1, 0, 93)}
x (1, 0, 94) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 94, 0, 0, 0), 5: (0, 0, 0, 1, 0, 94)}
x (1, 0, 95) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 95, 0, 0, 0), 5: (0, 0, 0, 1, 0, 95)}
x (1, 0, 96) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 96, 0, 0, 0), 5: (0, 0, 0, 1, 0, 96)}
x (1, 0, 97) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 97, 0, 0, 0), 5: (0, 0, 0, 1, 0, 97)}
x (1, 0, 98) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 98, 0, 0, 0), 5: (0, 0, 0, 1, 0, 98)}
x (1, 0, 99) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 99, 0, 0, 0), 5: (0, 0, 0, 1, 0, 99)}
x (1, 0, 100) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {2: (1, 0, 100, 0, 0, 0), 5: (0, 0, 0, 1, 0, 100)}
x (1, 1, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 100, 0, 0, 0, 0), 3: (0, 0, 0, 1, 100, 0)}
x (1, 2, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 99, 0, 0, 0, 0), 3: (0, 0, 0, 1, 99, 0)}
x (1, 3, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 98, 0, 0, 0, 0), 3: (0, 0, 0, 1, 98, 0)}
x (1, 4, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 97, 0, 0, 0, 0), 3: (0, 0, 0, 1, 97, 0)}
x (1, 5, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 96, 0, 0, 0, 0), 3: (0, 0, 0, 1, 96, 0)}
x (1, 6, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 95, 0, 0, 0, 0), 3: (0, 0, 0, 1, 95, 0)}
x (1, 7, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 94, 0, 0, 0, 0), 3: (0, 0, 0, 1, 94, 0)}
x (1, 8, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 93, 0, 0, 0, 0), 3: (0, 0, 0, 1, 93, 0)}
x (1, 9, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 92, 0, 0, 0, 0), 3: (0, 0, 0, 1, 92, 0)}
x (1, 10, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 91, 0, 0, 0, 0), 3: (0, 0, 0, 1, 91, 0)}
x (1, 11, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 90, 0, 0, 0, 0), 3: (0, 0, 0, 1, 90, 0)}
x (1, 12, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 89, 0, 0, 0, 0), 3: (0, 0, 0, 1, 89, 0)}
x (1, 13, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 88, 0, 0, 0, 0), 3: (0, 0, 0, 1, 88, 0)}
x (1, 14, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 87, 0, 0, 0, 0), 3: (0, 0, 0, 1, 87, 0)}
x (1, 15, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 86, 0, 0, 0, 0), 3: (0, 0, 0, 1, 86, 0)}
x (1, 16, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 85, 0, 0, 0, 0), 3: (0, 0, 0, 1, 85, 0)}
x (1, 17, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 84, 0, 0, 0, 0), 3: (0, 0, 0, 1, 84, 0)}
x (1, 18, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 83, 0, 0, 0, 0), 3: (0, 0, 0, 1, 83, 0)}
x (1, 19, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 82, 0, 0, 0, 0), 3: (0, 0, 0, 1, 82, 0)}
x (1, 20, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 81, 0, 0, 0, 0), 3: (0, 0, 0, 1, 81, 0)}
x (1, 21, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 80, 0, 0, 0, 0), 3: (0, 0, 0, 1, 80, 0)}
x (1, 22, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 79, 0, 0, 0, 0), 3: (0, 0, 0, 1, 79, 0)}
x (1, 23, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 78, 0, 0, 0, 0), 3: (0, 0, 0, 1, 78, 0)}
x (1, 24, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 77, 0, 0, 0, 0), 3: (0, 0, 0, 1, 77, 0)}
x (1, 25, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 76, 0, 0, 0, 0), 3: (0, 0, 0, 1, 76, 0)}
x (1, 26, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 75, 0, 0, 0, 0), 3: (0, 0, 0, 1, 75, 0)}
x (1, 27, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 74, 0, 0, 0, 0), 3: (0, 0, 0, 1, 74, 0)}
x (1, 28, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 73, 0, 0, 0, 0), 3: (0, 0, 0, 1, 73, 0)}
x (1, 29, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 72, 0, 0, 0, 0), 3: (0, 0, 0, 1, 72, 0)}
x (1, 30, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 71, 0, 0, 0, 0), 3: (0, 0, 0, 1, 71, 0)}
x (1, 31, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 70, 0, 0, 0, 0), 3: (0, 0, 0, 1, 70, 0)}
x (1, 32, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 69, 0, 0, 0, 0), 3: (0, 0, 0, 1, 69, 0)}
x (1, 33, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 68, 0, 0, 0, 0), 3: (0, 0, 0, 1, 68, 0)}
x (1, 34, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 67, 0, 0, 0, 0), 3: (0, 0, 0, 1, 67, 0)}
x (1, 35, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 66, 0, 0, 0, 0), 3: (0, 0, 0, 1, 66, 0)}
x (1, 36, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 65, 0, 0, 0, 0), 3: (0, 0, 0, 1, 65, 0)}
x (1, 37, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 64, 0, 0, 0, 0), 3: (0, 0, 0, 1, 64, 0)}
x (1, 38, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 63, 0, 0, 0, 0), 3: (0, 0, 0, 1, 63, 0)}
x (1, 39, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 62, 0, 0, 0, 0), 3: (0, 0, 0, 1, 62, 0)}
x (1, 40, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 61, 0, 0, 0, 0), 3: (0, 0, 0, 1, 61, 0)}
x (1, 41, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 60, 0, 0, 0, 0), 3: (0, 0, 0, 1, 60, 0)}
x (1, 42, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 59, 0, 0, 0, 0), 3: (0, 0, 0, 1, 59, 0)}
x (1, 43, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 58, 0, 0, 0, 0), 3: (0, 0, 0, 1, 58, 0)}
x (1, 44, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 57, 0, 0, 0, 0), 3: (0, 0, 0, 1, 57, 0)}
x (1, 45, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 56, 0, 0, 0, 0), 3: (0, 0, 0, 1, 56, 0)}
x (1, 46, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 55, 0, 0, 0, 0), 3: (0, 0, 0, 1, 55, 0)}
x (1, 47, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 54, 0, 0, 0, 0), 3: (0, 0, 0, 1, 54, 0)}
x (1, 48, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 53, 0, 0, 0, 0), 3: (0, 0, 0, 1, 53, 0)}
x (1, 49, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 52, 0, 0, 0, 0), 3: (0, 0, 0, 1, 52, 0)}
x (1, 50, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 51, 0, 0, 0, 0), 3: (0, 0, 0, 1, 51, 0)}
x (1, 51, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 50, 0, 0, 0, 0), 3: (0, 0, 0, 1, 50, 0)}
x (1, 52, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 49, 0, 0, 0, 0), 3: (0, 0, 0, 1, 49, 0)}
x (1, 53, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 48, 0, 0, 0, 0), 3: (0, 0, 0, 1, 48, 0)}
x (1, 54, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 47, 0, 0, 0, 0), 3: (0, 0, 0, 1, 47, 0)}
x (1, 55, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 46, 0, 0, 0, 0), 3: (0, 0, 0, 1, 46, 0)}
x (1, 56, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 45, 0, 0, 0, 0), 3: (0, 0, 0, 1, 45, 0)}
x (1, 57, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 44, 0, 0, 0, 0), 3: (0, 0, 0, 1, 44, 0)}
x (1, 58, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 43, 0, 0, 0, 0), 3: (0, 0, 0, 1, 43, 0)}
x (1, 59, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 42, 0, 0, 0, 0), 3: (0, 0, 0, 1, 42, 0)}
x (1, 60, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 41, 0, 0, 0, 0), 3: (0, 0, 0, 1, 41, 0)}
x (1, 61, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 40, 0, 0, 0, 0), 3: (0, 0, 0, 1, 40, 0)}
x (1, 62, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 39, 0, 0, 0, 0), 3: (0, 0, 0, 1, 39, 0)}
x (1, 63, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 38, 0, 0, 0, 0), 3: (0, 0, 0, 1, 38, 0)}
x (1, 64, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 37, 0, 0, 0, 0), 3: (0, 0, 0, 1, 37, 0)}
x (1, 65, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 36, 0, 0, 0, 0), 3: (0, 0, 0, 1, 36, 0)}
x (1, 66, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 35, 0, 0, 0, 0), 3: (0, 0, 0, 1, 35, 0)}
x (1, 67, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 34, 0, 0, 0, 0), 3: (0, 0, 0, 1, 34, 0)}
x (1, 68, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 33, 0, 0, 0, 0), 3: (0, 0, 0, 1, 33, 0)}
x (1, 69, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 32, 0, 0, 0, 0), 3: (0, 0, 0, 1, 32, 0)}
x (1, 70, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 31, 0, 0, 0, 0), 3: (0, 0, 0, 1, 31, 0)}
x (1, 71, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 30, 0, 0, 0, 0), 3: (0, 0, 0, 1, 30, 0)}
x (1, 72, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 29, 0, 0, 0, 0), 3: (0, 0, 0, 1, 29, 0)}
x (1, 73, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 28, 0, 0, 0, 0), 3: (0, 0, 0, 1, 28, 0)}
x (1, 74, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 27, 0, 0, 0, 0), 3: (0, 0, 0, 1, 27, 0)}
x (1, 75, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 26, 0, 0, 0, 0), 3: (0, 0, 0, 1, 26, 0)}
x (1, 76, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 25, 0, 0, 0, 0), 3: (0, 0, 0, 1, 25, 0)}
x (1, 77, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 24, 0, 0, 0, 0), 3: (0, 0, 0, 1, 24, 0)}
x (1, 78, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 23, 0, 0, 0, 0), 3: (0, 0, 0, 1, 23, 0)}
x (1, 79, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 22, 0, 0, 0, 0), 3: (0, 0, 0, 1, 22, 0)}
x (1, 80, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 21, 0, 0, 0, 0), 3: (0, 0, 0, 1, 21, 0)}
x (1, 81, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 20, 0, 0, 0, 0), 3: (0, 0, 0, 1, 20, 0)}
x (1, 82, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 19, 0, 0, 0, 0), 3: (0, 0, 0, 1, 19, 0)}
x (1, 83, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 18, 0, 0, 0, 0), 3: (0, 0, 0, 1, 18, 0)}
x (1, 84, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 17, 0, 0, 0, 0), 3: (0, 0, 0, 1, 17, 0)}
x (1, 85, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 16, 0, 0, 0, 0), 3: (0, 0, 0, 1, 16, 0)}
x (1, 86, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 15, 0, 0, 0, 0), 3: (0, 0, 0, 1, 15, 0)}
x (1, 87, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 14, 0, 0, 0, 0), 3: (0, 0, 0, 1, 14, 0)}
x (1, 88, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 13, 0, 0, 0, 0), 3: (0, 0, 0, 1, 13, 0)}
x (1, 89, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 12, 0, 0, 0, 0), 3: (0, 0, 0, 1, 12, 0)}
x (1, 90, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 11, 0, 0, 0, 0), 3: (0, 0, 0, 1, 11, 0)}
x (1, 91, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 10, 0, 0, 0, 0), 3: (0, 0, 0, 1, 10, 0)}
x (1, 92, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 9, 0, 0, 0, 0), 3: (0, 0, 0, 1, 9, 0)}
x (1, 93, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 8, 0, 0, 0, 0), 3: (0, 0, 0, 1, 8, 0)}
x (1, 94, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 7, 0, 0, 0, 0), 3: (0, 0, 0, 1, 7, 0)}
x (1, 95, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 6, 0, 0, 0, 0), 3: (0, 0, 0, 1, 6, 0)}
x (1, 96, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 5, 0, 0, 0, 0), 3: (0, 0, 0, 1, 5, 0)}
x (1, 97, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 4, 0, 0, 0, 0), 3: (0, 0, 0, 1, 4, 0)}
x (1, 98, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 3, 0, 0, 0, 0), 3: (0, 0, 0, 1, 3, 0)}
x (1, 99, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 2, 0, 0, 0, 0), 3: (0, 0, 0, 1, 2, 0)}
x (1, 100, 0) k,rE,dX,rFac 2 4 2 2 windschiefe Kreuzung {0: (1, 1, 0, 0, 0, 0), 3: (0, 0, 0, 1, 1, 0)}
x F OK lines + 100 random
pair 0 11 11 02 01 01
pair 1 11 01 02 01
pair 2 01 01 02
pair 3 11 11
pair 4 11
edges [(0, 1), (0, 2), (1, 2), (3, 4), (3, 5), (4, 5)]
component (0, 1, 2) ell,s,R,W,T,filled 3 3 3 6 9 True
component (3, 4, 5) ell,s,R,W,T,filled 3 3 3 6 9 True
W0,X,s,theta 12 12 6 0
u 0 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0] weight 1
u 1 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0] weight 1
u 2 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0] weight 1
u 3 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0] weight 1
u 4 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0] weight 1
u 5 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0] weight 1
U total/bad 192 0 min(k,u,S,cap,shared) None
N 6

=== HK7 F 3 ===
Brent OK products [15, 18, 21, 24, 27, 30, 33]
blocks OK n,m,ell 3 7 7
y (0, 0, 0, 0, 0, 0, 1) k,rE,dX,rFac 2 2 1 1 geteilt {5: (0, 0, 1), 6: (0, 0, 1)}
y (0, 0, 0, 0, 0, 1, 0) k,rE,dX,rFac 2 2 1 1 geteilt {4: (1, 1, 1), 5: (1, 1, 1)}
y (0, 0, 0, 0, 1, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {3: (0, 1, 1), 4: (0, 1, 1)}
y (0, 0, 0, 1, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {2: (1, 1, 0), 3: (1, 1, 0)}
y (0, 0, 1, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (0, 0, 1), 2: (0, 0, 1)}
y (0, 1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (0, 1, 0), 1: (0, 1, 0)}
y (1, 0, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 0, 0), 6: (1, 0, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 4 5 2 2 Mehrfachpunkt {1: (0, 0, 1, 0, 0, 0, 0), 2: (0, 0, 1, 0, 0, 0, 0), 5: (0, 0, 0, 0, 0, 0, 1), 6: (0, 0, 0, 0, 0, 0, 1)}
x (0, 1, 0) k,rE,dX,rFac 2 6 1 1 geteilt {0: (0, 1, 0, 0, 0, 0, 0), 1: (0, 1, 0, 0, 0, 0, 0)}
x (0, 1, 1) k,rE,dX,rFac 3 5 2 2 Dreifachpunkt {1: (0, 1, 1, 0, 0, 0, 0), 3: (0, 0, 0, 0, 1, 0, 0), 4: (0, 0, 0, 0, 1, 0, 0)}
x (1, 0, 0) k,rE,dX,rFac 3 5 2 2 Dreifachpunkt {0: (1, 0, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 2, 0), 6: (1, 0, 0, 0, 0, 0, 0)}
x (1, 0, 2) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {3: (0, 0, 0, 1, 2, 0, 0), 6: (1, 0, 0, 0, 0, 0, 2)}
x (1, 1, 0) k,rE,dX,rFac 4 4 3 3 Mehrfachpunkt {0: (1, 1, 0, 0, 0, 0, 0), 2: (0, 0, 0, 1, 0, 0, 0), 3: (0, 0, 0, 1, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 2)}
x (1, 1, 1) k,rE,dX,rFac 3 5 2 2 Dreifachpunkt {2: (0, 0, 1, 1, 0, 0, 0), 4: (0, 0, 0, 0, 0, 1, 0), 5: (0, 0, 0, 0, 0, 1, 0)}
x (1, 1, 2) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 2, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 1)}
x F OK lines + 100 random
pair 0 11 01 01 01 01 11
pair 1 11 01 01 01 01
pair 2 11 01 02 01
pair 3 11 01 01
pair 4 11 01
pair 5 11
edges [(0, 1), (0, 6), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6)]
component (0, 1, 2, 3, 4, 5, 6) ell,s,R,W,T,filled 7 7 7 14 21 True
W0,X,s,theta 14 14 7 0
u 0 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0, 0] weight 1
u 1 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0, 0] weight 1
u 2 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0, 0] weight 1
u 3 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0, 0] weight 1
u 4 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0, 0] weight 1
u 5 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0, 0] weight 1
u 6 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0, 0] weight 1
U total/bad 448 0 min(k,u,S,cap,shared) None
N 7

=== HK7 F 101 ===
Brent OK products [15, 18, 21, 24, 27, 30, 33]
blocks OK n,m,ell 3 7 7
y (0, 0, 0, 0, 0, 0, 1) k,rE,dX,rFac 2 2 1 1 geteilt {5: (0, 0, 1), 6: (0, 0, 1)}
y (0, 0, 0, 0, 0, 1, 0) k,rE,dX,rFac 2 2 1 1 geteilt {4: (1, 1, 1), 5: (1, 1, 1)}
y (0, 0, 0, 0, 1, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {3: (0, 1, 1), 4: (0, 1, 1)}
y (0, 0, 0, 1, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {2: (1, 1, 0), 3: (1, 1, 0)}
y (0, 0, 1, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (0, 0, 1), 2: (0, 0, 1)}
y (0, 1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (0, 1, 0), 1: (0, 1, 0)}
y (1, 0, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 0, 0), 6: (1, 0, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 4 5 2 2 Mehrfachpunkt {1: (0, 0, 1, 0, 0, 0, 0), 2: (0, 0, 1, 0, 0, 0, 0), 5: (0, 0, 0, 0, 0, 0, 1), 6: (0, 0, 0, 0, 0, 0, 1)}
x (0, 1, 0) k,rE,dX,rFac 2 6 1 1 geteilt {0: (0, 1, 0, 0, 0, 0, 0), 1: (0, 1, 0, 0, 0, 0, 0)}
x (0, 1, 1) k,rE,dX,rFac 3 5 2 2 Dreifachpunkt {1: (0, 1, 1, 0, 0, 0, 0), 3: (0, 0, 0, 0, 1, 0, 0), 4: (0, 0, 0, 0, 1, 0, 0)}
x (1, 0, 0) k,rE,dX,rFac 3 5 2 2 Dreifachpunkt {0: (1, 0, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 100, 0), 6: (1, 0, 0, 0, 0, 0, 0)}
x (1, 0, 100) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {3: (0, 0, 0, 1, 100, 0, 0), 6: (1, 0, 0, 0, 0, 0, 100)}
x (1, 1, 0) k,rE,dX,rFac 4 4 3 3 Mehrfachpunkt {0: (1, 1, 0, 0, 0, 0, 0), 2: (0, 0, 0, 1, 0, 0, 0), 3: (0, 0, 0, 1, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 100)}
x (1, 1, 1) k,rE,dX,rFac 3 5 2 2 Dreifachpunkt {2: (0, 0, 1, 1, 0, 0, 0), 4: (0, 0, 0, 0, 0, 1, 0), 5: (0, 0, 0, 0, 0, 1, 0)}
x (1, 1, 2) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 51, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 1)}
x (1, 1, 3) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 34, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 2)}
x (1, 1, 4) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 76, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 3)}
x (1, 1, 5) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 81, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 4)}
x (1, 1, 6) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 17, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 5)}
x (1, 1, 7) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 29, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 6)}
x (1, 1, 8) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 38, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 7)}
x (1, 1, 9) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 45, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 8)}
x (1, 1, 10) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 91, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 9)}
x (1, 1, 11) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 46, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 10)}
x (1, 1, 12) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 59, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 11)}
x (1, 1, 13) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 70, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 12)}
x (1, 1, 14) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 65, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 13)}
x (1, 1, 15) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 27, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 14)}
x (1, 1, 16) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 19, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 15)}
x (1, 1, 17) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 6, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 16)}
x (1, 1, 18) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 73, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 17)}
x (1, 1, 19) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 16, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 18)}
x (1, 1, 20) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 96, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 19)}
x (1, 1, 21) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 77, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 20)}
x (1, 1, 22) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 23, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 21)}
x (1, 1, 23) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 22, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 22)}
x (1, 1, 24) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 80, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 23)}
x (1, 1, 25) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 97, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 24)}
x (1, 1, 26) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 35, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 25)}
x (1, 1, 27) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 15, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 26)}
x (1, 1, 28) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 83, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 27)}
x (1, 1, 29) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 7, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 28)}
x (1, 1, 30) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 64, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 29)}
x (1, 1, 31) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 88, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 30)}
x (1, 1, 32) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 60, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 31)}
x (1, 1, 33) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 49, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 32)}
x (1, 1, 34) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 3, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 33)}
x (1, 1, 35) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 26, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 34)}
x (1, 1, 36) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 87, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 35)}
x (1, 1, 37) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 71, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 36)}
x (1, 1, 38) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 8, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 37)}
x (1, 1, 39) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 57, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 38)}
x (1, 1, 40) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 48, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 39)}
x (1, 1, 41) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 69, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 40)}
x (1, 1, 42) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 89, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 41)}
x (1, 1, 43) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 47, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 42)}
x (1, 1, 44) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 62, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 43)}
x (1, 1, 45) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 9, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 44)}
x (1, 1, 46) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 11, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 45)}
x (1, 1, 47) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 43, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 46)}
x (1, 1, 48) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 40, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 47)}
x (1, 1, 49) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 33, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 48)}
x (1, 1, 50) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 99, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 49)}
x (1, 1, 51) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 2, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 50)}
x (1, 1, 52) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 68, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 51)}
x (1, 1, 53) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 61, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 52)}
x (1, 1, 54) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 58, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 53)}
x (1, 1, 55) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 90, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 54)}
x (1, 1, 56) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 92, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 55)}
x (1, 1, 57) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 39, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 56)}
x (1, 1, 58) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 54, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 57)}
x (1, 1, 59) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 12, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 58)}
x (1, 1, 60) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 32, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 59)}
x (1, 1, 61) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 53, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 60)}
x (1, 1, 62) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 44, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 61)}
x (1, 1, 63) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 93, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 62)}
x (1, 1, 64) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 30, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 63)}
x (1, 1, 65) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 14, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 64)}
x (1, 1, 66) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 75, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 65)}
x (1, 1, 67) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 98, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 66)}
x (1, 1, 68) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 52, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 67)}
x (1, 1, 69) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 41, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 68)}
x (1, 1, 70) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 13, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 69)}
x (1, 1, 71) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 37, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 70)}
x (1, 1, 72) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 94, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 71)}
x (1, 1, 73) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 18, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 72)}
x (1, 1, 74) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 86, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 73)}
x (1, 1, 75) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 66, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 74)}
x (1, 1, 76) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 4, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 75)}
x (1, 1, 77) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 21, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 76)}
x (1, 1, 78) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 79, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 77)}
x (1, 1, 79) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 78, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 78)}
x (1, 1, 80) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 24, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 79)}
x (1, 1, 81) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 5, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 80)}
x (1, 1, 82) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 85, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 81)}
x (1, 1, 83) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 28, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 82)}
x (1, 1, 84) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 95, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 83)}
x (1, 1, 85) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 82, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 84)}
x (1, 1, 86) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 74, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 85)}
x (1, 1, 87) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 36, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 86)}
x (1, 1, 88) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 31, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 87)}
x (1, 1, 89) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 42, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 88)}
x (1, 1, 90) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 55, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 89)}
x (1, 1, 91) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 10, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 90)}
x (1, 1, 92) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 56, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 91)}
x (1, 1, 93) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 63, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 92)}
x (1, 1, 94) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 72, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 93)}
x (1, 1, 95) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 84, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 94)}
x (1, 1, 96) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 20, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 95)}
x (1, 1, 97) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 25, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 96)}
x (1, 1, 98) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 67, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 97)}
x (1, 1, 99) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 50, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 98)}
x (1, 1, 100) k,rE,dX,rFac 2 5 2 2 windschiefe Kreuzung {2: (0, 0, 1, 100, 0, 0, 0), 5: (0, 0, 0, 0, 0, 1, 99)}
x F OK lines + 100 random
pair 0 11 01 01 01 01 11
pair 1 11 01 01 01 01
pair 2 11 01 02 01
pair 3 11 01 01
pair 4 11 01
pair 5 11
edges [(0, 1), (0, 6), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6)]
component (0, 1, 2, 3, 4, 5, 6) ell,s,R,W,T,filled 7 7 7 14 21 True
W0,X,s,theta 14 14 7 0
u 0 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0, 0] weight 1
u 1 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0, 0] weight 1
u 2 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0, 0] weight 1
u 3 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0, 0] weight 1
u 4 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0, 0] weight 1
u 5 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0, 0] weight 1
u 6 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0, 0] weight 1
U total/bad 448 0 min(k,u,S,cap,shared) None
N 7

=== HK8 F 3 ===
Brent OK products [16, 21, 22, 27, 28, 33, 34, 39]
blocks OK n,m,ell 3 8 8
y (0, 0, 0, 0, 0, 0, 0, 1) k,rE,dX,rFac 2 2 1 1 geteilt {6: (1, 0, 1), 7: (1, 0, 1)}
y (0, 0, 0, 0, 0, 0, 1, 0) k,rE,dX,rFac 2 2 1 1 geteilt {5: (1, 1, 0), 6: (1, 1, 0)}
y (0, 0, 0, 0, 0, 1, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {4: (0, 0, 1), 5: (0, 0, 1)}
y (0, 0, 0, 0, 1, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {3: (0, 1, 0), 4: (0, 1, 0)}
y (0, 0, 0, 1, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {2: (1, 0, 0), 3: (1, 0, 0)}
y (0, 0, 1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (0, 0, 1), 2: (0, 0, 1)}
y (0, 1, 0, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (0, 1, 0), 1: (0, 1, 0)}
y (1, 0, 0, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 0, 0), 7: (1, 0, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 5 5 3 3 Mehrfachpunkt {1: (0, 0, 1, 0, 0, 0, 0, 0), 2: (0, 0, 1, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 0, 1, 0, 0), 5: (0, 0, 0, 0, 0, 1, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 2)}
x (0, 1, 0) k,rE,dX,rFac 4 6 2 2 Mehrfachpunkt {0: (0, 1, 0, 0, 0, 0, 0, 0), 1: (0, 1, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 0, 1, 0, 0, 0), 4: (0, 0, 0, 0, 1, 0, 0, 0)}
x (0, 1, 1) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 1, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 2, 0, 0)}
x (0, 1, 2) k,rE,dX,rFac 3 5 3 3 Dreifachpunkt {1: (0, 1, 2, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 1, 0, 0), 6: (0, 0, 0, 0, 0, 0, 1, 1)}
x (1, 0, 0) k,rE,dX,rFac 4 6 2 2 Mehrfachpunkt {0: (1, 0, 0, 0, 0, 0, 0, 0), 2: (0, 0, 0, 1, 0, 0, 0, 0), 3: (0, 0, 0, 1, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 3 6 2 2 Dreifachpunkt {2: (0, 0, 1, 2, 0, 0, 0, 0), 6: (0, 0, 0, 0, 0, 0, 0, 1), 7: (0, 0, 0, 0, 0, 0, 0, 1)}
x (1, 0, 2) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 1, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 1)}
x (1, 1, 0) k,rE,dX,rFac 4 5 3 3 Mehrfachpunkt {0: (1, 2, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 1, 0, 0, 0), 5: (0, 0, 0, 0, 0, 0, 1, 0), 6: (0, 0, 0, 0, 0, 0, 1, 0)}
x (1, 2, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 1, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 2, 0, 0, 0)}
x F OK lines + 100 random
pair 0 11 01 02 01 01 01 11
pair 1 11 01 02 01 01 01
pair 2 11 01 01 01 02
pair 3 11 01 01 01
pair 4 11 01 01
pair 5 11 01
pair 6 11
edges [(0, 1), (0, 7), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7)]
component (0, 1, 2, 3, 4, 5, 6, 7) ell,s,R,W,T,filled 8 8 8 16 24 True
W0,X,s,theta 16 16 8 0
u 0 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0, 0, 0] weight 1
u 1 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0, 0, 0] weight 1
u 2 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0, 0, 0] weight 1
u 3 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0, 0, 0] weight 1
u 4 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0, 0, 0] weight 1
u 5 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0, 0, 0] weight 1
u 6 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0, 0, 0] weight 1
u 7 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0, 0, 0] weight 1
U total/bad 1024 0 min(k,u,S,cap,shared) None
N 8

=== HK8 F 101 ===
Brent OK products [16, 21, 22, 27, 28, 33, 34, 39]
blocks OK n,m,ell 3 8 8
y (0, 0, 0, 0, 0, 0, 0, 1) k,rE,dX,rFac 2 2 1 1 geteilt {6: (1, 0, 1), 7: (1, 0, 1)}
y (0, 0, 0, 0, 0, 0, 1, 0) k,rE,dX,rFac 2 2 1 1 geteilt {5: (1, 1, 0), 6: (1, 1, 0)}
y (0, 0, 0, 0, 0, 1, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {4: (0, 0, 1), 5: (0, 0, 1)}
y (0, 0, 0, 0, 1, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {3: (0, 1, 0), 4: (0, 1, 0)}
y (0, 0, 0, 1, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {2: (1, 0, 0), 3: (1, 0, 0)}
y (0, 0, 1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (0, 0, 1), 2: (0, 0, 1)}
y (0, 1, 0, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (0, 1, 0), 1: (0, 1, 0)}
y (1, 0, 0, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 0, 0), 7: (1, 0, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 5 5 3 3 Mehrfachpunkt {1: (0, 0, 1, 0, 0, 0, 0, 0), 2: (0, 0, 1, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 0, 1, 0, 0), 5: (0, 0, 0, 0, 0, 1, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 100)}
x (0, 1, 0) k,rE,dX,rFac 4 6 2 2 Mehrfachpunkt {0: (0, 1, 0, 0, 0, 0, 0, 0), 1: (0, 1, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 0, 1, 0, 0, 0), 4: (0, 0, 0, 0, 1, 0, 0, 0)}
x (0, 1, 1) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 1, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 100, 0, 0)}
x (0, 1, 2) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 2, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 99, 0, 0)}
x (0, 1, 3) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 3, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 98, 0, 0)}
x (0, 1, 4) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 4, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 97, 0, 0)}
x (0, 1, 5) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 5, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 96, 0, 0)}
x (0, 1, 6) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 6, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 95, 0, 0)}
x (0, 1, 7) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 7, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 94, 0, 0)}
x (0, 1, 8) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 8, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 93, 0, 0)}
x (0, 1, 9) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 9, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 92, 0, 0)}
x (0, 1, 10) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 10, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 91, 0, 0)}
x (0, 1, 11) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 11, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 90, 0, 0)}
x (0, 1, 12) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 12, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 89, 0, 0)}
x (0, 1, 13) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 13, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 88, 0, 0)}
x (0, 1, 14) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 14, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 87, 0, 0)}
x (0, 1, 15) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 15, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 86, 0, 0)}
x (0, 1, 16) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 16, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 85, 0, 0)}
x (0, 1, 17) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 17, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 84, 0, 0)}
x (0, 1, 18) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 18, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 83, 0, 0)}
x (0, 1, 19) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 19, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 82, 0, 0)}
x (0, 1, 20) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 20, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 81, 0, 0)}
x (0, 1, 21) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 21, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 80, 0, 0)}
x (0, 1, 22) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 22, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 79, 0, 0)}
x (0, 1, 23) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 23, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 78, 0, 0)}
x (0, 1, 24) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 24, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 77, 0, 0)}
x (0, 1, 25) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 25, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 76, 0, 0)}
x (0, 1, 26) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 26, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 75, 0, 0)}
x (0, 1, 27) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 27, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 74, 0, 0)}
x (0, 1, 28) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 28, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 73, 0, 0)}
x (0, 1, 29) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 29, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 72, 0, 0)}
x (0, 1, 30) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 30, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 71, 0, 0)}
x (0, 1, 31) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 31, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 70, 0, 0)}
x (0, 1, 32) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 32, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 69, 0, 0)}
x (0, 1, 33) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 33, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 68, 0, 0)}
x (0, 1, 34) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 34, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 67, 0, 0)}
x (0, 1, 35) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 35, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 66, 0, 0)}
x (0, 1, 36) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 36, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 65, 0, 0)}
x (0, 1, 37) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 37, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 64, 0, 0)}
x (0, 1, 38) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 38, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 63, 0, 0)}
x (0, 1, 39) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 39, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 62, 0, 0)}
x (0, 1, 40) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 40, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 61, 0, 0)}
x (0, 1, 41) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 41, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 60, 0, 0)}
x (0, 1, 42) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 42, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 59, 0, 0)}
x (0, 1, 43) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 43, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 58, 0, 0)}
x (0, 1, 44) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 44, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 57, 0, 0)}
x (0, 1, 45) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 45, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 56, 0, 0)}
x (0, 1, 46) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 46, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 55, 0, 0)}
x (0, 1, 47) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 47, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 54, 0, 0)}
x (0, 1, 48) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 48, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 53, 0, 0)}
x (0, 1, 49) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 49, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 52, 0, 0)}
x (0, 1, 50) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 50, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 51, 0, 0)}
x (0, 1, 51) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 51, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 50, 0, 0)}
x (0, 1, 52) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 52, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 49, 0, 0)}
x (0, 1, 53) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 53, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 48, 0, 0)}
x (0, 1, 54) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 54, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 47, 0, 0)}
x (0, 1, 55) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 55, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 46, 0, 0)}
x (0, 1, 56) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 56, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 45, 0, 0)}
x (0, 1, 57) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 57, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 44, 0, 0)}
x (0, 1, 58) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 58, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 43, 0, 0)}
x (0, 1, 59) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 59, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 42, 0, 0)}
x (0, 1, 60) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 60, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 41, 0, 0)}
x (0, 1, 61) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 61, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 40, 0, 0)}
x (0, 1, 62) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 62, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 39, 0, 0)}
x (0, 1, 63) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 63, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 38, 0, 0)}
x (0, 1, 64) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 64, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 37, 0, 0)}
x (0, 1, 65) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 65, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 36, 0, 0)}
x (0, 1, 66) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 66, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 35, 0, 0)}
x (0, 1, 67) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 67, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 34, 0, 0)}
x (0, 1, 68) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 68, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 33, 0, 0)}
x (0, 1, 69) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 69, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 32, 0, 0)}
x (0, 1, 70) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 70, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 31, 0, 0)}
x (0, 1, 71) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 71, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 30, 0, 0)}
x (0, 1, 72) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 72, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 29, 0, 0)}
x (0, 1, 73) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 73, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 28, 0, 0)}
x (0, 1, 74) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 74, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 27, 0, 0)}
x (0, 1, 75) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 75, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 26, 0, 0)}
x (0, 1, 76) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 76, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 25, 0, 0)}
x (0, 1, 77) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 77, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 24, 0, 0)}
x (0, 1, 78) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 78, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 23, 0, 0)}
x (0, 1, 79) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 79, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 22, 0, 0)}
x (0, 1, 80) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 80, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 21, 0, 0)}
x (0, 1, 81) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 81, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 20, 0, 0)}
x (0, 1, 82) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 82, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 19, 0, 0)}
x (0, 1, 83) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 83, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 18, 0, 0)}
x (0, 1, 84) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 84, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 17, 0, 0)}
x (0, 1, 85) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 85, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 16, 0, 0)}
x (0, 1, 86) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 86, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 15, 0, 0)}
x (0, 1, 87) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 87, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 14, 0, 0)}
x (0, 1, 88) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 88, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 13, 0, 0)}
x (0, 1, 89) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 89, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 12, 0, 0)}
x (0, 1, 90) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 90, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 11, 0, 0)}
x (0, 1, 91) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 91, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 10, 0, 0)}
x (0, 1, 92) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 92, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 9, 0, 0)}
x (0, 1, 93) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 93, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 8, 0, 0)}
x (0, 1, 94) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 94, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 7, 0, 0)}
x (0, 1, 95) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 95, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 6, 0, 0)}
x (0, 1, 96) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 96, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 5, 0, 0)}
x (0, 1, 97) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 97, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 4, 0, 0)}
x (0, 1, 98) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 98, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 3, 0, 0)}
x (0, 1, 99) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {1: (0, 1, 99, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 2, 0, 0)}
x (0, 1, 100) k,rE,dX,rFac 3 5 3 3 Dreifachpunkt {1: (0, 1, 100, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 1, 1, 0, 0), 6: (0, 0, 0, 0, 0, 0, 1, 1)}
x (1, 0, 0) k,rE,dX,rFac 4 6 2 2 Mehrfachpunkt {0: (1, 0, 0, 0, 0, 0, 0, 0), 2: (0, 0, 0, 1, 0, 0, 0, 0), 3: (0, 0, 0, 1, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 3 6 2 2 Dreifachpunkt {2: (0, 0, 1, 100, 0, 0, 0, 0), 6: (0, 0, 0, 0, 0, 0, 0, 1), 7: (0, 0, 0, 0, 0, 0, 0, 1)}
x (1, 0, 2) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 50, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 99)}
x (1, 0, 3) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 67, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 49)}
x (1, 0, 4) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 25, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 66)}
x (1, 0, 5) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 20, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 24)}
x (1, 0, 6) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 84, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 19)}
x (1, 0, 7) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 72, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 83)}
x (1, 0, 8) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 63, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 71)}
x (1, 0, 9) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 56, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 62)}
x (1, 0, 10) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 10, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 55)}
x (1, 0, 11) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 55, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 9)}
x (1, 0, 12) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 42, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 54)}
x (1, 0, 13) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 31, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 41)}
x (1, 0, 14) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 36, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 30)}
x (1, 0, 15) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 74, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 35)}
x (1, 0, 16) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 82, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 73)}
x (1, 0, 17) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 95, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 81)}
x (1, 0, 18) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 28, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 94)}
x (1, 0, 19) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 85, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 27)}
x (1, 0, 20) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 5, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 84)}
x (1, 0, 21) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 24, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 4)}
x (1, 0, 22) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 78, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 23)}
x (1, 0, 23) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 79, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 77)}
x (1, 0, 24) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 21, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 78)}
x (1, 0, 25) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 4, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 20)}
x (1, 0, 26) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 66, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 3)}
x (1, 0, 27) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 86, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 65)}
x (1, 0, 28) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 18, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 85)}
x (1, 0, 29) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 94, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 17)}
x (1, 0, 30) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 37, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 93)}
x (1, 0, 31) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 13, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 36)}
x (1, 0, 32) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 41, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 12)}
x (1, 0, 33) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 52, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 40)}
x (1, 0, 34) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 98, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 51)}
x (1, 0, 35) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 75, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 97)}
x (1, 0, 36) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 14, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 74)}
x (1, 0, 37) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 30, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 13)}
x (1, 0, 38) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 93, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 29)}
x (1, 0, 39) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 44, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 92)}
x (1, 0, 40) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 53, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 43)}
x (1, 0, 41) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 32, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 52)}
x (1, 0, 42) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 12, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 31)}
x (1, 0, 43) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 54, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 11)}
x (1, 0, 44) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 39, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 53)}
x (1, 0, 45) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 92, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 38)}
x (1, 0, 46) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 90, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 91)}
x (1, 0, 47) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 58, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 89)}
x (1, 0, 48) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 61, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 57)}
x (1, 0, 49) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 68, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 60)}
x (1, 0, 50) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 2, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 67)}
x (1, 0, 51) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 99, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 1)}
x (1, 0, 52) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 33, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 98)}
x (1, 0, 53) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 40, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 32)}
x (1, 0, 54) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 43, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 39)}
x (1, 0, 55) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 11, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 42)}
x (1, 0, 56) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 9, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 10)}
x (1, 0, 57) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 62, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 8)}
x (1, 0, 58) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 47, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 61)}
x (1, 0, 59) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 89, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 46)}
x (1, 0, 60) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 69, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 88)}
x (1, 0, 61) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 48, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 68)}
x (1, 0, 62) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 57, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 47)}
x (1, 0, 63) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 8, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 56)}
x (1, 0, 64) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 71, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 7)}
x (1, 0, 65) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 87, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 70)}
x (1, 0, 66) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 26, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 86)}
x (1, 0, 67) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 3, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 25)}
x (1, 0, 68) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 49, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 2)}
x (1, 0, 69) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 60, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 48)}
x (1, 0, 70) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 88, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 59)}
x (1, 0, 71) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 64, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 87)}
x (1, 0, 72) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 7, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 63)}
x (1, 0, 73) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 83, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 6)}
x (1, 0, 74) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 15, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 82)}
x (1, 0, 75) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 35, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 14)}
x (1, 0, 76) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 97, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 34)}
x (1, 0, 77) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 80, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 96)}
x (1, 0, 78) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 22, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 79)}
x (1, 0, 79) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 23, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 21)}
x (1, 0, 80) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 77, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 22)}
x (1, 0, 81) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 96, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 76)}
x (1, 0, 82) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 16, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 95)}
x (1, 0, 83) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 73, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 15)}
x (1, 0, 84) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 6, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 72)}
x (1, 0, 85) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 19, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 5)}
x (1, 0, 86) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 27, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 18)}
x (1, 0, 87) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 65, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 26)}
x (1, 0, 88) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 70, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 64)}
x (1, 0, 89) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 59, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 69)}
x (1, 0, 90) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 46, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 58)}
x (1, 0, 91) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 91, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 45)}
x (1, 0, 92) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 45, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 90)}
x (1, 0, 93) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 38, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 44)}
x (1, 0, 94) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 29, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 37)}
x (1, 0, 95) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 17, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 28)}
x (1, 0, 96) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 81, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 16)}
x (1, 0, 97) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 76, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 80)}
x (1, 0, 98) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 34, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 75)}
x (1, 0, 99) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 51, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 33)}
x (1, 0, 100) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {2: (0, 0, 1, 1, 0, 0, 0, 0), 7: (1, 0, 0, 0, 0, 0, 0, 50)}
x (1, 1, 0) k,rE,dX,rFac 4 5 3 3 Mehrfachpunkt {0: (1, 100, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 1, 0, 0, 0), 5: (0, 0, 0, 0, 0, 0, 1, 0), 6: (0, 0, 0, 0, 0, 0, 1, 0)}
x (1, 2, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 99, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 2, 0, 0, 0)}
x (1, 3, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 98, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 3, 0, 0, 0)}
x (1, 4, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 97, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 4, 0, 0, 0)}
x (1, 5, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 96, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 5, 0, 0, 0)}
x (1, 6, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 95, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 6, 0, 0, 0)}
x (1, 7, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 94, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 7, 0, 0, 0)}
x (1, 8, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 93, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 8, 0, 0, 0)}
x (1, 9, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 92, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 9, 0, 0, 0)}
x (1, 10, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 91, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 10, 0, 0, 0)}
x (1, 11, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 90, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 11, 0, 0, 0)}
x (1, 12, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 89, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 12, 0, 0, 0)}
x (1, 13, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 88, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 13, 0, 0, 0)}
x (1, 14, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 87, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 14, 0, 0, 0)}
x (1, 15, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 86, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 15, 0, 0, 0)}
x (1, 16, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 85, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 16, 0, 0, 0)}
x (1, 17, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 84, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 17, 0, 0, 0)}
x (1, 18, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 83, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 18, 0, 0, 0)}
x (1, 19, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 82, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 19, 0, 0, 0)}
x (1, 20, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 81, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 20, 0, 0, 0)}
x (1, 21, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 80, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 21, 0, 0, 0)}
x (1, 22, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 79, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 22, 0, 0, 0)}
x (1, 23, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 78, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 23, 0, 0, 0)}
x (1, 24, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 77, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 24, 0, 0, 0)}
x (1, 25, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 76, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 25, 0, 0, 0)}
x (1, 26, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 75, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 26, 0, 0, 0)}
x (1, 27, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 74, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 27, 0, 0, 0)}
x (1, 28, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 73, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 28, 0, 0, 0)}
x (1, 29, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 72, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 29, 0, 0, 0)}
x (1, 30, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 71, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 30, 0, 0, 0)}
x (1, 31, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 70, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 31, 0, 0, 0)}
x (1, 32, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 69, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 32, 0, 0, 0)}
x (1, 33, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 68, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 33, 0, 0, 0)}
x (1, 34, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 67, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 34, 0, 0, 0)}
x (1, 35, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 66, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 35, 0, 0, 0)}
x (1, 36, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 65, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 36, 0, 0, 0)}
x (1, 37, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 64, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 37, 0, 0, 0)}
x (1, 38, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 63, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 38, 0, 0, 0)}
x (1, 39, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 62, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 39, 0, 0, 0)}
x (1, 40, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 61, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 40, 0, 0, 0)}
x (1, 41, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 60, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 41, 0, 0, 0)}
x (1, 42, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 59, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 42, 0, 0, 0)}
x (1, 43, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 58, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 43, 0, 0, 0)}
x (1, 44, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 57, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 44, 0, 0, 0)}
x (1, 45, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 56, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 45, 0, 0, 0)}
x (1, 46, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 55, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 46, 0, 0, 0)}
x (1, 47, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 54, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 47, 0, 0, 0)}
x (1, 48, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 53, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 48, 0, 0, 0)}
x (1, 49, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 52, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 49, 0, 0, 0)}
x (1, 50, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 51, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 50, 0, 0, 0)}
x (1, 51, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 50, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 51, 0, 0, 0)}
x (1, 52, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 49, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 52, 0, 0, 0)}
x (1, 53, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 48, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 53, 0, 0, 0)}
x (1, 54, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 47, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 54, 0, 0, 0)}
x (1, 55, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 46, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 55, 0, 0, 0)}
x (1, 56, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 45, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 56, 0, 0, 0)}
x (1, 57, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 44, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 57, 0, 0, 0)}
x (1, 58, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 43, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 58, 0, 0, 0)}
x (1, 59, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 42, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 59, 0, 0, 0)}
x (1, 60, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 41, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 60, 0, 0, 0)}
x (1, 61, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 40, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 61, 0, 0, 0)}
x (1, 62, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 39, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 62, 0, 0, 0)}
x (1, 63, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 38, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 63, 0, 0, 0)}
x (1, 64, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 37, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 64, 0, 0, 0)}
x (1, 65, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 36, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 65, 0, 0, 0)}
x (1, 66, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 35, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 66, 0, 0, 0)}
x (1, 67, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 34, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 67, 0, 0, 0)}
x (1, 68, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 33, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 68, 0, 0, 0)}
x (1, 69, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 32, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 69, 0, 0, 0)}
x (1, 70, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 31, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 70, 0, 0, 0)}
x (1, 71, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 30, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 71, 0, 0, 0)}
x (1, 72, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 29, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 72, 0, 0, 0)}
x (1, 73, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 28, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 73, 0, 0, 0)}
x (1, 74, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 27, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 74, 0, 0, 0)}
x (1, 75, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 26, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 75, 0, 0, 0)}
x (1, 76, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 25, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 76, 0, 0, 0)}
x (1, 77, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 24, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 77, 0, 0, 0)}
x (1, 78, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 23, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 78, 0, 0, 0)}
x (1, 79, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 22, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 79, 0, 0, 0)}
x (1, 80, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 21, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 80, 0, 0, 0)}
x (1, 81, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 20, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 81, 0, 0, 0)}
x (1, 82, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 19, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 82, 0, 0, 0)}
x (1, 83, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 18, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 83, 0, 0, 0)}
x (1, 84, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 17, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 84, 0, 0, 0)}
x (1, 85, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 16, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 85, 0, 0, 0)}
x (1, 86, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 15, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 86, 0, 0, 0)}
x (1, 87, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 14, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 87, 0, 0, 0)}
x (1, 88, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 13, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 88, 0, 0, 0)}
x (1, 89, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 12, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 89, 0, 0, 0)}
x (1, 90, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 11, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 90, 0, 0, 0)}
x (1, 91, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 10, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 91, 0, 0, 0)}
x (1, 92, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 9, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 92, 0, 0, 0)}
x (1, 93, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 8, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 93, 0, 0, 0)}
x (1, 94, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 7, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 94, 0, 0, 0)}
x (1, 95, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 6, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 95, 0, 0, 0)}
x (1, 96, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 5, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 96, 0, 0, 0)}
x (1, 97, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 4, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 97, 0, 0, 0)}
x (1, 98, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 3, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 98, 0, 0, 0)}
x (1, 99, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 2, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 99, 0, 0, 0)}
x (1, 100, 0) k,rE,dX,rFac 2 6 2 2 windschiefe Kreuzung {0: (1, 1, 0, 0, 0, 0, 0, 0), 3: (0, 0, 0, 1, 100, 0, 0, 0)}
x F OK lines + 100 random
pair 0 11 01 02 01 01 01 11
pair 1 11 01 02 01 01 01
pair 2 11 01 01 01 02
pair 3 11 01 01 01
pair 4 11 01 01
pair 5 11 01
pair 6 11
edges [(0, 1), (0, 7), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7)]
component (0, 1, 2, 3, 4, 5, 6, 7) ell,s,R,W,T,filled 8 8 8 16 24 True
W0,X,s,theta 16 16 8 0
u 0 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0, 0, 0] weight 1
u 1 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0, 0, 0] weight 1
u 2 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0, 0, 0] weight 1
u 3 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0, 0, 0] weight 1
u 4 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0, 0, 0] weight 1
u 5 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0, 0, 0] weight 1
u 6 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0, 0, 0] weight 1
u 7 full cap/shared 2 2 local bad by size [0, 0, 0, 0, 0, 0, 0, 0] weight 1
U total/bad 1024 0 min(k,u,S,cap,shared) None
N 8

=== S0 F 2 ===
blocks OK n,m,ell 3 6 6
y (0, 0, 0, 0, 0, 1) k,rE,dX,rFac 2 2 1 1 geteilt {3: (1, 1, 1), 4: (1, 1, 1)}
y (0, 0, 0, 1, 1, 0) k,rE,dX,rFac 2 2 1 1 geteilt {2: (0, 1, 1), 5: (0, 1, 1)}
y (1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 0, 0), 1: (1, 0, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 3 3 3 2 Dreifachpunkt {1: (0, 0, 1, 0, 0, 0), 2: (0, 0, 0, 1, 0, 0), 4: (0, 0, 1, 1, 0, 0)}
x (0, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (0, 1, 0, 0, 0, 0), 2: (0, 0, 0, 0, 1, 0), 3: (0, 1, 0, 0, 1, 0)}
x (0, 1, 1) k,rE,dX,rFac 2 4 2 1 geteilt {2: (0, 0, 0, 1, 1, 0), 5: (0, 0, 0, 1, 1, 0)}
x (1, 0, 0) k,rE,dX,rFac 2 5 1 1 geteilt {0: (1, 0, 0, 0, 0, 0), 1: (1, 0, 0, 0, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {1: (1, 0, 1, 0, 0, 0), 3: (0, 1, 0, 0, 1, 1), 5: (1, 1, 1, 0, 1, 1)}
x (1, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (1, 1, 0, 0, 0, 0), 4: (0, 0, 1, 1, 0, 1), 5: (1, 1, 1, 1, 0, 1)}
x (1, 1, 1) k,rE,dX,rFac 2 5 1 1 geteilt {3: (0, 0, 0, 0, 0, 1), 4: (0, 0, 0, 0, 0, 1)}
x F OK lines + 100 random
pair 0 11 01 01 01 01
pair 1 01 01 01 01
pair 2 01 01 11
pair 3 11 01
pair 4 01
edges [(0, 1), (2, 5), (3, 4)]
component (0, 1) ell,s,R,W,T,filled 2 1 3 5 7 False
component (2, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
component (3, 4) ell,s,R,W,T,filled 2 1 3 5 7 False
W0,X,s,theta 11 12 3 4
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
U total/bad 192 84 min(k,u,S,cap,shared) (2, 0, (2, 3), 1, 0)
fan (0, 2, 3) x (0, 1, 0) y ((0, 1, 0, 0, 0, 0), (0, 0, 0, 0, 1, 0), (0, 1, 0, 0, 1, 0))
fan (0, 4, 5) x (1, 1, 0) y ((1, 1, 0, 0, 0, 0), (0, 0, 1, 1, 0, 1), (1, 1, 1, 1, 0, 1))
fan (1, 2, 4) x (0, 0, 1) y ((0, 0, 1, 0, 0, 0), (0, 0, 0, 1, 0, 0), (0, 0, 1, 1, 0, 0))
fan (1, 3, 5) x (1, 0, 1) y ((1, 0, 1, 0, 0, 0), (0, 1, 0, 0, 1, 1), (1, 1, 1, 0, 1, 1))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 2, 3]
excess = contained fans through u OK
N 9

=== S1 F 2 ===
blocks OK n,m,ell 3 6 6
y (0, 0, 0, 1, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {2: (0, 1, 1), 4: (0, 1, 1)}
y (0, 1, 0, 0, 1, 1) k,rE,dX,rFac 2 2 1 1 geteilt {3: (1, 1, 1), 5: (1, 1, 1)}
y (1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 0, 0), 1: (1, 0, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 3 3 3 2 Dreifachpunkt {1: (1, 0, 1, 0, 0, 0), 2: (0, 0, 0, 1, 1, 0), 5: (1, 0, 1, 1, 1, 0)}
x (0, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (0, 1, 0, 0, 0, 0), 2: (0, 0, 0, 0, 1, 0), 3: (0, 1, 0, 0, 1, 0)}
x (0, 1, 1) k,rE,dX,rFac 2 5 1 1 geteilt {2: (0, 0, 0, 1, 0, 0), 4: (0, 0, 0, 1, 0, 0)}
x (1, 0, 0) k,rE,dX,rFac 2 4 2 1 geteilt {0: (1, 0, 0, 0, 0, 0), 1: (1, 0, 0, 0, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {1: (0, 0, 1, 0, 0, 0), 3: (0, 0, 0, 0, 0, 1), 4: (0, 0, 1, 0, 0, 1)}
x (1, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (1, 1, 0, 0, 0, 0), 4: (0, 0, 1, 1, 0, 1), 5: (1, 1, 1, 1, 0, 1)}
x (1, 1, 1) k,rE,dX,rFac 2 5 1 1 geteilt {3: (0, 1, 0, 0, 1, 1), 5: (0, 1, 0, 0, 1, 1)}
x F OK lines + 100 random
pair 0 11 01 01 01 01
pair 1 01 01 01 01
pair 2 01 11 01
pair 3 01 11
pair 4 01
edges [(0, 1), (2, 4), (3, 5)]
component (0, 1) ell,s,R,W,T,filled 2 1 3 5 7 False
component (2, 4) ell,s,R,W,T,filled 2 1 3 5 7 False
component (3, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
W0,X,s,theta 11 12 3 4
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
U total/bad 192 84 min(k,u,S,cap,shared) (2, 0, (2, 3), 1, 0)
fan (0, 2, 3) x (0, 1, 0) y ((0, 1, 0, 0, 0, 0), (0, 0, 0, 0, 1, 0), (0, 1, 0, 0, 1, 0))
fan (0, 4, 5) x (1, 1, 0) y ((1, 1, 0, 0, 0, 0), (0, 0, 1, 1, 0, 1), (1, 1, 1, 1, 0, 1))
fan (1, 3, 4) x (1, 0, 1) y ((0, 0, 1, 0, 0, 0), (0, 0, 0, 0, 0, 1), (0, 0, 1, 0, 0, 1))
fan (1, 2, 5) x (0, 0, 1) y ((1, 0, 1, 0, 0, 0), (0, 0, 0, 1, 1, 0), (1, 0, 1, 1, 1, 0))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 2, 3]
excess = contained fans through u OK
N 9

=== S2 F 2 ===
blocks OK n,m,ell 3 6 6
y (0, 0, 0, 0, 0, 1) k,rE,dX,rFac 2 2 1 1 geteilt {3: (1, 1, 1), 4: (1, 1, 1)}
y (0, 0, 0, 1, 1, 0) k,rE,dX,rFac 2 2 1 1 geteilt {2: (0, 1, 1), 5: (0, 1, 1)}
y (1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 0, 0), 1: (1, 0, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 3 3 3 2 Dreifachpunkt {1: (0, 0, 1, 0, 0, 0), 2: (0, 0, 0, 0, 1, 0), 3: (0, 0, 1, 0, 1, 0)}
x (0, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (0, 1, 0, 0, 0, 0), 2: (0, 0, 0, 1, 0, 0), 4: (0, 1, 0, 1, 0, 0)}
x (0, 1, 1) k,rE,dX,rFac 2 4 2 1 geteilt {2: (0, 0, 0, 1, 1, 0), 5: (0, 0, 0, 1, 1, 0)}
x (1, 0, 0) k,rE,dX,rFac 2 5 1 1 geteilt {0: (1, 0, 0, 0, 0, 0), 1: (1, 0, 0, 0, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {1: (1, 0, 1, 0, 0, 0), 4: (0, 1, 0, 1, 0, 1), 5: (1, 1, 1, 1, 0, 1)}
x (1, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (1, 1, 0, 0, 0, 0), 3: (0, 0, 1, 0, 1, 1), 5: (1, 1, 1, 0, 1, 1)}
x (1, 1, 1) k,rE,dX,rFac 2 5 1 1 geteilt {3: (0, 0, 0, 0, 0, 1), 4: (0, 0, 0, 0, 0, 1)}
x F OK lines + 100 random
pair 0 11 01 01 01 01
pair 1 01 01 01 01
pair 2 01 01 11
pair 3 11 01
pair 4 01
edges [(0, 1), (2, 5), (3, 4)]
component (0, 1) ell,s,R,W,T,filled 2 1 3 5 7 False
component (2, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
component (3, 4) ell,s,R,W,T,filled 2 1 3 5 7 False
W0,X,s,theta 11 12 3 4
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
U total/bad 192 84 min(k,u,S,cap,shared) (2, 0, (2, 4), 1, 0)
fan (0, 2, 4) x (0, 1, 0) y ((0, 1, 0, 0, 0, 0), (0, 0, 0, 1, 0, 0), (0, 1, 0, 1, 0, 0))
fan (0, 3, 5) x (1, 1, 0) y ((1, 1, 0, 0, 0, 0), (0, 0, 1, 0, 1, 1), (1, 1, 1, 0, 1, 1))
fan (1, 2, 3) x (0, 0, 1) y ((0, 0, 1, 0, 0, 0), (0, 0, 0, 0, 1, 0), (0, 0, 1, 0, 1, 0))
fan (1, 4, 5) x (1, 0, 1) y ((1, 0, 1, 0, 0, 0), (0, 1, 0, 1, 0, 1), (1, 1, 1, 1, 0, 1))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 2, 4]
excess = contained fans through u OK
N 9

=== S3 F 2 ===
blocks OK n,m,ell 3 6 6
y (0, 0, 0, 1, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {2: (0, 1, 1), 4: (0, 1, 1)}
y (0, 0, 1, 0, 1, 1) k,rE,dX,rFac 2 2 1 1 geteilt {3: (1, 1, 1), 5: (1, 1, 1)}
y (1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 0, 0), 1: (1, 0, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 3 3 3 2 Dreifachpunkt {1: (0, 0, 1, 0, 0, 0), 2: (0, 0, 0, 0, 1, 0), 3: (0, 0, 1, 0, 1, 0)}
x (0, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (1, 1, 0, 0, 0, 0), 2: (0, 0, 0, 1, 1, 0), 5: (1, 1, 0, 1, 1, 0)}
x (0, 1, 1) k,rE,dX,rFac 2 5 1 1 geteilt {2: (0, 0, 0, 1, 0, 0), 4: (0, 0, 0, 1, 0, 0)}
x (1, 0, 0) k,rE,dX,rFac 2 5 1 1 geteilt {0: (1, 0, 0, 0, 0, 0), 1: (1, 0, 0, 0, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {1: (1, 0, 1, 0, 0, 0), 4: (0, 1, 0, 1, 0, 1), 5: (1, 1, 1, 1, 0, 1)}
x (1, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (0, 1, 0, 0, 0, 0), 3: (0, 0, 0, 0, 0, 1), 4: (0, 1, 0, 0, 0, 1)}
x (1, 1, 1) k,rE,dX,rFac 2 4 2 1 geteilt {3: (0, 0, 1, 0, 1, 1), 5: (0, 0, 1, 0, 1, 1)}
x F OK lines + 100 random
pair 0 11 01 01 01 01
pair 1 01 01 01 01
pair 2 01 11 01
pair 3 01 11
pair 4 01
edges [(0, 1), (2, 4), (3, 5)]
component (0, 1) ell,s,R,W,T,filled 2 1 3 5 7 False
component (2, 4) ell,s,R,W,T,filled 2 1 3 5 7 False
component (3, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
W0,X,s,theta 11 12 3 4
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
U total/bad 192 84 min(k,u,S,cap,shared) (2, 0, (2, 5), 1, 0)
fan (0, 3, 4) x (1, 1, 0) y ((0, 1, 0, 0, 0, 0), (0, 0, 0, 0, 0, 1), (0, 1, 0, 0, 0, 1))
fan (0, 2, 5) x (0, 1, 0) y ((1, 1, 0, 0, 0, 0), (0, 0, 0, 1, 1, 0), (1, 1, 0, 1, 1, 0))
fan (1, 2, 3) x (0, 0, 1) y ((0, 0, 1, 0, 0, 0), (0, 0, 0, 0, 1, 0), (0, 0, 1, 0, 1, 0))
fan (1, 4, 5) x (1, 0, 1) y ((1, 0, 1, 0, 0, 0), (0, 1, 0, 1, 0, 1), (1, 1, 1, 1, 0, 1))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 2, 5]
excess = contained fans through u OK
N 9

=== S4 F 2 ===
blocks OK n,m,ell 3 6 6
y (0, 0, 0, 1, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {2: (0, 1, 1), 3: (0, 1, 1)}
y (0, 1, 1, 0, 1, 1) k,rE,dX,rFac 2 2 1 1 geteilt {4: (1, 1, 1), 5: (1, 1, 1)}
y (1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 0, 0), 1: (1, 0, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 3 3 3 2 Dreifachpunkt {1: (1, 0, 1, 0, 0, 0), 2: (0, 0, 0, 1, 1, 0), 5: (1, 0, 1, 1, 1, 0)}
x (0, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (0, 1, 0, 0, 0, 0), 2: (0, 0, 0, 0, 1, 0), 4: (0, 1, 0, 0, 1, 0)}
x (0, 1, 1) k,rE,dX,rFac 2 5 1 1 geteilt {2: (0, 0, 0, 1, 0, 0), 3: (0, 0, 0, 1, 0, 0)}
x (1, 0, 0) k,rE,dX,rFac 2 4 2 1 geteilt {0: (1, 0, 0, 0, 0, 0), 1: (1, 0, 0, 0, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {1: (0, 0, 1, 0, 0, 0), 3: (0, 0, 0, 0, 0, 1), 4: (0, 0, 1, 0, 0, 1)}
x (1, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (1, 1, 0, 0, 0, 0), 3: (0, 0, 0, 1, 0, 1), 5: (1, 1, 0, 1, 0, 1)}
x (1, 1, 1) k,rE,dX,rFac 2 5 1 1 geteilt {4: (0, 1, 1, 0, 1, 1), 5: (0, 1, 1, 0, 1, 1)}
x F OK lines + 100 random
pair 0 11 01 01 01 01
pair 1 01 01 01 01
pair 2 11 01 01
pair 3 01 01
pair 4 11
edges [(0, 1), (2, 3), (4, 5)]
component (0, 1) ell,s,R,W,T,filled 2 1 3 5 7 False
component (2, 3) ell,s,R,W,T,filled 2 1 3 5 7 False
component (4, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
W0,X,s,theta 11 12 3 4
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
U total/bad 192 84 min(k,u,S,cap,shared) (2, 0, (2, 4), 1, 0)
fan (0, 2, 4) x (0, 1, 0) y ((0, 1, 0, 0, 0, 0), (0, 0, 0, 0, 1, 0), (0, 1, 0, 0, 1, 0))
fan (0, 3, 5) x (1, 1, 0) y ((1, 1, 0, 0, 0, 0), (0, 0, 0, 1, 0, 1), (1, 1, 0, 1, 0, 1))
fan (1, 3, 4) x (1, 0, 1) y ((0, 0, 1, 0, 0, 0), (0, 0, 0, 0, 0, 1), (0, 0, 1, 0, 0, 1))
fan (1, 2, 5) x (0, 0, 1) y ((1, 0, 1, 0, 0, 0), (0, 0, 0, 1, 1, 0), (1, 0, 1, 1, 1, 0))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 2, 4]
excess = contained fans through u OK
N 9

=== S5 F 2 ===
blocks OK n,m,ell 3 6 6
y (0, 0, 0, 1, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {2: (0, 1, 1), 3: (0, 1, 1)}
y (0, 1, 1, 0, 1, 1) k,rE,dX,rFac 2 2 1 1 geteilt {4: (1, 1, 1), 5: (1, 1, 1)}
y (1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 0, 0), 1: (1, 0, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 3 3 3 2 Dreifachpunkt {1: (0, 0, 1, 0, 0, 0), 2: (0, 0, 0, 0, 1, 0), 4: (0, 0, 1, 0, 1, 0)}
x (0, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (1, 1, 0, 0, 0, 0), 2: (0, 0, 0, 1, 1, 0), 5: (1, 1, 0, 1, 1, 0)}
x (0, 1, 1) k,rE,dX,rFac 2 5 1 1 geteilt {2: (0, 0, 0, 1, 0, 0), 3: (0, 0, 0, 1, 0, 0)}
x (1, 0, 0) k,rE,dX,rFac 2 5 1 1 geteilt {0: (1, 0, 0, 0, 0, 0), 1: (1, 0, 0, 0, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {1: (1, 0, 1, 0, 0, 0), 3: (0, 0, 0, 1, 0, 1), 5: (1, 0, 1, 1, 0, 1)}
x (1, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (0, 1, 0, 0, 0, 0), 3: (0, 0, 0, 0, 0, 1), 4: (0, 1, 0, 0, 0, 1)}
x (1, 1, 1) k,rE,dX,rFac 2 4 2 1 geteilt {4: (0, 1, 1, 0, 1, 1), 5: (0, 1, 1, 0, 1, 1)}
x F OK lines + 100 random
pair 0 11 01 01 01 01
pair 1 01 01 01 01
pair 2 11 01 01
pair 3 01 01
pair 4 11
edges [(0, 1), (2, 3), (4, 5)]
component (0, 1) ell,s,R,W,T,filled 2 1 3 5 7 False
component (2, 3) ell,s,R,W,T,filled 2 1 3 5 7 False
component (4, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
W0,X,s,theta 11 12 3 4
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
U total/bad 192 84 min(k,u,S,cap,shared) (2, 0, (2, 5), 1, 0)
fan (0, 3, 4) x (1, 1, 0) y ((0, 1, 0, 0, 0, 0), (0, 0, 0, 0, 0, 1), (0, 1, 0, 0, 0, 1))
fan (0, 2, 5) x (0, 1, 0) y ((1, 1, 0, 0, 0, 0), (0, 0, 0, 1, 1, 0), (1, 1, 0, 1, 1, 0))
fan (1, 2, 4) x (0, 0, 1) y ((0, 0, 1, 0, 0, 0), (0, 0, 0, 0, 1, 0), (0, 0, 1, 0, 1, 0))
fan (1, 3, 5) x (1, 0, 1) y ((1, 0, 1, 0, 0, 0), (0, 0, 0, 1, 0, 1), (1, 0, 1, 1, 0, 1))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 2, 5]
excess = contained fans through u OK
N 9

=== S6 F 2 ===
blocks OK n,m,ell 3 6 6
y (0, 0, 0, 0, 1, 0) k,rE,dX,rFac 2 2 1 1 geteilt {2: (1, 1, 1), 4: (1, 1, 1)}
y (0, 0, 1, 1, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (1, 0, 1), 5: (1, 0, 1)}
y (1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (0, 1, 0), 3: (0, 1, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 3 3 3 2 Dreifachpunkt {1: (0, 0, 1, 0, 0, 0), 3: (0, 0, 0, 0, 0, 1), 4: (0, 0, 1, 0, 0, 1)}
x (0, 1, 0) k,rE,dX,rFac 2 5 1 1 geteilt {0: (1, 0, 0, 0, 0, 0), 3: (1, 0, 0, 0, 0, 0)}
x (0, 1, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {2: (0, 1, 0, 1, 1, 0), 3: (1, 0, 0, 0, 0, 1), 5: (1, 1, 0, 1, 1, 1)}
x (1, 0, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (0, 1, 0, 0, 0, 0), 1: (0, 0, 0, 1, 0, 0), 2: (0, 1, 0, 1, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 2 4 2 1 geteilt {1: (0, 0, 1, 1, 0, 0), 5: (0, 0, 1, 1, 0, 0)}
x (1, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (1, 1, 0, 0, 0, 0), 4: (0, 0, 1, 0, 1, 1), 5: (1, 1, 1, 0, 1, 1)}
x (1, 1, 1) k,rE,dX,rFac 2 5 1 1 geteilt {2: (0, 0, 0, 0, 1, 0), 4: (0, 0, 0, 0, 1, 0)}
x F OK lines + 100 random
pair 0 01 01 11 01 01
pair 1 01 01 01 11
pair 2 01 11 01
pair 3 01 01
pair 4 01
edges [(0, 3), (1, 5), (2, 4)]
component (0, 3) ell,s,R,W,T,filled 2 1 3 5 7 False
component (1, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
component (2, 4) ell,s,R,W,T,filled 2 1 3 5 7 False
W0,X,s,theta 11 12 3 4
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
U total/bad 192 84 min(k,u,S,cap,shared) (2, 0, (1, 2), 1, 0)
fan (0, 1, 2) x (1, 0, 0) y ((0, 1, 0, 0, 0, 0), (0, 0, 0, 1, 0, 0), (0, 1, 0, 1, 0, 0))
fan (0, 4, 5) x (1, 1, 0) y ((1, 1, 0, 0, 0, 0), (0, 0, 1, 0, 1, 1), (1, 1, 1, 0, 1, 1))
fan (1, 3, 4) x (0, 0, 1) y ((0, 0, 1, 0, 0, 0), (0, 0, 0, 0, 0, 1), (0, 0, 1, 0, 0, 1))
fan (2, 3, 5) x (0, 1, 1) y ((0, 1, 0, 1, 1, 0), (1, 0, 0, 0, 0, 1), (1, 1, 0, 1, 1, 1))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 1, 2]
excess = contained fans through u OK
N 9

=== S7 F 2 ===
blocks OK n,m,ell 3 6 6
y (0, 0, 1, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (1, 0, 1), 4: (1, 0, 1)}
y (0, 1, 0, 1, 1, 0) k,rE,dX,rFac 2 2 1 1 geteilt {2: (1, 1, 1), 5: (1, 1, 1)}
y (1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (0, 1, 0), 3: (0, 1, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 3 3 3 2 Dreifachpunkt {1: (0, 0, 1, 1, 0, 0), 3: (1, 0, 0, 0, 0, 1), 5: (1, 0, 1, 1, 0, 1)}
x (0, 1, 0) k,rE,dX,rFac 2 4 2 1 geteilt {0: (1, 0, 0, 0, 0, 0), 3: (1, 0, 0, 0, 0, 0)}
x (0, 1, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {2: (0, 0, 0, 0, 1, 0), 3: (0, 0, 0, 0, 0, 1), 4: (0, 0, 0, 0, 1, 1)}
x (1, 0, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (0, 1, 0, 0, 0, 0), 1: (0, 0, 0, 1, 0, 0), 2: (0, 1, 0, 1, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 2 5 1 1 geteilt {1: (0, 0, 1, 0, 0, 0), 4: (0, 0, 1, 0, 0, 0)}
x (1, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (1, 1, 0, 0, 0, 0), 4: (0, 0, 1, 0, 1, 1), 5: (1, 1, 1, 0, 1, 1)}
x (1, 1, 1) k,rE,dX,rFac 2 5 1 1 geteilt {2: (0, 1, 0, 1, 1, 0), 5: (0, 1, 0, 1, 1, 0)}
x F OK lines + 100 random
pair 0 01 01 11 01 01
pair 1 01 01 11 01
pair 2 01 01 11
pair 3 01 01
pair 4 01
edges [(0, 3), (1, 4), (2, 5)]
component (0, 3) ell,s,R,W,T,filled 2 1 3 5 7 False
component (1, 4) ell,s,R,W,T,filled 2 1 3 5 7 False
component (2, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
W0,X,s,theta 11 12 3 4
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
U total/bad 192 84 min(k,u,S,cap,shared) (2, 0, (1, 2), 1, 0)
fan (0, 1, 2) x (1, 0, 0) y ((0, 1, 0, 0, 0, 0), (0, 0, 0, 1, 0, 0), (0, 1, 0, 1, 0, 0))
fan (0, 4, 5) x (1, 1, 0) y ((1, 1, 0, 0, 0, 0), (0, 0, 1, 0, 1, 1), (1, 1, 1, 0, 1, 1))
fan (1, 3, 5) x (0, 0, 1) y ((0, 0, 1, 1, 0, 0), (1, 0, 0, 0, 0, 1), (1, 0, 1, 1, 0, 1))
fan (2, 3, 4) x (0, 1, 1) y ((0, 0, 0, 0, 1, 0), (0, 0, 0, 0, 0, 1), (0, 0, 0, 0, 1, 1))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 1, 2]
excess = contained fans through u OK
N 9

=== S8 F 2 ===
blocks OK n,m,ell 3 6 6
y (0, 0, 0, 0, 1, 0) k,rE,dX,rFac 2 2 1 1 geteilt {2: (1, 1, 1), 4: (1, 1, 1)}
y (0, 0, 1, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (0, 0, 1), 3: (0, 0, 1)}
y (1, 1, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 1, 0), 5: (1, 1, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 2 4 2 1 geteilt {1: (0, 0, 1, 0, 0, 0), 3: (0, 0, 1, 0, 0, 0)}
x (0, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (1, 0, 0, 0, 0, 0), 3: (0, 0, 0, 0, 0, 1), 4: (1, 0, 0, 0, 0, 1)}
x (0, 1, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {2: (0, 1, 0, 1, 1, 0), 3: (0, 0, 1, 0, 0, 1), 5: (0, 1, 1, 1, 1, 1)}
x (1, 0, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (0, 1, 0, 0, 0, 0), 1: (0, 0, 0, 1, 0, 0), 2: (0, 1, 0, 1, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 3 3 3 2 Dreifachpunkt {1: (0, 0, 1, 1, 0, 0), 4: (1, 0, 0, 0, 1, 1), 5: (1, 0, 1, 1, 1, 1)}
x (1, 1, 0) k,rE,dX,rFac 2 5 1 1 geteilt {0: (1, 1, 0, 0, 0, 0), 5: (1, 1, 0, 0, 0, 0)}
x (1, 1, 1) k,rE,dX,rFac 2 5 1 1 geteilt {2: (0, 0, 0, 0, 1, 0), 4: (0, 0, 0, 0, 1, 0)}
x F OK lines + 100 random
pair 0 01 01 01 01 11
pair 1 01 11 01 01
pair 2 01 11 01
pair 3 01 01
pair 4 01
edges [(0, 5), (1, 3), (2, 4)]
component (0, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
component (1, 3) ell,s,R,W,T,filled 2 1 3 5 7 False
component (2, 4) ell,s,R,W,T,filled 2 1 3 5 7 False
W0,X,s,theta 11 12 3 4
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
U total/bad 192 84 min(k,u,S,cap,shared) (2, 0, (1, 2), 1, 0)
fan (0, 3, 4) x (0, 1, 0) y ((1, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 1), (1, 0, 0, 0, 0, 1))
fan (0, 1, 2) x (1, 0, 0) y ((0, 1, 0, 0, 0, 0), (0, 0, 0, 1, 0, 0), (0, 1, 0, 1, 0, 0))
fan (1, 4, 5) x (1, 0, 1) y ((0, 0, 1, 1, 0, 0), (1, 0, 0, 0, 1, 1), (1, 0, 1, 1, 1, 1))
fan (2, 3, 5) x (0, 1, 1) y ((0, 1, 0, 1, 1, 0), (0, 0, 1, 0, 0, 1), (0, 1, 1, 1, 1, 1))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 1, 2]
excess = contained fans through u OK
N 9

=== S9 F 2 ===
blocks OK n,m,ell 3 6 6
y (0, 0, 1, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (0, 0, 1), 3: (0, 0, 1)}
y (0, 1, 0, 1, 1, 0) k,rE,dX,rFac 2 2 1 1 geteilt {2: (1, 1, 1), 5: (1, 1, 1)}
y (1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 1, 0), 4: (1, 1, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 2 4 2 1 geteilt {1: (0, 0, 1, 0, 0, 0), 3: (0, 0, 1, 0, 0, 0)}
x (0, 1, 0) k,rE,dX,rFac 3 3 3 2 Dreifachpunkt {0: (1, 1, 0, 0, 0, 0), 3: (0, 0, 1, 0, 0, 1), 5: (1, 1, 1, 0, 0, 1)}
x (0, 1, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {2: (0, 0, 0, 0, 1, 0), 3: (0, 0, 0, 0, 0, 1), 4: (0, 0, 0, 0, 1, 1)}
x (1, 0, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (0, 1, 0, 0, 0, 0), 1: (0, 0, 0, 1, 0, 0), 2: (0, 1, 0, 1, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {1: (0, 0, 1, 1, 0, 0), 4: (1, 0, 0, 0, 1, 1), 5: (1, 0, 1, 1, 1, 1)}
x (1, 1, 0) k,rE,dX,rFac 2 5 1 1 geteilt {0: (1, 0, 0, 0, 0, 0), 4: (1, 0, 0, 0, 0, 0)}
x (1, 1, 1) k,rE,dX,rFac 2 5 1 1 geteilt {2: (0, 1, 0, 1, 1, 0), 5: (0, 1, 0, 1, 1, 0)}
x F OK lines + 100 random
pair 0 01 01 01 11 01
pair 1 01 11 01 01
pair 2 01 01 11
pair 3 01 01
pair 4 01
edges [(0, 4), (1, 3), (2, 5)]
component (0, 4) ell,s,R,W,T,filled 2 1 3 5 7 False
component (1, 3) ell,s,R,W,T,filled 2 1 3 5 7 False
component (2, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
W0,X,s,theta 11 12 3 4
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
U total/bad 192 84 min(k,u,S,cap,shared) (2, 0, (1, 2), 1, 0)
fan (0, 1, 2) x (1, 0, 0) y ((0, 1, 0, 0, 0, 0), (0, 0, 0, 1, 0, 0), (0, 1, 0, 1, 0, 0))
fan (0, 3, 5) x (0, 1, 0) y ((1, 1, 0, 0, 0, 0), (0, 0, 1, 0, 0, 1), (1, 1, 1, 0, 0, 1))
fan (1, 4, 5) x (1, 0, 1) y ((0, 0, 1, 1, 0, 0), (1, 0, 0, 0, 1, 1), (1, 0, 1, 1, 1, 1))
fan (2, 3, 4) x (0, 1, 1) y ((0, 0, 0, 0, 1, 0), (0, 0, 0, 0, 0, 1), (0, 0, 0, 0, 1, 1))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 1, 2]
excess = contained fans through u OK
N 9

=== S10 F 2 ===
blocks OK n,m,ell 3 6 6
y (0, 0, 0, 0, 1, 0) k,rE,dX,rFac 2 2 1 1 geteilt {2: (0, 1, 1), 3: (0, 1, 1)}
y (0, 0, 1, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (1, 0, 1), 4: (1, 0, 1)}
y (1, 1, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 1, 0), 5: (1, 1, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 3 3 3 2 Dreifachpunkt {1: (0, 0, 1, 1, 0, 0), 3: (0, 0, 0, 0, 1, 1), 5: (0, 0, 1, 1, 1, 1)}
x (0, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (1, 0, 0, 0, 0, 0), 3: (0, 0, 0, 0, 0, 1), 4: (1, 0, 0, 0, 0, 1)}
x (0, 1, 1) k,rE,dX,rFac 2 5 1 1 geteilt {2: (0, 0, 0, 0, 1, 0), 3: (0, 0, 0, 0, 1, 0)}
x (1, 0, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (0, 1, 0, 0, 0, 0), 1: (0, 0, 0, 1, 0, 0), 2: (0, 1, 0, 1, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 2 4 2 1 geteilt {1: (0, 0, 1, 0, 0, 0), 4: (0, 0, 1, 0, 0, 0)}
x (1, 1, 0) k,rE,dX,rFac 2 5 1 1 geteilt {0: (1, 1, 0, 0, 0, 0), 5: (1, 1, 0, 0, 0, 0)}
x (1, 1, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {2: (0, 1, 0, 1, 1, 0), 4: (1, 0, 1, 0, 0, 1), 5: (1, 1, 1, 1, 1, 1)}
x F OK lines + 100 random
pair 0 01 01 01 01 11
pair 1 01 01 11 01
pair 2 11 01 01
pair 3 01 01
pair 4 01
edges [(0, 5), (1, 4), (2, 3)]
component (0, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
component (1, 4) ell,s,R,W,T,filled 2 1 3 5 7 False
component (2, 3) ell,s,R,W,T,filled 2 1 3 5 7 False
W0,X,s,theta 11 12 3 4
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
U total/bad 192 84 min(k,u,S,cap,shared) (2, 0, (1, 2), 1, 0)
fan (0, 3, 4) x (0, 1, 0) y ((1, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 1), (1, 0, 0, 0, 0, 1))
fan (0, 1, 2) x (1, 0, 0) y ((0, 1, 0, 0, 0, 0), (0, 0, 0, 1, 0, 0), (0, 1, 0, 1, 0, 0))
fan (1, 3, 5) x (0, 0, 1) y ((0, 0, 1, 1, 0, 0), (0, 0, 0, 0, 1, 1), (0, 0, 1, 1, 1, 1))
fan (2, 4, 5) x (1, 1, 1) y ((0, 1, 0, 1, 1, 0), (1, 0, 1, 0, 0, 1), (1, 1, 1, 1, 1, 1))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 1, 2]
excess = contained fans through u OK
N 9

=== S11 F 2 ===
blocks OK n,m,ell 3 6 6
y (0, 0, 0, 0, 1, 0) k,rE,dX,rFac 2 2 1 1 geteilt {2: (0, 1, 1), 3: (0, 1, 1)}
y (0, 0, 1, 1, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (1, 0, 1), 5: (1, 0, 1)}
y (1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 1, 0), 4: (1, 1, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 3 3 3 2 Dreifachpunkt {1: (0, 0, 1, 0, 0, 0), 3: (0, 0, 0, 0, 0, 1), 4: (0, 0, 1, 0, 0, 1)}
x (0, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (1, 1, 0, 0, 0, 0), 3: (0, 0, 0, 0, 1, 1), 5: (1, 1, 0, 0, 1, 1)}
x (0, 1, 1) k,rE,dX,rFac 2 5 1 1 geteilt {2: (0, 0, 0, 0, 1, 0), 3: (0, 0, 0, 0, 1, 0)}
x (1, 0, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (0, 1, 0, 0, 0, 0), 1: (0, 0, 0, 1, 0, 0), 2: (0, 1, 0, 1, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 2 4 2 1 geteilt {1: (0, 0, 1, 1, 0, 0), 5: (0, 0, 1, 1, 0, 0)}
x (1, 1, 0) k,rE,dX,rFac 2 5 1 1 geteilt {0: (1, 0, 0, 0, 0, 0), 4: (1, 0, 0, 0, 0, 0)}
x (1, 1, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {2: (0, 1, 0, 1, 1, 0), 4: (1, 0, 1, 0, 0, 1), 5: (1, 1, 1, 1, 1, 1)}
x F OK lines + 100 random
pair 0 01 01 01 11 01
pair 1 01 01 01 11
pair 2 11 01 01
pair 3 01 01
pair 4 01
edges [(0, 4), (1, 5), (2, 3)]
component (0, 4) ell,s,R,W,T,filled 2 1 3 5 7 False
component (1, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
component (2, 3) ell,s,R,W,T,filled 2 1 3 5 7 False
W0,X,s,theta 11 12 3 4
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
U total/bad 192 84 min(k,u,S,cap,shared) (2, 0, (1, 2), 1, 0)
fan (0, 1, 2) x (1, 0, 0) y ((0, 1, 0, 0, 0, 0), (0, 0, 0, 1, 0, 0), (0, 1, 0, 1, 0, 0))
fan (0, 3, 5) x (0, 1, 0) y ((1, 1, 0, 0, 0, 0), (0, 0, 0, 0, 1, 1), (1, 1, 0, 0, 1, 1))
fan (1, 3, 4) x (0, 0, 1) y ((0, 0, 1, 0, 0, 0), (0, 0, 0, 0, 0, 1), (0, 0, 1, 0, 0, 1))
fan (2, 4, 5) x (1, 1, 1) y ((0, 1, 0, 1, 1, 0), (1, 0, 1, 0, 0, 1), (1, 1, 1, 1, 1, 1))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 1, 2]
excess = contained fans through u OK
N 9

=== S12 F 2 ===
blocks OK n,m,ell 3 6 6
y (0, 0, 0, 0, 0, 1) k,rE,dX,rFac 2 2 1 1 geteilt {3: (1, 1, 1), 4: (1, 1, 1)}
y (0, 0, 1, 1, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (1, 0, 1), 5: (1, 0, 1)}
y (1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (0, 1, 0), 2: (0, 1, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 3 3 3 2 Dreifachpunkt {1: (0, 0, 1, 0, 0, 0), 2: (0, 0, 0, 0, 1, 0), 4: (0, 0, 1, 0, 1, 0)}
x (0, 1, 0) k,rE,dX,rFac 2 5 1 1 geteilt {0: (1, 0, 0, 0, 0, 0), 2: (1, 0, 0, 0, 0, 0)}
x (0, 1, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {2: (1, 0, 0, 0, 1, 0), 3: (0, 1, 0, 1, 0, 1), 5: (1, 1, 0, 1, 1, 1)}
x (1, 0, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (0, 1, 0, 0, 0, 0), 1: (0, 0, 0, 1, 0, 0), 3: (0, 1, 0, 1, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 2 4 2 1 geteilt {1: (0, 0, 1, 1, 0, 0), 5: (0, 0, 1, 1, 0, 0)}
x (1, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (1, 1, 0, 0, 0, 0), 4: (0, 0, 1, 0, 1, 1), 5: (1, 1, 1, 0, 1, 1)}
x (1, 1, 1) k,rE,dX,rFac 2 5 1 1 geteilt {3: (0, 0, 0, 0, 0, 1), 4: (0, 0, 0, 0, 0, 1)}
x F OK lines + 100 random
pair 0 01 11 01 01 01
pair 1 01 01 01 11
pair 2 01 01 01
pair 3 11 01
pair 4 01
edges [(0, 2), (1, 5), (3, 4)]
component (0, 2) ell,s,R,W,T,filled 2 1 3 5 7 False
component (1, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
component (3, 4) ell,s,R,W,T,filled 2 1 3 5 7 False
W0,X,s,theta 11 12 3 4
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
U total/bad 192 84 min(k,u,S,cap,shared) (2, 0, (1, 3), 1, 0)
fan (0, 1, 3) x (1, 0, 0) y ((0, 1, 0, 0, 0, 0), (0, 0, 0, 1, 0, 0), (0, 1, 0, 1, 0, 0))
fan (0, 4, 5) x (1, 1, 0) y ((1, 1, 0, 0, 0, 0), (0, 0, 1, 0, 1, 1), (1, 1, 1, 0, 1, 1))
fan (1, 2, 4) x (0, 0, 1) y ((0, 0, 1, 0, 0, 0), (0, 0, 0, 0, 1, 0), (0, 0, 1, 0, 1, 0))
fan (2, 3, 5) x (0, 1, 1) y ((1, 0, 0, 0, 1, 0), (0, 1, 0, 1, 0, 1), (1, 1, 0, 1, 1, 1))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 1, 3]
excess = contained fans through u OK
N 9

=== S13 F 2 ===
blocks OK n,m,ell 3 6 6
y (0, 0, 1, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (1, 0, 1), 4: (1, 0, 1)}
y (0, 1, 0, 1, 0, 1) k,rE,dX,rFac 2 2 1 1 geteilt {3: (1, 1, 1), 5: (1, 1, 1)}
y (1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (0, 1, 0), 2: (0, 1, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 3 3 3 2 Dreifachpunkt {1: (0, 0, 1, 1, 0, 0), 2: (1, 0, 0, 0, 1, 0), 5: (1, 0, 1, 1, 1, 0)}
x (0, 1, 0) k,rE,dX,rFac 2 4 2 1 geteilt {0: (1, 0, 0, 0, 0, 0), 2: (1, 0, 0, 0, 0, 0)}
x (0, 1, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {2: (0, 0, 0, 0, 1, 0), 3: (0, 0, 0, 0, 0, 1), 4: (0, 0, 0, 0, 1, 1)}
x (1, 0, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (0, 1, 0, 0, 0, 0), 1: (0, 0, 0, 1, 0, 0), 3: (0, 1, 0, 1, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 2 5 1 1 geteilt {1: (0, 0, 1, 0, 0, 0), 4: (0, 0, 1, 0, 0, 0)}
x (1, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (1, 1, 0, 0, 0, 0), 4: (0, 0, 1, 0, 1, 1), 5: (1, 1, 1, 0, 1, 1)}
x (1, 1, 1) k,rE,dX,rFac 2 5 1 1 geteilt {3: (0, 1, 0, 1, 0, 1), 5: (0, 1, 0, 1, 0, 1)}
x F OK lines + 100 random
pair 0 01 11 01 01 01
pair 1 01 01 11 01
pair 2 01 01 01
pair 3 01 11
pair 4 01
edges [(0, 2), (1, 4), (3, 5)]
component (0, 2) ell,s,R,W,T,filled 2 1 3 5 7 False
component (1, 4) ell,s,R,W,T,filled 2 1 3 5 7 False
component (3, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
W0,X,s,theta 11 12 3 4
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
U total/bad 192 84 min(k,u,S,cap,shared) (2, 0, (1, 3), 1, 0)
fan (0, 1, 3) x (1, 0, 0) y ((0, 1, 0, 0, 0, 0), (0, 0, 0, 1, 0, 0), (0, 1, 0, 1, 0, 0))
fan (0, 4, 5) x (1, 1, 0) y ((1, 1, 0, 0, 0, 0), (0, 0, 1, 0, 1, 1), (1, 1, 1, 0, 1, 1))
fan (1, 2, 5) x (0, 0, 1) y ((0, 0, 1, 1, 0, 0), (1, 0, 0, 0, 1, 0), (1, 0, 1, 1, 1, 0))
fan (2, 3, 4) x (0, 1, 1) y ((0, 0, 0, 0, 1, 0), (0, 0, 0, 0, 0, 1), (0, 0, 0, 0, 1, 1))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 1, 3]
excess = contained fans through u OK
N 9

=== S14 F 2 ===
blocks OK n,m,ell 3 6 6
y (0, 0, 0, 0, 0, 1) k,rE,dX,rFac 2 2 1 1 geteilt {3: (1, 1, 1), 4: (1, 1, 1)}
y (0, 0, 1, 1, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (1, 0, 1), 5: (1, 0, 1)}
y (1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (0, 1, 0), 2: (0, 1, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 3 3 3 2 Dreifachpunkt {1: (0, 0, 0, 1, 0, 0), 2: (0, 0, 0, 0, 1, 0), 3: (0, 0, 0, 1, 1, 0)}
x (0, 1, 0) k,rE,dX,rFac 2 5 1 1 geteilt {0: (1, 0, 0, 0, 0, 0), 2: (1, 0, 0, 0, 0, 0)}
x (0, 1, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {2: (1, 0, 0, 0, 1, 0), 4: (0, 1, 1, 0, 0, 1), 5: (1, 1, 1, 0, 1, 1)}
x (1, 0, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (0, 1, 0, 0, 0, 0), 1: (0, 0, 1, 0, 0, 0), 4: (0, 1, 1, 0, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 2 4 2 1 geteilt {1: (0, 0, 1, 1, 0, 0), 5: (0, 0, 1, 1, 0, 0)}
x (1, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (1, 1, 0, 0, 0, 0), 3: (0, 0, 0, 1, 1, 1), 5: (1, 1, 0, 1, 1, 1)}
x (1, 1, 1) k,rE,dX,rFac 2 5 1 1 geteilt {3: (0, 0, 0, 0, 0, 1), 4: (0, 0, 0, 0, 0, 1)}
x F OK lines + 100 random
pair 0 01 11 01 01 01
pair 1 01 01 01 11
pair 2 01 01 01
pair 3 11 01
pair 4 01
edges [(0, 2), (1, 5), (3, 4)]
component (0, 2) ell,s,R,W,T,filled 2 1 3 5 7 False
component (1, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
component (3, 4) ell,s,R,W,T,filled 2 1 3 5 7 False
W0,X,s,theta 11 12 3 4
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
U total/bad 192 84 min(k,u,S,cap,shared) (2, 0, (1, 4), 1, 0)
fan (0, 1, 4) x (1, 0, 0) y ((0, 1, 0, 0, 0, 0), (0, 0, 1, 0, 0, 0), (0, 1, 1, 0, 0, 0))
fan (0, 3, 5) x (1, 1, 0) y ((1, 1, 0, 0, 0, 0), (0, 0, 0, 1, 1, 1), (1, 1, 0, 1, 1, 1))
fan (1, 2, 3) x (0, 0, 1) y ((0, 0, 0, 1, 0, 0), (0, 0, 0, 0, 1, 0), (0, 0, 0, 1, 1, 0))
fan (2, 4, 5) x (0, 1, 1) y ((1, 0, 0, 0, 1, 0), (0, 1, 1, 0, 0, 1), (1, 1, 1, 0, 1, 1))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 1, 4]
excess = contained fans through u OK
N 9

=== S15 F 2 ===
blocks OK n,m,ell 3 6 6
y (0, 0, 0, 1, 1, 1) k,rE,dX,rFac 2 2 1 1 geteilt {3: (1, 1, 1), 5: (1, 1, 1)}
y (0, 0, 1, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (1, 0, 1), 4: (1, 0, 1)}
y (1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (0, 1, 0), 2: (0, 1, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 3 3 3 2 Dreifachpunkt {1: (0, 0, 0, 1, 0, 0), 2: (0, 0, 0, 0, 1, 0), 3: (0, 0, 0, 1, 1, 0)}
x (0, 1, 0) k,rE,dX,rFac 2 5 1 1 geteilt {0: (1, 0, 0, 0, 0, 0), 2: (1, 0, 0, 0, 0, 0)}
x (0, 1, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {2: (1, 0, 0, 0, 1, 0), 4: (0, 1, 1, 0, 0, 1), 5: (1, 1, 1, 0, 1, 1)}
x (1, 0, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (1, 1, 0, 0, 0, 0), 1: (0, 0, 1, 1, 0, 0), 5: (1, 1, 1, 1, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 2 5 1 1 geteilt {1: (0, 0, 1, 0, 0, 0), 4: (0, 0, 1, 0, 0, 0)}
x (1, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (0, 1, 0, 0, 0, 0), 3: (0, 0, 0, 0, 0, 1), 4: (0, 1, 0, 0, 0, 1)}
x (1, 1, 1) k,rE,dX,rFac 2 4 2 1 geteilt {3: (0, 0, 0, 1, 1, 1), 5: (0, 0, 0, 1, 1, 1)}
x F OK lines + 100 random
pair 0 01 11 01 01 01
pair 1 01 01 11 01
pair 2 01 01 01
pair 3 01 11
pair 4 01
edges [(0, 2), (1, 4), (3, 5)]
component (0, 2) ell,s,R,W,T,filled 2 1 3 5 7 False
component (1, 4) ell,s,R,W,T,filled 2 1 3 5 7 False
component (3, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
W0,X,s,theta 11 12 3 4
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
U total/bad 192 84 min(k,u,S,cap,shared) (2, 0, (1, 5), 1, 0)
fan (0, 3, 4) x (1, 1, 0) y ((0, 1, 0, 0, 0, 0), (0, 0, 0, 0, 0, 1), (0, 1, 0, 0, 0, 1))
fan (0, 1, 5) x (1, 0, 0) y ((1, 1, 0, 0, 0, 0), (0, 0, 1, 1, 0, 0), (1, 1, 1, 1, 0, 0))
fan (1, 2, 3) x (0, 0, 1) y ((0, 0, 0, 1, 0, 0), (0, 0, 0, 0, 1, 0), (0, 0, 0, 1, 1, 0))
fan (2, 4, 5) x (0, 1, 1) y ((1, 0, 0, 0, 1, 0), (0, 1, 1, 0, 0, 1), (1, 1, 1, 0, 1, 1))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 1, 5]
excess = contained fans through u OK
N 9

=== S16 F 2 ===
blocks OK n,m,ell 3 6 6
y (0, 0, 1, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (1, 0, 1), 3: (1, 0, 1)}
y (0, 1, 0, 1, 1, 1) k,rE,dX,rFac 2 2 1 1 geteilt {4: (1, 1, 1), 5: (1, 1, 1)}
y (1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (0, 1, 0), 2: (0, 1, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 3 3 3 2 Dreifachpunkt {1: (0, 0, 1, 1, 0, 0), 2: (1, 0, 0, 0, 1, 0), 5: (1, 0, 1, 1, 1, 0)}
x (0, 1, 0) k,rE,dX,rFac 2 4 2 1 geteilt {0: (1, 0, 0, 0, 0, 0), 2: (1, 0, 0, 0, 0, 0)}
x (0, 1, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {2: (0, 0, 0, 0, 1, 0), 3: (0, 0, 0, 0, 0, 1), 4: (0, 0, 0, 0, 1, 1)}
x (1, 0, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (0, 1, 0, 0, 0, 0), 1: (0, 0, 0, 1, 0, 0), 4: (0, 1, 0, 1, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 2 5 1 1 geteilt {1: (0, 0, 1, 0, 0, 0), 3: (0, 0, 1, 0, 0, 0)}
x (1, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (1, 1, 0, 0, 0, 0), 3: (0, 0, 1, 0, 0, 1), 5: (1, 1, 1, 0, 0, 1)}
x (1, 1, 1) k,rE,dX,rFac 2 5 1 1 geteilt {4: (0, 1, 0, 1, 1, 1), 5: (0, 1, 0, 1, 1, 1)}
x F OK lines + 100 random
pair 0 01 11 01 01 01
pair 1 01 11 01 01
pair 2 01 01 01
pair 3 01 01
pair 4 11
edges [(0, 2), (1, 3), (4, 5)]
component (0, 2) ell,s,R,W,T,filled 2 1 3 5 7 False
component (1, 3) ell,s,R,W,T,filled 2 1 3 5 7 False
component (4, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
W0,X,s,theta 11 12 3 4
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
U total/bad 192 84 min(k,u,S,cap,shared) (2, 0, (1, 4), 1, 0)
fan (0, 1, 4) x (1, 0, 0) y ((0, 1, 0, 0, 0, 0), (0, 0, 0, 1, 0, 0), (0, 1, 0, 1, 0, 0))
fan (0, 3, 5) x (1, 1, 0) y ((1, 1, 0, 0, 0, 0), (0, 0, 1, 0, 0, 1), (1, 1, 1, 0, 0, 1))
fan (1, 2, 5) x (0, 0, 1) y ((0, 0, 1, 1, 0, 0), (1, 0, 0, 0, 1, 0), (1, 0, 1, 1, 1, 0))
fan (2, 3, 4) x (0, 1, 1) y ((0, 0, 0, 0, 1, 0), (0, 0, 0, 0, 0, 1), (0, 0, 0, 0, 1, 1))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 1, 4]
excess = contained fans through u OK
N 9

=== S17 F 2 ===
blocks OK n,m,ell 3 6 6
y (0, 0, 1, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (1, 0, 1), 3: (1, 0, 1)}
y (0, 1, 0, 1, 1, 1) k,rE,dX,rFac 2 2 1 1 geteilt {4: (1, 1, 1), 5: (1, 1, 1)}
y (1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (0, 1, 0), 2: (0, 1, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 3 3 3 2 Dreifachpunkt {1: (0, 0, 0, 1, 0, 0), 2: (0, 0, 0, 0, 1, 0), 4: (0, 0, 0, 1, 1, 0)}
x (0, 1, 0) k,rE,dX,rFac 2 5 1 1 geteilt {0: (1, 0, 0, 0, 0, 0), 2: (1, 0, 0, 0, 0, 0)}
x (0, 1, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {2: (1, 0, 0, 0, 1, 0), 3: (0, 0, 1, 0, 0, 1), 5: (1, 0, 1, 0, 1, 1)}
x (1, 0, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (1, 1, 0, 0, 0, 0), 1: (0, 0, 1, 1, 0, 0), 5: (1, 1, 1, 1, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 2 5 1 1 geteilt {1: (0, 0, 1, 0, 0, 0), 3: (0, 0, 1, 0, 0, 0)}
x (1, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (0, 1, 0, 0, 0, 0), 3: (0, 0, 0, 0, 0, 1), 4: (0, 1, 0, 0, 0, 1)}
x (1, 1, 1) k,rE,dX,rFac 2 4 2 1 geteilt {4: (0, 1, 0, 1, 1, 1), 5: (0, 1, 0, 1, 1, 1)}
x F OK lines + 100 random
pair 0 01 11 01 01 01
pair 1 01 11 01 01
pair 2 01 01 01
pair 3 01 01
pair 4 11
edges [(0, 2), (1, 3), (4, 5)]
component (0, 2) ell,s,R,W,T,filled 2 1 3 5 7 False
component (1, 3) ell,s,R,W,T,filled 2 1 3 5 7 False
component (4, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
W0,X,s,theta 11 12 3 4
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
U total/bad 192 84 min(k,u,S,cap,shared) (2, 0, (1, 5), 1, 0)
fan (0, 3, 4) x (1, 1, 0) y ((0, 1, 0, 0, 0, 0), (0, 0, 0, 0, 0, 1), (0, 1, 0, 0, 0, 1))
fan (0, 1, 5) x (1, 0, 0) y ((1, 1, 0, 0, 0, 0), (0, 0, 1, 1, 0, 0), (1, 1, 1, 1, 0, 0))
fan (1, 2, 4) x (0, 0, 1) y ((0, 0, 0, 1, 0, 0), (0, 0, 0, 0, 1, 0), (0, 0, 0, 1, 1, 0))
fan (2, 3, 5) x (0, 1, 1) y ((1, 0, 0, 0, 1, 0), (0, 0, 1, 0, 0, 1), (1, 0, 1, 0, 1, 1))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 1, 5]
excess = contained fans through u OK
N 9

=== S18 F 2 ===
blocks OK n,m,ell 3 6 6
y (0, 0, 0, 0, 0, 1) k,rE,dX,rFac 2 2 1 1 geteilt {3: (1, 1, 1), 4: (1, 1, 1)}
y (0, 0, 1, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (0, 0, 1), 2: (0, 0, 1)}
y (1, 1, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 1, 0), 5: (1, 1, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 2 4 2 1 geteilt {1: (0, 0, 1, 0, 0, 0), 2: (0, 0, 1, 0, 0, 0)}
x (0, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (1, 0, 0, 0, 0, 0), 2: (0, 0, 0, 0, 1, 0), 4: (1, 0, 0, 0, 1, 0)}
x (0, 1, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {2: (0, 0, 1, 0, 1, 0), 3: (0, 1, 0, 1, 0, 1), 5: (0, 1, 1, 1, 1, 1)}
x (1, 0, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (0, 1, 0, 0, 0, 0), 1: (0, 0, 0, 1, 0, 0), 3: (0, 1, 0, 1, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 3 3 3 2 Dreifachpunkt {1: (0, 0, 1, 1, 0, 0), 4: (1, 0, 0, 0, 1, 1), 5: (1, 0, 1, 1, 1, 1)}
x (1, 1, 0) k,rE,dX,rFac 2 5 1 1 geteilt {0: (1, 1, 0, 0, 0, 0), 5: (1, 1, 0, 0, 0, 0)}
x (1, 1, 1) k,rE,dX,rFac 2 5 1 1 geteilt {3: (0, 0, 0, 0, 0, 1), 4: (0, 0, 0, 0, 0, 1)}
x F OK lines + 100 random
pair 0 01 01 01 01 11
pair 1 11 01 01 01
pair 2 01 01 01
pair 3 11 01
pair 4 01
edges [(0, 5), (1, 2), (3, 4)]
component (0, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
component (1, 2) ell,s,R,W,T,filled 2 1 3 5 7 False
component (3, 4) ell,s,R,W,T,filled 2 1 3 5 7 False
W0,X,s,theta 11 12 3 4
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
U total/bad 192 84 min(k,u,S,cap,shared) (2, 0, (1, 3), 1, 0)
fan (0, 2, 4) x (0, 1, 0) y ((1, 0, 0, 0, 0, 0), (0, 0, 0, 0, 1, 0), (1, 0, 0, 0, 1, 0))
fan (0, 1, 3) x (1, 0, 0) y ((0, 1, 0, 0, 0, 0), (0, 0, 0, 1, 0, 0), (0, 1, 0, 1, 0, 0))
fan (1, 4, 5) x (1, 0, 1) y ((0, 0, 1, 1, 0, 0), (1, 0, 0, 0, 1, 1), (1, 0, 1, 1, 1, 1))
fan (2, 3, 5) x (0, 1, 1) y ((0, 0, 1, 0, 1, 0), (0, 1, 0, 1, 0, 1), (0, 1, 1, 1, 1, 1))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 1, 3]
excess = contained fans through u OK
N 9

=== S19 F 2 ===
blocks OK n,m,ell 3 6 6
y (0, 0, 1, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (0, 0, 1), 2: (0, 0, 1)}
y (0, 1, 0, 1, 0, 1) k,rE,dX,rFac 2 2 1 1 geteilt {3: (1, 1, 1), 5: (1, 1, 1)}
y (1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 1, 0), 4: (1, 1, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 2 4 2 1 geteilt {1: (0, 0, 1, 0, 0, 0), 2: (0, 0, 1, 0, 0, 0)}
x (0, 1, 0) k,rE,dX,rFac 3 3 3 2 Dreifachpunkt {0: (1, 1, 0, 0, 0, 0), 2: (0, 0, 1, 0, 1, 0), 5: (1, 1, 1, 0, 1, 0)}
x (0, 1, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {2: (0, 0, 0, 0, 1, 0), 3: (0, 0, 0, 0, 0, 1), 4: (0, 0, 0, 0, 1, 1)}
x (1, 0, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (0, 1, 0, 0, 0, 0), 1: (0, 0, 0, 1, 0, 0), 3: (0, 1, 0, 1, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {1: (0, 0, 1, 1, 0, 0), 4: (1, 0, 0, 0, 1, 1), 5: (1, 0, 1, 1, 1, 1)}
x (1, 1, 0) k,rE,dX,rFac 2 5 1 1 geteilt {0: (1, 0, 0, 0, 0, 0), 4: (1, 0, 0, 0, 0, 0)}
x (1, 1, 1) k,rE,dX,rFac 2 5 1 1 geteilt {3: (0, 1, 0, 1, 0, 1), 5: (0, 1, 0, 1, 0, 1)}
x F OK lines + 100 random
pair 0 01 01 01 11 01
pair 1 11 01 01 01
pair 2 01 01 01
pair 3 01 11
pair 4 01
edges [(0, 4), (1, 2), (3, 5)]
component (0, 4) ell,s,R,W,T,filled 2 1 3 5 7 False
component (1, 2) ell,s,R,W,T,filled 2 1 3 5 7 False
component (3, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
W0,X,s,theta 11 12 3 4
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
U total/bad 192 84 min(k,u,S,cap,shared) (2, 0, (1, 3), 1, 0)
fan (0, 1, 3) x (1, 0, 0) y ((0, 1, 0, 0, 0, 0), (0, 0, 0, 1, 0, 0), (0, 1, 0, 1, 0, 0))
fan (0, 2, 5) x (0, 1, 0) y ((1, 1, 0, 0, 0, 0), (0, 0, 1, 0, 1, 0), (1, 1, 1, 0, 1, 0))
fan (1, 4, 5) x (1, 0, 1) y ((0, 0, 1, 1, 0, 0), (1, 0, 0, 0, 1, 1), (1, 0, 1, 1, 1, 1))
fan (2, 3, 4) x (0, 1, 1) y ((0, 0, 0, 0, 1, 0), (0, 0, 0, 0, 0, 1), (0, 0, 0, 0, 1, 1))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 1, 3]
excess = contained fans through u OK
N 9

=== S20 F 2 ===
blocks OK n,m,ell 3 6 6
y (0, 0, 0, 0, 0, 1) k,rE,dX,rFac 2 2 1 1 geteilt {3: (1, 1, 1), 4: (1, 1, 1)}
y (0, 0, 1, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (0, 0, 1), 2: (0, 0, 1)}
y (1, 1, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 1, 0), 5: (1, 1, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 2 4 2 1 geteilt {1: (0, 0, 1, 0, 0, 0), 2: (0, 0, 1, 0, 0, 0)}
x (0, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (0, 1, 0, 0, 0, 0), 2: (0, 0, 0, 0, 1, 0), 3: (0, 1, 0, 0, 1, 0)}
x (0, 1, 1) k,rE,dX,rFac 3 3 3 2 Dreifachpunkt {2: (0, 0, 1, 0, 1, 0), 4: (1, 0, 0, 1, 0, 1), 5: (1, 0, 1, 1, 1, 1)}
x (1, 0, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (1, 0, 0, 0, 0, 0), 1: (0, 0, 0, 1, 0, 0), 4: (1, 0, 0, 1, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {1: (0, 0, 1, 1, 0, 0), 3: (0, 1, 0, 0, 1, 1), 5: (0, 1, 1, 1, 1, 1)}
x (1, 1, 0) k,rE,dX,rFac 2 5 1 1 geteilt {0: (1, 1, 0, 0, 0, 0), 5: (1, 1, 0, 0, 0, 0)}
x (1, 1, 1) k,rE,dX,rFac 2 5 1 1 geteilt {3: (0, 0, 0, 0, 0, 1), 4: (0, 0, 0, 0, 0, 1)}
x F OK lines + 100 random
pair 0 01 01 01 01 11
pair 1 11 01 01 01
pair 2 01 01 01
pair 3 11 01
pair 4 01
edges [(0, 5), (1, 2), (3, 4)]
component (0, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
component (1, 2) ell,s,R,W,T,filled 2 1 3 5 7 False
component (3, 4) ell,s,R,W,T,filled 2 1 3 5 7 False
W0,X,s,theta 11 12 3 4
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
U total/bad 192 84 min(k,u,S,cap,shared) (2, 0, (1, 4), 1, 0)
fan (0, 1, 4) x (1, 0, 0) y ((1, 0, 0, 0, 0, 0), (0, 0, 0, 1, 0, 0), (1, 0, 0, 1, 0, 0))
fan (0, 2, 3) x (0, 1, 0) y ((0, 1, 0, 0, 0, 0), (0, 0, 0, 0, 1, 0), (0, 1, 0, 0, 1, 0))
fan (1, 3, 5) x (1, 0, 1) y ((0, 0, 1, 1, 0, 0), (0, 1, 0, 0, 1, 1), (0, 1, 1, 1, 1, 1))
fan (2, 4, 5) x (0, 1, 1) y ((0, 0, 1, 0, 1, 0), (1, 0, 0, 1, 0, 1), (1, 0, 1, 1, 1, 1))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 1, 4]
excess = contained fans through u OK
N 9

=== S21 F 2 ===
blocks OK n,m,ell 3 6 6
y (0, 0, 1, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (0, 0, 1), 2: (0, 0, 1)}
y (0, 1, 0, 0, 1, 1) k,rE,dX,rFac 2 2 1 1 geteilt {3: (1, 1, 1), 5: (1, 1, 1)}
y (1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 1, 0), 4: (1, 1, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 2 4 2 1 geteilt {1: (0, 0, 1, 0, 0, 0), 2: (0, 0, 1, 0, 0, 0)}
x (0, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (0, 1, 0, 0, 0, 0), 2: (0, 0, 0, 0, 1, 0), 3: (0, 1, 0, 0, 1, 0)}
x (0, 1, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {2: (0, 0, 1, 0, 1, 0), 4: (1, 0, 0, 1, 0, 1), 5: (1, 0, 1, 1, 1, 1)}
x (1, 0, 0) k,rE,dX,rFac 3 3 3 2 Dreifachpunkt {0: (1, 1, 0, 0, 0, 0), 1: (0, 0, 1, 1, 0, 0), 5: (1, 1, 1, 1, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {1: (0, 0, 0, 1, 0, 0), 3: (0, 0, 0, 0, 0, 1), 4: (0, 0, 0, 1, 0, 1)}
x (1, 1, 0) k,rE,dX,rFac 2 5 1 1 geteilt {0: (1, 0, 0, 0, 0, 0), 4: (1, 0, 0, 0, 0, 0)}
x (1, 1, 1) k,rE,dX,rFac 2 5 1 1 geteilt {3: (0, 1, 0, 0, 1, 1), 5: (0, 1, 0, 0, 1, 1)}
x F OK lines + 100 random
pair 0 01 01 01 11 01
pair 1 11 01 01 01
pair 2 01 01 01
pair 3 01 11
pair 4 01
edges [(0, 4), (1, 2), (3, 5)]
component (0, 4) ell,s,R,W,T,filled 2 1 3 5 7 False
component (1, 2) ell,s,R,W,T,filled 2 1 3 5 7 False
component (3, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
W0,X,s,theta 11 12 3 4
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
U total/bad 192 84 min(k,u,S,cap,shared) (2, 0, (1, 5), 1, 0)
fan (0, 2, 3) x (0, 1, 0) y ((0, 1, 0, 0, 0, 0), (0, 0, 0, 0, 1, 0), (0, 1, 0, 0, 1, 0))
fan (0, 1, 5) x (1, 0, 0) y ((1, 1, 0, 0, 0, 0), (0, 0, 1, 1, 0, 0), (1, 1, 1, 1, 0, 0))
fan (1, 3, 4) x (1, 0, 1) y ((0, 0, 0, 1, 0, 0), (0, 0, 0, 0, 0, 1), (0, 0, 0, 1, 0, 1))
fan (2, 4, 5) x (0, 1, 1) y ((0, 0, 1, 0, 1, 0), (1, 0, 0, 1, 0, 1), (1, 0, 1, 1, 1, 1))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 1, 5]
excess = contained fans through u OK
N 9

=== S22 F 2 ===
blocks OK n,m,ell 3 6 6
y (0, 0, 1, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (0, 0, 1), 2: (0, 0, 1)}
y (0, 1, 0, 1, 1, 1) k,rE,dX,rFac 2 2 1 1 geteilt {4: (1, 1, 1), 5: (1, 1, 1)}
y (1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 1, 0), 3: (1, 1, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 2 4 2 1 geteilt {1: (0, 0, 1, 0, 0, 0), 2: (0, 0, 1, 0, 0, 0)}
x (0, 1, 0) k,rE,dX,rFac 3 3 3 2 Dreifachpunkt {0: (1, 1, 0, 0, 0, 0), 2: (0, 0, 1, 0, 1, 0), 5: (1, 1, 1, 0, 1, 0)}
x (0, 1, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {2: (0, 0, 0, 0, 1, 0), 3: (0, 0, 0, 0, 0, 1), 4: (0, 0, 0, 0, 1, 1)}
x (1, 0, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (0, 1, 0, 0, 0, 0), 1: (0, 0, 0, 1, 0, 0), 4: (0, 1, 0, 1, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {1: (0, 0, 1, 1, 0, 0), 3: (1, 0, 0, 0, 0, 1), 5: (1, 0, 1, 1, 0, 1)}
x (1, 1, 0) k,rE,dX,rFac 2 5 1 1 geteilt {0: (1, 0, 0, 0, 0, 0), 3: (1, 0, 0, 0, 0, 0)}
x (1, 1, 1) k,rE,dX,rFac 2 5 1 1 geteilt {4: (0, 1, 0, 1, 1, 1), 5: (0, 1, 0, 1, 1, 1)}
x F OK lines + 100 random
pair 0 01 01 11 01 01
pair 1 11 01 01 01
pair 2 01 01 01
pair 3 01 01
pair 4 11
edges [(0, 3), (1, 2), (4, 5)]
component (0, 3) ell,s,R,W,T,filled 2 1 3 5 7 False
component (1, 2) ell,s,R,W,T,filled 2 1 3 5 7 False
component (4, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
W0,X,s,theta 11 12 3 4
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
U total/bad 192 84 min(k,u,S,cap,shared) (2, 0, (1, 4), 1, 0)
fan (0, 1, 4) x (1, 0, 0) y ((0, 1, 0, 0, 0, 0), (0, 0, 0, 1, 0, 0), (0, 1, 0, 1, 0, 0))
fan (0, 2, 5) x (0, 1, 0) y ((1, 1, 0, 0, 0, 0), (0, 0, 1, 0, 1, 0), (1, 1, 1, 0, 1, 0))
fan (1, 3, 5) x (1, 0, 1) y ((0, 0, 1, 1, 0, 0), (1, 0, 0, 0, 0, 1), (1, 0, 1, 1, 0, 1))
fan (2, 3, 4) x (0, 1, 1) y ((0, 0, 0, 0, 1, 0), (0, 0, 0, 0, 0, 1), (0, 0, 0, 0, 1, 1))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 1, 4]
excess = contained fans through u OK
N 9

=== S23 F 2 ===
blocks OK n,m,ell 3 6 6
y (0, 0, 1, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (0, 0, 1), 2: (0, 0, 1)}
y (0, 1, 0, 1, 1, 1) k,rE,dX,rFac 2 2 1 1 geteilt {4: (1, 1, 1), 5: (1, 1, 1)}
y (1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 1, 0), 3: (1, 1, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 2 4 2 1 geteilt {1: (0, 0, 1, 0, 0, 0), 2: (0, 0, 1, 0, 0, 0)}
x (0, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (0, 1, 0, 0, 0, 0), 2: (0, 0, 0, 0, 1, 0), 4: (0, 1, 0, 0, 1, 0)}
x (0, 1, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {2: (0, 0, 1, 0, 1, 0), 3: (1, 0, 0, 0, 0, 1), 5: (1, 0, 1, 0, 1, 1)}
x (1, 0, 0) k,rE,dX,rFac 3 3 3 2 Dreifachpunkt {0: (1, 1, 0, 0, 0, 0), 1: (0, 0, 1, 1, 0, 0), 5: (1, 1, 1, 1, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {1: (0, 0, 0, 1, 0, 0), 3: (0, 0, 0, 0, 0, 1), 4: (0, 0, 0, 1, 0, 1)}
x (1, 1, 0) k,rE,dX,rFac 2 5 1 1 geteilt {0: (1, 0, 0, 0, 0, 0), 3: (1, 0, 0, 0, 0, 0)}
x (1, 1, 1) k,rE,dX,rFac 2 5 1 1 geteilt {4: (0, 1, 0, 1, 1, 1), 5: (0, 1, 0, 1, 1, 1)}
x F OK lines + 100 random
pair 0 01 01 11 01 01
pair 1 11 01 01 01
pair 2 01 01 01
pair 3 01 01
pair 4 11
edges [(0, 3), (1, 2), (4, 5)]
component (0, 3) ell,s,R,W,T,filled 2 1 3 5 7 False
component (1, 2) ell,s,R,W,T,filled 2 1 3 5 7 False
component (4, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
W0,X,s,theta 11 12 3 4
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
U total/bad 192 84 min(k,u,S,cap,shared) (2, 0, (1, 5), 1, 0)
fan (0, 2, 4) x (0, 1, 0) y ((0, 1, 0, 0, 0, 0), (0, 0, 0, 0, 1, 0), (0, 1, 0, 0, 1, 0))
fan (0, 1, 5) x (1, 0, 0) y ((1, 1, 0, 0, 0, 0), (0, 0, 1, 1, 0, 0), (1, 1, 1, 1, 0, 0))
fan (1, 3, 4) x (1, 0, 1) y ((0, 0, 0, 1, 0, 0), (0, 0, 0, 0, 0, 1), (0, 0, 0, 1, 0, 1))
fan (2, 3, 5) x (0, 1, 1) y ((0, 0, 1, 0, 1, 0), (1, 0, 0, 0, 0, 1), (1, 0, 1, 0, 1, 1))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 1, 5]
excess = contained fans through u OK
N 9

=== S24 F 2 ===
blocks OK n,m,ell 3 6 6
y (0, 0, 0, 0, 1, 0) k,rE,dX,rFac 2 2 1 1 geteilt {2: (0, 1, 1), 3: (0, 1, 1)}
y (0, 0, 1, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (1, 0, 1), 4: (1, 0, 1)}
y (1, 1, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 1, 0), 5: (1, 1, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 3 3 3 2 Dreifachpunkt {1: (0, 0, 1, 1, 0, 0), 2: (0, 0, 0, 0, 1, 1), 5: (0, 0, 1, 1, 1, 1)}
x (0, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (1, 0, 0, 0, 0, 0), 2: (0, 0, 0, 0, 0, 1), 4: (1, 0, 0, 0, 0, 1)}
x (0, 1, 1) k,rE,dX,rFac 2 5 1 1 geteilt {2: (0, 0, 0, 0, 1, 0), 3: (0, 0, 0, 0, 1, 0)}
x (1, 0, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (0, 1, 0, 0, 0, 0), 1: (0, 0, 0, 1, 0, 0), 3: (0, 1, 0, 1, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 2 4 2 1 geteilt {1: (0, 0, 1, 0, 0, 0), 4: (0, 0, 1, 0, 0, 0)}
x (1, 1, 0) k,rE,dX,rFac 2 5 1 1 geteilt {0: (1, 1, 0, 0, 0, 0), 5: (1, 1, 0, 0, 0, 0)}
x (1, 1, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {3: (0, 1, 0, 1, 1, 0), 4: (1, 0, 1, 0, 0, 1), 5: (1, 1, 1, 1, 1, 1)}
x F OK lines + 100 random
pair 0 01 01 01 01 11
pair 1 01 01 11 01
pair 2 11 01 01
pair 3 01 01
pair 4 01
edges [(0, 5), (1, 4), (2, 3)]
component (0, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
component (1, 4) ell,s,R,W,T,filled 2 1 3 5 7 False
component (2, 3) ell,s,R,W,T,filled 2 1 3 5 7 False
W0,X,s,theta 11 12 3 4
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
U total/bad 192 84 min(k,u,S,cap,shared) (2, 0, (1, 3), 1, 0)
fan (0, 2, 4) x (0, 1, 0) y ((1, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 1), (1, 0, 0, 0, 0, 1))
fan (0, 1, 3) x (1, 0, 0) y ((0, 1, 0, 0, 0, 0), (0, 0, 0, 1, 0, 0), (0, 1, 0, 1, 0, 0))
fan (1, 2, 5) x (0, 0, 1) y ((0, 0, 1, 1, 0, 0), (0, 0, 0, 0, 1, 1), (0, 0, 1, 1, 1, 1))
fan (3, 4, 5) x (1, 1, 1) y ((0, 1, 0, 1, 1, 0), (1, 0, 1, 0, 0, 1), (1, 1, 1, 1, 1, 1))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 1, 3]
excess = contained fans through u OK
N 9

=== S25 F 2 ===
blocks OK n,m,ell 3 6 6
y (0, 0, 0, 0, 1, 0) k,rE,dX,rFac 2 2 1 1 geteilt {2: (0, 1, 1), 3: (0, 1, 1)}
y (0, 0, 1, 1, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (1, 0, 1), 5: (1, 0, 1)}
y (1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 1, 0), 4: (1, 1, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 3 3 3 2 Dreifachpunkt {1: (0, 0, 1, 0, 0, 0), 2: (0, 0, 0, 0, 0, 1), 4: (0, 0, 1, 0, 0, 1)}
x (0, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (1, 1, 0, 0, 0, 0), 2: (0, 0, 0, 0, 1, 1), 5: (1, 1, 0, 0, 1, 1)}
x (0, 1, 1) k,rE,dX,rFac 2 5 1 1 geteilt {2: (0, 0, 0, 0, 1, 0), 3: (0, 0, 0, 0, 1, 0)}
x (1, 0, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (0, 1, 0, 0, 0, 0), 1: (0, 0, 0, 1, 0, 0), 3: (0, 1, 0, 1, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 2 4 2 1 geteilt {1: (0, 0, 1, 1, 0, 0), 5: (0, 0, 1, 1, 0, 0)}
x (1, 1, 0) k,rE,dX,rFac 2 5 1 1 geteilt {0: (1, 0, 0, 0, 0, 0), 4: (1, 0, 0, 0, 0, 0)}
x (1, 1, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {3: (0, 1, 0, 1, 1, 0), 4: (1, 0, 1, 0, 0, 1), 5: (1, 1, 1, 1, 1, 1)}
x F OK lines + 100 random
pair 0 01 01 01 11 01
pair 1 01 01 01 11
pair 2 11 01 01
pair 3 01 01
pair 4 01
edges [(0, 4), (1, 5), (2, 3)]
component (0, 4) ell,s,R,W,T,filled 2 1 3 5 7 False
component (1, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
component (2, 3) ell,s,R,W,T,filled 2 1 3 5 7 False
W0,X,s,theta 11 12 3 4
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
U total/bad 192 84 min(k,u,S,cap,shared) (2, 0, (1, 3), 1, 0)
fan (0, 1, 3) x (1, 0, 0) y ((0, 1, 0, 0, 0, 0), (0, 0, 0, 1, 0, 0), (0, 1, 0, 1, 0, 0))
fan (0, 2, 5) x (0, 1, 0) y ((1, 1, 0, 0, 0, 0), (0, 0, 0, 0, 1, 1), (1, 1, 0, 0, 1, 1))
fan (1, 2, 4) x (0, 0, 1) y ((0, 0, 1, 0, 0, 0), (0, 0, 0, 0, 0, 1), (0, 0, 1, 0, 0, 1))
fan (3, 4, 5) x (1, 1, 1) y ((0, 1, 0, 1, 1, 0), (1, 0, 1, 0, 0, 1), (1, 1, 1, 1, 1, 1))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 1, 3]
excess = contained fans through u OK
N 9

=== S26 F 2 ===
blocks OK n,m,ell 3 6 6
y (0, 0, 0, 0, 1, 0) k,rE,dX,rFac 2 2 1 1 geteilt {2: (0, 1, 1), 4: (0, 1, 1)}
y (0, 0, 1, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (1, 0, 1), 3: (1, 0, 1)}
y (1, 1, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 1, 0), 5: (1, 1, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 3 3 3 2 Dreifachpunkt {1: (0, 0, 1, 1, 0, 0), 2: (0, 0, 0, 0, 1, 1), 5: (0, 0, 1, 1, 1, 1)}
x (0, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (0, 1, 0, 0, 0, 0), 2: (0, 0, 0, 0, 0, 1), 3: (0, 1, 0, 0, 0, 1)}
x (0, 1, 1) k,rE,dX,rFac 2 4 2 1 geteilt {2: (0, 0, 0, 0, 1, 0), 4: (0, 0, 0, 0, 1, 0)}
x (1, 0, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (1, 0, 0, 0, 0, 0), 1: (0, 0, 0, 1, 0, 0), 4: (1, 0, 0, 1, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 2 5 1 1 geteilt {1: (0, 0, 1, 0, 0, 0), 3: (0, 0, 1, 0, 0, 0)}
x (1, 1, 0) k,rE,dX,rFac 2 5 1 1 geteilt {0: (1, 1, 0, 0, 0, 0), 5: (1, 1, 0, 0, 0, 0)}
x (1, 1, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {3: (0, 1, 1, 0, 0, 1), 4: (1, 0, 0, 1, 1, 0), 5: (1, 1, 1, 1, 1, 1)}
x F OK lines + 100 random
pair 0 01 01 01 01 11
pair 1 01 11 01 01
pair 2 01 11 01
pair 3 01 01
pair 4 01
edges [(0, 5), (1, 3), (2, 4)]
component (0, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
component (1, 3) ell,s,R,W,T,filled 2 1 3 5 7 False
component (2, 4) ell,s,R,W,T,filled 2 1 3 5 7 False
W0,X,s,theta 11 12 3 4
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
U total/bad 192 84 min(k,u,S,cap,shared) (2, 0, (1, 4), 1, 0)
fan (0, 1, 4) x (1, 0, 0) y ((1, 0, 0, 0, 0, 0), (0, 0, 0, 1, 0, 0), (1, 0, 0, 1, 0, 0))
fan (0, 2, 3) x (0, 1, 0) y ((0, 1, 0, 0, 0, 0), (0, 0, 0, 0, 0, 1), (0, 1, 0, 0, 0, 1))
fan (1, 2, 5) x (0, 0, 1) y ((0, 0, 1, 1, 0, 0), (0, 0, 0, 0, 1, 1), (0, 0, 1, 1, 1, 1))
fan (3, 4, 5) x (1, 1, 1) y ((0, 1, 1, 0, 0, 1), (1, 0, 0, 1, 1, 0), (1, 1, 1, 1, 1, 1))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 1, 4]
excess = contained fans through u OK
N 9

=== S27 F 2 ===
blocks OK n,m,ell 3 6 6
y (0, 0, 0, 0, 1, 1) k,rE,dX,rFac 2 2 1 1 geteilt {2: (0, 1, 1), 5: (0, 1, 1)}
y (0, 0, 1, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (1, 0, 1), 3: (1, 0, 1)}
y (1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 1, 0), 4: (1, 1, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 3 3 3 2 Dreifachpunkt {1: (0, 0, 0, 1, 0, 0), 2: (0, 0, 0, 0, 1, 0), 4: (0, 0, 0, 1, 1, 0)}
x (0, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (0, 1, 0, 0, 0, 0), 2: (0, 0, 0, 0, 0, 1), 3: (0, 1, 0, 0, 0, 1)}
x (0, 1, 1) k,rE,dX,rFac 2 4 2 1 geteilt {2: (0, 0, 0, 0, 1, 1), 5: (0, 0, 0, 0, 1, 1)}
x (1, 0, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (1, 1, 0, 0, 0, 0), 1: (0, 0, 1, 1, 0, 0), 5: (1, 1, 1, 1, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 2 5 1 1 geteilt {1: (0, 0, 1, 0, 0, 0), 3: (0, 0, 1, 0, 0, 0)}
x (1, 1, 0) k,rE,dX,rFac 2 5 1 1 geteilt {0: (1, 0, 0, 0, 0, 0), 4: (1, 0, 0, 0, 0, 0)}
x (1, 1, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {3: (0, 1, 1, 0, 0, 1), 4: (1, 0, 0, 1, 1, 0), 5: (1, 1, 1, 1, 1, 1)}
x F OK lines + 100 random
pair 0 01 01 01 11 01
pair 1 01 11 01 01
pair 2 01 01 11
pair 3 01 01
pair 4 01
edges [(0, 4), (1, 3), (2, 5)]
component (0, 4) ell,s,R,W,T,filled 2 1 3 5 7 False
component (1, 3) ell,s,R,W,T,filled 2 1 3 5 7 False
component (2, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
W0,X,s,theta 11 12 3 4
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
U total/bad 192 84 min(k,u,S,cap,shared) (2, 0, (1, 5), 1, 0)
fan (0, 2, 3) x (0, 1, 0) y ((0, 1, 0, 0, 0, 0), (0, 0, 0, 0, 0, 1), (0, 1, 0, 0, 0, 1))
fan (0, 1, 5) x (1, 0, 0) y ((1, 1, 0, 0, 0, 0), (0, 0, 1, 1, 0, 0), (1, 1, 1, 1, 0, 0))
fan (1, 2, 4) x (0, 0, 1) y ((0, 0, 0, 1, 0, 0), (0, 0, 0, 0, 1, 0), (0, 0, 0, 1, 1, 0))
fan (3, 4, 5) x (1, 1, 1) y ((0, 1, 1, 0, 0, 1), (1, 0, 0, 1, 1, 0), (1, 1, 1, 1, 1, 1))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 1, 5]
excess = contained fans through u OK
N 9

=== S28 F 2 ===
blocks OK n,m,ell 3 6 6
y (0, 0, 0, 0, 1, 0) k,rE,dX,rFac 2 2 1 1 geteilt {2: (0, 1, 1), 4: (0, 1, 1)}
y (0, 0, 1, 1, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (1, 0, 1), 5: (1, 0, 1)}
y (1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 1, 0), 3: (1, 1, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 3 3 3 2 Dreifachpunkt {1: (0, 0, 0, 1, 0, 0), 2: (0, 0, 0, 0, 0, 1), 3: (0, 0, 0, 1, 0, 1)}
x (0, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (1, 1, 0, 0, 0, 0), 2: (0, 0, 0, 0, 1, 1), 5: (1, 1, 0, 0, 1, 1)}
x (0, 1, 1) k,rE,dX,rFac 2 5 1 1 geteilt {2: (0, 0, 0, 0, 1, 0), 4: (0, 0, 0, 0, 1, 0)}
x (1, 0, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (0, 1, 0, 0, 0, 0), 1: (0, 0, 1, 0, 0, 0), 4: (0, 1, 1, 0, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 2 4 2 1 geteilt {1: (0, 0, 1, 1, 0, 0), 5: (0, 0, 1, 1, 0, 0)}
x (1, 1, 0) k,rE,dX,rFac 2 5 1 1 geteilt {0: (1, 0, 0, 0, 0, 0), 3: (1, 0, 0, 0, 0, 0)}
x (1, 1, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {3: (1, 0, 0, 1, 0, 1), 4: (0, 1, 1, 0, 1, 0), 5: (1, 1, 1, 1, 1, 1)}
x F OK lines + 100 random
pair 0 01 01 11 01 01
pair 1 01 01 01 11
pair 2 01 11 01
pair 3 01 01
pair 4 01
edges [(0, 3), (1, 5), (2, 4)]
component (0, 3) ell,s,R,W,T,filled 2 1 3 5 7 False
component (1, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
component (2, 4) ell,s,R,W,T,filled 2 1 3 5 7 False
W0,X,s,theta 11 12 3 4
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
U total/bad 192 84 min(k,u,S,cap,shared) (2, 0, (1, 4), 1, 0)
fan (0, 1, 4) x (1, 0, 0) y ((0, 1, 0, 0, 0, 0), (0, 0, 1, 0, 0, 0), (0, 1, 1, 0, 0, 0))
fan (0, 2, 5) x (0, 1, 0) y ((1, 1, 0, 0, 0, 0), (0, 0, 0, 0, 1, 1), (1, 1, 0, 0, 1, 1))
fan (1, 2, 3) x (0, 0, 1) y ((0, 0, 0, 1, 0, 0), (0, 0, 0, 0, 0, 1), (0, 0, 0, 1, 0, 1))
fan (3, 4, 5) x (1, 1, 1) y ((1, 0, 0, 1, 0, 1), (0, 1, 1, 0, 1, 0), (1, 1, 1, 1, 1, 1))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 1, 4]
excess = contained fans through u OK
N 9

=== S29 F 2 ===
blocks OK n,m,ell 3 6 6
y (0, 0, 0, 0, 1, 1) k,rE,dX,rFac 2 2 1 1 geteilt {2: (0, 1, 1), 5: (0, 1, 1)}
y (0, 0, 1, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {1: (1, 0, 1), 4: (1, 0, 1)}
y (1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (1, 1, 0), 3: (1, 1, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 3 3 3 2 Dreifachpunkt {1: (0, 0, 0, 1, 0, 0), 2: (0, 0, 0, 0, 0, 1), 3: (0, 0, 0, 1, 0, 1)}
x (0, 1, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (0, 1, 0, 0, 0, 0), 2: (0, 0, 0, 0, 1, 0), 4: (0, 1, 0, 0, 1, 0)}
x (0, 1, 1) k,rE,dX,rFac 2 4 2 1 geteilt {2: (0, 0, 0, 0, 1, 1), 5: (0, 0, 0, 0, 1, 1)}
x (1, 0, 0) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {0: (1, 1, 0, 0, 0, 0), 1: (0, 0, 1, 1, 0, 0), 5: (1, 1, 1, 1, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 2 5 1 1 geteilt {1: (0, 0, 1, 0, 0, 0), 4: (0, 0, 1, 0, 0, 0)}
x (1, 1, 0) k,rE,dX,rFac 2 5 1 1 geteilt {0: (1, 0, 0, 0, 0, 0), 3: (1, 0, 0, 0, 0, 0)}
x (1, 1, 1) k,rE,dX,rFac 3 4 2 2 Dreifachpunkt {3: (1, 0, 0, 1, 0, 1), 4: (0, 1, 1, 0, 1, 0), 5: (1, 1, 1, 1, 1, 1)}
x F OK lines + 100 random
pair 0 01 01 11 01 01
pair 1 01 01 11 01
pair 2 01 01 11
pair 3 01 01
pair 4 01
edges [(0, 3), (1, 4), (2, 5)]
component (0, 3) ell,s,R,W,T,filled 2 1 3 5 7 False
component (1, 4) ell,s,R,W,T,filled 2 1 3 5 7 False
component (2, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
W0,X,s,theta 11 12 3 4
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 1
U total/bad 192 84 min(k,u,S,cap,shared) (2, 0, (1, 5), 1, 0)
fan (0, 2, 4) x (0, 1, 0) y ((0, 1, 0, 0, 0, 0), (0, 0, 0, 0, 1, 0), (0, 1, 0, 0, 1, 0))
fan (0, 1, 5) x (1, 0, 0) y ((1, 1, 0, 0, 0, 0), (0, 0, 1, 1, 0, 0), (1, 1, 1, 1, 0, 0))
fan (1, 2, 3) x (0, 0, 1) y ((0, 0, 0, 1, 0, 0), (0, 0, 0, 0, 0, 1), (0, 0, 0, 1, 0, 1))
fan (3, 4, 5) x (1, 1, 1) y ((1, 0, 0, 1, 0, 1), (0, 1, 1, 0, 1, 0), (1, 1, 1, 1, 1, 1))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 1, 5]
excess = contained fans through u OK
N 9

=== K24 F 2 ===
blocks OK n,m,ell 3 24 25
y (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1) k,rE,dX,rFac 2 2 1 1 geteilt {21: (1, 1, 1), 22: (1, 1, 1)}
y (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0) k,rE,dX,rFac 2 2 1 1 geteilt {20: (0, 1, 1), 23: (0, 1, 1)}
y (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {18: (1, 0, 0), 19: (1, 0, 0)}
y (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {15: (1, 1, 1), 16: (1, 1, 1)}
y (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {14: (0, 1, 1), 17: (0, 1, 1)}
y (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {12: (1, 0, 0), 13: (1, 0, 0)}
y (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {9: (1, 1, 1), 10: (1, 1, 1)}
y (0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {8: (1, 0, 1), 11: (1, 0, 1)}
y (0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {6: (0, 1, 0), 7: (0, 1, 0)}
y (0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {3: (1, 1, 1), 4: (1, 1, 1)}
y (0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {2: (1, 0, 1), 5: (1, 0, 1)}
y (1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0) k,rE,dX,rFac 2 2 1 1 geteilt {0: (0, 1, 0), 1: (0, 1, 0)}
y F OK lines + 100 random
x (0, 0, 1) k,rE,dX,rFac 12 16 8 8 Mehrfachpunkt {0: (0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 2: (0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 3: (0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 6: (0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 8: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 9: (0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 12: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 14: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0), 15: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0), 18: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0), 20: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0), 21: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0)}
x (0, 1, 0) k,rE,dX,rFac 11 17 7 7 Mehrfachpunkt {0: (1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 1: (1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 6: (0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 7: (0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 13: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0), 14: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0), 16: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0), 19: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0), 20: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0), 22: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0), 24: (0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)}
x (0, 1, 1) k,rE,dX,rFac 10 17 7 6 Mehrfachpunkt {0: (1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 4: (0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 5: (1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 6: (0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 10: (0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 11: (0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 14: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0), 17: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0), 20: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0), 23: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0)}
x (1, 0, 0) k,rE,dX,rFac 11 17 7 7 Mehrfachpunkt {1: (0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 2: (0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 4: (0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 7: (0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 8: (0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 10: (0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 12: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 13: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 18: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0), 19: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0), 24: (0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0)}
x (1, 0, 1) k,rE,dX,rFac 10 17 7 6 Mehrfachpunkt {2: (0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 5: (0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 8: (0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 11: (0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 12: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 16: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0), 17: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0), 18: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0), 22: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1), 23: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 1)}
x (1, 1, 0) k,rE,dX,rFac 13 15 9 9 Mehrfachpunkt {1: (1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 3: (0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 5: (1, 1, 1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 7: (0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 9: (0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 11: (0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 13: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0), 15: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0), 17: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 0, 0, 0), 19: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0), 21: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1), 23: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 1), 24: (0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0)}
x (1, 1, 1) k,rE,dX,rFac 8 19 5 4 Mehrfachpunkt {3: (0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 4: (0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 9: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 10: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 15: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0), 16: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0), 21: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1), 22: (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1)}
x F OK lines + 100 random
pair 0 11 01 01 01 01 02 01 01 01 01 01 01 01 02 01 01 01 01 01 02 01 01 01 01
pair 1 01 01 01 01 01 02 01 01 01 01 01 02 01 01 01 01 01 02 01 01 01 01 02
pair 2 01 01 11 01 01 02 01 01 01 02 01 01 01 01 01 02 01 01 01 01 01 01
pair 3 11 01 01 01 01 02 01 01 01 01 01 02 01 01 01 01 01 02 01 01 01
pair 4 01 01 01 01 01 02 01 01 01 01 01 01 01 01 01 01 01 01 01 01
pair 5 01 01 01 01 01 02 01 01 01 01 01 02 01 01 01 01 01 02 01
pair 6 11 01 01 01 01 01 01 02 01 01 01 01 01 02 01 01 01 01
pair 7 01 01 01 01 01 02 01 01 01 01 01 02 01 01 01 01 02
pair 8 01 01 11 02 01 01 01 01 01 02 01 01 01 01 01 01
pair 9 11 01 01 01 01 02 01 01 01 01 01 02 01 01 01
pair 10 01 01 01 01 01 01 01 01 01 01 01 01 01 01
pair 11 01 01 01 01 01 02 01 01 01 01 01 02 01
pair 12 11 01 01 01 01 02 01 01 01 01 01 01
pair 13 01 01 01 01 01 02 01 01 01 01 02
pair 14 01 01 11 01 01 02 01 01 01 01
pair 15 11 01 01 01 01 02 01 01 01
pair 16 01 01 01 01 01 02 01 01
pair 17 01 01 01 01 01 02 01
pair 18 11 01 01 01 01 01
pair 19 01 01 01 01 02
pair 20 01 01 11 01
pair 21 11 01 01
pair 22 01 01
pair 23 01
edges [(0, 1), (2, 5), (3, 4), (6, 7), (8, 11), (9, 10), (12, 13), (14, 17), (15, 16), (18, 19), (20, 23), (21, 22)]
component (0, 1) ell,s,R,W,T,filled 2 1 3 5 7 False
component (2, 5) ell,s,R,W,T,filled 2 1 3 5 7 False
component (3, 4) ell,s,R,W,T,filled 2 1 3 5 7 False
component (6, 7) ell,s,R,W,T,filled 2 1 3 5 7 False
component (8, 11) ell,s,R,W,T,filled 2 1 3 5 7 False
component (9, 10) ell,s,R,W,T,filled 2 1 3 5 7 False
component (12, 13) ell,s,R,W,T,filled 2 1 3 5 7 False
component (14, 17) ell,s,R,W,T,filled 2 1 3 5 7 False
component (15, 16) ell,s,R,W,T,filled 2 1 3 5 7 False
component (18, 19) ell,s,R,W,T,filled 2 1 3 5 7 False
component (20, 23) ell,s,R,W,T,filled 2 1 3 5 7 False
component (21, 22) ell,s,R,W,T,filled 2 1 3 5 7 False
component (24,) ell,s,R,W,T,filled 1 0 2 3 4 False
W0,X,s,theta 47 47 12 16
u 0 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 524288
u 1 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 524288
u 2 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 524288
u 3 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 524288
u 4 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 524288
u 5 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 524288
u 6 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 524288
u 7 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 524288
u 8 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 524288
u 9 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 524288
u 10 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 524288
u 11 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 524288
u 12 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 524288
u 13 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 524288
u 14 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 524288
u 15 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 524288
u 16 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 524288
u 17 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 524288
u 18 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 524288
u 19 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 524288
u 20 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 524288
u 21 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 524288
u 22 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 524288
u 23 full cap/shared 3 1 local bad by size [0, 0, 2, 6, 5, 1] weight 524288
u 24 full cap/shared 0 0 local bad by size [0] weight 16777216
U total/bad 419430400 176160768 min(k,u,S,cap,shared) (2, 0, (2, 3), 1, 0)
fan (0, 2, 3) x (0, 0, 1) y ((0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), (0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0))
fan (0, 4, 5) x (0, 1, 1) y ((1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), (0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), (1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0))
fan (1, 2, 4) x (1, 0, 0) y ((0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), (0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), (0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0))
fan (1, 3, 5) x (1, 1, 0) y ((1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), (0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), (1, 1, 1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0))
group (0, 1, 2, 3, 4, 5) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
minimum witness fan [0, 2, 3]
fan (6, 8, 9) x (0, 0, 1) y ((0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0))
fan (6, 10, 11) x (0, 1, 1) y ((0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0))
fan (7, 8, 10) x (1, 0, 0) y ((0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0))
fan (7, 9, 11) x (1, 1, 0) y ((0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0))
group (6, 7, 8, 9, 10, 11) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
fan (12, 14, 15) x (0, 0, 1) y ((0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0))
fan (12, 16, 17) x (1, 0, 1) y ((0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0))
fan (13, 14, 16) x (0, 1, 0) y ((0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0))
fan (13, 15, 17) x (1, 1, 0) y ((0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 0, 0, 0))
group (12, 13, 14, 15, 16, 17) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
fan (18, 20, 21) x (0, 0, 1) y ((0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0), (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0))
fan (18, 22, 23) x (1, 0, 1) y ((0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1), (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 1))
fan (19, 20, 22) x (0, 1, 0) y ((0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0), (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0), (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0))
fan (19, 21, 23) x (1, 1, 0) y ((0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0), (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1), (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 1))
group (18, 19, 20, 21, 22, 23) nullity/pairs/fans 7 3 4 sum AB zero True sum pairs + fans = all AB coordinates True
excess = contained fans through u OK
N 38

=== AE F 3 ===
Brent OK products [3, 13, 16, 17, 18, 23, 24, 26]
blocks OK n,m,ell 4 5 8
y (0, 0, 0, 1, 1) k,rE,dX,rFac 2 3 1 1 geteilt {2: (1, 0, 1, 0), 3: (1, 0, 1, 0)}
y (0, 0, 0, 1, 2) k,rE,dX,rFac 2 3 1 1 geteilt {4: (1, 0, 2, 0), 7: (1, 0, 2, 0)}
y (0, 0, 1, 0, 1) k,rE,dX,rFac 2 3 1 1 geteilt {1: (0, 1, 1, 0), 4: (0, 1, 1, 0)}
y (0, 0, 1, 0, 2) k,rE,dX,rFac 2 3 1 1 geteilt {2: (0, 1, 2, 0), 5: (0, 1, 2, 0)}
y (0, 0, 1, 1, 0) k,rE,dX,rFac 2 3 1 1 geteilt {2: (1, 1, 0, 0), 4: (1, 1, 0, 0)}
y (0, 1, 0, 0, 1) k,rE,dX,rFac 2 3 1 1 geteilt {5: (0, 1, 0, 1), 6: (0, 1, 0, 1)}
y (0, 1, 0, 0, 2) k,rE,dX,rFac 2 3 1 1 geteilt {0: (0, 1, 0, 2), 1: (0, 1, 0, 2)}
y (0, 1, 1, 0, 0) k,rE,dX,rFac 2 3 1 1 geteilt {1: (0, 0, 1, 1), 5: (0, 0, 1, 1)}
y (1, 0, 0, 0, 1) k,rE,dX,rFac 2 3 1 1 geteilt {0: (1, 0, 0, 2), 7: (1, 0, 0, 2)}
y (1, 0, 0, 0, 2) k,rE,dX,rFac 2 3 1 1 geteilt {3: (1, 0, 0, 1), 6: (1, 0, 0, 1)}
y (1, 0, 0, 1, 0) k,rE,dX,rFac 2 3 1 1 geteilt {3: (0, 0, 1, 2), 7: (0, 0, 1, 2)}
y (1, 1, 0, 0, 0) k,rE,dX,rFac 2 3 1 1 geteilt {0: (1, 2, 0, 0), 6: (1, 2, 0, 0)}
y F OK lines + 100 random
x (0, 0, 1, 1) k,rE,dX,rFac 2 4 1 1 geteilt {1: (0, 1, 1, 0, 0), 5: (0, 1, 1, 0, 0)}
x (0, 0, 1, 2) k,rE,dX,rFac 2 4 1 1 geteilt {3: (1, 0, 0, 1, 0), 7: (1, 0, 0, 1, 0)}
x (0, 1, 0, 1) k,rE,dX,rFac 2 4 1 1 geteilt {5: (0, 1, 0, 0, 1), 6: (0, 1, 0, 0, 1)}
x (0, 1, 0, 2) k,rE,dX,rFac 2 4 1 1 geteilt {0: (0, 1, 0, 0, 2), 1: (0, 1, 0, 0, 2)}
x (0, 1, 1, 0) k,rE,dX,rFac 2 4 1 1 geteilt {1: (0, 0, 1, 0, 1), 4: (0, 0, 1, 0, 1)}
x (0, 1, 2, 0) k,rE,dX,rFac 2 4 1 1 geteilt {2: (0, 0, 1, 0, 2), 5: (0, 0, 1, 0, 2)}
x (1, 0, 0, 1) k,rE,dX,rFac 2 4 1 1 geteilt {3: (1, 0, 0, 0, 2), 6: (1, 0, 0, 0, 2)}
x (1, 0, 0, 2) k,rE,dX,rFac 2 4 1 1 geteilt {0: (1, 0, 0, 0, 1), 7: (1, 0, 0, 0, 1)}
x (1, 0, 1, 0) k,rE,dX,rFac 2 4 1 1 geteilt {2: (0, 0, 0, 1, 1), 3: (0, 0, 0, 1, 1)}
x (1, 0, 2, 0) k,rE,dX,rFac 2 4 1 1 geteilt {4: (0, 0, 0, 1, 2), 7: (0, 0, 0, 1, 2)}
x (1, 1, 0, 0) k,rE,dX,rFac 2 4 1 1 geteilt {2: (0, 0, 1, 1, 0), 4: (0, 0, 1, 1, 0)}
x (1, 2, 0, 0) k,rE,dX,rFac 2 4 1 1 geteilt {0: (1, 1, 0, 0, 0), 6: (1, 1, 0, 0, 0)}
x F OK lines + 100 random
pair 0 11 00 00 00 00 11 11
pair 1 00 00 11 11 00 00
pair 2 11 11 11 00 00
pair 3 00 00 11 11
pair 4 00 00 11
pair 5 11 00
pair 6 00
edges [(0, 1), (0, 6), (0, 7), (1, 4), (1, 5), (2, 3), (2, 4), (2, 5), (3, 6), (3, 7), (4, 7), (5, 6)]
component (0, 1, 2, 3, 4, 5, 6, 7) ell,s,R,W,T,filled 8 12 5 12 20 True
W0,X,s,theta 12 12 12 0
u 0 full cap/shared 3 3 local bad by size [0, 0, 0, 0, 0, 0, 0, 0] weight 1
u 1 full cap/shared 3 3 local bad by size [0, 0, 0, 0, 0, 0, 0, 0] weight 1
u 2 full cap/shared 3 3 local bad by size [0, 0, 0, 0, 0, 0, 0, 0] weight 1
u 3 full cap/shared 3 3 local bad by size [0, 0, 0, 0, 0, 0, 0, 0] weight 1
u 4 full cap/shared 3 3 local bad by size [0, 0, 0, 0, 0, 0, 0, 0] weight 1
u 5 full cap/shared 3 3 local bad by size [0, 0, 0, 0, 0, 0, 0, 0] weight 1
u 6 full cap/shared 3 3 local bad by size [0, 0, 0, 0, 0, 0, 0, 0] weight 1
u 7 full cap/shared 3 3 local bad by size [0, 0, 0, 0, 0, 0, 0, 0] weight 1
U total/bad 1024 0 min(k,u,S,cap,shared) None
N 8
```
