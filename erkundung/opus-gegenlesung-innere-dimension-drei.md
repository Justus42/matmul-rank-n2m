Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung des Punktschnitts bei kleinster Dimension 3, Punkte 3 bis 6 aus §8 (Claude Code, 15.12.2026)

Auftrag: `erkundung/auftrag-opus-gegenlesung-innere-dimension-drei.md`. Gegenstand: `erkundung/fable-innere-dimension-drei.md`, die Punkte 3 bis 6 der Liste in §8. Die Punkte 1 und 2 lese ich nur, soweit 3 bis 6 an ihnen hängen. Marken wie im Gegenstand: **hergeleitet** (hier nachgerechnet, sonst von niemandem gegengelesen), **übernommen** (Quelle genannt), **offen**.

## 0. Urteile

| Punkt | Aussage | Urteil | erste Stelle, an der etwas fehlt |
|---|---|---|---|
| 3 | a(x′) ⊙ gⁱ_ζ = Σ_c a(x_c) ⊙ κ_c mit κ_c ∈ 𝒦, daraus dim A𝒦 ≥ r − σ_R | **trägt** | keine; nur eine Präzisierung (§3.3) |
| 4 | dim A𝒦 = (k−1)m + n(m+e) − h − η₁ − η₂ mit η₁, η₂ ≥ 0, auch bei u ≠ 1 | **trägt** | keine; beide Abbildungen sind auch bei u ≠ 1 wohldefiniert und surjektiv (§4) |
| 5 | 0 ≤ σ_R ≤ m + l/(k−1), bei k = 2 σ_R = m + l | **trägt** | keine |
| 6 | Lemma 12 für n = 3: dim D₁ ≥ s − (2h − l) mit h = (k−1)m − s | **trägt** | keine |

Bei k = 2 stimmen die Punkte 3 bis 5 mit (N), (KW), (AK), (SB) und (DS) aus `erkundung/n2n/chatgpt-moonshot-4210.md` §3 überein, in der Fassung von `erkundung/n2n/opus-gegenlesung-ds.md`. Punkt 6 stimmt mit (B2) aus `erkundung/fable-grundfragen.md` §2.2 überein. Die Schnitte selbst sind bei k = 2 zeichengleich, und Δ, η₁, η₂, h stimmen einzeln überein, nicht nur ihre Summe (§7).

Die Abbruchregel aus §11 des Gegenstands („Fällt in der Gegenlesung einer der Punkte 3 bis 5 …“) greift nicht. Einen Fehler, der eine der vier Aussagen kippt, habe ich nicht gefunden.

## 1. Lesestand, Gelesenes, Rahmen

**übernommen (Quelle: Git).** Lesestand ist `6119200d1641ebdae3568a415b42a69256bcb34c` (Merge von #1236). Das ist der erste Commit auf der Hauptlinie von `main`, der den Auftrag enthält. Der Zweigcommit `ac41ae7`, mit dem der Auftrag angelegt wurde, enthält den Gegenstand `erkundung/fable-innere-dimension-drei.md` noch nicht. Der Gegenstand kam mit `f0b4766` auf `main`, also vor dem Merge. Beim Start dieser Lesung war `6119200` zugleich die Spitze von `main`.

Gelesen:

- `CLAUDE.md`, der Auftrag.
- `erkundung/fable-innere-dimension-drei.md`, ganz; Schwerpunkt §2.1 bis §2.3 und §8.
- `erkundung/n2n/chatgpt-moonshot-4210.md` §§0 bis 3.
- `erkundung/n2n/opus-gegenlesung-ds.md` §§0 bis 2 und §5.
- `erkundung/fable-grundfragen.md` §2.1 und §2.2, nur für (B2).
- `erkundung/innere-dimension-drei-programme/LIESMICH.md` und `schnitt.py`, Zeilen 1 bis 310.

Nicht gelesen: `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `versuche/`, Yangs Arbeit. „Lemma 12“ und „(B2)“ meinen die Fassungen in den genannten Projektdateien.

Rahmen: kein Lean, kein Fremdmodell, keine Subagenten. Ein Rechenblock von unter fünf Minuten (§8). Geändert ist nur diese Datei.

## 2. Was die Punkte 3 bis 6 aus den Punkten 1 und 2 brauchen

**hergeleitet.** Aus §2.1 gehen in 3 bis 6 nur die folgenden Aussagen ein. Ich habe jede nachgerechnet.

- (E1) bis (E3). Es gilt pτ_j = z_j − z_j = 0, e_{i+1}ᵀτ_j = δ_ij (weil i + 1 ≥ 2) und pe₁ = 1. Damit folgt W(α(A) ⊙ β(B)) = AB für A = xp, x e_{i+1}ᵀ und B = Σ_j τ_j y_jᵀ, e₁yᵀ direkt.
- W ist surjektiv nach (E3), also dim 𝒦 = r − nm.
- b ist auf U injektiv nach (E2): Für η ≠ 0 ist ein π_i(η) ≠ 0, und dann ist W(aⁱ(x) ⊙ b(η)) = x ⊗ π_i(η) ≠ 0 für x ≠ 0.
- Ein x₀ mit u = a(x₀) ohne Nullkoordinate existiert, wenn kein α_t null ist. Die Form x ↦ α_t(xp) ist dann nicht null, weil 1, z₁, …, z_{k−1} über K linear unabhängig sind, und F ist unendlich. Damit ist v ↦ u ⊙ v injektiv, also dim J = (k−1)m, J ⊆ 𝒦 nach (E1) und dim Q = (n+k)m + e − nm − (k−1)m = m + e.
- F_x(η) = [a(x) ⊙ b(η)] ist linear in x und in η, und F_{x₀} = 0, weil u ⊙ b(η) ∈ J.

Nicht gebraucht werden die Ableitungen ∂_i, (SN) aus Punkt 2, (AS) und die Injektivität der E_η. Die Punkte 3 bis 6 sind reine lineare Algebra über F. Sie brauchen keine Annahme an die Charakteristik.

## 3. Punkt 3: die Identität und dim A𝒦 ≥ r − σ_R

### 3.1 Die Identität

**hergeleitet.** Sei ζ = Σ_c x_c ⊗ η_c ∈ ℒ = ker M, also Σ_c a(x_c) ⊙ b(η_c) = 0. Die Abbildung (x, η) ↦ a(x) ⊙ ḃ(π_i η) ist bilinear. Daher hängt gⁱ_ζ nur von ζ ab und nicht von der Darstellung als Summe. Es gilt W(gⁱ_ζ) = Σ_c x_c ⊗ π_i(η_c) = π_i(ζ) nach (E3).

Ausmultiplizieren der rechten Seite:

Σ_c a(x_c) ⊙ κ_c = a(x′) ⊙ Σ_c a(x_c) ⊙ ḃ(π_i η_c) − aⁱ(x′) ⊙ Σ_c a(x_c) ⊙ b(η_c) = a(x′) ⊙ gⁱ_ζ − aⁱ(x′) ⊙ M(ζ) = a(x′) ⊙ gⁱ_ζ.

Gebraucht wird nur die Kommutativität und Assoziativität von ⊙. Es wird durch nichts geteilt, und x′ ist beliebig.

**hergeleitet.** κ_c ∈ 𝒦: W(a(x′) ⊙ ḃ(π_i η_c)) = x′ ⊗ π_i(η_c) nach (E3), und W(aⁱ(x′) ⊙ b(η_c)) = x′ ⊗ π_i(η_c) nach (E2). Die Differenz ist null. Wie bei k = 2 gehen beide gemischten Gleichungen ein. (E1) wird hier nicht gebraucht.

### 3.2 Die Dimensionsschranke

**hergeleitet.** Mit x′ = x₀ liegt u ⊙ gⁱ_ζ in A𝒦 = Σ_x a(x) ⊙ 𝒦. Trivial gilt u ⊙ 𝒦 ⊆ A𝒦. Also gilt u ⊙ (𝒦 + G) ⊆ A𝒦 mit G = span{gⁱ_ζ : ζ ∈ ℒ, 1 ≤ i ≤ k−1}. Weil u keine Nullkoordinate hat, ist dim u ⊙ (𝒦 + G) = dim(𝒦 + G). Weil 𝒦 = ker W ist, gilt 𝒦 + G = W⁻¹(W(G)), also dim(𝒦 + G) = dim 𝒦 + dim W(G). Weiter ist W(G) = span{π_i(ζ)} = Σ_i π_i(ℒ), denn jedes π_i(ℒ) ist ein Teilraum. Mit der Definition von σ_R folgt

dim A𝒦 ≥ (r − nm) + (nm − σ_R) = r − σ_R.

**hergeleitet.** Auch die gleichwertige Definition von σ_R in §2.3 stimmt. Sei τ_i^* die zu (τ_j) duale Basis von T*. Dann ist φ ∘ π_i = φ ⊗ τ_i^*. Also gilt φ ∈ (Σ_i π_i(ℒ))^⊥ genau dann, wenn φ ⊗ τ_i^* ∈ ℒ^⊥ für alle i, also φ ⊗ T* ⊆ R. Dabei ist R = ℒ^⊥ = (ker M)^⊥ der Zeilenraum von M. Der Raum Σ_i π_i(ℒ) hängt nicht von der Basis von T ab: Er ist die Spanne der (id ⊗ ψ ⊗ id)(ζ) mit ψ ∈ T*.

### 3.3 Präzisierung (keine Reparatur nötig)

**hergeleitet.** Die Rechnung gibt mehr als die Dimension, nämlich das volle Gegenstück zur Inklusion (N) des Moonshots. Die Identität gilt für jedes x′. Also gilt a(x′) ⊙ (𝒦 + G) ⊆ A𝒦 für jedes x′. Für die Koordinatenpaarung gilt ⟨a ⊙ d, w⟩ = ⟨d, a ⊙ w⟩. Mit D^∨ = (A𝒦)^⊥ und S = {φ : φ ⊗ T* ⊆ R} folgt

A ⊙ D^∨ ⊆ (𝒦 + G)^⊥ = Wᵀ(S), dim Wᵀ(S) = σ_R.

Hier ist (𝒦 + G)^⊥ = {ψ ∘ W : ψ ∈ W(G)^⊥} = Wᵀ(S), und Wᵀ ist injektiv, weil W surjektiv ist. Mit x′ = x₀ ist dim D^∨ = dim u ⊙ D^∨ ≤ σ_R. Das ist Punkt 3 in dualer Form. Der Raum Wᵀ(S) tritt an die Stelle von H^∨ = row(MŴ), und bei k = 2 ist er H^∨ (§7). Für die Bilanz (1′) genügt die Dimensionsfassung. Wer aber Folgerungen des Moonshots wie „bei υ = 0 ist H^∨ unter A stabil“ übertragen will, braucht die Inklusion. Sie gilt also wörtlich mit Wᵀ(S) statt H^∨.

**hergeleitet (Nebenbemerkung zu §2.3, letzter Satz).** Die Aussage, die Herleitung gelte an jedem Punkt p mit p₁ ≠ 0, für den ein x₀ existiert, ist richtig. Nach Normierung auf p₁ = 1 setze τ_j = e_{j+1} − p_{j+1} e₁. Dann gelten (E2) und (E3) ohne Ableitung, und nur sie gehen in 3.1 und 3.2 ein.

## 4. Punkt 4: die Bilanz für dim A𝒦

**Urteil: trägt.** Die Sorge des Gegenstands (§8, letzter Absatz) betrifft die Wohldefiniertheit bei u ≠ 1. Sie ist unbegründet, weil der Bericht an beiden Stellen die richtigen un-normierten Räume nimmt: J = u ⊙ b(U) statt b(U) und u ⊙ P statt P.

**hergeleitet. Die Kette.** P ⊆ 𝒦 nach (E1), also AP ⊆ A𝒦. Weiter ist u ⊙ P = a(x₀) ⊙ P ⊆ AP. Hier ist AP = Σ_x a(x) ⊙ P. Die Kette A𝒦 ⊇ AP ⊇ u ⊙ P ist also richtig. P ⊆ AP gilt dagegen im Allgemeinen nicht, denn un-normiert ist 1 ∉ A. Deshalb ist u ⊙ P die richtige untere Stufe. Es gilt dim u ⊙ P = dim P = dim J + dim P/J = (k−1)m + l. Das ist auch rk M, denn im M = P.

**hergeleitet. Erste Abbildung Θ : (P/J)^{n−1} → AP/(u ⊙ P), (q_c) ↦ Σ_{c≥1} a(x_c) ⊙ q̃_c.**

- Wohldefiniert: Zwei Hebungen q̃_c, q̃_c′ ∈ P unterscheiden sich um j = u ⊙ b(η) ∈ J. Dann ist a(x_c) ⊙ j = u ⊙ (a(x_c) ⊙ b(η)) ∈ u ⊙ P. Genau hier wird J = u ⊙ b(U) gebraucht.
- Bild in AP: a(x_c) ⊙ P ⊆ AP.
- Surjektiv: a ist linear in x, und x₀, …, x_{n−1} ist eine Basis. Also ist AP = Σ_{c=0}^{n−1} a(x_c) ⊙ P = u ⊙ P + Σ_{c≥1} a(x_c) ⊙ P.
- im H ⊆ ker Θ: Die Koordinate ζ an der Stelle (i, j) geht unter H auf F_{x_j}ζ in Komponente i und −F_{x_i}ζ in Komponente j. Diese Werte liegen in P/J ⊆ Q. Mit den Hebungen a(x_j) ⊙ b(ζ) und −a(x_i) ⊙ b(ζ) ist die Summe a(x_i) ⊙ a(x_j) ⊙ b(ζ) − a(x_j) ⊙ a(x_i) ⊙ b(ζ) = 0. Sie verschwindet exakt in F^r, nicht nur modulo u ⊙ P.

Also gilt dim AP/(u ⊙ P) = (n−1)l − dim ker Θ = (n−1)l − h − η₁ mit η₁ := dim ker Θ − h ≥ 0.

**hergeleitet. Zweite Abbildung (𝒦/P)ⁿ → A𝒦/AP, (κ_c) ↦ Σ_c a(x_c) ⊙ κ̃_c.** Sie ist wohldefiniert, weil a(x_c) ⊙ P ⊆ AP. Sie ist surjektiv, weil A𝒦 = Σ_c a(x_c) ⊙ 𝒦 und AP ⊆ A𝒦. Es gilt dim 𝒦/P = (r − nm) − ((k−1)m + l) = m + e − l = λ. Also ist dim A𝒦/AP = nλ − η₂ mit η₂ ≥ 0. Hier wird die Normierung gar nicht berührt.

**hergeleitet. Summe.**

dim A𝒦 = (k−1)m + l + ((n−1)l − h − η₁) + (n(m+e−l) − η₂) = (k−1)m + n(m+e) − h − η₁ − η₂.

**hergeleitet. Zusammenhang mit der normierten Fassung.** Multiplikation mit u⁻² ist ein linearer Isomorphismus von F^r. Mit q_x = a(x)/u, 𝒦̂ = u⁻¹ ⊙ 𝒦 = ker(W diag(u)), 𝓑 = b(U) und P̂ = A𝓑 = u⁻¹ ⊙ P bildet er ab:

A𝒦 ↦ Σ_x q_x ⊙ 𝒦̂, AP ↦ AP̂, u ⊙ P ↦ P̂, und J ↦ u⁻¹ ⊙ 𝓑 wird nach Multiplikation mit u wieder 𝓑.

Die drei Quotienten der Kette gehen also isomorph auf die des Moonshots §3.1 über, für jedes k. Die Bilanz in Punkt 4 ist damit Wort für Wort (KW), (AK) und die Defektdefinition aus Moonshot §3.2, mit (k−1)m statt m und n statt 4. Das ist ein zweiter, unabhängiger Weg zur Wohldefiniertheit.

**hergeleitet (keine Lücke).** h ist mit dem festen x₀ gemessen. Weil F_{x₀} = 0, hängt F_x nur von x modulo F x₀ ab. H ist der Koszul-Operator der Familie auf X/F x₀, und sein Rang hängt nicht von der Wahl von x₁, …, x_{n−1} ab. Das ist dieselbe Bemerkung wie in `opus-gegenlesung-ds.md` §1.

**hergeleitet. Folgerung (1′).** Aus Punkt 3 und Punkt 4 folgt durch reines Einsetzen, mit r = (n+k)m + e:

Δ = σ_R − r + dim A𝒦 = σ_R − m + (n−1)e − h − η₁ − η₂,

also (n−1)e = h + m − σ_R + Δ + η₁ + η₂. Das ist (1′) in §2.3. Eine weitere Zutat gibt es nicht.

## 5. Punkt 5: 0 ≤ σ_R ≤ m + l/(k−1)

**hergeleitet.** σ_R ≥ 0 ist trivial. Für die obere Schranke sei S = {φ ∈ (X ⊗ Y)* : φ ⊗ T* ⊆ R} mit dim S = σ_R. Die Abbildung S ⊗ T* → (X ⊗ T ⊗ Y)*, φ ⊗ ψ ↦ φ ⊗ ψ (umgeordnet), ist die Einschränkung des Isomorphismus (X ⊗ Y)* ⊗ T* ≅ (X ⊗ T ⊗ Y)* und damit injektiv. Nach Definition von S liegt ihr Bild in R. Also ist

(k−1)σ_R ≤ dim R = rk M = (k−1)m + l.

**hergeleitet. k = 2.** Hier ist T* = F τ₁^*, und φ ↦ φ ⊗ τ₁^* ist ein Isomorphismus (X ⊗ Y)* → (X ⊗ T ⊗ Y)*. S ist das Urbild von R, also σ_R = dim R = m + l. Gleichwertig: π₁ : X ⊗ U → X ⊗ Y ist ein Isomorphismus, also dim π₁(ℒ) = dim ℒ = (n−1)m − l und σ_R = nm − (n−1)m + l = m + l. Dabei ist dim ℒ = n(k−1)m − (k−1)m − l = (n−1)(k−1)m − l, wie in §2.3 angegeben.

Bemerkung: Für k ≥ 3 liegt σ_R in den gerechneten Beispielen meist deutlich unter der Schranke; bei ⟨3,3,6⟩ Länge 40 etwa ist σ_R = 6 < 11 = m + l/2 (§8). Die Schranke ist trotzdem bei den trivialen Zerlegungen erreicht (§2.3 des Gegenstands, von mir nur an ⟨3,3,2⟩ trivial nachgerechnet: σ_R = 6 = m + l/2 bei l = 8). Mehr behauptet Punkt 5 nicht.

## 6. Punkt 6: Lemma 12 für n = 3

**hergeleitet. h = (k−1)m − s.** Bei n = 3 gibt es genau ein Paar (1, 2), und H(ζ) = (F₂ζ, −F₁ζ). Also ist ker H = ker F₁ ∩ ker F₂. Weil F_x linear in x ist und F_{x₀} = 0, ist das D = ⋂_x ker F_x. Daraus folgt h = dim U − s = (k−1)m − s.

**hergeleitet. Rückkehr.** Für η ∈ D und jedes x ist a(x) ⊙ b(η) ∈ J = u ⊙ b(U). Weil b auf U injektiv ist und u keine Nullkoordinate hat, gibt es genau ein E_η x ∈ U mit a(x) ⊙ b(η) = u ⊙ b(E_η x). Es ist linear in x und in η, und E_η x₀ = η.

**hergeleitet. F₁η₂ = F₂η₁.** Mit η_i = E_η x_i ist

u ⊙ a(x₁) ⊙ b(η₂) = a(x₁) ⊙ a(x₂) ⊙ b(η) = u ⊙ a(x₂) ⊙ b(η₁).

Kürzen von u ist erlaubt, weil u keine Nullkoordinate hat. Also gilt sogar a(x₁) ⊙ b(η₂) = a(x₂) ⊙ b(η₁) exakt in F^r, und erst recht F₁η₂ = F₂η₁ in Q.

**hergeleitet. Zählung.** L(y₁, y₂) = F₁y₁ + F₂y₂ hat das Bild im F₁ + im F₂. Bei n = 3 ist das P/J, denn P = J + a(x₁) ⊙ b(U) + a(x₂) ⊙ b(U). Also gilt dim ker L = 2(k−1)m − l. D × D liegt in ker L. Die Abbildung φ : D → ker L/(D × D), η ↦ [(η₂, −η₁)], ist linear. Ihr Kern besteht aus den η ∈ D mit E_η x₁, E_η x₂ ∈ D. Zusammen mit E_η x₀ = η ∈ D heißt das E_η(X) ⊆ D, also ist der Kern genau D₁. Rang-Nullität gibt

dim D₁ ≥ s − (2(k−1)m − l − 2s) = s − (2h − l).

**hergeleitet. k = 2.** Mit h = m − s ist das dim D₁ ≥ 3s − 2m + l, die übernommene Zeile vor (B2) in `fable-grundfragen.md` §2.2. Dort ist H(y) = (−F₂y, F₁y) mit anderem Vorzeichen. Das ändert den Rang nicht.

**Anmerkung.** Die Schranke ist oft leer. In meiner Kontrollrechnung ist sie bei ⟨3,3,6⟩ Länge 40 gleich −2, bei ⟨3,2,5⟩ Länge 25 ebenfalls −2 (§8). Numerisch ist Punkt 6 dort also nur trivial bestätigt. Die Herleitung ist davon unabhängig.

## 7. Grenzfall k = 2 ausdrücklich

**hergeleitet.** Bei k = 2 ist τ₁ = e₂ − z e₁ = (−z, 1)ᵀ und p = (1, z). Also stimmen a(x) = α(x(1, z)) und b(y) = β((−z, 1)ᵀ yᵀ) zeichengleich mit der Normalform in `opus-gegenlesung-ds.md` §1 überein. Es gilt a¹ = ȧ, also c_x = a¹(x)/u. Fables ḃ(y) = β(e₁yᵀ) ist das Negative von d_y = ḃ_Moonshot(y) = β((−1, 0)ᵀ yᵀ). Daher trägt (E3) bei Fable das Vorzeichen +, die dritte Gleichung in (B4) das Vorzeichen −. Dasselbe gilt für W(g_ζ) = +π₁(ζ) bei Fable und Ŵ g_ζ = −ζ im Moonshot. An keiner Aussage ändert das etwas.

Einzeln:

- **(N).** Mit x′ = v ist die Klammer c_v b(y_i) + q_v d_{y_i} des Moonshots gleich (a¹(v) ⊙ b(y_i) − a(v) ⊙ ḃ(y_i))/u, also Fables κ_c geteilt durch −u. Fables Identität ist die mit −u² ⊙ q_v multiplizierte Identität des Moonshots, also dieselbe Rechnung ohne Division. Nach §3.3 gibt sie die Inklusion A ⊙ D^∨ ⊆ Wᵀ(S). Bei k = 2 ist S unter X ⊗ U ≅ X ⊗ Y gerade R (§5). Der Moonshot hat H^∨ = row(MŴ) = {ρ ∘ Ŵ : ρ ∈ R} = u ⊙ Wᵀ(R), weil Ŵ = W diag(u). Fables Wᵀ(S) ist also H^∨ bis auf Multiplikation mit u, und dim H^∨ = m + l = σ_R.
- **Δ.** Fables Δ = σ_R − (r − dim A𝒦) = (m + l) − dim D^∨ ist genau Δ = dim H^∨ − dim D^∨ des Moonshots.
- **(KW), (AK), η₁, η₂.** Nach §4 (Multiplikation mit u⁻²) sind Fables η₁, η₂ dieselben Zahlen wie η₁ = 3l − h − dim(AP/P) und η₂ = 4λ − dim(A𝒦/AP) bei n = 4. Die Bilanz lautet dann dim A𝒦 = m + 4(m+e) − h − η₁ − η₂ = 5m + 4e − h − η₁ − η₂, wie in Moonshot §3.2.
- **(SB), (DS).** (1′) mit σ_R = m + l gibt υ = (n−1)e + l − h = Δ + η₁ + η₂, bei n = 4 also υ = 3e + l − h. Das ist (SB), und mit Δ ≥ 0 folgt (DS).
- **Lemma 12.** Siehe §6, Übereinstimmung mit (B2).

Numerisch (§8) stimmt das an ⟨4,2,4⟩ Länge 26 überein: l = 6, h = 11, σ_R = 10 = m + l, Δ = 1, η₁ = η₂ = 0, υ = 3·2 + 6 − 11 = 1. Bei ⟨3,2,5⟩ und ⟨5,2,3⟩ Länge 25 ist ebenfalls σ_R = m + l = 10.

## 8. Kontrollrechnung

Ein Block von unter fünf Minuten. Python 3, numpy, modulo 2³¹ − 1, Zufallspunkt, zwei Keime mit gleichem Ergebnis. Das ist eine Rechnung an Beispielen und kein Beleg.

Das Skript habe ich selbst geschrieben. Aus `schnitt.py` übernimmt es nur den Lader und die allgemeinen Hilfsfunktionen `modmat`, `rank` und `nullspace`. Für jede Lage prüft es exakt in F_p^r:

- (E1) bis (E3).
- Für jedes Basiselement ζ von ℒ und jedes i: gⁱ_ζ, κ_c ∈ 𝒦 mit zufälligem x′, die Identität aus Punkt 3 vektorweise, a(x′) ⊙ gⁱ_ζ ∈ A𝒦.
- dim(𝒦 + G) = r − σ_R, σ_R auf beiden Wegen aus §2.3, (k−1)σ_R ≤ rk M.
- u ⊙ P ⊆ AP ⊆ A𝒦, Θ ∘ H = 0 exakt, η₁, η₂, λ ≥ 0 und die Gleichung aus Punkt 4.
- Bei n = 3: h = (k−1)m − s, a(x₁) ⊙ b(η₂) = a(x₂) ⊙ b(η₁) exakt, dim D₁ ≥ s − (2h − l).

Eingaben: `verfahren/4x2x4-r26-s001.json` und `verfahren/3x2x5-r25-hk71.json` bei k = 2, die Katalogdatei `3x3x6_tensor.mpl` (Länge 40) bei k = 3. Die Katalogdatei habe ich von https://fmm.univ-lille.fr/3x3x6_tensor.mpl.bz2 geladen und nur außerhalb des Repos benutzt. Dazu kam ein Lauf von `summe.py --rows 3 --trivial 2` und von `schnitt.py --inner 2` auf den beiden JSON-Dateien. Alle Prüfungen halten.

| Lage | r | e | l | h | σ_R | dim A𝒦 | Δ | η₁ | η₂ | s | dim D₁ | s − (2h − l) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ⟨3,3,6⟩ | 40 | 4 | 10 | 8 | 6 | 34 | 0 | 0 | 0 | 4 | 0 | −2 |
| ⟨6,3,3⟩ | 40 | 13 | 15 | 40 | 0 | 40 | 0 | 16 | 6 | – | – | – |
| ⟨4,2,4⟩ | 26 | 2 | 6 | 11 | 10 | 17 | 1 | 0 | 0 | – | – | – |
| ⟨3,2,5⟩ | 25 | 0 | 5 | 4 | 10 | 15 | 0 | 1 | 0 | 1 | 0 | −2 |
| ⟨5,2,3⟩ | 25 | 4 | 7 | 17 | 10 | 15 | 0 | 6 | 0 | – | – | – |

Die Zeilen ⟨3,3,6⟩ und ⟨6,3,3⟩ stimmen mit den Tabellen in §6 des Gegenstands überein. Das Skript liegt nicht im Repo, weil der Auftrag nur diese eine Datei vorsieht. Ein Programmfehler beim ersten Lauf, ein int64-Überlauf bei einem Dreifachprodukt, ist behoben, bevor die Zahlen oben entstanden.

## 9. Grenzen und Offenlegung

- Eine Lesung, eine Sitzung. Nichts hiervon ist eine Prüfung im Sinne von Abschnitt 5 des Protokolls.
- Nicht gegengelesen: die Punkte 1 und 2 über das in §2 Gesagte hinaus, insbesondere (SN) und die Ableitungsregeln; die Punkte 7 bis 11 aus §8 des Gegenstands, darunter (AS) und §§2.4 bis 2.6, §§3 bis 7 und die Rechnungen in §6 außer den zwei Zeilen oben.
- Die Schranke in Punkt 6 habe ich numerisch nur in Fällen gesehen, in denen sie leer ist.
- Aus dem Projektgedächtnis war mir nichts eingeblendet. Ich habe nichts hineingeschrieben.
- Geändert ist nur diese Datei.
