module

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.YangPlusOne

@[expose] public section

/-! # Solution for the strengthened family bound -/

namespace MatMulRank

universe u

theorem rank_three_two_yang_plus_one (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0)
    (m : ℕ) (hm : 17 ≤ m) :
    24 * m + 7 ≤ 5 * tensorRank K 3 2 m := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.lower_bound_yang_plus_one K hTwo m hm

end MatMulRank

#check MatMulRank.rank_three_two_yang_plus_one
#print axioms MatMulRank.rank_three_two_yang_plus_one
