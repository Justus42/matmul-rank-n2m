Außerhalb der Stufen, ungeprüft, kein Status.

# V-VH: (V-h) bei Ersparnis eins in der Klasse θ ≥ 1 über die μ-Abbildung

- **Ziel:** h\* ≥ 2 in der Klasse k = 1, g = 0, θ ≥ 1, m ≤ 15, und damit die sechs Profile E₁₁, C₁₂, 14.7, 14.8, 15.9, 15.10 ausschließen. Gehört zu keiner Stufe. Auftrag: `erkundung/moonshots/auftrag-opus-vh-ersparnis-eins.md`. Bericht und Programme: `erkundung/moonshots/claude/opus-vh-ersparnis-eins.md` und der gleichnamige Ordner.
- **Idee:** Fables Beweis von (5) braucht Relationen mit Träger in Ω und farbunabhängige Transporter. Die Relationen durch eine Zählung ohne Straffheit gewinnen (Bericht R2: b ≥ 2k + 2l + σ₃ − e_tot), die Paarung mit den Koszul-Syzygien über eine injektive Abbildung μ : Syz → K^Ω auswerten (R1) und so h\* ≥ b − λ − τ zeigen (R5).
- **Woran es scheiterte:**
  1. **Verdrehte Transporter (H-τ).** Gruppenrelationen paaren null mit den farbunabhängigen Transportern (R3). Es gibt aber binäre Verfahren mit n > n₀ (Zeuge im Ordner, k = 0, θ = 1). Erlaubt ist n − n₀ ≤ 3θ, bei den Profilen bis n = 5. Für die verdrehten Koszul-Richtungen fehlt ein Nullbeweis. Der Weg über die Brent-Identität (G R_t in γ_t A_t und einen Rest zerlegen, kontrahieren) gibt nur den Paarungsausdruck zurück.
  2. **Gruppenrelationen in 𝕄^⊥ (H-λ).** In der Klasse θ ≥ 1 ist dim 𝕄₀^⊥ = σ₁ ≥ θ ≥ 1, und Λ kann 𝕄^⊥ schneiden. Kein Argument gefunden.
  3. **Defekt (H-e).** Die Zählung gibt bei e_tot ≥ 2 + 2l + σ₃ nichts. Ohne Straffheit ist keine Schranke für e_tot bekannt.
  4. **Testmaterial aus aufgefüllten Spannen** (HK-Blöcke plus zufällige Rang-eins-Produkte): immer n = n₀, für die Verdrehung leer. Spaltungen eines Produkts in zwei erhalten die Brent-Identität und liefern Verdrehung.
  5. **Bündel- und Gradbild** für Syz über der φ-Geraden: keine bessere Schranke für n − n₀ als 3θ; abgebrochen.
  6. **Hülle R̂:** Länge r + θ, also k̂ ≤ 0; alle Schranken leer (wie `V-SS-sechzehner-schlupf.md` Nr. 2).
- **Was man daraus lernt:**
  - Unter V1 (τ = 0) und V2 (λ = 0) reicht e_tot ≤ 2l + σ₃ für h\* ≥ 2 in der Klasse. In 335 Testverfahren, davon 115 verdreht, gelten V1 und V2 ausnahmslos. Kein Testverfahren hat aber k = 1 und θ ≥ 1.
  - Farbunabhängigkeit der Transporter ist keine Folge der Brent-Identität allein. Wer sie für minimale Verfahren zeigen will, muss die Ersparnis benutzen.
  - Wiedereinstieg: eine Schranke für n − n₀ in der Klasse (zum Beispiel über die Gradeins-Gleichungen in Bericht §5.2) oder ein Nullbeweis für die Paarung auf dem Träger von Λ.
- **Nicht abgedeckt:** k ≥ 2; g ≥ 1; die Profile 13.3, 14.3, 15.3 (h\* ≥ 2 schon nach Tafel).
- **Runde und Datum:** außerhalb der Stufen, 24.12.2026.
