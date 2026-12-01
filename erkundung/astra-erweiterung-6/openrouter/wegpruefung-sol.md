> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.2-sol
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 01.12.2026, 11:34
> - Batch: Auftrag openrouter:batch-1796120720-1yLWIYYmwQ2ZfT3xDlzP, abgegeben 01.12.2026, 11:25, fertig 01.12.2026, 11:29
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 46.775 · Ausgabe 6.271 (davon Denken 3.503) · gesamt 53.046
> - Kosten laut OpenRouter: 0,08 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

Die Hauptschranke folgt mit den unten genannten Ergänzungen. Insbesondere muss der gewählte Minor nicht die Größe t haben. Auch das Beispiel in Charakteristik 2 liefert die behauptete Ausnahme.

### Hauptbeweis

**1. Ansatz und Körperwechsel — folgt mit Ergänzung.** Setze V = V₀, x = a₁, y = a₂ und N = V·P₁. Dann gilt V ⊆ N ⊆ D_N ⊆ J und dim N = s+t. Beim Übergang zum algebraischen Abschluss bleiben die Ränge der linearen Abbildungen, die Inklusionen und die Fasern erhalten; π und der gemeinsame Fehlerraum werden skalar erweitert. Man muss nicht voraussetzen, dass (SN2) nach Körperwechsel gilt: Für die spätere Anwendung von (T15) genügt pro tatsächlich vorkommendem a-Punkt die über K definierte Gerade X−x_i = 0. Die zugehörige Injektivität bleibt bei Skalarerweiterung erhalten.

**2. Informationsmenge und Relationen — folgt.** Eine Basismatrix von V hat s unabhängige Zeilen. Die entsprechenden Koordinaten I liefern die behauptete Isomorphie V → K^I. Die Einschränkung von N auf I ist damit surjektiv; ihr Kern W hat Dimension (s+t)−s = t. Die Produkte (x−x_i)v_i und (y−y_i)v_i liegen in N und verschwinden auf ganz I. Die Relation R_i(a)w = 0 folgt durch Kreuzmultiplikation.

**3. Minor und Adjunkte — folgt.** Für n > 0 hat Q = det A Grad höchstens n; adj(A) hat Einträge vom Grad höchstens n−1, also hat M Grad höchstens n. Die Gleichung Q(a)w = M(a)w_f folgt auch an Nullstellen von Q. Die gewählten Zeilen annullieren M polynomial. Für die übrigen gilt das zunächst über K(X,Y), dann im Polynomring, der darin eingebettet ist. Für n = t sind der freie Block und M leer; für n = 0 sind alle R_i null. Beide Randfälle sind zulässig.

**4. H_i, Träger und Fehlerraum F — folgt mit Ergänzung.** Aus (Y−y_i)b_iM = (X−x_i)d_iM folgt durch Teilerfremdheit der gemeinsame Quotient H_i. Sein Grad ist höchstens n−1; bei n = 0 gilt b_i = d_i = 0 und man setzt H_i = 0. Multiplikation von z_i mit x−x_i ergibt wegen Q(a)w = M(a)w_f null, ebenso mit y−y_i. Der Träger liegt deshalb in der Faser von i, nicht notwendig nur an i. Es gibt B Monome bis Grad t−1, also dim F ≤ tB. Die Polynomdifferenzformel und H_i(a)w_f ∈ F ergeben Q(x_i,y_i)v_i ∈ z_i+F.

**5. Zählung der Indizes — folgt.** Für h,g ∈ D_N liegt (−xh−yg,h,g) in J³. Sein Θ-Bild ist c₁h+c₂g; liegt dieses in null, greift (T7), denn 0 ∈ K′. (T7) gilt auf ganz J³, nicht nur für D_N oder einen bestimmten Restfall. Also hat c₁U+c₂U Dimension 2p. Nach (FE) sind auf einer Ω treffenden Faser die α-Formen gleich; auf den übrigen Fasern sind beide c_i nach (T1) null. Damit liegen beide Produkte jedes z_i im selben höchstens eindimensionalen Raum K·z_i. Division durch Q(x_i,y_i) ist nur für die p ausgewählten Indizes nötig. Das ergibt 2p ≤ p+2 dim F. Für die anderen Indizes liegt Q(a)v_i in F; somit hat Q(a)|_V Rang höchstens p+dim F.

**6. Tiefer Unterraum — folgt.** Auf der jeweils erreichten Stufe liegt mh bereits in V. Die Forderungen xmh, ymh ∈ V sind daher Nullbedingungen zweier linearer Abbildungen nach N/V, jeweils vom Rang höchstens t. Die B Monome geben insgesamt höchstens 2tB zusätzliche Kodimension. Zusammen mit Schritt 5 ergibt das codim_V H ≤ 5tB. Ist Q konstant, ist es eine von null verschiedene Konstante, also H = 0.

**7. Iterierte Produktregel — folgt.** Die Regel ist die Definition der ersten Komponente von F_λ für λ = e_i; (D2) gilt für jedes h ∈ D_N unter (SC), ohne Restfallbedingung. Bei einem Monom vom Grad l ≤ e ≤ t hat das Argument g jedes Regelschritts Grad höchstens l−1 in x,y, multipliziert mit h. Es liegt also in V ⊆ D_N; auch das nächste Produkt liegt in V. Jede Faktorposition liefert ihren Beitrag zur formalen Ableitung, und die Fehlermultiplikatoren haben Grad höchstens l−1. Das gilt auch, wenn sich Ableitungsterme in positiver Charakteristik wegheben. Da S und Q dieselbe Nullstellenmenge haben, ist S(a)h = 0. Auf dieser Menge fällt S(a)π(h) weg, außerhalb ist das Ableitungsprodukt null. Sein Rang ist daher höchstens dim(E·P_{t−1}) ≤ εB.

**8. Kern und singuläre Punkte — folgt mit Ergänzung.** Für g = S_X(a)h und j = S_Y(a)h haben −xg−yj, g und j Grad höchstens e in x,y, multipliziert mit h; sie liegen in V ⊆ J. (T7) erzwingt im Kern g = j = 0. Dort kann h also nur über singulären Punkten von S getragen sein. Für jeden irreduziblen Faktor f von S schreibe S = fG. Modulo f sind die Ableitungen von S gleich Gf_X und Gf_Y. Da f und G teilerfremd sind, müsste f, wenn er beide Ableitungen teilt, beide eigenen Ableitungen teilen. Deren kleinere Grade erzwingen dann, dass beide null sind. In Charakteristik p wäre f über dem algebraischen Abschluss eine p-te Potenz, ein Widerspruch. Für jeden Faktor ist somit höchstens ein projektiver Parameter der Ableitungskombination verboten. Bézout liefert höchstens e(e−1) affine Schnittpunkte; bei einer von null verschiedenen konstanten Kombination gibt es keine.

**9. Faserrang und Schlussformel — folgt mit Ergänzung.** Eine nichtnullige affine Geradengleichung durch den Faserpunkt multipliziert V nach der ersten Aussage von (T15) injektiv in den Einschränkungskern von N. Hier sind (SC), (SN2) und V ⊆ J erfüllt; nach Körperwechsel gilt Schritt 1. Der Einschränkungsrang von N, also auch der von V, ist höchstens t. Da die Fasern disjunkt sind, hat der Kern aus Schritt 8 Dimension höchstens t·e(e−1). Rang plus Kerndimension gibt dim H ≤ εB+t·e(e−1). Mit Schritt 6 folgt s ≤ (5t+ε)B+t²(t−1).

**10. Gemeinsamer Fehlerraum und Restfallzahlen — folgt.** (K1) gilt unter (SC) für beliebige m,r: Es liefert die benötigte Inklusion (K′+Θ(J³₀))·P₁ ⊆ K″ und die direkte Summe im Inneren, nicht etwa Modulstabilität von K″ bei d > 0. Die d Komplementvektoren liefern höchstens 2d neue Produkte. (T5) gilt für j ∈ J und umfasst b₀π(j) sowie b_iπ(j); es ergibt die beiden behaupteten Inklusionen für c_iJ und c_iπ(h). Aus κ(h) ∈ J·P₁+A folgt die Inklusion für c_iκ(h). (D2) liefert exakt b₀u_i = s_i+2c_iπ(h)−c_iκ(h), auch in Charakteristik 2. Nach (T8) ist die Quotientenabbildung surjektiv, nach (T3) hat ihr Kern Dimension dim K″−3m = δ. Ihr gemeinsames Urbild hat daher Dimension höchstens δ+2d+2g. Im defizienten Fall ergibt der Rang der Summenabbildung J³ → J·P₁ den Wert 15k+3−(6k+1) = 9k+2, also g = 1. In den Vollrangfällen ist g = 0 nach Auftragsvoraussetzung. Damit genügen ε = 6 bzw. ε = 3; die rechten Seiten bleiben beschränkt.

**Bruchversuch.** Ein verschwindender voller Minor lässt sich durch die Voraussetzungen nicht einfach ausschließen; Schritt 3 braucht ihn aber nicht. Auch viele Koordinaten in einer einzigen Faser umgehen die Schranke nicht: Schritt 5 zählt Dimensionen, nicht verschiedene Faserpunkte, und Schritt 9 begrenzt gerade den Rang innerhalb einer Faser. In Charakteristik p würde etwa Q = (Y−X)^p den Ableitungsschritt mit Q statt S brechen; mit S = Y−X verschwindet dieser Defekt. Eine Gegenkonfiguration unter allen benutzten Voraussetzungen habe ich nicht gefunden.

### Abschnitt 3: Beispiel in Charakteristik 2

**11. Auswertung und Ausgaben — folgt.** Die offene Menge A₀ ≠ 0 reicht über dem unendlichen Körper aus, um den Auswertungskern sukzessive auf null zu verkleinern. In Gewicht eins liefert B_lq₀ direkt das Zielbild; in A_lp₀ kommen die beiden unerwünschten Beiträge je zweimal vor. Das gilt auch bei wiederholten Indizes, da nach Positionen gezählt wird. Der Tausch A ↔ B, U ↔ V kehrt die Koeffizientenfolge um und prüft Gewicht drei. Alle übrigen Produkte haben gerades Gewicht und Sollbild null. Die lineare Fortsetzung liefert somit tatsächlich die Matrixmultiplikationsidentität.

**12. Rahmenwechsel — folgt mit Ergänzung.** (R) gilt hier: Der Körper ist unendlich und keine α-Form ist null. Beim Spaltenwechsel transformiert sich das β-Koeffizientenpaar in der Reihenfolge (p,q) durch T^(−transponiert), also in der Reihenfolge (q,p) durch T/det T in Charakteristik 2. Die binäre Substitution transformiert die linearen Faktoren entsprechend und mischt die beiden Quadratfaktoren invertibel. Der Determinantenfaktor ist ein gemeinsamer Basiswechsel der Koeffizientenlisten. Der Zeilenwechsel wirkt invertibel auf den Quadriken. Damit bleiben J und die Zuordnung q ↦ p in der beschriebenen Modellform; die abschließende (SC)-Skalierung ändert β nicht.

**13. Modellrechnung — folgt.** Die q-Liste ergibt die angegebene Beschreibung von J. Für xj ∈ J ergibt Nennerbeseitigung eine Polynomidentität vom Grad höchstens 4, also A₀ | j. Der U-Anteil mit reinen B-Monomen erzwingt R = 0; anschließend gilt A₀ | Q. Die beiden Kernbedingungen für D_N sind für U A₀L erfüllt. Innerhalb von D_N erzwingt dieselbe Prüfung L proportional zu A₀. Somit sind s = 1 und dim N₁ = 3. Auf UQ liefert die p-Liste die angegebene Ableitungsformel; die Quotientenregel ergibt den Kommutator c_i j. Wegen Charakteristik 2 gilt u_i = 0.

**14. Widerlegung und Gegenprobe — folgt.** Das Beispiel widerlegt s ≤ 3ε für Δ = 0. Die Parametrisierung des δ-Kerns ist nach (T16) korrekt, und (T7) erhält beim Übergang zu Θ den Bildrang. Der frühere Quadrikschritt scheitert hier bereits an s−2 = −1. Bei den im Auftrag genannten Verfahren mit V₀ = 0 ist auch N₁ = 0; die positive Zuwuchsvoraussetzung greift nicht.

**Lückenliste:** Keine offene Folgerungslücke nach den Ergänzungen in 1, 4, 8, 9 und 12. Die schwächste Stelle der Prosa ist **8**: Die Singularitätenschranke hängt daran, dass nach dem Körperwechsel wirklich das reduzierte Polynom S und nicht der ursprüngliche Minor Q differenziert wird.
