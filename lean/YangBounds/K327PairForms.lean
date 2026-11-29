module

public import YangBounds.K327Defs

@[expose] public section

/-!
# G-24: pairs of forms, Lemma F corrected (K-32)

Task S6-04 (stage 6, round 2): skeleton, statement G-24 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3, frame), chain link K-32. Only the direction needed by the frame is stated.

Proof (task S6-24): `g` is one of the three `2 × 2` minors of `(α·pᵀ | α′·pᵀ)`, chosen at a
point `p` where it does not vanish. If no such point exists, the minors at `p = e₀, e₁, e₀ + e₁`
give three column relations, and a case distinction on the column ranks gives (I) or (II).
Helper lemmas carry the prefix `pairForms_`.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module Matrix

universe u

variable {K : Type u} [Field K]

/-! ## Helper lemmas (prefix `pairForms_`) -/

/-- The difference of two polynomial functions is a polynomial function. -/
theorem pairForms_isPolyFun_sub {σ : Type*} {f g : (σ → K) → K} (hf : YangN3Teil2.IsPolyFun f)
    (hg : YangN3Teil2.IsPolyFun g) : YangN3Teil2.IsPolyFun (fun x => f x - g x) := by
  obtain ⟨P, hP⟩ := hf
  obtain ⟨Q, hQ⟩ := hg
  exact ⟨P - Q, fun x => by simp [hP, hQ]⟩

/-- An entry of `M *ᵥ rowT x` is a polynomial function of `x`. -/
theorem pairForms_isPolyFun_mulVec (M : Matrix (Fin 3) (Fin 2) K) (i : Fin 3) :
    YangN3Teil2.IsPolyFun (fun x : YangN3Teil2.Var → K => (M *ᵥ YangN3Teil2.rowT x) i) := by
  classical
  apply YangN3Teil2.IsPolyFun.of_linear
  · intro x y
    simp [YangN3Teil2.rowT_add, Matrix.mulVec_add]
  · intro c x
    simp [YangN3Teil2.rowT_smul, Matrix.mulVec_smul]

/-- Two vectors with a nonzero `2 × 2` minor are linearly independent. -/
theorem pairForms_linearIndependent {u v : Fin 3 → K} {i k : Fin 3}
    (h : u i * v k - u k * v i ≠ 0) : LinearIndependent K ![u, v] := by
  rw [LinearIndependent.pair_iff]
  intro s t hst
  have hi : s * u i + t * v i = 0 := by simpa using congrFun hst i
  have hk : s * u k + t * v k = 0 := by simpa using congrFun hst k
  constructor
  · have e : s * (u i * v k - u k * v i) = 0 := by linear_combination v k * hi - v i * hk
    exact (mul_eq_zero.1 e).resolve_right h
  · have e : t * (u i * v k - u k * v i) = 0 := by linear_combination u i * hk - u k * hi
    exact (mul_eq_zero.1 e).resolve_right h

/-- If all `2 × 2` minors of `(u | v)` vanish and `u i₀ ≠ 0`, then `v` is a multiple of `u`. -/
theorem pairForms_eq_smul {u v : Fin 3 → K} {i₀ : Fin 3} (hu : u i₀ ≠ 0)
    (h : ∀ i k, u i * v k = u k * v i) : v = (v i₀ / u i₀) • u := by
  funext k
  have e := h i₀ k
  simp only [Pi.smul_apply, smul_eq_mul]
  rw [div_mul_eq_mul_div, eq_div_iff hu]
  linear_combination e

/-- Case "first matrix of rank 2": the columns of the second matrix are the same multiple of
the columns of the first. -/
theorem pairForms_case_indep (a0 a1 b0 b1 : Fin 3 → K)
    (h00 : ∀ i k, a0 i * b0 k = a0 k * b0 i)
    (h11 : ∀ i k, a1 i * b1 k = a1 k * b1 i)
    (h01 : ∀ i k, a0 i * b1 k + a1 i * b0 k = a0 k * b1 i + a1 k * b0 i)
    {i k : Fin 3} (hne : a0 i * a1 k ≠ a0 k * a1 i) :
    ∃ c : K, b0 = c • a0 ∧ b1 = c • a1 := by
  have ha0 : a0 ≠ 0 := by
    rintro rfl
    exact hne (by simp)
  have ha1 : a1 ≠ 0 := by
    rintro rfl
    exact hne (by simp)
  obtain ⟨i0, hi0⟩ := Function.ne_iff.1 ha0
  obtain ⟨i1, hi1⟩ := Function.ne_iff.1 ha1
  obtain ⟨c0, e0⟩ : ∃ c, b0 = c • a0 := ⟨_, pairForms_eq_smul hi0 h00⟩
  obtain ⟨c1, e1⟩ : ∃ c, b1 = c • a1 := ⟨_, pairForms_eq_smul hi1 h11⟩
  subst e0 e1
  have e := h01 i k
  simp only [Pi.smul_apply, smul_eq_mul] at e
  have e2 : (c1 - c0) * (a0 i * a1 k - a0 k * a1 i) = 0 := by linear_combination e
  rcases mul_eq_zero.1 e2 with h | h
  · refine ⟨c0, rfl, ?_⟩
    rw [show c1 = c0 by linear_combination h]
  · exact absurd (sub_eq_zero.1 h) hne

/-- Two columns with vanishing minors, not both zero, are multiples of one of them. -/
theorem pairForms_parallel (a0 a1 : Fin 3 → K) (ha : ∀ i k, a0 i * a1 k = a0 k * a1 i)
    (hA : a0 ≠ 0 ∨ a1 ≠ 0) :
    ∃ u : Fin 3 → K, u ≠ 0 ∧ ∃ s0 s1 : K, a0 = s0 • u ∧ a1 = s1 • u ∧ (s0 = 1 ∨ s1 = 1) := by
  rcases hA with h | h
  · obtain ⟨i0, hi0⟩ := Function.ne_iff.1 h
    exact ⟨a0, h, 1, _, (one_smul _ _).symm, pairForms_eq_smul hi0 ha, Or.inl rfl⟩
  · obtain ⟨i0, hi0⟩ := Function.ne_iff.1 h
    exact ⟨a1, h, _, 1, pairForms_eq_smul hi0 (fun i k => by linear_combination ha k i),
      (one_smul _ _).symm, Or.inr rfl⟩

/-- The range of a `3 × 2` matrix whose columns are multiples of `u`, one of them `u`. -/
theorem pairForms_range_eq (M : Matrix (Fin 3) (Fin 2) K) (u : Fin 3 → K)
    (h0 : ∃ s : K, (fun i => M i 0) = s • u) (h1 : ∃ s : K, (fun i => M i 1) = s • u)
    (hu : (fun i => M i 0) = u ∨ (fun i => M i 1) = u) :
    LinearMap.range M.mulVecLin = K ∙ u := by
  rw [Matrix.range_mulVecLin]
  apply le_antisymm
  · rw [Submodule.span_le]
    rintro _ ⟨j, rfl⟩
    rw [SetLike.mem_coe, Submodule.mem_span_singleton]
    fin_cases j
    · obtain ⟨s, hs⟩ := h0
      exact ⟨s, hs.symm⟩
    · obtain ⟨s, hs⟩ := h1
      exact ⟨s, hs.symm⟩
  · rw [Submodule.span_singleton_le_iff_mem]
    rcases hu with hu | hu
    · exact Submodule.subset_span ⟨0, hu⟩
    · exact Submodule.subset_span ⟨1, hu⟩

/-- Case "both matrices of rank at most 1": both have rank 1 and the same column space. -/
theorem pairForms_case_rankOne (A B : Matrix (Fin 3) (Fin 2) K)
    (h00 : ∀ i k, A i 0 * B k 0 = A k 0 * B i 0)
    (h11 : ∀ i k, A i 1 * B k 1 = A k 1 * B i 1)
    (h01 : ∀ i k, A i 0 * B k 1 + A i 1 * B k 0 = A k 0 * B i 1 + A k 1 * B i 0)
    (ha : ∀ i k, A i 0 * A k 1 = A k 0 * A i 1)
    (hb : ∀ i k, B i 0 * B k 1 = B k 0 * B i 1)
    (hA : (fun i => A i 0) ≠ 0 ∨ (fun i => A i 1) ≠ 0)
    (hB : (fun i => B i 0) ≠ 0 ∨ (fun i => B i 1) ≠ 0) :
    A.rank = 1 ∧ B.rank = 1 ∧ LinearMap.range A.mulVecLin = LinearMap.range B.mulVecLin := by
  obtain ⟨u, hu, s0, s1, hs0, hs1, hs⟩ := pairForms_parallel _ _ ha hA
  obtain ⟨v, hv, t0, t1, ht0, ht1, ht⟩ := pairForms_parallel _ _ hb hB
  have hA' : LinearMap.range A.mulVecLin = K ∙ u := by
    refine pairForms_range_eq A u ⟨s0, hs0⟩ ⟨s1, hs1⟩ ?_
    rcases hs with h | h
    · left
      rw [hs0, h, one_smul]
    · right
      rw [hs1, h, one_smul]
  have hB' : LinearMap.range B.mulVecLin = K ∙ v := by
    refine pairForms_range_eq B v ⟨t0, ht0⟩ ⟨t1, ht1⟩ ?_
    rcases ht with h | h
    · left
      rw [ht0, h, one_smul]
    · right
      rw [ht1, h, one_smul]
  have eA0 : ∀ i, A i 0 = s0 * u i := fun i => by simpa using congrFun hs0 i
  have eA1 : ∀ i, A i 1 = s1 * u i := fun i => by simpa using congrFun hs1 i
  have eB0 : ∀ i, B i 0 = t0 * v i := fun i => by simpa using congrFun ht0 i
  have eB1 : ∀ i, B i 1 = t1 * v i := fun i => by simpa using congrFun ht1 i
  have huv : ∀ i k, u i * v k = u k * v i := by
    by_contra hcon
    push_neg at hcon
    obtain ⟨i, k, hik⟩ := hcon
    have hD : u i * v k - u k * v i ≠ 0 := sub_ne_zero.2 hik
    have e1 : s0 * t0 * (u i * v k - u k * v i) = 0 := by
      have e := h00 i k
      rw [eA0, eA0, eB0, eB0] at e
      linear_combination e
    have e2 : s1 * t1 * (u i * v k - u k * v i) = 0 := by
      have e := h11 i k
      rw [eA1, eA1, eB1, eB1] at e
      linear_combination e
    have e3 : (s0 * t1 + s1 * t0) * (u i * v k - u k * v i) = 0 := by
      have e := h01 i k
      rw [eA0, eA0, eA1, eA1, eB0, eB0, eB1, eB1] at e
      linear_combination e
    have f1 := (mul_eq_zero.1 e1).resolve_right hD
    have f2 := (mul_eq_zero.1 e2).resolve_right hD
    have f3 := (mul_eq_zero.1 e3).resolve_right hD
    rcases hs with h | h <;> rcases ht with h' | h' <;> subst h h'
    · exact one_ne_zero (by linear_combination f1)
    · exact one_ne_zero (by linear_combination f3 - s1 * f1)
    · exact one_ne_zero (by linear_combination f3 - t1 * f1)
    · exact one_ne_zero (by linear_combination f2)
  obtain ⟨i0, hi0⟩ := Function.ne_iff.1 hu
  have hvu := pairForms_eq_smul hi0 huv
  have hc : v i0 / u i0 ≠ 0 := by
    intro hc
    apply hv
    rw [hvu, hc, zero_smul]
  refine ⟨?_, ?_, ?_⟩
  · rw [Matrix.rank, hA', finrank_span_singleton hu]
  · rw [Matrix.rank, hB', finrank_span_singleton hv]
  · rw [hA', hB', hvu, Submodule.span_singleton_smul_eq (IsUnit.mk0 _ hc)]

/-- A linear form is determined by its coefficient matrix. -/
theorem pairForms_eq_smul_form (α α' : Matrix (Fin 3) (Fin 2) K →ₗ[K] K) (c : K)
    (h : ∀ i j, coeffMat α' i j = c * coeffMat α i j) : α' = c • α := by
  have h0 := YangN3Teil2.linearForm_eq_zero_of_unitMatrix (α' - c • α) (fun i j => by
    rw [LinearMap.sub_apply, LinearMap.smul_apply, smul_eq_mul, sub_eq_zero]
    exact h i j)
  exact sub_eq_zero.1 h0

/-- A nonzero form has a nonzero column in its coefficient matrix. -/
theorem pairForms_col_ne_zero (α : Matrix (Fin 3) (Fin 2) K →ₗ[K] K) (hα : α ≠ 0) :
    (fun i => coeffMat α i 0) ≠ 0 ∨ (fun i => coeffMat α i 1) ≠ 0 := by
  by_contra h
  push_neg at h
  obtain ⟨h0, h1⟩ := h
  apply hα
  apply YangN3Teil2.linearForm_eq_zero_of_unitMatrix
  intro i j
  fin_cases j
  · exact congrFun h0 i
  · exact congrFun h1 i

/-- The core of K-32: if all minors of `(A·pᵀ | B·pᵀ)` vanish for every `p`, then (I) or (II). -/
theorem pairForms_core (α α' : Matrix (Fin 3) (Fin 2) K →ₗ[K] K) (hα : α ≠ 0)
    (hα' : α' ≠ 0)
    (hex : ∀ (p : Fin 2 → K) (i k : Fin 3), (coeffMat α *ᵥ p) i * (coeffMat α' *ᵥ p) k -
      (coeffMat α *ᵥ p) k * (coeffMat α' *ᵥ p) i = 0) :
    (∃ c : K, c ≠ 0 ∧ α' = c • α) ∨
      ((coeffMat α).rank = 1 ∧ (coeffMat α').rank = 1 ∧
        LinearMap.range (coeffMat α).mulVecLin = LinearMap.range (coeffMat α').mulVecLin) := by
  have hmv : ∀ (M : Matrix (Fin 3) (Fin 2) K) (p : Fin 2 → K) (i : Fin 3),
      (M *ᵥ p) i = M i 0 * p 0 + M i 1 * p 1 := by
    intro M p i
    simp [Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  set A := coeffMat α with hAdef
  set B := coeffMat α' with hBdef
  have h00 : ∀ i k, A i 0 * B k 0 = A k 0 * B i 0 := by
    intro i k
    have e := hex ![1, 0] i k
    simp only [hmv] at e
    simp at e
    linear_combination e
  have h11 : ∀ i k, A i 1 * B k 1 = A k 1 * B i 1 := by
    intro i k
    have e := hex ![0, 1] i k
    simp only [hmv] at e
    simp at e
    linear_combination e
  have h01 : ∀ i k, A i 0 * B k 1 + A i 1 * B k 0 = A k 0 * B i 1 + A k 1 * B i 0 := by
    intro i k
    have e := hex ![1, 1] i k
    simp only [hmv] at e
    simp at e
    linear_combination e - h00 i k - h11 i k
  by_cases ha : ∀ i k, A i 0 * A k 1 = A k 0 * A i 1
  · by_cases hb : ∀ i k, B i 0 * B k 1 = B k 0 * B i 1
    · exact Or.inr (pairForms_case_rankOne A B h00 h11 h01 ha hb
        (pairForms_col_ne_zero α hα) (pairForms_col_ne_zero α' hα'))
    · push_neg at hb
      obtain ⟨i, k, hik⟩ := hb
      obtain ⟨c, e0, e1⟩ := pairForms_case_indep (fun i => B i 0) (fun i => B i 1)
        (fun i => A i 0) (fun i => A i 1) (fun i k => by linear_combination h00 k i)
        (fun i k => by linear_combination h11 k i) (fun i k => by linear_combination h01 k i)
        hik
      have hαc : α = c • α' := by
        apply pairForms_eq_smul_form
        intro i j
        fin_cases j
        · simpa using congrFun e0 i
        · simpa using congrFun e1 i
      have hc : c ≠ 0 := by
        rintro rfl
        rw [zero_smul] at hαc
        exact hα hαc
      refine Or.inl ⟨c⁻¹, inv_ne_zero hc, ?_⟩
      rw [hαc, smul_smul, inv_mul_cancel₀ hc, one_smul]
  · push_neg at ha
    obtain ⟨i, k, hik⟩ := ha
    obtain ⟨c, e0, e1⟩ := pairForms_case_indep (fun i => A i 0) (fun i => A i 1)
      (fun i => B i 0) (fun i => B i 1) h00 h11 h01 hik
    have hαc : α' = c • α := by
      apply pairForms_eq_smul_form
      intro i j
      fin_cases j
      · simpa using congrFun e0 i
      · simpa using congrFun e1 i
    have hc : c ≠ 0 := by
      rintro rfl
      rw [zero_smul] at hαc
      exact hα' hαc
    exact Or.inl ⟨c, hc, hαc⟩

/-- **G-24** (K-32, direction "neither (I) nor (II) ⇒ (2)"). Over an infinite field, let `α, α′`
be nonzero linear forms on `3 × 2` matrices such that neither (I) `α′ = c·α` with `c ≠ 0`
nor (II) both have rank 1 with the same column space holds. Then there is a polynomial
function `g` in the 13 entries of `(S, T)`, not vanishing everywhere, such that
`α·pᵀ` and `α′·pᵀ` are linearly independent whenever `g(S, T) ≠ 0` (`p` the first row
of `T`). -/
theorem pair_forms [Infinite K] (α α' : Matrix (Fin 3) (Fin 2) K →ₗ[K] K) (hα : α ≠ 0)
    (hα' : α' ≠ 0) (hI : ¬ ∃ c : K, c ≠ 0 ∧ α' = c • α)
    (hII : ¬ ((coeffMat α).rank = 1 ∧ (coeffMat α').rank = 1 ∧
      LinearMap.range (coeffMat α).mulVecLin = LinearMap.range (coeffMat α').mulVecLin)) :
    ∃ g : (YangN3Teil2.Var → K) → K, YangN3Teil2.IsNonzeroPolyFun g ∧
      ∀ x, g x ≠ 0 →
        LinearIndependent K ![coeffMat α *ᵥ YangN3Teil2.rowT x,
          coeffMat α' *ᵥ YangN3Teil2.rowT x] := by
  classical
  by_cases hex : ∃ (p : Fin 2 → K) (i k : Fin 3), (coeffMat α *ᵥ p) i * (coeffMat α' *ᵥ p) k -
      (coeffMat α *ᵥ p) k * (coeffMat α' *ᵥ p) i ≠ 0
  · obtain ⟨p, i, k, hp⟩ := hex
    refine ⟨fun x => (coeffMat α *ᵥ YangN3Teil2.rowT x) i * (coeffMat α' *ᵥ YangN3Teil2.rowT x) k -
      (coeffMat α *ᵥ YangN3Teil2.rowT x) k * (coeffMat α' *ᵥ YangN3Teil2.rowT x) i, ⟨?_, ?_⟩, ?_⟩
    · exact pairForms_isPolyFun_sub
        ((pairForms_isPolyFun_mulVec _ i).mul (pairForms_isPolyFun_mulVec _ k))
        ((pairForms_isPolyFun_mulVec _ k).mul (pairForms_isPolyFun_mulVec _ i))
    · refine ⟨Sum.elim 0 (fun ab => if ab.1 = 0 then p ab.2 else 0), ?_⟩
      have hrow : YangN3Teil2.rowT
          (Sum.elim 0 (fun ab => if ab.1 = 0 then p ab.2 else 0) : YangN3Teil2.Var → K) = p := by
        funext j
        simp [YangN3Teil2.rowT]
      simp only [hrow]
      exact hp
    · intro x hx
      exact pairForms_linearIndependent hx
  · push_neg at hex
    rcases pairForms_core α α' hα hα' hex with h | h
    · exact absurd h hI
    · exact absurd h hII

end K327
end YangBounds
