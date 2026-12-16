module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.PlusOneEnd

@[expose] public section

/-!
# Solution: proof of the statement of `PlusOneStatements.lean`

Exploration package `erkundung/format-npm/lean/paket-stapleton/` (outside the project stages,
not checked, no status). Pattern: `erkundung/n2n/lean/paket-buendel/BundleSolution.lean`.

The definitions `MatMulRank.BilinearAlgorithm` and `MatMulRank.tensorRank` come from
`MatMulRank/Definitions.lean`, whose block of shared definitions is character for character
the block of `PlusOneStatements.lean`. This file does not import `PlusOneStatements.lean` (it
declares the same theorem name).

## The theorem used

`YangBounds.PlusOne.stapleton_rank_ge` (`PlusOneEnd.lean`) is stated over
`YangBounds.tensorRank` (the `Nat.find` definition of `YangBounds/Basic.lean`).

The bridge is the existing theorem `MatMulRank.tensorRank_eq_yangBounds`
(`MatMulRank/Solution.lean`), the same bridge that `BundleSolution.lean` and
`RectSolution.lean` use. No new bridge is built.

No `sorry`.
-/

namespace MatMulRank

universe u

/-- **Stapleton plus one for all `4 ≤ n ≤ m`, `p ≥ 3`**: `(n + p) m + n − 1 ≤ R_K(⟨n, p, m⟩)`
over every field `K` (statement of `PlusOneStatements.lean`). -/
theorem stapleton_plus_one_all (K : Type u) [Field K] (n p m : ℕ) (hn : 4 ≤ n) (hp : 3 ≤ p)
    (hm : n ≤ m) :
    (n + p) * m + n - 1 ≤ tensorRank K n p m := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.PlusOne.stapleton_rank_ge K n p m hn hp hm

end MatMulRank

#print axioms MatMulRank.stapleton_plus_one_all
