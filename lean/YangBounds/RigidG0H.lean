module

public import YangBounds.RigidDefectG

@[expose] public section

set_option linter.unusedSimpArgs false

/-! # Profile A for ⟨3,2,9⟩: the defect line and `G0` (item 16)

Notation as in packages A–G. In characteristic two, with `D = Dsp (rowT hA hf) (rowN hA hf)`:

* `blkProj P`: the projection of `V` onto the block `X P` along the other blocks, as a
  block-scalar operator (`1` on `X P`, `0` on the others). It commutes with `T`, `N`, and
  `blkProj P ∘ A n = n(P) • blkProj P`.
* `relSp`: the relation space `R = ker (c ↦ ∑_{L ∈ Ω} c_L (q_L, p_L))` on `F^Ω`.
* `G0 k₀`: for every line `L ∈ Ω` there is a scalar `s` with `A_n z = s k₀`,
  `A_n (T z) = s T k₀`, `A_n (N z) = s N k₀` and `A_n M(x,y) z = s M(x,y) k₀`.
* `defect_line_G0` (item 16): `u = 7`, `dim R = 3` and a generator `k₀ ≠ 0` of `D` with `G0 k₀`.
  The generator is chosen only after `dim D = 1` (package G, `defect_line`).
* block equations at a line, without division: `n(P) • pr_P z = s • pr_P k₀` and the same for
  `T z`, `N z`; a defective line (`s ≠ 0`) avoids the support of `k₀`; off the line the block
  coefficients are `s / n(P)` times those of `k₀`, `T k₀`, `N k₀`.
* nondefective lines (`s = 0`): `U_L ≤ X_L` (and conversely), the dichotomy of
  `classify_line`, and `dim X_L = 3 + min 5 j_L`. -/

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

/-! ## The relation space `R` -/

/-- `c ↦ ∑_{L ∈ Ω} c_L (q_L, p_L)` on `F^Ω`. -/
def pairMap (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) (f : Fin 3 → H M) :
    ({t // t ∈ Om M} → F) →ₗ[F] Ten2 F × Ten2 F :=
  Fintype.linearCombination F fun t : {t // t ∈ Om M} => (rowQ M f t.1, rowP M f t.1)

/-- The relation space `R = ker pairMap` of the pairs `(q_L, p_L)`, `L ∈ Ω`. -/
def relSp (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) (f : Fin 3 → H M) :
    Submodule F ({t // t ∈ Om M} → F) :=
  LinearMap.ker (pairMap M f)

theorem pairMap_apply (c : {t // t ∈ Om M} → F) :
    pairMap M f c = ∑ t, c t • (rowQ M f t.1, rowP M f t.1) :=
  Fintype.linearCombination_apply F _ c

theorem range_pairMap : LinearMap.range (pairMap M f) = pairSp M f := by
  rw [pairMap, Fintype.range_linearCombination, pairSp]
  congr 1
  ext x
  simp only [Set.mem_range, Set.mem_image, Finset.mem_coe, Subtype.exists]
  constructor
  · rintro ⟨t, ht, rfl⟩
    exact ⟨t, ht, rfl⟩
  · rintro ⟨t, ht, rfl⟩
    exact ⟨t, ht, rfl⟩

/-- `dim R + u = |Ω|`. -/
theorem finrank_relSp_add (hA : CaseA alg M) :
    finrank F (relSp M f) + finrank F (pairSp M f) = 10 := by
  have h := LinearMap.finrank_range_add_finrank_ker (pairMap M f)
  rw [range_pairMap, Module.finrank_fintype_fun_eq_card, card_Om_subtype hA] at h
  rw [relSp]
  omega

/-! ## Block projections -/

section CharTwo

variable [CharP k 2]

open Classical in
/-- The projection `pr_P` of `V` onto the block `X P` along the other blocks. -/
def blkProj (hA : CaseA alg M) (hf : DiagWitness M f) (P : Fin 3 → F) :
    Module.End F (rowSpace F) :=
  blockScalar (isInternal_Xblk hA hf) fun Q : Ypts M => if Q.1 = P then 1 else 0

theorem blkProj_self (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F}
    (hP : P ∈ Ypts M) {x : rowSpace F} (hx : x ∈ Xblk M f P) : blkProj hA hf P x = x := by
  classical
  rw [blkProj, blockScalar_of_mem (X := fun P : Ypts M => Xblk M f P.1) (isInternal_Xblk hA hf) _
    (i := ⟨P, hP⟩) hx]
  simp

theorem blkProj_other (hA : CaseA alg M) (hf : DiagWitness M f) {P Q : Fin 3 → F}
    (hQ : Q ∈ Ypts M) (hne : Q ≠ P) {x : rowSpace F} (hx : x ∈ Xblk M f Q) :
    blkProj hA hf P x = 0 := by
  classical
  rw [blkProj, blockScalar_of_mem (X := fun P : Ypts M => Xblk M f P.1) (isInternal_Xblk hA hf) _
    (i := ⟨Q, hQ⟩) hx]
  simp [hne]

open Classical in
theorem blkProj_of_mem (hA : CaseA alg M) (hf : DiagWitness M f) (P : Fin 3 → F)
    {Q : Fin 3 → F} (hQ : Q ∈ Ypts M) {x : rowSpace F} (hx : x ∈ Xblk M f Q) :
    blkProj hA hf P x = if Q = P then x else 0 := by
  by_cases h : Q = P
  · subst h
    simp [blkProj_self hA hf hQ hx]
  · simp [h, blkProj_other hA hf hQ h hx]

/-- `pr_P x ∈ X P`. -/
theorem blkProj_mem (hA : CaseA alg M) (hf : DiagWitness M f) (P : Fin 3 → F)
    (x : rowSpace F) : blkProj hA hf P x ∈ Xblk M f P := by
  have hx : x ∈ ⨆ Q : Ypts M, Xblk M f Q.1 := (iSup_Xblk hA hf) ▸ Submodule.mem_top
  refine Submodule.iSup_induction (fun Q : Ypts M => Xblk M f Q.1)
    (motive := fun x => blkProj hA hf P x ∈ Xblk M f P) hx ?_ ?_ ?_
  · intro Q y hy
    by_cases h : Q.1 = P
    · rw [blkProj_self hA hf (h ▸ Q.2) (h ▸ hy)]
      exact h ▸ hy
    · rw [blkProj_other hA hf Q.2 h hy]
      exact zero_mem _
  · simp
  · intro y₁ y₂ h₁ h₂
    rw [map_add]
    exact add_mem h₁ h₂

/-- `x ∈ X P ↔ pr_P x = x`, for a block point `P`. -/
theorem mem_Xblk_iff_blkProj (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F}
    (hP : P ∈ Ypts M) {x : rowSpace F} : x ∈ Xblk M f P ↔ blkProj hA hf P x = x :=
  ⟨fun hx => blkProj_self hA hf hP hx, fun h => h ▸ blkProj_mem hA hf P x⟩

/-- Off the block points the projection vanishes. -/
theorem blkProj_of_not_mem (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F}
    (hP : P ∉ Ypts M) (x : rowSpace F) : blkProj hA hf P x = 0 := by
  have h := blkProj_mem hA hf P x
  rw [Xblk_eq_bot hP, Submodule.mem_bot] at h
  exact h

/-- `∑_P pr_P = 1`. -/
theorem sum_blkProj (hA : CaseA alg M) (hf : DiagWitness M f) (x : rowSpace F) :
    ∑ P : Ypts M, blkProj hA hf P.1 x = x := by
  classical
  have e : (∑ P : Ypts M, blkProj hA hf P.1) = (LinearMap.id : Module.End F (rowSpace F)) := by
    refine rowSpace_ext hA hf fun Q hQ y hy => ?_
    rw [LinearMap.sum_apply, LinearMap.id_apply]
    rw [Finset.sum_eq_single (⟨Q, hQ⟩ : Ypts M)]
    · exact blkProj_self hA hf hQ hy
    · intro P _ hP
      exact blkProj_other hA hf hQ (fun h => hP (Subtype.ext h.symm)) hy
    · intro h
      exact absurd (Finset.mem_univ _) h
  have h := LinearMap.congr_fun e x
  rwa [LinearMap.sum_apply, LinearMap.id_apply] at h

/-- `pr_P ∘ A n = n(P) • pr_P`. -/
theorem blkProj_blockOp (hA : CaseA alg M) (hf : DiagWitness M f) (n : Fin 3 → F)
    (P : Fin 3 → F) (x : rowSpace F) :
    blkProj hA hf P (blockOp hA hf n x) = (n ⬝ᵥ P) • blkProj hA hf P x := by
  have e : blkProj hA hf P ∘ₗ blockOp hA hf n = (n ⬝ᵥ P) • blkProj hA hf P := by
    refine rowSpace_ext hA hf fun Q hQ y hy => ?_
    rw [LinearMap.comp_apply, LinearMap.smul_apply, blockOp_of_mem hA hf n hQ hy, map_smul]
    by_cases h : Q = P
    · subst h
      rfl
    · rw [blkProj_other hA hf hQ h hy, smul_zero, smul_zero]
  exact LinearMap.congr_fun e x

/-- `pr_P` commutes with `T`. -/
theorem blkProj_comm_T (hA : CaseA alg M) (hf : DiagWitness M f) (P : Fin 3 → F) :
    blkProj hA hf P ∘ₗ rowT hA hf = rowT hA hf ∘ₗ blkProj hA hf P := by
  refine rowSpace_ext hA hf fun Q hQ x hx => ?_
  have hT := (rowTN_mem_Xblk hA hf (Ypts_zero hA.scaled hQ) hx).1
  simp only [LinearMap.comp_apply]
  by_cases h : Q = P
  · subst h
    rw [blkProj_self hA hf hQ hT, blkProj_self hA hf hQ hx]
  · rw [blkProj_other hA hf hQ h hT, blkProj_other hA hf hQ h hx, map_zero]

/-- `pr_P` commutes with `N`. -/
theorem blkProj_comm_N (hA : CaseA alg M) (hf : DiagWitness M f) (P : Fin 3 → F) :
    blkProj hA hf P ∘ₗ rowN hA hf = rowN hA hf ∘ₗ blkProj hA hf P := by
  refine rowSpace_ext hA hf fun Q hQ x hx => ?_
  have hN := (rowTN_mem_Xblk hA hf (Ypts_zero hA.scaled hQ) hx).2
  simp only [LinearMap.comp_apply]
  by_cases h : Q = P
  · subst h
    rw [blkProj_self hA hf hQ hN, blkProj_self hA hf hQ hx]
  · rw [blkProj_other hA hf hQ h hN, blkProj_other hA hf hQ h hx, map_zero]

theorem blkProj_rowT (hA : CaseA alg M) (hf : DiagWitness M f) (P : Fin 3 → F)
    (x : rowSpace F) : blkProj hA hf P (rowT hA hf x) = rowT hA hf (blkProj hA hf P x) :=
  LinearMap.congr_fun (blkProj_comm_T hA hf P) x

theorem blkProj_rowN (hA : CaseA alg M) (hf : DiagWitness M f) (P : Fin 3 → F)
    (x : rowSpace F) : blkProj hA hf P (rowN hA hf x) = rowN hA hf (blkProj hA hf P x) :=
  LinearMap.congr_fun (blkProj_comm_N hA hf P) x

open Classical in
/-- The support `K` of a vector: the block points with nonzero block component. -/
def blkSupp (hA : CaseA alg M) (hf : DiagWitness M f) (x : rowSpace F) : Finset (Fin 3 → F) :=
  (Ypts M).filter fun P => blkProj hA hf P x ≠ 0

theorem mem_blkSupp (hA : CaseA alg M) (hf : DiagWitness M f) {x : rowSpace F}
    {P : Fin 3 → F} : P ∈ blkSupp hA hf x ↔ P ∈ Ypts M ∧ blkProj hA hf P x ≠ 0 := by
  classical
  simp [blkSupp]

/-- `x ∈ X_K` for its support `K`. -/
theorem mem_iSup_blkSupp (hA : CaseA alg M) (hf : DiagWitness M f) (x : rowSpace F) :
    x ∈ ⨆ P ∈ blkSupp hA hf x, Xblk M f P := by
  classical
  suffices hs : ∑ P : Ypts M, blkProj hA hf P.1 x ∈ ⨆ P ∈ blkSupp hA hf x, Xblk M f P by
    rwa [sum_blkProj] at hs
  refine Submodule.sum_mem _ fun P _ => ?_
  by_cases h : blkProj hA hf P.1 x = 0
  · rw [h]
    exact zero_mem _
  · exact Submodule.mem_iSup_of_mem P.1 (Submodule.mem_iSup_of_mem
      ((mem_blkSupp hA hf).mpr ⟨P.2, h⟩) (blkProj_mem hA hf P.1 x))

/-! ## The block operator kills `X_L` -/

/-- `A (n_t)` vanishes on `X_L`. -/
theorem XL_le_ker_blockOp (hA : CaseA alg M) (hf : DiagWitness M f) (t : Fin 44) :
    XL M f t ≤ LinearMap.ker (blockOp hA hf (normal M t)) := by
  refine iSup₂_le fun P hP x hx => ?_
  obtain ⟨hPY, hon⟩ := mem_ptsL.mp hP
  rw [LinearMap.mem_ker, blockOp_of_mem hA hf _ hPY hx]
  unfold OnL at hon
  rw [hon, zero_smul]

/-- `ker A (n_t) = X_L`. -/
theorem ker_blockOp_normal (hA : CaseA alg M) (hf : DiagWitness M f) (t : Fin 44) :
    LinearMap.ker (blockOp hA hf (normal M t)) = XL M f t :=
  le_antisymm (fun _ hx => mem_XL_of_blockOp hA hf t hx) (XL_le_ker_blockOp hA hf t)

/-! ## `G0` -/

/-- `A n (T x) = T (A n x)`. -/
theorem blockOp_rowT (hA : CaseA alg M) (hf : DiagWitness M f) (n : Fin 3 → F)
    (x : rowSpace F) : blockOp hA hf n (rowT hA hf x) = rowT hA hf (blockOp hA hf n x) :=
  LinearMap.congr_fun (blockOp_comm_T hA hf n) x

/-- `A n (N x) = N (A n x)`. -/
theorem blockOp_rowN (hA : CaseA alg M) (hf : DiagWitness M f) (n : Fin 3 → F)
    (x : rowSpace F) : blockOp hA hf n (rowN hA hf x) = rowN hA hf (blockOp hA hf n x) :=
  LinearMap.congr_fun (blockOp_comm_N hA hf n) x

/-- `G0` at one line with scalar `s`: the three path coefficients and the whole pencil. -/
def G0At (hA : CaseA alg M) (hf : DiagWitness M f) (k₀ : rowSpace F) (t : Fin 44) (s : F) :
    Prop :=
  blockOp hA hf (normal M t) (zRow hf t) = s • k₀ ∧
    blockOp hA hf (normal M t) (rowT hA hf (zRow hf t)) = s • rowT hA hf k₀ ∧
    blockOp hA hf (normal M t) (rowN hA hf (zRow hf t)) = s • rowN hA hf k₀ ∧
    ∀ x y : F, blockOp hA hf (normal M t) (pencil (rowT hA hf) (rowN hA hf) x y (zRow hf t)) =
      s • pencil (rowT hA hf) (rowN hA hf) x y k₀

/-- **`G0`**: every line `L ∈ Ω` has a scalar `s` with `A_n z = s k₀` and
`A_n M(x,y) z = s M(x,y) k₀`. -/
def G0 (hA : CaseA alg M) (hf : DiagWitness M f) (k₀ : rowSpace F) : Prop :=
  ∀ t ∈ Om M, ∃ s : F, G0At hA hf k₀ t s

/-- From `A_n z = s k₀` alone, the rest of `G0At` follows (`A n` commutes with `T`, `N`). -/
theorem G0At_of_eq (hA : CaseA alg M) (hf : DiagWitness M f) {k₀ : rowSpace F} {t : Fin 44}
    {s : F} (hz : blockOp hA hf (normal M t) (zRow hf t) = s • k₀) : G0At hA hf k₀ t s := by
  have hT : blockOp hA hf (normal M t) (rowT hA hf (zRow hf t)) = s • rowT hA hf k₀ := by
    rw [blockOp_rowT, hz, map_smul]
  have hN : blockOp hA hf (normal M t) (rowN hA hf (zRow hf t)) = s • rowN hA hf k₀ := by
    rw [blockOp_rowN, hz, map_smul]
  refine ⟨hz, hT, hN, fun x y => ?_⟩
  rw [pencil_apply, pencil_apply, map_add, map_add, map_smul, map_smul, map_smul, hz, hT, hN]
  simp only [smul_add, smul_smul, mul_comm s]

/-- `G0` holds for every vector spanning `D`. -/
theorem G0_of_eq_span (hA : CaseA alg M) (hf : DiagWitness M f) {k₀ : rowSpace F}
    (hD : Dsp (rowT hA hf) (rowN hA hf) = F ∙ k₀) : G0 hA hf k₀ := by
  intro t _
  have h := blockOp_normal_mem_Dsp hA hf t
  rw [hD, Submodule.mem_span_singleton] at h
  obtain ⟨s, hs⟩ := h
  exact ⟨s, G0At_of_eq hA hf hs.symm⟩

/-- With `k₀ ≠ 0` the scalar of a line is unique. -/
theorem G0At_unique (hA : CaseA alg M) (hf : DiagWitness M f) {k₀ : rowSpace F} (hk : k₀ ≠ 0)
    {t : Fin 44} {s s' : F} (h : G0At hA hf k₀ t s) (h' : G0At hA hf k₀ t s') : s = s' := by
  have e := h.1.symm.trans h'.1
  exact smul_left_injective F hk e

/-- `G0` as a function of the line. -/
theorem G0.exists_fun (hA : CaseA alg M) (hf : DiagWitness M f) {k₀ : rowSpace F}
    (h : G0 hA hf k₀) : ∃ s : Fin 44 → F, ∀ t ∈ Om M, G0At hA hf k₀ t (s t) := by
  classical
  refine ⟨fun t => if ht : t ∈ Om M then Classical.choose (h t ht) else 0, fun t ht => ?_⟩
  simp only [ht, ↓reduceDIte]
  exact Classical.choose_spec (h t ht)

/-- **Item 16.** `u = 7`, `dim R = 3`, and a generator `k₀ ≠ 0` of `D` with `G0 k₀`. -/
theorem defect_line_G0 (hA : CaseA alg M) (hf : DiagWitness M f) :
    finrank F (pairSp M f) = 7 ∧ finrank F (relSp M f) = 3 ∧
      ∃ k₀ : rowSpace F, k₀ ≠ 0 ∧ Dsp (rowT hA hf) (rowN hA hf) = F ∙ k₀ ∧ G0 hA hf k₀ := by
  obtain ⟨hD1, hu⟩ := defect_line hA hf
  refine ⟨hu, by have := finrank_relSp_add (f := f) hA; omega, ?_⟩
  -- choose the generator only now, from `dim D = 1`
  obtain ⟨v, hvD, hv0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot (defect_ne_bot hA hf)
  have hD : Dsp (rowT hA hf) (rowN hA hf) = F ∙ v := by
    symm
    refine Submodule.eq_of_le_of_finrank_eq ?_ ?_
    · rw [Submodule.span_le, Set.singleton_subset_iff]
      exact hvD
    · rw [finrank_span_singleton hv0, hD1]
  exact ⟨v, hv0, hD, G0_of_eq_span hA hf hD⟩

/-- Slack of the pair rank: `dim S_sl = 1`. -/
theorem finrank_Ssl_eq_one (hA : CaseA alg M) (hf : DiagWitness M f) :
    finrank F (Ssl M f) = 1 := by
  have h1 := finrank_Ssl hA hf
  have h2 := (defect_line hA hf).2
  omega

/-! ## Block equations at a line -/

/-- **Block coefficients, without division.** For every point `P`:
`n(P) • pr_P z = s • pr_P k₀`, and the same for `T z`, `N z`. -/
theorem G0_block (hA : CaseA alg M) (hf : DiagWitness M f) {k₀ : rowSpace F} {t : Fin 44}
    {s : F} (h : G0At hA hf k₀ t s) (P : Fin 3 → F) :
    (normal M t ⬝ᵥ P) • blkProj hA hf P (zRow hf t) = s • blkProj hA hf P k₀ ∧
      (normal M t ⬝ᵥ P) • blkProj hA hf P (rowT hA hf (zRow hf t)) =
        s • blkProj hA hf P (rowT hA hf k₀) ∧
      (normal M t ⬝ᵥ P) • blkProj hA hf P (rowN hA hf (zRow hf t)) =
        s • blkProj hA hf P (rowN hA hf k₀) := by
  refine ⟨?_, ?_, ?_⟩
  · rw [← blkProj_blockOp, h.1, map_smul]
  · rw [← blkProj_blockOp, h.2.1, map_smul]
  · rw [← blkProj_blockOp, h.2.2.1, map_smul]

/-- **A defective line avoids the support of `k₀`.** If `s ≠ 0` and `P` lies on `L`, then
`pr_P k₀ = 0`, and so `pr_P (T k₀) = pr_P (N k₀) = 0`. -/
theorem defective_avoids (hA : CaseA alg M) (hf : DiagWitness M f) {k₀ : rowSpace F}
    {t : Fin 44} {s : F} (h : G0At hA hf k₀ t s) (hs : s ≠ 0) {P : Fin 3 → F}
    (hon : OnL M t P) :
    blkProj hA hf P k₀ = 0 ∧ blkProj hA hf P (rowT hA hf k₀) = 0 ∧
      blkProj hA hf P (rowN hA hf k₀) = 0 := by
  obtain ⟨e1, -, -⟩ := G0_block hA hf h P
  unfold OnL at hon
  rw [hon, zero_smul, eq_comm, smul_eq_zero] at e1
  have h0 := e1.resolve_left hs
  exact ⟨h0, by rw [blkProj_rowT, h0, map_zero], by rw [blkProj_rowN, h0, map_zero]⟩

/-- A defective line meets no point of the support `K` of `k₀`. -/
theorem defective_disjoint_supp (hA : CaseA alg M) (hf : DiagWitness M f) {k₀ : rowSpace F}
    {t : Fin 44} {s : F} (h : G0At hA hf k₀ t s) (hs : s ≠ 0) {P : Fin 3 → F}
    (hP : P ∈ blkSupp hA hf k₀) : ¬ OnL M t P :=
  fun hon => ((mem_blkSupp hA hf).mp hP).2 (defective_avoids hA hf h hs hon).1

/-- **Off the line** (`n(P) ≠ 0`): the block coefficients of `z`, `T z`, `N z` at `P` are
`s / n(P)` times those of `k₀`, `T k₀`, `N k₀`. -/
theorem G0_block_off (hA : CaseA alg M) (hf : DiagWitness M f) {k₀ : rowSpace F} {t : Fin 44}
    {s : F} (h : G0At hA hf k₀ t s) {P : Fin 3 → F} (hP : ¬ OnL M t P) :
    blkProj hA hf P (zRow hf t) = (s / (normal M t ⬝ᵥ P)) • blkProj hA hf P k₀ ∧
      blkProj hA hf P (rowT hA hf (zRow hf t)) =
        (s / (normal M t ⬝ᵥ P)) • blkProj hA hf P (rowT hA hf k₀) ∧
      blkProj hA hf P (rowN hA hf (zRow hf t)) =
        (s / (normal M t ⬝ᵥ P)) • blkProj hA hf P (rowN hA hf k₀) := by
  have hn : normal M t ⬝ᵥ P ≠ 0 := hP
  obtain ⟨e1, e2, e3⟩ := G0_block hA hf h P
  have key : ∀ {a b : rowSpace F}, (normal M t ⬝ᵥ P) • a = s • b →
      a = (s / (normal M t ⬝ᵥ P)) • b := by
    intro a b hab
    rw [div_eq_inv_mul, mul_smul, ← hab, smul_smul, inv_mul_cancel₀ hn, one_smul]
  exact ⟨key e1, key e2, key e3⟩

/-! ## Nondefective lines -/

/-- **`s = 0 ↔ U_L ≤ X_L`** (for `k₀ ≠ 0`). -/
theorem UL_le_XL_iff (hA : CaseA alg M) (hf : DiagWitness M f) {k₀ : rowSpace F}
    (hk : k₀ ≠ 0) {t : Fin 44} {s : F} (h : G0At hA hf k₀ t s) :
    UL hA hf t ≤ XL M f t ↔ s = 0 := by
  constructor
  · intro hle
    have hz : zRow hf t ∈ XL M f t :=
      hle (Submodule.subset_span (Set.mem_insert _ _))
    have e := XL_le_ker_blockOp hA hf t hz
    rw [LinearMap.mem_ker, h.1, smul_eq_zero] at e
    exact e.resolve_right hk
  · rintro rfl
    obtain ⟨hz, hT, hN, -⟩ := h
    rw [zero_smul] at hz hT hN
    rw [UL, Submodule.span_le]
    rintro x (rfl | rfl | rfl)
    · exact mem_XL_of_blockOp hA hf t hz
    · exact mem_XL_of_blockOp hA hf t hT
    · exact mem_XL_of_blockOp hA hf t hN

/-- **Nondefective lines** (`s = 0`): `U_L ≤ X_L`, `dim X_L = 3 + min 5 j_L`, and the dichotomy
regular (three marks spanning `U_L`, `j_L ≤ 5`) or exceptional (`dim X_L = 8`, `j_L > 5`). -/
theorem nondefective_line (hA : CaseA alg M) (hf : DiagWitness M f) {k₀ : rowSpace F}
    {t : Fin 44} (ht : t ∈ Om M) (h : G0At hA hf k₀ t 0) :
    UL hA hf t ≤ XL M f t ∧ finrank F (XL M f t) = 3 + min 5 (jL M f t) ∧
      ((marks M f t = 3 ∧ UL hA hf t = markSpan M f t ∧ jL M f t ≤ 5) ∨
        (finrank F (XL M f t) = 8 ∧ 5 < jL M f t)) := by
  have hle : UL hA hf t ≤ XL M f t := by
    obtain ⟨hz, hT, hN, -⟩ := h
    rw [zero_smul] at hz hT hN
    rw [UL, Submodule.span_le]
    rintro x (rfl | rfl | rfl)
    · exact mem_XL_of_blockOp hA hf t hz
    · exact mem_XL_of_blockOp hA hf t hT
    · exact mem_XL_of_blockOp hA hf t hN
  refine ⟨hle, ?_, classify_line hA hf ht hle⟩
  have h1 := finrank_UL_inf_XL_add hA hf ht
  rw [inf_eq_left.mpr hle, finrank_UL hA hf ht, rank_psi hA hf ht] at h1
  omega

/-- The same, from `D = F ∙ k₀`, with the scalar of `G0`. -/
theorem nondefective_line_of_span (hA : CaseA alg M) (hf : DiagWitness M f)
    {k₀ : rowSpace F} (hk : k₀ ≠ 0) (hD : Dsp (rowT hA hf) (rowN hA hf) = F ∙ k₀) {t : Fin 44}
    (ht : t ∈ Om M) (hle : UL hA hf t ≤ XL M f t) :
    G0At hA hf k₀ t 0 ∧ finrank F (XL M f t) = 3 + min 5 (jL M f t) ∧
      ((marks M f t = 3 ∧ UL hA hf t = markSpan M f t ∧ jL M f t ≤ 5) ∨
        (finrank F (XL M f t) = 8 ∧ 5 < jL M f t)) := by
  obtain ⟨s, hs⟩ := G0_of_eq_span hA hf hD t ht
  have h0 : s = 0 := (UL_le_XL_iff hA hf hk hs).mp hle
  subst h0
  exact ⟨hs, (nondefective_line hA hf ht hs).2⟩

end CharTwo

end Nine

end YangBounds.Rigid

#print axioms YangBounds.Rigid.pairMap_apply
#print axioms YangBounds.Rigid.range_pairMap
#print axioms YangBounds.Rigid.finrank_relSp_add
#print axioms YangBounds.Rigid.blkProj_of_mem
#print axioms YangBounds.Rigid.blkProj_self
#print axioms YangBounds.Rigid.blkProj_other
#print axioms YangBounds.Rigid.blkProj_mem
#print axioms YangBounds.Rigid.mem_Xblk_iff_blkProj
#print axioms YangBounds.Rigid.blkProj_of_not_mem
#print axioms YangBounds.Rigid.sum_blkProj
#print axioms YangBounds.Rigid.blkProj_blockOp
#print axioms YangBounds.Rigid.blkProj_comm_T
#print axioms YangBounds.Rigid.blkProj_comm_N
#print axioms YangBounds.Rigid.blkProj_rowT
#print axioms YangBounds.Rigid.blkProj_rowN
#print axioms YangBounds.Rigid.mem_blkSupp
#print axioms YangBounds.Rigid.mem_iSup_blkSupp
#print axioms YangBounds.Rigid.XL_le_ker_blockOp
#print axioms YangBounds.Rigid.ker_blockOp_normal
#print axioms YangBounds.Rigid.blockOp_rowT
#print axioms YangBounds.Rigid.blockOp_rowN
#print axioms YangBounds.Rigid.G0At_of_eq
#print axioms YangBounds.Rigid.G0_of_eq_span
#print axioms YangBounds.Rigid.G0At_unique
#print axioms YangBounds.Rigid.G0.exists_fun
#print axioms YangBounds.Rigid.defect_line_G0
#print axioms YangBounds.Rigid.finrank_Ssl_eq_one
#print axioms YangBounds.Rigid.G0_block
#print axioms YangBounds.Rigid.defective_avoids
#print axioms YangBounds.Rigid.defective_disjoint_supp
#print axioms YangBounds.Rigid.G0_block_off
#print axioms YangBounds.Rigid.UL_le_XL_iff
#print axioms YangBounds.Rigid.nondefective_line
#print axioms YangBounds.Rigid.nondefective_line_of_span
