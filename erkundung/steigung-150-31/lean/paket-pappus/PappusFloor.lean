module

public import YangBounds.PappusHopcroftKerr
public import YangBounds.PappusParameter
public import YangBounds.PappusRank14

public section

namespace MatMulRank.Pappus

/-- Save one product per complete block of fourteen columns.
A final block of width fifteen or sixteen absorbs a remainder of one or two. -/
theorem upper_bound_floor14 {K : Type*} [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1)
    (m : ℕ) (hm : 3 ≤ m) : tensorRank K 3 2 m ≤ 5 * m - m / 14 := by
  induction m using Nat.strong_induction_on with
  | ind m ih =>
    by_cases small : m < 14
    · simpa only [Nat.div_eq_of_lt small, Nat.sub_zero] using hopcroft_kerr K m hm
    have h14 := rank14_of_third h
    rcases show m = 14 ∨ m = 15 ∨ m = 16 ∨ 17 ≤ m by omega with rfl | rfl | rfl | large
    · exact h14.le
    · exact (ranks_of_third h).1.le
    · exact (ranks_of_third h).2.le
    · have step := rank_add_columns K 14 (m - 14)
      rw [show 14 + (m - 14) = m by omega] at step
      have := ih (m - 14) (by omega) (by omega)
      omega

end MatMulRank.Pappus
