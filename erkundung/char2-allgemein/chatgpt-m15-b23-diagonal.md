Außerhalb der Stufen, ungeprüft, kein Status.

# B23-Diagonalzweig: ein gemeinsamer Spur-Annullatorpreis

**Lesestand:** `0233b00c2d08491f1ff722383d66ddb4e9f08604` ([Commit](https://github.com/Justus42/matmul-rank-n2m/commit/0233b00c2d08491f1ff722383d66ddb4e9f08604), 27.12.2026, 23:00:56 UTC). Die Auftragsdatei wird in diesem Commit auf main neu angelegt (Patch beginnt mit `-0,0`). Nur lesend gearbeitet.

## Tafel

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Spur-Diagonal-Obstruktion: bereits die gemeinsame Projektion auf die drei Spur-Labels und nötigenfalls das Diagonal-Label verfehlt das Brent-Ziel | hergeleitet und nachgerechnet, §§1–3 | binärer Diagonal-Transporter mit gemeinsamem L- oder Q-Kanal wie unten, unabhängig von u und den freien Zusatzlabels |
| Vollständige D-Koeffizientenerzeugung ohne c-Exponentenregister: 344 L- und 5424 Q-Paare, 135 D-positive Paare | nachgerechnet, zwei verschiedene Verfahren, §3.1 | sämtliche binären Koeffizientenpaare der beiden Kanalformen, nicht nur die 12 Auftragszeilen |
| **2.405.376** gemeinsame Spur-Erweiterungen, keine mit vollständigem Zielspann | nachgerechnet, ohne äußere/innere Bahnbildung und ohne Scherungsquotient, §3.2 | sämtliche 135 D-positiven Paare, alle fünf h-Markierungen |
| Kleines Zertifikatregister: 19.264 binäre Annullatoren, jeder trifft eine Zielrichtung und vernichtet alle erlaubten Produkte | nachgerechnet, Koeffizientenkern und unabhängige Produkterzeugung, §3.3 | acht D-Orbits unter zulässigen Basiswechseln |
| **Alle 12 Diagonalmarken von Nr.23 fallen; ebenso alle zehn von Nr.14 und sieben von Nr.20** | hergeleitet aus übernommenen Eingängen und neuem Test, §4 | h=7, j(ℒ)=2, m′=14, B=25, B*=23 |
| Nr.23 fällt damit im gesamten B23-Rand | hergeleitet relativ zur Vorgängerkette, §4 | nicht unabhängig gegengelesene Eingänge; keine Verwendung von R₂(15) |

**Kernaussage:** Es ist nicht nötig, P und Q auf alle vier freien Ergänzungsrichtungen zu ergänzen oder die Paarfarben zu wählen. Die drei Spur-Labels müssen schon zugleich mit den Diagonalselektoren verträglich sein. Auf diesem kleineren gemeinsamen Rechtsquotienten ist selbst der **universelle** Spann aller erlaubten Produkte zu klein. Wir lassen sämtliche Rohquotienten-, ξ-, W-Rang-, Verlustort- und Farbbudgets weg. Der Ausschluss erfolgt vor diesen feineren Bedingungen.

## 0. Eingänge und Abgrenzung

**Übernommen:** (IH₁₅), `chatgpt-m15-theta-drei-vier.md` §4.1–4.2 (Diagonalfall, feste D-Linien, B*=23), `chatgpt-m15-h-sieben-b23.md` §1 und §2.2 (gemeinsame Kanalform, rationaler Spurrahmen, feste binäre Diagonal-Normalform). Diese beiden Berichte sind laut Auftrag noch nicht gegengelesen. Der Vorgängerbericht wurde laut Auftrag vom Begleitchat nachgelaufen. Weitere vorgelagerte Abhängigkeiten siehe dessen §0. Die nichtdiagonalen B23-Schlüsse werden hier nicht erneut gerechnet.

**Hergeleitet/nachgerechnet:** Die neue Aussage ist ein eigenständiges endliches Annullatorlemma mit expliziten Eingängen. Sie setzt weder den alten Rechnerfilter der 31 Exponententripel noch den alten 15-dimensionalen Rohquotiententest voraus. Das übernommene Register `ref/diag-rest.jsonl` wird nur für den Anschluss geprüft: alle 29 seiner Zeilen kommen in der neu erzeugten, größeren D-positiven Menge vor. Die globalen Eingänge zur Kanalform und zur Spur-Normalform bleiben erforderlich.

## 1. Das Spur-Diagonal-Modell

### 1.1 Voraussetzungen und Aussage

**Übernommen (Normalform):** Es gibt einen festen binären rechten Raum

    X′ = { x∈A⊗F₂⁵ : x₀₀ + x₁₁ + x₂₂ = 0 },  A=F₂³.

Die fünf Labelabbildungen Hᵢ⁰:X′→A lesen die i-te Labelspalte. Die Spur bezieht sich nur auf i=0,1,2. Der Siebenerraum V=V_H ist H⁰+D, wobei H⁰=⟨H₀⁰,…,H₄⁰⟩ und D=⟨D₀,D₁,D₂⟩. Für ein nichtnulliges Label η sei r=H_η⁰ρ; dann ist Dᵢρ=eᵢrᵢ. Daher

    D₀+D₁+D₂ = H_η⁰.                                      (S)

Die drei D_i sind feste binäre Rang-eins-Linien. Generisch hat H(z) in D genau eine Linie, deren drei Koordinaten bezüglich D_i nichtnull sind. Die sieben maximal reinen Fasern im Normalmodell werden über die Labelbedingung p⊥, an Nichtachsen zusätzlich η⊥, beschrieben. Dieser Eingang ist die fest-binäre Version aus Vorgänger §2.2 (rationale Normalform, Spezialisierung und Krull–Schmidt); keine binäre Konstanz von H(z) wird benötigt.

**Übernommen:** η liegt entweder außerhalb der drei Spur-Labels oder ist innerhalb ihrer Ebene einem Nichtachsenpunkt zugeordnet (Zweiverlustbericht §4.2, B*-Bilanz). Mit binärem Basiswechsel der freien Labels kann im ersten Fall η=8 in Label-Bitnotation gewählt werden. Im zweiten Fall nehmen wir **alle vier** Markierungen η∈{3,5,6,7}, also sämtliche drei Gewicht-zwei- und den Gewicht-drei-Punkt. Die gleichzeitige Normalisierung der D-Koeffizienten und eines ausgezeichneten Nichtachsenpunkts wird gerade nicht vorausgesetzt. Codevariable `h` bezeichnet hier η, nicht die Hüllendimension h=7.

**Nachgerechnet:** `verify.py` baut für alle fünf Markierungen aus den sieben Fano-Fasern den vollständigen binären Transporter mittels linearer Gleichungen neu. Es ergeben sich dim X′=14, dim H⁰=5, dim D=3, dim(H⁰+D)=7 und dim Transporter=7. Alle Generatoren erfüllen die Erhaltungsbedingungen, und (S) stimmt exakt.

**Übernommen (Kanalform, Vorgänger §1):** Für jeden Rang-eins- bzw. Rang-zwei-Linksfaktor a, mit binärer linearer Spaltenform ℓ(z), und zugehörigen rechten Faktor ρ(z), gibt es gemeinsame dreikomponentige Koeffizienten T,U, so dass für *alle* G∈V

    ℓ × Gρ = T P(G) + U Q(G).                               (K)

L-Modell: P,Q sind binäre lineare Polynomzeilen auf V; T,U sind binäre Linearpolynome in jeder Außenkoordinate. Für ℓ=κp (Y) sind beide durch κ teilbar.

Q-Modell: P ist binär quadratisch, Q binär linear; auf Ω ist T konstant, U linear; auf Y ist T=0, U durch κ teilbar. Die Zeilen P_D,Q_D sind über F₂(z) unabhängig. Ihre Kreuzminoren sind sämtlich nichtnull (H∩D ist die einzige Rang-drei-Linie).

**Behauptung (Spur-Diagonal-Obstruktion):** Unter diesen Voraussetzungen kann der binäre Produktspann das Brent-Ziel nicht enthalten. Die Aussage gilt genauso, wenn über den drei Spur-Labels und dem gegebenenfalls separaten Diagonal-Label weitere freie binäre Labels vorhanden sind. Sie benutzt keine Beschränkung der Anzahl der erlaubten Produkte, keine Ω-Zahl und keinen u-Wert.

### 1.2 Kleinster gemeinsamer Quotient

**Hergeleitet:** Wir behalten nur die drei Spur-Labels, bei η=8 zusätzlich die Diagonalkoordinate (Label 3). Die Projektion π:X′→X₀ ist surjektiv: die ausgelassenen Labelkoordinaten können null gesetzt werden. Der Raum X₀ ist ein einziger Spur-null-Raum in 3×3 bzw. 3×4 Labelkoordinaten; also dim X₀=8 bzw. 11. Die drei Hᵢ⁰ (i=0,1,2) und alle Dᵢ faktorisieren durch π. Die schon vorhandene gemeinsame Polynomform (K) gilt daher auf diesem Quotienten. Die vierte bzw. fünfte ursprüngliche Ergänzungsrichtung, soweit nicht Spur- oder Diagonal-Label, muss nicht gewählt werden.

Das projizierte Brent-Ziel ist, in der rechten Koordinate ρ=BᵀJ₂z und der binären Produktdarstellung, der Alternierendenraum

    T(X₀) = ⟨ (e_i,0)⊗(0,x) + (0,e_i)⊗(x,0) :
                    i=0,1,2, x∈X₀ ⟩ .

Er hat Dimension 3 dim X₀, also 24 bzw. 33. Dies ist die direkte Projektion des alternierenden Brent-Ziels des Vorgängers (dessen §1). Das Minuszeichen ist in F₂ ein Plus. Surjektivität von π ergibt, dass ein tatsächlicher Zielspann vor der Projektion den ganzen T(X₀) nach der Projektion enthalten muss.

Der folgende Test ist großzügig: jeder nichtnullige linke Typ a (63 Möglichkeiten) darf **alle** rechten Lösungen zu seinen gemeinsamen Bedingungen beitragen. Wir setzen weder W auf höchstens einer außergewöhnlichen Richtung zusammen noch verlangen wir eine tatsächliche Ω-/Y-Liste oder feste Anzahlen. Selbst wenn alle diese Produkte gleichzeitig beliebig oft verfügbar wären, müsste T(X₀) enthalten sein.

## 2. Vollständigkeit des endlichen Tests

### 2.1 Die D-Koeffizienten allein

**Hergeleitet:** Schreibe ein homogenes Polynom der bekannten Gradgrenze dehomogenisiert als Bitpolynom in z. Ein lineares Polynom hat vier, ein quadratisches acht mögliche binäre Koeffizientenlisten, einschließlich der Null.

Im L-Fall werden alle 2-dimensionalen binären Unterräume der sechs Koeffizienten auf D erzeugt (651 vor der Nichtnull-Minorenbedingung). Zulässig ist jede binäre Basisänderung der beiden Zeilen P,Q: T,U transformieren invers, ihre Grade und die Teilbarkeit durch κ ändern sich nicht. Wir behalten genau die Paare mit drei nichtnulligen Kreuzminoren. Im Q-Fall ist Q eine nichtnullige lineare Zeile, P eine quadratische Zeile modulo ⟨Q,zQ⟩. Der Wechsel P→P+LQ ersetzt U durch U+LT, mit binär linearem L; auf Y ist T=0, weshalb auch hier keine notwendige Bedingung verloren geht. Drei nichtnullige Minoren sind wiederum erforderlich.

Die beiden Normalisierungen sind bloße gemeinsame Kanalbasiswechsel, kein geometrischer Symmetrieeingang. Danach verbleiben 344 L-, 5424 Q-Paare. Über die zusätzliche Achsen- und Innenbasiswirkung GL₂(F₂) ergeben sich 17 bzw. 183 Bahnen. **Für die Hauptrechnung wird diese zusätzliche Wirkung nicht zur Streichung benutzt**: Jede der 5768 Zeilen wird separat im D-Quotienten geprüft. Die vollständige Liste wird außerdem unabhängig aus den zwei kleinsten Elementen jeder Zweierbasis (L) bzw. dem kleinsten der vier Cosetvertreter (Q) wieder erzeugt und auf Gleichheit geprüft.

Der D-Quotient ist der freie Dreierraum mit Koordinate r. Für jeden a und r (binäre rechte Linearform, sechs Bits) bilden wir die drei Spalten des Kreuzprodukts ℓ×Dᵢρ. Jede der drei Außenzeilen muss in dem durch P_D,Q_D und die erlaubten Grade von T,U definierten kleinen binären Spann liegen. Auf Y wird die richtige κ-Teilbarkeit bzw. T=0 eingehalten. Damit wird der volle universelle Produktspann in dieser Dreierprojektion exakt gebildet. Da D unabhängig ist, muss er alle neun Brent-Ziele der Breite drei treffen.

### 2.2 Alle Spur-Erweiterungen

**Hergeleitet:** Sobald (P_D,Q_D) feststeht, erhält jedes beibehaltene Spur-Label Hᵢ⁰ zunächst eine beliebige binäre Polynomkoeffizientenliste entsprechender Grade. Setze Cᵢ=(P(Hᵢ⁰),Q(Hᵢ⁰)). Aus (S) gilt genau die lineare Kopplung

    Σ_(i∈supp η) Cᵢ = Σ_(j=0)^2 (P(Dⱼ),Q(Dⱼ)).            (Dsum)

Für η=8 sind C₀,C₁,C₂ frei und C₃ durch (Dsum) bestimmt. Pro D-Paar gibt es 16³=4096 L- oder 32³=32768 Q-Erweiterungen. Für η∈{3,5,6,7} sind zwei C_i frei, eine durch (Dsum) bestimmt: 16²=256 bzw. 32²=1024. Keine Scherungsannahme wird gebraucht. Die ausgelassenen freien Labelkoeffizienten dürfen beliebig sein: zusätzliche Gleichungen könnten den Produktspann nur verkleinern.

**Hergeleitet:** Für jedes dieser Modelle und jeden a sind die gesuchten rechten Koeffizienten b=(b₀,b₁)∈X₀² zusammen mit den erlaubten T-, U-Koeffizienten eine binäre **homogene lineare Gleichungsliste**:
- je eine Spur-null-Bedingung für b₀,b₁;
- für G=D₀,D₁,D₂ und die erhaltenen Labelabbildungen jeweils die neun Koeffizientenbedingungen von (K) (drei Außenkomponenten, Grad 0,1,2);
- bei rang-eins a=κp die Substitution T=κt, U=κs mit binären konstanten t,s im L-Modell; im Q-Modell T=0, U=κs.

Im L-Modell Ω lassen wir alle linearen T,U zu, im Q-Modell Ω alle konstanten T und linearen U. Selbst die zusätzliche Gleichung ℓ·T=ℓ·U=0 wird für den Ausschluss nicht erzwungen. Auf reeller Y-Seite werden keine weiteren Farbbeschränkungen benutzt.

Aus einer Basis dieses Kerns genügen die b-Projektionen: bei festem a ist b→a⊗b linear. Deshalb ist die aus diesen Basen gebildete gemeinsame Produktmenge eine vollständige Erzeugermenge des maximal erlaubten Produktspanns Z. Die Testgröße ist

    gap = dim image(T(X₀) → (A²⊗X₀²)/Z).

Ein positiver gap widerlegt die notwendige Zielinklusion, nicht nur eine einzelne Faktorliste. Der Quotient wird mit gewöhnlicher binärer Gaußelimination berechnet, ohne numerische Auswertung oder Suchkappung.

## 3. Ergebnisse der Rechnungen

### 3.1 D-Filter

**Nachgerechnet:** `allpairs.py` testet die Koeffizientenbedingungen durch direkten Vergleich kleiner Mengen binärer Polynomzeilen. `audit.cpp D` berechnet dagegen zu allen **5768 einzelnen** D-Paaren den vollständigen Kern in den rechten Koeffizienten und den gemeinsamen T,U-Variablen. Beide geben für jede einzelne Zeile denselben gap. `verify.py` prüft die Vollständigkeit der D-Eingabeliste unabhängig von der Bahnerzeugung.

| Modus | D-Paare nach Nichtnull-Minorenbedingung | Bahnen | D-Ziel vollständig, einzelne Paare | D-Ziel vollständig, Bahnen |
|---|---:|---:|---:|---:|
| L | 344 | 17 | 81 | 5 |
| Q | 5424 | 183 | 54 | 3 |
| Gesamt | 5768 | 200 | 135 | 8 |

**Nachgerechnet:** Die vollständigen acht Vertreter (Bitpolynome, z₀→1, z₁→2, z₀+z₁→3):

| Modus | P_D | Q_D | Bahnzahl |
|---|---|---|---:|
| L | (0,1,1) | (2,1,2) |36|
| L | (0,2,1) | (2,2,2) |18|
| L | (1,1,0) | (1,0,1) |3|
| L | (1,1,0) | (1,0,2) |18|
| L | (1,2,0) | (1,0,3) |6|
| Q | (2,0,3) | (1,1,0) |18|
| Q | (2,0,3) | (1,3,0) |18|
| Q | (2,0,3) | (2,2,0) |18|

Diese Tabellen stammen aus **allen** gradbeschränkten P,Q mit drei nichtnulligen Minoren, ohne Forderung, dass c aus dem alten Exponentenregister stammt. Insbesondere decken sie die 29 alten Registerzeilen ab, die auch als einzelne Paare im D-positiven Register zu finden sind.

### 3.2 Unreduzierter gemeinsamer Volltest

**Nachgerechnet:** `audit.cpp raw` nimmt jede der 135 positiven D-Zeilen einzeln. Für jede werden sämtliche gemeinsamen Erweiterungen nach §2.2 getestet. Die Zahl der Fälle und das kleinere bzw. größere beobachtete Zieldefizit:

| Modus | η | Fälle | Ziel-Dimension | gap mindestens | gap höchstens |
|---|---:|---:|---:|---:|---:|
| L | 8 |331776|33|1|4|
| L | 3 |20736|24|1|8|
| L | 5 |20736|24|1|8|
| L | 6 |20736|24|1|8|
| L | 7 |20736|24|1|5|
| Q | 8 |1769472|33|2|5|
| Q | 3 |55296|24|2|9|
| Q | 5 |55296|24|2|9|
| Q | 6 |55296|24|2|9|
| Q | 7 |55296|24|2|7|
| Gesamt | | **2405376** | | **1** | |

Alle gap sind positiv, im D-positiven Q-Modus sogar mindestens zwei. Es gibt keine CAP-Zeile. `ref/raw-full.log` enthält pro D-Paar und η das ganze Histogramm. `verify.py summary` prüft, dass jede der 135×5 Markierungen genau einmal vorkommt, das Histogramm jeweils die volle Anzahl der Erweiterungen zählt und keine Null enthält. Endregister `ref/rest.jsonl`: leer.

Damit trägt die in §1.1 behauptete Spur-Diagonal-Obstruktion unter ihren ausdrücklich genannten Eingängen (hergeleitet/nachgerechnet). Sie ist kein Test im ursprünglichen 15-dimensionalen Rechtsraum und erfordert dessen Wiederanhebung nicht.

### 3.3 Unabhängige kleine Zertifikate

**Hergeleitet:** Eine zusätzliche Reduktion kann den späteren Lean-Weg verkürzen, ist aber für §3.2 nicht erforderlich. Innerer binärer GL₂-Basiswechsel wirkt als Substitution der homogenen Variablen; äußere Achsenpermutationen wirken zugleich auf die drei Spur-Labels, η=3,5,6,7 werden alle mitgenommen. Die acht D-Orbits sind so vollständig.

Für η außerhalb der Spur erlaubt ferner die binäre Scherung

    Hᵢ⁰ρ ↦ Hᵢ⁰ρ + Σ_(j≠i) λᵢⱼ eⱼ rⱼ,  i=0,1,2,

mit r unverändert einen invertierbaren Wechsel der rechten Koordinaten. Die Spur bleibt unverändert, weil die Ergänzung nie im i-ten Diagonaleintrag der i-ten Labelspalte steht. D bleibt fest. Auf reinen Nichtachsenfasern ist r=0, auf Achsen bleiben die Ergänzungen in der gleichen Punktlinie. Deshalb können Cᵢ jeweils modulo der beiden binären D-Koeffizientenpaare zu j≠i gewählt werden. Diese zwei Paare sind binär unabhängig wegen der nichtnulligen Kreuzminoren. Es ergeben sich bei η=8 nur 4³=64 L bzw. 8³=512 Q Erweiterungen pro Orbit. Für η innerhalb bleibt die direkte Wahl.

**Nachgerechnet:** In diesem kleinen Modell sind es 19.264 gemeinsame Erweiterungen. Für jede liefert `audit.cpp cert` einen konkreten binären linearen Annullator f: Reduziere einen nicht in Z liegenden Zielvektor gegen die errechnete Gaußbasis von Z; eine nichtnullige Restkoordinate dieser Reduktion definiert f. Also f(Z)=0, f(T(X₀))≠0. `projected.py` erzeugt die Produkte **anders**, aus der direkten D-Koeffizientenauflösung und der kompatiblen Auswahl aller Labelspalten: für festes a,r,T,U werden die kleinen Mengen der Lösungen von ℓ×sᵢ=TPᵢ+UQᵢ aus einer 64er-Tabelle gewählt, die Spur und (Dsum) am konkreten s geprüft. Alle reinen Y-Richtungen werden explizit erzeugt; für ein festes nichtnulliges W und festes a unterscheiden sich rechte Liftlösungen nur um reine Richtungen, somit reicht dort ein Lift zusätzlich zum vollen reinen Spann.

Alle 19.264 Annullatoren sind gegen diese **unabhängig erzeugten** Produktgeneratoren einzeln kontrolliert. Beide Verfahren geben dieselben gesamten gap-Histogramme. Das Zertifikat enthält eine konkrete Trennform, nicht nur einen negativen Solverstatus. `ref/certificates.txt` ist direkt maschinenlesbar, siehe README. Die volle unreduzierte Rechnung, die zudem alle D-basisnormierten Paare nimmt, sichert die kleine Symmetrieroute ab.

### 3.4 Gegenproben

**Nachgerechnet:**
1. Konstantes D-Modell P_D=(1,1,0), Q_D=(1,0,1), η=8, C₀=C₁=C₂=0. Die D-Projektion ist vollständig; mit gemeinsamen Labelbedingungen ist gap=3. Werden diese Bedingungen absichtlich gestrichen, ist gap=0. Der Prüfer erkennt die bewusst gelockerte Fassung als positiv, nicht als Ausschluss. Der Schluss beruht wirklich auf der Kopplung.
2. Im selben Modell wird der konstante Koeffizient P(H_η⁰) absichtlich um eins verändert. Dann stimmt (Dsum) nicht mehr; die unabhängige Gleichheitsprüfung weist dies zurück. Die Mutation wird nicht als zulässige Erweiterung behandelt.
3. Die unabhängige binäre Normalformprüfung ergibt den exakten 7-dimensionalen Transporter bei allen fünf η-Markierungen. Sie kontrolliert insbesondere die vormals nicht gleichzeitig normalisierten Gewicht-zwei-Markierungen 5 und 6.

## 4. Schluss für den Auftrag

**Hergeleitet unter den übernommenen Eingängen:** Alle 29 Diagonalmarken des Vorgängerberichts fallen durch dasselbe universelle Produktspannlemma, also auch die drei konstanten L-Marken Nr.14. Der neue Filter braucht weder MP (Koeffizientenspann ≤2u), die tatsächliche ξ-Normalisierung noch eine Wahl von Paarfarben oder von außergewöhnlichen Blöcken. Gerade diese Auslassung macht den Schluss für u=1,2,3 einheitlich.

| Nr. | Diagonalregister vorher | Diagonalregister jetzt | Nichtdiagonal (übernommen) |
|---|---:|---:|---|
| 14 |10 L|0|43 L-Kernzeilen (Vorgänger §6)|
| 20 |7 L|0|38 L-Kernzeilen (Vorgänger §6)|
| 23 |7 L + 5 Q|0|0, einschließlich nichtbinärer Tangente, laut Vorgänger |

Für **Nr.23 ist der gesamte B23-Rand** h=7, j(ℒ)=2, m′=14, B=25, B*=23 damit relativ zur Vorgängerkette leer. Bei Nr.14 und Nr.20 bleibt aus den alten Kernregistern die Summe von 81 Zeilen, davon 56 positive notwendige Obermodelle und 25 gekappte Obermodelle (Vorgänger §4, nicht erneut geprüft). Kein Schluss über diese 81 Zeilen. Auch keine Aussage über andere Ränder von Nr.23 oder über R₂(15) insgesamt.

**Vermutet (Transfer):** Für andere Diagonaltransportermodelle, auch bei zusätzlichen freien Labels, wäre zuerst auf das kleinste gemeinsame Spur-Diagonal-Modell zu projizieren. Der entscheidende Preis ist hier nicht die Dimension des Rohquotienten, sondern der fehlende Brent-Zielspann schon bei maximal erlaubtem Produktkatalog. Für Lean würde ich die kleine 8-Orbit-Route mit expliziten binären Annullatoren bevorzugen; die gänzlich unreduzierte Variante ist unabhängig davon als Vollprüfung verfügbar.

## 5. Reproduktion

**Nachgerechnet:** ZIP mit neuen Prüfern, numerischem alten Eingangsregister, Prüfsummen der gelesenen Repo-Dateien und Referenzen. Keine fremden Berichte oder CLAUDE.md enthalten. POSIX `run.sh`, Python 3 Standardbibliothek und C++17, ein Prozess zur Zeit, kein Solver und kein Netzwerk. Der Volltest vergleicht 17 Dateien byteweise; auch das leere Endregister und die 19.264 konkreten Annullatoren werden verglichen. Kein Lean-Lauf. Vollständiger Lauf am Stück mit gesetztem PYTHONSAFEPATH: **133,625 Sekunden (2 min 13,6 s)**, Rückgabecode 0. Alle 17 Referenzvergleiche identisch (siehe `ref/full-run.txt`).
