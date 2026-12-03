module

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.SmallRanksNine
public import YangBounds.Upper3x2x9

@[expose] public section

/-! # Tensor rank solution for ⟨3, 2, 9⟩ -/

namespace MatMulRank

universe u

theorem rank_three_two_nine_eq_45 (K : Type u) [Field K]
    (hTwo : (2 : K) ≠ 0) :
    tensorRank K 3 2 9 = 45 := by
  rw [tensorRank_eq_yangBounds]
  exact le_antisymm (YangBounds.Upper3x2x9.rank_three_two_nine_le_45 K)
    (YangBounds.rank_3_2_9 K hTwo)

end MatMulRank

#check MatMulRank.rank_three_two_nine_eq_45
#print axioms MatMulRank.rank_three_two_nine_eq_45
