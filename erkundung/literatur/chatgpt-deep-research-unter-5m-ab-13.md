Außerhalb der Stufen, ungeprüft, kein Status.

ChatGPT Deep Research, 12.12.2026, im Auftrag von Justus; Text unverändert (Zitiermarken der Oberfläche belassen).

# Literaturprüfung zu ⟨3,2,m⟩ unter \(5m\) für \(m\ge 13\)

## Ergebnis und Prüfstatus

**Stand: 12. Dezember 2026.** In den gezielt überprüften aktuellen Quellen habe ich **keinen veröffentlichten exakten bilinearen Algorithmus** für \(\langle3,2,m\rangle\), \(\langle2,3,m\rangle\) oder eine andere Permutation davon mit **strikt weniger als \(5m\)** Produkten für irgendein ganzzahliges \(m\ge13\) gefunden. Das ist ausdrücklich **keine globale Neuheitsbehauptung**: Es ist das Ergebnis der unten dokumentierten, quellenbezogenen Prüfung der verlangten Flip-Graph-/SAT-Literatur, der aktuellen Sedoglavic-Tabelle und der Hopcroft–Kerr-Quellen.

Den bereits vorhandenen Bericht im Repository habe ich als Ausgangspunkt gelesen und seine Schlussfolgerungen nicht einfach wiederholt. Er hielt bereits fest, dass Sedoglavics damalige Einträge für die relevante Familie auf \(5m\) lagen und dass Hopcroft–Kerr für \(p=3,n=m\) lediglich die Konstruktion \(5m\) liefert, nicht aber deren allgemeine Optimalität für \(m\ge13\). citeturn608770view2 Die erneute Prüfung war deshalb auf Änderungen und zusätzliche Quellen bis zum Stichtag gerichtet.

Die stärkste aktuelle Gegenprobe ist Sedoglavics laufend gepflegte Sammlung: Für **jedes \(m=13,\ldots,27\)** steht der Eintrag \(\langle2,3,m\rangle\) weiterhin exakt bei \(5m\); nirgends steht \(5m-1\) oder weniger. Die Tabelle bezeichnet ihre Werte ausdrücklich als obere Schranken aus Tensorzerlegungen für **nichtkommutative** Matrixmultiplikation. citeturn782343view0turn268861view0 Zusätzlich führt Perminovs 2026er Open-Source-Korpus für alle von ihm abgedeckten Zielgrößen \(m=13,\ldots,16\) ebenfalls exakt \(65,70,75,80\) über \(ZT\), \(\mathbb Z\) und \(\mathbb Q\); sein Dateiformat speichert vollständige bilineare \(U,V,W\)-Zerlegungen und damit exakte Rank-Algorithmen, nicht Border-Rank-Grenzprozesse. citeturn782343view2turn782343view1

Bei Hopcroft–Kerr ist die wichtige begriffliche Trennung klar: Die Formel
\[
\left\lceil\frac{3pn+\max(n,p)}2\right\rceil
\]
ist eine **obere Schranke durch einen Algorithmus**. Für \(p=3,n=m\ge3\) wird daraus exakt \(5m\). Die von den Autoren im Abstract behauptete Minimalität gilt dagegen nur für \(p=1\) oder \(2\) bei beliebigem \(n\) sowie für \(p=n=3\); sie umfasst **nicht** \(p=3,n\ge13\). citeturn782343view3turn782343view4

## Sedoglavics aktuelle Tabelle für \(m=13\) bis \(27\)

Fundort ist Sedoglavics „Collection of fast matrix multiplication algorithms“, Seite `algo_32.html`; die Tabelle trägt die Überschrift „Upper bounds on non-commutative products in matrix multiplication“ und gibt jeweils „tensor decomposition rank“ sowie die Konstruktion an. citeturn782343view0 Die bei der Abfrage angezeigte Fassung war mit `version: 6dfd6df9bc54cf5e9d2b65d1a5634c5cd67540be` gekennzeichnet. citeturn844217search0

| \(m\) | Sedoglavic-Rang | \(5m\) | Rang \(-5m\) | Urteil |
|---:|---:|---:|---:|---|
| 13 | 65 | 65 | 0 | gleich, nicht strikt kleiner |
| 14 | 70 | 70 | 0 | gleich |
| 15 | 75 | 75 | 0 | gleich |
| 16 | 80 | 80 | 0 | gleich |
| 17 | 85 | 85 | 0 | gleich |
| 18 | 90 | 90 | 0 | gleich |
| 19 | 95 | 95 | 0 | gleich |
| 20 | 100 | 100 | 0 | gleich |
| 21 | 105 | 105 | 0 | gleich |
| 22 | 110 | 110 | 0 | gleich |
| 23 | 115 | 115 | 0 | gleich |
| 24 | 120 | 120 | 0 | gleich |
| 25 | 125 | 125 | 0 | gleich |
| 26 | 130 | 130 | 0 | gleich |
| 27 | 135 | 135 | 0 | gleich |

Die Werte \(m=13,\ldots,18\) stehen unmittelbar in den Zeilen der Tabelle als \(65,70,75,80,85,90\). citeturn782343view0 Für \(m=19,\ldots,26\) folgen \(95,100,105,110,115,120,125,130\); die Konstruktionen sind durch direkte Summen und Tensorprodukte kleinerer Schemata angegeben. citeturn268861view0 Der anschließende Eintrag für \(m=27\) ist \(135\) und setzt damit dieselbe \(5m\)-Folge fort. citeturn760240view0

Das sind **exakte Tensorzerlegungen/Rang-Obergrenzen**. Es handelt sich hier nicht um Border Rank. Für die Fragestellung ist deshalb kein Interpretationsspielraum durch degenerierende oder approximative Algorithmen nötig. Die Tabelle selbst ist für nichtkommutative Produkte formuliert, also gerade in dem algebraischen Modell, das für rekursive Matrixmultiplikation relevant ist. citeturn782343view0

Die Permutationsfrage ändert an diesem Befund nichts: die sechs Anordnungen der drei Dimensionen gehören über die üblichen Dualitäts-/Transpositionssymmetrien zum selben Matrixmultiplikationstensor-Rangproblem. Deshalb würde insbesondere ein exakter Rang-\(<5m\)-Algorithmus für \(\langle3,2,m\rangle\), \(\langle m,2,3\rangle\) usw. auch als entsprechender Rangrekord der sortierten Form \(\langle2,3,m\rangle\) erscheinen. Die aktuelle Literatur behandelt diese Dimensionspermutationen entsprechend als Symmetrien des Formats. citeturn268861view4turn257314view2

**Status dieser Quelle:** **überprüft, kein Treffer unter \(5m\)**.

## Flip-Graph-Arbeiten und Repositories 2023–2026

**Kauers–Moosbauer, 2023, „Some New Non-Commutative Matrix Multiplication Algorithms of Size \((n,m,6)\)“, arXiv:2306.00882.** Die Ergebnistabelle umfasst alle \((n,m,6)\) mit \(2\le n,m\le6\). Der einzige relevante \(2,3,\cdot\)-Eintrag ist \((2,3,6)\) mit Rang \(30=5\cdot6\), also schon wegen \(m=6<13\) außerhalb des Zielbereichs. Das Papier nennt beispielsweise einen echten neuen Rekord für \((2,6,6)\), nicht für die gesuchte Familie. citeturn268861view1 **Status: überprüft, kein Treffer.**

**Kauers–Moosbauer, „Flip Graphs for Matrix Multiplication“ (publiziert 2023; arXiv:2212.01175) und Repository `jakobmoosbauer/flips`.** Das Begleitrepository weist ausdrücklich aus, dass es Code und Daten zur Publikation enthält; sichtbar sind insbesondere die Pfade `222flipgraph_rank8/`, `code/`, `solutions/` und `updated_code/`. citeturn194477view4 Die publizierten Rekorde dieser Phase liegen bei kleinen Formaten wie \((4,4,5)\) und \((5,5,5)\), nicht in \((2,3,m)\) mit \(m\ge13\). citeturn268861view1 **Status: Publikation und indexierte Repo-Inhalte überprüft; kein Zieltreffer gefunden.** Einen belastbaren Commit-Hash der damals veröffentlichten Daten konnte ich aus der öffentlich indexierten GitHub-Ansicht nicht extrahieren; daher kein Commit behauptet.

**Arai–Ichikawa–Hukushima, „Adaptive Flip Graph Algorithm for Matrix Multiplication“, arXiv:2312.16960 / ISSAC 2024.** Der Abstract nennt genau die erreichten Verbesserungen: \((4,5,5)\) von 76 auf 73 und \((5,5,5)\) von 95 auf 94, beide **in Charakteristik 2**. citeturn194477view2 Damit gibt es weder ein Format \((2,3,m)\) mit \(m\ge13\) noch einen übertragbaren charakteristikfreien Zieltreffer. **Status: überprüft, kein Treffer.**

**Moosbauer–Poole, „Flip Graphs with Symmetry and New Matrix Multiplication Schemes“, arXiv:2502.04514, und `jakobmoosbauer/symmetric-flips`.** Das Papier beschränkt den symmetrischen Flip-Graph ausdrücklich auf **quadratische** Formate \((n,n,n)\). citeturn268861view2 Das Repository enthält als Begleitdaten die Pfade `code/` und `schemes/` und verweist ausdrücklich auf arXiv:2502.04514. citeturn194477view5 Die Hauptresultate betreffen insbesondere \(5\times5\) und \(6\times6\), nicht die Zielserie. citeturn257314view0 **Status: überprüft, kein Treffer.**

**Kauers–Wood, „Exploring the Meta Flip Graph for Matrix Multiplication“, arXiv:2510.19787.** Das ist für die vorliegende Prüfung besonders relevant, weil dort systematisch zwischen Formaten gewechselt wird. Die Autoren erklären, dass ihre Zusammenfassung genau jene Formate aufführt, bei denen sie die vorher beste Sedoglavic-Obergrenze verbessern konnten. citeturn268861view3 Die beschriebenen neuen Rekorde liegen in der Umgebung der \(5\times5\times5\)- und \(6\times6\times6\)-Schemata; als charakteristisches neues Beispiel nennen sie \((2,6,8)\) von 76 auf 75 und \((4,5,8)\) von 122 auf 118. citeturn257314view0 Zudem wurden die Resultate zunächst modulo 2 gefunden; viele, aber nicht alle, konnten anschließend nach \(\mathbb Z\) gehoben werden. citeturn257314view0 Ein verbesserter \((2,3,m)\)-Eintrag ist nicht unter den Resultaten. **Status: überprüft, kein Treffer.**

**Perminov, „Fast Matrix Multiplication via Ternary Meta Flip Graphs“, arXiv:2511.20317, sowie die 2026er Arbeiten und `dronperminov/FastMatrixMultiplication`.** Das ist die wichtigste neuere Erweiterung, weil der Open-Source-Datensatz Formate bis maximaler Dimension 16 systematisch abdeckt und mehrere Koeffizientenbereiche unterscheidet. citeturn119287academia27turn119287academia29turn119287academia30 In der aktuellen Datei `docs/ranks.md` stehen für die relevante Familie:
\[
(2,3,13):65,\quad(2,3,14):70,\quad(2,3,15):75,\quad(2,3,16):80
\]
jeweils gleichermaßen in den Spalten `ZT`, `Z` und `Q`. citeturn782343view2 Das Repository definiert die gespeicherten Objekte ausdrücklich als bilineare Algorithmen mit Rang `m` und vollständigen \(U,V,W\)-Matrizen; `z2=true` markiert speziell \(\mathbb F_2\). citeturn782343view1 Ein früheres Ternary-Meta-Flip-Papier listet \((2,3,13)\) bei Rang 65 und \((2,3,15)\) bei Rang 75 ausdrücklich als wiedergefundene Schemata, nicht als neue Unterbietungen. citeturn301950search0 **Status: überprüft, kein Treffer für \(m=13,\ldots,16\); \(m>16\) liegt außerhalb des Abdeckungsbereichs dieses Repositories.**

**Fu–Mortazavi, „Applying Reinforcement Learning to Fast Matrix Multiplication via Flip Graphs“, arXiv:2612.14593, veröffentlicht am 9. Dezember 2026.** Dieses unmittelbar vor dem Stichtag erschienene Papier ist in der Prüfung enthalten. Es trainiert auf \(2\times2\times2\) und testet auf \(2\times3\times3\), \(2\times3\times4\) und \(3\times3\times3\); die Ergebnisabschnitte und der Anhang bleiben bei diesen kleinen Formaten. citeturn268861view4 **Status: überprüft, kein Format mit \(m\ge13\).**

Eine weitere sehr neue Flip-Graph-Arbeit vom Dezember 2026 behandelt „higher dimensions“, also mehrfache Inputs bzw. One-Step-Algorithmen, nicht einen neuen Rangrekord für die klassische zweifache Matrixmultiplikationsfamilie \(\langle2,3,m\rangle\). citeturn119287search33 **Status: geprüft auf Relevanz, kein Zieltreffer.**

## SAT-Arbeiten und rechnergestützte Suchen

Die einschlägige SAT-Linie im engeren Sinn ist weiterhin stark auf \(3\times3\times3\) konzentriert: SAT-basierte Challenges und Zertifikate suchen beziehungsweise verifizieren Rang-23-Schemata für \(3\times3\)-Matrixmultiplikation, nicht langrechteckige \((2,3,m)\)-Formate. Die neueren 2026er Arbeiten in dieser Linie liefern entweder Zertifikate für solche kleinen festen Formate oder **untere Schranken**, nicht neue exakte Algorithmen der gesuchten Familie. citeturn762063search5turn762063search6turn762063search7

Das ist auch methodisch wichtig: Eine SAT-basierte **Ausschlussrechnung** oder ein neuer Lower Bound kann die Fragestellung nicht positiv beantworten. Gesucht ist ein öffentlich verfügbarer exakter bilinearer Algorithmus mit \(r<5m\). Eine Border-Rank-Schranke, ein numerischer CP-Fit oder ein SAT-Beweis, dass gewisse kleinere Ränge unmöglich sind, ist kein solcher Treffer.

**Status SAT 2023–2026:** In den identifizierten einschlägigen Publikationen und Artefakten **kein veröffentlichter exakter \(\langle2,3,m\rangle\)-Algorithmus mit \(m\ge13\) gefunden**. Hier ist die Evidenz weniger „tabellarisch vollständig“ als bei Sedoglavic: Ich habe die aktuellen Publikations-/Artefaktlinien und ihre angegebenen Formatbereiche geprüft, aber behaupte nicht, sämtliche privaten oder nicht indexierten SAT-Experimente auszuschließen.

## Hopcroft–Kerr 1969 und 1971

### Cornell Technical Report TR 69-44, September 1969

Fundort ist Cornell eCommons, *On Minimizing the Number of Multiplications Necessary for Matrix Multiplication*, Hopcroft und Kerr, TR 69-44. Das Repository gibt als Ausgabedatum September 1969 an und stellt `69-44.pdf` sowie eine PostScript-Fassung bereit. citeturn782343view3 Der **exakte Wortlaut des öffentlich sichtbaren Abstracts** lautet:

> “This paper develops an algorithm to multiply a px2 matrix by a 2xn matrix in \(\lceil(3pn+\max(n,p))/2\rceil\) multiplications for matrix multiplication without commutativity. The algorithm minimizes the number of multiplications for matrix multiplication without commutativity for the special cases p=1 or 2, n=1,2, \(\cdots\) and p = 3, n = 3.” citeturn782343view3

Das bedeutet getrennt:

\[
U(p,n)=\left\lceil\frac{3pn+\max(n,p)}2\right\rceil
\]

ist eine **konstruktive obere Schranke**. Setzt man \(p=3,n=m\ge3\), erhält man
\[
U(3,m)=\left\lceil\frac{9m+m}{2}\right\rceil=5m.
\]
Die nachfolgende Optimalitätsaussage gilt laut Abstract nur für \(p=1,2\) mit beliebigem \(n\) sowie für den Sonderfall \(p=n=3\). Sie liefert daher **keine untere Schranke \(R(\langle3,2,m\rangle)\ge5m\) für \(m\ge13\)** und insbesondere keine allgemeine Optimalität von \(5m\) in der hier interessierenden Familie. citeturn782343view3

**Seiten-/Satznummer:** Der Cornell-Katalog war zugänglich, der verlinkte Original-PDF-Body ließ sich in der verwendeten Zugriffsumgebung jedoch nicht zuverlässig öffnen. Deshalb habe ich **keine Seiten- oder Satznummer aus TR 69-44 erfunden**. Präziser Status: **Abstract überprüft; Volltext für Seiten-/Theoremverifikation nicht zugänglich**. Der Fundort des PDFs selbst ist auf der Cornell-Seite dokumentiert. citeturn782343view3

### SIAM Journal on Applied Mathematics 20(1), 1971, Seiten 30–36

Die Journalfassung erschien in *SIAM Journal on Applied Mathematics*, Band 20, Heft 1, Januar 1971, S. 30–36, DOI **10.1137/0120004**. citeturn782343view4 Der dort sichtbare Abstract lautet in der entscheidenden Passage:

> “This paper develops an algorithm to multiply a \(p\times2\) matrix by a \(2\times n\) matrix in \(\lceil(3pn+\max(n,p))/2\rceil\) multiplications without use of commutativity of matrix elements. The algorithm minimizes the number of multiplications … for the special cases \(p=1\) or \(2,n=1,2,\cdots\) and \(p=3,n=3\).” citeturn782343view4

Die SIAM-Fassung bestätigt damit genau dieselbe logische Struktur wie der TR: **allgemeine konstruktive obere Schranke**, aber **Optimalität nur in den ausdrücklich genannten Sonderfällen**. Für \(p=3,n=m\ge13\) ist \(5m\) somit bei Hopcroft–Kerr eine veröffentlichte obere Schranke, **keine dort behauptete allgemeine untere Schranke** und **keine dort behauptete uneingeschränkte Optimalität**. citeturn782343view4

Auch hier war über die SIAM-Seite der bibliographische Datensatz samt Abstract vollständig zugänglich, der Volltext dagegen hinter „Get Access“. citeturn782343view4 Deshalb lautet der Status für die verlangte Theorem-/Seitenstelle im Inneren des Artikels: **nicht unabhängig verifiziert; Volltext in dieser Recherche nicht zugänglich**. Sicher verifiziert sind DOI, Band/Heft, Seitenumfang und der zitierte Abstracttext. citeturn782343view4

Diese Einschränkung ist relevant: Eine Aussage wie „Hopcroft–Kerr bewiesen \(R(\langle3,2,m\rangle)=5m\) für alle \(m\)“ wäre mit den zugänglichen Primärquellen **falsch wiedergegeben**. Die Primärabstracts sagen gerade nur die eingeschränkte Optimalität in den oben genannten Fällen. citeturn782343view3turn782343view4

## Quellenbilanz für eine Einreichung

Für die praktisch relevante Neuheitsprüfung ergibt sich folgender belastbarer Stand. Sedoglavics aktuelle Referenztabelle, einschließlich aller fünfzehn Werte \(m=13,\ldots,27\), enthält **keinen** Wert unter \(5m\). citeturn782343view0turn268861view0 Perminovs umfassenderer 2025/26-Flip-Graph-Korpus bestätigt unabhängig für \(m=13,\ldots,16\), dass die derzeit gespeicherten exakten Schemata bei genau \(5m\) liegen, auch über \(\mathbb Z\) und \(\mathbb Q\). citeturn782343view2 Die publizierten Flip-Graph-Rekorde von Kauers–Moosbauer, Arai et al., Moosbauer–Poole, Kauers–Wood und der bis **9. Dezember 2026** erschienenen RL-Erweiterung betreffen andere Formate oder kleinere \(m\); keiner der überprüften Ergebnisteile meldet einen \((2,3,m)\)-Rekord unter \(5m\) für \(m\ge13\). citeturn268861view1turn194477view2turn268861view2turn268861view3turn268861view4

Damit ist die quellenbezogene Aussage, die sich vor einer Einreichung verantworten lässt, enger als eine globale Prioritätsbehauptung: **In den hier gezielt überprüften veröffentlichten Tabellen, Papieren und öffentlichen Repositories bis zum 12. Dezember 2026 wurde kein exaktes bilineares Schema der Familie \(\langle2,3,m\rangle\) beziehungsweise ihrer Dimensionspermutationen mit \(m\ge13\) und Rang \(<5m\) gefunden.** Nicht erfasst beziehungsweise nicht ausschließbar sind nicht veröffentlichte Resultate, nicht indexierte private Repositories und Publikationen, deren Volltext oder Anhänge nicht zugänglich waren.

Besonders wichtig für eine Formulierung im Manuskript wäre außerdem, Hopcroft–Kerr nur als Quelle der **\(5m\)-Obergrenze** zu zitieren. Ihre im Abstract genannte Optimalität deckt \(m\ge13\) ausdrücklich nicht ab. citeturn782343view3turn782343view4