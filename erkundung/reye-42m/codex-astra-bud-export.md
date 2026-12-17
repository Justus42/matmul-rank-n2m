Außerhalb der Stufen, ungeprüft, kein Status.

# Bud-Export der Satz-A-Verfahren

- **hergeleitet** Ein Satz-A-Paar teilt genau dann den vollständigen Ausgabefaktor, wenn seine Korrektur verschwindet. Die nutzbaren Gruppen in den untersuchten Dateien kommen von gleichen linken Faktoren über Paargrenzen hinweg und auch im Kern.
- **Rechnung** Aus ⟨3,2,15:74⟩ entsteht ⟨6,4,15:260⟩. Die beiden Dateien zusammen decken jeden Körper außer dem Zweierkörper ab.
- **übernommen (Quelle)** [Lille](https://fmm.univ-lille.fr/4x6x15.html) und [Perminov, Q](https://github.com/dronperminov/FastMatrixMultiplication/blob/master/docs/ranks.md) nennen dafür 261.
- **Rechnung** Neun Zielformate liegen numerisch unter Lille, darunter aus Reye ⟨12,4,17:555⟩ und ⟨12,4,28:898⟩. Alle zwölf ausgeschriebenen Dateien ergeben je null verletzte Brent-Gleichungen.
- **offen** Ob die Längen optimal sind oder andere Quellen schon ebenso kurze Verfahren enthalten, bleibt offen.

Lesestand auf der ersten Elternlinie von `main` ist **06a694903542dc1dcfe780481478f117522c11c5**. Sein erster Elterncommit enthält den Auftrag noch nicht. Der zweite Elterncommit **1f5f6462920c5c6d44795cc162bfe7e5788a3824** bringt ihn ein und hat denselben Dateibaum.

## Wo die Buds sitzen

Ich verwende U, V, W für die beiden Eingabefaktoren und die Ausgabe in Lage des Produkts. Nach [Perminov v2](https://arxiv.org/pdf/2606.02480v2), Definition 2.9 und §§2.5–2.6, genügt Gleichheit nach Umskalieren. Für jedes von null verschiedene U teile ich durch den ersten von null verschiedenen Eintrag und vergleiche sämtliche Koordinaten exakt. Dasselbe geschieht separat für V und W. Eine gemeinsame invertierbare lineare Abbildung erhält und reflektiert Proportionalität. Das umfasst Sandwiching. Umordnen ändert die Klassen nicht, eine Achsenpermutation vertauscht ihre Rollen.

Nach [Satz A_n, §§2 und 6](../steigung-fuenf/pappus/claude/fable-pappus-p3.md) und [Dots Zerlegung, §2](chatgpt-katalog-45er.md) sind die beiden Ausgaben nach Wahl der Skalare
$X_j^*$ und $X_j^*+\epsilon_k\sum_t c_{tj}Q_t^*$.
Der Vergleich an der Koordinate von $X_j^*$ erzwingt Proportionalitätsfaktor eins. Die Unabhängigkeit der dualen Basis erzwingt dann das Verschwinden der ganzen Koeffizientenspalte. Verschiedene j und die Kernterme sind schon durch ihre Basiskoordinaten getrennt. Innerhalb eines Paares sind die beiden linken und ebenso die beiden rechten inneren Richtungen unabhängig, denn ihre beiden Rang-eins-Beiträge müssen zusammen die innere Einheitsmatrix vom Rang zwei ergeben. Damit scheidet die in [Geminis Idee](gemini-ideen.md) angenommene automatische Bud-Zahl aus.

Die andere Gruppierung sieht man etwa im rationalen 89er mit nullbasierten Nummern. Die Kernterme (0,5,18) teilen U. Die Ergänzungsterme (23,33,37,41) bilden eine Viererklasse und (24,34,38,42) eine weitere. Man kann also dieselbe innere Richtung verschiedener Paare gemeinsam verarbeiten.

Auch eine freie Neuwahl der Ausgaben bei festen Eingabeformen scheidet für sieben rationale Dateien aus. Für Reye mit m=14,17 und die rationalen Dreierbausteine mit m=13,14,15,16,25 berechnet `input_rank` in `buds.py` den Zeilenrang der abgeflachten Produkte $U_i\otimes V_i$ modulo 1009. Die Ränge sind in dieser Reihenfolge 89,108,64,69,74,79,123, jeweils die volle Länge. Alle Nenner sind dort invertierbar. Ein nichtverschwindender maximaler Minor bleibt damit auch über ℚ ungleich null. In jeder Ausgabekoordinate ist die Darstellung in diesen Produkten folglich eindeutig.

### Klassenrechnung

`buds.py` liest alle 33 Dateien aus den beiden Reye-Verzeichnissen (Muster `reye*.json`) und `erkundung/katalog-export/bausteine/`. In jeder Datei bestehen V und W ausschließlich aus Einzelklassen. Die Folge gibt die Anzahl maximaler U-Klassen der Größen 1, 2, … an. Zusammengefasste Varianten ergeben dieselbe Folge im jeweils angegebenen Grundkörper. Die Rechnung über ℚ erfasst keine zusätzlichen Kollisionen nach Reduktion.

| n, m bei Innenmaß 2 | Varianten | Folge |
|---|---|---|
| 4, 5 | ℚ | 32 |
| 4, 8 | ℚ | 23,14 |
| 4, 10 | ℚ | 16,24 |
| 4, 11 | ℚ | 14,19,6 |
| 4, 14 | ℚ und Primkörper 5,7,13 | 8,13,13,4 |
| 4, 17 | ℚ und Primkörper 5,7,11,13,17,37,109 | 4,11,14,10 |
| 3, 3/4/5 | HK über ℚ | jeweils nur Einzelklassen |
| 3, 13 | ℚ und 𝔽₂(t) | 10,11,8,2 |
| 3, 14 | ℚ und 𝔽₂(t) | 25,14,4,1 |
| 3, 15 | ℚ und 𝔽₂(t) | 0,14,2,10 |
| 3, 16 | ℚ und 𝔽₂(t) | 3,14,0,12 |
| 3, 16 | 𝔽₂ | 7,10,4,6,2,1 |
| 3, 17 | 𝔽₂ | 0,12,1,10,1,2 |
| 3, 18 | 𝔽₂ | 5,9,8,0,6,2 |
| 3, 25 | ℚ, 𝔽₂(t) und 𝔽₃ | 15,0,6,12,0,0,6 |

## Vom Block zur Datei

Sei eine Klasse nach Verschieben der Skalare in die Ausgabe gleich
$\sum_{s=1}^k U\otimes V_s\otimes W_s$.
Für den zweiten Faktor ⟨a,2,c⟩ multipliziert man die gemeinsame linke a×2-Matrix mit den k nebeneinandergelegten rechten 2×c-Matrizen. Das Ergebnis wird spaltenweise in k Teile zerlegt und mit den jeweiligen W verteilt. Explizit wird aus einem Term (L,R,S) für ⟨a,2,kc⟩

$$
 (U\otimes L,\quad \sum_s V_s\otimes R_s,\quad \sum_s W_s\otimes S_s),
$$

wobei der Index s jeweils c Spalten auswählt. Die innere Matrixmultiplikation ordnet jeder Eingabespalte genau ihre Ausgabespalte zu. Dadurch verschwinden nach Summation alle Kreuzbeiträge zwischen verschiedenen s. Das Zielformat ist ⟨na,4,mc⟩.

Für den 74er mit (a,c)=(2,1) kostet ein Zweierblock sieben Produkte nach Strassen, ein Dreierblock elf und ein Viererblock vierzehn. Also **14·7 + 2·11 + 10·14 = 260** gegenüber 296 beim gewöhnlichen Produkt. Beim binären 84er gibt es 41 disjunkte Paare und zwei Restterme, also 41·7 + 2·4 = 295.

Die weiteren verwendeten Kosten folgen aus den Dateien `hk3`, `hk4` der Bausteine, `verfahren/4x2x4-r26-s001.json` und Fables `reye_4x2x8_r51.json`. Für a=3 und Breite zwei ergänzt man Strassen um eine Zeile. Breiten sechs und acht entstehen dort durch Verdopplung von drei und vier. Bei a=4 wird Breite sechs als vier plus zwei realisiert.

| (a,c) | Kosten für k=1,2,3,4 |
|---|---|
| (3,1) | 6,11,15,20 |
| (3,2) | 11,20,30,40 |
| (4,2) | 14,26,40,51 |
| (4,4) | 26,51 (nur k bis 2 benötigt) |

So ergeben die Reye-Klassen für m=17 genau 4·6 + 11·11 + 14·15 + 10·20 = 555 und für m=14 genau 8·11 + 13·20 + 13·30 + 4·40 = 898.

## Ausgeschriebene Verfahren

Die Dateien stehen [hier](codex-astra-bud-export/), benannt nach Zielformat, Länge und Variante. Die Gleichungszahl gilt **pro Datei**. In jeder Zeile und Variante war die Fehlerzahl null. Für den Vergleich werden die Dimensionen sortiert.

| Ziel | Ausgangslänge | (a,c) | Länge | Lille | Perminov Q | Variante | Gleichungen |
|---|---:|---|---:|---:|---:|---|---:|
| 6×4×15 | 74 | 2,1 | 260 | 261 | 261 | q, f2t | 129600 |
| 6×4×17 | 84 | 2,1 | 295 | 298 | – | gf2 | 166464 |
| 12×4×17 | 108 | 3,1 | 555 | 556 | – | q | 665856 |
| 12×4×28 | 89 | 3,2 | 898 | 900 | – | q | 1806336 |
| 9×4×30 | 74 | 3,2 | 740 | 748 | – | q, f2t | 1166400 |
| 9×4×32 | 79 | 3,2 | 793 | 796 | – | q, f2t | 1327104 |
| 12×4×30 | 74 | 4,2 | 954 | 960 | – | q | 2073600 |
| 12×4×32 | 79 | 4,2 | 1018 | 1020 | – | q | 2359296 |
| 16×4×32 | 51 | 4,4 | 1312 | 1318 | – | q | 4194304 |

**Körper.** gf2 gilt in jeder Charakteristik zwei. f2t gilt in Charakteristik zwei für jedes t außerhalb {0,1}, also auf jedem solchen Körper mit mehr als zwei Elementen. q gilt in Charakteristik null und in jeder Primcharakteristik außer den folgenden Teilern der jeweiligen Skala.

| Länge | ausgeschlossene Primzahlen für q |
|---|---|
| 260, 740, 793 | 2 |
| 555 | 2,3,5,7,11,13,17,37,109 |
| 898 | 2,3,5,7,13 |
| 954, 1018, 1312 | 2,3,5,7 |

Der Vergleich mit [Lille](https://fmm.univ-lille.fr/) (Version `38cceb4e4e4e2cffaabcea641dd7e3715c9eb311`) betrifft die angezeigten Längen. Insbesondere gibt die binäre Datei mit 295 keine Aussage über ℚ. [Perminovs Tabelle](https://raw.githubusercontent.com/dronperminov/FastMatrixMultiplication/master/docs/ranks.md) endet bei Seitenlänge 16, daher die Striche. Für 4×6×15 stehen dort ZT/Z/Q = 263/263/261. SHA-256 der gelesenen Startseite und der Markdown-Datei in dieser Reihenfolge

```
7348725bde7943cfe7afc43946f3015e789f611f76265828c726b98063cce180
789bda5a05be417c3a2f7a6c33cff10ab9ed2d5970e4a4a19ec54501e8a8d14c
```

## Gescheiterte Wege

- Die 33 vermeintlichen Ausgabe-Buds beim 89er scheitern am Korrekturterm. Auch durch freie Umordnung und Sandwiching entstehen keine W-Buds. Ein Umbau mit veränderten Eingabefaktoren außerhalb dieser Äquivalenzen bleibt offen.
- Bei ⟨4,4,14⟩ und ⟨3,6,16⟩ vergrößert sich nur das Innenmaß. Jeder U-Block bleibt eine Multiplikation mit einer einzigen Zeile links. Die lineare Abbildung vom rechten Faktor in den Raum der linearen Abbildungen von links nach Ausgabe ist injektiv, damit braucht man mindestens so viele Produkte wie rechte Einträge. Es bleiben 178 gegenüber 163 und 237 gegenüber 214 (beide Kataloge).
- Bei ⟨8,4,14⟩ spart der 89er mit Strassen 34 Produkte. Die verbleibenden 322 liegen über 315 in beiden Katalogen.
- Für ⟨12,4,30⟩ liefert die reine Tabellenrechnung 952 mit Kosten 39 für ⟨4,2,6⟩. Mein ausgeschriebener Block kostet 40 und kommt zweimal vor. Ich zähle nur 954.

## Nachrechnung

Ein Rechenblock unter 30 Minuten. Im Unterordner mit Python 3.12 und SymPy 1.14 für die Konstruktion, für den separaten Prüfer genügt die Standardbibliothek.

```sh
python buds.py
python export.py
python verify.py *.json
# Optional mit lokalen Kopien der beiden oben verlinkten Tabellen
python scan.py /pfad/lille.html /pfad/ranks.md
```

`scan.py` variiert wie Perminov §3.3 den zweiten Faktor ⟨a,b,c⟩. Für jede Klassengröße k nimmt es das Minimum aus Tabellenwert für ⟨a,b,kc⟩, Schulmethode, gegebenenfalls Strassen mit Rest und allen Zweiteilungen von k mit bereits berechneten Kosten. Die Ausgabe enthält auch bloße Kandidaten ohne Abgleich der Koeffizientenkörper. Nur die obige Auswahltabelle zählt als Export.

Jede JSON-Datei enthält `shape` = [n,h,m], `ring`, `scale` = D und `terms`. Jeder Term ist ein Tripel dünn besetzter Matrizen der Größen n×h, h×m und n×m mit zeilenweisen Indizes ab null. Fehlende Einträge sind null. Die Summe berechnet D·AB, man dividiert die Ausgabe durch D. Bei f2t kodiert Bit i den Koeffizienten von tⁱ, auch bei D = 40, also t⁵+t³ = t³(t+1)².

`verify.py` liest ausschließlich die übergebene Datei je Lauf der Funktion `check`. Es summiert alle äußeren Produkte exakt in einem anfangs leeren Koeffizientenfeld, zieht D an allen Stellen ((i,j),(j,k),(i,k)) ab und zählt sämtliche von null verschiedenen Einträge. In Charakteristik zwei erfolgen Addition und Multiplikation vor diesem Vergleich mittels XOR und verschobener Bitfolgen. Als Gegenprobe änderte ich in temporären Kopien der drei 6×4-Dateien den ersten gespeicherten U-Eintrag des ersten Terms (q und f2t um eins erhöht, gf2 gelöscht). Es entstanden 224, 224 bzw. 420 Verletzungen.
