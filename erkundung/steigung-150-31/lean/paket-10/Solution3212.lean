module

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.YangPlusOneSmall

@[expose] public section

/-! # Tensor rank solution for ⟨3, 2, 12⟩ -/

namespace MatMulRank

universe u

theorem rank_three_two_twelve_ge_59 (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0) :
    59 ≤ tensorRank K 3 2 12 := by
  rw [tensorRank_eq_yangBounds]
  have h := YangBounds.lower_bound_yang_plus_one_small K hTwo 12 (Or.inl rfl)
  omega

end MatMulRank

#check MatMulRank.rank_three_two_twelve_ge_59
#print axioms MatMulRank.rank_three_two_twelve_ge_59
