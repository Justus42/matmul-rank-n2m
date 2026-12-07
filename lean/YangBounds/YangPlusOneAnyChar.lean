module

public import YangBounds.SlopeHasse
public import YangBounds.SlopeGrowthTwo
public import YangBounds.YangN3

@[expose] public section

/-! # One step above Yang's bound for ⟨3, 2, m⟩ without an assumption on the characteristic

For `m ≥ 12` with `m % 5 ∈ {2, 3, 4}` a short length `24m + 2 ≤ 5r ≤ 24m + 6` forces
`x = 5r - 24m ≤ 4`. Then `s ≥ 2`, so `v ≥ 3` by `large_s_defect`, hence `d = 0`, and
`zero_d_s_eq_zero` (no assumption on `2`) gives `s = 0`. Neither the quadratic kernel
inequality nor K52 is used. The public statements are the cases `m = 12`, `m = 13` and
`m ≥ 14` with `m % 5 = 4`. -/

noncomputable section

namespace YangBounds

open Slope Slope.Brent K327 Module

universe u

/-- The dimension identity, the growth bound K39b and `d = 0 → s = 0` exclude a short profile. -/
private theorem no_short_profile_any {m r x v g d e hStar n s : ℤ}
    (hm : 12 ≤ m) (hmod : m % 5 = 2 ∨ m % 5 = 3 ∨ m % 5 = 4)
    (hx : x = 5 * r - 24 * m) (hxRange : 2 ≤ x ∧ x ≤ 6)
    (hg : 0 ≤ g) (hd : 0 ≤ d) (he : 0 ≤ e) (hh : 0 ≤ hStar)
    (hvDim : v = n - s)
    (hDIM1 : x = v + g + 2 * d + 2 * e + hStar)
    (hDIM3 : 5 * n = 3 * m - 3 * x + 5 * (g + d + e))
    (hK39b : 2 ≤ s → 3 ≤ v)
    (hP11 : d = 0 → s = 0) : False := by
  -- The length equation gives x ≡ m (mod 5), hence x ≤ 4 and m - x ≥ 10.
  have hxUpper : x ≤ 4 := by omega
  have hGap : 10 ≤ m - x := by omega
  -- DIM3 gives n ≥ 6, DIM1 gives v ≤ x ≤ 4, so s ≥ 2.
  have hs : 2 ≤ s := by omega
  have hv := hK39b hs
  -- With v ≥ 3 and x ≤ 4 the defect budget leaves no room for d.
  have hdZero : d = 0 := by omega
  have hsZero := hP11 hdZero
  omega

/-- Apply the arithmetic to a moving frame. -/
private theorem exclude_yang_short_scaled_any {k : Type u} [Field k] {m r : ℕ}
    (alg : BilinearAlgorithm k 3 2 m r) (hs : Scaled alg) (hf : FiberProp alg)
    (hm : 12 ≤ m) (hmod : m % 5 = 2 ∨ m % 5 = 3 ∨ m % 5 = 4)
    (hYang : 24 * m + 2 ≤ 5 * r) (hShort : 5 * r ≤ 24 * m + 6) : False := by
  obtain ⟨M, hsM, hMoves⟩ := exists_moving_frame alg hs
  have hfM := moving_fiberProp hs hf hsM hMoves
  have hP11 (hdZero : d M = 0) : s M = 0 := zero_d_s_eq_zero hMoves hsM hfM hdZero
  have hx : x M = 5 * (r : ℤ) - 24 * (m : ℤ) := rfl
  have hxRange : 2 ≤ x M ∧ x M ≤ 6 := by omega
  have hvDim : v M = n M - s M := rfl
  have hmodZ : (m : ℤ) % 5 = 2 ∨ (m : ℤ) % 5 = 3 ∨ (m : ℤ) % 5 = 4 := by omega
  obtain ⟨hDIM1, -⟩ := slope_dimension_identities M hsM
  obtain ⟨-, hg, hd, he, hh⟩ := koszul_defects_nonneg M hsM
  exact no_short_profile_any (by exact_mod_cast hm) hmodZ hx hxRange hg hd he hh hvDim hDIM1
    (quadratic_dim_three M hsM) (large_s_defect hMoves) hP11

/-- The strengthened bound for the length of any algorithm, in every characteristic. -/
private theorem yang_plus_one_algorithm_length_any (K : Type u) [Field K]
    {m r : ℕ} (hm : 12 ≤ m) (hmod : m % 5 = 2 ∨ m % 5 = 3 ∨ m % 5 = 4)
    (alg : BilinearAlgorithm K 3 2 m r) :
    24 * m + 7 ≤ 5 * r := by
  classical
  by_contra! hShort
  let : Infinite (RatFunc K) := infinite_ratFunc K
  let base := alg.baseChange (RatFunc K)
  let r' := (Finset.univ.filter fun i => base.alpha i ≠ 0).card
  let trimmed : BilinearAlgorithm (RatFunc K) 3 2 m r' := YangN3Teil2.removeZeroAlpha base
  have htrimmed : ∀ i, trimmed.alpha i ≠ 0 := YangN3Teil2.removeZeroAlpha_alpha_ne_zero base
  have hUpper : r' ≤ r := YangN3Teil2.removeZeroAlpha_length_le base
  have hYang := YangN3.yang_theorem_one_proof (RatFunc K) m (by omega)
  have hLower : 24 * m + 2 ≤ 5 * r' :=
    (ceil_bound_iff m r').mp (hYang.trans (tensorRank_le trimmed))
  obtain ⟨scaled, hs, -, hf⟩ := Fam.frame_gen trimmed htrimmed
  exact exclude_yang_short_scaled_any scaled hs hf hm hmod hLower (by omega)

/-- Goal 1: for m = 12 or m = 13 the tensor rank exceeds Yang's ceiling bound by at least one,
over every field. -/
theorem lower_bound_yang_plus_one_small_any (K : Type u) [Field K]
    (m : ℕ) (hm : m = 12 ∨ m = 13) :
    24 * m + 7 ≤ 5 * YangBounds.tensorRank K 3 2 m := by
  obtain ⟨alg⟩ := tensorRank_attained (K := K) (n := 3) (l := 2) (m := m)
  exact yang_plus_one_algorithm_length_any K (by omega) (by omega) alg

/-- Goal 2: for m ≥ 14 with m ≡ 4 (mod 5) the tensor rank exceeds Yang's ceiling bound by at
least one, over every field. -/
theorem lower_bound_yang_plus_one_four_mod_five (K : Type u) [Field K]
    (m : ℕ) (hm : 14 ≤ m) (hmod : m % 5 = 4) :
    24 * m + 7 ≤ 5 * YangBounds.tensorRank K 3 2 m := by
  obtain ⟨alg⟩ := tensorRank_attained (K := K) (n := 3) (l := 2) (m := m)
  exact yang_plus_one_algorithm_length_any K (by omega) (Or.inr (Or.inr hmod)) alg

#print axioms no_short_profile_any
#print axioms exclude_yang_short_scaled_any
#print axioms yang_plus_one_algorithm_length_any
#print axioms lower_bound_yang_plus_one_small_any
#print axioms lower_bound_yang_plus_one_four_mod_five

end YangBounds
