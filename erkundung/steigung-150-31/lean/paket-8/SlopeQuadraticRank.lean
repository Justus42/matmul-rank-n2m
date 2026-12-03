module

public import YangBounds.SlopeQuadraticBound
public import YangBounds.FamFrame

@[expose] public section

/-! # The quadratic lower bound on algorithm length and tensor rank -/

namespace YangBounds.Slope.Brent

open K327

universe u

/-- T-51. Combine the quadratic kernel inequality with the dimension identities. -/
theorem quadratic_master {K : Type u} [Field K] {m r : ℕ}
    (M : BilinearAlgorithm K 3 2 m r) (hs : Scaled M) (hTwo : (2 : K) ≠ 0)
    (l : Fin 2 → K) (hgood : GoodDirection M l)
    (hbudget : bE M + rE M l ≤ 2 * epsilon M l - nu M l)
    (hL3 : (epsilon M l : ℤ) ≤ g M + 2 * d M) :
    6 * (m : ℤ) + 9 * v M + 5 * g M + 48 * e M + 17 * hStar M + 4 * (nu M l : ℤ) ≤
      25 * x M := by
  have hKernel := quadratic_kernel_inequality M hs hTwo l hgood hbudget hL3
  obtain ⟨hDIM1, hDIM2⟩ := slope_dimension_identities M hs
  omega

private theorem two_ne_zero_in_ratFunc (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0) :
    (2 : RatFunc K) ≠ 0 := by
  simpa only [map_ofNat, map_zero] using (algebraMap K (RatFunc K)).injective.ne hTwo

/-- T-52. Choose a direction on a moving frame of a scaled algorithm. -/
theorem scaled_quadratic_length_bound {k : Type u} [Field k] [Infinite k] {m r : ℕ}
    (alg : BilinearAlgorithm k 3 2 m r) (hs : Scaled alg) (hTwo : (2 : k) ≠ 0) :
    606 * m ≤ 125 * r := by
  obtain ⟨M, hsM, hm⟩ := exists_moving_frame alg hs
  obtain ⟨t, ht⟩ := exists_good_direction M (k := k) hsM
  let l : Fin 2 → k := ![1, t]
  have hl : liftDirection l = ![1, algebraMap k (RatFunc k) t] := by
    funext i
    fin_cases i <;> simp [liftDirection, l]
  have hgood : GoodDirection M (liftDirection l) := by
    rwa [hl]
  have hTwoF := two_ne_zero_in_ratFunc k hTwo
  have hbudget := moving_joint_budget hm hsM hTwoF l hgood.1
  have hL3 := moving_direction_bound hm hsM (liftDirection l)
  have hMaster := quadratic_master M hsM hTwoF (liftDirection l) hgood hbudget hL3
  obtain ⟨hv, hg, _, he, hh⟩ := koszul_defects_nonneg M hsM
  have hx : x M = 5 * (r : ℤ) - 24 * (m : ℤ) := rfl
  have hLength : 606 * (m : ℤ) ≤ 125 * (r : ℤ) := by omega
  exact_mod_cast hLength

/-- T-53. Extend the field, trim zero left forms and scale. -/
theorem quadratic_algorithm_length_bound (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0)
    {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) :
    606 * m ≤ 125 * r := by
  let : Infinite (RatFunc K) := infinite_ratFunc K
  let base := alg.baseChange (RatFunc K)
  obtain ⟨scaled, hs, -, -⟩ := Fam.frame_gen (YangN3Teil2.removeZeroAlpha base)
    (YangN3Teil2.removeZeroAlpha_alpha_ne_zero base)
  exact (scaled_quadratic_length_bound scaled hs (two_ne_zero_in_ratFunc K hTwo)).trans
    (Nat.mul_le_mul_left 125 (YangN3Teil2.removeZeroAlpha_length_le base))

/-- T-54. Apply the length bound to an algorithm of minimal length. -/
theorem quadratic_rank_lower_bound (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0) (m : ℕ) :
    606 * m ≤ 125 * YangBounds.tensorRank K 3 2 m := by
  obtain ⟨alg⟩ := tensorRank_attained (K := K) (n := 3) (l := 2) (m := m)
  exact quadratic_algorithm_length_bound K hTwo alg

#print axioms quadratic_master
#print axioms two_ne_zero_in_ratFunc
#print axioms scaled_quadratic_length_bound
#print axioms quadratic_algorithm_length_bound
#print axioms quadratic_rank_lower_bound

end YangBounds.Slope.Brent
