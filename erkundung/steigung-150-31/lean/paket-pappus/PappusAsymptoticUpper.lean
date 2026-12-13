module

public import YangBounds.PappusAsymptotic

@[expose] public section

namespace MatMulRank.Pappus

universe u

private theorem ratios_bddBelow' (K : Type u) [Field K] :
    BddBelow (Set.range fun m : ℕ => (tensorRank K 3 2 m : ℝ) / m) := by
  refine ⟨0, ?_⟩
  rintro _ ⟨m, rfl⟩
  exact div_nonneg (Nat.cast_nonneg _) (Nat.cast_nonneg _)

/-- Upper bound for the rank slope over every field with an element other than 0 and 1,
without assuming that 2 is invertible. -/
theorem rankSlope_upper (K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    rankSlope K ≤ 123 / 25 := by
  calc
    rankSlope K ≤ (tensorRank K 3 2 25 : ℝ) / 25 := by
      simpa [rankSlope] using
        (rank_subadditive K).lim_le_div (ratios_bddBelow' K) (n := 25) (by decide)
    _ ≤ 123 / 25 := by
      apply div_le_div_of_nonneg_right _ (by norm_num)
      exact_mod_cast rank25_upper_of_third K h

theorem rankSlope_bounds_all (K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    558 / 115 ≤ rankSlope K ∧ rankSlope K ≤ 123 / 25 :=
  ⟨rankSlope_lower K, rankSlope_upper K h⟩

#print axioms rankSlope_upper
#print axioms rankSlope_bounds_all

end MatMulRank.Pappus
