module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.PlusOneSolution

@[expose] public section

/-!
# Consequences of `stapleton_plus_one_all`: transposition, symmetric form, prose form

Exploration package `erkundung/format-npm/lean/paket-stapleton/` (outside the project stages,
not checked, no status). Source: the draft in §7 of
`erkundung/format-npm/opus-buendelung-stapleton-yang.md`, taken over with the same names and
proofs; only the statement `stapleton_plus_one_all` is now the proved theorem of
`PlusOneSolution.lean` instead of a head with `sorry`. The bundle `plus_one_bundle` needs
`yang_plus_one_all` (`paket-buendel/BundleSolution.lean`) and is in `PlusOneBundle.lean`.

This file is not part of the statement file `PlusOneStatements.lean`.

## Main results

* `BilinearAlgorithm.transp`, `tensorRank_transpose`: `R_K(⟨n, p, m⟩) = R_K(⟨m, p, n⟩)` for
  every inner dimension `p`.
* `stapleton_plus_one_symmetric`: `n m + p max(n, m) + min(n, m) ≤ R_K(⟨n, p, m⟩) + 1` for
  `n, m ≥ 4`, `p ≥ 3`.
* `stapleton_plus_one_prose`: the statement (S+1) of the prose with its hypotheses
  `n ≥ 4, p ≥ 3, m ≥ 4, (p − 1) m ≥ n − 1` (the last one is not used).
-/

namespace MatMulRank

universe u

/-- Transposition of matrices as a linear map. -/
def trL (K : Type u) [Field K] (a b : ℕ) :
    Matrix (Fin a) (Fin b) K →ₗ[K] Matrix (Fin b) (Fin a) K where
  toFun X := X.transpose
  map_add' X Y := Matrix.transpose_add X Y
  map_smul' c X := Matrix.transpose_smul c X

/-- The transposed algorithm `(β_t(Xᵀ), α_t(Yᵀ), C_tᵀ)` for any inner dimension. -/
def BilinearAlgorithm.transp {K : Type u} [Field K] {n p m r : ℕ}
    (alg : BilinearAlgorithm K n p m r) : BilinearAlgorithm K m p n r where
  alpha t := (alg.beta t).comp (trL K m p)
  beta t := (alg.alpha t).comp (trL K p n)
  coeff t := (alg.coeff t).transpose
  correct X Y := by
    have h := alg.correct Y.transpose X.transpose
    rw [← Matrix.transpose_mul] at h
    have h2 := congrArg Matrix.transpose h
    rw [Matrix.transpose_transpose] at h2
    rw [h2, Matrix.transpose_sum]
    refine Finset.sum_congr rfl fun t _ => ?_
    rw [Matrix.transpose_smul]
    exact congrArg (· • (alg.coeff t).transpose) (mul_comm _ _)

/-- Transposition: `R_K(⟨n, p, m⟩) = R_K(⟨m, p, n⟩)` for every inner dimension `p`. -/
theorem tensorRank_transpose (K : Type u) [Field K] (n p m : ℕ) :
    tensorRank K n p m = tensorRank K m p n := by
  unfold tensorRank
  congr 1
  ext r
  exact ⟨fun ⟨a⟩ => ⟨a.transp⟩, fun ⟨a⟩ => ⟨a.transp⟩⟩

/-- Stapleton plus one with unordered outer dimensions: `n, m ≥ 4`, `p ≥ 3`. -/
theorem stapleton_plus_one_symmetric (K : Type u) [Field K] (n p m : ℕ) (hn : 4 ≤ n)
    (hm : 4 ≤ m) (hp : 3 ≤ p) :
    n * m + p * max n m + min n m ≤ tensorRank K n p m + 1 := by
  rcases Nat.le_total n m with h | h
  · have hb := stapleton_plus_one_all K n p m hn hp h
    rw [Nat.add_mul] at hb
    rw [max_eq_right h, min_eq_left h]
    omega
  · have hb := stapleton_plus_one_all K m p n hm hp h
    rw [Nat.add_mul, Nat.mul_comm m n] at hb
    rw [tensorRank_transpose K n p m, max_eq_left h, min_eq_right h]
    omega

/-- The statement (S+1) of the prose, with its hypotheses `n ≥ 4, p ≥ 3, m ≥ 4,
(p − 1) m ≥ n − 1`; the last one is not used. -/
theorem stapleton_plus_one_prose (K : Type u) [Field K] (n p m : ℕ) (hn : 4 ≤ n) (hp : 3 ≤ p)
    (hm : 4 ≤ m) (_h : n - 1 ≤ (p - 1) * m) :
    (n + p) * m + n - 1 ≤ tensorRank K n p m := by
  rcases Nat.le_total n m with h | h
  · exact stapleton_plus_one_all K n p m hn hp h
  · have hb := stapleton_plus_one_symmetric K n p m hn hm hp
    rw [max_eq_left h, min_eq_right h] at hb
    obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le h
    have hk : k ≤ p * k := Nat.le_mul_of_pos_left k (by omega)
    have e1 : (m + k + p) * m = (m + k) * m + p * m := Nat.add_mul _ _ _
    have e2 : p * (m + k) = p * m + p * k := Nat.mul_add _ _ _
    omega

end MatMulRank

#print axioms MatMulRank.tensorRank_transpose
#print axioms MatMulRank.stapleton_plus_one_symmetric
#print axioms MatMulRank.stapleton_plus_one_prose
