Außerhalb der Stufen, ungeprüft, kein Status.

# ⟨3,3,m⟩ und 6m + 2: Diagnose, ein Beweisentwurf ab m = 7 über jedem Körper, und was offen bleibt (Claude Fable, 16.12.2026)

Auftrag: `erkundung/auftrag-fable-333-plus-eins.md`. Diese Datei ist ein Entwurf aus einer einzigen Sitzung. Nichts darin ist gegengelesen. „hergeleitet“ heißt hier nur: in dieser Sitzung Schritt für Schritt aufgeschrieben. Die Rechnungen an Beispielen sind Stimmigkeitsproben und kein Ersatz für eine Gegenlesung.

## Kernaussagen

1. **hergeleitet (Beweisentwurf, nicht gegengelesen).** Für jeden Körper K und jedes m ≥ 7 ist R_K(⟨3,3,m⟩) ≥ 6m + 2. Der Entwurf braucht keine Annahme an die Charakteristik oder die Größe von K und keine Erweiterung der Konstanten. Das ausdrückliche m₀ ist 7.
2. **Der Weg.** Mit g = 2h − l gilt am generischen Punktschnitt die Bilanz g + (drei nichtnegative Schlupfgrößen) = 4e (§3). Bei e = 1 bleiben zwei Hälften:
   - g ≤ 2: Die Rückkehrkette ist dünn. Eine neue Wachstumsschranke (MAC2) für die Schichten der Kette hält sie dünn, und der höhere Abschluss (AS) in jeder Charakteristik verbietet eine lange dünne Kette (§4, §6.1).
   - g ≥ 3: Alle Schlupfgrößen der Dualseite sind null. Dann ist der duale Raum starr (Lemma A), und der Vierpunktschnitt (Lemma B) verlangt eine in m lineare Größe, die es nicht gibt (§5, §6.2).
3. **Diagnose.** S1 bricht bei n = 3, weil der Koeffizient C = a(d−2)/2 − 1 von q in der Hauptungleichung (12) bei d = 2 negativ wird. Dann sind ρ, l und h nicht mehr durch Konstanten beschränkt, und alle weiteren Schritte von S1 (Restbudget, Zweikernbarriere) werden leer. Die Bruchstelle überbrücken zwei Werkzeuge, die mit m wachsen: die Hilbertfunktion der Kette auf der Primärseite und der Mehrpunktschnitt auf der Dualseite (§2).
4. **Herkunft.** Neu in dieser Datei sind die Form der Bilanz mit getrennten Schlupfgrößen, die Wachstumsschranke (MAC2) und die Zusammensetzung. Lemma A, Lemma B und der charakteristikfreie Abschluss (AS) stammen aus `erkundung/chatgpt-dimension-drei-gesamtbericht.md` (Teile II.1, II.2, III.4; dort nicht gegengelesen). Ich habe alle drei hier neu aufgeschrieben und Schritt für Schritt nachgerechnet; Lemma A steht hier in einer Form ohne Δ und ohne Erweiterung der Konstanten.
5. **offen.** m = 5 und m = 6 (dort wären es 32 und 38). Die übrigen Zahlenprofile stehen in §7.1. Bei m = 4 bleibt ein Profil; für m ≤ 3 gibt der Weg nichts Neues.
6. **offen.** Ein lokales Modell mit 6m + 1 habe ich weder gefunden noch ausgeschlossen. Genauer: Die Hälfte g ≤ 2 fällt mit Mitteln eines einzelnen Schnitts. Die Hälfte g ∈ {3, 4} fällt nur mit vier Schnitten zugleich, also mit den Brent-Gleichungen jenseits eines Schnitts (§7.2).
7. **offen.** 6m + 3 folgt so nicht. Bei e = 2 darf die Dualseite einen Defekt haben, und für g ≥ 3 erlaubt (MAC2) eine Kette, die wie ein freier Modul wächst (§7.3).
8. **Einschätzung zu Lean (vermutet).** Ein Lean-Beweis ist im Rahmen des Pakets `erkundung/format-npm/lean/paket-stapleton/` machbar, aber er ist kein Anhang. Die Normalform, das Budget und die Dualinklusion sind dort schon parametrisch und decken d = 2 nach einer Textsuche ab. Neu wären vier Bausteine von zusammen etwa dem Umfang des vorhandenen Pakets (§9).

## 0. Lesestand, Gelesenes, Rahmen

Lesestand: `main` bei `5cb3f8d`.

Gelesen: der Auftrag; `erkundung/fable-innere-dimension-drei.md` (#1234); `erkundung/begleitchat-lesenotiz-innere-dimension-drei.md`; `erkundung/chatgpt-dimension-drei-gesamtbericht.md` ganz; `erkundung/format-npm/chatgpt-stapleton-plus-eins.md` (S1) ganz; `erkundung/format-npm/antigravity-stapleton-potential.md` §§0–2.1; `erkundung/radar/fable-schur-stabilitaet.md`; `erkundung/n2n/codex-astra-werkzeug-s0.md` §2; `erkundung/werkzeugregister.md`; `versuche/README.md` und die Dateiliste dort (kein Versuch zu ⟨3,3,m⟩ plus eins); `erkundung/innere-dimension-drei-programme/schnitt.py`; aus dem Lean-Paket `bericht.md`, `PlusOneStatements.lean` in Teilen und die Signaturen der Hauptsätze.

Nicht gelesen: `STATUS.md`, `LOG.md`, `PROTOKOLL.md` außer den Überschriften, `erkundung/stufe17-protokollentwurf.md`, `erkundung/chatgpt-dimension-drei-h.md` (sein Inhalt ist Teil I des Gesamtberichts), die Gegenlesungen durch Opus im Wortlaut, Stapletons Original, Peng–Wu, Ivanov.

Kein Status. Ich benutze die Wörter hergeleitet, übernommen, vermutet, offen wie im Auftrag verlangt. „übernommen und nachgerechnet“ heißt: Aussage und Beweisgang stammen aus der genannten Quelle, ich habe jeden Schritt selbst nachvollzogen und hier aufgeschrieben.

Eine Unstimmigkeit in den Quellen, die ich nicht auflöse: Der Auftrag nennt für ⟨3,3,3⟩ als beste allgemeine Schranke 19 (Bläser 2003). `erkundung/literatur/chatgpt-literaturwache-satz-f.md` führt Ivanov (2026) mit 21 über jedem Körper, dort „nicht im Volltext geprüft“. Für diese Datei spielt es keine Rolle, weil m₀ = 7 ist.

## 1. Rahmen und Schreibweise

Die Normalform ist die aus #1234 §2.1 bei n = k = 3. Ich wiederhole nur, was gebraucht wird.

K ist ein Körper. Eine Zerlegung von ⟨3,3,m⟩ der Länge r besteht aus Linearformen α_t auf K^{3×3}, β_t auf K^{3×m} und Matrizen C_t ∈ K^{3×m} mit AB = Σ_t α_t(A) β_t(B) C_t. Kein α_t und kein β_t sei null (sonst streiche das Produkt). Schreibe

**r = 6m + e.**

Zu jedem t gehören die linearen Abbildungen L_t : V* → X_K*, L_t(p)(x) = α_t(xp), und B_t : V → Y_K*, B_t(v)(y) = β_t(v yᵀ), mit V = K³ (Spalten), X_K = K³, Y_K = K^m. Die Brent-Gleichungen lauten in dualer Form: Für jede Linearform φ auf K^{3×m}, jedes p ∈ V* und jedes v ∈ V ist

(pv) · φ = Σ_t φ(C_t) · L_t(p) ⊗ B_t(v). (BR)

Generischer Punkt: F = K(z₁, z₂), X = F³, Y = F^m, p = (1, z₁, z₂), T = p^⊥ ⊂ F³ mit der Basis τ_j = e_{j+1} − z_j e₁, U = T ⊗ Y (Dimension 2m), π_j(Σ τ_j ⊗ y_j) = y_j. Auf F^r ist ⊙ das koordinatenweise Produkt, ⟨f, c⟩ = Σ_t f_t c_t, W(c) = Σ_t c_t C_t ∈ X ⊗ Y. Mit a(x)_t = α_t(xp), b(η)_t = β_t(Σ_j τ_j y_jᵀ), aⁱ(x)_t = α_t(x e_{i+1}ᵀ), ḃ(y)_t = β_t(e₁ yᵀ) gilt (übernommen aus #1234 §2.1, durch Einsetzen in die Zerlegung):

- (E1) W(a(x) ⊙ b(η)) = 0,
- (E2) W(aⁱ(x) ⊙ b(η)) = x ⊗ π_i(η),
- (E3) W(a(x) ⊙ ḃ(y)) = x ⊗ y,
- ∂_i a(x) = a(∂_i x) + aⁱ(x) für ∂_i = ∂/∂z_i.

Wähle eine Basis x₀, x₁, x₂ von X mit u = a(x₀) ohne Nullkoordinate (F ist unendlich, kein L_t(p) ist null). Setze

- q_x = a(x)/u (koordinatenweise), q_i = q_{x_i}, also q₀ = 1, und 𝒜 = {q_x : x ∈ X} = span(1, q₁, q₂);
- 𝒦 = ker W, Dimension r − 3m = 3m + e (W ist nach (E3) surjektiv);
- J = u ⊙ b(U), Dimension 2m (b ist nach (E2) injektiv);
- P = 𝒜J = Σ_x a(x) ⊙ b(U). Nach (E1) ist J ⊆ P ⊆ 𝒦;
- l = dim P/J. Also **l ≤ m + e**;
- F_i : U → P/J, η ↦ q_i · u ⊙ b(η) mod J, für i = 1, 2; D = ker F₁ ∩ ker F₂, s = dim D, **h = 2m − s**;
- **g = 2h − l.** Es ist g ≥ 0, weil (U/D)² → P/J, (η₁, η₂) ↦ F₁η₁ + F₂η₂ surjektiv ist;
- M : X ⊗ U → F^r, x ⊗ η ↦ a(x) ⊙ b(η). Das Bild ist P, also rk M = 2m + l. Die Zeile t von M ist L_t(p) ⊗ B_t|_T ∈ X* ⊗ T* ⊗ Y*. R sei der Zeilenraum, R = (ker M)^⊥;
- S = {φ ∈ (X ⊗ Y)* : φ ⊗ θ ∈ R für jedes θ ∈ T*}. Gleichwertig: φ verschwindet auf π₁(ker M) und π₂(ker M). In #1234 ist σ_R = dim S;
- L = (𝒜𝒦)^⊥ ⊆ F^r mit 𝒜𝒦 = Σ_x q_x ⊙ 𝒦, und d = dim L. Wegen 1 ∈ 𝒜 ist L ⊆ 𝒦^⊥ = im Wᵀ.

Die Kette: C_{−1} = J und für k ≥ 0

C_k = {v ∈ J : q₁^α q₂^β ⊙ v ∈ J für alle α + β ≤ k + 1}.

Es ist C₀ = u ⊙ b(D), und C_k = u ⊙ b(D_k) mit der Kette D_k aus #1234 §2.2. Die Schichten sind

V₀ = P/J, V₁ = J/C₀, V_j = C_{j−2}/C_{j−1} für j ≥ 2,

mit dim V₀ = l, dim V₁ = h, dim V₂ = dim D/D₁.

## 2. Diagnose: warum S1 bei n = 3 bricht

In der Schreibweise von S1 (`erkundung/format-npm/chatgpt-stapleton-plus-eins.md`) ist d = n − 1 und a = p − 1, hier also d = 2, a = 2, b = 2m.

**hergeleitet (durch Einsetzen in S1).** Die drei Eingänge von S1 §6 lauten bei d = a = 2:

- Sternbudget (2): h ≥ (d−1)ρ + δ + ((d−2)/2) q wird zu h ≥ ρ + δ. Der dritte Summand fällt weg. Bei d = 2 gibt es nur ein Paar, H ist η ↦ (F₂η, −F₁η), und h = 2m − s gilt ohnehin genau.
- Master-Budget (6): a d e ≥ a h − l wird zu 4e ≥ 2h − l, also g ≤ 4e. Das ist Stapletons Ungleichung für ⟨3,3,m⟩.
- Hauptungleichung (12): a d e ≥ [a(d−1) − 1]ρ + aδ + Cq mit C = a(d−2)/2 − 1 wird zu 4e ≥ ρ + 2δ − q. **Der Koeffizient von q ist −1.**

S1 schließt aus (12) und ρ ≥ d zuerst e = d − 1 und dann ρ = d. Beides braucht C ≥ 0, und S1 sagt das ausdrücklich („Setze C = a(d−2)/2 − 1 ≥ 0“). Bei d = 2 ist q = l − ρ durch nichts kleiner als ρ beschränkt, und (12) sagt für e = 1 nur ρ + 2δ ≤ q + 4.

**hergeleitet. Was daraus folgt.** Für n ≥ 4 legt S1 den Fall auf endlich viele kleine Zahlen fest (ρ = d, dann δ, q, k). Bei n = 3 bleiben für e = 1 Profile übrig, in denen h, l und ρ mit m wachsen, etwa h nahe m/2 und l nahe m. Die übrigen Schritte von S1 werden dann leer:

- Das Restbudget (7), (8) gibt bei d = a = 2 und e = 1 nur l − h ≥ 1.
- Die Zweikernbarriere (10) gibt k = 2m − s ≥ 2d − 1 = 3, also h ≥ 3.

Kein Schritt in S1 kostet bei d = 2 einen Betrag, der mit m wächst. Genau das braucht man aber, weil die offenen Profile mit m wachsen.

**hergeleitet (Zählung, nur zur Anschauung, im Entwurf nicht benutzt).** Über dem algebraischen Abschluss hat das Büschel (F₁, F₂) : U/D → P/J eine Kronecker-Normalform. Gemeinsame Injektivität und gemeinsame Surjektivität schließen die Blöcke der Größe null aus. Ein Zeilenblock L_ηᵀ (Quelle η, Ziel η + 1) trägt η − 1 zu g bei, ein regulärer Block der Größe k trägt k bei, ein Spaltenblock L_ε (Quelle ε + 1, Ziel ε, ε ≥ 1) trägt ε + 2 bei. g ≤ 4 heißt also: Bis auf wenige Ausnahmen besteht U/D aus Vektoren, deren zwei Bilder unter F₁ und F₂ frei sind. Die Ungleichung g ≤ 4e sagt, dass ein kleiner Überschuss e fast volle Freiheit erzwingt. Sie sagt nichts über die Größe von h.

**Welche Werkzeuge die Bruchstelle überbrücken.** Zwei, und beide wachsen mit m:

1. Primärseite: Die Kette C_k verliert je Stufe höchstens g Dimensionen, solange g ≤ 2 ist (Lemma 12 und (MAC2)). Sie ist also etwa s/g Stufen lang, und s ist etwa 3m/2. Der Abschluss (AS) verlangt aber C(k+3, 2) ≤ 2m für jede Stufe k, die nicht null ist. Die linke Seite wächst quadratisch.
2. Dualseite: Bei g ≥ 3 ist L starr, und Lemma B verlangt 3m − d ≤ 8t₀ + ⌊m/3⌋ mit t₀ ≤ 1. Die linke Seite ist mindestens (3m − 1)/2.

Der Teil der Bilanz, der S1 fehlt, ist die genaue Buchführung der Schlupfgrößen in (6). S1 benutzt (6) nur als Ungleichung. Hier wird benutzt, dass bei g ≥ 3 und e = 1 kein Schlupf übrig ist.

## 3. Die Bilanz

Drei Eingänge. Alle drei stehen der Sache nach in #1234 §2.3 und in S1 §4.2, §4.3; (1′) dort hat Opus gegengelesen (Lesenotiz, #1237). Ich schreibe sie in der Form auf, die ich brauche.

**(Bu) Budget. übernommen und nachgerechnet.** dim 𝒜𝒦 ≤ 2m + 3(m + e) − h, also

d = r − dim 𝒜𝒦 ≥ m − 2e + h.

Herleitung: 𝒜𝒦 ⊇ 𝒜P ⊇ P. Die Abbildung (P/J)² → 𝒜P/P, (c₁, c₂) ↦ q₁c₁ + q₂c₂, ist wohldefiniert (q_i J ⊆ P), surjektiv und verschwindet auf dem Bild von η ↦ (F₂η, −F₁η), das die Dimension h hat. Also dim 𝒜P/P ≤ 2l − h. Die Abbildung (𝒦/P)³ → 𝒜𝒦/𝒜P ist surjektiv, also dim 𝒜𝒦/𝒜P ≤ 3(m + e − l). Zusammen dim 𝒜𝒦 ≤ (2m + l) + (2l − h) + 3(m + e − l).

**(N) Volle Dualinklusion. übernommen und nachgerechnet.** 𝒜 ⊙ L ⊆ Wᵀ(S).

Herleitung: Sei ζ = Σ_c x_c ⊗ η_c ∈ ker M und i ∈ {1, 2}. Setze ω = Σ_c a(x_c) ⊙ ḃ(π_i η_c). Nach (E3) ist W(ω) = π_i(ζ). Für x′ ∈ X ist

a(x′) ⊙ ω = Σ_c a(x_c) ⊙ κ_c mit κ_c = a(x′) ⊙ ḃ(π_i η_c) − aⁱ(x′) ⊙ b(η_c),

denn Σ_c a(x_c) ⊙ aⁱ(x′) ⊙ b(η_c) = aⁱ(x′) ⊙ M(ζ) = 0. Nach (E2) und (E3) ist W(κ_c) = 0. Division durch u gibt q_{x′} ⊙ ω = Σ_c q_{x_c} ⊙ κ_c ∈ 𝒜𝒦. Für f ∈ L und x′ ∈ X steht q_{x′} ⊙ f also senkrecht auf 𝒦 (weil q_{x′}𝒦 ⊆ 𝒜𝒦) und auf ω (weil ⟨q_{x′} ⊙ f, ω⟩ = ⟨f, q_{x′} ⊙ ω⟩). Aus dem Ersten folgt q_{x′} ⊙ f = Wᵀφ mit einem φ ∈ (X ⊗ Y)*, aus dem Zweiten φ(π_i ζ) = ⟨Wᵀφ, ω⟩ = 0 für jedes ζ und i. Also φ ∈ S.

**(Z2) Zeilenraum.** S ⊗ T* ⊆ R, also 2 dim S ≤ rk M = 2m + l.

**hergeleitet. Bilanz.** Sei j = dim 𝒜L. Wᵀ ist injektiv, also j ≤ dim S. Die Kette

2(m − 2e + h) ≤ 2d ≤ 2j ≤ 2 dim S ≤ 2m + l

gibt mit den nichtnegativen ganzen Zahlen ε₁ = d − (m − 2e + h), ε₂ = j − d und t₁ = 2m + l − 2j

**g + 2ε₁ + 2ε₂ + t₁ = 4e.** (Bil)

In den Buchstaben von #1234 und des Gesamtberichts ist das g + t + 2υ = 4e mit t = 2m + l − 2σ_R und υ = Δ + η₁ + η₂; dabei ist ε₁ = η₁ + η₂ und ε₂ ≤ Δ = σ_R − d.

**hergeleitet. Folgerung für e = 1 und g ≥ 3.** Aus (Bil) folgt 2ε₁ + 2ε₂ + t₁ ≤ 1, also ε₁ = ε₂ = 0. Das heißt:

- d = m − 2 + h,
- 𝒜L = L, das heißt q_x ⊙ L ⊆ L für jedes x,
- t₀ := 2m + l − 2d = 4 − g ∈ {0, 1}.

Bei e = 0 gibt (Bil) g = 0, und für e < 0 gibt es keine Lösung.

## 4. Primärseite: Kette, Wachstum, Abschluss

### 4.1 Die Kette als graduierter Modul

**hergeleitet.** Multiplikation mit q_i bildet C_{j−1} nach C_{j−2} und C_j nach C_{j−1} ab (Zählen der Grade). Sie induziert also t_i : V_{j+1} → V_j für j ≥ 0; für j = 0 ist das F_i. Die t_i vertauschen. Für jedes j ≥ 0 ist

(t₁, t₂) : V_{j+1} → V_j ⊕ V_j injektiv. (GI)

Denn liegt v ∈ C_{j−1} mit q₁v, q₂v ∈ C_{j−1} vor, so liegt jedes Produkt von höchstens j + 1 Faktoren q_i mit v in J: Ein Monom vom Grad höchstens j ist durch v ∈ C_{j−1} gedeckt, eines vom Grad j + 1 ist q_i mal ein Monom vom Grad j und durch q_i v ∈ C_{j−1} gedeckt. Also v ∈ C_j.

Für eine Linearform ℓ = λt₁ + μt₂ mit λ, μ ∈ F schreibe ich ℓ auch für die Abbildung V_{j+1} → V_j.

**(L12) übernommen und nachgerechnet (#1234, Lemma 12).** dim V₂ ≤ g.

Herleitung: w ↦ (t₂w, −t₁w) ist nach (GI) eine injektive Abbildung V₂ → V₁ ⊕ V₁, und ihr Bild liegt im Kern der surjektiven Abbildung V₁ ⊕ V₁ → V₀, (v₁, v₂) ↦ t₁v₁ + t₂v₂. Dieser Kern hat die Dimension 2h − l.

### 4.2 Die Wachstumsschranke (MAC2)

**hergeleitet (neu).** Für jedes j ≥ 1 ist

**dim V_{j+1} ≤ dim V_j + ⌊dim V_j / (j + 1)⌋.** (MAC2)

Herleitung in drei Schritten. Benutzt werden nur (GI), die Vertauschbarkeit und dass F mindestens j + 1 Elemente hat.

(a) Ist 0 ≠ k ∈ V_j, so gibt es ein Monom vom Grad j in t₁, t₂, das k nicht auf 0 ∈ V₀ abbildet. Das ist (GI), j-mal angewandt.

(b) Seien ℓ₀, …, ℓ_j paarweise nicht proportionale Linearformen und K_i = ker(ℓ_i : V_j → V_{j−1}). Dann ist die Summe der K_i direkt. Denn sei Σ_i k_i = 0 mit k_i ∈ K_i, und sei i₀ fest. Die Form G = ∏_{i≠i₀} ℓ_i vom Grad j tötet jedes k_i mit i ≠ i₀, also auch k_{i₀}. Jede Form ℓ_{i₀} · G′ vom Grad j tötet k_{i₀} ebenfalls. Die Formen vom Grad j bilden einen Raum der Dimension j + 1, die Vielfachen von ℓ_{i₀} darin eine Hyperebene, und G ist kein Vielfaches von ℓ_{i₀}. Also tötet jede Form vom Grad j das Element k_{i₀}, und nach (a) ist k_{i₀} = 0. Es folgt Σ_i dim K_i ≤ dim V_j, also dim K_i ≤ ⌊dim V_j / (j + 1)⌋ für ein i.

(c) Für jede Linearform ℓ und ein von ℓ unabhängiges ℓ′ ist ℓ′ : ker(ℓ|V_{j+1}) → ker(ℓ|V_j) injektiv, wieder nach (GI). Also

dim V_{j+1} = dim ker(ℓ|V_{j+1}) + rk(ℓ|V_{j+1}) ≤ dim ker(ℓ|V_j) + dim V_j.

Mit dem ℓ = ℓ_i aus (b) folgt (MAC2).

Einordnung: Der Dualraum von ⊕_j V_j ist ein graduierter Modul über F[t₁, t₂], der im Grad 0 erzeugt ist, und (MAC2) ist eine Macaulay-Schranke für seine Hilbertfunktion. Für einen zyklischen Modul gibt sie die bekannte Aussage in zwei Variablen (ist dim V_j ≤ j, so wächst nichts mehr). Für einen freien Modul vom Rang ρ gilt Gleichheit: ρ(j + 2) = ρ(j + 1) + ρ. Ob die Schranke in dieser Form in der Literatur steht, habe ich nicht nachgeschlagen. Sie ist die Fassung des Hilbertfunktions-Werkzeugs (MAC-K in `erkundung/radar/fable-schur-stabilitaet.md`) für die Kette des Punktschnitts.

**hergeleitet. Folgerung.** Ist dim V₂ ≤ 2, so ist dim V_j ≤ dim V₂ für jedes j ≥ 2. Denn ⌊dim V_j / (j + 1)⌋ = 0, sobald dim V_j ≤ 2 < j + 1. Mit (L12): Ist g ≤ 2, so ist

dim C_k ≥ s − k g für jedes k ≥ 0. (K)

### 4.3 Der höhere Abschluss in jeder Charakteristik

**(AS) übernommen und nachgerechnet (Gesamtbericht III.4; in #1234 nur für Charakteristik 0 oder groß).** Sei 0 ≠ v = u ⊙ b(η) ∈ C_k, k ≥ 0. Dann gibt es kein homogenes Polynom Π ≠ 0 in drei Variablen über F vom Grad j mit 1 ≤ j ≤ k + 2 und

b(η) ⊙ Π(a(x₀), a(x₁), a(x₂)) = 0.

Folgerung: Die Abbildung Π ↦ Π(1, q₁, q₂) ⊙ v von den Formen des Grades k + 1 nach J ist injektiv, also

**C_k ≠ 0 ⟹ C(k + 3, 2) ≤ 2m.**

Herleitung: Angenommen, es gibt eine solche Relation; wähle Π mit kleinstem Grad j. Für jede Form Ρ vom Grad j − 1 ≤ k + 1 ist b(η) ⊙ Ρ(a) = u^{j−1} ⊙ b(ε(Ρ)) mit einem ε(Ρ) ∈ U, weil v ∈ C_k ist und b injektiv.

Ableiten: In jeder Koordinate t ist b(η)_t = 0 oder Π(a)_t = 0 als Element von F, also b(η) ⊙ ∂_i(Π(a)) = 0 für i = 1, 2. Es ist

∂_i(Π(a)) = (∂_iΠ)(a) + Σ_c Π_c(a) ⊙ a(∂_i x_c) + Σ_c Π_c(a) ⊙ aⁱ(x_c),

wobei ∂_iΠ die Koeffizienten ableitet und Π_c die formale partielle Ableitung nach der c-ten Variablen ist. Schreibe (∂_iΠ)(a) = Σ_c a(x_c) ⊙ Ρ_c(a) mit Formen Ρ_c vom Grad j − 1. Multiplikation mit b(η) und Division durch u^{j−1} gibt

0 = Σ_c a(x_c) ⊙ b(ε(Ρ_c)) + Σ_c a(∂_i x_c) ⊙ b(ε(Π_c)) + Σ_c aⁱ(x_c) ⊙ b(ε(Π_c)).

Anwenden von W: Die ersten beiden Summen verschwinden nach (E1), die dritte gibt nach (E2) Σ_c x_c ⊗ π_i ε(Π_c) = 0. Weil die x_c eine Basis sind und π₁, π₂ zusammen injektiv, ist ε(Π_c) = 0, also b(η) ⊙ Π_c(a) = 0 für jedes c. Π_c hat den Grad j − 1. Nach der Minimalität (für j = 1: weil b(η) ≠ 0) ist Π_c = 0 als Polynom.

In Charakteristik 0 ist dann Π = 0, Widerspruch. In Charakteristik p > 0 ist Π = Σ_ν c_ν X^{pν}. Die Bedingung „Σ_ν c_ν (a_t^ν)^p = 0 für jedes t im Träger von b(η)“ ist ein homogenes lineares System für die c_ν mit Koeffizienten im Teilkörper F^p. Es hat eine nichttriviale Lösung über F, also auch über F^p (der Rang hängt nicht vom Körper ab): c_ν = d_ν^p. Dann ist (Σ_ν d_ν a_t^ν)^p = 0 auf dem Träger, und Σ_ν d_ν X^ν ist eine Relation vom Grad j/p mit 1 ≤ j/p < j. Widerspruch.

Bemerkungen: Abgeleitet wird nur a, nie b, und nie in einer Erweiterung von F. Die x_c dürfen von z abhängen. (SN) wird nicht benutzt.

## 5. Dualseite: Starrheit und Vierpunktschnitt

### 5.1 Lemma A

**übernommen und nachgerechnet (Gesamtbericht II.1), hier ohne Δ formuliert.** Ist 𝒜L = L, so gibt es einen Unterraum S₀ ⊆ (X_K ⊗ Y_K)* über K mit dim S₀ = d und S₀ ⊗ F ⊆ S.

Herleitung: Nenne zwei Koordinaten t, t′ gleichartig, wenn q_x(t) = q_x(t′) für jedes x ∈ X gilt, und seien I_γ die Klassen. Auf I_γ ist q_x die Konstante λ_γ(x), und λ_γ : X → F ist linear. Für γ ≠ γ′ ist λ_γ ≠ λ_γ′, also gibt es ein x ∈ X, für das die Werte λ_γ(x) paarweise verschieden sind (endlich viele echte Unterräume von X, F unendlich). L ist unter Multiplikation mit q_x invariant. Lagrange-Interpolation in diesem Diagonaloperator gibt die Projektionen auf die Klassen, also L = ⊕_γ (L ∩ F^{I_γ}).

Setze H_γ = im Wᵀ ∩ F^{I_γ}. Wegen L ⊆ im Wᵀ ist L ∩ F^{I_γ} ⊆ H_γ. Umgekehrt ist H_γ ⊆ L: Für f ∈ H_γ, κ ∈ 𝒦 und x ∈ X ist ⟨f, q_x ⊙ κ⟩ = λ_γ(x) ⟨f, κ⟩ = 0. Also

L = ⊕_γ H_γ.

W hat konstante Einträge, also ist im Wᵀ die Skalarerweiterung von im W_Kᵀ, und H_γ ist die Skalarerweiterung von im W_Kᵀ ∩ K^{I_γ}. Setze S₀ = (W_Kᵀ)^{−1}(⊕_γ (im W_Kᵀ ∩ K^{I_γ})). Dann ist Wᵀ(S₀ ⊗ F) = L, also dim S₀ = d, und nach (N) ist L ⊆ Wᵀ(S), also S₀ ⊗ F ⊆ S.

Bemerkung: Die Einteilung in Klassen hängt nur von der Zerlegung ab (t und t′ sind gleichartig, wenn L_t(p) und L_t′(p) am generischen p proportional sind). Benutzt wird keine Ableitung und keine Annahme an K.

### 5.2 Lemma B

**übernommen und nachgerechnet (Gesamtbericht II.2).** Sei S₀ ⊆ (X_K ⊗ Y_K)* ein Unterraum über K mit S₀ ⊗ F ⊆ S, und sei t₀ = 2m + l − 2 dim S₀. Dann ist

**3m − dim S₀ ≤ 8 t₀ + ⌊m/3⌋.** (B)

Herleitung in vier Schritten. Sei Q = (X_K ⊗ Y_K)*/S₀.

Schritt 1. Am generischen p enthält R den Raum S₀ ⊗ T*, also hat das Bild von R in Q ⊗ T* die Dimension rk M − 2 dim S₀ = t₀. Im Kartenbild p = (1, z₁, z₂) mit der Basis τ₁, τ₂ ist das der Rang einer Matrix mit Einträgen in K[z₁, z₂]: Zeile t ist ([L_t(p) ⊗ B_t(τ₁)], [L_t(p) ⊗ B_t(τ₂)]) ∈ Q². Ihre Minoren der Größe t₀ + 1 sind Nullpolynome, verschwinden also an jeder Stelle. Für jeden Punkt p′ ∈ K³ mit erster Koordinate ungleich null hat daher der von den Zeilen [L_t(p′) ⊗ B_t|_{p′^⊥}] in Q ⊗ (p′^⊥)* erzeugte Raum höchstens die Dimension t₀. Dasselbe gilt in den beiden anderen Karten, weil der generische Punkt derselbe ist und ein Kartenwechsel den Rang nicht ändert. Einsetzen der zwei Basisvektoren von p′^⊥ gibt

dim span{[L_t(p′) ⊗ B_t(v)] : t, v ∈ p′^⊥} ≤ 2 t₀ in Q.

Schritt 2. Die Tensoren p′ ⊗ v mit p′v = 0 zu den vier Punkten p′ = e₁*, e₂*, e₃*, e₁* + e₂* + e₃* spannen den Raum sl ⊂ V* ⊗ V der spurfreien Tensoren (Dimension 8): Die ersten drei Punkte geben die sechs Tensoren e_i* ⊗ e_j mit i ≠ j, der vierte gibt modulo diesen die Diagonaltensoren Σ_j v_j e_j* ⊗ e_j mit Σ v_j = 0. Das gilt in jeder Charakteristik. Für jedes t ist Φ_t : V* ⊗ V → (X_K ⊗ Y_K)*, p′ ⊗ v ↦ L_t(p′) ⊗ B_t(v), linear. Also wird Q₀ = Σ_t [Φ_t(sl)] ⊆ Q von den vier Räumen aus Schritt 1 erzeugt, und dim Q₀ ≤ 8 t₀.

Schritt 3. In Q′ = Q/Q₀ verschwindet Φ_t auf sl, also ist [Φ_t(ω)] = tr(ω) · z_t mit einem z_t ∈ Q′. Die Gleichung (BR) für ein Paar mit p′v = 1 gibt [φ] = Σ_t φ(C_t) z_t für jedes φ. Also erzeugen die z_t den Raum Q′.

Schritt 4. Ist z_t ≠ 0, so sind L_t und B_t injektiv: Wäre L_t(p′) = 0 mit p′ ≠ 0, so wähle v mit p′v = 1; dann ist z_t = [Φ_t(p′ ⊗ v)] = 0. Ebenso für B_t. Weil V* und X_K* beide die Dimension 3 haben, ist L_t dann bijektiv, und Y_t = im B_t hat die Dimension 3. Für ξ ∈ X_K* und y ∈ Y_t ist [ξ ⊗ y] = ⟨L_t^{−1}ξ, B_t^{−1}y⟩ z_t in Q′. Wähle unter den z_t eine Basis z_{t₁}, …, z_{t_κ} von Q′. Die Räume Y_{t₁}, …, Y_{t_κ} bilden eine direkte Summe in Y_K*: Aus Σ_i y_i = 0 mit y_i ∈ Y_{t_i} folgt für jedes ξ die Relation Σ_i ⟨L_{t_i}^{−1}ξ, B_{t_i}^{−1}y_i⟩ z_{t_i} = 0, also ⟨L_{t_i}^{−1}ξ, B_{t_i}^{−1}y_i⟩ = 0 für jedes ξ und i, also y_i = 0. Daher 3κ ≤ m und dim Q′ ≤ ⌊m/3⌋.

Zusammen: 3m − dim S₀ = dim Q = dim Q₀ + dim Q′ ≤ 8t₀ + ⌊m/3⌋.

Bemerkungen. Schritt 4 ist die einzige Stelle im ganzen Entwurf, die n = k = 3 benutzt (L_t bijektiv). Schritt 3 benutzt die Brent-Gleichungen an Paaren (p′, v) mit p′v = 1, also mehr als die Gleichungen (E1) bis (E3) eines Schnitts. Für eine Formalisierung genügt eine einzige Karte: Die vier Punkte (1,0,0), (1,1,0), (1,0,1), (1,1,1) leisten dasselbe, weil je drei von ihnen die Determinante ±1 haben und vier Punkte in allgemeiner Lage projektiv gleichwertig zum Standardrahmen sind.

## 6. Der Beweisentwurf

**hergeleitet (Beweisentwurf, nicht gegengelesen).** Sei K ein Körper und m ≥ 7. Dann hat jede Zerlegung von ⟨3,3,m⟩ über K mindestens die Länge 6m + 2.

Angenommen, es gibt eine Zerlegung der Länge r ≤ 6m + 1. Nach dem Streichen von Nullprodukten ist r = 6m + e mit e ≤ 1. Nach (Bil) ist 4e ≥ g ≥ 0, also e ∈ {0, 1} und g ≤ 4e.

### 6.1 Die Hälfte g ≤ 2

Aus l = 2h − g ≤ m + e folgt h ≤ (m + e + g)/2 und s = 2m − h ≥ (3m − e − g)/2.

- g = 0 (das deckt e = 0 ab): s > 0, und nach (K) ist C_k = C₀ ≠ 0 für jedes k. (AS) verlangt C(k + 3, 2) ≤ 2m für jedes k. Widerspruch für jedes m ≥ 1. Das ist 6m + 1 in jeder Charakteristik, also Stapletons Satz A auf diesem Weg.
- g = 1, e = 1: s ≥ (3m − 2)/2, also s ≥ 1. Nach (K) ist C_{s−1} ≠ 0, also C(s + 2, 2) ≤ 2m. Aber C(s + 2, 2) ≥ (3m + 2)·3m/8 > 2m für m ≥ 2, und für m = 1 ist s ≥ 1 und C(3, 2) = 3 > 2. Widerspruch für jedes m ≥ 1.
- g = 2, e = 1: s ≥ (3m − 3)/2. Mit k = ⌈s/2⌉ − 1 ist s − 2k > 0, also C_k ≠ 0 und C(k + 3, 2) ≤ 2m. Es ist k + 3 ≥ (3m + 5)/4, also C(k + 3, 2) ≥ (3m + 5)(3m + 1)/32, und das ist größer als 2m, sobald 9m² − 46m + 5 > 0 ist, also für m ≥ 6. Widerspruch für jedes m ≥ 6.

### 6.2 Die Hälfte g ∈ {3, 4}, e = 1

Nach §3 ist d = m − 2 + h, 𝒜L = L und t₀ = 2m + l − 2d = 4 − g. Lemma A gibt S₀ über K mit dim S₀ = d und S₀ ⊗ F ⊆ S. Lemma B gibt

3m − (m − 2 + h) ≤ 8(4 − g) + ⌊m/3⌋, also h ≥ 2m + 2 − 8(4 − g) − ⌊m/3⌋.

Andererseits ist h = (l + g)/2 ≤ (m + 1 + g)/2.

- g = 4: 2m + 2 − ⌊m/3⌋ ≤ (m + 5)/2, also 3m − 1 ≤ 2⌊m/3⌋. Widerspruch für jedes m ≥ 1.
- g = 3: 2m − 6 − ⌊m/3⌋ ≤ (m + 4)/2, also 3m − 16 ≤ 2⌊m/3⌋. Für m ≥ 7 ist 3m − 16 − 2m/3 = (7m − 48)/3 > 0. Widerspruch für jedes m ≥ 7.

Damit ist für m ≥ 7 jeder Fall ausgeschlossen.

### 6.3 Übersicht und Probe bei m = 7

| g | Werkzeuge | Widerspruch für |
|---:|---|---|
| 0 | (L12), (MAC2), (AS) | jedes m ≥ 1 (auch e = 0) |
| 1 | (L12), (MAC2), (AS) | jedes m ≥ 1 |
| 2 | (L12), (MAC2), (AS) | m = 4 und jedes m ≥ 6 |
| 3 | (Bu), (N), (Z2), Lemma A, Lemma B | jedes m ≥ 7 |
| 4 | (Bu), (N), (Z2), Lemma A, Lemma B | jedes m ≥ 1 |

Probe bei m = 7, e = 1 (l ≤ 8): g = 1 gibt h ≤ 4, s ≥ 10, C₉ ≠ 0, verlangt C(12, 2) = 66 ≤ 14. g = 2 gibt h ≤ 5, s ≥ 9, C₄ ≠ 0, verlangt C(7, 2) = 21 ≤ 14. g = 3 gibt h ≥ 14 − 6 − 2 = 6 und h ≤ 5. g = 4 gibt h ≥ 14 und h ≤ 6.

Die Zeile g = 2, m = 4: h ≤ 3, s ≥ 5, C₂ ≠ 0, verlangt C(5, 2) = 10 ≤ 8.

## 7. Was offen bleibt

### 7.1 Kleine m

**hergeleitet (Zählung).** Für e = 1 und 4 ≤ m ≤ 6 lassen die Zählungen aus §6 genau diese Profile übrig. Die Spalte σ_R ist dim S; bei g = 3 ist sie gleich d.

| m | Ziel 6m + 2 | g | h | l | s | σ_R | Bemerkung |
|---:|---:|---:|---:|---:|---:|---:|---|
| 6 | 38 | 3 | 4 | 5 | 8 | 8 | t₀ = 1, L starr |
| 6 | 38 | 3 | 5 | 7 | 7 | 9 | t₀ = 1, L starr |
| 5 | 32 | 3 | 4 | 5 | 6 | 7 | t₀ = 1, L starr |
| 5 | 32 | 2 | 4 | 6 | 6 | 7 oder 8 | Kette (6, 4, 2, 0) möglich, C(5, 2) = 10 = 2m |
| 4 | 26 | 3 | 4 | 5 | 4 | 6 | t₀ = 1, L starr |

Dabei habe ich für g = 3 und m ≤ 5 zusätzlich die Zeilenraumbarriere (Z) benutzt: t ≤ 1 ⟹ σ_R ≥ m + 2 (**übernommen**, Gesamtbericht I §2.1, von mir gelesen, nicht nachgerechnet). Sie streicht bei m = 5 das Profil h = 3, l = 3 und bei m = 4 die Profile mit h ≤ 3. Bei m = 5, g = 2 gehört σ_R = 7 zu t = 2, υ = 0 und σ_R = 8 zu t = 0, υ = 1.

Für m ≤ 3 bleiben mehrere Profile mit g = 2 übrig, bei m = 3 etwa (h, l, s) = (3, 4, 3) und (2, 2, 4); das erste ist das erste Profil aus Gesamtbericht I §2.4. Dort gibt der Weg nichts Neues.

Einordnung nach den Angaben im Repo (von mir nicht nachgelesen): Für m = 4 führt die Literaturwache Peng–Wu mit R(⟨3,3,4⟩) ≥ 26 über jedem Körper; das ist 6m + 2. Für m = 3 siehe die Unstimmigkeit in §0. Für m = 5 und m = 6 kenne ich im Repo keine Angabe über 6m + 1.

**offen.** m = 5 und m = 6. Der kleinste Fall, an dem es hängt, ist m = 6 mit g = 3: ein starrer dualer Raum L der Dimension 8 oder 9, t₀ = 1, und eine Kette, die nach (MAC2) wie 3, 4, 5 wachsen darf. Lemma B verlangt dort 18 − d ≤ 8 + 2 und ist mit d ≥ 8 erfüllt. Eine schärfere Zählung in Schritt 1 von Lemma B (bei t₀ = 1 erzeugt jeder Punkt höchstens einen Tensor in Q ⊗ T*) oder eine Kopplung von Lemma B mit der Kette könnte reichen. Ich habe das nicht versucht.

### 7.2 Gibt es ein lokales Modell mit 6m + 1?

„Lokal“ heißt: ein einzelner Punktschnitt, also Räume J ⊆ 𝒜J ⊆ 𝒦 ⊆ F^r mit einer Algebra 𝒜 von Diagonaloperatoren, die (SN), (Bu), (N), (Z2), (Z) und die Aussage (AS) als Bedingung an den einen Schnitt erfüllen.

**hergeleitet.** Für g ≤ 2 gibt es bei m ≥ 6 kein solches Modell. Die Herleitung in §6.1 benutzt nur die Kette des einen Schnitts und (AS).

**offen.** Für g ∈ {3, 4} schließt nichts, was ich kenne, ein lokales Modell aus. Der Ausschluss in §6.2 benutzt Lemma B, also vier Schnitte derselben Zerlegung und die Brent-Gleichungen an Paaren mit p′v = 1. Ein lokales Modell müsste e = 1, 𝒜L = L, d = m − 2 + h und t₀ ≤ 1 erfüllen. Ich habe keines gebaut. Zwei naheliegende Bauarten habe ich auf dem Papier angesehen, nicht gerechnet, und beide scheitern schon an einer lokalen Bedingung:

- J enthält eine Hyperebene eines Koordinatenblocks F^{Z₀}. Das verwirklicht einen Spaltenblock des Büschels, verletzt aber (SN) und (AS).
- Auswertungsmodelle auf einer Kurve (Hankel- und Gale-Bauart wie in Gesamtbericht I §3). Dort liegen die Punkte (1 : q₁(t) : q₂(t)) auf einem Kegelschnitt. Das verletzt (AS) im Grad 2, sobald D ≠ 0 ist.

**vermutet.** Ein lokales Modell mit g ∈ {3, 4} bei großem m existiert, wenn man nur die genannten lokalen Bedingungen verlangt. Mein Grund ist schwach: Keine lokale Bedingung, die ich kenne, hat bei g ≥ 3 einen in m wachsenden Preis. Ein Suchlauf nach einem solchen Modell wäre die ehrliche Antwort; ich habe keinen gemacht.

Für die Frage des Auftrags heißt das: Der Entwurf kommt für g ≥ 3 nicht mit dem lokalen Bild aus. Wer 6m + 2 in einem reinen Schnittrahmen beweisen will, braucht entweder eine lokale Fassung von Lemma B oder muss den Rahmen um die vier Punkte erweitern.

### 7.3 Warum 6m + 3 so nicht folgt

**hergeleitet.** Bei e = 2 ist g + 2ε₁ + 2ε₂ + t₁ = 8.

- g ≤ 2 fällt wie in §6.1 (mit l ≤ m + 2), für alle hinreichend großen m.
- Für g ≥ 3 erlaubt (MAC2) der Kette das Wachstum dim V_{j+1} − dim V_j = ⌊dim V_j/(j+1)⌋, also das eines freien Moduls vom Rang ⌊g/3⌋. Die Kette kann dann nach etwa √(3m) Stufen enden, und (AS) verlangt nur C(k + 3, 2) ≤ 2m. Kein Widerspruch. Das gilt schon bei e = 1 und g = 3; deshalb braucht §6.2 die Dualseite.
- Auf der Dualseite ist für 3 ≤ g ≤ 6 jetzt ε₂ ≥ 1 erlaubt, also 𝒜L ≠ L. Lemma A fällt weg. Ist ε₂ = 0, so ist L starr mit t₀ ≤ 8 − g, und Lemma B gibt mit d ≤ m + l/2 ≤ (3m + 2)/2 die Bedingung (3m − 2)/2 ≤ 8t₀ + ⌊m/3⌋, also einen Widerspruch für m ≥ 56 (grobe Zählung; vergleiche Gesamtbericht (M)).

**offen.** Der Fall e = 2 mit ε₂ ≥ 1, also ein dualer Raum mit Defekt 1 oder 2 unter 𝒜. Das ist die Stelle, für die (K-DG) und das Rechtecklemma gedacht sind (§8). Über endlichen Körpern behandelt Teil III des Gesamtberichts den Defekt mit dem Spektralfilter; über unendlichen Körpern kenne ich nichts.

## 8. Die angebotenen Werkzeuge

| Werkzeug | benutzt? | wie |
|---|---|---|
| Hilbertfunktion auf der Primärseite (MAC-K, VOS-W, K∞) | ja, in neuer Fassung | (MAC2): Macaulay-Wachstum für die Schichten der Rückkehrkette, Modul in zwei Variablen. VOS-W und K∞ nicht benutzt |
| (KD), linearer Kneser auf der Dualseite ohne Defekt | der Sache nach ja | Lemma A ist nach meiner Lesung von `antigravity-stapleton-potential.md` §2.1 dieselbe Blockzerlegung eines 𝒜-invarianten dualen Raums. Wörtlich abgeglichen habe ich es nicht |
| (K-DG), Kneser mit Defekt | nein | wäre für e = 2 nötig (§7.3) |
| Astras Rechtecklemma | nein | kein Ansatzpunkt bei e = 1, weil dort kein Defekt bleibt |
| Werkzeugregister A | nein | |
| Werkzeugregister B: Lemma 12, (AS), (1′), (Z), Mehrpunktschnitt | ja | §3 bis §5, §7.1 |

Für Abschnitt B des Registers wären zwei Zeilen neu, wenn die Gegenlesung trägt: (MAC2) und die Bilanz (Bil) mit der Folgerung „e = 1, g ≥ 3 ⟹ L starr“. Ich ändere das Register nicht.

## 9. Lean: Einschätzung

Alles in diesem Abschnitt ist **vermutet**. Ich habe nichts gebaut und nur Signaturen und den Paketbericht gelesen.

**Was das Paket schon hat.** Es ist parametrisch in d und a (n = d + 1, p = a + 1) und umfasst rund 4000 Zeilen in elf Dateien. Brauchbar für d = a = 2:

- Normalform und Basiswahl (`PlusOneFrame`, `PlusOneNormal`, `PlusOneBasis`);
- das Multiplikationsbudget `mul_budget_num` und `dual_budget_num` (das ist (Bu)), die Dualinklusion `dual_inclusion` für G = 𝒜 · D^∨ (das ist (N) in der vollen Form) und `master_inequality` (das ist g ≤ 4e) in `PlusOneBudget`, `PlusOneDual`;
- den generischen Punkt als Körper `GField K d a` mit Ableitungen, `genAlg`, `genSN1`, `genSN2`, und die gewichtete Quadrikeninjektivität `quadric_injective` (das ist (AS) im Grad 2 bei k = 0) in `PlusOneGeneric`, `PlusOneQuadric`, `PlusOneBarrier`.

Eine Textsuche nach Annahmen an d findet `3 ≤ d` nur in `PlusOneExclusion.lean`, also im Schluss von S1, nicht in den Dateien davor. Ob die früheren Dateien d = 2 wirklich tragen, zeigt erst ein Bau mit eingesetztem d = 2.

**Was neu wäre.**

1. Kette und (MAC2): Definition der C_k, (GI), (L12), die drei Schritte von §4.2. Reine lineare Algebra über einem unendlichen Körper. Mittel.
2. (AS) in jedem Grad: Auswertung von `MvPolynomial` in drei Variablen an (a(x₀), a(x₁), a(x₂)), formale partielle Ableitungen, Induktion über den Grad, und der Abstieg in Charakteristik p über den Teilkörper der p-ten Potenzen mit Ranginvarianz. Das ist der schwerste Teil der Primärseite. `quadric_injective` zeigt das Muster im Grad 2, dort mit einer eigenen Behandlung der Charakteristik 2.
3. Lemma A: Klasseneinteilung, Interpolation, Abstieg von L auf einen Unterraum über K. Mittel; die Rationalität über K ist der heikle Punkt, weil das Paket bisher ganz über dem generischen Körper arbeitet.
4. Lemma B: Auswertung einer Matrix über K[z₁, z₂] an vier Punkten und Halbstetigkeit des Rangs, der Raum sl, die Spurfaktorisierung, die direkte Summe der Y_t. Mit den vier Punkten in einer Karte (Bemerkung in §5.2) entfällt der Kartenwechsel. Dafür muss der generische Körper als Quotientenkörper von K[z₁, z₂] greifbar sein, damit „Minor ist das Nullpolynom“ einen Sinn hat. Ob `GField` das hergibt, habe ich nicht nachgesehen.
5. Die Arithmetik von §6: klein, `omega` nach Fallunterscheidung über g. Der Fall g = 2 braucht eine quadratische Abschätzung in m; dort hilft `nlinarith` oder eine feste Wahl von k.

**Umfang und Urteil.** Ich schätze die neuen Teile zusammen auf 3000 bis 5000 Zeilen, also etwa so viel wie das vorhandene Paket. Realistisch ist es, weil jeder Baustein endlichdimensionale lineare Algebra oder Polynomrechnung ist und keiner Geometrie über dem algebraischen Abschluss braucht (anders als (7) in S1). Ein Anhang zum Paket ist es nicht: Lemma A und Lemma B verlassen den generischen Körper und brauchen die Zerlegung über K selbst. Reihenfolge, falls man es angeht: erst die Prosa gegenlesen lassen (§10), dann 1 und 5 als Probe, dann 2, zuletzt 3 und 4.

Eine billigere Zwischenstufe gibt es: Die Hälfte g ≤ 2 allein ist ein Satz der Form „e = 1 ⟹ 2 rk H − rk L ∈ {3, 4}“ für m ≥ 6. Er braucht nur 1, 2 und 5 und bleibt ganz im generischen Körper.

## 10. Punkte zum gezielten Gegenlesen

In der Reihenfolge, in der ein Fehler am meisten kosten würde.

1. **Lemma B, Schritt 1.** Trägt die Halbstetigkeit so, wie sie dasteht? Insbesondere: Ist das Bild von R in Q ⊗ T* am generischen Punkt wirklich von der Dimension rk M − 2 dim S₀, und ist die Matrix in jeder der drei Karten polynomial mit demselben generischen Rang?
2. **Lemma B, Schritte 3 und 4.** Die Spurfaktorisierung und die direkte Summe der Y_t. Hier steht die einzige Benutzung von n = k = 3.
3. **Lemma A.** Folgt aus 𝒜L = L wirklich L = ⊕_γ H_γ, und ist ⊕_γ H_γ über K definiert? Die Trennung der Klassen benutzt ein x ∈ X über F, kein konstantes.
4. **Bilanz (Bil).** Die Kette 2(m − 2e + h) ≤ 2d ≤ 2j ≤ 2 dim S ≤ 2m + l, besonders (N) in der vollen Form mit beliebigem x′.
5. **(MAC2).** Schritt (b): Ist die Summe der Kerne direkt? Schritt (c): Ist die Abbildung zwischen den Kernen injektiv und landet sie im richtigen Kern?
6. **(AS) in Charakteristik p.** Der Abstieg auf F^p, und die Behandlung nicht konstanter x_c.
7. **Arithmetik in §6,** besonders g = 2 (Schwelle m ≥ 6) und g = 3 (Schwelle m ≥ 7).
8. **Normalform.** Dass u ohne Nullkoordinate wählbar ist und dass nirgends eine Erweiterung von K nötig ist.

Eine unabhängige Probe, die viel wert wäre: ein Verfahren oder ein künstliches Modell mit langer Kette (C₁ ≠ 0) und eines mit beweglichem S. Beides kam in meinen Beispielen nicht vor (§11).

## 11. Rechnungen

Alle Rechnungen modulo p = 2³¹ − 1 mit Python 3 und numpy, an Zufallsstellen. Sie sind Stimmigkeitsproben an Beispielen und zeigen nichts über beliebige Zerlegungen. Jeder Block lief unter 5 Sekunden.

**Block 1: Katalogverfahren und abgeleitete Zerlegungen.** Programm in Anhang A, es benutzt `erkundung/innere-dimension-drei-programme/schnitt.py`. Eingaben: die Katalogdateien `2x3x3`, `3x3x3`, `3x3x4`, `3x3x5`, `3x3x6`, `3x3x7`, `3x3x8`, `3x3x9`, `3x3x12` von `https://fmm.univ-lille.fr/<Format>_tensor.mpl.bz2` (abgerufen am 16.12.2026, nach Abschnitt 11.3 des Protokolls nicht ins Repo gelegt); dazu die Schulmethode für m = 1, 2, 4, direkte Summen über die Spalten von B, und eine in ⟨3,3,m⟩ eingebettete Strassen-Zerlegung der Länge 8,5m für m = 2, 4, 6 (dort ist t klein). Jede Zerlegung wird zusätzlich nach einem zufälligen Basiswechsel gerechnet. Zusammen 58 Läufe.

Je Lauf wird nachgerechnet: die Brent-Gleichungen; die Größen e, l, h, s, dim S, Δ, η₁, η₂ unabhängig voneinander und daran υ = Δ + η₁ + η₂ und g + t + 2υ = 4e; die Kette C_k und daran dim C₀ = s, dim V₂ ≤ g und (MAC2); (AS) am letzten Kettenglied ungleich null (der Rang der Produkte bis zum Grad k + 2 ist voll); S an vier Zufallspunkten und der konstante Teil als Schnitt; bei Δ = 0 die Konstanz; Lemma B mit S₀ gleich dem konstanten Teil: die Ränge an den vier Sonderpunkten gegen t₀, dim Q₀ ≤ 8t₀, dass ein zufälliger weiterer Schnitt in Q₀ landet, dim Q′ ≤ ⌊m/3⌋ und (B).

Ergebnis: Alle 58 Läufe bestehen alle Proben. Auszug:

| Zerlegung | r | e | l | h | s | dim S | Δ | υ | g | t | Kette (J, C₀, C₁) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Katalog ⟨3,3,2⟩ | 15 | 3 | 5 | 4 | 0 | 0 | 0 | 0 | 3 | 9 | 4, 0 |
| Katalog ⟨3,3,3⟩ | 23 | 5 | 8 | 6 | 0 | 3 | 0 | 4 | 4 | 8 | 6, 0 |
| Katalog ⟨3,3,4⟩ | 29 | 5 | 9 | 7 | 1 | 4 | 0 | 3 | 5 | 9 | 8, 1, 0 |
| Katalog ⟨3,3,5⟩ | 36 | 6 | 11 | 10 | 0 | 7 | 0 | 4 | 9 | 7 | 10, 0 |
| Katalog ⟨3,3,6⟩ | 40 | 4 | 10 | 8 | 4 | 6 | 0 | 0 | 6 | 10 | 12, 4, 0 |
| Katalog ⟨3,3,7⟩ | 49 | 7 | 14 | 10 | 4 | 9 | 0 | 6 | 6 | 10 | 14, 4, 0 |
| Katalog ⟨3,3,8⟩ | 55 | 7 | 15 | 12 | 4 | 6 | 0 | 0 | 9 | 19 | 16, 4, 0 |
| Katalog ⟨3,3,9⟩ | 63 | 9 | 18 | 14 | 4 | 9 | 0 | 4 | 10 | 18 | 18, 4, 0 |
| Katalog ⟨3,3,12⟩ | 80 | 8 | 20 | 16 | 8 | 12 | 0 | 0 | 12 | 20 | 24, 8, 0 |
| Strassen eingebettet, m = 2 | 17 | 5 | 7 | 4 | 0 | 5 | 1 | 9 | 1 | 1 | 4, 0 |
| Strassen eingebettet, m = 4 | 34 | 10 | 14 | 8 | 0 | 10 | 2 | 18 | 2 | 2 | 8, 0 |
| Strassen eingebettet, m = 6 | 51 | 15 | 21 | 12 | 0 | 15 | 3 | 27 | 3 | 3 | 12, 0 |

Bei den Strassen-Einbettungen ist t₀ = t ∈ {1, 2, 3}, dim Q = dim Q₀ = t, und die Ränge an den vier Sonderpunkten sind (0, 0, 0, t), nach Basiswechsel (t, t, t, t). Das ist die schärfste Probe von Schritt 1 und 2 in Lemma B, die ich habe.

**Was die Proben nicht decken.**
- Keine Zerlegung hat C₁ ≠ 0. (MAC2) und (AS) werden an echten Zerlegungen also nur für die ersten Schichten berührt.
- In keinem Lauf ist S beweglich, auch nicht bei Δ > 0. Die Aussage „Δ = 0 ⟹ S konstant“ wird also nie gegen einen Fall mit beweglichem S abgegrenzt.
- In keinem Lauf ist Q′ ≠ 0. Schritt 4 von Lemma B wird nicht berührt.
- Keine Zerlegung liegt nahe e = 1.

**Block 2: (MAC2) an Zufallsmoduln.** Programm in Anhang B. 3000 zufällige graduierte Moduln über 𝔽_p[x, y] mit p = 10007, im Grad 0 erzeugt, Rang 1 bis 4, bis zu sechs Relationen der Grade 1 bis 6; getestet wird die duale Form dim N_{j+1} ≤ dim N_j + ⌊dim N_j/(j+1)⌋ für j = 1 bis 8. Alle 24000 Schritte erfüllen die Schranke, 13789 davon mit Gleichheit.

## 12. Grenzen und Offenlegung

- Eine Sitzung, kein Subagent, keine Anfrage an ein Fremdmodell. Die Sitzung wurde einmal zusammengefasst und fortgesetzt; die Herleitungen in §3 bis §6 habe ich nach der Zusammenfassung noch einmal vollständig aufgeschrieben und dabei Lemma A und die Bilanz umformuliert.
- Ins Projektgedächtnis habe ich nichts geschrieben, und mir wurde daraus nichts eingeblendet.
- Der Entwurf ist nicht gegengelesen. Lemma A, Lemma B und (AS) in jeder Charakteristik stammen aus einem Text, der selbst nicht gegengelesen ist; die Lesenotiz des Begleitchats vermerkt für Lemma B „nicht nachgerechnet“. Meine Nachrechnung ersetzt keine unabhängige.
- Ich habe keine Literatur gesucht. Ob (MAC2) oder 6m + 2 für ⟨3,3,m⟩ irgendwo steht, weiß ich nicht. Die Angaben zu Peng–Wu, Ivanov und Bläser stammen aus dem Repo.
- Das lokale Modell (§7.2) habe ich nur auf dem Papier bedacht.
- Die Zeilenschätzung in §9 ist eine Schätzung.
- Gescheiterte Ansätze aus dieser Sitzung, die nicht in `versuche/` stehen, weil ich nur diese eine Datei liefere: (i) der Versuch, 6m + 2 allein aus der Kette und (AS) zu bekommen, scheitert an g = 3, weil die Kette dann wie ein freier Modul vom Rang 1 wachsen darf; (ii) der Versuch, es allein aus Lemma B zu bekommen, scheitert an g ≤ 2, weil dort ε₂ ≥ 1 erlaubt ist und Lemma A wegfällt. Erst die Bilanz zeigt, dass die beiden Lücken nicht zugleich auftreten.

## Anhang A: Programm zu Block 1

Aufruf: `python3 -I plus_eins.py <Pfad zu erkundung/innere-dimension-drei-programme> <Katalogdateien …>`.

```python
#!/usr/bin/env python3
"""Checks for erkundung/fable-333-plus-eins.md on given decompositions of <3,3,m>.

Outside the stages, unverified, no status. Computation on examples modulo p = 2^31 - 1, no proof.
Needs schnitt.py from erkundung/innere-dimension-drei-programme (path as first argument).

Per decomposition (orientation <3,3,m>):
  ledger      e, l, h, s, sigR, Delta, ups, g = 2h - l, t = 2m + l - 2 sigR;  g + t + 2 ups = 4e
  chain       dims of B > C_0 > C_1 > ... (C_j = {v in B : all products of at most j+1 of q_1, q_2 keep v in B}),
              c_1 <= g, growth dim V_{j+1} <= dim V_j + floor(dim V_j / (j+1))   (V_0 = P/B, V_1 = B/C_0, ...)
  AS          for random v in the last nonzero C_k: the vectors mono(q) v, deg <= k+2, are independent
  lemma A     S(p) at several random points; if Delta = 0 they must coincide
  lemma B     S_0 = intersection of S(p) over random points, c = sigR - dim S_0, t0 = t + 2c;
              rank of the rows mod S_0 at the four special points <= t0, dim Q_0 <= 8 t0,
              dim Q/Q_0 <= floor(m/3), 3m - dim S_0 <= 8 t0 + floor(m/3)
"""
import sys
from math import comb

import numpy as np

sys.path.insert(0, sys.argv[1])
import schnitt as sc  # noqa: E402

P = sc.P
rank, nullspace, modmat = sc.rank, sc.nullspace, sc.modmat


def colspace_cap(a, b):
    """Basis (columns) of the intersection of the column spaces of a and b."""
    if a.shape[1] == 0 or b.shape[1] == 0:
        return np.zeros((a.shape[0], 0), dtype=np.int64)
    ns = nullspace(np.hstack([a, (-b) % P]))
    return modmat(a, ns[:a.shape[1]])


def colbasis(a):
    """Independent columns spanning the column space."""
    if a.shape[1] == 0:
        return a
    _, piv = sc.echelon(a.T.copy())
    red = sc.echelon(a.T.copy())[0][:len(piv)]
    return red.T.copy()


def rows_at(u, v, pvec, taus):
    """Row t: (L_t(p) (x) B_t(tau))_tau as a vector of length len(taus) * 3m; L_t(p) = u_t p, B_t(tau) = tau^T v_t."""
    r, n, k = u.shape
    m = v.shape[2]
    lp = np.array([modmat(u[t], pvec.reshape(k, 1))[:, 0] for t in range(r)], dtype=np.int64)     # r x n
    parts = []
    for tau in taus:
        bt = np.array([modmat(tau.reshape(1, k), v[t])[0] for t in range(r)], dtype=np.int64)     # r x m
        parts.append(np.array([np.outer(lp[t], bt[t]).reshape(-1) % P for t in range(r)], dtype=np.int64))
    return parts


def s_space(u, v, pvec, taus):
    """S(p) = {phi : phi (x) T* in row space} as columns in K^{3m}; also dim of the row space."""
    parts = rows_at(u, v, pvec, taus)
    nmat = np.hstack(parts)
    ker = nullspace(nmat)                                   # (2*3m) x dim ker
    nm = parts[0].shape[1]
    proj = np.hstack([ker[i * nm:(i + 1) * nm] for i in range(len(taus))])
    s = nullspace(proj.T.copy()) if proj.shape[1] else np.eye(nm, dtype=np.int64)
    return s, rank(nmat), parts


def perp_basis(pvec):
    """Two independent columns tau with p tau = 0 (p has three entries)."""
    k = pvec.shape[0]
    return [x for x in nullspace(pvec.reshape(1, k)).T]


def check(name, n, k, m, u, v, w, seed):
    assert (n, k) == (3, 3)
    rng = np.random.default_rng(seed)
    r = u.shape[0]
    res = sc.analyse(n, k, m, u, v, w, seed)
    e, l, h, s, sig = res['e'], res['l'], res['h'], res['s'], res['sigR']
    g, t = 2 * h - l, 2 * m + l - 2 * sig
    # ups is computed in schnitt.py from the identity; Delta, eta1, eta2 are computed independently there
    ok = (g + t + 2 * res['ups'] == 4 * e and g >= 0 and t >= 0 and l <= m + e
          and res['ups'] == res['Delta'] + res['eta1'] + res['eta2']
          and min(res['Delta'], res['eta1'], res['eta2']) >= 0)
    print('%s <3,3,%d> r=%d e=%d | l=%d h=%d s=%d sigR=%d Delta=%d ups=%d | g=%d t=%d' %
          (name, m, r, e, l, h, s, sig, res['Delta'], res['ups'], g, t))

    # ---- chain and AS at one random point
    ax, b, wmat, z, basis = sc.make_slice(n, k, m, u, v, w, rng)
    inv0 = np.array([pow(int(x), P - 2, P) for x in ax[:, 0]], dtype=np.int64)
    q = [(ax[:, c] * inv0) % P for c in range(3)]            # q[0] = 1
    cur_out = colbasis(b)                                   # B
    spaces = [cur_out]
    cur = cur_out
    while True:
        # next = {v in cur : q1 v, q2 v in cur}
        kk = cur.shape[1]
        if kk == 0:
            break
        zero = np.zeros((r, kk), dtype=np.int64)
        sol = nullspace(np.vstack([np.hstack([(q[1][:, None] * cur) % P, (-cur) % P, zero]),
                                   np.hstack([(q[2][:, None] * cur) % P, zero, (-cur) % P])]))
        nxt = colbasis(modmat(cur, sol[:kk]))
        if nxt.shape[1] == kk:
            print('   chain does not terminate: FAIL')
            ok = False
            break
        spaces.append(nxt)
        cur = nxt
    cd = [x.shape[1] for x in spaces]                        # dim B, dim C_0, dim C_1, ...
    hv = [l] + [cd[i] - cd[i + 1] for i in range(len(cd) - 1)] + [cd[-1]]   # dim V_0, V_1, ...
    grow = all(hv[j + 1] <= hv[j] + hv[j] // (j + 1) for j in range(1, len(hv) - 1))
    c1 = hv[2] if len(hv) > 2 else 0
    ok &= (cd[1] == s) and grow and c1 <= g and hv[1] == h
    print('   chain dims (B, C_0, C_1, ...) = %s | V_j = %s | c1<=g: %s growth: %s' % (cd, hv, c1 <= g, grow))
    nz = [i for i, x in enumerate(spaces) if x.shape[1] > 0]
    kmax = nz[-1] - 1                                        # last nonzero is C_kmax (index kmax + 1)
    if kmax >= 0:
        top = spaces[kmax + 1]
        vv = modmat(top, rng.integers(1, P, size=(top.shape[1], 1), dtype=np.int64))[:, 0]
        cols = []
        for i in range(kmax + 3):
            for j in range(kmax + 3 - i):
                cols.append((pow_vec(q[1], i) * pow_vec(q[2], j) % P) * vv % P)
        rk = rank(np.array(cols).T)
        as_ok = rk == comb(kmax + 4, 2)
        ok &= as_ok and comb(kmax + 3, 2) <= 2 * m
        print('   AS: C_%d nonzero, rank of degree <= %d products = %d (want %d): %s' %
              (kmax, kmax + 2, rk, comb(kmax + 4, 2), as_ok))

    # ---- lemma A: S at several random points
    sps = []
    for _ in range(4):
        pvec = np.concatenate([[1], rng.integers(2, P, size=2, dtype=np.int64)])
        sp, rk, _ = s_space(u, v, pvec, perp_basis(pvec))
        assert sp.shape[1] == sig and rk == 2 * m + l
        sps.append(sp)
    s0 = sps[0]
    for sp in sps[1:3]:
        s0 = colbasis(colspace_cap(s0, sp))
    d0 = s0.shape[1]
    # s0 must lie in S at the fresh fourth point
    fresh = rank(np.hstack([sps[3], s0])) == sig
    c = sig - d0
    const = (c == 0)
    if res['Delta'] == 0:
        ok &= const
    ok &= fresh
    print('   lemma A: dim S = %d, constant part dim = %d (c = %d), Delta = %d -> %s' %
          (sig, d0, c, res['Delta'], 'constant' if const else 'moving'))

    # ---- lemma B with S_0 = constant part
    t0 = t + 2 * c
    qproj = nullspace(s0.T.copy()).T.copy() if d0 else np.eye(3 * m, dtype=np.int64)   # rows: functionals vanishing on S_0
    dimq = 3 * m - d0
    special = [np.array(x, dtype=np.int64) for x in ([1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 1])]
    allq = []
    rk_special = []
    for pvec in special:
        taus = perp_basis(pvec)
        parts = rows_at(u, v, pvec, taus)
        img = [modmat(qproj, part.T.copy()) for part in parts]          # dimq x r each
        rk_special.append(rank(np.vstack(img)))                      # rank of rows in Q (x) T*
        allq.extend(img)
    q0 = colbasis(np.hstack(allq)) if dimq else np.zeros((0, 0), dtype=np.int64)
    dq0 = q0.shape[1] if dimq else 0
    # every traceless pair lands in Q_0
    pvec = np.concatenate([[1], rng.integers(2, P, size=2, dtype=np.int64)])
    parts = rows_at(u, v, pvec, perp_basis(pvec))
    extra = np.hstack([modmat(qproj, part.T.copy()) for part in parts])
    inq0 = (rank(np.hstack([q0, extra])) == dq0) if dimq else True
    dqp = dimq - dq0
    b_ok = (all(x <= t0 for x in rk_special) and dq0 <= 8 * t0 and inq0 and dqp <= m // 3
            and 3 * m - d0 <= 8 * t0 + m // 3)
    ok &= b_ok
    print('   lemma B: t0 = %d, ranks at special points = %s, dim Q = %d, dim Q_0 = %d (<= %d), dim Q\' = %d (<= %d): %s' %
          (t0, rk_special, dimq, dq0, 8 * t0, dqp, m // 3, b_ok))
    print('   -> %s' % ('ok' if ok else 'FAIL'), flush=True)
    return ok


def pow_vec(x, i):
    out = np.ones_like(x)
    for _ in range(i):
        out = out * x % P
    return out


def trivial(m):
    """Schoolbook decomposition of <3,3,m>."""
    u, v, w = [], [], []
    for i in range(3):
        for j in range(3):
            for c in range(m):
                a = np.zeros((3, 3), dtype=np.int64); a[i, j] = 1
                bb = np.zeros((3, m), dtype=np.int64); bb[j, c] = 1
                cc = np.zeros((3, m), dtype=np.int64); cc[i, c] = 1
                u.append(a); v.append(bb); w.append(cc)
    return 3, 3, m, np.array(u), np.array(v), np.array(w)


def dsum(d1, d2):
    """Direct sum over the columns of B: <3,3,m1> + <3,3,m2> -> <3,3,m1+m2>."""
    _, _, m1, u1, v1, w1 = d1
    _, _, m2, u2, v2, w2 = d2
    z = lambda rr, cc: np.zeros((rr, 3, cc), dtype=np.int64)
    u = np.concatenate([u1, u2])
    v = np.concatenate([np.concatenate([v1, z(len(v1), m2)], axis=2), np.concatenate([z(len(v2), m1), v2], axis=2)])
    w = np.concatenate([np.concatenate([w1, z(len(w1), m2)], axis=2), np.concatenate([z(len(w2), m1), w2], axis=2)])
    return 3, 3, m1 + m2, u, v, w


def sandwich(d, rng):
    """Random change of basis A -> g A h^-1, B -> h B k (same tensor in other coordinates)."""
    n, k, m, u, v, w = d
    def rnd(size):
        while True:
            a = rng.integers(0, P, size=(size, size), dtype=np.int64)
            if rank(a) == size:
                return a
    def inv(a):
        size = a.shape[0]
        red, piv = sc.echelon(np.hstack([a, np.eye(size, dtype=np.int64)]))
        return red[:, size:]
    g, hh, kk = rnd(n), rnd(k), rnd(m)
    gi, hi, ki = inv(g), inv(hh), inv(kk)
    # new alpha(A) = alpha(g^-1 A h), new beta(B) = beta(h^-1 B k^-1), new C = g C k
    un = np.array([modmat(modmat(gi.T, x), hh.T) for x in u])
    vn = np.array([modmat(modmat(hi.T, x), ki.T) for x in v])
    wn = np.array([modmat(modmat(g, x), kk) for x in w])
    assert sc.brent_ok(n, k, m, un % P, vn % P, wn % P)
    return n, k, m, un % P, vn % P, wn % P


def strassen_embedded(m):
    """<3,3,m>, m even: A11 (2x2) times the first two rows of B by Strassen in column pairs, the rest schoolbook."""
    u, v, w = [], [], []
    def add(alist, blist, clist):
        a = np.zeros((3, 3), dtype=np.int64); b = np.zeros((3, m), dtype=np.int64); c = np.zeros((3, m), dtype=np.int64)
        for (i, j, x) in alist: a[i, j] += x
        for (i, j, x) in blist: b[i, j] += x
        for (i, j, x) in clist: c[i, j] += x
        u.append(a % P); v.append(b % P); w.append(c % P)
    for blk in range(m // 2):
        c0, c1 = 2 * blk, 2 * blk + 1
        A = lambda i, j, x=1: (i, j, x)
        B = lambda i, j, x=1: (i, c0 + j, x)
        C = lambda i, j, x=1: (i, c0 + j, x)
        add([A(0,0), A(1,1)], [B(0,0), B(1,1)], [C(0,0), C(1,1)])
        add([A(1,0), A(1,1)], [B(0,0)], [C(1,0), C(1,1,-1)])
        add([A(0,0)], [B(0,1), B(1,1,-1)], [C(0,1), C(1,1)])
        add([A(1,1)], [B(1,0), B(0,0,-1)], [C(0,0), C(1,0)])
        add([A(0,0), A(0,1)], [B(1,1)], [C(0,0,-1), C(0,1)])
        add([A(1,0), A(0,0,-1)], [B(0,0), B(0,1)], [C(1,1)])
        add([A(0,1), A(1,1,-1)], [B(1,0), B(1,1)], [C(0,0)])
    for c in range(m):
        for i in range(2):
            add([(i, 2, 1)], [(2, c, 1)], [(i, c, 1)])      # A12 B2
        for j in range(2):
            add([(2, j, 1)], [(j, c, 1)], [(2, c, 1)])      # A21 B1
        add([(2, 2, 1)], [(2, c, 1)], [(2, c, 1)])          # A22 B2
    d = (3, 3, m, np.array(u), np.array(v), np.array(w))
    assert sc.brent_ok(*d)
    return d


def main():
    files = sys.argv[2:]
    rng = np.random.default_rng(7)
    items = []
    loaded = {}
    for path in files:
        name = path.split('/')[-1].replace('_tensor.mpl', '')
        n0, k0, m0, u0, v0, w0 = sc.load(path, 3)
        assert sc.brent_ok(n0, k0, m0, u0, v0, w0)
        for n, k, m, u, v, w in sc.orientations(n0, k0, m0, u0, v0, w0):
            if (n, k) == (3, 3):
                items.append((name, (n, k, m, u, v, w)))
                loaded[(name, m)] = (n, k, m, u, v, w)
    for m in (1, 2, 4):
        items.append(('trivial', trivial(m)))
    keys = sorted(loaded)
    for key in keys:
        if key[1] <= 6:
            items.append(('%s(m=%d)+trivial(2)' % key, dsum(loaded[key], trivial(2))))
    if len(keys) >= 2:
        small = [key for key in keys if key[1] <= 4]
        for i in range(len(small)):
            for j in range(i, len(small)):
                items.append(('%s(m=%d)+%s(m=%d)' % (small[i] + small[j]), dsum(loaded[small[i]], loaded[small[j]])))
    for m in (2, 4, 6):
        d = strassen_embedded(m)
        items.append(('strassen-embedded', d))
        items.append(('strassen-embedded(m=%d)+trivial(3)' % m, dsum(d, trivial(3))))
    all_ok = True
    for name, d in items:
        all_ok &= check(name, *d, seed=1)
        all_ok &= check(name + ' [basis change]', *sandwich(d, rng), seed=2)
    print('ALL OK' if all_ok else 'SOME FAIL')


if __name__ == '__main__':
    main()
```

Im Programm heißt der Raum J noch B, und `sigR` ist dim S.

## Anhang B: Programm zu Block 2

```python
"""Random test of dim N_{j+1} <= dim N_j + floor(dim N_j/(j+1)), j >= 1, for graded modules N over F_p[x,y]
generated in degree 0 (the dual statement of (MAC2)).  Consistency test, no proof."""
import random
P = 10007

def rank(rows):
    rows = [r[:] for r in rows]; rk = 0; ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c] % P), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = pow(rows[rk][c], P - 2, P)
        rows[rk] = [x * inv % P for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c] % P:
                f = rows[i][c]
                rows[i] = [(x - f * y) % P for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk

def hilbert(g, rels, J):
    """rels: list of (deg, vec) with vec[c][a] = coefficient of e_c x^a y^(deg-a)."""
    out = []
    for j in range(J + 1):
        rows = []
        for deg, vec in rels:
            if deg > j: continue
            for a in range(j - deg + 1):          # multiply by x^a y^(j-deg-a)
                row = [0] * (g * (j + 1))
                for c in range(g):
                    for i in range(deg + 1):
                        row[c * (j + 1) + i + a] = vec[c][i]
                rows.append(row)
        out.append(g * (j + 1) - (rank(rows) if rows else 0))
    return out

random.seed(5); n = 0; tight = 0
for trial in range(3000):
    g = random.randint(1, 4); J = 9
    rels = []
    for _ in range(random.randint(0, 6)):
        deg = random.randint(1, 6)
        sparse = random.random() < 0.5
        vec = [[(random.randrange(P) if (not sparse or random.random() < 0.4) else 0) for _ in range(deg + 1)] for _ in range(g)]
        rels.append((deg, vec))
    h = hilbert(g, rels, J)
    for j in range(1, J):
        n += 1
        assert h[j + 1] <= h[j] + h[j] // (j + 1), (g, rels, h)
        tight += h[j + 1] == h[j] + h[j] // (j + 1)
print('checked', n, 'steps; equality in', tight)
```
