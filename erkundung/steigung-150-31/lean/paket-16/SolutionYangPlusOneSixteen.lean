module

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.SlopeSixteen

@[expose] public section

/-! # Solution: one step above Yang for ⟨3,2,16⟩, characteristic not two -/

namespace MatMulRank

universe u

theorem rank_three_two_yang_plus_one_sixteen (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0) :
    24 * 16 + 7 ≤ 5 * tensorRank K 3 2 16 := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.lower_bound_yang_plus_one_sixteen K hTwo

end MatMulRank

#check MatMulRank.rank_three_two_yang_plus_one_sixteen
#print axioms MatMulRank.rank_three_two_yang_plus_one_sixteen
