# Abhängigkeitsliste des Satzes zu 63/13 (Stufe 15)

Auftrag S15-R3-A (Stufe 15, Runde 3, Schlusslauf), nach `PROTOKOLL.md` Version 0.17, Abschnitt 3, Stufe 15, Absatz „Schlusslauf“. Diese Datei setzt keinen Status und ändert keine Lean-Datei. Für Yang + 1 gilt nach dem Protokoll `lean/prosa/s14_abhaengigkeiten.md` weiter.

## Herkunft

- Satz: `MatMulRank.rank_three_two_slope_63_13` in `lean/MatMulRank/SolutionBundle6313.lean`, Aussage `63 * m ≤ 13 * tensorRank K 3 2 m` für jeden Körper `K` und jedes `m`.
- Erzeugt von Lean: Programm `.github/scripts/s15_dependencies.lean` (SHA-256 `d421a8306bd88bd5a04a2fe7fe3ed18071f8450c47849bc219726465ad9a6698`, Wortlaut unten), ausgeführt mit `lake env lean ../.github/scripts/s15_dependencies.lean` in `lean/` nach `lake build`, Lean `v4.36.0`, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` laut `lean/lake-manifest.json`. Es ist `.github/scripts/s14_dependencies.lean` (unverändert) mit anderem Import und anderem Startsatz; Abschlussbildung und Zählung sind dieselben. Es importiert von den vier Bündelmodulen nur `MatMulRank.SolutionBundle6313`; der Workflow-Schritt bricht ab, wenn es ein anderes oder ein weiteres importiert.
- Lauf: Workflow „Second run (fresh build + lean4checker)“ (`.github/workflows/zweitlauf.yml`), Lauf 48102824498, Job 147606447922, Schritt „Dependency list of the stage 15 final theorem (S15-R3-A)“, geprüfter Commit `dd63426284df14c330ff1ca991fb35e61566fb0b` (Kopf von PR 751). Der Pull Request ändert unter `lean/` nur Prosa; die Lean-Dateien dieses Commits sind die von `stufe15` bei `3b39139` und `f7252d9` (`git diff` unter `lean/` ohne `lean/prosa/` leer).
- Übertragen: Die Zeilen `DEPS-…` stammen aus dem Job-Log. Die Tabellen und Listen unten geben die Zeilen `DEPS-CLOSURE`, `DEPS-FILE`, `DEPS-DECL`, `DEPS-MODULES`, `DEPS-NOT-REACHED` und `DEPS-TOTAL` ohne Änderung der Zahlen und Namen wieder; ein Skript hat beim Übertragen geprüft, dass je Datei die Zahl der Zeilen `DEPS-DECL` gleich `used` ist und die Summen gleich `DEPS-TOTAL`.

## Was gezählt wird

- **Abhängigkeit:** Vom Satz aus folgt das Programm jeder Konstanten, die im Typ oder im Wert (Definitionen, Sätze, opake Konstanten; bei `Expr.proj` auch der Strukturname) einer schon erreichten Konstanten vorkommt. Es hält an Konstanten, die nicht in einem Modul von `YangBounds` oder `MatMulRank` stehen (Lean-Kern, Mathlib); diese können nicht auf Projektkonstanten verweisen.
- **Deklaration:** eine Konstante eines Projektmoduls, deren Name (bei privaten Namen der Benutzername) nicht intern ist, die kein Hilfsrekursor, kein `noConfusion`, kein Rekursor und kein Matcher ist und die eine Quelltextstelle hat (`findDeclarationRanges?`). Erzeugte Konstanten wie Gleichungslemmata oder `_proof_` zählen als **Hilfskonstanten** und stehen getrennt.
- **benutzt** heißt: erreicht; **nicht benutzt**: Deklaration der Datei, die nicht erreicht wird. Dateien, aus denen der Satz keine Konstante erreicht, stehen in der Liste „nicht erreicht“; geladen sind die 120 Projektmodule, die `MatMulRank.SolutionBundle6313` importiert.

## Übersicht

| Satz | Projektkonstanten erreicht | davon Sätze | Dateien erreicht | nicht erreicht | benutzte Deklarationen | nicht benutzte Deklarationen (in erreichten Dateien) |
|---|---:|---:|---:|---:|---:|---:|
| `MatMulRank.rank_three_two_slope_63_13` | 1145 | 902 | 61 | 59 | 794 | 890 |

Die sechs in Stufe 15 portierten Dateien werden alle erreicht: `lean/YangBounds/SlopeSixtyThree.lean` (13 benutzt), `lean/YangBounds/SlopeSixtyThreeCharTwo.lean` (10 benutzt), `lean/YangBounds/SlopeConstantInputs.lean` (73 benutzt), `lean/YangBounds/SlopeQuotientKappa.lean` (32 benutzt), `lean/YangBounds/SlopeQuadraticReturn.lean` (43 benutzt), `lean/YangBounds/SlopeSixtyThreeFinal.lean` (18 benutzt). `lean/MatMulRank/YangPlusOneBundle.lean` wird nicht erreicht.

## Dateien

| Datei | benutzt | nicht benutzt | Deklarationen | Hilfskonstanten benutzt / alle |
|---|---:|---:|---:|---:|
| `lean/MatMulRank/Definitions.lean` | 7 | 0 | 7 | 0 / 13 |
| `lean/MatMulRank/Solution.lean` | 4 | 2 | 6 | 0 / 0 |
| `lean/MatMulRank/SolutionBundle6313.lean` | 1 | 1 | 2 | 0 / 0 |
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
| `lean/YangBounds/K327Operators.lean` | 2 | 6 | 8 | 6 / 14 |
| `lean/YangBounds/K327PairForms.lean` | 12 | 0 | 12 | 0 / 0 |
| `lean/YangBounds/K327SatzG.lean` | 2 | 6 | 8 | 0 / 30 |
| `lean/YangBounds/K327Scale.lean` | 7 | 0 | 7 | 3 / 7 |
| `lean/YangBounds/K327Spaces.lean` | 0 | 15 | 15 | 1 / 10 |
| `lean/YangBounds/R328D.lean` | 7 | 5 | 12 | 3 / 5 |
| `lean/YangBounds/R328Defs.lean` | 9 | 1 | 10 | 8 / 8 |
| `lean/YangBounds/R328Fasern.lean` | 2 | 8 | 10 | 1 / 17 |
| `lean/YangBounds/S4BedingterAusschluss.lean` | 17 | 25 | 42 | 5 / 20 |
| `lean/YangBounds/S8KppAnwendung.lean` | 7 | 1 | 8 | 2 / 4 |
| `lean/YangBounds/S8KppDimBound.lean` | 12 | 1 | 13 | 8 / 8 |
| `lean/YangBounds/SlopeBrentFixed.lean` | 42 | 4 | 46 | 14 / 21 |
| `lean/YangBounds/SlopeBrentMoving.lean` | 22 | 28 | 50 | 6 / 31 |
| `lean/YangBounds/SlopeConstantInputs.lean` | 73 | 15 | 88 | 14 / 55 |
| `lean/YangBounds/SlopeDimensions.lean` | 11 | 3 | 14 | 7 / 21 |
| `lean/YangBounds/SlopeErrorSpace.lean` | 8 | 16 | 24 | 4 / 19 |
| `lean/YangBounds/SlopeFiberK52.lean` | 1 | 33 | 34 | 1 / 34 |
| `lean/YangBounds/SlopeFifteen.lean` | 6 | 88 | 94 | 4 / 430 |
| `lean/YangBounds/SlopeFrame.lean` | 24 | 1 | 25 | 5 / 27 |
| `lean/YangBounds/SlopeGrowth.lean` | 4 | 8 | 12 | 2 / 14 |
| `lean/YangBounds/SlopeHasse.lean` | 45 | 17 | 62 | 11 / 33 |
| `lean/YangBounds/SlopeKappa.lean` | 2 | 19 | 21 | 2 / 25 |
| `lean/YangBounds/SlopeMovingRelations1.lean` | 1 | 43 | 44 | 1 / 27 |
| `lean/YangBounds/SlopeOmega.lean` | 13 | 17 | 30 | 6 / 25 |
| `lean/YangBounds/SlopePairSpace.lean` | 43 | 16 | 59 | 24 / 42 |
| `lean/YangBounds/SlopePolynomial.lean` | 9 | 7 | 16 | 4 / 21 |
| `lean/YangBounds/SlopeQuadratic.lean` | 65 | 11 | 76 | 22 / 43 |
| `lean/YangBounds/SlopeQuadraticBound.lean` | 1 | 2 | 3 | 1 / 6 |
| `lean/YangBounds/SlopeQuadraticReturn.lean` | 43 | 6 | 49 | 23 / 34 |
| `lean/YangBounds/SlopeQuotientKappa.lean` | 32 | 10 | 42 | 15 / 28 |
| `lean/YangBounds/SlopeRestProfiles.lean` | 8 | 40 | 48 | 2 / 489 |
| `lean/YangBounds/SlopeSixteen.lean` | 24 | 150 | 174 | 28 / 238 |
| `lean/YangBounds/SlopeSixteenCharTwo.lean` | 2 | 67 | 69 | 0 / 133 |
| `lean/YangBounds/SlopeSixteenCharTwoClose.lean` | 17 | 41 | 58 | 20 / 87 |
| `lean/YangBounds/SlopeSixtyThree.lean` | 13 | 5 | 18 | 4 / 9 |
| `lean/YangBounds/SlopeSixtyThreeCharTwo.lean` | 10 | 3 | 13 | 8 / 14 |
| `lean/YangBounds/SlopeSixtyThreeFinal.lean` | 18 | 3 | 21 | 14 / 19 |
| `lean/YangBounds/SlopeTwentyOne.lean` | 11 | 36 | 47 | 4 / 159 |
| `lean/YangBounds/YangN3.lean` | 2 | 3 | 5 | 0 / 2 |
| `lean/YangBounds/YangN3Teil1.lean` | 9 | 8 | 17 | 2 / 3 |
| `lean/YangBounds/YangN3Teil2.lean` | 46 | 6 | 52 | 14 / 25 |
| `lean/YangBounds/YangN3Teil3.lean` | 13 | 58 | 71 | 6 / 74 |
| **Summe** | **794** | **890** | **1684** | |

## Nicht erreichte Projektdateien (59)

`lean/MatMulRank/SolutionFamily.lean`, `lean/MatMulRank/SolutionFamily3.lean`, `lean/MatMulRank/YangPlusOneBundle.lean`, `lean/YangBounds/Bruecke444.lean`, `lean/YangBounds/CeilBound.lean`, `lean/YangBounds/Endsatz444.lean`, `lean/YangBounds/Fam3Endsatz.lean`, `lean/YangBounds/Fam3Frame.lean`, `lean/YangBounds/Fam3K2.lean`, `lean/YangBounds/Fam3Kern.lean`, `lean/YangBounds/Fam3Kpp.lean`, `lean/YangBounds/Fam3Restfall.lean`, `lean/YangBounds/Fam3SatzK.lean`, `lean/YangBounds/Fam3Spaces.lean`, `lean/YangBounds/FamEndsatz.lean`, `lean/YangBounds/FamG4.lean`, `lean/YangBounds/FamGM.lean`, `lean/YangBounds/FamKern.lean`, `lean/YangBounds/FamLocal.lean`, `lean/YangBounds/FamOperators.lean`, `lean/YangBounds/FamRestfall.lean`, `lean/YangBounds/FamSatzG.lean`, `lean/YangBounds/Gleich444.lean`, `lean/YangBounds/K327CaseE2SatzR.lean`, `lean/YangBounds/K327CaseE2Shape.lean`, `lean/YangBounds/K327CaseE3SatzR.lean`, `lean/YangBounds/K327CaseE3Shape.lean`, `lean/YangBounds/K327Closing.lean`, `lean/YangBounds/K327Fibers.lean`, `lean/YangBounds/K327Frame.lean`, `lean/YangBounds/K327Koszul.lean`, `lean/YangBounds/K327Local.lean`, `lean/YangBounds/K327Restfall.lean`, `lean/YangBounds/K327SatzGM.lean`, `lean/YangBounds/K327VectorW.lean`, `lean/YangBounds/Lemma13Prime.lean`, `lean/YangBounds/LemmaK444.lean`, `lean/YangBounds/LemmaP444.lean`, `lean/YangBounds/LemmaZ444.lean`, `lean/YangBounds/SatzA444.lean`, `lean/YangBounds/SatzB444.lean`, `lean/YangBounds/SatzB444Final.lean`, `lean/YangBounds/SatzB444Poly.lean`, `lean/YangBounds/SatzC444Generisch.lean`, `lean/YangBounds/SatzC444Kern.lean`, `lean/YangBounds/SatzE444.lean`, `lean/YangBounds/SatzE444Buendel.lean`, `lean/YangBounds/SatzF444.lean`, `lean/YangBounds/SlopeGrowthTwo.lean`, `lean/YangBounds/SlopeSixteenCharTwoWzero.lean`, `lean/YangBounds/SlopeSixteenCharTwoWzeroR1.lean`, `lean/YangBounds/SlopeSixteenCharTwoYline.lean`, `lean/YangBounds/Statements.lean`, `lean/YangBounds/Transponiert444.lean`, `lean/YangBounds/Upper3x2x6.lean`, `lean/YangBounds/Upper4x2x4.lean`, `lean/YangBounds/YangN4Haupt.lean`, `lean/YangBounds/YangN4Lemma13.lean`, `lean/YangBounds/YangPlusOneAnyChar.lean`

## Benutzte Deklarationen, nach Dateien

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

### `lean/MatMulRank/SolutionBundle6313.lean` (1)

- `MatMulRank.rank_three_two_slope_63_13`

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

### `lean/YangBounds/K327Operators.lean` (2)

- `YangBounds.K327.KOnEquiv`
- `YangBounds.K327.finrank_KOn`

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

### `lean/YangBounds/R328D.lean` (7)

- `YangBounds.R328.Fl_fst`
- `YangBounds.R328.Fl_snd`
- `YangBounds.R328.Gmap_apply`
- `YangBounds.R328.f0N_mul_mem_J`
- `YangBounds.R328.lVec_mul_b0_add_cLam`
- `YangBounds.R328.piN_apply`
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

### `lean/YangBounds/R328Fasern.lean` (2)

- `YangBounds.R328.fas_mem_Y_or_Om`
- `YangBounds.R328.fas_not_mem_Y_of_Om`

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

### `lean/YangBounds/SlopeConstantInputs.lean` (73)

- `YangBounds.Slope.Brent.Bcoeff_sq`
- `YangBounds.Slope.Brent.D0`
- `YangBounds.Slope.Brent.D0_Y_eqs`
- `YangBounds.Slope.Brent.D0_omega_eq`
- `YangBounds.Slope.Brent.D_mul_w_omega`
- `YangBounds.Slope.Brent.D_ne_zero`
- `YangBounds.Slope.Brent.E0`
- `YangBounds.Slope.Brent.E0V`
- `YangBounds.Slope.Brent.LiftSys`
- `YangBounds.Slope.Brent.Q0V`
- `YangBounds.Slope.Brent.Q_apply_raw`
- `YangBounds.Slope.Brent.aVec_eq_lamY`
- `YangBounds.Slope.Brent.a_mul_D`
- `YangBounds.Slope.Brent.algebraMap_eq_zero_iff'`
- `YangBounds.Slope.Brent.b_mul_D`
- `YangBounds.Slope.Brent.brentU_jDiag_Y`
- `YangBounds.Slope.Brent.c_eq_zero_of_mem_Y`
- `YangBounds.Slope.Brent.cond_point_iff`
- `YangBounds.Slope.Brent.hasse_add`
- `YangBounds.Slope.Brent.hasse_algebraMap_mul`
- `YangBounds.Slope.Brent.hasse_const_comb`
- `YangBounds.Slope.Brent.hasse_mem_E0V`
- `YangBounds.Slope.Brent.hasse_mulVec_const`
- `YangBounds.Slope.Brent.hasse_neg`
- `YangBounds.Slope.Brent.hasse_one_eq`
- `YangBounds.Slope.Brent.hasse_one_shear`
- `YangBounds.Slope.Brent.hasse_one_sq_mul`
- `YangBounds.Slope.Brent.hasse_one_z`
- `YangBounds.Slope.Brent.hasse_pLinear`
- `YangBounds.Slope.Brent.hasse_phiOm`
- `YangBounds.Slope.Brent.hasse_qRaw`
- `YangBounds.Slope.Brent.hasse_sum`
- `YangBounds.Slope.Brent.hasse_two_mul_eq`
- `YangBounds.Slope.Brent.hasse_two_sq_mul`
- `YangBounds.Slope.Brent.hasse_two_z`
- `YangBounds.Slope.Brent.hasse_zero_eq`
- `YangBounds.Slope.Brent.hv`
- `YangBounds.Slope.Brent.input_cond_iff`
- `YangBounds.Slope.Brent.input_of_mem_E0V`
- `YangBounds.Slope.Brent.input_point_iff`
- `YangBounds.Slope.Brent.lamY`
- `YangBounds.Slope.Brent.liftSys_Q`
- `YangBounds.Slope.Brent.liftSys_hasse`
- `YangBounds.Slope.Brent.lift_point_Y_iff`
- `YangBounds.Slope.Brent.lift_point_omega_iff`
- `YangBounds.Slope.Brent.mem_D0`
- `YangBounds.Slope.Brent.mem_E0V_iff`
- `YangBounds.Slope.Brent.mem_E0V_of_mem_E0`
- `YangBounds.Slope.Brent.mem_Y_of_not_mem_Om`
- `YangBounds.Slope.Brent.nabla_w`
- `YangBounds.Slope.Brent.not_mem_Y_of_mem_Om`
- `YangBounds.Slope.Brent.pLinear_eq_mulVec`
- `YangBounds.Slope.Brent.pMat`
- `YangBounds.Slope.Brent.phiMat`
- `YangBounds.Slope.Brent.phiOm`
- `YangBounds.Slope.Brent.phiOm_of_B0_eq_zero`
- `YangBounds.Slope.Brent.phiOm_of_B0_ne_zero`
- `YangBounds.Slope.Brent.piJ_of_eq_Q`
- `YangBounds.Slope.Brent.psi_eq_of_Q`
- `YangBounds.Slope.Brent.qMat`
- `YangBounds.Slope.Brent.qRaw`
- `YangBounds.Slope.Brent.qRaw_eq_mulVec`
- `YangBounds.Slope.Brent.scaled_of_moves`
- `YangBounds.Slope.Brent.sharp_mem_D0`
- `YangBounds.Slope.Brent.theta_zero_on_Y`
- `YangBounds.Slope.Brent.uOnH_eq_of_Q`
- `YangBounds.Slope.Brent.w_formula`
- `YangBounds.Slope.Brent.w_mem_Q0V`
- `YangBounds.Slope.Brent.constantCoeff_shiftRatFunc'`
- `YangBounds.Slope.Brent.hasse_two_mul'`
- `YangBounds.Slope.Brent.hasse_zero'`
- `YangBounds.Slope.Brent.shiftRatFunc_algebraMap'`
- `YangBounds.Slope.Brent.shiftRatFunc_z'`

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

### `lean/YangBounds/SlopeErrorSpace.lean` (8)

- `YangBounds.Slope.P`
- `YangBounds.Slope.d`
- `YangBounds.Slope.direction`
- `YangBounds.Slope.g`
- `YangBounds.Slope.image`
- `YangBounds.Slope.projectedMul`
- `YangBounds.Slope.syzygy_dimension`
- `YangBounds.Slope.syzygy_span_le`

### `lean/YangBounds/SlopeFiberK52.lean` (1)

- `YangBounds.Slope.Brent.c_comb_injective`

### `lean/YangBounds/SlopeFifteen.lean` (6)

- `YangBounds.Slope.Brent.cLam_direction'`
- `YangBounds.Slope.Brent.lVec_direction'`
- `YangBounds.Slope.Brent.psiAmb`
- `YangBounds.Slope.Brent.psiAmb_H`
- `YangBounds.Slope.Brent.psiAmb_lift`
- `YangBounds.Slope.Brent.syzygy_zero_of_Theta_mem`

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

### `lean/YangBounds/SlopeGrowth.lean` (4)

- `YangBounds.Slope.Brent.alpha_derivative`
- `YangBounds.Slope.Brent.degree_one_independent`
- `YangBounds.Slope.Brent.scaled_of_moves`
- `YangBounds.Slope.Brent.sheared_derivative`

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

### `lean/YangBounds/SlopeKappa.lean` (2)

- `YangBounds.Slope.Brent.bE_add_rE_le_nu`
- `YangBounds.Slope.Brent.finrank_le_inf_ker_add`

### `lean/YangBounds/SlopeMovingRelations1.lean` (1)

- `YangBounds.Slope.dot`

### `lean/YangBounds/SlopeOmega.lean` (13)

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

### `lean/YangBounds/SlopePairSpace.lean` (43)

- `YangBounds.Slope.Brent.DS`
- `YangBounds.Slope.Brent.DS_inf_ker_eq`
- `YangBounds.Slope.Brent.Gmap_pair`
- `YangBounds.Slope.Brent.Mcal`
- `YangBounds.Slope.Brent.N0_moving`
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
- `YangBounds.Slope.Brent.uOnH_eq`
- `YangBounds.Slope.Brent.uOnH_mem_S`
- `YangBounds.Slope.Brent.uOnH_mem_USp`
- `YangBounds.Slope.Brent.uS`
- `YangBounds.Slope.Brent.uS_add_nu_le`
- `YangBounds.Slope.Brent.uU`
- `YangBounds.Slope.Brent.wOnH`
- `YangBounds.Slope.Brent.wOnH_eq`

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

### `lean/YangBounds/SlopeQuadratic.lean` (65)

- `YangBounds.Slope.Brent.EE`
- `YangBounds.Slope.Brent.GoodDirection`
- `YangBounds.Slope.Brent.HE`
- `YangBounds.Slope.Brent.HP2`
- `YangBounds.Slope.Brent.K2`
- `YangBounds.Slope.Brent.a_mul_H_mem_J`
- `YangBounds.Slope.Brent.alphaInJ`
- `YangBounds.Slope.Brent.bE`
- `YangBounds.Slope.Brent.directionalOnH`
- `YangBounds.Slope.Brent.exists_good_direction`
- `YangBounds.Slope.Brent.heInAmbient`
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
- `YangBounds.Slope.Brent.direction_alpha`
- `YangBounds.Slope.Brent.direction_c`
- `YangBounds.Slope.Brent.directional_G_on_H`
- `YangBounds.Slope.Brent.directional_zero_iff`
- `YangBounds.Slope.Brent.finite_bad_coset`
- `YangBounds.Slope.Brent.finite_bad_pencil`
- `YangBounds.Slope.Brent.finite_bad_second`
- `YangBounds.Slope.Brent.omega_of_not_Y`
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

### `lean/YangBounds/SlopeQuadraticBound.lean` (1)

- `YangBounds.Slope.Brent.quadratic_dimension_budget`

### `lean/YangBounds/SlopeQuadraticReturn.lean` (43)

- `YangBounds.Slope.Brent.D0toE0`
- `YangBounds.Slope.Brent.E0V_le_H`
- `YangBounds.Slope.Brent.E0V_le_Q0V`
- `YangBounds.Slope.Brent.E0V_le_Q0V_inf_H`
- `YangBounds.Slope.Brent.Fret`
- `YangBounds.Slope.Brent.Fret_cost`
- `YangBounds.Slope.Brent.Fret_le_V0`
- `YangBounds.Slope.Brent.Mret`
- `YangBounds.Slope.Brent.Mret0`
- `YangBounds.Slope.Brent.Mret0_cost`
- `YangBounds.Slope.Brent.Mret_le_V0`
- `YangBounds.Slope.Brent.Q0V_le_range_diagEvalE0`
- `YangBounds.Slope.Brent.V0_le_H`
- `YangBounds.Slope.Brent.a_mul_mem_H_of_mem_V0`
- `YangBounds.Slope.Brent.alphaE_add`
- `YangBounds.Slope.Brent.alphaE_le_v`
- `YangBounds.Slope.Brent.c_sq_mul_eq_zero`
- `YangBounds.Slope.Brent.cost_qY`
- `YangBounds.Slope.Brent.cost_v`
- `YangBounds.Slope.Brent.cost_v_nat`
- `YangBounds.Slope.Brent.diagEvalE0`
- `YangBounds.Slope.Brent.diagEvalE0_apply`
- `YangBounds.Slope.Brent.jDiag_retTriple`
- `YangBounds.Slope.Brent.jRet`
- `YangBounds.Slope.Brent.jRet_mem_J30`
- `YangBounds.Slope.Brent.mem_retKer`
- `YangBounds.Slope.Brent.ret0`
- `YangBounds.Slope.Brent.ret0_v`
- `YangBounds.Slope.Brent.ret15`
- `YangBounds.Slope.Brent.ret16`
- `YangBounds.Slope.Brent.ret17`
- `YangBounds.Slope.Brent.ret17_rank`
- `YangBounds.Slope.Brent.ret18`
- `YangBounds.Slope.Brent.ret19`
- `YangBounds.Slope.Brent.retJ`
- `YangBounds.Slope.Brent.retKer`
- `YangBounds.Slope.Brent.retTriple`
- `YangBounds.Slope.Brent.retW`
- `YangBounds.Slope.Brent.retY`
- `YangBounds.Slope.Brent.ret_mem_D0`
- `YangBounds.Slope.Brent.w_Y`
- `YangBounds.Slope.Brent.w_omega`
- `YangBounds.Slope.Brent.w_ret`

### `lean/YangBounds/SlopeQuotientKappa.lean` (32)

- `YangBounds.Slope.Brent.E0V_le_J`
- `YangBounds.Slope.Brent.H2`
- `YangBounds.Slope.Brent.H2_of_moves`
- `YangBounds.Slope.Brent.KJ`
- `YangBounds.Slope.Brent.Mw`
- `YangBounds.Slope.Brent.Mw_inf_H_le_J`
- `YangBounds.Slope.Brent.Mw_le_Q0V`
- `YangBounds.Slope.Brent.T`
- `YangBounds.Slope.Brent.T_apply`
- `YangBounds.Slope.Brent.T_injective`
- `YangBounds.Slope.Brent.a_sq_mul_mem_J`
- `YangBounds.Slope.Brent.alphaE`
- `YangBounds.Slope.Brent.b_mul_sub_a_mul_piJ_mem_Kprime`
- `YangBounds.Slope.Brent.c_mul_sub_a_mul_kappa_mem_Kprime`
- `YangBounds.Slope.Brent.exists_Q_eq`
- `YangBounds.Slope.Brent.exists_inputs`
- `YangBounds.Slope.Brent.finrank_map_a_sq_le`
- `YangBounds.Slope.Brent.hasse_one_add_b0_eq`
- `YangBounds.Slope.Brent.hasse_one_add_b0_eq_char2`
- `YangBounds.Slope.Brent.hasse_one_z_mul`
- `YangBounds.Slope.Brent.jDiagD0`
- `YangBounds.Slope.Brent.jDiag_mem_J30_of_mem_D0`
- `YangBounds.Slope.Brent.kappaJ`
- `YangBounds.Slope.Brent.kappaJ_apply`
- `YangBounds.Slope.Brent.kappa_w_sub_w_sharp_mem_J`
- `YangBounds.Slope.Brent.kj`
- `YangBounds.Slope.Brent.kj_holds`
- `YangBounds.Slope.Brent.rH_le_map_mkQ`
- `YangBounds.Slope.Brent.range_T_le`
- `YangBounds.Slope.Brent.ret12`
- `YangBounds.Slope.Brent.wD0`
- `YangBounds.Slope.Brent.wD0_apply`

### `lean/YangBounds/SlopeRestProfiles.lean` (8)

- `YangBounds.Slope.Brent.V0H`
- `YangBounds.Slope.Brent.Yset_of_not_Om`
- `YangBounds.Slope.Brent.cVec_zero_off_Om`
- `YangBounds.Slope.Brent.c_comb_mem_Z`
- `YangBounds.Slope.Brent.finrank_V0H`
- `YangBounds.Slope.Brent.liftH`
- `YangBounds.Slope.Brent.psi_liftH`
- `YangBounds.Slope.Brent.uOnH_formula'`

### `lean/YangBounds/SlopeSixteen.lean` (24)

- `YangBounds.Slope.Brent.CY`
- `YangBounds.Slope.Brent.Epow`
- `YangBounds.Slope.Brent.K2E`
- `YangBounds.Slope.Brent.KpY`
- `YangBounds.Slope.Brent.MY`
- `YangBounds.Slope.Brent.brentU_Y_mem`
- `YangBounds.Slope.Brent.brentU_eq_ext`
- `YangBounds.Slope.Brent.brent_pair_facts`
- `YangBounds.Slope.Brent.brent_sum_top`
- `YangBounds.Slope.Brent.ell`
- `YangBounds.Slope.Brent.ell_eq`
- `YangBounds.Slope.Brent.epowEquiv`
- `YangBounds.Slope.Brent.finrank_Epow`
- `YangBounds.Slope.Brent.finrank_inf_ker_add`
- `YangBounds.Slope.Brent.gradV`
- `YangBounds.Slope.Brent.inf_ker_onSet_Y`
- `YangBounds.Slope.Brent.mem_Epow`
- `YangBounds.Slope.Brent.onSet_mul`
- `YangBounds.Slope.Brent.qDim`
- `YangBounds.Slope.Brent.qY_le_ell`
- `YangBounds.Slope.Brent.quadraticEval_H_apply`
- `YangBounds.Slope.Brent.row_identity`
- `YangBounds.Slope.Brent.triangle_coupling`
- `YangBounds.Slope.Brent.uDim`

### `lean/YangBounds/SlopeSixteenCharTwo.lean` (2)

- `YangBounds.Slope.Brent.uOnHE_pencil`
- `YangBounds.Slope.Brent.uOnH_lin`

### `lean/YangBounds/SlopeSixteenCharTwoClose.lean` (17)

- `YangBounds.Slope.Brent.DE`
- `YangBounds.Slope.Brent.DH`
- `YangBounds.Slope.Brent.diagEval`
- `YangBounds.Slope.Brent.diagEval_apply`
- `YangBounds.Slope.Brent.diagPart`
- `YangBounds.Slope.Brent.mem_DE`
- `YangBounds.Slope.Brent.offdiag_zero`
- `YangBounds.Slope.Brent.piN_of_psi_zero`
- `YangBounds.Slope.Brent.rowErr`
- `YangBounds.Slope.Brent.rowErrL`
- `YangBounds.Slope.Brent.rowErr_mem_EE`
- `YangBounds.Slope.Brent.six_E_le`
- `YangBounds.Slope.Brent.theta_grad_ker`
- `YangBounds.Slope.Brent.triJ`
- `YangBounds.Slope.Brent.triJL`
- `YangBounds.Slope.Brent.triJ_mem`
- `YangBounds.Slope.Brent.witness_kernel_diag`

### `lean/YangBounds/SlopeSixtyThree.lean` (13)

- `YangBounds.Slope.Brent.bE_le_n`
- `YangBounds.Slope.Brent.exists_good_direction'`
- `YangBounds.Slope.Brent.slope_63_13_moving_ne_two`
- `YangBounds.Slope.Brent.two_ne_zero_ratFunc`
- `YangBounds.Slope.Brent.weighted_Z63`
- `YangBounds.Slope.Brent.choose_pencils'`
- `YangBounds.Slope.Brent.finite_bad_coset'`
- `YangBounds.Slope.Brent.finite_bad_pencil'`
- `YangBounds.Slope.Brent.finite_bad_second'`
- `YangBounds.Slope.Brent.pencilRanks'`
- `YangBounds.Slope.Brent.second_rank_polynomial'`
- `YangBounds.Slope.Brent.uOnHE_pencil'`
- `YangBounds.Slope.Brent.uOnH_pencil'`

### `lean/YangBounds/SlopeSixtyThreeCharTwo.lean` (10)

- `YangBounds.Slope.Brent.DEprime`
- `YangBounds.Slope.Brent.DEprime_le_DE`
- `YangBounds.Slope.Brent.brentU_jDiag_eq_zero`
- `YangBounds.Slope.Brent.jDiag`
- `YangBounds.Slope.Brent.jDiag_add`
- `YangBounds.Slope.Brent.jDiag_smul`
- `YangBounds.Slope.Brent.mem_DEprime`
- `YangBounds.Slope.Brent.quadratic_budget_two`
- `YangBounds.Slope.Brent.triangle_witness'`
- `YangBounds.Slope.Brent.weighted_Z63_two`

### `lean/YangBounds/SlopeSixtyThreeFinal.lean` (18)

- `YangBounds.Slope.Brent.HE_inf_ker_pairH`
- `YangBounds.Slope.Brent.aStar`
- `YangBounds.Slope.Brent.comp_mem_HE`
- `YangBounds.Slope.Brent.finrank_E0V_add_aStar`
- `YangBounds.Slope.Brent.finrank_HE_add_bE_n`
- `YangBounds.Slope.Brent.finrank_pairSpace_fst`
- `YangBounds.Slope.Brent.finrank_pairSpace_snd`
- `YangBounds.Slope.Brent.pairComp`
- `YangBounds.Slope.Brent.pairH`
- `YangBounds.Slope.Brent.pairSpace`
- `YangBounds.Slope.Brent.rE_eq_finrank_map`
- `YangBounds.Slope.Brent.ret20`
- `YangBounds.Slope.Brent.ret21`
- `YangBounds.Slope.Brent.ret_v`
- `YangBounds.Slope.Brent.slope_63_13_moving`
- `YangBounds.Slope.Brent.slope_63_13_moving_two`
- `YangBounds.lower_bound_slope_63_13`
- `YangBounds.slope_63_13_algorithm_length`

### `lean/YangBounds/SlopeTwentyOne.lean` (11)

- `YangBounds.Slope.Brent.Xsp`
- `YangBounds.Slope.Brent.cLam_direction`
- `YangBounds.Slope.Brent.cLam_mul_onSet_Om`
- `YangBounds.Slope.Brent.c_comb_Kprime`
- `YangBounds.Slope.Brent.c_mul_eq_zero`
- `YangBounds.Slope.Brent.nu_add_sigma_le`
- `YangBounds.Slope.Brent.onSet_Om_cLam_mul`
- `YangBounds.Slope.Brent.onSet_Om_of_Y_zero`
- `YangBounds.Slope.Brent.onSet_mul_left'`
- `YangBounds.Slope.Brent.psi_liftH_eq`
- `YangBounds.Slope.Brent.uOnH_mem_Kprime`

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

### `lean/YangBounds/YangN3Teil3.lean` (13)

- `YangBounds.YangN3Teil3.SN1`
- `YangBounds.YangN3Teil3.SN2`
- `YangBounds.YangN3Teil3.avec`
- `YangBounds.YangN3Teil3.bvec`
- `YangBounds.YangN3Teil3.e32`
- `YangBounds.YangN3Teil3.emb`
- `YangBounds.YangN3Teil3.f`
- `YangBounds.YangN3Teil3.f_apply`
- `YangBounds.YangN3Teil3.finrank_map_add_finrank_inf_ker`
- `YangBounds.YangN3Teil3.finrank_map_mkQ_add`
- `YangBounds.YangN3Teil3.prodMap`
- `YangBounds.YangN3Teil3.prodMap_apply`
- `YangBounds.YangN3Teil3.φ`

## Programm

Wortlaut von `.github/scripts/s15_dependencies.lean` (SHA-256 `d421a8306bd88bd5a04a2fe7fe3ed18071f8450c47849bc219726465ad9a6698`):

```lean
/-
S15-R3-A: dependency list of the stage 15 final theorem `MatMulRank.rank_three_two_slope_63_13`
(protocol 0.17, section 3, stage 15, "Schlusslauf"). Run from lean/ after `lake build`:

    lake env lean ../.github/scripts/s15_dependencies.lean

The program only reads the environment that Lean builds from the import below. It changes
no Lean file and adds no declaration. It is `.github/scripts/s14_dependencies.lean` (stage 14,
unchanged) with a different import and start constant; the closure and the counting are the
same. It imports `MatMulRank.SolutionBundle6313` only, never `MatMulRank.SolutionBundle`
(both declare `MatMulRank.rank_three_two_yang_plus_one`).

1. Closure. Starting from the final theorem, the program follows every constant that occurs
   in the type or the value of a constant (definitions, theorems, opaque constants; for
   `Expr.proj` also the structure name), and stops at constants that are not declared in a
   module of `YangBounds` or `MatMulRank` (Lean core, Mathlib). Constants of Lean core or
   Mathlib cannot refer to project constants, so nothing below them is lost.
2. Counting. "Declaration" means a constant of a project module whose name (for private names:
   the user-facing name) is not internal (`Name.isInternal`), that is not an auxiliary
   recursor, `noConfusion`, recursor (`recInfo`) or matcher (`isMatcherCore`), and that has a
   source range in the declaration-range table (`findDeclarationRanges?`). Equation lemmas,
   `_proof_` and similar generated constants are thus not counted; they are counted
   separately as "auxiliary".
3. Output: one block per module (file) the theorem reaches, ordered by module name, with the
   counts and the used declarations; then the number of project modules loaded and not
   reached.
-/
import Lean
import MatMulRank.SolutionBundle6313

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
  [`MatMulRank.rank_three_two_slope_63_13]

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
