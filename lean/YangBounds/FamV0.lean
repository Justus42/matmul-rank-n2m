module

public import YangBounds.FamDelta
public import YangBounds.FamRestfall
public import YangBounds.K327VectorW

@[expose] public section

/-!
# F-11, F-12: the space `V_0` and (KS′) for the family

Task S8-07 (stage 8, round 3): skeleton, statements F-11 and F-12 of
`lean/prosa/s8_familie_bauplan.md` (Section 3.3, Glied 4 and Glied 5). Task S8-15 (stage 8,
round 5): proofs, following the plan (Glied 4 and Glied 5). They use F-03 (`scaled_basics_gen`),
F-04 (`spaces_gen`), F-07 (`delta_props`), F-10 (`spaces_fam`), `YangN3Teil3.lemma_B` and
`K327.vectorW_mulP_succ`, `K327.vectorW_mulP_zero`. Helper lemmas carry the prefix `famV0_`.
-/

namespace YangBounds
namespace Fam

open S4BedingterAusschluss K327 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

section Helpers

variable {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)

theorem famV0_f0N_le_J : f0N alg ≤ Jspace alg := inf_le_left.trans inf_le_left

theorem famV0_f0N_map_le_J (i : Fin 3) (hi : i ≠ 0) :
    (f0N alg).map (LinearMap.mulLeft K (aVec alg i)) ≤ Jspace alg := by
  rw [Submodule.map_le_iff_le_comap]
  fin_cases i
  · exact absurd rfl hi
  · exact inf_le_left.trans inf_le_right
  · exact inf_le_right

theorem famV0_mem_V0 {v : Fin r → K} :
    v ∈ V0 alg ↔ v ∈ f0N alg ∧ aVec alg 1 * v ∈ f0N alg ∧ aVec alg 2 * v ∈ f0N alg := by
  simp only [V0, Submodule.mem_inf, Submodule.mem_comap, LinearMap.mulLeft_apply, and_assoc]

theorem famV0_V0_le_f0N : V0 alg ≤ f0N alg := inf_le_left.trans inf_le_left

/-- `V_0·P_1 ⊆ f_0(N)` (plan, Glied 4 (4a), "⊇"). -/
theorem famV0_subP1_le : subP1 alg (V0 alg) ≤ f0N alg := by
  refine sup_le (sup_le (famV0_V0_le_f0N alg) ?_) ?_
  · rw [Submodule.map_le_iff_le_comap]
    exact inf_le_left.trans inf_le_right
  · rw [Submodule.map_le_iff_le_comap]
    exact inf_le_right

/-- For `v ∈ V_0`: `v·P_1 ⊆ f_0(N)`. -/
theorem famV0_wP1_le {v : Fin r → K} (hv : v ∈ V0 alg) : wP alg v 1 ≤ f0N alg := by
  obtain ⟨hv0, hv1, hv2⟩ := (famV0_mem_V0 alg).mp hv
  rw [wP, vectorW_mulP_succ, vectorW_mulP_zero]
  refine sup_le (sup_le ?_ ?_) ?_
  · exact (Submodule.span_singleton_le_iff_mem _ _).mpr hv0
  · rw [Submodule.map_le_iff_le_comap, Submodule.span_singleton_le_iff_mem]
    exact hv1
  · rw [Submodule.map_le_iff_le_comap, Submodule.span_singleton_le_iff_mem]
    exact hv2

/-- For `v ∈ V_0`: `v·P_2 ⊆ J` (plan, Glied 4 (4b)). -/
theorem famV0_wP2_le_J {v : Fin r → K} (hv : v ∈ V0 alg) : wP alg v 2 ≤ Jspace alg := by
  have h1 := famV0_wP1_le alg hv
  rw [wP, vectorW_mulP_succ, ← wP]
  exact sup_le (sup_le (h1.trans (famV0_f0N_le_J alg))
    ((Submodule.map_mono h1).trans (famV0_f0N_map_le_J alg 1 (by decide))))
    ((Submodule.map_mono h1).trans (famV0_f0N_map_le_J alg 2 (by decide)))

/-- Under (SC): `φ_i(y) = a_i·φ_0(y)`. -/
theorem famV0_phi_eq (hs : Scaled alg) (i : Fin 3) (y : Fin m → K) :
    YangN3Teil3.φ alg i y = aVec alg i * YangN3Teil3.φ alg 0 y := by
  obtain ⟨-, hf, -, -, -⟩ := scaled_basics_gen alg hs
  have ha0 : aVec alg 0 = 1 := funext hs
  simp only [YangN3Teil3.φ, LinearMap.comp_apply, hf, ha0, one_mul]

/-- Under (SC): `φ_i(X) = a_i·φ_0(X)`. -/
theorem famV0_map_phi (hs : Scaled alg) (i : Fin 3) (p : Submodule K (Fin m → K)) :
    p.map (YangN3Teil3.φ alg i) =
      (p.map (YangN3Teil3.φ alg 0)).map (LinearMap.mulLeft K (aVec alg i)) := by
  rw [← Submodule.map_comp]
  congr 1
  exact LinearMap.ext fun y => famV0_phi_eq alg hs i y

/-- `dim M³ ≥ 3·dim M`. -/
theorem famV0_finrank_cube_ge (M : Submodule K (Fin r → K)) :
    3 * finrank K M ≤ finrank K (cube M) := by
  let g : (Fin 3 → M) →ₗ[K] cube M :=
    LinearMap.codRestrict (cube M)
      (LinearMap.pi fun i => M.subtype.comp (LinearMap.proj i))
      (fun x => mem_cube.mpr fun i => by simp)
  have hg : Function.Injective g := by
    intro x y hxy
    funext i
    have := congrFun (congrArg Subtype.val hxy) i
    simpa [g] using this
  have := LinearMap.finrank_le_finrank_of_injective hg
  rwa [Module.finrank_pi_fintype, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
    smul_eq_mul] at this

/-- The kernel of `δ` on `f_0(N)³` embeds into `V_0` by `h ↦ h_2` (plan, Glied 5). -/
theorem famV0_finrank_ker_le :
    finrank K (LinearMap.ker ((delta alg).domRestrict (cube (f0N alg)))) ≤
      finrank K (V0 alg) := by
  let g : LinearMap.ker ((delta alg).domRestrict (cube (f0N alg))) →ₗ[K] V0 alg :=
    LinearMap.codRestrict (V0 alg)
      ((pr 2).comp ((cube (f0N alg)).subtype.comp (LinearMap.ker _).subtype))
      (by
        rintro ⟨⟨h, hh⟩, hk⟩
        have hk' : delta alg h = 0 := by
          simpa using hk
        obtain ⟨-, -, hd, -⟩ := delta_props alg h
        obtain ⟨h0, h1⟩ := hd.mp hk'
        have hc := mem_cube.mp hh
        change h 2 ∈ V0 alg
        refine (famV0_mem_V0 alg).mpr ⟨hc 2, ?_, ?_⟩
        · have := (f0N alg).neg_mem (hc 1)
          rw [h1, neg_neg] at this
          exact this
        · rw [← h0]; exact hc 0)
  have hg : Function.Injective g := by
    rintro ⟨⟨x, hx⟩, hkx⟩ ⟨⟨y, hy⟩, hky⟩ hxy
    have hx' : delta alg x = 0 := by simpa using hkx
    have hy' : delta alg y = 0 := by simpa using hky
    obtain ⟨x0, x1⟩ := (delta_props alg x).2.2.1.mp hx'
    obtain ⟨y0, y1⟩ := (delta_props alg y).2.2.1.mp hy'
    have h2 : x 2 = y 2 := by
      have := congrArg Subtype.val hxy
      simpa [g, pr] using this
    have hxy' : x = y := by
      funext i
      fin_cases i
      · change x 0 = y 0; rw [x0, y0, h2]
      · change x 1 = y 1; rw [x1, y1, h2]
      · exact h2
    subst hxy'
    rfl
  exact LinearMap.finrank_le_finrank_of_injective hg

end Helpers

/-- **F-11** (Glied 4). For a scaled algorithm of the family with (SN2):
`f_0(N) = V_0 + a_1·V_0 + a_2·V_0`, and `v·P_2 ⊆ J` for every `v ∈ V_0`. -/
theorem V0_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    f0N alg = subP1 alg (V0 alg) ∧ ∀ v ∈ V0 alg, wP alg v 2 ≤ Jspace alg := by
  refine ⟨?_, fun v hv => famV0_wP2_le_J alg hv⟩
  obtain ⟨h1, -, -, -, -⟩ := scaled_basics_gen alg hs
  obtain ⟨-, -, -, -, hS, hfin, -⟩ := spaces_gen alg hs
  obtain ⟨-, -, hN, hV, -, -⟩ := spaces_fam k hk alg hs h2
  set S := (YangN3Teil3.Ssub alg).map (YangN3Teil3.emb (K := K) (m := 5 * k + 2)) with hSdef
  have hSV : finrank K S = finrank K (V0 alg) := by
    rw [← hS, hfin]
    exact (LinearEquiv.finrank_eq
      (Submodule.equivMapOfInjective _ YangN3Teil3.emb_injective _)).symm
  have hSne : S ≠ ⊥ := by
    intro h
    rw [h, finrank_bot] at hSV
    omega
  have hB := YangN3Teil3.lemma_B alg h1 h2 S hSne
  have hmapS : ∀ i, S.map (YangN3Teil3.f alg i) =
      (YangN3Teil3.Ssub alg).map (YangN3Teil3.φ alg i) := by
    intro i
    rw [hSdef, ← Submodule.map_comp]
    rfl
  rw [hmapS, hmapS, hmapS, famV0_map_phi alg hs 1, famV0_map_phi alg hs 2, hS] at hB
  change finrank K S + 2 ≤ finrank K (subP1 alg (V0 alg)) at hB
  exact (Submodule.eq_of_le_of_finrank_le (famV0_subP1_le alg) (by omega)).symm

/-- **F-12** (Glied 5, (KS′)). For a scaled algorithm of the family with (SN2):
`J³_0 = δ(f_0(N)³)`. -/
theorem KS'_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    J30 alg = (cube (f0N alg)).map (delta alg) := by
  obtain ⟨-, -, hN, hV, hJ30, -⟩ := spaces_fam k hk alg hs h2
  have hle : (cube (f0N alg)).map (delta alg) ≤ J30 alg := by
    rintro _ ⟨h, hh, rfl⟩
    obtain ⟨hsyz, -, -, hcube⟩ := delta_props alg h
    refine (mem_J30 alg).mpr ⟨mem_cube.mp (hcube hh), ?_⟩
    rw [← syzMap_apply]
    exact hsyz
  have hrk := LinearMap.finrank_range_add_finrank_ker ((delta alg).domRestrict (cube (f0N alg)))
  rw [LinearMap.range_domRestrict] at hrk
  have hcube := famV0_finrank_cube_ge (f0N alg)
  have hker := famV0_finrank_ker_le alg
  exact (Submodule.eq_of_le_of_finrank_le hle (by omega)).symm

end Fam
end YangBounds
