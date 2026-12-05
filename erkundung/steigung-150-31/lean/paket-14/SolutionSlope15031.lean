module

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.SlopeRestProfiles

@[expose] public section

/-! # Solution: the slope 150/31 for ⟨3,2,m⟩, every characteristic -/

namespace MatMulRank

universe u

theorem rank_three_two_slope_150_31 (K : Type u) [Field K] (m : ℕ) :
    150 * m ≤ 31 * tensorRank K 3 2 m := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.lower_bound_slope_150_31 K m

end MatMulRank

#check MatMulRank.rank_three_two_slope_150_31
#print axioms MatMulRank.rank_three_two_slope_150_31
