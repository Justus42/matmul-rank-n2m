Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats zu `fable-a9-interpolation.md`

**übernommen (Quelle)** — Fable (Console, Aufwand hoch) behandelt den dreidimensionalen Relationenraum R der zehn gepaarten Ω-Zeilen als globale Struktur. Daraus gewinnt es drei Aussagen, die für ρ = 1, 2, 3 gleich lauten und über jedem Körper der Charakteristik 2 gelten:
- **Satz A (F5):** Die zehn Rahmen M_L = (a_L; b_L) haben Rang höchstens 5. Es gibt also eine Hyperebene G = (g₁, g₂) mit g₁(a_L) + g₂(b_L) = 0 für alle L. Der Beweis geht über Lemma 1 (keine Relation auf konkurrenten Geraden, mit n^[2] wesentlich im Viererfall) und das Lemma von Hopf für nullteilerfreie Bilinearformen.
- **Satz B (F6):** Es gibt einen globalen Tensor Υ mit g₁(P)T_P + g₂(P)N_P = Υ_P auf jedem Y-Block.
- **Satz C (F10), (F11):** Σ_β δ_β ≥ 11. Damit ist der Fall mit 34 verschiedenen Eigenwerten β_t für alle ρ ausgeschlossen, und es gibt höchstens 22 verschiedene β.

Kein Zweig ist vollständig ausgeschlossen. Fable vermutet weiter, dass u_Ω = 7 nicht realisierbar ist. Die Antwort enthält kein Skript.

**hergeleitet (Prosa)** — Vom Chat nachgerechnet:
- **Lemma 1, Fall dreier konkurrenter Geraden:**
  - Die Normalen liegen in p^⊥, also gilt n₃ = αn₁ + βn₂.
  - Mit Frobenius folgt ν₃ = α²ν₁ + β²ν₂.
  - Koeffizientenvergleich bei ν₁ gibt μ₁M₁ + μ₃α²M₃ = 0, also M₁ ∝ M₃. Das widerspricht den verschiedenen Kernen n₁ ≠ n₃.
- **Satz A, ohne den Viererfall von Lemma 1:**
  - dim R = 10 − u_Ω = 3, weil die (q_L, p_L) = λ_L(a_L ⊗ ν_L, b_L ⊗ ν_L) den Raum U′ der Dimension 7 aufspannen.
  - Die Abbildung (θ, μ) ↦ (θ(ν_L)μ_L)_L landet in den Relationen der M_L, denn Σ θ(ν_L)μ_L M_L = (id ⊗ θ)(Σ μ_L M_L ⊗ ν_L) = 0.
  - Ein Nullteilerpaar hieße, dass supp μ in {L : θ(ν_L) = 0} liegt. Über dem Abschluss ist θ(n^[2]) = (p·n)² mit p_i = θ_i^{1/2}. Das sind die Geraden durch p, was Lemma 1 ausschließt.
  - Für eine nullteilerfreie Bilinearabbildung F³ × F³ → F^N über einem algebraisch abgeschlossenen Körper gilt N ≥ 3 + 3 − 1 = 5, im Sinne der Dimension des Bildspanns (Dimensionsargument mit der Segre-Varietät). Also hat der Relationenraum der M_L mindestens Dimension 5, und der Rang ist höchstens 5.

**offen** — Nicht nachgerechnet:
- der Viererfall von Lemma 1, (F2) und (F3);
- (F6) mit der Faktorisierung Λ = Υ ∘ π₀;
- dim 𝒦(ξ) = 8 und (F8);
- die Schnittdimension in Satz C und der Übergang zu (F9);
- die Spannaussage der 34 gepaarten Y-Zeilen in F^18;
- (F11) mit der Benutzung von (16).

Satz C ist die stärkste Aussage und braucht eine Gegenlesung zuerst. Alles braucht eine Gegenlesung durch ein Nicht-Claude-Modell. Die von Fable vorgeschlagenen endlichen Rechnungen (Rahmenproblem über GF(4) und GF(8), Υ-Test an Astras GF(16)-System, Spektraltest) sind nicht ausgeführt.
