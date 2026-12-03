Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu gemini-15 (Charakteristik 2, m = 9, Fall A: V1, V2 und D)

Gegenstand: `gemini-15-char2-m9-v1-v2.md` (Gemini-App, Auftrag vom Chat außerhalb des Projekts). Von Hand gelesen am 03.12.2026. Die GF(64)- und GF(16)-Läufe liegen nicht als Skript vor und sind nicht wiederholt. Als gegeben genommen: der Rahmen aus gemini-13, D1 (p = 2k − |Y|) und die vierte Brent-Gleichung b_iπ(j) ∈ K′.

**Ergebnis der Lesung:** Kein Fehler gefunden in Schritt 1, Schritt 3 (V2) und der Herleitung von (D) in Schritt 4A. **(V2) gilt damit bedingungslos.** (V1) ist nur unter einer Dimensionsbedingung hergeleitet (Schritt 2). Fall A bleibt offen.

## Nachgerechnet

- **Schritt 1:**
  - Wohldefiniertheit von T: Der Kern von ev₂_Y ist eindimensional und wird von h₀ ⊗ 1 + h₁₁ ⊗ X² + h₂₂ ⊗ Y² erzeugt.
  - Die Formel L(f(A)h_Y) = (D_c f)(a^Ω)h_Ω gilt auf den sechs Monomen; für X² und Y² liefert erst Charakteristik 2 die Null.
  - m_ω und l_ω verschwinden auf ℓ_ω(A)(H_Y·P₁).
- **Schritt 3, Kern des Arguments:**
  - Aus k = 17 und |Y| = 34 folgt p = 0, also D = 0. Damit gilt K^Y = W ⊕ b₀W, und b₀ ist auf W injektiv.
  - Für eine kubische Relation Σ g_j(A)h_{j,Y} = 0 ist x = Σ g_j(A)v(h_j)_Y ∈ W. Der Anteil b₀h fällt heraus, weil punktweise Multiplikationen vertauschen. Ebenso ist y = Σ g_j(A)(b₀π(h_j))_Y ∈ W, und es gilt y = b₀x.
  - Die Lifts (u, w) von x und y liegen in D = 0, also x = 0.
  - Damit vertauscht T auf ganz W mit A₁ und A₂ und erhält die Fasern.
- **Schritt 3, Zusätze:** Die Faserkonstanz von b₀ auf Y ist widerlegt (sonst D ≠ 0). T_p ≠ 0 auf jeder Faser: Aus T_p = 0 folgte b₀²W_p ⊆ W_p; in Charakteristik 2 hat b₀² dieselben Eigenräume wie b₀, also b₀W_p ⊆ W_p, im Widerspruch zu W_p ∩ b₀W_p = 0.
- **Schritt 4A, (D) aus (V1) und (V2):**
  - Mit (V2) ist l_ω = m_ω∘T auf den Fasern außerhalb von L_ω null, sobald m_ω es ist.
  - Fälle k_ω = 0, 1, 2 mit f = 1, f = t + t(p₁) und f = (t + τ₁)(t + τ₂): f(A) wirkt auf W_{p_i} als f(p_i) = 0. Es gilt D_c(t²) = 0 in Charakteristik 2 und l_ω(f(A)h*_Y) = c*·h*_ω bzw. (τ₁ + τ₂)c*·h*_ω ≠ 0.
  - Das gilt auch für a^ω ∈ Y.
- **Schritt 2, Zählung:** Aus J ⊆ H_{K′} und V_H·P₁ ⊆ K′_good mit Schnitt ≤ dim J₀ folgt dim K′_good ≥ 18 − dim J₀, also dim J₀ ≥ 1, und bei dim J₀ = 1 folgt (V1). Ferner b₀π(J) ⊆ K′_good mit ρ(b₀π(j)) = π(j)_Ω, also dim(J|_Ω + π(J)|_Ω) ≤ 8. Das stimmt mit K47 bei m = 10 (≤ k − m) überein.

## Hinweise

- **(V1) bleibt bedingt.** Offen ist der Restfall dim(J|_Ω + π(J)|_Ω) ≤ 7 und dim H_{K′} + dim(J|_Ω + π(J)|_Ω) ≤ 16. Das GF(64)-Beispiel zeigt nur, dass die Ω-Daten allein diesen Fall zulassen.
- **Suchfrage (S1)–(S10).** Sie betrifft nur den Zweig, in dem (V1) gilt. Eine Suche über festen Körpern GF(2^k) kann eine Lösung finden, aber nichts über alle Körper ausschließen.
- **Nicht nachgerechnet:** die Einzelheiten von 2.1 (ρ, Eindeutigkeit), die Strukturformel T = S₁ und die Liste in 4B.
