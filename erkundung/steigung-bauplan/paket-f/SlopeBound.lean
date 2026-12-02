module

public import YangBounds.SlopeDimensions
public import YangBounds.SlopeErrorSpace
public import YangBounds.SlopeMovingRelations2
public import YangBounds.FamFrame

@[expose] public section

/-! # The length and tensor rank bounds from the moving frame -/

namespace YangBounds.Slope

open K327 Module
open Fam (V0)

universe u

/-- S-21. The integer dimension identities and the two error bounds imply the length bound. -/
theorem length_of_dimension_bounds {m r x v g d e hStar ε s : ℤ}
    (hv : 0 ≤ v) (hg : 0 ≤ g) (hd : 0 ≤ d) (he : 0 ≤ e) (hh : 0 ≤ hStar)
    (hx : x = 5 * r - 24 * m)
    (hid₁ : x = v + g + 2 * d + 2 * e + hStar)
    (hid₂ : 5 * s = 3 * m - 8 * x + 10 * g + 15 * d + 15 * e + 5 * hStar)
    (hε : ε ≤ 3 * (g + d)) (hs : s ≤ 6 * ε) :
    2115 * m ≤ 440 * r := by
  have hBudget : 5 * s ≤ 90 * (g + d) := by omega
  have hLength : 3 * m ≤ 8 * x + 80 * g + 75 * d - 15 * e - 5 * hStar := by omega
  have hDefects : g + 2 * d ≤ x := by omega
  have hFinal : 3 * m ≤ 88 * x := by omega
  omega

private theorem two_ne_zero_ratFunc (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0) :
    (2 : RatFunc K) ≠ 0 := by
  have h := (algebraMap K (RatFunc K)).injective.ne hTwo
  simpa only [map_ofNat, map_zero] using h

/-- S-22. The length bound for scaled algorithms over the original field. -/
theorem scaled_length_bound {k : Type u} [Field k] {m r : ℕ}
    (alg : BilinearAlgorithm k 3 2 m r) (hs : Scaled alg) (hTwo : (2 : k) ≠ 0) :
    2115 * m ≤ 440 * r := by
  obtain ⟨M, hsM, hm⟩ := exists_moving_frame alg hs
  obtain ⟨hv, hg, hd, he, hh⟩ := koszul_defects_nonneg M hsM
  obtain ⟨hid₁, hid₂⟩ := slope_dimension_identities M hsM
  have hε := error_space_dimension M hsM
  have hFin := moving_frame_dimension_bound hm hsM (two_ne_zero_ratFunc k hTwo)
  have hS : s M ≤ 6 * (finrank (RatFunc k) (E M) : ℤ) := by
    change (finrank (RatFunc k) (V0 M) : ℤ) ≤ _
    exact_mod_cast hFin
  have hLength : 2115 * (m : ℤ) ≤ 440 * (r : ℤ) :=
    length_of_dimension_bounds hv hg hd he hh rfl hid₁ hid₂ hε hS
  exact_mod_cast hLength

/-- S-23. Extend to an infinite field, discard zero alpha forms and scale. -/
theorem algorithm_length_bound (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0)
    {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) :
    2115 * m ≤ 440 * r := by
  let : Infinite (RatFunc K) := infinite_ratFunc K
  let base := alg.baseChange (RatFunc K)
  obtain ⟨scaled, hs, -, -⟩ := Fam.frame_gen (YangN3Teil2.removeZeroAlpha base)
    (YangN3Teil2.removeZeroAlpha_alpha_ne_zero base)
  exact (scaled_length_bound scaled hs (two_ne_zero_ratFunc K hTwo)).trans
    (Nat.mul_le_mul_left 440 (YangN3Teil2.removeZeroAlpha_length_le base))

/-- S-24. Apply the length bound to an algorithm of minimal length. -/
theorem rank_lower_bound (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0) (m : ℕ) :
    2115 * m ≤ 440 * tensorRank K 3 2 m := by
  obtain ⟨alg⟩ := tensorRank_attained (K := K) (n := 3) (l := 2) (m := m)
  exact algorithm_length_bound K hTwo alg

#print axioms length_of_dimension_bounds
#print axioms scaled_length_bound
#print axioms algorithm_length_bound
#print axioms rank_lower_bound

end YangBounds.Slope
