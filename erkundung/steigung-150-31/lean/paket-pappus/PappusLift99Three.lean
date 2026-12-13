module

public import YangBounds.PappusLift99
public import YangBounds.PappusThree
public import YangBounds.PappusCheck99Gf3
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

@[expose] public section

namespace MatMulRank.Pappus

universe u

private theorem upper99Three {K : Type*} [Field K] (alg : BilinearAlgorithm K 3 2 99 486) :
    tensorRank K 3 2 99 ≤ 486 := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.tensorRank_le alg.toYangBounds

set_option maxRecDepth 100000 in
/-- Every field of characteristic 3: the certificate checked over ZMod 3 is
mapped along the prime-field homomorphism. -/
theorem rank99_upper_three (K : Type*) [Field K] [CharP K 3] :
    tensorRank K 3 2 99 ≤ 486 :=
  upper99Three (algorithm gf3_99 (three_cast_sound K) gf3_99_check)

set_option maxRecDepth 100000 in
/-- The hypothesis excludes only 𝔽₂. In characteristic 3 the certificate over
𝔽₃ is used, in characteristic 2 the certificate over 𝔽₂(t) evaluated at `a`
(there `a ≠ 1` gives `a ≠ -1`), and otherwise the rational certificate. -/
theorem rank99_upper_of_third (K : Type*) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    tensorRank K 3 2 99 ≤ 486 := by
  by_cases h3 : (3 : K) = 0
  · have : CharP K 3 := (CharP.charP_iff_prime_eq_zero Nat.prime_three).2 (by simpa using h3)
    exact rank99_upper_three K
  obtain ⟨a, h0, h1⟩ := h
  by_cases h2 : (2 : K) = 0
  · refine rank99_upper_of_fourth K ⟨a, h0, h1, fun e => h1 ?_⟩
    rw [e]
    linear_combination -h2
  · exact upper99Three (algorithm q99 (pair_sound h2 h3) q99_check)

theorem rank99_bounds_of_third (K : Type*) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    477 ≤ tensorRank K 3 2 99 ∧ tensorRank K 3 2 99 ≤ 486 := by
  refine ⟨?_, rank99_upper_of_third K h⟩
  have := yang_plus_one_from_twelve K 99 (by decide)
  omega

private theorem ratios_bddBelow99Three (K : Type u) [Field K] :
    BddBelow (Set.range fun m : ℕ => (tensorRank K 3 2 m : ℝ) / m) := by
  refine ⟨0, ?_⟩
  rintro _ ⟨m, rfl⟩
  exact div_nonneg (Nat.cast_nonneg _) (Nat.cast_nonneg _)

/-- Rank slope bound from the block of width 99 with 486 products, for every
field other than 𝔽₂. -/
theorem rankSlope_upper_54_11 (K : Type u) [Field K]
    (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) : rankSlope K ≤ 54 / 11 := by
  calc
    rankSlope K ≤ (tensorRank K 3 2 99 : ℝ) / 99 := by
      simpa [rankSlope] using
        (rank_subadditive K).lim_le_div (ratios_bddBelow99Three K) (n := 99) (by decide)
    _ ≤ 486 / 99 := by
      apply div_le_div_of_nonneg_right _ (by norm_num)
      exact_mod_cast rank99_upper_of_third K h
    _ = 54 / 11 := by norm_num

theorem rankSlope_bounds_54_11 (K : Type u) [Field K]
    (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    558 / 115 ≤ rankSlope K ∧ rankSlope K ≤ 54 / 11 :=
  ⟨rankSlope_lower K, rankSlope_upper_54_11 K h⟩

#print axioms rank99_upper_three
#print axioms rank99_upper_of_third
#print axioms rank99_bounds_of_third
#print axioms rankSlope_upper_54_11
#print axioms rankSlope_bounds_54_11

end MatMulRank.Pappus
