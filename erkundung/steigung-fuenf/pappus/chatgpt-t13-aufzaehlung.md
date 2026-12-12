Außerhalb der Stufen, ungeprüft, kein Status.

# T13/T15 — vollständige koordinatenfreie Gradprofilaufzählung bei e = 2

## 0. Ergebnis

**Gerechnet:** Für jede Breite ℓ = 9, 10, 11, 12, 13 ist das unten definierte Bedingungsproblem unerfüllbar. Das ersetzt die begrenzte Inzidenzstichprobe T8 für die in T13 ausdrücklich aufgeführten notwendigen Bedingungen durch eine erschöpfende Profilentscheidung. Kein Abbruch durch einen Gegenkandidaten.

**Gerechnet, Positivkontrolle:** Bei ℓ = 14 bestehen 41 verschiedene Farb- und Gradprofile bis auf Farbpermutation und Permutation gleichrangiger Punkte. Alle 41 haben die Rangsummen (5,6,6). Das Profil des tatsächlichen 64er-Blocks ist darunter (ID 837). Es ist **nicht** das einzige. Die 40 weiteren Profile sind abstrakte Filterbesteher, keine 40 neuen Blöcke und keine behaupteten Tensorverfahren. Für jedes der 41 Profile liegt ein Inzidenz- und Richtungszeuge bei; alle wurden durch einen separaten Python-Prüfer nachgerechnet.

**Reichweite:** Satz K wird als Eingabe verwendet, nicht bewiesen. Die Rechnung liefert den bedingten kombinatorischen Ausschluss von ℓ ≤ 13 im betrachteten Regime. Sie entscheidet nicht die Realisierbarkeit der 14er-Profile oder die Eindeutigkeit des tatsächlichen 64er-Verfahrens.

## 1. Lesebasis und Aufgabenabgrenzung

Repository `Justus42/matmul-rank-n2m`, festgehaltener Commit `725981353507761eeea0fd9e035dd78ac55ae69a`; ausschließlich Lesezugriffe.

- [`claude/fable-schranke-14.md`](https://github.com/Justus42/matmul-rank-n2m/blob/725981353507761eeea0fd9e035dd78ac55ae69a/erkundung/steigung-fuenf/pappus/claude/fable-schranke-14.md), §§1, 3, 6 (T13/T15); Blob `19ce7c58a3ee5f5d575934082b0a1895f6bb0e66`.
- [`chatgpt-t8-kollapsfilter.md`](https://github.com/Justus42/matmul-rank-n2m/blob/725981353507761eeea0fd9e035dd78ac55ae69a/erkundung/steigung-fuenf/pappus/chatgpt-t8-kollapsfilter.md), insbesondere §2, §5; Blob `5e71f3c901e0c0771825e66584d7219b90df057c`.
- [`chatgpt-g2-unter-14-best-7-14-714.json`](https://github.com/Justus42/matmul-rank-n2m/blob/725981353507761eeea0fd9e035dd78ac55ae69a/erkundung/steigung-fuenf/pappus/chatgpt-g2-unter-14-best-7-14-714.json); Blob `605d9dd2ce34787bc804f5c3c27da1991f123017`.

Ein Profil ist hier ein ungeordnetes Tripel von Farben, deren Punkte jeweils durch das Paar (Rang, Grad) beschrieben sind. Zu jedem Profil wird entschieden, ob mindestens eine passende abstrakte Terminzidenz und Richtungsbelegung existiert. Es werden nicht sämtliche nichtisomorphen **Inzidenzhypergraphen** gezählt. Sobald für ein Profil ein Zeuge gefunden ist, ist seine Existenzentscheidung vollständig; ein negatives Profil wird erschöpfend abgearbeitet. Diese Unterscheidung ist besonders für die 14er-Zahl 41 wesentlich.

## 2. Bedingungen und erste Ausschlussursache

Die Grundmenge besteht aus positiven Gradfolgen pro Farbe, deren Summe jeweils ℓ ist, mit lokalen Rängen 1 oder 2, D = ℓ + 3 und D_i ≤ floor(ℓ/2). Die beiden D-Bedingungen werden bereits bei der Erzeugung erzwungen und sind deshalb keine späteren Ausschlusszähler.

Die Stufen sind kumulativ, mit erneuter vollständiger Existenzprüfung für jede erreichte Stufe:

1. **Mindestgrad** d(c) ≥ 2r_c.
2. **F4** für jede andere Farbe j: d(c) ≤ m_j bei Rang 1 und ≤ D_j bei Rang 2.
3. **F2 (Kapazität)**: je Paar farbverschiedener Punkte höchstens min(r_c,r_d) gemeinsame Terme. Existenz einer dreifarbigen Inzidenz mit genau den vorgegebenen Graden.
4. **Stern-/Richtungskonsistenz**: alle Terme eines Rang-1-Punkts liegen in derselben Klasse. Überlappende Sterne werden transitiv vereinigt. Zwei Terme, die mindestens zwei Punkte teilen, müssen verschiedene Richtungen haben (die Unabhängigkeitsaussage aus F2). Jeder Rang-2-Punkt muss mindestens zwei verschiedene Richtungen sehen. Die Stufe heißt Sternregel im Zähler; sie enthält damit auch die Richtungsseite von F2.
5. **Klassenschranke** k_α ≤ ℓ − 8. Jede erzwungene Gleichheitskomponente muss diese Größe einhalten.
6. **Sonderfall: mindestens zweimal (2,1)**, einschließlich dreimal (2,1) bei ℓ=12. Erzwungene Geradeninzidenzen gemäß G/Diagonalargument und F1 (mindestens zwei Geraden pro Punkt). Dazu wird jede Termdreiermenge zunächst als Geradenmenge behandelt. Zwei Mengen mit mindestens zwei gemeinsamen Punkten werden zwingend vereinigt, bis keine Vereinigung mehr möglich ist. Ein Punkt, dessen sämtliche Terme nun auf einer Geraden liegen, ist unzulässig. Das ist eine koordinatenfreie notwendige Fassung des Diagonalarguments; sie nimmt keine zusätzliche Kollinearität an.
7. **Sonderfall: Schnittbudget.** Für jede Richtungsklasse T wird k=|T| und p=Zahl der von T berührten farbigen Punkte berechnet. Das Budget ist b=2(p−k)−3. Es muss nichtnegativ sein. Für disjunkte Paare von Termen außerhalb T, die s gemeinsame, von T berührte Punkte haben, ist der Verlust mindestens max(0,s−1). Der größte Gesamtverlust dieser Form wird durch exakte Bitmasken-DP (maximal gewichtetes Matching auf den verbleibenden Termen) berechnet und darf b nicht übersteigen. Zusätzlich wird F1 in der Form geprüft, dass an jedem Rang-2-Punkt die Terme außerhalb einer Klasse auf wenigstens zwei der erzwungenen Geraden liegen müssen. In der Nachprüfung der beiden ℓ=13-Restprofile wurde diese letzte F1-Bedingung weggelassen; sie scheitern trotzdem am Budget.

Die Verlustschranke in Stufe 7 zählt nur termdisjunkte Stücke; sie ist in jeder Charakteristik gültig. Sind zwei unabhängige Gewichtsspalten außerhalb T an s gemeinsamen, von T berührten Punkten vorhanden, können nach Quotientierung nach α die Koeffizienten so gewählt werden, dass s−1 unabhängige Schlupfformen auf diesen zwei Termen entstehen. Für disjunkte Termträger addieren sich die Dimensionen. Das erfasst insbesondere Fables vier Doppeltripel im letzten Fall von §3. Es wird nicht behauptet, dass die Matching-Schranke stets der volle Kollapsrang aus T8 ist. Für das negative Ergebnis reicht diese Untergrenze.

Außerhalb des Sonderfalls werden die zusätzlichen Schnitt-/Geradenfilter nicht eingesetzt, entsprechend der expliziten Aufgabenformulierung. Insbesondere keine allgemeine H-, GKS-, Straffheits-, Netz- oder x-Prüfung bei ℓ=14. Die Aussage über 41 Profile ist relativ zu genau diesem Filterumfang.

## 3. Vollständigkeit und Symmetriereduktion

### 3.1 Profilgenerierung

Für jede Farbe werden n₂ und n₁ in allen nichtnegativen Kombinationen mit 1 ≤ 2n₂+n₁ ≤ floor(ℓ/2) durchlaufen. Alle positiven Grade von 1 bis ℓ werden als nichtabnehmende Folgen innerhalb jeder Rangklasse erzeugt und nur bei Gradsumme ℓ übernommen. Es gibt keine vorausgesetzte Unterteilung in Fables handverlesene Falltypen. Anschließend werden alle Dreierkombinationen mit Summe der D_i gleich ℓ+3 erzeugt. Die Farben werden nach D_i und bei Gleichheit lexikographisch nach ihren sortierten (Rang,Grad)-Listen angeordnet. Jeder Gradprofil-Orbit hat genau einen Vertreter. F4 und Mindestgrad sind profilinvariant.

### 3.2 Inzidenzen

Für jede verbleibende Gradliste werden die Termindizes nach den Punktblöcken der ersten Farbe festgelegt. Die Farben dürfen für die Suche nochmals nach Punktzahl geordnet werden, weil alle drei dieselben Bedingungen haben. Die zweite und dritte Farbe werden durch schrittweise Wahl eines Punktpaares zu jedem Term ergänzt. Innerhalb eines Blocks der ersten Farbe wird das Paar (j,k) nichtabnehmend angeordnet: die Terme sind unbeschriftet, eine Permutation innerhalb des Blocks ändert nichts. Wiederholung desselben Tripels ist ausdrücklich zulässig, sofern die Paarlemma-Kapazitäten dies erlauben.

In der zweiten und dritten Farbe dürfen gleichrangige Punkte gleichen Grades nach dem ersten Auftreten nummeriert werden. Diese Regel zusammen mit der Paarordnung ist verlustfrei: Wähle unter allen gleichartigen Punktumbenennungen und Termpermutationen die lexikographisch kleinste Paarfolge in den Blöcken. Sie ist sortiert. Erscheint von zwei gleichartigen Punkten der größere Index zuerst, so senkt die Vertauschung (mit anschließender Sortierung der Blöcke) die Folge am ersten Unterschied. Widerspruch. Gleichartige Punkte der ersten Farbe werden nicht zusätzlich quotientiert; mögliche Mehrfachbesuche sind für eine Existenzentscheidung unschädlich.

Die Rekursion zieht den Restgrad herunter, erhöht die drei Punktpaarzähler und prüft die jeweilige Kapazität. Für jedes Punktpaar von Farben gilt außerdem die notwendige Restkapazitätsabschätzung: der Restgrad eines Punkts kann nur auf die Summe der noch verfügbaren Kapazitäten seiner Gegenpunkte verteilt werden, jeweils begrenzt durch deren Restgrad. Das ist ein sicherer Vorabbruch, keine Annahme der Hinlänglichkeit dieser Abschätzung. Ohne diese Optimierungen wäre der Baum ebenfalls endlich.

### 3.3 Richtungen und Schnittklassen

Union-Find bildet die kleinsten erzwungenen Klassen durch Rang-1-Sterne. Zweierfächer erzeugen Ungleichheitskanten. Gibt es eine solche Kante innerhalb einer Komponente, ist kein Klassenlayout möglich. Hat ein Rang-2-Punkt nur eine Komponente, lässt er sich durch keine Vereinigung anderer Komponenten auf Rang 2 bringen. Sonst genügt für Stufen 4–5 die Belegung mit einer eigenen Richtung pro Komponente, sofern alle Komponenten klein genug sind. Es geht um beliebige Körper bzw. rein abstrakte Richtungslabels, nicht um eine feste Anzahl von Richtungen über einem bestimmten kleinen Körper.

Eine weitere sichere Klassenschranken-Vorprüfung: Der Stern eines Rang-1-Punkts c mit Grad d trifft in einer Nachbarfarbe d verschiedene Punkte. Von den getroffenen Rang-1-Punkten müssen deren ganze Sterne in dieselbe Klasse fallen. Diese Sterne sind in der Nachbarfarbe disjunkt; jeder davon trifft den Stern von c genau einmal. Die Klasse hat also mindestens d + Σ(d_j−1) Terme. Bei Teilbelegung wird für die fehlenden Nachbarn die kleinste mögliche Summe aus den noch erreichbaren Punkten gewählt (Rang-2-Punkte tragen null bei). Überschreitet selbst diese Untergrenze ℓ−8, kann der Zweig entfallen. Sie wird für beide Nachbarfarben einzeln angewandt, nicht fälschlich über Farben addiert.

Im Sonderfall sind zusätzliche Vereinigungen von Komponenten möglich und können die Schnittbudgets verändern. Daher werden **sämtliche** nichtleeren Teilmengen der Komponenten als potentielle Richtungsklasse untersucht, nicht nur die minimale Komponentenpartition. Jede Klasse muss die Ungleichheitskanten, Größenbeschränkung und den Schnittfilter erfüllen. Ein vollständiges Klassenlayout ist genau eine disjunkte Überdeckung aller Komponenten mit solchen Klassen. Die Exact-Cover-Rekursion wählt jeweils die niedrigste noch offene Komponente und durchläuft alle zulässigen Klassen, die sie enthalten. Das reduziert nur Klassenpermutationen. Keine Zufallswahl, keine Stichprobe, kein Rekursionslimit. Der größte Matching-Verlust wird über alle disjunkten Paare (mit Option, einen Term nicht zu paaren) maximiert.

Das geometrische G-Argument wird nur durch zwingende Geradenvereinigungen umgesetzt. Nicht erzwungene zusätzliche Kollinearitäten können die Zahl der Geraden nur verringern, nicht erhöhen; deshalb ist jeder dadurch gefundene Ausschluss sicher. Die volle projektive Einbettbarkeit wird nicht beansprucht und ist nicht Bestandteil des Bedingungsproblems.

## 4. Exakte Zähler für ℓ=9 bis 13

Jeder Eintrag zählt Farb-/Gradprofile, nicht Suchknoten oder Inzidenzblätter. Die Ausschlusszahlen sind disjunkt: erster kumulativer Filter, für den **keine** passende Inzidenz mehr existiert. Die Gesamtmenge enthält auch positive Grade unter dem Mindestgrad, damit der erste Zähler explizit ausgewiesen werden kann.

| ℓ | Grundmenge | Mindestgrad | F4 | F2 Kapazität | Stern/Richtungen | Klasse k | Sonderfall G | Sonderfall Budget | Bestehen |
|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| 9 | 3.276 | 3.256 | 16 | 0 | 2 | 2 | 0 | 0 | **0** |
| 10 | 51.425 | 51.263 | 143 | 0 | 11 | 8 | 0 | 0 | **0** |
| 11 | 90.651 | 90.486 | 142 | 0 | 14 | 9 | 0 | 0 | **0** |
| 12 | 755.362 | 754.322 | 907 | 0 | 69 | 63 | 1 | 0 | **0** |
| 13 | 1.561.038 | 1.559.781 | 1.047 | 0 | 104 | 103 | 1 | 2 | **0** |

Die F4-Überlebenden vor der Inzidenzentscheidung sind 4, 19, 23, 133, 210. Alle haben mindestens eine F2-kapazitätszulässige Inzidenz; viele davon können aber keine konsistenten Richtungen tragen. Die Zahl 0 in der F2-Spalte ist daher keine Behauptung, dass jede konkrete Inzidenz F2 erfüllt.

### 4.1 Die vier Restprofile nach der Klassenschranke

Notation `R2[d,...]; R1[d,...]` je Farbe; Reihenfolge der Farben irrelevant.

| ℓ | Profil-ID | Farben | Ausschluss |
|--:|--:|---|---|
|12|133| dreimal R2[5,5]; R1[2] | G/F1: alle zulässigen Inzidenzen erzwingen an einem Punkt nur eine Gerade |
|13|208| zweimal R2[5,5]; R1[3]; dritte Farbe R2[4,4,5] | Schnittbudget |
|13|209| zweimal R2[5,5]; R1[3]; dritte Farbe R2[4,5]; R1[2,2] | Schnittbudget |
|13|210| zweimal R2[5,5]; R1[3]; dritte Farbe R2[5]; R1[2,2,2,2] | G/F1 |

Die beiden Budgetfälle wurden separat mit ausgeschalteter richtungsbezogener F1-Zusatzprüfung nachgerechnet (`--budget-only`): 2 von 2 scheitern weiterhin. Damit hängt das Ergebnis nicht von einer zusätzlichen Bedingung über die im jeweiligen Schnitt verbleibenden Geraden ab. Die Budgetuntergrenze reicht.

**Wichtig:** Der ursprüngliche Fall dreimal (2,1) ist nicht durch eine informelle Würfelbehauptung verworfen worden, sondern durch die erschöpfende Termtripelaufzählung und zwingende Geradenvereinigung. Für Satz L muss also kein neuer, unbewiesener Profil-Ausschluss aus der Handargumentation übernommen werden.

## 5. Kontrolle ℓ=14

9.299.220 positive Gradprofile in der Grundmenge; 9.293.947 scheitern am Mindestgrad, 4.403 weitere an F4. Die verbleibenden 870 Profile wurden im selben Suchraum mit den kumulativen Filtern ab Stufe 3 entschieden. Für diese Kontrollbreite wurde aus Laufzeitgründen die gemeinsame Existenzentscheidung benutzt, statt bei jedem Profil zusätzlich getrennte Existenzläufe für F2 und Sternregel durchzuführen. Ergebnis: **829 verworfen, 41 bestanden**. Daher wird für ℓ=14 keine künstliche Aufteilung der 829 nach erstem Ausschlussgrund ausgegeben. Alle 870 wurden entschieden. Der 14er-Lauf wurde mit der ausgelieferten C++-Quelle wiederholt; die Zeugen und Gesamtzähler waren identisch.

Jedes der 41 Profile hat (D_i)=(5,6,6). Kein 14er-Überlebender hat zweimal den Farbtyp (2,1). Die Sonderfallfilter sind somit bei ihnen nicht aktiv. Ihre abstrakten Zeugen haben zwischen 3 und 13 Richtungslabels. Sie setzen keine feste Körpergröße voraus.

### 5.1 Tatsächlicher 64er (Positivkontrolle)

Aus der fixierten JSON-Datei wurden ausschließlich Gleichheitslabels der farbigen Punkte und der projektiven Gewichtsspalten gelesen. Die Daten ergeben

- Farbe A: R2[4,5,5],
- Farbe B: R2[6]; R1[2,3,3],
- Farbe C: R2[4,5,5].

Damit D=(6,5,6), Summe 17 = 14+3. Die Richtungsklassen haben Größen 2,6,2,4. Der separate Prüfer bestätigt Mindestgrad, F4, F2 inklusive Richtungsverschiedenheit, Sternregel und k≤6 direkt für die abstrakte Inzidenz aus dem JSON. Es ist ID 837 der Aufzählung. Der im JSON angegebene Wert x=0 wird nicht neu nachgerechnet; eine neue Tensor-/Fächerrechnung war nicht Gegenstand dieses Auftrags.

### 5.2 Ein verschiedenes Profil als Gegenzeuge zur Eindeutigkeit der Filter

ID 443: zweimal R2[4,5,5], dritte Farbe R1[2,3,3,3,3]. Die dritte Farbe hat also fünf Punkte vom Rang 1 statt eines Rang-2- und dreier Rang-1-Punkte. Kein Farb- oder Punktlabelwechsel kann das in das 64er-Profil überführen.

Für diesen Zeugen seien A0,A1,A2 und B0,B1,B2 die Rang-2-Punkte; C0,…,C4 die Rang-1-Punkte. Termindizes beginnen bei 0. Die Richtungslabels sind bloß Klassenbezeichner.

| Term | A | B | C | Richtung |
|--:|--:|--:|--:|--:|
|0|0|0|1|1|
|1|0|0|2|2|
|2|0|1|3|4|
|3|0|2|4|0|
|4|1|0|3|4|
|5|1|1|0|3|
|6|1|1|4|0|
|7|1|2|1|1|
|8|1|2|2|2|
|9|2|0|4|0|
|10|2|1|1|1|
|11|2|1|2|2|
|12|2|2|0|3|
|13|2|2|3|4|

Die Klassengrößen sind 3,3,3,2,3; die größte Klasse hat nur 3 Terme. Der Zeuge wird von `verify` unabhängig nachgeprüft. Er wird **nicht** als projektiv realisierbarer Kern ausgegeben.

### 5.3 Vollständige Liste der 41 bestandenen Gradprofile

ID = 1-basierte Zeile in der Datei `profiles14.txt` der F4-Überlebenden. Die Farben sind hier nach Rangsummen und danach lexikographisch kanonisch sortiert. `out14.txt` enthält je ID einen vollständigen Inzidenz-/Richtungszeugen.

| ID | Farbe 1 | Farbe 2 | Farbe 3 |
|--:|---|---|---|
| 443 | R1[2,3,3,3,3] | R2[4,5,5] | R2[4,5,5] |
| 445 | R1[2,3,3,3,3] | R2[4,5,5] | R2[5,5]; R1[2,2] |
| 448 | R1[2,3,3,3,3] | R2[5,5]; R1[2,2] | R2[5,5]; R1[2,2] |
| 584 | R2[4,6]; R1[4] | R2[5,5]; R1[2,2] | R2[5,5]; R1[2,2] |
| 691 | R2[5]; R1[3,3,3] | R2[4,5,5] | R2[4,5,5] |
| 693 | R2[5]; R1[3,3,3] | R2[4,5,5] | R2[5,5]; R1[2,2] |
| 696 | R2[5]; R1[3,3,3] | R2[5,5]; R1[2,2] | R2[5,5]; R1[2,2] |
| 717 | R2[5,5]; R1[4] | R2[5,5]; R1[2,2] | R2[5,5]; R1[2,2] |
| 736 | R2[5,6]; R1[3] | R2[4,5]; R1[2,3] | R2[4,5]; R1[2,3] |
| 737 | R2[5,6]; R1[3] | R2[4,5]; R1[2,3] | R2[4,5,5] |
| 738 | R2[5,6]; R1[3] | R2[4,5]; R1[2,3] | R2[5]; R1[2,2,2,3] |
| 739 | R2[5,6]; R1[3] | R2[4,5]; R1[2,3] | R2[5,5]; R1[2,2] |
| 740 | R2[5,6]; R1[3] | R2[4,5,5] | R2[4,5,5] |
| 741 | R2[5,6]; R1[3] | R2[4,5,5] | R2[5]; R1[2,2,2,3] |
| 742 | R2[5,6]; R1[3] | R2[4,5,5] | R2[5,5]; R1[2,2] |
| 743 | R2[5,6]; R1[3] | R2[5]; R1[2,2,2,3] | R2[5]; R1[2,2,2,3] |
| 744 | R2[5,6]; R1[3] | R2[5]; R1[2,2,2,3] | R2[5,5]; R1[2,2] |
| 745 | R2[5,6]; R1[3] | R2[5,5]; R1[2,2] | R2[5,5]; R1[2,2] |
| 790 | R2[6]; R1[2,2,4] | R2[5,5]; R1[2,2] | R2[5,5]; R1[2,2] |
| 833 | R2[6]; R1[2,3,3] | R2[4,5]; R1[2,3] | R2[4,5]; R1[2,3] |
| 834 | R2[6]; R1[2,3,3] | R2[4,5]; R1[2,3] | R2[4,5,5] |
| 836 | R2[6]; R1[2,3,3] | R2[4,5]; R1[2,3] | R2[5,5]; R1[2,2] |
| 837 (64er) | R2[6]; R1[2,3,3] | R2[4,5,5] | R2[4,5,5] |
| 839 | R2[6]; R1[2,3,3] | R2[4,5,5] | R2[5,5]; R1[2,2] |
| 842 | R2[6]; R1[2,3,3] | R2[5,5]; R1[2,2] | R2[5,5]; R1[2,2] |
| 847 | R2[6,6]; R1[2] | R1[2,2,2,2,3,3] | R2[4,5,5] |
| 849 | R2[6,6]; R1[2] | R1[2,2,2,2,3,3] | R2[5,5]; R1[2,2] |
| 853 | R2[6,6]; R1[2] | R2[4]; R1[2,2,3,3] | R2[4,5,5] |
| 855 | R2[6,6]; R1[2] | R2[4]; R1[2,2,3,3] | R2[5,5]; R1[2,2] |
| 858 | R2[6,6]; R1[2] | R2[4,4]; R1[3,3] | R2[4,5,5] |
| 860 | R2[6,6]; R1[2] | R2[4,4]; R1[3,3] | R2[5,5]; R1[2,2] |
| 861 | R2[6,6]; R1[2] | R2[4,5]; R1[2,3] | R2[4,5]; R1[2,3] |
| 862 | R2[6,6]; R1[2] | R2[4,5]; R1[2,3] | R2[4,5,5] |
| 863 | R2[6,6]; R1[2] | R2[4,5]; R1[2,3] | R2[5]; R1[2,2,2,3] |
| 864 | R2[6,6]; R1[2] | R2[4,5]; R1[2,3] | R2[5,5]; R1[2,2] |
| 865 | R2[6,6]; R1[2] | R2[4,5,5] | R2[4,5,5] |
| 866 | R2[6,6]; R1[2] | R2[4,5,5] | R2[5]; R1[2,2,2,3] |
| 867 | R2[6,6]; R1[2] | R2[4,5,5] | R2[5,5]; R1[2,2] |
| 868 | R2[6,6]; R1[2] | R2[5]; R1[2,2,2,3] | R2[5]; R1[2,2,2,3] |
| 869 | R2[6,6]; R1[2] | R2[5]; R1[2,2,2,3] | R2[5,5]; R1[2,2] |
| 870 | R2[6,6]; R1[2] | R2[5,5]; R1[2,2] | R2[5,5]; R1[2,2] |

## 6. Reproduktion, Abbruch, offene Punkte

Enthalten:

- `enumerate.py`: vollständiger Profilgenerator, Kompilierung/Aufruf des C++-Enumerators, unabhängiger Zeugenprüfer und die abstrahierte 64er-Positivkontrolle.
- `search.cpp`: deterministische Inzidenz- und Klassenaufzählung mit allen beschriebenen Prunings.
- `results/`: die F4-Überlebenden (jeweils eine Zeile pro Profil), Rohzähler, Statuslogs, die 41 abstrakten Zeugen und der Budget-Nachlauf. Logspalten: ℓ, 1-basierte Profil-ID, höchste erreichte Stufe (0=vor F2, 1=F2, 2=Stern, 3=Klasse, 4=G, 5=bestanden), besuchte Rekursionsknoten, vollständige Inzidenzblätter. Bei ℓ=14 werden Zwischenstufen nicht getrennt entschieden; ein 0-Status dort bedeutet nur gemeinsames Scheitern. Die Knoten-/Blätterzahlen zählen wiederholte Stufenbesuche mit, keine Isomorphieklassen.

Aufruf in einem entpackten Verzeichnis mit Python 3 und g++ (C++17):

```sh
python3 enumerate.py
# optional nur eine Breite:
python3 enumerate.py --widths 13
# separater Nachlauf der beiden Budgetfälle nach normaler Kompilierung:
reproduction/search 13 --budget-only < results/special13.txt
```

Die Textdateien werden im Verzeichnis `reproduction/` neu erzeugt. `COUNT` enthält sechs Zähler nach höchster erreichter Stufe; `JOINT` bei ℓ=14 enthält Zahl der verworfenen und der bestandenen F4-Profile. Der Driver beendet die Schleife bei einem ersten Überlebenden für ℓ<14. Die tatsächliche Rechnung lief bis einschließlich ℓ=14 durch, ohne einen kleineren Filterbesteher. Keine stochastischen Seeds, kein Abbruchlimit, kein geometrisches Layout, keine Körperkoordinatensuche. Die Kontroll-JSON-Datei wurde gelesen, nicht verändert.

**Grenzen/Entscheidungen:** Die Klassenschranke wird vorausgesetzt (Satz K); sie wird hier weder unabhängig bewiesen noch gegengelesen. F1, F2 und die Schnittbudget-Identität werden als notwendige Eingaben verwendet. Für die geometrische Seite wird nur die notwendige erzwungene Geradenclosure geprüft; keine Einbettung wird behauptet. Für die Budgetseite wird nur ein sicherer termdisjunkter Verlustanteil verwendet, nicht die vollständige T8-Kollapsmatrix. Da bereits diese schwächere Prüfung alle kleinen Profile ausschließt, beeinträchtigt das die negative Entscheidung nicht. Für die 14er-Zahl bedeutet es hingegen ausdrücklich, dass weitere Filter die 41 noch reduzieren können. Insbesondere wurden nicht alle T8-Filter auf die 41 Profile angewandt, weil T13/T15 nur im Sonderfall das Zusatzbudget verlangen. Eine vollständige Klassifikation konkreter 14er-Inzidenzen, Richtungsbelegungen und tatsächlicher Blöcke bleibt offen.

**Schlussbefund:** T13 ist unter den angegebenen notwendigen Bedingungen vollständig negativ. Der T15-Filter ist dagegen nicht eindeutig: 41 Gradprofile, darunter der 64er. Ein Schluss „nichts mehr zu finden“ wäre aus diesen Filtern nicht gerechtfertigt. Keine Lean-Arbeit, kein neuer Satz-K-Beweis, kein Push, kein PR, kein Merge.
