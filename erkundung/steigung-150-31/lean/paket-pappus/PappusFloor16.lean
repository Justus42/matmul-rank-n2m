module

public import YangBounds.PappusBinary16
public import YangBounds.PappusBinary18
public import YangBounds.PappusFloor13

public section

namespace MatMulRank.Pappus

private theorem charTwo_of_no_third {K : Type*} [Field K]
    (h : ¬ ∃ a : K, a ≠ 0 ∧ a ≠ 1) : CharP K 2 := by
  have hc : (2 : K) = 0 := by
    by_contra hn
    refine h ⟨2, hn, ?_⟩
    intro he
    have eq : (1 : K) + 1 = 1 + 0 := by rw [one_add_one_eq_two, add_zero, he]
    exact one_ne_zero (add_left_cancel eq)
  exact (CharP.charP_iff_prime_eq_zero Nat.prime_two).2 (by simpa using hc)

theorem rank18_upper (K : Type*) [Field K] : tensorRank K 3 2 18 ≤ 89 := by
  by_cases h : ∃ a : K, a ≠ 0 ∧ a ≠ 1
  · exact upper_bound_floor13 h 18 (by decide)
  · have : CharP K 2 := charTwo_of_no_third h
    exact rank18_upper_char2 K

theorem upper_bound_floor16 (K : Type*) [Field K] (m : ℕ) (hm : 3 ≤ m) :
    tensorRank K 3 2 m ≤ 5 * m - m / 16 := by
  by_cases h : ∃ a : K, a ≠ 0 ∧ a ≠ 1
  · have := upper_bound_floor13 h m hm
    omega
  have : CharP K 2 := charTwo_of_no_third h
  induction m using Nat.strong_induction_on with
  | ind m ih =>
    by_cases small : m < 16
    · simpa only [Nat.div_eq_of_lt small, Nat.sub_zero] using hopcroft_kerr K m hm
    have h16 := rank16 K
    rcases show m = 16 ∨ m = 17 ∨ m = 18 ∨ 19 ≤ m by omega with rfl | rfl | rfl | large
    · exact h16.le
    · exact rank17_upper K
    · exact rank18_upper_char2 K
    · have step := rank_add_columns K 16 (m - 16)
      rw [show 16 + (m - 16) = m by omega] at step
      have := ih (m - 16) (by omega) (by omega)
      omega

#print axioms rank18_upper
#print axioms upper_bound_floor16

end MatMulRank.Pappus
