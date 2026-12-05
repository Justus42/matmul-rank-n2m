module

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.SlopeOmega

@[expose] public section

/-! # Solution: the slope 198/41 for ⟨3,2,m⟩, every characteristic -/

namespace MatMulRank

universe u

theorem rank_three_two_slope_198_41 (K : Type u) [Field K] (m : ℕ) :
    198 * m ≤ 41 * tensorRank K 3 2 m := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.lower_bound_slope_198_41 K m

end MatMulRank

#check MatMulRank.rank_three_two_slope_198_41
#print axioms MatMulRank.rank_three_two_slope_198_41
