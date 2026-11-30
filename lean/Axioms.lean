module

public import YangBounds
public import YangBounds.K327Endsatz
public import YangBounds.S8KppDimBound
public import YangBounds.S8KppAnwendung
public import MatMulRank.Solution327
public import YangBounds.FamEndsatz
public import MatMulRank.SolutionFamily
public import MatMulRank.FamilyCheck
public import YangBounds.Fam3SatzK
public import YangBounds.Fam3Endsatz
public import MatMulRank.SolutionFamily3
public import MatMulRank.Family3Check
public import YangBounds.Fam3Probe
public import YangBounds.R328D
public import YangBounds.R328E0
public import YangBounds.R328E1
public import YangBounds.R328Zusatz
public import MatMulRank.Solution328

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

/-! S8-07: the statements F-03 to F-25 of the stage-8 skeleton for the family `⟨3,2,5k+2⟩`
(`lean/prosa/s8_familie_bauplan.md`, Section 3; F-01 and F-02 are the lines of S8-01 and S8-05
above). `sorryAx` is expected for every statement whose proof (or the proof of a statement it
uses) is still open; it is not an error. The authoritative report is the job `lean-project.yml`
(summary line `SKELETON <3,2,5k+2>`). -/

#print axioms YangBounds.Fam.scaled_basics_gen -- F-03
#print axioms YangBounds.Fam.spaces_gen -- F-04
#print axioms YangBounds.Fam.brent_groups_gen -- F-05
#print axioms YangBounds.Fam.decomp_gen -- F-06
#print axioms YangBounds.Fam.delta_props -- F-07
#print axioms YangBounds.Fam.frame_gen -- F-08
#print axioms YangBounds.Fam.restfall_fam -- F-09
#print axioms YangBounds.Fam.spaces_fam -- F-10
#print axioms YangBounds.Fam.V0_fam -- F-11
#print axioms YangBounds.Fam.KS'_fam -- F-12
#print axioms YangBounds.Fam.theta_le_fam -- F-13
#print axioms YangBounds.Fam.kpp_fam -- F-14
#print axioms YangBounds.Fam.satzG_GM_fam -- F-15
#print axioms YangBounds.Fam.satzG_G0_G3_fam -- F-16
#print axioms YangBounds.Fam.G4'_fam -- F-17
#print axioms YangBounds.Fam.operators_fam -- F-18
#print axioms YangBounds.Fam.local_fam -- F-19
#print axioms YangBounds.Fam.kern_fam -- F-20
#print axioms YangBounds.Fam.no_zero_forms_fam -- F-21
#print axioms YangBounds.Fam.no_algorithm_family -- F-22
#print axioms YangBounds.Fam.lower_bound_family -- F-23
#print axioms MatMulRank.lower_bound_family -- F-24
#print axioms MatMulRank.lower_bound_family_check_k_one -- F-25

/-! S11-04: the statements D-01 to D-04 of the stage-11 gate for the family `⟨3,2,5k+3⟩`
(`lean/prosa/s11_familie3_bauplan.md`, Sections 6.2 and 8.2). The authoritative report is the
job `lean-project.yml` (summary line `SKELETON <3,2,5k+3>`). -/

#print axioms YangBounds.Fam3.k1 -- D-01
#print axioms YangBounds.Fam3.k2 -- D-02
#print axioms YangBounds.Fam3.k3 -- D-03
#print axioms YangBounds.Fam3.satzK -- D-04

/-! S11-06: the statements D-05 to D-13 and D-15 of the stage-11 skeleton for the family
`⟨3,2,5k+3⟩` (`lean/prosa/s11_familie3_bauplan.md`, Section 8.2; D-14 belongs to the probe, a
separate task). `sorryAx` is expected for every statement whose proof (or the proof of a
statement it uses) is still open; it is not an error. The authoritative report is the job
`lean-project.yml` (summary line `SKELETON <3,2,5k+3>`). -/

#print axioms YangBounds.Fam3.no_zero_forms_fam3 -- D-05
#print axioms YangBounds.Fam3.restfall_fam3 -- D-06
#print axioms YangBounds.Fam3.finrank_J30_add_rank_L -- D-07
#print axioms YangBounds.Fam3.spaces_fam3 -- D-08
#print axioms YangBounds.Fam3.kpp_fam3 -- D-09
#print axioms YangBounds.Fam3.kern_fam3 -- D-10
#print axioms YangBounds.Fam3.no_algorithm_family3 -- D-11
#print axioms YangBounds.Fam3.lower_bound_family3 -- D-12
#print axioms MatMulRank.lower_bound_family3 -- D-13
#print axioms MatMulRank.lower_bound_family3_check_k_two -- D-15

/-! S11-07: the probe D-14 (second proof of the statement of `Fam.kern_fam` from Satz (K)). -/

#print axioms YangBounds.Fam3.kern_fam_via_K -- D-14

/-! S12-05: the statements L-01 to L-04 of the stage-12 gate, the building blocks (D1) to (D4)
for general `m`, `r` (`lean/prosa/s12_328_bauplan.md`, Sections 4 and 9.3). -/

#print axioms YangBounds.R328.d1 -- L-01
#print axioms YangBounds.R328.d2 -- L-02
#print axioms YangBounds.R328.d3 -- L-03
#print axioms YangBounds.R328.d4 -- L-04

/-! S12-06: L-05 (E0) and L-06 (side case `dim V_0 = 0` for `⟨3,2,8⟩`, length 39) of the
stage-12 gate (`lean/prosa/s12_328_bauplan.md`, Section 9.3). No `sorry`; `sorryAx` here would
be an error. -/

#print axioms YangBounds.R328.e0 -- L-05
#print axioms YangBounds.R328.nebenfall_V0 -- L-06

/-! S12-07: the gate statements L-07 (E1) and L-08 (side case `|Y| = 29`) of stage 12
(`lean/prosa/s12_328_bauplan.md`, Section 9.3, task C of Section 15.2). An occurrence of
`sorryAx` here would be an error. -/

#print axioms YangBounds.R328.e1 -- L-07
#print axioms YangBounds.R328.nebenfall_Y29 -- L-08

/-! S12-10: the statements L-09 to L-36 of the stage-12 skeleton (`lean/prosa/s12_328_bauplan.md`,
Section 11.2, and L-36 for the corrected step (5R.2)). `sorryAx` is expected for every statement
whose proof (or the proof of a statement it uses) is still open; it is not an error. The
authoritative report is the job `lean-project.yml` (summary line `SKELETON <3,2,8>`). -/

#print axioms YangBounds.R328.pair_b0 -- L-09
#print axioms YangBounds.R328.b0_change -- L-36
#print axioms YangBounds.R328.frame_b0 -- L-10
#print axioms YangBounds.R328.fibers_YO -- L-11
#print axioms YangBounds.R328.k2_eq_fiber -- L-12
#print axioms YangBounds.R328.dsp_eq_prod -- L-13
#print axioms YangBounds.R328.Z_le_KOn_Om -- L-14
#print axioms YangBounds.R328.KOn_Om_le_Kpp -- L-15
#print axioms YangBounds.R328.KOn_Om_le_U_sup_Z -- L-16
#print axioms YangBounds.R328.J30_eq_delta -- L-17
#print axioms YangBounds.R328.f0N_eq_subP1 -- L-18
#print axioms YangBounds.R328.chi_Z_le -- L-19
#print axioms YangBounds.R328.chi_V0_le -- L-20
#print axioms YangBounds.R328.pencil -- L-21
#print axioms YangBounds.R328.fl_linear -- L-22
#print axioms YangBounds.R328.key_zero -- L-23
#print axioms YangBounds.R328.haupt_data -- L-24
#print axioms YangBounds.R328.haupt_support -- L-25
#print axioms YangBounds.R328.haupt_pencil -- L-26
#print axioms YangBounds.R328.haupt -- L-27
#print axioms YangBounds.R328.kern_328 -- L-28
#print axioms YangBounds.R328.kern_328_infinite -- L-29
#print axioms YangBounds.R328.no_algorithm_328 -- L-30
#print axioms YangBounds.R328.lower_bound_328 -- L-31
#print axioms YangBounds.Upper3x2x8.rank_three_two_eight_le_40 -- L-32
#print axioms YangBounds.R328.rank_eq_40 -- L-33
#print axioms MatMulRank.rank_three_two_eight_eq_40 -- L-34
#print axioms YangBounds.R328.lower_bound_family3_ge_one -- L-35
