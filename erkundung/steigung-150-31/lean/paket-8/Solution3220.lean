module

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.SmallRanks

@[expose] public section

/-! # Tensor rank solution for ⟨3, 2, 20⟩ -/

namespace MatMulRank

universe u

theorem rank_three_two_twenty_ge_98 (K : Type u) [Field K]
    (hTwo : (2 : K) ≠ 0) :
    98 ≤ tensorRank K 3 2 20 := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.rank_3_2_20 K hTwo

end MatMulRank

#check MatMulRank.rank_three_two_twenty_ge_98
#print axioms MatMulRank.rank_three_two_twenty_ge_98
