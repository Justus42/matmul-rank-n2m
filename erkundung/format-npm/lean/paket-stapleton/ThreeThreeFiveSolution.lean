module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.ThreeThreeDichotomy

@[expose] public section

/-!
# Solution: proof of the statement of `ThreeThreeFiveStatements.lean`

Exploration package `erkundung/format-npm/lean/paket-stapleton/` (outside the project stages,
not checked, no status). Pattern: `ThreeThreeSolution.lean` (same package).

The definitions `MatMulRank.BilinearAlgorithm` and `MatMulRank.tensorRank` come from
`MatMulRank/Definitions.lean`, whose block of shared definitions is character for character
the block of `ThreeThreeFiveStatements.lean`. This file does not import
`ThreeThreeFiveStatements.lean` (it declares the same theorem name).

## The theorem used

`YangBounds.ThreeThree.three_three_rank_ge_five` (`ThreeThreeDichotomy.lean`) is stated over
`YangBounds.tensorRank` (the `Nat.find` definition of `YangBounds/Basic.lean`).
The bridge is the existing theorem `MatMulRank.tensorRank_eq_yangBounds`
(`MatMulRank/Solution.lean`), the same bridge that `ThreeThreeSolution.lean` uses. No new bridge
is built.

No `sorry`.
-/

namespace MatMulRank

universe u

/-- **⟨3, 3, m⟩ plus one from `m = 5`**: `6m + 2 ≤ R_K(⟨3, 3, m⟩)` for `m ≥ 5`, over every
field `K` (statement of `ThreeThreeFiveStatements.lean`). -/
theorem three_three_plus_one_ge_five (K : Type u) [Field K] (m : ℕ) (hm : 5 ≤ m) :
    6 * m + 2 ≤ tensorRank K 3 3 m := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.ThreeThree.three_three_rank_ge_five K m hm

end MatMulRank

/-! ## Axiom check (output appears in the build log) -/

#print axioms MatMulRank.three_three_plus_one_ge_five
