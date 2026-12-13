module

public import YangBounds.KernsatzEnd
public import YangBounds.PappusAsymptotic

public section

/-!
# Slope 54/11 with a finite correction

Over every field with an element `a ∉ {0, 1}` and for every width `m ≥ 3`:
`11 * R(⟨3,2,m⟩) ≤ 54 * m + 21`, i.e. `R(⟨3,2,m⟩) ≤ ⌈54 m / 11⌉ + 1`.

Blocks of width 99 cost at most 486 = 54 * 99 / 11 products
(`MatMulRank.Kernsatz.tensorRank_3_2_99_le`); the remaining width `s` with
`3 ≤ s ≤ 101`, `s ≠ 99`, is handled by `MatMulRank.Pappus.upper_bound_floor25`, using
`s ≤ 21 + 11 * ⌊2 s / 25⌋`.
-/

namespace MatMulRank.Pappus5411

/-- Over every field with an element `a ∉ {0, 1}`: `11 * R(⟨3,2,m⟩) ≤ 54 * m + 21` for `m ≥ 3`. -/
theorem upper_54_11 {K : Type*} [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) (m : ℕ) (hm : 3 ≤ m) :
    11 * tensorRank K 3 2 m ≤ 54 * m + 21 := by
  have h99 := MatMulRank.Kernsatz.tensorRank_3_2_99_le h
  induction m using Nat.strong_induction_on with
  | ind m ih =>
    by_cases big : 102 ≤ m
    · have step := MatMulRank.Pappus.rank_add_columns K 99 (m - 99)
      rw [show 99 + (m - 99) = m by omega] at step
      have := ih (m - 99) (by omega) (by omega)
      omega
    by_cases e99 : m = 99
    · subst e99
      omega
    have hf := MatMulRank.Pappus.upper_bound_floor25 h m hm
    have key : m ≤ 21 + 11 * ((2 * m) / 25) := by
      rcases (show (2 * m) / 25 = 0 ∨ (2 * m) / 25 = 1 ∨ (2 * m) / 25 = 2 ∨
          (2 * m) / 25 = 3 ∨ (2 * m) / 25 = 4 ∨ (2 * m) / 25 = 5 ∨ (2 * m) / 25 = 6 ∨
          (2 * m) / 25 = 7 ∨ (2 * m) / 25 = 8 by omega) with
        hd | hd | hd | hd | hd | hd | hd | hd | hd <;> omega
    omega

/-- The same bound in the form `R(⟨3,2,m⟩) ≤ ⌈54 m / 11⌉ + 1`. -/
theorem upper_54_11_ceil {K : Type*} [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) (m : ℕ)
    (hm : 3 ≤ m) : tensorRank K 3 2 m ≤ (54 * m + 10) / 11 + 1 := by
  have := upper_54_11 h m hm
  omega

end MatMulRank.Pappus5411

#print axioms MatMulRank.Pappus5411.upper_54_11
#print axioms MatMulRank.Pappus5411.upper_54_11_ceil
