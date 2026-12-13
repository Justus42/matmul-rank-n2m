module

public import YangBounds.PappusFloor16
public import YangBounds.PappusAsymptoticUpper
public import YangBounds.Slope626

@[expose] public section

/-! # Headline statements of the Pappus entry over one rank definition

Every statement below is about `MatMulRank.tensorRank` from `MatMulRank/Definitions.lean`.
The Pappus files already state their results over this definition. The lower slope bounds
626/129 and 1626/335 are stated in `YangBounds` over `YangBounds.tensorRank`; they are
transported along `MatMulRank.tensorRank_eq_yangBounds` from `MatMulRank/Solution.lean`.

`rankSlope K` is the limit of `R_K(⟨3,2,m⟩) / m` (Fekete), defined in `PappusAsymptotic`. -/

namespace MatMulRank.Pappus.Headline

open Filter
open scoped Topology

universe u

/-! ## Exact ranks for widths 13 to 16 -/

/-- Exact ranks for `m = 13, 14, 15, 16` over every field with an element other than 0 and 1. -/
theorem ranks_13_to_16 (K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    tensorRank K 3 2 13 = 64 ∧ tensorRank K 3 2 14 = 69 ∧
      tensorRank K 3 2 15 = 74 ∧ tensorRank K 3 2 16 = 79 :=
  ⟨rank13_of_third h, rank14_of_third h, (ranks_of_third h).1, (ranks_of_third h).2⟩

/-- Exact rank for `m = 16` over every field. -/
theorem rank_16 (K : Type u) [Field K] : tensorRank K 3 2 16 = 79 :=
  rank16 K

/-! ## Strictly below `5 m` -/

/-- Over every field, `R(⟨3,2,m⟩) < 5 m` for every `m ≥ 16`. -/
theorem rank_lt_five_mul (K : Type u) [Field K] (m : ℕ) (hm : 16 ≤ m) :
    tensorRank K 3 2 m < 5 * m := by
  have h := upper_bound_floor16 K m (by omega)
  have hq : 1 ≤ m / 16 := (Nat.le_div_iff_mul_le (by decide)).2 (by omega)
  omega

/-- Over every field with an element other than 0 and 1, `R(⟨3,2,m⟩) < 5 m` for every
`m ≥ 13`. -/
theorem rank_lt_five_mul_of_third (K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1)
    (m : ℕ) (hm : 13 ≤ m) : tensorRank K 3 2 m < 5 * m := by
  have hb := upper_bound_floor13 h m (by omega)
  have hq : 1 ≤ m / 13 := (Nat.le_div_iff_mul_le (by decide)).2 (by omega)
  omega

/-! ## Width 25 -/

/-- `122 ≤ R(⟨3,2,25⟩) ≤ 123` over every field with an element other than 0 and 1. -/
theorem rank_25_bounds (K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    122 ≤ tensorRank K 3 2 25 ∧ tensorRank K 3 2 25 ≤ 123 :=
  rank25_bounds_of_third K h

/-! ## The slope -/

/-- The ratios `R(⟨3,2,m⟩) / m` converge, and their limit is `rankSlope K`. -/
theorem tendsto_rankSlope' (K : Type u) [Field K] :
    Tendsto (fun m : ℕ => (tensorRank K 3 2 m : ℝ) / m) atTop (𝓝 (rankSlope K)) :=
  tendsto_rankSlope K

/-- The limit of `R(⟨3,2,m⟩) / m` exists. -/
theorem exists_slope (K : Type u) [Field K] :
    ∃ L : ℝ, Tendsto (fun m : ℕ => (tensorRank K 3 2 m : ℝ) / m) atTop (𝓝 L) :=
  ⟨rankSlope K, tendsto_rankSlope K⟩

private theorem slope_ge (K : Type u) [Field K] (a b : ℕ) (hb : 0 < b)
    (h : ∀ m, a * m ≤ b * tensorRank K 3 2 m) :
    (a : ℝ) / b ≤ rankSlope K := by
  refine le_of_tendsto_of_tendsto tendsto_const_nhds (tendsto_rankSlope K) ?_
  filter_upwards [eventually_gt_atTop (0 : ℕ)] with m hm
  rw [div_le_div_iff₀ (Nat.cast_pos.mpr hb) (Nat.cast_pos.mpr hm),
    mul_comm (tensorRank K 3 2 m : ℝ) (b : ℝ)]
  exact_mod_cast h m

private theorem slope_le (K : Type u) [Field K] (n : ℕ) (hn : n ≠ 0) :
    rankSlope K ≤ (tensorRank K 3 2 n : ℝ) / n := by
  have hbdd : BddBelow (Set.range fun m : ℕ => (tensorRank K 3 2 m : ℝ) / m) := by
    refine ⟨0, ?_⟩
    rintro _ ⟨m, rfl⟩
    exact div_nonneg (Nat.cast_nonneg _) (Nat.cast_nonneg _)
  simpa [rankSlope] using (rank_subadditive K).lim_le_div hbdd hn

/-- Lower bound 626/129 for the slope over every field. -/
theorem rankSlope_ge_626_129 (K : Type u) [Field K] : 626 / 129 ≤ rankSlope K := by
  have lower (m : ℕ) : 626 * m ≤ 129 * tensorRank K 3 2 m := by
    rw [tensorRank_eq_yangBounds]
    exact YangBounds.lower_bound_slope_626_129_all K m
  simpa using slope_ge K 626 129 (by decide) lower

/-- Lower bound 1626/335 for the slope over every field with `2 ≠ 0`. -/
theorem rankSlope_ge_1626_335 (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0) :
    1626 / 335 ≤ rankSlope K := by
  have lower (m : ℕ) : 1626 * m ≤ 335 * tensorRank K 3 2 m := by
    rw [tensorRank_eq_yangBounds]
    exact YangBounds.lower_bound_slope_1626_335 K hTwo m
  simpa using slope_ge K 1626 335 (by decide) lower

/-- Upper bound 79/16 for the slope over every field. -/
theorem rankSlope_le_79_16 (K : Type u) [Field K] : rankSlope K ≤ 79 / 16 := by
  have h := slope_le K 16 (by decide)
  rw [rank16 K] at h
  exact_mod_cast h

/-- Upper bound 123/25 for the slope over every field with an element other than 0 and 1. -/
theorem rankSlope_le_123_25 (K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    rankSlope K ≤ 123 / 25 :=
  rankSlope_upper K h

/-- The slope over every field, stated without `rankSlope`: the limit of
`R(⟨3,2,m⟩) / m` exists and lies in `[626/129, 79/16]`. -/
theorem slope_bounds (K : Type u) [Field K] :
    ∃ L : ℝ, Tendsto (fun m : ℕ => (tensorRank K 3 2 m : ℝ) / m) atTop (𝓝 L) ∧
      626 / 129 ≤ L ∧ L ≤ 79 / 16 :=
  ⟨rankSlope K, tendsto_rankSlope K, rankSlope_ge_626_129 K, rankSlope_le_79_16 K⟩

/-- The slope over every field with an element other than 0 and 1, stated without
`rankSlope`: the limit exists, is at least 626/129, at least 1626/335 if `2 ≠ 0`, and at
most 123/25. -/
theorem slope_bounds_of_third (K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    ∃ L : ℝ, Tendsto (fun m : ℕ => (tensorRank K 3 2 m : ℝ) / m) atTop (𝓝 L) ∧
      626 / 129 ≤ L ∧ ((2 : K) ≠ 0 → 1626 / 335 ≤ L) ∧ L ≤ 123 / 25 :=
  ⟨rankSlope K, tendsto_rankSlope K, rankSlope_ge_626_129 K,
    rankSlope_ge_1626_335 K, rankSlope_le_123_25 K h⟩

#print axioms ranks_13_to_16
#print axioms rank_16
#print axioms rank_lt_five_mul
#print axioms rank_lt_five_mul_of_third
#print axioms rank_25_bounds
#print axioms tendsto_rankSlope'
#print axioms exists_slope
#print axioms rankSlope_ge_626_129
#print axioms rankSlope_ge_1626_335
#print axioms rankSlope_le_79_16
#print axioms rankSlope_le_123_25
#print axioms slope_bounds
#print axioms slope_bounds_of_third

end MatMulRank.Pappus.Headline
