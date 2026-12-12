Außerhalb der Stufen, ungeprüft, kein Status.

# Pappus-Verfahren über weiteren Körpern

**gerechnet (Programm)** — Der Pappus-Bau liefert über **ℚ ein Verfahren für ⟨3,2,15⟩ mit 74 Produkten**. Das [rationale Zertifikat](3x2x15-r74-q.json) erfüllt alle 8 100 Brent-Gleichungen. Die Rechnung mit ganzen Zahlen nach Nennerbeseitigung stimmt ebenfalls. Über GF(5), GF(7), GF(9) und GF(101) ergibt sich dieselbe Länge. In der Suche für m = 9 bis 14 gab es keinen Treffer, auch bei m = 9 über GF(4).

## Festgehaltene Verfahren · gerechnet (Programm)

| JSON | Körper | Bau | m | r | Brent | Fehler |
|---|---|---|---:|---:|---:|---:|
| [compact](3x2x15-r74-gf3.json) | GF(3) | Zeilenrelation | 15 | 74 | 8 100 | 0 |
| [compact](3x2x15-r74-gf4.json) | GF(4) | Zeilenrelation | 15 | 74 | 8 100 | 0 |
| [linked](3x2x16-r79-gf3.json) | GF(3) | Zusatzterm | 16 | 79 | 9 216 | 0 |
| [linked](3x2x16-r79-gf4.json) | GF(4) | Zusatzterm | 16 | 79 | 9 216 | 0 |

Die Verfahren stammen aus `codex-schlupfsuche.py`, jeweils aus dem gekürzten Pappus-Kern C7-1. Die Dateien verwenden das Schema von `3x2x16-r79-pappus.json`. Die drei Matrizen u, v, w haben die Form 3×2, 2×m, 3×m. Der eigene Prüfer liest die Dateien neu, expandiert die Produkte der von null verschiedenen Koeffizienten und vergleicht **alle** Einträge mit δᵢₛ δⱼₖ δₗₜ für die Indizes (i,j), (k,l), (s,t). Die vollständigen SHA-256-Werte stehen in der Rohausgabe.

Für GF(3) läuft zusätzlich `begleitchat-pruefung-json.py` mit allen Matrixeinheitenpaaren und je 200 Zufallstests. In GF(4) bedeutet 2 das Element X und 3 das Element X+1 bei X² = X+1. Der eigene Prüfer verwendet XOR und die zyklische Gruppe der drei von null verschiedenen Elemente.

## Weitere Körper · gerechnet (Programm)

| Körper | t, v | dim P₁,P₂,P₃ im Kern | dim(W + Q) | ε, σ | nach Kopplung ε, σ | m, r | Brent-Fehler |
|---|---|---|---:|---|---|---|---:|
| GF(5) | 2, 2 | 5, 5, 5 | 23 | 1, 1 | 2, 0 | 15, 74 | 0 |
| GF(7) | 2, 2 | 5, 5, 5 | 23 | 1, 1 | 2, 0 | 15, 74 | 0 |
| GF(9) | 2, 2 sowie X, 2 | 5, 5, 5 | 23 | 1, 1 | 2, 0 | 15, 74 | 0 |
| GF(101) | 2, 2 | 5, 5, 5 | 23 | 1, 1 | 2, 0 | 15, 74 | 0 |
| ℚ | 2, 2 | 5, 5, 5 | 23 | 1, 1 | 2, 0 | 15, 74 | 0 |

**Einbettung.** Die Geraden tragen Aᵢ, Bⱼ, Cᵢ₊ⱼ mit Indizes modulo drei. Auf der Geraden 00 stehen e₁, e₂, e₁+e₂. Auf 11 stehen A₁ = (0,0,1), B₁ = (1,t,1) und C₂ = (v,tv,1). Schnitt der Geraden B₀C₂ und B₁C₀ liefert A₂, Schnitt von A₀C₂ und A₁C₀ liefert B₂, Schnitt von A₀B₁ und A₁B₀ liefert C₁. Die Suche verlangt neun verschiedene Punkte und neun verschiedene Geraden und kontrolliert alle Inzidenzen. Jeweils der erste Parametersatz im Lauf genügte. In GF(9) kodiert a+3b das Element a+bX mit X² = −1. Der zweite Durchgang setzt t = X.

**Kern und Kopplung.** Das Programm skaliert die linken Vertreter auf g, h, g+h und streicht die Gerade 22. Rechts nimmt es wie C7 den Quotienten nach den Summen der formalen Zeilen σₜ, −ρₜ, ρₜ−σₜ je farbigem Punkt. Die freien Spalten liefern acht Koordinaten. Für die Kopplung setzt es in zwei getrennten Kopien e₂ + e₁₂ gleich null, einbasiert gezählt. Danach hat der Kern ℓ = 16 und m′ = 15. Die Farbränge sind 9, 10, 10. Das Programm kontrolliert in beiden Schritten die Faktorränge, den Zeilenspann und die Direktheit durch Vergleich des Gesamtrangs mit der Summe der Farbränge plus ℓ. Der Gesamtrang nach Kopplung ist 45.

**Ergänzung.** Auf die 16 Vektoren g ⊗ ρ folgen 29 unabhängige farbige Ecken zur Basis. Die inverse Basismatrix liefert die dualen Funktionale. Die C5-Zerlegung gibt je Ecke zwei Produkte, insgesamt 16 + 58 = 74. Jede Tabellenrechnung vergleicht 8 100 Einträge. Über ℚ verwenden Konstruktion und Test exakte Brüche. In der JSON stehen ganze Zahlen und gekürzte Brüche als Zeichenketten. Die Nenner sind 1, 2, 4 und 8. Eine weitere Rechnung liest die Datei separat ein, multipliziert u, v und w jeweils mit 8 und vergleicht für alle 180 Paare von Matrixeinheiten die Ausgabe mit dem 512-Fachen des Matrixprodukts.

## Kleinere Breiten · gerechnet (Programm)

Eine Kopie von C7-1 bleibt fest. Von der zweiten bleiben alle möglichen Auswahlen von n = m − 7 Termen, insgesamt also ℓ = m + 1. Ihre rechten Zeilen werden in m − 8 neue Koordinaten projiziert und dürfen zusätzlich durch eine lineare Abbildung in die ersten acht Koordinaten gekoppelt werden.

| m | Auswahlen | Abbildungen GF(3) | Abbildungen GF(4) | bis zur Kopplungsrechnung je Körper | Treffer |
|---:|---:|---:|---:|---:|---:|
| 9 | 28 | 3 280 | 21 845 | 0 | 0 |
| 10 | 56 | 3 465 | 3 465 | 0 | 0 |
| 11 | 70 | 4 735 | 4 735 | 192 | 0 |
| 12 | 56 | 4 152 | 4 152 | 90 | 0 |
| 13 | 28 | 2 881 | 2 881 | 39 | 0 |
| 14 | 8 | 2 230 | 2 230 | 28 | 0 |

Für m = 9 läuft die Suche über alle von null verschiedenen Spalten bis auf Skalar. Bei GF(4) scheiterten von 611 660 Kombinationen 563 968 am Platz für die Farben und 47 692 am Q-Rang. Für m = 10 bis 14 durchläuft das Programm Projektionskerne der Dimension 16 − m, die von den 21 projektiven rechten Ecken erzeugt werden. Es nimmt je Spann die lexikographisch erste unabhängige Erzeugerauswahl. Dazu kommen je 2 048 Zufallsprojektionen aus Gauß-Elimination mit Startwert 20261212 + 100q + m. Überschneidungen zwischen den beiden Listen sind möglich.

Die Filter in der Reihenfolge des Laufs betreffen nur den projizierten Teil. `space` zählt Farbrangsummen über 2(n − 1), `colors` Abhängigkeiten zwischen den Farben und `Q` den Ausfall des verlangten Rangzuwachses n − 1 modulo der Farben. Im verbleibenden Fall sucht `lift` eine 8×8-Matrix, die jede projizierte Farbrelation in den alten Raum derselben Farbe schickt und die zusätzliche Q-Relation im eindimensionalen alten Quotienten von null verschieden macht. Das Programm löst die homogenen Farbbedingungen und wertet auf einer Lösungsbasis das freie Funktional aus. Alle 349 Fälle je Körper scheiterten hier. Als Kontrolle findet dieselbe Routine bei m = 15 mit Streichung der vierten Koordinate der zweiten Kopie über beiden Körpern wieder 74 Produkte.

**offen** — Die kleinste Breite bleibt offen. Der Lauf erfasst weder alle Projektionen für m ≥ 10 noch andere Ausgangskerne oder beliebige Verfahren.

## Einbettungen und gemeinsame Verbindungsterme · gerechnet (Programm)

| Körper | beschriftete Einbettungen | compact je Einbettung | linke Rahmen für linked | linked je Einbettung |
|---|---:|---:|---:|---:|
| GF(3) | 18 | 144 | 8 | 15 552 |
| GF(4) | 192 | 360 | 12 | 184 320 |

Die Zählung fixiert die Gerade 00 mit ihren drei Punkten und durchläuft die möglichen beschrifteten Tripel auf 11. Die Kopien sind geordnet und verwenden dieselbe Einbettung. Für `compact` zählt sie pro Farbe und linkem Punkt Zeilenpaare aus der zugehörigen Faser mit unabhängigen Bildern unter dem Annihilator von W + Q. Für `linked` hält sie die ersten beiden Ecken in ihren Farben und verwendet die zweidimensionale Bildbedingung aus §5 der Übergabe. Die linken Rahmen sind wie in C7 normiert. Je Abbildung vom Rang zwei aus einem Raum der Dimension d zählt der Lauf (q²−1)(q²−q)q^(2d−4)/(q−1) Paare, also bis auf gemeinsamen Skalar. Dies sind Zählungen der Parameter in diesen Klassen, ohne Klassifikation bis auf Äquivalenz.

| Kopien | gemeinsame Zusatzterme | m | ε − σ je Schritt | r je Schritt | kleinster Quotient r/m |
|---:|---:|---:|---|---|---|
| 4 | 2 | 32 | 2, 4 | 159, 158 | 158/32 |
| 6 | 3 | 48 | 2, 4, 6 | 239, 238, 237 | 237/48 |

Jeder Zusatzterm verwendet g = e₃ und h = e₂. Seine Zeilen ρ und σₜ kombinieren e₆ bzw. e₂ aller Kopien. Die Gewichte kommen paarweise aus aufeinanderfolgenden Zeilen einer Matrix mit lauter Einsen und ab dem zweiten Diagonaleintrag jeweils 2 auf der Diagonalen. Der Lauf kontrolliert deren Rang, ergänzt nach jedem Schritt und vergleicht sämtliche Brent-Einträge. Beide Körper liefern dieselben Zahlen. Keine dieser Varianten verbessert 74/15.

## Unveränderte Rohausgabe

Stand `3650a94`, Python 3.12.14, NumPy 2.3.5. Im Verzeichnis dieser Datei lief `timeout 1700 python3 -B codex-pappus-koerper.py` in rund 24 Sekunden. Die Teilaufrufe heißen `preserve`, `fields`, `widths` und `extra`. Die ersten beiden schreiben die jeweiligen JSON-Dateien neu.

```text
3x2x15-r74-gf3.json sha256 ee9699b9264727f877a2ed21e2e48148e231e6737b9f37e87396f1e4b0ee703b
Brent 3 m r equations errors 15 74 8100 0
file 3x2x15-r74-gf3.json sha256 ee9699b9264727f877a2ed21e2e48148e231e6737b9f37e87396f1e4b0ee703b
n,k,m,r,p 3 2 15 74 3  zero terms 0
unit-pair checks 180 failed 0  random checks 200 failed 0
types [((1, 1), 58), ((2, 2), 16)]  Delta_A 0  Delta_B 0  5m - r = 1
3x2x16-r79-gf3.json sha256 9f9f513776ea4227907abe95d97015297141aa412d0bda707c150e936783e467
Brent 3 m r equations errors 16 79 9216 0
file 3x2x16-r79-gf3.json sha256 9f9f513776ea4227907abe95d97015297141aa412d0bda707c150e936783e467
n,k,m,r,p 3 2 16 79 3  zero terms 0
unit-pair checks 192 failed 0  random checks 200 failed 0
types [((1, 1), 62), ((2, 2), 17)]  Delta_A 0  Delta_B 0  5m - r = 1
3x2x15-r74-gf4.json sha256 bc228c098572e8308a57e729c738b060442ce5f8816524b27919fbae132f5b9b
Brent 4 m r equations errors 15 74 8100 0
3x2x16-r79-gf4.json sha256 bad29183ef64b53636e1ef0f64274212931c9eeb628759ce379532cd95712902
Brent 4 m r equations errors 16 79 9216 0
dimensions: ell m P1 P2 P3 total eps sig
seed 5 t v 2 2 8 8 5 5 5 23 1 1
compact 5 rows 2 12 16 15 9 10 10 45 2 0
Brent 5 m r equations errors 15 74 8100 0
seed 7 t v 2 2 8 8 5 5 5 23 1 1
compact 7 rows 2 12 16 15 9 10 10 45 2 0
Brent 7 m r equations errors 15 74 8100 0
seed 9 t v 2 2 8 8 5 5 5 23 1 1
compact 9 rows 2 12 16 15 9 10 10 45 2 0
Brent 9 m r equations errors 15 74 8100 0
seed 9 t v 3 2 8 8 5 5 5 23 1 1
compact 9 rows 2 12 16 15 9 10 10 45 2 0
Brent 9 m r equations errors 15 74 8100 0
seed 101 t v 2 2 8 8 5 5 5 23 1 1
compact 101 rows 2 12 16 15 9 10 10 45 2 0
Brent 101 m r equations errors 15 74 8100 0
seed Q t v 2 2 8 8 5 5 5 23 1 1
compact Q rows 2 12 16 15 9 10 10 45 2 0
Brent Q m r equations errors 15 74 8100 0
3x2x15-r74-q.json sha256 9881d13ec2804c646bcc1b5b2ce7c5b89e452a06c4330716450cf500ef31e5a1
Brent Q m r equations errors 15 74 8100 0
Q denominators [1, 2, 4, 8]
Q integer check scale 8^3 unit pairs 180 equations 8100 errors 0
q m corner_maps maps subsets space colors Q lift
4 9 0 21845 28 563968 0 47692 0
4 10 1417 3465 56 165015 4376 24649 0
4 11 2687 4735 70 282708 3570 44980 192
4 12 2104 4152 56 213378 270 18774 90
4 13 833 2881 28 78982 0 1647 39
4 14 182 2230 8 17776 0 36 28
control 4 15 (16, 15, 29, 2, 0)
Brent 4 m r equations errors 15 74 8100 0
3 9 0 3280 28 76869 0 14971 0
3 10 1417 3465 56 164011 4620 25409 0
3 11 2687 4735 70 282623 3712 44923 192
3 12 2104 4152 56 213378 282 18762 90
3 13 833 2881 28 78982 0 1647 39
3 14 182 2230 8 17776 0 36 28
control 3 15 (16, 15, 29, 2, 0)
Brent 3 m r equations errors 15 74 8100 0
q embeddings histogram (compact,frames,linked):count 3 18 {(144, 8, 15552): 18}
shared q copies links stats 3 4 1 (33, 32, 61, 4, 2)
Brent 3 m r equations errors 32 159 36864 0
shared q copies links stats 3 4 2 (34, 32, 62, 4, 0)
Brent 3 m r equations errors 32 158 36864 0
shared q copies links stats 3 6 1 (49, 48, 91, 6, 4)
Brent 3 m r equations errors 48 239 82944 0
shared q copies links stats 3 6 2 (50, 48, 92, 6, 2)
Brent 3 m r equations errors 48 238 82944 0
shared q copies links stats 3 6 3 (51, 48, 93, 6, 0)
Brent 3 m r equations errors 48 237 82944 0
q embeddings histogram (compact,frames,linked):count 4 192 {(360, 12, 184320): 192}
shared q copies links stats 4 4 1 (33, 32, 61, 4, 2)
Brent 4 m r equations errors 32 159 36864 0
shared q copies links stats 4 4 2 (34, 32, 62, 4, 0)
Brent 4 m r equations errors 32 158 36864 0
shared q copies links stats 4 6 1 (49, 48, 91, 6, 4)
Brent 4 m r equations errors 48 239 82944 0
shared q copies links stats 4 6 2 (50, 48, 92, 6, 2)
Brent 4 m r equations errors 48 238 82944 0
shared q copies links stats 4 6 3 (51, 48, 93, 6, 0)
Brent 4 m r equations errors 48 237 82944 0
```
