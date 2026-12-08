module

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import MatMulRank.YangPlusOneBundle
public import YangBounds.SlopeSixtyThreeFinal

@[expose] public section

/-!
# Solution: proof of the statements of `MatMulRank/ChallengeBundle6313.lean`

The definitions `MatMulRank.BilinearAlgorithm` and `MatMulRank.tensorRank` come from
`MatMulRank/Definitions.lean`, whose block of shared definitions is character for character
the block of `MatMulRank/ChallengeBundle6313.lean`. This file does not import
`MatMulRank.ChallengeBundle6313` (it declares the same theorem names). It does not import
`MatMulRank.SolutionBundle` either: both files declare `MatMulRank.rank_three_two_yang_plus_one`,
so the two modules are never imported together.

* `MatMulRank.rank_three_two_yang_plus_one` is `MatMulRank.yang_plus_one_from_twelve`
  (`MatMulRank/YangPlusOneBundle.lean`), as in `MatMulRank/SolutionBundle.lean`.
* `MatMulRank.rank_three_two_slope_63_13` is `YangBounds.lower_bound_slope_63_13`
  (`YangBounds/SlopeSixtyThreeFinal.lean`), transported along `MatMulRank.tensorRank_eq_yangBounds`
  (`MatMulRank/Solution.lean`).

This file has no `sorry` of its own. Its comparator configuration is `comparatorBundle6313.json`.
-/

namespace MatMulRank

universe u

/-- **Yang plus one for `⟨3, 2, m⟩`, `m ≥ 12`** (statement of `MatMulRank/ChallengeBundle6313.lean`).
For every field `K` and every `m ≥ 12`: `24 * m + 7 ≤ 5 * R_K(⟨3, 2, m⟩)`. -/
theorem rank_three_two_yang_plus_one (K : Type u) [Field K] (m : ℕ) (hm : 12 ≤ m) :
    24 * m + 7 ≤ 5 * tensorRank K 3 2 m :=
  yang_plus_one_from_twelve K m hm

/-- **The slope `63/13` for `⟨3, 2, m⟩`** (statement of `MatMulRank/ChallengeBundle6313.lean`).
For every field `K` and every `m`: `63 * m ≤ 13 * R_K(⟨3, 2, m⟩)`. -/
theorem rank_three_two_slope_63_13 (K : Type u) [Field K] (m : ℕ) :
    63 * m ≤ 13 * tensorRank K 3 2 m := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.lower_bound_slope_63_13 K m

end MatMulRank

#print axioms MatMulRank.rank_three_two_yang_plus_one
#print axioms MatMulRank.rank_three_two_slope_63_13
