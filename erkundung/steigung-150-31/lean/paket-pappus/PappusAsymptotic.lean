module

public import YangBounds.PappusFloor13
public import YangBounds.PappusLift25
public import YangBounds.Slope558
public import Mathlib.Analysis.Subadditive

@[expose] public section

namespace MatMulRank.Pappus

universe u

/-- Each block of 25 saves two products. Widths 26 and 27 split into
two smaller blocks so that no remainder of width one or two is needed. -/
theorem upper_bound_floor25 {K : Type*} [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1)
    (m : ℕ) (hm : 3 ≤ m) : tensorRank K 3 2 m ≤ 5 * m - (2 * m) / 25 := by
  induction m using Nat.strong_induction_on with
  | ind m ih =>
    by_cases small : m < 13
    · have := hopcroft_kerr K m hm
      omega
    have h13 := rank13_of_third h
    have h14 := rank14_of_third h
    by_cases mid : m < 25
    · rcases show m = 13 ∨ m = 14 ∨ m = 15 ∨ m = 16 ∨ 17 ≤ m by omega with
        rfl | rfl | rfl | rfl | large
      · exact h13.le
      · exact h14.le
      · exact (ranks_of_third h).1.le
      · exact (ranks_of_third h).2.le
      · have step := rank_add_columns K 13 (m - 13)
        rw [show 13 + (m - 13) = m by omega] at step
        have := hopcroft_kerr K (m - 13) (by omega)
        omega
    have h25 := rank25_upper_of_third K h
    rcases show m = 25 ∨ m = 26 ∨ m = 27 ∨ 28 ≤ m by omega with rfl | rfl | rfl | large
    · exact h25
    · exact (rank_add_columns K 13 13).trans (Nat.add_le_add h13.le h13.le)
    · exact (rank_add_columns K 13 14).trans (Nat.add_le_add h13.le h14.le)
    · have step := rank_add_columns K 25 (m - 25)
      rw [show 25 + (m - 25) = m by omega] at step
      have := ih (m - 25) (by omega) (by omega)
      omega

theorem lower_bound_slope_558_115_all (K : Type u) [Field K] (m : ℕ) :
    558 * m ≤ 115 * tensorRank K 3 2 m := by
  rw [tensorRank_eq_yangBounds]
  by_cases h : (2 : K) = 0
  · have : CharP K 2 := (CharP.charP_iff_prime_eq_zero Nat.prime_two).2 (by simpa using h)
    exact YangBounds.lower_bound_slope_558_115 K m
  · have := YangBounds.lower_bound_slope_1626_335 K h m
    omega

open Filter
open scoped Topology

theorem rank_subadditive (K : Type u) [Field K] :
    Subadditive (fun m : ℕ => (tensorRank K 3 2 m : ℝ)) := by
  intro m n
  change (tensorRank K 3 2 (m + n) : ℝ) ≤ (tensorRank K 3 2 m : ℝ) + (tensorRank K 3 2 n : ℝ)
  exact_mod_cast rank_add_columns K m n

/-- Fekete's infimum of rank per column over positive widths. -/
noncomputable def rankSlope (K : Type u) [Field K] : ℝ :=
  (rank_subadditive K).lim

private theorem ratios_bddBelow (K : Type u) [Field K] :
    BddBelow (Set.range fun m : ℕ => (tensorRank K 3 2 m : ℝ) / m) := by
  refine ⟨0, ?_⟩
  rintro _ ⟨m, rfl⟩
  exact div_nonneg (Nat.cast_nonneg _) (Nat.cast_nonneg _)

theorem tendsto_rankSlope (K : Type u) [Field K] :
    Tendsto (fun m : ℕ => (tensorRank K 3 2 m : ℝ) / m) atTop (𝓝 (rankSlope K)) :=
  (rank_subadditive K).tendsto_lim (ratios_bddBelow K)

private theorem le_rankSlope (K : Type u) [Field K] (a b : ℕ) (hb : 0 < b)
    (h : ∀ m, a * m ≤ b * tensorRank K 3 2 m) :
    (a : ℝ) / b ≤ rankSlope K := by
  refine le_of_tendsto_of_tendsto tendsto_const_nhds (tendsto_rankSlope K) ?_
  filter_upwards [eventually_gt_atTop (0 : ℕ)] with m hm
  rw [div_le_div_iff₀ (Nat.cast_pos.mpr hb) (Nat.cast_pos.mpr hm),
    mul_comm (tensorRank K 3 2 m : ℝ) (b : ℝ)]
  exact_mod_cast h m

theorem rankSlope_lower (K : Type u) [Field K] :
    558 / 115 ≤ rankSlope K := by
  simpa using le_rankSlope K 558 115 (by decide) (lower_bound_slope_558_115_all K)

theorem rankSlope_bounds (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0)
    (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    1626 / 335 ≤ rankSlope K ∧ rankSlope K ≤ 123 / 25 := by
  constructor
  · have lower (m : ℕ) : 1626 * m ≤ 335 * tensorRank K 3 2 m := by
      rw [tensorRank_eq_yangBounds]
      exact YangBounds.lower_bound_slope_1626_335 K hTwo m
    simpa using le_rankSlope K 1626 335 (by decide) lower
  · calc
      rankSlope K ≤ (tensorRank K 3 2 25 : ℝ) / 25 := by
        simpa [rankSlope] using (rank_subadditive K).lim_le_div (ratios_bddBelow K) (n := 25) (by decide)
      _ ≤ 123 / 25 := by
        apply div_le_div_of_nonneg_right _ (by norm_num)
        exact_mod_cast rank25_upper_of_third K h

#print axioms upper_bound_floor25
#print axioms lower_bound_slope_558_115_all
#print axioms rank_subadditive
#print axioms tendsto_rankSlope
#print axioms rankSlope_lower
#print axioms rankSlope_bounds

end MatMulRank.Pappus
