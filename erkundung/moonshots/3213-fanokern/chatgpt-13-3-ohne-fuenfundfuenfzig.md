Außerhalb der Stufen, ungeprüft, kein Status.

# Abhängigkeitsatlas der 13.3-Kette: 45, 50, 55 und 60

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Die **direkte 55 in PV §4 lässt sich ersetzen**. Beide kritischen Projektionsränge liefern einen 53er oder einen 54er mit höchstens 13 Ω. | hergeleitet, nachgerechnet | Unter B-043 (54), Ausschluss A₁₁ und der früheren E₁₁-Reduktion auf mindestens 14 Ω; nicht der letzte E₁₁-Datensatz. |
| Der Zweierschnitt E13 §5 braucht 55 nur für seine Sättigung. K13 und F5 beseitigen diese Abhängigkeit bereits im Folgeargument. | übernommen, Anschluss hergeleitet | Klasse 13 und die dort behandelten gemeinsamen Trägermodelle. |
| Ein neuer **Summenrang-Satz** ersetzt den Preis der Kerngeraden und bei einem reinen Kernpfad auch f₁≤1, f₂≤3. | hergeleitet | Voller binärer Auswertungsrang zwölf, voller reiner Rechtsspann, Breite 13. |
| Der reine 60er-Quotient aus P3 §4.1 ist auch ohne die Untergrenze 60 gesättigt; dies folgt direkt aus Parität und Summenrang. | hergeleitet | (0,0,1), θ=1, binäre Auswertung und billige Kollision. Kein Ausschluss dieses Zweiges. |
| Die rein numerische Abschwächung von f₁,f₂ fügt in den Registern von P1, P2, P3 nur den Typ κ=2,j=2,r=(1,1,2) hinzu; dieser ist unabhängig unmöglich. | nachgerechnet, hergeleitet | Andere Filter festgehalten. Kein Ersatz der strukturellen Punktlemma-Eingänge. |
| **Eine völlig von 55 und 60 unabhängige Gesamtkette ist noch nicht hergeleitet.** | hergeleitet (Abhängigkeitsbefund) | Frühester verbleibender Eingang ist die allgemeine rechte Punktdirektheit in SK §2.2/FA §6.2, vor Auswahl des binären Auswertungszweiges. |

## 0. Quellen und Abgrenzung

Übernommen: auftrag-chatgpt-13-3-ohne-fuenfundfuenfzig.md vollständig (main, Blob 83537505975c492e0d231dfd057bdc014f25aae4), erkundung/lage-n2m.md §§2–3 und erkundung/bestandsaufnahme-werkzeuge-f2.md, Rang 2 und A28. Kein Lean-Lauf, keine Änderung des Repos.

Abkürzungen (alle relativen Dateinamen unter erkundung/moonshots/3213-fanokern/, falls kein anderer Pfad ausdrücklich genannt). Die Abschnittsangaben beziehen sich auf die am 22.12.2026 von main gelesenen Fassungen.

| Kürzel | Datei |
|---|---|
| FA | fable-beweisarchitektur-m13.md |
| SK | chatgpt-straffe-kette-13-3.md |
| P1, P1R, K10 | chatgpt-13-3-pi-eins.md; chatgpt-13-3-pi-eins-rest.md; chatgpt-13-3-kappa-zehn.md |
| P2, P2R, P2S | chatgpt-13-3-pi-zwei.md; chatgpt-13-3-pi-zwei-rest.md; chatgpt-13-3-pi-zwei-schluss.md |
| P3 | chatgpt-13-3-pi-drei.md (zugleich π′=5) |
| PV, TZ, PR | chatgpt-13-3-pi-vier.md; chatgpt-13-3-pi-vier-theta-zwei.md; chatgpt-13-3-pi-vier-rest.md |
| ST, DA | chatgpt-13-3-stationaritaet.md; chatgpt-13-3-dambrosio-transfer.md |
| FR, O12 | fable-13-3-rest.md; opus-13-3-klassen-eins-zwei.md |
| K14, E13 | chatgpt-13-3-klasse-siebensiebensieben.md; chatgpt-13-3-klassen-elf-bis-dreizehn.md |
| K13, F5 | chatgpt-13-3-klasse-dreizehn-schnitt.md; chatgpt-13-3-schluesselzaehlung-fuenferklassen.md |
| N3, E111, N011, H011 | chatgpt-13-3-pi-drei-nebentupel.md; chatgpt-13-3-pi-drei-eins-eins-eins.md; chatgpt-13-3-pi-drei-null-eins-eins.md; chatgpt-13-3-pi-drei-null-eins-eins-hebung.md |
| GP1, GP2, GP3 | gegenlesung-13-3-pi-eins.md; gegenlesung-13-3-pi-zwei.md; gegenlesung-13-3-pi-drei-kern.md |
| GPV | gegenlesung-13-3-pi-vier-werkzeuge.md |
| GPV-Z, GPV-S, GF, GPZ | gegenlesung-13-3-pi-vier-zaehlung.md; gegenlesung-13-3-pi-vier-struktur.md; gegenlesung-fable-13-3-rest.md; gegenlesung-paarzahl.md |
| GPS, GFK | opus-gegenlesung-produktspann.md; opus-gegenlesung-fanokette.md |

Den gesondert in lage-n2m §3 genannten Opus-Ergebnisnamen opus-13-3-pi-drei-quotient.md zum Nebentupel (0,0,1) konnte ich auf main noch nicht abrufen. Dessen tatsächlicher weiterer Schluss wird nicht vorweggenommen. Der **Einstieg** aus P3 §4.1 ist vollständig erfasst. Dass H011 inzwischen alle drei Restzeilen von (0,1,1) entfernt, ändert die untersuchte Abhängigkeit seines Eingangsregisters nicht.

## 1. Buchhaltungsschema: j ist nicht die Restbreite

**Übernommen:** Fables Lemma S, erkundung/a10-a12/fable-beweisarchitektur.md §3, und FA §0. A=F₂³, X=F₂¹³, R Produktspann, Π Pfadpfeil mit 3m-dimensionalem Ausgabekern τ(A⊗X). Bei Länge 64 ist dim V=25, R=Π⁻¹(V). Für U≤X der Dimension j schreibe f(U)=dim(V∩(A⊗U)³). Der Spann der projizierten Produkte hat nach dem Schnitt exakt Rang 64−3j−f(U); daher

    f(U) ≤ 64 − 3j − R_F₂(⟨3,2,13−j⟩).                (1)

**Nachgerechnet (Arithmetik).**

| Kerndimension j | Restbreite 13−j | verwendeter Rang | f_j | mit der schwächeren Untergrenze |
|---:|---:|---:|---:|---|
|1|12|60|1|2 aus 59 (B-036)|
|2|11|55|3|4 aus 54 (B-043)|
|3|10|50|5|6 aus 49 (B-043)|
|4|9|45|7|8 aus älterer 44|

45 und 50 dürfen nach Auftrag bleiben. Für j=5,…,10 laufen die kleinen Ränge der Restbreiten 8,…,3 ein; f_j=2j−1. Für j=11,12 gelten f₁₁=20, f₁₂=22, **aus den Rängen 11 und 6 bei Restbreite zwei und eins**. Das ist keine Verwendung der 55 bzw. 60! Für j=13 gilt f(X)=25 direkt.

**Übernommen (genaue Eingänge):**
- 45: erkundung/char2-allgemein/lean/paket-k5-k7/K5Restrict.lean, five_mul_le_rank {k : ℕ} (hk : k ≤ 9), Blob 83164f21d19ab4dbc873bc3c40ff628eaf53b589.
- 50: ten_rank_ge_50, Paket paket-k6-k7, opus-lean-k6-k7.md und stand.yml Eintrag f2-lean-ten-rank-50.
- 55: eleven_rank_of_noE11, erkundung/char2-allgemein/opus-lean-m11-rest.md, Kurzfassung und Offenes Ziel. A₁₁ separat ausgeschlossen; die 55 braucht noch NoProfile11 E₁₁.
- 60: C₁₂-Kette und Ausschluss A₁₂, siehe lage-n2m §3 und erkundung/a10-a12/begleitchat-lesenotiz.md.
- Schwache Eingänge 54,59 über jedem Körper: stand.yml r-3211, r-3212.

## 2. Neue Ersatzsätze

### 2.1 Summenrang statt der 60 im binär ausgerichteten Zweig

**Hergeleitet, Einstellungen aus P3 §§3.2–3.3 übernommen.** Angenommen, eine binäre Rechtsauswertung ℰ:X→A⊗M, dim M=4, ist surjektiv und alle drei tatsächlichen Farbkomponenten sind getrennt ausgerichtet: jedem einfachen Farbpfad P⊗x entspricht P⊗P⊗α. Das ist die in P3 §3.2 hergeleitete Lage σ=0. Schreibe K=ker ℰ (Dimension eins). B^E sei direkt, und die reinen Rechten mögen X aufspannen.

Betrachte den binären linearen Pfeil

    F: V → Sym²(A)⊗M,  F(d₀,d₁,d₂)=Σ_c (id_A⊗ℰ)(d_c),

wobei Sym²(A) die symmetrischen Matrizen bezeichnet. Für eine Ω-Stelle (p,q;x,y) mit p,q unabhängig haben alle drei ausgewerteten Rechten denselben Koeffizienten α (Additivität und Unabhängigkeit von p,q). Somit liefert F an ihr

    (p⊗q+q⊗p)⊗α.

Diese Vektoren erzeugen den gesamten 12-dimensionalen Raum E_alt der symmetrischen Null-Diagonalmatrizen über M: Projiziere den vollständigen Produktspann rechts mittels ℰ, dann keile einen Kreuzblock außen. Auf der vollständigen τ-Ausgabe ist der Keil surjektiv auf Λ²A⊗M. Y liefert null (die beiden Rechten sind nach ℰ parallel zum selben Punkt); Ω liefert genau den obigen Normalenwert. Das ist das Normalenargument aus P3 §3.3, gefolgt von der linearen Identifikation der Keile mit E_alt.

Die Diagonalabbildung auf Sym²(A)⊗M hat Rang zwölf und Kern E_alt. Für einen reinen P⊗x ist diag(F)=P⊗α=ℰ(x), weil P binär ist. Da die reinen Rechten X aufspannen, liefern sie die gesamte Diagonale. Also:

    rank F=24,   dim ker F=1.                            (S24)

Zwingend folgt f(K)≤1, ohne R₂(12)≥60. Ebenso liegt jede Überlappung zweier unabhängiger reiner Tensoren auf einer gemeinsamen rechten Linie in K: Außerhalb K bestimmt die nichtnullige Auswertung genau einen äußeren Punkt; zwei verschiedene Farben am selben Punkt würden die Direktheit von B^E verletzen, innerhalb derselben Farbe gibt es nur einen solchen Tensor über F₂. Auf K verbietet S24 den zweiten Tensor. Damit gilt die reine Punktdirektheit in diesem binär ausgerichteten Zweig ohne die 60.

**Hergeleitet (Zusatz f₁ und f₂).** Falls ein einziger nichtnulliger reiner Pfad über K existiert (insbesondere bei einer billigen Kollision), ist er genau ker F. Für U∩K=0 ist F auf V∩(A⊗U)³ injektiv, sein Bild liegt in Sym²(A)⊗M ∩ (A⊗ℰ(U)). Hat ℰ(U) Dimension eins, hat dieser Schnitt Dimension höchstens eins; bei Dimension zwei höchstens drei. Nachweis: Für einen nichtnulligen t∈A⊗M hat p↦p∧t Rang mindestens zwei, mit Gleichheit nur bei einfachem t. Für zwei unabhängige t₁,t₂ hat die kombinierte Keilabbildung (p,q)↦p∧t₁+q∧t₂ Rang mindestens drei: Rang zwei würde zwei identische zweidimensionale Bilder verlangen. Beide t_i wären einfach, ihre M-Richtung und ihre äußere Annullatorebene gleich, also proportional, Widerspruch. Der symmetrische Schnitt ist gerade der Kernausschnitt dieser Abbildung. Enthält U dagegen K, verliert ℰ(U) eine Dimension, und F höchstens eine. Damit gelten f₁≤1 und f₂≤3 für alle rechten Linien und Ebenen in dieser Lage ohne die 55 und 60.

**Grenze:** Getrennte, volle binäre Ausrichtung und voller reiner Rechtsspann sind Voraussetzungen. Dieser Satz darf nicht rückwirkend in SK §2.2 eingesetzt werden, bevor die binäre Auswertung feststeht.

### 2.2 Ein billiger Paritätskollisionsträger liefert den reinen 60er-Quotienten ohne 60

**Hergeleitet.** In den θ=1-Lagen P3 §§3.2–4.1 und PV §3 ist V die Hyperebene der Farbhülle D₀×D₁×D₂, definiert durch die gemeinsame Labelparität. Eine billige Relation liefert einen Vertreter P⊗k der ungeraden Klasse über K=ker ℰ sowie einen nichtnulligen reinen K-Pfad. Der Einzelkanalvektor mit diesem ungeraden Vertreter gehört zur Farbhülle, hat Parität eins und verschwindet nach Projektion X→X/K.

Allgemeines Lemma: Ist V=ker λ in einer Hülle D (λ≠0) und enthält der Kern einer Projektion q einen Vektor w∈D mit λ(w)=1, so ist q(V)=q(D). Für jeden v∈D liegt v+λ(v)w in V und hat dasselbe Bild. Auf die Farbprojektion angewandt ist q(D) das Produkt der drei projizierten Farbräume. Jeder ist von einfachen Farbtensoren erzeugt, also ist der projizierte Pfadraum rein. Keine Annahme der Sättigung von f₁ geht ein.

Im reinen Quotienten (Breite zwölf) spannen die reinen Rechten den ganzen Raum: Für jedes nichtverschwindende einfache Produkt folgen aus den nichtnulligen Farbwerten und x+y=z beide Rechten im reinen Rechtsspann. Eine fehlende Rechtsrichtung wäre dann auch in sämtlichen Produkt- und Ausgabespannen fehlend. Die faktorisierten Auswertungen sind binär und ihre gemeinsame Abbildung ist ein Isomorphismus auf A⊗M. Das Summenrangargument aus §2.1 gilt im Quotienten, liefert dim V̄≥24. Also

    25−f(K) = dim V̄ ≥ 24,  f(K)≥1,
    folglich f(K)=1, dim R̄=36+24=60.

Damit ist der 60-dimensionale reine Quotient einschließlich des vollen Auswertungsrangs hergeleitet, nicht als optimaler 60er vorausgesetzt. Tritt eine zweite unabhängige reine Richtung über K auf, widerspricht sie bereits diesem Schluss. Das deckt die billigen Doppel-Kollisionen in P3 §3.3, §4, §4.1 und PV §3 ab (auch wenn für die π′=5-Lage der ursprüngliche volle reine Rechtsspann noch nicht hergeleitet war). Auch die zwei verschiedenen θ=1-Kollisionen können nicht beide billig sein.

**Einordnung:** P3 §4.1 bleibt eine strukturelle Reduktion: Die Breite zwölf mit den vier faktorisierten H-Abbildungen ist möglich als Zahlenlage. Kein Ausschluss des Opus-Zweiges (0,0,1). Eine später benutzte Eigenschaft aller Rang-60-Verfahren müsste eigens untersucht werden. Die Zahl 60 des konkreten Quotienten selbst ist jedoch kein exakter Rang-Eingang mehr.

**Übernommen / hergeleitet (anderer reiner Kernausschnitt).** P2S §3 enthält zwei Argumente für einen reinen Quotienten nach einem Teilraum des generischen Kerns: d̄=0 per Paarbasis (GPS/H4), 3n̄≤Restbreite und alternativ über den binären Frobenius-Schritt (opus-binaerer-schritt-m10-12.md §1.3) 6n̄≤dim S̄. Die zweite genügt bei f(K)≥2 auch wenn K eine Linie wäre: vier faktorisierte Abbildungen bleiben unabhängig, also 24≤dim S̄≤dim V̄≤23. Sie braucht f₁≤1 nicht, um die Dimension von K zu bestimmen. Wichtig ist die reine Quotientenstruktur, nicht eine allgemeine Aussage über H_v. Dieser vorhandene zweite Schluss ersetzt unten einige bisherige Dimension-eins-Ausschlüsse in P2S.

### 2.3 Aggregierte inaktive Ω: Nullendpunkt kostet keine exakte Rangschranke

**Hergeleitet.** Sind mehrere inaktive Ω mit derselben linken Matrix aggregiert worden, bleiben ihre Endpunkttensoren in B. Hat das resultierende nichtnullige Produkt nur rechten Rang eins, ist es die Summe zweier einfacher Paarpartner. Beispiel x=0,y=r,z=r bei unabhängigen p,q:

    (p,q)⊗(0,r) = (q,q)⊗(0,r) + (p+q,0)⊗(0,r).

Die beiden Produkte haben rein die zweite bzw. dritte Farbe als Pfad. Sie liegen im Paarspann. Eine binäre Summe nichtleerer inaktiver Basisstellen kann aber nicht im Paarspann liegen. Also darf eine solche Aggregation keinen Nullendpunkt haben. Dasselbe Argument verbietet eine rechte Nullstelle selbst. Keine Punktdirektheit, keine 60.

Dies ersetzt unmittelbar die f₁-Schritte bei PR §§3.1–3.2 und ST §3.2: Bei der gemeinsamen Relation nach Punktzerfall hat jede nichtleere zusammengefasste Gruppe feste Linksmatrix; falls ein Endpunkt null ist, reicht gerade das Aggregatlemma.

**Hergeleitet (Reparatur des kleinen g,t-Tests PR §3).** Bei g aggregierten Gruppen und t unabhängigen Endpunktrelationen ergeben sich 3g−t reine Pfade über höchstens 2g−t Rechtsdimensionen. Aus der schwachen f-Grenze (54,59) folgt weiterhin g≥t, und bei 2g−t≥3 sogar g≥t+1. Hätte man g=t≤2, müsste wegen des Nullendpunktverbots bei g=1 t=0 gelten. Bei g=2 hat jede nichtnullige Farb-Endpunktrelation alle zwei aggregierten Indizes als Träger; pro Farbe gibt es höchstens eine. Für t=2 wären somit in zwei Farben ihre rechten Endpunkte gleich. In genau den PR/ST-Fällen gilt β=w in jeder Farbe, also direkte rechte Punktgruppen. Die beiden linken Werte in jeder dieser Farben müssten auch gleich sein. Zwei Farben legen die ganze linke Matrix und beide Rechten fest; die zwei aggregierten Produkte wären gleich. Das widerspricht der Unabhängigkeit der disjunkten Aggregationen modulo Paarspann. Damit ist g≥t+1 auch im schwachen Rangbereich korrekt. Der Test (3) kann unverändert benutzt werden, ohne 55 oder 60. Der g=t=3-Fall benutzt weiterhin f₃=5, also die 50.

## 3. PV §4: die direkte Breite-elf-Schranke 55 ist entbehrlich

**Übernommen.** PV §4, n=2-Modelle mit Verlust v=1; GPV §4 bestätigt den Anschluss. Inputs: 64 Originalprodukte, 48 Y und 16 Ω. Der Bildrang ist 11. Gruppieren nach identischer Linksmatrix, Zeilenoperationen innerhalb einer Gruppe, anschließende Rückhebung der Relationsbasis ist der in PV beschriebene Kernschnitt der Breite elf. Die ursprüngliche Fassung benutzt 55 sowohl im Fall G=11 als auch G=12.

**Nachgerechnet (enger neuer Test).** Die ursprüngliche Datei chatgpt-13-3-pi-vier/quot.cpp wird übernommen; die Rechnung beschränkt sich auf n=2 und erweitert die Ausgabe im bereits vorhandenen eindeutigen Relationsfall. Alle 173 166 Slotmultimengen dieser Breite werden abgearbeitet. Im v=1-Fall mit vollem Bildrang elf:

| obere Summe der Gruppenränge G | Anzahl | Befund |
|---:|---:|---|
|11|288|alter Fall 53 einfacher Kerngeneratoren|
|12|144|Gruppenränge Y=9, Ω=3; Relationslinksraum Rang 2, **genau zwei verschiedene Y-Matrizen** im Linksraum|

Die beiden Y-Matrizen sind binär unabhängig. Neu ist nicht „Linksraum Rang ≤2“ (stand bereits in PV), sondern die Prüfung, dass dieser Raum eine Basis aus zwei Rang-eins-Matrizen besitzt. Der modifizierte Test in pvcheck.py erzeugt die Schleifen aus dem unveränderten Eingangsprogramm und zählt die Y-Matrizen per exakter Mitgliedschaft im Linksraum. ref/pv.txt gibt die Zahlen aus.

**Hergeleitet.** Bei G≤11 folgt wie bisher ein Verfahren der Länge höchstens 53 für ⟨3,2,11⟩, ausgeschlossen schon durch B-043 (54). Bei G=12 haben wir 52 einfache Kerngeneratoren, darunter 48−9=39 Y und 16−3=13 Ω. Falls die tatsächliche Gruppenrangsumme unter 12 läge, fiele man in den vorigen Fall zurück. Andernfalls bleiben genau die drei projizierten Ω-Gruppenrichtungen und die neun Y-Richtungen und ihre einzige Relation. Jeder gehobene Relationstensor hat seine Linke im berechneten zweidimensionalen Linksraum. Weil dieser eine Basis aus zwei Y-Matrizen besitzt, kann er als Summe von höchstens zwei **Y**-Produkten dargestellt werden (rechte Koeffizienten bezüglich dieser Basis). Die Rechte liegen im Schnitt, denn der Relationstensor verschwindet im Quotienten. Das liefert ein Verfahren der Länge höchstens 54 mit höchstens 13 Ω. Bei kleinerer Länge greift ohnehin die bekannte 54.

Es bleibt die Frage, ob ein binärer 54er mit höchstens 13 Ω existieren kann. Dafür brauchen wir nicht den letzten E₁₁-Ausschluss:
- Nach der binären Profilreduktion erkundung/a10-a12/opus-binaerer-schritt-m10-12.md §§3–4 kommen A₁₁ und E₁₁ in Betracht. A₁₁ (12 Ω) ist ausgeschlossen; konkrete Lean-Fundstelle eleven_not_A11, erkundung/char2-allgemein/opus-lean-m11-rest.md.
- Für E₁₁ gilt nach erkundung/a10-a12/codex-astra-e11-c12-f2.md §2 die Formel |Ω|=12+u+dΩ+qΩ, mit u≤dΩ+qΩ≤2. Wenn |Ω|≤13, muss u=0, dΩ+qΩ≤1 sein. Aber schon der erste Fehlerargument-Schritt in dessen §6 (Absatz „Mindestens ein erstes Fehlertripel …“) verlangt bei u≤1 dΩ=qΩ=1. Also |Ω|≥14. Der letzte Datensatz (11,21,1,1,1) mit 15 Ω wird **gar nicht** erreicht.

Somit fällt PV §4 hier nur mit allgemeiner 54, A₁₁ und früher E₁₁-Strukturbeschränkung, nicht mit dem exakten Rang 55. Für die spätere Formalisierung bleibt das genannte Fehlerlemma nachzuziehen; die neue Fassung benötigt weiterhin Rahmeneingänge, nicht aber „E₁₁ (11,21) leer“. Die n=3- und v=0-Modelle werden unverändert mit den kleinen Rängen bei Restbreite drei/zwei behandelt.

## 4. E13, K13, F5: Was die Farbhüllen-Direktheit wirklich ersetzt

**Übernommen.** E13 §5 bildet S=⟨u,v⟩ aus den beiden Trägerrichtungen, erhält drei unabhängige Pfade im Schnitt und folgert mit f₂≤3 die Sättigung, Produktrang 55 und farbgetrennte Form. An dieser Stelle wird die 55 als Obergrenze des Pfadverlusts wirklich benutzt. Sie ist aber für den Ausschluss der 74 Signaturen im Folgebericht nicht mehr erforderlich.

**Hergeleitet (Anschluss).** K13 §1: Bei zwei unabhängigen Paketnormalen P_i∧U ist σ injektiv. Auf eine Relation d₀+d₁+d₂=0 in E angewandt liefert der Keil nach Normierung σ(t₀)+zσ(t₁)+(1+z)σ(t₂)=0. Die binären Labels sind daher t₀=t₁=t₂. Nun ist die Relation eine Summe in B^E und ein gemeinsamer Paketwert, d.h. eine Kombination der beiden unabhängigen Paketsummen in E_Y. Es folgt t=0 und danach d₀=d₁=d₂=0, weil B^E direkt ist. Also dim D^E=27. Nach Projektion auf irgendeinen rechten Zweierschnitt gilt dim D̄^E≥27−6=21. Diese Ungleichung verwendet keine 55. Die Unabhängigkeit u,v des gemeinsamen Trägers folgt in K13 §3.1 aus den konkreten φ₀,φ₁-Werten, nicht aus f₂. Der Rest des gemeinsamen Tests benötigt den Hauptrang 21 und die vollständige Ausgabe, nicht „Produktrang 55“. Aus K13 §§3–4 folgt der Ausschluss auch bei f(S)=4. Für die nicht gemeinsamen Trägermodelle ist K13 §5 ein eigener Einerquotiententest (120 Modell-/Schlüsseleinträge), nur Flatteningrang sechs.

F5 §5 nutzt dieselbe Argumentation ausdrücklich (Farbhüllensumme 27, Bildrang mindestens 21); auch sie benötigt keinen Satz über optimale 55er. Die 55 als Sättigungsaussage in E13 §5 wird also gestrichen aus dem notwendigen Anschluss, nicht als Satz nachträglich aus der bloßen Direktheit gefolgert. Unter der schwachen 54 kennt man hier nur 3≤f(S)≤4; das ist ausreichend.

**Hergeleitet (Grenze des Vorschlags A28).** Aus D^E=⊕D_c folgt weder f₁≤1 noch f₂≤3. Beispielsweise seien p,q binär unabhängig und r ein nichtnulliger rechter Vektor. Setze zwei reine Tensoren p⊗r,q⊗r in eine Farbe; die anderen Farben können auf disjunkten rechten Richtungen liegen. Die Farbsumme ist direkt, aber der Linien-Pfadschnitt hat schon Rang zwei. Analog zwei unabhängige rechte Vektoren r,s und beide Punkte ergeben vier reine Pfade im Zweierschnitt. Das sind lineare Gegenmodelle zur bloßen Schlussregel, nicht Verfahren für ⟨3,2,13⟩. Die genaue zusätzliche Voraussetzung von K13 ist die injektive Keilabbildung und der für den jeweiligen Nachweistest ausreichende Rang der Hüllensumme im Quotienten, nicht eine allgemeine scharfe Schnittpreisung. Darum kann A28 nicht pauschal auf SK, P1 oder P2 übertragen werden.

## 5. Weitere lokale Ersetzungen und Kontrollrechnungen

### 5.1 Zwei lokale f₂-Verwendungen

**Hergeleitet.** P1 §6: Die drei reinen Neunerpfade über K haben Rang drei. Wenn die zusätzliche Achterrechte x in K läge, käme ein unabhängiger Achterpfad dazu; zugleich besitzt die Nichtnulldefektklasse einen Vertreter ganz über K (Neunervertreter in K, Achtervertreter über x, Siebenerpfad null). Es wären also **fünf**, nicht nur vier, Pfade im Zweierschnitt, gegen schon f₂≤4 aus 54. x∉K bleibt daher ohne 55. Der darauf folgende Dreierschnitt mit fünf Pfaden benutzt weiterhin f₃≤5, also die 50.

P2R §5, Achterrand, zwei Y in einer Klasse: Im nichtkollinearen Fall liegt die rechte Dreipunktrelation in K, dim K=2. Der gemeinsame direkte Zweipunktvertreter v wäre bei v∈K ein vierter unabhängiger reiner Pfad in einer anderen Farbe. Da die benutzten Y gerade beide Nichtnullfarbwerte dieser Klasse auf K darstellen, kommt ein unabhängiger nichtreiner Pfad dieser Klasse über K hinzu. Dies verletzt f₂≤4. Also v∉K auch ohne 55; der Rest des Auswertungs-Kernbudgets wird unverändert benutzt. Dieser Ersatz gehört zur dortigen speziellen Zweipunkt-/Dreipunktkollision, nicht zum allgemeinen Punktlemma.

### 5.2 P2S §5.1–5.3: reine Kernausschnitte

**Hergeleitet.** In §5.1 und §5.2 werden zwei nichtnullige Rechte v,k mit ℰ(v)=ℰ(k)=0 gewonnen. Sind sie verschieden, bleiben sie unabhängig wie bisher; bei v=k tragen zwei unabhängige reine Pfade in zwei Farben die gleiche Rechte. In §5.2 überlebt nach Quotientieren der gemeinsamen Kerngeraden nur dieselbe reine Sechserkomponente der beiden transversen Klassen, genau wie im ursprünglichen Zweierschnitt; also wird der Quotient rein. In §5.1 verschwinden modulo der gemeinsamen Rechte die e-Komponenten der drei Kosets, die verbleibenden Klassen gehören nur zum Kanal c. Auch hier ist der Quotient rein, und zwei unabhängige reine Pfade liegen im Schnitt. Der alternative quadratische Schluss aus P2S §3 (24≤dim S̄≤23) greift. Die beiden Stellen brauchen keine f₁-Schranke für v≠k.

**Hergeleitet / nachgerechnet.** Der formale Test purecut.py in §5.3 verlangt in seiner zweiten Alternative f_loc≥2 und einen reinen projizierten Pfadraum. Hier kann man die quadratische Variante nehmen, gleichgültig ob das tatsächliche Bild des formalen Schnitts Dimension eins oder zwei hat. Die erste Alternative (f_loc größer als erlaubtes lokales Budget) sowie die zwei vorgelagerten Breitenfilter in edge788trans.py wurden zusätzlich mit f₁≤2 und f₂≤4 erneut ausgeführt (localcheck.py im ZIP). Alle übrigen Eingänge bleiben fest. Die Zähler bleiben gleich: {1:10, 4:10, 5:54}, keine überlebende lokale Wahl. Die 54 Schlussfälle benötigen nur die reine Quotientenstruktur und f_loc≥2. Die 10 Lokalfälle mit Rangpreis liegen auch unter der schwächeren Rechnung außerhalb. Keine allgemeine Aussage zu den zuvor aufgestellten Punktmasken.

In test689.py und test689-all.py (§5.2, rechte Neunerbreite acht) besteht der modellierte rechte Spann aus einem mindestens dreigliedrigen Relationskern und dem eigenen zusätzlichen Kanal. Es werden mindestens fünf Pfade im betreffenden Raum benötigt (m_loc+1≥5). Für rechte Dimension eins oder zwei schließen schon die schwächeren Grenzen 2 bzw. 4 diese Preise aus; die 55/60-Verschärfungen tragen nicht zusätzlich zu diesem lokalen Test bei. Seine vorgelagerten Punktlemma-Annahmen bleiben eine getrennte Frage.

### 5.3 Numerische Register mit den schwächeren Einsetzgrenzen

**Nachgerechnet.** Die ursprünglichen budget.py / budgets.py von P1, P2, P3 wurden mit ausschließlich der Ersetzung f₁=2,f₂=4 neu ausgewertet. Das ist eine Differenzprüfung der numerischen Filter bei festgehaltenen übrigen Eingängen, nicht eine neue Klassifikation mit aufgehobener Punktdirektheit. SK iter_core für κ=11,12,13 hat schon aus 3j−κ und Σr≥3⌈κ/2⌉ j≥8; seine numerischen Einsetzzeilen benutzen f₁/f₂ nie.

| Register | alt | mit f₁=2, f₂=4 | einzige neue numerische Form |
|---|---:|---:|---|
| P1, k=2, vor dem Punktfilter |400|631|231 β-Erweiterungen von (j=2,b=0,r=(1,1,2)); 0 bestehen den alten abschließenden Punktfilter|
| P2, k≤10, budgets.py |127|128|κ=2,j=2,r=(1,1,2),e=0,b=0|
| P3, π′=3 |111|112|κ=2,j=2,r=(1,1,2),e=0,b=0|
| P3, π′=4 |88|89|derselbe Typ|

Es verschwindet keine alte Zeile; in den gemeinsamen P2/P3-Zeilen ändern sich die Breitensignaturen nicht. audit.py rechnet dies nach, siehe ref/audit.txt.

**Hergeleitet.** Der hinzugekommene Typ ist unabhängig unmöglich: Zwei unabhängige inaktive Ω haben keine rechten Nullendpunkte (§2.3). Haben ihre Endpunkttensoren in zwei Farben jeweils Rang eins, sind dort beide nichtnulligen Binärtensoren gleich. Damit stimmen die beiden linken Punkte der beiden Ω und ihre beiden Rechten (in diesen zwei Farben) überein. Zwei Farben bestimmen das ganze Produkt, also sind die Ω identisch. Widerspruch. Das entfernt alle genannten zusätzlichen numerischen Zeilen ohne f₂≤3. Die alten Register können auf dieser arithmetischen Ebene beibehalten werden. Das beweist aber nicht die in den Filtern bereits vorausgesetzten e_c- und Punktgruppenschranken; diese strukturellen Nutzungen stehen im Atlas unten.

### 5.4 Die volle reine Rechtsbreite in P3 und die kleine Rangsättigung

**Übernommen / hergeleitet.** P2 §5 sowie P3 §5 (Absatz „Der gesamte reine Rechtsspann…“): Sei W der gesamte reine Rechtsspann. Nach Projektion auf X/W bleiben höchstens π′ Pfaddimensionen, folglich höchstens 3h+π′ Produktdimensionen bei h=13−dim W. Bei π′=2 fällt h≥1 an den kleinen Rängen bzw. der allgemeinen unteren Ranglinie; bei π′=3,4 fällt h≥2 (h=2: 3h+π′≤10<11; h≥3: schon B-043 reicht). Für h=1 bei π′=3,4 gelten die jeweiligen Paket-/Einerraumargumente von P3 §5: entweder ist der reine B-Schnitt bereits gesättigt oder alle noch sichtbaren Linken liegen in einer Ebene; im Fall des Rang-6-Spanns schließt one.py das nichtnullige Paket aus. Diese Sättigung verwendet **f₁₂=22 aus der Restbreite eins**, keinesfalls die 60 in Breite zwölf. Deshalb ist die volle reine Rechtsbreite, die in §2.1 gebraucht wird, kein neuer 60-Eingang. Analog ist der saturierte Zweierquotient im Zehner-/Elferrand aus f₁₁=20 und dem Rang elf in Breite zwei entstanden, nicht aus 55.

## 6. Vollständiger Nutzungsatlas nach Beweisschritten

Legende: E = lokal ersetzt; A = arithmetisch ersetzt, strukturelle Vorbedingungen separat; B = echte verbleibende Vorbedingung; K = unveränderte kleinere Breite (45/50 oder ≤8); I = nur übernommener Anschluss oder alter Kontext. Ein E bezeichnet die neue Herleitung in §§2–5, nicht die unabhängige Gegenlesung der gesamten Vorgeschichte.

**Übernommen (Fundstellen); hergeleitet (Einordnung und Ersatz).** In Tabellenzeilen mit f_j steht jeweils die Restbreite gemäß §1, nicht die Kerndimension.

### 6.1 Fundament, modulare Profile und π′=1

| Fundstelle | Rang / Form der Verwendung | Ersatz / Befund |
|---|---|---|
| erkundung/a10-a12/opus-moonshot-a13-f2.md §§1–2,4; chatgpt-a13-restfall.md; SK Teil 1 (1.1) | terminaler abstrakter A-Abstieg, Datensätze in kleinerer rechter Breite; die jeweiligen Klassenunabhängigkeiten und Dimensionsbudgets, nicht ein Aufruf des exakten R(11) oder R(12). | I: kein direkter 55/60-Eingang in der straffen A₁₃-Kette. Opus' Abstieg liefert terminale Punktdirektheit per Konstruktion. FA §5 stützt sich hier auf diesen Weg. |
| FA §0 und §6.3, einschl. Q(12)-Skizze | gesamte Rangliste 45/50/55/60; f_j≤2j−1, „dichte Räume“, Paarvektor gibt optimalen 60er; Q(12) als zusätzliches Fernziel. | I/B: Lemma S allgemein unabhängig von den konkreten Rängen. Die pauschale f₁/f₂-Spezialisierung sowie die 60er-Sättigung für **jeden** Paarvektor sind nicht ersetzt. Q(12) ist in FA selbst eine Vermutung und kein Abschlussglied. §2.2 ersetzt nur den speziellen billigen Paritätskollisionsträger. |
| FA §6.2 (A6) | 60 per f₁=1: keine gleiche rechte Linie an zwei verschiedenen Punkten einer Farbe; Ein-/Zweierrelationsanalyse der drei Typen. | B: beliebiger beweglicher Auswertungsraum; die binäre Auswertung in §2.1 liegt hier nicht vor. Das lokale lineare Gegenmodell in §4 lässt diese Schlussregel nicht aus bloßer Farbhüllendirektheit folgen. |
| FA §8 P3/P4/P5, §9 | Lemma S und Punktdirektheit als Vorgabe; f_j-Sättigung und reine Quotientenplan. | I: Plan, kein gesonderter zusätzlicher 55/60-Ausschluss. |
| SK §2.1 und GPZ §§3.4,4; FA §6.1 (K1–K8) in korrigierter Fassung | Rahmenfreie Paarzahl und Produktspann. | I: kein exakter kleiner Rang für die Paarzahl. Die 22-Paarzahl aus FA §6.1 ist für Nichtmodulprofile gerade nicht die gültige Vorbedingung; GPZ/SK führen die korrigierte Zahl. |
| SK §2.2, Absätze Budget und Punkt-Rechtsschnitte (Z. 65–74) | f_j im allgemeinen Budget; **60 per f₁** zur Trivialität der Punktschnitte, vor dem Auswertungsfilter. | A für die arithmetische Randtabelle; B für die strukturelle Trivialität und die Defekt-0/1/2-Schranken im nichtbinären/generischen Zweig. Dies ist der früheste tatsächlich noch benötigte 60-Eingang der χ-/κ-Kette. |
| SK §2.2 (Z. 78–84) | 60 über die Punktdirektheit: injektives x in der Hamming-Relation; damit sechs/sieben Punkte und die Auswertungsobstruktion. Der spätere Preis f₅=9 kommt aus Rang in Breite 8. | B: der alte binäre Frobenius-Dreh liefert k_H≥11, noch nicht den binären Auswertungsraum von S24. Die Herleitung von e_c=0 in den relevanten Typen verlangt einen Ersatz oder eine erneute Aufzählung mit nichttrivialen Punktschnitten. K für f₅. |
| SK §2.3, Satz 2/R3 (Z. 88–103) | 60/55 nur indirekt durch die Punktdirektheit und die Voraussetzungen der adaptierten Lemmas P/R3. Die markierten großen Schnitte N=9,10,11,12 benutzen f₉,f₁₀,f₁₂,f₁₃ bzw. f₁₁, nicht 55/60. | B für die Punktdirektheit; K für die großen Schnitte. j_T≥N+1 bei N=11,12 nutzt f₁₁=20 und f₁₂=22 (Rest 2/1), nicht Rang 55/60. |
| SK §§2.3–2.4 (Z. 103–118), §2.5 | dichte markierte Quotienten der Restbreiten 4,3,1 und zusätzlicher Quotient 4→3; f₉=17, f₁₀=19, f₁₂=22. | K: R=20,15,6. Im 4→3-Fall f₁ des kleinen 20ers aus 15, nicht die 60. Die Eingangsrestlisten erben weiterhin SK §2.2. |
| P1 §1, §5 (Z. 61–65) | 60 per f₁=1: Ausschluss Zweierträger einer rechten Einrelation, dann Punktkapazität 2/3/7. | B. Ohne Ersatz kann der Zweierträger vier Punktmöglichkeiten haben; die übrigen Modelle mit ≥3 Trägern ersetzen das nicht. Die endlichen Rechnungen des Punktlemmas sind richtig für den alten Input, nicht für den gelockerten Input. |
| P1 §6 (Z. 88) | 55 per f₂=3, x∉K; 50 per f₃=5, anschließender reiner 50er. | E für die 55 (§5.1 dieses Berichts: fünf statt vier Pfade); K für die 50. |
| P1R §1, §3 (Z.18,34–41) | f_j allgemein; saturierte/fast saturierte j=10,11,12; f₁=2, f₂=3 im *Breite-4-Quotienten*. | A für kleine numerische j (diese sind nicht die großen gesättigten Schnitte). K: kleine Ränge 6,11,15,20 bei der tatsächlichen Quotientenauszählung; kein Rang 55/60 dort. |
| P1R §§2,4–5 | Rangspiele in tatsächlichen Profil-/Farbquotienten, markierte Relation, Punktlemma und Kapazitätsfilter. | I/B: keine neue direkte 55/60, jedoch P1/SK/R3 als Eingänge. Bloße Direktheit der beiden Querkanäle in §2 oder §5 kann nicht überall den f₁-Punktpreis ersetzen. |
| P1R §6 und K10 §§1,4–5 | dichter Dreierschnitt aus P1; 50er; zusätzliche Neunerrelation, maximal drei Träger. | K für 50; B über P1-Punktlemma (z.B. K10 §4: ein Fremdblock würde gemeinsamen Vektor zweier Punktspannen liefern). |
| K10 §6 | f₁₂=22, Einerquotient Rang6, kein Rang 60. | K. |

Ein **konkreter verbleibender lokaler Fall** für B: eine reine Farbe mit P⊗r und Q⊗r, P,Q unabhängig. Das gibt f(⟨r⟩)≥2. Mit der schwachen Untergrenze 59 ist das nicht ausgeschlossen. Weil beide Werte ausgerichtet sein müssen, liegt r im generischen Auswertungskern; bei SK kann dieser aber bis zu zwei rechte Dimensionen haben. Weder der allgemeine Keil noch B^E-Direktheit verbietet hier die zwei Tensoren in derselben Farbe. In der Hamming-Relation kann dann insbesondere ein Zweierträger bzw. nichtinjektive lineare Karte entstehen. Ein vollständiger Ersatz müsste diesen Fall für die tatsächlichen 13.3-Produktspannen ausschließen oder die Punkt-/Relationsaufzählungen mit solchen Überlappungen wiederholen. Die bloße arithmetische Wiederholung von budgets.py erledigt das nicht.

### 6.2 π′=2

| Fundstelle | Rang / Form | Ersatz / Befund |
|---|---|---|
| P2 §1 (Z.22–29) | f_j, Punktkapazitäten; dichte reine Schnitte. | B für f₁-Punktkapazität, K für j≥3; A für reine Arithmetik nach §5.3. |
| P2 §§3–4 (markierte Neuner/Zehner) | f₉=17, f₁₀=19, f₁₁=20, R=20/15/11 im Quotienten; Lemma P und R3 (Punktdirektheit, mind. 9 Stellen). | K für Schnitte; B für die in den R3/Defektfiltern vorausgesetzte allgemeine Punktdirektheit. |
| P2 §5, budgets.py | f(w_c), f(j), e-Filter, reine Rechtsbreite 13. | A (§5.3, einzige zusätzliche Zeile κ=2,j=2 fällt unabhängig). B bleibt für die strukturellen e-/w-Folgerungen. Volle Rechtsbreite über 3h+2 bereits aus schwächeren/ganz kleinen Rängen, §5.4. |
| P2R §§1–2 (Z.16,24) | 60 per f₁=1: Relation auf höchstens zwei reinen Punktgruppen ausgeschlossen; fünf komprimierte Typen, Punktkapazitätszählung. | B: der punktweise neue komprimierte Raum müsste mit Zweierstützen neu untersucht oder deren Auftreten vorher verhindert werden. |
| P2R §5 (Z.66) | 55 per f₂=3, direkte Rechte v nicht in Zweierkern. | E (§5.1: zwei Y liefern zusätzlich den nichtreinen Pfad). Andere dortige Punktmasken bleiben I/B. |
| P2S §1, §4 (Neuner), §5 (Grundmasken) | Übernommene f₁/f₂ und P2R-Masken. | I/B für den bedingten Eintritt dieser Masken; kein neues Argument aus dem lokalen Maximalrang ersetzt das allgemeine Punktlemma. |
| P2S §3 reiner Kernausschnitt | 3n̄≤Restbreite; alternative quadratische Schranke bei f(K)≥2. | E-Werkzeug: unabhängig von 55/60, wenn der Quotient rein nachgewiesen und vier Abbildungen faktorisiert sind (siehe §2.2). |
| P2S §5.1 (Z.73), §5.2 (Z.81) | f₁=1 zur Unabhängigkeit v,k. | E (§5.2: bei Gleichheit reine Quotienten und f(K)≥2, quadratischer Schluss). |
| P2S §5.2 (Z.79) und §5.3 (Z.91) | f_loc≤2j−1, formal erzwungene Kernausschnitte; darin f₁/f₂ bei kleinen formalen Breiten. | E für die lokale Endrechnung (§5.2, dieselben Zähler nach Lockerung). Mögliche größere erzwungene Schnitte nutzen weiterhin f₃/f₄ (K). |

### 6.3 π′=3,4,5: Kerngang, zwei Pakete und Klassen

| Fundstelle | Rang / Form | Ersatz / Befund |
|---|---|---|
| P3 §§1–2 und GPZ | Paket-/Paarzahl; f_j als übernommene Grundschranken. | I für Paarzahl: kein exakter kleiner Rang. A/B für Grundregister. |
| P3 §3.3 (Z.88), §§4,4.1 (Z.92,100) | 60 per f₁=1: höchstens eine billige Kollision; K-Geraden-Sättigung, 60er-Quotient. | E (§2.2, zusätzlich S24 wenn B schon rechts ganz). Gerade hier kann die 60 vollständig aus dem lokalen Schluss entfernt werden. |
| P3 §5 (Z.104–108) | D=f_j bei j=10,11,12, reine Ausschnitte; one.py, two.cpp; im 15er zusätzlicher Schnitt auf Rang11. | K: **nur** 15,11,6 (sowie im 15→11-Kleinschnitt Rang11); der in A28 vermutete direkte Aufruf 55 an dieser Stelle ist keiner. |
| P3 §5 (Z.110) | voller reiner Rechtsspann über Einerquotienten. | K bzw. §5.4, kein 55/60-Eingang. |
| P3 §5 (Z.112–119), §6 budget.py | f₉=17, f₁₀=19, f₁₁=20; max κ; marked9/10, Kapa-/Defektfilter; allgemeines f_j in der Restliste. | K für große Schnitte; A für f₁/f₂ in der Arithmetik; B über SK/P2R für allgemeine Punktstruktur. |
| PV §2 | Rang für ⟨2,2,9⟩ (32), kein Rang ⟨3,2,9⟩; Ausgabeargument. | I: nicht die hier gesuchte 45. |
| PV §3 (Z.57–67) | 60 per f₁=1: billiger K₀-Pfad weltweit eindeutig. | E (§2.1–2.2: σ=0 im θ=1-Fall, reine bzw. Paritätsquotienten). |
| PV §4 (Z.74–83) | 55 direkt, G=11/12; kleine Restquotienten. | E (§3, alle 432 volle n=2-Bildfälle abgedeckt); K für 11 und 15 bei Restbreite zwei/drei. |
| TZ §1, §3 (Z.58,68) | 60 per f₁=1: billiger K-Pfad eindeutig und Verbot eines Paketpfads zusätzlich über K. | E (§2.1: σ=0, voller reiner Rechtsspann aus P3, K liegt im Kern der binären Auswertung). Für den beweglichen Zweig werden nicht unbesehen sämtliche Linienpreise aus S24 übernommen. |
| PR §§1,3.1–3.2 (Z.78,98,100,112) | allgemeines f_j im Aggregatsatz; 60 per f₁ für Nullendpunkt; 50 per f₃=5 für g=t=3. | E für kleine g,t und die Nullendpunkte (§2.3), K für den Dreierschnitt mit sechs Pfaden. |
| PR §4.1–4.2 (Z.136) | Einerquotient; **59** im gehobenen Kernschnitt Breite zwölf. | I: diese Stelle setzt gerade nicht 60 voraus; widerspricht bereits Länge ≤58. |
| PR §5.3 (Z.183) | f₁=1 als reiner Geradenschnitt im rohen Lift. | B soweit bewegliches Bild und keine Injektivität/Ausrichtung vorliegt. Bei gegebenem β=w ist die innere Direktheit der Punktgruppen schon vorhanden, die globale Linienbedingung über verschiedene Farben/Punkte ist mehr. Keine generelle Substitution durch D^E direkt. Die konkreten späteren Klassenlösungen müssen ohne diese Vorfilter vollständig neu angeschlossen werden, falls dieser Filter neue Modelle zulässt. |
| ST §2, §3.2 und §5.3 (Z.166,281) | Negativkontrolle mit f₁; Relationsschnitt und roher gemeinsamer Lift; Verlust höchstens eins an einer binären Kerngeraden von ℰ⁺, um Bildrang ≥20 zu erzwingen. | E für die Relationsschnittargumente §3.2 (§2.3); Negativkontrolle kein Ausschluss. B für §5.3, wo der zusätzliche bewegliche Koeffizient ℰ⁺ nicht die voll binär ausgerichtete vierkanalige ℰ aus S24 ist. Schwache 59 gäbe dort höchstens zwei reine Pfade und damit nur Bildrang ≥19. Neue gemeinsame Rangaufzählung nötig, sofern nicht andere Klassenargumente den Filter ersetzen. |
| DA | Struktur kleiner Keilräume, D'Ambrosio-Transfer. | I: kein eigenständiger direkter Aufruf 55/60 im neuen Hebel. |
| FR §§0,4–7 | f_j als Eingang; Satz U, Farbspannsatz, starre Farben und 14 Klassen. | I: Satz U und Farbspannsatz ohne exakten kleinen Rang (GF §1.0). Der vorgeschlagene Schritt S3 mit Lemma S ist ein Programm, keine abgeschlossene neue Nutzung. |
| O12 §§2–4 | zwei Fünferfarben, Schnitt/Zählung. | I: kein zusätzlicher direkter exakter kleiner Rang. |
| K14 §§1–6 | Label-Direktheit, Schlüssel-/Relationenmodell, gemeinsame Quotienten. | I: kein neuer f₁/f₂-Aufruf; die Eingangszeilen bleiben von den früheren Filtern abhängig. |
| E13 §5 (Z.236), K13 §§1,3–5 | 55 über f₂, gesättigter Zweierschnitt; Direktsumme ≥21. | E (§4): der K13-Schluss braucht f₂≤3 nicht. Die beiden Formen der 74 Signaturen sind abgedeckt. |
| F5 §§3,5 (Z.141,189) | 60 per f₁ im binären Zweig Klasse 7, reine plus Paketkomponente über K; Elf-Spalten-Normalform. | E: S24 deckt Klasse 7 (bekannter reiner K-Pfad, voller reiner Rechtsspann); §5 direkte Hüllensumme ≥21 ohne die 55. |

### 6.4 Nebentupel nach P3

| Fundstelle | Rang / Form | Ersatz / Befund |
|---|---|---|
| N3 §0, §4, §5 (Z.20,128) | Lemma S f₁,f₂,f₃,f₄; binärer Keilnullzweig, lokale Fano-Relationen, Preis des Kerns und gesättigter Viererschnitt. | E für die tatsächlich in §5 benutzten f₁-Kernpreise durch S24 (π′=3, B spannt rechts ganz). K für f₄=7 (45). Die Eingangszeilen selbst erben SK/P3. |
| N3 §7–9 | Elf-Spalten-Bild auf S=⟨u,v⟩, moving Stift und gemeinsame Bildbudgets. | I: keine Untergrenze 55 für den dortigen Koeffizientenspann; Auswertungsrang/-isomorphie statt optimaler 55er. |
| E111 §§3–5 | Rangbudget und gemeinsamer Annullator, Punktträger. | I: kein eigener 55/60-Aufruf; Eingang N3. |
| N011 §§1–6 | gemeinsamer Bildrang, Inaktivhyperplan, drei scharfe Klassenquotienten, tatsächlicher rechter Quotient; 66→3. | I: keine eigenständige 55/60-Nutzung im neuen Test; Eingang N3 sowie P3. |
| H011 §§1–5 | kanonischer Relationsraum, gemeinsame Hebegleichungen; Viererschnitt M aus zwei beweglichen Aggregaten. | K: **nur 45** in §5, f₄≤7. 26 Abbildungen fallen unter den vorigen Eingängen. Kein neues 55/60-Glied. |
| Noch nicht abrufbarer Opus-Zweig (0,0,1) | P3 §4.1 liefert einen reinen 60er. | E für diesen Eingang (§2.2). Sein weiterer Verfahrens-/Auswertungsschluss ist nicht Gegenstand einer vorliegenden Datei. |

### 6.5 Gegenlesungen und ältere, alternative Angriffe

**Übernommen / hergeleitet (Einordnung).** Gegenlesungen sind keine neue Rangquelle. Sie können aber zeigen, welche Nutzung sie ausdrücklich voraussetzen.

| Quelle und Stelle | genaue Abhängigkeit / Befund |
|---|---|
| GFK (Signaturen, Kern/Paarzwang, Ausnahmegerade, fester Block) | Kein eigenständiger Aufruf 55/60 für den frühen Fano-/Normalenrang; Opus' Beanstandung zum Rand 25 betrifft Normalzeilen, nicht die beiden kleinen Ränge. |
| GPS Teil 1 und §4, GPZ §§3.4,4 | Satz I / K-Bedingungen und korrigierte Paarzahl ohne 55/60; bei FA P1/P2 den π′-Bereich nicht fälschlich aus der Modulpaarzahl übernehmen. |
| GP1 §§2–5, insbesondere Z.57,62–63,89,101,123 | Übernimmt SK f_j, Punktlemma mit f₁=1, markierte Rangschlüsse und K10-Lift. Die Sättigung f₁₁,f₁₂ bezieht sich auf Rest 2/1. Die f₁-bedingten strukturellen Schritte bleiben B, nicht durch die Gegenlesung selbst ersetzt. |
| GP2 §§2.1,2.3,3,4.3 (Z.45,66,81,129–133) | Präzisierung zu k=10,j=11 benutzt f₁₁=20 (K). f₁ im Punktlemma und in den letzten reinen Kernausschnitten. Letztere sind E nach §§2.2,5.2, frühere Punktmaske bleibt B. |
| GP3 §0, §5, §7 (Z.51,127,149) | f₁ als Eingang für billige Kollision und reinen 60er-Quotienten. Der neue Beweis §2.2 ersetzt den übernommenen Rangpreis an diesen Stellen; kein Ausschluss von (0,0,1) daraus. |
| GPV §0, §3–4 und §6 (Z.52,57,97,108–112,135–137) | PV §4 direkt 55 als Eingang; ersetzt §3 dieses Berichts. Billige Kollision und K-Paketpreis mit f₁; ersetzt S24 bzw. Parität. |
| GPV-Z und GPV-S, insbesondere GPV-S §2 und Präzisierungen | K14/FR Zählung und Farbhüllen/Elf-Spalten-Normalform; F5 Klasse 7 mit f₁ und Ω-Ausgaben, ersetzt S24. Rang6 im Einerquotienten bleibt erhalten. |
| GF §1.0 und Gesamturteil | Kein Lemma S im S0-Filter; Satz U und Label-Direktheit sind nicht von einem optimalen 55er abhängig. |
| chatgpt-3213-brent-aussenquotient.md §3 (Z.46–65) | Explizit die älteren unteren Werte 59 (d=1),54 (d=2),49 (d=3),44 (d=4). d=1,2 fallen **schon damit**. d=3 liefert bei tatsächlichem Nachbarn einen 49er für Breite zehn; die 50 schließt ihn aus. d=4: 45 verbessert nur das Restbudget um eins. Kein 55/60-Eingang. |
| chatgpt-3213-profil-13-3-13-7.md, chatgpt-3213-modulprofil-13-5-ausschluss.md | Einhergehende Rahmen-/Kernfilter und kubische Relation; kein neuer direkter Aufruf der 55/60 im nichtmodularen Anschluss. |
| erkundung/a10-a12/fable-beweisarchitektur.md §§3–6 (R3, Lemma P) | Allgemeine Lemmas verwendbar, exakte Rangliste erst in S1/S2. Bei A₁₁ benutzt die ältere Punktdirektheit die 50, beim Wiederverwenden in m=13 die 60. Die in SK übernommenen strukturellen Anwendungen dürfen deshalb nicht mit bloßer Berufung auf diesen Bericht von 60 unabhängig genannt werden. |

**Einordnung des Umfangs.** Die Tabelle unterscheidet 45/50 als echte kleine Schnittpreise, 55/60 als konkrete kleine Preise f₂/f₁, und f₁₁/f₁₂ als ganz andere, unveränderte Preise. Sie erfasst die direkten Rangaufrufe und ihre Verwendung in den von Auftrag und Bestandsaufnahme bezeichneten Berichten, einschließlich der Gegenlesungen und der jüngsten beiden Nebentupel-Berichte. Reine Wiederholungen eines Eingangs in einer Einleitung sind als I zusammengefasst. Besonders bedeutsam: A28s Verweis auf „55 in P3 §5“ verwechselt mindestens in den dichten Schnitttests die **Kerndimension elf** mit der **Restbreite elf**; die Rechnung dort braucht bei j=11 den Rang 11 in Breite zwei.

## 7. Welche Kette ist jetzt tatsächlich unabhängig?

**Hergeleitet.** Auf der Ebene einzelner Schlussstücke kann die direkte 55 an den beiden benannten Hauptstellen entfernt werden:

1. PV §4: 53er widerspricht 54; 54er mit höchstens 13 Ω widerspricht A₁₁ bzw. der früheren E₁₁-Unterfamilie. Keine Abhängigkeit vom letzten E₁₁-Datensatz.
2. E13 §5/K13/F5: Die Rang-21-Obstruktion genügt ohne Gleichheit f₂=3. Bei den ungleichen Trägermodellen bleibt der kleine Einerquotient ausreichend.
3. P3 §5 braucht an den dichten Elf-/Zwölf-Schnitten kleine Ränge **nicht** 55/60.
4. f₂ in den zwei speziellen Kollisionen P1 §6 und P2R §5 wird f₂≤4 durch den zusätzlichen nichtreinen Pfad widersprechend. Die letzten lokalen P2S-Schnitte behalten ihre Zähler. Die allgemeinen f₁/f₂-Budgets liefern allein keine neuen geometrisch möglichen Zeilen.
5. Die binär ausgerichteten Fälle dürfen S24 an die Stelle des globalen f₁ setzen; der spezielle reine 60er des letzten Nebentupels ist ohne R₂(12)=60 hergeleitet. Kleine cuts mit 45/50 bleiben.

**Nicht ersetzt (genaues Hindernis).** Für die **allgemeine** Anfangsfolge SK §2.2, FA §6.2, P1 §5, P2R §2 und deren Folgefilter kommt die Punktdirektheit vor der Herleitung separater binärer Ausrichtung. Ihre Notwendigkeit im jeweiligen Beweis ist real, auch wenn sie in einer besseren Beweisarchitektur entbehrlich sein könnte. Ferner bleibt z.B. ST §5.3s scharfer Linienverlust im beweglichen Bild an f₁ gekoppelt. In diesen Lagen lässt die schwache 59 einen Schnitt mit zwei unabhängigen Pfaden auf derselben rechten Linie zu. Bloße Farbhüllendirektheit liefert hier keinen Widerspruch (§4). Zwar sind die schon enumerierten Endmodelle oft in den danach spezielleren binären oder direkt ausgerichteten Situationen; aus einem ausgeschlossenen Unterregister folgt aber kein Ausschluss der neu zuzulassenden früheren Punktmodelle.

Ich kann deshalb den gesamten m=13-Beweis **nicht** ohne 55/60 ausgeben. Die unmittelbare 55-Abhängigkeit an PV und die Sättigung an E13 sind beseitigt; die transitive Abhängigkeit über die allgemeine 60 und ihre C₁₂-/E₁₁-Eingänge ist noch vorhanden. Ein wirklich 60-freier Abschluss müsste zuerst genau den oben genannten Punktdirektheitsfall behandeln, anschließend nur die betroffenen e-/Punktmaskenfilter neu aufbauen. Es wäre nicht sinnvoll, dazu die gesamten späteren 26 Hebungen nochmals zu rechnen.

**Vermutet (gezielter Anschluss).** Die verbleibende Aufgabe lässt sich auf eine Strukturfrage statt den vollen C₁₂-Ausschluss zuschneiden: Kann ein 64er des Nichtmodulprofils g=0, θ≥1 zwei unabhängige reine Pfade über einer rechten Linie r besitzen, bevor H_v als binär ausgerichtet feststeht? Bei geteilten äußeren Punkten muss ℰ(r)=0; bei gleicher Richtung und verschiedenen Farben verbietet B^E-Direktheit die Kollision schon. Ein 59er-Quotient wäre dann notwendigerweise vorhanden und würde die vier H-Abbildungen erben. Ausschluss dieses speziell geerbten Quotienten (oder eine Punktmaske, die solche zwei Pfade toleriert) ist der präzise neue Auftrag. Die Aussage „jede 59er-Zerlegung fällt“ wäre stärker als nötig. S24 löst bereits seine vollständig binär ausgerichtete Unterfamilie. Damit hat man einen klaren Brückenkopf, jedoch noch keinen allgemeinen Invers-Schluss.

## 8. Reproduktion

**Nachgerechnet.** Das ZIP enthält die relevanten Programme und deren Eingangsdateien aus dem Repo samt drei kleinen Instrumentierungen:
- pvcheck.py: PV n=2 vollständig, Zahl der Y-Matrizen in der Relationslinksebene;
- localcheck.py: P2S letzter lokaler transverser Achtertest mit schwachen f₁/f₂ und unveränderten übrigen Filtern;
- audit.py: die numerische Differenzrechnung in den drei genannten Registern.

run.sh erstellt Ausgaben in einem temporären Verzeichnis und vergleicht alle drei Ausgaben byteweise mit ref/. Python-Importe werden auch bei PYTHONSAFEPATH explizit auf die benötigten Nachbardateien geführt. Voller Vergleichslauf mit PYTHONSAFEPATH=1: 13,31 Sekunden Wandzeit, Exitcode 0; alle drei Referenzausgaben stimmen byteweise. Python 3, Bash, C++17; keine Netzabfrage, kein Zufallsfilter. Die Kettenanalyse selbst und die Ersatzlemmata sind Prosa; die Rechnung ist die unabhängige endliche Kontrolle der dort ausdrücklich angegebenen Teilbedingungen.
