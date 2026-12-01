# Bericht S12-12: Beweise von L-11, L-12, L-13 und L-15 (`R328Fasern.lean`)

Stufe 12, Runde 4, Rolle Formalisierer. Grundlage: Zweig `stufe12`, Stand c47bc26.

## 1. Ergebnis

In `lean/YangBounds/R328Fasern.lean` tragen die vier Sätze

| Nr. | Lean-Name | Schritt im Bauplan |
|---|---|---|
| L-11 | `YangBounds.R328.fibers_YO` | (5.1) |
| L-12 | `YangBounds.R328.k2_eq_fiber` | (5.2) |
| L-13 | `YangBounds.R328.dsp_eq_prod` | (5.3) |
| L-15 | `YangBounds.R328.KOn_Om_le_Kpp` | (5.6) |

kein `sorry` mehr. Der Wortlaut aller vier Aussagen ist unverändert: Der Diff entfernt nur die vier `sorry` und eine Zeile des Modulkommentars („All four carry a `sorry`.“), die durch einen Hinweis auf diesen Auftrag ersetzt ist. Keine anderen Dateien unter `lean/` sind geändert.

**Lokaler Bau** (Lean 4.36.0 aus dem GitHub-Release von `leanprover/lean4`, Mathlib über `lake exe cache get` von `cache.mathlib.org`): `lake build` „Build completed successfully (4451 jobs)“. Gesperrt war nur `release.lean-lang.org` (elan-Toolchain-Download, 403); die Toolchain kam deshalb aus dem GitHub-Release und wurde mit `elan toolchain link` eingebunden. Mit dem Skript des Workflows auf diesem Bau-Log:

- `SORRY: 16 declaration(s) with 'declaration uses sorry' in the build log`
- `SORRY: 16 'sorry' token(s) in the sources outside comments`

(vorher laut S12-10: je 20; die Differenz sind genau die vier Sätze dieses Auftrags). Axiom-Bericht lokal:

- `R328|L-11|STANDARD|YangBounds.R328.fibers_YO`
- `R328|L-12|STANDARD|YangBounds.R328.k2_eq_fiber`
- `R328|L-13|STANDARD|YangBounds.R328.dsp_eq_prod`
- `R328|L-15|STANDARD|YangBounds.R328.KOn_Om_le_Kpp`

Maßgeblich ist der Lauf in GitHub Actions auf dem Pull Request; Lauf- und Jobnummer meldet der Thread dem Orchestrator.

## 2. Hilfssätze (in dieser Datei)

Alle mit Präfix `fas_`, ohne `sorry`:

- `fas_mem_Y_or_Om`: unter (SC) liegt jeder Index in `Y` oder `Ω` (aus `Fam.scaled_basics_gen`).
- `fas_not_mem_Y_of_Om`: `Y` und `Ω` sind disjunkt.
- `fas_Y_iff`: unter (FE) gilt `t ∈ Y ↔ t′ ∈ Y` bei gleichem `a`-Punkt (Vorbild `hG0a` in `Fam3.k2`).
- `fas_cover`: `K^{T_ξ} ⊆ M_ξ + b_0·M_ξ` mit `M_ξ = K″ ∩ K^{T_ξ}` (Vorbild `hcover`; Eingänge `Fam.decomp_gen` Teil 1 und `K327.fiber_decomposition` Teil (i)).
- `fas_Om_eq`: für Fasern in `Ω` gilt `M_ξ = K^{T_ξ}` (Vorbild `hOmF`; benutzt L-11).
- `fas_Y_card`: im Gleichheitsfall `2r = 2·dim K″ + |Y|` gilt für jede Faser `T ⊆ Y` die Gleichung `|T| = 2·dim M_T`. Beweis: die lokalen Ungleichungen `2·(|T_ξ| − d_ξ) ≤ |T_ξ ∩ Y|` aus `Fam3.k2` (dort `hloc`) werden summiert; die Summe ist wegen der Gleichheit gleich `|Y|`, also gilt jede einzelne mit Gleichheit (`Finset.sum_eq_sum_iff_of_le`). Leere Fasern (Punkt nicht im Bild) sind gesondert behandelt.

## 3. Beweisgang je Satz

- **L-11.** Teil 1 wie `hfibYO` in `Fam3.k2`. Teil 2: aus (FE) für `t ≠ t′` entweder `α_t = α_{t′}` oder beide Rang 1; Letzteres widerspricht `t ∈ Ω`.
- **L-12.** Mit `M = K″ ∩ K^T` und `f = b_0·`: `|T| = dim K^T ≤ dim(M + f(M))` (`fas_cover`), `dim(M + f(M)) + dim(M ∩ f(M)) = dim M + dim f(M)` und `dim f(M) + dim ker(f|_M) = dim M`; mit `|T| = 2·dim M` (`fas_Y_card`) folgt `M ∩ f(M) = 0` und `ker(f|_M) = 0`. Dann `b_0·x = y ∈ M ∩ f(M) = 0`, also `x ∈ ker(f|_M) = 0`.
- **L-13.** `U × U ⊆ D` direkt (auf `Y` verschwinden `u` und `s`, denn `Y ∩ Ω = ∅`). Umgekehrt für `(u, s) ∈ D` und `t ∈ Y`: die Faser `T` von `t` liegt in `Y` (L-11); `x = χ_T·u`, `y = χ_T·s` liegen in `K″ ∩ K^T` (`K′ ⊆ K″`, `χ_T·K″ = K″ ∩ K^T`), und `b_0·x = y` wegen `G(u, s)|_Y = 0`. L-12 gibt `x = 0`, also `u(t) = 0` und `s(t) = b_0(t)·u(t) = 0`. Jeder Index außerhalb von `Ω` liegt in `Y`, also `u, s ∈ K^Ω`.
- **L-15.** `v ∈ K^Ω` als Summe `Σ_t v(t)·e_t` (`pi_eq_sum_univ`). Für `t ∈ Ω` liegt die Faser von `t` in `Ω` (L-11), also `e_t ∈ K^{T} = K″ ∩ K^{T}` (`fas_Om_eq`); für `t ∉ Ω` ist `v(t) = 0`.

## 4. Hinweis der Wegprüfung zu (5.2 b)

Die Wegprüfung vermerkt, dass in (5.2 b) die Umkehrinklusion `M_T + b_0·M_T ⊆ K^T` nicht ausgeschrieben ist. Der Lean-Beweis von L-12 braucht sie nicht: Er benutzt nur `K^T ⊆ M_T + b_0·M_T` (`fas_cover`) und Dimensionsgleichungen. Die Umkehrinklusion ist dennoch richtig (wie im Modulkommentar des Gerüsts angegeben), wird hier aber nicht formalisiert.

## 5. Abweichungen vom Wortlaut, Lücken

Keine Abweichungen vom Wortlaut. Keine Lücken gemeldet. Keine Änderungswünsche an anderen Dateien.

## 6. Geänderte Dateien

- `lean/YangBounds/R328Fasern.lean`
- `lean/prosa/s12_12_bericht.md` (dieser Bericht)

## 7. Verbrauch

Keine Subagenten, keine Fremdmodell-Anfragen. Rechenblöcke: Mathlib-Cache laden und lokaler Bau, jeder Block unter 30 Minuten. Dauer aus Git: Vergabe 17:57 UTC, Commits auf dem Zweig `claude/project-thread-pv19sr`.
