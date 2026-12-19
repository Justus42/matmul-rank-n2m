Außerhalb der Stufen, ungeprüft, kein Status.

# ⟨3,2,98⟩ über F₃: lokale Tausche am 482er

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Bis einschließlich sechs gestrichener Produkte gibt es keinen kürzeren Ersatz. Alte Ausgaben dürfen neu gewählt werden. | hergeleitet und vollständig gerechnet, fester 482er | Keine allgemeine Ranguntergrenze |
| Bei sieben gestrichenen Produkten bleiben für einen echten Außenumbau genau drei Ausgabepakete. Alle drei fallen. | hergeleitet und vollständig gerechnet | \(7\to6\) rein im alten Produktraum und größere Umbauten nicht allgemein geprüft |
| In allen drei Fällen lässt der Paarfilter denselben einzigen Sechser linker Richtungen. Die gemeinsame Nebenklassenrechnung hat Lösungsdimension 15, aber im benötigten Zielquotienten Rang 0 statt 5. | gerechnet | Unabhängige Nachrechnung |
| Kein 481er gefunden. | offen | Andere Starts und Körper sind nicht erfasst. |

**Übernommen (Quelle).** Fester Eingang ist das [482er-Zertifikat aus #1638](https://github.com/Justus42/matmul-rank-n2m/blob/34b7f1e8e2e817dbd251e81c9f088480e4b0bcf2/erkundung/moonshots/chatgpt-matmul-3-2-98-482-gf3.json), nicht eine beliebige Vervollständigung. Der Inhalt am Commit `34b7f1e8e2e817dbd251e81c9f088480e4b0bcf2` stimmt bytegenau mit dem gelesenen Stand von main überein; das Archiv enthält die Eingabebytes und ihren SHA-256. Nullbasierte Nummerierung; keine Repo-Änderung. Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Die Aufgabe ist verschieden vom [Ein-Ausnahmeterm-Resultat #1635](https://github.com/Justus42/matmul-rank-n2m/pull/1635), das ein geometrisch parametrisiertes Kernmodell voraussetzt.

## 1. Quotientenfilter

**Gerechnet.** \(A_i\in K^6,B_i\in K^{196},C_i\in K^{294}\), \(K=\mathbb F_3\). Für die 482 Produkte \(P_i=A_i\otimes B_i\) beträgt der Rang 482. Der Kontrolllauf prüft alle 345.744 Brent-Koeffizienten ohne Abweichung. \(P=\langle P_i\rangle\) enthält den Zielscheibenraum \(M\).

**Hergeleitet.** Für eine Streichmenge \(I\) von \(k\) Produkten sei \(S=\langle P_i:i\notin I\rangle\), \(U=(M+S)/S\subset P/S=K^I\) und \(G=M+S\). Die Dimension \(d=\dim U\) ist der Rang der \(C_i\) für \(i\in I\). Die Gleichheit folgt direkt aus den Koeffizienten der Zielscheiben in der Basis \((P_i)\). Für \(l\) Ersatzprodukte hat ihr Spann in der Quotientenrechnung nach \(S\) höchstens Dimension \(l\). Hat sein Bild modulo \(P\) Dimension \(g\), muss \(d+g\le l\) gelten. Man kann stets auf \(l=k-1\) auffüllen; das ändert die Ausschlüsse nicht. Wenn \(l=d\), müssen alle Ersatzprodukte in \(P\) liegen und nach \(S\) in \(U\) landen. Wenn \(l=d+1\) und \(g=1\), ist ihr Spann modulo \(S\) genau \(U\) plus eine Linie außerhalb \(P/S\).

## 2. Vierer, Fünfer, Sechser

**Gerechnet.** Die 482 Ausgabefaktoren sind projektiv paarverschieden, und kein Tripel ist kollinear. Vollständig erfasst sind 40 Viererkreise, 51 minimale Fünferrelationen und 86 minimale Sechserrelationen; ihre Ränge sind jeweils 3, 4 und 5. Für die Vollständigkeit des schnellen Rechenwegs: Eine Relation mit vollem Träger der Größe vier, fünf oder sechs liefert eine projektive Gleichheit von zwei vorzeichenbehafteten Summen der Längen \(2+2,\ 2+3,\ 3+3\). Jedes Vorzeichenmuster wird durch die Summen mit erstem Koeffizienten 1 bis auf Gesamtfaktor abgedeckt. Die feste komprimierte lineare Signatur ist nur ein Vorfilter. Jede Kollision wird in allen 294 Koordinaten geprüft. Kein Paar und kein Tripel hat Nullsignatur. Die Rechnung umfasst \(4\binom{482}{3}=74.189.440\) vorzeichenbehaftete Tripel. Keine Zufallssuche.

**Hergeleitet.** Eine projektive Ebene über \(\mathbb F_3\) enthält nicht fünf dieser Ausgabepunkte: Ohne drei kollineare Punkte müsste durch jeden der fünf Punkte jede der vier Geraden zu einem weiteren Punkt laufen. Von einem äußeren Punkt aus würden die fünf dann in Paare zerfallen. Für einen Sechser von Rang vier muss ein abhängiger Fünfer vorliegen, der entweder einen Viererkreis enthält oder selbst ein minimaler Fünferkreis ist. Beide Möglichkeiten sind vollständig geprüft: Kein Viererkreis gewinnt zwei zusätzliche Punkte auf einer gemeinsamen Quotientengeraden; kein Fünferkreis hat einen sechsten Ausgabepunkt in seinem Spann. Somit gibt es keinen Sechser von Ausgaberang vier oder weniger. Insbesondere geht bis \(6\to5\) kein Ersatz außerhalb von \(P\).

**Hergeleitet.** Im reinen Fall \(l=d\) für jedes der 364 projektiven \(a\in K^6\) die Faser \(P\cap(a\otimes K^{196})\) bestimmen, nach \(K^I\) projizieren und mit \(U\) schneiden. Der Spann aller so erhaltenen Richtungen muss Rang \(d\) erreichen. Enthält \(I\) einen kleineren bereits ausgeschlossenen Kreis \(J\), und ist \(l=d\), kann man direkt mit \(J\) ausschließen: Die Projektion von \(U_I\) auf die Koordinaten von \(J\) ist genau \(U_J\), aber alle neuen Produkte projizieren in den dort schon als zu klein ermittelten Spann. Bei Vierern, Fünfern und Sechsern genügt es somit, die minimalen Kreise zu prüfen.

**Gerechnet.** Die Ränge des gemeinsamen Faserspanns bei den 40 Vierern: 36-mal 0, viermal 1 (nötig 3). Bei den 51 Fünfern: 27-mal 0, 23-mal 1, einmal 2 (nötig 4). Bei den 86 Sechsern: 36-mal 0, sechsmal 1, 38-mal 2, sechsmal 3 (nötig 5).

## 3. Warum bei sieben nur drei echte Außenfälle bleiben

**Hergeleitet.** Bei \(7\to6\) und \(g>0\) erzwingt die Dimensionsbuchung \(d\le5\). Da schon sechs Ausgaben mindestens Rang fünf haben, gilt \(d=5,\ g=1\). Der Ausgabe-Relationenraum ist zweidimensional. Kein Punkt ist ein Koloopelement: Weglassen würde sonst sechs Punkte von Rang vier liefern. Damit ist jede der sieben Koordinaten auf genau drei der vier projektiven Relationen aktiv. Die Summe der vier Trägergrößen ist \(21\). Da es keine Trägergröße 1, 2 oder 3 gibt, muss ein Träger der Größe 5 oder 6 vorkommen (nur 4 und 7 geben keine Summe 21). Ein Träger der Größe 5 ist minimal, außer er enthält einen Viererkreis; dann könnte man durch Subtraktion eines Vielfachen der Viererrelation einen zweiten Viererkreis auf demselben Fünfer erzeugen. Zwei verschiedene Viererkreise auf fünf Punkten würden Rang höchstens drei bedeuten, was ausgeschlossen ist. Eine Relation der Größe 6 ist minimal, da die sechs Ausgaben Rang mindestens fünf haben. Also genügt es, die Sechserkreise um je einen Punkt zu ergänzen oder die Fünferkreise um zwei Punkte mit proportionaler Projektion nach ihrem Spann.

**Gerechnet.** Drei Pakete, alle aus dem Sechserlauf: die Gruppe (102,103,104) und jeweils zwei der Paare (230,231), (356,357), (480,481). Kein zusätzlicher Treffer aus den Fünferkreisen. In jedem der drei Pakete ist der Rang aller reinen Ersatzrichtungen in \(U\) null.

## 4. Paarfilter und gemeinsamer Quotient

**Hergeleitet.** Die sechs neuen Produkte \(q_i\) müssen alle außerhalb \(P\) liegen; ein reines Produkt in \(G\) hätte Bild null in \(U\) und nähme einen der sechs notwendigen Plätze weg. Skaliere die sechs Produkte so, dass ihre Bilder modulo \(P\) identisch sind. Die fünf Differenzen zu \(q_0\) liegen dann in \(G\) und müssen eine Basis von \(U\) geben. Jede Paardifferenz ist insbesondere nichtnull in \(U\). Hätten zwei Produkte dieselbe linke oder rechte projektive Richtung, wäre die Differenz ein reines Rang-eins-Produkt in \(G\), mit Bild null. Also sind beide Richtungslisten projektiv paarverschieden.

**Hergeleitet.** Für eine projektive Gerade \(\mathbb P(L)\subset\mathbb P(K^6)\) ist die notwendige Bedingung für jedes Paar auf ihr: \(G\cap(L\otimes K^{196})\) muss ein nichtnulles Bild in \(U\) haben. Zur Rechnung bildet man alle alten Produkte auf \((K^6/L)\otimes K^{196}\) ab und führt die neun relevanten alten Produktkoordinaten bei der Elimination mit. Die Nullrelationen liefern die Projektion von \(P\cap(L\otimes K^{196})\). Einschränken auf die zwei Gleichungen für \(G\) ist exakt: Gesucht wird der Rang der Siebenprojektion minus der Rang, den ihre zwei Relationsformen auf ihr haben. Genaue Bedingung bei diesem Schritt ist nur notwendig, nicht hinreichend.

**Gerechnet.** Von 11.011 projektiven Geraden sind in jedem Paket 119 zulässig; die Ränge der Bilder verteilen sich als 70-mal 1, 37-mal 2, neunmal 3, dreimal 4. Der resultierende Paargraph hat 216 nichtisolierte Punkte, 714 Kanten und genau eine Sechserclique, in allen drei Fällen gleich: (31,81,112,243,274,567); hierbei codiert \(v\mapsto\sum_{j=0}^5 v_j3^j\) den auf erste Nichtnullkoordinate 1 normierten Vektor. Die ungepackten Vektoren sind (110100), (000010), (110110), (000001), (110101), (000012).

**Hergeleitet.** Für diese sechs festen \(a_i\) wird das volle lineare System \(a_i\otimes b_i=a_0\otimes b_0\bmod G\) für \(i=1,\ldots,5\) gelöst. Ein linearer Quotientenoperator modulo \(G\) liefert gleichzeitig den Rest modulo \(P\) und die zwei Relationstests an den gelöschten Koordinaten. Auf dem Lösungskern liest man für jede der fünf Differenzen ihre sieben alten Produktkoordinaten. Diese müssen zusammen für wenigstens eine Lösung Rang fünf erreichen. Ist schon der gesamte lineare Wertebereich der Differenzen null, ist das ausgeschlossen.

**Gerechnet.** In jedem Paket ist der Lösungskern 15-dimensional, der Wertebereich der fünf Differenzen in \(U\) aber null. Damit existiert kein \(7\to6\)-Außenumbau für diesen festen Start.

**Offen.** Ein reiner \(7\to6\)-Tausch darf bei \(d<6\) einen über \(U\) hinausgehenden Spann innerhalb von \(P/S\) benutzen. Er ist nicht ausgeschlossen. Ebenso keinerlei Aussage für acht oder mehr gestrichene Produkte, andere 482er, allgemeine Zerlegungen oder andere Körper. Die nützliche übertragbare Methode ist der Dreischritt Ausgabe-Matroid → Paargraph → gemeinsame Nebenklasse; die konkreten Zahlen sind startabhängig.

## Anhang: Reproduktion

**Gerechnet.** Das Begleitarchiv enthält die Eingabedatei, ihre Prüfsumme, die Programme sowie die erzeugten Kreis- und Paketlisten. Start: bash run.sh. Benötigt werden Python 3, Node.js und ein C++20-Compiler. Alle Tests sind exakt modulo 3. Der kombinierte Reproduktionslauf wird gegen die obigen Sollzahlen geprüft. Der Abgleich ersetzt keine externe Gegenlesung.
