module

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.SlopeRestProfiles

@[expose] public section

/-! # Solution: one step above Yang for ⟨3,2,m⟩, m ≥ 17, m ≡ 0, 1 (mod 5), m ≠ 21, every characteristic -/

namespace MatMulRank

universe u

theorem rank_three_two_yang_plus_one_seventeen (K : Type u) [Field K] (m : ℕ) (hm : 17 ≤ m)
    (hmod : m % 5 = 0 ∨ m % 5 = 1) (h21 : m ≠ 21) :
    24 * m + 7 ≤ 5 * tensorRank K 3 2 m := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.lower_bound_yang_plus_one_seventeen K m hm hmod h21

end MatMulRank

#check MatMulRank.rank_three_two_yang_plus_one_seventeen
#print axioms MatMulRank.rank_three_two_yang_plus_one_seventeen
