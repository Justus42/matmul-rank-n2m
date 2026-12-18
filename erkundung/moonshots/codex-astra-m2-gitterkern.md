Außerhalb der Stufen, ungeprüft, kein Status.

# Satz-A-Kerne aus Quadrikgittern und lokalen Sternrelationen

- **Offen.** Ich habe kein Verfahren unter 108/17 gefunden.
- **Hergeleitet.** In einem Satz-A-Kern haben verschiedene sechstermige Träger globaler Gewichte mit lauter Doppelmarken disjunkte rechte Räume. Sie können keinen Term teilen. Das gilt auch bei beliebig vielen zusätzlichen lokalen Relationen.
- **Folgerung.** Wenn solche Gitterkanäle den globalen Gewichtsraum erzeugen, gilt ℓ ≥ 6e. Bei (38,7) müssen mindestens zwei Basisrichtungen außerhalb ihres Spanns liegen. Der Ausschluss betrifft nur diese Art der Kopplung.
- **Rechnung.** Bei (ℓ,e,m) = (38,7,23) erreichte ich mit einer echten lokalen Zusatzzeile D = 60, Rang R = 53 und Rang Ψ = 151 von 152 über 𝔽₁₀₀₀₇. Der Defekt war auch bei (33,6,20) und (43,8,26) eins.
- **Kontrollrechnung.** Zwei ausgeschriebene Verfahren für ⟨4,2,8⟩ mit 51 Produkten bestehen je 4 096 Brent-Gleichungen in Charakteristik 10007. Sie dienen nur als Kontrolle.

## Rahmen

Lesestand ist der erste Merge auf main mit dem [Auftrag](auftrag-codex-astra-m2-gitterkern.md), `003bef5f72056831e94b6997fe5e2e32d223c33a`. Grundlage sind [Fable §§2–6](../steigung-fuenf/pappus/claude/fable-pappus-p3.md), der [Katalogvergleich samt Anhang](../reye-42m/chatgpt-katalog-45er.md), die [Reye-Suche](../reye-42m/codex-astra-reye-127.md) und die [Übergabe](../reye-42m/chatgpt-reye-127-uebergabe.md). Dateien im Folgenden liegen im [Begleitordner](codex-astra-m2-gitterkern/).

## Warum zwei vollständige Gitter keinen Term teilen können

**Herleitung über einem beliebigen Körper.** Ich setze die Bedingungen von Satz A voraus. Für jeden Term t sind g,h sowie ρ,s jeweils unabhängig. Schreibe Q = gρᵀ und die drei Ecken als Produkte der linken Faktoren g,h,g+h mit den rechten Faktoren y = (s,−ρ,ρ−s), bis auf Vorzeichen. Die Q sind unabhängig modulo den drei Farbräumen, und diese bilden eine direkte Summe. Beides vererbt sich auf jede Teilmenge. Ein globales Gewicht a erfüllt an jeder Marke (Farbe, projektiver linker Punkt) die Gleichung Σ aₜ yₜ = 0 mit dem jeweiligen unskalierten y. Alle Aussagen über Doppelmarken beziehen sich allein auf den Träger von a. Andere Terme dürfen dieselben Marken benutzen.

### Ein Träger

Sei a auf genau sechs Termen ungleich null und jede dort benutzte Marke zweimal belegt. Verbinde die beiden Terme jeder Marke durch eine Kante. Die beiden Werte aₜ yₜ sind entgegengesetzt. Zwei gemeinsame Marken würden daher die rechten Paare bis auf einen gemeinsamen Skalar festlegen. Die entsprechenden beiden linken Punkte legen die projektive Gerade fest. Bei zwei gemeinsamen Marken müssen die **dritten** Punkte zunächst nicht übereinstimmen.

Um auch diesen Fall auszuschließen, betrachte die zwei Terme in ihrem gemeinsamen Produkt aus linkem und rechtem Zweiraum. Es hat Dimension vier. Die drei Farben liefern darin mindestens drei unabhängige Ecken und dazu kommen zwei unabhängige Q. Das ist unmöglich. Der Graph ist also einfach, kubisch und zusammenhängend. Sein Komplement ist ein Sechseck oder zwei Dreiecke, der Graph selbst daher das Dreiecksprisma oder K₃,₃.

Orientiere die Kanten und schreibe die Werte mit Vorzeichen an die Enden. Ihre Summe an jedem Knoten ist null. Die skalaren Zirkulationen haben Dimension 9−6+1 = 4 (Elimination an einem Spannbaum). Somit hat der Spann V aller rechten Faktoren Dimension höchstens vier. Jede Farbe hat drei verschiedene linke Punkte. Ihre drei Matrizen haben Rang im Sinne der Spanndimension mindestens zwei. Bei dim V ≤ 3 bleiben nach den sechs Q höchstens sechs Plätze, also genau zwei je Farbe. Drei Rang-eins-Matrizen mit paarweise verschiedenen linken Punkten in einem Zweiraum haben denselben rechten Punkt, denn eine Kombination zweier mit beidseitig unabhängigen Faktoren und beiden Koeffizienten ungleich null hätte Rang zwei. Dann liegen alle rechten Faktoren im Spann der drei Farbrichtungen, die bereits an einem Term linear abhängig sind. Dimension höchstens zwei reicht aber nicht für zwölf unabhängige Matrizen. Also ist dim V = 4.

Damit realisieren die neun rechten Vektoren bis auf Vorzeichen die Koordinatenfunktionale auf dem ganzen Zirkulationsraum. Keine zwei sind proportional. Nach Entfernen zweier Kanten bleibt der Graph verbunden, denn ein Schnitt mit kleinerer Seite von eins, zwei oder drei Knoten hat mindestens drei, vier bzw. drei Kanten. Für jede Kante gibt es daher einen Kreis durch sie unter Vermeidung der anderen. Folglich sind die drei Matrizen jeder Farbe unabhängig (dasselbe Rang-eins-Argument). Die sechs Terme beanspruchen genau 15 Dimensionen.

Beim Prisma liegen die drei linken Geraden eines Dreiecks in einer projektiven Ebene, denn die drei Schnittpunkte sind verschieden und je zwei spannen die entsprechende Gerade auf. Rechts spannen die drei inneren Kanten alle Faktoren dieses Dreiecks auf. Die Matrizen liegen somit in einem Produkt zweier höchstens dreidimensionaler Räume. Erweitere beide Faktoren bei Bedarf auf Dimension drei in den jeweiligen Vierräumen. Die zwei solchen Produkträume schneiden sich in mindestens 2·2 Dimensionen. Zusammen liefern sie höchstens 9+9−4 = 14. Es bleibt K₃,₃.

### Zwei Träger

Im K₃,₃ sind die rechten Kantenvektoren projektiv die neun Punkte uᵢ ⊗ vⱼ mit je drei verschiedenen Richtungen in zwei Zweiräumen. Tatsächlich sind die Zirkulationen bei Orientierung von links nach rechts genau die 3×3-Tabellen mit Zeilen- und Spaltensummen null. Die freie obere 2×2-Tabelle liefert in beiden Faktoren die Auswertungen (1,0), (0,1), (−1,−1). Die rechten Termräume sind die sechs Zeilen- und Spaltenräume.

Auch die drei **linken** Punkte einer Farbe sind unabhängig. Dazu zunächst die Geometrie. Zwei Zeilengeraden können nicht zusammenfallen, weil jede Spaltengerade dann zwei verschiedene Punkte auf dieser Geraden hätte und alle Geraden zusammenfielen. Schneiden sich zwei Zeilen, so liegen mindestens zwei Spalten in ihrer Ebene (höchstens eine geht durch den Schnittpunkt). Dann liegen auch die dritte Zeile und die letzte Spalte darin. Beides widerspricht den 15 Dimensionen. Somit sind die Zeilen paarweise windschief. Im direkten Summenraum der ersten zwei ist die dritte der Graph eines Isomorphismus F. Die Spalten verbinden xᵢ mit Fxᵢ für drei verschiedene projektive xᵢ. Jede Farbe ist ein perfektes Matching, ihre Punkte also nach Umnummerierung (x₁,0), (0,Fx₂), (x₃,Fx₃). Sie sind unabhängig.

Seien V und V′ die rechten Vierräume zweier verschiedener Träger, H ihr Schnitt, d dessen Dimension, q die Anzahl gemeinsamer Terme. Sei b die Anzahl der neun rechten Kantenpunkte des ersten Gitters in H. In jeder Farbe kann ein Element des Schnitts beider Farbräume nur die zu H gehörenden Ecken verwenden. Das folgt durch Anwenden der dualen Funktionale zu den drei unabhängigen linken Punkten auf die linke Seite. Die gemeinsamen Farbdimensionen summieren sich also auf höchstens b. Zählt man die verschiedenen Q hinzu, folgt

    30 − q − b ≤ 4(8 − d).

| d | obere Schranke für b | obere Schranke für q | linke Seite mindestens | rechte Seite |
|---:|---:|---:|---:|---:|
| 1 | 1 | 0 | 29 | 28 |
| 2 | 3 | 1 | 26 | 24 |
| 3 | 5 | 2 | 23 | 20 |
| 4 | 9 | 4 | 17 | 16 |

Für d = 2 kann eine projektive Gerade mit drei Gitterpunkten nur eine Zeile oder Spalte sein, wieder nach dem Rang-eins-Argument. Für d = 3 ist H der Kern einer nichttrivialen Bilinearform. Sie verschwindet auf höchstens einer ganzen Zeile und sonst je höchstens einmal. H enthält höchstens eine ganze Zeile und eine ganze Spalte, da zwei gleichartige Termräume den Vierraum aufspannen. Jeder gemeinsame Term braucht seinen ganzen Zweiraum in H.

Zur letzten Zeile müssen wir fünf gemeinsame Terme ausschließen. Nach Weglassen eines Knotens bleiben genau drei Marken einfach belegt. Der sechste Term muss diese drei Marken tragen, sein linker Rahmen ist somit bis auf einen gemeinsamen Skalar bestimmt (die dritte Marke fixiert das Verhältnis). Der verbleibende Graph K₂,₃ ist zusammenhängend. Die Paarrelationen bestimmen die fünf Gewichte bis auf Skalar, damit auch die drei gewichteten rechten Werte des sechsten Terms. Die beiden möglichen sechsten Q wären proportional. Das widerspricht Satz A. Bei identischem Träger sind schon die Gewichte proportional.

Damit ist d = 0 erzwungen. Insbesondere sind verschiedene solche Träger termdisjunkt. Ihre Gewichtsrichtungen sind deshalb unabhängig und spannen höchstens ⌊ℓ/6⌋ Dimensionen auf. Hier wird keine direkte Summe aller rechten Räume aus paarweiser Disjunktheit gefolgert. Eine gemeinsame geometrische Gerade mit verschiedenen Termen wie beim 51er bleibt möglich. Gewichte mit größeren Trägern oder mit mehrfach statt doppelt besetzten Marken bleiben außerhalb des Arguments.

## Suche mit veränderter Stützstruktur

**Methode.** Ich lasse die Gewichte auf allen 16 Reye-Geraden aus Fables §5 frei von der Gittervorgabe. Die Sternnummern folgen dem ersten Auftreten wie bei der Reye-Suche. Für a zusätzliche Zeilen plane ich zuerst nur D₀ = 4(ℓ+e)/3 − a globale Sternränge. Der duale Aufbau wählt orthogonale Geradenräume und Sternannullatoren mit der Option einer vorgeschriebenen Abhängigkeit beim Stocken. Die sequentielle Variante wählt Gewichte im Schnitt der schon vollen Sternräume. Beide benutzen die Implementierung aus der Reye-Suche. Ich verlange Rang R₀ = D₀−e.

Für jede zusätzliche Zeile ziehe ich einen Stern, an dem die Erhöhung auf k die Größenfilter 3k ≤ 2s und k ≤ s−d erfüllt (s Termzahl, d größte Vielfachheit). Die Koeffizienten sind frische Reste auf allen Termen dieses Sterns, unabhängig von den übrigen Sternen. Ich behalte nur die gewünschte Breite m = 2ℓ−Rang R. Aus einer Basis von ker R lese ich ρ,s. Die Bewertung ist 4z + Verlust mit

    z = ℓ + Σ dim Pᵢ − Rang[Q,W],
    Verlust = 3ℓ − D − Σ dim Pᵢ.

Hier sind Pᵢ die drei Eckräume. In jeder Reye-Farbe sind die vier linken Punkte unabhängig. Verlust null bedeutet daher, dass sämtliche rechten Sternrelationen schon erfasst sind. Die Suche protokolliert Verbesserungen der Bewertung. Für die Endbeispiele kontrolliert `measure.py` zusätzlich den Rang e der Gewichte. Da jede Zeilenabhängigkeit genau die Übereinstimmung der drei Koeffizienten pro Term verlangt (y₁+y₂+y₃ = 0 als formale Identität), ist der globale Raum bei D−Rang R = e damit ausgeschöpft. Die zusätzlichen Zeilen können nicht als Einschränkungen weiterer globaler Gewichte erklärt werden.

## Gescheiterte Wege und beste Defekte

**Herleitung.** Das Teilen echter Terme zwischen vollständigen Gitterkanälen scheitert am obigen Dimensionsvergleich. Der Wechsel zu allgemeinen Gewichten umgeht die Voraussetzung. Dort gibt es aber eine zweite Schranke für die lokale Reparatur. Im Ψ-Test setzt jede neue Sternzeile eine Vektorsumme aus Normalen der anliegenden Geraden an. Alle diese Normalen annullieren den Sternpunkt. Die Zeile erhöht den Rang also um höchstens drei, unabhängig von ihren Koeffizienten. Für injektives Ψ muss bereits Rang Ψ₀ ≥ 4ℓ−3a gelten. Bei fester globaler Ausgangsmatrix gilt das auch für eine andere Verteilung der a Zusatzzeilen über die Sterne.

**Rechnung über 𝔽₁₀₀₀₇.** Die Tabelle nennt jeweils die letzte Zeile der Datei. Vollständige Zwischenränge und Farbdimensionen stehen in [ranks.txt](codex-astra-m2-gitterkern/ranks.txt). Alle aufgeführten Endbeispiele haben Verlust null.

| Datei | e | m | a | D | Rang R | Rang Ψ₀ → Rang Ψ | Rang[Q,W] | z |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 20.seq | 4 | 12 | 1 | 32 | 28 | 76 → 79 | 47 | 1 |
| 33.dual | 6 | 20 | 1 | 52 | 46 | 128 → 131 | 79 | 1 |
| 33.d2 | 6 | 20 | 2 | 52 | 46 | 125 → 131 | 79 | 1 |
| 33.d3 | 6 | 20 | 3 | 52 | 46 | 120 → 129 | 77 | 3 |
| 38.dual | 7 | 23 | 1 | 60 | 53 | 148 → 151 | 91 | 1 |
| 38.d2 | 7 | 23 | 2 | 60 | 53 | 144 → 150 | 90 | 2 |
| 38.d3 | 7 | 23 | 3 | 60 | 53 | 140 → 149 | 89 | 3 |
| 43.dual | 8 | 26 | 1 | 68 | 60 | 168 → 171 | 103 | 1 |
| 48.dual | 9 | 29 | 1 | 76 | 67 | 187 → 190 | 114 | 2 |

Bei 38.dual sitzt der Zusatz an Stern 1. Er liefert die vollen drei möglichen Dimensionen. Schon vor der Wahl dieses Sterns fehlen 149−148 = 1. Bei allen Tabellenzeilen ist der Zuwachs 3a. Keine Umwahl allein dieser Zusatzzeilen erreicht bei festem globalem Teil die injektive Bilanz. Das sagt nichts gegen andere globale Ausgangsräume. Bei 38 Termen gab die sequentielle Suche im vorgesehenen Lauf gar keinen bewerteten Entwurf aus. Die Suchen sind Stichproben, keine Untergrenzen für Matrixmultiplikation.

## Kontrollen und Nachrechnung

**Rechnung.** Für 13.dual und 13.seq ist (ℓ,e) = (13,2), also außerhalb des Ziels. Beide gehen von (D,Rang R,Rang Ψ) = (19,17,49) auf (20,18,52). In [13.dual.json](codex-astra-m2-gitterkern/13.dual.json) und [13.seq.json](codex-astra-m2-gitterkern/13.seq.json) enthält jedes Element von `terms` die drei Matrizen α, β, γ für den Summanden ⟨α,A⟩⟨β,B⟩γ mit eintragsweisem Skalarprodukt. Der eigene Prüfer `check.py` liest nur diese Daten und kontrahiert die Faktoren mit ganzen Zahlen. Beide Male sind modulo 10007 null von 8·16·32 Koeffizienten falsch. Die Identitäten gelten damit auch über Erweiterungskörpern dieser Charakteristik. Für andere Charakteristiken beanspruche ich aus diesen Dateien nichts. Das ist eine eigene Kontrolle außerhalb der Stufen.

Im Begleitordner mit Python 3 und NumPy, für die Suche zusätzlich Bash und GNU C++17, ausführen

```bash
python check.py *.json
source env.sh
python measure.py *.dual 13.seq 20.seq 33.seq *.d? | diff -u ranks.txt -
bash reproduce.sh
```

`measure.py` baut die beiden JSON-Dateien neu und bestimmt alle Ränge mit der modularen Elimination aus Fables `kp.py` sowie den Rahmen aus `exactseq.py`. Für Ψ verwendet es zu Term t das Kroneckerprodukt der beiden R-Spalten mit einer Spaltenbasis des Geradenannullators. Die erste Zeile je Entwurf nennt Datei, Schritt und Zusatzsterne, danach folgen die Ränge vor und nach jeder Ergänzung.

`build.py` erzeugt die Suchvariante direkt aus `kernel.hpp` und `search.cpp` im Ordner der Reye-Suche. `reproduce.sh` vergleicht die Suchausgaben und die Nachrechnung byteweise. Die Parameter sind ℓ, Seed, Schrittzahl, Zahl der Zusatzzeilen und Modus. Für eine Zusatzzeile liefen pro Modus und Größe bis 38 je 300 000 Schritte mit Seed 17, darüber nur dual 500 000 mit Seed 29. Für zwei und drei Zusatzzeilen liefen bei 33 und 38 je 600 000 Schritte dual mit Seed 71. Bei Bewertung null stoppt der Lauf vorzeitig. Ein Rechenblock unter 30 Minuten, kein Lean.

Jede Protokollzeile enthält Schritt, z, zwölf globale Sternränge, ℓ Geradennummern, ℓ Gewichte der Länge e und je Zusatzzeile Sternnummer und ℓ Koeffizienten (null außerhalb des Sterns). Nummern beginnen bei null. Die Endbeispiele stehen jeweils in der letzten Zeile.
