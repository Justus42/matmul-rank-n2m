module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import Mathlib.Algebra.Field.Defs
public import Mathlib.Algebra.Module.LinearMap.Defs
public import Mathlib.Data.Matrix.Mul
public import Mathlib.Order.Lattice.Nat

@[expose] public section

/-!
# Statements: Yang plus one, Stapleton plus one, the bundle, `⟨3, 3, m⟩` from `m = 5`, `⟨4, 2, 5⟩`

Package `paket-plus-eins` (`erkundung/stufe17-vorbereitung/lean/paket-plus-eins/`), outside the
project stages, not checked, no status.

Role in this package: the joint statement file of the five end theorems, the statement module of
`comparatorPlusOneFamily.json`. It is not in the build list. It imports only Mathlib, with
exactly the imports of `MatMulRank/Definitions.lean`.
Its block of shared definitions is character for character the block of
`MatMulRank/Definitions.lean`. The proofs are in `PlusOneFamilySolution.lean`; this file has
`sorry`.

Origin (files of earlier packages, not part of this package): it joins the statements of the
statement files
`erkundung/n2n/lean/paket-buendel/BundleStatements.lean` (`yang_plus_one_all`),
`erkundung/format-npm/lean/paket-stapleton/PlusOneStatements.lean` (`stapleton_plus_one_all`) and
`erkundung/format-npm/lean/paket-stapleton/ThreeThreeFiveStatements.lean`
(`three_three_plus_one_ge_five`), and the statements of `plus_one_bundle`
(`erkundung/format-npm/lean/paket-stapleton/PlusOneBundle.lean`) and `rank_four_two_five_eq_32`
(`erkundung/n2n/lean/paket-425-obergrenze/Upper425Solution.lean`), which had no statement file of
their own.

## The notion

For a field `K` and natural numbers `n, l, m`, a *bilinear algorithm of length `r`* for
`⟨n, l, m⟩` is a family of `r` linear forms `α_k` on `n × l` matrices, `r` linear forms `β_k`
on `l × m` matrices and `r` matrices `C_k` of size `n × m` such that

  `A * B = ∑_{k < r} α_k(A) β_k(B) C_k`   for all `A ∈ K^{n×l}`, `B ∈ K^{l×m}`.

The *tensor rank* `R_K(⟨n, l, m⟩)` is the smallest such `r`. `MatMulRank.BilinearAlgorithm
K n l m r` formalises a bilinear algorithm of length `r`, and `MatMulRank.tensorRank K n l m`
formalises `R_K(⟨n, l, m⟩)`.

## The claims

| theorem | claim | range | field |
| --- | --- | --- | --- |
| `yang_plus_one_all` | `(n + 2) m + n − 2 ≤ R_K(⟨n, 2, m⟩)` | `4 ≤ n ≤ m` | every field |
| `stapleton_plus_one_all` | `(n + p) m + n − 1 ≤ R_K(⟨n, p, m⟩)` | `4 ≤ n ≤ m`, `p ≥ 3` | every field |
| `plus_one_bundle` | `(n + p) m + n − 2 + [p ≥ 3] ≤ R_K(⟨n, p, m⟩)` | `4 ≤ n ≤ m`, `p ≥ 2` | every field |
| `three_three_plus_one_ge_five` | `6m + 2 ≤ R_K(⟨3, 3, m⟩)` | `m ≥ 5` | every field |
| `rank_four_two_five_eq_32` | `R_K(⟨4, 2, 5⟩) = 32` | `n = 4, p = 2, m = 5` | `(2 : K) ≠ 0` |

"Every field" means: no assumption on `K` (any characteristic, finite or infinite). Subtraction
is truncated subtraction of natural numbers; in every range above the subtracted term is
smaller than the rest, so it is ordinary subtraction.

## Limitations of the statements

* The statements concern bilinear algorithms (tensor rank), not border rank, not symmetric
  rank and not commutative algorithms.
* Outside the ranges in the table nothing is claimed.
* `tensorRank` is written as `sInf` of the set of lengths of bilinear algorithms. With Mathlib's
  convention `sInf ∅ = 0`, an empty set would make a lower bound false, not true. The set is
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

/-- **Yang plus one for all `4 ≤ n ≤ m`**: `(n + 2) m + n − 2 ≤ R_K(⟨n, 2, m⟩)`.
Range: all natural numbers `n, m` with `4 ≤ n ≤ m`. Field: every field `K`. -/
theorem yang_plus_one_all (K : Type u) [Field K] (n m : ℕ) (hn : 4 ≤ n) (hm : n ≤ m) :
    (n + 2) * m + n - 2 ≤ tensorRank K n 2 m := by
  sorry

/-- **Stapleton plus one**: `(n + p) m + n − 1 ≤ R_K(⟨n, p, m⟩)`.
Range: all natural numbers `n, p, m` with `4 ≤ n ≤ m` and `p ≥ 3`. Field: every field `K`. -/
theorem stapleton_plus_one_all (K : Type u) [Field K] (n p m : ℕ) (hn : 4 ≤ n) (hp : 3 ≤ p)
    (hm : n ≤ m) :
    (n + p) * m + n - 1 ≤ tensorRank K n p m := by
  sorry

/-- **Bundle**: `(n + p) m + n − 2` for `p = 2` (Yang plus one) and one more for `p ≥ 3`
(Stapleton plus one).
Range: all natural numbers `n, p, m` with `4 ≤ n ≤ m` and `p ≥ 2`. Field: every field `K`. -/
theorem plus_one_bundle (K : Type u) [Field K] (n p m : ℕ) (hn : 4 ≤ n) (hp : 2 ≤ p)
    (hm : n ≤ m) :
    (n + p) * m + n - 2 + (if 3 ≤ p then 1 else 0) ≤ tensorRank K n p m := by
  sorry

/-- **`⟨3, 3, m⟩` plus one from `m = 5`**: `6m + 2 ≤ R_K(⟨3, 3, m⟩)`.
Range: all natural numbers `m ≥ 5`. Field: every field `K`. -/
theorem three_three_plus_one_ge_five (K : Type u) [Field K] (m : ℕ) (hm : 5 ≤ m) :
    6 * m + 2 ≤ tensorRank K 3 3 m := by
  sorry

/-- **`R_K(⟨4, 2, 5⟩) = 32`**.
Range: the single format `⟨4, 2, 5⟩`. Field: every field `K` with `(2 : K) ≠ 0`. -/
theorem rank_four_two_five_eq_32 (K : Type u) [Field K] (h2 : (2 : K) ≠ 0) :
    tensorRank K 4 2 5 = 32 := by
  sorry

end MatMulRank
