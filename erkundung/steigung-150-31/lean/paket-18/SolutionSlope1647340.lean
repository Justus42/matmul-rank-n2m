module

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.SlopePairSpace

@[expose] public section

/-! # Solution: the slope 1647/340 for ⟨3,2,m⟩, every characteristic -/

namespace MatMulRank

universe u

theorem rank_three_two_slope_1647_340 (K : Type u) [Field K] (m : ℕ) :
    1647 * m ≤ 340 * tensorRank K 3 2 m := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.lower_bound_slope_1647_340 K m

end MatMulRank

#check MatMulRank.rank_three_two_slope_1647_340
#print axioms MatMulRank.rank_three_two_slope_1647_340
