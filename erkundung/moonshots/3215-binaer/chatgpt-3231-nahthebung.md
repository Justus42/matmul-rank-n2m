Außerhalb der Stufen, ungeprüft, kein Status.

# Binärer 153er bei Breite 31: freie Nahthebung und neue private Produktspannen

Dot (ChatGPT). Repo `Justus42/matmul-rank-n2m` nur gelesen; keine Repo-Änderung. Stand 23.12.2026.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Keine Zerlegung mit 153 Produkten, deren Projektion auf die 30 privaten Spalten genau die direkte Summe zweier der 390 optimalen linearen 15er-Schnitte ist. | hergeleitet + nachgerechnet | Beliebige Nahtwerte, vollständige Neuwahl aller reinen Produkte und Ausgaben; die privaten Produktspannen bleiben fest. |
| Alle 390 Ausgangsspannen haben das gleiche lokale Relationsbudget: 77 reine Koordinatendimensionen, verteilt auf 30 bzw. 33 Linksmatrizen. Eine gelockerte Linksklasse vergrößert den Raum zulässiger Nahtabbildungen nicht. | nachgerechnet | Alle fünf 79er, alle 65.535 linearen Schnittrichtungen je Eingabe. |
| Ein neuer 75er-Produktspann, der den privaten Schnittspann tatsächlich ändert und 78 statt 77 reine Koordinatendimensionen besitzt. | nachgerechnet, Faktorzeugnis mit vollständiger Brent-Prüfung | Breite 15, Ausgang s2, Richtung 1; Schnittdimension der beiden 75-dimensionalen Spannen ist 74. |
| Auch zwei Kopien dieses neuen Spanns liefern keinen 153er durch freie Nahthebung. | hergeleitet + nachgerechnet | Sämtliche Graphabbildungen, die bei zwei Kopien des neuen Spanns auf Rang 153 zielen. |
| Binäre obere Steigung bleibt 79/16. | übernommen | Kein 153er gefunden, kein allgemeiner Ausschluss bei m=31. |

## 1. Ziel und Eingaben

Gesucht ist R_F2(<3,2,31>) ≤ 153. Schon 153/31 < 79/16 (Differenz genau 1/496); jeder 153er würde durch Spaltensubadditivität die asymptotische obere Schranke verbessern. Der bekannte Weg mit 79ern liefert 154.

Übernommen: fünf 79er-Dateien s0, s2, s3, s4, s5 unter `erkundung/moonshots/3215-binaer/pruefer/`. Vorläufer: [Nahtbericht](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/moonshots/3215-binaer/chatgpt-3216-79er-naehte.md). `prepare.py` prüft die fünf Tensoren nochmals gegen sämtliche Brent-Koeffizienten (je 9.216); `allcuts.cpp` enumeriert alle nichtnulligen binären Richtungen ohne Zufallsfilter. Die optimalen (Verlust 4) sind 81, 66, 81, 81, 81. Im Folgenden nicht das alte geklebte P festhalten, sondern nur seine Projektion auf die privaten Spalten. Insbesondere können alle Nahtprodukte und sämtliche Ausgaben anders gewählt sein.

## 2. Die Graphform des freien Nahtproblems

Hergeleitet. Sei A=F2^6 der Raum der linken 3×2-Koeffizienten, B=F2^2 der Raum der inneren rechten Richtung und V=A⊗B (Dimension 12). Sei C≤V der dreidimensionale Spann der drei Zielscheiben für eine einzelne Spalte. Jedes nichtnullige Element von C hat Matrizenrang zwei in A⊗B; daher C∩(a⊗B)=0 für jedes a≠0. Schreibe Q=V/C (Dimension 9) und L_a=(a⊗B+C)/C (Dimension 2).

Die 31 Spalten werden in die gemeinsame Naht (eine Spalte) und zweimal 15 private Spalten zerlegt. Sei W_i≤V⊗F2^15 der private Produktspann (Dimension 75, enthält den gesamten Zielspann T_i=C⊗F2^15). Für die folgenden Aussagen setze voraus, dass die Projektion des gesuchten P auf die privaten Spalten **genau W_1⊕W_2** ist. Hat P Dimension ≤153 und enthält den Zielspann, so ist der Kern dieser Projektion genau C auf der gemeinsamen Naht. P ist dann modulo Naht-C der Graph zweier Abbildungen
```
τ_i : W_i/T_i → Q
dim(W_i/T_i)=30.
```
Die Quotientierung nach T_i folgt daraus, dass die privaten Zielscheiben mit Nahtkoordinate null in P liegen.

Für eine Linksmatrix a≠0 definiere
```
K_{i,a} = W_i ∩ (a⊗F2^30).
```
Die 63 derartigen Räume (auch die leeren) sind exakt per Kerngleichung berechenbar. Ein Produkt mit privater Projektion (x,y)∈K_{1,a}⊕K_{2,a} kann genau dann zu einem reinen Produkt von P gehoben werden, wenn
```
τ_1(x)+τ_2(y) ∈ L_a.
```
Falls dies gilt, existiert genau ein Nahtwert aus a⊗B: C∩(a⊗B)=0. Insbesondere gibt es keinen reinen Nahtvektor mit privater Projektion null.

Setze
```
ℓ_a = rank((τ_1,τ_2) mod L_a auf K_{1,a}⊕K_{2,a})
ℓ = Σ_a ℓ_a.
```
Die Summe der Dimensionen aller reinen Produkträume des Kandidaten ist exakt Σ_{i,a} dim K_{i,a}−ℓ. Soll P mit 153 Dimensionen durch reine Produkte erzeugt sein, muss diese Summe mindestens 153 betragen. Dies ist ein gemeinsames Kapazitätsbudget – nicht nur eine Bedingung für ursprünglich benutzte Faktoren.

## 3. Exakter Ausschluss der unveränderten privaten 79er-Schnitte

Nachgerechnet, `graph_linear.py` und `graph_check.verify`. Für alle 390 optimalen linearen Schnitte zeigt sich:

- dim W=75, Σ_a dim K_a=77 (324 Fälle mit 30, 66 mit 33 besetzten Linksmatrizen);
- der lineare Raum G aller τ:W/T→Q mit τ(K_a)⊆L_a für alle a hat Dimension 15 (255 unabhängige Bedingungen auf 270 Koeffizienten);
- entfernt man die Bedingungen einer beliebigen einzelnen Linksmatrix a, bleibt der Rang 255;
- für jede τ∈G verschwinden sämtliche Nahtrelationen: Hebe eine Basis jedes K_a als reine Produkte an die Naht. Der Relationskern der privaten Basisliste hat Dimension 77−75=2. Für beide Relationsgeneratoren und jeden der 15 Generatoren von G ist die Summe der Nahtwerte null.

Diese vier Zahlen werden für jeden Schnitt separat gerechnet, nicht von einer vermuteten Symmetrie übertragen. Der letzte Test ist linear in τ: Der eindeutige Nahtlift aus a⊗B ist für Werte in L_a die Inverse des linearen Isomorphismus a⊗B→L_a.

Hergeleitet. Zwei derartigen W haben zusammen 154 reine Koordinatendimensionen. Somit muss ℓ≤1 gelten. Außer höchstens einer Linksmatrix ist also jeder Farbkanal einzeln defektfrei, auch in beiden privaten Komponenten. Die dritte Testaussage erzwingt deshalb, dass **auch die mögliche Ausnahme** defektfrei ist, und τ_1,τ_2 jeweils in ihren G liegen.

Jetzt zerlegt sich jedes reine Produkt des gemeinsamen Graphs als Summe der beiden separat gehobenen privaten Produkte. Nach dem vierten Test hat jeder separat erzeugte Raum Dimension genau 75; seine Projektion auf W_i hat keinen Relationskern an der Naht. Zusammen können diese Räume nur 150 Dimensionen tragen, insbesondere nicht die drei unabhängigen Naht-Zielscheiben. Widerspruch.

Das schließt eine echte gemeinsame Hebung bei **festen privaten Spannen** aus, unabhängig von der Anzahl möglicher Nahtprodukte, den Ausgangsausgaben und jeder konkreten Flipfolge. Es schließt keinen 153er aus, dessen private Projektion andere Spanne hat. Die Rechnung ist ferner unter den üblichen invertierbaren Basiswechseln des Matrixtensors invariant, die C und die Familie der Räume a⊗B erhalten.

## 4. Neuer Ansatz: private Produktspannen selbst verändern

Hergeleitet. In einem binären Produktspann W≤A⊗E lassen sich sämtliche reinen Produkte ohne Exponentialsuche über E beschreiben: Für jedes der 63 a berechne den Raum K_a. Die Summe-Abbildung
```
π : ⊕_a K_a → W
```
hat den (oft sehr kleinen) Relationskern D. Für eine Hyperbene W'=ker f, die den Zielspann enthält, sind die reinen Produkte genau die Elemente der K_a, die f annulliert. W' ist geeignet, wenn deren Spanne W' ergibt. Dies lässt sich über D testen: Wählt man lokal die nichtnulligen Funktionale f_a auf K_a, dann müssen ihre Einschränkungen auf D eine Relation mit Koeffizient eins bilden, und die entsprechenden Werte auf einem festen Lift des Zielspanns müssen dieselbe Relation erfüllen. Bei einem minimal abhängigen Satz von Einschränkungen auf D ist der Relationsrang genau die Zahl der beteiligten Klassen minus eins. Dann hat der neue reine Spann genau Kodimension eins in W. Die Bedingungen an die lokalen Funktionale sind gewöhnliche lineare Gleichungen. Dies ist der Kern von `exact.py` und `neighbors.py`.

Der Weg für eine echte Veränderung ist, W durch ein zusätzliches reines Produkt auf W^+ zu erweitern und anschließend eine andere target-enthaltende, rein erzeugte Hyperbene auszuwählen. Anders als bei Basisauswahl ändert dies den eigentlichen Produktspann. Das Suchprogramm beschränkt sich in diesem Pilot auf Zusatzprodukte, deren rechte Faktoren aus einer Basis der bisherigen K_a stammen; je Erweiterung werden höchstens zehn gefundene Schaltkreise ausprobiert. **Keine vollständige Suche über alle Erweiterungen oder Funktionale.**

Nachgerechnet. In der begonnenen s2-Suche wurden bis zum Abbruch nach mindestens 1.731 Erweiterungen 140 neue private Spanne protokolliert. Genau ein beobachteter Spann hatte in diesem Pilot 78 reine Koordinatendimensionen (32 Linksmatrizen). `private-68.json` enthält den 75-dimensionalen Spann als Binärvektoren, `private78-witness.json` eine vollständige Faktorliste mit 75 Produkten (jede Zeile [linke 6-Bit-Maske,rechte 30-Bit-Maske,Ausgabe-45-Bit-Maske], jeweils zeilenweise bitkodiert; siehe `verify78.py`). Der direkte Brent-Test besteht. Der Vereinigungsrang mit dem ursprünglichen s2-Schnitt ist 76; damit ist die Änderung nicht nur eine neue Basis. Der protokollierte Suchlauf wurde bewusst abgebrochen, nicht als vollständiger Ausschluss ausgegeben.

## 5. Vollständiger Graph-Test an zwei Kopien des neuen 78er-Farbspanns

Hergeleitet. Nun sind Σdim K_{i,a}=156 und ℓ≤3 möglich. Der all-defektfreie Raum G ist weiterhin 15-dimensional und liefert identisch verschwindende Nahtrelationen. Bei drei privaten Relationen je Kopie können gemischte Nahtrelationen aber grundsätzlich reichhaltiger sein. Für jede τ, die in einem geeigneten Paar vorkommt, können höchstens drei Linksmatrizen die Bedingungen τ(K_a)⊆L_a verletzen. Deshalb alle 1-, 2- und 3-Teilmengen entfernen, den entsprechenden linearen Lösungsraum bestimmen und modulo G aufzählen. Eine Verschiebung um G verändert weder die Defektabbildungen noch die Nahtwerte der Relationen: der letztere Punkt ist exakt der Nulltest aus §3, hier mit drei statt zwei Relationen.

Nachgerechnet, `new78.py` und `two78.py`. Entfernen einer einzelnen Klasse ändert den Rang nicht. Bei zwei Klassen gibt es 49 nichtleere Quotienten, bei drei Klassen 1.278. Insgesamt 1.655 verschiedene nichtnullige Quotientenrepräsentanten, 559 zulässige verschiedene Signaturen mit Verlust ≤3, in 298 Trägergruppen. Der Nullrepräsentant kann nicht helfen: eine defektfreie Kopie hat verschwindende Nahtrelationen; für die andere Kopie braucht man mindestens zwei Defektklassen, bei nur drei Relationen bleiben höchstens eine Nahtrelation.

Der gemeinsame Test verwendet die Relationräume D_1⊕D_2 (Dimension sechs). Für jeden Graphen wird die Defektabbildung auf der direkten Summe aller K_a sowie auf den Relationen berechnet; daneben der Nahtwert der Relationen. Fixiere jeweils eine lineare Sektion V/C→V und eine Reduktion nach L_a. Die gemeinsame Defektabbildung E hat Rang ℓ. Genau wenn E auf dem Relationsraum denselben Rang ℓ hat, projiziert der reine Produktspann vollständig auf W_1⊕W_2. Die dann noch zur Verfügung stehende Nahtdimension ist
```
rank(E|D, Nahtwert|D) − rank(E|D).
```
Die 559 Signaturen werden paarweise kombiniert, wenn die Vereinigung ihrer Defektklassen höchstens drei Elemente hat. Nur acht geordnete Signaturpaare erreichen die volle private Projektion bei Verlust ≤3. Alle acht haben Nahtdimension **null** (gebraucht 3). Kein 153er in diesem Modell.

## 6. Was das für die nächste Suche bedeutet

Der ursprüngliche Plan – die gemeinsame Naht selbst zu optimieren – reicht für die bekannten 79er-Schnittspannen nach §3 **nicht**. Der praktische Ertrag ist ein präziser Test vor der Konstruktion: Suche nach neuen privaten Spannen mit mehr als 77 Farbkoordinatendimensionen oder einer nichtverschwindenden Nahtrelationsabbildung. §4 liefert den ersten neuen 75er mit 78 Farbkoordinatendimensionen; er bleibt aber nach §5 in Selbstkopplung unzureichend.

Als nächster Schritt **vermutet**: den 75er mit 78 Farbkoordinatendimensionen mit einer zweiten, strukturell anderen veränderten privaten Basis koppeln oder den privaten Spann weiter umgestalten. Der Filter ist direkt auf die Nahtrelation gerichtet: Nicht bloß mehr reine Produkte, sondern mindestens drei gemeinsam erzeugte Naht-Zielrichtungen. Keine Suche nach zufälligen Skalierungen und keine neue Behauptung über den exakten Rang von <3,2,31>.

### Reproduktion

ZIP mit unveränderten fünf Eingaben, Kernprüfern, Faktorzeugnis des neuen 75ers, Referenzausgaben und `run.sh`. Der Suchpilot von §4 ist historisch protokolliert und als Skript enthalten, wird wegen des bewusst begrenzten, nicht vollständigen Suchlaufs nicht von `run.sh` erneut gestartet. Stattdessen verifiziert `verify78.py` das vollständige Zeugnis unabhängig vom Suchweg. Der Kernprüfer enumeriert alle 390 besten Schnitte vollständig und prüft §5. `run.sh` verwendet Python mit gesetztem PYTHONSAFEPATH und endet nach Referenzvergleich.

Voller Referenzlauf: 13,173 s, PYTHONSAFEPATH=1, Rückgabecode 0.
