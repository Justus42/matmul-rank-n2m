module

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.YangPlusOneAnyChar

@[expose] public section

/-! # Tensor rank solution for ⟨3, 2, 12⟩ in every characteristic -/

namespace MatMulRank

universe u

theorem rank_three_two_twelve_ge_59_any (K : Type u) [Field K] :
    59 ≤ tensorRank K 3 2 12 := by
  rw [tensorRank_eq_yangBounds]
  have h := YangBounds.lower_bound_yang_plus_one_small_any K 12 (Or.inl rfl)
  omega

end MatMulRank

#check MatMulRank.rank_three_two_twelve_ge_59_any
#print axioms MatMulRank.rank_three_two_twelve_ge_59_any
