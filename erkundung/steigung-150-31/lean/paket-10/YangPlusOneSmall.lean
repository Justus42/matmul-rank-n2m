module

public import YangBounds.SlopeGrowthTwo
public import YangBounds.SlopeFiberK52
public import YangBounds.YangN3

@[expose] public section

/-! # One step above Yang's bound for ⟨3, 2, m⟩ at m = 12 or m = 13 -/

namespace YangBounds

open Slope Slope.Brent K327 Module

universe u

/-- The dimension and growth inequalities exclude an integral short profile. -/
private theorem no_short_profile_small {m r x v g d e hStar n s : ℤ}
    (hm : m = 12 ∨ m = 13) (hx : x = 5 * r - 24 * m) (hxRange : 2 ≤ x ∧ x ≤ 6)
    (hg : 0 ≤ g) (hd : 0 ≤ d) (he : 0 ≤ e) (hh : 0 ≤ hStar)
    (hvDim : v = n - s)
    (hDIM1 : x = v + g + 2 * d + 2 * e + hStar)
    (hDIM3 : 5 * n = 3 * m - 3 * x + 5 * (g + d + e))
    (hK39b : 2 ≤ s → 3 ≤ v)
    (hK52 : d = 0 → 6 * n ≤ r - 3 * m - g) : False := by
  -- In both sizes the short length gives m - x = 10, hence n ≥ 6 by DIM3.
  have hGap : m - x = 10 := by rcases hm with h | h <;> omega
  have hxUpper : x ≤ 3 := by omega
  have hs : 2 ≤ s := by omega
  have hv := hK39b hs
  -- The defect budget then forces d = 0, where K52 rules out n ≥ 6.
  have hdZero : d = 0 := by omega
  have hSize := hK52 hdZero
  rcases hm with h | h <;> omega

private theorem two_ne_zero_ratFunc (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0) :
    (2 : RatFunc K) ≠ 0 := by
  simpa only [map_ofNat, map_zero] using (algebraMap K (RatFunc K)).injective.ne hTwo

/-- Apply the arithmetic to a moving frame with one good direction. -/
private theorem exclude_yang_short_scaled_small {k : Type u} [Field k] [Infinite k] {m r : ℕ}
    (alg : BilinearAlgorithm k 3 2 m r) (hs : Scaled alg) (hf : FiberProp alg)
    (hTwo : (2 : k) ≠ 0) (hm : m = 12 ∨ m = 13)
    (hYang : 24 * m + 2 ≤ 5 * r) (hShort : 5 * r ≤ 24 * m + 6) : False := by
  obtain ⟨M, hsM, hMoves⟩ := exists_moving_frame alg hs
  have hfM := moving_fiberProp hs hf hsM hMoves
  obtain ⟨t, ht⟩ := exists_good_direction M (k := k) hsM
  let l : Fin 2 → k := ![1, t]
  have hl : liftDirection l = ![1, algebraMap k (RatFunc k) t] := by
    funext i
    fin_cases i <;> simp [liftDirection, l]
  have hgood : GoodDirection M (liftDirection l) := by rwa [hl]
  have hTwoF := two_ne_zero_ratFunc k hTwo
  have hK52 (hdZero : d M = 0) : 6 * n M ≤ (r : ℤ) - 3 * (m : ℤ) - g M := by
    have hS : (finrank (RatFunc k) (Fam.subP1 M (S4BedingterAusschluss.Jspace M)) : ℤ) =
        (r : ℤ) - 3 * (m : ℤ) - g M := by
      have hDim := decomp_finrank_Kprime M
      unfold g
      omega
    rw [← hS]
    exact zero_d_quadratic_bound hMoves hsM hfM hTwoF hdZero _ hgood.1
  have hx : x M = 5 * (r : ℤ) - 24 * (m : ℤ) := rfl
  have hxRange : 2 ≤ x M ∧ x M ≤ 6 := by omega
  have hvDim : v M = n M - s M := rfl
  obtain ⟨hDIM1, -⟩ := slope_dimension_identities M hsM
  obtain ⟨-, hg, hd, he, hh⟩ := koszul_defects_nonneg M hsM
  exact no_short_profile_small (by exact_mod_cast hm) hx hxRange hg hd he hh hvDim hDIM1
    (quadratic_dim_three M hsM) (large_s_defect hMoves) hK52

/-- The strengthened bound for the length of any algorithm. -/
private theorem yang_plus_one_small_algorithm_length (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0)
    {m r : ℕ} (hm : m = 12 ∨ m = 13) (alg : BilinearAlgorithm K 3 2 m r) :
    24 * m + 7 ≤ 5 * r := by
  classical
  by_contra! hShort
  let : Infinite (RatFunc K) := infinite_ratFunc K
  let base := alg.baseChange (RatFunc K)
  let r' := (Finset.univ.filter fun i => base.alpha i ≠ 0).card
  let trimmed : BilinearAlgorithm (RatFunc K) 3 2 m r' := YangN3Teil2.removeZeroAlpha base
  have htrimmed : ∀ i, trimmed.alpha i ≠ 0 := YangN3Teil2.removeZeroAlpha_alpha_ne_zero base
  have hUpper : r' ≤ r := YangN3Teil2.removeZeroAlpha_length_le base
  have hmYang : 3 ≤ m := by omega
  have hYang := YangN3.yang_theorem_one_proof (RatFunc K) m hmYang
  have hLower : 24 * m + 2 ≤ 5 * r' :=
    (ceil_bound_iff m r').mp (hYang.trans (tensorRank_le trimmed))
  obtain ⟨scaled, hs, -, hf⟩ := Fam.frame_gen trimmed htrimmed
  exact exclude_yang_short_scaled_small scaled hs hf (two_ne_zero_ratFunc K hTwo) hm hLower (by omega)

/-- For m = 12 or m = 13 the tensor rank exceeds Yang's ceiling bound by at least one. -/
theorem lower_bound_yang_plus_one_small (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0)
    (m : ℕ) (hm : m = 12 ∨ m = 13) :
    24 * m + 7 ≤ 5 * YangBounds.tensorRank K 3 2 m := by
  obtain ⟨alg⟩ := tensorRank_attained (K := K) (n := 3) (l := 2) (m := m)
  exact yang_plus_one_small_algorithm_length K hTwo hm alg

#print axioms no_short_profile_small
#print axioms two_ne_zero_ratFunc
#print axioms exclude_yang_short_scaled_small
#print axioms yang_plus_one_small_algorithm_length
#print axioms lower_bound_yang_plus_one_small

end YangBounds
