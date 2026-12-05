Außerhalb der Stufen, ungeprüft, kein Status.

# Paket 14: Restprofile, Steigung 150/31 und eins über Yang für m ≥ 17

**übernommen (Quelle)** — Auftrag: `erkundung/char2-allgemein/auftrag-lean-150-31.md`. Grundlage ist `main` bei `a7ec9abada54b011739d3805285334f2b90844b3` (Merge von PR #518). Eine Claude-Code-Sitzung außerhalb der Stufen, ohne Subagenten und ohne Fremdmodelle. Prosa-Vorlage: `erkundung/char2-allgemein/chatgpt-restprofile.md` (§2 für (12), §3 für (13) bis (17), §4 für m = 21, Anhang A), dazu die Lesenotiz `pruefung-paket-13-restprofile.md`. Lean-Muster: `paket-13/` und `paket-12/`.

## Ergebnis in Kürze

**hergeleitet (Prosa)** — Alle drei Ziele sind in Lean umgesetzt, ohne `sorry` und ohne Annahme an die Charakteristik. `#print axioms` nennt für jeden neuen Satz genau `[propext, Classical.choice, Quot.sound]`.

- Ziel 1: (13) `u_λ(E) ⊆ S ∩ L₀`, (15) `2·dim(V₀ ∩ E) ≤ b_E + min(d, 2R, 2ν)`, daraus `s ≤ 3g + 6d` und `150·m ≤ 31·R(⟨3,2,m⟩)` über jedem Körper.
- Ziel 2: `24m + 7 ≤ 5·R(⟨3,2,m⟩)` für alle m ≥ 17 mit m ≡ 0, 1 (mod 5) und m ≠ 21, über jedem Körper.
- Ziel 3: Die beiden Profile bei m = 21 fallen über jedem Körper. Damit gilt der Satz aus Ziel 2 für alle m ≥ 17 mit m ≡ 0, 1 (mod 5), ohne die Ausnahme m = 21.

**hergeleitet (Prosa)** — Der Lean-Weg weicht an mehreren Stellen von der Prosa ab (siehe „Befunde zur Prosa“ und „Abweichungen“). Am wichtigsten: §4.3 braucht keine Charakteristik 2, und der Frobenius-Schritt in §4.4 braucht keine zwei guten Richtungen. Ein Prosa-Schritt, der nicht trägt, wurde nicht gefunden.

## Neue Dateien

**hergeleitet (Prosa)** — Pfade relativ zu `erkundung/steigung-150-31/lean/paket-14/`.

| Datei | Inhalt | Zeilen |
| --- | --- | --- |
| `SlopeRestProfiles.lean` | Ziel 1 und Ziel 2 (Modul `YangBounds.SlopeRestProfiles`) | 559 |
| `SlopeTwentyOne.lean` | Ziel 3 und die Erweiterung (Modul `YangBounds.SlopeTwentyOne`) | 943 |
| `ChallengeSlope15031.lean`, `SolutionSlope15031.lean` | Hauptsatz zu Ziel 1 | 57, 23 |
| `ChallengeYangPlusOneSeventeen.lean`, `SolutionYangPlusOneSeventeen.lean` | Hauptsatz zu Ziel 2 | 58, 24 |
| `ChallengeYangPlusOneSeventeenAll.lean`, `SolutionYangPlusOneSeventeenAll.lean` | Hauptsatz zu Ziel 2 mit Ziel 3 | 58, 24 |
| `bericht-14.md` | dieser Bericht | |

## Hauptsätze

**hergeleitet (Prosa)** — Namensraum `MatMulRank`, Aussage über `MatMulRank.tensorRank` aus `lean/MatMulRank/Definitions.lean`. Jede Solution-Datei führt mit `tensorRank_eq_yangBounds` (aus `lean/MatMulRank/Solution.lean`) auf den genannten Satz in `YangBounds` zurück.

| Satz | Aussage | Solution, Zeile | Challenge, Zeile | Grundlage |
| --- | --- | --- | --- | --- |
| `rank_three_two_slope_150_31` | `150 * m ≤ 31 * tensorRank K 3 2 m` | `SolutionSlope15031.lean:15` | `ChallengeSlope15031.lean:50` | `YangBounds.lower_bound_slope_150_31` (`SlopeRestProfiles.lean:461`) |
| `rank_three_two_yang_plus_one_seventeen` | `17 ≤ m → m % 5 = 0 ∨ m % 5 = 1 → m ≠ 21 → 24 * m + 7 ≤ 5 * tensorRank K 3 2 m` | `SolutionYangPlusOneSeventeen.lean:15` | `ChallengeYangPlusOneSeventeen.lean:50` | `YangBounds.lower_bound_yang_plus_one_seventeen` (`SlopeRestProfiles.lean:516`) |
| `rank_three_two_yang_plus_one_seventeen_all` | `17 ≤ m → m % 5 = 0 ∨ m % 5 = 1 → 24 * m + 7 ≤ 5 * tensorRank K 3 2 m` | `SolutionYangPlusOneSeventeenAll.lean:15` | `ChallengeYangPlusOneSeventeenAll.lean:50` | `YangBounds.lower_bound_yang_plus_one_seventeen_all` (`SlopeTwentyOne.lean:902`) |

**hergeleitet (Prosa)** — Alle drei Sätze nehmen nur `(K : Type u) [Field K]`. Es gibt keine Annahme an `(2 : K)`, an Endlichkeit oder Unendlichkeit von `K`.

## Sätze in `SlopeRestProfiles.lean`

**hergeleitet (Prosa)** — Namensraum `YangBounds.Slope.Brent`, wenn nicht anders angegeben. Bezeichnungen wie in den Paketen 3 und 13: `H = f₀(N)` (`S8.f0N`), `ψ` (`psi`) mit Kern `E` (`HE`) und Rang `b_E` (`bE`), `T = E ∩ V₀` (`Tsp`), `u_λ` auf `H` (`uOnH`), `r_E(λ) = rk(u_λ|_E)` (`rE`, in der Prosa R), `ν(λ) = rk(u_λ|_Y)` (`nu`), `EE = u₁(E) + u₂(E)`, `S = subP1 M (S4BedingterAusschluss.Jspace M)`, `U` (`Usp`).

| Zeile | Satz | Inhalt |
| --- | --- | --- |
| 53 | `finrank_V0_le_T_add_bE` | `s ≤ t + b_E` |
| 90 | `psi_liftH` | (14) als Rohfassung: `ψ(a_λ h)` über `π` und `b₀` |
| 101 | `c_mul_T_eq` | auf `E`: `c_λ h = u_λ(h)|_Ω − ψ(a_λ h)` |
| 125 | `tPair_injective` | `(h₁, h₂) ↦ c₁h₁ + c₂h₂` ist auf `T × T` injektiv |
| 151 | `tPair_mod_U_injective` | dasselbe modulo `U` |
| 199 | `two_T_le_bE_add_EE` | `2t ≤ b_E + dim EE` |
| 300 | `two_T_le_bE_add_two_nu` | `2t ≤ b_E + 2ν(λ)` für eine gute Richtung |
| 321 | `two_T_le_bE_add_two_rE` | `2t ≤ b_E + 2r_E(λ)` für eine gute Richtung |
| 341 | `uOnHE_range_le_A` | (13): `im(u_λ|_E) ⊆ S ∩ L₀` für jede Richtung `λ` |
| 374, 379 | `EE_le_A`, `finrank_EE_le_d` | (13): `EE ⊆ S ∩ L₀`, `dim EE ≤ d` |
| 387 | `rank_filter` | (15): `2t ≤ b_E + min(d, min(2r_E, 2ν))` für eine gute Richtung |
| 399 | `bE_add_rE_le` | `b_E + r_E(λ) ≤ 2g + 4d`, wenn `c_λ ≠ 0` auf Ω |
| 410 | `two_s_le` | (16), erste Stufe: `2s ≤ 3b_E + 2r_E(λ)` |
| 419 | `s_bound_three` | `s ≤ 3g + 6d` im bewegten Rahmen |
| 427 | `slope_150_31_moving` | `150m ≤ 31r` im bewegten Rahmen |
| 446 | `YangBounds.slope_150_31_algorithm_length` | `150m ≤ 31r` für jedes Verfahren über jedem Körper |
| 461 | `YangBounds.lower_bound_slope_150_31` | Ziel 1 für `YangBounds.tensorRank` |
| 467 | `YangBounds.no_short_profile_seventeen` | ganzzahlige Fallprüfung zu Ziel 2 |
| 483 | `YangBounds.exclude_short_scaled_seventeen` | Fallprüfung auf einen bewegten Rahmen angewandt |
| 499 | `YangBounds.yang_plus_one_seventeen_algorithm_length` | Ziel 2 für jedes Verfahren |
| 516 | `YangBounds.lower_bound_yang_plus_one_seventeen` | Ziel 2 für `YangBounds.tensorRank` |

## Sätze in `SlopeTwentyOne.lean`

| Zeile | Satz | Inhalt |
| --- | --- | --- |
| 42 | `frobenius_linearIndependent` | in Charakteristik 2 bleibt lineare Unabhängigkeit unter koordinatenweisem Quadrieren erhalten |
| 117 | `psi_liftH_eq` | (14): `ψ(a_λ h) = a_λ ψ(h) + u_λ(h)|_Ω − c_λ h` für `h ∈ V₀` |
| 150 | `c_comb_Kprime` | (5) mit `Z ∩ K′ = 0`: aus `c₁A + c₂B ∈ K′`, `A, B ∈ H` folgt `A = B = 0` |
| 199 | `psi_V0_zero` | §4.3: aus `u_i(E) = 0`, `u_i(H)|_Y = 0` und `ψ(H) ⊆ c₁T + c₂T` folgt `ψ(V₀) = 0` |
| 260 | `s_le_t_of_bE_eq` | §4.3: `b_E = 2t` erzwingt `s ≤ t` |
| 287 | `finrank_Lam_le` | `dim Λ + dim(ψ(H) ∩ U) ≤ b_E` für `Λ = {(h₁, h₂) ∈ H × H : c₁h₁ + c₂h₂ ∈ ψ(H) + U}` |
| 373 | `lift_consequences` | §4.4: aus `b_E = 3t` und `s = t + b_E` folgen `a₁T, a₂T ⊆ V₀` und `ψ(H) ∩ U = 0` |
| 485 | `second_lift` | §4.4 mit `2 = 0`: `u_i(a_i x) = 0` und `ψ(a_i² x) = 0` für `x ∈ T` |
| 515 | `w_at_lift` | §4.4: `w_i(a_i x) = c_i² x` |
| 555 | `nu_add_sigma_le` | (12): `ν + σ ≤ g + 2d`, wenn `c_λ ≠ 0` auf Ω |
| 606 | `finrank_S_inf_U_le` | `dim(S ∩ U) ≤ g + 2d` |
| 617 | `c_sq_mem` | §4.4: `c_i² x ∈ S ∩ U` für `x ∈ T` |
| 643 | `six_independent` | §4.4, Frobenius-Schritt: `h, a₁²h, a₂²h, h′, a₁²h′, a₂²h′` sind unabhängig, wenn `c₁²h = c₂²h′`, `0 ≠ h ∈ V₀`, Charakteristik 2 |
| 708 | `twenty_one_profile` | bei m = 21 und `5r ≤ 24m + 6` bleiben nur (v,g,d,e,h*,s) = (3,1,1,0,0,8) und (4,0,1,0,0,6) |
| 727 | `exclude_twenty_one_moving` | §4: beide Profile fallen, in jeder Charakteristik |
| 869 | `YangBounds.exclude_short_scaled_twenty_one` | §4 auf einen skalierten Rahmen angewandt |
| 877 | `YangBounds.yang_plus_one_seventeen_all_algorithm_length` | Ziel 2 mit Ziel 3 für jedes Verfahren |
| 895 | `YangBounds.lower_bound_yang_plus_one_twenty_one` | `24·21 + 7 ≤ 5·R(⟨3,2,21⟩)` |
| 902 | `YangBounds.lower_bound_yang_plus_one_seventeen_all` | Ziel 2 mit Ziel 3 für `YangBounds.tensorRank` |

## Aufbau

### Ziel 1: (13), (15), s ≤ 3g + 6d und 150/31

**hergeleitet (Prosa)** — (13), `uOnHE_range_le_A`: Für `h ∈ E` ist `u_λ(h) = −brentU(j)` für die Koszul-Syzygie `j` von `h` (`directional_factor`), also `u_λ(h) ∈ S` (`moving_brent_range`). `syzygy_dimension` gibt daraus die erste Bedingung von `L₀`. Für die zweite, `b₀u_λ(h) ∈ K″`, kommt aus `directional_d2` `b₀u_λ(h) − w_λ(h) = c_λ(π(h) + b₀h)`. Die rechte Seite ist null: Auf Ω ist `π(h) + b₀h = ψ(h) = 0`, auf Y ist `c_λ = 0` (`cVec_zero_off_Om`). Also `b₀u_λ(h) = w_λ(h) ∈ K′ ⊆ K″` (`decomp_Kprime_le_Kpp`), und `u_λ(h) ∈ S ∩ L₀`. Das gilt für jede Richtung `λ` und in jeder Charakteristik. Mit `finrank_S_inf_L0` (Paket 1) folgt `dim EE ≤ d`.

**hergeleitet (Prosa)** — (15), `rank_filter`: Für `h ∈ T` liegt `a_λ h` in `H` (`liftH`), und `c_λ h = u_λ(h)|_Ω − ψ(a_λ h)` (`c_mul_T_eq`). Die Paarabbildung `T × T → V`, `(h₁, h₂) ↦ c₁h₁ + c₂h₂` ist nach (5) (`c_comb_injective`, Paket 6) injektiv. Sie bleibt modulo `U` injektiv, weil ihr Bild über die Koszul-Syzygie `(−(a₁h₁ + a₂h₂), h₁, h₂)` in `Z` liegt (`c_comb_mem_Z`), `U ⊆ K′` und `Z ∩ K′ = 0`. Ihr Bild liegt in `ψ(H) + Fehlerraum` (`tPair_range_le`). Der Fehlerraum hat Dimension höchstens `dim EE ≤ d` (`two_T_le_bE_add_EE`). Modulo `U` ist der Fehler von `u_i` höchstens vom Rang `ν(e_i)`: Verschwindet der Y-Anteil, so liegt `u_i(h)` in `K′` mit Träger in Ω, also in `U` (`ker_tErrY_le`). Für eine gute Richtung (`GoodDirection`, Paket 3) gilt `ν(e_i) ≤ ν(λ)` und `r_E(e_i) ≤ r_E(λ)`. Das gibt die Terme `2ν` und `2r_E`.

**hergeleitet (Prosa)** — `s ≤ 3g + 6d`, `s_bound_three`: `s ≤ t + b_E` und `2t ≤ b_E + 2r_E` geben `2s ≤ 3b_E + 2r_E ≤ 3(b_E + r_E)`. Weiter ist `b_E + r_E(λ) ≤ rk F_λ = ε + σ ≤ 2g + 4d` (`rank_directional_H_eq` aus Paket 3, `pair_rank_bound` aus Paket 13), wenn `c_λ ≠ 0` auf Ω. Die gute Richtung kommt aus `exists_good_direction` über `F = RatFunc k`, das immer unendlich ist.

**hergeleitet (Prosa)** — 150/31, `slope_150_31_moving`: DIM2 `5s = 3m − 8x + 10g + 15d + 15e + 5h*`, DIM1 `x = v + g + 2d + 2e + h*` (`slope_dimension_identities`), Nichtnegativität (`koszul_defects_nonneg`), `s ≤ 3g + 6d` und `x = 5r − 24m`. Daraus `3m ≤ 8x + 5g + 15d ≤ 8x + 7,5x`, also `6m ≤ 31x` und `150m ≤ 31r`, wie (17). Lean schließt mit `omega`.

**übernommen (Quelle)** — Die Rangbrücke ist die aus Paket 13 (`slope_198_41_algorithm_length`): Körperwechsel zu `RatFunc K`, `removeZeroAlpha`, `Fam.frame_gen`, `exists_moving_frame`.

### Ziel 2: m ≥ 17, m ≡ 0, 1 (mod 5), m ≠ 21

**hergeleitet (Prosa)** — `no_short_profile_seventeen` ist eine rein ganzzahlige Aussage mit `m` als Variable. Voraussetzungen: `x = 5r − 24m ≤ 6`, DIM1, DIM2, Nichtnegativität der fünf Defekte und von `s`, K39b (`2 ≤ s → 3 ≤ v`), P11 (`d = 0 → s = 0`) und `s ≤ 3g + 6d`. Aus der Restklasse folgt `x ∈ {0, 1, 5, 6}`, aus DIM1 folgen `d ≤ 3`, `g ≤ 6`, `e ≤ 3`. Danach `interval_cases` über `x`, `d`, `g`, `e` und `omega` in jedem Fall. `m` wird nicht aufgezählt: DIM2 und `s ≤ 3g + 6d` geben `3m ≤ 8x + 5g + 15d ≤ 48 + 45`, also `m ≤ 31` in jedem verträglichen Fall, und `omega` arbeitet damit direkt.

**hergeleitet (Prosa)** — `exclude_short_scaled_seventeen` wendet die Fallprüfung auf einen bewegten Rahmen an. K39b ist `large_s_defect` (Paket 6), P11 ist `zero_d_s_eq_zero` (Paket 11) und braucht `FiberProp`. `FiberProp` liefert `Fam.frame_gen`, übertragen mit `moving_fiberProp` (Paket 6). K39a, Yangs Schranke, (12) und das quadratische Budget werden für Ziel 2 nicht gebraucht.

### Ziel 3: m = 21

**hergeleitet (Prosa)** — Profile, `twenty_one_profile`: Dieselben Filter wie in Ziel 2 lassen bei m = 21 und `5r ≤ 24m + 6` genau die beiden Profile (v,g,d,e,h*,s) = (3,1,1,0,0,8) (Fall B) und (4,0,1,0,0,6) (Fall A) übrig, wie in §4 der Prosa.

**hergeleitet (Prosa)** — Sättigung (§4.1), in `exclude_twenty_one_moving`: Für eine gute Richtung `λ` über `RatFunc k` gelten `s ≤ t + b_E`, `2t ≤ b_E + 2r_E`, `2t ≤ b_E + 2ν`, `b_E + r_E ≤ ε + σ`, `ε ≤ g + 2d` (`moving_direction_bound`), `σ ≤ g + 2d` (`sigma_bound`), `ν + σ ≤ g + 2d` ((12), `nu_add_sigma_le`, neu in diesem Paket) und `n = b_E + dim E`. Mit den Profilwerten gibt `omega` `r_E(λ) = 0` und `ν(λ) = 0`. Aus der Maximalität der guten Richtung folgen `u_i(E) = 0` und `u_i(H)|_Y = 0` für beide Koordinatenrichtungen. Dann ist entweder `b_E = 2t` oder `(b_E, t, s, n) = (6, 2, 8, 11)`.

**hergeleitet (Prosa)** — (12), `nu_add_sigma_le`: `im u_λ` und `W_λ` liegen im Raum `X_λ = {u ∈ S : P(b₀u) ∈ P(c_λ V)}`, dessen Dimension höchstens `g + 2d` ist (`projected_error_budget'` und `projected_c_top_bound`). Für `im u_λ ⊆ X_λ` sorgen `moving_brent_range` und `directional_projected`. Für `W_λ ⊆ X_λ` sorgen `directional_second_mem`, `b0_image_Usp_le` und `omega_le_c_image` (Paket 13, die Inklusion P(K^Ω) ⊆ P(c_λ V)). Die Einschränkung auf Y tötet `W_λ`, weil `W_λ ⊆ U` Träger in Ω hat. Die Rangformel für die Einschränkung von `X_λ` auf Y gibt `ν + σ ≤ dim X_λ`.

**hergeleitet (Prosa)** — Fall `b_E = 2t` (§4.3), `s_le_t_of_bE_eq`: Wegen `u_i(E) = 0` ist `ψ(a_i x) = −c_i x` für `x ∈ T` (`psi_lift_T`), also `c₁T + c₂T ⊆ ψ(H)`, und bei `b_E = 2t` gilt Gleichheit. Für `h ∈ V₀` sei `ψ(h) = c₁x + c₂y` mit `x, y ∈ T`, und `ψ(a₁h) = c₁x′ + c₂y′` mit `x′, y′ ∈ T`. (14) gibt `c₁(x′ − a₁x + h) + c₂(y′ − a₁y) = u₁(h)`. Die rechte Seite liegt in `K′`, die Klammern liegen in `H`. Nach `c_comb_Kprime` ist `y′ = a₁y`, also `c₁y = −ψ(a₁y) = 0` und `y = 0` (`c_mul_eq_zero`). Ebenso gibt die zweite Richtung `x = 0`. Also `ψ(V₀) = 0`, `V₀ ⊆ T`, `s ≤ t`, im Widerspruch zum Profil. Dieser Zweig braucht keine Charakteristik 2.

**hergeleitet (Prosa)** — Fall `(b_E, t) = (6, 2)` in Charakteristik 2 (§4.4):
1. `lift_consequences`: Wegen `s = t + b_E` ist `ψ(V₀) = ψ(H)`. Jedes `c_i x` mit `x ∈ T` hat also ein Urbild in `V₀`. Die zweite Projektion von `Λ` enthält `T + a₁T` und die erste `T + a₂T`, je von Dimension `2t = 4` (`finrank_T_sup_liftT`). `Λ` enthält `T × 0` und `0 × T`. Mit `dim Λ + dim(ψ(H) ∩ U) ≤ b_E = 6` folgen: Die Kerne der Projektionen auf `Λ` sind genau `T × 0` und `0 × T`, `ψ(H) ∩ U = 0`, und `a₁T, a₂T ⊆ V₀`.
2. `second_lift`: (14) an der Stelle `a_i x ∈ V₀` gibt `ψ(a_i²x) = u_i(a_i x) − 2a_i c_i x`. Mit `2 = 0` ist `ψ(a_i²x) = u_i(a_i x) ∈ ψ(H) ∩ U = 0`. Also `u_i(a_i x) = 0` und `a_i²x ∈ E`.
3. `w_at_lift` und `c_sq_mem`: Aus `directional_d2` folgt `w_i(a_i x) = c_i² x`. Weil `u_i(a_i x) = 0`, liegt `w_i(a_i x)` in `W_{e_i} ⊆ S ∩ U` (`directional_second_mem`, Paket 13, für jede Richtung). Also `c_i² T ⊆ S ∩ U`.
4. `dim(S ∩ U) ≤ g + 2d = 3` (`finrank_S_inf_U_le`), und `c₁²T`, `c₂²T` sind je zweidimensional (`cSqT_injective`). Sie schneiden sich: Es gibt `x, y ∈ T` mit `x ≠ 0` und `c₁²x = c₂²y`.
5. `six_independent`: Die sechs Vektoren `c₂x, c₂a₁x, c₂a₂x, c₁x, c₁a₁x, c₁a₂x` sind unabhängig, nach (5) und K35a (`degree_one_independent`, Paket 5). Nach `frobenius_linearIndependent` sind auch ihre koordinatenweisen Quadrate unabhängig. Eine Relation zwischen `x, a₁²x, a₂²x, y, a₁²y, a₂²y` wird koordinatenweise mit `c₂²x` multipliziert. Mit `c₁²x = c₂²y` ergibt das eine Relation zwischen den Quadraten. Also sind die sechs Vektoren unabhängig.
6. Alle sechs liegen in `E` (Schritt 2 und `T ⊆ E`), aber `dim E = n − b_E = 5`. Widerspruch.

**hergeleitet (Prosa)** — Fall `(b_E, t) = (6, 2)` mit `2 ≠ 0`: Wie in der Prosa (§4.1, letzter Absatz) wird das alte quadratische Budget benutzt: `quadratic_dimension_budget` (Paket 4), `quadratic_target_bound`, `Y_error_bound` und `rank_EE_le` (Paket 3). Mit `r_E = ν = h* = 0` gibt `omega` den Widerspruch.

**übernommen (Quelle)** — Die Rangbrücke für Ziel 2 und Ziel 3 ist die aus Ziel 1, mit `FiberProp` aus `Fam.frame_gen`. `yang_plus_one_seventeen_all_algorithm_length` unterscheidet m = 21 (`exclude_short_scaled_twenty_one`) und m ≠ 21 (`exclude_short_scaled_seventeen`).

## Befunde zur Prosa

**hergeleitet (Prosa)** — Die Prosa-Kette (12) bis (17) und §4 trägt in Lean. Kein Schritt musste fallen gelassen werden. Die folgenden Befunde betreffen Stellen, an denen Lean weniger braucht als die Prosa oder an denen die Prosa ungenau ist.

**hergeleitet (Prosa)** — Befund 1: (13) gilt für jede Richtung `λ`, nicht nur für gute. Die Terme `2R` und `2ν` in (15) brauchen die gute Richtung, der Term `d` nicht.

**hergeleitet (Prosa)** — Befund 2: §4.3 braucht keine Charakteristik 2. Die Prosa stellt §4.3 unter die „Liftrechnung in Charakteristik 2“ (§4.2). Dort werden die Diagonalterme in (23) über `2 = 0` gestrichen. Lean benutzt (14) direkt und schließt über (5) mit `Z ∩ K′ = 0` (`c_comb_Kprime`). Der Ansatz `h = a₁x + a₂y + e` und die Quotienten `H/T` werden nicht gebraucht.

**hergeleitet (Prosa)** — Befund 3: Charakteristik 2 wird in §4.4 genau an einer Stelle gebraucht: `ψ(a_i²x) = u_i(a_i x) − 2a_i c_i x` (Prosa (26), (27)). Sonst ist §4.4 charakteristikfrei, auch der Liftschritt (25).

**hergeleitet (Prosa)** — Befund 4: Die Wahl zweier guter Richtungen `(1, t₁)`, `(1, t₂)` und das Lösen eines 2×2-Systems in (29) bis (31) sind nicht nötig. Die Koordinatenrichtungen `e₁`, `e₂` liefern `c_i²T ⊆ W_{e_i} ⊆ S ∩ U` direkt, weil `directional_second_mem` für jede Richtung gilt. Es genügt `dim(S ∩ U) ≤ g + 2d = 3`. Dass `W_λ` für alle guten Richtungen derselbe Raum ist (Prosa (19)), wird nicht gebraucht.

**hergeleitet (Prosa)** — Befund 5: In der Sättigung werden die Werte von `p` und `q` (Prosa: `p = q = 1` bzw. `p = q = 2`) nicht gebraucht.

**hergeleitet (Prosa)** — Befund 6: Der Frobenius-Schritt braucht keinen perfekten Körper und keine Division. `frobenius_linearIndependent` benutzt eine Linksinverse von `Fintype.linearCombination`, die dualen Koeffizienten und `sum_pow_char`.

**hergeleitet (Prosa)** — Befund 7: Ziel 2 braucht nicht den im Auftrag genannten Weg (Fallprüfung für m ≤ 41, dazu 150/31 oder 198/41 für große m). Mit `s ≤ 3g + 6d` erledigt eine einzige ganzzahlige Fallprüfung alle m auf einmal, und K39a sowie Yangs Schranke entfallen. Die Fallprüfung zählt `x`, `d`, `g`, `e` auf, nicht `m`.

## Abweichungen

**hergeleitet (Prosa)** — Der Quotient `L ⊆ (H/T)²` aus §4.2 und §4.4 ist in Lean durch den Unterraum `Λ ⊆ H × H` ersetzt, mit `dim Λ + dim(ψ(H) ∩ U) ≤ b_E`. Der Prosa-Schritt „([e], 0) ∈ L, also e ∈ T“ wird durch die Aussage über die Kerne der Projektionen auf `Λ` ersetzt. Als Nebenprodukt kommt `ψ(H) ∩ U = 0` heraus, das in Schritt 2 benutzt wird.

**hergeleitet (Prosa)** — (16) ist in Lean als `2s ≤ 3b_E + 2r_E` gefasst, ohne das Minimum. Für `s ≤ 3g + 6d` reicht das.

**hergeleitet (Prosa)** — Die Profile bei m = 21 werden in Lean nicht als realisierbar behauptet. `twenty_one_profile` sagt nur, dass kein anderes Profil die Filter besteht.

## Build

**übernommen (Quelle)** — Umgebung:

- Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
- Lake version 5.0.0-src+611c117 (Lean version 4.36.0)
- Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` (`git -C .lake/packages/mathlib rev-parse HEAD`), wie in `lean/lake-manifest.json`
- `lean/lakefile.toml` und `lean/lake-manifest.json` unverändert

**übernommen (Quelle)** — Die Toolchain `lean-4.36.0-linux` lag im Scratch-Verzeichnis der Sitzung und wurde mit `elan toolchain link` eingebunden. `lake exe cache get` lief in 56 s.

**übernommen (Quelle)** — Wie in Bericht 13 wurden die Abhängigkeiten und die neuen Dateien nur für die Läufe nach `lean/` kopiert. Danach wurden sie mit `cmp` als bytegleich bestätigt (alle Exitcode 0) und entfernt. Danach gab `git status --porcelain` nur `?? erkundung/steigung-150-31/lean/paket-14/` aus, und `git diff --exit-code HEAD` endete mit Exitcode 0. Kopien (Quelle → Ziel unter `lean/`):

```text
erkundung/steigung-bauplan/paket-a/SlopePolynomial.lean → YangBounds/SlopePolynomial.lean
erkundung/steigung-bauplan/paket-b/SlopeFrame.lean → YangBounds/SlopeFrame.lean
erkundung/steigung-bauplan/paket-d/SlopeErrorSpace.lean → YangBounds/SlopeErrorSpace.lean
erkundung/steigung-bauplan/paket-e/SlopeMovingRelations1.lean → YangBounds/SlopeMovingRelations1.lean
erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean → YangBounds/SlopeDimensions.lean
erkundung/steigung-150-31/lean/paket-1/SlopeBrentFixed.lean → YangBounds/SlopeBrentFixed.lean
erkundung/steigung-150-31/lean/paket-2/SlopeBrentMoving.lean → YangBounds/SlopeBrentMoving.lean
erkundung/steigung-150-31/lean/paket-3/SlopeQuadratic.lean → YangBounds/SlopeQuadratic.lean
erkundung/steigung-150-31/lean/paket-4/SlopeQuadraticBound.lean → YangBounds/SlopeQuadraticBound.lean
erkundung/steigung-150-31/lean/paket-5/SlopeGrowth.lean → YangBounds/SlopeGrowth.lean
erkundung/steigung-150-31/lean/paket-6/SlopeGrowthTwo.lean → YangBounds/SlopeGrowthTwo.lean
erkundung/steigung-150-31/lean/paket-6/SlopeFiberK52.lean → YangBounds/SlopeFiberK52.lean
erkundung/steigung-150-31/lean/paket-11/SlopeHasse.lean → YangBounds/SlopeHasse.lean
erkundung/steigung-150-31/lean/paket-13/SlopeOmega.lean → YangBounds/SlopeOmega.lean
erkundung/steigung-150-31/lean/paket-14/SlopeRestProfiles.lean → YangBounds/SlopeRestProfiles.lean
erkundung/steigung-150-31/lean/paket-14/SlopeTwentyOne.lean → YangBounds/SlopeTwentyOne.lean
erkundung/steigung-150-31/lean/paket-14/ChallengeSlope15031.lean → MatMulRank/ChallengeSlope15031.lean
erkundung/steigung-150-31/lean/paket-14/SolutionSlope15031.lean → MatMulRank/SolutionSlope15031.lean
erkundung/steigung-150-31/lean/paket-14/ChallengeYangPlusOneSeventeen.lean → MatMulRank/ChallengeYangPlusOneSeventeen.lean
erkundung/steigung-150-31/lean/paket-14/SolutionYangPlusOneSeventeen.lean → MatMulRank/SolutionYangPlusOneSeventeen.lean
erkundung/steigung-150-31/lean/paket-14/ChallengeYangPlusOneSeventeenAll.lean → MatMulRank/ChallengeYangPlusOneSeventeenAll.lean
erkundung/steigung-150-31/lean/paket-14/SolutionYangPlusOneSeventeenAll.lean → MatMulRank/SolutionYangPlusOneSeventeenAll.lean
```

**übernommen (Quelle)** — Befehle aus `lean/`, mit Exitcode und Laufzeit (real). Vor dem Schlussbau wurden die Bauprodukte von `SlopeRestProfiles` und `SlopeTwentyOne` unter `.lake/build` gelöscht, damit beide Module neu übersetzt werden.

| Befehl | Exitcode | Laufzeit |
| --- | --- | --- |
| `lake exe cache get` | 0 | 56 s |
| `lake build YangBounds.SlopeOmega YangBounds.YangN3 MatMulRank.Solution` | 0 | 1 min 21 s |
| `timeout 1800 lake build YangBounds.SlopeRestProfiles YangBounds.SlopeTwentyOne MatMulRank.SolutionSlope15031 MatMulRank.SolutionYangPlusOneSeventeen MatMulRank.SolutionYangPlusOneSeventeenAll` | 0 | 27,9 s |
| `lake env lean YangBounds/SlopeRestProfiles.lean` | 0 | 8,5 s |
| `lake env lean YangBounds/SlopeTwentyOne.lean` | 0 | 15,2 s |
| `lake env lean MatMulRank/ChallengeSlope15031.lean` | 0 | 1,3 s |
| `lake env lean MatMulRank/SolutionSlope15031.lean` | 0 | 1,6 s |
| `lake env lean MatMulRank/ChallengeYangPlusOneSeventeen.lean` | 0 | 1,2 s |
| `lake env lean MatMulRank/SolutionYangPlusOneSeventeen.lean` | 0 | 1,5 s |
| `lake env lean MatMulRank/ChallengeYangPlusOneSeventeenAll.lean` | 0 | 1,2 s |
| `lake env lean MatMulRank/SolutionYangPlusOneSeventeenAll.lean` | 0 | 1,5 s |
| `lake env lean MatMulRank/Char2Check14.lean` (nur Scratch) | 0 | 1,7 s |

**übernommen (Quelle)** — Auszug aus der Ausgabe des Schlussbaus:

```text
ℹ [5424/5433] Built YangBounds.SlopeRestProfiles (9.1s)
ℹ [5426/5433] Built MatMulRank.SolutionSlope15031 (1.1s)
ℹ [5428/5433] Built MatMulRank.SolutionYangPlusOneSeventeen (1.1s)
ℹ [5430/5433] Built YangBounds.SlopeTwentyOne (16s)
ℹ [5432/5433] Built MatMulRank.SolutionYangPlusOneSeventeenAll (1.1s)
Build completed successfully (5433 jobs).
```

**übernommen (Quelle)** — Die Bau-Ausgabe enthält für die neuen Module keine Warnung. Die Warnungen im Log stammen aus vorhandenen Dateien (`Basic`, `YangN3Teil2`, `LemmaP444`, `SatzE444` und andere). Jede Challenge meldet die vorgesehene Warnung `declaration uses 'sorry'` in Zeile 50. Eine Durchsuchung der neuen Dateien außer den Challenges nach `sorry`, `admit`, `native_decide`, `axiom` am Zeilenanfang und `opaque` ergab keine Treffer.

**übernommen (Quelle)** — Übersetzungsläufe während der Entwicklung (`lake env lean` oder `lake build` mit dem jeweiligen Modul, Schlussläufe eingeschlossen): 9 für `SlopeRestProfiles.lean`, 6 für `SlopeTwentyOne.lean`. Die Fehler der Zwischenläufe waren Lean-technisch, zum Beispiel ein fehlendes Lemma `Submodule.map_le_range` (richtig: `LinearMap.map_le_range`), der Namenskonflikt bei `Jspace`, eine fehlende Instanz `Module.Free` für `Tsp`, `omega` mit verschiedenen Atomen für denselben Term und `Matrix.cons_val_five`, das es nicht gibt.

### Probe über ZMod 2

**übernommen (Quelle)** — `Char2Check14.lean` lag nur im Scratch-Verzeichnis und während des Laufs unter `lean/MatMulRank/`. Danach wurde die Datei entfernt. Inhalt: Importe der drei Solution-Module und von `Mathlib.Algebra.Field.ZMod`, Instanz `Fact (Nat.Prime 2)`, drei `example`: Ziel 1 für `ZMod 2` und allgemeines `m`, Ziel 2 für `ZMod 2`, Ziel 2 mit Ziel 3 für `ZMod 2` und `m = 21`. Dazu `#check` der Köpfe. Exitcode 0. SHA-256 der Probe: `f4b93a9dfb0af6b432f98e2c54e6a472cfec44a92038811e420c416568af6fc6`. Ausgabe:

```text
MatMulRank.rank_three_two_slope_150_31 (ZMod 2) : ∀ (m : ℕ), 150 * m ≤ 31 * MatMulRank.tensorRank (ZMod 2) 3 2 m
MatMulRank.rank_three_two_yang_plus_one_seventeen_all
  (ZMod 2) : ∀ (m : ℕ), 17 ≤ m → m % 5 = 0 ∨ m % 5 = 1 → 24 * m + 7 ≤ 5 * MatMulRank.tensorRank (ZMod 2) 3 2 m
```

## Aussagen-Abgleich

**übernommen (Quelle)** — Für jeden Hauptsatz wurde aus den getrennten Läufen von Challenge und Solution die `#check`-Ausgabe samt Fortsetzungszeilen herausgeschnitten (`sed` vom Satznamen bis vor die Axiomzeile). `cmp` ergab für alle drei Paare Exitcode 0. Der Block von `-- BEGIN SHARED DEFINITIONS` bis einschließlich `-- END SHARED DEFINITIONS` (33 Zeilen) stimmt in allen drei Challenge-Dateien mit `lean/MatMulRank/Challenge.lean` und mit `lean/MatMulRank/Definitions.lean` überein (`cmp`, je Exitcode 0). SHA-256 des Blocks ohne abschließenden Zeilenumbruch: `7403d8085c34213b33f9d9bd588a82d5aa64f251f2281188fb47f7e4035967de`. Gemeinsame `#check`-Ausgaben:

```text
MatMulRank.rank_three_two_slope_150_31.{u} (K : Type u) [Field K] (m : ℕ) : 150 * m ≤ 31 * MatMulRank.tensorRank K 3 2 m
```

```text
MatMulRank.rank_three_two_yang_plus_one_seventeen.{u} (K : Type u) [Field K] (m : ℕ) (hm : 17 ≤ m)
  (hmod : m % 5 = 0 ∨ m % 5 = 1) (h21 : m ≠ 21) : 24 * m + 7 ≤ 5 * MatMulRank.tensorRank K 3 2 m
```

```text
MatMulRank.rank_three_two_yang_plus_one_seventeen_all.{u} (K : Type u) [Field K] (m : ℕ) (hm : 17 ≤ m)
  (hmod : m % 5 = 0 ∨ m % 5 = 1) : 24 * m + 7 ≤ 5 * MatMulRank.tensorRank K 3 2 m
```

## Axiome

**übernommen (Quelle)** — Ausgabe der Solution-Läufe:

```text
'MatMulRank.rank_three_two_slope_150_31' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.rank_three_two_yang_plus_one_seventeen' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.rank_three_two_yang_plus_one_seventeen_all' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**übernommen (Quelle)** — Die Challenge-Läufe nennen zusätzlich `sorryAx`, wie vorgesehen.

**übernommen (Quelle)** — Ausgabe von `lake env lean YangBounds/SlopeRestProfiles.lean` (21 Zeilen) und `lake env lean YangBounds/SlopeTwentyOne.lean` (19 Zeilen), jeweils ohne Dateipräfix:

```text
'YangBounds.Slope.Brent.finrank_V0_le_T_add_bE' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.psi_liftH' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.c_mul_T_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.tPair_injective' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.tPair_mod_U_injective' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.two_T_le_bE_add_EE' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.two_T_le_bE_add_two_nu' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.two_T_le_bE_add_two_rE' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.uOnHE_range_le_A' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.finrank_EE_le_d' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.rank_filter' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.bE_add_rE_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.two_s_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.s_bound_three' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.slope_150_31_moving' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.slope_150_31_algorithm_length' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.lower_bound_slope_150_31' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.no_short_profile_seventeen' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.exclude_short_scaled_seventeen' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.yang_plus_one_seventeen_algorithm_length' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.lower_bound_yang_plus_one_seventeen' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.frobenius_linearIndependent' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.psi_liftH_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.c_comb_Kprime' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.psi_V0_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.s_le_t_of_bE_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.finrank_Lam_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.lift_consequences' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.second_lift' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.w_at_lift' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.nu_add_sigma_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.finrank_S_inf_U_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.c_sq_mem' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.six_independent' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.twenty_one_profile' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.exclude_twenty_one_moving' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.exclude_short_scaled_twenty_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.yang_plus_one_seventeen_all_algorithm_length' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.lower_bound_yang_plus_one_twenty_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.lower_bound_yang_plus_one_seventeen_all' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Prüfsummen (SHA-256)

**übernommen (Quelle)** — Neue Dateien, Vorlagen und Auftrag. Der SHA-256 dieses Berichts steht in der PR-Beschreibung.

```text
a03749353de4d957d6fb6a9ae4a75c2f1ee135b652b60bd16ebecfbd52170b1d  erkundung/steigung-150-31/lean/paket-14/ChallengeSlope15031.lean
0c671466a9a8037e74cd9bb69995e50190f765619a504d1ea6aa5a163e6bb802  erkundung/steigung-150-31/lean/paket-14/ChallengeYangPlusOneSeventeen.lean
bfa53c1afe9d05ab5b3a79b42368939f37a0c782b906feaaf2cb6d6a8289b507  erkundung/steigung-150-31/lean/paket-14/ChallengeYangPlusOneSeventeenAll.lean
e473a55dfe98876df401e442fac30067ffe99a14e203f731f6589d3b5123c7f5  erkundung/steigung-150-31/lean/paket-14/SlopeRestProfiles.lean
d148b252cb29e399145639c19c4cd0d42b3b2c1749f90a2ac7bad24e87d164a8  erkundung/steigung-150-31/lean/paket-14/SlopeTwentyOne.lean
fc0a0e41f71b0af47badbe6cc91209661126afde4feed1bbddcf2d01d11e4475  erkundung/steigung-150-31/lean/paket-14/SolutionSlope15031.lean
088859950e90688d2c14b6b43f6ad4389dae036938aa702602ffc917222ec6b0  erkundung/steigung-150-31/lean/paket-14/SolutionYangPlusOneSeventeen.lean
9d0421bc66814654e6e0329b83416ed1553a95341bf3008da1f7046c38f904dd  erkundung/steigung-150-31/lean/paket-14/SolutionYangPlusOneSeventeenAll.lean
e78563b7bc43f3166047c825811d9da21c6ef59495bc3fdd336b292173c477ef  erkundung/char2-allgemein/auftrag-lean-150-31.md
5e766f2832d146952f3a6b372b8b8eba9ee2e30cb8c6a63b98ef66387a3f5efd  erkundung/char2-allgemein/chatgpt-restprofile.md
ffd0515ef53939b3d314bff84b59151de0909a394241e35879b130821de663f6  erkundung/char2-allgemein/pruefung-paket-13-restprofile.md
e4db8dd3292f573b42b433c28f283007d7a4cb9d7651978a86c2d32f0239c42d  erkundung/steigung-bauplan/paket-a/SlopePolynomial.lean
f32a01f9b4f1658c76b095431bcc92f51a7440165468ab8b04c47ce6618ca416  erkundung/steigung-bauplan/paket-b/SlopeFrame.lean
f830efcb9976278a3b1d006b5b6f4037bb69d416c0681f5e0036a21b999b14c4  erkundung/steigung-bauplan/paket-d/SlopeErrorSpace.lean
ff999968ba60be21654392fd549b4c16e4a5fc12793cc6a8e50910c9f584b0ba  erkundung/steigung-bauplan/paket-e/SlopeMovingRelations1.lean
8c40912a400b90330f5b270432d281ffc60e1970fa6e8d4301663b923d47f3d8  erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean
d0b09190df9c41d028ad06557b7ee265402dbff23ccce46d46ab37dc2996c85b  erkundung/steigung-150-31/lean/paket-1/SlopeBrentFixed.lean
a02403d57c8fb0943125e7281dbe88556838b7ecccf804a95eb13dab65e6bc66  erkundung/steigung-150-31/lean/paket-2/SlopeBrentMoving.lean
018d3bad30cc7054ca72ac58bf5dcce2f1c07a5344fe7b6559d37b0b71ff5001  erkundung/steigung-150-31/lean/paket-3/SlopeQuadratic.lean
58227ac8c822bf994eafe399fa75accb345e035897ea3242b57fefafbc4f449a  erkundung/steigung-150-31/lean/paket-4/SlopeQuadraticBound.lean
879ed0f6655cedb31aabd5bb36cef2312808f360ab6cb85a34522731be1baafe  erkundung/steigung-150-31/lean/paket-5/SlopeGrowth.lean
67c3cc72b79ae979dcafdbc19b661da2e6c11d7c4417ba776b51427da6aa6042  erkundung/steigung-150-31/lean/paket-6/SlopeGrowthTwo.lean
9d69951041c41c746cfb90e36e1d8f11bb63b730ffc6f9fa6b53316d5c47ff5c  erkundung/steigung-150-31/lean/paket-6/SlopeFiberK52.lean
70402386a3db183770f52f8e31a682aedb9855d201085e3a138dcc38142a136f  erkundung/steigung-150-31/lean/paket-11/SlopeHasse.lean
a99df51d1cb15d8514f294f3433046e2062ff2a68843aedfc3c3201e35b65137  erkundung/steigung-150-31/lean/paket-13/SlopeOmega.lean
582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a  lean/lean-toolchain
a19ec469f17e5d2b5ac0edf557f2ccd00fc4a85fb762d931088519d5fbc17787  lean/lakefile.toml
22ace114bd4f99c8096152e07a78c0f4eb5d227c42b9207e6f8fef30456c074c  lean/lake-manifest.json
66607db89055830218d4fce093498b587723eae650cbed65abfd96b0edc79b23  lean/MatMulRank/Challenge.lean
98eb2347b1c741c3683414fc0eb24547b3e1f6335901cecc1087cdbae656bb44  lean/MatMulRank/Definitions.lean
f6547d4cec1aa7bf25b7a4779d8fad3aeb0e6df8731fb34503ad107c6ab61d3c  lean/MatMulRank/Solution.lean
```

**übernommen (Quelle)** — Die Prüfsummen der Vorlagen, die auch in Bericht 13 stehen, stimmen mit Bericht 13 überein.

## Verbrauch

**übernommen (Quelle)** — Keine Subagenten, keine Fremdmodell-Anfragen. Rechenzeit: höchstens zwei Blöcke zu je unter 30 Minuten. Laut den Zeitstempeln des Sitzungsprotokolls lief die Sitzung ab 22:34 UTC. Der längste einzelne Lauf war der Abhängigkeitsbau mit 1 min 21 s.

## Was offen bleibt

**offen** — Eine Prüfung nach Abschnitt 5 des Protokolls steht aus. Diese Datei setzt keinen Status. Die Befunde zur Prosa sind Lesarten des Lean-Wegs. Ob sie die Prosa ersetzen oder nur abkürzen, entscheidet die Prüfung.

**offen** — Eins über Yang für m = 15 und m = 16 (und kleinere m) ist nicht berührt. Ebenfalls offen sind die stärkere Kernungleichung 5s ≤ 12g + 24d + h* + 3, die Steigung 606/125 und eine Fassung von `omega_projection_bound` über endlichen Körpern ohne Richtungsvoraussetzung (Bericht 13).
