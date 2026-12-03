module

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.YangPlusOneSmall

@[expose] public section

/-! # Tensor rank solution for ⟨3, 2, 13⟩ -/

namespace MatMulRank

universe u

theorem rank_three_two_thirteen_ge_64 (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0) :
    64 ≤ tensorRank K 3 2 13 := by
  rw [tensorRank_eq_yangBounds]
  have h := YangBounds.lower_bound_yang_plus_one_small K hTwo 13 (Or.inr rfl)
  omega

end MatMulRank

#check MatMulRank.rank_three_two_thirteen_ge_64
#print axioms MatMulRank.rank_three_two_thirteen_ge_64
