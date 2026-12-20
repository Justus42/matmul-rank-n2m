Außerhalb der Stufen, ungeprüft, kein Status.

# A₁₀, Nichtinzidenz: rahmenfreie Fassung, Lemma über reine Pfade, Eigenlinie, dritte Relation

Autor: Claude Code, Sitzung zum Auftrag `fable-a10-nichtinzidenz`. Datum: 20.12.2026. Auftrag: `erkundung/a10-a12/auftrag-fable-a10-nichtinzidenz.md`. Lesestand: `main` bei `cfad04e` (Merge von Pull Request 1680); die Auftragsdatei selbst kam mit `f94cff0b08f5c392dc7e4e0f721bc679da100208` hinzu. Keine Subagenten, keine Fremdmodell-Anfrage. Eingeblendet war nur `CLAUDE.md` und die Auftragsnachricht.

**Belegarten.** *hergeleitet* (eigener Beweis in diesem Text), *nachgerechnet* (eigenes Programm, Anhang A), *übernommen* (mit Quelle; nicht neu geprüft).

## 0. Ergebnis zuerst

**Einen Weg durch die Nichtinzidenz habe ich nicht gefunden.** Der Zweig (f) bleibt offen. Ich habe auch keinen Beweis, dass es keinen Weg gibt. Was vorliegt, sind fünf Teilergebnisse und zwei Negativbefunde.

1. **Abgleich mit dem Bestand (übernommen).** Die Bestandsaufnahme nennt für (f) kein Werkzeug. Es gibt aber eines, das in der Landkarte vom 14.12. noch fehlt: `erkundung/char2-allgemein/chatgpt-a10-defekttraeger.md` (im Folgenden DT) mit der Gegenlesung `opus-gegenlesung-a10-defekttraeger.md` (Leserurteil „trägt“). DT schließt nichtinzidente Vierpunktträger aus und schränkt Fünfpunktträger stark ein. Dieser Bericht baut darauf auf.
2. **Rahmenfreie Fassung (hergeleitet, §2).** Der Operatordefekt D hängt nicht von der Normierungsform X₀ ab. Für jede Linearform g ist ker(π_g, π_gT, π_gN) = A_g⁻¹(D). Die Stelle ω liegt immer in ker B_{n_ω}; „Nichtinzidenz“ heißt nur, dass dieser Raum außer den Blöcken auf L_ω noch die eine Richtung A_{n_ω}⁻¹k enthält.
3. **Lemma über reine Pfade (hergeleitet, §3).** Ein Vektor v ∈ 𝒱 mit v, Tv, Nv ∈ Q⊗W liegt im Block X_Q, außer wenn der Defektträger K kollinear ist und Q auf der Defektgeraden L_D liegt. Folgen:
   - Ist K **nicht kollinear**, so ist die Blockzerlegung kanonisch, und die Nichtinzidenz lässt sich durch keine andere Wahl der Y-Stellen beseitigen.
   - Ist K **kollinear** (beliebig viele Punkte), so trägt jeder Punkt Q von L_D einen „virtuellen“ Vektor mit reinem Pfad. Eine nichtinzidente Stelle ist dann genau eine Stelle, die den virtuellen Punkt Q_ω = L_D ∩ L_ω benutzt. Das Dreipunkt-Lemma gilt für virtuelle Punkte wörtlich.
4. **Eigenlinie (hergeleitet, §4).** Hat eine nichtinzidente Stelle genau zwei Trägerpunkte auf ihrer Rohgeraden, so ist k gemeinsamer Eigenvektor von T und N, und die beiden Wurzeln sind die Parameter dieser zwei Punkte. Das gilt für jeden kollinearen Defektträger (DT hatte es für drei Punkte) und für jeden nichtkollinearen mit dim S_K = 4, insbesondere für |K| = 4 (dort auf gewöhnlichen Rohgeraden). Ist k kein gemeinsamer Eigenvektor, so hat in diesen Fällen jede nichtinzidente Stelle mindestens drei Trägerpunkte auf ihrer Geraden, also mindestens |K| + 3 insgesamt.
5. **Dritte Relation (hergeleitet, §5).** Im Haushalt U8 gelten die Z7-Gleichungen an jedem Block außerhalb von K für den **ganzen** dreidimensionalen Kern der elf Ω-Paare, auch wenn es nichtinzidente Stellen gibt. Die Landkarte benutzt nur einen zweidimensionalen Teilraum und verlangt Geradenlage.
6. **Positivkontrolle (nachgerechnet, §6).** In allen acht untersuchten Verfahren der Pappus-Familie (m = 13 bis 27, über Q) ist D = 0, jede Ω-Stelle ist inzident mit genau drei Trägerpunkten, es gibt genau drei Wurzeln, und auf Y haben alle rechten Faktoren Rang eins. Der Haushalt mit D ≠ 0 ist also in keinem bekannten A-Profil realisiert.
7. **Negativbefund 1 (nachgerechnet, §7).** „D = 0“ ist kein Prinzip, das für jede minimale Zerlegung gilt: Das Hopcroft–Kerr-Verfahren für ⟨3,2,8⟩ (40 Produkte) hat auf einer allgemeinen Geraden einen eindimensionalen Defekt.
8. **Negativbefund 2 (hergeleitet, §7).** Substitution und Quotientenabstieg auf dem Defektträger liefern keinen Widerspruch. Bei drei eindimensionalen Defektblöcken ist der Abstieg auf ⟨3,2,8⟩ genau scharf (40 ≤ 40).

**Was das leistet.** (f) zerfällt jetzt nach der Geometrie von K und nicht mehr nach der Trägergröße einzelner Stellen (§8). Im kollinearen Fall ist die Unterscheidung „inzident / nichtinzident“ unnötig: Man rechnet mit den Y-Punkten und den virtuellen Punkten auf L_D. Im nichtkollinearen Fall ist sie echt.

**Was fehlt.** Ein Ausschluss von U8 oder auch nur von (f). Offen bleiben insbesondere: K kollinear ohne Eigenlinie mit mindestens drei Geradenpunkten je nichtinzidenter Stelle; K kollinear mit Eigenlinie und mindestens vier aktiven virtuellen Punkten; K nicht kollinear mit dim S_K ≥ 5 oder mit mindestens drei Geradenpunkten.

## 1. Rahmen und Bezeichnungen

**übernommen (AF = `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md`, §§2–4; U = `chatgpt-a10-ungerade.md`, §§1–3).** A₁₀, SC/FE-Rahmen, L = 18.

- A = F³ (linke Punktvektoren), W = F¹⁰ = (A⊗H_c) ⊕ Fg mit H_c = F³, E = A⊗W.
- 𝒱 ⊂ E, dim 𝒱 = 19, ist der Annihilator des Syzygienraums 𝒳 (neun Koszul-Syzygien und zwei Relationslifts).
- Für jede Stelle: z = a⊗q, l = b⊗q − a⊗p, n^row = −b⊗p in 𝒱 (AF (18)); T, N ∈ End(𝒱) mit Tz = l, Nz = n^row (AF (20)).
- 𝒱 = ⊕_P X_P über die Y-Punkte, X_P ⊂ 𝒱_P, T und N blocktreu (AF (21)–(23)). Y-Punkte sind mit P₀ = 1 normiert.
- Auf Ω: q = (a⊗h_ω, x), p = (−b⊗h_ω, y), h_ω ≠ 0, und die binäre Identität F_i(sa+tb)·h_ω = ℓ_i(sa+tb)(sx − ty) (AF (13)).
- Für g ∈ A* ist π_g die Kontraktion des ersten Faktors mit g und A_g = ⊕_P g(P)·id auf X_P. Es gilt π_g = π₀A_g, und A_g vertauscht mit T und N (U §2.2). π₀ gehört zu g = e₀*.
- B = (π₀, π₀T, π₀N), D = ker B, u_Ω = 9 − dim D ∈ {8, 9} (U (5), (9)).
- n_ω = a_ω × b_ω, L_ω die Rohgerade, A_{n_ω}z_ω ∈ D (U (19)). Bei D = Fk: A_{n_ω}z_ω = s_ωk, blockweise (n_ω·P)z_{ω,P} = s_ωk_P (U (20)). K = {P : k_P ≠ 0}.

**Eigene Schreibweisen.**
- Λ_ω ⊂ A ist der zweidimensionale Vektorraum der Geraden L_ω, also span(a_ω, b_ω).
- Für v ∈ 𝒱 heißt Φ_v(s,t) = s²v + st·Tv + t²Nv der **Pfad** von v. Für eine Stelle ist Φ_{z} = (sa+tb)⊗(sq−tp) (AF (19)).
- v hat **reinen Pfad bei Q** (Q ein Punkt der Ebene, nicht notwendig Y-Punkt), wenn v, Tv, Nv ∈ Q⊗W.
- η_ω(u) = (u⊗h_ω, G_ω(u)) für u ∈ Λ_ω, wobei G_ω die Linearform auf Λ_ω mit G_ω(a) = x, G_ω(b) = −y ist. Dann q = η_ω(a), p = −η_ω(b), und Φ_{z_ω}(s,t) = λ⊗η_ω(λ) mit λ = sa + tb.
- ρ_x bezeichnet die binäre Linearform s − xt. Der **Parameter** eines Punktes Q ∈ L_ω ist das x mit Q ∝ λ(x,1) = xa_ω + b_ω. Der Punkt a_ω selbst hätte den Parameter ∞. Er ist kein Y-Punkt (FE) und im allgemeinen Rahmen auch kein virtueller Punkt (a_ω wandert unter der Scherung auf L_ω, die Punkte aus §3 nicht); alle unten auftretenden Parameter sind deshalb endlich.
- t_ω ist die Zahl der Trägerpunkte von z_ω auf L_ω, r_ω die Zahl aller Trägerpunkte.

**hergeleitet (Hilfssatz H1).** Für jeden Punkt Q gilt 𝒱 ∩ (Q⊗W) = 𝒱_Q = {Q⊗(Q⊗h, x) : F_i(Q)·h = ℓ_i(Q)x}.
*Beweis.* Die Inklusion ⊇ steht in der Opus-Gegenlesung zu DT, §1. Umgekehrt sei Q⊗w ∈ 𝒱 mit w = (σ, x), σ ∈ A⊗H_c. Die Koszul-Syzygie zu e ∈ A und θ ∈ H_c* wertet sich zu det(Q, θ⌟σ, e) aus. Sie verschwindet für alle e, also ist θ⌟σ für jedes θ ein Vielfaches von Q, also σ = Q⊗h. Die beiden Relationslifts geben dann ℓ_i(Q)x − F_i(Q)·h = 0. □

**hergeleitet (Hilfssatz H2).** Der Kern der H-Projektion pr_H : 𝒱 → A⊗A⊗H_c ist Fg_* mit g_* = P_*⊗(0, 1).
*Beweis.* Ein Vektor ohne H-Anteil hat die Form u⊗(0,1) mit u ∈ A. Die Koszul-Syzygien töten ihn. Die beiden Lifts geben ℓ₁(u) = ℓ₂(u) = 0, also u ∝ P_*. □

## 2. Der Defekt ohne Normierungsform

**hergeleitet (Satz 1).** Für g ∈ A* sei B_g = (π_g, π_gT, π_gN) und D_g = ker B_g. Dann gilt

 D_g = {v ∈ 𝒱 : v, Tv, Nv ∈ ker(g)⊗W} = {v ∈ 𝒱 : A_gv ∈ D}.

*Beweis.* π_g(u⊗w) = g(u)w gibt die erste Gleichung. Wegen π_g = π₀A_g und der Vertauschbarkeit ist B_g(v) = B(A_gv). □

**hergeleitet (Folgerungen).**
- (1a) Verschwindet g an keinem Y-Punkt, so ist A_g invertierbar und D_g = A_g⁻¹D. Insbesondere ist dim D_g = dim D, und der Träger ist derselbe. Die Zahl dim D und die Punktmenge K hängen also nicht von der Wahl der Normierungsform X₀ ab. (T, N und 𝒱 hängen ohnehin nicht von ihr ab, weil z = a⊗q unter (a, q) ↦ (ca, q/c) fest bleibt.)
- (1b) Für eine Gerade L mit Gleichung g gilt D_g = ⊕_{P∈L} X_P ⊕ D′ mit D′ = {v ∈ ⊕_{P∉L} X_P : A_gv ∈ D}. Bei D = 0 ist D′ = 0. Bei D = Fk ist D′ = F·A_g⁻¹k, falls K ∩ L = ∅, und sonst D′ = 0. Dabei bedeutet A_g⁻¹k = Σ_{P∈K} k_P/g(P).
- (1c) Für jede Ω-Stelle ist z_ω ∈ D_{n_ω}, denn z, l, n^row liegen in Λ_ω⊗W. Das ist U (19). Mit (1b) folgt U (20): z_ω = (Anteil in ⊕_{P∈L_ω} X_P) + s_ω·A_{n_ω}⁻¹k, und s_ω ≠ 0 verlangt K ∩ L_ω = ∅.

**Lesart.** Die Aussage „z_ω, Tz_ω, Nz_ω liegen in Λ_ω⊗W“ gilt immer. Inzidenz ist die stärkere Aussage, dass z_ω Summe von Blockvektoren auf L_ω ist. Sie kann nur scheitern, wenn die Blöcke abseits von L_ω eine Kombination mit Pfad in Λ_ω⊗W haben. Bei eindimensionalem D gibt es genau eine solche Kombination je Gerade, nämlich A_{n}⁻¹k.

## 3. Reine Pfade und die Zweiteilung nach K

**hergeleitet (Satz 2, reine Pfade).** Sei Q ein Punkt und v ∈ 𝒱 mit reinem Pfad bei Q.
- (a) Ist D = 0, so ist Q ein Y-Punkt und v ∈ X_Q (oder v = 0).
- (b) Ist D = Fk, so tritt genau einer der Fälle ein:
  - v ∈ X_Q;
  - K ist kollinear, Q liegt auf der Geraden L_D durch K, Q ∉ K, und v = v_Q + c·A_{g₁}⁻¹k mit v_Q ∈ X_Q, c ≠ 0 und einer beliebigen Linearform g₁ mit g₁(Q) = 0, die auf L_D nicht identisch verschwindet.
- (c) Umgekehrt: Ist K kollinear, so hat für jeden Punkt Q ∈ L_D ∖ K der Vektor v_D(Q) := A_{g₁}⁻¹k reinen Pfad bei Q. Er ist bis auf einen Skalar von g₁ unabhängig.

*Beweis.* v hat reinen Pfad bei Q genau dann, wenn v ∈ D_g für alle g aus dem zweidimensionalen Raum Q^⊥ = {g : g(Q) = 0} gilt, nach Satz 1 also A_gv ∈ D für alle diese g.
(a) Dann ist g(P)v_P = 0 für alle g ∈ Q^⊥ und alle P, also v_P = 0 für P ≠ Q.
(b) Es gibt eine Linearform c auf Q^⊥ mit A_gv = c(g)k. Ist c = 0, so folgt v ∈ X_Q wie in (a). Sonst sei g₀ ≠ 0 mit c(g₀) = 0 und g₁ mit c(g₁) = 1. Aus g₀(P)v_P = 0 folgt, dass der Träger von v auf der Geraden L₀ = {g₀ = 0} liegt; sie geht durch Q. Aus g₁(P)v_P = k_P folgt für P ∈ K: g₁(P) ≠ 0 und v_P ≠ 0, also P ∈ L₀ und P ≠ Q. Für P ∉ K, P ≠ Q, P ∈ L₀ ist g₁(P) ≠ 0 (g₁ verschwindet auf L₀ nur in Q), also v_P = 0. Damit K ⊂ L₀ ∖ {Q} und v = v_Q + A_{g₁}⁻¹k.
(c) Q^⊥ wird von g₁ und der Geradengleichung n_D von L_D aufgespannt. Für g = αg₁ + βn_D ist A_g v_D(Q) = αk + β Σ_K n_D(P)k_P/g₁(P) = αk ∈ D. Zwei zulässige g₁ unterscheiden sich um einen Skalar und ein Vielfaches von n_D, das auf K verschwindet. □ (Die Rechenschritte sind als (I2) nachgerechnet.)

**hergeleitet (Folgerung 2a, K nicht kollinear).** Die Blöcke sind dann kanonisch: X_Q = {v : v, Tv, Nv ∈ Q⊗W} für jeden Punkt Q. Eine andere Wahl der Y-Punkte und ihrer Blöcke bei festen Ω-Stellen und festem Raum der Pfade ist nicht möglich (innerhalb eines Blocks bleibt nur die Wahl der Eigenbasis). Die Zahlen s_ω sind Invarianten.

**hergeleitet (Folgerung 2b, K kollinear).** Für eine nichtinzidente Stelle ist L_ω ≠ L_D (wegen K ∩ L_ω = ∅), der Schnittpunkt Q_ω = L_D ∩ L_ω liegt nicht in K, und n_ω ist ein zulässiges g₁. Also

 z_ω = Σ_{P∈L_ω} z_{ω,P} + s_ω·v_D(Q_ω),

und jeder Summand hat reinen Pfad an einem Punkt von L_ω. Die Nichtinzidenz ist hier „Inzidenz am virtuellen Punkt Q_ω“. Die Kurve Q ↦ v_D(Q) ist in den Koordinaten (k_P)_{P∈K} die Kurve (1/g_Q(P))_P, also eine rationale Normkurve vom Grad |K| − 1 in ⊕_{P∈K} Fk_P; bei |K| = 3 ist es der Kegelschnitt aus DT (D5).

**hergeleitet (Satz 3, Dreipunkt-Lemma für reine Pfade).** Sei z_ω = v₁ + … + v_r mit v_j ≠ 0 und reinem Pfad an paarweise verschiedenen Punkten Q_j ∈ L_ω. Dann ist r ≥ 3. Ist r = 3 und sind x₁, x₂, x₃ die Parameter der Q_j, so gilt

 Φ_{v_j} = c_j·ρ_{x_k}ρ_{x_l}·Q_j⊗η_ω(Q_j), c_j ≠ 0, {j,k,l} = {1,2,3}.

Insbesondere ist jedes v_j gemeinsamer Eigenvektor von T und N mit dem Wurzelpaar {x_k, x_l}, und sein H-Anteil hat die Richtung h_ω.

*Beweis.* Nach H1 ist Φ_{v_j} = Q_j⊗(Q_j⊗𝐡_j, 𝐱_j) mit H_c-wertigen binären Quadriken 𝐡_j und skalaren 𝐱_j, und F_i(Q_j)·𝐡_j = ℓ_i(Q_j)𝐱_j koeffizientenweise. Der H-Anteil von Φ_{z_ω} = λ⊗η_ω(λ) ist λ⊗λ⊗h_ω. Also Σ_j Q_j⊗Q_j⊗𝐡_j = λ⊗λ⊗h_ω.
Die drei Koeffizienten a⊗a, a⊗b + b⊗a, b⊗b von λ⊗λ sind unabhängig. Kontrahiert man H_c mit einem Funktional, das h_ω auf 1 abbildet, so liegen sie im Spann der Q_j⊗Q_j. Das verlangt r ≥ 3.
Bei r = 3 bilden die Q_j⊗Q_j eine Basis der symmetrischen Tensoren in Λ_ω⊗Λ_ω, in jeder Charakteristik. Die Lagrange-Darstellung λ⊗λ = Σ_j c_jρ_{x_k}ρ_{x_l}Q_j⊗Q_j (nachgerechnet, (I4)) gibt 𝐡_j = c_jρ_{x_k}ρ_{x_l}h_ω.
Für Q_j ≠ P_* ist ein ℓ_i(Q_j) ≠ 0, also 𝐱_j = c_jρ_{x_k}ρ_{x_l}·F_i(Q_j)·h_ω/ℓ_i(Q_j) = c_jρ_{x_k}ρ_{x_l}G_ω(Q_j) nach AF (13). Höchstens ein Q_j ist P_*. Für ihn folgt die Formel aus dem Ergänzungsanteil der Summe: Σ_j 𝐱_jQ_j = G_ω(λ)λ, und dieselbe Gleichung gilt mit c_jρ_{x_k}ρ_{x_l}G_ω(Q_j) an Stelle von 𝐱_j (Anwendung von u⊗u′ ↦ G_ω(u′)u auf die Lagrange-Darstellung). □

Für Y-Blöcke ist das das bekannte Dreipunkt-Lemma (übernommen: P §1, FP §1 laut Landkarte §1.2). Neu ist nur, dass es Blockzugehörigkeit nicht braucht, sondern reine Pfade.

## 4. Eigenlinie

Sei D = Fk, S_K = span{P⊗P : P ∈ K} und d = dim span(K) ∈ {2, 3}. Für eine Linearform n, die auf K nirgends verschwindet, sei Q_n = {σ ∈ S_K : n⌟σ = 0}. Die Kontraktion P⊗P ↦ n(P)P bildet S_K auf span(K) ab, also dim Q_n = dim S_K − d.

**übernommen (DT (D2), (D3)).** t_ω ≥ 3 − dim Q_n für jede nichtinzidente Stelle. Bei kollinearem K ist dim Q_n = 1, also t_ω ≥ 2.

**hergeleitet (Satz 4, K kollinear).** Sei K kollinear mit beliebig vielen Punkten und ω nichtinzident mit t_ω = 2, Trägerpunkte S₁, S₂ ∈ L_ω mit Parametern x₁, x₂. Dann gilt
- Tk = −(x₁+x₂)k und Nk = x₁x₂k;
- Q_ω ∉ {S₁, S₂}, und Φ_{v_D(Q_ω)} ist ein Vielfaches von ρ_{x₁}ρ_{x₂}·Q_ω⊗η_ω(Q_ω);
- die Blockanteile sind Φ_{z_{ω,S₁}} = c₁ρ_{x₂}ρ_{x_Q}·S₁⊗η_ω(S₁) und entsprechend für S₂, mit x_Q dem Parameter von Q_ω.

*Beweis.* Nach Folgerung 2b ist z_ω Summe von Vektoren mit reinem Pfad bei S₁, S₂ und Q_ω. Wäre Q_ω ∈ {S₁, S₂}, so blieben nur zwei Punkte, gegen Satz 3. Satz 3 mit r = 3 gibt die Form der drei Pfade. Also ist v_D(Q_ω) = A_{n_ω}⁻¹k gemeinsamer Eigenvektor mit dem Wurzelpaar {x₁, x₂}. Weil A_{n_ω} mit T und N vertauscht, gilt dasselbe für k. □

DT §3.3 ist der Fall |K| = 3. Der Satz gilt auch auf Sondergeraden durch P_* und ohne Annahmen an Blockdimensionen.

**hergeleitet (Satz 5, K nicht kollinear, dim S_K = 4).** Sei dim Q_n = 1 mit d = 3. Das ist der Fall bei |K| = 4 und bei „mindestens drei kollineare Punkte und ein weiterer“. Sei ω nichtinzident mit t_ω = 2 (Parameter x₁, x₂) und P_* ∉ L_ω. Dann gilt wieder Tk = −(x₁+x₂)k, Nk = x₁x₂k. Bei |K| = 4 hat außerdem der H-Anteil von k an jedem P ∈ K die Richtung h_ω.

*Beweis.* Setze e = A_{n_ω}⁻¹k. Der H-Anteil von Φ_e ist κ = Σ_{P∈K} P⊗P⊗𝐡_P/n_ω(P). Seine Kontraktion mit n_ω ist der H-Anteil von π₀Φ_k = 0. Also κ ∈ Q_n⊗H_c⊗(binäre Quadriken), und wegen dim Q_n = 1 ist κ = σ⊗𝐡̃ mit einem festen σ ∈ Q_n.
Sei ψ ein Funktional auf den symmetrischen Tensoren von Λ_ω⊗Λ_ω, das S₁⊗S₁ und S₂⊗S₂ tötet. Dann ist ψ(λ⊗λ) = cρ_{x₁}ρ_{x₂} mit c ≠ 0. Der H-Anteil der Pfadgleichung Φ_{z_ω} = Φ_{z_{ω,S₁}} + Φ_{z_{ω,S₂}} + s_ωΦ_e lautet λ⊗λ⊗h_ω = S₁⊗S₁⊗𝐡₁ + S₂⊗S₂⊗𝐡₂ + s_ωκ. Anwendung von ψ gibt cρ_{x₁}ρ_{x₂}h_ω = s_ωψ(σ)𝐡̃. Die linke Seite ist nicht null, also ψ(σ) ≠ 0 und 𝐡̃ ∝ ρ_{x₁}ρ_{x₂}h_ω. Bei |K| = 4 sind die P⊗P unabhängig, also ist dann jedes 𝐡_P ein Vielfaches von ρ_{x₁}ρ_{x₂}h_ω.
Damit ist pr_H(Te + (x₁+x₂)e) = 0 und pr_H(Ne − x₁x₂e) = 0. Beide Vektoren liegen in Λ_ω⊗W (wegen A_{n_ω}e = k ∈ D und Satz 1) und nach H2 in Fg_*. Wegen P_* ∉ L_ω sind sie null. Also ist e gemeinsamer Eigenvektor und damit auch k = A_{n_ω}e. □

**hergeleitet (Folgerungen).**
- (4a) Ist k kein gemeinsamer Eigenvektor von T und N, so gilt t_ω ≥ 3 und r_ω ≥ |K| + 3 für jede nichtinzidente Stelle (bei kollinearem K) bzw. für jede nichtinzidente Stelle auf einer gewöhnlichen Geraden (bei dim S_K = 4, d = 3). Die untere Grenze für nichtinzidente Träger steigt damit von 5 (DT) auf 6, sobald k keine Eigenlinie ist.
- (4b) Ist k gemeinsamer Eigenvektor mit Wurzeln y₁ ≠ y₂ (verschieden wegen der Diagonalisierbarkeit der Begleitmatrix, DT §3.3), so liegen bei jeder nichtinzidenten Stelle mit t_ω = 2 die beiden Geradenpunkte an den Parametern y₁ und y₂. Das Wurzelpaar ist global, die Bedingung koppelt also alle solchen Stellen.
- (4c) Im Eigenlinienfall mit kollinearem K haben alle v_D(Q) den Pfad ρ_{y₁}ρ_{y₂}·(fester Vektor). Der Raum ⊕_{P∈K} Fk_P ist dann ein „Geradenblock“: |K| Dimensionen, 2|K| Y-Stellen, aber an jedem Punkt von L_D ein verwendbarer reiner Vektor. Die Wahl der |K| Punkte ist nicht kanonisch (bei eindimensionalen Blöcken ist das DTs Austauschlemma).

## 5. Die dritte Relation

**übernommen (U (7)).** Zu jeder Ω-Stelle gibt es v_ω, ẑ_ω ∈ 𝒱 mit Bv_ω = (0, q_ω, −p_ω) und Bẑ_ω = (q_ω, −p_ω, 0).

**hergeleitet.** Sei (σ_ω, τ_ω) irgendeine Fortsetzung der zu (a_ω, b_ω) dualen Basis von Λ_ω* auf A. Dann kann man ẑ_ω = A_{σ_ω}z_ω und v_ω = A_{τ_ω}z_ω wählen. (Für τ = (e_i* − a_{ω,i}e₀*)/c_{ω,i} ist das U (6); σ = e₀* − b₀τ.) Für einen Y-Punkt P ∈ L_ω sind (σ_ω(P), τ_ω(P)) die Koordinaten von P in der Basis (a_ω, b_ω).

**hergeleitet (Satz 6).** Sei R_pair = {c ∈ F^Ω : Σ_ω c_ω(q_ω, p_ω) = 0}, dim R_pair = 11 − u_Ω. Für jedes c ∈ R_pair und jeden Y-Punkt P ∉ K gilt

 Σ_{ω : P ∈ L_ω} c_ω σ_ω(P) z_{ω,P} = 0 und Σ_{ω : P ∈ L_ω} c_ω τ_ω(P) z_{ω,P} = 0.

An den Punkten P ∈ K gelten beide Gleichungen modulo Fk_P.

*Beweis.* B(Σ c_ωẑ_ω) = Σ c_ω(q_ω, −p_ω, 0) = 0, also Σ c_ωẑ_ω ∈ D, ebenso für v_ω. Die Blockkomponente bei P liegt in Fk_P, also ist sie null für P ∉ K. Für P ∉ K ist z_{ω,P} ≠ 0 nur möglich, wenn P ∈ L_ω (U (20)). □

**Einordnung.** In U8 ist R_pair dreidimensional. Die Landkarte (§1.3, §5 Punkt 2) wählt einen zweidimensionalen Teilraum, auf dem die Liftsumme ganz verschwindet, und setzt Geradenlage voraus („Z7 in der alten Form benötigt Geradenlage“, Zeile (f)). Satz 6 sagt: Außerhalb von K braucht man beides nicht. Jeder Block außerhalb von K unterliegt drei Relationen statt zwei, und das auch im Zweig (f). An eindimensionalen Blöcken in K entsteht keine Bedingung.

**nachgerechnet (Vorzeichen und Gewichte).** In den Verfahren aus §6 ist D = 0, und Satz 6 ist dort die gewöhnliche Z7-Aussage für alle Blöcke. `labor.py` prüft beide Gleichungen mit den Gewichten σ_ω(P), τ_ω(P) für eine Basis von R_pair und jeden Block: In allen zehn Läufen sind sie erfüllt. Mit absichtlich falschem Gewicht (σ² statt σ) schlägt die Prüfung fehl. Das belegt die Schreibweise, nicht den Fall D ≠ 0.

**hergeleitet (Beispiel für die Wirkung).** Sei P ∉ K und Ω_P die Menge der Stellen mit z_{ω,P} ≠ 0. Ist |Ω_P| = d_P, so sind die z_{ω,P} unabhängig, und es folgt c_ω = 0 für alle c ∈ R_pair und alle ω ∈ Ω_P. Ist |Ω_P| = d_P + 1, so haben für jedes c alle ω ∈ Ω_P mit c_ω ≠ 0 denselben Parameter von P. Bei zwei Relationen steht das sinngemäß im Dreipunktkern (K §1.7 laut Landkarte); mit drei Relationen wird der Träger von R_pair entsprechend kleiner.

## 6. Positivkontrolle an der Pappus-Familie

**nachgerechnet (Anhang A, `labor.py`).** Das Programm baut für eine Zerlegung von ⟨3,2,m⟩ den Raum der Pfade, die Punktblöcke, B, D, die Ω-Paare und die Blockanteile jeder Ω-Stelle. Es rechnet exakt modulo einer Primzahl (für die Dateien über Q modulo 1000003), mit zufälliger Basis des mittleren Index und zufälliger Normierungsform.

| Datei (unter `erkundung/steigung-fuenf/pappus/`) | m, r | dim 𝒱 | \|Ω\| | u_Ω | dim V∞ | dim D | Träger je Ω-Stelle | Wurzelklassen (m_β, δ_β) | Blöcke mit skalarem T, N |
|---|---|---:|---:|---:|---:|---:|---|---|---|
| 3x2x13-r64-q-from13 / -from3 / -from11 | 13, 64 | 25 | 14 | 12 | 12 | 0 | 3, alle auf L_ω | (17,5), (17,5), (16,4) | 10 von 10 |
| 3x2x14-r69-q-m7 | 14, 69 | 27 | 15 | 13 | 13 | 0 | 3, alle auf L_ω | (18,5) dreimal | 13 von 14 |
| 3x2x15-r74-q | 15, 74 | 29 | 16 | 14 | 14 | 0 | 3, alle auf L_ω | (20,6), (19,5), (19,5) | 9 von 9 |
| 3x2x16-r79-q | 16, 79 | 31 | 17 | 15 | 15 | 0 | 3, alle auf L_ω | (21,6), (21,6), (20,5) | 10 von 10 |
| 3x2x25-r123-q-f27 | 25, 123 | 48 | 27 | 23 | 23 | 0 | 3, alle auf L_ω | (32,9) dreimal | 12 von 12 |
| 3x2x27-r133-q-g2 | 27, 133 | 52 | 29 | 25 | 25 | 0 | 3, alle auf L_ω | (35,10), (35,10), (34,9) | 10 von 10 |

In allen Läufen: dim(Pfadraum) = dim 𝒱 = r − 3m, 𝒱 = ⊕X_P direkt, jede Y-Faser hat 2d_P Stellen, u_Ω = dim V∞ − dim D, Σδ_β = 2m − u_Ω, und alle rechten Faktoren auf Y haben Rang eins. Der Kern der Ω-Paare hat die Dimension |Ω| − u_Ω, also 2 für m = 13 bis 16 und 4 für m = 25, 27. Zwei Kontrollläufe (anderer Startwert; Datei über GF(13)) geben für m = 13 dieselben Zahlen.

**hergeleitet (Lesart).** Das Gerüst aus AF und U (Blockzerlegung, Begleitmatrix, u_Ω = dim V∞ − dim D, Korangsumme) ist an echten A-Profilen bestätigt, soweit die Zahlen reichen. Die Familie liegt vollständig im Chart „D = 0, reine Dreipunktträger“. Sie hat genau drei Wurzeln β₁, β₂, β₃; nach Satz 3 trägt ein Punkt mit Parameter β_i auf einer Rohgeraden Eigenvektoren zum Wurzelpaar {β_j, β_k}. Deshalb sind T und N auf (fast) allen Blöcken skalar.

**Folgerung für die Frage.** Ein Argument, das D ≠ 0 für alle A-Profile ausschließt, würde von keinem bekannten Verfahren widerlegt. Ein Argument, das R3 mit D = 0 ohne Benutzung von m ausschließt, wäre falsch.

## 7. Zwei Negativbefunde

**nachgerechnet (`defekt_allgemein.py`).** Für die Hopcroft–Kerr-Verfahren in `verfahren/` ist dim{v : v, Tv, Nv ∈ ker(f)⊗W} bei zufälligem f gleich 0 für m = 5, 6, 7 und gleich 1 für m = 8 (r = 40, |Ω| = 8, u_Ω = 7). Das Verfahren für m = 8 ist minimal (B-038). Ein Defekt auf der allgemeinen Geraden kommt in minimalen Zerlegungen also vor. Die Verfahren sind keine A-Profile; die Blocktheorie habe ich dort nicht geprüft.

**hergeleitet (Quotientenprobe).** Für eine Menge 𝒮 von Y-Punkten sei W_𝒮 = Σ_{P∈𝒮} π₀X_P und d_𝒮 = Σ_{P∈𝒮} d_P. Der Raum ⊕_{P∈𝒮} X_P besteht aus Vektoren, deren Pfad in A⊗W_𝒮 liegt. Der Quotientenabstieg (übernommen: `chatgpt-m10-12-quotientenangriff.md`, Lemma 1; nachvollzogen in `opus-roentgen-pappus.md`, §1) gibt

 R(⟨3,2,10 − dim W_𝒮⟩) ≤ 49 − 3·dim W_𝒮 − d_𝒮.

Mit R(⟨3,2,m′⟩) = 5m′ für 3 ≤ m′ ≤ 8 folgt d_𝒮 ≥ 2(d_𝒮 − dim W_𝒮) + 1. Für 𝒮 = K ist d_K − dim W_K ≥ 1 (die Relation Σ_K π₀k_P = 0), also d_K ≥ 3. Das ist die bekannte Aussage |K| ≥ 3. Bei drei eindimensionalen Defektblöcken ist die Ungleichung scharf: Es entstünde ein Verfahren für ⟨3,2,8⟩ mit genau 40 Produkten. Kein Widerspruch.

Beide Ansätze sind in `versuche/V-A10-F-defektfreiheit.md` abgelegt, zusammen mit einem dritten (Trägerschranke über die Θ-Matrix).

## 8. Vorschlag: Zweig (f) nach K ordnen

**hergeleitet (aus §§2–5).** Die Wurzel U8 lässt sich so teilen, dass (f) kein eigener Ast mehr ist.

```text
U8 (D = Fk, R_pair dreidimensional; Satz 6 gilt überall außerhalb von K)
├── K kollinear auf L_D  (Y-Punkte und virtuelle Punkte auf L_D; Satz 3 gilt für beide)
│   ├── k gemeinsamer Eigenvektor: Geradenblock mit Wurzelpaar {y₁, y₂}
│   │   ├── eindimensionale Defektblöcke, höchstens drei aktive virtuelle Punkte → DT §4 (Austausch, zurück auf Geradenlage)
│   │   └── sonst → offen
│   └── k kein gemeinsamer Eigenvektor: jede Stelle mit s_ω ≠ 0 hat t_ω ≥ 3 → offen
└── K nicht kollinear (Blöcke kanonisch, s_ω invariant)
    ├── dim S_K = 4: wie oben, Eigenvektor oder t_ω ≥ 3 (gewöhnliche Geraden) → offen
    └── dim S_K ≥ 5: nur t_ω ≥ 3 − dim Q_n → offen
```

Stellen mit s_ω = 0 sind in jedem Ast zugelassen. Der alte Ast „alle Träger auf den Geraden“ in U8 ist der Fall, dass kein virtueller Punkt und kein Vektor A_n⁻¹k benutzt wird.

**Empfehlung, kein Ergebnis.** Der nächste enge Schritt ist der kollineare Eigenlinienfall. Dort sind nach (4b) die Parameter aller Zweipunktstellen festgelegt, nach DT §3.4 teilt jede Rohgerade mit h_ω ∝ h_D die Kubik κ·h_D, und nach Satz 6 stehen außerhalb von K drei Relationen bereit. Ob das zusammen mit dem Schlupf Σε_β = 2 einen Widerspruch gibt, habe ich nicht entschieden.

## 9. Reichweite in Charakteristik 2

**hergeleitet.** Die Sätze 1, 2 und 6 benutzen nur die Blockzerlegung, A_g, die Definition von D und U (7), (20). Sie gelten wörtlich in jedem Zweig, in dem dieser Rahmen und dim D ≤ 1 gelten, also auch in C18-8 und C17-8, soweit die Landkarte §1.1 die charakteristikfreie Wurzel trägt (dort als bedingt ausgewiesen). Satz 3 und Satz 4 benutzen zusätzlich H1 und AF (13) und teilen nie durch zwei; sie gelten bei L = 18 in jeder Charakteristik. Bei L = 17 gibt es nur eine gemischte Relation mit Ergänzungsform ℓ. Der Beweis von Satz 3 geht dort durch, wenn L_ω nicht die Gerade ℓ = 0 ist (dann liegt höchstens ein Q_j auf ℓ = 0); den Fall L_ω = {ℓ = 0} habe ich nicht behandelt. Satz 5 benutzt H2; bei L = 17 ist der Kern von pr_H zweidimensional, der Satz ist dort nicht gezeigt.

## 10. Eingänge für die Gegenlesung

| Nr. | Eingang | Belegart | Quelle | Gebraucht in |
|---|---|---|---|---|
| E1 | z, l, n^row ∈ 𝒱; T, N mit Tz = l, Nz = n^row | übernommen | AF (18)–(20) | überall |
| E2 | 𝒱 = ⊕X_P, T, N blocktreu, Y-Punkte mit P₀ = 1 | übernommen | AF (21)–(23), U (3) | überall |
| E3 | 𝒳 = Koszul-Syzygien ⊕ zwei Relationslifts; Paarung der Lifts | übernommen | AF §2.1–2.2; Opus-Gegenlesung DT §1 | H1, H2 |
| E4 | Ω-Rohform und binäre Identität | übernommen | AF (10), (13) | Satz 3 |
| E5 | π_g = π₀A_g, A_g vertauscht mit T, N | übernommen | U §2.2 | Satz 1 |
| E6 | D = ker B, u_Ω = 9 − dim D ∈ {8, 9}, also dim D ≤ 1 | übernommen | U (5), (9); Gegenlesung F (PR #585) | Sätze 2, 4–6 |
| E7 | Lifts v_ω, ẑ_ω mit (6), (7) | übernommen | U (6), (7) | Satz 6 |
| E8 | A_{n_ω}z_ω ∈ D; blockweise (20) | übernommen (in Satz 1 neu hergeleitet) | U (19), (20) | Sätze 4–6 |
| E9 | ℓ₁, ℓ₂ unabhängig, P_* | übernommen | AF §1.2, §4.1 | H2, Satz 3 |
| E10 | t_ω ≥ 3 − dim Q_n; Wurzeln der Eigenlinie verschieden | übernommen | DT (D2), (D3), §3.3; Opus-Gegenlesung | §4 |
| E11 | Quotientenabstieg R ≤ r − 3j − d_G | übernommen | `chatgpt-m10-12-quotientenangriff.md` Lemma 1; `opus-roentgen-pappus.md` §1 | §7 |
| E12 | R(⟨3,2,m′⟩) = 5m′ für 3 ≤ m′ ≤ 8 | übernommen | PROTOKOLL §2 (m′ = 5 bis 8); Hopcroft–Kerr-Formel und Yang für m′ = 3, 4, nicht nachgeprüft | §7 |
| H1 | 𝒱 ∩ (Q⊗W) = 𝒱_Q | hergeleitet | §1 | Satz 3 |
| H2 | ker pr_H = Fg_* | hergeleitet | §1 | Satz 5 |
| I1–I4 | vier lineare Identitäten | nachgerechnet | `identitaeten.py` | Sätze 2, 3, 5 |
| S1–S6 | Sätze 1–6 | hergeleitet | §§2–5 | — |
| L1 | Tabelle §6 | nachgerechnet | `labor.py`, `labor-ausgabe.txt` | §6 |
| L2 | Defekt bei Hopcroft–Kerr | nachgerechnet | `defekt_allgemein.py` | §7 |

Besonders nachzuprüfen: der Schritt „g₁ verschwindet auf L₀ nur in Q“ in Satz 2 (b); die Behandlung von Q_j = P_* in Satz 3; ψ(σ) ≠ 0 und der Gebrauch von H2 in Satz 5; in Satz 6 die Gleichsetzung ẑ_ω = A_{σ_ω}z_ω mit U (7).

## 11. Offenlegung

Gelesen: `CLAUDE.md`; `PROTOKOLL.md` §§1, 2, 5, 9, 11; Anfang von `STATUS.md` und Ende von `LOG.md`; alle `versuche/V-*.md`; die Bestandsaufnahme; die Landkarte; AF; U; RP §§0–2; DT und die Opus-Gegenlesung dazu; `opus-roentgen-pappus.md`; `chatgpt-b11-mischrang-folgeangriff.md` §§0, 1, 4; die A₉-Wegdatei Fassung 2 (nur zur Orientierung). Nicht gelesen: P, FP, K, Z, E, NEU, GO, FA im Original; Verweise darauf sind als „laut Landkarte“ gekennzeichnet. Die Vorbildidee der Trägerschranke (Rang der Θ-Matrix außerhalb des Defektträgers) habe ich auf A₁₀ nicht übertragen können (siehe `versuche/`).

## Anhang A: Programme

Alle unter `erkundung/a10-a12/fable-a10-nichtinzidenz/`, nur Python-Standardbibliothek, exakte Arithmetik, Laufzeit zusammen unter fünf Minuten.

| Datei | Inhalt | Aufruf |
|---|---|---|
| `linalg.py` | lineare Algebra über GF(p) | — |
| `labor.py` | Pfadraum, Blöcke, B, D, Ω-Paare, Blockanteile der Ω-Stellen, Wurzelklassen, Prüfung der Gleichungen aus Satz 6 | `python3 labor.py DATEI.json [PRIMZAHL oder -] [STARTWERT]` |
| `labor-ausgabe.txt` | Rohausgabe der zehn Läufe aus §6 | — |
| `defekt_allgemein.py` | Defekt auf einer allgemeinen Geraden ohne Blockannahmen | `python3 defekt_allgemein.py DATEI.json …` |
| `defekt_allgemein-ausgabe.txt` | Rohausgabe zu §7 | — |
| `identitaeten.py` | (I1) Σ_K λ_P P⊗P/n(P) ∝ Q⊗Q bei kollinearem K; (I2) g/g₁ konstant auf L_D; (I3) vier Punkte in allgemeiner Lage: Rang zwei und Apolarität; (I4) Lagrange-Darstellung von λ⊗λ | `python3 identitaeten.py` |
| `identitaeten-ausgabe.txt` | 574 Zufallsinstanzen über Q, alle Prüfungen bestanden | — |

(I3) wird im Text nicht als Beweisschritt gebraucht. Es zeigt, dass bei vier Punkten in allgemeiner Lage der Vektor A_n⁻¹k keinen reinen Pfad hat (Rang zwei), passend zu Satz 2.
