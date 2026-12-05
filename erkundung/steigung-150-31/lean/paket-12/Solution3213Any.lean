module

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.YangPlusOneAnyChar

@[expose] public section

/-! # Tensor rank solution for ⟨3, 2, 13⟩ in every characteristic -/

namespace MatMulRank

universe u

theorem rank_three_two_thirteen_ge_64_any (K : Type u) [Field K] :
    64 ≤ tensorRank K 3 2 13 := by
  rw [tensorRank_eq_yangBounds]
  have h := YangBounds.lower_bound_yang_plus_one_small_any K 13 (Or.inr rfl)
  omega

end MatMulRank

#check MatMulRank.rank_three_two_thirteen_ge_64_any
#print axioms MatMulRank.rank_three_two_thirteen_ge_64_any
