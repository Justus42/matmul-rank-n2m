module

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.SmallRanksAnyChar

@[expose] public section

/-! # Tensor rank solution for ⟨3, 2, 14⟩ -/

namespace MatMulRank

universe u

theorem rank_three_two_fourteen_ge_69 (K : Type u) [Field K] :
    69 ≤ tensorRank K 3 2 14 := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.rank_3_2_14_any K

end MatMulRank

#check MatMulRank.rank_three_two_fourteen_ge_69
#print axioms MatMulRank.rank_three_two_fourteen_ge_69
