module

public import YangBounds.PappusFloor
public import YangBounds.PappusRank13

public section

namespace MatMulRank.Pappus

/-- Each complete block of thirteen saves one product. A last block of
fourteen or fifteen absorbs a remainder of one or two. -/
theorem upper_bound_floor13 {K : Type*} [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1)
    (m : ℕ) (hm : 3 ≤ m) : tensorRank K 3 2 m ≤ 5 * m - m / 13 := by
  induction m using Nat.strong_induction_on with
  | ind m ih =>
    by_cases small : m < 13
    · simpa only [Nat.div_eq_of_lt small, Nat.sub_zero] using hopcroft_kerr K m hm
    have h13 := rank13_of_third h
    rcases show m = 13 ∨ m = 14 ∨ m = 15 ∨ 16 ≤ m by omega with rfl | rfl | rfl | large
    · exact h13.le
    · exact (rank14_of_third h).le
    · exact (ranks_of_third h).1.le
    · have step := rank_add_columns K 13 (m - 13)
      rw [show 13 + (m - 13) = m by omega] at step
      have := ih (m - 13) (by omega) (by omega)
      omega

#print axioms upper_bound_floor13

end MatMulRank.Pappus
