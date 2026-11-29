module

public import YangBounds.K327Defs

@[expose] public section

/-!
# G-02: basic facts of a scaled algorithm (K-12 core part, K-33 (i))

Task S6-04 (stage 6, round 2): skeleton, statement G-02 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-12 (core part), K-33 (i). Proof: task S6-11 (stage 6, round 3,
role: formaliser), after `lean/prosa/s5_327_kette.md` (links K-12 and K-33) with the corrections
of the plan, Section 1.2.

The rank statements use only the shape of the coefficient matrix: its entry `(0, 0)` is `1`
by (SC), so its first column `(1, a_1, a_2)` is nonzero, and the second column
`(b_0, b_1, b_2)` is a multiple of the first exactly when `c_1 = c_2 = 0`.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-! ## Rank of a `3 × 2` matrix with entry `1` at `(0, 0)` -/

/-- If `M 0 0 = 1` and the second column is `M 0 1` times the first, `M` has rank 1. -/
theorem rank_eq_one_of_col (M : Matrix (Fin 3) (Fin 2) K) (h : M 0 0 = 1)
    (hc : M 1 1 - M 1 0 * M 0 1 = 0 ∧ M 2 1 - M 2 0 * M 0 1 = 0) : M.rank = 1 := by
  have hcol : M.transpose 1 = M 0 1 • M.transpose 0 := by
    funext i
    fin_cases i
    · simp [h]
    · simp only [Matrix.transpose_apply, Pi.smul_apply, smul_eq_mul]
      linear_combination hc.1
    · simp only [Matrix.transpose_apply, Pi.smul_apply, smul_eq_mul]
      linear_combination hc.2
  have hspan : Submodule.span K (Set.range M.transpose) = K ∙ M.transpose 0 := by
    apply le_antisymm
    · rw [Submodule.span_le]
      rintro _ ⟨j, rfl⟩
      fin_cases j
      · exact Submodule.mem_span_singleton_self _
      · change M.transpose 1 ∈ _
        rw [hcol]
        exact Submodule.smul_mem _ _ (Submodule.mem_span_singleton_self _)
    · rw [Submodule.span_le, Set.singleton_subset_iff]
      exact Submodule.subset_span ⟨0, rfl⟩
  have hne : M.transpose 0 ≠ 0 := by
    intro h0
    have := congrFun h0 0
    simp [h] at this
  rw [Matrix.rank_eq_finrank_span_cols, hspan, finrank_span_singleton hne]

/-- If `M 0 0 = 1` and the second column is not a multiple of the first, `M` has rank 2. -/
theorem rank_eq_two_of_col (M : Matrix (Fin 3) (Fin 2) K) (h : M 0 0 = 1)
    (hc : ¬ (M 1 1 - M 1 0 * M 0 1 = 0 ∧ M 2 1 - M 2 0 * M 0 1 = 0)) : M.rank = 2 := by
  have hli : LinearIndependent K M.transpose := by
    rw [Fintype.linearIndependent_iff]
    intro g hg
    have hrow : ∀ i, g 0 * M i 0 + g 1 * M i 1 = 0 := by
      intro i
      have := congrFun hg i
      simpa [Fin.sum_univ_two, Matrix.transpose_apply] using this
    have h0 := hrow 0
    have hg1 : g 1 = 0 := by
      rcases not_and_or.mp hc with hc1 | hc2
      · have h1 := hrow 1
        have hm : g 1 * (M 1 1 - M 1 0 * M 0 1) = 0 := by
          linear_combination h1 - M 1 0 * h0 + g 0 * M 1 0 * h
        exact (mul_eq_zero.mp hm).resolve_right hc1
      · have h2 := hrow 2
        have hm : g 1 * (M 2 1 - M 2 0 * M 0 1) = 0 := by
          linear_combination h2 - M 2 0 * h0 + g 0 * M 2 0 * h
        exact (mul_eq_zero.mp hm).resolve_right hc2
    have hg0 : g 0 = 0 := by
      rw [h, hg1] at h0
      simpa using h0
    intro i
    fin_cases i
    · exact hg0
    · exact hg1
  rw [Matrix.rank_eq_finrank_span_cols, finrank_span_eq_card hli, Fintype.card_fin]

/-! ## Entries of the coefficient matrix of `α_t` -/

theorem coeffMat_apply {n l : ℕ} (α : Matrix (Fin n) (Fin l) K →ₗ[K] K) (i : Fin n)
    (j : Fin l) : coeffMat α i j = α (unitMatrix i j) := rfl

theorem cVec_apply {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (i : Fin 3) (t : Fin r) :
    cVec alg i t = coeffMat (alg.alpha t) i 1 - coeffMat (alg.alpha t) i 0 *
      coeffMat (alg.alpha t) 0 1 := rfl

/-- The matrix `emb y` (row 0 zero, row 1 equal to `y`) is `Σ_k y_k e_{1k}`. -/
theorem emb_eq_sum {m : ℕ} (y : Fin m → K) :
    (YangN3Teil3.emb y : Matrix (Fin 2) (Fin m) K) = ∑ k, y k • unitMatrix 1 k := by
  ext i j
  rw [Matrix.sum_apply]
  fin_cases i
  · simp [YangN3Teil3.emb, unitMatrix]
  · simp [YangN3Teil3.emb, unitMatrix]

/-- **G-02** (K-12, core part; K-33 (i)). For a scaled algorithm (SC): (SN1) holds,
`f_i(x) = a_i·ℬ(x)`, `f_0(emb y) = j` for `j = Σ y_k q_k`, every `α_t` has rank 1 or 2, and
`α_t` has rank 1 exactly when `c_1(t) = c_2(t) = 0`. -/
theorem scaled_basics (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg) :
    YangN3Teil3.SN1 alg ∧
      (∀ (i : Fin 3) (x : Matrix (Fin 2) (Fin 7) K),
        YangN3Teil3.f alg i x = aVec alg i * YangN3Teil3.bvec alg x) ∧
      (∀ y : Fin 7 → K, YangN3Teil3.φ alg 0 y = jv alg y) ∧
      (∀ t, (coeffMat (alg.alpha t)).rank = 1 ∨ (coeffMat (alg.alpha t)).rank = 2) ∧
      (∀ t, (coeffMat (alg.alpha t)).rank = 1 ↔ cVec alg 1 t = 0 ∧ cVec alg 2 t = 0) := by
  have h00 : ∀ t, coeffMat (alg.alpha t) 0 0 = 1 := hs
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro t
    change alg.alpha t (unitMatrix 0 0) ≠ 0
    rw [hs t]
    exact one_ne_zero
  · intro i x
    rw [YangN3Teil3.f_apply]
    rfl
  · intro y
    funext t
    change YangN3Teil3.f alg 0 (YangN3Teil3.emb y) t = _
    rw [YangN3Teil3.f_apply, Pi.mul_apply]
    have ha : YangN3Teil3.avec alg (YangN3Teil3.e32 0 0) t = 1 := hs t
    have hb : YangN3Teil3.bvec alg (YangN3Teil3.emb y) t =
        alg.beta t (YangN3Teil3.emb y) := rfl
    rw [ha, hb, one_mul, emb_eq_sum, map_sum]
    simp [jv, qVec, Finset.sum_apply]
  · intro t
    by_cases hc : cVec alg 1 t = 0 ∧ cVec alg 2 t = 0
    · left
      exact rank_eq_one_of_col _ (h00 t) hc
    · right
      exact rank_eq_two_of_col _ (h00 t) hc
  · intro t
    constructor
    · intro h1
      by_contra hc
      have h2 := rank_eq_two_of_col _ (h00 t) hc
      omega
    · intro hc
      exact rank_eq_one_of_col _ (h00 t) hc

end K327
end YangBounds
