module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import Mathlib.Algebra.Field.Defs
public import Mathlib.Algebra.Module.LinearMap.Defs
public import Mathlib.Data.Matrix.Mul
public import Mathlib.Order.Lattice.Nat

@[expose] public section

/-!
# Statement: Stapleton's bound plus one for `⟨n, p, m⟩`, `p ≥ 3`, for all `4 ≤ n ≤ m`

This is a statement file in the format of `paket-buendel/BundleStatements.lean`
(`erkundung/n2n/lean/`). It imports only Mathlib, with exactly the imports of
`MatMulRank/Definitions.lean`. Its block of shared definitions is character for character the
block of `MatMulRank/Definitions.lean` (and of `paket-buendel/BundleStatements.lean`).

Status: exploration package `erkundung/format-npm/lean/paket-stapleton/`, outside the project
stages, not checked, no status. There is no proof yet; the statement is the target of the stages
E1 to E6 of `erkundung/format-npm/opus-buendelung-stapleton-yang.md` (draft §7 there).

## The notion

For a field `K` and natural numbers `n, l, m`, a *bilinear algorithm of length `r`* for
`⟨n, l, m⟩` is a family of `r` linear forms `α_k` on `n × l` matrices, `r` linear forms `β_k`
on `l × m` matrices and `r` matrices `C_k` of size `n × m` such that

  `A * B = ∑_{k < r} α_k(A) β_k(B) C_k`   for all `A ∈ K^{n×l}`, `B ∈ K^{l×m}`.

The *tensor rank* `R_K(⟨n, l, m⟩)` is the smallest such `r`. `MatMulRank.BilinearAlgorithm
K n l m r` formalises a bilinear algorithm of length `r`, and `MatMulRank.tensorRank K n l m`
formalises `R_K(⟨n, l, m⟩)`.

## The claim

* `stapleton_plus_one_all`: every field `K`, all natural numbers `n, p, m` with `4 ≤ n ≤ m`
  and `3 ≤ p`: `(n + p) * m + n - 1 ≤ R_K(⟨n, p, m⟩)`.

The theorem assumes nothing about the field `K` (any characteristic, finite or infinite).
Stapleton's bound (Zenodo 24732045) is `(n + p) m + n − 2` for `n ≥ 4`, `p ≥ 3`,
`n − 1 ≤ (p − 1) m`; the claimed bound is one more. For `p = 2` the same formula
`(n + p) m + n − 2` is Yang plus one (`yang_plus_one_all` of `paket-buendel`).

## Limitations of the statement

* The statement concerns bilinear algorithms (tensor rank), not border rank, not symmetric
  rank and not commutative algorithms.
* Only `n ≤ m` is claimed. The case `m < n` follows by transposition,
  `R_K(⟨n, p, m⟩) = R_K(⟨m, p, n⟩)` (draft §7 of the report named above); it is not stated here.
* `-` is subtraction of natural numbers. For `4 ≤ n`, `(n + p) * m + n - 1` does not truncate.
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

/-- **Stapleton plus one for all `4 ≤ n ≤ m`, `p ≥ 3`**: `(n + p) m + n − 1 ≤ R_K(⟨n, p, m⟩)`
over every field `K`. -/
theorem stapleton_plus_one_all (K : Type u) [Field K] (n p m : ℕ) (hn : 4 ≤ n) (hp : 3 ≤ p)
    (hm : n ≤ m) :
    (n + p) * m + n - 1 ≤ tensorRank K n p m := by
  sorry

end MatMulRank
