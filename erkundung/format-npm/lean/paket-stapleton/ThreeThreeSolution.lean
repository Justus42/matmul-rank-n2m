module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.ThreeThreeEnd

@[expose] public section

/-!
# Solution: proof of the statement of `ThreeThreeStatements.lean`

Exploration package `erkundung/format-npm/lean/paket-stapleton/` (outside the project stages,
not checked, no status). Pattern: `PlusOneSolution.lean` (same package).

The definitions `MatMulRank.BilinearAlgorithm` and `MatMulRank.tensorRank` come from
`MatMulRank/Definitions.lean`, whose block of shared definitions is character for character
the block of `ThreeThreeStatements.lean`. This file does not import `ThreeThreeStatements.lean`
(it declares the same theorem name).

## The theorem used

`YangBounds.ThreeThree.three_three_rank_ge` (`ThreeThreeEnd.lean`) is stated over
`YangBounds.tensorRank` (the `Nat.find` definition of `YangBounds/Basic.lean`).
The bridge is the existing theorem `MatMulRank.tensorRank_eq_yangBounds`
(`MatMulRank/Solution.lean`), the same bridge that `PlusOneSolution.lean` uses. No new bridge is
built.

No `sorry`.
-/

namespace MatMulRank

universe u

/-- **⟨3, 3, m⟩ plus one**: `6m + 2 ≤ R_K(⟨3, 3, m⟩)` for `m ≥ 7`, over every field `K`
(statement of `ThreeThreeStatements.lean`). -/
theorem three_three_plus_one (K : Type u) [Field K] (m : ℕ) (hm : 7 ≤ m) :
    6 * m + 2 ≤ tensorRank K 3 3 m := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.ThreeThree.three_three_rank_ge K m hm

end MatMulRank

/-! ## Axiom check (output appears in the build log) -/

#print axioms MatMulRank.three_three_plus_one
