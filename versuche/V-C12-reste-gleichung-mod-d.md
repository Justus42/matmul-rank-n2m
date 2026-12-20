# V-C12-reste-gleichung-mod-d: Formale Syzygienreduktion modulo D bzw. E für C₁₂

- **Ziel (übernommen aus dem Auftrag `erkundung/a10-a12/auftrag-antigravity-c12-reste.md`):** Ausschluss der beiden `u = 1`-Reste `(11, 21), (d_Ω, q_Ω) = (1, 1), f ∉ HP₂` und `(11, 20), (d_Ω, q_Ω) = (1, 1)` von C₁₂ über F₂, außerhalb der Stufen.
- **Idee (hergeleitet):** Wie in Dots E₁₁-Schluss (`chatgpt-e11-f2-letzter-datensatz.md` §3) die formale Fehlersyzygie
  - `D′ Q_F + D 𝓕_H + ℓ Q_D = B R` (für `(11, 21), f ∉ HP₂`) bzw.
  - `D′ Q_F + E 𝓕 = B R + A Q` (für `(11, 20)`)
  modulo `D` bzw. `E` zu reduzieren und über das Außenprodukt mit `R̄` einen Widerspruch zu `Q_D ∉ (D, R)` bzw. `EQ ∉ P₁ R` zu erzwingen.
- **Woran es scheiterte (hergeleitet und nachgerechnet, `erkundung/a10-a12/antigravity-c12-reste/c12_reste_check.py` Abschnitt 3):**
  - Für `(11, 21), f ∉ HP₂` gibt es in `F[s, t]₃⁴` stets schon die Lösung `D′ ≡ ℓ (mod D)`, `Q_D ≡ Q_F (mod (D, R))` (sie erzwingt zwar `D g′ = U_F` und damit binäres `D`, schließt aber nicht allgemein aus).
  - Selbst für `D′ ∦ ℓ (mod D)` existiert die explizite binäre Polynomlösung `R = (X₀, X₁, X₂, 0)`, `D = X₀`, `ℓ = X₁`, `D′ = X₂`, `B = X₂²`, `Q_D = (0, X₂(X₁ + X₂), 0, 0)`, `𝓕_H = (X₂(X₀ + X₂), 0, 0, 0)`. Hier liegt `Q_D` nicht in `(D, R)` und `f` verschwindet auf allen vier Fano-Punkten mit `X₀ = 1` (mit `P₀ = [0:0:1]`).
  - Für `(11, 20)` reduziert sich die Gleichung bei `A ∦ E` modulo `E` auf `D̄′ (R̄ ∧ Q̄_F) = Ā (R̄ ∧ Q̄)`. Das legt `Q̄` nur modulo `(E, R)` auf ein rationales Vielfaches von `Q̄_F` fest (bzw. bei `D̄′ ∥ Ā` auf `U_F = E h_lin` mit binärem `E`), widerspricht aber der formalen Zusatzrelation `Q` nicht allein durch Polynomteilbarkeit.
- **Was man daraus lernt:** Eine rein formale Grad-3-Reduktion modulo `D` bzw. `E` reicht bei C₁₂ nicht aus. Es braucht eine Kopplung an `Y`-Stützen, `Ω`-Zeilen (Normalenspalten `Z₄` / Annullator `F`) oder an den zweiten Fehler `w(h)`.
- **Runde und Datum:** antigravity-c12-reste, 20.12.2026.
