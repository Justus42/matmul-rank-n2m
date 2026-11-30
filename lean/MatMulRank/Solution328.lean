module

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.R328Endsatz

@[expose] public section

/-!
# Solution: proof of the statement `MatMulRank.rank_three_two_eight_eq_40`

Task S12-10 (stage 12, round 3): composition L-34 of `lean/prosa/s12_328_bauplan.md`
(Section 11.2, Section 12 item 6, Section 13), after the model of `MatMulRank/Solution327.lean`.

The definitions `MatMulRank.BilinearAlgorithm` and `MatMulRank.tensorRank` come from
`MatMulRank/Definitions.lean`, whose block of shared definitions is character for character
the block of `MatMulRank/Challenge328.lean` (checked by the job `lean-project.yml`). This file
does not import `MatMulRank.Challenge328` (it declares the same theorem name). It proves the
statement of `MatMulRank.rank_three_two_eight_eq_40` from the project's theorem
`YangBounds.R328.rank_eq_40` (`YangBounds/R328Endsatz.lean`), transported along the bridge
`MatMulRank.tensorRank_eq_yangBounds` (`MatMulRank/Solution.lean`).

This file has no `sorry` of its own. Its comparator configuration is `lean/comparator328.json`.
-/

namespace MatMulRank

universe u

/-- **The tensor rank of `⟨3, 2, 8⟩`** (statement of `MatMulRank/Challenge328.lean`).
For every field `K`: `R_K(⟨3, 2, 8⟩) = 40`. -/
theorem rank_three_two_eight_eq_40 (K : Type u) [Field K] : tensorRank K 3 2 8 = 40 := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.R328.rank_eq_40 K

end MatMulRank
