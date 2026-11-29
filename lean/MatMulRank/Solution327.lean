module

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.K327Endsatz

@[expose] public section

/-!
# Solution: proof of the Challenge `MatMulRank.rank_three_two_seven_eq_35`

Task S6-04 (stage 6, round 2): composition G-32 of `lean/prosa/s6_327_bauplan.md`
(Section 3.4 and Section 5).

The definitions `MatMulRank.BilinearAlgorithm` and `MatMulRank.tensorRank` come from
`MatMulRank/Definitions.lean`, whose block of shared definitions is character for character
the block of `MatMulRank/Challenge.lean` and of `MatMulRank/Challenge327.lean`. This file does
not import `MatMulRank.Challenge327` (it declares the same theorem name). It proves the
statement of `MatMulRank.rank_three_two_seven_eq_35` from the project's theorem
`YangBounds.K327.rank_eq_35` (`YangBounds/K327Endsatz.lean`), transported along the bridge
`MatMulRank.tensorRank_eq_yangBounds` (`MatMulRank/Solution.lean`).

This file has no `sorry` of its own. As long as statements of the skeleton are open, the
axiom report shows `sorryAx` for this theorem.
-/

namespace MatMulRank

universe u

/-- **The tensor rank of `⟨3, 2, 7⟩`** (statement of the Challenge `MatMulRank/Challenge327.lean`).
For every field `K`: `R_K(⟨3, 2, 7⟩) = 35`. -/
theorem rank_three_two_seven_eq_35 (K : Type u) [Field K] : tensorRank K 3 2 7 = 35 := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.K327.rank_eq_35 K

end MatMulRank
