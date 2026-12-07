# Abhängigkeitsliste des Endsatzes der Stufe 13

Auftrag S13-R3-A (Stufe 13, Runde 3, Schlusslauf), nach `PROTOKOLL.md` Version 0.15, Abschnitt 3, Stufe 13, Absatz „Schlusslauf“. Diese Datei setzt keinen Status und ändert keine Lean-Datei.

## Herkunft

- Endsatz: `MatMulRank.rank_three_two_slope_402_83` in `lean/MatMulRank/SolutionSlope40283.lean` (über `YangBounds.lower_bound_slope_402_83` in `lean/YangBounds/SlopeKappa.lean`).
- Erzeugt von Lean: Programm `.github/scripts/s13_dependencies.lean` (SHA-256 `0c922d46d72abf3e0c9ff0fd6d613a5d5d93f062913019da3f64a3c0794c867f`, Wortlaut unten), ausgeführt mit `lake env lean ../.github/scripts/s13_dependencies.lean` in `lean/` nach `lake build`, Lean `v4.36.0`, Mathlib laut `lean/lake-manifest.json`.
- Lauf: Workflow „Second run (fresh build + lean4checker)“ (`.github/workflows/zweitlauf.yml`), Lauf 47707645475, Job 146265764213, Schritt „Dependency list of the slope 402/83 final theorem (S13-R3-A)“, geprüfter Commit `82421a97812867506f822baa3a3029e2b4a0e5d1` (Kopf von PR 596). Die Lean-Dateien dieses Commits sind die von `stufe13` bei `049cf8c`; der Pull Request ändert unter `lean/` nur diese Datei und den Bericht.
- Übertragen: Die Zeilen `DEPS-…` stammen aus dem Job-Log (das Artefakt `s13-dependencies` war aus der Arbeitsumgebung nicht abrufbar, der Blob-Speicher antwortet mit 403). Die Tabellen unten geben die Zeilen `DEPS-FILE` und `DEPS-DECL` ohne Änderung der Zahlen und Namen wieder.

## Was gezählt wird

- **Abhängigkeit:** Vom Endsatz aus folgt das Programm jeder Konstanten, die im Typ oder im Wert (Definitionen, Sätze, opake Konstanten; bei `Expr.proj` auch der Strukturname) einer schon erreichten Konstanten vorkommt. Es hält an Konstanten, die nicht in einem Modul von `YangBounds` oder `MatMulRank` stehen (Lean-Kern, Mathlib); diese können nicht auf Projektkonstanten verweisen.
- **Deklaration:** eine Konstante eines Projektmoduls, deren Name (bei privaten Namen der Benutzername) nicht intern ist, die kein Hilfsrekursor, kein `noConfusion`, kein Rekursor und kein Matcher ist und die eine Quelltextstelle hat (`findDeclarationRanges?`). Erzeugte Konstanten wie Gleichungslemmata oder `_proof_` zählen als **Hilfskonstanten** und stehen getrennt.
- **benutzt** heißt: erreicht; **nicht benutzt**: Deklaration der Datei, die nicht erreicht wird.

Erreicht wurden 680 Projektkonstanten, darunter 514 Sätze. Über alle aufgeführten Dateien: 487 benutzte und 513 nicht benutzte Deklarationen.

## Die 17 Kettendateien

| Datei | benutzt | nicht benutzt | Deklarationen | Hilfskonstanten benutzt / alle |
|---|---:|---:|---:|---:|
| `lean/YangBounds/SlopePolynomial.lean` | 9 | 7 | 16 | 4 / 21 |
| `lean/YangBounds/SlopeFrame.lean` | 24 | 1 | 25 | 3 / 27 |
| `lean/YangBounds/SlopeErrorSpace.lean` | 8 | 16 | 24 | 4 / 19 |
| `lean/YangBounds/SlopeMovingRelations1.lean` | 1 | 43 | 44 | 1 / 27 |
| `lean/YangBounds/SlopeDimensions.lean` | 11 | 3 | 14 | 7 / 21 |
| `lean/YangBounds/SlopeBrentFixed.lean` | 42 | 4 | 46 | 14 / 21 |
| `lean/YangBounds/SlopeBrentMoving.lean` | 22 | 28 | 50 | 6 / 31 |
| `lean/YangBounds/SlopeQuadratic.lean` | 28 | 48 | 76 | 9 / 43 |
| `lean/YangBounds/SlopeQuadraticBound.lean` | 0 | 3 | 3 | 0 / 6 |
| `lean/YangBounds/SlopeGrowth.lean` | 0 | 12 | 12 | 0 / 14 |
| `lean/YangBounds/SlopeGrowthTwo.lean` | 0 | 20 | 20 | 0 / 27 |
| `lean/YangBounds/SlopeFiberK52.lean` | 1 | 33 | 34 | 1 / 34 |
| `lean/YangBounds/SlopeHasse.lean` | 45 | 17 | 62 | 11 / 33 |
| `lean/YangBounds/SlopeOmega.lean` | 11 | 19 | 30 | 5 / 25 |
| `lean/YangBounds/SlopeRestProfiles.lean` | 21 | 27 | 48 | 9 / 489 |
| `lean/YangBounds/SlopeTwentyOne.lean` | 11 | 36 | 47 | 4 / 159 |
| `lean/YangBounds/SlopeKappa.lean` | 14 | 7 | 21 | 17 / 25 |

## Weitere Projektdateien, von denen der Endsatz abhängt

| Datei | benutzt | nicht benutzt | Deklarationen | Hilfskonstanten benutzt / alle |
|---|---:|---:|---:|---:|
| `lean/MatMulRank/Definitions.lean` | 7 | 0 | 7 | 0 / 13 |
| `lean/MatMulRank/Solution.lean` | 4 | 2 | 6 | 0 / 0 |
| `lean/MatMulRank/SolutionSlope40283.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/YangBounds/Basic.lean` | 13 | 3 | 16 | 3 / 18 |
| `lean/YangBounds/Fam3J30.lean` | 1 | 2 | 3 | 0 / 1 |
| `lean/YangBounds/Fam3K1.lean` | 2 | 0 | 2 | 0 / 0 |
| `lean/YangBounds/Fam3K3.lean` | 6 | 4 | 10 | 5 / 10 |
| `lean/YangBounds/FamBasics.lean` | 2 | 14 | 16 | 1 / 10 |
| `lean/YangBounds/FamBrent.lean` | 3 | 0 | 3 | 2 / 2 |
| `lean/YangBounds/FamDefs.lean` | 7 | 0 | 7 | 6 / 7 |
| `lean/YangBounds/FamDelta.lean` | 1 | 0 | 1 | 2 / 3 |
| `lean/YangBounds/FamFrame.lean` | 1 | 1 | 2 | 0 / 2 |
| `lean/YangBounds/FamV0.lean` | 4 | 9 | 13 | 3 / 6 |
| `lean/YangBounds/K327APoints.lean` | 8 | 0 | 8 | 1 / 3 |
| `lean/YangBounds/K327Basics.lean` | 3 | 3 | 6 | 0 / 3 |
| `lean/YangBounds/K327Brent.lean` | 2 | 3 | 5 | 0 / 1 |
| `lean/YangBounds/K327Decomp.lean` | 10 | 3 | 13 | 2 / 4 |
| `lean/YangBounds/K327Defs.lean` | 23 | 13 | 36 | 16 / 26 |
| `lean/YangBounds/K327LemmaA.lean` | 1 | 0 | 1 | 5 / 5 |
| `lean/YangBounds/K327PairForms.lean` | 12 | 0 | 12 | 0 / 0 |
| `lean/YangBounds/K327SatzG.lean` | 2 | 6 | 8 | 0 / 30 |
| `lean/YangBounds/K327Scale.lean` | 7 | 0 | 7 | 3 / 7 |
| `lean/YangBounds/K327Spaces.lean` | 0 | 15 | 15 | 1 / 10 |
| `lean/YangBounds/R328D.lean` | 5 | 7 | 12 | 3 / 5 |
| `lean/YangBounds/R328Defs.lean` | 9 | 1 | 10 | 8 / 8 |
| `lean/YangBounds/S4BedingterAusschluss.lean` | 17 | 25 | 42 | 5 / 20 |
| `lean/YangBounds/S8KppAnwendung.lean` | 7 | 1 | 8 | 2 / 4 |
| `lean/YangBounds/S8KppDimBound.lean` | 12 | 1 | 13 | 8 / 8 |
| `lean/YangBounds/YangN3.lean` | 2 | 3 | 5 | 0 / 2 |
| `lean/YangBounds/YangN3Teil1.lean` | 9 | 8 | 17 | 2 / 3 |
| `lean/YangBounds/YangN3Teil2.lean` | 46 | 6 | 52 | 14 / 25 |
| `lean/YangBounds/YangN3Teil3.lean` | 12 | 59 | 71 | 6 / 74 |

Nicht aufgeführt sind Projektdateien, aus denen der Endsatz keine Konstante erreicht. In drei Kettendateien (`SlopeQuadraticBound.lean`, `SlopeGrowth.lean`, `SlopeGrowthTwo.lean`) erreicht er keine.

## Benutzte Deklarationen, nach Dateien

### `lean/YangBounds/SlopePolynomial.lean` (9)

- `YangBounds.Slope.exists_parameter_derivation`
- `YangBounds.Slope.parameterDerivation`
- `YangBounds.Slope.quotientDerivative`
- `YangBounds.Slope.quotientDerivative_scale`
- `YangBounds.Slope.ratFuncDerivative`
- `YangBounds.Slope.ratFuncDerivative_add`
- `YangBounds.Slope.ratFuncDerivative_algebraMap`
- `YangBounds.Slope.ratFuncDerivative_div`
- `YangBounds.Slope.ratFuncDerivative_mul`

### `lean/YangBounds/SlopeFrame.lean` (24)

- `YangBounds.Slope.Acoeff`
- `YangBounds.Slope.Bcoeff`
- `YangBounds.Slope.Jspace`
- `YangBounds.Slope.Moves`
- `YangBounds.Slope.Moves.Q_mem`
- `YangBounds.Slope.Moves.a0_ne_zero`
- `YangBounds.Slope.Moves.a_eq`
- `YangBounds.Slope.Moves.b_eq`
- `YangBounds.Slope.Moves.mk`
- `YangBounds.Slope.Moves.p_eq`
- `YangBounds.Slope.Moves.q_eq`
- `YangBounds.Slope.Q`
- `YangBounds.Slope.c`
- `YangBounds.Slope.exists_moving_frame`
- `YangBounds.Slope.moving_frame_coordinates`
- `YangBounds.Slope.pCoeff`
- `YangBounds.Slope.pLinear`
- `YangBounds.Slope.qCoeff`
- `YangBounds.Slope.shearedA`
- `YangBounds.Slope.z`
- `YangBounds.Slope.π`
- `YangBounds.Slope.Moves.Q_eq_jL`
- `YangBounds.Slope.map_unitMatrix`
- `YangBounds.Slope.shearedA_zero_ne`

### `lean/YangBounds/SlopeErrorSpace.lean` (8)

- `YangBounds.Slope.P`
- `YangBounds.Slope.d`
- `YangBounds.Slope.direction`
- `YangBounds.Slope.g`
- `YangBounds.Slope.image`
- `YangBounds.Slope.projectedMul`
- `YangBounds.Slope.syzygy_dimension`
- `YangBounds.Slope.syzygy_span_le`

### `lean/YangBounds/SlopeMovingRelations1.lean` (1)

- `YangBounds.Slope.dot`

### `lean/YangBounds/SlopeDimensions.lean` (11)

- `YangBounds.Slope.e`
- `YangBounds.Slope.hStar`
- `YangBounds.Slope.koszul_defects_nonneg`
- `YangBounds.Slope.n`
- `YangBounds.Slope.s`
- `YangBounds.Slope.slope_dimension_identities`
- `YangBounds.Slope.v`
- `YangBounds.Slope.x`
- `YangBounds.Slope.«k′»`
- `YangBounds.Slope.ρ`
- `YangBounds.Slope.ℓ`

### `lean/YangBounds/SlopeBrentFixed.lean` (42)

- `YangBounds.Slope.Brent.HLambda`
- `YangBounds.Slope.Brent.L0`
- `YangBounds.Slope.Brent.Xi`
- `YangBounds.Slope.Brent.Z`
- `YangBounds.Slope.Brent.brentCoordinates`
- `YangBounds.Slope.Brent.brentQ`
- `YangBounds.Slope.Brent.brentQ_apply`
- `YangBounds.Slope.Brent.brentU`
- `YangBounds.Slope.Brent.brentU_apply`
- `YangBounds.Slope.Brent.brent_G_formula`
- `YangBounds.Slope.Brent.brent_pair_mem`
- `YangBounds.Slope.Brent.directionSyzygy`
- `YangBounds.Slope.Brent.directionalF`
- `YangBounds.Slope.Brent.directionalF_restrict`
- `YangBounds.Slope.Brent.directionalU`
- `YangBounds.Slope.Brent.directionalW`
- `YangBounds.Slope.Brent.directional_d2`
- `YangBounds.Slope.Brent.directional_factor`
- `YangBounds.Slope.Brent.directional_projected`
- `YangBounds.Slope.Brent.f0N_le_HLambda`
- `YangBounds.Slope.Brent.finrank_S_inf_L0`
- `YangBounds.Slope.Brent.minor_mul_mem_Kpp`
- `YangBounds.Slope.Brent.piAlong`
- `YangBounds.Slope.Brent.piBase`
- `YangBounds.Slope.Brent.piSyzygy`
- `YangBounds.Slope.Brent.projected_direction_bound`
- `YangBounds.Slope.Brent.projected_direction_on_S`
- `YangBounds.Slope.Brent.xi_map_Kpp`
- `YangBounds.Slope.Brent.xi_range_ker`
- `YangBounds.Slope.Brent.W_theta_coordinates`
- `YangBounds.Slope.Brent.Xi_kprime`
- `YangBounds.Slope.Brent.Xi_mod_Kpp`
- `YangBounds.Slope.Brent.Xi_theta`
- `YangBounds.Slope.Brent.Z_le_Kpp`
- `YangBounds.Slope.Brent.c_mul_J_mem`
- `YangBounds.Slope.Brent.c_zero_on_Y`
- `YangBounds.Slope.Brent.coordinates_W_theta`
- `YangBounds.Slope.Brent.coordinates_apply`
- `YangBounds.Slope.Brent.coordinates_mem`
- `YangBounds.Slope.Brent.finrank_Kprime_sup_Z`
- `YangBounds.Slope.Brent.projected_direction_on_J`
- `YangBounds.Slope.Brent.projected_l_dim`

### `lean/YangBounds/SlopeBrentMoving.lean` (22)

- `YangBounds.Slope.Brent.epsilon`
- `YangBounds.Slope.Brent.moving_brent_range`
- `YangBounds.Slope.Brent.moving_direction_bound`
- `YangBounds.Slope.Brent.Q_derivative`
- `YangBounds.Slope.Brent.a_scaled`
- `YangBounds.Slope.Brent.alpha_parameter_derivative`
- `YangBounds.Slope.Brent.b_scaled`
- `YangBounds.Slope.Brent.differentiated_sum`
- `YangBounds.Slope.Brent.directional_first_factor`
- `YangBounds.Slope.Brent.first_normalized`
- `YangBounds.Slope.Brent.fixed_beta_derivative`
- `YangBounds.Slope.Brent.moving_scaled`
- `YangBounds.Slope.Brent.p_derivative`
- `YangBounds.Slope.Brent.pi_coordinates`
- `YangBounds.Slope.Brent.projected_error_budget`
- `YangBounds.Slope.Brent.sum_normalized`
- `YangBounds.Slope.Brent.sum_syzygy`
- `YangBounds.Slope.Brent.sum_zero_iff`
- `YangBounds.Slope.Brent.syzygy_coordinates`
- `YangBounds.Slope.Brent.total_value`
- `YangBounds.Slope.Brent.unscaledFirst`
- `YangBounds.Slope.Brent.unscaledValue`

### `lean/YangBounds/SlopeQuadratic.lean` (28)

- `YangBounds.Slope.Brent.EE`
- `YangBounds.Slope.Brent.GoodDirection`
- `YangBounds.Slope.Brent.HE`
- `YangBounds.Slope.Brent.a_mul_H_mem_J`
- `YangBounds.Slope.Brent.bE`
- `YangBounds.Slope.Brent.directionalOnH`
- `YangBounds.Slope.Brent.exists_good_direction`
- `YangBounds.Slope.Brent.nu`
- `YangBounds.Slope.Brent.psi`
- `YangBounds.Slope.Brent.rE`
- `YangBounds.Slope.Brent.rank_EE_le`
- `YangBounds.Slope.Brent.rank_directional_H_eq`
- `YangBounds.Slope.Brent.uOnH`
- `YangBounds.Slope.Brent.uOnHE`
- `YangBounds.Slope.Brent.Y_of_not_Omega`
- `YangBounds.Slope.Brent.c_zero_on_Y'`
- `YangBounds.Slope.Brent.choose_pencils`
- `YangBounds.Slope.Brent.direction_alpha`
- `YangBounds.Slope.Brent.directional_G_on_H`
- `YangBounds.Slope.Brent.directional_zero_iff`
- `YangBounds.Slope.Brent.finite_bad_coset`
- `YangBounds.Slope.Brent.finite_bad_pencil`
- `YangBounds.Slope.Brent.finite_bad_second`
- `YangBounds.Slope.Brent.pencilRanks`
- `YangBounds.Slope.Brent.second_rank_polynomial`
- `YangBounds.Slope.Brent.uOnHE_pencil`
- `YangBounds.Slope.Brent.uOnH_formula`
- `YangBounds.Slope.Brent.uOnH_pencil`

### `lean/YangBounds/SlopeQuadraticBound.lean` (0)

(keine)

### `lean/YangBounds/SlopeGrowth.lean` (0)

(keine)

### `lean/YangBounds/SlopeGrowthTwo.lean` (0)

(keine)

### `lean/YangBounds/SlopeFiberK52.lean` (1)

- `YangBounds.Slope.Brent.c_comb_injective`

### `lean/YangBounds/SlopeHasse.lean` (45)

- `YangBounds.Slope.Brent.constantCoeff_shiftPolynomial`
- `YangBounds.Slope.Brent.dotL`
- `YangBounds.Slope.Brent.exists_hasse_pair`
- `YangBounds.Slope.Brent.hasse`
- `YangBounds.Slope.Brent.hasseDerivation`
- `YangBounds.Slope.Brent.hasseLinear`
- `YangBounds.Slope.Brent.jetFirst`
- `YangBounds.Slope.Brent.jetValue`
- `YangBounds.Slope.Brent.moving_second_brent_range'`
- `YangBounds.Slope.Brent.second_hasse_relation`
- `YangBounds.Slope.Brent.shiftPolynomial`
- `YangBounds.Slope.Brent.shiftPolynomial_isUnit`
- `YangBounds.Slope.Brent.shiftRatFunc`
- `YangBounds.Slope.Brent.total_second`
- `YangBounds.Slope.Brent.Q_derivative`
- `YangBounds.Slope.Brent.Q_second`
- `YangBounds.Slope.Brent.a_scaled`
- `YangBounds.Slope.Brent.alpha_parameter_derivative`
- `YangBounds.Slope.Brent.alpha_second`
- `YangBounds.Slope.Brent.b_scaled`
- `YangBounds.Slope.Brent.constantCoeff_shiftRatFunc`
- `YangBounds.Slope.Brent.first_normalized`
- `YangBounds.Slope.Brent.fixed_beta_derivative`
- `YangBounds.Slope.Brent.hasse_const_mul`
- `YangBounds.Slope.Brent.hasse_one_mul`
- `YangBounds.Slope.Brent.hasse_two_mul`
- `YangBounds.Slope.Brent.hasse_zero`
- `YangBounds.Slope.Brent.moving_scaled`
- `YangBounds.Slope.Brent.p_derivative`
- `YangBounds.Slope.Brent.p_second`
- `YangBounds.Slope.Brent.pi_coordinates`
- `YangBounds.Slope.Brent.q_second`
- `YangBounds.Slope.Brent.second_algebraMap`
- `YangBounds.Slope.Brent.second_fixed_beta`
- `YangBounds.Slope.Brent.second_mem_U`
- `YangBounds.Slope.Brent.second_normalized`
- `YangBounds.Slope.Brent.second_one`
- `YangBounds.Slope.Brent.shiftRatFunc_algebraMap`
- `YangBounds.Slope.Brent.shiftRatFunc_const`
- `YangBounds.Slope.Brent.shiftRatFunc_z`
- `YangBounds.Slope.Brent.sum_normalized`
- `YangBounds.Slope.Brent.sum_syzygy`
- `YangBounds.Slope.Brent.sum_zero_iff`
- `YangBounds.Slope.Brent.syzygy_coordinates`
- `YangBounds.Slope.Brent.total_value`

### `lean/YangBounds/SlopeOmega.lean` (11)

- `YangBounds.Slope.Brent.b0_image_Usp_le`
- `YangBounds.Slope.Brent.directional_second_mem`
- `YangBounds.Slope.Brent.finrank_pair_eq'`
- `YangBounds.Slope.Brent.lVec_mul_mem_f0N`
- `YangBounds.Slope.Brent.omega_le_c_image`
- `YangBounds.Slope.Brent.projected_c_mul_ap`
- `YangBounds.Slope.Brent.projected_c_top_bound`
- `YangBounds.Slope.Brent.projected_error_budget'`
- `YangBounds.Slope.Brent.projected_l_dim'`
- `YangBounds.Slope.Brent.Z_le_Kpp'`
- `YangBounds.Slope.Brent.finrank_Kprime_sup_Z'`

### `lean/YangBounds/SlopeRestProfiles.lean` (21)

- `YangBounds.Slope.Brent.T_map_le_range`
- `YangBounds.Slope.Brent.Tsp`
- `YangBounds.Slope.Brent.V0H`
- `YangBounds.Slope.Brent.Yset_of_not_Om`
- `YangBounds.Slope.Brent.cVec_zero_off_Om`
- `YangBounds.Slope.Brent.c_comb_mem_Z`
- `YangBounds.Slope.Brent.c_mul_T_eq`
- `YangBounds.Slope.Brent.c_succ_mem`
- `YangBounds.Slope.Brent.finrank_V0H`
- `YangBounds.Slope.Brent.finrank_V0_le_T_add_bE`
- `YangBounds.Slope.Brent.liftH`
- `YangBounds.Slope.Brent.psi_liftH`
- `YangBounds.Slope.Brent.tErr`
- `YangBounds.Slope.Brent.tErrY`
- `YangBounds.Slope.Brent.tErrY_rank_le_nu`
- `YangBounds.Slope.Brent.tPair`
- `YangBounds.Slope.Brent.tPair_apply`
- `YangBounds.Slope.Brent.tPair_injective`
- `YangBounds.Slope.Brent.tPair_range_le`
- `YangBounds.Slope.Brent.uOnH_T_mem`
- `YangBounds.Slope.Brent.uOnH_formula'`

### `lean/YangBounds/SlopeTwentyOne.lean` (11)

- `YangBounds.Slope.Brent.Xsp`
- `YangBounds.Slope.Brent.cLam_direction`
- `YangBounds.Slope.Brent.c_comb_Kprime`
- `YangBounds.Slope.Brent.finrank_range_tPair`
- `YangBounds.Slope.Brent.lVec_direction`
- `YangBounds.Slope.Brent.nu_add_sigma_le`
- `YangBounds.Slope.Brent.onSet_Om_cLam_mul`
- `YangBounds.Slope.Brent.onSet_Om_of_Y_zero`
- `YangBounds.Slope.Brent.onSet_mul_left'`
- `YangBounds.Slope.Brent.psi_liftH_eq`
- `YangBounds.Slope.Brent.uOnH_mem_Kprime`

### `lean/YangBounds/SlopeKappa.lean` (14)

- `YangBounds.Slope.Brent.CT`
- `YangBounds.Slope.Brent.T_zero_of_lift`
- `YangBounds.Slope.Brent.bE_add_rE_le_nu`
- `YangBounds.Slope.Brent.finrank_CT`
- `YangBounds.Slope.Brent.finrank_le_inf_ker_add`
- `YangBounds.Slope.Brent.kappa`
- `YangBounds.Slope.Brent.kappa_add_two_T_le`
- `YangBounds.Slope.Brent.liftW`
- `YangBounds.Slope.Brent.s_le_R43`
- `YangBounds.Slope.Brent.slope_402_83_moving`
- `YangBounds.Slope.Brent.three_s_le`
- `YangBounds.Slope.Brent.weighted_C1`
- `YangBounds.lower_bound_slope_402_83`
- `YangBounds.slope_402_83_algorithm_length`

### `lean/MatMulRank/Definitions.lean` (7)

- `MatMulRank.BilinearAlgorithm`
- `MatMulRank.BilinearAlgorithm.alpha`
- `MatMulRank.BilinearAlgorithm.beta`
- `MatMulRank.BilinearAlgorithm.coeff`
- `MatMulRank.BilinearAlgorithm.correct`
- `MatMulRank.BilinearAlgorithm.mk`
- `MatMulRank.tensorRank`

### `lean/MatMulRank/Solution.lean` (4)

- `MatMulRank.BilinearAlgorithm.ofYangBounds`
- `MatMulRank.BilinearAlgorithm.toYangBounds`
- `MatMulRank.tensorRank_eq_yangBounds`
- `MatMulRank.tensorRank_set_nonempty`

### `lean/MatMulRank/SolutionSlope40283.lean` (1)

- `MatMulRank.rank_three_two_slope_402_83`

### `lean/YangBounds/Basic.lean` (13)

- `YangBounds.BilinearAlgorithm`
- `YangBounds.BilinearAlgorithm.alpha`
- `YangBounds.BilinearAlgorithm.beta`
- `YangBounds.BilinearAlgorithm.coeff`
- `YangBounds.BilinearAlgorithm.correct`
- `YangBounds.BilinearAlgorithm.mk`
- `YangBounds.entryForm`
- `YangBounds.exists_bilinearAlgorithm`
- `YangBounds.standardAlgorithm`
- `YangBounds.tensorRank`
- `YangBounds.tensorRank_attained`
- `YangBounds.tensorRank_le`
- `YangBounds.unitMatrix`

### `lean/YangBounds/Fam3J30.lean` (1)

- `YangBounds.Fam3.j30_finrank_cube`

### `lean/YangBounds/Fam3K1.lean` (2)

- `YangBounds.Fam3.k1`
- `YangBounds.Fam3.k1_theta_identity`

### `lean/YangBounds/Fam3K3.lean` (6)

- `YangBounds.Fam3.jL`
- `YangBounds.Fam3.jL_apply`
- `YangBounds.Fam3.jL_injective`
- `YangBounds.Fam3.piJ`
- `YangBounds.Fam3.piJ_eq`
- `YangBounds.Fam3.range_jL`

### `lean/YangBounds/FamBasics.lean` (2)

- `YangBounds.Fam.basics_aVec_zero`
- `YangBounds.Fam.scaled_basics_gen`

### `lean/YangBounds/FamBrent.lean` (3)

- `YangBounds.Fam.brent_groups_gen`
- `YangBounds.Fam.decomp_gen`
- `YangBounds.Fam.famBrent_qVec_linearIndependent`

### `lean/YangBounds/FamDefs.lean` (7)

- `YangBounds.Fam.V0`
- `YangBounds.Fam.cube`
- `YangBounds.Fam.delta`
- `YangBounds.Fam.delta_apply`
- `YangBounds.Fam.mem_cube`
- `YangBounds.Fam.omega12`
- `YangBounds.Fam.subP1`

### `lean/YangBounds/FamDelta.lean` (1)

- `YangBounds.Fam.delta_props`

### `lean/YangBounds/FamFrame.lean` (1)

- `YangBounds.Fam.frame_gen`

### `lean/YangBounds/FamV0.lean` (4)

- `YangBounds.Fam.famV0_V0_le_f0N`
- `YangBounds.Fam.famV0_f0N_le_J`
- `YangBounds.Fam.famV0_finrank_ker_le`
- `YangBounds.Fam.famV0_mem_V0`

### `lean/YangBounds/K327APoints.lean` (8)

- `YangBounds.K327.apoint_change`
- `YangBounds.K327.apoints_change_unit`
- `YangBounds.K327.apoints_coeffMat_change`
- `YangBounds.K327.apoints_form_outer`
- `YangBounds.K327.apoints_li_vecMul`
- `YangBounds.K327.apoints_point_iff`
- `YangBounds.K327.apoints_ratio_iff`
- `YangBounds.K327.apoints_scale_alpha_apply`

### `lean/YangBounds/K327Basics.lean` (3)

- `YangBounds.K327.emb_eq_sum`
- `YangBounds.K327.rank_eq_one_of_col`
- `YangBounds.K327.rank_eq_two_of_col`

### `lean/YangBounds/K327Brent.lean` (2)

- `YangBounds.K327.brent_W_bp`
- `YangBounds.K327.brent_mem_Kprime`

### `lean/YangBounds/K327Decomp.lean` (10)

- `YangBounds.K327.decomp_C`
- `YangBounds.K327.decomp_J_le_Kprime`
- `YangBounds.K327.decomp_Kprime_le_Kpp`
- `YangBounds.K327.decomp_Kprime_sup_span`
- `YangBounds.K327.decomp_W_Theta_eq_zero`
- `YangBounds.K327.decomp_W_bq_sum`
- `YangBounds.K327.decomp_W_surjective`
- `YangBounds.K327.decomp_aVec_zero`
- `YangBounds.K327.decomp_finrank_Kprime`
- `YangBounds.K327.decomp_mul_mem_Kpp`

### `lean/YangBounds/K327Defs.lean` (23)

- `YangBounds.K327.FiberProp`
- `YangBounds.K327.IsAModule`
- `YangBounds.K327.J30`
- `YangBounds.K327.KOn`
- `YangBounds.K327.Kpp`
- `YangBounds.K327.Om`
- `YangBounds.K327.Scaled`
- `YangBounds.K327.Theta`
- `YangBounds.K327.Theta_apply`
- `YangBounds.K327.Yset`
- `YangBounds.K327.aPoint`
- `YangBounds.K327.coeffMat`
- `YangBounds.K327.jv`
- `YangBounds.K327.kappa`
- `YangBounds.K327.mem_J30`
- `YangBounds.K327.mem_KOn`
- `YangBounds.K327.onSet`
- `YangBounds.K327.onSet_apply`
- `YangBounds.K327.piv`
- `YangBounds.K327.pr`
- `YangBounds.K327.scaleAlg`
- `YangBounds.K327.syzMap`
- `YangBounds.K327.syzMap_apply`

### `lean/YangBounds/K327LemmaA.lean` (1)

- `YangBounds.K327.lemmaA_with_factor`

### `lean/YangBounds/K327PairForms.lean` (12)

- `YangBounds.K327.pairForms_case_indep`
- `YangBounds.K327.pairForms_case_rankOne`
- `YangBounds.K327.pairForms_col_ne_zero`
- `YangBounds.K327.pairForms_core`
- `YangBounds.K327.pairForms_eq_smul`
- `YangBounds.K327.pairForms_eq_smul_form`
- `YangBounds.K327.pairForms_isPolyFun_mulVec`
- `YangBounds.K327.pairForms_isPolyFun_sub`
- `YangBounds.K327.pairForms_linearIndependent`
- `YangBounds.K327.pairForms_parallel`
- `YangBounds.K327.pairForms_range_eq`
- `YangBounds.K327.pair_forms`

### `lean/YangBounds/K327SatzG.lean` (2)

- `YangBounds.K327.satzG_mem_Om`
- `YangBounds.K327.satzG_mem_Yset`

### `lean/YangBounds/K327Scale.lean` (7)

- `YangBounds.K327.scale_coeffMat_smul`
- `YangBounds.K327.scale_diagInv`
- `YangBounds.K327.scale_diagInv_apply`
- `YangBounds.K327.scale_diagInv_ker`
- `YangBounds.K327.scale_f_apply`
- `YangBounds.K327.scale_props`
- `YangBounds.K327.scale_vec3`

### `lean/YangBounds/K327Spaces.lean` (0)

(keine)

### `lean/YangBounds/R328D.lean` (5)

- `YangBounds.R328.Fl_fst`
- `YangBounds.R328.Gmap_apply`
- `YangBounds.R328.f0N_mul_mem_J`
- `YangBounds.R328.lVec_mul_b0_add_cLam`
- `YangBounds.R328.piNl_apply`

### `lean/YangBounds/R328Defs.lean` (9)

- `YangBounds.R328.Dsp`
- `YangBounds.R328.Fl`
- `YangBounds.R328.Gmap`
- `YangBounds.R328.Usp`
- `YangBounds.R328.cLam`
- `YangBounds.R328.lVec`
- `YangBounds.R328.lVec_mul_mem_J`
- `YangBounds.R328.piN`
- `YangBounds.R328.piNl`

### `lean/YangBounds/S4BedingterAusschluss.lean` (17)

- `YangBounds.S4BedingterAusschluss.C_mem_Kprime`
- `YangBounds.S4BedingterAusschluss.Jspace`
- `YangBounds.S4BedingterAusschluss.Kprime`
- `YangBounds.S4BedingterAusschluss.W_ap`
- `YangBounds.S4BedingterAusschluss.W_aq`
- `YangBounds.S4BedingterAusschluss.W_bq`
- `YangBounds.S4BedingterAusschluss.W_mul_sum`
- `YangBounds.S4BedingterAusschluss.Wmap`
- `YangBounds.S4BedingterAusschluss.aVec`
- `YangBounds.S4BedingterAusschluss.aVec_mul_mem_Kprime`
- `YangBounds.S4BedingterAusschluss.bVec`
- `YangBounds.S4BedingterAusschluss.brent`
- `YangBounds.S4BedingterAusschluss.cVec`
- `YangBounds.S4BedingterAusschluss.mem_Jspace`
- `YangBounds.S4BedingterAusschluss.pVec`
- `YangBounds.S4BedingterAusschluss.qVec`
- `YangBounds.S4BedingterAusschluss.unitMatrix_mul_unitMatrix`

### `lean/YangBounds/S8KppAnwendung.lean` (7)

- `YangBounds.S8.f0N`
- `YangBounds.S8.finrank_Jspace`
- `YangBounds.S8.hyp_J_le_Kprime`
- `YangBounds.S8.hyp_map_mul_le_Kprime`
- `YangBounds.S8.kpp_dim_bound_alg`
- `YangBounds.S8.kpp_dim_bound_alg_raw`
- `YangBounds.S8.qVec_linearIndependent`

### `lean/YangBounds/S8KppDimBound.lean` (12)

- `YangBounds.S8.finrank_ker_kappa_le`
- `YangBounds.S8.kappa`
- `YangBounds.S8.kappaRaw`
- `YangBounds.S8.kappa_fst`
- `YangBounds.S8.kappa_snd_fst`
- `YangBounds.S8.kappa_snd_snd`
- `YangBounds.S8.kpp_dim_bound`
- `YangBounds.S8.range_kappa_le_ker_sigma`
- `YangBounds.S8.sigma`
- `YangBounds.S8.sigma_apply`
- `YangBounds.S8.sigma_comp_kappa`
- `YangBounds.S8.sup_le_range_sigma`

### `lean/YangBounds/YangN3.lean` (2)

- `YangBounds.YangN3.sn2_family_eq`
- `YangBounds.YangN3.sn2_of_stronglyNormalized`

### `lean/YangBounds/YangN3Teil1.lean` (9)

- `YangBounds.BilinearAlgorithm.baseChange`
- `YangBounds.BilinearAlgorithm.baseChange_alpha_map`
- `YangBounds.BilinearAlgorithm.baseChange_beta_map`
- `YangBounds.BilinearAlgorithm.coeff_equation`
- `YangBounds.extendForm`
- `YangBounds.extendForm_apply`
- `YangBounds.extendForm_map`
- `YangBounds.infinite_ratFunc`
- `YangBounds.unitMatrix_mul_unitMatrix_apply`

### `lean/YangBounds/YangN3Teil2.lean` (46)

- `YangBounds.YangN3Teil2.IsNonzeroPolyFun`
- `YangBounds.YangN3Teil2.IsNonzeroPolyFun.mul`
- `YangBounds.YangN3Teil2.IsNonzeroPolyFun.prod`
- `YangBounds.YangN3Teil2.IsPolyFun`
- `YangBounds.YangN3Teil2.IsPolyFun.add`
- `YangBounds.YangN3Teil2.IsPolyFun.const`
- `YangBounds.YangN3Teil2.IsPolyFun.coord`
- `YangBounds.YangN3Teil2.IsPolyFun.det`
- `YangBounds.YangN3Teil2.IsPolyFun.mul`
- `YangBounds.YangN3Teil2.IsPolyFun.of_linear`
- `YangBounds.YangN3Teil2.IsPolyFun.sum`
- `YangBounds.YangN3Teil2.StronglyNormalized`
- `YangBounds.YangN3Teil2.Var`
- `YangBounds.YangN3Teil2.alpha_isNonzeroPolyFun`
- `YangBounds.YangN3Teil2.basisVec`
- `YangBounds.YangN3Teil2.changeBasis`
- `YangBounds.YangN3Teil2.changeBasis_alpha_apply`
- `YangBounds.YangN3Teil2.colS`
- `YangBounds.YangN3Teil2.detS_isNonzeroPolyFun`
- `YangBounds.YangN3Teil2.detT_isNonzeroPolyFun`
- `YangBounds.YangN3Teil2.exists_suppPoly`
- `YangBounds.YangN3Teil2.exists_vecMul_ne_zero`
- `YangBounds.YangN3Teil2.linearForm_eq_zero_of_unitMatrix`
- `YangBounds.YangN3Teil2.linearForm_outer_eq_sum`
- `YangBounds.YangN3Teil2.lmap`
- `YangBounds.YangN3Teil2.lmap_add_left`
- `YangBounds.YangN3Teil2.lmap_apply`
- `YangBounds.YangN3Teil2.lmap_injective`
- `YangBounds.YangN3Teil2.lmap_injective_of_supp`
- `YangBounds.YangN3Teil2.lmap_smul_left`
- `YangBounds.YangN3Teil2.matS`
- `YangBounds.YangN3Teil2.matT`
- `YangBounds.YangN3Teil2.mul_unitMatrix_mul`
- `YangBounds.YangN3Teil2.outer`
- `YangBounds.YangN3Teil2.outer_add_left`
- `YangBounds.YangN3Teil2.outer_add_right`
- `YangBounds.YangN3Teil2.outer_basisVec`
- `YangBounds.YangN3Teil2.outer_mul`
- `YangBounds.YangN3Teil2.outer_smul_left`
- `YangBounds.YangN3Teil2.outer_smul_right`
- `YangBounds.YangN3Teil2.removeZeroAlpha`
- `YangBounds.YangN3Teil2.removeZeroAlpha_alpha_ne_zero`
- `YangBounds.YangN3Teil2.removeZeroAlpha_length_le`
- `YangBounds.YangN3Teil2.rowT`
- `YangBounds.YangN3Teil2.sum_smul_outer`
- `YangBounds.YangN3Teil2.supp`

### `lean/YangBounds/YangN3Teil3.lean` (12)

- `YangBounds.YangN3Teil3.SN1`
- `YangBounds.YangN3Teil3.SN2`
- `YangBounds.YangN3Teil3.avec`
- `YangBounds.YangN3Teil3.bvec`
- `YangBounds.YangN3Teil3.e32`
- `YangBounds.YangN3Teil3.emb`
- `YangBounds.YangN3Teil3.f`
- `YangBounds.YangN3Teil3.f_apply`
- `YangBounds.YangN3Teil3.finrank_map_add_finrank_inf_ker`
- `YangBounds.YangN3Teil3.prodMap`
- `YangBounds.YangN3Teil3.prodMap_apply`
- `YangBounds.YangN3Teil3.φ`

## Das Programm

Wortlaut von `.github/scripts/s13_dependencies.lean` beim Lauf:

```lean
/-
S13-R3-A: dependency list of the stage 13 final theorem (protocol 0.15, section 3, stage 13,
"Schlusslauf"). Run from lean/ after `lake build`:

    lake env lean ../.github/scripts/s13_dependencies.lean

The program only reads the environment that Lean builds from the imports below. It changes
no Lean file and adds no declaration.

1. Closure. Starting from `MatMulRank.rank_three_two_slope_402_83`, it follows every constant
   that occurs in the type or the value of a constant (definitions, theorems, opaque
   constants; for `Expr.proj` also the structure name), and stops at constants that are not
   declared in a module of `YangBounds` or `MatMulRank` (Lean core, Mathlib). Constants of
   Lean core or Mathlib cannot refer to project constants, so nothing below them is lost.
2. Counting. "Declaration" means a constant of a project module whose name (for private names:
   the user-facing name) is not internal (`Name.isInternal`), that is not an auxiliary
   recursor, `noConfusion`, recursor (`recInfo`) or matcher (`isMatcherCore`), and that has a source range in the
   declaration-range table (`findDeclarationRanges?`). Equation lemmas, `_proof_` and similar
   generated constants are thus not counted; they are counted separately as "auxiliary".
3. Output: one block per module (file), in the order of the 17 chain files, then the other
   project files reached. Each block gives the counts and the used declarations.
-/
import Lean
import MatMulRank.SolutionSlope40283

open Lean Meta

/-- The 17 chain files of stage 13, in the order of the porting table. -/
def chainModules : List Name :=
  [`YangBounds.SlopePolynomial, `YangBounds.SlopeFrame, `YangBounds.SlopeErrorSpace,
   `YangBounds.SlopeMovingRelations1, `YangBounds.SlopeDimensions,
   `YangBounds.SlopeBrentFixed, `YangBounds.SlopeBrentMoving, `YangBounds.SlopeQuadratic,
   `YangBounds.SlopeQuadraticBound, `YangBounds.SlopeGrowth, `YangBounds.SlopeGrowthTwo,
   `YangBounds.SlopeFiberK52, `YangBounds.SlopeHasse, `YangBounds.SlopeOmega,
   `YangBounds.SlopeRestProfiles, `YangBounds.SlopeTwentyOne, `YangBounds.SlopeKappa]

def startConst : Name := `MatMulRank.rank_three_two_slope_402_83

/-- Module of a constant, if it is declared in a project module. -/
def projectModule? (env : Environment) (n : Name) : Option Name := do
  let idx ← env.getModuleIdxFor? n
  let mod ← env.allImportedModuleNames[idx]?
  if mod.getRoot == `YangBounds || mod.getRoot == `MatMulRank then some mod else none

def moduleFile (mod : Name) : String :=
  "lean/" ++ (mod.toString.replace "." "/") ++ ".lean"

/-- Constants occurring in an expression, including structure names of projections. -/
def exprConsts (e : Expr) : MetaM NameSet := do
  let acc ← IO.mkRef ({} : NameSet)
  forEachExpr e fun x => do
    match x with
    | .const n _ => acc.modify (·.insert n)
    | .proj t _ _ => acc.modify (·.insert t)
    | _ => pure ()
  acc.get

def constExprs (ci : ConstantInfo) : List Expr :=
  match ci with
  | .defnInfo v => [v.type, v.value]
  | .thmInfo v => [v.type, v.value]
  | .opaqueInfo v => [v.type, v.value]
  | other => [other.type]

def userName (n : Name) : Name := (privateToUserName? n).getD n

def isCounted (n : Name) : MetaM Bool := do
  let env ← getEnv
  if (userName n).isInternal then return false
  if isAuxRecursor env n || isNoConfusion env n then return false
  if let some (.recInfo _) := env.find? n then return false
  if isMatcherCore env n then return false
  return (← findDeclarationRanges? n).isSome

def depsMain : MetaM Unit := do
  let env ← getEnv
  unless env.contains startConst do
    throwError "start constant {startConst} not found"
  -- 1. closure over project constants
  let mut visited : NameSet := {}
  let mut stack : Array Name := #[startConst]
  let mut nThm := 0
  while !stack.isEmpty do
    let n := stack.back!
    stack := stack.pop
    if visited.contains n then continue
    if (projectModule? env n).isNone then continue
    visited := visited.insert n
    let some ci := env.find? n | throwError "constant {n} has no ConstantInfo"
    if ci.isTheorem then
      nThm := nThm + 1
    for e in constExprs ci do
      for c in (← exprConsts e).toList do
        unless visited.contains c do
          stack := stack.push c
  -- 2. all project constants, by module
  let mut byMod : Std.HashMap Name (Array Name) := {}
  for (n, _) in env.constants.map₁.toList do
    if let some mod := projectModule? env n then
      byMod := byMod.insert mod ((byMod.getD mod #[]).push n)
  let usedMods : List Name :=
    (visited.toList.filterMap (projectModule? env)).eraseDups
  let others := (usedMods.filter (fun m => !chainModules.contains m)).toArray.qsort
    (fun a b => a.toString < b.toString)
  let order := chainModules ++ others.toList
  IO.println s!"DEPS-START|{startConst}"
  IO.println s!"DEPS-CLOSURE|project constants reached={visited.size}|theorems among them={nThm}"
  let mut totUsed := 0
  let mut totUnused := 0
  for mod in order do
    let all := (byMod.getD mod #[]).qsort (fun a b => a.toString < b.toString)
    let mut used : Array Name := #[]
    let mut unused := 0
    let mut auxUsed := 0
    let mut auxAll := 0
    for n in all do
      if ← isCounted n then
        if visited.contains n then used := used.push n else unused := unused + 1
      else
        auxAll := auxAll + 1
        if visited.contains n then auxUsed := auxUsed + 1
    totUsed := totUsed + used.size
    totUnused := totUnused + unused
    let kind := if chainModules.contains mod then "chain" else "other"
    IO.println s!"DEPS-FILE|{kind}|{moduleFile mod}|used={used.size}|unused={unused}|declarations={used.size + unused}|auxiliary used={auxUsed} of {auxAll}"
    for n in used do
      IO.println s!"DEPS-DECL|{moduleFile mod}|{userName n}"
  IO.println s!"DEPS-TOTAL|used={totUsed}|unused={totUnused}"
  IO.println "DEPS-END"

#eval depsMain
```
