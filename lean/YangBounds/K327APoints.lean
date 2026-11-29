module

public import YangBounds.K327Defs
public import YangBounds.K327Scale

@[expose] public section

/-!
# G-26: a-points under change of basis (K-33 (iv), (v); K-10, rank)

Task S6-04 (stage 6, round 2): skeleton, statement G-26 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3, frame), chain link K-33 (iv), (v) and K-10 (rank).

Task S6-26 (stage 6, round 6): proof. The `a`-point of `t` in the normal form is
`(w_1/w_0, w_2/w_0)` with `w = (C_t pᵀ)ᵀ S`, `C_t` the coefficient matrix of `α_t` and `p` the
first row of `T` (`apoints_change_unit`); equal ratios mean linear dependence
(`apoints_ratio_iff`), and `S` is invertible (`apoints_li_vecMul`). The coefficient matrix after the
change of basis is `Sᵀ C_t Tᵀ` (`apoints_coeffMat_change`), which gives the rank part.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module Matrix

universe u

variable {K : Type u} [Field K]

/-! ## Auxiliary lemmas (prefix `apoints_`) -/

/-- `α(u qᵀ) = u ⬝ (C_α q)`, with `C_α` the coefficient matrix of `α`. -/
theorem apoints_form_outer {n l : ℕ} (α : Matrix (Fin n) (Fin l) K →ₗ[K] K) (u : Fin n → K)
    (q : Fin l → K) : α (YangN3Teil2.outer u q) = u ⬝ᵥ (coeffMat α *ᵥ q) := by
  have hM : YangN3Teil2.outer u q =
      ∑ a, ∑ b, (u a * q b) • (unitMatrix a b : Matrix (Fin n) (Fin l) K) := by
    ext x y
    simp [YangN3Teil2.outer, Matrix.sum_apply, unitMatrix, ite_and]
  rw [hM]
  simp only [map_sum, map_smul, smul_eq_mul, dotProduct, Matrix.mulVec, coeffMat,
    Matrix.of_apply, Finset.mul_sum]
  exact Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => by ring

/-- After the change of basis, `α′_t(e_{ij}) = ((C_t · (row j of T)) · S)_i`. -/
theorem apoints_change_unit {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (S : Matrix (Fin 3) (Fin 3) K) (T : Matrix (Fin 2) (Fin 2) K)
    (hS : IsUnit S.det) (hT : IsUnit T.det) (t : Fin r) (i : Fin 3) (j : Fin 2) :
    (YangN3Teil2.changeBasis alg S T hS hT).alpha t (unitMatrix i j) =
      ((coeffMat (alg.alpha t) *ᵥ fun y => T j y) ᵥ* S) i := by
  rw [YangN3Teil2.changeBasis_alpha_apply, YangN3Teil2.mul_unitMatrix_mul, apoints_form_outer]
  simp only [dotProduct, Matrix.vecMul]
  exact Finset.sum_congr rfl fun a _ => mul_comm _ _

/-- The coefficient matrix after the change of basis is `Sᵀ C_t Tᵀ`. -/
theorem apoints_coeffMat_change {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (S : Matrix (Fin 3) (Fin 3) K) (T : Matrix (Fin 2) (Fin 2) K)
    (hS : IsUnit S.det) (hT : IsUnit T.det) (t : Fin r) :
    coeffMat ((YangN3Teil2.changeBasis alg S T hS hT).alpha t) =
      Sᵀ * coeffMat (alg.alpha t) * Tᵀ := by
  ext i j
  have h := apoints_change_unit alg S T hS hT t i j
  simp only [coeffMat, Matrix.of_apply] at h ⊢
  rw [h]
  simp only [Matrix.vecMul, Matrix.mulVec, dotProduct, Matrix.mul_apply, Matrix.transpose_apply,
    Matrix.of_apply, Finset.sum_mul]
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun b _ => Finset.sum_congr rfl fun a _ => by ring

/-- The scaled form, evaluated: `α̂_t(A) = α_t(A) / α_t(e_{00})`. -/
theorem apoints_scale_alpha_apply {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (h1 : YangN3Teil3.SN1 alg) (t : Fin r) (A : Matrix (Fin 3) (Fin 2) K) :
    (scaleAlg alg h1).alpha t A = alg.alpha t A / alg.alpha t (unitMatrix 0 0) := by
  show (alg.alpha t (unitMatrix 0 0))⁻¹ * alg.alpha t A = _
  rw [inv_mul_eq_div]

/-- Equal ratios `w_1/w_0`, `w_2/w_0` mean linear dependence (for `w_0, w′_0 ≠ 0`). -/
theorem apoints_ratio_iff (w w' : Fin 3 → K) (h0 : w 0 ≠ 0) (h0' : w' 0 ≠ 0) :
    (![w 1 / w 0, w 2 / w 0] = ![w' 1 / w' 0, w' 2 / w' 0]) ↔
      ¬ LinearIndependent K ![w, w'] := by
  have hvec : (![w 1 / w 0, w 2 / w 0] = ![w' 1 / w' 0, w' 2 / w' 0]) ↔
      (w 1 * w' 0 = w' 1 * w 0 ∧ w 2 * w' 0 = w' 2 * w 0) := by
    rw [← div_eq_div_iff h0 h0', ← div_eq_div_iff h0 h0']
    constructor
    · intro h
      exact ⟨congrFun h 0, congrFun h 1⟩
    · rintro ⟨e1, e2⟩
      funext i
      fin_cases i
      · exact e1
      · exact e2
  rw [hvec, LinearIndependent.pair_iff]
  constructor
  · rintro ⟨k1, k2⟩ hli
    have hz : w' 0 • w + (-w 0) • w' = 0 := by
      funext i
      fin_cases i
      · show w' 0 * w 0 + -w 0 * w' 0 = 0
        ring
      · show w' 0 * w 1 + -w 0 * w' 1 = 0
        linear_combination k1
      · show w' 0 * w 2 + -w 0 * w' 2 = 0
        linear_combination k2
    exact h0' (hli _ _ hz).1
  · intro hnot
    push_neg at hnot
    obtain ⟨s, u, hsu, hne⟩ := hnot
    have c : ∀ i, s * w i + u * w' i = 0 := fun i => by
      have := congrFun hsu i
      simpa only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] using this
    have hs : s ≠ 0 := by
      intro hs0
      apply hne hs0
      have c0 := c 0
      rw [hs0, zero_mul, zero_add] at c0
      exact (mul_eq_zero.mp c0).resolve_right h0'
    have key : ∀ i, w i * w' 0 = w' i * w 0 := fun i => by
      have h : s * (w i * w' 0 - w' i * w 0) = 0 := by
        linear_combination w' 0 * c i - w' i * c 0
      exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left hs)
    exact ⟨key 1, key 2⟩

/-- Linear independence of a pair is unchanged by an invertible `S` acting from the right. -/
theorem apoints_li_vecMul (S : Matrix (Fin 3) (Fin 3) K) (hS : IsUnit S.det)
    (v v' : Fin 3 → K) :
    LinearIndependent K ![v ᵥ* S, v' ᵥ* S] ↔ LinearIndependent K ![v, v'] := by
  have hinj : Function.Injective S.vecMul :=
    Matrix.vecMul_injective_iff_isUnit.mpr ((Matrix.isUnit_iff_isUnit_det S).mpr hS)
  have key : ∀ s u : K, s • (v ᵥ* S) + u • (v' ᵥ* S) = 0 ↔ s • v + u • v' = 0 := by
    intro s u
    rw [← Matrix.smul_vecMul, ← Matrix.smul_vecMul, ← Matrix.add_vecMul]
    constructor
    · intro h
      apply hinj
      change (s • v + u • v') ᵥ* S = 0 ᵥ* S
      rw [h, Matrix.zero_vecMul]
    · intro h
      rw [h, Matrix.zero_vecMul]
  simp only [LinearIndependent.pair_iff, key]

/-- K-33 (v) for an arbitrary change of basis `(S, T)`. -/
theorem apoints_point_iff {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (S : Matrix (Fin 3) (Fin 3) K) (T : Matrix (Fin 2) (Fin 2) K)
    (hS : IsUnit S.det) (hT : IsUnit T.det)
    (h1 : YangN3Teil3.SN1 (YangN3Teil2.changeBasis alg S T hS hT)) (t t' : Fin r) :
    aPoint (scaleAlg (YangN3Teil2.changeBasis alg S T hS hT) h1) t =
        aPoint (scaleAlg (YangN3Teil2.changeBasis alg S T hS hT) h1) t' ↔
      ¬ LinearIndependent K ![coeffMat (alg.alpha t) *ᵥ (fun y => T 0 y),
        coeffMat (alg.alpha t') *ᵥ (fun y => T 0 y)] := by
  have hW : ∀ (k : Fin r) (i : Fin 3),
      (YangN3Teil2.changeBasis alg S T hS hT).alpha k (unitMatrix i 0) =
        ((coeffMat (alg.alpha k) *ᵥ fun y => T 0 y) ᵥ* S) i :=
    fun k i => apoints_change_unit alg S T hS hT k i 0
  have hP : ∀ k, aPoint (scaleAlg (YangN3Teil2.changeBasis alg S T hS hT) h1) k =
      ![((coeffMat (alg.alpha k) *ᵥ fun y => T 0 y) ᵥ* S) 1 /
          ((coeffMat (alg.alpha k) *ᵥ fun y => T 0 y) ᵥ* S) 0,
        ((coeffMat (alg.alpha k) *ᵥ fun y => T 0 y) ᵥ* S) 2 /
          ((coeffMat (alg.alpha k) *ᵥ fun y => T 0 y) ᵥ* S) 0] := by
    intro k
    show ![(scaleAlg (YangN3Teil2.changeBasis alg S T hS hT) h1).alpha k (unitMatrix 1 0),
      (scaleAlg (YangN3Teil2.changeBasis alg S T hS hT) h1).alpha k (unitMatrix 2 0)] = _
    simp only [apoints_scale_alpha_apply, hW]
  have h0 : ∀ k, ((coeffMat (alg.alpha k) *ᵥ fun y => T 0 y) ᵥ* S) 0 ≠ 0 := by
    intro k
    rw [← hW]
    exact h1 k
  rw [hP, hP, apoints_ratio_iff _ _ (h0 t) (h0 t'), apoints_li_vecMul S hS]

/-- **G-26** (K-33 (iv), (v); K-10, rank). Let no `α_t` be zero, `x` a point with `det S ≠ 0`,
`det T ≠ 0`, `alg′` the change of basis by `(S, T) = (matS x, matT x)` with (SN1), and `â` its
scaling (the normal form). Then
(v) `t` and `t′` have the same `a`-point in `â` exactly when `α_t·pᵀ`, `α_{t′}·pᵀ` are linearly
dependent (`p` the first row of `T`);
(iv) if `α_{t′} = c·α_t` with `c ≠ 0`, then `â` has equal forms at `t` and `t′`;
(rank) the forms of `alg′` have the ranks of the forms of `alg`. -/
theorem apoint_change {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (h0 : ∀ t, alg.alpha t ≠ 0) (x : YangN3Teil2.Var → K)
    (hS : IsUnit (YangN3Teil2.matS x).det) (hT : IsUnit (YangN3Teil2.matT x).det)
    (h1 : YangN3Teil3.SN1
      (YangN3Teil2.changeBasis alg (YangN3Teil2.matS x) (YangN3Teil2.matT x) hS hT)) :
    (∀ t t', aPoint (scaleAlg (YangN3Teil2.changeBasis alg (YangN3Teil2.matS x)
          (YangN3Teil2.matT x) hS hT) h1) t =
        aPoint (scaleAlg (YangN3Teil2.changeBasis alg (YangN3Teil2.matS x)
          (YangN3Teil2.matT x) hS hT) h1) t' ↔
      ¬ LinearIndependent K ![coeffMat (alg.alpha t) *ᵥ YangN3Teil2.rowT x,
        coeffMat (alg.alpha t') *ᵥ YangN3Teil2.rowT x]) ∧
    (∀ t t', (∃ c : K, c ≠ 0 ∧ alg.alpha t' = c • alg.alpha t) →
      (scaleAlg (YangN3Teil2.changeBasis alg (YangN3Teil2.matS x)
          (YangN3Teil2.matT x) hS hT) h1).alpha t' =
        (scaleAlg (YangN3Teil2.changeBasis alg (YangN3Teil2.matS x)
          (YangN3Teil2.matT x) hS hT) h1).alpha t) ∧
    ∀ t, (coeffMat ((YangN3Teil2.changeBasis alg (YangN3Teil2.matS x)
          (YangN3Teil2.matT x) hS hT).alpha t)).rank = (coeffMat (alg.alpha t)).rank := by
  refine ⟨fun t t' => apoints_point_iff alg _ _ hS hT h1 t t', ?_, ?_⟩
  · rintro t t' ⟨c, hc, hct⟩
    refine LinearMap.ext fun A => ?_
    rw [apoints_scale_alpha_apply, apoints_scale_alpha_apply,
      YangN3Teil2.changeBasis_alpha_apply, YangN3Teil2.changeBasis_alpha_apply,
      YangN3Teil2.changeBasis_alpha_apply, YangN3Teil2.changeBasis_alpha_apply, hct,
      LinearMap.smul_apply, LinearMap.smul_apply, smul_eq_mul, smul_eq_mul,
      mul_div_mul_left _ _ hc]
  · intro t
    rw [apoints_coeffMat_change,
      Matrix.rank_mul_eq_left_of_isUnit_det _ _ (by rwa [Matrix.det_transpose]),
      Matrix.rank_mul_eq_right_of_isUnit_det _ _ (by rwa [Matrix.det_transpose])]

end K327
end YangBounds
