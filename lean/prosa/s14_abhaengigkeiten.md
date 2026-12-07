# Abhängigkeitsliste der beiden Endsätze der Stufe 14

Auftrag S14-R3-A (Stufe 14, Runde 3, Schlusslauf), nach `PROTOKOLL.md` Version 0.16, Abschnitt 3, Stufe 14, Absatz „Schlusslauf“. Diese Datei setzt keinen Status und ändert keine Lean-Datei.

## Herkunft

- Endsätze: `MatMulRank.rank_three_two_yang_plus_one` und `MatMulRank.rank_three_two_slope_1647_340` in `lean/MatMulRank/SolutionBundle.lean`.
- Erzeugt von Lean: Programm `.github/scripts/s14_dependencies.lean` (SHA-256 `f5bcdbf22cd7f1c43e8daf02021c2d36c5d6db706d29a1364185bacf2d09efa4`), ausgeführt mit `lake env lean ../.github/scripts/s14_dependencies.lean` in `lean/` nach `lake build`, Lean `v4.36.0`, Mathlib laut `lean/lake-manifest.json`. Es folgt `.github/scripts/s13_dependencies.lean` (Stufe 13, unverändert) mit derselben Abschlussbildung und Zählung, läuft aber je Endsatz getrennt und ordnet die Dateien nach Modulnamen.
- Lauf: Workflow „Second run (fresh build + lean4checker)“ (`.github/workflows/zweitlauf.yml`), Lauf 47787611439, Job 146521628992, Schritt „Dependency list of the two stage 14 final theorems (S14-R3-A)“, geprüfter Commit `ae22a4c6adc56adb25a8f0b338c6095f03c1aa16` (Kopf von PR 659). Die Lean-Dateien dieses Commits sind die von `stufe14` bei `53a7cb1`; der Pull Request ändert unter `lean/` nur diese Datei.
- Übertragen: Die Zeilen `DEPS-…` stammen aus dem Job-Log (das Artefakt `s14-dependencies` war aus der Arbeitsumgebung nicht abrufbar, der Blob-Speicher antwortet mit 403). Die Tabellen und Listen unten geben die Zeilen `DEPS-FILE`, `DEPS-DECL`, `DEPS-MODULES` und `DEPS-NOT-REACHED` ohne Änderung der Zahlen und Namen wieder.

## Was gezählt wird

- **Abhängigkeit:** Vom Endsatz aus folgt das Programm jeder Konstanten, die im Typ oder im Wert (Definitionen, Sätze, opake Konstanten; bei `Expr.proj` auch der Strukturname) einer schon erreichten Konstanten vorkommt. Es hält an Konstanten, die nicht in einem Modul von `YangBounds` oder `MatMulRank` stehen (Lean-Kern, Mathlib); diese können nicht auf Projektkonstanten verweisen.
- **Deklaration:** eine Konstante eines Projektmoduls, deren Name (bei privaten Namen der Benutzername) nicht intern ist, die kein Hilfsrekursor, kein `noConfusion`, kein Rekursor und kein Matcher ist und die eine Quelltextstelle hat (`findDeclarationRanges?`). Erzeugte Konstanten wie Gleichungslemmata oder `_proof_` zählen als **Hilfskonstanten** und stehen getrennt.
- **benutzt** heißt: erreicht; **nicht benutzt**: Deklaration der Datei, die nicht erreicht wird. Dateien, aus denen der Endsatz keine Konstante erreicht, stehen in der Liste „nicht erreicht“; geladen sind die 114 Projektmodule, die `MatMulRank.SolutionBundle` importiert.

## Übersicht

| Endsatz | Projektkonstanten erreicht | davon Sätze | Dateien erreicht | nicht erreicht | benutzte Deklarationen | nicht benutzte Deklarationen (in erreichten Dateien) |
|---|---:|---:|---:|---:|---:|---:|
| `MatMulRank.rank_three_two_yang_plus_one` | 3028 | 2732 | 83 | 31 | 1202 | 368 |
| `MatMulRank.rank_three_two_slope_1647_340` | 757 | 578 | 47 | 67 | 537 | 488 |

## Endsatz 1: `MatMulRank.rank_three_two_yang_plus_one`

Yang + 1 für m ≥ 12: `24 * m + 7 ≤ 5 * tensorRank K 3 2 m`, über `MatMulRank.yang_plus_one_from_twelve` in `lean/MatMulRank/YangPlusOneBundle.lean`.

### Dateien

| Datei | benutzt | nicht benutzt | Deklarationen | Hilfskonstanten benutzt / alle |
|---|---:|---:|---:|---:|
| `lean/MatMulRank/Definitions.lean` | 7 | 0 | 7 | 0 / 13 |
| `lean/MatMulRank/Solution.lean` | 4 | 2 | 6 | 0 / 0 |
| `lean/MatMulRank/SolutionBundle.lean` | 1 | 1 | 2 | 0 / 0 |
| `lean/MatMulRank/SolutionFamily.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/MatMulRank/SolutionFamily3.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/MatMulRank/YangPlusOneBundle.lean` | 1 | 0 | 1 | 10 / 10 |
| `lean/YangBounds/Basic.lean` | 14 | 2 | 16 | 4 / 18 |
| `lean/YangBounds/CeilBound.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/YangBounds/Fam3Endsatz.lean` | 2 | 0 | 2 | 2 / 2 |
| `lean/YangBounds/Fam3Frame.lean` | 1 | 0 | 1 | 2 / 2 |
| `lean/YangBounds/Fam3J30.lean` | 3 | 0 | 3 | 1 / 1 |
| `lean/YangBounds/Fam3K1.lean` | 2 | 0 | 2 | 0 / 0 |
| `lean/YangBounds/Fam3K2.lean` | 1 | 0 | 1 | 8 / 8 |
| `lean/YangBounds/Fam3K3.lean` | 10 | 0 | 10 | 9 / 10 |
| `lean/YangBounds/Fam3Kern.lean` | 1 | 0 | 1 | 4 / 4 |
| `lean/YangBounds/Fam3Kpp.lean` | 1 | 0 | 1 | 2 / 2 |
| `lean/YangBounds/Fam3Restfall.lean` | 1 | 0 | 1 | 13 / 13 |
| `lean/YangBounds/Fam3SatzK.lean` | 1 | 0 | 1 | 1 / 1 |
| `lean/YangBounds/Fam3Spaces.lean` | 1 | 0 | 1 | 7 / 7 |
| `lean/YangBounds/FamBasics.lean` | 16 | 0 | 16 | 10 / 10 |
| `lean/YangBounds/FamBrent.lean` | 3 | 0 | 3 | 2 / 2 |
| `lean/YangBounds/FamDefs.lean` | 7 | 0 | 7 | 6 / 7 |
| `lean/YangBounds/FamDelta.lean` | 1 | 0 | 1 | 3 / 3 |
| `lean/YangBounds/FamEndsatz.lean` | 2 | 0 | 2 | 2 / 2 |
| `lean/YangBounds/FamFrame.lean` | 2 | 0 | 2 | 2 / 2 |
| `lean/YangBounds/FamG4.lean` | 2 | 0 | 2 | 0 / 0 |
| `lean/YangBounds/FamGM.lean` | 11 | 0 | 11 | 4 / 4 |
| `lean/YangBounds/FamKern.lean` | 1 | 0 | 1 | 1 / 1 |
| `lean/YangBounds/FamLocal.lean` | 1 | 0 | 1 | 4 / 4 |
| `lean/YangBounds/FamOperators.lean` | 1 | 0 | 1 | 5 / 5 |
| `lean/YangBounds/FamRestfall.lean` | 2 | 0 | 2 | 9 / 9 |
| `lean/YangBounds/FamSatzG.lean` | 1 | 0 | 1 | 18 / 18 |
| `lean/YangBounds/FamV0.lean` | 13 | 0 | 13 | 6 / 6 |
| `lean/YangBounds/K327APoints.lean` | 8 | 0 | 8 | 1 / 3 |
| `lean/YangBounds/K327Basics.lean` | 3 | 3 | 6 | 1 / 3 |
| `lean/YangBounds/K327Brent.lean` | 2 | 3 | 5 | 0 / 1 |
| `lean/YangBounds/K327Decomp.lean` | 10 | 3 | 13 | 2 / 4 |
| `lean/YangBounds/K327Defs.lean` | 29 | 7 | 36 | 16 / 26 |
| `lean/YangBounds/K327Fibers.lean` | 17 | 0 | 17 | 1 / 4 |
| `lean/YangBounds/K327Frame.lean` | 1 | 2 | 3 | 0 / 1 |
| `lean/YangBounds/K327LemmaA.lean` | 1 | 0 | 1 | 5 / 5 |
| `lean/YangBounds/K327Local.lean` | 4 | 1 | 5 | 0 / 3 |
| `lean/YangBounds/K327Operators.lean` | 7 | 1 | 8 | 9 / 14 |
| `lean/YangBounds/K327PairForms.lean` | 12 | 0 | 12 | 0 / 0 |
| `lean/YangBounds/K327Restfall.lean` | 1 | 1 | 2 | 2 / 8 |
| `lean/YangBounds/K327SatzG.lean` | 7 | 1 | 8 | 8 / 30 |
| `lean/YangBounds/K327Scale.lean` | 7 | 0 | 7 | 3 / 7 |
| `lean/YangBounds/K327Spaces.lean` | 0 | 15 | 15 | 1 / 10 |
| `lean/YangBounds/K327VectorW.lean` | 5 | 1 | 6 | 7 / 9 |
| `lean/YangBounds/R328D.lean` | 6 | 6 | 12 | 3 / 5 |
| `lean/YangBounds/R328Defs.lean` | 9 | 1 | 10 | 8 / 8 |
| `lean/YangBounds/R328Fasern.lean` | 7 | 3 | 10 | 2 / 17 |
| `lean/YangBounds/S4BedingterAusschluss.lean` | 22 | 20 | 42 | 11 / 20 |
| `lean/YangBounds/S8KppAnwendung.lean` | 7 | 1 | 8 | 3 / 4 |
| `lean/YangBounds/S8KppDimBound.lean` | 12 | 1 | 13 | 8 / 8 |
| `lean/YangBounds/SlopeBrentFixed.lean` | 42 | 4 | 46 | 14 / 21 |
| `lean/YangBounds/SlopeBrentMoving.lean` | 22 | 28 | 50 | 6 / 31 |
| `lean/YangBounds/SlopeDimensions.lean` | 11 | 3 | 14 | 7 / 21 |
| `lean/YangBounds/SlopeErrorSpace.lean` | 8 | 16 | 24 | 4 / 19 |
| `lean/YangBounds/SlopeFiberK52.lean` | 14 | 20 | 34 | 5 / 34 |
| `lean/YangBounds/SlopeFifteen.lean` | 79 | 15 | 94 | 403 / 430 |
| `lean/YangBounds/SlopeFrame.lean` | 24 | 1 | 25 | 3 / 27 |
| `lean/YangBounds/SlopeGrowth.lean` | 8 | 4 | 12 | 7 / 14 |
| `lean/YangBounds/SlopeGrowthTwo.lean` | 16 | 4 | 20 | 19 / 27 |
| `lean/YangBounds/SlopeHasse.lean` | 51 | 11 | 62 | 11 / 33 |
| `lean/YangBounds/SlopeMovingRelations1.lean` | 1 | 43 | 44 | 1 / 27 |
| `lean/YangBounds/SlopeOmega.lean` | 16 | 14 | 30 | 9 / 25 |
| `lean/YangBounds/SlopePolynomial.lean` | 9 | 7 | 16 | 4 / 21 |
| `lean/YangBounds/SlopeQuadratic.lean` | 70 | 6 | 76 | 27 / 43 |
| `lean/YangBounds/SlopeQuadraticBound.lean` | 2 | 1 | 3 | 2 / 6 |
| `lean/YangBounds/SlopeRestProfiles.lean` | 38 | 10 | 48 | 478 / 489 |
| `lean/YangBounds/SlopeSixteen.lean` | 145 | 29 | 174 | 129 / 238 |
| `lean/YangBounds/SlopeSixteenCharTwo.lean` | 39 | 30 | 69 | 87 / 133 |
| `lean/YangBounds/SlopeSixteenCharTwoClose.lean` | 49 | 9 | 58 | 67 / 87 |
| `lean/YangBounds/SlopeSixteenCharTwoWzero.lean` | 15 | 5 | 20 | 13 / 19 |
| `lean/YangBounds/SlopeSixteenCharTwoWzeroR1.lean` | 58 | 6 | 64 | 44 / 64 |
| `lean/YangBounds/SlopeSixteenCharTwoYline.lean` | 16 | 5 | 21 | 23 / 35 |
| `lean/YangBounds/SlopeTwentyOne.lean` | 41 | 6 | 47 | 150 / 159 |
| `lean/YangBounds/YangN3.lean` | 5 | 0 | 5 | 2 / 2 |
| `lean/YangBounds/YangN3Teil1.lean` | 14 | 3 | 17 | 2 / 3 |
| `lean/YangBounds/YangN3Teil2.lean` | 48 | 4 | 52 | 19 / 25 |
| `lean/YangBounds/YangN3Teil3.lean` | 63 | 8 | 71 | 54 / 74 |
| `lean/YangBounds/YangPlusOneAnyChar.lean` | 4 | 1 | 5 | 10 / 12 |

### Nicht erreichte Projektdateien (31)

`lean/YangBounds/Bruecke444.lean`, `lean/YangBounds/Endsatz444.lean`, `lean/YangBounds/Gleich444.lean`, `lean/YangBounds/K327CaseE2SatzR.lean`, `lean/YangBounds/K327CaseE2Shape.lean`, `lean/YangBounds/K327CaseE3SatzR.lean`, `lean/YangBounds/K327CaseE3Shape.lean`, `lean/YangBounds/K327Closing.lean`, `lean/YangBounds/K327Koszul.lean`, `lean/YangBounds/K327SatzGM.lean`, `lean/YangBounds/Lemma13Prime.lean`, `lean/YangBounds/LemmaK444.lean`, `lean/YangBounds/LemmaP444.lean`, `lean/YangBounds/LemmaZ444.lean`, `lean/YangBounds/SatzA444.lean`, `lean/YangBounds/SatzB444.lean`, `lean/YangBounds/SatzB444Final.lean`, `lean/YangBounds/SatzB444Poly.lean`, `lean/YangBounds/SatzC444Generisch.lean`, `lean/YangBounds/SatzC444Kern.lean`, `lean/YangBounds/SatzE444.lean`, `lean/YangBounds/SatzE444Buendel.lean`, `lean/YangBounds/SatzF444.lean`, `lean/YangBounds/SlopeKappa.lean`, `lean/YangBounds/SlopePairSpace.lean`, `lean/YangBounds/Statements.lean`, `lean/YangBounds/Transponiert444.lean`, `lean/YangBounds/Upper3x2x6.lean`, `lean/YangBounds/Upper4x2x4.lean`, `lean/YangBounds/YangN4Haupt.lean`, `lean/YangBounds/YangN4Lemma13.lean`

### Benutzte Deklarationen, nach Dateien

#### `lean/MatMulRank/Definitions.lean` (7)

- `MatMulRank.BilinearAlgorithm`
- `MatMulRank.BilinearAlgorithm.alpha`
- `MatMulRank.BilinearAlgorithm.beta`
- `MatMulRank.BilinearAlgorithm.coeff`
- `MatMulRank.BilinearAlgorithm.correct`
- `MatMulRank.BilinearAlgorithm.mk`
- `MatMulRank.tensorRank`

#### `lean/MatMulRank/Solution.lean` (4)

- `MatMulRank.BilinearAlgorithm.ofYangBounds`
- `MatMulRank.BilinearAlgorithm.toYangBounds`
- `MatMulRank.tensorRank_eq_yangBounds`
- `MatMulRank.tensorRank_set_nonempty`

#### `lean/MatMulRank/SolutionBundle.lean` (1)

- `MatMulRank.rank_three_two_yang_plus_one`

#### `lean/MatMulRank/SolutionFamily.lean` (1)

- `MatMulRank.lower_bound_family`

#### `lean/MatMulRank/SolutionFamily3.lean` (1)

- `MatMulRank.lower_bound_family3`

#### `lean/MatMulRank/YangPlusOneBundle.lean` (1)

- `MatMulRank.yang_plus_one_from_twelve`

#### `lean/YangBounds/Basic.lean` (14)

- `YangBounds.BilinearAlgorithm`
- `YangBounds.BilinearAlgorithm.alpha`
- `YangBounds.BilinearAlgorithm.beta`
- `YangBounds.BilinearAlgorithm.coeff`
- `YangBounds.BilinearAlgorithm.correct`
- `YangBounds.BilinearAlgorithm.mk`
- `YangBounds.entryForm`
- `YangBounds.exists_bilinearAlgorithm`
- `YangBounds.le_tensorRank_iff`
- `YangBounds.standardAlgorithm`
- `YangBounds.tensorRank`
- `YangBounds.tensorRank_attained`
- `YangBounds.tensorRank_le`
- `YangBounds.unitMatrix`

#### `lean/YangBounds/CeilBound.lean` (1)

- `YangBounds.ceil_bound_iff`

#### `lean/YangBounds/Fam3Endsatz.lean` (2)

- `YangBounds.Fam3.lower_bound_family3`
- `YangBounds.Fam3.no_algorithm_family3`

#### `lean/YangBounds/Fam3Frame.lean` (1)

- `YangBounds.Fam3.no_zero_forms_fam3`

#### `lean/YangBounds/Fam3J30.lean` (3)

- `YangBounds.Fam3.finrank_J30_add_rank_L`
- `YangBounds.Fam3.j30_finrank_cube`
- `YangBounds.Fam3.j30_range_L`

#### `lean/YangBounds/Fam3K1.lean` (2)

- `YangBounds.Fam3.k1`
- `YangBounds.Fam3.k1_theta_identity`

#### `lean/YangBounds/Fam3K2.lean` (1)

- `YangBounds.Fam3.k2`

#### `lean/YangBounds/Fam3K3.lean` (10)

- `YangBounds.Fam3.jL`
- `YangBounds.Fam3.jL_apply`
- `YangBounds.Fam3.jL_injective`
- `YangBounds.Fam3.k3`
- `YangBounds.Fam3.mem_V0_J`
- `YangBounds.Fam3.piJ`
- `YangBounds.Fam3.piJ_eq`
- `YangBounds.Fam3.piJ_s_mem`
- `YangBounds.Fam3.piJ_u_mem`
- `YangBounds.Fam3.range_jL`

#### `lean/YangBounds/Fam3Kern.lean` (1)

- `YangBounds.Fam3.kern_fam3`

#### `lean/YangBounds/Fam3Kpp.lean` (1)

- `YangBounds.Fam3.kpp_fam3`

#### `lean/YangBounds/Fam3Restfall.lean` (1)

- `YangBounds.Fam3.restfall_fam3`

#### `lean/YangBounds/Fam3SatzK.lean` (1)

- `YangBounds.Fam3.satzK`

#### `lean/YangBounds/Fam3Spaces.lean` (1)

- `YangBounds.Fam3.spaces_fam3`

#### `lean/YangBounds/FamBasics.lean` (16)

- `YangBounds.Fam.basics_J_eq`
- `YangBounds.Fam.basics_Kprime_eq`
- `YangBounds.Fam.basics_aVec_zero`
- `YangBounds.Fam.basics_f0N_eq`
- `YangBounds.Fam.basics_f0S_eq`
- `YangBounds.Fam.basics_finrank_Jspace`
- `YangBounds.Fam.basics_finrank_map`
- `YangBounds.Fam.basics_linearIndependent`
- `YangBounds.Fam.basics_phi_eq`
- `YangBounds.Fam.basics_phi_eq'`
- `YangBounds.Fam.basics_phi_mem_map`
- `YangBounds.Fam.basics_phi_zero`
- `YangBounds.Fam.basics_phi_zero_mem`
- `YangBounds.Fam.basics_range_L`
- `YangBounds.Fam.scaled_basics_gen`
- `YangBounds.Fam.spaces_gen`

#### `lean/YangBounds/FamBrent.lean` (3)

- `YangBounds.Fam.brent_groups_gen`
- `YangBounds.Fam.decomp_gen`
- `YangBounds.Fam.famBrent_qVec_linearIndependent`

#### `lean/YangBounds/FamDefs.lean` (7)

- `YangBounds.Fam.V0`
- `YangBounds.Fam.cube`
- `YangBounds.Fam.delta`
- `YangBounds.Fam.delta_apply`
- `YangBounds.Fam.mem_cube`
- `YangBounds.Fam.omega12`
- `YangBounds.Fam.subP1`

#### `lean/YangBounds/FamDelta.lean` (1)

- `YangBounds.Fam.delta_props`

#### `lean/YangBounds/FamEndsatz.lean` (2)

- `YangBounds.Fam.lower_bound_family`
- `YangBounds.Fam.no_algorithm_family`

#### `lean/YangBounds/FamFrame.lean` (2)

- `YangBounds.Fam.frame_gen`
- `YangBounds.Fam.no_zero_forms_fam`

#### `lean/YangBounds/FamG4.lean` (2)

- `YangBounds.Fam.G4'_fam`
- `YangBounds.Fam.G4fam_vanish_of_le_subP1`

#### `lean/YangBounds/FamGM.lean` (11)

- `YangBounds.Fam.gm_Kprime_le_Kpp`
- `YangBounds.Fam.gm_aVec_mul_Kprime_mem`
- `YangBounds.Fam.gm_aVec_zero`
- `YangBounds.Fam.gm_cVec_eq`
- `YangBounds.Fam.gm_mem_f0N`
- `YangBounds.Fam.gm_mul_mem`
- `YangBounds.Fam.gm_theta_J30`
- `YangBounds.Fam.gm_theta_term_mem`
- `YangBounds.Fam.kpp_fam`
- `YangBounds.Fam.satzG_GM_fam`
- `YangBounds.Fam.theta_le_fam`

#### `lean/YangBounds/FamKern.lean` (1)

- `YangBounds.Fam.kern_fam`

#### `lean/YangBounds/FamLocal.lean` (1)

- `YangBounds.Fam.local_fam`

#### `lean/YangBounds/FamOperators.lean` (1)

- `YangBounds.Fam.operators_fam`

#### `lean/YangBounds/FamRestfall.lean` (2)

- `YangBounds.Fam.restfall_fam`
- `YangBounds.Fam.spaces_fam`

#### `lean/YangBounds/FamSatzG.lean` (1)

- `YangBounds.Fam.satzG_G0_G3_fam`

#### `lean/YangBounds/FamV0.lean` (13)

- `YangBounds.Fam.KS'_fam`
- `YangBounds.Fam.V0_fam`
- `YangBounds.Fam.famV0_V0_le_f0N`
- `YangBounds.Fam.famV0_f0N_le_J`
- `YangBounds.Fam.famV0_f0N_map_le_J`
- `YangBounds.Fam.famV0_finrank_cube_ge`
- `YangBounds.Fam.famV0_finrank_ker_le`
- `YangBounds.Fam.famV0_map_phi`
- `YangBounds.Fam.famV0_mem_V0`
- `YangBounds.Fam.famV0_phi_eq`
- `YangBounds.Fam.famV0_subP1_le`
- `YangBounds.Fam.famV0_wP1_le`
- `YangBounds.Fam.famV0_wP2_le_J`

#### `lean/YangBounds/K327APoints.lean` (8)

- `YangBounds.K327.apoint_change`
- `YangBounds.K327.apoints_change_unit`
- `YangBounds.K327.apoints_coeffMat_change`
- `YangBounds.K327.apoints_form_outer`
- `YangBounds.K327.apoints_li_vecMul`
- `YangBounds.K327.apoints_point_iff`
- `YangBounds.K327.apoints_ratio_iff`
- `YangBounds.K327.apoints_scale_alpha_apply`

#### `lean/YangBounds/K327Basics.lean` (3)

- `YangBounds.K327.emb_eq_sum`
- `YangBounds.K327.rank_eq_one_of_col`
- `YangBounds.K327.rank_eq_two_of_col`

#### `lean/YangBounds/K327Brent.lean` (2)

- `YangBounds.K327.brent_W_bp`
- `YangBounds.K327.brent_mem_Kprime`

#### `lean/YangBounds/K327Decomp.lean` (10)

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

#### `lean/YangBounds/K327Defs.lean` (29)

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
- `YangBounds.K327.chi`
- `YangBounds.K327.coeffMat`
- `YangBounds.K327.fiber`
- `YangBounds.K327.fiberInd`
- `YangBounds.K327.fiberSet`
- `YangBounds.K327.jv`
- `YangBounds.K327.kappa`
- `YangBounds.K327.mem_J30`
- `YangBounds.K327.mem_KOn`
- `YangBounds.K327.onSet`
- `YangBounds.K327.onSet_apply`
- `YangBounds.K327.piv`
- `YangBounds.K327.pointOf`
- `YangBounds.K327.pr`
- `YangBounds.K327.scaleAlg`
- `YangBounds.K327.syzMap`
- `YangBounds.K327.syzMap_apply`
- `YangBounds.K327.wP`

#### `lean/YangBounds/K327Fibers.lean` (17)

- `YangBounds.K327.KOn_mono`
- `YangBounds.K327.ev_apply`
- `YangBounds.K327.ev_mul_mem`
- `YangBounds.K327.eval_lagr_other`
- `YangBounds.K327.eval_lagr_self`
- `YangBounds.K327.fiberInd_eq_ev`
- `YangBounds.K327.fiberInd_mul_mem`
- `YangBounds.K327.fiberInd_mul_mem_KOn`
- `YangBounds.K327.fiberInd_mul_of_mem_KOn`
- `YangBounds.K327.fiber_decomposition`
- `YangBounds.K327.finrank_biSup_eq_sum`
- `YangBounds.K327.iSupIndep_KOn_fiberSet`
- `YangBounds.K327.interpolation`
- `YangBounds.K327.lagr`
- `YangBounds.K327.onSet_eq_sum`
- `YangBounds.K327.sepCoord`
- `YangBounds.K327.sepCoord_ne`

#### `lean/YangBounds/K327Frame.lean` (1)

- `YangBounds.K327.noZero_card_filter_lt`

#### `lean/YangBounds/K327LemmaA.lean` (1)

- `YangBounds.K327.lemmaA_with_factor`

#### `lean/YangBounds/K327Local.lean` (4)

- `YangBounds.K327.local_ev_C`
- `YangBounds.K327.local_exists_eta`
- `YangBounds.K327.local_onSet_mul`
- `YangBounds.K327.local_onSet_mul_eq_zero`

#### `lean/YangBounds/K327Operators.lean` (7)

- `YangBounds.K327.KOnEquiv`
- `YangBounds.K327.finrank_KOn`
- `YangBounds.K327.mul_mem_KOn`
- `YangBounds.K327.onSet_mem_KOn`
- `YangBounds.K327.onSet_mul`
- `YangBounds.K327.onSet_of_mem_KOn`
- `YangBounds.K327.split_operators`

#### `lean/YangBounds/K327PairForms.lean` (12)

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

#### `lean/YangBounds/K327Restfall.lean` (1)

- `YangBounds.K327.restfall_Ssub_add_two_le`

#### `lean/YangBounds/K327SatzG.lean` (7)

- `YangBounds.K327.satzG_chi_of_mem`
- `YangBounds.K327.satzG_chi_of_not_mem`
- `YangBounds.K327.satzG_finrank_kOn`
- `YangBounds.K327.satzG_kOnEquiv`
- `YangBounds.K327.satzG_mem_Om`
- `YangBounds.K327.satzG_mem_Yset`
- `YangBounds.K327.satzG_mem_fiber`

#### `lean/YangBounds/K327Scale.lean` (7)

- `YangBounds.K327.scale_coeffMat_smul`
- `YangBounds.K327.scale_diagInv`
- `YangBounds.K327.scale_diagInv_apply`
- `YangBounds.K327.scale_diagInv_ker`
- `YangBounds.K327.scale_f_apply`
- `YangBounds.K327.scale_props`
- `YangBounds.K327.scale_vec3`

#### `lean/YangBounds/K327Spaces.lean` (0)

#### `lean/YangBounds/K327VectorW.lean` (5)

- `YangBounds.K327.vectorW_deg_fin2`
- `YangBounds.K327.vectorW_mulP_succ`
- `YangBounds.K327.vectorW_mulP_zero`
- `YangBounds.K327.vectorW_poly_split`
- `YangBounds.K327.vectorW_restrict_succ`

#### `lean/YangBounds/R328D.lean` (6)

- `YangBounds.R328.Fl_fst`
- `YangBounds.R328.Gmap_apply`
- `YangBounds.R328.f0N_mul_mem_J`
- `YangBounds.R328.lVec_mul_b0_add_cLam`
- `YangBounds.R328.piN_apply`
- `YangBounds.R328.piNl_apply`

#### `lean/YangBounds/R328Defs.lean` (9)

- `YangBounds.R328.Dsp`
- `YangBounds.R328.Fl`
- `YangBounds.R328.Gmap`
- `YangBounds.R328.Usp`
- `YangBounds.R328.cLam`
- `YangBounds.R328.lVec`
- `YangBounds.R328.lVec_mul_mem_J`
- `YangBounds.R328.piN`
- `YangBounds.R328.piNl`

#### `lean/YangBounds/R328Fasern.lean` (7)

- `YangBounds.R328.KOn_Om_le_Kpp`
- `YangBounds.R328.fas_Om_eq`
- `YangBounds.R328.fas_Y_iff`
- `YangBounds.R328.fas_cover`
- `YangBounds.R328.fas_mem_Y_or_Om`
- `YangBounds.R328.fas_not_mem_Y_of_Om`
- `YangBounds.R328.fibers_YO`

#### `lean/YangBounds/S4BedingterAusschluss.lean` (22)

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
- `YangBounds.S4BedingterAusschluss.ev`
- `YangBounds.S4BedingterAusschluss.ev_X0`
- `YangBounds.S4BedingterAusschluss.ev_X1`
- `YangBounds.S4BedingterAusschluss.mem_Jspace`
- `YangBounds.S4BedingterAusschluss.mem_mulP`
- `YangBounds.S4BedingterAusschluss.mulP`
- `YangBounds.S4BedingterAusschluss.pVec`
- `YangBounds.S4BedingterAusschluss.qVec`
- `YangBounds.S4BedingterAusschluss.unitMatrix_mul_unitMatrix`

#### `lean/YangBounds/S8KppAnwendung.lean` (7)

- `YangBounds.S8.f0N`
- `YangBounds.S8.finrank_Jspace`
- `YangBounds.S8.hyp_J_le_Kprime`
- `YangBounds.S8.hyp_map_mul_le_Kprime`
- `YangBounds.S8.kpp_dim_bound_alg`
- `YangBounds.S8.kpp_dim_bound_alg_raw`
- `YangBounds.S8.qVec_linearIndependent`

#### `lean/YangBounds/S8KppDimBound.lean` (12)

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

#### `lean/YangBounds/SlopeBrentFixed.lean` (42)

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

#### `lean/YangBounds/SlopeBrentMoving.lean` (22)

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

#### `lean/YangBounds/SlopeDimensions.lean` (11)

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

#### `lean/YangBounds/SlopeErrorSpace.lean` (8)

- `YangBounds.Slope.P`
- `YangBounds.Slope.d`
- `YangBounds.Slope.direction`
- `YangBounds.Slope.g`
- `YangBounds.Slope.image`
- `YangBounds.Slope.projectedMul`
- `YangBounds.Slope.syzygy_dimension`
- `YangBounds.Slope.syzygy_span_le`

#### `lean/YangBounds/SlopeFiberK52.lean` (14)

- `YangBounds.Slope.Brent.HP2_le_S`
- `YangBounds.Slope.Brent.c_comb_injective`
- `YangBounds.Slope.Brent.dsp_fst_mem_L0`
- `YangBounds.Slope.Brent.moving_aPoint_eq_imp`
- `YangBounds.Slope.Brent.moving_fiberProp`
- `YangBounds.Slope.Brent.zero_brent_directional`
- `YangBounds.Slope.Brent.zero_brent_quadratic_budgets`
- `YangBounds.Slope.Brent.zero_d_brentU`
- `YangBounds.Slope.Brent.zero_d_isAModule`
- `YangBounds.Slope.Brent.zero_d_omega_le_Kpp`
- `YangBounds.Slope.Brent.Gmap_mem_omega`
- `YangBounds.Slope.Brent.first_direction_zero`
- `YangBounds.Slope.Brent.unitMatrix_single`
- `YangBounds.Slope.Brent.zero_d_inf_eq_bot`

#### `lean/YangBounds/SlopeFifteen.lean` (79)

- `YangBounds.Slope.Brent.H_mem_J`
- `YangBounds.Slope.Brent.Isp`
- `YangBounds.Slope.Brent.Isp_le_V0`
- `YangBounds.Slope.Brent.J30_le_delta_of_hStar`
- `YangBounds.Slope.Brent.cLam_direction'`
- `YangBounds.Slope.Brent.charP_of_prime_eq_zero`
- `YangBounds.Slope.Brent.cross_relation`
- `YangBounds.Slope.Brent.cross_relation'`
- `YangBounds.Slope.Brent.cubeWeight`
- `YangBounds.Slope.Brent.cube_mul_mem_Kprime`
- `YangBounds.Slope.Brent.cube_vec_apply`
- `YangBounds.Slope.Brent.cubic_form_zero`
- `YangBounds.Slope.Brent.degree_three_independent`
- `YangBounds.Slope.Brent.eq_toP3_of_isHomogeneous`
- `YangBounds.Slope.Brent.eval_ptv_toP3`
- `YangBounds.Slope.Brent.eval_toP3`
- `YangBounds.Slope.Brent.eval_toP6`
- `YangBounds.Slope.Brent.exclude_n7_s4`
- `YangBounds.Slope.Brent.exclude_n8_s5`
- `YangBounds.Slope.Brent.exists_piExt`
- `YangBounds.Slope.Brent.exists_two_independent`
- `YangBounds.Slope.Brent.fin_sum_ten`
- `YangBounds.Slope.Brent.finrank_HP1_le`
- `YangBounds.Slope.Brent.finrank_line`
- `YangBounds.Slope.Brent.finrank_quadSpan`
- `YangBounds.Slope.Brent.homogeneousComponent_mul_linear`
- `YangBounds.Slope.Brent.inner_space_bound`
- `YangBounds.Slope.Brent.koszul_factor`
- `YangBounds.Slope.Brent.lVec_direction'`
- `YangBounds.Slope.Brent.line_le`
- `YangBounds.Slope.Brent.line_quad_inter_le_one`
- `YangBounds.Slope.Brent.line_span'`
- `YangBounds.Slope.Brent.line_vec_apply`
- `YangBounds.Slope.Brent.line_vec_mem`
- `YangBounds.Slope.Brent.line_vec_mem_J`
- `YangBounds.Slope.Brent.linear_form_zero`
- `YangBounds.Slope.Brent.llCoeff`
- `YangBounds.Slope.Brent.lqCoeff`
- `YangBounds.Slope.Brent.mem_Isp_iff`
- `YangBounds.Slope.Brent.mem_V0_iff`
- `YangBounds.Slope.Brent.mem_line_eval'`
- `YangBounds.Slope.Brent.mem_quad_eval`
- `YangBounds.Slope.Brent.pow_columns_independent`
- `YangBounds.Slope.Brent.psiAmb`
- `YangBounds.Slope.Brent.psiAmb_H`
- `YangBounds.Slope.Brent.psiAmb_lift`
- `YangBounds.Slope.Brent.ptv`
- `YangBounds.Slope.Brent.quadEval_H_injective`
- `YangBounds.Slope.Brent.quadSpan`
- `YangBounds.Slope.Brent.quadSpan_le_H`
- `YangBounds.Slope.Brent.quad_mul_mem_H`
- `YangBounds.Slope.Brent.quad_mul_mem_J`
- `YangBounds.Slope.Brent.quad_quad_inter_le_three`
- `YangBounds.Slope.Brent.quad_vec_apply`
- `YangBounds.Slope.Brent.scaled_of_moves'`
- `YangBounds.Slope.Brent.six_n_le_of_null_defects`
- `YangBounds.Slope.Brent.syzygy_zero_of_Theta_mem`
- `YangBounds.Slope.Brent.toP10`
- `YangBounds.Slope.Brent.toP10_injective`
- `YangBounds.Slope.Brent.toP10_lqCoeff`
- `YangBounds.Slope.Brent.toP10_sub`
- `YangBounds.Slope.Brent.toP3`
- `YangBounds.Slope.Brent.toP3_injective`
- `YangBounds.Slope.Brent.toP3_irreducible`
- `YangBounds.Slope.Brent.toP3_isHomogeneous`
- `YangBounds.Slope.Brent.toP3_ne_zero`
- `YangBounds.Slope.Brent.toP3_smul`
- `YangBounds.Slope.Brent.toP6`
- `YangBounds.Slope.Brent.toP6_isHomogeneous`
- `YangBounds.Slope.Brent.toP6_llCoeff`
- `YangBounds.Slope.Brent.totalDegree_toP3`
- `YangBounds.exclude_D16_moving`
- `YangBounds.exclude_short_scaled_fifteen`
- `YangBounds.fifteen_profile`
- `YangBounds.lower_bound_yang_plus_one_fifteen`
- `YangBounds.moving_profile_filters`
- `YangBounds.sixteen_profile`
- `YangBounds.sixteen_short_profile`
- `YangBounds.yang_plus_one_fifteen_algorithm_length`

#### `lean/YangBounds/SlopeFrame.lean` (24)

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

#### `lean/YangBounds/SlopeGrowth.lean` (8)

- `YangBounds.Slope.Brent.alpha_derivative`
- `YangBounds.Slope.Brent.degree_one_growth`
- `YangBounds.Slope.Brent.degree_one_independent`
- `YangBounds.Slope.Brent.exists_first_nonzero`
- `YangBounds.Slope.Brent.maximal_prefix_line`
- `YangBounds.Slope.Brent.prefixSpace`
- `YangBounds.Slope.Brent.scaled_of_moves`
- `YangBounds.Slope.Brent.sheared_derivative`

#### `lean/YangBounds/SlopeGrowthTwo.lean` (16)

- `YangBounds.Slope.Brent.degree_one_lines_inter_bound`
- `YangBounds.Slope.Brent.degree_two_growth`
- `YangBounds.Slope.Brent.degree_two_independent`
- `YangBounds.Slope.Brent.large_s_defect`
- `YangBounds.Slope.Brent.line_le_prefix`
- `YangBounds.Slope.Brent.line_span`
- `YangBounds.Slope.Brent.linearForm`
- `YangBounds.Slope.Brent.linearForm_apply`
- `YangBounds.Slope.Brent.mem_line_eval`
- `YangBounds.Slope.Brent.prefixNat`
- `YangBounds.Slope.Brent.prefix_two`
- `YangBounds.Slope.Brent.proportional_forms`
- `YangBounds.Slope.Brent.quadWeight_mul_mem_Kprime`
- `YangBounds.Slope.Brent.scalar_of_ker`
- `YangBounds.Slope.Brent.scaled_of_moves`
- `YangBounds.Slope.Brent.square_columns_independent`

#### `lean/YangBounds/SlopeHasse.lean` (51)

- `YangBounds.Slope.Brent.constantCoeff_shiftPolynomial`
- `YangBounds.Slope.Brent.directional_square_eq`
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
- `YangBounds.Slope.Brent.zero_d_S_inf_Usp`
- `YangBounds.Slope.Brent.zero_d_brentQ`
- `YangBounds.Slope.Brent.zero_d_s_eq_zero`
- `YangBounds.Slope.Brent.Q_derivative`
- `YangBounds.Slope.Brent.Q_second`
- `YangBounds.Slope.Brent.a_scaled`
- `YangBounds.Slope.Brent.alpha_parameter_derivative`
- `YangBounds.Slope.Brent.alpha_second`
- `YangBounds.Slope.Brent.b_scaled`
- `YangBounds.Slope.Brent.constantCoeff_shiftRatFunc`
- `YangBounds.Slope.Brent.first_direction_zero`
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
- `YangBounds.Slope.Brent.zero_d_inf_eq_bot`

#### `lean/YangBounds/SlopeMovingRelations1.lean` (1)

- `YangBounds.Slope.dot`

#### `lean/YangBounds/SlopeOmega.lean` (16)

- `YangBounds.Slope.Brent.b0_image_Usp_le`
- `YangBounds.Slope.Brent.directional_second_mem`
- `YangBounds.Slope.Brent.finrank_pair_eq'`
- `YangBounds.Slope.Brent.lVec_mul_mem_f0N`
- `YangBounds.Slope.Brent.omega_le_c_image`
- `YangBounds.Slope.Brent.omega_projection_bound`
- `YangBounds.Slope.Brent.omega_projection_bound_of_dir`
- `YangBounds.Slope.Brent.p_lambda_bound`
- `YangBounds.Slope.Brent.pair_rank_bound`
- `YangBounds.Slope.Brent.projected_c_mul_ap`
- `YangBounds.Slope.Brent.projected_c_top_bound`
- `YangBounds.Slope.Brent.projected_error_budget'`
- `YangBounds.Slope.Brent.projected_l_dim'`
- `YangBounds.Slope.Brent.sigma_bound`
- `YangBounds.Slope.Brent.Z_le_Kpp'`
- `YangBounds.Slope.Brent.finrank_Kprime_sup_Z'`

#### `lean/YangBounds/SlopePolynomial.lean` (9)

- `YangBounds.Slope.exists_parameter_derivation`
- `YangBounds.Slope.parameterDerivation`
- `YangBounds.Slope.quotientDerivative`
- `YangBounds.Slope.quotientDerivative_scale`
- `YangBounds.Slope.ratFuncDerivative`
- `YangBounds.Slope.ratFuncDerivative_add`
- `YangBounds.Slope.ratFuncDerivative_algebraMap`
- `YangBounds.Slope.ratFuncDerivative_div`
- `YangBounds.Slope.ratFuncDerivative_mul`

#### `lean/YangBounds/SlopeQuadratic.lean` (70)

- `YangBounds.Slope.Brent.EE`
- `YangBounds.Slope.Brent.GoodDirection`
- `YangBounds.Slope.Brent.HE`
- `YangBounds.Slope.Brent.HP2`
- `YangBounds.Slope.Brent.K2`
- `YangBounds.Slope.Brent.Y_error_bound`
- `YangBounds.Slope.Brent.a_mul_H_mem_J`
- `YangBounds.Slope.Brent.alphaInJ`
- `YangBounds.Slope.Brent.bE`
- `YangBounds.Slope.Brent.directionalOnH`
- `YangBounds.Slope.Brent.exists_good_direction`
- `YangBounds.Slope.Brent.heInAmbient`
- `YangBounds.Slope.Brent.koszulOnH`
- `YangBounds.Slope.Brent.nu`
- `YangBounds.Slope.Brent.psi`
- `YangBounds.Slope.Brent.qRows`
- `YangBounds.Slope.Brent.qSyzygy`
- `YangBounds.Slope.Brent.qY`
- `YangBounds.Slope.Brent.quadWeight`
- `YangBounds.Slope.Brent.quadraticEval`
- `YangBounds.Slope.Brent.quadraticWitness`
- `YangBounds.Slope.Brent.quadratic_kernel_bound`
- `YangBounds.Slope.Brent.quadratic_target_bound`
- `YangBounds.Slope.Brent.quadratic_witness_injective`
- `YangBounds.Slope.Brent.rE`
- `YangBounds.Slope.Brent.rank_EE_le`
- `YangBounds.Slope.Brent.rank_directional_H_eq`
- `YangBounds.Slope.Brent.rowError`
- `YangBounds.Slope.Brent.rowHE`
- `YangBounds.Slope.Brent.rowInJ`
- `YangBounds.Slope.Brent.symmSix`
- `YangBounds.Slope.Brent.uOnH`
- `YangBounds.Slope.Brent.uOnHE`
- `YangBounds.Slope.Brent.HP2_le_iterated`
- `YangBounds.Slope.Brent.H_mul_mem_HP1`
- `YangBounds.Slope.Brent.Y_of_not_Omega`
- `YangBounds.Slope.Brent.c_zero_on_Y'`
- `YangBounds.Slope.Brent.choose_pencils`
- `YangBounds.Slope.Brent.cubeHCoordinate`
- `YangBounds.Slope.Brent.direction_alpha`
- `YangBounds.Slope.Brent.direction_c`
- `YangBounds.Slope.Brent.directional_G_on_H`
- `YangBounds.Slope.Brent.directional_zero_iff`
- `YangBounds.Slope.Brent.finite_bad_coset`
- `YangBounds.Slope.Brent.finite_bad_pencil`
- `YangBounds.Slope.Brent.finite_bad_second`
- `YangBounds.Slope.Brent.koszul_first_error`
- `YangBounds.Slope.Brent.omega_of_not_Y`
- `YangBounds.Slope.Brent.onSet_mul_right`
- `YangBounds.Slope.Brent.pencilRanks`
- `YangBounds.Slope.Brent.pi_alpha`
- `YangBounds.Slope.Brent.pi_alpha_on_Omega`
- `YangBounds.Slope.Brent.psi_zero_at`
- `YangBounds.Slope.Brent.qRows_apply`
- `YangBounds.Slope.Brent.quadraticEval_apply`
- `YangBounds.Slope.Brent.quadratic_coupling`
- `YangBounds.Slope.Brent.rank_add_map`
- `YangBounds.Slope.Brent.rowInJ_apply`
- `YangBounds.Slope.Brent.row_error_identity`
- `YangBounds.Slope.Brent.row_error_mem`
- `YangBounds.Slope.Brent.second_rank_polynomial`
- `YangBounds.Slope.Brent.sum_alpha_rows`
- `YangBounds.Slope.Brent.sum_fin_six`
- `YangBounds.Slope.Brent.symmSix_apply`
- `YangBounds.Slope.Brent.symmSix_symmetric`
- `YangBounds.Slope.Brent.theta_Y_zero`
- `YangBounds.Slope.Brent.theta_inj_zero`
- `YangBounds.Slope.Brent.uOnHE_pencil`
- `YangBounds.Slope.Brent.uOnH_formula`
- `YangBounds.Slope.Brent.uOnH_pencil`

#### `lean/YangBounds/SlopeQuadraticBound.lean` (2)

- `YangBounds.Slope.Brent.quadratic_dim_three`
- `YangBounds.Slope.Brent.quadratic_dimension_budget`

#### `lean/YangBounds/SlopeRestProfiles.lean` (38)

- `YangBounds.Slope.Brent.EE_le_A`
- `YangBounds.Slope.Brent.T_map_le_range`
- `YangBounds.Slope.Brent.Tsp`
- `YangBounds.Slope.Brent.V0H`
- `YangBounds.Slope.Brent.Yset_of_not_Om`
- `YangBounds.Slope.Brent.bE_add_rE_le`
- `YangBounds.Slope.Brent.cVec_zero_off_Om`
- `YangBounds.Slope.Brent.c_comb_mem_Z`
- `YangBounds.Slope.Brent.c_mul_T_eq`
- `YangBounds.Slope.Brent.c_succ_mem`
- `YangBounds.Slope.Brent.finrank_EE_le_d`
- `YangBounds.Slope.Brent.finrank_V0H`
- `YangBounds.Slope.Brent.finrank_V0_le_T_add_bE`
- `YangBounds.Slope.Brent.ker_tErrY_le`
- `YangBounds.Slope.Brent.liftH`
- `YangBounds.Slope.Brent.psi_liftH`
- `YangBounds.Slope.Brent.rank_filter`
- `YangBounds.Slope.Brent.s_bound_three`
- `YangBounds.Slope.Brent.tErr`
- `YangBounds.Slope.Brent.tErrQ`
- `YangBounds.Slope.Brent.tErrQ_rank_le`
- `YangBounds.Slope.Brent.tErrY`
- `YangBounds.Slope.Brent.tErrY_rank_le_nu`
- `YangBounds.Slope.Brent.tPair`
- `YangBounds.Slope.Brent.tPair_apply`
- `YangBounds.Slope.Brent.tPair_injective`
- `YangBounds.Slope.Brent.tPair_mod_U_injective`
- `YangBounds.Slope.Brent.tPair_mod_U_range_le`
- `YangBounds.Slope.Brent.tPair_range_le`
- `YangBounds.Slope.Brent.two_T_le_bE_add_EE`
- `YangBounds.Slope.Brent.two_T_le_bE_add_two_nu`
- `YangBounds.Slope.Brent.two_T_le_bE_add_two_rE`
- `YangBounds.Slope.Brent.two_s_le`
- `YangBounds.Slope.Brent.uOnHE_range_le_A`
- `YangBounds.Slope.Brent.uOnH_T_mem`
- `YangBounds.Slope.Brent.uOnH_formula'`
- `YangBounds.exclude_short_scaled_seventeen`
- `YangBounds.no_short_profile_seventeen`

#### `lean/YangBounds/SlopeSixteen.lean` (145)

- `YangBounds.Slope.Brent.Asp`
- `YangBounds.Slope.Brent.CY`
- `YangBounds.Slope.Brent.Dsp`
- `YangBounds.Slope.Brent.EEOm`
- `YangBounds.Slope.Brent.EE_relation`
- `YangBounds.Slope.Brent.Epow`
- `YangBounds.Slope.Brent.Isp_P1_le_V0`
- `YangBounds.Slope.Brent.K2E`
- `YangBounds.Slope.Brent.KpY`
- `YangBounds.Slope.Brent.L2_ratio_const`
- `YangBounds.Slope.Brent.L3_interp`
- `YangBounds.Slope.Brent.MY`
- `YangBounds.Slope.Brent.Mspace`
- `YangBounds.Slope.Brent.Mzero`
- `YangBounds.Slope.Brent.S_eq_Kprime`
- `YangBounds.Slope.Brent.Usp_inf_L0_le`
- `YangBounds.Slope.Brent.WLam`
- `YangBounds.Slope.Brent.Xpair`
- `YangBounds.Slope.Brent.ZH`
- `YangBounds.Slope.Brent.aB`
- `YangBounds.Slope.Brent.aB_le_aU`
- `YangBounds.Slope.Brent.aU`
- `YangBounds.Slope.Brent.aU_le_d`
- `YangBounds.Slope.Brent.affEval`
- `YangBounds.Slope.Brent.bE_le_U_sup_bU`
- `YangBounds.Slope.Brent.bInv`
- `YangBounds.Slope.Brent.brentU_Y_mem`
- `YangBounds.Slope.Brent.brent_pair_facts`
- `YangBounds.Slope.Brent.brent_sum_top`
- `YangBounds.Slope.Brent.c16_B3_branch`
- `YangBounds.Slope.Brent.c16_B4_hypotheses`
- `YangBounds.Slope.Brent.c16_B_ne_four`
- `YangBounds.Slope.Brent.c16_B_ne_four_of_alg`
- `YangBounds.Slope.Brent.c16_B_ne_three`
- `YangBounds.Slope.Brent.c16_B_ne_two`
- `YangBounds.Slope.Brent.c16_HP2_le`
- `YangBounds.Slope.Brent.c16_restriction`
- `YangBounds.Slope.Brent.cLam_mul_eq_zero`
- `YangBounds.Slope.Brent.card_pairs_le`
- `YangBounds.Slope.Brent.commCoeff`
- `YangBounds.Slope.Brent.common_kernel_false`
- `YangBounds.Slope.Brent.d_sub_aU_le_ell`
- `YangBounds.Slope.Brent.deltaH`
- `YangBounds.Slope.Brent.deltaH_apply`
- `YangBounds.Slope.Brent.deltaH_mem_J30`
- `YangBounds.Slope.Brent.dirU_eq`
- `YangBounds.Slope.Brent.dspEquiv`
- `YangBounds.Slope.Brent.ell`
- `YangBounds.Slope.Brent.ell_eq`
- `YangBounds.Slope.Brent.ell_invariant`
- `YangBounds.Slope.Brent.epowEquiv`
- `YangBounds.Slope.Brent.epsL`
- `YangBounds.Slope.Brent.eps_le_nu_add_u`
- `YangBounds.Slope.Brent.eta`
- `YangBounds.Slope.Brent.eval_commCoeff`
- `YangBounds.Slope.Brent.eval_toP10_comb`
- `YangBounds.Slope.Brent.eval_toP10_zero`
- `YangBounds.Slope.Brent.exists_bad_c`
- `YangBounds.Slope.Brent.exists_bad_sep`
- `YangBounds.Slope.Brent.exists_interp`
- `YangBounds.Slope.Brent.exists_interp_deg`
- `YangBounds.Slope.Brent.fiber_b_const`
- `YangBounds.Slope.Brent.fiber_b_mul`
- `YangBounds.Slope.Brent.finrank_Epow`
- `YangBounds.Slope.Brent.finrank_HE_add_bE`
- `YangBounds.Slope.Brent.finrank_HP2_add_le`
- `YangBounds.Slope.Brent.finrank_Mspace_ge`
- `YangBounds.Slope.Brent.finrank_Mspace_le`
- `YangBounds.Slope.Brent.finrank_Mzero_le`
- `YangBounds.Slope.Brent.finrank_U_sup_bU`
- `YangBounds.Slope.Brent.finrank_inf_ker_add`
- `YangBounds.Slope.Brent.finrank_prod_self`
- `YangBounds.Slope.Brent.gradLin`
- `YangBounds.Slope.Brent.gradV`
- `YangBounds.Slope.Brent.grad_pair_dependent`
- `YangBounds.Slope.Brent.image_line_false`
- `YangBounds.Slope.Brent.indep_dir`
- `YangBounds.Slope.Brent.inf_ker_onSet_Y`
- `YangBounds.Slope.Brent.inner_dim_le_one`
- `YangBounds.Slope.Brent.jSyz`
- `YangBounds.Slope.Brent.jSyz_apply`
- `YangBounds.Slope.Brent.jSyz_mem_J30`
- `YangBounds.Slope.Brent.kernel_count`
- `YangBounds.Slope.Brent.koszulDiff`
- `YangBounds.Slope.Brent.koszul_false`
- `YangBounds.Slope.Brent.linE`
- `YangBounds.Slope.Brent.mem_Epow`
- `YangBounds.Slope.Brent.mem_K2E`
- `YangBounds.Slope.Brent.mem_Mspace`
- `YangBounds.Slope.Brent.minor_eq_zero_of_not_li`
- `YangBounds.Slope.Brent.mix_mem_U`
- `YangBounds.Slope.Brent.mulQ`
- `YangBounds.Slope.Brent.mulQ_apply`
- `YangBounds.Slope.Brent.mul_mem_of_interp`
- `YangBounds.Slope.Brent.nuL`
- `YangBounds.Slope.Brent.nu_le_ell`
- `YangBounds.Slope.Brent.onSet_mul`
- `YangBounds.Slope.Brent.onSet_of_mem_KOn`
- `YangBounds.Slope.Brent.pair_in_U`
- `YangBounds.Slope.Brent.pair_saturation`
- `YangBounds.Slope.Brent.pencil_kernel`
- `YangBounds.Slope.Brent.pencil_kernel_all`
- `YangBounds.Slope.Brent.pencil_minor`
- `YangBounds.Slope.Brent.pencil_rank_one`
- `YangBounds.Slope.Brent.polyAt`
- `YangBounds.Slope.Brent.polyAt_mul_mem`
- `YangBounds.Slope.Brent.psiCube`
- `YangBounds.Slope.Brent.qDim`
- `YangBounds.Slope.Brent.qY_le_ell`
- `YangBounds.Slope.Brent.quadComm`
- `YangBounds.Slope.Brent.quadComm_comb`
- `YangBounds.Slope.Brent.quadComm_eq`
- `YangBounds.Slope.Brent.quadDir`
- `YangBounds.Slope.Brent.quadDir_line`
- `YangBounds.Slope.Brent.quadForm`
- `YangBounds.Slope.Brent.quadForm_eq_zero`
- `YangBounds.Slope.Brent.quadForm_line`
- `YangBounds.Slope.Brent.quadP`
- `YangBounds.Slope.Brent.quadP_apply`
- `YangBounds.Slope.Brent.quad_gradient`
- `YangBounds.Slope.Brent.quad_triple_false`
- `YangBounds.Slope.Brent.quadraticEval_H_apply`
- `YangBounds.Slope.Brent.rE_le_aB`
- `YangBounds.Slope.Brent.rank_le_one_of_ker`
- `YangBounds.Slope.Brent.ratio_invariant_branch_false`
- `YangBounds.Slope.Brent.row_identity`
- `YangBounds.Slope.Brent.rowsLHS`
- `YangBounds.Slope.Brent.rowsLHS_apply`
- `YangBounds.Slope.Brent.rows_injective`
- `YangBounds.Slope.Brent.rows_mem`
- `YangBounds.Slope.Brent.rows_of_mem`
- `YangBounds.Slope.Brent.sigL`
- `YangBounds.Slope.Brent.sig_le_u`
- `YangBounds.Slope.Brent.six_n_sub_B_le`
- `YangBounds.Slope.Brent.sq_minors_independent`
- `YangBounds.Slope.Brent.support_W`
- `YangBounds.Slope.Brent.support_line`
- `YangBounds.Slope.Brent.support_line_ratio`
- `YangBounds.Slope.Brent.theta_grad`
- `YangBounds.Slope.Brent.triangle_coupling`
- `YangBounds.Slope.Brent.uDim`
- `YangBounds.Slope.Brent.uDim_le_aU_add_q`
- `YangBounds.Slope.Brent.uDim_le_d_add_q`
- `YangBounds.Slope.Brent.uDim_le_inf_L0_add_q`
- `YangBounds.Slope.Brent.uOnH_ratio`

#### `lean/YangBounds/SlopeSixteenCharTwo.lean` (39)

- `YangBounds.Slope.Brent.Y_zero_of_good`
- `YangBounds.Slope.Brent.c16_B3_branch_any`
- `YangBounds.Slope.Brent.c16_B3_branch_of_good`
- `YangBounds.Slope.Brent.c16_B3_square_plane`
- `YangBounds.Slope.Brent.c16_B3_w1_Yline`
- `YangBounds.Slope.Brent.c16_R0_first_errors`
- `YangBounds.Slope.Brent.c16_R0_nu0_false`
- `YangBounds.Slope.Brent.c16_R1_u0_false`
- `YangBounds.Slope.Brent.c16_R1_u_ne_false`
- `YangBounds.Slope.Brent.comb_indep`
- `YangBounds.Slope.Brent.comb_ne_zero`
- `YangBounds.Slope.Brent.exists_quad_lin_ne`
- `YangBounds.Slope.Brent.exists_smul_of_finrank_le_one`
- `YangBounds.Slope.Brent.f_zero_of_sq_span`
- `YangBounds.Slope.Brent.finrank_sqQuad_le`
- `YangBounds.Slope.Brent.first_errors_of_u_zero`
- `YangBounds.Slope.Brent.generic_good_directions`
- `YangBounds.Slope.Brent.grad_pair_dependent_le`
- `YangBounds.Slope.Brent.koszul_squares`
- `YangBounds.Slope.Brent.mem_sqQuad`
- `YangBounds.Slope.Brent.nuL_add_sigL_le`
- `YangBounds.Slope.Brent.nu_eq_nuL`
- `YangBounds.Slope.Brent.pencil_rank_generic`
- `YangBounds.Slope.Brent.pencil_rank_lsc`
- `YangBounds.Slope.Brent.quadDir_add_smul_left`
- `YangBounds.Slope.Brent.quadDir_add_smul_right`
- `YangBounds.Slope.Brent.quadP_single`
- `YangBounds.Slope.Brent.quad_gradient_two`
- `YangBounds.Slope.Brent.rE_le_EE`
- `YangBounds.Slope.Brent.rE_le_aU_add_nuL`
- `YangBounds.Slope.Brent.rank_contra_of_u_zero`
- `YangBounds.Slope.Brent.sqQuad`
- `YangBounds.Slope.Brent.sq_coeff_of_quadDir`
- `YangBounds.Slope.Brent.sq_of_comm_zero`
- `YangBounds.Slope.Brent.square_plane`
- `YangBounds.Slope.Brent.uOnHE_pencil`
- `YangBounds.Slope.Brent.uOnH_liftH_comm`
- `YangBounds.Slope.Brent.uOnH_lin`
- `YangBounds.Slope.Brent.uY_pencil`

#### `lean/YangBounds/SlopeSixteenCharTwoClose.lean` (49)

- `YangBounds.Slope.Brent.DE`
- `YangBounds.Slope.Brent.DE_le_DH`
- `YangBounds.Slope.Brent.DH`
- `YangBounds.Slope.Brent.DH_le_DE_add_one`
- `YangBounds.Slope.Brent.HP2_le_diag`
- `YangBounds.Slope.Brent.HP2_le_diag_add_three`
- `YangBounds.Slope.Brent.V0_le_midSet`
- `YangBounds.Slope.Brent.Yline_square_plane_in_E`
- `YangBounds.Slope.Brent.c16_Yline_errors_not_both_zero`
- `YangBounds.Slope.Brent.c16_Yline_lift`
- `YangBounds.Slope.Brent.c16_Yline_square_plane`
- `YangBounds.Slope.Brent.c16_w0_R0_false_of_WP1`
- `YangBounds.Slope.Brent.c16_w0_R1_DE_eq_DH`
- `YangBounds.Slope.Brent.cong_point`
- `YangBounds.Slope.Brent.cube`
- `YangBounds.Slope.Brent.cubeEquiv`
- `YangBounds.Slope.Brent.diagEval`
- `YangBounds.Slope.Brent.diagEval_apply`
- `YangBounds.Slope.Brent.diagPart`
- `YangBounds.Slope.Brent.diag_mem0`
- `YangBounds.Slope.Brent.diag_mem1`
- `YangBounds.Slope.Brent.diag_mem2`
- `YangBounds.Slope.Brent.ev3`
- `YangBounds.Slope.Brent.ev3_apply`
- `YangBounds.Slope.Brent.finrank_DH_add_HP2_le`
- `YangBounds.Slope.Brent.finrank_cube`
- `YangBounds.Slope.Brent.inner_mul_mem_H`
- `YangBounds.Slope.Brent.lift_square_Om`
- `YangBounds.Slope.Brent.mem_DE`
- `YangBounds.Slope.Brent.mem_cube`
- `YangBounds.Slope.Brent.midSet`
- `YangBounds.Slope.Brent.offdiag_zero`
- `YangBounds.Slope.Brent.piN_of_psi_zero`
- `YangBounds.Slope.Brent.psi_lift`
- `YangBounds.Slope.Brent.rowErr`
- `YangBounds.Slope.Brent.rowErrL`
- `YangBounds.Slope.Brent.rowErr_mem_EE`
- `YangBounds.Slope.Brent.six_E_le`
- `YangBounds.Slope.Brent.subP1_le_map_cube`
- `YangBounds.Slope.Brent.syz_bound`
- `YangBounds.Slope.Brent.syz_mem_midSet`
- `YangBounds.Slope.Brent.theta_grad_ker`
- `YangBounds.Slope.Brent.triJ`
- `YangBounds.Slope.Brent.triJL`
- `YangBounds.Slope.Brent.triJ_mem`
- `YangBounds.Slope.Brent.triangle_witness`
- `YangBounds.Slope.Brent.two_le_syz`
- `YangBounds.Slope.Brent.w_of_u_zero`
- `YangBounds.Slope.Brent.witness_kernel_diag`

#### `lean/YangBounds/SlopeSixteenCharTwoWzero.lean` (15)

- `YangBounds.Slope.Brent.H_le_WP1_of_w0`
- `YangBounds.Slope.Brent.SyzW`
- `YangBounds.Slope.Brent.c16_B3_char_two_R0_false`
- `YangBounds.Slope.Brent.c16_w0_R0_false`
- `YangBounds.Slope.Brent.c16_w0_R1_DE_eq_DH'`
- `YangBounds.Slope.Brent.det_cubic`
- `YangBounds.Slope.Brent.false_of_syz_of_Isp_zero`
- `YangBounds.Slope.Brent.no_syz_section`
- `YangBounds.Slope.Brent.solve_smul`
- `YangBounds.Slope.Brent.syz_ext`
- `YangBounds.Slope.Brent.syz_mem`
- `YangBounds.Slope.Brent.syz_proj_not_inj`
- `YangBounds.Slope.Brent.syz_rel`
- `YangBounds.Slope.Brent.toP10_add'`
- `YangBounds.Slope.Brent.toP10_sub'`

#### `lean/YangBounds/SlopeSixteenCharTwoWzeroR1.lean` (58)

- `YangBounds.Slope.Brent.bF`
- `YangBounds.Slope.Brent.bF_cancel`
- `YangBounds.Slope.Brent.bF_mul_mem`
- `YangBounds.Slope.Brent.back_of_new`
- `YangBounds.Slope.Brent.bad_lines`
- `YangBounds.Slope.Brent.c16_B3_char_two_false`
- `YangBounds.Slope.Brent.c16_B3_char_two_false_of_alg`
- `YangBounds.Slope.Brent.c16_B_ne_three_any`
- `YangBounds.Slope.Brent.c16_w0_R1_false`
- `YangBounds.Slope.Brent.c16_w0_no_small_DE`
- `YangBounds.Slope.Brent.col_inv_ne_zero`
- `YangBounds.Slope.Brent.comp_eq_pair`
- `YangBounds.Slope.Brent.dep_of_finrank_le_one`
- `YangBounds.Slope.Brent.diag_of_new`
- `YangBounds.Slope.Brent.ev_eq_bF`
- `YangBounds.Slope.Brent.evb_kernel`
- `YangBounds.Slope.Brent.exists_coordW`
- `YangBounds.Slope.Brent.exists_det_ne`
- `YangBounds.Slope.Brent.finrank_syzCube`
- `YangBounds.Slope.Brent.finrank_syzW_two`
- `YangBounds.Slope.Brent.frob_inv`
- `YangBounds.Slope.Brent.good_plane`
- `YangBounds.Slope.Brent.hComp`
- `YangBounds.Slope.Brent.hComp_mem`
- `YangBounds.Slope.Brent.hComp_sum_sq`
- `YangBounds.Slope.Brent.hTerm`
- `YangBounds.Slope.Brent.inv_mul_entry`
- `YangBounds.Slope.Brent.kappa_pair`
- `YangBounds.Slope.Brent.ker_pairR_le_one`
- `YangBounds.Slope.Brent.mem_syzCube`
- `YangBounds.Slope.Brent.mul_inv_entry`
- `YangBounds.Slope.Brent.new_mem_E`
- `YangBounds.Slope.Brent.pairL`
- `YangBounds.Slope.Brent.pairL_apply`
- `YangBounds.Slope.Brent.pairR`
- `YangBounds.Slope.Brent.pairR_apply`
- `YangBounds.Slope.Brent.pairV`
- `YangBounds.Slope.Brent.pairV_lin`
- `YangBounds.Slope.Brent.pairV_mem`
- `YangBounds.Slope.Brent.pairV_neg`
- `YangBounds.Slope.Brent.pairV_single`
- `YangBounds.Slope.Brent.pairV_zero`
- `YangBounds.Slope.Brent.singular_pencil_false`
- `YangBounds.Slope.Brent.smul_of_finrank_le_one`
- `YangBounds.Slope.Brent.sumD`
- `YangBounds.Slope.Brent.sumD_apply`
- `YangBounds.Slope.Brent.sum_R_bF`
- `YangBounds.Slope.Brent.syzCube`
- `YangBounds.Slope.Brent.syzW_basis`
- `YangBounds.Slope.Brent.syz_ev_zero`
- `YangBounds.Slope.Brent.syz_pair_zero`
- `YangBounds.Slope.Brent.syz_two_false`
- `YangBounds.Slope.Brent.third_mem_of_det`
- `YangBounds.Slope.Brent.zMat`
- `YangBounds.Slope.Brent.zMat_add_smul`
- `YangBounds.Slope.Brent.zMat_mulVec`
- `YangBounds.lower_bound_yang_plus_one_sixteen_any`
- `YangBounds.yang_plus_one_sixteen_algorithm_length_any`

#### `lean/YangBounds/SlopeSixteenCharTwoYline.lean` (16)

- `YangBounds.Slope.Brent.Lsp`
- `YangBounds.Slope.Brent.Lsp_split`
- `YangBounds.Slope.Brent.Lsp_split_parts`
- `YangBounds.Slope.Brent.Usp_le_Lsp`
- `YangBounds.Slope.Brent.c16_B3_char_two_w_zero`
- `YangBounds.Slope.Brent.c16_B3_w1_false`
- `YangBounds.Slope.Brent.c16_Yline_false`
- `YangBounds.Slope.Brent.cLam_zero_off_Om`
- `YangBounds.Slope.Brent.dirW_mem_Kprime`
- `YangBounds.Slope.Brent.f_zero_of_sq_mem`
- `YangBounds.Slope.Brent.finrank_Lsp_le`
- `YangBounds.Slope.Brent.pair_rel`
- `YangBounds.Slope.Brent.psi_quad_rank`
- `YangBounds.Slope.Brent.psi_zero_off_Om`
- `YangBounds.Slope.Brent.rank_contra_of_Om_zero`
- `YangBounds.Slope.Brent.uOnH_mem_Lsp`

#### `lean/YangBounds/SlopeTwentyOne.lean` (41)

- `YangBounds.Slope.Brent.Lam`
- `YangBounds.Slope.Brent.T_prod_le_Lam`
- `YangBounds.Slope.Brent.Xsp`
- `YangBounds.Slope.Brent.cLam_direction`
- `YangBounds.Slope.Brent.cLam_mul_onSet_Om`
- `YangBounds.Slope.Brent.cSqT`
- `YangBounds.Slope.Brent.cSqT_injective`
- `YangBounds.Slope.Brent.c_comb_Kprime`
- `YangBounds.Slope.Brent.c_mul_eq_zero`
- `YangBounds.Slope.Brent.c_sq_mem`
- `YangBounds.Slope.Brent.exclude_twenty_one_moving`
- `YangBounds.Slope.Brent.finrank_Lam_le`
- `YangBounds.Slope.Brent.finrank_S_inf_U_le`
- `YangBounds.Slope.Brent.finrank_T_sup_liftT`
- `YangBounds.Slope.Brent.finrank_range_tPair`
- `YangBounds.Slope.Brent.frobenius_linearIndependent`
- `YangBounds.Slope.Brent.hPair`
- `YangBounds.Slope.Brent.hPair_apply`
- `YangBounds.Slope.Brent.lVec_direction`
- `YangBounds.Slope.Brent.liftT`
- `YangBounds.Slope.Brent.liftT_eq`
- `YangBounds.Slope.Brent.lift_consequences`
- `YangBounds.Slope.Brent.lift_mem_Lam`
- `YangBounds.Slope.Brent.nu_add_sigma_le`
- `YangBounds.Slope.Brent.onSet_Om_cLam_mul`
- `YangBounds.Slope.Brent.onSet_Om_of_Y_zero`
- `YangBounds.Slope.Brent.onSet_mul_left'`
- `YangBounds.Slope.Brent.psi_V0_zero`
- `YangBounds.Slope.Brent.psi_liftH_eq`
- `YangBounds.Slope.Brent.psi_lift_T`
- `YangBounds.Slope.Brent.s_le_t_of_bE_eq`
- `YangBounds.Slope.Brent.second_lift`
- `YangBounds.Slope.Brent.six_independent`
- `YangBounds.Slope.Brent.tPair_range_le_psi`
- `YangBounds.Slope.Brent.twenty_one_profile`
- `YangBounds.Slope.Brent.uOnH_mem_Kprime`
- `YangBounds.Slope.Brent.uOnH_mem_Usp`
- `YangBounds.Slope.Brent.w_at_lift`
- `YangBounds.exclude_short_scaled_twenty_one`
- `YangBounds.lower_bound_yang_plus_one_seventeen_all`
- `YangBounds.yang_plus_one_seventeen_all_algorithm_length`

#### `lean/YangBounds/YangN3.lean` (5)

- `YangBounds.YangN3.sn1_of_stronglyNormalized`
- `YangBounds.YangN3.sn2_family_eq`
- `YangBounds.YangN3.sn2_of_stronglyNormalized`
- `YangBounds.YangN3.yang_n3_infinite`
- `YangBounds.YangN3.yang_theorem_one_proof`

#### `lean/YangBounds/YangN3Teil1.lean` (14)

- `YangBounds.BilinearAlgorithm.baseChange`
- `YangBounds.BilinearAlgorithm.baseChange_alpha_map`
- `YangBounds.BilinearAlgorithm.baseChange_beta_map`
- `YangBounds.BilinearAlgorithm.coeff_equation`
- `YangBounds.algorithm_bound_of_infinite`
- `YangBounds.exists_infinite_extension`
- `YangBounds.extendForm`
- `YangBounds.extendForm_apply`
- `YangBounds.extendForm_map`
- `YangBounds.infinite_ratFunc`
- `YangBounds.le_tensorRank_of_infinite`
- `YangBounds.unitMatrix_mul_unitMatrix_apply`
- `YangBounds.yang_theorem_one_algorithm_of_infinite`
- `YangBounds.yang_theorem_one_of_infinite`

#### `lean/YangBounds/YangN3Teil2.lean` (48)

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
- `YangBounds.YangN3Teil2.exists_stronglyNormalized`
- `YangBounds.YangN3Teil2.exists_suppPoly`
- `YangBounds.YangN3Teil2.exists_vecMul_ne_zero`
- `YangBounds.YangN3Teil2.lemmaA`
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

#### `lean/YangBounds/YangN3Teil3.lean` (63)

- `YangBounds.YangN3Teil3.Fq`
- `YangBounds.YangN3Teil3.G1_bvec_injective`
- `YangBounds.YangN3Teil3.G2_W_surjective`
- `YangBounds.YangN3Teil3.G3_finrank_ker_W`
- `YangBounds.YangN3Teil3.G4_f0_injective`
- `YangBounds.YangN3Teil3.H`
- `YangBounds.YangN3Teil3.J`
- `YangBounds.YangN3Teil3.J_le_ker`
- `YangBounds.YangN3Teil3.Kbar`
- `YangBounds.YangN3Teil3.L`
- `YangBounds.YangN3Teil3.N`
- `YangBounds.YangN3Teil3.P1`
- `YangBounds.YangN3Teil3.P2`
- `YangBounds.YangN3Teil3.P3`
- `YangBounds.YangN3Teil3.SN1`
- `YangBounds.YangN3Teil3.SN2`
- `YangBounds.YangN3Teil3.Ssub`
- `YangBounds.YangN3Teil3.W`
- `YangBounds.YangN3Teil3.W_mul`
- `YangBounds.YangN3Teil3.avec`
- `YangBounds.YangN3Teil3.bvec`
- `YangBounds.YangN3Teil3.cancel_left`
- `YangBounds.YangN3Teil3.e22`
- `YangBounds.YangN3Teil3.e32`
- `YangBounds.YangN3Teil3.emb`
- `YangBounds.YangN3Teil3.emb_injective`
- `YangBounds.YangN3Teil3.f`
- `YangBounds.YangN3Teil3.f_apply`
- `YangBounds.YangN3Teil3.finrank_J`
- `YangBounds.YangN3Teil3.finrank_Kbar`
- `YangBounds.YangN3Teil3.finrank_map_add_finrank_inf_ker`
- `YangBounds.YangN3Teil3.finrank_map_mkQ_add`
- `YangBounds.YangN3Teil3.finrank_prod_submodule`
- `YangBounds.YangN3Teil3.finrank_range_prod_le`
- `YangBounds.YangN3Teil3.flag`
- `YangBounds.YangN3Teil3.g`
- `YangBounds.YangN3Teil3.g_emb`
- `YangBounds.YangN3Teil3.ineq_G`
- `YangBounds.YangN3Teil3.lemma_B`
- `YangBounds.YangN3Teil3.lemma_C_f`
- `YangBounds.YangN3Teil3.lemma_C_g`
- `YangBounds.YangN3Teil3.lemma_F`
- `YangBounds.YangN3Teil3.lemma_H`
- `YangBounds.YangN3Teil3.lemma_I`
- `YangBounds.YangN3Teil3.lmul`
- `YangBounds.YangN3Teil3.lmul_emb`
- `YangBounds.YangN3Teil3.mem_N_iff`
- `YangBounds.YangN3Teil3.prodMap`
- `YangBounds.YangN3Teil3.prodMap_apply`
- `YangBounds.YangN3Teil3.prodSubmoduleEquiv`
- `YangBounds.YangN3Teil3.range_le_Kbar`
- `YangBounds.YangN3Teil3.rank_L_le_q`
- `YangBounds.YangN3Teil3.yang_n3_of_stronglyNormalized`
- `YangBounds.YangN3Teil3.Φ`
- `YangBounds.YangN3Teil3.Φ₂`
- `YangBounds.YangN3Teil3.Φ₃`
- `YangBounds.YangN3Teil3.γ`
- `YangBounds.YangN3Teil3.γ_apply`
- `YangBounds.YangN3Teil3.π`
- `YangBounds.YangN3Teil3.π_eq_zero_iff`
- `YangBounds.YangN3Teil3.φ`
- `YangBounds.YangN3Teil3.φ0_injective`
- `YangBounds.YangN3Teil3.φ_apply`

#### `lean/YangBounds/YangPlusOneAnyChar.lean` (4)

- `YangBounds.lower_bound_yang_plus_one_four_mod_five`
- `YangBounds.exclude_yang_short_scaled_any`
- `YangBounds.no_short_profile_any`
- `YangBounds.yang_plus_one_algorithm_length_any`

## Endsatz 2: `MatMulRank.rank_three_two_slope_1647_340`

Steigung 1647/340: `1647 * m ≤ 340 * tensorRank K 3 2 m`, über `YangBounds.lower_bound_slope_1647_340` in `lean/YangBounds/SlopePairSpace.lean`.

### Dateien

| Datei | benutzt | nicht benutzt | Deklarationen | Hilfskonstanten benutzt / alle |
|---|---:|---:|---:|---:|
| `lean/MatMulRank/Definitions.lean` | 7 | 0 | 7 | 0 / 13 |
| `lean/MatMulRank/Solution.lean` | 4 | 2 | 6 | 0 / 0 |
| `lean/MatMulRank/SolutionBundle.lean` | 1 | 1 | 2 | 0 / 0 |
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
| `lean/YangBounds/R328D.lean` | 6 | 6 | 12 | 3 / 5 |
| `lean/YangBounds/R328Defs.lean` | 9 | 1 | 10 | 8 / 8 |
| `lean/YangBounds/S4BedingterAusschluss.lean` | 17 | 25 | 42 | 5 / 20 |
| `lean/YangBounds/S8KppAnwendung.lean` | 7 | 1 | 8 | 2 / 4 |
| `lean/YangBounds/S8KppDimBound.lean` | 12 | 1 | 13 | 8 / 8 |
| `lean/YangBounds/SlopeBrentFixed.lean` | 42 | 4 | 46 | 14 / 21 |
| `lean/YangBounds/SlopeBrentMoving.lean` | 22 | 28 | 50 | 6 / 31 |
| `lean/YangBounds/SlopeDimensions.lean` | 11 | 3 | 14 | 7 / 21 |
| `lean/YangBounds/SlopeErrorSpace.lean` | 8 | 16 | 24 | 4 / 19 |
| `lean/YangBounds/SlopeFiberK52.lean` | 1 | 33 | 34 | 1 / 34 |
| `lean/YangBounds/SlopeFrame.lean` | 24 | 1 | 25 | 3 / 27 |
| `lean/YangBounds/SlopeHasse.lean` | 45 | 17 | 62 | 11 / 33 |
| `lean/YangBounds/SlopeKappa.lean` | 9 | 12 | 21 | 13 / 25 |
| `lean/YangBounds/SlopeMovingRelations1.lean` | 1 | 43 | 44 | 1 / 27 |
| `lean/YangBounds/SlopeOmega.lean` | 13 | 17 | 30 | 6 / 25 |
| `lean/YangBounds/SlopePairSpace.lean` | 51 | 8 | 59 | 30 / 42 |
| `lean/YangBounds/SlopePolynomial.lean` | 9 | 7 | 16 | 4 / 21 |
| `lean/YangBounds/SlopeQuadratic.lean` | 28 | 48 | 76 | 9 / 43 |
| `lean/YangBounds/SlopeRestProfiles.lean` | 21 | 27 | 48 | 9 / 489 |
| `lean/YangBounds/SlopeTwentyOne.lean` | 12 | 35 | 47 | 4 / 159 |
| `lean/YangBounds/YangN3.lean` | 2 | 3 | 5 | 0 / 2 |
| `lean/YangBounds/YangN3Teil1.lean` | 9 | 8 | 17 | 2 / 3 |
| `lean/YangBounds/YangN3Teil2.lean` | 46 | 6 | 52 | 14 / 25 |
| `lean/YangBounds/YangN3Teil3.lean` | 12 | 59 | 71 | 6 / 74 |

### Nicht erreichte Projektdateien (67)

`lean/MatMulRank/SolutionFamily.lean`, `lean/MatMulRank/SolutionFamily3.lean`, `lean/MatMulRank/YangPlusOneBundle.lean`, `lean/YangBounds/Bruecke444.lean`, `lean/YangBounds/CeilBound.lean`, `lean/YangBounds/Endsatz444.lean`, `lean/YangBounds/Fam3Endsatz.lean`, `lean/YangBounds/Fam3Frame.lean`, `lean/YangBounds/Fam3K2.lean`, `lean/YangBounds/Fam3Kern.lean`, `lean/YangBounds/Fam3Kpp.lean`, `lean/YangBounds/Fam3Restfall.lean`, `lean/YangBounds/Fam3SatzK.lean`, `lean/YangBounds/Fam3Spaces.lean`, `lean/YangBounds/FamEndsatz.lean`, `lean/YangBounds/FamG4.lean`, `lean/YangBounds/FamGM.lean`, `lean/YangBounds/FamKern.lean`, `lean/YangBounds/FamLocal.lean`, `lean/YangBounds/FamOperators.lean`, `lean/YangBounds/FamRestfall.lean`, `lean/YangBounds/FamSatzG.lean`, `lean/YangBounds/Gleich444.lean`, `lean/YangBounds/K327CaseE2SatzR.lean`, `lean/YangBounds/K327CaseE2Shape.lean`, `lean/YangBounds/K327CaseE3SatzR.lean`, `lean/YangBounds/K327CaseE3Shape.lean`, `lean/YangBounds/K327Closing.lean`, `lean/YangBounds/K327Fibers.lean`, `lean/YangBounds/K327Frame.lean`, `lean/YangBounds/K327Koszul.lean`, `lean/YangBounds/K327Local.lean`, `lean/YangBounds/K327Operators.lean`, `lean/YangBounds/K327Restfall.lean`, `lean/YangBounds/K327SatzGM.lean`, `lean/YangBounds/K327VectorW.lean`, `lean/YangBounds/Lemma13Prime.lean`, `lean/YangBounds/LemmaK444.lean`, `lean/YangBounds/LemmaP444.lean`, `lean/YangBounds/LemmaZ444.lean`, `lean/YangBounds/R328Fasern.lean`, `lean/YangBounds/SatzA444.lean`, `lean/YangBounds/SatzB444.lean`, `lean/YangBounds/SatzB444Final.lean`, `lean/YangBounds/SatzB444Poly.lean`, `lean/YangBounds/SatzC444Generisch.lean`, `lean/YangBounds/SatzC444Kern.lean`, `lean/YangBounds/SatzE444.lean`, `lean/YangBounds/SatzE444Buendel.lean`, `lean/YangBounds/SatzF444.lean`, `lean/YangBounds/SlopeFifteen.lean`, `lean/YangBounds/SlopeGrowth.lean`, `lean/YangBounds/SlopeGrowthTwo.lean`, `lean/YangBounds/SlopeQuadraticBound.lean`, `lean/YangBounds/SlopeSixteen.lean`, `lean/YangBounds/SlopeSixteenCharTwo.lean`, `lean/YangBounds/SlopeSixteenCharTwoClose.lean`, `lean/YangBounds/SlopeSixteenCharTwoWzero.lean`, `lean/YangBounds/SlopeSixteenCharTwoWzeroR1.lean`, `lean/YangBounds/SlopeSixteenCharTwoYline.lean`, `lean/YangBounds/Statements.lean`, `lean/YangBounds/Transponiert444.lean`, `lean/YangBounds/Upper3x2x6.lean`, `lean/YangBounds/Upper4x2x4.lean`, `lean/YangBounds/YangN4Haupt.lean`, `lean/YangBounds/YangN4Lemma13.lean`, `lean/YangBounds/YangPlusOneAnyChar.lean`

### Benutzte Deklarationen, nach Dateien

#### `lean/MatMulRank/Definitions.lean` (7)

- `MatMulRank.BilinearAlgorithm`
- `MatMulRank.BilinearAlgorithm.alpha`
- `MatMulRank.BilinearAlgorithm.beta`
- `MatMulRank.BilinearAlgorithm.coeff`
- `MatMulRank.BilinearAlgorithm.correct`
- `MatMulRank.BilinearAlgorithm.mk`
- `MatMulRank.tensorRank`

#### `lean/MatMulRank/Solution.lean` (4)

- `MatMulRank.BilinearAlgorithm.ofYangBounds`
- `MatMulRank.BilinearAlgorithm.toYangBounds`
- `MatMulRank.tensorRank_eq_yangBounds`
- `MatMulRank.tensorRank_set_nonempty`

#### `lean/MatMulRank/SolutionBundle.lean` (1)

- `MatMulRank.rank_three_two_slope_1647_340`

#### `lean/YangBounds/Basic.lean` (13)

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

#### `lean/YangBounds/Fam3J30.lean` (1)

- `YangBounds.Fam3.j30_finrank_cube`

#### `lean/YangBounds/Fam3K1.lean` (2)

- `YangBounds.Fam3.k1`
- `YangBounds.Fam3.k1_theta_identity`

#### `lean/YangBounds/Fam3K3.lean` (6)

- `YangBounds.Fam3.jL`
- `YangBounds.Fam3.jL_apply`
- `YangBounds.Fam3.jL_injective`
- `YangBounds.Fam3.piJ`
- `YangBounds.Fam3.piJ_eq`
- `YangBounds.Fam3.range_jL`

#### `lean/YangBounds/FamBasics.lean` (2)

- `YangBounds.Fam.basics_aVec_zero`
- `YangBounds.Fam.scaled_basics_gen`

#### `lean/YangBounds/FamBrent.lean` (3)

- `YangBounds.Fam.brent_groups_gen`
- `YangBounds.Fam.decomp_gen`
- `YangBounds.Fam.famBrent_qVec_linearIndependent`

#### `lean/YangBounds/FamDefs.lean` (7)

- `YangBounds.Fam.V0`
- `YangBounds.Fam.cube`
- `YangBounds.Fam.delta`
- `YangBounds.Fam.delta_apply`
- `YangBounds.Fam.mem_cube`
- `YangBounds.Fam.omega12`
- `YangBounds.Fam.subP1`

#### `lean/YangBounds/FamDelta.lean` (1)

- `YangBounds.Fam.delta_props`

#### `lean/YangBounds/FamFrame.lean` (1)

- `YangBounds.Fam.frame_gen`

#### `lean/YangBounds/FamV0.lean` (4)

- `YangBounds.Fam.famV0_V0_le_f0N`
- `YangBounds.Fam.famV0_f0N_le_J`
- `YangBounds.Fam.famV0_finrank_ker_le`
- `YangBounds.Fam.famV0_mem_V0`

#### `lean/YangBounds/K327APoints.lean` (8)

- `YangBounds.K327.apoint_change`
- `YangBounds.K327.apoints_change_unit`
- `YangBounds.K327.apoints_coeffMat_change`
- `YangBounds.K327.apoints_form_outer`
- `YangBounds.K327.apoints_li_vecMul`
- `YangBounds.K327.apoints_point_iff`
- `YangBounds.K327.apoints_ratio_iff`
- `YangBounds.K327.apoints_scale_alpha_apply`

#### `lean/YangBounds/K327Basics.lean` (3)

- `YangBounds.K327.emb_eq_sum`
- `YangBounds.K327.rank_eq_one_of_col`
- `YangBounds.K327.rank_eq_two_of_col`

#### `lean/YangBounds/K327Brent.lean` (2)

- `YangBounds.K327.brent_W_bp`
- `YangBounds.K327.brent_mem_Kprime`

#### `lean/YangBounds/K327Decomp.lean` (10)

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

#### `lean/YangBounds/K327Defs.lean` (23)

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

#### `lean/YangBounds/K327LemmaA.lean` (1)

- `YangBounds.K327.lemmaA_with_factor`

#### `lean/YangBounds/K327PairForms.lean` (12)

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

#### `lean/YangBounds/K327SatzG.lean` (2)

- `YangBounds.K327.satzG_mem_Om`
- `YangBounds.K327.satzG_mem_Yset`

#### `lean/YangBounds/K327Scale.lean` (7)

- `YangBounds.K327.scale_coeffMat_smul`
- `YangBounds.K327.scale_diagInv`
- `YangBounds.K327.scale_diagInv_apply`
- `YangBounds.K327.scale_diagInv_ker`
- `YangBounds.K327.scale_f_apply`
- `YangBounds.K327.scale_props`
- `YangBounds.K327.scale_vec3`

#### `lean/YangBounds/K327Spaces.lean` (0)

#### `lean/YangBounds/R328D.lean` (6)

- `YangBounds.R328.Fl_fst`
- `YangBounds.R328.Fl_snd`
- `YangBounds.R328.Gmap_apply`
- `YangBounds.R328.f0N_mul_mem_J`
- `YangBounds.R328.lVec_mul_b0_add_cLam`
- `YangBounds.R328.piNl_apply`

#### `lean/YangBounds/R328Defs.lean` (9)

- `YangBounds.R328.Dsp`
- `YangBounds.R328.Fl`
- `YangBounds.R328.Gmap`
- `YangBounds.R328.Usp`
- `YangBounds.R328.cLam`
- `YangBounds.R328.lVec`
- `YangBounds.R328.lVec_mul_mem_J`
- `YangBounds.R328.piN`
- `YangBounds.R328.piNl`

#### `lean/YangBounds/S4BedingterAusschluss.lean` (17)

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

#### `lean/YangBounds/S8KppAnwendung.lean` (7)

- `YangBounds.S8.f0N`
- `YangBounds.S8.finrank_Jspace`
- `YangBounds.S8.hyp_J_le_Kprime`
- `YangBounds.S8.hyp_map_mul_le_Kprime`
- `YangBounds.S8.kpp_dim_bound_alg`
- `YangBounds.S8.kpp_dim_bound_alg_raw`
- `YangBounds.S8.qVec_linearIndependent`

#### `lean/YangBounds/S8KppDimBound.lean` (12)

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

#### `lean/YangBounds/SlopeBrentFixed.lean` (42)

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

#### `lean/YangBounds/SlopeBrentMoving.lean` (22)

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

#### `lean/YangBounds/SlopeDimensions.lean` (11)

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

#### `lean/YangBounds/SlopeErrorSpace.lean` (8)

- `YangBounds.Slope.P`
- `YangBounds.Slope.d`
- `YangBounds.Slope.direction`
- `YangBounds.Slope.g`
- `YangBounds.Slope.image`
- `YangBounds.Slope.projectedMul`
- `YangBounds.Slope.syzygy_dimension`
- `YangBounds.Slope.syzygy_span_le`

#### `lean/YangBounds/SlopeFiberK52.lean` (1)

- `YangBounds.Slope.Brent.c_comb_injective`

#### `lean/YangBounds/SlopeFrame.lean` (24)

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

#### `lean/YangBounds/SlopeHasse.lean` (45)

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

#### `lean/YangBounds/SlopeKappa.lean` (9)

- `YangBounds.Slope.Brent.CT`
- `YangBounds.Slope.Brent.T_zero_of_lift`
- `YangBounds.Slope.Brent.bE_add_rE_le_nu`
- `YangBounds.Slope.Brent.finrank_CT`
- `YangBounds.Slope.Brent.finrank_le_inf_ker_add`
- `YangBounds.Slope.Brent.kappa`
- `YangBounds.Slope.Brent.kappa_add_two_T_le`
- `YangBounds.Slope.Brent.liftW`
- `YangBounds.Slope.Brent.s_le_R43`

#### `lean/YangBounds/SlopeMovingRelations1.lean` (1)

- `YangBounds.Slope.dot`

#### `lean/YangBounds/SlopeOmega.lean` (13)

- `YangBounds.Slope.Brent.b0_image_Usp_le`
- `YangBounds.Slope.Brent.directional_second_mem`
- `YangBounds.Slope.Brent.finrank_pair_eq'`
- `YangBounds.Slope.Brent.lVec_mul_mem_f0N`
- `YangBounds.Slope.Brent.omega_le_c_image`
- `YangBounds.Slope.Brent.omega_projection_bound`
- `YangBounds.Slope.Brent.omega_projection_bound_of_dir`
- `YangBounds.Slope.Brent.projected_c_mul_ap`
- `YangBounds.Slope.Brent.projected_c_top_bound`
- `YangBounds.Slope.Brent.projected_error_budget'`
- `YangBounds.Slope.Brent.projected_l_dim'`
- `YangBounds.Slope.Brent.Z_le_Kpp'`
- `YangBounds.Slope.Brent.finrank_Kprime_sup_Z'`

#### `lean/YangBounds/SlopePairSpace.lean` (51)

- `YangBounds.Slope.Brent.DS`
- `YangBounds.Slope.Brent.DS_inf_ker_eq`
- `YangBounds.Slope.Brent.Gmap_pair`
- `YangBounds.Slope.Brent.Mcal`
- `YangBounds.Slope.Brent.N0_moving`
- `YangBounds.Slope.Brent.N1_moving`
- `YangBounds.Slope.Brent.USp`
- `YangBounds.Slope.Brent.Xcal`
- `YangBounds.Slope.Brent.aS`
- `YangBounds.Slope.Brent.brentQ_mix`
- `YangBounds.Slope.Brent.brentU_mix`
- `YangBounds.Slope.Brent.brentU_mix_eq`
- `YangBounds.Slope.Brent.c2_mem_Xcal`
- `YangBounds.Slope.Brent.cLam_psi_mem`
- `YangBounds.Slope.Brent.dS`
- `YangBounds.Slope.Brent.dS_le`
- `YangBounds.Slope.Brent.directionalU_mem_S`
- `YangBounds.Slope.Brent.finrank_DS_inf_ker`
- `YangBounds.Slope.Brent.finrank_Mcal_add_aS`
- `YangBounds.Slope.Brent.le_dS`
- `YangBounds.Slope.Brent.lift_mem`
- `YangBounds.Slope.Brent.mem_DS`
- `YangBounds.Slope.Brent.mem_Dsp'`
- `YangBounds.Slope.Brent.mem_H_parts`
- `YangBounds.Slope.Brent.mixSyz`
- `YangBounds.Slope.Brent.mixed_identity`
- `YangBounds.Slope.Brent.mul_mem_KOn`
- `YangBounds.Slope.Brent.onSet_Y_eq_zero_of_KOn`
- `YangBounds.Slope.Brent.pair_mem_DS`
- `YangBounds.Slope.Brent.piA1`
- `YangBounds.Slope.Brent.piA2`
- `YangBounds.Slope.Brent.piNl_eq`
- `YangBounds.Slope.Brent.piSyzygy_mix`
- `YangBounds.Slope.Brent.qOm`
- `YangBounds.Slope.Brent.qOm_le`
- `YangBounds.Slope.Brent.rE_le_aS`
- `YangBounds.Slope.Brent.slope_1647_340_moving`
- `YangBounds.Slope.Brent.uOnH_eq`
- `YangBounds.Slope.Brent.uOnH_mem_S`
- `YangBounds.Slope.Brent.uOnH_mem_USp`
- `YangBounds.Slope.Brent.uS`
- `YangBounds.Slope.Brent.uS_add_nu_le`
- `YangBounds.Slope.Brent.uS_le_uU`
- `YangBounds.Slope.Brent.uU`
- `YangBounds.Slope.Brent.uU_add_nu_le`
- `YangBounds.Slope.Brent.uU_le`
- `YangBounds.Slope.Brent.wOnH`
- `YangBounds.Slope.Brent.wOnH_eq`
- `YangBounds.Slope.Brent.weighted_N2`
- `YangBounds.lower_bound_slope_1647_340`
- `YangBounds.slope_1647_340_algorithm_length`

#### `lean/YangBounds/SlopePolynomial.lean` (9)

- `YangBounds.Slope.exists_parameter_derivation`
- `YangBounds.Slope.parameterDerivation`
- `YangBounds.Slope.quotientDerivative`
- `YangBounds.Slope.quotientDerivative_scale`
- `YangBounds.Slope.ratFuncDerivative`
- `YangBounds.Slope.ratFuncDerivative_add`
- `YangBounds.Slope.ratFuncDerivative_algebraMap`
- `YangBounds.Slope.ratFuncDerivative_div`
- `YangBounds.Slope.ratFuncDerivative_mul`

#### `lean/YangBounds/SlopeQuadratic.lean` (28)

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

#### `lean/YangBounds/SlopeRestProfiles.lean` (21)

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

#### `lean/YangBounds/SlopeTwentyOne.lean` (12)

- `YangBounds.Slope.Brent.Xsp`
- `YangBounds.Slope.Brent.cLam_direction`
- `YangBounds.Slope.Brent.cLam_mul_onSet_Om`
- `YangBounds.Slope.Brent.c_comb_Kprime`
- `YangBounds.Slope.Brent.finrank_range_tPair`
- `YangBounds.Slope.Brent.lVec_direction`
- `YangBounds.Slope.Brent.nu_add_sigma_le`
- `YangBounds.Slope.Brent.onSet_Om_cLam_mul`
- `YangBounds.Slope.Brent.onSet_Om_of_Y_zero`
- `YangBounds.Slope.Brent.onSet_mul_left'`
- `YangBounds.Slope.Brent.psi_liftH_eq`
- `YangBounds.Slope.Brent.uOnH_mem_Kprime`

#### `lean/YangBounds/YangN3.lean` (2)

- `YangBounds.YangN3.sn2_family_eq`
- `YangBounds.YangN3.sn2_of_stronglyNormalized`

#### `lean/YangBounds/YangN3Teil1.lean` (9)

- `YangBounds.BilinearAlgorithm.baseChange`
- `YangBounds.BilinearAlgorithm.baseChange_alpha_map`
- `YangBounds.BilinearAlgorithm.baseChange_beta_map`
- `YangBounds.BilinearAlgorithm.coeff_equation`
- `YangBounds.extendForm`
- `YangBounds.extendForm_apply`
- `YangBounds.extendForm_map`
- `YangBounds.infinite_ratFunc`
- `YangBounds.unitMatrix_mul_unitMatrix_apply`

#### `lean/YangBounds/YangN3Teil2.lean` (46)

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

#### `lean/YangBounds/YangN3Teil3.lean` (12)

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

Wortlaut von `.github/scripts/s14_dependencies.lean` beim geprüften Commit:

```lean
/-
S14-R3-A: dependency list of the two final theorems of stage 14 (protocol 0.16, section 3,
stage 14, "Schlusslauf"). Run from lean/ after `lake build`:

    lake env lean ../.github/scripts/s14_dependencies.lean

The program only reads the environment that Lean builds from the import below. It changes
no Lean file and adds no declaration. It follows `.github/scripts/s13_dependencies.lean`
(stage 13), which stays unchanged; the closure and the counting are the same.

1. Closure. For each final theorem separately, starting from it, the program follows every
   constant that occurs in the type or the value of a constant (definitions, theorems, opaque
   constants; for `Expr.proj` also the structure name), and stops at constants that are not
   declared in a module of `YangBounds` or `MatMulRank` (Lean core, Mathlib). Constants of
   Lean core or Mathlib cannot refer to project constants, so nothing below them is lost.
2. Counting. "Declaration" means a constant of a project module whose name (for private names:
   the user-facing name) is not internal (`Name.isInternal`), that is not an auxiliary
   recursor, `noConfusion`, recursor (`recInfo`) or matcher (`isMatcherCore`), and that has a
   source range in the declaration-range table (`findDeclarationRanges?`). Equation lemmas,
   `_proof_` and similar generated constants are thus not counted; they are counted
   separately as "auxiliary".
3. Output: for each final theorem one block per module (file) it reaches, ordered by module
   name, with the counts and the used declarations; then the number of project modules
   loaded and not reached.
-/
import Lean
import MatMulRank.SolutionBundle

open Lean Meta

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

def startConsts : List Name :=
  [`MatMulRank.rank_three_two_yang_plus_one, `MatMulRank.rank_three_two_slope_1647_340]

def depsOne (startConst : Name) : MetaM Unit := do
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
  let usedMods := ((visited.toList.filterMap (projectModule? env)).eraseDups).toArray.qsort
    (fun a b => a.toString < b.toString)
  let projMods := env.allImportedModuleNames.filter
    (fun m => m.getRoot == `YangBounds || m.getRoot == `MatMulRank)
  IO.println s!"DEPS-START|{startConst}"
  IO.println s!"DEPS-CLOSURE|{startConst}|project constants reached={visited.size}|theorems among them={nThm}"
  let mut totUsed := 0
  let mut totUnused := 0
  for mod in usedMods do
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
    IO.println s!"DEPS-FILE|{startConst}|{moduleFile mod}|used={used.size}|unused={unused}|declarations={used.size + unused}|auxiliary used={auxUsed} of {auxAll}"
    for n in used do
      IO.println s!"DEPS-DECL|{startConst}|{moduleFile mod}|{userName n}"
  let notReached := projMods.filter (fun m => !usedMods.contains m)
  IO.println s!"DEPS-MODULES|{startConst}|project modules loaded={projMods.size}|reached={usedMods.size}|not reached={notReached.size}"
  for m in notReached.qsort (fun a b => a.toString < b.toString) do
    IO.println s!"DEPS-NOT-REACHED|{startConst}|{moduleFile m}"
  IO.println s!"DEPS-TOTAL|{startConst}|used={totUsed}|unused={totUnused}"
  IO.println s!"DEPS-END|{startConst}"

def depsMain : MetaM Unit := do
  for c in startConsts do
    depsOne c
  IO.println "DEPS-ALL-END"

#eval depsMain
```
