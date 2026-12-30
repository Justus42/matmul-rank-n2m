Außerhalb der Stufen, ungeprüft, kein Status.

# N2M-Methodenpilot: MergeShared, gemischte Naht und Starrheit der 79er

**Ergebnis zuerst:** Der Methodenimport liefert keine neue Rangobergrenze, wohl aber einen deutlich stärkeren strukturellen Ausschluss. **Alle fünf binären 79er sind in sämtlichen 1.395 dreidimensionalen linken Fenstern und jeweils 645 von 651 vierdimensionalen Fenstern starr:** Bei festgehaltenen übrigen Produkten kann weder die Länge sinken noch eine gleich lange Neuzerlegung die aggregierten Faktorschnitte verändern. Die übliche Flip-/Neubasierungssuche auf kleinen Fenstern ist damit an diesen Eingaben strukturell eingeschlossen. Für beliebig viele disjunkte 79er-Blöcke mit beliebigen unabhängigen Isotopien spart auch ein *global beliebig gemischter* Einspaltenschnitt nach vollständiger Rangkompression je Linksmatrix höchstens vier Produkte. Für einen einzelnen 79er sind sogar sämtliche zweiseitigen linearen Zweierschnitte erfasst: höchstens neun Produkte weniger. Eine echte gemischte 154er-Konstruktion bei Breite 31 und ein daraus erzeugter 149er bei Breite 30 dienen als positive Kontrollen (keine besseren Obergrenzen). Die neue gruppenübergreifende Verschmelzung und ihre Rang-neutralen Nachbarn führen in den getesteten Fällen nicht weiter. Der nächste Strukturangriff ist jetzt auf **sechs 4D-Fenster je Startzerlegung** eingegrenzt.

| Ergebnis | Belegart | Geltungsbereich / Status |
|---|---|---|
| Exakter Verlustpreis bei einem gemeinsamen projizierten Linksfaktor (Formel LP), inklusive Kopplungsrang über mehrere Blöcke | hergeleitet | F₂, beliebige Gruppenschnitte, auch mehrdimensionale Projektion |
| Ohne Schnitt keine MergeShared-Kürzung aus beliebig vielen disjunkt zusammengesetzten 79ern; auch beliebige neue Produktwahl in einem 2D-Linksfaktorfenster starr | hergeleitet + nachgerechnet | Die fünf konkreten Ausgangszerlegungen, unabhängig gewählte Matrixtensor-Isotopien; nicht beliebige 79er |
| Ein beliebig gemischter Einspaltenschnitt nach einmaliger optimaler Kompression je Linksfarbe spart höchstens 4 | hergeleitet + nachgerechnet | Beliebig viele dieser 79er; kein 153er bei zwei Blöcken durch diesen einzelnen Schritt |
| Alle zweiseitigen Zweispaltenschnitte eines 79ers: höchstens 9 Verlust | hergeleitet + nachgerechnet | Fünf Eingaben; kein 69er durch diese Projektion + Linksgruppenkompression; nicht nur markierte Schnitte |
| Verstärkter MergeShared-Test für beliebig viele Farben mit gemeinsamem Faktor, plus exakter Dreifarbentransport | hergeleitet + nachgerechnet | Vollständiger Einzelzugtest; 128 beste 75er, 835 optimale 70er, 1.016 vollständig gemischte + 600 relative Isotopie-Stichproben zu 154; weitere 984 abgeleitete 149er. Kein Kürzungstreffer |
| Neue neutral geänderte 70er/154er (128 bzw. 2.755 je getesteter Start mit Mehrfachzählung); dieselben Schranken im folgenden Einzeltest | nachgerechnet | Zwei 70er und ein 154er je Eingabe; vollständige Rang-eins-Dreifarbennachbarschaft dieser Zustände, keine beliebig lange Pfadsuche |
| **Alle 1.395 3D- und 645/651 4D-Linksfaktorfenster je Eingabe starr** (aggregierte Schnitte, nicht einzelne Produkte) | hergeleitet + nachgerechnet | Lokaler Ersatz bei festem Außenbestand, höchstens alte Produktzahl. Rang-0/1/2-Defektquotienten exakt entschieden. |
| Sechs verbleibende 4D-Fenster je Eingabe, Ausgabedefekt 3 bzw. 4, geforderte Farbkapazität 11 bzw. 14 | nachgerechnet | weitere Starrheit vermutet, nicht entschieden |

## 0. Quellen und Abgrenzung

Lesestand: `main` bei `d6feea36eaad850896195f712340290c5ec2a504` (30.12.2026), nur gelesen. Keine Änderung im Repo. Kein Lean-Lauf. Neue Herleitungen noch nicht fremd gegengelesen.

[Ü] Importquelle: [matmulcatalog #132](https://github.com/solven-eu/matmulcatalog/pull/132), insbesondere [KIN_ROW_REDUCTION_ORLY_2026-12-30.md, §1–2 am PR-Head](https://github.com/solven-eu/matmulcatalog/blob/64f501152cf5af0c16e5a016e1e64bed5df9913a/research/KIN_ROW_REDUCTION_ORLY_2026-12-30.md). Gelesen: Methodenbeschreibung und PR-Angaben einschließlich des [Schemes-PR #36](https://github.com/solven-eu/matmulcatalog_schemes/pull/36); nicht dessen vollständige externe Koeffizientenschemata nachgerechnet. Der eigentliche Mechanismus: Bei ungleichen Blockgrößen Isotopien der einzelnen Blätter so wählen, dass zuvor verschiedene Produkte nach Projektion denselben Faktor besitzen; anschließend die Matrix des gesamten gemeinsamen Faktors durch eine Rangfaktorisierung ersetzen. Der dort gemeldete Preis betrifft größere, überwiegend rationale Formate. Kein direkter N2M-Eintrag unter den 19 neuen Schranken. Anders als bei matmulcatalog ist bei uns das Aneinanderfügen in der Breite kein ungleichmäßiger Strassen-Rekombinationsbaum auf drei Achsen: die linke Matrix ist global dieselbe. Das wird in §2 formal genutzt.

[Ü] Vorarbeiten im eigenen Repo: [chatgpt-3215-binaerer-79er-schnitt.md](https://github.com/Justus42/matmul-rank-n2m/blob/d6feea36eaad850896195f712340290c5ec2a504/erkundung/moonshots/3215-binaer/chatgpt-3215-binaerer-79er-schnitt.md) (Einspaltenschnitte, linksweise Rangkompression, kleine Fenster an **75ern**); [chatgpt-3216-79er-naehte.md](https://github.com/Justus42/matmul-rank-n2m/blob/d6feea36eaad850896195f712340290c5ec2a504/erkundung/moonshots/3215-binaer/chatgpt-3216-79er-naehte.md) (Produktspannen, auch markierte Zweier-/Dreiernähte); [chatgpt-3231-nahthebung.md](https://github.com/Justus42/matmul-rank-n2m/blob/d6feea36eaad850896195f712340290c5ec2a504/erkundung/moonshots/3215-binaer/chatgpt-3231-nahthebung.md) (Graphhebung fest vorgegebener privater 75er-Spannen). Das einfache MergeShared je α ist bereits im alten Prüfer implementiert, dort `shared.py` auch ein Paartransfer. **Keine Neuheitsbehauptung für die einfache Rangfaktorisierung.** Neu im vorliegenden Pilot sind das mehrblockige Kopplungslemma, die vollständige Zweierprojektion, die vollständigen allgemeineren Einzelzugtests und vor allem die Fensterstarrheit bei Breite 16 (auch Rang-neutrale Wege erfasst). Es wäre irreführend, lediglich den alten 75er-Schnitttest erneut als Methodentransfer auszugeben.

[N] Eingaben s0/s2/s3/s4/s5 aus [erkundung/moonshots/3215-binaer/pruefer](https://github.com/Justus42/matmul-rank-n2m/tree/d6feea36eaad850896195f712340290c5ec2a504/erkundung/moonshots/3215-binaer/pruefer). s1 ist nach dem alten Bericht dieselbe Termmenge wie s0, nur umgeordnet; deshalb nicht erneut berücksichtigt. Alle fünf neu und literal bei sämtlichen 6·32·48=9.216 Brent-Koeffizienten geprüft. Die vier ähnlich aussehenden Register von s0/s3/s4/s5 wurden tatsächlich getrennt gerechnet. Für alle hier erzeugten Zeugnisse wurde die volle Identität mit Bitmasken in Zeilenreihenfolge geprüft, nicht nur einzelne numerische Produkte.

## 1. Schnittpreis als Rang einer Paarung

[H] Ein F₂-Tensor der Zerlegung hat Gestalt `Σ_a a⊗M_a`, wobei a∈F₂⁶\{0} die Linksmaske (6 Bits, zeilenweise) ist, M_a∈B⊗C und B=F₂^{2m}, C=F₂^{3m}. Sei r_a=rank M_a. Schreibe eine Rangfaktorisierung `M_a=Σ_{j=1}^{r_a} b_j⊗c_j` mit beiden Listen unabhängig. Definiere die beiden Faktorräume B_a=span b_j und C_a=span c_j. Ihre inverse Paarung

```
ι_a(Σ x_j b_j, Σ y_j c_j) = Σ x_j y_j
```

ist unabhängig von der Wahl der Rangfaktorisierung: die beiden Basen ändern sich invers-transponiert. Sie liefert genau das Vorzeichen-/Kopplungsglied, das man bei bloßer Zählung der verschwindenden Faktoren übersieht.

Sei E der Raum der Breitenkoordinaten, und seien Λ⊂E* und D⊂E von Dimension s, deren Paarung nichtentartet ist. Beschränke die B-Eingabe auf Λ^⊥ und projiziere die Ausgabe auf E/D (identifiziert mit Λ^⊥). Dadurch entsteht aufgrund der Kompatibilität tatsächlich der Matrixtensor der Breite m−s. Setze

```
L_a = B_a ∩ (F₂²⊗Λ),    J_a=C_a ∩ (F₂³⊗D),
l_a=dim L_a,           j_a=dim J_a,
κ_a=rank(ι_a|_{L_a×J_a}).
```

Hier identifiziert man die Zeilen der Faktoren b_j mit den entsprechenden Kovektoren; für die Ausgabe sind es Vektoren. Die Formulierung ist unabhängig von einem Pivot der neuen Breitenbasis. Dann gilt **exakt**, nicht nur als untere Schranke,

```
rank(proj M_a) = r_a − l_a − j_a + κ_a.                (LP)
```

Herleitung: In den r_a Koordinaten besitzt die projizierte Eingabe den Bildraum L_a^⊥ (die verlorenen linken Zeilenbeziehungen sind genau L_a). Die Ausgabe hat Kernel J_a. Also ist der Rang gleich `dim L_a^⊥ − dim(J_a∩L_a^⊥)`; der zweite Term ist j_a−κ_a. Das beweist LP und damit den exakten Verlust durch einmaliges optimal ausgeführtes MergeShared je α. Jede solche Gruppe ist eine gewöhnliche Matrix, für die keine kürzere Rangfaktorisierung existiert. Die Summe minimiert nur über dieselben α-Schnitte, nicht über alle möglichen Tensorzerlegungen.

## 2. Mehrblockige Einspaltenschnitte: eine exakte Sperre für den Import

### 2.1 Direkte Zusammensetzung und Kopplung [H]

Für disjunkte Breitenblöcke sind bei festem globalem a die Matrixteile M_{i,a} blockdiagonal. Die Ränge addieren sich. Innerhalb jedes Blocks darf seine eigene gültige Isotopie (GL₃×GL₂×GL₁₆) vorgenommen werden; ihre GL₁₆-Komponente ändert nur die lokalen Richtungen λ_i,d_i. GL₃×GL₂ relabelt die Linksformen und transformiert die kleinen Zeilenräume gemeinsam, ohne Paarungswerte zu ändern. Eine gemeinsame globale GL-Breitenänderung kann in die Wahl von Λ,D absorbiert werden. Insbesondere können disjunkte Blätter nicht einfach durch Zusammenfassen ihrer gemeinsamen Linksform Produkte sparen.

Bei s=1 schreibe λ=(λ_i), d=(d_i) für einen beliebigen **globalen** Schnitt, mit Σ_i λ_i(d_i)=1. Lokal definieren wir je Farbe die Karten

```
L_{i,a}(λ_i) = {b∈F₂²: b⊗λ_i ∈ B_{i,a}},
J_{i,a}(d_i) = {c∈F₂³: c⊗d_i ∈ C_{i,a}}.
```

Ein Nullanteil λ_i bzw. d_i stellt keine Forderung. Sonst sind die globalen kleinen L_a,J_a exakt die Schnitte der jeweiligen kleinen Räume aller beteiligten Blöcke (nicht deren direkte Summe). Für die globale inverse Paarung gilt auf diesen gemeinsamen kleinen Räumen

```
ι_a(b⊗λ,c⊗d)=Σ_i ι_{i,a}(b⊗λ_i,c⊗d_i).             (KOP)
```

Dies folgt aus der blockdiagonalen Rangfaktorisierung; die transformierten lokalen Basen liefern gerade die Koeffizienten in der direkten Summe. Die Summanden sind 0, wenn λ_i oder d_i null sind. Das ist der neue mehrblockige Kopplungsmechanismus: bei F₂ könnte ein Fehlerpreis grundsätzlich verschwinden, **er darf nicht blind summiert werden**.

### 2.2 Lokale Karten und globale Sperre [N/H]

Für jede Linksgruppe der fünf 79er sind beide Faktorenlisten unabhängig. Enumeriere die nichtnulligen Kombinationsvektoren der jeweiligen Gruppe (je höchstens 2⁶−1). Ein Vektor ist für einen Einspaltenschnitt relevant genau dann, wenn seine zwei bzw. drei Breitenzeilen einen einzigen nichtnulligen Wert besitzen (F₂-Spaltenrang eins). Damit werden **alle** nichtnulligen kleinen Karten gefunden, ohne über 65.535 Richtungen oder Milliarden kompatible Schnittpaare zu laufen. Die vollständigen Karten ergeben:

| Eingabe | λ-Karten | d-Karten mit Kapazität1 | d-Karten mit Kapazität3 | kompatible Potential-5-Paare |
|---|---:|---:|---:|---:|
| s0,s3,s4,s5 (je separat) | 81 | 25 | 1 | 22 |
| s2 | 66 | 32 | 2 | 40 |

* Jede nichtleere λ-Karte besteht aus genau zwei 1D-Räumen in zwei verschiedenen Farben. Jede nichtleere d-Karte besteht aus einem oder drei 1D-Räumen in verschiedenen Farben. Alle übrigen Richtungen tragen 0.
* Bei lokaler Maximal-Kapazität 2+3=5 gilt **für jedes** Paar (auch inkompatible in einem einzelnen Block): Die Summe der lokalen Paarungsränge ist λ_i(d_i)∈{0,1}. Für Parität 1 haben die Farbträger der beiden Karten genau **eine** Farbe gemeinsam. Für Parität 0 sind alle Paarungen null. Bei s0-Typ 43 Fälle mit Parität0/kein gemeinsamer Farbträger, 16 mit Parität0/einer, 22 mit Parität1/einer; bei s2 64/28/40.

**Satz MS1 [H/N]:** Für beliebig viele dieser fünf 79er mit beliebigen unabhängigen Isotopien kostet ein einzelner beliebig gemischter gültiger Breitenverlust s=1 nach optimaler α-Gruppenkompression höchstens vier Produkte.

Wähle einen Block i mit λ_i(d_i)=1 (es gibt einen, da die globale Paarung 1 ist). Wegen der Schnitte in §2.1 sind die globalen Summen l=Σ dim L_a≤2 und j=Σ dim J_a≤3. Nur bei l+j=5 wäre Verlust5 denkbar. Dann stimmen die globalen Karten mit den lokalen Karten dieses Blocks in jeder Farbe überein; dasselbe gilt für jeden weiteren Block mit nichtnulligen λ_i bzw. d_i (gleiches Maximalbudget, also Gleichheit nach Inklusion). Der einzige globale gemeinsame Farbträger stammt vom kompatiblen Block. In KOP hat jeder Block lokaler Parität1 dort den Wert 1, jeder mit beiden Richtungen und Parität0 den Wert 0. Nullrichtungen tragen 0. Die Zahl der Parität-1-Blöcke ist ungerade. Also ist der globale Kopplungsrang 1, nicht 0: Verlust5 unmöglich. Bei l+j≤4 ist die Aussage unmittelbar. Die Grenze 4 ist tatsächlich erreicht, z.B. durch einen lokalen optimalen 15er; bei wirklich gemischten Richtungen unten ebenfalls. Somit für N Blöcke nach einem Breitenverlust

```
r_{MergeShared} ≥ 79N−4 bei Breite 16N−1.
```

Dies ist genau die vorhandene Blockobergrenze (N−1 Kopien 79 plus ein 75er). Kein 153er bei N=2 durch diesen Schritt. **Nicht** ausgeschlossen: weitere Gruppenwechsel nach dem Schnitt, simultane Schnitte höherer Kodimension in mehreren Blöcken, beliebige neue Blattzerlegungen. Die früheren Nahtregister kontrollierten teilweise den Links-Rechts-Produktspann, nicht diese zweiseitige Kopplung von Faktorräumen bei beliebig gemischter λ,d. Der neue Beweis braucht keine vollständige Aufzählung aller globalen Richtungen, selbst für beliebig viele Blöcke.

## 3. Vollständiger zweiseitiger Zweierschnitt bei einem einzelnen 79er

[H] LP gilt für s=2. Ein nichtnulliger Vektor einer Farbgruppe mit Zeilenrang zwei bestimmt seine **eindeutige** Stützebene S (drei nichtnullige Richtungen); Zeilenrang eins bestimmt eine einzige Stützlinie. Zeilenrang>2 kann niemals in der geschnittenen Teilmenge liegen. Daher ist es für die Suche nach großen Verlusten nicht nötig, alle rund 715 Millionen Breitenebenen aufzuzählen. Registriere jede Ebene, die aus zwei besonderen Linien erzeugt wird oder als Stützraum eines Rang-zwei-Vektors vorkommt. Jede nicht registrierte Ebene enthält höchstens eine Kartenlinie und keine Rang-zwei-Stütze. Ihre Kapazität ist also durch das Maximum einer Linie (Eingabe≤2, Ausgabe≤3) beschränkt. Für eine registrierte Ebene ist die komplette Koeffizientenuntergruppe die Vereinigung der vorhandenen Linien- und Ebenenregister (alle Vektoren sind durch die Stütze erfasst). Ihr Rang wird exakt bestimmt.

[N] `planes.py`: Eingabe/Ausgabe-Register je s0-Typ 2.934/373 Ebenen, bei s2 1.957/584. Maximaler einseitiger Verlust links 7, rechts 4 (s0-Typ) bzw. 6 (s2). Eine nichtregistrierte Eingabeebene kann zusammen mit beliebiger Ausgabe höchstens 8 verlieren, scheidet also für die Zielschwelle 10 und auch für 9 aus. Eine nichtregistrierte Ausgabeebene mit einer D3-Richtung kann Potential 10 haben: Hier wird für jeden solchen lokal kompatiblen Richtungsfall eine tatsächlich nichtregistrierte Komplettierung gesucht (kein abstraktes Pooling). In diesen Fällen bleibt der Kopplungsrang exakt 2 und der Verlust 8. Alle registrierten Paare mit Potential≥9 werden mittels der nichtentarteten 2×2-Paarungsbedingung getestet, anschließend LP.

| Eingabe | statischer Potential≥9-Test: Paare / gültig | Verteilung (Potential, Kopplungsrang): Anzahl | bester Verlust |
|---|---:|---|---:|
| s0,s3,s4,s5 (je) | 7.524 / 544 | (9,0):97; (9,1):292; (9,2):59; (10,3):25; (11,2):59; (11,3):12 | 9 |
| s2 | 13.197 / 1.086 | (9,0):118; (9,1):404; (9,2):99; (10,2):207; (10,3):137; (11,2):92; (11,3):28; (13,4):1 | 9 |

Die vorherigen markierten Nähte waren Eingabeschnitte eines Produktspanns und nicht alle unabhängig gewählten Λ,D. Hier sind **wirklich alle** kompatiblen zweiseitigen 2D-Projektionen auf Breite 14 mit optimaler Linksgruppenkompression erledigt, nicht nur die aus einem optimalen ersten Einspaltenschnitt. Insbesondere der s2-Extremfall Potential 13 wird tatsächlich durch Kopplungsrang 4 gebremst. Es gibt keinen 69er in diesem Ansatz. Alle 835 optimalen expliziten Paare (156 je s0-Typ, 211 s2) wurden anschließend literal als 70er realisiert und den neuen Transfer-Tests (§4) unterzogen. Die verworfenen generischen Fälle liefern keinen weiteren 70er. Die Zweierprojektion lässt sich stets in zwei kompatible Einzelprojektionen zerlegen (wähle duale Basen von Λ und D); die Rechnungen verwenden das nur zur tatsächlichen Faktorzeugnis-Erstellung, nicht zur unvollständigen Vorauswahl der Schnitte.

## 4. Zwei stärkere, exakte lokale MergeShared-Operationen

### 4.1 Rang-eins-Dreifarbentransport [H]

F₂ erlaubt für jede Dreierlinie a,b,c=a+b eine gleichzeitige Addition desselben Rang-eins-Operators v⊗w zu allen drei M_a,M_b,M_c, ohne den Tensor zu ändern. Der Rangänderungspreis einer Gruppe ist exakt −1, falls v∈B_a,w∈C_a,ι_a(v,w)=1; 0 falls mindestens einer der Faktoren im entsprechenden Raum liegt, aber nicht der erste Fall vorliegt; +1 andernfalls. Das folgt durch Ergänzung der beiden Rangbasen: innerhalb der Räume ist der Kern von I+xyᵗ 1D genau bei yᵗx=1; außerhalb beider Räume entsteht eine zusätzliche unabhängige Zeile und Spalte, außerhalb nur einer bleibt der Rang unverändert.

Ein absteigender Zug hat mindestens eine negative Gruppe. Ist nur eine negativ, müssen die beiden anderen nichtpositiv sein. Bei ausgewählter negativer Farbe a fordert man daher für b und c jeweils `v∈B_j oder w∈C_j`. Die vier Wahlmöglichkeiten (zweimal Eingabe, zweimal Ausgabe, zweimal gemischt) sind Schnittrechnungen; danach braucht man nur zu testen, ob ι_a auf dem betreffenden Raumprodukt nicht identisch null ist. Bei zwei negativen Gruppen reicht die gleichzeitige Erfüllbarkeit ι_a=ι_b=1. Hierfür genügt, dass beide Bilinearformen auf den gemeinsamen zwei Räumen nicht identisch null sind: Zwei echte Kernräume überdecken den Raum nicht, also gibt es ein v mit beiden nichtnulligen Linearformen in w. Zwei nichtnullige solche Formen sind entweder gleich oder linear unabhängig; beide Werte 1 sind lösbar. Damit ist der Prüfer `tri.py` ein **vollständiger** Rang-absteigender Einzelzugtest auf allen 651 Dreierlinien, ohne eine große Auswahl konkreter Rangbasis-Faktoren. Der alte reine Paartransfer ist nur ein Teil dieses Tests.

### 4.2 Gemeinsamer Faktor in beliebig vielen Gruppen [H]

Sei v≠0 ein Eingabefaktor, der in mehreren B_a liegt. Eine beliebige Rangbasis der Gruppe a kann ein Produkt v⊗w_a enthalten genau dann, wenn `w_a∈C_a, ι_a(v,w_a)=1`; nach dessen Abzug sinkt der Rang um eins. Die zulässigen w_a bilden eine affine Hyperebene in C_a. Wähle eine solche Faktorisierung in jeder Gruppe mit demselben v. Alle gewählten Produkte lassen sich anschließend als ein gemeinsamer β-Schnitt mit Matrix `Σ_a a⊗w_a` neu faktorisieren.

* Sind die α-Farben dieser Gruppen abhängig, spart man sofort mindestens ein Produkt (beliebige zulässige w_a).
* Andernfalls sind es höchstens sechs Farben. Der Rang sinkt genau dann, wenn irgendeine nichtleere Teilmenge der ausgewählten w_a abhängig gemacht werden kann. Für jede Teilmenge ist dies genau `0∈Σ H_a(v)` mit den oben beschriebenen affinen Hyperebenen, also ein einfacher linearer Gleichungstest. Alle Teilmengen werden geprüft. Die Summe wird durch eine gewöhnliche Rangfaktorisierung wirklich ersetzt.

Die zur Ausgabe duale Prüfung ist identisch. `multi.py` enumeriert nur die nichtnulligen Elemente der jeweiligen Faktorräume (nicht ganz B,C); für jede mehrfach vorkommende Richtung werden diese Tests vollständig ausgeführt. Damit umfasst der Test jede Einmal-Kompression eines gemeinsamen Faktors nach freier Rangbasiswahl in den ursprünglichen Linksgruppen (höchstens ein Produkt je Farbe, da Rangbasis unabhängig). Er umfasst **nicht** simultane Neuwahlen mehrerer unterschiedlicher gemeinsamer Faktoren und nicht längere neutrale Folgen. Ein nützlicher Gegenzeuge in §7 hat weder rohe Faktorverschmelzung noch absteigenden Dreifarbentransport, aber 6→5 durch drei Gruppen mit gemeinsamem verdecktem Faktor. Der stärkere Schritt ist also nicht bloß eine Umbenennung.

### 4.3 Ergebnisse an gemischten 154ern und Zweitschnitten [N]

Für zwei Blöcke wurden alle 1.016 vollständig gemischten gleichartigen Sättigungsfälle mit λ-Anteilen gleichen Karten und derselben maximalen d-Karte, genau einer lokalen Parität-1-Richtung erzeugt: 172 je s0-Typ, 328 s2. Alle sind gültige 154er. Zusätzlich vier Typ-Paarungen (s0,s0; s0,s2; s2,s2; s3,s5): **jede** der 1.008 relativen GL₃×GL₂-Isotopien und alle Kartentypen einschließlich einseitiger Mischrichtung für die Potential-4/5-Schranke. Die über solche Kartentypen erfassten gültigen Rangverlust-4-Masken (mit Isotopievielfachheit, nicht Zahl inäquivalenter Tensoren) sind 173.008 / 228.736 / 259.840 / 173.008. Aus diesen Kartentreffern deterministische Reservoir-Stichprobe von 150 tatsächlichen Schnitten je Paarung (600 insgesamt, fünf unterschiedliche Trägerlagen). **Nicht** sämtliche physischen Masken mit dem stärkeren Faktortest geprüft.

Für alle 1.616 geprüften 154er: kein absteigender Dreifarbentransport und kein Mehrgruppen-Merge. Zusätzlicher exakter Zweitschnitt in jeder dieser Zerlegungen (alle λ,d durch ihre kleinen Karten erfasst, kein erneuter Subraum-Vollauf): bester Zusatzverlust höchstens 5, also keine 148er-Konstruktion bei m=30. Für die gleichartigen 1.016 echten Mischfälle erreicht 160-mal Verlust 5 (je 32 pro Eingang), sonst 4; in den 600 weiteren Stichproben 279-mal Verlust5, sonst4. Die erzeugten 149er sind keine Verbesserung der vorhandenen 79/16-Steigung (149/30>79/16). Bei einer Stichprobe der 40 ersten Mischschemata mit zweitem Optimalverlust5 wurden **alle** optimalen Zweitschnitte gerechnet: 984 resultierende 149er (216 je s0-Typ, 120 s2), in denen die Eingabe- und Ausgabespannen verschiedener Farben sogar paarweise disjunkt sind. Kein weiteres MergeShared an diesen Ergebnissen.

Ein konkreter echt gemischter Zeuge in der ZIP: zwei Kopien von s0, λ=(4,4096), d=(6272,6272) (je 16-Bit-Masken). Beide Projektionen greifen in beide Blöcke; lokal ungerade bzw. gerade Paarung. Kein ursprüngliches Produkt verschwindet roh, dennoch 158→154 durch Rangkompression. Der zusätzliche Schnitt in den entstandenen 31 Koordinaten (λ,d)=(268435536,14364) liefert 149. Die Faktordateien `mixed154.json`, `mixed149.json` enthalten vollständige Binärmasken (`[a,b,c]`). Das ist lediglich eine positive Transfer-/Realisierungskontrolle, keine kleinere Obergrenze als im Repo.

Rang-neutrale Weiterbewegung: Anfangs haben die getesteten Zustände disjunkte Ausgabespannen und höchstens zwei beteiligte Farben je gemeinsamer Eingaberichtung in einer Dreierlinie (sonst würde §4.2 bereits kürzen). Jeder neutrale Rang-eins-Dreifarbentransport muss dann einen gemeinsamen Eingabefaktor in mindestens zwei der drei Farben und einen Ausgabefaktor aus mindestens einer ihrer Ausgabespannen verwenden. Andernfalls entsteht mindestens ein unkompensierter Rangzuwachs. Der Prüfer enumeriert genau diese möglichen Richtungen und prüft den wirklichen neuen Rang. Bei zwei 70er-Zuständen je Eingabe ergeben sich 128 neue Rang-neutrale Nachbar-Schnitttensoren mit Ausgangsvielfachheit, bei einem gemischten 154er je Eingabe 2.755 (647 je s0-Typ, 167 s2). Alle erneut literal geprüft, kein sinkender Dreifarben-/Mehrgruppenzug. Bei den neuen 154ern ebenfalls kein Zweitschnitt mit Verlust6 (alle exakt maximal5). Dies sind vollständige **einmalige** Nachbarschaften der ausgewählten Zustände für Rang-eins-Dreifarbentransport, nicht eine unbeschränkte Wegsuche.

## 5. Der wichtigste neue Ertrag: lokale Starrheit statt langer Flip-Suche

Die folgenden Sätze gelten für beliebige linke Fenster in einer konkreten Tensorzerlegung, nicht speziell für Matrixmultiplikation. Die Anwendung auf die fünf 79er ergibt eine sehr kleine Zielliste statt beliebiger rank-neutraler Flips. Bei jeder Aussage über ein Fenster werden **alle außerhalb liegenden Produkte** festgehalten. Innerhalb dürfen sämtliche Faktoren und Ausgaben frei neu gewählt werden. Starrheit bedeutet Gleichheit der aggregierten M_a, **nicht** Gleichheit der einzelnen Faktoren; alternative Rangbasen gleicher Schnitttensoren bleiben erlaubt.

### 5.1 Lemma S0: volle Flachränge und Erkennbarkeit der Schnitte [H]

Sei F ein linker Teilraum und T_F die Summe der Produkte mit a∈F; n sei deren bisherige Zahl. Wenn die Vereinigung sämtlicher Eingabefaktorlisten und diejenige sämtlicher Ausgabefaktorlisten jeweils unabhängige Basen mit n Elementen sind, haben beide Flachabbildungen Rang n (denn bei unabhängigem c sind die a⊗c ebenfalls unabhängig, und umgekehrt). Also ist die lokale Länge minimal. Jede andere n-Term-Zerlegung von T_F muss wieder in beiden Faktorachsen unabhängig sein. Für jede lineare Kontraktion λ:F→F₂ ist dann die Zeilenspanne der kontrahierten Matrix genau `⊕_{λ(a)=1} B_a`. Es gilt

```
B_a = ⋂_{λ(a)=1} rowspace(λ(T_F)).                      (S0)
```

Für jede andere Farbe a′≠a gibt es λ(a)=1,λ(a′)=0; deshalb isoliert diese Schnittbildung genau B_a (auch leere Farben). Analog ergibt sich C_a aus den Spaltenspannen. Da diese Unterräume in jeder Faktorachse insgesamt direkt sind, lässt sich jeder aggregierte M_a durch Projektion auf seinen Faktorraum aus dem Tensor zurückgewinnen. Damit sind alle M_a eindeutig. Alternative Faktoren außerhalb F helfen nicht: Projektionsschritt auf F liefert dieselbe lokale Tensoridentität; bei n minimal müssen die Produkte β⊗γ unabhängig sein (sonst wäre eine Reduktion der Produktzahl möglich), somit verschwinden alle α-Komponenten außerhalb F einzeln. Dies gilt ebenso unten bei den anderen Minimalitätsnachweisen.

Bei den fünf 79ern sind **in allen 651 zweidimensionalen F** beide Flachränge vollständig. Das ist nachgerechnet über alle Teilräume (kanonische 6-Bit-Mengen mit 0). Dies umfasst auch die Zweifarbensummen sowie alle drei kollinearen Projektivfarben zugleich. Bei beliebig vielen direkt zusammengesetzten 79ern addieren sich diese Flachränge je Fenster, auch nach unabhängigen Isotopien (die Links-Fenster werden lokal nur bijektiv umbenannt). Somit können alle beliebigen gleich langen Umformungen innerhalb eines 2D-Linksfaktorfensters die Gruppenschnitte eines solchen direkten Blockbaus nicht verändern. Auch beliebige Folgen solcher Umformungen bleiben darauf festgelegt.

Bei den ungeschnittenen 79ern sind außerdem die B_a und C_a jeweils paarweise disjunkt. Ihre direkten Blockzusammensetzungen haben dieselbe Eigenschaft. Beliebige Rangbasiswahlen je α erzeugen daher keine gemeinsamen Eingabe- oder Ausgabefaktoren verschiedener α. Das erklärt den Nullgewinn von MergeShared bei disjunkter Aneinanderreihung unabhängig von einzelnen Rangbasiswahlen. Für die tatsächlichen 79er ist dies ein eigener exakter Registertest, nicht bloß aus der äußeren Blockstruktur geraten. Auch ein rang-eins-Dreifarbentransport kann dann niemals neutral sein: Wenn eine Gruppe −1 liefert, sind beide anderen +1; ohne negative Gruppe kann höchstens je ein Faktor in einem gruppeneigenen Raum liegen, also mindestens eine positive Gruppe.

### 5.2 Lemma S1: einseitig voller Flachrang genügt oft [H]

Sei jetzt nur die Ausgangsflachabbildung auf (F⊗B) voll vom Rang n; schreibe W für ihr Bild. Dann ist W ein durch reine Produkte erzeugter nD-Raum. Jede Zerlegung mit höchstens n Produkten benötigt einen reinen Basisraum von W (weder kleiner noch ein größerer Raum). Für jede Farbe a≠0 in F sei `K_a(W)=W∩(a⊗B)`. Stets gilt Σ_a dim K_a(W)≥n, da die reinen Gruppen das Bild W erzeugen. Falls diese Summe genau n ist, liegen alle reinen Gruppen direkt, und jede n-Term-Zerlegung wählt lediglich eine Basis derselben Gruppen. Insbesondere sind **die aggregierten M_a eindeutig**, weil die Ausgangsabbildung auf die direkte Summe ihrer K_a(W) festliegt. Analog bei voller Eingangsflachabbildung, nach Vertauschen von B und C. Umgekehrt bei Kapazität >n existiert mindestens ein neuer reiner Gruppenvektor außerhalb der bisherigen Gruppe und damit eine neue reine Basis, die das Gruppenschnittbild verändert. Das Kriterium ist vollständig für einen Rang-vollen einseitigen Flachraum.

[H/N] `purewindows.py` berechnet K_a(W) über eine kleine Kerngleichung: Quotientierung nach a in den linken Koordinaten, Rang-Nullität auf der Basis W. Beispiel: s0 hat in Dimension3 nur 1.365 Fenster mit **beiden** vollen Flachrängen, aber alle 1.391 Fenster mit wenigstens einem vollen Rang erfüllen S1; s2 entsprechend 1.361/1.389. In Dimension4: bei s0-Typ 508/616; bei s2 492/603. **Sämtliche** Fenster mit mindestens einem vollen Flachrang sind also in diesen Dimensionen starr, nicht nur die mit beiden vollen Flachrängen.

### 5.3 Lemma S2: Defektquotient eines kleinen Fensters [H]

Sei jetzt W das feste Bild des größeren der beiden Flachränge des Fenstertensors (nach Bedarf B und C tauschen), dim W=n−e. Für eine lokale Zerlegung mit n Produkten muss es einen rein erzeugten Raum P⊃W der Dimension ≤n geben, gegeben durch einen Erweiterungsraum S=P/W der Dimension ≤e im gemeinsamen Quotienten `(F⊗B)/W`. Die Rückrichtung ist ebenfalls exakt: Eine reine Basis von P erlaubt die Darstellung sämtlicher Ausgangsscheiben, daher eine Zerlegung mit dim P Produkten. Unterschiedliche Ausgangskoeffizienten sind hier ausdrücklich frei.

Definiere W₀ als Spann aller reinen Produkte in W, r₀=dim W₀. Für jede Farbe a sei Q_a Bild von a⊗B im Quotienten nach W. Die Dimension der Projektionsmenge K_a(P)/K_a(W) ist exakt dim(S∩Q_a) (lineares Urbild). Daher gilt der gemeinsame Kapazitätspreis

```
dim P = n    ⇒    Σ_a dim(S∩Q_a) ≥ n−r₀.             (S2)
```

Bei dim P<n ersetzt man rechts n durch dim P. Das ist nur eine notwendige Bedingung, deshalb werden die Kandidaten anschließend auf die volle reine Erzeugung geprüft. **Ist ein einziger P möglich und Σ dim K_a(P)=n, ist das Fenster wie in S1 starr.** Der Beweis kontrolliert alle Alternativzerlegungen, nicht nur die Ergebnisse eines bestimmten Flipgraphen.

Für e=1 ist S eine Richtung q; man gewinnt je Farbe aus W höchstens einen neuen Vektor. Daher q muss in mindestens n−r₀ der Q_a liegen. Enumeration der Schnittmengen genau dieser Anzahl von Farben genügt (keine Suche in der hohen ambienten Dimension). Für e=2 enthält S genau drei Nichtnullrichtungen x,y,x+y. Definiere μ(v)=#{a:v∈Q_a}. Dann gilt exakt

```
cap(S) = μ(x)+μ(y)+μ(x+y) − #{a:S⊆Q_a}.               (S3)
```

So zählt eine Farbe, die alle drei Richtungen enthält, als 2 statt 3. Erreicht man eine geforderte Kapazität≥7 oder 8 bei maximaler Linienmultiplizität≤3 bzw.4, muss eine Richtung in mindestens drei Q_a und eine andere in mindestens zwei Q_a liegen (sonst cap≤6 bzw.≤maxμ+2). Diese beiden sind linear unabhängig und bilden bereits S. Alle solchen Richtungen werden über Schnittmengen von zwei oder drei Q_a bestimmt. Auch Richtungen außerhalb des ursprünglichen Produktspanns werden berücksichtigt, da der ganze Quotient ambient benutzt wird. Eine eindimensionale Erweiterung kann maximal maxμ zusätzlich liefern; in den geprüften e2-Fenstern reicht dies nicht für n−1. Eine reine Erzeugung mit noch weniger Raum fällt ebenso. Daraus folgen Minimalität und danach die Starrheitsprüfung via S2.

### 5.4 Ergebnis über sämtliche 3D-Fenster und 645/651 4D-Fenster [N]

Vollständige Teilraumerzeugung in F₂⁶ durch sukzessives Addieren einer Richtung und kanonische Mengenform, ergibt die Gaußschen Zahlen 63/651/1395/651 für Dimension1/2/3/4. Alle fünf Eingaben separat.

| Eingabe | 3D starr S0/S1 | e1-Fenster | e2-Fenster | 3D starr gesamt | 4D starr S0/S1 | zusätzlich e1/e2 starr | 4D starr gesamt |
|---|---:|---:|---:|---:|---:|---:|---:|
| s0,s3,s4,s5 (je) | 1391 | 3 | 1 | **1395** | 616 | 18+11 | **645** |
| s2 | 1389 | 6 | 0 | **1395** | 603 | 36+6 | **645** |

Bei e1 in 3D: Zieldefekt1, der reine Kern W₀ ist n−4-dimensional. Vier Farben nötig. Jede der 18 Rechnungen hat genau **einen** nichttrivialen Durchschnitt der 35 Vierergruppen, mit Dimension1. Der einzige Erweiterungsraum ist der ursprüngliche Produktspann. Seine Farbensumme ist n; damit auch seine Gruppenschnitte eindeutig. Keine kürzere Zerlegung, da W selbst nicht rein erzeugt ist.

Bei e2 in 3D (s0/s3/s4/s5, je das Fenster {0,5,10,15,34,39,40,45}): n=23, Flachränge 19/21, reiner Kern r₀=15, Kapazität8 gefordert. In jeder Rechnung gibt es 1.425 Nichtnullrichtungen in mindestens zwei, 39 in mindestens drei, 3 in mindestens vier Q_a; keine in fünf. 46.711 eindeutige mögliche Erweiterungsebenen nach der vollständigen Erzeugung aus (≥3,≥2). Kapazität 5:42.924, 6:3.660, 7:126, **8:1**. Diese einzige Ebene ist die ursprüngliche. Farbensumme der Erweiterung ist 23. Ein kleineres P (Dimension≤22) könnte höchstens eine Richtung hinzufügen, deren Multiplizität maximal4 ist; daher ist es viel zu klein (15+4<22). Also Minimalität und Starrheit, keine neue Gruppenschnittbasis.

Bei 4D/e1: jeweils 18 (s0-Typ) bzw.36 (s2) überlebende Fenster nach S1, wieder Kapazität4. Bei 15 bzw.34 davon ein einziger Kandidat, bei 3 bzw.2 insgesamt 12 Kandidaten. Immer nur ein rein erzeugter Raum, d.h. der ursprüngliche. Farbensumme=n. Bei 4D/e2: jeweils 11 bzw.6 Fenster. S2 benötigt 7 oder8, maximale Linienmultiplizität 3 oder4, weshalb die Erzeugung oben vollständig ist (explizit geprüft). Im s0-Typ Kandidatenanzahlen 1 (achtmal), 31 (zweimal), 333 (einmal); bei s2 31 (viermal), 213 (einmal), 245 (einmal). **Jeweils genau ein Raum besteht den reinen Erzeugungstest, mit Farbensumme=n.** Alle 50 Fenster des Defekts2 sind somit starr. Das ist keine statistische Beobachtung; die Erzeugung enthält alle relevanten kleinen Quotientenräume, gerade auch diejenigen, die den ursprünglichen Spann verlassen würden.

**Konsequenz für Suchstrategien:** Bei jeder der fünf 79er-Zerlegungen ist jede Folge rang-neutraler, gruppenweiser Umbauten mit höchstens dreidimensionalem linken Fenster auf denselben aggregierten Schnitten eingeschlossen. Die außerhalb liegenden Produkte dürfen sich zwischen solchen Einzelschritten ändern, jedoch bleiben ihre aggregierten Schnitte unverändert; folglich bleiben die lokalen Fenstertensoren für den nächsten Schritt dieselben. Rangbasiswechsel innerhalb einer Farbe können natürlich andere einzelne Terme liefern. Gerade deshalb sollte man Suchzustände über die exakten M_a quotentieren, statt viele Faktorisierungen derselben Gruppentensoren als verschiedene (hoffnungsvolle) Zustände zu behandeln. Diese Starrheit ist wesentlich stärker als die bloße Aussage, dass ein kurzer Verbesserungszug nicht gefunden wurde. 4D erlauben nur die sechs genau angegebenen Restfenster eine bislang nicht ausgeschlossene echte Bewegung.

## 6. Kleinster Rest und nächster sinnvoller Schritt

[N] Je 79er sind in Dimension4 exakt sechs Fenster mit gleichzeitigem Flachdefekt wenigstens 3 geblieben. Die vollständigen 30 Fenstermasken stehen in `ref/witness.txt` (bei s0-Varianten dieselbe Maskenlage, jeweils unabhängig nachgerechnet). Hier die beiden echten Typen, F als vier Erzeugerbitmasken oder die folgende gesamte 16er-Liste; kein Vertreter wird aufgrund mutmaßlicher Isomorphie als ausgeschlossen übergangen:

| Typ | Fenster (Nichtnullpunkte plus 0) | lokale Länge | Eingabe-/Ausgabedefekt | benötigte Kapazität |
|---|---|---:|---|---:|
| s0-Typ | 0,1,2,3,8,9,10,11,32,33,34,35,40,41,42,43 |31|5/3|11|
| s0-Typ | 0,1,4,5,16,17,20,21,34,35,38,39,50,51,54,55 |36|7/4|14|
| s0-Typ | 0,1,4,5,16,17,20,21,40,41,44,45,56,57,60,61 |33|5/3|11|
| s0-Typ | 0,2,4,6,8,10,12,14,32,34,36,38,40,42,44,46 |34|6/4|14|
| s0-Typ | 0,2,5,7,8,10,13,15,32,34,37,39,40,42,45,47 |34|6/4|14|
| s0-Typ | 0,3,12,15,16,19,28,31,32,35,44,47,48,51,60,63 |35|5/3|11|
| s2 | 0,1,2,3,4,5,6,7,16,17,18,19,20,21,22,23 |32|5/3|11|
| s2 | 0,1,4,5,10,11,14,15,16,17,20,21,26,27,30,31 |34|5/3|11|
| s2 | 0,2,8,10,17,19,25,27,32,34,40,42,49,51,57,59 |33|5/3|11|
| s2 | 0,2,8,10,21,23,29,31,32,34,40,42,53,55,61,63 |36|6/4|14|
| s2 | 0,3,12,15,16,19,28,31,32,35,44,47,48,51,60,63 |32|5/3|11|
| s2 | 0,3,12,15,20,23,24,27,36,39,40,43,48,51,60,63 |34|5/3|11|

[V] Der nächste lohnende Schritt wäre exakt S2 in einem Defekt-3-Quotienten statt weitere freie Flips: Probe zuerst das 31er-Fenster s0. Dort nur 36 Richtungen in mindestens drei Q_a, 2.141 in genau zwei, keine in vier; gefordert sind 11 gemeinsame Farbkapazitäten in einem Dreiraum. Für Erweiterung um eine Richtung q modulo einer Zwischenebene P gilt der exakte Zuwachs `#{a:q∈(Q_a+P)/P}` für die endgültige Farbkapazität. Das ist ein rekursiver Flaggenfilter, kann an den bekannten Defekt2-Fenstern kalibriert werden und könnte den Defekt3/4-Rest stark einschränken. Der Pilot hat jedoch **keine vollständige** 3D/4D-Erweiterungsaufzählung dieses Restes durchgeführt. Alternativer direkter Konstruktionsangriff: gekoppelter Defektquotient zweier asymmetrisch gemischter erster Fenster in einem Blockbau; dort sind die gemeinsamen Schnittbedingungen wieder das entscheidende Glied (nicht noch eine beliebige Neuwahl derselben 79er-Rangbasen). Für die obere Steigung bleibt 79/16. Die berichteten Ergebnisse sind vor allem ein bewertbares, wesentlich kleineres Suchziel und ein allgemeines Filterwerkzeug für die Konstruktion.

## 7. Prüfer und Gegenproben

Exakte Binärarithmetik (Python3, keine weiteren Pakete), Bytevergleich aller Referenzen und SHA256SUMS. `pilot.py` berechnet die lokalen Karten, physische Maskenzahlen der relativen Isotopien, die gemischten Schnitte und ihre Zweitschnitte. `planes.py`, `aftertwo.py` prüfen die beliebigen Zweierprojektionen und die optimalen 70er. `neutral.py` prüft die in §4.3 angegebenen ausgewählten neutralen Nachbarschaften. `rigidity.py`, `purewindows.py`, `extension.py`, `ext2.py`, `ext4.py`, `ext4def2.py`, `witness.py` liefern das Fensterregister und die exakten Quotienten-Tests. Der ZIP enthält auch alle fünf unveränderten Eingaben. `run.sh` ist POSIX und verwendet höchstens zwei Prozesse; PYTHONSAFEPATH=1 wird auch innerhalb des Skripts gesetzt; explizite Skriptverzeichnisse für lokale Imports. Referenzen haben keine Zeiten.

Mehrere Gegenproben, insbesondere:

1. Künstlicher Dreiertransfer mit Farben 1,2,3 und Produkten (1,1,1),(2,1,2),(3,2,1): alter Paartransfer kann nicht sparen; einmaliger gemischter Dreifarbenzug 3→2, volle Tensoridentität erfüllt.
2. Verdecktes Mehrgruppen-Merge: sechs Produkte (1,2,1),(1,3,8),(2,4,2),(2,5,16),(4,8,3),(4,9,32). Roh keine Verschmelzung über Eingabe/Ausgabe, kein Paar- oder Dreifarbentreffer. Alle drei Eingaberäume enthalten verdeckt v=1; die kompatiblen Faktoren w=1,2,3 sind abhängig. Nach neuer Rangbasis und gemeinsamer Faktorkompression exakt 6→5, ursprünglicher Tensor identisch. Das zeigt, warum der neue Test echt stärker als bloße rohe Duplikationen ist.
3. An einem echten 79er einen Term in zwei Farben künstlich gespalten (80 Produkte). Die Dreifarbenprüfung findet automatisch einen 79er, mit voller Brent-Prüfung.
4. Zwei gültige echt gemischte 154/149-Faktorlisten; absichtlich gekipptes Ausgabebit wird vom Brent-Prüfer verworfen; degeneriertes Paar λ(d)=0 wird zurückgewiesen.

Die Testergebnisse sind Reproduktionen eigener Herleitungen, keine unabhängige Fremdgegenlese, keine Aussage zum allgemeinen Nichtvorhandensein eines 69ers/74ers oder zur Optimalität von 79/16.

Voller Referenzlauf: 2 min 45,066 s, mit gesetztem PYTHONSAFEPATH, Rückgabecode 0. Alle 11 Referenzdateien bytegleich und SHA256SUMS identisch.
