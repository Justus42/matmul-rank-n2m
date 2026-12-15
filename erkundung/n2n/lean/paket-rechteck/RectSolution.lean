module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.RectEnd

@[expose] public section

/-!
# Solution: proof of the statements of `RectStatements.lean`

Exploration package `erkundung/n2n/lean/paket-rechteck/`, stage 1 (outside the project stages,
not checked, no status).

The definitions `MatMulRank.BilinearAlgorithm` and `MatMulRank.tensorRank` come from
`MatMulRank/Definitions.lean`, whose block of shared definitions is character for character
the block of `RectStatements.lean`. This file does not import `RectStatements.lean` (it declares
the same theorem names). It imports `MatMulRank.Solution` for the bridge
`MatMulRank.tensorRank_eq_yangBounds` between `MatMulRank.tensorRank` and
`YangBounds.tensorRank`, as `paket-quadrat/SquareSolution.lean` does.

The proofs only assemble theorems of `RectEnd.lean`:

* `rectangle_rank_ge`: `YangBounds.Rect.rectangle_rank_ge`, along
  `MatMulRank.tensorRank_eq_yangBounds`.
* `rectangle_rank_ge_algorithm`: `rectangle_rank_ge` and `tensorRank K n 2 m ≤ r`
  (`Nat.sInf_le`).
* `rectangle_yang_plus_one`: `YangBounds.Rect.rectangle_yang_plus_one`, along the bridge.
* `rectangle_square_case`: `YangBounds.Rect.rectangle_square_case`, along the bridge; that
  theorem is the main theorem at `m = n` (not the square package).

No `sorry`.
-/

namespace MatMulRank

universe u

/-- **`(n + 2) m + n − 2 ≤ R_K(⟨n, 2, m⟩)`** over every field `K`, for all `5 ≤ n ≤ m`
(statement of `RectStatements.lean`). -/
theorem rectangle_rank_ge (K : Type u) [Field K] (n m : ℕ) (hn : 5 ≤ n) (hm : n ≤ m) :
    (n + 2) * m + n - 2 ≤ tensorRank K n 2 m := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.Rect.rectangle_rank_ge K n m hn hm

/-- **Every bilinear algorithm for `⟨n, 2, m⟩` has length at least `(n + 2) m + n − 2`**,
over every field `K`, for all `5 ≤ n ≤ m` (statement of `RectStatements.lean`). -/
theorem rectangle_rank_ge_algorithm (K : Type u) [Field K] (n m r : ℕ) (hn : 5 ≤ n)
    (hm : n ≤ m) (alg : BilinearAlgorithm K n 2 m r) : (n + 2) * m + n - 2 ≤ r :=
  (rectangle_rank_ge K n m hn hm).trans (Nat.sInf_le ⟨alg⟩)

/-- **Yang plus one for `⟨n, 2, m⟩`**: `(n + 2) m + (n − 3) + 1 ≤ R_K(⟨n, 2, m⟩)` over every
field `K`, for all `5 ≤ n ≤ m` (statement of `RectStatements.lean`). -/
theorem rectangle_yang_plus_one (K : Type u) [Field K] (n m : ℕ) (hn : 5 ≤ n) (hm : n ≤ m) :
    (n + 2) * m + (n - 3) + 1 ≤ tensorRank K n 2 m := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.Rect.rectangle_yang_plus_one K n m hn hm

/-- **The square case**: `n² + 3n − 2 ≤ R_K(⟨n, 2, n⟩)` over every field `K`, for every
`n ≥ 5` (statement of `RectStatements.lean`). -/
theorem rectangle_square_case (K : Type u) [Field K] (n : ℕ) (hn : 5 ≤ n) :
    n * n + 3 * n - 2 ≤ tensorRank K n 2 n := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.Rect.rectangle_square_case K n hn

end MatMulRank

#print axioms MatMulRank.rectangle_rank_ge
#print axioms MatMulRank.rectangle_rank_ge_algorithm
#print axioms MatMulRank.rectangle_yang_plus_one
#print axioms MatMulRank.rectangle_square_case
