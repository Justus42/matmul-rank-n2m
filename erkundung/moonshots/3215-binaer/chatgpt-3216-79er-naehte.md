Außerhalb der Stufen, ungeprüft, kein Status.

# Binäre 79er: Was gemeinsame Spalten wirklich einsparen

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Keine Repo-Änderung.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Keine Rate unter 79/16 durch Basisauswahl aus dem gesamten geklebten Produktspann. | Hergeleitet + nachgerechnet | Beliebig viele Kopien der fünf geprüften 79er, beliebige Überlappungen über Koordinatenspalten, auch mit Zyklen. Keine Aussage über echte Neuzerlegungen oder kleinere Spannräume mit ungenutzten Richtungen. |
| Der größte Rangverlust einer Einzelnaht ist 4. | Nachgerechnet | Jede der 65.535 linearen Richtungen in jedem der fünf Produktspannen. |
| Keine Zweiernaht mit Verlust 10, die eine Einzelrichtung mit Verlust 4 enthält. | Nachgerechnet | Alle markierten Ebenen in den fünf Produktspannen. |
| Ein Spaltenring aus mindestens drei Blöcken spart höchstens 4N+2 Produkte bei N Blöcken. | Hergeleitet + nachgerechnet | Eine Spalte je Kante, getrennte private Spalten, auch nach unabhängigen Basiswechseln in den Blöcken; benutzt R(3,2,14) ≥ 69. |
| Keine Dreiernaht mit Verlust 15, die ein bestes Koordinatenpaar enthält. | Nachgerechnet | Alle 425.958 markierten Kombinationen aus einem solchen Paar und einer dritten linearen Richtung, mit Mehrfachzählung. |
| Eine lineare Dreiernaht mit Verlust 15 ergäbe gleichzeitig einen binären 64er und eine Rate unter 79/16. | Hergeleitet | Die beste Koordinatendreiernaht hat Verlust 14; allgemeine Dreiernähte nur im markierten Teilbereich aufgezählt. |

## 1. Die richtige Nahtgröße

Sei E der Raum der rechten Spaltenformen, V der zwölf-dimensionale Raum der Links-Rechts-Koeffizienten pro Spalte. Eine Zerlegung bestimmt den Raum P in V ⊗ E, der von ihren binären Links-Rechts-Produkten erzeugt wird. Die Ausgabescheiben des Matrixprodukts spannen C ⊗ E auf, mit festem dreidimensionalem C ≤ V. Insbesondere liegt C ⊗ E in P. Für den geprüften 79er gilt dim P = 79.

Für S ≤ E definiere d_P(S) = dim(P ∩ (V ⊗ S)). Schneidet man auf E/S, lässt sich eine Basis der Bildprodukte aus den projizierten ursprünglichen Produkten auswählen. Alle Ausgabescheiben des kleineren Matrixprodukts liegen im Bild. Man erhält daher eine Zerlegung mit genau 79 − d_P(S) Produkten. Die zugehörigen Ausgaben dürfen hierbei vollständig neu gewählt werden.

Umgekehrt kann man zwei Kopien mit identischer Einbettung von S in die gemeinsamen Spaltenformen verkleben, die komplementären Spaltenformen bleiben disjunkt. Der Schnitt ihrer vollen Produktspannen ist exakt der gemeinsame Nahtraum P ∩ (V ⊗ S); der gesamte Produktspann hat Dimension 158 − d_P(S). Er enthält C ⊗ E_global und ist durch reine Produkte erzeugt, also genügt wieder eine Basis der ursprünglichen Produkte. Die Rate bei Breite 32 − s ist strikt besser als 79/16 genau dann, wenn 16 d_P(S) > 79 s. Dieselbe Ungleichung gilt für den einzelnen Schnitt bei Breite 16 − s. Mehr als eine naive Faserzählung: Auch nichtreine Kombinationen auf der Naht zählen mit.

## 2. Beliebige Koordinatenüberlappungen

Neue Bausteine nacheinander einsetzen. Schneidet der neue Spaltenraum die bisherige Spaltenhülle in S, so liegt jeder Beitrag des neuen Blocks, der bereits im alten Produktspann liegt, in V ⊗ S. Der neue Rangzuwachs ist daher mindestens 79 − d_P(S); der Breitenzuwachs ist 16 − dim S. Für jede Koordinatenauswahl gilt nach der Rechnung 16 d_P(S) ≤ 79 dim S. Summieren liefert dim(P_gesamt) ≥ 79 m/16, unabhängig von Aufbau oder Reihenfolge. Die Folgerung betrifft Basisauswahl des **gesamten** Produktspanns. Ein kleinerer Teilraum, der nur die erforderlichen Ausgabescheiben trägt, ist nicht ausgeschlossen.

Die Rechnung verwendet die Rang-Nullität der 79 Produktkoeffizienten: Für jeden Teilmengenschnitt wird der Rang der in den verbleibenden Spalten sichtbaren Koeffizientenmatrix berechnet. Sie überprüft 65.536 Mengen je Baustein. Für s=1,2,3 liegen die Maxima durchgehend bei 4,9,14. Alle fünf Eingangstensoren wurden vollständig gegen Brent geprüft (9.216 Koeffizienten je Datei). Eingabedateien stammen aus [dem 79er-Schnittversuch](https://github.com/Justus42/matmul-rank-n2m/tree/main/erkundung/moonshots/3215-binaer/pruefer); s1 ist nur eine zweite Bezeichnung/Sortierung derselben Daten.

## 3. Warum auch ein einfacher Ring nichts gewinnt

Eine Beziehung zwischen den lokalen Produktspannen verschwindet auf allen privaten Spalten. Sie ist also durch einen Nahtwert pro Kante bestimmt, der in den beiden Nachbarblöcken derselbe ist (über F₂). In einem ausgewählten Block sitzen die beiden benachbarten Nahtwerte in einem Raum von Dimension höchstens 10: Andernfalls wäre ein Schnitt auf 14 Spalten mit höchstens 68 Produkten möglich, entgegen der übernommenen Untergrenze 69. Schreitet man am Ring entlang, so hat nach Festlegung der vorhergehenden Kante jede neue Kante höchstens vier Freiheitsgrade, denn ihre Differenz ist auf eine einzelne Spaltenrichtung beschränkt. Es gibt N − 2 solcher Schritte. Damit gelten Kernel ≤ 10 + 4(N − 2) und Produktspann ≥ 75N − 2 bei Breite 15N. Für N ≥ 3 schlägt das 79/16 nicht. Das Argument kontrolliert gekoppelte Beziehungen und nicht nur paarweise duplizierte Produkte.

## 4. Lineare Nähte jenseits der Koordinaten

Für jede der 81 (s0/s3/s4/s5) bzw. 66 (s2) Richtungen mit maximalem Einzelverlust 4 wurden die 32.767 Zweier-Ebenen, die sie enthalten, geprüft. Keine bringt Verlust 10. Achtung: Ebenen, deren drei Richtungen jeweils nur Einzelverlust 3 haben, sind damit nicht erledigt. Als exakte Schnellprüfung bildet der Code die Quotientenvektoren linear auf 64 Bits ab. Rang mindestens 15 nach der Abbildung beweist Rang mindestens 15 vorher; für jeden Rest wäre der volle Rang nachzuprüfen. Es gab in dieser markierten Suche keinen solchen Rest.

### Dreiernähte

Alle Koordinatenpaare mit d=9 (fünf bei s0/s3/s4/s5, sechs bei s2) wurden um jede der 16.383 nichttrivialen Richtungen im Quotienten nach der Paar-Ebene erweitert. Die Zahlen zählen ein und dieselbe Dreiernaht mehrfach, falls sie mehrere markierte Paare enthält. Bei allen fünf Eingaben ist der größte Wert 14; bei s2 wird er auch von einer Nichtkoordinatennaht erreicht (Bitmasken 1, 512 und 8256). Für diesen Test und für Einzelrichtungen wurden volle binäre Ränge gerechnet, ohne zufälliges Filter. Der Prüfer benutzt den 9-dimensionalen Quotienten V/C pro Spalte: Der Rang der 9s Erzeuger modulo P ist gleich dem Rang der vollen 12s Erzeuger modulo P, da C ⊗ S in P liegt. Also d_P(S) = 12s minus dieser Rang.

## 5. Was den nächsten Versuch entscheiden würde

Für eine Dreiernaht ist d_P(S)=15 die erste relevante Schwelle. Sie würde aus dem Einzelblock einen 64er bei m=13 machen und aus zwei Kopien 143 Produkte bei m=29. Eine Koordinatennaht schafft nur 14. Eine allgemeine lineare Naht ist nicht dasselbe wie drei Spalten löschen: Sie darf drei beliebige unabhängige Linearkombinationen töten. Der konkrete Suchauftrag lautet daher nicht „mehr Blöcke koppeln“, sondern „finde genau eine solche Dreiernaht oder schließe sie im 79er-Spann aus“. Keine Behauptung, dass dies jede mögliche binäre 64er-Zerlegung erfasst.

## Anhang

Python 3 und C++17. Siehe ZIP; die Programme verändern keine Repo-Datei.
