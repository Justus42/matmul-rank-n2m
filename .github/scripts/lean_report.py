#!/usr/bin/env python3
"""Helper for .github/workflows/lean-project.yml (task S1-14).

Subcommands:
  gen-check LEAN_DIR OUT_FILE [main|s15|s16|s17|s18]
      Write a Lean file that imports every module of the library under
      LEAN_DIR/YangBounds and, for each main theorem, runs `#print axioms`
      and logs one machine-readable line `AXIOM-RESULT|<name>|<axioms>`.
      Missing theorems are reported as `AXIOM-RESULT|<name>|MISSING`.
      With `s15` (S15-R1-A) the file imports only SOLUTION_MODULES_S15 and
      reports MAIN_THEOREMS_S15; it never imports MatMulRank.SolutionBundle.
      With `s16` (S16-01) the file imports only SOLUTION_MODULES_S16 and
      reports MAIN_THEOREMS_S16; it imports no other statement or solution file.
      With `s17` (S17-01) the file imports only SOLUTION_MODULES_S17 and
      reports MAIN_THEOREMS_S17; it imports no other statement or solution file.
      With `s18` (S18-01) the file imports only SOLUTION_MODULES_S18 and
      reports MAIN_THEOREMS_S18; it imports no other statement or solution file.
  import-guard FILE...
      Fail if a file imports both modules of a pair in EXCLUSIVE_IMPORTS.
  axiom-report-s15 CHECK_LOG
      Classify the theorems of MAIN_THEOREMS_S15 from the separate check.
  axiom-report-s16 CHECK_LOG
      Classify the theorems of MAIN_THEOREMS_S16 from the separate check; fail
      unless every one is STANDARD.
  axiom-report-s17 CHECK_LOG
      (S17-01) The same for MAIN_THEOREMS_S17 (MatMulRank.SolutionPlusOne).
  axiom-report-s18 CHECK_LOG
      (S18-01) The same for MAIN_THEOREMS_S18 (MatMulRank.SolutionRankNine).
  sorry-report LEAN_DIR BUILD_LOG
      Print every `declaration uses 'sorry'` warning of the build log and every
      `sorry` token in the Lean sources outside comments.
  sorry-strict LEAN_DIR BUILD_LOG
      (S16-01) Fail if the build log has a `declaration uses 'sorry'` warning or
      the sources have a `sorry` token outside comments, outside CHALLENGE_FILES.
  palomar-rules REPO_ROOT
      (S16-01) Fail unless every regular `.lean` file of the repository starts
      with the line `module` and has at most 10000 physical lines, and no `.lean`
      file under REPO_ROOT/lean (outside .lake) uses `native_decide` or declares
      an `axiom` outside comments.
  axiom-report CHECK_LOG
      Classify every main theorem: STANDARD (only propext, Classical.choice,
      Quot.sound), SORRY (depends on sorryAx), OTHER (further axioms) or
      MISSING. Prints a table, writes GitHub annotations and appends Markdown
      to the job summary. Never fails because of `sorry`.
"""
import os
import re
import sys
from pathlib import Path

# (label, fully qualified Lean name)
MAIN_THEOREMS = [
    ("Theorem 1 (Yang v3, R<3,2,m> >= ceil((24m+2)/5))", "YangBounds.yang_theorem_one"),
    ("Theorem 2 (Yang v3, R<n,2,m> >= (n+2)m+(n-3))", "YangBounds.yang_theorem_two"),
    ("Rank <3,2,6> = 30", "YangBounds.rank_three_two_six"),
    ("Rank <4,2,4> >= 25", "YangBounds.rank_four_two_four_ge"),
    ("Upper bound <3,2,6> <= 30 (Statements.lean)", "YangBounds.hopcroft_kerr_three_two_six"),
    ("Upper bound <3,2,6> <= 30 (Upper3x2x6.lean)", "YangBounds.Upper3x2x6.hopcroft_kerr_three_two_six"),
    ("Satz B <4,2,4>, length 25, unconditional (SatzB444Final.lean)", "YangBounds.SatzB444.satzB_unbedingt"),
    ("Satz B <4,2,4>, symmetric case, unconditional (SatzB444Final.lean)", "YangBounds.SatzB444.satzB_symm_unbedingt"),
    ("Satz B <4,2,4>, every field, unconditional (SatzB444Final.lean)", "YangBounds.SatzB444.satzB_global_unbedingt"),
    ("Satz E <4,2,4>, case (5,8): no sub-case A (SatzE444.lean)", "YangBounds.SatzE444.satzE"),
    ("Satz E <4,2,4>, every field (SatzE444.lean)", "YangBounds.SatzE444.satzE_global"),
    ("Only sub-case B, assuming Lemma P and non-symmetry (SatzE444Buendel.lean)", "YangBounds.SatzE444Buendel.nur_unterfallB"),
    ("Lemma P <4,2,4>, case (5,8), every infinite field (LemmaP444.lean)", "YangBounds.LemmaP444.lemmaP"),
    ("Only sub-case B, assuming non-symmetry, without Lemma P hypothesis (LemmaP444.lean)", "YangBounds.LemmaP444.nur_unterfallB'"),
    ("Only sub-case B, every field, without Lemma P hypothesis (LemmaP444.lean)", "YangBounds.LemmaP444.nur_unterfallB_global'"),
    ("Satz C <4,2,4>, algebraic core (SatzC444Kern.lean)", "YangBounds.SatzC444.satzC_kern"),
    ("Satz C <4,2,4>, generic point, length <= 25 (SatzC444Generisch.lean)", "YangBounds.SatzC444.satzC_generisch"),
    ("Folgerung C1 (R-C1) <4,2,4>, generic case (5,8) (SatzC444Generisch.lean)", "YangBounds.SatzC444.folgerungC1_generisch"),
    ("Final theorem R<4,2,4> >= 26, assuming bridge and sub-case B (Endsatz444.lean)", "YangBounds.Endsatz444.rank_four_two_four_ge_26_of"),
    ("Final theorem R<4,2,4> >= 26, hypotheses at one field (Endsatz444.lean)", "YangBounds.Endsatz444.rank_four_two_four_ge_26_of'"),
    ("Final theorem R<4,2,4> >= 26, alternative route over infinite fields (Endsatz444.lean)", "YangBounds.Endsatz444.rank_four_two_four_ge_26_of_unendlich"),
    ("Bridge <4,2,4>: (N1), (N2), (5,8), not symmetric over AlgebraicClosure K(S,T) (Bruecke444.lean)", "YangBounds.Bruecke444.bruecke"),
    ("Bridge <4,2,4>, existence over an algebraically closed field (Bruecke444.lean)", "YangBounds.Bruecke444.bruecke_exists"),
    ("Bridge <4,2,4>, applied: only sub-case B (Bruecke444.lean)", "YangBounds.Bruecke444.bruecke_unterfallB"),
    ("Bridge <4,2,4>, applied: no sub-case A (Bruecke444.lean)", "YangBounds.Bruecke444.bruecke_nicht_unterfallA"),
    ("Bridge as Endsatz444.BrueckeStatement, every field (Bruecke444.lean)", "YangBounds.Bruecke444.brueckeStatement"),
    ("Final theorem R<4,2,4> >= 26, bridge discharged, assuming sub-case B (Bruecke444.lean)", "YangBounds.Bruecke444.rank_four_two_four_ge_26_of_unterfallB"),
    ("Satz F <4,2,4>: sub-case B forces symmetry, assuming (B3') and (Z') (SatzF444.lean)", "YangBounds.SatzF444.satzF"),
    ("Case (5,8) symmetric, assuming (B3') and (Z') (SatzF444.lean)", "YangBounds.SatzF444.fall58_symmetrisch"),
    ("UnterfallBStatement, assuming (B3') and (Z') (SatzF444.lean)", "YangBounds.SatzF444.unterfallBStatement_of"),
    ("Final theorem R<4,2,4> >= 26, assuming only (B3') and (Z') (SatzF444.lean)", "YangBounds.SatzF444.rank_four_two_four_ge_26_of_hyp"),
    ("(B3') TransponiertEng at a normal form with TransN1, TransN2 (Transponiert444.lean)", "YangBounds.Transponiert444.transponiertEng_of"),
    ("TransN1 for the generic normal form genAlgL (Transponiert444.lean)", "YangBounds.Transponiert444.transN1_genAlgL"),
    ("TransN2 for the generic normal form genAlgL (Transponiert444.lean)", "YangBounds.Transponiert444.transN2_genAlgL"),
    ("(B3') TransponiertEng for genAlgL, no hypothesis (Transponiert444.lean)", "YangBounds.Transponiert444.transponiertEng_genAlgL"),
    ("No decomposition of length 25, assuming only (Z') at genAlgL (Transponiert444.lean)", "YangBounds.Transponiert444.keine_zerlegung_25_of_vielePunkte"),
    ("Final theorem R<4,2,4> >= 26, assuming only (Z') at genAlgL (Transponiert444.lean)", "YangBounds.Transponiert444.rank_four_two_four_ge_26_of_vielePunkte"),
    ("Final theorem R<4,2,4> >= 26, assuming only (Z') at normal forms (Transponiert444.lean)", "YangBounds.Transponiert444.rank_four_two_four_ge_26_of_hyp'"),
    ("Final theorem R<4,2,4> >= 26, no hypothesis (Transponiert444.lean with LemmaZ444.lean)", "YangBounds.Transponiert444.rank_four_two_four_ge_26"),
    ("Lemma Z <4,2,4>: 13 distinct points at the generic normal form, assuming Lemma K (LemmaZ444.lean)", "YangBounds.LemmaZ444.lemmaZ_generisch"),
    ("Lemma Z <4,2,4>: 13 distinct points at the normal form of the bridge, assuming Lemma K (LemmaZ444.lean)", "YangBounds.LemmaZ444.lemmaZ_bruecke"),
    ("No decomposition of length 25, assuming Lemma K and (B3') (LemmaZ444.lean)", "YangBounds.LemmaZ444.keine_zerlegung_25_of_lemmaK"),
    ("Final theorem R<4,2,4> >= 26, assuming Lemma K and (B3') for the bridge normal form (LemmaZ444.lean)", "YangBounds.LemmaZ444.rank_four_two_four_ge_26_of_lemmaK"),
    ("Final theorem R<4,2,4> >= 26, assuming Lemma K and (B3') at all normal forms (LemmaZ444.lean)", "YangBounds.LemmaZ444.rank_four_two_four_ge_26_of_lemmaK_transponiert"),
    ("Lemma Z <4,2,4>: 13 distinct points at the bridge normal form, unconditional (LemmaZ444.lean)", "YangBounds.LemmaZ444.lemmaZ_bruecke_unbedingt"),
    ("Final theorem R<4,2,4> >= 26, assuming only (B3') for the bridge normal form (LemmaZ444.lean)", "YangBounds.LemmaZ444.rank_four_two_four_ge_26_of_transponiertEng"),
    ("Final theorem R<4,2,4> >= 26, assuming only (B3') at all normal forms (LemmaZ444.lean)", "YangBounds.LemmaZ444.rank_four_two_four_ge_26_of_transponiertEng'"),
    ("Lemma K: two factorisations of (Xp)x(Yp), every field (LemmaK444.lean)", "YangBounds.LemmaK444.lemmaK"),
    ("Lemma K: cases (i) and (ii) exclude each other (LemmaK444.lean)", "YangBounds.LemmaK444.lemmaK_exklusiv"),
    ("Folgerung K1: at most two orbits, every field (LemmaK444.lean)", "YangBounds.LemmaK444.folgerungK1"),
    ("LemmaKStatement, every field (LemmaK444.lean)", "YangBounds.LemmaK444.lemmaKStatement"),
    ("FolgerungK1Statement, every field (LemmaK444.lean)", "YangBounds.LemmaK444.folgerungK1Statement"),
    ("Lemma K at the generic point over GField K (LemmaK444.lean)", "YangBounds.LemmaK444.lemmaK_generisch"),
    ("Lemma K at the generic point over GBar K (LemmaK444.lean)", "YangBounds.LemmaK444.lemmaK_generischL"),
    ("Folgerung K1 at the generic point over GField K (LemmaK444.lean)", "YangBounds.LemmaK444.folgerungK1_generisch"),
    ("Folgerung K1 at the generic point over GBar K (LemmaK444.lean)", "YangBounds.LemmaK444.folgerungK1_generischL"),
    # S4-09: single axiom report for the lemmas of the 3x2x7 basis (B-018, B-019).
    ("Lemma 15(b), abstract core (YangN4Haupt.lean)", "YangBounds.YangN4Haupt.lemma15b_core"),
    ("Lemma 15(b): rk L = d*rho implies rho = m (YangN4Haupt.lean)", "YangBounds.YangN4Haupt.lemma15b"),
    ("Lemma I: rk L + min(2, dim N) <= 2 rk H (YangN3Teil3.lean)", "YangBounds.YangN3Teil3.lemma_I"),
    # S4-18: conditional exclusion S4-07-D (B-021 D, first sentence), named hypotheses.
    ("S4-07-D <3,2,7>, length 34: setting of S4-07-C with (INJ5) is impossible (S4BedingterAusschluss.lean)", "YangBounds.S4BedingterAusschluss.s4_07_D"),
    # S5-14: the Palomar Solution (lean/MatMulRank/Solution.lean) and its bridge to the project.
    ("Palomar Solution: R<4,2,4> >= 26 with the Challenge definitions (MatMulRank/Solution.lean)", "MatMulRank.rank_four_two_four_ge_26"),
    ("Palomar Solution: Challenge tensorRank = project tensorRank (MatMulRank/Solution.lean)", "MatMulRank.tensorRank_eq_yangBounds"),
    # S5-17: upper bound 26 by an explicit algorithm, equality, and the new Challenge statement.
    ("Upper bound <4,2,4> <= 26, explicit algorithm B-010 (Upper4x2x4.lean)", "YangBounds.Upper4x2x4.rank_four_two_four_le_26"),
    ("Rank <4,2,4> = 26, every field (Gleich444.lean)", "YangBounds.Gleich444.rank_four_two_four_eq_26"),
    ("Palomar Solution: R<4,2,4> = 26 with the Challenge definitions (MatMulRank/Solution.lean)", "MatMulRank.rank_four_two_four_eq_26"),
    # S6-03: upper bound 35 for <3,2,7> by the explicit algorithm B-020.
    ("Upper bound <3,2,7> <= 35, explicit algorithm B-020 (Upper3x2x7.lean)", "YangBounds.Upper3x2x7.rank_three_two_seven_le_35"),
    # S8-01: stage 8, gate item 1, the dimension bound (star) for K'' (abstract form).
    ("Stage 8, dimension bound (star) for K'' (S8KppDimBound.lean)", "YangBounds.S8.kpp_dim_bound"),
    # S8-05: stage 8, gate item 2, (star) applied to a scaled algorithm, and the check dim K'' = 21 for 7/34.
    ("Stage 8, (star) for a scaled algorithm, general m, r (S8KppAnwendung.lean)", "YangBounds.S8.kpp_dim_bound_alg"),
    ("Stage 8, check dim K'' = 21 for <3,2,7>, length 34, without shape_e3/shape_e2 (S8KppAnwendung.lean)", "YangBounds.S8.kpp_finrank_eq_21"),
]
# S6-04: one row per statement G-01 to G-32 of the stage-6 skeleton for <3,2,7>
# (lean/prosa/s6_327_bauplan.md, Section 3; report lean/prosa/s6_04_geruest.md).
# Open statements show SORRY (warning, not an error); the progress rule of stage 6
# counts the statements without sorryAx (summary line SKELETON).
SKELETON = [
    ("G-01", "K-19 residual case (K327Restfall.lean)", "YangBounds.K327.restfall"),
    ("G-02", "K-12 core, K-33 (i): basics of a scaled algorithm (K327Basics.lean)", "YangBounds.K327.scaled_basics"),
    ("G-03", "K-21: the spaces J, K', f0(N), f0(S) (K327Spaces.lean)", "YangBounds.K327.spaces"),
    ("G-04", "K-22: Brent groups (A) to (D), (C') (K327Brent.lean)", "YangBounds.K327.brent_groups"),
    ("G-05", "K-23: the vector w and e (K327VectorW.lean)", "YangBounds.K327.vector_w"),
    ("G-06", "K-24: K^34 = K'' + b0 K', dim K'' >= 21 (K327Decomp.lean)", "YangBounds.K327.decomposition"),
    ("G-07", "K-25: condition (D') (K327Decomp.lean)", "YangBounds.K327.condition_D'"),
    ("G-08", "K-26: omega J in K'' (K327Decomp.lean)", "YangBounds.K327.omega_mul_J"),
    ("G-09", "K-27: closing lemma (K327Closing.lean)", "YangBounds.K327.closing_lemma"),
    ("G-10", "K-28: shape for e = 3 (K327CaseE3Shape.lean)", "YangBounds.K327.shape_e3"),
    ("G-11", "K-29: Satz R for e = 3 (K327CaseE3SatzR.lean)", "YangBounds.K327.satzR_e3"),
    ("G-12", "K-30 (a), (c), (d): shape for e = 2 (K327CaseE2Shape.lean)", "YangBounds.K327.shape_e2"),
    ("G-13", "K-31: Satz R for e = 2 (K327CaseE2SatzR.lean)", "YangBounds.K327.satzR_e2"),
    ("G-14", "K-3: Koszul in degree 2, dehomogenised (K327Koszul.lean)", "YangBounds.K327.koszul_deg2"),
    ("G-15", "K-2: interpolation (K327Fibers.lean)", "YangBounds.K327.interpolation"),
    ("G-16", "K-6: fibre decomposition of an A-module (K327Fibers.lean)", "YangBounds.K327.fiber_decomposition"),
    ("G-17", "K-35 (GM), composition (K327SatzGM.lean)", "YangBounds.K327.satzG_GM"),
    ("G-18", "K-35 (G0) to (G3) (K327SatzG.lean)", "YangBounds.K327.satzG_G0_G3"),
    ("G-19", "K-35 (G4) (K327SatzG4.lean)", "YangBounds.K327.satzG_G4"),
    ("G-20", "K-36: operators tau, nu on Y (K327Operators.lean)", "YangBounds.K327.operators"),
    ("G-21", "K-37: local contradiction (K327Local.lean)", "YangBounds.K327.local_contradiction"),
    ("G-22", "core, composition (K327Kern.lean)", "YangBounds.K327.kern"),
    ("G-23", "K-12 frame: properties of the scaling (K327Scale.lean)", "YangBounds.K327.scale_props"),
    ("G-24", "K-32: pairs of forms, Lemma F corrected (K327PairForms.lean)", "YangBounds.K327.pair_forms"),
    ("G-25", "K-11, K-1: Lemma A with additional factor (K327LemmaA.lean)", "YangBounds.K327.lemmaA_with_factor"),
    ("G-26", "K-33 (iv), (v), K-10 rank: a-points under change of basis (K327APoints.lean)", "YangBounds.K327.apoint_change"),
    ("G-27", "K-18 (c), K-9: no zero forms at length 34 (K327Frame.lean)", "YangBounds.K327.no_zero_forms"),
    ("G-28", "frame, composition (K327Frame.lean)", "YangBounds.K327.frame"),
    ("G-29", "no algorithm of length 34 over infinite fields, composition (K327Endsatz.lean)", "YangBounds.K327.no_algorithm_34"),
    ("G-30", "K-41': 35 <= R<3,2,7>, composition (K327Endsatz.lean)", "YangBounds.K327.lower_bound_35"),
    ("G-31", "R<3,2,7> = 35, project definitions, composition (K327Endsatz.lean)", "YangBounds.K327.rank_eq_35"),
    ("G-32", "Palomar-style Solution: R<3,2,7> = 35 with the Challenge definitions (MatMulRank/Solution327.lean)", "MatMulRank.rank_three_two_seven_eq_35"),
]
MAIN_THEOREMS += [(f"{g}: {label}", name) for g, label, name in SKELETON]
# S8-07: one row per statement F-01 to F-25 of the stage-8 skeleton for the family <3,2,5k+2>
# (lean/prosa/s8_familie_bauplan.md, Section 3). sorryAx is expected for every statement whose
# proof (or the proof of a statement it uses) is still open; the summary line SKELETON <3,2,5k+2>
# counts the statements without sorryAx. F-01 and F-02 are already rows of MAIN_THEOREMS (S8-01,
# S8-05) and are not added a second time.
SKELETON_FAMILY = [
    ("F-01", "Glied 3 (3a): dimension bound (star), abstract form (S8KppDimBound.lean)", "YangBounds.S8.kpp_dim_bound"),
    ("F-02", "Glied 3 (3b): (star) for a scaled algorithm (S8KppAnwendung.lean)", "YangBounds.S8.kpp_dim_bound_alg"),
    ("F-03", "Glied 0-a: basics of a scaled algorithm, general m, r (FamBasics.lean)", "YangBounds.Fam.scaled_basics_gen"),
    ("F-04", "Glied 0-b: the spaces J, K', f0(N), V0, general m, r (FamBasics.lean)", "YangBounds.Fam.spaces_gen"),
    ("F-05", "Glied 0-c: Brent groups, general m, r (FamBrent.lean)", "YangBounds.Fam.brent_groups_gen"),
    ("F-06", "Glied 0-d: decomposition, (D'), omega J, general m, r (FamBrent.lean)", "YangBounds.Fam.decomp_gen"),
    ("F-07", "Glied 0-e: the map delta (FamDelta.lean)", "YangBounds.Fam.delta_props"),
    ("F-08", "Glied 1 (1a): frame, general m, r, composition (FamFrame.lean)", "YangBounds.Fam.frame_gen"),
    ("F-09", "Glied 2: residual case of the family (FamRestfall.lean)", "YangBounds.Fam.restfall_fam"),
    ("F-10", "Glied 2: consequences, dimensions of the family (FamRestfall.lean)", "YangBounds.Fam.spaces_fam"),
    ("F-11", "Glied 4: the space V0 (FamV0.lean)", "YangBounds.Fam.V0_fam"),
    ("F-12", "Glied 5: (KS') J30 = delta(f0(N)^3) (FamV0.lean)", "YangBounds.Fam.KS'_fam"),
    ("F-13", "Glied 6 (6a): Theta(J30) in K'' (FamGM.lean)", "YangBounds.Fam.theta_le_fam"),
    ("F-14", "Glied 3 (3c): dim K'' = 15k + 6 (FamGM.lean)", "YangBounds.Fam.kpp_fam"),
    ("F-15", "Glied 6: (GM) for the family (FamGM.lean)", "YangBounds.Fam.satzG_GM_fam"),
    ("F-16", "Glied 7: Satz G (G0) to (G3) for the family (FamSatzG.lean)", "YangBounds.Fam.satzG_G0_G3_fam"),
    ("F-17", "Glied 8: (G4') (FamG4.lean)", "YangBounds.Fam.G4'_fam"),
    ("F-18", "Glied 9: operators tau, nu for the family (FamOperators.lean)", "YangBounds.Fam.operators_fam"),
    ("F-19", "Glied 10: (G21') (FamLocal.lean)", "YangBounds.Fam.local_fam"),
    ("F-20", "Glied 11: core for the family, composition (FamKern.lean)", "YangBounds.Fam.kern_fam"),
    ("F-21", "Glied 1 (1b): no zero forms at length 24k + 10 (FamFrame.lean)", "YangBounds.Fam.no_zero_forms_fam"),
    ("F-22", "Endsatz (E-a): no algorithm of length 24k + 10 over infinite fields, composition (FamEndsatz.lean)", "YangBounds.Fam.no_algorithm_family"),
    ("F-23", "Endsatz (E-b): 24k + 11 <= R<3,2,5k+2>, project definitions, composition (FamEndsatz.lean)", "YangBounds.Fam.lower_bound_family"),
    ("F-24", "Endsatz with the definitions of the statement file, composition (MatMulRank/SolutionFamily.lean)", "MatMulRank.lower_bound_family"),
    ("F-25", "check k = 1: 35 <= R<3,2,7> from F-24, composition (MatMulRank/FamilyCheck.lean)", "MatMulRank.lower_bound_family_check_k_one"),
]
_main_names = {name for _, name in MAIN_THEOREMS}
MAIN_THEOREMS += [(f"{g}: {label}", name) for g, label, name in SKELETON_FAMILY
                  if name not in _main_names]
# S11-04: one row per statement D-01 to D-04 of the stage-11 gate for the family <3,2,5k+3>
# (lean/prosa/s11_familie3_bauplan.md, Sections 6.2 and 8.2; Satz (K) and its parts (K1), (K2),
# (K3)). The summary line SKELETON <3,2,5k+3> counts the statements without sorryAx.
SKELETON_FAMILY3 = [
    ("D-01", "Glied 4: (K1), general m, r (Fam3K1.lean)", "YangBounds.Fam3.k1"),
    ("D-02", "Glied 5: (K2), general m, r (Fam3K2.lean)", "YangBounds.Fam3.k2"),
    ("D-03", "Glied 6: (K3), general m, r (Fam3K3.lean)", "YangBounds.Fam3.k3"),
    ("D-04", "Satz (K), general m, r, composition (Fam3SatzK.lean)", "YangBounds.Fam3.satzK"),
    # S11-06: the statements D-05 to D-13 and D-15 of the stage-11 skeleton (Section 8.2 of the
    # plan). D-14 (the probe, Fam3Probe.lean) is a separate task and adds its own row.
    ("D-05", "Glied 1 (1b): no zero forms for the family (Fam3Frame.lean)", "YangBounds.Fam3.no_zero_forms_fam3"),
    ("D-06", "Glied 2: residual cases of the family (Fam3Restfall.lean)", "YangBounds.Fam3.restfall_fam3"),
    ("D-07", "Glied 3 (3.1): dim J30 + rk L = 2m, general m, r (Fam3J30.lean)", "YangBounds.Fam3.finrank_J30_add_rank_L"),
    ("D-08", "Glied 2 consequences and (3.1): dimensions for the family (Fam3Spaces.lean)", "YangBounds.Fam3.spaces_fam3"),
    ("D-09", "Glied 3: dim K'' = dim K' + dim J30 for the family (Fam3Kpp.lean)", "YangBounds.Fam3.kpp_fam3"),
    ("D-10", "Glied 7 (7a): core for the family, composition (Fam3Kern.lean)", "YangBounds.Fam3.kern_fam3"),
    ("D-11", "Glied 7 (7b): no algorithm of length 24k + 15 over infinite fields, composition (Fam3Endsatz.lean)", "YangBounds.Fam3.no_algorithm_family3"),
    ("D-12", "Glied 7 (7c): 24k + 16 <= R<3,2,5k+3>, project definitions, composition (Fam3Endsatz.lean)", "YangBounds.Fam3.lower_bound_family3"),
    ("D-13", "Endsatz with the definitions of the statement file, composition (MatMulRank/SolutionFamily3.lean)", "MatMulRank.lower_bound_family3"),
    ("D-15", "check k = 2: 64 <= R<3,2,13> from D-13, composition (MatMulRank/Family3Check.lean)", "MatMulRank.lower_bound_family3_check_k_two"),
]
_main_names = {name for _, name in MAIN_THEOREMS}
MAIN_THEOREMS += [(f"{g}: {label}", name) for g, label, name in SKELETON_FAMILY3
                  if name not in _main_names]
# S11-07: the probe D-14 (lean/prosa/s11_familie3_bauplan.md, Section 12): the statement of
# Fam.kern_fam proved a second time from Satz (K), in Fam3Probe.lean.
MAIN_THEOREMS += [("D-14: probe, statement of Fam.kern_fam from Satz (K) (Fam3Probe.lean)",
                   "YangBounds.Fam3.kern_fam_via_K")]
# S12-05: the statements L-01 to L-04 of the stage-12 gate, the building blocks (D1) to (D4)
# for general m, r (lean/prosa/s12_328_bauplan.md, Sections 4 and 9.3), in R328D.lean.
MAIN_THEOREMS += [
    ("L-01: (D1), dim D + |Y| = 2 dim K', general m, r (R328D.lean)", "YangBounds.R328.d1"),
    ("L-02: (D2), F_lambda(h) in D, general m, r (R328D.lean)", "YangBounds.R328.d2"),
    ("L-03: (D3), c^2 h = c u + l g - g', general m, r (R328D.lean)", "YangBounds.R328.d3"),
    ("L-04: (D4), multiplication by c, c^2 injective on D_N, general m, r (R328D.lean)", "YangBounds.R328.d4"),
]
# S12-06: stage 12, gate item 3, L-05 (E0) and L-06 (side case dim V_0 = 0 for <3,2,8>,
# length 39), lean/prosa/s12_328_bauplan.md, Section 9.3.
MAIN_THEOREMS += [
    ("L-05: (E0), |Y| = 2 dim K' implies 3 dim f0(N) <= m, general m, r (R328E0.lean)",
     "YangBounds.R328.e0"),
    ("L-06: side case dim V_0 = 0 excluded for <3,2,8>, length 39 (R328E0.lean)",
     "YangBounds.R328.nebenfall_V0"),
]
# S12-07: the gate statements L-07 (E1) and L-08 (side case |Y| = 29) of stage 12
# (lean/prosa/s12_328_bauplan.md, Section 9.3), in R328E1.lean.
MAIN_THEOREMS += [("L-07: (E1), general m, r (R328E1.lean)", "YangBounds.R328.e1"),
                  ("L-08: side case |Y| = 29 for <3,2,8> (R328E1.lean)",
                   "YangBounds.R328.nebenfall_Y29")]
# S12-10: the stage-12 skeleton for <3,2,8>, statements L-01 to L-35 of
# lean/prosa/s12_328_bauplan.md (Section 11.2) and L-36 (step (5R.2) with the corrected
# quantifier, addendum to Section 6.2 of the plan). The summary line SKELETON <3,2,8> counts the
# statements without sorryAx. Rows L-01 to L-08 are already listed above and not repeated.
SKELETON_328 = [
    ("L-01", "(D1) (R328D.lean)", "YangBounds.R328.d1"),
    ("L-02", "(D2) (R328D.lean)", "YangBounds.R328.d2"),
    ("L-03", "(D3) (R328D.lean)", "YangBounds.R328.d3"),
    ("L-04", "(D4) (R328D.lean)", "YangBounds.R328.d4"),
    ("L-05", "(E0) (R328E0.lean)", "YangBounds.R328.e0"),
    ("L-06", "side case dim V_0 = 0 (R328E0.lean)", "YangBounds.R328.nebenfall_V0"),
    ("L-07", "(E1) (R328E1.lean)", "YangBounds.R328.e1"),
    ("L-08", "side case |Y| = 29 (R328E1.lean)", "YangBounds.R328.nebenfall_Y29"),
    ("L-09", "(5R.1), (5R.3): numerator of b_0(t) - b_0(t') is a nonzero polynomial function (R328Frame.lean)", "YangBounds.R328.pair_b0"),
    ("L-10", "(5R): frame with (SC), (SN2), (FE), (FB) (R328Frame.lean)", "YangBounds.R328.frame_b0"),
    ("L-11", "(5.1): fibres in Y or in Omega, alpha constant on fibres in Omega (R328Fasern.lean)", "YangBounds.R328.fibers_YO"),
    ("L-12", "(5.2): equality case of (K2) on fibres in Y (R328Fasern.lean)", "YangBounds.R328.k2_eq_fiber"),
    ("L-13", "(5.3): D = U x U (R328Fasern.lean)", "YangBounds.R328.dsp_eq_prod"),
    ("L-14", "(5.5): Theta(J30) in K^Omega (R328Raeume.lean)", "YangBounds.R328.Z_le_KOn_Om"),
    ("L-15", "(5.6): K^Omega in K'' (R328Fasern.lean)", "YangBounds.R328.KOn_Om_le_Kpp"),
    ("L-16", "(5.7): K^Omega in U + Z (R328Raeume.lean)", "YangBounds.R328.KOn_Om_le_U_sup_Z"),
    ("L-17", "(5.8): J30 = delta(D_N^3) (R328Raeume.lean)", "YangBounds.R328.J30_eq_delta"),
    ("L-18", "(5.9): D_N = V_0 + a_1 V_0 + a_2 V_0 (R328Raeume.lean)", "YangBounds.R328.f0N_eq_subP1"),
    ("L-19", "(5.10): chi_T Z in chi_T V_0 (R328Einschr.lean)", "YangBounds.R328.chi_Z_le"),
    ("L-20", "(5.11): chi_T V_0 in chi_T U (R328Einschr.lean)", "YangBounds.R328.chi_V0_le"),
    ("L-21", "(5.16): pencil lemma (R328Buendel.lean)", "YangBounds.R328.pencil"),
    ("L-22", "(5.14): F_lambda linear in lambda (R328Einschr.lean)", "YangBounds.R328.fl_linear"),
    ("L-23", "(5.17): key step (R328Einschr.lean)", "YangBounds.R328.key_zero"),
    ("L-24", "(5.0): numbers in the main case |Y| = 28 (R328HauptDaten.lean)", "YangBounds.R328.haupt_data"),
    ("L-25", "(5.4), (5.12): U = K x, x nonzero on Omega, singleton fibres (R328HauptDaten.lean)", "YangBounds.R328.haupt_support"),
    ("L-26", "(5.13), (5.15): the pencil X R - S (R328HauptBuendel.lean)", "YangBounds.R328.haupt_pencil"),
    ("L-27", "(5H): main case |Y| = 28 impossible (R328Haupt.lean)", "YangBounds.R328.haupt"),
    ("L-28", "(6a): core with (FB), composition (R328Kern.lean)", "YangBounds.R328.kern_328"),
    ("L-29", "(6b): core over infinite fields, composition (R328Endsatz.lean)", "YangBounds.R328.kern_328_infinite"),
    ("L-30", "(6c): no algorithm of length 39 over infinite fields, composition (R328Endsatz.lean)", "YangBounds.R328.no_algorithm_328"),
    ("L-31", "(6d): 40 <= R<3,2,8>, composition (R328Endsatz.lean)", "YangBounds.R328.lower_bound_328"),
    ("L-32", "(7b): R<3,2,8> <= 40 (Upper3x2x8.lean)", "YangBounds.Upper3x2x8.rank_three_two_eight_le_40"),
    ("L-33", "Endsatz R<3,2,8> = 40, project definitions, composition (R328Endsatz.lean)", "YangBounds.R328.rank_eq_40"),
    ("L-34", "Endsatz with the definitions of the statement file, composition (MatMulRank/Solution328.lean)", "MatMulRank.rank_three_two_eight_eq_40"),
    ("L-35", "addendum 24k + 16 <= R<3,2,5k+3> for k >= 1, composition (R328Zusatz.lean)", "YangBounds.R328.lower_bound_family3_ge_one"),
    ("L-36", "(5R.2), corrected quantifier: b_0 after change of basis under (SN1) (R328Frame.lean)", "YangBounds.R328.b0_change"),
]
_main_names = {name for _, name in MAIN_THEOREMS}
MAIN_THEOREMS += [(f"{g}: {label}", name) for g, label, name in SKELETON_328
                  if name not in _main_names]
# S13-R1-A: stage 13, the final theorem 402 m <= 83 R<3,2,m> (SlopeKappa.lean) and its form with
# the definitions of the statement file (MatMulRank/SolutionSlope40283.lean). The two theorems
# carried along as intermediate statements (protocol 0.15, stage 13) are listed too; they get
# no status of their own.
_main_names = {name for _, name in MAIN_THEOREMS}
MAIN_THEOREMS += [(label, name) for label, name in [
    ("S13: final theorem 402 m <= 83 R<3,2,m>, project definitions (SlopeKappa.lean)",
     "YangBounds.lower_bound_slope_402_83"),
    ("S13: final theorem with the definitions of the statement file (MatMulRank/SolutionSlope40283.lean)",
     "MatMulRank.rank_three_two_slope_402_83"),
    ("S13: intermediate statement 150 m <= 31 R<3,2,m> (SlopeRestProfiles.lean)",
     "YangBounds.lower_bound_slope_150_31"),
    ("S13: intermediate statement Yang + 1 for m >= 17 (SlopeTwentyOne.lean)",
     "YangBounds.lower_bound_yang_plus_one_seventeen_all"),
] if name not in _main_names]
# S14-R1-A: stage 14 (protocol 0.16), gate item 1: the project theorem behind the slope
# 1647/340 (SlopePairSpace.lean) and the bundle theorem Yang + 1 for m >= 12
# (MatMulRank/YangPlusOneBundle.lean); then the two final theorems with the definitions of the
# statement file (MatMulRank/SolutionBundle.lean). Intermediate statements get no status.
_main_names = {name for _, name in MAIN_THEOREMS}
MAIN_THEOREMS += [(label, name) for label, name in [
    ("S14: slope 1647 m <= 340 R<3,2,m>, project definitions (SlopePairSpace.lean)",
     "YangBounds.lower_bound_slope_1647_340"),
    ("S14: Yang + 1 for m >= 12, bundle theorem (MatMulRank/YangPlusOneBundle.lean)",
     "MatMulRank.yang_plus_one_from_twelve"),
    ("S14: final theorem Yang + 1 for m >= 12 with the definitions of the statement file (MatMulRank/SolutionBundle.lean)",
     "MatMulRank.rank_three_two_yang_plus_one"),
    ("S14: final theorem 1647 m <= 340 R<3,2,m> with the definitions of the statement file (MatMulRank/SolutionBundle.lean)",
     "MatMulRank.rank_three_two_slope_1647_340"),
] if name not in _main_names]
# S15-R1-A: stage 15 (protocol 0.17), gate item 1: the project theorem 63 m <= 13 R<3,2,m> over
# every field (SlopeSixtyThreeFinal.lean). The other three rows are intermediate statements that
# come along with the six ported files; two of them assume 2 != 0 and hold only under that
# hypothesis. None of them gets a status of its own.
_main_names = {name for _, name in MAIN_THEOREMS}
MAIN_THEOREMS += [(label, name) for label, name in [
    ("S15: slope 63 m <= 13 R<3,2,m>, every field, project definitions (SlopeSixtyThreeFinal.lean)",
     "YangBounds.lower_bound_slope_63_13"),
    ("S15: intermediate statement, algorithm length, every field (SlopeSixtyThreeFinal.lean)",
     "YangBounds.slope_63_13_algorithm_length"),
    ("S15: intermediate statement, only under the hypothesis 2 != 0 (SlopeSixtyThree.lean)",
     "YangBounds.lower_bound_slope_63_13_ne_two"),
    ("S15: intermediate statement, algorithm length, only under the hypothesis 2 != 0 (SlopeSixtyThree.lean)",
     "YangBounds.slope_63_13_algorithm_length_ne_two"),
] if name not in _main_names]
# S16-01: stage 16 (protocol 0.20): the project theorems of the ported files that the nine
# theorems of MatMulRank/SolutionPappus.lean use. They come along as intermediate statements
# and get no status of their own; the solution module itself is checked in a separate file
# (`gen-check ... s16`). Two of them assume 2 != 0 or the characteristic 2 and hold only under
# that hypothesis; three assume a field element other than 0 and 1.
_main_names = {name for _, name in MAIN_THEOREMS}
MAIN_THEOREMS += [(label, name) for label, name in [
    ("S16: intermediate statement, 165 m <= 34 R<3,2,m>, every field (Slope165.lean)",
     "YangBounds.lower_bound_slope_165_34_all"),
    ("S16: intermediate statement, 165 m <= 34 R<3,2,m>, only under CharP K 2 (Slope165.lean)",
     "YangBounds.lower_bound_slope_165_34"),
    ("S16: intermediate statement, 1626 m <= 335 R<3,2,m>, only under 2 != 0 (Slope558.lean)",
     "YangBounds.lower_bound_slope_1626_335"),
    ("S16: intermediate statement, R<3,2,16> = 79, every field (PappusBinary16.lean)",
     "MatMulRank.Pappus.rank16"),
    ("S16: intermediate statement, R<3,2,13> = 64, only under a third element (PappusRank13.lean)",
     "MatMulRank.Pappus.rank13_of_third"),
    ("S16: intermediate statement, R<3,2,14> = 69, only under a third element (PappusRank14.lean)",
     "MatMulRank.Pappus.rank14_of_third"),
    ("S16: intermediate statement, R<3,2,15> = 74 and R<3,2,16> = 79, only under a third element (PappusParameter.lean)",
     "MatMulRank.Pappus.ranks_of_third"),
    ("S16: intermediate statement, R<3,2,m> <= 5m - m/16 for m >= 3, every field (PappusFloor16.lean)",
     "MatMulRank.Pappus.upper_bound_floor16"),
    ("S16: intermediate statement, R<3,2,m> <= 5m - 2m/25 for m >= 3, only under a third element (PappusAsymptotic.lean)",
     "MatMulRank.Pappus.upper_bound_floor25"),
    ("S16: intermediate statement, R<3,2,25> <= 123, only under a third element (PappusLift25.lean)",
     "MatMulRank.Pappus.rank25_upper_of_third"),
    ("S16: intermediate statement, R<3,2,99> <= 486, only under a third element (KernsatzEnd.lean)",
     "MatMulRank.Kernsatz.tensorRank_3_2_99_le"),
    ("S16: intermediate statement, R<3,2,m>/m tends to rankSlope K, every field (PappusAsymptotic.lean)",
     "MatMulRank.Pappus.tendsto_rankSlope"),
] if name not in _main_names]
# S17-01: stage 17 (protocol 0.21): the project theorems of the ported files that the five
# theorems of MatMulRank/SolutionPlusOne.lean use. They come along as intermediate statements
# and get no status of their own; the solution module itself is checked in a separate file
# (`gen-check ... s17`). One of them assumes 2 != 0 and holds only under that hypothesis.
_main_names = {name for _, name in MAIN_THEOREMS}
MAIN_THEOREMS += [(label, name) for label, name in [
    ("S17: intermediate statement, (n+2)m + n - 2 <= R<n,2,m> for 5 <= n <= m, every field (RectEnd.lean)",
     "YangBounds.Rect.rectangle_rank_ge"),
    ("S17: intermediate statement, 6m + 2 <= R<4,2,m> for m >= 6, every field (N4Small.lean)",
     "YangBounds.N4.n4_rank_ge_six"),
    ("S17: intermediate statement, 32 <= R<4,2,5>, every field (C425End.lean)",
     "YangBounds.C425.n425_rank_ge_final"),
    ("S17: intermediate statement, (n+p)m + n - 1 <= R<n,p,m> for 4 <= n <= m, p >= 3, every field (PlusOneEnd.lean)",
     "YangBounds.PlusOne.stapleton_rank_ge"),
    ("S17: intermediate statement, 6m + 2 <= R<3,3,m> for m >= 5, every field (ThreeThreeDichotomy.lean)",
     "YangBounds.ThreeThree.three_three_rank_ge_five"),
    ("S17: intermediate statement, R<4,2,5> <= 32, only under 2 != 0 (Upper4x2x5.lean)",
     "YangBounds.Upper4x2x5.rank_four_two_five_le_32"),
] if name not in _main_names]
# S18-01: stage 18 (protocol 0.22): the project theorems that the theorem of
# MatMulRank/SolutionRankNine.lean uses, from the ported files and from YangBounds/Upper3x2x9.lean
# (main tree since stage 16). They come along as intermediate statements and get no status of
# their own; the solution module itself is checked in a separate file (`gen-check ... s18`).
# One of them assumes 2 != 0, one assumes NoCaseA for RatFunc K.
_main_names = {name for _, name in MAIN_THEOREMS}
MAIN_THEOREMS += [(label, name) for label, name in [
    ("S18: intermediate statement, R<3,2,9> <= 45, every field (Upper3x2x9.lean)",
     "YangBounds.Upper3x2x9.rank_three_two_nine_le_45"),
    ("S18: intermediate statement, 45 <= R<3,2,9>, only under 2 != 0 (SmallRanksNine.lean)",
     "YangBounds.rank_3_2_9"),
    ("S18: intermediate statement, 45 <= R<3,2,9>, only under NoCaseA (RatFunc K) (NineShortAnyChar.lean)",
     "YangBounds.rank_3_2_9_of_noCaseA"),
    ("S18: intermediate statement, NoCaseA k for CharP k 2 (RankNineAllO.lean)",
     "YangBounds.noCaseA_charTwo"),
    ("S18: intermediate statement, 45 <= R<3,2,9>, every field (RankNineAllO.lean)",
     "YangBounds.rank_3_2_9_all"),
    ("S18: intermediate statement, R<3,2,9> = 45, every field, package name (RankNineAllO.lean)",
     "MatMulRank.rank_three_two_nine_eq_all"),
] if name not in _main_names]
# S6-28: the final theorem of stage 6 and the project theorems behind it, reported once more
# by name in a block of their own (summary line FINAL <3,2,7>). All four are also rows above.
FINAL_327 = [
    "MatMulRank.rank_three_two_seven_eq_35",
    "YangBounds.K327.rank_eq_35",
    "YangBounds.K327.lower_bound_35",
    "YangBounds.Upper3x2x7.rank_three_two_seven_le_35",
]
# S5-14: the Challenge contains one deliberate `sorry` (the theorem Palomar asks to prove,
# CONTRIBUTING.md: "Deliberate holes in Challenge declarations are allowed"). It is listed
# separately and not counted as an open proof. The Challenge is not imported by the axiom
# check because it declares the same theorem name as the Solution.
# S6-04: the statement file for <3,2,7> (MatMulRank/Challenge327.lean, task S6-02) has the
# same kind of deliberate hole and is treated the same way; its Solution is
# MatMulRank/Solution327.lean. Every other `sorry` (in particular those of the skeleton) is
# counted and listed as open.
# S8-04: the statement file for the family <3,2,5k+2> (MatMulRank/ChallengeFamily.lean) has
# the same kind of deliberate hole and is treated the same way. S8-07: its Solution module is
# MatMulRank/SolutionFamily.lean. S8-19: its comparator configuration is
# lean/comparatorFamily.json (checked in comparator.yml, not by this script).
# S11-05: the statement file for the family <3,2,5k+3> (MatMulRank/ChallengeFamily3.lean) has
# the same kind of deliberate hole and is treated the same way.
# S12-04: the statement file for <3,2,8> (MatMulRank/Challenge328.lean) has the same kind of
# deliberate hole and is treated the same way.
CHALLENGE_FILES = ["MatMulRank/Challenge.lean", "MatMulRank/Challenge327.lean",
                   "MatMulRank/ChallengeFamily.lean", "MatMulRank/ChallengeFamily3.lean",
                   "MatMulRank/Challenge328.lean",
                   # S13-R1-A: the statement file of stage 13, same kind of deliberate hole.
                   "MatMulRank/ChallengeSlope40283.lean",
                   # S14-R1-A: the statement file of stage 14, two deliberate holes.
                   "MatMulRank/ChallengeBundle.lean",
                   # S15-R1-A: the statement file of stage 15 (S15-R1-B), two deliberate holes.
                   "MatMulRank/ChallengeBundle6313.lean",
                   # S16-01: the statement file of stage 16, nine deliberate holes.
                   "MatMulRank/ChallengePappus.lean",
                   # S17-01: the statement file of stage 17, five deliberate holes.
                   "MatMulRank/ChallengePlusOne.lean",
                   # S18-01: the statement file of stage 18, one deliberate hole.
                   "MatMulRank/ChallengeRankNine.lean"]
# S8-07: the Solution module of the family statement and the check k = 1.
SOLUTION_MODULES = ["MatMulRank.Definitions", "MatMulRank.Solution", "MatMulRank.Solution327",
                    "MatMulRank.SolutionFamily", "MatMulRank.FamilyCheck",
                    # S11-06: the Solution module of the family statement <3,2,5k+3> and the
                    # check k = 2.
                    "MatMulRank.SolutionFamily3", "MatMulRank.Family3Check",
                    # S12-10: the Solution module of the statement <3,2,8>.
                    "MatMulRank.Solution328",
                    # S13-R1-A: the Solution module of the statement of stage 13.
                    "MatMulRank.SolutionSlope40283",
                    # S14-R1-A: the bundle theorem and the Solution module of stage 14.
                    "MatMulRank.YangPlusOneBundle", "MatMulRank.SolutionBundle"]
STANDARD = {"propext", "Classical.choice", "Quot.sound"}
# S15-R1-A (protocol 0.17, stage 15; requirement 2 of the repository owner's start message):
# MatMulRank.SolutionBundle and the stage-15 solution module MatMulRank.SolutionBundle6313 both
# declare MatMulRank.rank_three_two_yang_plus_one, so no generated file may import both. The
# stage-15 solution module is therefore NOT in SOLUTION_MODULES (the main check, which imports
# MatMulRank.SolutionBundle). It is checked in a separate file, `gen-check LEAN_DIR OUT s15`,
# which imports only the modules in SOLUTION_MODULES_S15 and reports MAIN_THEOREMS_S15.
# `import-guard FILE...` fails if any of the given files imports both modules of a pair below;
# gen-check applies the same test to the file it writes.
# The two statement files of stages 14 and 15 declare the same two names as their solution
# modules (and MatMulRank.rank_three_two_yang_plus_one both), so every pair of these four
# modules is excluded. The statement files are never imported by any generated check.
_YANG_PLUS_ONE_MODULES = ["MatMulRank.SolutionBundle", "MatMulRank.SolutionBundle6313",
                          "MatMulRank.ChallengeBundle", "MatMulRank.ChallengeBundle6313"]
EXCLUSIVE_IMPORTS = [(a, b) for i, a in enumerate(_YANG_PLUS_ONE_MODULES)
                     for b in _YANG_PLUS_ONE_MODULES[i + 1:]]
# S16-01 (protocol 0.20, stage 16; task S16-01, step 6): the stage-16 solution module
# MatMulRank.SolutionPappus is never imported together with another statement or solution file.
# It declares the nine names of MatMulRank.ChallengePappus. Excepted are only the modules it
# needs itself: MatMulRank.Definitions (the shared definitions) and MatMulRank.Solution (the
# bridge MatMulRank.tensorRank_eq_yangBounds, as in the solution files of stages 14 and 15),
# and MatMulRank.YangPlusOneBundle, which ported files import.
S16_SOLUTION_MODULE = "MatMulRank.SolutionPappus"
_OTHER_STATEMENT_AND_SOLUTION_MODULES = [
    "MatMulRank.ChallengePappus", "MatMulRank.Challenge", "MatMulRank.Challenge327",
    "MatMulRank.Challenge328", "MatMulRank.ChallengeFamily", "MatMulRank.ChallengeFamily3",
    "MatMulRank.ChallengeSlope40283", "MatMulRank.ChallengeBundle", "MatMulRank.ChallengeBundle6313",
    "MatMulRank.Solution327", "MatMulRank.Solution328", "MatMulRank.SolutionFamily",
    "MatMulRank.SolutionFamily3", "MatMulRank.FamilyCheck", "MatMulRank.Family3Check",
    "MatMulRank.SolutionSlope40283", "MatMulRank.SolutionBundle", "MatMulRank.SolutionBundle6313"]
EXCLUSIVE_IMPORTS += [(S16_SOLUTION_MODULE, b) for b in _OTHER_STATEMENT_AND_SOLUTION_MODULES]
# S17-01 (protocol 0.21, stage 17; task S17-01, step 6): the stage-17 solution module
# MatMulRank.SolutionPlusOne is never imported together with another statement or solution file.
# It declares the five names of MatMulRank.ChallengePlusOne. Excepted are, as in stage 16, only
# MatMulRank.Definitions, MatMulRank.Solution (the bridge MatMulRank.tensorRank_eq_yangBounds)
# and MatMulRank.YangPlusOneBundle. The stage-16 statement file is excluded together with the
# stage-17 solution module (the stage-16 solution module is already in the list).
S17_SOLUTION_MODULE = "MatMulRank.SolutionPlusOne"
EXCLUSIVE_IMPORTS += [(S17_SOLUTION_MODULE, b) for b in
                      ["MatMulRank.ChallengePlusOne", S16_SOLUTION_MODULE]
                      + _OTHER_STATEMENT_AND_SOLUTION_MODULES]
EXCLUSIVE_IMPORTS += [(S16_SOLUTION_MODULE, "MatMulRank.ChallengePlusOne")]
# S18-01 (protocol 0.22, stage 18; task S18-01, step 7): the stage-18 solution module
# MatMulRank.SolutionRankNine is never imported together with another statement or solution file.
# It declares the name of MatMulRank.ChallengeRankNine. Excepted are, as in stages 16 and 17,
# only MatMulRank.Definitions, MatMulRank.Solution (the bridge MatMulRank.tensorRank_eq_yangBounds,
# also imported by the ported YangBounds/RankNineAllO.lean) and MatMulRank.YangPlusOneBundle.
# The stage-18 statement file is excluded together with the solution modules of stages 16 and 17.
S18_SOLUTION_MODULE = "MatMulRank.SolutionRankNine"
EXCLUSIVE_IMPORTS += [(S18_SOLUTION_MODULE, b) for b in
                      ["MatMulRank.ChallengeRankNine", S16_SOLUTION_MODULE, S17_SOLUTION_MODULE,
                       "MatMulRank.ChallengePlusOne"]
                      + _OTHER_STATEMENT_AND_SOLUTION_MODULES]
EXCLUSIVE_IMPORTS += [(a, "MatMulRank.ChallengeRankNine")
                      for a in [S16_SOLUTION_MODULE, S17_SOLUTION_MODULE]]
S15_SOLUTION_FILE = "MatMulRank/SolutionBundle6313.lean"
SOLUTION_MODULES_S15 = ["MatMulRank.Definitions", "YangBounds.SlopeSixtyThreeFinal",
                        "MatMulRank.SolutionBundle6313"]
MAIN_THEOREMS_S15 = [
    ("S15: slope 63 m <= 13 R<3,2,m>, every field, project definitions (SlopeSixtyThreeFinal.lean)",
     "YangBounds.lower_bound_slope_63_13"),
    ("S15: Yang + 1 for m >= 12, bundle theorem (MatMulRank/YangPlusOneBundle.lean)",
     "MatMulRank.yang_plus_one_from_twelve"),
    ("S15: Yang + 1 for m >= 12 with the definitions of the statement file (MatMulRank/SolutionBundle6313.lean)",
     "MatMulRank.rank_three_two_yang_plus_one"),
    ("S15: slope 63 m <= 13 R<3,2,m> with the definitions of the statement file (MatMulRank/SolutionBundle6313.lean)",
     "MatMulRank.rank_three_two_slope_63_13"),
]

S16_SOLUTION_FILE = "MatMulRank/SolutionPappus.lean"
SOLUTION_MODULES_S16 = ["MatMulRank.Definitions", "MatMulRank.SolutionPappus"]
MAIN_THEOREMS_S16 = [
    ("S16: R<3,2,16> = 79, every field", "MatMulRank.rank_16"),
    ("S16: R<3,2,13> = 64, R<3,2,14> = 69, R<3,2,15> = 74, under a third element",
     "MatMulRank.ranks_13_to_15"),
    ("S16: R<3,2,m> <= 5m - m/16 for m >= 3, every field", "MatMulRank.upper_floor16"),
    ("S16: R<3,2,m> <= 5m - 2m/25 for m >= 3, under a third element", "MatMulRank.upper_floor25"),
    ("S16: 165 m <= 34 R<3,2,m>, every field", "MatMulRank.lower_all"),
    ("S16: 1626 m <= 335 R<3,2,m>, under 2 != 0", "MatMulRank.lower_ne_two"),
    ("S16: 122 <= R<3,2,25> <= 123, under a third element", "MatMulRank.rank_25_bounds"),
    ("S16: 481 <= R<3,2,99> <= 486, under a third element", "MatMulRank.rank_99_bounds"),
    ("S16: limit of R<3,2,m>/m with its bounds, every field", "MatMulRank.limit_bounds"),
]

S17_SOLUTION_FILE = "MatMulRank/SolutionPlusOne.lean"
SOLUTION_MODULES_S17 = ["MatMulRank.Definitions", "MatMulRank.SolutionPlusOne"]
MAIN_THEOREMS_S17 = [
    ("S17: (n+2)m + n - 2 <= R<n,2,m> for 4 <= n <= m, every field",
     "MatMulRank.yang_plus_one_all"),
    ("S17: (n+p)m + n - 1 <= R<n,p,m> for 4 <= n <= m, p >= 3, every field",
     "MatMulRank.stapleton_plus_one_all"),
    ("S17: (n+p)m + n - 2 + [p >= 3] <= R<n,p,m> for 4 <= n <= m, p >= 2, every field",
     "MatMulRank.plus_one_bundle"),
    ("S17: 6m + 2 <= R<3,3,m> for m >= 5, every field",
     "MatMulRank.three_three_plus_one_ge_five"),
    ("S17: R<4,2,5> = 32, under 2 != 0", "MatMulRank.rank_four_two_five_eq_32"),
]

S18_SOLUTION_FILE = "MatMulRank/SolutionRankNine.lean"
SOLUTION_MODULES_S18 = ["MatMulRank.Definitions", "MatMulRank.SolutionRankNine"]
MAIN_THEOREMS_S18 = [
    ("S18: R<3,2,9> = 45, every field", "MatMulRank.rank_three_two_nine_eq_45_all"),
]


def summary(text: str) -> None:
    path = os.environ.get("GITHUB_STEP_SUMMARY")
    if path:
        with open(path, "a", encoding="utf-8") as f:
            f.write(text + "\n")


def modules(lean_dir: Path) -> list[str]:
    # The root module `YangBounds` is not a build target (lakefile glob
    # `YangBounds.+` covers only submodules), so import every submodule instead.
    mods = []
    for p in sorted((lean_dir / "YangBounds").rglob("*.lean")):
        rel = p.relative_to(lean_dir).with_suffix("")
        mods.append(".".join(rel.parts))
    return mods + SOLUTION_MODULES


def imported_modules(text: str) -> set[str]:
    """Module names of all `import` / `public import` lines of a Lean file."""
    mods = set()
    for line in text.splitlines():
        m = re.match(r"\s*(?:public\s+)?(?:meta\s+)?import\s+(.*)$", line)
        if m:
            mods.update(m.group(1).split())
    return mods


def exclusive_violations(mods: set[str]) -> list[tuple[str, str]]:
    return [(a, b) for a, b in EXCLUSIVE_IMPORTS if a in mods and b in mods]


def import_guard(files: list[Path]) -> None:
    fail = False
    for f in files:
        bad = exclusive_violations(imported_modules(f.read_text(encoding="utf-8")))
        for a, b in bad:
            print(f"::error file={f}::imports both {a} and {b}")
            print(f"IMPORT-GUARD|{f}|{a} + {b}|BOTH")
            fail = True
        if not bad:
            print(f"IMPORT-GUARD|{f}|OK")
    if fail:
        sys.exit(1)


def gen_check(lean_dir: Path, out: Path, which: str = "main") -> None:
    if which == "main":
        mods, theorems = modules(lean_dir), MAIN_THEOREMS
    elif which == "s15":
        mods, theorems = list(SOLUTION_MODULES_S15), MAIN_THEOREMS_S15
    elif which == "s16":
        mods, theorems = list(SOLUTION_MODULES_S16), MAIN_THEOREMS_S16
    elif which == "s17":
        mods, theorems = list(SOLUTION_MODULES_S17), MAIN_THEOREMS_S17
    elif which == "s18":
        mods, theorems = list(SOLUTION_MODULES_S18), MAIN_THEOREMS_S18
    else:
        sys.exit(f"unknown check set {which}")
    bad = exclusive_violations(set(mods))
    if bad:
        sys.exit(f"gen-check {which}: would import both modules of {bad}")
    lines = [f"import {m}" for m in mods]
    lines += ["", "open Lean Elab Command", "", "run_cmd do", "  let env ← getEnv"]
    for _, name in theorems:
        lines += [
            f"  if env.contains `{name} then",
            f"    elabCommand (← `(#print axioms $(mkIdent `{name})))",
            f"    let axs ← collectAxioms `{name}",
            f"    logInfo m!\"AXIOM-RESULT|{name}|{{\", \".intercalate (axs.toList.map toString)}}\"",
            "  else",
            f"    logInfo m!\"AXIOM-RESULT|{name}|MISSING\"",
        ]
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(out.read_text(encoding="utf-8"))


def strip_comments(src: str) -> str:
    """Remove Lean comments (nested block comments and line comments) and
    string literals, keeping newlines so that line numbers stay correct."""
    out, i, depth, n = [], 0, 0, len(src)
    while i < n:
        two = src[i:i + 2]
        if depth == 0 and two == "--":
            j = src.find("\n", i)
            j = n if j < 0 else j
            i = j
            continue
        if two == "/-":
            depth += 1
            i += 2
            continue
        if depth > 0 and two == "-/":
            depth -= 1
            i += 2
            continue
        if depth == 0 and src[i] == '"':
            j = i + 1
            while j < n and src[j] != '"':
                j += 2 if src[j] == "\\" else 1
            i = j + 1
            continue
        ch = src[i]
        out.append(ch if (depth == 0 or ch == "\n") else " ")
        i += 1
    return "".join(out)


def sorry_report(lean_dir: Path, build_log: Path) -> None:
    log = build_log.read_text(encoding="utf-8", errors="replace")
    warns, intended = [], []
    for line in log.splitlines():
        if "declaration uses 'sorry'" in line or "declaration uses `sorry`" in line:
            m = re.search(r"([\w./-]+\.lean):(\d+):(\d+)", line)
            loc = f"lean/{os.path.normpath(m.group(1))}:{m.group(2)}" if m else line.strip()
            is_challenge = any(loc.startswith(f"lean/{c}:") for c in CHALLENGE_FILES)
            target = intended if is_challenge else warns
            if loc not in target:
                target.append(loc)
    tokens, intended_tokens = [], []
    files = (list(lean_dir.glob("*.lean")) + list((lean_dir / "YangBounds").rglob("*.lean"))
             + list((lean_dir / "MatMulRank").rglob("*.lean")))
    for p in sorted(files):
        code = strip_comments(p.read_text(encoding="utf-8"))
        rel = p.relative_to(lean_dir).as_posix()
        for k, line in enumerate(code.splitlines(), 1):
            if re.search(r"(?<![\w.'])sorry(?![\w'])", line):
                (intended_tokens if rel in CHALLENGE_FILES else tokens).append(f"lean/{rel}:{k}")
    print("=" * 72)
    print(f"SORRY: {len(warns)} declaration(s) with 'declaration uses sorry' in the build log")
    for w in warns:
        print(f"  {w}")
    print(f"SORRY: {len(tokens)} 'sorry' token(s) in the sources outside comments")
    for t in tokens:
        print(f"  {t}")
    print(f"INTENDED: {len(intended)} declaration(s) and {len(intended_tokens)} token(s) in the "
          f"statement files ({', '.join(CHALLENGE_FILES)}), deliberate holes, not counted above")
    for t in intended + intended_tokens:
        print(f"  {t}")
    print("=" * 72)
    for w in warns:
        print(f"::warning::declaration uses sorry: {w}")
    md = [f"### `sorry`: {len(warns)} declaration(s) in build, {len(tokens)} token(s) in sources", ""]
    if warns:
        md += ["Build warnings `declaration uses 'sorry'`:", ""] + [f"- `{w}`" for w in warns] + [""]
    if tokens:
        md += ["`sorry` in sources (outside comments):", ""] + [f"- `{t}`" for t in tokens] + [""]
    md += ["Deliberate holes of the statement files ("
           + ", ".join(f"`lean/{c}`" for c in CHALLENGE_FILES) + "), not counted: "
           f"{len(intended)} declaration(s), {len(intended_tokens)} token(s).", ""]
    if intended or intended_tokens:
        md += [f"- `{t}`" for t in intended + intended_tokens] + [""]
    summary("\n".join(md))


def sorry_strict(lean_dir: Path, build_log: Path) -> None:
    """S16-01: no `sorry` outside the statement files, in the build log or in the sources."""
    log = build_log.read_text(encoding="utf-8", errors="replace")
    bad = []
    for line in log.splitlines():
        if "declaration uses 'sorry'" in line or "declaration uses `sorry`" in line:
            m = re.search(r"([\w./-]+\.lean):(\d+):(\d+)", line)
            rel = os.path.normpath(m.group(1)) if m else None
            if rel is None or rel not in CHALLENGE_FILES:
                bad.append(f"build log: {line.strip()}")
    files = (list(lean_dir.glob("*.lean")) + list((lean_dir / "YangBounds").rglob("*.lean"))
             + list((lean_dir / "MatMulRank").rglob("*.lean")))
    for p in sorted(files):
        rel = p.relative_to(lean_dir).as_posix()
        if rel in CHALLENGE_FILES:
            continue
        code = strip_comments(p.read_text(encoding="utf-8"))
        for k, line in enumerate(code.splitlines(), 1):
            if re.search(r"(?<![\w.'])sorry(?![\w'])", line):
                bad.append(f"source: lean/{rel}:{k}")
    for b in bad:
        print(f"::error::sorry outside the statement files: {b}")
    print(f"SORRY-STRICT|{'OK' if not bad else 'FAILED'}|{len(bad)} occurrence(s) outside the statement files")
    if bad:
        sys.exit(1)


def palomar_rules(root: Path) -> None:
    """S16-01: module header and at most 10000 physical lines for every regular .lean file of
    the repository; no `native_decide` and no `axiom` declaration in the Lean sources of lean/."""
    bad = []
    n = 0
    longest = (0, "")
    skip = {".git", ".lake", "lake-packages"}
    for p in sorted(root.rglob("*.lean")):
        rel = p.relative_to(root)
        if any(part in skip for part in rel.parts) or not p.is_file() or p.is_symlink():
            continue
        n += 1
        raw = p.read_bytes()
        lines = raw.splitlines()
        if len(lines) > longest[0]:
            longest = (len(lines), rel.as_posix())
        first = lines[0].decode("utf-8", errors="replace").strip() if lines else ""
        if first != "module":
            bad.append(f"{rel.as_posix()}: first line is not `module`")
        if len(lines) > 10000:
            bad.append(f"{rel.as_posix()}: {len(lines)} physical lines (more than 10000)")
        if rel.parts[0] == "lean":
            code = strip_comments(raw.decode("utf-8"))
            for k, line in enumerate(code.splitlines(), 1):
                if re.search(r"(?<![\w.'])native_decide(?![\w'])", line):
                    bad.append(f"{rel.as_posix()}:{k}: native_decide")
                if re.match(r"\s*(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|unsafe)\s+)*axiom\s", line):
                    bad.append(f"{rel.as_posix()}:{k}: axiom declaration")
    for b in bad:
        print(f"::error::Palomar rule: {b}")
    print(f"PALOMAR-RULES|{'OK' if not bad else 'FAILED'}|{n} .lean files|longest {longest[0]} lines ({longest[1]})")
    summary(f"- Palomar rules: {n} `.lean` files, longest {longest[0]} lines (`{longest[1]}`), "
            f"{'all with `module` header, at most 10000 lines, no `native_decide`, no `axiom` under lean/' if not bad else str(len(bad)) + ' violation(s)'}")
    if bad:
        sys.exit(1)


def axiom_report_s16(check_log: Path, stage: str = "16") -> None:
    """Axiom result for the separate stage-16 check (MatMulRank.SolutionPappus); with
    stage "17" (S17-01) the same for the stage-17 check (MatMulRank.SolutionPlusOne), with
    stage "18" (S18-01) for the stage-18 check (MatMulRank.SolutionRankNine)."""
    module, theorems = {"16": ("MatMulRank.SolutionPappus", MAIN_THEOREMS_S16),
                        "17": ("MatMulRank.SolutionPlusOne", MAIN_THEOREMS_S17),
                        "18": ("MatMulRank.SolutionRankNine", MAIN_THEOREMS_S18)}[stage]
    log = check_log.read_text(encoding="utf-8", errors="replace")
    found = {}
    for m in re.finditer(r"AXIOM-RESULT\|([^|\n]+)\|([^\n]*)", log):
        found[m.group(1).strip()] = m.group(2).strip()
    md = [f"### Axioms, separate check of `{module}` (stage {stage})", "",
          "| Result | Theorem | Lean name | Axioms |", "|---|---|---|---|"]
    counts = {}
    print("=" * 72)
    print(f"AXIOM RESULT, STAGE {stage} SOLUTION MODULE (separate file)")
    for label, name in theorems:
        raw = found.get(name)
        if raw is None or raw == "MISSING":
            status, axs = "MISSING", []
        else:
            axs = sorted({a.strip() for a in raw.split(",") if a.strip()})
            extra = [a for a in axs if a not in STANDARD and a != "sorryAx"]
            status = "OTHER" if extra else ("SORRY" if "sorryAx" in axs else "STANDARD")
        counts[status] = counts.get(status, 0) + 1
        print(f"  S{stage}-AXIOMS|{name}|{status}|{', '.join(axs)}")
        if status != "STANDARD":
            print(f"::error title={status} {name}::{label}")
        md.append(f"| **{status}** | {label} | `{name}` | {', '.join(f'`{a}`' for a in axs) or '–'} |")
    print(f"S{stage}-TOTAL: " + ", ".join(f"{k}={v}" for k, v in sorted(counts.items())))
    print("=" * 72)
    summary("\n".join(md + [""]))
    if set(counts) != {"STANDARD"}:
        sys.exit(f"axiom-report-s{stage}: not every theorem is STANDARD: {counts}")


def axiom_report_s15(check_log: Path) -> None:
    """Axiom result for the separate stage-15 check (MatMulRank.SolutionBundle6313)."""
    log = check_log.read_text(encoding="utf-8", errors="replace")
    found = {}
    for m in re.finditer(r"AXIOM-RESULT\|([^|\n]+)\|([^\n]*)", log):
        found[m.group(1).strip()] = m.group(2).strip()
    md = ["### Axioms, separate check of `MatMulRank.SolutionBundle6313` (stage 15)", "",
          "| Result | Theorem | Lean name | Axioms |", "|---|---|---|---|"]
    counts = {}
    print("=" * 72)
    print("AXIOM RESULT, STAGE 15 SOLUTION MODULE (separate file)")
    for label, name in MAIN_THEOREMS_S15:
        raw = found.get(name)
        if raw is None or raw == "MISSING":
            status, axs = "MISSING", []
        else:
            axs = sorted({a.strip() for a in raw.split(",") if a.strip()})
            extra = [a for a in axs if a not in STANDARD and a != "sorryAx"]
            status = "OTHER" if extra else ("SORRY" if "sorryAx" in axs else "STANDARD")
        counts[status] = counts.get(status, 0) + 1
        print(f"  S15-AXIOMS|{name}|{status}|{', '.join(axs)}")
        if status == "SORRY":
            print(f"::warning title=SORRY {name}::{label}")
        elif status in ("OTHER", "MISSING"):
            print(f"::error title={status} {name}::{label}")
        md.append(f"| **{status}** | {label} | `{name}` | {', '.join(f'`{a}`' for a in axs) or '–'} |")
    print("S15-TOTAL: " + ", ".join(f"{k}={v}" for k, v in sorted(counts.items())))
    print("=" * 72)
    summary("\n".join(md + [""]))
    # S15-R2-A: the separate check runs only when the solution file exists; then every row
    # must be STANDARD, otherwise the step fails.
    if set(counts) != {"STANDARD"}:
        sys.exit(f"axiom-report-s15: not every theorem is STANDARD: {counts}")


def axiom_report(check_log: Path) -> None:
    log = check_log.read_text(encoding="utf-8", errors="replace")
    found = {}
    for m in re.finditer(r"AXIOM-RESULT\|([^|\n]+)\|([^\n]*)", log):
        found[m.group(1).strip()] = m.group(2).strip()
    rows, counts = [], {}
    for label, name in MAIN_THEOREMS:
        raw = found.get(name)
        if raw is None or raw == "MISSING":
            status, axs, note = "MISSING", [], "theorem not found in the environment"
        else:
            axs = sorted({a.strip() for a in raw.split(",") if a.strip()})
            extra = [a for a in axs if a not in STANDARD and a != "sorryAx"]
            if extra:
                status, note = "OTHER", "non-standard axioms: " + ", ".join(extra)
            elif "sorryAx" in axs:
                status, note = "SORRY", "depends on sorryAx (open proof)"
            else:
                status, note = "STANDARD", "only propext, Classical.choice, Quot.sound"
        counts[status] = counts.get(status, 0) + 1
        rows.append((label, name, status, axs, note))
    icon = {"STANDARD": "✅", "SORRY": "⚠️", "OTHER": "❌", "MISSING": "❌"}
    print("=" * 72)
    print("AXIOM RESULT PER MAIN THEOREM")
    for label, name, status, axs, note in rows:
        print(f"  [{status:8s}] {name}")
        print(f"             {label}")
        print(f"             axioms: {axs}  -- {note}")
    print("TOTAL: " + ", ".join(f"{k}={v}" for k, v in sorted(counts.items())))
    print("=" * 72)
    for label, name, status, axs, note in rows:
        if status == "SORRY":
            print(f"::warning title=SORRY {name}::{label}: {note}")
        elif status in ("OTHER", "MISSING"):
            print(f"::error title={status} {name}::{label}: {note}")
        else:
            print(f"::notice title=STANDARD {name}::{label}: {note}")
    md = ["### Axioms of the main theorems", "",
          "| | Result | Theorem | Lean name | Axioms |", "|---|---|---|---|---|"]
    for label, name, status, axs, note in rows:
        md.append(f"| {icon[status]} | **{status}** | {label} | `{name}` | {', '.join(f'`{a}`' for a in axs) or '–'} |")
    md += ["", "STANDARD = only `propext`, `Classical.choice`, `Quot.sound`. "
           "SORRY = additionally `sorryAx`. OTHER = further axioms. MISSING = name not found.", ""]
    # S6-04: count for the statements G-01 to G-32 of the stage-6 skeleton.
    by_name = {name: status for _, name, status, _, _ in rows}
    sk = [(g, name, by_name.get(name, "MISSING")) for g, _, name in SKELETON]
    n_sorry = sum(1 for _, _, st in sk if st == "SORRY")
    n_std = sum(1 for _, _, st in sk if st == "STANDARD")
    n_bad = len(sk) - n_sorry - n_std
    print("=" * 72)
    print(f"SKELETON <3,2,7> (G-01 to G-32): {n_sorry} with sorryAx, {n_std} without sorryAx "
          f"(STANDARD), {n_bad} OTHER or MISSING, of {len(sk)}")
    for g, name, st in sk:
        print(f"  {g} [{st:8s}] {name}")
    print("=" * 72)
    md += [f"### Skeleton <3,2,7>: {n_sorry} of {len(sk)} statements with `sorryAx`, "
           f"{n_std} without (STANDARD), {n_bad} OTHER or MISSING", "",
           "| Statement | Result | Lean name |", "|---|---|---|"]
    md += [f"| {g} | {icon[st]} **{st}** | `{name}` |" for g, name, st in sk]
    md += [""]
    # S8-07: count for the statements F-01 to F-25 of the stage-8 skeleton for the family.
    skf = [(g, name, by_name.get(name, "MISSING")) for g, _, name in SKELETON_FAMILY]
    f_sorry = sum(1 for _, _, st in skf if st == "SORRY")
    f_std = sum(1 for _, _, st in skf if st == "STANDARD")
    f_bad = len(skf) - f_sorry - f_std
    print(f"SKELETON <3,2,5k+2> (F-01 to F-25): {f_sorry} with sorryAx, {f_std} without sorryAx "
          f"(STANDARD), {f_bad} OTHER or MISSING, of {len(skf)}")
    for g, name, st in skf:
        print(f"  FAMILY|{g}|{st}|{name}")
    print("=" * 72)
    md += [f"### Skeleton <3,2,5k+2>: {f_sorry} of {len(skf)} statements with `sorryAx`, "
           f"{f_std} without (STANDARD), {f_bad} OTHER or MISSING", "",
           "| Statement | Result | Lean name |", "|---|---|---|"]
    md += [f"| {g} | {icon[st]} **{st}** | `{name}` |" for g, name, st in skf]
    md += [""]
    # S11-04: count for the statements D-01 to D-04 of the stage-11 gate for <3,2,5k+3>.
    skg = [(g, name, by_name.get(name, "MISSING")) for g, _, name in SKELETON_FAMILY3]
    g_sorry = sum(1 for _, _, st in skg if st == "SORRY")
    g_std = sum(1 for _, _, st in skg if st == "STANDARD")
    g_bad = len(skg) - g_sorry - g_std
    print(f"SKELETON <3,2,5k+3> (D-01 to {skg[-1][0]}): {g_sorry} with sorryAx, {g_std} without "
          f"sorryAx (STANDARD), {g_bad} OTHER or MISSING, of {len(skg)}")
    for g, name, st in skg:
        print(f"  FAMILY3|{g}|{st}|{name}")
    print("=" * 72)
    md += [f"### Skeleton <3,2,5k+3>: {g_sorry} of {len(skg)} statements with `sorryAx`, "
           f"{g_std} without (STANDARD), {g_bad} OTHER or MISSING", "",
           "| Statement | Result | Lean name |", "|---|---|---|"]
    md += [f"| {g} | {icon[st]} **{st}** | `{name}` |" for g, name, st in skg]
    md += [""]
    # S12-10: count for the statements L-01 to L-36 of the stage-12 skeleton for <3,2,8>.
    skh = [(g, name, by_name.get(name, "MISSING")) for g, _, name in SKELETON_328]
    h_sorry = sum(1 for _, _, st in skh if st == "SORRY")
    h_std = sum(1 for _, _, st in skh if st == "STANDARD")
    h_bad = len(skh) - h_sorry - h_std
    print(f"SKELETON <3,2,8> (L-01 to L-36): {h_sorry} with sorryAx, {h_std} without sorryAx "
          f"(STANDARD), {h_bad} OTHER or MISSING, of {len(skh)}")
    for g, name, st in skh:
        print(f"  R328|{g}|{st}|{name}")
    print("=" * 72)
    md += [f"### Skeleton <3,2,8>: {h_sorry} of {len(skh)} statements with `sorryAx`, "
           f"{h_std} without (STANDARD), {h_bad} OTHER or MISSING", "",
           "| Statement | Result | Lean name |", "|---|---|---|"]
    md += [f"| {g} | {icon[st]} **{st}** | `{name}` |" for g, name, st in skh]
    md += [""]
    # S6-28: the final theorem of <3,2,7> and the theorems behind it, by name.
    by_row = {name: (status, axs) for _, name, status, axs, _ in rows}
    fin = [(name, *by_row.get(name, ("MISSING", []))) for name in FINAL_327]
    n_fin = sum(1 for _, st, _ in fin if st == "STANDARD")
    print(f"FINAL <3,2,7>: {n_fin} of {len(fin)} named theorems STANDARD")
    for name, st, axs in fin:
        print(f"  FINAL-327|{name}|{st}|{', '.join(axs)}")
    print("=" * 72)
    md += [f"### Final theorem <3,2,7>: {n_fin} of {len(fin)} named theorems STANDARD", "",
           "| Lean name | Result | Axioms |", "|---|---|---|"]
    md += [f"| `{name}` | {icon[st]} **{st}** | {', '.join(f'`{a}`' for a in axs) or '–'} |"
           for name, st, axs in fin]
    md += [""]
    summary("\n".join(md))


def main() -> None:
    cmd, args = sys.argv[1], sys.argv[2:]
    if cmd == "gen-check":
        gen_check(Path(args[0]), Path(args[1]), args[2] if len(args) > 2 else "main")
    elif cmd == "import-guard":
        import_guard([Path(a) for a in args])
    elif cmd == "axiom-report-s15":
        axiom_report_s15(Path(args[0]))
    elif cmd == "axiom-report-s16":
        axiom_report_s16(Path(args[0]))
    elif cmd == "axiom-report-s17":
        axiom_report_s16(Path(args[0]), "17")
    elif cmd == "axiom-report-s18":
        axiom_report_s16(Path(args[0]), "18")
    elif cmd == "sorry-strict":
        sorry_strict(Path(args[0]), Path(args[1]))
    elif cmd == "palomar-rules":
        palomar_rules(Path(args[0]))
    elif cmd == "sorry-report":
        sorry_report(Path(args[0]), Path(args[1]))
    elif cmd == "axiom-report":
        axiom_report(Path(args[0]))
    else:
        sys.exit(f"unknown command {cmd}")


if __name__ == "__main__":
    main()
