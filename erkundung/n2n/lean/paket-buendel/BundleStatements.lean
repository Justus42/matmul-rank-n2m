module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import Mathlib.Algebra.Field.Defs
public import Mathlib.Algebra.Module.LinearMap.Defs
public import Mathlib.Data.Matrix.Mul
public import Mathlib.Order.Lattice.Nat

@[expose] public section

/-!
# Statement: Yang's bound plus one for `⟨n, 2, m⟩` for all `4 ≤ n ≤ m`

This is a statement file in the format of `paket-rechteck/RectStatements.lean`. It imports only
Mathlib, with exactly the imports of `MatMulRank/Definitions.lean`. Its block of shared
definitions is character for character the block of `MatMulRank/Definitions.lean` (and of
`paket-rechteck/RectStatements.lean`).

Status: exploration package `erkundung/n2n/lean/paket-buendel/`, outside the project stages,
not checked, no status. The proof is in `BundleSolution.lean` of the same package.

## The notion

For a field `K` and natural numbers `n, l, m`, a *bilinear algorithm of length `r`* for
`⟨n, l, m⟩` is a family of `r` linear forms `α_k` on `n × l` matrices, `r` linear forms `β_k`
on `l × m` matrices and `r` matrices `C_k` of size `n × m` such that

  `A * B = ∑_{k < r} α_k(A) β_k(B) C_k`   for all `A ∈ K^{n×l}`, `B ∈ K^{l×m}`.

The *tensor rank* `R_K(⟨n, l, m⟩)` is the smallest such `r`. `MatMulRank.BilinearAlgorithm
K n l m r` formalises a bilinear algorithm of length `r`, and `MatMulRank.tensorRank K n l m`
formalises `R_K(⟨n, l, m⟩)`. Below, `R(n, m)` stands for `R_K(⟨n, 2, m⟩) = tensorRank K n 2 m`,
the product of an `n × 2` and a `2 × m` matrix.

## The claim

* `yang_plus_one_all`: every field `K`, all natural numbers `n, m` with `4 ≤ n ≤ m`:
  `(n + 2) * m + n - 2 ≤ R(n, m)`.

The theorem assumes nothing about the field `K` (any characteristic, finite or infinite).
Yang's bound (J. Yang, arXiv:2609.14393v3, Theorem 2) is `(n + 2) m + (n − 3)`; the claimed
bound `(n + 2) m + n − 2` is one more. In particular, for `n = 4` it says `6m + 2 ≤ R(4, m)` for
every `m ≥ 4` (`26 ≤ R(4, 4)`, `32 ≤ R(4, 5)`).

## Limitations of the statement

* The statement concerns bilinear algorithms (tensor rank), not border rank, not symmetric
  rank and not commutative algorithms.
* Only `m ≥ n` is claimed. By the symmetry of the matrix multiplication tensor the case
  `m < n` would follow for `⟨n, 2, m⟩` with the roles of `n` and `m` exchanged; it is not
  stated here.
* `-` is subtraction of natural numbers. For `4 ≤ n ≤ m`, `(n + 2) * m + n - 2` does not
  truncate.
* `tensorRank` is written as `sInf` of the set of lengths of bilinear algorithms. With Mathlib's
  convention `sInf ∅ = 0`, an empty set would make the lower bound false, not true. The set is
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

/-- **Yang plus one for all `4 ≤ n ≤ m`**: `(n + 2) m + n − 2 ≤ R_K(⟨n, 2, m⟩)` over every field
`K`, for all natural numbers `n, m` with `4 ≤ n ≤ m`. -/
theorem yang_plus_one_all (K : Type u) [Field K] (n m : ℕ) (hn : 4 ≤ n) (hm : n ≤ m) :
    (n + 2) * m + n - 2 ≤ tensorRank K n 2 m := by
  sorry

end MatMulRank
