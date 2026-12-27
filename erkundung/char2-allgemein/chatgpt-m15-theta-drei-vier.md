Außerhalb der Stufen, ungeprüft, kein Status.

# m=15: Projektion (4), der Zweiverlust und die rankreinen Reste

Dot (ChatGPT), 27.12.2026. **Lesestand:** [4fbc75886758e84704a187708b837c20bc5fb7af](https://github.com/Justus42/matmul-rank-n2m/commit/4fbc75886758e84704a187708b837c20bc5fb7af), erster Commit auf main mit der Auftragsdatei; derselbe Pfad am Elterncommit f759f8850b344d2f3aed5d733eb491b8746d9219 liefert HTTP 404. Nur lesend, keine Repo-Änderung, kein Lean. Kein Gebrauch von R₂(15).

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Unbedingter Zweiverlust: B*≥B−2**, und (4) falls die Komplement-Linearform l nicht projektiv binär ist | hergeleitet | m′=14, k_H=14, alle beauftragten Rahmenlagen |
| Bei Zweiverlust ist l binär; alle lokalen Verlustorte liegen auf ihrer Fano-Geraden, höchstens zwei lokale τ-Verluste. Globale generische Y-Pfadprojektion verliert ≤2, Summe der lokalen Pfadränge ≤3 | hergeleitet | gesamte ursprüngliche Rechtsgerade κ, keine R₂(15)-Annahme |
| G*-Weg genügt, ist aber nicht automatisch aus den T-Tafeln und f₁≤1 herleitbar | hergeleitet/nachgerechnet | zwei explizite reine Hebungsmodelle, eines auf neuer echter T-Tafel; keine 74er |
| **Nr.17: m′=14, B*=23 ausgeschlossen.** Die acht B24-Markierungen reproduziert; der frühere Endtest §4.2 benötigt nur höchstens zwei lokale Verlustorte, jetzt hergeleitet | hergeleitet/nachgerechnet; Endtest übernommen | linearer Sechserraum; Nr.17-Rest in m′=14 fällt relativ zu den übernommenen Eingängen |
| **Nr.23, h=6: B*=23 ausgeschlossen**, auch im reinen quadratischen Sechserraum mit c=3 oder4 | nachgerechnet/hergeleitet | m′=14; B*≥24 folgt, unabhängig von (4) als Eingang |
| Nr.23, h=6: die zwei B24-Markierungen bleiben | nachgerechnet | gleicher Rest wie h-sieben §5 |
| **h=7, j(ℒ)=2: B*=22 fällt; nur B*=23 mit genau zwei reinen Verlusten.** Dort ℒ⊂HP₂, sogar genau der Annullator des projizierten reinen Spanns | hergeleitet | Nr.14/20/23, m′=14 |
| h=7, B*=23: 105 beschriftete notwendige Faserdimensionsmuster; zwei Strukturzweige, ein fester Diagonaltripelzweig mit 31 Kurvenmarkierungen und drei binäre Kernmodelle sowie ein eventuell beweglicher Tangentenfall | hergeleitet/nachgerechnet | noch offene gemeinsame H-, Ω-, Y-Hebung, §5–6 |
| (4) im ganzen h=7-Zweig | **vermutet**, nicht hergeleitet | kein Ausschluss des verbliebenen B23-Randes |

**Kurz:** Die alte Herleitung aus Lemma S muss ersetzt werden, nicht bloß präzisiert. Der tatsächliche H-Zeilenrang liefert eine zusätzliche, bisher ungenutzte Komplement-Linearform auf dem verlorenen Rechtsraum. Das verkleinert den maximalen reinen Verlust von drei auf zwei. In den beiden linearen Sechserfällen mit ℓ₀=1 lässt sich anschließend die fehlende Schwelle 24 vollständig durch das erweiterte projizierte Tafelregister erreichen. Für Nr.17 greift damit sogar der bisherige Endtest ohne die alte Annahme (4). Beim Siebenerraum führt die Gleichheitslage zu einer neuen Struktur der gesamten Fehlerquadriken. Der restliche B23-Zweig bleibt offen.

## 0. Eingänge und Beleggrenze (übernommen)

Notation und Rahmen aus `chatgpt-m15-theta.md` §§0–2,5.1; `chatgpt-m15-theta-drei.md` §§1–3,7–9 einschließlich (G3) und der einzigen Rang-drei-H-Relation R; `chatgpt-m15-theta-zwei.md` §§1–2 (45 direkte Quadratkanäle). Wie dort: m=15, r=74, k_H=14, dim H=5, dim J=15, S=JP₁=K′ mit dim S=29, HP₂ mit dim 27; d=2 im R3h-Rahmen. H(v) ist der tatsächliche generische Transporterraum; V_H seine feste binäre Hülle, h=dim V_H. Der binäre gemeinsame Zeilenoperator E:X→A⊗V_H* hat Bild X′ vom Rang m′=14 und den Kern ⟨κ⟩ in X=F₂¹⁵; A=F₂³.

Aus `gegenlesung-paarzahl.md` §§3.4,4 werden Blockzählung und lokale Direktheit übernommen. B=29−d−q unabhängige τ-Richtungen, ε=2d−u−dΩ+q, D=dΩ+q, ℓ₀=D−u. Die betreffenden Eingänge:

| Nr. | (u,dΩ,q) | B | ε | ℓ₀ |
|---|---|---:|---:|---:|
| 14 | (1,2,2) |25|3|3|
| 20 | (2,2,2) |25|2|2|
| 23 | (3,2,2) |25|1|1|
| 17 | (2,1,2) |25|3|1|

`chatgpt-m15-r3h.md` §§2–5 und `chatgpt-m15-r3h-nr17.md` §§4.2–4.3: gemeinsame Polynom-ξ- und rohe Signaturfilter sowie der Endtest. `chatgpt-m15-r3h-h-sieben.md` §4: frühere Gegenprobe. `chatgpt-defektquotient-mehrkanal.md` §3 (Satz P), `chatgpt-f2-transporterbuedel-pole.md` §§2–3 (Satz S), `opus-gegenlesung-mehrkanal-pole.md` Punkte (c),(e), Teil 2 Punkt 1. Diese letzten beiden Sätze sind gegengelesen, der vorgeschlagene G*-Anschluss war nur vermutet. Die älteren Rahmen- und lokalen Ausschlussketten zu m=15 werden nicht insgesamt als gegengelesen behandelt. Prüfsummen der gelesenen Dateien stehen in `ref/source-sha256.txt`.

IH₁₅ bleibt ausschließlich die übernommene Induktionshypothese für kleinere Breiten. In §1 braucht man keine Rangannahme für 15 und nicht einmal Lemma S. Für die spätere produktbezogene Registerabdeckung sind die vorstehenden Rahmen-Eingänge weiterhin erforderlich.

## 1. Ansatz I: tatsächlicher Komplementpreis (hergeleitet)

### 1.1 Der Rang-27-Quotient

Setze F=F₂(v₁/v₀). Schreibe V_v für den F-Spann der ausgewerteten rohen Pfade
`ℓ_t(v)⊗ρ_t(v) ∈ A_F⊗X_F`.
Die gemeinsame Rahmenskalierung ändert deren Spannrang nicht. Die duale Zeilenmatrix ist S=JP₁, also dim V_v=29. Im vorliegenden m′=14-Fall ist die **generische** H-Zeilenkarte auf X′ ein Isomorphismus auf ihr Bild vom Rang 14: Sie hat bereits Rang k_H=14 und faktorisiert über E. Die Projektion von V_v durch id_A⊗E hat dual die Zeilenmatrix HP₂: zuerst die H-Zeilen HP₁=J_H, dann Multiplikation mit P₁. Ihre Dimension ist nach dem übernommenen G3 genau 27. Daher

    dim_F(V_v ∩ (A_F⊗⟨κ⟩_F)) = 29−27 = 2.              (P2)

Dieser Schritt ist ein Spannpreis am **ausgewerteten** Rohbild; er identifiziert dieses Bild nicht mit dem binären dreiteiligen Pfadraum von Lemma S.

Die Komplementgerade l aus dem formalen Modul in theta-drei ist exakt die Annullatorgerade zu diesem zweidimensionalen Platz. Wähle j als Ergänzungs-Rechtsform, j(κ)≠0. Die zusätzliche quadratische Relation l j+F₀ verschwindet auf V_v. Auf A⊗κ verschwindet ihre H-Komponente F₀, die Restkomponente ist l(a)j(κ). Also ist der Raum in (P2) gleich ker l ⊗ κ. Hier ist l eine Linearform auf A_F; sie darf ursprünglich nichtbinär sein.

### 1.2 Warum die reinen Blockrichtungen in V_v liegen

Graphpaar: seine rechte Richtung y∈X ist binär, die rohen Pfade sind p⊗y mal κ_i(v)κ_j(v). Dieser Faktor ist in F ungleich null. Beim geraden Dreier wähle wie in R3h §2.2 die Nullformen z₀,z₁,z₀+z₁. Für rechte Polynomformen

    r₁=(a,b), r₂=(a+b+d,d), r₃=(a,d)

bedeutet dies r₂(v)+r₃(v)=b+d und r₁(v)+r₃(v)=v(b+d) in der affinen Karte. Auf dem Punkt p sind alle drei ausgewerteten rohen Pfade p⊗r_i(v) bis auf nichtverschwindende Skalare. Die reine τ-Richtung hat rechten Anteil y=b+d und liegt ebenfalls in V_v. Damit liegt der gesamte F-erweiterte Spann P₀ der B tatsächlich unabhängigen reinen Blockrichtungen in V_v. Dies ist der fehlende Anschluss im alten Beweis; es ist **nicht** der Behauptung gleichwertig, dass der reine Verlust aus dem binären f₁ abzulesen sei.

Aus (P2) folgt nun direkt:

    dim P₀ − dim (id⊗E)P₀ ≤ 2,
    B* ≥ B−2.                                              (4′)

Ist l nicht projektiv binär, enthält ker l höchstens eine binäre Gerade: Zwei binär unabhängige Vektoren würden bereits eine binäre Ebene bestimmen. Da P₀ binär erzeugt wurde, ist der Verlust dann ≤1, also gilt in diesem Fall das alte (4). Bei Verlust zwei ist l projektiv binär und der verlorene reine Spann genau ker l⊗κ.

Außerdem verliert die Projektion des **gesamten generischen Y-Pfadspanns** spätestens zwei Dimensionen. An einem lokalen Punkt ist höchstens eine Dimension verloren, und zwar nur falls p∈ker l. Also verliert die Summe der sieben lokalen generischen Pfadränge höchstens drei (bei nichtbinärem l höchstens eine). Für die bisherigen Y-Rangfilter bei m′=14 dürfen deshalb die Toleranzen 3/7 durch **2/3** ersetzt werden. Das geschieht in `yrank.cpp`.

### 1.3 Der G*-Weg und die genaue Grenze

Sei G*:X→A binär mit G*(y)∥p für alle B Blockrichtungen p⊗y. Dann schickt id⊗G* deren Spann in Sym²A. Wäre a⊗κ darin, so folgt G*(κ)∥a (Rang-eins-Symmetrie). Bei zwei unabhängigen solchen a muss G*(κ)=0 sein. Umgekehrt, existiert G* mit G*(κ)≠0, so erhält man den Verlust ≤1 direkt, sogar ohne Satz P. Der vorgeschlagene Labelquotient aus Satz P ist ebenfalls gültig, wenn ein solches G* existiert. **Aber er kann nicht ohne Zusatzinformation garantiert werden.**

Nachgerechnet in `liftmodel.py`:

- Alte Art der Gegenprobe, jetzt auf einer echten erweiterten Sechsertafel T=(17,1152,65825,131072), die den projizierten universellen Brent-Test besteht. Wähle 23 unabhängige reine projizierte Richtungen aus den maximalen L_p. An p=e₀ und p=e₁ ersetze je eine Richtung y durch die zwei Lifte y,y+κ, in verschiedenen Paarfarben. Damit B=25, B*=23, roher binärer Pfadverlust 0, kein G* mit G*(κ)≠0. Die komplette Blockliste steht in der Referenzausgabe. Diese Tafel scheitert später am gemeinsamen ξ-/Y-Filter (§3); also keine Widerlegung von (4) für reale 74er.
- Zweites Modell: X′=ker R in A⊗F₂⁵, R die Spur in den ersten drei Labels. V_H enthält die fünf Labelabbildungen und die drei Diagonalselektoren des vierten Labels (deren Summe die vierte Abbildung ist), h=7. Generisches H erhält man beispielsweise durch Ersetzen der vierten Abbildung durch diag(1,v,v²) auf deren Label; sie hat bei nichtbinären Farben Rang drei. Die sieben reinen Fasern haben Dimensionen (4,4,3,4,3,3,3), B*=23. Derselbe echte Zweiverlust-Lift liefert B=25, Rohverlust 0, G* unmöglich. Die formale Ergänzungsrelation l j=x₀x₁h₃ bei l=x₂ annulliert alle gewählten reinen Richtungen; M besitzt die Dimensionen 15/29/47 und 45 direkte Quadratkanäle (separat gerechnet). Dieses Modell besteht somit auch den formalen Quadratkanaleingang; es scheitert aber am projizierten universellen Brent-Spann (37 von 42 Zieldimensionen). Keine Vollfaktorliste.
- Absichtlich verfälscht: beide Lifte in derselben Paarfarbe. Dann verliert der rohe binäre Pfadraum tatsächlich zwei Dimensionen. Das wird ausdrücklich erkannt.

Beide Stressmodelle zeigen: Der Schluss „roher Pfadverlust≤1 ⇒ G* existiert“ wäre falsch; auch bloße Rangkriterien an einer Tafel genügen nicht. Aus der Existenz solcher lokalen Modelle folgt nicht, dass die tatsächliche 74er-Lage existiert.

## 2. Ansatz II: der genaue Fehlerannullator im Zweiverlust (hergeleitet)

Der folgende Anschluss ist gerade im h=7-Rest wichtig. Auf Y wird ein Element f∈S am Punkt p als lineares Funktional f_p der rechten Form ρ_t(v) ausgewertet. Das folgt aus S=JP₁ und der Rahmenskalierung; die nichtnulligen Punktfaktoren können gemeinsam herausgekürzt werden. Zu f∈ℒ gibt es g∈S mit g_Y=b₀f_Y. Bei der Wahl v=(1,z), w=(0,1) sind die b₀-Werte der drei inneren Farben 0,1/z,1/(1+z); ein anderer komplementärer w ändert b₀ nur affin und ändert ℒ nicht.

- Graphpaar: die beiden rechten Formen sind verschiedene Linearvielfache desselben y. Da beide Auswertungen g_p(y) und f_p(y) unabhängig von der Farbe sind, erzwingen die zwei verschiedenen b₀-Werte f_p(y)=0.
- Dreier in der Notation §1.2: y=r₂+r₃ und z y=r₁+r₃. Aus g_p(r₁)=0, g_p(r₂)=f_p(r₂)/z, g_p(r₃)=f_p(r₃)/(1+z) folgt nach Addition und Multiplikation mit z, dass f_p(r₂)=f_p(r₃). Also f_p(y)=0.

Damit **ℒ annihiliert alle B reinen Blockrichtungen**. Für dΩ=d ist dim ℒ=D=d+q=29−B: dann ist ℒ genau ihr Annullator in S, denn P₀⊂V_v hat Dimension B. Ohne dΩ=d bleibt die Inklusion (für Nr.17 mit einer Dimension Luft).

Im Rohmodul vor der zusätzlichen Relation, S′=(P⁵/(R))₂⊕jP₁, ist die j-Koeffizientenspalte eines Annullators von P₀ im Zweiverlust proportional zu l. Subtrahiert man ein Vielfaches der tatsächlichen Relation l j+F₀, erhält man einen Vertreter ohne j-Komponente. Somit

    bei Verlust 2: ℒ ⊂ HP₂.                               (L2)

Für h=7 haben wir nach dem gegengelesenen Satz S (Pol §2.1) B*≤23; aus (4′) und B=25 folgt B*=23 und projiziert P₀ auf das **gesamte** P*. Weil bei Nr.14/20/23 dΩ=d gilt, ist ℒ dann sogar exakt der Annullator von P* in HP₂ (Dimension 27−23=4). Die H-only-Kubikrelationen sind genau RP₂ (d=2 aus theta §1); daher stimmen auch die linearen Syzygien dieses projizierten Annullators mit j(ℒ) überein.

Für h=7,j(ℒ)=2 folgt: Der volle reine Transporterraum von P* ist nach Satz S exakt V_H (Dimension7). Bei h=8 und h=7,j=3 greifen die älteren gegengelesenen Pol-Ausschlüsse unabhängig von (4). Der untere B22-Rand ist jetzt also aus dem Auftrag entfernt.

## 3. Ansatz III: vollständige Erweiterung der Sechserregister auf B*≥23

### 3.1 Linearbewegliche Hülle c=4, h=6 (übernommen/hergeleitet/nachgerechnet)

Die Generation ist dieselbe vollständige T-Erzeugung wie theta-drei §3.1, aber mit der schwächeren Schwelle aus (4′). Genau 651 Viererunterräume Q in F₂⁶, sieben GL₃×GL₂-Bahnen. Für einen Punkt p sei K_p der Kern der Auswertung T(p). Wegen der injektiven generischen H-Zeilenkarte aus §1 gilt dim K_p≤2. Aus der Formel B*=36−Σ rank T(p)+rank(span T(p)) folgt für B*≥23 jetzt nur Σ dim K_p≥9 (statt 10). Die Schwelle 9 ist vollständig enumeriert; nach Wahl der K_p werden die konstanten Labelspalten im Annullator modulo beweglicher Spalten wie zuvor vollständig erzeugt. Die F₄-Rang-drei-Bedingung und der lokale Produktspann werden gerechnet. Kein neuer Symmetrieeingang.

| Filter | Anzahl |
|---|---:|
| T-Modelle bei B*≥23, F₄-Relationsfilter | 1495 |
| Voller projizierter Brent-Spann, einschließlich B24 | 564 |
| Davon B23 | 502 |
| B23, gemeinsame F₄/F₈-Merkmale bei u=1 | 452 Tafeln |
| B23, gemeinsame F₄/F₈-Merkmale bei u=2 | 6826 Markierungen |
| **B23, ganzes Polynommerkmal und Y-Fehlerraum dim≤1, u≤3** | **0** |

Letzter Schritt verwendet R3h §2.1–2.2: Auf Ω liegt die Koeffizientensignatur von Δξ in U_r (binärer Raum der Dimension u). Auf Y liegen sämtliche w in einem gemeinsamen W der Dimension höchstens ℓ₀. Für jeden der 63 linken Typen wird der erlaubte gesamte rechte Raum als linearer Lösungsraum erzeugt. Die gemeinsame Polynommerkmalshülle wird aus höchstens u erreichbaren nichtnulligen Signaturen aufgebaut, und die Ziele müssen **mit Nullmerkmal** im Produktspann liegen. Ein Schrankenpreis allein würde hier nicht reichen. Die sieben Linien-Wahlen enthalten auch W=0.

**Unabhängig nachgerechnet:** `audit.py` baut die polynomialen Transporterbedingungen aus vier GF(16)-Auswertungen und nicht durch Koeffizientenvergleich auf. Die einzige H-Relation wird unabhängig durch Gaußelimination in F₄, F₈ und F₂₅₆ gebildet; gemeinsame Signaturhüllen werden aus den tatsächlichen kombinierten Werten bis Dimension3 erzeugt. Die Auswertung in F₂₅₆ erfasst alle Koeffizienten des Polynoms vom Grad ≤6 bis auf die gemeinsame, invertierbare Skalierung. Alle 502 B23-Tafeln fallen wiederum, selbst ohne die alte individuelle F₄/F₈-Maskenvorwahl. Absichtlich verfälscht, werden ξ-Bedingung und der eindimensionale Y-Fehlerraum gestrichen: die Tafel (17,1152,65825,131072) enthält den ganzen projizierten 42er-Zielraum. Kein vorab leerer Eingang.

**Folge:** Bei ℓ₀=1, B=25, u≤3 und linearer Hülle kann B23 nicht auftreten. In diesem Teil ist damit (4) als **Kapazitätsungleichung** wieder hergeleitet, nicht als Behauptung des tatsächlichen Ein-Verlusts.

### 3.2 Reine quadratische Sechserfamilien (nachgerechnet)

Für h=6, c=4 mit zwei beweglichen Quadriken bzw. c=3 mit drei beweglichen Quadriken wurde die vollständige alte Sechserraum-Enumeration ebenfalls von 24 auf 23 erweitert. Alle 42 geordneten unabhängigen Polynompaare bzw. 168 geordneten Basen werden wie zuvor mit der gemeinsamen K₀-Rohnormalenbedingung getestet. Dies trifft die reine Alternative in R3h §5.2 auch für Nr.23 (u≤3).

| Stufe | c=4 | c=3 |
|---|---:|---:|
| Vollständige markierte T-/Polynom-Modelle nach Rand und F₄ | 44 370 | 249 360 |
| Voller projizierter Brent-Spann | 0 | 12 |
| Gemeinsamer Normalen-/ξ-Raum dim≤3 bei den letzten 12 | – | 0 |

Die zwölf c=3-Modelle haben alle B*=23. `purefeature.cpp` erzeugt alle 155 Dreierunterräume in F₂⁵ als Annullatoren von Zweierunterräumen (auch alle kleineren Räume damit erfasst). Die Projektion aller zugelassenen Ω- und Y-Produkte enthält maximal 17 bzw.25 Zieldimensionen je Tafel, nie 42. Ohne den gemeinsamen Merkmalspreis sind alle zwölf 42er-Zielspannen voll (Gegenprobe). Daher entfällt bei den beauftragten B≥25,u≤3-Zeilen auch dieser neu hinzugekommene reine Sechserrand.

### 3.3 Konsequenzen für Nr.17 und Nr.23 (hergeleitet, unter übertragenen Eingängen)

- Nr.17 (u=2, ℓ₀=1, h=6): (4′) liefert B23 oder höher; die B23-Erweiterung ist leer. Bei B24 reproduzieren die R3h-Tests unter den strengeren neuen Y-Ranggrenzen dieselben **acht** Markierungen wie zuvor. Der Endtest in `chatgpt-m15-r3h-nr17.md` §4.2 deckt diese alle unter der ausdrücklich schwächeren Voraussetzung **höchstens zwei gewöhnliche lokale Verlustorte** ab. Genau diese folgt aus §1.2; drei lokale τ-Kernrichtungen würden in verschiedenen disjunkten Blockfamilien unabhängig sein und Verlust≥3 liefern. Der bedingte alte Endtest kann somit mit dem neuen Eingang verwendet werden. Keine neue Wiederholung seiner 582060 Signaturtests behauptet. Der übrige Sechser-Bereich B*≥25 fällt nach Satz S (h=6). Damit entfällt die alte (4)-Abhängigkeit des m′=14-Ausschlusses von Nr.17. Die früheren m′=15-Schlüsse sind davon nicht berührt.
- Nr.23 (u=3, ℓ₀=1, h≤6): B23 fällt auch im reinen Quadrikzweig, B24 lässt weiterhin die beiden Markierungen W=65 oder129 auf T=(81,1024,8226,131072) übrig, genau wie h-sieben §5. Beide haben beim alten Y-Oberraum die generischen Ränge 25/27. Datei `final23-24.txt`. Kein Ausschluss dieser zwei Markierungen oder der ganzen Zeile.
- Die übrigen linear beweglichen B23-Tafeln mit ℓ₀=2,3 werden nicht stillschweigend mit ausgeschlossen; ihre vollständigen positiven `test1/2/3.txt`-Zeilen liegen bei. Auch B=26 erhält aus (4′) nur B*≥24; im allgemeinen Sechserraum ist B24 dann ein eigener Rest. Bei B≥27 und h≥6 folgt bereits B*≥25, gegen Satz S. Diese Grenzen sind nicht an R₂(15) gebunden.


## 4. h=7: Struktur des vollständigen B23-Randes (hergeleitet)

Dies ist keine allgemeine neue T-Aufzählung in F₂²¹. Es ist eine algebraische Reduktion der einzigen noch fehlenden Hüllengröße. Die Resultate in diesem Abschnitt benutzen den übernommenen Syzygienquotienten aus R3h §5.1 und den neuen (L2).

Für h=7,j(ℒ)=2, B*=23 wurde in §2 gezeigt, dass ℒ genau der Annullator des projizierten reinen Spanns in S_H=(P⁵/(R))₂ ist. Im torsionsfreien Quotienten
[
 N_H=P^5/(R,Q_R)
]
hat der dreidimensionale Raum ℒ/FQ_R rationalen Rang eins. Die primitive Polynomielliste f₁,f₂,f₃ hat Grad genau zwei, wie bereits in R3h §5.1 (zwei lineare Syzygien, ihre Kreuzminoren). Die drei f_i bilden einen F-linearen unabhängigen Raum; ihr ggT ist eine Einheit.

### 4.1 Die neue Aufspaltung des H-only-Moduls

Schreibe H=V₀⊕U₀ mit V₀=⟨h₀,h₁,h₂⟩ in der Normalform R=Σx_i h_i, Q_R=Σx_i² h_i; U₀ hat Dimension zwei. Auf V₀ ist das Quotientenmodul durch die Abbildung
[
 F\longmapsto (R\wedge Q_R)^\vee\cdot F
]
in das Ideal \(\mathscr I\) der drei kubischen Fano-Minoren eingebettet, dessen Gradverschiebung +3 beträgt. Der Kern ist genau der Modul aus R,Q_R: Sie sind über dem Bruchkörper unabhängig, ihre Minoren haben ggT eins, daher ist ihr Polynommodul gesättigt (Nennerargument wie theta-drei §1). Der Bildraum ist definitionsgemäß das von den drei Minoren erzeugte Ideal. Also hat N_H die Form zweier freier Labelkoordinaten plus dieses Ideal.

Da die f_i primitiv sind, kann man die gemeinsame rationale Richtung der drei Quotientenformen als (a,b,g) darstellen:
[
 \overline F_i=(a f_i,b f_i,g f_i),
 \qquad a,b\in F,\quad g\in P_3,
 \qquad gf_i\in\mathscr I_5.                         (H7a)
]
Der Nenner jedes gemeinsamen Koordinatenfaktors muss alle drei f_i teilen, also ist er eine Einheit; die Grade sind 0,0,3. Dies benötigt **nicht** die falsche Annahme, dass g schon in \(\mathscr I_3\) liegen muss.

Die sieben binären Punkte annihilieren die drei kubischen Minoren. Die Rechnung `h7register.py` ergibt, dass der gesamte Raum der Kubiken, die auf allen sieben Punkten null sind, genau deren dreidimensionaler Spann ist. Über F gilt dies unverändert. Am Punkt p identifiziert die Ableitung der Minoren V₀/⟨R(p)⟩ mit dem zweidimensionalen Kotangentialraum: Rang zwei an allen sieben Punkten, Kern ⟨p⟩. Dies ist dort unabhängig direkt gerechnet; die Matrix für p=e₀ hat die beiden unabhängigen Ableitungen in x₁,x₂, die anderen folgen auch per binärem Basiswechsel.

Sei \(\mathcal B\) die gemeinsame binäre Nullpunktmenge der f_i. Sie hat höchstens drei Punkte, und drei müssen unabhängig sein. Denn drei kollineare Nullpunkte einer Quadrik erzwingen die entsprechende Gerade als Faktor; das kann der gemeinsame ggT nicht besitzen. Vier Punkte ohne drei kollineare haben unabhängige Auswertungen auf P₂ (trennende Produkte von Geraden), sodass nur zwei unabhängige Quadriken verschwinden könnten. Bei genau drei nichtkollinearen Punkten ist der f_i-Spann nach Achsenwechsel exakt ⟨x₀x₁,x₀x₂,x₁x₂⟩.

Die projected pure Fasern werden **exakt** durch R(p) und die F_i(p) geschnitten: Eine reine Richtung, auf der der volle Annullator von P* verschwindet, gehört P*. Da P* von reinen Richtungen erzeugt wird, erhält jeder G aus V_H deren Symmetrie, also ist auch diese neue reine Richtung von V_H erhalten. Das liefert die Umkehrung zum gewöhnlichen lokalen Transporterfilter. Ist i=dim ⋂ L_p, lautet der volle Preis 28−Σ(lokale Defizite)−i=23. Immer i≤2 (der generische H-Bildraum gibt den freien Zweilabelschnitt als Obergrenze).

### 4.2 Hebbarer Fall g∈𝓘₃: Diagonaltripel

Dann ist die gemeinsame Richtung durch ein h∈H darstellbar. Nach Änderung der Vertreter um Q_R gilt ℒ=FQ_R⊕h·⟨f₁,f₂,f₃⟩. Ist (a,b)≠0, schränkt jeder Nichtbasis-Punkt eine weitere Labelrichtung ein und i=1. Daher B*=20+|𝓑|=23. Ist a=b=0, ist i=2, und ein Nichtbasis-Punkt kann nur dann ohne zusätzliche Einschränkung bleiben, wenn h proportional zu R(p) ist. Das geht an höchstens einem binären Punkt. Dann B*=19+|𝓑|+ε₀ mit ε₀≤1. Wieder folgt |𝓑|=3, ε₀=1. In beiden Fällen gibt es genau drei unabhängige Basispunkte.

Wähle sie binär als Außenachsen. Die Syzygien der drei Monome x₀x₁,x₀x₂,x₁x₂ sind genau die Zweifamilie des Diagonalraums modulo Skalare. Explizit ist x×diag(d₀,d₁,d₂)x der Vektor der gemischten Monome mit den Differenzen d_i+d_j. Multiplikation mit h gibt die beiden Syzygien in ℒ. Die Q_R-Komponente kann hier nicht zusätzlich auftreten: Die absteigenden Syzygien auf den f_i heben bereits mit h, und ein linearer Annullator von Q_R ist ausgeschlossen. Satz S liefert also

    V_H,F = H(v) + diag(A)·h(v).                        (D3)

Die drei individuellen Rang-eins-Linien p_i⊗y_i(v) des Diagonalraums sind fest binär: Zu einer festen binären Außenachse p_i ist der Raum V_H∩Hom(X′,⟨p_i⟩) binär definiert. Hätte er Dimension≥2, bildete er mit einer Rang-eins-Linie zur zweiten Achse einen mindestens dreidimensionalen Raum ausschließlich vom Rang≤2. Er müsste den fündimensionalen H(v) im Siebenerraum nichttrivial schneiden, unmöglich nach der einzigen Rang-drei-Relation. Also hat jeder dieser drei Räume Dimension eins, und die y_i sind binär, unabhängig (h hat Rang3). Die Diagonalhülle D ist damit fest.

In D hat H(v) eine einzige Linie mit sämtlichen drei Koeffizienten ungleich null: Sie enthält h(v), und jede Ebene in D enthielte eine Nichtnullabbildung vom Rang≤2. Schreibt man W auf den drei festen Rang-eins-Generatoren, so sind seine Einträge binäre homogene Quadriken in den inneren Variablen. Der generische Kern ist eindimensional; die primitiven Kreuzminoren zweier unabhängiger Zeilen geben eine homogene Koeffizientenliste (c₀,c₁,c₂) vom Grad ≤4. Jeder nichtbinäre Nullpunkt einer c_i wäre ein Nichtnullvektor in H der dort Rang≤2 hätte. Die an allen nichtbinären Farben übernommene Rang-drei-Bedingung verbietet dies. Der homogene ggT ist eine Einheit, also kann der Vektor nicht dort insgesamt verschwinden. Folglich sind die c_i Produkte nur der drei binären Linearformen z₀,z₁,z₀+z₁.

Projiziere die ursprünglichen rechten Faktoren auf die drei festen y_i. Für sämtliche Produkte ist notwendig, dass (c_i(z) r_i(z))_i parallel zur linken ℓ(z) ist; r_i sind binäre Linearpolynome. Der projizierte Produktspann muss den ganzen Breite-drei-Zielraum enthalten. `diag3.py` testet **alle** 1591 homogenen primitiven Exponententripel gleichen Grades ≤4, alle 63×63 nichtnulligen binären Links-/Rechtsfaktoren in diesem Breite-drei-Modell. Zusätzlich prüft es am F₄-Punkt, dass der universelle Diagonalkern höchstens die eine Linie hat (sonst hätte der wirkliche Kern Dimension≥2).

| Grad | Tripel | voller Zielspann und eindimensionaler universeller Kern |
|---:|---:|---:|
|0|1|1|
|1|24|24|
|2|138|6|
|3|432|0|
|4|996|0|

Die sechs quadratischen positiven sind die Permutationen der drei Produkte verschiedener binärer Linearformen. Die 31 verbleibenden Tripel stehen in `diag3-rest.jsonl`. Die Rechnung trifft nur die Projektion auf D. Die weitere gemeinsame H-Kurve der vier Ergänzungsrichtungen, die Normalen- und Rohbudgets und die wirkliche Farbauswahl fehlen. Insbesondere wäre aus der bloßen Existenz dieser Tripel kein 74er zu folgern.

### 4.3 Nichthebbarer Fall g∉𝓘₃: nur die Relationsdreierkoordinaten

Weil gf_i∈𝓘, kann g auf binären Punkten nur innerhalb 𝓑 ungleich null sein. Wäre (a,b)≠0, hätte jeder Nichtbasis-Punkt Defizit eins und i≥1. Bei |𝓑|≤2 gäbe es mindestens fünf solche Defizite, also B*≤22. Bei |𝓑|=3 sind die f_i die drei Kreuzmonome in einer binären Basis. Ihre Gradienten haben an jedem Basispunkt Rang zwei. An einem Basispunkt mit g(p)≠0 hat die Ableitung von gf_i Rang zwei und damit, über die Ableitungsisomorphie der Minoren, der F_i-Auswertungsraum modulo R(p) Rang zwei. Zusammen mit den vier Nichtbasis-Punkten ergibt das schon sechs Defizite, wiederum unmöglich. **Daher a=b=0.**

Nun bleibt der gesamte freie Zweilabelschnitt gemeinsam (i=2). Der zusätzliche Defizitpreis muss genau drei sein. An einem Nichtbasis-Punkt q ist g(q)=0; sein Defizit ist genau eins, falls dg(q)≠0, sonst null. An einem Basispunkt p ist das Defizit null bei g(p)=0; andernfalls genau der Gradientenrang der f_i an p. Diese Aussagen folgen durch Differenzieren von gf_i und Anwendung der oben nachgerechneten Ableitungsisomorphie.

Der kleine Prüfer `h7register.py` enumeriert alle nichtkollinearen Basis- und g-Nichtnullmasken sowie die Defizitorte. Bei drei Basispunkten sind alle Gradientenränge zwei; bei zwei Basispunkten kann keiner null sein (drei unabhängige Quadriken mit doppelter Nullstelle an einem Punkt wären genau die drei Quadriken in den beiden dazu transversalen Variablen, mit nur diesem einen Basispunkt). Bei einem Basispunkt erlaubt er 0,1,2. Nullwerte und verschwindende Ableitungen sind lineare Bedingungen auf den zehn kubischen Koeffizienten. Nichtnullbedingungen sind über dem unendlichen F dadurch erfüllbar, dass auf dem Lösungsraum keine der geforderten Nichtnull-Auswertungen identisch verschwindet. Es wird damit keine binäre Einschränkung des ursprünglichen g unterstellt.

**Ergebnis (nachgerechnet):** 196 notwendige kubische Markierungen, jeweils sogar eindimensionaler kubischer Lösungsraum, daher binäres g bis auf Skalar:

| Zahl der Basispunkte | Zahl der g-Nichtnullpunkte | dortiger Gradientenrang | nichtsinguläre Nichtbasispunkte | Markierungen |
|---:|---:|---:|---:|---:|
|1|1|0|3|28|
|2|1|1|2|84|
|3|1|2|1|84|

Der Rang-eins-Tangentenfall bei zwei Basispunkten kann noch eine nichtbinäre Tangentenrichtung am ausgezeichneten Punkt besitzen. Die JSONL-Datei enthält Basis, Träger, Gradientenrang, Defizitpunkte und die eine kubische Lösungsgerade. Es sind notwendige g-Markierungen; nicht alle sind bereits durch f_i und den gemeinsamen Faktorraum realisiert.

### 4.4 Binärer Teil des Achtbreitenmodells (hergeleitet/nachgerechnet)

Bei a=b=0 ist der freie Zweilabelschnitt vollständig, also stammt das ganze Defizit aus dem dreidimensionalen Relationslabelkern. Dieser freie Schnitt definiert im **binären gemeinsamen Hüllenbild** einen sechs-dimensionalen Rechtsunterraum A⊗I, I=⋂L_p. Jede Abbildung aus V_H wirkt darauf skalar pro Label. Diejenigen, welche ihn annullieren, bilden einen festen fünfdimensionalen Transporterraum auf dem Quotienten der Rechtsbreite acht; H(v) schneidet ihn in Dimension drei, mit Rechtsrang acht und einziger Rang-drei-Relation. Am nichtbinären F₄-Punkt gilt dieselbe Rangbedingung, denn dort ist die H-Zeilenkarte nach dem übernommenen Spezialfarbfilter weiterhin injektiv auf X′.

Für die erste und dritte Zeile von §4.3 und den **binären** Tangentenunterfall der mittleren Zeile sind die Defizitfasern in der H-Normalform binär. Man rekonstruiert aus den 7 Fasern die volle Transporterhülle des trace-null-Kerns der Dimension acht. Ihre Dimension muss genau fünf sein (V_H/H hat zwei Richtungen). Binäre Gleichwertigkeit des ursprünglichen festen Kernraums mit dem Modell folgt wie im älteren Pol-Bericht §5 über Spezialisierung der F2(v)-Isomorphie über eine endliche Erweiterung, Restriktion der Skalare und Krull–Schmidt-Kürzung für die Dreipfeil-Darstellung. Kein solcher Deszendenzschluss wird für eine nichtbinäre Tangentenwahl benutzt.

`coremodels.py` ergibt vier binäre Außengruppenbahnen, eine hat fälschlich Transporterdimension sechs und scheidet über den exakten Syzygienpreis aus. Die drei übrigen binären Kernmodelle (Bitmasken des maximalen reinen Punktlabels und fünf 3×8-Abbildungen) sind vollständig im Register `core-models.txt`. Die nächste notwendige Kontrolle `coreF4.cpp` enumeriert alle 5797 Dreierunterräume über F₄ in jedem der drei fünfdimensionalen Räume; es verbleiben bei Rechtsrang acht und Rang-drei-Relation 1296,1620,1296. Sämtliche 4212 bestehen den am F₄-Punkt erlaubten universellen Breite-acht-Brent-Spann. Das ist ein ausdrücklich **positiver notwendiger** Test, kein Ausschluss. Ihre vollständige F₄-Tafel liegt vor. Für die nichtbinären Tangenten aus der mittleren Zeile fehlt diese binäre Kernrekonstruktion nach wie vor.

## 5. Exakter Verlustortpreis und Restregister (hergeleitet/nachgerechnet)

Im noch möglichen h7-Rand ist B=25, B*=23 und der projizierte reine Spann vollständig ausgeschöpft. Seien L'_p die Bilder der **tatsächlich** gewählten lokalen reinen Faser, e_p=dim L'_p, während l_p=dim L_p die volle projizierte Faser ist. Die tatsächlichen B Blockrichtungen sind unabhängig; sei s die Zahl der lokalen τ-Verluste. Jeder ist von Dimension eins; die betroffenen Punkte liegen auf derselben binären Ebene ker l. Die einzige Fano-Quadratrelation liefert
[
 25 = \sum_p e_p+s,qquad
 23 = \sum_p e_p-i',qquad i'=\dim\bigcap_p L'_p .
]
Somit s+i'=2, und mit i=dim ⋂L_p gilt Σ(l_p−e_p)=i−i'. Die möglichen Defizitfunktionale müssen auf I=⋂L_p unabhängig sein: Sie können dessen Dimension genau um ihre Gesamtzahl senken, nicht mehr. Die Bildrelation einer gemeinsamen Labelklasse in i' hebt im Original als ein Vektor in ker l modulo der s lokalen Verlustpunkte; die lineare Karte dort muss injektiv sein.

Aus §4 ergeben sich **105** notwendige beschriftete Dimensionsmuster (l_p,i), nach Kombination mit dieser exakten Randbilanz **61 838** beschriftete Verlustort-/Defizitmarkierungen (s=0:539; s=1:11907; s=2:49392), in `h7-loss-marks.jsonl`. Diese zählen keine T-Isomorphieklassen und auch keine Verfahren. Sie ersetzen die schwächere allgemeine B*≥22-Dimensionstafel; die projektive binäre Faserstruktur aus §4 ist obligatorisch.

| Konkretes Register | Nach diesem Auftrag |
|---|---|
| Nr.14/20/23, h=7, j=2, m′=14, B*=22 | ausgeschlossen durch (4′) |
| dieselben, B*≥24 | alter Satz S, unabhängig von (4) falls tatsächlich B*≥24 |
| dieselben, B*=23 | **offen:** binäre Verlustebene, Verlust genau zwei, ℒ=projizierter H-only-Annullator, nur §4.2 (31 Diagonalkurven) oder §4.3 (196 kubische Markierungen; binärer Kernteil drei Modelle, 4212 F₄-Markierungen, sonst nichtbinäre Tangente), gekoppelt an §5 |
| Nr.23, h≤6, m′=14 | B23 ausgeschlossen; zwei B24-Markierungen (vollständige Dateien) |
| Nr.17, m′=14 | B23 ausgeschlossen; B24 durch bestehenden Zweiverlust-Endtest unter neuen Eingängen ausgeschlossen |

**Genaue Hängestelle:** Im h7-Zweig sind nun das rational projizierte Fehlerbild, die Verlustebene und die reinen Blockräume aufeinander bezogen. Es fehlt die **gleichzeitige binäre H-Kurve samt sämtlichen Ω-Rohsignaturen und den wirklichen drei Paarfarben** in diesem Verlustmodell. Ein unabhängiger Test der Diagonal-Breite drei bzw. der Kern-Breite acht reicht nicht; beide positive Oberräume enthalten in den verbliebenen Fällen alle Ziele. Eine bloße zusätzliche Wahl von G* ohne diesen Anschluss ist gerade dort unmöglich. Der nächste fokussierte Schritt ist, die 31 Diagonaltripel oder die drei binären Achtbreiten-Kernmodelle mit den globalen K₁-Koeffizienten und dem u-dimensionalen Rohquotienten zu verbinden; die nichtbinäre Tangente getrennt. Das ist eine kleinere, strukturell definierte Aufgabenstellung als eine unmarkierte T-Aufzählung.

## 6. Reproduktion und Abbruch (nachgerechnet)

Die drei Ansätze waren (I) Komplementpreis und G*-Gegenprobe, (II) Fehlerannullator und exakte Zweiverlustform, (III) Erweiterung der Sechserregister plus strukturelle h7-Randregister. Das Ergebnis ist kein vollständiger Ausschluss von h7; insbesondere keine Behauptung des gesamten R₂(15).

ZIP mit ausführbarem POSIX-`run.sh`, Standard-Python und C++17, ohne Solver, ohne fremde Berichte. Enthalten sind die adaptierten **eigenen** älteren T-Generatoren und Prüfer (Abänderung der Schwellen 24→23 und 10→9), der unabhängige neue Polynom-/Spezialfarbenprüfer, die reine Hebungsgegenprobe, die neuen Strukturregister und die vollen Referenzen. Alte bewertete Endtests werden nur mit Fundstelle übernommen. Die sofortige unabhängige GF(16)/F₄/F₈/F₂₅₆-Kontrolle aller 502 B23-Tafeln ist zusätzlich zum Koeffizientenprüfer implementiert.

Vollständiger Lauf am Stück mit `PYTHONSAFEPATH=1 taskset -c 0,1 sh run.sh`: rund **149 Sekunden**, Rückgabecode 0. Alle 41 angelegten Referenzdateien stimmen byteweise (siehe ref/full-run.txt). Die absichtlich verfälschten Bedingungen (gleiche statt unterschiedlicher Paarfarben; Entfernen der gemeinsamen ξ-/Y-Fehlerbedingungen) werden erkannt; auch der gelockerte gemeinsame Normalenpreis der zwölf reinen c3-Tafeln führt wie erwartet zum positiven Zielspann. Keine Kappung wird als Ausschluss ausgegeben.

Auftragsergebnis: (4) in den benannten Sechserzweigen wieder als Kapazitätsungleichung erhalten; im allgemeinen Siebenerzweig nur die neue stärkere Restbeschreibung. Keine Repo-Änderung.
