module

public import YangBounds.Upper3x2x6

public section

/-! # Upper bound for ⟨3, 2, 9⟩ over every field -/

namespace YangBounds

open scoped BigOperators

universe u

variable {K : Type u} [Field K]

/-- Restrict a matrix to the columns selected by `f`. -/
private def restrictColumns {a b c : ℕ} (f : Fin c → Fin b) :
    Matrix (Fin a) (Fin b) K →ₗ[K] Matrix (Fin a) (Fin c) K where
  toFun B := Matrix.of fun i j => B i (f j)
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

private theorem restrictColumns_apply {a b c : ℕ} (f : Fin c → Fin b)
    (B : Matrix (Fin a) (Fin b) K) (i : Fin a) (j : Fin c) :
    restrictColumns f B i j = B i (f j) := rfl

/-- Apply the two algorithms to disjoint column blocks, with the same left matrix. -/
def BilinearAlgorithm.appendColumns {n l m₁ m₂ r₁ r₂ : ℕ}
    (L : BilinearAlgorithm K n l m₁ r₁) (R : BilinearAlgorithm K n l m₂ r₂) :
    BilinearAlgorithm K n l (m₁ + m₂) (r₁ + r₂) where
  alpha := Fin.addCases L.alpha R.alpha
  beta := Fin.addCases
    (fun r => (L.beta r).comp (restrictColumns (Fin.castAdd m₂)))
    (fun r => (R.beta r).comp (restrictColumns (Fin.natAdd m₁)))
  coeff := Fin.addCases
    (fun r => Matrix.of fun i => Fin.addCases (L.coeff r i) (fun _ => 0))
    (fun r => Matrix.of fun i => Fin.addCases (fun _ => 0) (R.coeff r i))
  correct A B := by
    ext i j
    refine Fin.addCases (fun j₁ => ?_) (fun j₂ => ?_) j
    · have h := congrArg (fun C : Matrix (Fin n) (Fin m₁) K => C i j₁)
        (L.correct A (restrictColumns (Fin.castAdd m₂) B))
      simpa only [Fin.sum_univ_add, Matrix.add_apply, Matrix.sum_apply, Matrix.smul_apply,
        Fin.addCases_left, Fin.addCases_right, LinearMap.comp_apply, Matrix.of_apply, restrictColumns_apply,
        smul_zero, Finset.sum_const_zero, add_zero, Matrix.mul_apply] using h
    · have h := congrArg (fun C : Matrix (Fin n) (Fin m₂) K => C i j₂)
        (R.correct A (restrictColumns (Fin.natAdd m₁) B))
      simpa only [Fin.sum_univ_add, Matrix.add_apply, Matrix.sum_apply, Matrix.smul_apply,
        Fin.addCases_left, Fin.addCases_right, LinearMap.comp_apply, Matrix.of_apply, restrictColumns_apply,
        smul_zero, Finset.sum_const_zero, zero_add, Matrix.mul_apply] using h

/-- Tensor rank is subadditive under concatenation of column blocks. -/
theorem tensorRank_le_add_columns (K : Type u) [Field K] (n l m₁ m₂ : ℕ) :
    tensorRank K n l (m₁ + m₂) ≤ tensorRank K n l m₁ + tensorRank K n l m₂ := by
  obtain ⟨L⟩ := tensorRank_attained (K := K) (n := n) (l := l) (m := m₁)
  obtain ⟨R⟩ := tensorRank_attained (K := K) (n := n) (l := l) (m := m₂)
  exact tensorRank_le (L.appendColumns R)

namespace Upper3x2x9

open Upper3x2x6 (intForm intForm_apply)

/- The first 15 products and first three columns of the existing integer procedure
   `verfahren/3x2x6-r30-hk71.json` form one Hopcroft–Kerr block. -/
private def u₃ (r : Fin 15) := Upper3x2x6.u (Fin.castAdd 15 r)
private def v₃ (r : Fin 15) (j : Fin 2) (t : Fin 3) :=
  Upper3x2x6.v (Fin.castAdd 15 r) j (Fin.castAdd 3 t)
private def w₃ (r : Fin 15) (i t : Fin 3) :=
  Upper3x2x6.w (Fin.castAdd 15 r) i (Fin.castAdd 3 t)

/-- The tensor identity for the first block, checked over the integers by the kernel. -/
private theorem tensor_identity_three :
    ∀ (i : Fin 3) (j p : Fin 2) (q s t : Fin 3),
      ∑ r : Fin 15, u₃ r i j * v₃ r p q * w₃ r s t =
        if i = s ∧ j = p ∧ q = t then 1 else 0 := by
  decide +kernel

/-- The three-column block over an arbitrary field. -/
private def algorithmThree (K : Type u) [Field K] : BilinearAlgorithm K 3 2 3 15 where
  alpha r := intForm (u₃ r)
  beta r := intForm (v₃ r)
  coeff r := Matrix.of fun s t => (w₃ r s t : K)
  correct A B := by
    ext s t
    simp only [Matrix.sum_apply, Matrix.smul_apply, smul_eq_mul, intForm_apply, Matrix.of_apply]
    have hR : (∑ r : Fin 15, (∑ i, ∑ j, (u₃ r i j : K) * A i j) *
          (∑ p, ∑ q, (v₃ r p q : K) * B p q) * (w₃ r s t : K)) =
        ∑ p, ∑ q, ∑ i, ∑ j,
          A i j * B p q * ((∑ r : Fin 15, u₃ r i j * v₃ r p q * w₃ r s t : ℤ) : K) := by
      simp only [Finset.sum_mul, Finset.mul_sum, Int.cast_sum, Int.cast_mul]
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun p _ => ?_
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun q _ => ?_
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun r _ => ?_
      ring
    rw [hR]
    simp only [tensor_identity_three, Matrix.mul_apply, apply_ite (Int.cast : ℤ → K),
      Int.cast_one, Int.cast_zero, mul_ite, mul_one, mul_zero, ite_and]
    simp [Finset.sum_ite_eq']

/-- The six-column algorithm and one three-column block use 45 products in total. -/
def algorithm (K : Type u) [Field K] : BilinearAlgorithm K 3 2 9 45 :=
  (Upper3x2x6.algorithm K).appendColumns (algorithmThree K)

/-- For every field `K`, `R_K(⟨3, 2, 9⟩) ≤ 45`. -/
theorem rank_three_two_nine_le_45 (K : Type u) [Field K] : tensorRank K 3 2 9 ≤ 45 :=
  tensorRank_le (algorithm K)

#print axioms restrictColumns_apply
#print axioms tensor_identity_three
#print axioms tensorRank_le_add_columns
#print axioms rank_three_two_nine_le_45

end Upper3x2x9

end YangBounds
