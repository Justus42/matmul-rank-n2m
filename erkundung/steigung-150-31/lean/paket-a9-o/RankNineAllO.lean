module

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.NineShortAnyChar
public import YangBounds.SmallRanksNine
public import YangBounds.Upper3x2x9
public import YangBounds.TorusBoundN

@[expose] public section

/-! # Package O: the tensor rank of ⟨3,2,9⟩ is 45 over every field

* `YangBounds.noCaseA_charTwo`: in characteristic two, profile A does not occur. For a pair
  `alg`, `M` with `CaseA alg M` (`noCaseA_iff`, package A), `diagonal_witness` (package B)
  gives a diagonal witness `f`, and `caseA_contradiction` (package N) gives `False`.
* `YangBounds.rank_3_2_9_all`: `45 ≤ tensorRank K 3 2 9` for every field `K`. If `2 = 0` in
  `K`, then `K` has characteristic two (`CharTwo.of_one_ne_zero_of_two_eq_zero`), so does
  `RatFunc K` (Mathlib instance via `charP_of_injective_algebraMap'`), and
  `rank_3_2_9_of_noCaseA` (package 11) applies with `noCaseA_charTwo (RatFunc K)`.
  Otherwise `rank_3_2_9` (package 7) applies.
* `MatMulRank.rank_three_two_nine_eq_all`: with the upper bound
  `Upper3x2x9.rank_three_two_nine_le_45` (package 8) and the bridge `tensorRank_eq_yangBounds`
  (`MatMulRank/Solution.lean`), the rank in the sense of the Challenge definitions is 45. No
  assumption on the characteristic.
-/

universe u

namespace YangBounds

/-- Profile A does not occur for length-44 algorithms over a field of characteristic two. -/
theorem noCaseA_charTwo (k : Type u) [Field k] [CharP k 2] : NoCaseA k :=
  Rigid.noCaseA_iff.mpr fun _ _ hA =>
    (Rigid.diagonal_witness hA).elim fun _ hf => Rigid.caseA_contradiction hA hf

/-- The tensor rank for ⟨3,2,9⟩ is at least 45 over every field. -/
theorem rank_3_2_9_all (K : Type u) [Field K] : 45 ≤ YangBounds.tensorRank K 3 2 9 := by
  by_cases hTwo : (2 : K) = 0
  · haveI : CharP K 2 := CharTwo.of_one_ne_zero_of_two_eq_zero one_ne_zero hTwo
    haveI : CharP (RatFunc K) 2 := inferInstance
    exact rank_3_2_9_of_noCaseA K (noCaseA_charTwo (RatFunc K))
  · exact rank_3_2_9 K hTwo

end YangBounds

namespace MatMulRank

/-- The tensor rank of ⟨3,2,9⟩ in the sense of `MatMulRank.Definitions` is 45 over every
field. -/
theorem rank_three_two_nine_eq_all (K : Type u) [Field K] : tensorRank K 3 2 9 = 45 := by
  rw [tensorRank_eq_yangBounds]
  exact le_antisymm (YangBounds.Upper3x2x9.rank_three_two_nine_le_45 K)
    (YangBounds.rank_3_2_9_all K)

end MatMulRank

#print axioms YangBounds.noCaseA_charTwo
#print axioms YangBounds.rank_3_2_9_all
#print axioms MatMulRank.rank_three_two_nine_eq_all
