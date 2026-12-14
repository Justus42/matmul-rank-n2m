module

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.SquareEnd

@[expose] public section

/-!
# Solution: proof of the statements of `SquareStatements.lean`

Exploration package `erkundung/n2n/lean/paket-quadrat/`, stage 4 (outside the project stages,
not checked, no status).

The definitions `MatMulRank.BilinearAlgorithm` and `MatMulRank.tensorRank` come from
`MatMulRank/Definitions.lean`, whose block of shared definitions is character for character
the block of `SquareStatements.lean`. This file does not import `SquareStatements.lean` (it
declares the same theorem names). It imports `MatMulRank.Solution` for the bridge
`MatMulRank.tensorRank_eq_yangBounds` between `MatMulRank.tensorRank` and
`YangBounds.tensorRank`, as `MatMulRank/SolutionPappus.lean` (branch `stufe16`) does.

The proofs only assemble theorems of `SquareEnd.lean`:

* `square_rank_ge`: `YangBounds.Square.square_rank_ge_of_five_le`, along
  `MatMulRank.tensorRank_eq_yangBounds`.
* `square_rank_ge_algorithm`: `square_rank_ge` and `tensorRank K n 2 n ≤ r` (`Nat.sInf_le`).
* `square_yang_plus_one`: `YangBounds.Square.square_yang_plus_one`, along the bridge.
* `square_rank_five_ge`: `square_rank_ge` at `n = 5`.

No `sorry`.
-/

namespace MatMulRank

universe u

/-- **`n² + 3n − 2 ≤ R_K(⟨n, 2, n⟩)`** over every field `K`, for every `n ≥ 5` (statement of
`SquareStatements.lean`). -/
theorem square_rank_ge (K : Type u) [Field K] (n : ℕ) (hn : 5 ≤ n) :
    n * n + 3 * n - 2 ≤ tensorRank K n 2 n := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.Square.square_rank_ge_of_five_le K n hn

/-- **Every bilinear algorithm for `⟨n, 2, n⟩` has length at least `n² + 3n − 2`**, over
every field `K`, for every `n ≥ 5` (statement of `SquareStatements.lean`). -/
theorem square_rank_ge_algorithm (K : Type u) [Field K] (n r : ℕ) (hn : 5 ≤ n)
    (alg : BilinearAlgorithm K n 2 n r) : n * n + 3 * n - 2 ≤ r :=
  (square_rank_ge K n hn).trans (Nat.sInf_le ⟨alg⟩)

/-- **Yang plus one for `⟨n, 2, n⟩`**: `(n + 2) n + (n − 3) + 1 ≤ R_K(⟨n, 2, n⟩)` over every
field `K`, for every `n ≥ 5` (statement of `SquareStatements.lean`). -/
theorem square_yang_plus_one (K : Type u) [Field K] (n : ℕ) (hn : 5 ≤ n) :
    (n + 2) * n + (n - 3) + 1 ≤ tensorRank K n 2 n := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.Square.square_yang_plus_one K n hn

/-- **`38 ≤ R_K(⟨5, 2, 5⟩)`** over every field `K` (statement of `SquareStatements.lean`). -/
theorem square_rank_five_ge (K : Type u) [Field K] : 38 ≤ tensorRank K 5 2 5 :=
  square_rank_ge K 5 le_rfl

end MatMulRank

#print axioms MatMulRank.square_rank_ge
#print axioms MatMulRank.square_rank_ge_algorithm
#print axioms MatMulRank.square_yang_plus_one
#print axioms MatMulRank.square_rank_five_ge
