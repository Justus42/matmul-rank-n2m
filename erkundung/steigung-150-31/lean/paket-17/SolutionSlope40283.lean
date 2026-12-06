module

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.SlopeKappa

@[expose] public section

/-! # Solution: the slope 402/83 for ⟨3,2,m⟩, every characteristic -/

namespace MatMulRank

universe u

theorem rank_three_two_slope_402_83 (K : Type u) [Field K] (m : ℕ) :
    402 * m ≤ 83 * tensorRank K 3 2 m := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.lower_bound_slope_402_83 K m

end MatMulRank

#check MatMulRank.rank_three_two_slope_402_83
#print axioms MatMulRank.rank_three_two_slope_402_83
