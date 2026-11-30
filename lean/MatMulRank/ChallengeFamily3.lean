module

public import Mathlib.Algebra.Field.Defs
public import Mathlib.Algebra.Module.LinearMap.Defs
public import Mathlib.Data.Matrix.Mul
public import Mathlib.Order.Lattice.Nat

@[expose] public section

/-!
# Statement: a lower bound for the tensor rank of `⟨3, 2, 5k + 3⟩` matrix multiplication

This is a statement file in the format of `MatMulRank/ChallengeFamily.lean`. It imports only
Mathlib. Its block of shared definitions is character for character the block of
`MatMulRank/Challenge.lean`, `MatMulRank/Challenge327.lean` and
`MatMulRank/ChallengeFamily.lean`.

## The notion

For a field `K` and natural numbers `n, l, m`, a *bilinear algorithm of length `r`* for
`⟨n, l, m⟩` is a family of `r` linear forms `α_k` on `n × l` matrices, `r` linear forms `β_k`
on `l × m` matrices and `r` matrices `C_k` of size `n × m` such that

  `A * B = ∑_{k < r} α_k(A) β_k(B) C_k`   for all `A ∈ K^{n×l}`, `B ∈ K^{l×m}`.

The *tensor rank* `R_K(⟨n, l, m⟩)` is the smallest such `r`. Equivalently, it is the tensor
rank of the matrix multiplication tensor `⟨n, l, m⟩` over `K`, i.e. the least number of
multiplications of a bilinear (non-commutative) algorithm for the product of an `n × l` and
an `l × m` matrix over `K`.

`MatMulRank.BilinearAlgorithm K n l m r` formalises a bilinear algorithm of length `r`, and
`MatMulRank.tensorRank K n l m` formalises `R_K(⟨n, l, m⟩)`.

## The claim

`MatMulRank.lower_bound_family3`: for every field `K` (no assumption on the characteristic,
finiteness or algebraic closedness) and every natural number `k ≥ 2`,
`24 * k + 16 ≤ R_K(⟨3, 2, 5 * k + 3⟩)`.

In words: for `k ≥ 2`, a `3 × 2` and a `2 × (5k + 3)` matrix cannot be multiplied by a
bilinear algorithm with `24 * k + 15` or fewer multiplications, over any field.

For `k = 2` the claim reads `64 ≤ R_K(⟨3, 2, 13⟩)`.

## Limitations of the statement

* The statement concerns bilinear algorithms (tensor rank), not border rank, not symmetric
  rank and not commutative algorithms.
* The statement is a lower bound only; it makes no claim about an upper bound.
* The statement says nothing about `k = 0` or `k = 1` (`⟨3, 2, 3⟩`, `⟨3, 2, 8⟩`).
* `tensorRank` is written as `sInf` of the set of lengths of bilinear algorithms. With Mathlib's
  convention `sInf ∅ = 0`, an empty set would make `24 * k + 16 ≤ tensorRank K 3 2 (5 * k + 3)`
  false, not true, so the convention cannot make the claim vacuous. The set is not empty
  (schoolbook algorithm).
-/

-- BEGIN SHARED DEFINITIONS (identical in MatMulRank/Challenge.lean and MatMulRank/Definitions.lean)

namespace MatMulRank

open scoped BigOperators

universe u

/-- A bilinear algorithm of length `r` for `⟨n, l, m⟩` matrix multiplication over the field `K`:
linear forms `alpha k` on `n × l` matrices, linear forms `beta k` on `l × m` matrices and
fixed `n × m` matrices `coeff k` (for `k : Fin r`) with
`A * B = ∑ k, (alpha k A * beta k B) • coeff k` for all `A`, `B`.
Here `A * B` is the ordinary Mathlib matrix product. In the usual language of algebraic
complexity this is a decomposition of the matrix multiplication tensor `⟨n, l, m⟩` into `r`
tensors of rank one. -/
structure BilinearAlgorithm (K : Type u) [Field K] (n l m r : ℕ) where
  alpha : Fin r → (Matrix (Fin n) (Fin l) K →ₗ[K] K)
  beta : Fin r → (Matrix (Fin l) (Fin m) K →ₗ[K] K)
  coeff : Fin r → Matrix (Fin n) (Fin m) K
  correct : ∀ (A : Matrix (Fin n) (Fin l) K) (B : Matrix (Fin l) (Fin m) K),
    A * B = ∑ k : Fin r, (alpha k A * beta k B) • coeff k

/-- `R_K(⟨n, l, m⟩)`, the tensor rank of `⟨n, l, m⟩` matrix multiplication over the field `K`:
the smallest length `r` of a bilinear algorithm for `⟨n, l, m⟩` over `K`.
It is written as the infimum of a set of natural numbers. The set is never empty (the
schoolbook algorithm has length `n * l * m`), so the infimum is its least element; Mathlib's
convention `sInf ∅ = 0` is never used. -/
noncomputable def tensorRank (K : Type u) [Field K] (n l m : ℕ) : ℕ :=
  sInf {r : ℕ | Nonempty (BilinearAlgorithm K n l m r)}

end MatMulRank

-- END SHARED DEFINITIONS

namespace MatMulRank

universe u

/-- **A lower bound for the tensor rank of `⟨3, 2, 5k + 3⟩`.** For every field `K` and every
natural number `k ≥ 2`, every bilinear algorithm for the product of a `3 × 2` matrix and a
`2 × (5k + 3)` matrix over `K` needs at least `24 * k + 16` multiplications:
`24 * k + 16 ≤ R_K(⟨3, 2, 5k + 3⟩)`. -/
theorem lower_bound_family3 (K : Type u) [Field K] (k : ℕ) (hk : 2 ≤ k) :
    24 * k + 16 ≤ tensorRank K 3 2 (5 * k + 3) := by
  sorry

end MatMulRank
