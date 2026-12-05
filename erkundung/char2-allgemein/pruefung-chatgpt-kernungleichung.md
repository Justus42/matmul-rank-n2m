Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats zu `chatgpt-kernungleichung.md`

**übernommen (Quelle)** — Kernaussagen: (1) Ein oberer Dreieckszeuge T(x) ersetzt `symmSix`; die Kopplung lautet Σ aᵢeᵢ = u(j) + Θ(j_A) ohne Faktor 2. Damit entfällt W2a, der Verlust ist δ_T = dim D_* (Diagonalkern mit zusätzlichen ersten Brent-Bedingungen). (2) Für W1 gilt rk(u_λ, w_λ) = ε + σ mit σ ≤ d + p_λ, p_λ = dim P(b₀W_λ). (3) Ohne W2: s ≤ 2(ε + σ) ≤ 3x + 2p_λ. (4) Zusammen: 5s ≤ 12g + 24d + h* + δ_T + 6t − 2ν. K ≤ 3 ist nicht erreicht; offen sind δ_T und p_λ.

**hergeleitet (Prosa)** — Nachgerechnet: Identität (18). Aus u(h) = ρ(ah) − aρ(h) + ch und cρ(·) = b₀u(·) − w(·) an h und ah folgt c²h = (c + ab₀)u(h) − b₀u(ah) + w(ah) − a·w(h), ohne Division. Die Injektivität von h ↦ c²h folgt wie in Paket 11 aus `c_comb_injective`. Die Kopplung (5) ist plausibel: a^T T b + b^T T a = Θ((T + T^T)a); in Charakteristik 2 hat T + T^T keine Diagonale.

**offen** — Nicht nachgerechnet: die Kernidentifikation (8), die Folge (1) und (15). Die Gegenmodelle in §1.3 und §2.3 sind ausdrücklich keine Brent-Verfahren. Wie groß δ_T und p_λ an echten Verfahren sind, ist unbekannt; vorhandene Messskripte (`erkundung/defektprofile/messlauf.py`, `erkundung/defektklassifikation/`) könnten das zeigen.
