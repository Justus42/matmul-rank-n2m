Außerhalb der Stufen, ungeprüft, kein Status.

# C₁₂ über F₂: ein Weg ohne H – die Stellen außerhalb des Trägers von U

**Autor:** Claude Code (Fable). **Auftrag:** `erkundung/a10-a12/auftrag-fable-c12-neuer-ansatz.md` (Auftragsnummer `fable-c12-neuer-ansatz`).

**Lesestand:** Der Auftrag entstand in `6e48d7c66a950438e4788474f98a8eae320cfcfe`. Der erste Commit auf der ersten Elternlinie von `main`, der ihn enthält, ist `6c90d76` (Merge von Pull Request #1756). An diesem Stand habe ich gearbeitet.

**Belegarten.** *hergeleitet*: eigene Herleitung in diesem Text. *nachgerechnet*: mit einem Programm aus `fable-c12-neuer-ansatz/` selbst gerechnet. *übernommen (Quelle)*: aus der genannten Datei, nicht nachgeprüft. *vermutet*: nicht belegt. Eine Kennzeichnung gilt bis zur nächsten. Nichts hier ist gegengelesen. Kein Lean-Lauf.

---

## Kurzantwort

**C₁₂ ist nicht ausgeschlossen.** Ich habe einen Weg gefunden, der die Restliste nicht braucht und H nicht benutzt. Er trägt für die Reste mit u = 2 ein Stück weit und endet dann.

1. **Wörterbuch für nichtstraffe Verfahren** (hergeleitet, an 549 Verfahren nachgerechnet, §1). Die Größen u und ℓ₀ aus dem bewegten Rahmen sind binäre Größen des Verfahrens:
   - u = dim V − rk z(Y), und U ist der Dualraum von V/V_Y.
   - ℓ₀ = 2·rk z(Y) − |Y|.
   - Jede Ω-Stelle hat eine **Signatur** in V/V_Y. Die Stellen mit Signatur null sind genau die Stellen außerhalb des Trägers von U. Ich nenne sie Ω₀.
2. **Die Reste mit u = 2 sind ein binärer Datensatz ohne H** (hergeleitet, §2). Aus ℓ₀ = 0 folgt allein mit dem Wörterbuch:
   - V_Y ist ein Produkt reiner Farbräume B₁ × B₂ × B₃ mit Dimensionssumme 21.
   - B = B₁ ⊕ B₂ ⊕ B₃ hat in E die Kodimension 15.
   - **Die Klassen der Stellen aus Ω₀ sind modulo B linear unabhängig.**
   
   Ob H über F₂ definiert ist, spielt dabei keine Rolle. Das ist die gesuchte Größe, die beide Fälle zugleich erfasst.
3. **Auf Ω₀ läuft die Maschine der straffen Verfahren** (hergeleitet, §3). Einsetzen mit R_F₂(⟨3,2,k⟩) = 5k für k ≤ 11, Relationen unter den Stellen und der Satz „jede Relation hat mindestens neun Stellen“ gelten für Ω₀ unverändert.
4. **Ergebnis** (hergeleitet, Zählung nachgerechnet, §4): In jedem Rest mit u = 2 (Nr. 3 bis 6 in Opus' Tabelle) gilt
   - **|Ω₀| ≤ 12**, also liegen mindestens fünf der 17 Ω-Stellen im Träger von U. Das folgt ohne den übernommenen Punktzerfall.
   - Mit dem Punktzerfall (übernommen, Dot §2) sogar **|Ω₀| ≤ 11**, also mindestens sechs Stellen im Träger von U. Bei |Ω₀| = 11 spannen die rechten Werte von Ω₀ genau eine Hyperebene auf.
5. **Kein Ausschluss.** Die Stellen im Träger von U haben Endpunkte außerhalb der Farbräume. Für sie gilt die Unabhängigkeit der Klassen nicht, und die Zählung lässt sie frei (§5).
6. **Die Reste mit ℓ₀ > 0** (Nr. 1, 2, 7, 8) erreicht der Weg nicht. Die Hängestelle ist benannt: Dort ist der Y-Raum E_Y echt kleiner als der Spann E_Y⁺ der gekreuzten Y-Tensoren, und genau um diese Differenz werden Klassen abhängig (§6).
7. **F₂ wird an drei Stellen gebraucht** (§8): beim Einsetzen (Rang von ⟨3,2,10⟩ und ⟨3,2,11⟩ über F₂), bei der Aufzählung über die 42 Rahmen der Fano-Ebene und bei drei Farben statt fünf.

Fünf weitere globale Ansätze tragen nicht. Sie stehen in §7 und in `versuche/V-C12-neuer-ansatz-global.md`.

---

## 0. Eingänge

**Übernommen (`fable-beweisarchitektur.md` §§1–5; dort hergeleitet und nachgerechnet, nicht gegengelesen).** Bezeichnungen und Sätze des binären Wörterbuchs:

- Farben c = 1, 2, 3; linke Werte ℓ_c(t), rechte Werte ρ_c(t) ∈ X = F₂^m; E = F₂^{3×m}.
- Pfadvektor z(t) = (ℓ_c(t) ρ_c(t)ᵀ)_c ∈ E³; V ist der Spann der z(t), dim V = r − 3m (W1).
- Y-Stellen (linker Rang eins, Klasse c bei ℓ_c = 0) und Ω-Stellen (linker Rang zwei, Rahmen, R_t linear auf der Geraden).
- (W0) Brent in Farben; (W2) die Pfadvektoren von Y_c sind unabhängig.
- Eine **Verfahrensrelation** ist ein x ∈ F₂^r mit Σ x_t z(t) = 0. Die Abbildung N(x) = Σ x_t ℓ₁(t) ρ₂(t)ᵀ ist auf dem Raum Rel aller Verfahrensrelationen injektiv, und dim Rel = 3m. Also ist N: Rel → E bijektiv.
- Lemma S (Einsetzen): dim(V ∩ (F₂³ ⊗ U′)³) ≤ r − 3j − R_F₂(⟨3,2,m − j⟩) für dim U′ = j.
- Lemma H, Lemma P, Lemma R2 mit (G) und (L), Lemma R3 mit (S), Satz 2 und die Aufzählung dazu.

**Übernommen (Auftrag, Abschnitt „Lage“).** R_F₂(⟨3,2,k⟩) = 5k für k = 10, 11; für k ≤ 9 wie in `fable-beweisarchitektur.md` §3.

**Übernommen (`codex-astra-e11-c12-f2.md` §§1–2, §7; `opus-c12-resttest.md` über `chatgpt-c12-f2-e11-hebel.md` §2).** Im bewegten Rahmen ist S = ker Γ, U = S ∩ F^Ω, u = dim U, |Ω| = 13 + u + d_Ω + q_Ω, ℓ₀ = d_Ω + q_Ω − u = 2 dim S_Y − |Y|. In allen offenen Resten ist d_Ω = q_Ω = 1 (`opus-moonshot-c12.md`, Tabelle). Also |Ω| = 15 + u und ℓ₀ = 2 − u.

**Übernommen, nur für die Verschärfung in §4 (`chatgpt-c12-f2-e11-hebel.md` §2, bei Opus (E1)).** Bei u = 2 zerfällt jeder Farbraum direkt nach den sieben Punkten: B_c = ⊕_P P ⊗ W_{P,c}.

## 1. Wörterbuch für nichtstraffe Verfahren

**Hergeleitet.** Gegeben sei ein binäres Verfahren der Länge r für ⟨3,2,m⟩ mit unabhängigen Produkten. Setze

- V_Y = Spann der z(t), t ∈ Y;
- U = {x ∈ F₂^Ω : Σ_{t∈Ω} x_t C_t = 0}, u = dim U;
- ℓ₀ = 2 dim V_Y − |Y|;
- die **Signatur** einer Ω-Stelle t ist die Restklasse von z(t) in V/V_Y, und Ω₀ ist die Menge der Ω-Stellen mit Signatur null;
- Rel_Y = die Verfahrensrelationen mit Träger in Y, E_Y = N(Rel_Y);
- E_Y⁺ = Spann aller ℓ_c(t) ρ_{c′}(t)ᵀ mit t ∈ Y und beliebigen Farben c, c′. Das ist Σ_P P ⊗ X_P, wobei X_P die rechten Werte der Y-Stellen am Punkt P aufspannen;
- U^⊥ = {x ∈ F₂^Ω : Σ x_t z(t) ∈ V_Y}.

**Satz A.**

- (A1) Die Spalten der Pfadmatrix spannen genau den Kern von x ↦ Σ_t x_t C_t auf. Daher ist U der Raum der Funktionale auf V, die auf V_Y verschwinden, eingeschränkt auf Ω. Es gilt u = dim V − dim V_Y, und U^⊥ ist der Annullator von U in F₂^Ω. Ω₀ ist das Komplement des Trägers von U.
- (A2) dim E_Y = |Y| − dim V_Y, und E_Y ⊆ E_Y⁺.
- (A3) Die Klassenabbildung κ: U^⊥ → E/E_Y⁺, x ↦ Σ_t x_t [ℓ₁(t) ρ₂(t)ᵀ], ist surjektiv. Ihr Kern hat die Dimension dim E_Y⁺ − dim E_Y.
- (A4) Ist E_Y⁺ = E_Y, so ist κ bijektiv. Insbesondere sind die Klassen der Stellen aus Ω₀ modulo E_Y unabhängig.
- (A5) Es gilt ℓ₀ ≥ 0. Genau bei ℓ₀ = 0 ist V_Y = B₁ × B₂ × B₃ mit den reinen Teilen B_c (die Elemente von V_Y, die nur im Kanal c stehen), und die Pfadvektoren von Y_c bilden eine Basis von B_{c′} × B_{c″}.

*Beweis.*
- (A1): Nach (W0) mit c = c′ liegt jede Spalte der Pfadmatrix im Kern. Der Kern hat die Dimension r − 3m, weil die C_t ganz E aufspannen. Das ist der Rang der Pfadmatrix. Die Elemente des Spaltenraums sind die Vektoren (ζ(z(t)))_t mit einem Funktional ζ auf V.
- (A2): N ist injektiv, und für eine Relation mit Träger in Y ist jeder Summand von N ein gekreuzter Y-Tensor.
- (A3): Zu x ∈ U^⊥ gibt es y ∈ F₂^Y, sodass (x, y) eine Verfahrensrelation ist. Dann ist N(x, y) ≡ κ(x) modulo E_Y⁺. Die Projektion Rel → U^⊥ auf die Ω-Koordinaten ist surjektiv mit Kern Rel_Y. Weil N bijektiv ist, ist κ surjektiv, und der Kern von κ ist N⁻¹(E_Y⁺)/Rel_Y.
- (A4) folgt aus (A3), weil F₂^{Ω₀} ⊆ U^⊥ ist.
- (A5): Es sei D_c^Y die Projektion von V_Y auf den Kanal c und V_Y^{(c)} ihr Kern. Dann ist 3 dim V_Y = Σ_c dim V_Y^{(c)} + Σ_c dim D_c^Y ≥ |Y| + dim V_Y nach (W2) und wegen V_Y ⊆ ∏ D_c^Y. Gleichheit heißt V_Y = ∏ D_c^Y und V_Y^{(c)} = Spann von z(Y_c). ∎

**Abgleich mit dem Rahmen (hergeleitet aus übernommenen Eingängen).** S = ker Γ ist die Skalarerweiterung des binären Kerns aus (A1), bis auf Zeilenskalierung. Also ist u dasselbe u, und ℓ₀ = 2 dim S_Y − |Y| dasselbe ℓ₀. Dots Signatur σ_t (`chatgpt-c12-lemma-b.md` §1) ist die Signatur von oben in einer Basis von U.

**Nachgerechnet** (`datensatz.py`, Ausgabe `lauf-datensatz.txt`). (A1)–(A4) an neun bekannten binären Verfahren (Hopcroft–Kerr für m = 5 bis 8, zwei Blöcke für m = 10 und 12, die Katalogverfahren der Länge 5m − 1 für m = 16, 17, 18) und an 540 Abwandlungen davon. Eine Abwandlung tauscht einen Term gegen einen anderen Rang-eins-Tensor desselben Produktspanns. So entstehen nichtstraffe Verfahren der Länge 5m mit ℓ₀ = 1, 2, 3 und |Ω| bis m + 3. In allen 549 Fällen stimmen die Dimensionen aus (A1)–(A3). **Grenze der Kontrolle:** Ein Verfahren mit u > 0 ist nicht dabei. Der Katalog enthält keines, und die Abwandlungen haben keines erzeugt.

## 2. Die Reste mit u = 2 als binärer Datensatz

**Hergeleitet.** Es sei m = 12, r = 59, u = 2 und ℓ₀ = 0. Dann gilt, allein aus Satz A:

- (B1) dim V_Y = 21, |Y| = 42, |Ω| = 17. V_Y = B₁ × B₂ × B₃ mit β₁ + β₂ + β₃ = 21, und jedes B_c wird von reinen Tensoren P ⊗ w aufgespannt. Setze W_{P,c} = {w : P ⊗ w ∈ B_c}.
- (B2) E_Y⁺ = E_Y = B := B₁ + B₂ + B₃. Die Summe ist direkt, dim B = 21, und E/B hat die Dimension 15.
- (B3) κ: U^⊥ → E/B ist bijektiv. Die 17 Klassen haben also einen zweidimensionalen Raum von Abhängigkeiten, und er paart sich vollständig mit U.
- (B4) Für jedes U′ ⊆ X mit dim U′ = j ≥ 1 ist Σ_c dim(B_c ∩ F₂³ ⊗ U′) ≤ 2j − 1. Für j = 1: Zu jedem w ≠ 0 gibt es höchstens ein Paar (P, c) mit w ∈ W_{P,c}.
- (B5) Für t ∈ Ω₀ liegen alle drei Endpunkttensoren in den Farbräumen, R_t ist injektiv, und die Klassen der Stellen aus Ω₀ sind modulo B unabhängig. Also |Ω₀| ≤ 15.

*Beweis.*
- (B1) ist (A1) und (A5). Die Projektionen der Pfadvektoren von Y_{c′} auf den Kanal c sind reine Tensoren und spannen B_c auf.
- (B2): Eine Y-Stelle am Punkt P hat zwei rechte Werte in W_{P,c′} und W_{P,c″}, der dritte ist ihre Summe. Also ist E_Y⁺ ⊆ Σ_P P ⊗ (Σ_c W_{P,c}) = B, und dim B ≤ 21. Nach (A2) ist dim E_Y = 42 − 21 = 21.
- (B3) ist (A4).
- (B4) ist Lemma S, angewandt auf ∏ B_c ⊆ V, mit R_F₂(⟨3,2,12 − j⟩) = 5(12 − j).
- (B5): Wäre R_t nicht injektiv, so wären zwei rechte Werte gleich einem w ≠ 0 an zwei verschiedenen Punkten und Farben. Das widerspricht (B4). Der Rest ist (B3). ∎

**Einordnung (hergeleitet).** (B1)–(B5) hat dieselbe Gestalt wie der straffe Datensatz (T1)–(T3) der Beweisarchitektur, mit B an der Stelle von V₀ und Ω₀ an der Stelle von Ω. Der Unterschied: Ω₀ füllt E/B nicht aus, und daneben stehen die Stellen im Träger von U. In keiner Aussage kommt H vor. Der Datensatz gilt in Nr. 3, 4, 5 und 6 zugleich, ob H über F₂ definiert ist oder nicht.

## 3. Die straffe Maschine auf Ω₀

**Hergeleitet.** Unter den Voraussetzungen von §2 sei G⁰_{P,c} ⊆ W_{P,c} der Spann der rechten Werte R_t(P) der Stellen t ∈ Ω₀ mit P_{t,c} = P. Es sei X′ = Σ G⁰_{P,c} und l = 12 − dim X′. φ₀: F₂^{Ω₀} → ⊕_{P,c} G⁰_{P,c} ordne jeder Stelle ihre drei rechten Werte zu, Λ₀ = ker φ₀, b₀ = dim Λ₀.

**Lemma C1 (Punktdirektheit).** Ist |Ω₀| ≥ 13, so ist für jede Farbe die Summe Σ_P P ⊗ G⁰_{P,c} direkt. Mit dem übernommenen Punktzerfall gilt das für jedes |Ω₀|.

*Beweis.* Wie in `fable-beweisarchitektur.md` §4. Jede Klasse aus Ω₀ hat einen Vertreter mit rechtem Faktor in Σ_P G⁰_{P,c} (Dimension w_c). Mit r_c = dim Σ_P P ⊗ G⁰_{P,c} folgt |Ω₀| ≤ 3w_c − r_c aus (B5), dazu w_c ≤ r_c und Σ r_c ≤ 21. Ist die Summe in der Farbe c nicht direkt, so ist r_c − w_c ≥ 2 nach Lemma P; dessen Voraussetzung S2 ist (B4) mit j = 1. Dann wäre r_c ≥ (|Ω₀| + 6)/2 und r_{c′}, r_{c″} ≥ |Ω₀|/2. Für |Ω₀| = 13 ergibt das 10 + 7 + 7 = 24 > 21. ∎

**Lemma C2 (Zahl der Relationen).** Bei Punktdirektheit ist

  rk φ₀ ≤ min(9 + l, 11 − l, 24 − 2l − |Ω₀|), und b₀ = |Ω₀| − rk φ₀.

*Beweis.* Das Bild von φ₀ liegt im Kern der Summation ⊕ G⁰_{P,c} → X′, weil die drei rechten Werte einer Stelle zu null summieren. Dieser Kern hat die Dimension g₀ − (12 − l) mit g₀ = Σ dim G⁰_{P,c}. Wegen der Punktdirektheit ist g₀ ≤ Σ_c dim(B_c ∩ F₂³ ⊗ X′). Das ist
- höchstens 21,
- höchstens 2(12 − l) − 1 nach (B4),
- höchstens dim(B ∩ F₂³ ⊗ X′) ≤ 21 + 3(12 − l) − (21 + |Ω₀|), weil die Klassen aus Ω₀ Vertreter in F₂³ ⊗ X′ haben und modulo B unabhängig sind. ∎

**Lemma C3 (Größe der Relationen).** Bei Punktdirektheit hat jede Relation T ≠ 0 aus Λ₀ mindestens neun Stellen.

*Beweis.* Die drei Voraussetzungen von Satz 2 der Beweisarchitektur gelten für Λ₀:
- (G) gilt, weil R_t auf Ω₀ injektiv ist (B5).
- (L): Der Beweis braucht zweierlei. Erstens ist für t ∈ Ω₀ die Klasse [P R_t(Q)ᵀ] für je zwei verschiedene Punkte der Geraden dieselbe; das gilt, weil die Endpunkttensoren in B liegen. Zweitens ist keine nichtleere Summe von Klassen aus Ω₀ null modulo B; das ist (B5). Der Schluss mit den vier verklebten Geraden und der Quadrik durch sechs Punkte läuft dann wörtlich wie dort.
- (S): Der Beweis von Lemma R3 braucht den Rang der φ₀(t) auf Teilmengen, die Punktdirektheit und die Schranke Σ_c dim(B_c ∩ F₂³ ⊗ U′) ≤ 2j − 1. Das ist (B4).

Die Aufzählung der Relationen mit höchstens acht Stellen hängt nicht von m ab. ∎

**Nachgerechnet** (`run.sh` ruft `../fable-beweisarchitektur/relationen.py` erneut auf, Ausgabe `lauf-relationen.txt`). Keine Multimenge von höchstens acht Rahmen erfüllt (L), (G) und (S). Die Positivkontrolle an den drei Katalogverfahren besteht wie zuvor.

## 4. Die Zählung

**Hergeleitet.** Ein binärer Code der Länge n und Dimension b, dessen Wörter ≠ 0 alle mindestens neun Einsen haben, erfüllt 2^{b−1}·n ≥ 9·(2^b − 1). Denn jede benutzte Koordinate ist in genau der Hälfte der Wörter eins. Für n ≤ 15 heißt das b ≤ 2, und b = 2 verlangt n ≥ 14.

**Satz C.** Es sei m = 12, r = 59, u = 2, ℓ₀ = 0, und R_F₂(⟨3,2,k⟩) = 5k für k ≤ 11. Dann gilt:

- (i) |Ω₀| ≤ 12. Mindestens fünf Ω-Stellen liegen im Träger von U.
- (ii) Zerfällt jeder Farbraum B_c direkt nach Punkten (übernommen), so ist |Ω₀| ≤ 11, also liegen mindestens sechs Ω-Stellen im Träger von U. Bei |Ω₀| = 11 ist l = 1 und b₀ ≥ 1. Bei |Ω₀| = 10 ist l ≤ 2.

*Beweis.* Für |Ω₀| ≥ 13 gilt Punktdirektheit nach C1. Nach C2 ist rk φ₀ ≤ 9, also b₀ ≥ 4. Nach C3 und der Codeschranke ist das bei n ≤ 15 unmöglich. Für |Ω₀| = 12 und 11 mit Punktdirektheit steht die Rechnung in der Tabelle. ∎

**Nachgerechnet** (`zaehlung.py`, Ausgabe `lauf-zaehlung.txt`).

| \|Ω₀\| | Träger von U mindestens | l = 0 | l = 1 | l = 2 | l = 3 |
|---:|---:|---|---|---|---|
| 15 | 2 | b₀ ≥ 6, fällt | b₀ ≥ 8, fällt | fällt | fällt |
| 14 | 3 | b₀ ≥ 5, fällt | b₀ ≥ 6, fällt | fällt | fällt |
| 13 | 4 | b₀ ≥ 4, fällt | b₀ ≥ 4, fällt | fällt | fällt |
| 12 | 5 | b₀ ≥ 3, fällt | b₀ ≥ 2, fällt | fällt | fällt |
| 11 | 6 | b₀ ≥ 2, fällt | b₀ ≥ 1, möglich | fällt | fällt |
| 10 | 7 | b₀ ≥ 1, möglich | b₀ ≥ 0, möglich | b₀ ≥ 1, möglich | fällt |

Zum Vergleich in derselben Rechnung: Der straffe Fall (u = 0, |Ω₀| = |Ω| = 13) fällt für jedes l. Das ist Satz 3 der Beweisarchitektur. Für E₁₁ mit u = 2 (m = 11, |Ω| = 16, dim B = 19) ergibt dieselbe Rechnung |Ω₀| ≤ 10; dieser Zweig ist bei Astra ohnehin gefallen.

**Einordnung gegenüber den Vorberichten (hergeleitet).**
- Dot findet im Fall e = 0 mindestens vier oder fünf *inaktive* Stellen (`chatgpt-c12-lemma-b.md` §3). Inaktive Stellen haben Signatur null, liegen also in Ω₀. Satz C begrenzt Ω₀ von oben. Beide Schranken zusammen: 4 oder 5 ≤ |inaktiv| ≤ |Ω₀| ≤ 11. Kein Widerspruch.
- Im Fall e = 0 liegt der Träger von U auf den Stellen der drei Geraden durch d (`opus-moonshot-c12.md` §3.4). Satz C sagt: Dort liegen mindestens sechs Stellen.
- Satz C unterscheidet nicht nach e, r oder der Bahn. Er gilt auch im Fall „H binär“.

## 5. Wo der Weg für u = 2 endet

**Hergeleitet.** Die Stellen im Träger von U (mindestens sechs) haben Signatur ≠ 0. Für sie gilt:

- Mindestens ein Endpunkttensor liegt nicht im Farbraum. Für jede Farbe c hängt die Restklasse von P_{t,c} ρ_c(t)ᵀ modulo B_c nur von der Signatur ab.
- Zwei Stellen gleicher Signatur, die in einer solchen Farbe verschiedene Punkte haben, erzwingen nach Lemma H ein affines Muster: Werte x(Q) + x₀ in mindestens vier weiteren Räumen W_{Q,c}. Das ist möglich, kostet aber Unabhängigkeit der W_{Q,c} in X.
- Die Klassen dieser Stellen sind nicht unabhängig: Der zweidimensionale Raum der Abhängigkeiten aus (B3) liegt quer zu U^⊥, trifft also den Träger von U.

Damit versagen an diesen Stellen (G), (L) und (S) zugleich. (L) braucht, dass *Teilsummen* von Klassen nicht verschwinden; Teilmengen einer Relation liegen aber nicht in U^⊥. Die Zählung aus §4 sagt über diese Stellen nichts.

**Was fehlt (vermutet).** Ein Schluss, der die Stellen einer Signaturklasse bündelt. Zwei Ansatzpunkte:
- Für jedes ζ ∈ U ist ker ζ ⊇ V_Y ein Raum der Dimension 22, und die Stellen außerhalb des Trägers von ζ haben ihre Pfadvektoren darin. Ist ker ζ wieder ein Produkt reiner Teile, so greift §3 mit höchstens einer Klassenabhängigkeit. Ich habe nicht ausgeschrieben, ob (L) eine Abhängigkeit verträgt.
- Im Fall e = 0 trägt jedes der drei binären Elemente von U auf zwei Geraden durch d. Die Einschränkung auf den Quotienten nach d (Format ⟨2,2,12⟩, Rang 42) habe ich nicht mit Satz C verbunden.

## 6. Die Reste mit ℓ₀ > 0

**Hergeleitet.** In Nr. 1, 2, 7, 8 ist u ≤ 1, |Ω| = 15 + u, ℓ₀ = 2 − u, dim V_Y = 23 − u, |Y| = 44 − u. Nach (A2) ist auch hier dim E_Y = 21. Nach (A3) bildet κ den Raum U^⊥ (Dimension 15) surjektiv auf E/E_Y⁺ ab, mit Kern der Dimension

  δ_Y := dim E_Y⁺ − 21.

- Ist δ_Y = 0, so sind die Klassen von Ω₀ unabhängig modulo E_Y, und der Weg aus §3 hätte einen Anfang. Es fehlen dann noch die Farbräume: Nach (A5) ist V_Y bei ℓ₀ > 0 kein Produkt mit Basen aus Y_c, und E_Y ist nicht als Summe von Farbräumen gegeben.
- Ist δ_Y > 0, so gibt es δ_Y Abhängigkeiten unter den Klassen, und (L) ist nicht verfügbar.

**Nachgerechnet** (`lauf-datensatz.txt`, Zusammenfassung am Ende). In allen 43 nichtstraffen Abwandlungen ist δ_Y = ℓ₀ (Werte 1, 2, 3), und es gibt dort Relationen unter den Ω-Stellen mit nur vier Stellen. Das zeigt zweierlei: (A3) ist scharf, und Satz 2 gilt ohne die Unabhängigkeit der Klassen nicht. Diese Beispiele haben die Länge 5m, nicht 5m − 1.

**Vermutet.** δ_Y ≤ ℓ₀ allgemein. Dann blieben in Nr. 1, 2, 7, 8 höchstens zwei Klassenabhängigkeiten. Einen Beweis habe ich nicht.

Der Weg behandelt die Reste mit ℓ₀ > 0 und mit u = 2 also **nicht** zugleich. Er behandelt innerhalb von u = 2 die Fälle „H binär“ und „H nicht binär“ zugleich.

## 7. Globale Ansätze, die nicht tragen

**Hergeleitet.** Einzelheiten in `versuche/V-C12-neuer-ansatz-global.md`.

1. **Die Zählidentität allein.** Mit |Ω| = 15 + u ist σ₁ + σ₂ + σ₃ = 4 + 2u. Aus (A1) folgt σ₁ ≥ u. Die Identität verteilt den Rest frei; sie verbietet nichts.
2. **Einsetzen allein.** Lemma S gibt für U′ = X nur 21 ≤ 23. Die Lücke ist genau u. Links gibt es w_P ≤ 5 je Punkt und ≤ 11 je Gerade für w_P = Σ_c dim W_{P,c}; bei Σ_P w_P = 21 ist das erfüllbar.
3. **Die duale Identität.** Vertauscht man die Rollen von links und rechts, so erhält man dieselbe Identität mit den Stellen vom rechten Rang zwei. Sie hat dasselbe V₀ und liefert nur σ₁ ≥ |{linker Rang zwei, rechter Rang eins}|.
4. **Fünf Farben über F₄.** Ein binäres Verfahren hat über F₄ zwei weitere Farben ω, ω̄. Dort hat keine Stelle linken Wert null, und die Ω-Stellen sitzen auf den 14 nichtbinären Punkten der sieben Geraden. Die Zählidentität mit den Farben (ω, ω̄, c) wird trivial, weil (W2) an ω keine Stellen zählt.
5. **Der Grad von H.** H ist ein Unterbündel vom Rang 4 des trivialen Bündels über der Parametergeraden; „H binär“ heißt Grad null. Der Grad ist eine Größe, die H unabhängig von seiner Definiertheit erfasst. Ich habe keine Schranke für ihn gefunden, die über Lemma B hinausgeht.

## 8. Kontrolle: Wo F₂ gebraucht wird

**Hergeleitet.**

- **Satz A** gilt über jedem Körper mit drei Farben, in dieser Form also nur über F₂. Über F₄ hätte man fünf Farben, und der Pfadvektor wäre durch drei von ihnen bestimmt; die Aussage (A5) über reine Teile hat dort keine direkte Entsprechung.
- **(B4)** braucht R(⟨3,2,10⟩) = 50 und R(⟨3,2,11⟩) = 55. Beides steht nur über F₂. Über F₄ oder F₂(z) fehlt die Voraussetzung. Ohne (B4) gibt es weder injektive R_t noch (S).
- **Lemma C3** braucht die Aufzählung über die 42 Rahmen der Fano-Ebene und Lemma H (die 16 Nullsummenmengen). Über F₄ hat eine Gerade fünf Punkte, und eine Stelle belegt drei oder fünf davon.
- **Die Codeschranke** in §4 ist binär.

Der Weg ist also nicht auf F₄ oder F₂(z) übertragbar. Da er C₁₂ nicht ausschließt, sagt die Kontrolle nichts über einen Fehler; sie zeigt nur, dass kein Schritt körperunabhängig ist, der etwas verbietet. Satz A für sich ist reine Buchhaltung und verbietet nichts.

## 9. Prüfstellen und Grenzen

**Hergeleitet.** Tragende Stellen für eine Gegenlesung:

1. **(A3).** N ist auf ganz Rel bijektiv, und die Projektion Rel → U^⊥ hat den Kern Rel_Y.
2. **(B2).** E_Y⁺ ⊆ B und dim B ≤ 21 ≤ dim E_Y. Daran hängt die Unabhängigkeit der Klassen.
3. **Lemma C3, Teil (L).** Der Beweis in der Beweisarchitektur ist dort nur skizziert und von Astra übernommen. Hier wird er mit B statt V₀ und Ω₀ statt Ω benutzt.
4. **Lemma C2, dritte Schranke.** Sie benutzt, dass ⊕_c (B_c ∩ F₂³ ⊗ X′) in B ∩ F₂³ ⊗ X′ liegt und B die direkte Summe der B_c ist.
5. **Der Abgleich** u (binär) = u (Rahmen) und ℓ₀ = 0 bei u = 2. Er hängt an S = ker Γ und an d_Ω = q_Ω = 1, beides übernommen.

**Grenzen.**
- Kein Ausschluss von C₁₂ und keines Restes.
- Keine Positivkontrolle mit u > 0. Die Sätze B und C sind an keinem echten Verfahren geprüft, nur ihre Bausteine (Satz A an nichtstraffen Verfahren mit u = 0; C3 an den straffen Katalogverfahren).
- Alles ruht auf `fable-beweisarchitektur.md` §§1–5, das nicht gegengelesen ist, soweit ich weiß.

**Hinweis zu einem früheren Programm (nachgerechnet).** `fable-beweisarchitektur/gf2.py` enthält eine Funktion `reduce`, die keinen kanonischen Rest liefert und daher nicht linear ist. `binaer_woerterbuch.py` benutzt sie einmal, für den Rang der Klassen in E/V₀ bei (W3). Ich habe (W3) mit einem Quotientenrang neu gerechnet (`zaehlung.py`, zweiter Teil): Das Ergebnis an den Hopcroft–Kerr- und Katalogverfahren ist dasselbe. Die Dateien dort habe ich nicht geändert. `datensatz.py` benutzt eine eigene kanonische Reduktion.

## 10. Läufe, Gelesenes, Offenlegung, Verbrauch

**Läufe (nachgerechnet).** `fable-c12-neuer-ansatz/run.sh`, Python 3, nur Standardbibliothek, zusammen etwa 15 s. Nur Eingabefaktoren werden gelesen.

- `datensatz.py` → `lauf-datensatz.txt`: Satz A an 549 Verfahren.
- `zaehlung.py` → `lauf-zaehlung.txt`: die Tabelle aus §4, der Vergleich mit dem straffen Fall und E₁₁, die Neuberechnung von (W3).
- `../fable-beweisarchitektur/relationen.py` → `lauf-relationen.txt`: die Aufzählung zu Satz 2, unverändert.
- `gf2.py`: Hilfsfunktionen (Kopie).

**Gelesen.** `CLAUDE.md` (eingeblendet), der Auftrag, der Anfang von `PROTOKOLL.md` (Abschnitte 1 bis 3 in Teilen), in `versuche/` die Liste und ganz `V-C12-moonshot-einheitlicher-hebel.md`, `V-C12-reste-gleichung-mod-d.md`, `V-C12-resttest-direkt.md`, `V-E11-C12-pfadraeume.md`, `V-BA-beweisarchitektur.md`. Ganz: `fable-beweisarchitektur.md`, `codex-astra-e11-c12-f2.md`, `opus-moonshot-c12.md`, `chatgpt-c12-lemma-b.md`. In Teilen: `chatgpt-c12-f2-e11-hebel.md` (Tabelle, §§1–3). Nicht gelesen: `opus-c12-resttest.md`, `antigravity-c12-reste.md` und `codex-astra-e11-u2-luecke.md` (nur über Opus' Tabelle und die Versuchsnotizen), `STATUS.md`, `LOG.md`, `pruefvermerke/`, `archiv/`.

**Offenlegung.** Aus dem Projektgedächtnis war nichts eingeblendet. Die Restliste, d_Ω = q_Ω = 1 und der Punktzerfall sind übernommen. Ein Rechenfehler unterwegs: Die erste Fassung von `datensatz.py` benutzte die nichtlineare `reduce` und meldete die Katalogverfahren fälschlich als nicht punktdirekt; das ist behoben und oben vermerkt.

**Verbrauch.** Eine Claude-Code-Sitzung, keine Subagenten, keine Fremdmodell-Anfragen, kein Lean-Bau. Rechenblöcke: jeder unter einer Minute.

**Gescheiterte Ansätze.** `versuche/V-C12-neuer-ansatz-global.md`.
