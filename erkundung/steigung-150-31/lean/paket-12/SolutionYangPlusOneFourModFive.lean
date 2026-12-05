module

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.YangPlusOneAnyChar

@[expose] public section

/-! # Solution: one above Yang for m ≡ 4 (mod 5), every characteristic -/

namespace MatMulRank

universe u

theorem rank_three_two_yang_plus_one_four_mod_five (K : Type u) [Field K]
    (m : ℕ) (hm : 14 ≤ m) (hmod : m % 5 = 4) :
    24 * m + 7 ≤ 5 * tensorRank K 3 2 m := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.lower_bound_yang_plus_one_four_mod_five K m hm hmod

end MatMulRank

#check MatMulRank.rank_three_two_yang_plus_one_four_mod_five
#print axioms MatMulRank.rank_three_two_yang_plus_one_four_mod_five
