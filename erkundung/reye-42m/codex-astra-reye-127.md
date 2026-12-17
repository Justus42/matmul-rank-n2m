Außerhalb der Stufen, ungeprüft, kein Status.

# Reye-Kerne für ⟨4,2,m⟩ aus Gewichts- und Annullatorräumen

- **Rechnung** — Für ⟨4,2,17⟩ liefert ein Reye-Kern mit ℓ = 28, e = 5, z = 0 ein [Verfahren mit 108 Produkten über ℚ](codex-astra-reye-127/reye_4x2x17_r108_q.json). Drei Programme zählen je 0 Verletzungen unter 18 496 Brent-Gleichungen.
- **hergeleitet** — Zusammen mit sieben Dateien über Primkörpern gilt die Obergrenze 108 in jeder Charakteristik außer 2 und 3. Die Blocksumme gibt 108/17 ≈ 6,35294 Produkte je Spalte bei Vielfachen von 17.
- **übernommen (Quelle)** — Der [Auftrag](auftrag-codex-astra-reye-127.md) nennt bei m = 17 den Katalogwert 109. Der Vergleich bezieht sich auf diese Messlatte.
- **Rechnung** — Bei m = 20 und m = 12 war mein kleinster Defekt jeweils eins über 𝔽₁₀₀₀₇. Bei m = 20 tritt er auch bei vollen Sternen ohne gemeinsame Gewichtsrichtung auf einem Dreieck auf.
- **offen** — 127 bei m = 20, 76 bei m = 12 und die Fortsetzung von ℓ = 5e + 3 für alle e.

## Lesestand und Bezeichnungen

Erster Commit auf der Hauptlinie von `main` mit dem Auftrag und Basis dieses Zweigs ist `f8856fc328179ac1a8c654f17a853ba3985f2af3` (Merge des Auftrags). Grundlage sind [Fables Bericht](../steigung-fuenf/pappus/claude/fable-pappus-p3.md) samt Programmen und Entwürfen, der letzte Nachtrag der [Lesenotiz](../steigung-fuenf/pappus/begleitchat-lesenotiz-fable-dichte-bloecke.md) und die Erfahrung mit der freien Suche in [V-H1](../../versuche/V-H1-hesse-superatom-suche.md). Alle Dateinamen unten beziehen sich auf [den Begleitordner](codex-astra-reye-127/), soweit kein anderer Pfad angegeben ist. Die Fehlversuche stehen gemäß „Form“ hier.

Geraden 0 bis 15 und Rahmen (g,h) wie in §5 bei Fable. Die Sterne sind nach dem ersten Auftreten beim Durchlaufen der Geraden und ihrer Ecken g, h, g+h nummeriert, wie in Fables `seqgen.py`. Alle Terme mit derselben Ecke derselben Farbe gehören zusammen. Mit Gewichten aₜ in Kᵉ fordert jeder Stern c die Vektorgleichung Σ aₜ yₜ = 0 über seine Terme, mit yₜ je nach Farbe sₜ, −ρₜ oder ρₜ−sₜ. Ihre Koeffizientenzeilen bilden R. Die Zeilen einer Nullraumbasis geben die m Koordinaten aller Paare (ρₜ,sₜ).

## Der Kern bei siebzehn Spalten

**Rechnung.** Die Vielfachheiten der Geraden in aufsteigender Nummerierung sind

```
2 2 1 2 1 0 2 2 2 1 3 3 2 1 2 2
```

Die ganzzahligen Gewichte stehen in Termreihenfolge in `meta.weights` neben `meta.lines` der ℚ-Datei und in `lift.txt`. Die erste Zeile der folgenden Tabelle zählt die anliegenden Terme, die zweite den Rang ihrer Gewichte.

| Stern | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Größe | 7 | 6 | 6 | 8 | 6 | 6 | 8 | 8 | 8 | 5 | 9 | 7 |
| Rang k | 4 | 3 | 3 | 4 | 3 | 3 | 4 | 4 | 4 | 3 | 5 | 4 |

`rational.py` liest den Kern aus der Datei. Über ℚ ergibt sich D = Σ k = 44, Rang R = 39, also e = 5 und m = 56 − 39 = 17. Die Qₜ = gₜρₜᵀ haben Rang 28. Die drei Räume P der Matrizen gₜsₜᵀ, hₜρₜᵀ und (gₜ+hₜ)(ρₜ−sₜ)ᵀ haben Dimensionen 12, 14 und 14. Der Gesamtrang 68 ergibt z = 28 + 12 + 14 + 14 − 68 = 0 (Ausgabe `ranks.txt`). Fables Satz A liefert 28 einzelne Produkte und 40 Paare. Die ausgeschriebenen Produkte lassen sich unabhängig vom Satz nachrechnen.

## Konstruktion von beiden Seiten

**hergeleitet.** Zu jeder Geraden i wähle ich einen Raum Uᵢ der Dimension rᵢ ihrer Vielfachheit, zu jedem Stern c einen Raum B꜀ der Dimension e−k꜀ im Dualraum. Auf jeder Inzidenz soll B꜀ den Raum Uᵢ annullieren. Eine Basis von Uᵢ liefert die rᵢ Gewichte. Damit sind die Sternränge zunächst nur nach oben beschränkt.

Im bipartiten Inzidenzgraphen streiche ich Knoten der Dimension null und dann jeweils einen Knoten, dessen Dimension zusammen mit den Dimensionen seiner verbliebenen Nachbarn höchstens e beträgt. Wenn das bis zum leeren Graphen geht, kann ich in umgekehrter Reihenfolge aufbauen. Bereits gesetzte Nachbarn stellen höchstens die Summe ihrer Dimensionen an linearen Bedingungen. Der Lösungsraum enthält daher genügend unabhängige Vektoren für den aktuellen Knoten. So lassen sich auch Sternannullatoren setzen, bevor alle zugehörigen Gewichte bekannt sind. Die exakten Sternränge, m und z bleiben gesonderte Tests.

**Rechnung.** `kernel.hpp` und `search.cpp` variieren Vielfachheiten und Sternränge bei festem D. Im Modus `dual` wird der kleinste streichbare Index gewählt, zuerst die Geraden, dann die Sterne. Nach dem Aufbau über 𝔽₁₀₀₀₇ verwerfe ich abweichende Sternränge und falsches m. Die Zielfunktion ist 4z + 3ℓ − D − Σ dim P. Innerhalb jeder Farbe bilden die vier Reye-Punkte eine Basis, daher kann der Code die Dimensionen sternweise addieren. Die Temperatur sinkt exponentiell, nach 15 000 Schritten startet die Suche neu.

Bei Schritt 107 983 mit Seed 8 entstand die letzte Zeile von `28.dual`. Für ℚ habe ich nur den Plan übernommen. `lift.py` baut die Räume mit rationaler Elimination neu auf, kürzt die Vektoren auf primitive ganzzahlige Vertreter und wählt bei Spielraum Koeffizienten aus {−1,0,1}. Seed 63 ergab den angegebenen Kern. Für jedes benötigte p werden die Räume direkt über dem Primkörper neu gezogen. Die Produktausgabe nutzt Fables unveränderte Programme `exact.py` und `exactp.py`. Beim sukzessiven Basisaufbau speichert `GrowingRank` die Stufenform des schon angenommenen Teils im Speicher.

## Dateien, Körper und Gleichungen

**Rechnung.** Alle Verfahren haben den Präfix `reye_4x2x17_r108_`. Die Datei `q.json` hat genau die Nennerprimteiler 2, 3, 5, 7, 11, 13, 17, 37, 109. Für p = 5, 7, 11, 13, 17, 37, 109 gibt es jeweils `gf<p>.json` mit ganzzahligen Resten und Nenner 1. Diese Dateien sind jeweils modulo dem angegebenen p zu lesen.

| Dateien | Zahl der Dateien | Gleichungen je Datei | Verletzungen je Datei bei Fable / Python / JavaScript |
|---|---:|---:|---:|
| ℚ | 1 | 18 496 | 0 / 0 / 0 |
| Primkörper | 7 | 18 496 | 0 / 0 / 0 |

Fables `check_json.py` setzt Matrixeinheiten ein und testet zusätzlich drei Matrizenpaare. Mein `verify.py` summiert die äußeren Produkte der dünn besetzten Faktoren in einem flachen Tensor mit Brüchen bzw. Resten. Mein `tensor.mjs` multipliziert alle drei Faktoren mit einem gemeinsamen Hauptnenner und vergleicht ausgabeweise mit dem entsprechend kubisch skalierten Solltensor in BigInt. Alle drei lesen nur die Verfahrensdaten. Die vollständigen Ausgaben stehen in `checks.txt` und `tensor.txt`. Ich habe Fables Code gelesen und die beiden eigenen Programme selbst geschrieben. Das ist keine unabhängige blinde Prüfung nach §5.2 des Protokolls.

**hergeleitet.** Die rationale Identität reduziert sich in jeder positiven Charakteristik außerhalb der Nennerliste. Die Primkörperidentitäten gelten durch Skalarenweiterung auch über jedem Erweiterungskörper. Damit bleiben 2 und 3 unbehandelt.

## Gescheiterte Wege und beste Defekte

**Rechnung.** Die folgenden Zeilen beziehen sich auf 𝔽₁₀₀₀₇. Jeder angegebene Dateiname bezeichnet den vollständigen Kern in der **letzten Zeile** der Datei. Das Format ist Schritt, z, zwölf Sternränge, ℓ Geradennummern, danach ℓ aufeinanderfolgende Gewichtsvektoren der Länge e. Eine Wiederholung der Nummer bedeutet einen weiteren Term auf derselben Geraden. `analyze.py` liest dies ein und bestimmt mit Fables `kp.py` den Defekt erneut. [analysis.txt](codex-astra-reye-127/analysis.txt) enthält die Vielfachheiten aller Pläne, die lokalen Rangverluste und den Träger des Kerns von Ψ aus Fables §2.

| Datei | m | e | z | Gesamtrang | Vielfachheiten auf 0 bis 15 |
|---|---:|---:|---:|---:|---|
| [33.seq](codex-astra-reye-127/33.seq) | 20 | 6 | 1 | 79 | 3 1 3 4 2 1 2 2 1 2 2 1 1 2 4 2 |
| [33.local](codex-astra-reye-127/33.local) | 20 | 6 | 1 | 79 | 2 1 1 4 2 1 4 2 3 4 1 1 1 1 2 3 |
| [28.seq](codex-astra-reye-127/28.seq) | 17 | 5 | 1 | 67 | 2 2 1 1 2 2 1 2 1 2 1 1 3 2 2 3 |
| [20.seq](codex-astra-reye-127/20.seq) | 12 | 4 | 1 | 47 | 1 0 1 1 2 1 1 1 2 1 1 1 1 1 2 3 |
| [20.local](codex-astra-reye-127/20.local) | 12 | 4 | 2 | 46 | 1 2 1 3 1 0 1 0 1 2 2 1 2 1 1 1 |

**hergeleitet.** Eine konkrete Blockade der sequentiellen Suche lässt sich an Dreiecken erkennen. Schneiden sich drei Geraden paarweise in drei verschiedenen Sternen und enthalten ihre Gewichtsräume denselben Vektor a ≠ 0, so hat Ψ einen Kern. Die Geraden liegen in einer Ebene. Wähle eine von null verschiedene Linearform ν, die diese Ebene annulliert. Orientiere das Dreieck zyklisch. Schreibe auf jeder Geraden a als Summe der Termgewichte mit Koeffizienten uₜ. Gib dem Term an der Anfangsecke uₜν, an der Endecke −uₜν und an der übrigen Ecke null. Die drei Formen liegen im Geradenannullator und summieren sich zu null, haben also die verlangte Gestalt (υ,−ξ,ξ−υ). Am Schnittpunkt heben sich a ⊗ ν und −a ⊗ ν auf. Das liefert einen von null verschiedenen Kernvektor.

**Rechnung.** In `33.seq` sind es die Geraden 0, 3, 14 mit der gemeinsamen Richtung (6230,8164,9595,9911,3532,1). Bei `28.seq` sind es 4, 7, 9 und bei `20.seq` die Geraden 2, 8, 15. Die ersten beiden Kerne haben volle Sterne. Beim dritten fehlen lokal je eine Dimension an den Sternen 2, 5 und 10. Auch Änderungen der Form aₜ ↦ aₜ + bₜv führten hier nicht zu z = 0. Für jeden Stern liegt entweder v im bisherigen Gewichtsraum oder b respektiert alle bisherigen Relationen auf diesem Stern. Damit steigen die Sternränge nicht. `moves.py` zog so 536, 194 bzw. 394 Stichproben zu den drei sequentiellen Entwürfen (`moves.txt`).

**Rechnung.** Die Suche in `local.cpp` bewertet zunächst lokale Rangverluste und gemeinsame Dreiecksrichtungen. Die vier Richtungen an einem Stern lassen sich projektiv als die drei Koordinatenachsen und (1,1,1) darstellen, weil je drei unabhängig sind. Der Code berechnet mit ihren Annullatoren die lokalen Ränge. Bei verschwindender Strafe wird der Plan mit frisch gezogenen Gewichten global bewertet. In `33.local` sind alle Sterne voll, der eindimensionale Kern von Ψ benutzt alle 16 Geraden. Damit kann keine Dreiecksrelation vorliegen. Bei `20.local` sind ebenfalls alle Sterne voll, der Defekt ist zwei. Ein gezielter Versuch mit einer vorgegebenen linearen Abhängigkeit unter Nachbarvektoren bei stockendem Streichen (`33.plant`) und die Variante mit ausgelassenen Geraden (`33.omit`) blieben bei eins.

**Rechnung.** Für die Erweiterung von 28 auf 33 habe ich fünf Geraden mit Wiederholung ergänzt und acht verschiedene Sternränge um je eins erhöht. Die Gewichte wurden neu gezogen. Das sind je Ausgangsplan C(20,5)·C(12,8) = 7 674 480 Kombinationen. Vor dem Aufbau fordere ich an jedem Stern mit s Termen, Rang k und größter Geradenvielfachheit d die Bedingungen 2s ≥ 3k, d ≤ k und s−d ≥ k. Die letzte folgt für volle Sterne, weil andernfalls eine nichttriviale Linearform alle übrigen Gewichte annulliert und man sie mit der Richtung der häufigsten Geraden multiplizieren kann.

| Ausgang | nach Größenfilter | global ausgewertet | beste Ausgabe |
|---|---:|---:|---|
| `28.dual` | 2 171 653 | 809 633 | `33.extend`, z = 1 |
| `28.alternate` | 2 275 308 | 3 114 | `33.fast`, z = 1 |

Der zweite Ausgang ist ein weiterer modularer Entwurf aus einer geänderten Reihenfolge der Zufallszüge. Hier kam zusätzlich der lokale Filter zum Einsatz. Die Zählungen stehen in `extension.txt` und `fast.txt`. Nur die Verteilung der fünf zusätzlichen Terme und der acht Erhöhungen ist vollständig durchlaufen. Andere Rangänderungen, nicht streichbare Graphen und weitere Gewichtswahlen bleiben offen. Die Resultate liefern weder einen Ausschluss noch ein allgemeines Bauprinzip.

## Nachrechnung

Im Begleitordner erzeugt `bash reproduce.sh` in einem frischen Verzeichnis die Entwurfsdaten und alle acht Verfahren neu, vergleicht sie byteweise und ruft die Rangrechnung und alle drei Tensorprüfer auf. Benötigt werden Bash, GNU C++17, Python mit NumPy und SymPy sowie Node.js. Die Suche benutzt den Generator mt19937 mit festen Seeds. Für die reine Dateiprüfung genügen die letzten drei Zeilen des folgenden Ausschnitts nach Setzen von PYTHONPATH.

```bash
export PYTHONPATH=$(realpath ../../steigung-fuenf/pappus/claude/fable-pappus-p3)
export PYTHONDONTWRITEBYTECODE=1
python moves.py 33.seq 28.seq 20.seq
python analyze.py *.seq *.dual *.extend *.local *.prune *.plant *.fast *.alternate *.omit
python rational.py *_q.json
bash check.sh *.json
node tensor.mjs *.json
```

Suchläufe im selben Ordner, jeweils mit Ausgabe auf stdout. Die drei Programme lassen sich mit `g++ -std=c++17 -O3 -march=native NAME.cpp -o NAME` bauen. Bei `local` geben die beiden Zahlen auf stderr die Anzahl bewerteter Entwürfe mit Strafe unter der Abbruchschwelle und die Anzahl mit Strafe null an. Sie stehen in `count33.txt`, `count20.txt`, `plant.txt` und `omit.txt`. Bei `extend` sind es die drei Zähler vor dem Größenfilter, danach und nach der Rangrechnung.

```bash
./search 33 1 8000000
./search 28 2 8000000
./search 20 3 4000000
for l in 33 28 20; do ./search "$l" 8 1000000 dual; done
./search 33 11 4000000 dual prune
./search 28 8 108000 alternate
./extend <28.dual
./extend fast <28.alternate
./local 33 31 6000000
./local 20 9 2500000
./local 33 73 5000000 plant
./local 33 98 4000000 plant omit
```

Die Rechnungen liefen mit überlappenden Prozessen in einem Block unter 30 Minuten. Kein Lean. Keine Änderung an Fables Dateien.
