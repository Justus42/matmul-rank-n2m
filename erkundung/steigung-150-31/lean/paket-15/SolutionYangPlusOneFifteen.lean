module

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.SlopeFifteen

@[expose] public section

/-! # Solution: one step above Yang for ⟨3,2,15⟩, every characteristic -/

namespace MatMulRank

universe u

theorem rank_three_two_yang_plus_one_fifteen (K : Type u) [Field K] :
    24 * 15 + 7 ≤ 5 * tensorRank K 3 2 15 := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.lower_bound_yang_plus_one_fifteen K

end MatMulRank

#check MatMulRank.rank_three_two_yang_plus_one_fifteen
#print axioms MatMulRank.rank_three_two_yang_plus_one_fifteen
