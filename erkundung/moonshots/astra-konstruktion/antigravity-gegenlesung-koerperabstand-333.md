Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Kern des Körperabstands bei ⟨3,3,m⟩ (§1)

**Autor:** Antigravity (Gemini 4 Neon)

## Gesamturteil

**Urteil: trägt.**

Der Schluss in §1 von `erkundung/moonshots/astra-konstruktion/chatgpt-koerperabstand-333.md` — „endlich viele projektive Klassen linker Faktoren ⇒ homogene Relation Π vom Grad N über F = K(z₁, z₂) ⇒ mit Fables (AS) gilt C_{N−2} = 0“ — ist in beiden Prüfpunkten (a) und (b) sowie in der vorgeschalteten Konstruktion von Π vollständig korrekt und benötigt keine Reparatur. Insbesondere trägt Fables (AS) aus `erkundung/fable-333-plus-eins.md` §4.3 für beliebigen Grad N, beliebige Koeffizienten in F = K(z₁, z₂), beliebigen Überschuss e und in jeder Charakteristik einschließlich Charakteristik 2, und der Index k = N − 2 stimmt exakt mit dem Grad k + 2 = N der ausgeschlossenen Relationen überein.

| Prüfpunkt | Urteil | Belegart | Kurzbegründung |
|---|---|---|---|
| Vorstufe: Projektive Klassen ⇒ Relation Π ∈ F[X₀, X₁, X₂]_N \ {0} | trägt | hergeleitet | Höchstens M_q = (q⁹ − 1)/(q − 1) projektive Punkte in ℙ²(F), unverändert unter F-Basiswechsel; dim_F F[X₀, X₁, X₂]_N = C(N + 2, 2) > M_q liefert ein formal nichtnulltes homogenes Π mit Π(a) = 0, charakteristikfrei. |
| (a) Fables (AS) für beliebigen Grad N, Koeffizienten in F, auch Char. 2 | trägt | hergeleitet | Koeffizientenableitung (∂_i Π)(a) zerfällt über das Ideal (X₀, X₁, X₂) ohne Euler-Identität; Rückkehr im Grad j − 1 und (E1)/(E2) erzwingen Π_c = 0; in Char. p > 0 (insb. p = 2) senkt der Skalarabstieg über den Teilkörper F^p den Grad auf j/p < j. |
| (b) Indexabgleich: Kette bis C_{N−2}, Relation vom Grad bis k + 2 = N | trägt | hergeleitet | C_k sichert Rückkehr nach J bis Grad k + 1; (AS) braucht Rückkehr nur für die Formen vom Grad j − 1, da ein Faktor a(x_c), a(∂_i x_c) bzw. a^i(x_c) in (E1)/(E2) verbraucht wird. Also j − 1 ≤ k + 1 ⇔ j ≤ k + 2; mit k = N − 2 ≥ 0 ist k + 2 = N exakt. |

**Lesestand und Quellen — übernommen (Quelle).**
- `main` bei Commit `ccee1cef49aae39eef43681f5bc7c69cfab4f437`:
  - `erkundung/moonshots/astra-konstruktion/chatgpt-koerperabstand-333.md` (§1, vollständig gelesen),
  - `erkundung/fable-333-plus-eins.md` (§1 und §4.3, vollständig nachgerechnet),
  - `erkundung/chatgpt-dimension-drei-gesamtbericht.md` (Teil III.4 zum Abgleich gelesen).
- Auftrag aus Zweig `begleitchat-fable-zweiter-term` (PR #1594, Commit `75dddd1b7a1b07564a394997f3637ae9082dbf59`): `erkundung/moonshots/astra-konstruktion/auftrag-antigravity-gegenlesung-koerperabstand-333.md`.
- Keine weiteren Dateien geändert. Abbruch nach dieser einen Frage.

---

## 1. Vorstufe: Rahmen, projektive Klassen und Existenz von Π

**hergeleitet.** Gegeben sei eine Zerlegung von ⟨3,3,m⟩ über K = 𝔽_q der Länge r = 6m + e mit gestrichenen Nulltermen (also α_t ≠ 0 und β_t ≠ 0 für alle t = 1, …, r). Über F = K(z₁, z₂) mit p = (1, z₁, z₂), T = p^⊥ ⊂ F³ und U = T ⊗_F F^m (Dimension 2m) gelten folgende Schritte ohne verdeckte Annahme:

1. **Kein L_t(p) verschwindet.** Schreibt man α_t(A) = ∑_{i,j=1}^3 α_{t,ij} A_{ij} mit (α_{t,ij}) ∈ K^{3×3} \ {0}, so ist a(x)_t = L_t(p)(x) = α_t(xp) = ∑_{i=1}^3 x^(i)(α_{t,i1} + α_{t,i2} z₁ + α_{t,i3} z₂). Da mindestens eine Zeile von (α_{t,ij}) von null verschieden ist und 1, z₁, z₂ über K linear unabhängig sind, ist L_t(p) ≠ 0 in (F³)* für jedes t ∈ {1, …, r}.
2. **Wahl der F-Basis x₀, x₁, x₂ mit u = a(x₀) ∈ (F×)^r.** Jede Bedingung L_t(p)(x₀) = 0 schneidet eine echte Hyperebene in F³ aus. Weil F = K(z₁, z₂) unendlich ist, existiert x₀ ∈ F³ \ ⋃_{t=1}^r ker L_t(p). Damit hat u = a(x₀) keine Nullkoordinate, und x₀ lässt sich zu einer F-Basis x₀, x₁, x₂ von X = F³ ergänzen. Die Basisvektoren dürfen von z₁, z₂ abhängen; ein rationaler K-Punkt wird nicht benötigt.
3. **Höchstens M_q projektive Punkte in ℙ²(F).** Die linken Koeffizientenmatrizen A_t ∈ K^{3×3} \ {0} zerfallen modulo K× in höchstens M_q = (q⁹ − 1)/(q − 1) Klassen. Gilt A_{t′} = λ A_t mit λ ∈ K×, so folgt L_{t′}(p)(x) = λ L_t(p)(x) für jedes x ∈ F³, also
   (a(x₀)_{t′}, a(x₁)_{t′}, a(x₂)_{t′}) = λ · (a(x₀)_t, a(x₁)_t, a(x₂)_t)
   mit λ ∈ K× ⊆ F×. Wegen a(x₀)_t = u_t ≠ 0 ist jedes Tripel von null verschieden und definiert einen Punkt [a(x₀)_t : a(x₁)_t : a(x₂)_t] ∈ ℙ²(F). Der Basiswechsel auf x₀, x₁, x₂ wirkt als Element von PGL₃(F) und kann die Zahl verschiedener projektiver Punkte nicht vergrößern (über F können sogar verschiedene K×-Klassen zusammenfallen). Die Menge S_pts = {[a(x₀)_t : a(x₁)_t : a(x₂)_t] : 1 ≤ t ≤ r} ⊆ ℙ²(F) hat also Mächtigkeit |S_pts| ≤ M_q.
4. **Existenz einer homogenen Relation Π ≠ 0 vom Grad N.** Der F-Vektorraum F[X₀, X₁, X₂]_N der formalen homogenen Polynome vom Grad N in drei Variablen hat über jedem Körper F die Dimension C(N + 2, 2). Für jeden Punkt P_γ ∈ S_pts wähle man einen festen Repräsentanten c_γ ∈ F³ \ {0}; die Auswertung Π ↦ Π(c_γ) ist eine F-Linearform auf F[X₀, X₁, X₂]_N. Da N = N(q) minimal mit C(N + 2, 2) > M_q ≥ |S_pts| gewählt ist, hat der gemeinsame Kern dieser höchstens M_q Linearformen Dimension mindestens 1. Es existiert also ein formal nichtnulltes Polynom Π ∈ F[X₀, X₁, X₂]_N \ {0} mit Π(c_γ) = 0 für alle γ. Wegen der Homogenität vom Grad N folgt für jedes t ∈ {1, …, r} mit (a(x₀)_t, a(x₁)_t, a(x₂)_t) = μ_t c_{γ(t)} (μ_t ∈ F×):
   Π(a(x₀)_t, a(x₁)_t, a(x₂)_t) = μ_t^N Π(c_{γ(t)}) = 0.
   Dieser Schritt ist rein lineare Algebra über F und vollkommen charakteristikfrei.
5. **Kleine Randbemerkung zu k = N − 2 ≥ 0.** §1 notiert k ≥ 0 nicht ausdrücklich, doch für jede Primzahlpotenz q ≥ 2 ist M_q = (q⁹ − 1)/(q − 1) ≥ 511, woraus wegen C(32, 2) = 496 ≤ 511 < 528 = C(33, 2) stets N(q) ≥ 31 ≥ 2 und damit k = N − 2 ≥ 29 ≥ 0 folgt.

---

## 2. Prüfpunkt (a): Fables (AS) für beliebigen Grad N, Koeffizienten in F und Charakteristik 2

**hergeleitet.** Ich habe den gesamten Beweis von (AS) in `erkundung/fable-333-plus-eins.md` §4.3 (einschließlich der zugrundeliegenden Gleichungen aus §1) Schritt für Schritt auf Charakteristik 2, beliebigen Grad N, rationale Koeffizienten in F = K(z₁, z₂) und z-abhängige Basisvektoren x₀, x₁, x₂ geprüft.

### 2.1 Grundidentitäten (E1), (E2) und Ableitung von a(x)

Die Zerlegung AB = ∑_t α_t(A) β_t(B) C_t über K gilt nach Skalarerweiterung identisch für alle A ∈ F^{3×3}, B ∈ F^{3×m}. Mit W(c) = ∑_t c_t C_t ∈ X ⊗_F Y, τ_j = e_{j+1} − z_j e₁ und η = ∑_{j=1}^2 τ_j ⊗ y_j ∈ U folgt in jeder Charakteristik:
- **(E1):** W(a(x) ⊙ b(η)) = (xp)(∑_j τ_j y_jᵀ) = ∑_j x (p τ_j) y_jᵀ = 0, da p τ_j = z_j − z_j = 0.
- **(E2):** W(a^i(x) ⊙ b(η)) = (x e_{i+1}ᵀ)(∑_j τ_j y_jᵀ) = x y_iᵀ = x ⊗ π_i(η) für i = 1, 2, da e_{i+1}ᵀ τ_j = δ_{ij}. Insbesondere ist b : U → F^r injektiv.
- **Derivationen auf F:** Da z₁, z₂ algebraisch unabhängig über K sind, sind ∂₁ = ∂/∂z₁ und ∂₂ = ∂/∂z₂ in jeder Charakteristik (insbesondere Charakteristik 2) wohldefinierte K-Derivationen auf F = K(z₁, z₂) (über die Quotientenregel). Weil die Koeffizienten von α_t in K liegen (also unter ∂_i konstant sind) und ∂_i p = e_{i+1}ᵀ gilt, folgt für jedes x ∈ F³ (auch wenn x von z₁, z₂ abhängt):
  ∂_i(a(x)_t) = α_t((∂_i x) p) + α_t(x e_{i+1}ᵀ) = a(∂_i x)_t + a^i(x)_t.

### 2.2 Minimalgrad, koordinatenweise Ableitung und Koeffizientenableitung

Sei 0 ≠ v = u ⊙ b(η) ∈ C_k mit k ≥ 0. Da u keine Nullkoordinate hat, ist b(η) ≠ 0, also der Träger S_η = {t ∈ {1, …, r} : b(η)_t ≠ 0} nicht leer. Angenommen, es existiert ein homogenes Polynom Π ∈ F[X₀, X₁, X₂]_j \ {0} mit 1 ≤ j ≤ k + 2 und b(η) ⊙ Π(a(x₀), a(x₁), a(x₂)) = 0 (im Fall von §1 liefert die globale Relation vom Grad N ein solches Π mit j = N = k + 2, denn Π(a) = 0 impliziert b(η) ⊙ Π(a) = 0). Wähle ein solches Π ≠ 0 auf S_η von **minimalem** Grad j ∈ {1, …, k + 2}. (Dieses minimale Π muss nur auf S_η verschwinden, nicht notwendig auf allen r Koordinaten; das genügt für den Widerspruch.)

1. **Ableiten auf dem Träger ohne b(η) abzuleiten.** Für jedes t ∈ {1, …, r} gilt im Körper F: b(η)_t · Π(a)_t = 0. Da F nullteilerfrei ist, gilt für jedes t entweder b(η)_t = 0 oder Π(a)_t = 0 als Element von F. Im zweiten Fall ist ∂_i(Π(a)_t) = ∂_i(0) = 0 in F. Daher gilt für i = 1, 2 koordinatenweise
   b(η) ⊙ ∂_i(Π(a)) = 0.
   Es wird also ausschließlich Π(a)_t in F abgeleitet, niemals b(η)_t.
2. **Ketten- und Produktregel in jeder Charakteristik.** Schreibt man Π(X) = ∑_{|ν|=j} c_ν X^ν mit Koeffizienten c_ν ∈ F, so liefert die Produktregel für die K-Derivation ∂_i (inklusive ∂_i(f^n) = n f^{n−1} ∂_i f, die in jedem kommutativen Ring beliebiger Charakteristik gilt):
   ∂_i(Π(a)) = (∂_i Π)(a) + ∑_{c=0}^2 Π_c(a) ⊙ a(∂_i x_c) + ∑_{c=0}^2 Π_c(a) ⊙ a^i(x_c),
   wobei (∂_i Π)(X) = ∑_{|ν|=j} (∂_i c_ν) X^ν die Koeffizientenableitung (homogen vom Grad j oder 0) und Π_c = ∂Π/∂X_c die formale partielle Ableitung (homogen vom Grad j − 1 oder 0) ist.
3. **Zerlegung von (∂_i Π) ohne Euler-Identität.** Fable schreibt (∂_i Π)(a) = ∑_{c=0}^2 a(x_c) ⊙ P_{i,c}(a) mit homogenen Formen P_{i,c} vom Grad j − 1. Ein möglicher Stolperstein in Charakteristik p wäre die Euler-Identität j Q = ∑ X_c Q_c, die bei p | j zusammenbricht. Sie wird hier jedoch **nicht** benutzt: Jedes Monom X₀^{ν₀} X₁^{ν₁} X₂^{ν₂} vom Grad j ≥ 1 besitzt mindestens einen positiven Exponenten und liegt daher im Ideal (X₀, X₁, X₂). Durch direkte Partitionierung der Monome (etwa alle Terme mit ν₀ ≥ 1 zu X₀ P_{i,0}, die übrigen mit ν₁ ≥ 1 zu X₁ P_{i,1}, den Rest zu X₂ P_{i,2}) erhält man eine exakte Darstellung (∂_i Π)(X) = ∑_{c=0}^2 X_c P_{i,c}(X) mit P_{i,c} ∈ F[X₀, X₁, X₂]_{j−1} über jedem Körper beliebiger Charakteristik und für jedes j ≥ 1.
4. **Rückkehr im Grad j − 1 und Anwendung von W.** Da 0 ≤ j − 1 ≤ k + 1 und v = u ⊙ b(η) ∈ C_k ist, existiert für jede homogene Form P ∈ F[X₀, X₁, X₂]_{j−1} ein eindeutiges ε(P) ∈ U mit b(η) ⊙ P(a) = u^{j−1} ⊙ b(ε(P)) (siehe Prüfpunkt (b) unten). Einsetzen für P = P_{i,c} und P = Π_c sowie koordinatenweise Division durch u^{j−1} (erlaubt, da u_t ≠ 0 für alle t) liefert für i = 1, 2:
   0 = ∑_{c=0}^2 a(x_c) ⊙ b(ε(P_{i,c})) + ∑_{c=0}^2 a(∂_i x_c) ⊙ b(ε(Π_c)) + ∑_{c=0}^2 a^i(x_c) ⊙ b(ε(Π_c)).
   Anwendung von W vernichtet die ersten beiden Summen nach (E1) (für jedes x ∈ F³, insbesondere auch für x = ∂_i x_c ∈ F³) und gibt nach (E2):
   0 = ∑_{c=0}^2 x_c ⊗ π_i(ε(Π_c)) ∈ X ⊗_F Y  (i = 1, 2).
   Weil x₀, x₁, x₂ eine F-Basis von X bilden, folgt π₁(ε(Π_c)) = π₂(ε(Π_c)) = 0 für alle c ∈ {0, 1, 2}. Da (π₁, π₂) : U → Y ⊕ Y ein Isomorphismus ist, folgt ε(Π_c) = 0, also b(η) ⊙ Π_c(a) = u^{j−1} ⊙ b(ε(Π_c)) = 0 für c = 0, 1, 2.
5. **Minimalität erzwingt Π₀ = Π₁ = Π₂ = 0.**
   - Für j = 1 ist jedes Π_c ∈ F eine Konstante; aus Π_c · b(η) = 0 und b(η) ≠ 0 folgt Π_c = 0 für c = 0, 1, 2, also sofort Π = Π₀ X₀ + Π₁ X₁ + Π₂ X₂ = 0, Widerspruch.
   - Für j ≥ 2 ist 1 ≤ j − 1 < j ≤ k + 2; jedes nichtnullte Π_c wäre eine homogene Relation kleineren positiven Grades auf S_η, im Widerspruch zur Minimalität von j. Also gilt Π₀ = Π₁ = Π₂ = 0 als formale Polynome in F[X₀, X₁, X₂].

### 2.3 Der Skalarabstieg in Charakteristik p > 0 (insbesondere Charakteristik 2)

Sei nun char(K) = p > 0 (insbesondere p = 2). Aus Π₀ = Π₁ = Π₂ = 0 und Π ≠ 0 folgt für jeden Multiindex μ = (μ₀, μ₁, μ₂) mit |μ| = j und c_μ ≠ 0, dass μ_c · c_μ = 0 in F, also p | μ₀, p | μ₁ und p | μ₂. Insbesondere ist j = μ₀ + μ₁ + μ₂ durch p teilbar (wegen j ≥ 1 gilt j ≥ p ≥ 2, also 1 ≤ j/p < j), und Π hat die Gestalt
Π(X) = ∑_{|ν| = j/p} c_ν X^{pν}
mit c_ν ∈ F, nicht alle null.

Die entscheidende Frage bei Koeffizienten in F = K(z₁, z₂) ist, dass die Koeffizienten c_ν im Allgemeinen **nicht** im Teilkörper F^p liegen (z. B. können sie beliebige Linearkombinationen über F aus dem Lösungsraum sein). Fables Argument fängt genau das sauber ab:

1. **F^p ist ein Teilkörper von F.** In Charakteristik p ist der Frobenius-Endomorphismus F → F, f ↦ f^p, ein injektiver Körperhomomorphismus; sein Bild F^p = {f^p : f ∈ F} ist daher stets ein Teilkörper von F (sogar ohne Perfektheit von K; für K = 𝔽_q gilt überdies K^p = K und F^p = K(z₁^p, z₂^p)).
2. **Lineares System über F^p.** Betrachte die Matrix M = (M_{t,ν}) mit Zeilenindex t ∈ S_η, Spaltenindex ν ∈ ℤ_{≥0}³ (|ν| = j/p) und Einträgen
   M_{t,ν} = a(x₀)_t^{pν₀} a(x₁)_t^{pν₁} a(x₂)_t^{pν₂} = (a_t^ν)^p.
   Da a(x_c)_t ∈ F gilt, liegt jedes a_t^ν in F und folglich jeder Matrixeintrag M_{t,ν} = (a_t^ν)^p im Teilkörper F^p ⊆ F.
3. **Ranginvarianz unter Körpererweiterung.** Der Koeffizientenvektor (c_ν) von Π ist ein nichttrivialer Vektor in ker_F(M). Da die Matrix M Einträge in F^p hat, stimmt ihr Rang über F mit ihrem Rang über F^p überein (etwa weil das Gauß-Verfahren vollständig im Teilkörper F^p verläuft, bzw. ker_F(M) = ker_{F^p}(M) ⊗_{F^p} F). Daher gilt ker_{F^p}(M) ≠ 0: Es existiert ein nichtnullter Vektor (c̃_ν) mit c̃_ν ∈ F^p und ∑_{|ν|=j/p} c̃_ν (a_t^ν)^p = 0 für alle t ∈ S_η.
4. **Wurzelziehen und Gradreduktion.** Schreibe c̃_ν = d_ν^p mit (eindeutigen) d_ν ∈ F, nicht alle null. Dann gilt für jedes t ∈ S_η in F:
   (∑_{|ν|=j/p} d_ν a_t^ν)^p = ∑_{|ν|=j/p} d_ν^p (a_t^ν)^p = ∑_{|ν|=j/p} c̃_ν (a_t^ν)^p = 0.
   Da F ein Körper (also reduziert / nullteilerfrei) ist, folgt ∑_{|ν|=j/p} d_ν a_t^ν = 0 für jedes t ∈ S_η. Damit ist Π̃(X) = ∑_{|ν|=j/p} d_ν X^ν ∈ F[X₀, X₁, X₂]_{j/p} \ {0} eine homogene Relation vom Grad j/p auf S_η mit 1 ≤ j/p < j — Widerspruch zur Minimalität von j.

**Prüfung auf versteckte Annahmen.** Weder der Grad N noch die Länge r bzw. der Überschuss e unterliegen irgendeiner Einschränkung; insbesondere geht nirgends e = 1, eine Minimalitätsannahme an die Zerlegung oder (SN) als Zusatzvoraussetzung ein ((SN) ist selbst der Spezialfall j = 1). Die Ableitungen verlassen den Körper F = K(z₁, z₂) an keiner Stelle. **Prüfpunkt (a) trägt.**

---

## 3. Prüfpunkt (b): Indexabgleich (Kette bis C_{N−2}, Relation vom Grad bis k + 2 = N)

**hergeleitet.** Die Definition der Rückkehrkette stimmt in beiden Texten (`chatgpt-koerperabstand-333.md` §1 und `fable-333-plus-eins.md` §1) wörtlich überein:
- C_{−1} = J = u ⊙ b(U),
- C_k = {v ∈ J : q₁^α q₂^β ⊙ v ∈ J für alle α + β ≤ k + 1} für k ≥ 0,

mit q₀ = 1, q₁ = a(x₁)/u, q₂ = a(x₂)/u und a(x_c) = u ⊙ q_c.

1. **Rückkehrgrad für v = u ⊙ b(η) ∈ C_k.** Sei P ∈ F[X₀, X₁, X₂]_d eine homogene Form vom Grad d mit 0 ≤ d ≤ k + 1. Dann gilt
   P(a(x₀), a(x₁), a(x₂)) = u^d ⊙ P(1, q₁, q₂).
   Jedes Monom in P(1, q₁, q₂) hat die Form q₁^α q₂^β mit α + β ≤ d ≤ k + 1. Wegen v ∈ C_k liegt also P(1, q₁, q₂) ⊙ v = u ⊙ (P(1, q₁, q₂) ⊙ b(η)) in J = u ⊙ b(U). Kürzen durch u (keine Nullkoordinate) und Injektivität von b liefern ein eindeutiges ε(P) ∈ U mit P(1, q₁, q₂) ⊙ b(η) = b(ε(P)). Multiplikation mit u^d gibt exakt:
   b(η) ⊙ P(a) = u^d ⊙ b(ε(P))  für jedes 0 ≤ d ≤ k + 1.
   Insbesondere gilt dies für d = 0 (mit ε(c) = c η) und bis einschließlich d = k + 1.
2. **Verschiebung um +1 im Beweis von (AS).** Für eine Relation Π vom Grad j ≥ 1 auf S_η werden im Ableitungsschritt von §4.3 ausschließlich die homogenen Formen P_{i,c} und Π_c vom Grad d = j − 1 in b(η) ⊙ P(a) = u^{j−1} ⊙ b(ε(P)) eingesetzt; der verbleibende lineare Faktor a(x_c), a(∂_i x_c) bzw. a^i(x_c) wird direkt durch (E1) und (E2) unter W absorbiert und muss nicht zurück nach J abgebildet werden. Die notwendige und hinreichende Gradbedingung lautet daher
   0 ≤ j − 1 ≤ k + 1  ⇔  1 ≤ j ≤ k + 2.
3. **Probe an den Randfällen und bei k = N − 2.**
   - k = −1 (v ∈ C_{−1} = J): Rückkehr bis d = 0; (AS) schließt Relationen bis Grad j = k + 2 = 1 aus (das ist genau (SN): a(x) ⊙ b(η) = 0 ⇒ x = 0).
   - k = 0 (v ∈ C₀ = u ⊙ b(D)): Rückkehr bis d = 1; (AS) schließt Relationen bis Grad j = k + 2 = 2 aus (Quadrikeninjektivität).
   - k = N − 2 (wobei N = N(q) ≥ 31 ≥ 2, also k ≥ 29 ≥ 0): Rückkehr bis d = N − 1; (AS) schließt jede nichtnullte homogene Relation vom Grad 1 ≤ j ≤ (N − 2) + 2 = N aus. Da die aus den M_q projektiven Klassen konstruierte Relation Π den Grad N hat und Π(a) = 0 (somit b(η) ⊙ Π(a) = 0 für jedes η) erfüllt, kann kein 0 ≠ v ∈ C_{N−2} existieren. Es folgt exakt C_{N−2} = 0.
4. **Abgrenzung zur Folgerung C(k + 3, 2) ≤ 2m in Fable §4.3.** Dass Fables Folgerung in §4.3 nur den Raum der Formen vom Grad k + 1 (Dimension C((k + 1) + 2, 2) = C(k + 3, 2)) in J einbettet, ist kein Widerspruch zum Grad k + 2: Die Landung in J (Dimension 2m) ist nur bis Grad k + 1 gesichert, während die stärkere Injektivität der Auswertung in F^r — also (AS) selbst — tatsächlich bis Grad k + 2 gilt. In §1 von `chatgpt-koerperabstand-333.md` wird ausschließlich diese stärkere Aussage in F^r benötigt.

**Prüfpunkt (b) trägt.**

---

## 4. Abgrenzung / Abbruch

**offen (nicht Teil dieses Auftrags).** Gemäß Abbruchregel wurde ausschließlich §1 von `erkundung/moonshots/astra-konstruktion/chatgpt-koerperabstand-333.md` geprüft. Die Abschnitte §§2–3 dort (insbesondere die Anwendung von (Bil), (L12), (MAC2) bei beliebigem Überschuss e, die Teleskopierung über V_j für j = 2, …, N − 1, die expliziten Konstanten wie c(2) = 9/3959 sowie der Vergleich mit der unendlichen Grenzsteigung) wurden nicht geprüft.
