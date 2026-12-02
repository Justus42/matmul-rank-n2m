module

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.SlopeBound

@[expose] public section

/-! # The matrix multiplication tensor rank bound in the challenge definitions -/

namespace MatMulRank

universe u

theorem rank_three_two_slope_lower_bound (K : Type u) [Field K]
    (hTwo : (2 : K) ≠ 0) (m : ℕ) :
    2115 * m ≤ 440 * tensorRank K 3 2 m := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.Slope.rank_lower_bound K hTwo m

#print axioms rank_three_two_slope_lower_bound

end MatMulRank
