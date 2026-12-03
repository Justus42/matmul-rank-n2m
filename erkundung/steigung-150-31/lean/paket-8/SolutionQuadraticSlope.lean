module

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.SlopeQuadraticRank

@[expose] public section

/-! # Quadratic tensor rank lower bound solution -/

namespace MatMulRank

universe u

theorem rank_three_two_quadratic_slope_lower_bound (K : Type u) [Field K]
    (hTwo : (2 : K) ≠ 0) (m : ℕ) :
    606 * m ≤ 125 * tensorRank K 3 2 m := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.Slope.Brent.quadratic_rank_lower_bound K hTwo m

end MatMulRank

#check MatMulRank.rank_three_two_quadratic_slope_lower_bound
#print axioms MatMulRank.rank_three_two_quadratic_slope_lower_bound
