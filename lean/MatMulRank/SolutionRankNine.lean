module

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.Upper3x2x9
public import YangBounds.RankNineAllO

@[expose] public section

/-!
# Solution: proof of the statement of `MatMulRank/ChallengeRankNine.lean`

The definitions `MatMulRank.BilinearAlgorithm` and `MatMulRank.tensorRank` come from
`MatMulRank/Definitions.lean`, whose block of shared definitions is character for character
the block of `MatMulRank/ChallengeRankNine.lean`. This file does not import
`MatMulRank.ChallengeRankNine` (it declares the same theorem name), and it imports no other
statement or solution file except `MatMulRank.Solution`, for the bridge
`MatMulRank.tensorRank_eq_yangBounds` between `MatMulRank.tensorRank` and
`YangBounds.tensorRank`.

The proof only assembles two theorems of the imported modules, both stated over
`YangBounds.tensorRank`:

* the upper bound `YangBounds.Upper3x2x9.rank_three_two_nine_le_45`
  (`YangBounds/Upper3x2x9.lean`): `R_K(⟨3, 2, 9⟩) ≤ 45` for every field;
* the lower bound `YangBounds.rank_3_2_9_all` (`YangBounds/RankNineAllO.lean`):
  `45 ≤ R_K(⟨3, 2, 9⟩)` for every field. Inside, it distinguishes `(2 : K) = 0`
  (`YangBounds.rank_3_2_9_of_noCaseA` with `YangBounds.noCaseA_charTwo`) from
  `(2 : K) ≠ 0` (`YangBounds.rank_3_2_9`).

The proof is the proof of `MatMulRank.rank_three_two_nine_eq_all` in
`YangBounds/RankNineAllO.lean`, character for character, under the name of the statement
file; that name differs because `YangBounds/RankNineAllO.lean` already declares
`MatMulRank.rank_three_two_nine_eq_all`.

No `sorry`, no own axiom, no `native_decide`.
-/

namespace MatMulRank

universe u

/-- **`R_K(⟨3, 2, 9⟩) = 45`**.
Range: the single format `⟨3, 2, 9⟩`. Field: every field `K`. -/
theorem rank_three_two_nine_eq_45_all (K : Type u) [Field K] :
    tensorRank K 3 2 9 = 45 := by
  rw [tensorRank_eq_yangBounds]
  exact le_antisymm (YangBounds.Upper3x2x9.rank_three_two_nine_le_45 K)
    (YangBounds.rank_3_2_9_all K)

end MatMulRank
