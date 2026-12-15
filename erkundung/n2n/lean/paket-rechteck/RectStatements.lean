module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import Mathlib.Algebra.Field.Defs
public import Mathlib.Algebra.Module.LinearMap.Defs
public import Mathlib.Data.Matrix.Mul
public import Mathlib.Order.Lattice.Nat

@[expose] public section

/-!
# Statement: a lower bound for the tensor rank of rectangular `⟨n, 2, m⟩` matrix multiplication

This is a statement file in the format of `paket-quadrat/SquareStatements.lean` and
`MatMulRank/ChallengePappus.lean` (branch `stufe16`). It imports only Mathlib, with exactly the
imports of `MatMulRank/Definitions.lean`. Its block of shared definitions is character for
character the block of `MatMulRank/Definitions.lean`.

Status: exploration package `erkundung/n2n/lean/paket-rechteck/`, outside the project stages,
not checked, no status. The proofs are in `RectSolution.lean` of the same package.

## The notion

For a field `K` and natural numbers `n, l, m`, a *bilinear algorithm of length `r`* for
`⟨n, l, m⟩` is a family of `r` linear forms `α_k` on `n × l` matrices, `r` linear forms `β_k`
on `l × m` matrices and `r` matrices `C_k` of size `n × m` such that

  `A * B = ∑_{k < r} α_k(A) β_k(B) C_k`   for all `A ∈ K^{n×l}`, `B ∈ K^{l×m}`.

The *tensor rank* `R_K(⟨n, l, m⟩)` is the smallest such `r`. `MatMulRank.BilinearAlgorithm
K n l m r` formalises a bilinear algorithm of length `r`, and `MatMulRank.tensorRank K n l m`
formalises `R_K(⟨n, l, m⟩)`. Below, `R(n, m)` stands for `R_K(⟨n, 2, m⟩) = tensorRank K n 2 m`,
the product of an `n × 2` and a `2 × m` matrix.

## The claims

No theorem assumes anything about the field `K`.

* `rectangle_rank_ge`: every field, all `5 ≤ n ≤ m`: `(n + 2) * m + n - 2 ≤ R(n, m)`.
* `rectangle_rank_ge_algorithm`: every field, all `5 ≤ n ≤ m`: every bilinear algorithm for
  `⟨n, 2, m⟩` has length at least `(n + 2) * m + n - 2`.
* `rectangle_yang_plus_one`: every field, all `5 ≤ n ≤ m`:
  `(n + 2) * m + (n - 3) + 1 ≤ R(n, m)`, one more than Yang's bound `(n + 2) m + (n - 3)`
  (J. Yang, arXiv:2609.14393v3, Theorem 2).
* `rectangle_square_case`: every field, every `n ≥ 5`: `n * n + 3 * n - 2 ≤ R(n, n)`. This is
  the case `m = n`; its statement is character for character the statement of `square_rank_ge`
  in `paket-quadrat/SquareStatements.lean`.

## Limitations of the statement

* The statements concern bilinear algorithms (tensor rank), not border rank, not symmetric
  rank and not commutative algorithms.
* Only `m ≥ n` is claimed. By the symmetry of the matrix multiplication tensor the case
  `m < n` would follow for `⟨n, 2, m⟩` with the roles of `n` and `m` exchanged; it is not
  stated here.
* `-` is subtraction of natural numbers. For `5 ≤ n ≤ m` neither `(n + 2) * m + n - 2`,
  `n - 3` nor `n * n + 3 * n - 2` truncates.
* `tensorRank` is written as `sInf` of the set of lengths of bilinear algorithms. With Mathlib's
  convention `sInf ∅ = 0`, an empty set would make the lower bounds false, not true. The set is
  not empty (schoolbook algorithm).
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

/-- **`(n + 2) m + n − 2 ≤ R_K(⟨n, 2, m⟩)`** over every field `K`, for all `5 ≤ n ≤ m`. -/
theorem rectangle_rank_ge (K : Type u) [Field K] (n m : ℕ) (hn : 5 ≤ n) (hm : n ≤ m) :
    (n + 2) * m + n - 2 ≤ tensorRank K n 2 m := by
  sorry

/-- **Every bilinear algorithm for `⟨n, 2, m⟩` has length at least `(n + 2) m + n − 2`**,
over every field `K`, for all `5 ≤ n ≤ m`. -/
theorem rectangle_rank_ge_algorithm (K : Type u) [Field K] (n m r : ℕ) (hn : 5 ≤ n)
    (hm : n ≤ m) (alg : BilinearAlgorithm K n 2 m r) : (n + 2) * m + n - 2 ≤ r := by
  sorry

/-- **Yang plus one for `⟨n, 2, m⟩`**: `(n + 2) m + (n − 3) + 1 ≤ R_K(⟨n, 2, m⟩)` over every
field `K`, for all `5 ≤ n ≤ m`. -/
theorem rectangle_yang_plus_one (K : Type u) [Field K] (n m : ℕ) (hn : 5 ≤ n) (hm : n ≤ m) :
    (n + 2) * m + (n - 3) + 1 ≤ tensorRank K n 2 m := by
  sorry

/-- **The square case**: `n² + 3n − 2 ≤ R_K(⟨n, 2, n⟩)` over every field `K`, for every
`n ≥ 5` (the statement of `square_rank_ge` in `paket-quadrat/SquareStatements.lean`). -/
theorem rectangle_square_case (K : Type u) [Field K] (n : ℕ) (hn : 5 ≤ n) :
    n * n + 3 * n - 2 ≤ tensorRank K n 2 n := by
  sorry

end MatMulRank
