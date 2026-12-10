Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `fable-gegenlesung-a9-lean-bruecke.md`

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: die Gegenlesung ganz. Abgleich nur der Lean-Fundstellen per Suche im Repo, kein Lean-Lauf. Gegenstand ist `chatgpt-a9-lean-bruecke.md` (Stand `3401f47`). Fable ist ein Claude-Modell; eine weitere Gegenlesung sollte ein Nicht-Claude-Modell machen.

## Was die Gegenlesung liefert

**übernommen (Quelle)** —
- **Stelle 1 (§2.2 (iii)–(iv), kubische Unisolvenz):** trägt, bedingt auf §2.2 (i)–(ii) und die Zahlen aus §2.1. Θ auf den neun Koszul-Tripeln stimmt mit beiden Lean-Formeln überein (`Theta_apply`, `decomp_gen`). Die neun Tripel sind unabhängig, (iii) braucht den Algorithmus über der Erweiterung nicht, die zehn Θ-Spalten sind λ_ω mal die zehn kubischen Monome.
- **Stelle 2 (§2.4, `split_operators` und `fiber_decomposition`):** trägt. Die drei Hypothesen von `split_operators` sind gegen den Satzkopf abgeglichen (Instanz r = 44, X = Y, M = W, b = b₀), bedingt auf dim K′ = 17, |Y| = 34, U = 0 und K″ = K′ ⊕ F^Ω aus §2.1. `fiber_decomposition` braucht nur die a-Invarianz von W; sie folgt aus K″ = K′ + F^Ω, ein eigenes `IsAModule C` ist nicht nötig. Zwei Präzisierungen: W ⊕ βW folgt aus dem Eindeutigkeitskonjunkt bei m = 0; die Fasertreue von τ braucht χ_P W ⊆ W, nicht nur die Vertauschbarkeit mit a_i.
- **Stelle 3 (§2.5, Defektgleichung):** trägt ohne Annahme über u_Ω oder dim D und ohne Charakteristik 2. Für rk π₀ = 9 genügt `famBrent_qVec_linearIndependent` (hypothesenfrei), als Beleg besser als die zitierten Stellen. Für sich gibt die Ungleichung nur u_Ω ≤ 8.
- **Nebenbefund:** Die Eindeutigkeit in `split_operators` bei m = 0 zeigt direkt l_t, n^row_t ∈ 𝒱 für t ∈ Y. Mit S = K′ folgt T ∈ End(𝒱) mit T z_t = l_t an allen Stellen; der Umweg über AF (11) und u = w = 0 in §2.3 ist für T und N entbehrlich.
- **Wichtigste Lücke:** §2.2 (ii), also die Anwendbarkeit von `witness_kernel_diag` und f = λ n^[2] auf Ω. Daran hängen (iii), (iv), (C7) und die DQ-Markierungszählung. Die Lean-Köpfe dazu lagen der Gegenlesung nicht bei. D ≠ 0 beruht allein auf der DQ-Zählung; der Zweig u_Ω ≤ 6 ist nirgends behandelt.

## Was ich nachgeprüft habe

**hergeleitet (Prosa)** —
- Alle sieben Lean-Fundstellen stehen an den genannten Zeilen: `K327Defs:175` `mem_J30`, `:184` `Theta_apply`, `FamBrent:38` `famBrent_qVec_linearIndependent` (einzige Hypothese ist der Algorithmus), `:51` `brent_groups_gen`, `:124` `decomp_gen`, `K327Operators:88` `split_operators`, `K327Fibers:231` `fiber_decomposition`.
- Die Identität Σ a_i b_i n_i² = n₀ n₁ n₂ mit n = a × b gilt in Charakteristik 2 als Polynomidentität (Ausmultiplizieren per Programm, Koeffizienten modulo 2).
- Die übrigen Rechenschritte habe ich gelesen, nicht einzeln nachgerechnet.

## Folgen für die offenen Punkte

**offen** —
- Der Punkt „Hypothesen von `split_operators` gegen den Satzkopf“ ist abgeglichen, aber nur bedingt auf die Zahlen aus §2.1 (dim K′, |Y|, U = 0, K″ = K′ ⊕ F^Ω), deren Lean-Herkunft hier nicht vorlag.
- Nächster enger Schritt: Lean-Köpfe zu §2.1 und §2.2 (ii) (`witness_kernel_diag`, `brentQ_apply` und die Quellen der Zahlen aus §2.1) gegen den Bericht abgleichen. Das ist eine Nachschlagearbeit, kein Beweis; geeignet für eine Gegenlesung durch ein Nicht-Claude-Modell mit genau diesen Dateien.
- Der Ausschluss u_Ω ≤ 6 bleibt beim laufenden ChatGPT-Auftrag `auftrag-chatgpt-a9-uomega-budget.md`.
