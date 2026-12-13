module

public import YangBounds.PappusAsymptotic
public import YangBounds.PappusCheck99Q
public import YangBounds.PappusCheck99Two
public import YangBounds.PappusCheck99Three
import Mathlib.Tactic.LinearCombination

@[expose] public section

namespace MatMulRank.Pappus

universe u

variable {K : Type*} [Field K]

/-- The negated scale factor over 𝔽₂(t) is t³(t + 1)³. -/
theorem two99Target_value (h2 : (2 : K) = 0) (a : K) :
    value a two99Target = a ^ 3 * (a + 1) ^ 3 := by
  simp only [two99Target, value, Nat.cast_zero, Nat.cast_one]
  linear_combination (-(a ^ 4 + a ^ 5)) * h2

/-- The negated scale factor over 𝔽₃(t) is -t²(t + 1)²(t + 2) = t²(t + 1)²(1 - t). -/
theorem three99Target_value (h3 : (3 : K) = 0) (a : K) :
    value a three99Target = a ^ 2 * (a + 1) ^ 2 * (1 - a) := by
  simp only [three99Target, value, Nat.cast_zero, Nat.cast_one, Nat.cast_ofNat]
  linear_combination (a ^ 4 + a ^ 5) * h3

private theorem upper99 (alg : BilinearAlgorithm K 3 2 99 486) :
    tensorRank K 3 2 99 ≤ 486 := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.tensorRank_le alg.toYangBounds

set_option maxRecDepth 100000 in
/-- The hypothesis holds exactly for the fields other than 𝔽₂ and 𝔽₃. In
characteristic 2 the certificate over 𝔽₂(t) is evaluated at `a`, in
characteristic 3 the certificate over 𝔽₃(t), and otherwise the rational
certificate is used. -/
theorem rank99_upper_of_fourth (K : Type*) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1 ∧ a ≠ -1) :
    tensorRank K 3 2 99 ≤ 486 := by
  obtain ⟨a, h0, h1, hm⟩ := h
  have hp : a + 1 ≠ 0 := fun e => hm (eq_neg_of_add_eq_zero_left e)
  have hn : 1 - a ≠ 0 := sub_ne_zero.mpr (Ne.symm h1)
  by_cases h2 : (2 : K) = 0
  · have : CharP K 2 := (CharP.charP_iff_prime_eq_zero Nat.prime_two).2 (by simpa using h2)
    have he : value a two99Target ≠ 0 := by
      rw [two99Target_value h2]
      exact mul_ne_zero (pow_ne_zero _ h0) (pow_ne_zero _ hp)
    exact upper99 (algorithm two99 (polyMod_sound 2 9 a _ he) two99_check)
  by_cases h3 : (3 : K) = 0
  · have : CharP K 3 := (CharP.charP_iff_prime_eq_zero Nat.prime_three).2 (by simpa using h3)
    have he : value a three99Target ≠ 0 := by
      rw [three99Target_value h3]
      exact mul_ne_zero (mul_ne_zero (pow_ne_zero _ h0) (pow_ne_zero _ hp)) hn
    exact upper99 (algorithm three99 (polyMod_sound 3 7 a _ he) three99_check)
  exact upper99 (algorithm q99 (pair_sound h2 h3) q99_check)

theorem rank99_bounds_of_fourth (K : Type*) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1 ∧ a ≠ -1) :
    477 ≤ tensorRank K 3 2 99 ∧ tensorRank K 3 2 99 ≤ 486 := by
  refine ⟨?_, rank99_upper_of_fourth K h⟩
  have := yang_plus_one_from_twelve K 99 (by decide)
  omega

private theorem ratios_bddBelow99 (K : Type u) [Field K] :
    BddBelow (Set.range fun m : ℕ => (tensorRank K 3 2 m : ℝ) / m) := by
  refine ⟨0, ?_⟩
  rintro _ ⟨m, rfl⟩
  exact div_nonneg (Nat.cast_nonneg _) (Nat.cast_nonneg _)

/-- Rank slope bound from the block of width 99 with 486 products. -/
theorem rankSlope_upper_of_fourth (K : Type u) [Field K]
    (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1 ∧ a ≠ -1) : rankSlope K ≤ 54 / 11 := by
  calc
    rankSlope K ≤ (tensorRank K 3 2 99 : ℝ) / 99 := by
      simpa [rankSlope] using
        (rank_subadditive K).lim_le_div (ratios_bddBelow99 K) (n := 99) (by decide)
    _ ≤ 486 / 99 := by
      apply div_le_div_of_nonneg_right _ (by norm_num)
      exact_mod_cast rank99_upper_of_fourth K h
    _ = 54 / 11 := by norm_num

theorem rankSlope_bounds_of_fourth (K : Type u) [Field K]
    (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1 ∧ a ≠ -1) :
    558 / 115 ≤ rankSlope K ∧ rankSlope K ≤ 54 / 11 :=
  ⟨rankSlope_lower K, rankSlope_upper_of_fourth K h⟩

#print axioms rank99_upper_of_fourth
#print axioms rank99_bounds_of_fourth
#print axioms rankSlope_upper_of_fourth
#print axioms rankSlope_bounds_of_fourth

end MatMulRank.Pappus
