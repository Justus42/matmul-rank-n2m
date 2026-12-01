> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.2-astra
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 01.12.2026, 11:18
> - Batch: Auftrag openrouter:batch-1796119027-6zB0NLlV9CdWSn7e6bmj, abgegeben 01.12.2026, 10:57, fertig 01.12.2026, 11:04
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 46.399 · Ausgabe 15.295 (davon Denken 11.711) · gesamt 61.694
> - Kosten laut OpenRouter: 0,49 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

[bewiesen] **Zu (a):** Setze t = 2 + Δ und B = t(t+1)/2. Eine Schranke, die sowohl für Δ = 1 als auch für Δ = 2 gilt, ist

s ≤ (5t + ε)B + t²(t−1).

[bewiesen] Der Beweis braucht keine Klassifikation der Räume mit Zuwachs t. Er konstruiert ein Polynom Q vom Grad höchstens t, dessen Nullstellenmenge einen Unterraum von V₀ beschränkter Kodimension trägt. Erst auf diesem Unterraum wird die Produktregel für π iteriert. Die im Auftrag formulierte Aussage für Δ = 0 hat dagegen bei **s = 1, ε = 0** eine Ausnahme; unten steht ein Verfahren dafür.

### 1. Ein Polynom für einen Unterraum beschränkter Kodimension

[bewiesen] Schreibe V = V₀, x = a₁, y = a₂, N = V·P₁. Wir können zum algebraischen Abschluss übergehen: Die benutzten Räume aus Bildern und Kernen erweitern sich skalar, die Ränge ändern sich nicht. Die unten benötigte Injektivität der Multiplikation mit einer Geradengleichung durch einen gegebenen a-Punkt kann man auch mit einer über dem Ausgangskörper definierten Geraden durch diesen Punkt anwenden.

[bewiesen] Wähle s Koordinaten als Informationsmenge I von V, d. h. die Einschränkung V → K^I ist bijektiv (unabhängige Zeilen einer Basismatrix). Sei v_i die Basis mit v_i(j) = δ_ij auf I, und seien x_i,y_i die a-Koordinaten an i. Der auf I verschwindende Teil W von N hat Dimension t, weil N auf I bereits V überdeckt. Schreibe w als Spalte aus t Basisvektoren von W. Es gibt konstante Zeilen b_i,d_i mit

(x−x_i)v_i = b_i w,     (y−y_i)v_i = d_i w,

denn beide linken Seiten liegen in N und verschwinden auf I. Folglich annullieren die polynomialen Zeilen R_i = (Y−y_i)b_i − (X−x_i)d_i nach Auswertung bei (x,y) die Spalte w.

[bewiesen] Sei n der Rang dieser Zeilen über K(X,Y). Wähle n unabhängige Zeilen und darin einen nichtnulligen n-Minor Q, nach Spaltenpermutation in den ersten n Spalten. Für n = 0 verwende Q = 1. Es gibt eine polynomiale Matrix M vom Grad ≤ n mit

Q(a)w = M(a)w_f,     R_i M = 0 für alle i,

wobei w_f die letzten t−n Einträge bezeichnet und a für (x,y) steht. In der Tat, schreibt man die ausgewählten Zeilen als [A D], so hat M oben den Block −adj(A)D, unten Q mal die Einheitsmatrix. Die erste Gleichung folgt durch Multiplikation der ausgewerteten Relationen mit adj(A), **ohne Division an den Punkten**. Für die zweite annullieren die ausgewählten Zeilen M polynomial, die übrigen sind rationale Linearkombinationen davon. Für n = 0 ist M die Einheitsmatrix.

[bewiesen] Aus R_i M = 0 und der Teilerfremdheit von X−x_i und Y−y_i folgt komponentenweise

b_i M = (X−x_i)H_i,     d_i M = (Y−y_i)H_i

mit Grad H_i ≤ n−1 (die Nullzeile ist zugelassen). Daher ist z_i := Q(a)v_i − H_i(a)w_f auf der einzelnen Faser von i getragen: Multiplikation sowohl mit x−x_i als auch mit y−y_i gibt null. Setze F = W·P_{t−1}, wobei P_j die Polynome in x,y vom Gesamtgrad ≤ j bezeichnet. Es gilt dim F ≤ tB. Ferner ist

(Q(a)−Q(x_i,y_i))v_i ∈ F,

denn die Polynomdifferenz ist (X−x_i)L + (Y−y_i)L′ mit Koeffizientenpolynomen vom Grad ≤ t−1 (erst die erste, dann die zweite Variable ersetzen). Somit liegt Q(x_i,y_i)v_i in z_i + F.

[bewiesen] Es gibt höchstens 2 dim F Indizes i mit Q(x_i,y_i) ≠ 0. Sei nämlich U die Spanne ihrer v_i und p ihre Anzahl. Auf D_N ⊕ D_N ist (h,g) ↦ c₁h+c₂g injektiv: Dies ist Θ auf dem Tripel (−xh−yg,h,g) in J³, also gilt (T7). Folglich hat c₁U+c₂U Dimension 2p. Andererseits sind c₁,c₂ auf jeder Faser konstant: auf Y null nach (T1), auf einer Ω treffenden Faser wegen gleicher α-Formen nach (FE). Die Produkte mit den z_i liegen also in der Spanne dieser p Vektoren. Zusammen mit c₁F+c₂F ergibt das 2p ≤ p+2 dim F. Für alle übrigen i liegt Q(a)v_i bereits in F nach der Polynomdifferenzformel. Daher hat der Kern von Q(a) auf V Kodimension höchstens p+dim F ≤ 3tB.

### 2. Produktregel auf dem tiefen Unterraum

[bewiesen] Wir können zusätzlich P_t h ⊆ V verlangen und verlieren in V höchstens 2tB Dimensionen. Verlange stufenweise für jedes Monom m vom Grad 0 bis t−1, dass xmh und ymh in V liegen. Zu Beginn jeder Stufe liegt mh bereits in V; die zwei Bedingungen nehmen also Werte in N/V an. Es gibt B solche Monome. Der Unterraum H, auf dem zusätzlich Q(a)h = 0 gilt, hat somit Kodimension ≤ 5tB. Bei konstantem Q ist H = 0, und wir sind fertig.

[bewiesen] Sei andernfalls S das Produkt der verschiedenen irreduziblen Faktoren von Q, e = Grad S ≤ t. Jedes h ∈ H verschwindet außerhalb S(a) = 0. Auf dieser Nullstellenmenge liegt

(c₁ S_X(a) + c₂ S_Y(a))h

im eingeschränkten Raum E·P_{t−1}, wobei E der gemeinsame Fehlerraum der Dimension ≤ ε ist. Tatsächlich iteriert man für jedes Monom von S die Gleichung π(a_i g) = a_iπ(g) − c_i g + u_i(g). Alle Zwischenprodukte g liegen wegen P_t h ⊆ V in D_N. Jede Faktorposition liefert einmal den entsprechenden Ableitungsterm; jeder Fehler wird nur mit einem Monom vom Grad ≤ t−1 multipliziert. Links ergibt die Summation π(S(a)h) = 0, und der Term S(a)π(h) verschwindet nach Einschränkung. Außerhalb der Nullstellenmenge ist das angezeigte Ableitungsprodukt ohnehin null. Sein Rang auf H ist daher ≤ εB.

[bewiesen] Dieses Produkt ist Θ des Tripels (−xg−yj,g,j) für g = S_X(a)h, j = S_Y(a)h. Alle Komponenten liegen wegen der Gradgrenze in V ⊆ J. Nach (T7) besteht der Kern also nur aus h, die an den singulären Punkten von S getragen sind. Davon gibt es höchstens e(e−1): Kein irreduzibler Faktor des reduzierten S teilt beide partiellen Ableitungen (über dem perfekten Körper hätte ein irreduzibles Polynom mit beiden Ableitungen null eine p-te Wurzel in positiver Charakteristik). Eine generische Linearkombination der Ableitungen hat daher keinen gemeinsamen Faktor mit S, und Bézout gibt die Schranke. Auf jeder einzelnen Faser hat V Rang höchstens t: Eine Geradengleichung durch den Punkt multipliziert V nach (T15) injektiv in den Einschränkungskern von N, sodass höchstens dim N−s Dimensionen übrig bleiben. Damit ist dim H ≤ εB + t e(e−1). Zusammen mit der Kodimension von H folgt die behauptete Schranke.

[bewiesen] **Fehlerraum in den Restfällen.** Auch bei rk L = q−1 genügt eine Konstante. Setze g = codim_{K′}(J·P₁), wähle dazu einen Komplementärraum A. Nach (K1) liegt (K′ + Θ(J³₀))·P₁ in K″; aus einem d-dimensionalen Komplement kommen nur zwei neue Produkte pro Basisvektor. Also hat K″·P₁ modulo K″ Dimension ≤ 2d. Nach (T5) ist c_iJ ⊆ K″, da c_i j−a_iκ(j) und κ(j) in K′ liegen. Daher ist c_iκ(h) in K″·P₁+c_i A. Weiter ist c_iπ(h) = b_iπ(h)−a_i b₀π(h) in K″ nach (T5). Für die zweite Komponente s_i von (D2) gilt b₀u_i = s_i + 2c_iπ(h)−c_iκ(h) durch Einsetzen von κ(h) = π(h)−b₀h. Beide u_i liegen also im Urbild von (K″·P₁+c₁A+c₂A)/K″ unter u ↦ [b₀u] auf K′. Diese Abbildung ist nach (T8) surjektiv mit Kerndimension dim K′−(r−dim K″) = δ. Somit genügt ε = δ+2d+2g. In den drei Vollrangfällen ist g = 0; im übrigen Fall ist dim J³₀ = (15k+5)−(9k+3)−1 = 6k+1 und dim(J·P₁) = 3m−dim J³₀ = 9k+2, also g = 1. Alle vier angegebenen s wachsen mit k, die rechten Seiten nicht.

### 3. Die Ausnahme zur Aussage für Δ = 0

[bewiesen] **Konstruktion.** Arbeite über einem algebraisch abgeschlossenen Körper der Charakteristik 2. Benutze acht unabhängige Variablen A₀,A₁,A₂,B₀,B₁,B₂,U,V (hier ist V eine Variable). Werte an endlich vielen Punkten so aus, dass Auswertung bis Gesamtgrad 6 injektiv ist und A₀ nirgends null ist. Das geht sukzessive: Ein noch nicht detektiertes nichtnulliges Polynom ist irgendwo auf A₀ ≠ 0 ungleich null, also kann man den Auswertungskern verkleinern. Die unskalierten α-Spalten sind A,B. Für jedes i ≤ j in {0,1,2} bilde die vier Koeffizienten in aufsteigender Reihenfolge von

(U+TV)(A_i+TB_i)(A_j+TB_j) = q₀ + Tp₀ + T²q₁ + T³p₁.

Die zwei Paare (p₀,q₀),(p₁,q₁) liefern je eine Eingabespalte der β-Koeffizienten, insgesamt m = 12.

[bewiesen] Dies lässt Ausgaben C zu. Dazu muss eine lineare Ausgabeabbildung A_l p_h und B_l q_h auf denselben Einheitsvektor der Zeile l und Spalte (ij,h) schicken, A_l q_h und B_l p_h auf null. Auf Polynomen trenne nach Gewicht (= Anzahl B- und V-Faktoren). Gerade Gewichte schicke auf null. In Gewicht eins schicke U B_l A_i A_j auf den verlangten Vektor für h = 0, und V A_l A_i A_j auf die Summe der drei Vektoren, die durch Auszeichnen jeweils einer der drei Indexpositionen als Zeile entstehen. Das ist symmetrisch definiert; bei A_l p₀ heben sich die beiden unerwünschten Summanden in Charakteristik 2 weg. B_l q₀ hat direkt das verlangte Bild. In Gewicht drei verwende dieselbe Vorschrift nach Vertauschen von A,B und U,V mit Ausgabespalte h = 1: Die Koeffizientenliste kehrt sich dabei um. Das prüft alle Produkte. Wegen injektiver Auswertung lässt sich die Abbildung linear auf den ganzen Koordinatenraum fortsetzen; ihre Spalten sind die C.

[bewiesen] Der Rahmen (R) liefert (SC),(SN2),(FE), ohne die folgende Modellrechnung zu ändern. Im Einzelnen: Ein Zeilenwechsel ersetzt A,B durch dieselben invertiblen Zeilenkombinationen und mischt die sechs quadratischen Monome durch eine invertible Matrix. Beim Spaltenwechsel mit Matrix T werden die Spalten A,B und die Hilfsvariablen U,V paarweise durch T kombiniert (als Paare untereinander geschrieben). Die transformierten β-Paare in der Reihenfolge (q,p) sind T(q,p)/det T, nach der Eingabetransformation mit T⁻¹ und Charakteristik 2. Das stimmt bis auf gemeinsamen invertiblen Spaltenwechsel mit der neuen Koeffizientenliste überein: Homogenisiert hat die Kubik die Form X²(Xq₀+Yp₀)+Y²(Xq₁+Yp₁); die Substitution der Binärvariablen mischt X²,Y² nur untereinander und invertibel. Ein gemeinsamer Basiswechsel der p- und q-Liste ändert weder J noch π. In den neuen Variablen bleibt die Auswertung injektiv bis Grad 6, da der Variablenwechsel invertibel ist. Die abschließende Skalierung ergibt x = A₁/A₀, y = A₂/A₀, b_i = B_i/A₀.

[bewiesen] Nun besteht J aus den Polynomen U Q(A)+U R(B)+V D_B R(A), mit beliebigen homogenen Quadriken Q,R und D_B = Σ B_i ∂/∂A_i, direkt nach der Koeffizientenliste. In D_N sind die j ∈ J mit xj,yj ∈ J (die beiden Kernbedingungen für die zweite Eingabezeile in N). Schon xj ∈ J verlangt nach Nennerbeseitigung A₀ | j, wegen injektiver Auswertung und Teilerfremdheit mit A₁. Das erzwingt R = 0 und A₀ | Q. Umgekehrt funktionieren alle j = U A₀ L(A) mit L linear homogen. Dieselbe Teilbarkeitsprüfung für V₀ innerhalb D_N gibt V₀ = K·U A₀², also s = 1 und N₁ = D_N von Dimension 3. Auf U Q(A) ist π nach der Liste gleich V Q(A)+U D_B Q(A). Die Produktregel liefert somit auf D_N den Kommutator π(a_i j)−a_iπ(j) = c_i j, denn D_B(A_i/A₀) = c_i. In Charakteristik 2 ist also u_i = 0.

[bewiesen] **Urteil zu Δ = 0:** Die behauptete Verallgemeinerung ist wörtlich falsch: Das Verfahren hat ε = 0 und s = 1. Der Fehler liegt nicht beim Ersatz von D_N durch N₁: Der Kern von δ auf N₁³ ist tatsächlich über h ↦ (a₂h,−a₁h,h) genau durch V₀ parametrisiert, denn N₁ ⊆ D_N und V₀·P₁ = N₁. Damit folgt die angegebene Z₁-Dimension aus (T7). Aber bei s = 1 kann man nicht s−2 Punkte weglassen, um zwei unabhängige Vektoren für die Quadrikrelation zu erhalten. Die Ausnahme betrifft nicht den früheren Widerspruch für große s.

[bewiesen] **Gegenprobe:** Bei den genannten Verfahren der Länge 5m ist V₀ = 0 und damit N₁ = 0. Sie fallen nicht unter die positive Zuwachsvoraussetzung dim N₁−s = 2+Δ der Abschätzung.
