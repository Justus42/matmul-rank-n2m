module

public import YangBounds.RigidQuarticG
public import YangBounds.RigidIncidenceG

@[expose] public section

set_option linter.unusedSimpArgs false

/-! # Profile A for ⟨3,2,9⟩: the defect line is nonzero (item 15)

Notation as in packages A–F′ and `RigidQuarticG`. In characteristic two:

* `UL_le_XL_of_Dsp_eq_bot`: if `D = ⊥`, then `U_L ≤ X_L` for every `t ∈ Ω`. The block operator
  `A (n_t)` maps `z_t` into `D`, so `A (n_t) z_t = 0`; it commutes with `T` and `N`, so it also
  kills `T z_t` and `N z_t`; and the kernel of `A (n_t)` is `X_L` (`mem_XL_of_blockOp`).
* the geometric inputs of the incidence count: normals of distinct sites are not proportional
  (unisolvence of cubics at the ten normals), two block points span a line, a block point of
  weight one is marked by at most one line (in characteristic two `ν ∥ ν'` forces `n ∥ n'`), at
  most four lines through a point (`atMostFourThrough`), two lines meet, three nonzero linear
  forms do not vanish together at all ten normals (`cub_unisolvent`), total weight
  `dim V = 17`, and the dichotomy of `classify_line`.
* `defect_ne_bot` (item 15): `D ≠ ⊥`, from `IncidenceCount.false`.
* `defect_line` (with F′): `dim D = 1` and `u = dim pairSp = 7`. -/

noncomputable section

namespace YangBounds.Rigid

open S4BedingterAusschluss K327 Fam Fam3 Module
open Slope Slope.Brent
open Matrix

universe u

local notation "J" => S4BedingterAusschluss.Jspace
local notation "H" => S8.f0N

/-! ## Generic lemmas -/

section Generic

variable {K : Type u} [Field K]

theorem cubMono_smul (c : K) (x : Fin 3 → K) : cubMono (c • x) = (c * c * c) • cubMono x := by
  funext i
  fin_cases i <;> simp [cubMono] <;> ring

/-- Coefficients of the quadric `(p ⬝ᵥ X) (q ⬝ᵥ X)` in the monomials of `quadMono`. -/
def linLin (p q : Fin 3 → K) : Fin 6 → K :=
  ![p 0 * q 0, p 0 * q 1 + p 1 * q 0, p 0 * q 2 + p 2 * q 0, p 1 * q 1, p 1 * q 2 + p 2 * q 1,
    p 2 * q 2]

theorem quadMono_linLin (x p q : Fin 3 → K) :
    quadMono x ⬝ᵥ linLin p q = (p ⬝ᵥ x) * (q ⬝ᵥ x) := by
  simp [quadMono, linLin, dotProduct, Fin.sum_univ_succ]
  ring

theorem linLin_eq_zero {p q : Fin 3 → K} (hp : p ≠ 0) (h : linLin p q = 0) : q = 0 := by
  have e (i : Fin 6) : linLin p q i = 0 := congrFun h i
  have e0 : p 0 * q 0 = 0 := by simpa [linLin] using e 0
  have e1 : p 0 * q 1 + p 1 * q 0 = 0 := by simpa [linLin] using e 1
  have e2 : p 0 * q 2 + p 2 * q 0 = 0 := by simpa [linLin] using e 2
  have e3 : p 1 * q 1 = 0 := by simpa [linLin] using e 3
  have e4 : p 1 * q 2 + p 2 * q 1 = 0 := by simpa [linLin] using e 4
  have e5 : p 2 * q 2 = 0 := by simpa [linLin] using e 5
  have hd : ∀ i, p i * q i = 0 := by
    intro i
    fin_cases i
    · exact e0
    · exact e3
    · exact e5
  have ho : ∀ i j, i ≠ j → p i * q j + p j * q i = 0 := by
    intro i j hij
    fin_cases i <;> fin_cases j <;> simp at hij ⊢ <;>
      first | linear_combination e1 | linear_combination e2 | linear_combination e4
  obtain ⟨i, hi⟩ : ∃ i, p i ≠ 0 := by
    by_contra hall
    push Not at hall
    exact hp (funext hall)
  have hqi : q i = 0 := (mul_eq_zero.mp (hd i)).resolve_left hi
  funext j
  by_cases hij : i = j
  · subst hij
    exact hqi
  · have hh := ho i j hij
    rw [hqi, mul_zero, add_zero] at hh
    exact (mul_eq_zero.mp hh).resolve_left hi

/-- In characteristic two, `x^[2] = c • y^[2]` with `y ≠ 0` forces `x = e • y`. -/
theorem exists_smul_of_sqVec (hTwo : (2 : K) = 0) {x y : Fin 3 → K} (hy : y ≠ 0) {c : K}
    (h : sqVec x = c • sqVec y) : ∃ e : K, x = e • y := by
  obtain ⟨i, hi⟩ : ∃ i, y i ≠ 0 := by
    by_contra hall
    push Not at hall
    exact hy (funext hall)
  set e := x i / y i with he
  have hi' := congrFun h i
  simp only [sqVec, Pi.mul_apply, Pi.smul_apply, smul_eq_mul] at hi'
  have hec : e * e = c := by
    rw [he, div_mul_div_comm, div_eq_iff (mul_ne_zero hi hi)]
    exact hi'
  refine ⟨e, funext fun j => ?_⟩
  have hj' := congrFun h j
  simp only [sqVec, Pi.mul_apply, Pi.smul_apply, smul_eq_mul] at hj'
  have hsq : (x j - e * y j) * (x j - e * y j) = 0 := by
    linear_combination hj' + (y j * y j) * hec + (c * y j * y j - e * x j * y j) * hTwo
  rw [Pi.smul_apply, smul_eq_mul]
  exact sub_eq_zero.mp (mul_self_eq_zero.mp hsq)

/-- Two vectors with first coordinate `1` and a zero cross product are equal. -/
theorem cross_ne_zero_of_zero {P P' : Fin 3 → K} (hP : P 0 = 1) (hP' : P' 0 = 1) (hne : P ≠ P') :
    crossProduct P P' ≠ 0 := by
  rw [crossProduct_ne_zero_iff_linearIndependent, LinearIndependent.pair_iff]
  intro s s' hs
  have h0 := congrFun hs 0
  simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply, hP, hP', mul_one] at h0
  have hs' : s' = -s := by linear_combination h0
  rw [hs', neg_smul, ← sub_eq_add_neg, ← smul_sub, smul_eq_zero] at hs
  rcases hs with h | h
  · exact ⟨h, by rw [hs', h, neg_zero]⟩
  · exact absurd (sub_eq_zero.mp h) hne

/-- Two multiples `x = c • w`, `y = c' • w` with `y ≠ 0`: `x` is a multiple of `y`. -/
theorem smul_of_two_smul {x y w : Fin 3 → K} {c c' : K} (hx : x = c • w) (hy : y = c' • w)
    (hy0 : y ≠ 0) : x = (c / c') • y := by
  have hc' : c' ≠ 0 := by
    rintro rfl
    exact hy0 (by rw [hy, zero_smul])
  rw [hx, hy, smul_smul, div_mul_cancel₀ c hc']

end Generic

/-! ## The block operator, the lines and the incidence data -/

section Nine

variable {k : Type u} [Field k]
variable {alg : BilinearAlgorithm k 3 2 9 44} {M : BilinearAlgorithm (RatFunc k) 3 2 9 44}

local notation "F" => RatFunc k

variable {f : Fin 3 → H M}

section CharTwo

variable [CharP k 2]

/-- Normals of distinct sites of `Ω` are not proportional. -/
theorem normal_ne_smul (hA : CaseA alg M) (hf : DiagWitness M f) {t t' : Fin 44} (ht : t ∈ Om M)
    (ht' : t' ∈ Om M) (hne : t ≠ t') (c : F) : normal M t ≠ c • normal M t' := by
  intro h
  obtain ⟨κ, hκ⟩ := (cubOm_bijective hA hf).2 ⟨Pi.single t 1, mem_KOn.mpr fun s hs =>
    Pi.single_eq_of_ne (fun e => hs (by rw [e]; exact ht)) 1⟩
  have h1 := congrArg (fun x : KOn (K := F) (Om M) => (x : Fin 44 → F) t) hκ
  have h2 := congrArg (fun x : KOn (K := F) (Om M) => (x : Fin 44 → F) t') hκ
  simp only [cubOm_apply, ht, ht', ↓reduceIte, Pi.single_eq_same,
    Pi.single_eq_of_ne hne.symm] at h1 h2
  rw [h, cubMono_smul, smul_dotProduct, h2, smul_zero] at h1
  exact zero_ne_one h1

/-- Normals of distinct sites of `Ω` have a nonzero cross product. -/
theorem cross_normal_ne_zero (hA : CaseA alg M) (hf : DiagWitness M f) {t t' : Fin 44}
    (ht : t ∈ Om M) (ht' : t' ∈ Om M) (hne : t ≠ t') :
    crossProduct (normal M t) (normal M t') ≠ 0 := by
  rw [crossProduct_ne_zero_iff_linearIndependent, LinearIndependent.pair_iff]
  intro s s' hs
  by_cases h0 : s = 0
  · subst h0
    rw [zero_smul, zero_add, smul_eq_zero] at hs
    exact ⟨rfl, hs.resolve_right (normal_ne_zero M hA.scaled ht')⟩
  · exfalso
    apply normal_ne_smul hA hf ht ht' hne (-(s⁻¹ * s'))
    have e : normal M t = s⁻¹ • (s • normal M t) := by
      rw [smul_smul, inv_mul_cancel₀ h0, one_smul]
    rw [e, eq_neg_of_add_eq_zero_left hs, smul_neg, smul_smul, neg_smul]

/-! ### The kernel of `A (n_t)` is `X_L` -/

open Classical in
/-- If `A (n_t) x = 0`, then `x ∈ X_L`. -/
theorem mem_XL_of_blockOp (hA : CaseA alg M) (hf : DiagWitness M f) (t : Fin 44)
    {x : rowSpace F} (hx : blockOp hA hf (normal M t) x = 0) : x ∈ XL M f t := by
  set B : Module.End F (rowSpace F) :=
    blockScalar (isInternal_Xblk hA hf) fun P : Ypts M =>
      if OnL M t P.1 then 0 else (normal M t ⬝ᵥ P.1)⁻¹ with hB
  have key : ∀ y : rowSpace F, y - B (blockOp hA hf (normal M t) y) ∈ XL M f t := by
    intro y
    have hy : y ∈ ⨆ P : Ypts M, Xblk M f P.1 := (iSup_Xblk hA hf) ▸ Submodule.mem_top
    refine Submodule.iSup_induction (fun P : Ypts M => Xblk M f P.1)
      (motive := fun y => y - B (blockOp hA hf (normal M t) y) ∈ XL M f t) hy ?_ ?_ ?_
    · intro P z hz
      rw [blockOp_of_mem hA hf _ P.2 hz, map_smul,
        blockScalar_of_mem (X := fun P : Ypts M => Xblk M f P.1) (isInternal_Xblk hA hf) _ hz]
      by_cases hon : OnL M t P.1
      · have e : (if OnL M t P.1 then (0 : F) else (normal M t ⬝ᵥ P.1)⁻¹) = 0 := by simp [hon]
        rw [e, zero_smul, smul_zero, sub_zero]
        exact Xblk_le_XL (mem_ptsL.mpr ⟨P.2, hon⟩) hz
      · have e : (if OnL M t P.1 then (0 : F) else (normal M t ⬝ᵥ P.1)⁻¹) =
            (normal M t ⬝ᵥ P.1)⁻¹ := by simp [hon]
        rw [e, smul_smul, mul_inv_cancel₀ hon, one_smul, sub_self]
        exact zero_mem _
    · simp
    · intro y₁ y₂ h₁ h₂
      have e : y₁ + y₂ - B (blockOp hA hf (normal M t) (y₁ + y₂)) =
          (y₁ - B (blockOp hA hf (normal M t) y₁)) + (y₂ - B (blockOp hA hf (normal M t) y₂)) := by
        rw [map_add, map_add]
        abel
      rw [e]
      exact add_mem h₁ h₂
  have h := key x
  rwa [hx, map_zero, sub_zero] at h

/-- If `D = ⊥`, then `U_L ≤ X_L` for every `t ∈ Ω`. -/
theorem UL_le_XL_of_Dsp_eq_bot (hA : CaseA alg M) (hf : DiagWitness M f)
    (hD : Dsp (rowT hA hf) (rowN hA hf) = ⊥) (t : Fin 44) : UL hA hf t ≤ XL M f t := by
  have hz : blockOp hA hf (normal M t) (zRow hf t) = 0 := by
    have h := blockOp_normal_mem_Dsp hA hf t
    rw [hD, Submodule.mem_bot] at h
    exact h
  have hT : blockOp hA hf (normal M t) (rowT hA hf (zRow hf t)) = 0 := by
    have e := LinearMap.congr_fun (blockOp_comm_T hA hf (normal M t)) (zRow hf t)
    simp only [LinearMap.comp_apply] at e
    rw [e, hz, map_zero]
  have hN : blockOp hA hf (normal M t) (rowN hA hf (zRow hf t)) = 0 := by
    have e := LinearMap.congr_fun (blockOp_comm_N hA hf (normal M t)) (zRow hf t)
    simp only [LinearMap.comp_apply] at e
    rw [e, hz, map_zero]
  rw [UL, Submodule.span_le]
  rintro x (rfl | rfl | rfl)
  · exact mem_XL_of_blockOp hA hf t hz
  · exact mem_XL_of_blockOp hA hf t hT
  · exact mem_XL_of_blockOp hA hf t hN

/-! ### The incidence data -/

theorem two_lines_two_points (hA : CaseA alg M) (hf : DiagWitness M f) {t t' : Fin 44}
    (ht : t ∈ Om M) (ht' : t' ∈ Om M) (hne : t ≠ t') {P P' : Fin 3 → F} (hP : P ∈ Ypts M)
    (hP' : P' ∈ Ypts M) (hPP : P ≠ P') (h₁ : OnL M t P) (h₂ : OnL M t P') (h₃ : OnL M t' P)
    (h₄ : OnL M t' P') : False := by
  have hc := cross_ne_zero_of_zero (Ypts_zero hA.scaled hP) (Ypts_zero hA.scaled hP') hPP
  unfold OnL at h₁ h₂ h₃ h₄
  rw [dotProduct_comm] at h₁ h₂ h₃ h₄
  obtain ⟨c, hc1⟩ := eq_smul_cross_of_dot P P' (normal M t) hc h₁ h₂
  obtain ⟨c', hc2⟩ := eq_smul_cross_of_dot P P' (normal M t') hc h₃ h₄
  exact normal_ne_smul hA hf ht ht' hne _
    (smul_of_two_smul hc1 hc2 (normal_ne_zero M hA.scaled ht'))

theorem marked_once (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F}
    (hw : finrank F (Gsp M f P) = 1) {t t' : Fin 44} (ht : t ∈ Om M) (ht' : t' ∈ Om M)
    (h₁ : P ∈ markPts M f t) (h₂ : P ∈ markPts M f t') : t = t' := by
  by_contra hne
  have m₁ := (mem_markPts.mp h₁).2
  have m₂ := (mem_markPts.mp h₂).2
  have hν : sqVec (normal M t') ≠ 0 := sqVec_ne_zero (normal_ne_zero M hA.scaled ht')
  have hν' : (⟨_, m₂⟩ : Gsp M f P) ≠ 0 := fun h => hν (congrArg Subtype.val h)
  obtain ⟨c, hc⟩ := (finrank_eq_one_iff_of_ne_zero' _ hν').mp hw ⟨_, m₁⟩
  have hc' : sqVec (normal M t) = c • sqVec (normal M t') := (congrArg Subtype.val hc).symm
  obtain ⟨e, he⟩ := exists_smul_of_sqVec two_eq_zero_ratFunc (normal_ne_zero M hA.scaled ht') hc'
  exact normal_ne_smul hA hf ht ht' hne e he

theorem lines_meet (hA : CaseA alg M) (hf : DiagWitness M f) {t t' : Fin 44} (ht : t ∈ Om M)
    (ht' : t' ∈ Om M) (hne : t ≠ t') :
    ∃ Q : Fin 3 → F, Q ≠ 0 ∧ OnL M t Q ∧ OnL M t' Q :=
  ⟨_, cross_normal_ne_zero hA hf ht ht' hne, dot_self_cross _ _, dot_cross_self _ _⟩

theorem exists_line_avoiding (hA : CaseA alg M) (hf : DiagWitness M f) {X₁ X₂ X₃ : Fin 3 → F}
    (h₁ : X₁ ≠ 0) (h₂ : X₂ ≠ 0) (h₃ : X₃ ≠ 0) :
    ∃ t ∈ Om M, ¬ OnL M t X₁ ∧ ¬ OnL M t X₂ ∧ ¬ OnL M t X₃ := by
  by_contra hno
  have hκ := cub_unisolvent hA hf (mulLin X₁ (linLin X₂ X₃)) fun t ht => by
    have key : OnL M t X₁ ∨ OnL M t X₂ ∨ OnL M t X₃ := by
      by_contra hc
      push Not at hc
      exact hno ⟨t, ht, hc.1, hc.2.1, hc.2.2⟩
    simp only [OnL] at key
    rw [cubMono_mulLin, quadMono_linLin, dotProduct_comm X₁, dotProduct_comm X₂,
      dotProduct_comm X₃]
    rcases key with h | h | h <;> simp [h]
  exact h₃ (linLin_eq_zero h₂ (mulLin_eq_zero h₁ hκ))

open Classical in
theorem four_through (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F}
    (hP : P ∈ Ypts M) : ((Om M).filter fun t => OnL M t P).card ≤ 4 := by
  have hP0 : P ≠ 0 := fun h => by simpa [h] using Ypts_zero hA.scaled hP
  refine atMostFourThrough.{u, u} hA hf F P hP0 _ (Finset.filter_subset _ _) fun t ht => ?_
  have h := (Finset.mem_filter.mp ht).2
  simp only [OnL] at h
  simpa [dotProduct_comm] using h

open Classical in
theorem sum_weights (hA : CaseA alg M) (hf : DiagWitness M f) :
    ∑ P ∈ Ypts M, finrank F (Gsp M f P) = 17 := by
  have htop : (⨆ P ∈ Ypts M, Xblk M f P) = ⊤ := by
    rw [eq_top_iff, ← iSup_Xblk hA hf]
    exact iSup_le fun P => le_iSup₂_of_le P.1 P.2 le_rfl
  have h := finrank_biSup_eq_sum (iSupIndep_Xblk' hA hf) (Ypts M)
  rw [htop, finrank_top, finrank_rowSpace] at h
  rw [h]
  exact Finset.sum_congr rfl fun P hP => (finrank_Xblk hf (Ypts_zero hA.scaled hP)).symm

open Classical in
/-- Under `D = ⊥`, the data of the ten lines satisfy the incidence count. -/
theorem incidenceCount (hA : CaseA alg M) (hf : DiagWitness M f)
    (hD : Dsp (rowT hA hf) (rowN hA hf) = ⊥) :
    IncidenceCount (Ypts M) (Om M) (OnL M) (fun t P => P ∈ markPts M f t)
      (fun P => finrank F (Gsp M f P)) (· ≠ 0) where
  card_lines := (frame_split hA).card_Om
  w_mem P hP := by
    obtain ⟨-, h1, h2⟩ := Gsp_props hA hf hP
    omega
  sum_w := sum_weights hA hf
  pt_pts P hP h := by simpa [h] using Ypts_zero hA.scaled hP
  mk_on t P h := (mem_ptsL.mp (markPts_subset t h)).2
  two t ht t' ht' hne P hP P' hP' hPP h₁ h₂ h₃ h₄ :=
    two_lines_two_points hA hf ht ht' hne hP hP' hPP h₁ h₂ h₃ h₄
  one P _ hw t ht t' ht' h₁ h₂ := marked_once hA hf hw ht ht' h₁ h₂
  four P hP := by
    convert four_through hA hf hP
  meet t ht t' ht' hne := lines_meet hA hf ht ht' hne
  cubic X₁ X₂ X₃ h₁ h₂ h₃ := exists_line_avoiding hA hf h₁ h₂ h₃
  dich t ht := by
    rcases classify_line hA hf ht (UL_le_XL_of_Dsp_eq_bot hA hf hD t) with h | h
    · left
      have e : (Ypts M).filter (fun P => P ∈ markPts M f t) = markPts M f t := by
        ext P
        rw [Finset.mem_filter]
        exact ⟨fun hP => hP.2, fun hP => ⟨(mem_ptsL.mp (markPts_subset t hP)).1, hP⟩⟩
      refine Eq.trans ?_ h.1
      rw [marks]
      convert congrArg Finset.card e using 3
    · right
      rw [← h.1, finrank_XL_eq_sum hA hf t, ptsL]

/-- **Item 15 (`defect_ne_bot`):** the defect space is nonzero. -/
theorem defect_ne_bot (hA : CaseA alg M) (hf : DiagWitness M f) :
    Dsp (rowT hA hf) (rowN hA hf) ≠ ⊥ :=
  fun hD => (incidenceCount hA hf hD).false

/-- **Item 15 with F′:** `dim D = 1` and `u = dim pairSp = 7`. -/
theorem defect_line (hA : CaseA alg M) (hf : DiagWitness M f) :
    finrank F (Dsp (rowT hA hf) (rowN hA hf)) = 1 ∧ finrank F (pairSp M f) = 7 :=
  defect_eq_one hA hf (defect_ne_bot hA hf)

end CharTwo

end Nine

end YangBounds.Rigid

#print axioms YangBounds.Rigid.linLin_eq_zero
#print axioms YangBounds.Rigid.exists_smul_of_sqVec
#print axioms YangBounds.Rigid.normal_ne_smul
#print axioms YangBounds.Rigid.mem_XL_of_blockOp
#print axioms YangBounds.Rigid.UL_le_XL_of_Dsp_eq_bot
#print axioms YangBounds.Rigid.exists_line_avoiding
#print axioms YangBounds.Rigid.incidenceCount
#print axioms YangBounds.Rigid.defect_ne_bot
#print axioms YangBounds.Rigid.defect_line
