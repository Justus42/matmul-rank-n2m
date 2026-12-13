module

public import MatMulRank.Definitions
public import MatMulRank.Solution
public import YangBounds.KernsatzEnd
public import YangBounds.Slope165
public import YangBounds.PappusAsymptotic
public import YangBounds.PappusFloor16

@[expose] public section

/-!
# Solution: proof of the statements of `MatMulRank/ChallengePappus.lean`

The definitions `MatMulRank.BilinearAlgorithm` and `MatMulRank.tensorRank` come from
`MatMulRank/Definitions.lean`, whose block of shared definitions is character for character
the block of `MatMulRank/ChallengePappus.lean`. This file does not import
`MatMulRank.ChallengePappus` (it declares the same theorem names), and it imports no other
statement or solution file except `MatMulRank.Solution`, for the bridge
`MatMulRank.tensorRank_eq_yangBounds` between `MatMulRank.tensorRank` and
`YangBounds.tensorRank`.

The proofs only assemble theorems of the imported modules:

* `rank_16`: `MatMulRank.Pappus.rank16` (`YangBounds/PappusBinary16.lean`).
* `ranks_13_to_15`: `MatMulRank.Pappus.rank13_of_third`, `MatMulRank.Pappus.rank14_of_third`
  and the first part of `MatMulRank.Pappus.ranks_of_third`.
* `upper_floor16`: `MatMulRank.Pappus.upper_bound_floor16` (`YangBounds/PappusFloor16.lean`).
* `upper_floor25`: `MatMulRank.Pappus.upper_bound_floor25` (`YangBounds/PappusAsymptotic.lean`).
* `lower_all`: `YangBounds.lower_bound_slope_165_34_all` (`YangBounds/Slope165.lean`), along
  `MatMulRank.tensorRank_eq_yangBounds`.
* `lower_ne_two`: `YangBounds.lower_bound_slope_1626_335` (`YangBounds/Slope558.lean`), along
  `MatMulRank.tensorRank_eq_yangBounds`.
* `rank_25_bounds`: lower half from `lower_all` at `m = 25`, upper half
  `MatMulRank.Pappus.rank25_upper_of_third` (`YangBounds/PappusLift25.lean`).
* `rank_99_bounds`: lower half from `lower_all` at `m = 99`, upper half
  `MatMulRank.Kernsatz.tensorRank_3_2_99_le` (`YangBounds/KernsatzEnd.lean`).
* `limit_bounds`: the limit is `MatMulRank.Pappus.rankSlope K` (`YangBounds/PappusAsymptotic.lean`,
  Fekete's lemma); the lower bounds come from `lower_all` and `lower_ne_two`, the upper bounds
  from `rank_16` and `rank_99_bounds` (the limit is at most `R(n) / n` for every `n ≠ 0`).

This file has no `sorry`. Its comparator configuration is `comparatorPappus.json`.
-/

namespace MatMulRank

open Filter
open scoped Topology

universe u

/-- **`R_K(⟨3, 2, 16⟩) = 79`** over every field `K` (statement of
`MatMulRank/ChallengePappus.lean`). -/
theorem rank_16 (K : Type u) [Field K] : tensorRank K 3 2 16 = 79 :=
  Pappus.rank16 K

/-- **`R_K(⟨3, 2, m⟩)` for `m = 13, 14, 15`** over every field `K` with an element other than
`0` and `1` (statement of `MatMulRank/ChallengePappus.lean`). -/
theorem ranks_13_to_15 (K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    tensorRank K 3 2 13 = 64 ∧ tensorRank K 3 2 14 = 69 ∧ tensorRank K 3 2 15 = 74 :=
  ⟨Pappus.rank13_of_third h, Pappus.rank14_of_third h, (Pappus.ranks_of_third h).1⟩

/-- **Upper bound `5 m - ⌊m / 16⌋`** over every field `K`, for every `m ≥ 3` (statement of
`MatMulRank/ChallengePappus.lean`). -/
theorem upper_floor16 (K : Type u) [Field K] (m : ℕ) (hm : 3 ≤ m) :
    tensorRank K 3 2 m ≤ 5 * m - m / 16 :=
  Pappus.upper_bound_floor16 K m hm

/-- **Upper bound `5 m - ⌊2 m / 25⌋`** over every field `K` with an element other than `0` and
`1`, for every `m ≥ 3` (statement of `MatMulRank/ChallengePappus.lean`). -/
theorem upper_floor25 (K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) (m : ℕ)
    (hm : 3 ≤ m) : tensorRank K 3 2 m ≤ 5 * m - (2 * m) / 25 :=
  Pappus.upper_bound_floor25 h m hm

/-- **Lower bound `165 m ≤ 34 R(m)`** over every field `K`, for every `m` (statement of
`MatMulRank/ChallengePappus.lean`). -/
theorem lower_all (K : Type u) [Field K] (m : ℕ) :
    165 * m ≤ 34 * tensorRank K 3 2 m := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.lower_bound_slope_165_34_all K m

/-- **Lower bound `1626 m ≤ 335 R(m)`** over every field `K` with `2 ≠ 0`, for every `m`
(statement of `MatMulRank/ChallengePappus.lean`). -/
theorem lower_ne_two (K : Type u) [Field K] (h2 : (2 : K) ≠ 0) (m : ℕ) :
    1626 * m ≤ 335 * tensorRank K 3 2 m := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.lower_bound_slope_1626_335 K h2 m

/-- **`122 ≤ R_K(⟨3, 2, 25⟩) ≤ 123`** over every field `K` with an element other than `0` and
`1` (statement of `MatMulRank/ChallengePappus.lean`). -/
theorem rank_25_bounds (K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    122 ≤ tensorRank K 3 2 25 ∧ tensorRank K 3 2 25 ≤ 123 := by
  refine ⟨?_, Pappus.rank25_upper_of_third K h⟩
  have := lower_all K 25
  omega

/-- **`481 ≤ R_K(⟨3, 2, 99⟩) ≤ 486`** over every field `K` with an element other than `0` and
`1` (statement of `MatMulRank/ChallengePappus.lean`). -/
theorem rank_99_bounds (K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    481 ≤ tensorRank K 3 2 99 ∧ tensorRank K 3 2 99 ≤ 486 := by
  refine ⟨?_, Kernsatz.tensorRank_3_2_99_le h⟩
  have := lower_all K 99
  omega

/-- A lower bound `a m ≤ b R(m)` for every `m` bounds the limit from below by `a / b`. -/
private theorem slope_ge (K : Type u) [Field K] (a b : ℕ) (hb : 0 < b)
    (h : ∀ m, a * m ≤ b * tensorRank K 3 2 m) :
    (a : ℝ) / b ≤ Pappus.rankSlope K := by
  refine le_of_tendsto_of_tendsto tendsto_const_nhds (Pappus.tendsto_rankSlope K) ?_
  filter_upwards [eventually_gt_atTop (0 : ℕ)] with m hm
  rw [div_le_div_iff₀ (Nat.cast_pos.mpr hb) (Nat.cast_pos.mpr hm),
    mul_comm (tensorRank K 3 2 m : ℝ) (b : ℝ)]
  exact_mod_cast h m

/-- The limit is at most `R(n) / n` for every `n ≠ 0` (Fekete). -/
private theorem slope_le (K : Type u) [Field K] (n : ℕ) (hn : n ≠ 0) :
    Pappus.rankSlope K ≤ (tensorRank K 3 2 n : ℝ) / n := by
  have hbdd : BddBelow (Set.range fun m : ℕ => (tensorRank K 3 2 m : ℝ) / m) := by
    refine ⟨0, ?_⟩
    rintro _ ⟨m, rfl⟩
    exact div_nonneg (Nat.cast_nonneg _) (Nat.cast_nonneg _)
  simpa [Pappus.rankSlope] using (Pappus.rank_subadditive K).lim_le_div hbdd hn

/-- **The limit of `R(m) / m`** over every field `K` (statement of
`MatMulRank/ChallengePappus.lean`). -/
theorem limit_bounds (K : Type u) [Field K] :
    ∃ L : ℝ, Tendsto (fun m : ℕ => (tensorRank K 3 2 m : ℝ) / m) atTop (𝓝 L) ∧
      (165 : ℝ) / 34 ≤ L ∧ L ≤ (79 : ℝ) / 16 ∧
      ((2 : K) ≠ 0 → (1626 : ℝ) / 335 ≤ L) ∧
      ((∃ a : K, a ≠ 0 ∧ a ≠ 1) → L ≤ (54 : ℝ) / 11) := by
  refine ⟨Pappus.rankSlope K, Pappus.tendsto_rankSlope K, ?_, ?_, ?_, ?_⟩
  · simpa using slope_ge K 165 34 (by decide) (lower_all K)
  · have h16 := slope_le K 16 (by decide)
    rw [rank_16 K] at h16
    exact h16.trans (by norm_num)
  · intro h2
    simpa using slope_ge K 1626 335 (by decide) (lower_ne_two K h2)
  · intro h
    have h99 := slope_le K 99 (by decide)
    have hr : (tensorRank K 3 2 99 : ℝ) ≤ 486 := by exact_mod_cast (rank_99_bounds K h).2
    calc Pappus.rankSlope K ≤ (tensorRank K 3 2 99 : ℝ) / 99 := h99
      _ ≤ 486 / 99 := by gcongr
      _ = 54 / 11 := by norm_num

end MatMulRank

#print axioms MatMulRank.rank_16
#print axioms MatMulRank.ranks_13_to_15
#print axioms MatMulRank.upper_floor16
#print axioms MatMulRank.upper_floor25
#print axioms MatMulRank.lower_all
#print axioms MatMulRank.lower_ne_two
#print axioms MatMulRank.rank_25_bounds
#print axioms MatMulRank.rank_99_bounds
#print axioms MatMulRank.limit_bounds
