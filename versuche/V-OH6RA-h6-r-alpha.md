Außerhalb der Stufen, ungeprüft, kein Status.

# V-OH6RA: r_α bei r = 0 allein, ohne Modell von A⊗X_in

- **Ziel:** Den Fall (12, 1, 12) bei u = 0, ρ′ = 1 schließen (r = 0, Fall I, slackS = 0, j = 12), zuerst über den Vorschlag aus `erkundung/char2-allgemein/antigravity-gegenlesung-h6-opus.md` Teil 2 Punkt 3: die Kernform K = K_loc ⊕ ⟨(r_α, 0)⟩ aus OGL Lemma K, mit r_α direkt in den Gruppen der Farben 1 und 2 gelesen.
  - Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-r-alpha.md`, Teil 2.
  - Bericht und Programme: `erkundung/char2-allgemein/opus-14-3-h6-r-alpha.md` und der gleichnamige Ordner. Was getragen hat (Inaktivmodelle in A⊗X_in, Lemma F), steht dort.
- **Idee:** Bei r = 0 ist ker r̄ = A*, also R_α ∈ Im T für alle α, und (r_α, 0) ∈ K_loc (OGL Lemma K (2)). Die Zerlegung R_α = T(ι_α) mit ι_α ∈ L₁ ∩ L₂ liefert Spalten c_i ∈ A und Λ₀ ∈ A⊗L₀. Diese Spalten sollten in den Gruppen der Farben 1 und 2 zusammen mit Lemma T′ einen Widerspruch geben.
- **Woran es scheiterte:**
  - Bei r = 0 ist das genau ORR Lemma Z (4), (7), also die Zerlegung (E6). Ohne Quotienten modulo V_r (V₀ = 0) liest ORR Satz 4/5 die Spalten schon vollständig in allen drei Farben. Dort besteht (12, 1, 12) (Tot = 13). Lemma T′ mit W = 0 ist Lemma T. Neue Information gibt r_α bei r = 0 also nicht.
  - Der Grund: Die Spaltenabstraktion kennt nur die Spannräume der Spalten in A, nicht die Werte in X_in. Die Punktrelation Σ_P P⊗w_P = 0 muss aber in A⊗X_in modulo K = K_loc gelten. Das sieht erst ein Modell von X_in = F₂^{2κ₀}/K_loc.
- **Was man daraus lernt:**
  - Der Vorschlag trägt erst als Kernform eines Inaktivmodells: X_in = F₂^{2κ₀}/(K_loc + ⟨r_α⟩), die Punktrelation je Farbe gezählt. Bei r = 0 ist das die Stufe B/C mit K = K_loc, bei r ≥ 1 kommt die Wahl der Mengen S_P dazu (`ralpha.py` im Programmordner des Berichts).
  - Grenzen des Modellwerkzeugs: Es braucht k = 1 (Träger von M aus Stufe A). Bei k = 0 ist die freie Aufzählung von κ₀ Geraden zu groß, und in Fall II ist r_α nicht definiert (OGL §7).
- **Runde und Datum:** außerhalb der Stufen, 28.12.2026.
