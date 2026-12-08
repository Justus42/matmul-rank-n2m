module

public import Mathlib.Algebra.Field.Defs
public import Mathlib.Algebra.Module.LinearMap.Defs
public import Mathlib.Data.Matrix.Mul
public import Mathlib.Order.Lattice.Nat

@[expose] public section

/-!
# Statement: two lower bounds for the tensor rank of `⟨3, 2, m⟩` matrix multiplication

This is a statement file in the format of `MatMulRank/ChallengeBundle.lean`. It imports only
Mathlib. Its block of shared definitions is character for character the block of
`MatMulRank/Challenge.lean`, `MatMulRank/Challenge327.lean`, `MatMulRank/Challenge328.lean`,
`MatMulRank/ChallengeFamily.lean`, `MatMulRank/ChallengeFamily3.lean`,
`MatMulRank/ChallengeSlope40283.lean` and `MatMulRank/ChallengeBundle.lean`.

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

## The claims

Both claims hold for every field `K` (no assumption on the characteristic, finiteness or
algebraic closedness; characteristic 2 is included).

* `MatMulRank.rank_three_two_yang_plus_one`: for every natural number `m ≥ 12`,
  `24 * m + 7 ≤ 5 * R_K(⟨3, 2, m⟩)`. In words: `R_K(⟨3, 2, m⟩)` is at least
  `⌈(24 * m + 7) / 5⌉ = ⌈(24 * m + 2) / 5⌉ + 1`, one more than the bound of Yang.
* `MatMulRank.rank_three_two_slope_63_13`: for every natural number `m`,
  `63 * m ≤ 13 * R_K(⟨3, 2, m⟩)`. In words: `R_K(⟨3, 2, m⟩) ≥ (63 / 13) * m`.

## Limitations of the statement

* The statements concern bilinear algorithms (tensor rank), not border rank, not symmetric
  rank and not commutative algorithms.
* The statements are lower bounds only; they make no claim about an upper bound.
* The first statement says nothing about `m < 12`.
* `tensorRank` is written as `sInf` of the set of lengths of bilinear algorithms. With Mathlib's
  convention `sInf ∅ = 0`, an empty set would make both inequalities false for `m ≥ 1`, not
  true, so the convention cannot make the claims vacuous. The set is not empty (schoolbook
  algorithm).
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

/-- **Yang plus one for `⟨3, 2, m⟩`, `m ≥ 12`.** For every field `K` and every natural number
`m ≥ 12`, every bilinear algorithm for the product of a `3 × 2` matrix and a `2 × m` matrix
over `K` needs at least `(24 * m + 7) / 5` multiplications:
`24 * m + 7 ≤ 5 * R_K(⟨3, 2, m⟩)`. -/
theorem rank_three_two_yang_plus_one (K : Type u) [Field K] (m : ℕ) (hm : 12 ≤ m) :
    24 * m + 7 ≤ 5 * tensorRank K 3 2 m := by
  sorry

/-- **The slope `63/13` for `⟨3, 2, m⟩`.** For every field `K` and every natural number
`m`, every bilinear algorithm for the product of a `3 × 2` matrix and a `2 × m` matrix over
`K` needs at least `(63 / 13) * m` multiplications: `63 * m ≤ 13 * R_K(⟨3, 2, m⟩)`. -/
theorem rank_three_two_slope_63_13 (K : Type u) [Field K] (m : ℕ) :
    63 * m ≤ 13 * tensorRank K 3 2 m := by
  sorry

end MatMulRank
