Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu chatgpt-20 (m = 10, Fall 2: fester Block und lokaler Y-Transfer)

Gegenstand: `chatgpt-20-m10-fester-block-y-transfer.md` (ChatGPT-Chat, Auftrag vom Chat außerhalb des Projekts). Von Hand gelesen am 03.12.2026, kein Rechnerlauf, kein Lean. Als gegeben genommen: T7, T8, T17, K1, D1, D2*, L1, L2, L4 aus der Übergabe; FP3–FP5; die Blockzerlegung von M und N bei R = 1; (19.1) und (19.3) aus chatgpt-19 (dort nachgerechnet).

**Ergebnis der Lesung:** Kein Fehler gefunden in §1 ((19.12)) und §2 (Ausschluss des festen FP5-Blocks). Damit entfallen bei m = 10, Fall 2 die Zweige (0, 1) und (1, 1). Offen bleiben (1, 0) und (2, 0), beide nur mit bewegtem Block.

## Nachgerechnet

- **§1, (19.12).**
  - Aus a = (A + zB)/D_z folgt a′ = c und c′ = −2b₀c.
  - Ableiten von n·a = 0 gibt n₁·a + n·c = 0 und 2n₁·c − 2b₀n·c = 0, also b₀ = n₁·c/(n·c).
  - n·c ist proportional zu c_μ (c₀ = 0), n₁·c linear in c_λ, c_μ.
- **§2.1.**
  - P(c_μS) = 0 aus T17 und a_μM ⊆ M (T_μ = 0), auch für den Summanden i = 0.
  - Mit L1, L2 und der gerichteten Projektion gilt u_μ(H_μ) ⊆ L₀.
  - Die Rechnung (19.5) gilt ohne Faktorisierung: c_μu_λ(h) − c_λu_μ(h) ∈ K″, also P(c_λu_μ(h)) = 0 und nach (19.1) Ξ(b₀u_μ(h)) = u_μ(h).
  - Für den festen Block: r(h) = b₀u_μ(h) − w_μ(h) = c_μ(π(h) + b₀h) liegt in M (b₀L₀ ⊆ K″, w_μ ∈ K′, Träger Ω), verschwindet auf B* und liegt daher in N. Folglich 0 = Ξ(r(h)) = u_μ(h).
- **§2.2.**
  - Im festen Block ist μ als konstante Richtung wählbar, damit gilt L4 auf H_μ: w_μ(H) ⊆ L₀ ∩ U.
  - D2* gibt w_μ = −c_μψ̃, also null auf B* und auf Y. Mit dem Trägerlemma (19.3) folgt w_μ(H) = 0.
- **§2.3.**
  - Die ψ-Identität ψ(m₀h₀) = m₀ψ(h₀) − c_μh₀ + u_μ(h₀) wird mit c_μ multipliziert und ergibt c_μ²h₀ = 0, also c_μh₀ = 0.
  - Dann ist Θ(−m₀h₀, μ₁h₀, μ₂h₀) = c_μh₀ = 0 auf einem nichtnullen Tripel aus J³₀. Das widerspricht T7.
  - Gebraucht werden g = 0, d = d_Ω = R = 1, t_λ > 0 und s > 0, nicht aber h* = 0, e = 0 oder die Faktorisierung.
- **§3.2, (20.6).** Die Paarabbildung W ⊕ W → F^Y, (w, v) ↦ βw − v, ist surjektiv (T8, d_Y = 0) mit Kern {(w, βw) : w ∈ I}. Also dim I = 2(k − u) − |Y| = p − 2u.

## Hinweise

- **Nicht nachgerechnet:**
  - §1: der Ausschluss des bewegten Blocks bei (0, 1) im Einzelnen; nur (19.12) ist nachgerechnet, und ChatGPT hat diesen Schritt zweimal gerechnet.
  - §3.1 (bewegte Relationslinie), (20.7), E|_Y ⊆ I.
  - §3.3: die Klassifikation des Rang-eins-Büschels (20.8).
  - §3.4.
- **Übertragbarkeit.** Der Ausschluss des festen Blocks ist ein allgemeiner Baustein für d = 1. Er gilt auch für das m = 11-Tupel (3,0,1,0,1,4,1), das s > 0 hat.
- **Kleinste fehlende Aussage für die beiden ω = 0-Zweige:** Auf keiner Y-Faser tritt eine Transferobstruktion der Form (20.8) auf, also I_P = 0 oder r_P = 0 auf den relevanten Fasern. Dann wäre χ_Y = 0, im Widerspruch zu Q17.
