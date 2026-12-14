module

public import Mathlib.Algebra.Field.Defs
public import Mathlib.Algebra.Module.LinearMap.Defs
public import Mathlib.Data.Matrix.Mul
public import Mathlib.Order.Lattice.Nat
public import Mathlib.Analysis.Subadditive

@[expose] public section

/-!
# Statement: bounds for the tensor rank of `⟨3, 2, m⟩` matrix multiplication

This is a statement file in the format of `MatMulRank/ChallengeBundle6313.lean`. It imports
only Mathlib. Its block of shared definitions is character for character the block of
`MatMulRank/Definitions.lean` and of the other statement files. Its imports are those of
`MatMulRank/Definitions.lean` and one more, `Mathlib.Analysis.Subadditive`, for the real
numbers, `Filter.Tendsto` and the neighbourhood filter `𝓝` in `limit_bounds`.

## The notion

For a field `K` and natural numbers `n, l, m`, a *bilinear algorithm of length `r`* for
`⟨n, l, m⟩` is a family of `r` linear forms `α_k` on `n × l` matrices, `r` linear forms `β_k`
on `l × m` matrices and `r` matrices `C_k` of size `n × m` such that

  `A * B = ∑_{k < r} α_k(A) β_k(B) C_k`   for all `A ∈ K^{n×l}`, `B ∈ K^{l×m}`.

The *tensor rank* `R_K(⟨n, l, m⟩)` is the smallest such `r`, the least number of
multiplications of a bilinear (non-commutative) algorithm for the product of an `n × l` and
an `l × m` matrix over `K`. `MatMulRank.BilinearAlgorithm K n l m r` formalises a bilinear
algorithm of length `r`, and `MatMulRank.tensorRank K n l m` formalises `R_K(⟨n, l, m⟩)`.
Below, `R(m)` stands for `R_K(⟨3, 2, m⟩) = tensorRank K 3 2 m`.

## The claims

Every condition on the field is a hypothesis of the theorem, never an instance. Some theorems
assume that `K` has an element other than `0` and `1`, written `∃ a : K, a ≠ 0 ∧ a ≠ 1`
(equivalently: `K` has at least three elements, i.e. `K` is not the field with two elements).
Others assume `(2 : K) ≠ 0` (characteristic not 2). The rest assume nothing about `K`.

* `rank_16`: every field: `R(16) = 79`.
* `ranks_13_to_15`: if `K` has an element other than `0` and `1`:
  `R(13) = 64`, `R(14) = 69` and `R(15) = 74`.
* `upper_floor16`: every field, every `m ≥ 3`: `R(m) ≤ 5 * m - ⌊m / 16⌋`.
* `upper_floor25`: if `K` has an element other than `0` and `1`, every `m ≥ 3`:
  `R(m) ≤ 5 * m - ⌊2 * m / 25⌋`.
* `lower_all`: every field, every `m`: `165 * m ≤ 34 * R(m)`.
* `lower_ne_two`: if `(2 : K) ≠ 0`, every `m`: `1626 * m ≤ 335 * R(m)`.
* `rank_25_bounds`: if `K` has an element other than `0` and `1`: `122 ≤ R(25) ≤ 123`.
* `rank_99_bounds`: if `K` has an element other than `0` and `1`: `481 ≤ R(99) ≤ 486`.
* `limit_bounds`: every field: the sequence `R(m) / m` (in `ℝ`) converges to some `L` with
  `165 / 34 ≤ L ≤ 79 / 16`; moreover `1626 / 335 ≤ L` if `(2 : K) ≠ 0`, and `L ≤ 54 / 11` if
  `K` has an element other than `0` and `1`.

## Limitations of the statement

* The statements concern bilinear algorithms (tensor rank), not border rank, not symmetric
  rank and not commutative algorithms.
* In `upper_floor16` and `upper_floor25`, `-` and `/` are subtraction and division of natural
  numbers; `m / 16` and `(2 * m) / 25` are the floors, and they are at most `5 * m`, so the
  subtraction does not truncate.
* In `limit_bounds`, `R(m) / m` is a quotient of real numbers; at `m = 0` it is `0 / 0 = 0` in
  Lean, which does not affect the limit along `atTop`.
* `tensorRank` is written as `sInf` of the set of lengths of bilinear algorithms. With Mathlib's
  convention `sInf ∅ = 0`, an empty set would make the lower bounds and the exact values false
  for `m ≥ 1`, not true. The set is not empty (schoolbook algorithm).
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

open Filter
open scoped Topology

universe u

/-- **`R_K(⟨3, 2, 16⟩) = 79`** over every field `K`. -/
theorem rank_16 (K : Type u) [Field K] : tensorRank K 3 2 16 = 79 := by
  sorry

/-- **`R_K(⟨3, 2, m⟩)` for `m = 13, 14, 15`** over every field `K` with an element other than
`0` and `1`: `R(13) = 64`, `R(14) = 69`, `R(15) = 74`. -/
theorem ranks_13_to_15 (K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    tensorRank K 3 2 13 = 64 ∧ tensorRank K 3 2 14 = 69 ∧ tensorRank K 3 2 15 = 74 := by
  sorry

/-- **Upper bound `5 m - ⌊m / 16⌋`** over every field `K`, for every `m ≥ 3`. -/
theorem upper_floor16 (K : Type u) [Field K] (m : ℕ) (hm : 3 ≤ m) :
    tensorRank K 3 2 m ≤ 5 * m - m / 16 := by
  sorry

/-- **Upper bound `5 m - ⌊2 m / 25⌋`** over every field `K` with an element other than `0` and
`1`, for every `m ≥ 3`. -/
theorem upper_floor25 (K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) (m : ℕ)
    (hm : 3 ≤ m) : tensorRank K 3 2 m ≤ 5 * m - (2 * m) / 25 := by
  sorry

/-- **Lower bound `165 m ≤ 34 R(m)`** over every field `K`, for every `m`. -/
theorem lower_all (K : Type u) [Field K] (m : ℕ) :
    165 * m ≤ 34 * tensorRank K 3 2 m := by
  sorry

/-- **Lower bound `1626 m ≤ 335 R(m)`** over every field `K` with `2 ≠ 0`, for every `m`. -/
theorem lower_ne_two (K : Type u) [Field K] (h2 : (2 : K) ≠ 0) (m : ℕ) :
    1626 * m ≤ 335 * tensorRank K 3 2 m := by
  sorry

/-- **`122 ≤ R_K(⟨3, 2, 25⟩) ≤ 123`** over every field `K` with an element other than `0` and
`1`. -/
theorem rank_25_bounds (K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    122 ≤ tensorRank K 3 2 25 ∧ tensorRank K 3 2 25 ≤ 123 := by
  sorry

/-- **`481 ≤ R_K(⟨3, 2, 99⟩) ≤ 486`** over every field `K` with an element other than `0` and
`1`. -/
theorem rank_99_bounds (K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    481 ≤ tensorRank K 3 2 99 ∧ tensorRank K 3 2 99 ≤ 486 := by
  sorry

/-- **The limit of `R(m) / m`** over every field `K`: it exists and lies between `165 / 34` and
`79 / 16`; it is at least `1626 / 335` if `2 ≠ 0` in `K`, and at most `54 / 11` if `K` has an
element other than `0` and `1`. -/
theorem limit_bounds (K : Type u) [Field K] :
    ∃ L : ℝ, Tendsto (fun m : ℕ => (tensorRank K 3 2 m : ℝ) / m) atTop (𝓝 L) ∧
      (165 : ℝ) / 34 ≤ L ∧ L ≤ (79 : ℝ) / 16 ∧
      ((2 : K) ≠ 0 → (1626 : ℝ) / 335 ≤ L) ∧
      ((∃ a : K, a ≠ 0 ∧ a ≠ 1) → L ≤ (54 : ℝ) / 11) := by
  sorry

end MatMulRank
