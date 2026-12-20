module

public import YangBounds.RigidSliceK

@[expose] public section

set_option linter.unusedSimpArgs false

/-! # Profile A for ⟨3,2,9⟩: the defect orbit and `ρk = 3` (item 24, end of G7)

Notation as in packages A–J and `RigidSliceK`. `P` is the singular point (package J), `k₀` a
generator of `D`, `k_P = pr_P k₀` its component in the block `X P`.

* **π₀ on `X P`** (`eq_zero_of_pi0_Xblk`): on a block over a point with `P₀ = 1`, `π₀` is
  injective, since `π₀ (P² ⊗ g) = P ⊗ g`.
* **`G0` on the other eight lines** (`zSum_mem_span_kP`): the lines of `Ω` through `P` are
  exactly the two exceptions (`onL_singular_iff`, package J), and for `c ∈ ker lSum` their
  coordinates vanish (`exception_coords`). Every other line avoids `P`, so `G0_block_off`
  (package H) gives `pr_P z_L ∈ F k_P`. With `z(c) ∈ ker T ≤ X P` this puts `z(c) ∈ F k_P`.
* **`defect_orbit`** (item 24): for `c ∈ ker lSum`, `c ≠ 0`: `z(c) ≠ 0`, `z(c) ∈ F k_P`,
  `T k_P = 0`, `k_P` and `N k_P` independent, `T k₀ ≠ 0`, and `ρk = dim ⟨k₀, T k₀, N k₀⟩ = 3`. -/

noncomputable section

namespace YangBounds.Rigid

open S4BedingterAusschluss K327 Fam Fam3 Module
open Slope Slope.Brent
open Matrix

universe u

local notation "J" => S4BedingterAusschluss.Jspace
local notation "H" => S8.f0N

section Nine

variable {k : Type u} [Field k]
variable {alg : BilinearAlgorithm k 3 2 9 44} {M : BilinearAlgorithm (RatFunc k) 3 2 9 44}

local notation "F" => RatFunc k

variable {f : Fin 3 → H M}

/-- **Injectivity of `π₀` on a block** over a point with `P₀ = 1`. -/
theorem eq_zero_of_pi0_Xblk {P : Fin 3 → F} (hP : P 0 = 1) {x : rowSpace F}
    (hx : x ∈ Xblk M f P) (h0 : pi0 x = 0) : x = 0 := by
  obtain ⟨g, -, hg⟩ := Submodule.mem_map.mp (show (x : Ten3 F) ∈ Xsp M f P from hx)
  have hg0 : g = 0 := by
    funext l
    have e := congrFun (congrFun h0 0) l
    simpa [pi0_apply, ← hg, sqTens_apply, pureSq_apply, hP] using e
  apply Subtype.ext
  rw [← hg, hg0, map_zero, ZeroMemClass.coe_zero]

section CharTwo

variable [CharP k 2]

omit [CharP k 2] in
/-- `ker π₀ ∩ X P = 0` for a block point. -/
theorem Xblk_inf_Vinf_eq_bot (hA : CaseA alg M) {P : Fin 3 → F} (hP : P ∈ Ypts M) :
    Xblk M f P ⊓ Vinf F = ⊥ := by
  rw [Submodule.eq_bot_iff]
  rintro x ⟨hx, hv⟩
  exact eq_zero_of_pi0_Xblk (Ypts_zero hA.scaled hP) hx (mem_Vinf.mp hv)

/-- `D⁺ = ⟨k₀, T k₀, N k₀⟩`. -/
def Dplus (hA : CaseA alg M) (hf : DiagWitness M f) (k₀ : rowSpace F) :
    Submodule F (rowSpace F) :=
  Submodule.span F (Set.range ![k₀, rowT hA hf k₀, rowN hA hf k₀])

/-- `ρk = dim ⟨k₀, T k₀, N k₀⟩`. -/
def rhoK (hA : CaseA alg M) (hf : DiagWitness M f) (k₀ : rowSpace F) : ℕ :=
  finrank F (Dplus hA hf k₀)

/-- **`G0` on the lines off the exceptions.** For `c ∈ ker lSum`, `z(c) ∈ F k_P`. -/
theorem zSum_mem_span_kP (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F}
    (hP : Singular hA hf P) {k₀ : rowSpace F} (hD : Dsp (rowT hA hf) (rowN hA hf) = F ∙ k₀)
    {c : {L // L ∈ Om M} → F} (hc : c ∈ LinearMap.ker (lSum hA hf)) :
    zSum hf c ∈ F ∙ blkProj hA hf P k₀ := by
  have hG := G0_of_eq_span hA hf hD
  have hT : zSum hf c ∈ LinearMap.ker (rowT hA hf) := by
    rw [LinearMap.mem_ker, ← LinearMap.comp_apply, ← lSum_eq]
    exact hc
  have hXP := ker_rowT_le_Xblk hA hf hP hT
  rw [← blkProj_self hA hf (mem_Ypts_of_singular hA hf hP) hXP, zSum_apply, map_sum]
  refine Submodule.sum_mem _ fun L _ => ?_
  rw [map_smul]
  by_cases hL : L.1 ∈ excSet hA hf
  · rw [(exception_coords hA hf L hL).2 c hc, zero_smul]
    exact zero_mem _
  · have hoff : ¬ OnL M L.1 P := fun h => hL ((onL_singular_iff hA hf hP L.2).mp h)
    obtain ⟨s, hs⟩ := hG L.1 L.2
    rw [(G0_block_off hA hf hs hoff).1, smul_smul]
    exact Submodule.smul_mem _ _ (Submodule.mem_span_singleton_self _)

/-- `k_P` and `N k_P` are independent, for `k_P ≠ 0` in `ker T ∩ X P`. -/
theorem kP_pair_indep (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F}
    (hP : Singular hA hf P) {x : rowSpace F} (hxP : x ∈ Xblk M f P) (hx0 : x ≠ 0)
    (hTx : rowT hA hf x = 0) : LinearIndependent F ![x, rowN hA hf x] := by
  have hni := singular_kernel_indep hA hf hP hxP hx0 hTx
  rw [LinearIndependent.pair_iff]
  intro a b hab
  by_cases hb : b = 0
  · subst hb
    rw [zero_smul, add_zero, smul_eq_zero] at hab
    exact ⟨hab.resolve_right hx0, rfl⟩
  · exfalso
    apply hni
    rw [Submodule.mem_span_singleton]
    refine ⟨-(b⁻¹ * a), ?_⟩
    have e : rowN hA hf x = -(b⁻¹ • (a • x)) := by
      rw [eq_neg_iff_add_eq_zero, add_comm]
      have : b⁻¹ • (a • x + b • rowN hA hf x) = 0 := by rw [hab, smul_zero]
      rwa [smul_add, smul_smul b⁻¹ b, inv_mul_cancel₀ hb, one_smul] at this
    rw [e, smul_smul, neg_smul]

/-- `defect_orbit` together with the independence of `k₀, T k₀, N k₀`. -/
theorem defect_orbit' (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F}
    (hP : Singular hA hf P) {k₀ : rowSpace F} (hk : k₀ ≠ 0)
    (hD : Dsp (rowT hA hf) (rowN hA hf) = F ∙ k₀)
    {c : {L // L ∈ Om M} → F} (hc : c ∈ LinearMap.ker (lSum hA hf)) (hc0 : c ≠ 0) :
    zSum hf c ≠ 0 ∧ zSum hf c ∈ F ∙ blkProj hA hf P k₀ ∧
      rowT hA hf (blkProj hA hf P k₀) = 0 ∧
      LinearIndependent F ![blkProj hA hf P k₀, rowN hA hf (blkProj hA hf P k₀)] ∧
      rowT hA hf k₀ ≠ 0 ∧ rhoK hA hf k₀ = 3 ∧
      LinearIndependent F ![k₀, rowT hA hf k₀, rowN hA hf k₀] := by
  have hY := mem_Ypts_of_singular hA hf hP
  obtain ⟨hz0, hzT⟩ := zSum_mem_ker_rowT hA hf hc hc0
  have hspan := zSum_mem_span_kP hA hf hP hD hc
  obtain ⟨μ, hμ⟩ := Submodule.mem_span_singleton.mp hspan
  have hμ0 : μ ≠ 0 := by
    rintro rfl
    rw [zero_smul] at hμ
    exact hz0 hμ.symm
  have hkP0 : blkProj hA hf P k₀ ≠ 0 := by
    intro h
    apply hz0
    rw [← hμ, h, smul_zero]
  -- `T k_P = 0`
  have hTkP : rowT hA hf (blkProj hA hf P k₀) = 0 := by
    have e : μ • rowT hA hf (blkProj hA hf P k₀) = 0 := by
      rw [← map_smul, hμ]
      exact LinearMap.mem_ker.mp hzT
    exact (smul_eq_zero.mp e).resolve_left hμ0
  have hkPX : blkProj hA hf P k₀ ∈ Xblk M f P := blkProj_mem hA hf P k₀
  have hpair := kP_pair_indep hA hf hP hkPX hkP0 hTkP
  -- `T k₀ ≠ 0`: otherwise `k₀ ∈ ker T ≤ X P`, and `π₀` is injective on `X P`
  have hTk : rowT hA hf k₀ ≠ 0 := by
    intro h
    have hkX := ker_rowT_le_Xblk hA hf hP (LinearMap.mem_ker.mpr h)
    have hkD : k₀ ∈ Dsp (rowT hA hf) (rowN hA hf) := by
      rw [hD]
      exact Submodule.mem_span_singleton_self _
    have hkV := Dsp_le_Vinf (rowT hA hf) (rowN hA hf) hkD
    have := (Submodule.eq_bot_iff _).mp (Xblk_inf_Vinf_eq_bot (f := f) hA hY) k₀ ⟨hkX, hkV⟩
    exact hk this
  -- `k₀, T k₀, N k₀` are independent
  have hli : LinearIndependent F ![k₀, rowT hA hf k₀, rowN hA hf k₀] := by
    rw [Fintype.linearIndependent_iff]
    intro g hg
    rw [Fin.sum_univ_three] at hg
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.head_cons, Matrix.tail_cons] at hg
    have hproj := congrArg (blkProj hA hf P) hg
    rw [map_add, map_add, map_smul, map_smul, map_smul, blkProj_rowT, blkProj_rowN,
      hTkP, smul_zero, add_zero, map_zero] at hproj
    obtain ⟨h0, h2⟩ := (LinearIndependent.pair_iff.mp hpair) (g 0) (g 2) hproj
    rw [h0, h2, zero_smul, zero_smul, zero_add, add_zero] at hg
    have h1 := (smul_eq_zero.mp hg).resolve_right hTk
    intro i
    fin_cases i
    · exact h0
    · exact h1
    · exact h2
  have hrho : rhoK hA hf k₀ = 3 := by
    rw [rhoK, Dplus, finrank_span_eq_card hli, Fintype.card_fin]
  exact ⟨hz0, hspan, hTkP, hpair, hTk, hrho, hli⟩

/-- **Item 24 (`defect_orbit`), G7 over `F`.** Let `P` be the singular point and `k₀` a generator
of `D`. For `c ∈ ker lSum`, `c ≠ 0`: `z(c) ≠ 0`, `z(c) ∈ F k_P`, `T k_P = 0`, `k_P` and `N k_P`
are independent, `T k₀ ≠ 0`, and `ρk = 3`. -/
theorem defect_orbit (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F}
    (hP : Singular hA hf P) {k₀ : rowSpace F} (hk : k₀ ≠ 0)
    (hD : Dsp (rowT hA hf) (rowN hA hf) = F ∙ k₀)
    {c : {L // L ∈ Om M} → F} (hc : c ∈ LinearMap.ker (lSum hA hf)) (hc0 : c ≠ 0) :
    zSum hf c ≠ 0 ∧ zSum hf c ∈ F ∙ blkProj hA hf P k₀ ∧
      rowT hA hf (blkProj hA hf P k₀) = 0 ∧
      LinearIndependent F ![blkProj hA hf P k₀, rowN hA hf (blkProj hA hf P k₀)] ∧
      rowT hA hf k₀ ≠ 0 ∧ rhoK hA hf k₀ = 3 :=
  let h := defect_orbit' hA hf hP hk hD hc hc0
  ⟨h.1, h.2.1, h.2.2.1, h.2.2.2.1, h.2.2.2.2.1, h.2.2.2.2.2.1⟩

/-- **`ρk = 3`** for every generator `k₀` of `D`, with the independence of `k₀, T k₀, N k₀`
(the export for package L). -/
theorem rho_three (hA : CaseA alg M) (hf : DiagWitness M f) {k₀ : rowSpace F} (hk : k₀ ≠ 0)
    (hD : Dsp (rowT hA hf) (rowN hA hf) = F ∙ k₀) :
    rhoK hA hf k₀ = 3 ∧ LinearIndependent F ![k₀, rowT hA hf k₀, rowN hA hf k₀] ∧
      rowT hA hf k₀ ≠ 0 := by
  obtain ⟨P, hP⟩ := exists_singular hA hf
  obtain ⟨c, hc, hc0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot (show
    LinearMap.ker (lSum hA hf) ≠ ⊥ by
      intro h
      have := finrank_ker_lSum hA hf
      rw [h, finrank_bot] at this
      exact zero_ne_one this)
  obtain ⟨-, -, -, -, hTk, hrho, hli⟩ := defect_orbit' hA hf hP hk hD hc hc0
  exact ⟨hrho, hli, hTk⟩

end CharTwo

end Nine

#print axioms eq_zero_of_pi0_Xblk
#print axioms Xblk_inf_Vinf_eq_bot
#print axioms zSum_mem_span_kP
#print axioms kP_pair_indep
#print axioms defect_orbit'
#print axioms defect_orbit
#print axioms rho_three

end YangBounds.Rigid
