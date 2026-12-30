Außerhalb der Stufen, ungeprüft, kein Status. (Kopfzeile vom Begleitchat ergänzt; die Spalte „Status“ und das Wort „geprüft“ im Bericht sind Dots eigene Angaben und setzen keinen Status.)

# Teil XI – gemeinsamer Transporter- und Blockkartentest im Fünferkern

| Ergebnis | Belegart | Geltungsbereich | Status |
|---|---|---|---|
| 20 alte Restformen mit k₂=1 → **8** | H/N, XI.1 | Rahmen H6, Restregister X; 12 Formen fallen vollständig | behauptet; Rechnung geprüft |
| 133 injektive Restformen mit k₂=0 → **33** | H/N, XI.1–3 | derselbe Rahmen; 66 durch Transport, weitere 34 durch gemeinsame Blockkarten | behauptet; Rechnung geprüft |
| Gemeinsame Ortskarten, einschließlich Y, ν und rechter Relation, linear rekonstruierbar | H/N, XI.2 | sämtliche 343 nach XI.1 verbliebenen Kombinationen aus Schlüsselsatz und Budget | behauptet |
| Stärkster Rest: **41 Formen** statt 153, 253 konkret positive Lockerungszeilen und 51 nicht ausgerechnete Budgetzeilen innerhalb bereits positiver Formen | N | acht alte und 33 injektive Formen, keine neue Breite | geprüft |
| Ausschluss des ganzen H6-Zweigs | V | nicht erreicht; keine neue exakte Ranggleichheit für m=14 oder 15 | vermutet |

**Urteil:** Der gemeinsame Kartentest bringt einen substantiellen Fortschritt (112/153 Formen), insbesondere weil in den 343 Budgetzeilen keine unabhängige Wahl der lokalen Koeffizientenkarten mehr übrig bleibt. Die 41 Restformen sind nicht als Algorithmen oder vollständige Faktorlisten zu lesen. Für die geometrischen Herleitungen ist eine Fremdgegenlesung erforderlich.

Lesestand: erster Commit mit [Auftrag XI](https://github.com/Justus42/matmul-rank-n2m/blob/c7d227eed867cd446f2e76a6d32233935cf82960/erkundung/char2-allgemein/auftrag-chatgpt-f2-x-drei-elf.md), `c7d227eed867cd446f2e76a6d32233935cf82960` laut Pfadhistorie. Repo nur gelesen, nicht verändert. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Rechnung in F₂; keine Lean-Ausführung.

## 0. Eingänge und Zählkonvention

[Ü] Rahmen wie X §0: A=F₂³, X=F₂¹⁴, β=25, dim V=27, 17 Ω, zwei Y-Referenzen, ρ′=0, κ₀=10 oder 11, (dΩ,qΩ)=(1,1). Die 153 Formen sind genau X' `rest.txt`; keine erneute Vollständigkeitsbehauptung für die davor liegende Kernaufzählung. VIII–X und ihre Eingänge werden hier übernommen, nicht als unabhängig gegengelesen behandelt. Benutzt werden E8a–d, PR⁺ und CQ8 aus VIII, FC9/FS9 aus IX, B10/GL10 aus X, OST (L)/Satz 1′, Q aus H6 §1 und OBU Lemma B. Insbesondere geht R₂(14) nicht als Eingang ein.

[Ü/N] Koeffizientenraum C=F₂⁵, Rechtsbild U⊂A⊗C, M_P={μ:P⊗μ∈U}, π:X→U mit dim ker π=k₂. Normale Nullform der zwei Y-Anker und die möglichen aktiven (p,q,l) werden aus dem bisherigen Register rekonstruiert. `slot.py`, `rest.py` reproduzieren es aus den übernommenen Eingangstabellen. Jede Zeile hat eine feste Schlüsselmenge, ein Budget β_c, g_c=β_c−dim W_c, Σβ_c=25, Σg_c≤1. W_c ist hier der wirkliche Rechtsspann der reinen Farbgruppen, nicht sein Koeffizientenbild. Fano-Orte 1 bis 7 wie X, Labels 1,2,3 binär. IDs sind die alten laufenden Nummern (beginnend mit 0), nicht neue Normalformenummern.

[N] Eingangszeilen (Schlüsselsatz plus Budget): 88 bei k₂=1, 977 bei k₂=0. Eine Form fällt nur, wenn **jede** ihrer zugelassenen Budgetzeilen fällt. Eine abgebrochene Zeile gilt nicht als Ausschluss.

## 1. Ortsabschluss und gemeinsamer Transversaltransport (T11)

[H] Je Farbe c ist L_c der Raum der sichtbaren Labelbits (j_c unsichtbare Bits, dim L_c=2−j_c). Sei B_c=Σ_P P⊗W'_{cP}, W_c=Σ_P W'_{cP}, Ŵ_c der durch die sichtbaren Y-Rechte erweiterte Raum. Die Ortsbedingungen in (L) besagen, dass für jedes Auftreten eines Labels l am Ort P seine feste Klasse in D_c/B_c durch P⊗x repräsentiert wird. Insbesondere ist für jedes P die Menge der an P repräsentierbaren Labels ein Unterraum. Für zwei konkrete Repräsentanten x,y am selben P wird l+l′ durch x+y repräsentiert; für gleiche Labels ist die Differenz rein, also x+y∈W'_{cP}. Der transversale Quotient der Klassen ist der lineare Transport

    η: L_c → A⊗(Ŵ_c/W_c).

Der Spann N_c der an mindestens zwei verschiedenen Punkten repräsentierten Labels liegt in ker η: die beiden Tensorzeilen haben verschiedene binäre linke Geraden, deren Schnitt null ist. Nach Ortsabschluss gilt t=dim(Ŵ_c/W_c)≤dim L_c−dim N_c. Q liefert

    t ≥ max(0, ceil((17−j_c−2β_c+3g_c)/3)).

[H] **T11:** Falls dim L_c=2, dim N_c=1 und t=1, liegen alle vorkommenden Labels außerhalb N_c am selben linken Punkt. In der Tat liegen sie in derselben nichtnulligen Nebenklasse von N_c und haben damit dasselbe η-Bild. Wenn dieses Bild null wäre, wäre η auf ganz L_c null, im Widerspruch dazu, dass die sichtbaren Referenzrechte Ŵ_c/W_c erzeugen. Das gemeinsame Bild ist daher ein Nichtnulltensor P⊗v mit eindeutigem linken binären Punkt. Ferner sind alle gleichen Ortskorrekturen zu verwenden; das nachträgliche Hinzufügen des dritten Labels kann N_c vergrößern. GL10 wird mit den abgeschlossenen Ortsmasken erneut angewandt, nicht nur mit den ursprünglichen Labels.

[N] Auswertung `closure.py`:

| k₂ | Budgetzeilen Eingang | Rechtspreis | T11-Punkt | GL10 mit Abschluss | Restzeilen | Restformen |
|---:|---:|---:|---:|---:|---:|---:|
| 1 |88|16|8|0|64|8|
| 0 |977|512|178|8|279|67|

Damit fallen 78 ganze Formen. `audit_xi.py` prüft die 722 negativen Entscheidungen unabhängig (für die Rechtsquotienten durch direkte Aufzählung aller linearen η mit t=0,1,2: höchstens zwei Bilder mit je 6 Bits und tatsächlich erzeugtem Rechtsspann; für die acht GL10-Fälle durch direkte Schnittmengen der Bilder aller Karten). Mutant: Form 35, Farbe 2, t=1, Masken 1↦{2,4}, 2↦{1}, 3↦{7}. Eine bloße untere/obere Dimensionsschranke stimmt, aber die beiden transversalen Labels haben verschiedene Punkte; kein linearer η existiert. Das lässt die weichere Regel passieren.

## 2. Gemeinsame Blockkarte (G11), ohne unabhängige γ-Wahl

[H] Für jede Farbe sei N=ker η. Auf diesem Rest gilt entweder t=0 (N=L_c) oder t=1 (N aus T11; bei nur einem sichtbaren Bit ggf. N=0). Die Klasse eines Labels in N wird im wirklichen Rechtsraum W repräsentiert. Wegen ρ′=0 sind die Tensorgruppen P⊗W'_P direkt. Bei g=0 ist der Rechtssummationsraum direkt; bei g=1 hat die Summationsabbildung ⊕W'_P→W genau eine Relation. Wähle je beteiligtem Punkt R∈S ihren nichtnulligen Generator w_R; Σ_R w_R=0, |S|≥3 (f₁≤1, kein Zweiträger). Ergänze in jeder Gruppe zu einer Basis. Damit zerfallen W und der Quotient (A⊗W)/B in Einpunktblöcke und ggf. genau einen Relationsblock (X §1):

    Q_R=A/⟨R⟩,
    Q_S=(A⊗F₂^{|S|−1})/span{R⊗u_R:R∈S},
    u_R=e_i (i<|S|), u_last=Σ_i e_i.

Für jede Klasse l∈N und jeden ihrer Orte P muss die Kartenkomponente im Bild von P⊗W_block liegen. Dies sind lineare Bedingungen auf φ:N→Q_block, exakt alle Karten entstehen als Spann ihrer annihilatorisch berechneten Basis. Im Relationsblock ist die Karte eine einzelne gemeinsame Wahl; jene l, die von allen Einpunktkarten annihiliert werden, dürfen darin nicht wieder annihiliert werden (Injektivität des tatsächlichen lokalen Labels). `relation_maps` durchläuft alle Träger und alle Karten, einschließlich der erlaubten Nullkomponenten. Dass im vorliegenden Register pro Budgetzeile genau eine Kombination vorkommt, ist ein Rechenergebnis und kein allgemeines Lemma.

[H] Schreibe π(w_R)=R⊗μ_R. Für die Einpunktkarte-Basis φ_j an R braucht man je einen Vektor ζ_Rj∈M_R, der sämtliche Auftreten derselben Karte koppelt. Für den Relationsblock braucht man μ_R∈M_R mit

    Σ_R R⊗μ_R=0.

Je Auftreten (l,P,x) mit l∈N ist das Bild des tatsächlichen Rechts x die Summe der entsprechenden Kartenlifte und **eines** lokalen Vektors P⊗α_{lP}, α_{lP}∈M_P. Den Lift aus den Karten erhält man in den festen kleinen Quotienten durch Wahl eines Repräsentanten von φ(l) in P⊗W_block/B; die resultierende Koeffizientengleichung wird in U formuliert. Falls P=R ist der Einpunktlift modulo B null; die dort unbekannte Komponente geht in α ein. Für t=1 fixiere als Komplement ein tatsächliches Auftreten des transversalen Labels, nicht eine neue unabhängige Variable. Alle anderen transversalen Auftreten liegen nach T11 am selben Punkt; ihre Differenzen dazu haben Label in N und sind genau dieselben Ortsgleichungen. Summen am selben Punkt und Differenzen gleichnamiger Labels werden ebenfalls als echte gemeinsame Rechte eingebunden.

[H] Die Referenzen sind dabei ausdrücklich gekoppelt. Für jede Y-Referenz mit Ort P und Nullfarbe c erhält jede der zwei sichtbaren Komponenten eine freie Verschiebung in P⊗M_P, die dritte ist deren Summe. Für jeden aktiven Rahmen (p,q,l) wird ein einziges ν∈M_p∩M_q gewählt; die drei Verschiebungen sind p⊗ν, q⊗ν, (p+q)⊗ν. Alle Auftreten verwenden **dieselben** vier Y-Verschiebungen und dieselben ν. Das folgt aus der in X/OST verwendeten Normalform. Eine unabhängige γ-Wahl pro Farbe oder Ort würde genau die geforderte Kopplung zerstören. Für k₂=1 bleiben noch tatsächliche Kernbits offen; das System ist deren notwendiges Koeffizientenbild. Keine Gleichsetzung von physischer Relation und deren eventuell entartetem Bild.

[N] `glue.py`, `localblock.py`, `prep.py` erstellen diese Systeme. Für alle 343 Zeilen ergibt sich je genau eine Kombination von t-Werten und Blockkarten. Jedes System ist lösbar, und die Eliminierung hat genau so viele Pivots wie zusätzliche Gruppenkoeffizienten; alle Pivotbits liegen hinter den Y/ν-Bits. Damit sind sämtliche benötigten ζ, μ, α eindeutig affine Funktionen nur der gemeinsamen Y/ν-Bits. Kein unabhängiger lokaler Koeffizient bleibt. Häufigkeiten:

| k₂ | Zahl gemeinsamer freier Bits : Zeilen |
|---:|---|
|1|30:56, 33:8|
|0|34:171, 37:20, 40:79, 44:9|

Dies ist die gesuchte Verkleinerung der ursprünglich 21 unabhängig erscheinenden Farbgruppen. Es ist aber keine eindeutige Bestimmung der ganzen Gruppen: die affine Karte liefert nur ihre erzwungenen Unterräume.

## 3. Gemeinsame Rang- und Sättigungsprüfung (R11)

[H] Für einen Parameterpräfix sind alle Linearkombinationen der symbolischen Erzeuger, deren restliche Variablenkoeffizienten verschwinden, bereits bekannt. Zeilenelimination in absteigender Variablenreihenfolge liefert eine Basis dieser Kombinationen: ein noch nicht ausgewerteter Pivot kann von keinem anderen Basisvektor der betreffenden Gruppe gestrichen werden. Jeder daraus gewonnene Unterraum F_{cP} ist in dem tatsächlichen Bild M_{cP} enthalten. Auf jedem Präfix dürfen die folgenden monotonen notwendigen Bedingungen angewandt werden.

* Je Farbe Σ_P dim F_{cP}≤β_c, und Σ_P dim F_{cP}−dim Σ_P P⊗F_{cP}≤g_c+k₂. Letzteres ist der rechte Relationspreis mit maximal k₂ Dimensionen Projektionsverlust (bereits für die Rechtssummation gilt die stärkere geschachtelte Schranke).
* E8: o_P=Σ_c dim F_{cP}−dim Σ_c F_{cP}≤k₂; Σ_P o_P+dim∩_P Σ_c F_{cP}≤3k₂. Bei k₂=1 sind die Orte mit o_P>0 unabhängig; bei k₂=0 alles direkt. Diese Bedingungen sind auf erzwungenen Unterräumen monoton.
* Gesamtzahl unabhängiger reiner Koeffizientengeneratoren höchstens 25. Bei k₂=0 sind alle drei Rechte eines aktiven Rahmens nichtnullig. Im Relationsblock können höchstens k₂ der nichtnulligen physischen w_R im Koeffizientenbild verschwinden (f₁≤1 und E8; bei zwei verschiedenen verschwindenden w_R wäre derselbe Kernvektor an zwei Punkten).
* Die ne aktiven Korrekturkreuze müssen modulo der physisch reinen Hülle unabhängig sein (OST Satz 1′). Projektion verliert höchstens 3k₂ Dimensionen im Gesamtraum A⊗X; davon sind wenigstens a_min=Σ_P o_P+dim∩_PΣ_c F_{cP} schon durch die reine Hülle gebunden (E8b, ρ′=0). Der Rang der projizierten aktiven Klassen modulo der erzwungenen reinen Hülle ist somit mindestens ne−3k₂+a_min. Dasselbe je Farbe mit konservativer Grenze ne−3k₂; die unsichtbaren Y-Bits werden dabei als eigene Koordinaten erhalten. Denn das korrigierte Kreuz kann äquivalent als q⊗x, p⊗y oder q⊗(x+y) modulo B^E geschrieben werden: die Differenz wird durch die Summe der drei Pfade nach (L) zu einer reinen Korrektur, mit denselben Y-Referenzen.

[H] **Blockweiser Sättigungspreis.** Die Q-Ungleichung heißt genauer: Der Zielraum (A⊗Ŵ_c)/B_c, ergänzt um die j_c unsichtbaren Referenzkoordinaten, hat Dimension 17+σ_c, σ_c=2β_c−3g_c+3t_c+j_c−17≥0. Die 17 tatsächlichen korrigierten Ω-Kreuze bilden darin einen 17-dimensionalen Raum (Q, OST); Kodimension höchstens σ_c. Auf die Summe der Einpunktblöcke kann man projizieren, den Relationsblock und das transversale Komplement sowie die unsichtbaren Koordinaten verwerfen. Nach Koeffizientenprojektion ist die so erhaltene Abbildung surjektiv auf die entsprechenden Einpunktblockquotienten

    ⊕_P (A/⟨P⟩)⊗(M_{cP}/⟨μ_P⟩),

wobei μ_P=0 außerhalb der Relation (bzw. bei verschwundenem Relationsbild). Für die Zielraumdimension liefert jedes erzwungene F_{cP} die untere Grenze 2(dim F_{cP}−[μ_P≠0]). Für den aktiven Kreuzspann in diesem Bild berechnet `localblock.py` die Einpunktanteile aus den bereits bestimmten α,ζ und derselben Y-Korrektur; der Relationsanteil wird verworfen, nicht stillschweigend zu einer Einpunktkomponente gemacht. Dimensional fehlende Richtungen können nur von weiteren 17−ne Kreuzen oder dem Kodimensionsbudget σ_c kommen. Die Summe der blockweisen Ranglücken ist daher ≤17−ne+σ_c.

[H] Schärfer: Alle inaktiven Rahmen haben Rechte von Form p⊗v,q⊗v,(p+q)⊗v mit v∈M_p∩M_q. Eine einzelne solche Ergänzung muss die obigen monotonen Punktpreise bestehen. Im Prüfer werden **alle** einzeln möglichen inaktiven Kreuzbilder gleichzeitig erlaubt; dies ist eine Obergrenze auf ihren gemeinsamen Beitrag, keine Behauptung über eine simultane Ergänzung. Nach Aufnahme aller Möglichkeiten muss die Summe der verbleibenden Einpunktdefizite ≤σ_c sein. Ebenso muss der gesamte Produkt-Kreuzspann nach Hinzunahme aller einzeln möglichen reinen Ergänzungen die Brent-Dimension 3 dim U erreichen. Vorher darf mit höchstens 25−Σdim F_{cP} weiteren reinen Richtungen abgeschätzt werden. Beide Prüfungen sind zugunsten des hypothetischen Verfahrens gelockert. Kein Ausschluss benutzt eine hinreichende Bedingung als notwendige.

[H] **Symmetrie der gemeinsamen Parameter.** J=∩_P M_P und E=J∩span(ε₁,ε₂). Wähle eine Ergänzung C₀ zu J, angepasst an die ε-Ebene (die beiden ε zuerst bei der Ergänzungswahl versuchen). GL(J), das E punktweise festhält, wirkt auf C fixierend auf C₀. Es hält damit alle ε und alle M_P fest, ebenso U (ein Wechsel addiert nur A⊗J zum Bild jedes Koeffizienten). Die affine Kartenrekonstruktion und alle Rangtests sind äquivariant. Jeder gemeinsame Parameter, einschließlich seines affinen Grundwerts, hat eine J-Komponente; ihr zulässiger Veränderungsraum enthält ganz J. Bei festgelegtem bisherigen Präfix hält die Stabilisatorgruppe den Spann der schon gewählten J-Komponenten samt E fest. Jenseits dieses Spanns wirkt sie transitiv: Basisergänzung trägt jeden neuen Vektor auf jeden anderen neuen Vektor. Daher genügt der kleinste (binär nummerierte) außerhalb des bisherigen Spanns; alle innerhalb werden behalten. So entstehen keine verlorenen Normalformen. Die reduzierte DFS verwendet diese Regel *vor* dem nächsten Rangtest.

[N] `ranksearch.cpp` enumeriert genau diese gemeinsamen Parameterpräfixe. Referenzen haben deterministische Knotenzahlen. Vier Stufen: 1 Mio. Knoten pro Zeile, 10 Mio. nur für gedeckelte Zeilen in noch vollständig negativen Formen, 100 Mio. für die vier weiter gedeckelten, schließlich 1 Mrd. für Form 227. Alle 34 zusätzlich ausgeschlossenen Formen sind vollständig abgearbeitet; die letzte Zeile 227_0_0 endet nach 119.301.049 Knoten ohne Zeugen und ohne Deckel.

| Familie | Eingangsformen | T11 fällt | R11 fällt | Rest |
|---|---:|---:|---:|---:|
|k₂=1|20|12|0|8|
|k₂=0|133|66|34|33|
|Summe|153|78|34|41|

[N] R11 streicht 34 injektive Formen: 181, 183, 184, 185, 186, 187, 188, 189, 190, 191, 193, 194, 195, 196, 197, 199, 200, 201, 202, 203, 209, 210, 211, 213, 215, 217, 218, 222, 223, 225, 227, 230, 232, 233. Der Rest mit vollständigen Normalformtupeln und allen nicht ausgeschlossenen Zeilen steht in `ref/summary.txt`; das alte Schlüssel- und Budgetregister ist `ref/rest.txt` (0-basierte Indizes ix/jx je Form). Keine Form bleibt ausschließlich wegen eines Rechendeckels offen. Innerhalb der 33 injektiven Restformen bleiben jedoch 51 weitere Budgetzeilen gedeckelt (189 positive, 39 negative, 51 gedeckelte injektive Zeilen); bei k₂=1 64 positive Zeilen. Alle diese 51 werden im Rest ausdrücklich mitgeführt. Positiv bedeutet allein „notwendige Lockerung bestanden“.

## 4. Gegenproben und präzise Grenze

[N] (1) Direkte Kartenaufzählung mit mutantem T11 in XI.1; 722 negative Entscheidungen unabhängig bestätigt. (2) Ganz ohne Symmetriereduktion: Zeile 181_0_0 (k₂=0) hat keinen Zeugen nach 2.622.689 Knoten und 3.072 Blättern, entsprechend dem reduzierten Test. (3) `positive.py` prüft den wirklichen binären 79er samt sämtlichen Brent-Koeffizienten und drei verschiedenen Rechtsquotienten (zwei Dimension 3, einer Dimension 4). Kein Ausschluss eines tatsächlichen 79ers durch die benutzten Projektionsidentitäten. Diese Gegenprobe prüft nicht das gesamte H6-spezifische Budget, das auf den 79er nicht zutrifft.

[N] (4) Für eine konkret positive injektive Zeile (Form 83, ix=4,jx=0) rekonstruiert `witness.py` die tatsächlichen sechs aktiven Rechte und zwei Y im 15-dimensionalen Koeffizientenraum. Unabhängig vom symbolischen Blockkartenansatz nachgerechnet: die physischen reinen Gruppen sind direkt, ihre Farbdimensionen (6,9,5), die Rechtsspanndimensionen (6,8,5), alle sechs (L)-Pfadkorrekturen liegen in den vorgegebenen Farbgruppen und ihre Kreuzklassen sind unabhängig. Dies ist ein aktiver Teilzeuge mit 20 statt 25 reinen Gruppendimensionen, kein H6-Zeuge. Die fehlenden fünf Dimensionen und die gleichzeitige Ergänzung der inaktiven Basis sind genau die noch nicht geprüfte Stelle. Für eine erste alte positive Zeile (51,0,0) fand der zusätzlich versuchte kleine physische Lift keinen Zeugen; daraus folgt keinerlei Ausschluss (nur einige Kernbitkombinationen wurden versucht).

[H] Die Grenze ist nicht mehr die freie Wahl von 21 Koeffizientenkarten. Gegeben ein gemeinsamer positiver Parameterpunkt, müssen dieselben erzwungenen F_{cP} gleichzeitig zu M_{cP} ergänzt werden, mit den exakten β_c,g_c und E8, und dieselben 10/11 inaktiven Rahmen müssen gemeinsam eine Brent-Basis liefern. R11 nimmt alle einzeln möglichen Ergänzungen zusammen, obwohl diese sich gegenseitig ausschließen können. Im alten k₂=1-Rest kommt die tatsächlich gemeinsame lineare Kernhebung ξ und ihr E8d-Relationshomomorphismus dazu. Genau hier ist der nächste echte Angriff; mehr einzelne Transporterlagen zu zählen ist nach G11 nicht der Engpass.

[V] Für die nächste Stufe halte ich (i) eine gemeinsame Basiswahl bzw. Rang-Matching auf den fehlenden reinen Richtungen und Inaktiven für aussichtsreicher als eine Wiederholung der Kartensuche; (ii) den Nachweis, dass eine solche Ergänzung schon durch einen oder zwei überbelegte Slots scheitern muss, für den potenziell allgemeinen Lean-Baustein. Für die acht alten Formen sollte (iii) erst eine exakte Kernhebung an den festen Karten ausgeführt werden. Keine dieser drei Anschlusserwartungen wird hier als Herleitung ausgegeben.

## 5. Reproduktion

[N] ZIP enthält eigene Programme, die übernommenen Eingangstabellen (keine fremden Berichte), Referenzdateien und SHA256SUMS. `sh run.sh` (setzt PYTHONSAFEPATH=1 selbst), Python 3 Standardbibliothek und g++ C++20, ohne Netzwerk, ein Rechenkern. Ausgaben werden byteweise verglichen. `ref/summary.txt` enthält den vollständigen Rest einschließlich gedeckelter Budgetzeilen. Vollständiger Prüflauf: 1 min 9,4 s, Code 0, sämtliche 15 Vergleichsdateien identisch; ein Kern, PYTHONSAFEPATH=1. Die Referenzen enthalten keine Laufzeiten. Die vorherigen Schranken werden nicht als neue Ergebnisse von XI ausgegeben.

Fundstellen: [VIII](https://github.com/Justus42/matmul-rank-n2m/blob/c7d227eed867cd446f2e76a6d32233935cf82960/erkundung/char2-allgemein/chatgpt-f2-x-drei-acht.md), [IX](https://github.com/Justus42/matmul-rank-n2m/blob/c7d227eed867cd446f2e76a6d32233935cf82960/erkundung/char2-allgemein/chatgpt-f2-x-drei-neun.md), [X](https://github.com/Justus42/matmul-rank-n2m/blob/c7d227eed867cd446f2e76a6d32233935cf82960/erkundung/char2-allgemein/chatgpt-f2-x-drei-zehn.md), [H6](https://github.com/Justus42/matmul-rank-n2m/blob/c7d227eed867cd446f2e76a6d32233935cf82960/erkundung/char2-allgemein/chatgpt-14-3-h6.md), Opus' `opus-14-3-h6-budget.md`, `opus-14-3-h6-u-null-rest.md`, `opus-14-3-h6-rho-eins-rest.md` wie X.
