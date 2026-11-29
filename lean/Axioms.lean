module

public import YangBounds
public import YangBounds.K327Endsatz
public import YangBounds.S8KppDimBound
public import YangBounds.S8KppAnwendung
public import MatMulRank.Solution327

@[expose] public section

/-! Axiom report for the stage-1 statements. Run with `lake env lean Axioms.lean`.
Since S1-17 no proof is open; an occurrence of `sorryAx` here would be an error. -/

#print axioms YangBounds.tensorRank_le_mul
#print axioms YangBounds.ceil_bound_iff
#print axioms YangBounds.yang_theorem_one
#print axioms YangBounds.yang_theorem_two
#print axioms YangBounds.hopcroft_kerr_three_two_six
#print axioms YangBounds.rank_three_two_six_ge
#print axioms YangBounds.rank_three_two_six
#print axioms YangBounds.rank_four_two_four_ge
#print axioms YangBounds.rank_four_two_five_ge
#print axioms YangBounds.SatzB444.satzB_unbedingt
#print axioms YangBounds.SatzB444.satzB_symm_unbedingt
#print axioms YangBounds.SatzB444.satzB_global_unbedingt
#print axioms YangBounds.SatzE444.satzE
#print axioms YangBounds.SatzE444.satzE_global
#print axioms YangBounds.SatzE444Buendel.nur_unterfallB
#print axioms YangBounds.SatzE444Buendel.nur_unterfallB_global
#print axioms YangBounds.SatzC444.satzC_kern
#print axioms YangBounds.SatzC444.satzC_generisch
#print axioms YangBounds.SatzC444.folgerungC1_generisch
#print axioms YangBounds.LemmaP444.lemmaP
#print axioms YangBounds.LemmaP444.nur_unterfallB'
#print axioms YangBounds.LemmaP444.nur_unterfallB_global'
#print axioms YangBounds.Endsatz444.fall58_of_nichtSymmetrisch
#print axioms YangBounds.Endsatz444.rank_four_two_four_ge_26_of
#print axioms YangBounds.Endsatz444.rank_four_two_four_ge_26_of'
#print axioms YangBounds.Endsatz444.rank_four_two_four_ge_26_of_unendlich
#print axioms YangBounds.Bruecke444.descent
#print axioms YangBounds.Bruecke444.isSymm_descent
#print axioms YangBounds.Bruecke444.genSN2L
#print axioms YangBounds.Bruecke444.nichtSymm_genAlgL
#print axioms YangBounds.Bruecke444.bruecke
#print axioms YangBounds.Bruecke444.bruecke_exists
#print axioms YangBounds.Bruecke444.bruecke_unterfallB
#print axioms YangBounds.Bruecke444.bruecke_nicht_unterfallA
#print axioms YangBounds.Bruecke444.brueckeStatement
#print axioms YangBounds.Bruecke444.rank_four_two_four_ge_26_of_unterfallB
#print axioms YangBounds.SatzF444.satzF
#print axioms YangBounds.SatzF444.fall58_symmetrisch
#print axioms YangBounds.SatzF444.unterfallBStatement_of
#print axioms YangBounds.SatzF444.rank_four_two_four_ge_26_of_hyp
#print axioms YangBounds.Transponiert444.transponiertEng_of
#print axioms YangBounds.Transponiert444.transponiertEng_genAlgL
#print axioms YangBounds.Transponiert444.rank_four_two_four_ge_26_of_vielePunkte
#print axioms YangBounds.Transponiert444.rank_four_two_four_ge_26_of_hyp'
#print axioms YangBounds.LemmaZ444.lemmaZ_generisch
#print axioms YangBounds.LemmaZ444.lemmaZ_bruecke
#print axioms YangBounds.LemmaZ444.keine_zerlegung_25_of_lemmaK
#print axioms YangBounds.LemmaZ444.rank_four_two_four_ge_26_of_lemmaK
#print axioms YangBounds.LemmaZ444.rank_four_two_four_ge_26_of_lemmaK_transponiert
#print axioms YangBounds.LemmaZ444.lemmaZ_bruecke_unbedingt
#print axioms YangBounds.LemmaZ444.rank_four_two_four_ge_26_of_transponiertEng
#print axioms YangBounds.LemmaZ444.rank_four_two_four_ge_26_of_transponiertEng'
#print axioms YangBounds.LemmaK444.lemmaK
#print axioms YangBounds.LemmaK444.lemmaK_exklusiv
#print axioms YangBounds.LemmaK444.folgerungK1
#print axioms YangBounds.LemmaK444.lemmaKStatement
#print axioms YangBounds.LemmaK444.folgerungK1Statement
#print axioms YangBounds.LemmaK444.lemmaK_generisch
#print axioms YangBounds.LemmaK444.lemmaK_generischL
#print axioms YangBounds.LemmaK444.folgerungK1_generisch
#print axioms YangBounds.LemmaK444.folgerungK1_generischL
#print axioms YangBounds.Transponiert444.rank_four_two_four_ge_26

/-! S6-04: the statements G-01 to G-32 of the stage-6 skeleton for `⟨3,2,7⟩`
(`lean/prosa/s6_327_bauplan.md`, Section 3). Unlike the lines above, `sorryAx` is expected here
for every statement whose proof (or the proof of a statement it uses) is still open; it is not
an error. The authoritative report is the job `lean-project.yml` (summary line `SKELETON`). -/

#print axioms YangBounds.K327.restfall -- G-01
#print axioms YangBounds.K327.scaled_basics -- G-02
#print axioms YangBounds.K327.spaces -- G-03
#print axioms YangBounds.K327.brent_groups -- G-04
#print axioms YangBounds.K327.vector_w -- G-05
#print axioms YangBounds.K327.decomposition -- G-06
#print axioms YangBounds.K327.condition_D' -- G-07
#print axioms YangBounds.K327.omega_mul_J -- G-08
#print axioms YangBounds.K327.closing_lemma -- G-09
#print axioms YangBounds.K327.shape_e3 -- G-10
#print axioms YangBounds.K327.satzR_e3 -- G-11
#print axioms YangBounds.K327.shape_e2 -- G-12
#print axioms YangBounds.K327.satzR_e2 -- G-13
#print axioms YangBounds.K327.koszul_deg2 -- G-14
#print axioms YangBounds.K327.interpolation -- G-15
#print axioms YangBounds.K327.fiber_decomposition -- G-16
#print axioms YangBounds.K327.satzG_GM -- G-17
#print axioms YangBounds.K327.satzG_G0_G3 -- G-18
#print axioms YangBounds.K327.satzG_G4 -- G-19
#print axioms YangBounds.K327.operators -- G-20
#print axioms YangBounds.K327.local_contradiction -- G-21
#print axioms YangBounds.K327.kern -- G-22
#print axioms YangBounds.K327.scale_props -- G-23
#print axioms YangBounds.K327.pair_forms -- G-24
#print axioms YangBounds.K327.lemmaA_with_factor -- G-25
#print axioms YangBounds.K327.apoint_change -- G-26
#print axioms YangBounds.K327.no_zero_forms -- G-27
#print axioms YangBounds.K327.frame -- G-28
#print axioms YangBounds.K327.no_algorithm_34 -- G-29
#print axioms YangBounds.K327.lower_bound_35 -- G-30
#print axioms YangBounds.K327.rank_eq_35 -- G-31
#print axioms MatMulRank.rank_three_two_seven_eq_35 -- G-32

/-! S8-01: stage 8, gate item 1, the dimension bound (★) for `K″`. No `sorryAx` expected. -/

#print axioms YangBounds.S8.kpp_dim_bound

/-! S8-05: stage 8, gate item 2, (★) applied to a scaled algorithm, and the check
`dim K″ = 21` for `⟨3,2,7⟩`, length 34. No `sorryAx` expected. -/

#print axioms YangBounds.S8.kpp_dim_bound_alg
#print axioms YangBounds.S8.kpp_finrank_eq_21
