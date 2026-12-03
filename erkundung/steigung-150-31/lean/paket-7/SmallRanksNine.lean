module

public import YangBounds.SlopeGrowthTwo
public import YangBounds.SlopeFiberK52
public import YangBounds.SmallRanks

@[expose] public section

/-! # The short length for ⟨3,2,9⟩ -/

noncomputable section

namespace YangBounds

open Slope Slope.Brent K327 Module

universe u

section Profiles

variable {K : Type u} [Field K] (M : BilinearAlgorithm K 3 2 9 44)

/-- T-74. The arithmetic leaves two profiles for a length of 44. -/
theorem nine_short_profiles (hs : Scaled M)
    (hker : 5 * s M ≤ 12 * g M + 24 * d M + hStar M)
    (hK39a : 0 < s M → 2 ≤ v M)
    (hK39b : 2 ≤ s M → 3 ≤ v M) :
    (v M = 3 ∧ g M = 0 ∧ d M = 0 ∧ e M = 0 ∧
      hStar M = 1 ∧ n M = 3 ∧ s M = 0) ∨
    (v M = 3 ∧ g M = 1 ∧ d M = 0 ∧ e M = 0 ∧
      hStar M = 0 ∧ n M = 4 ∧ s M = 1) := by
  obtain ⟨hDIM1, -⟩ := slope_dimension_identities M hs
  have hDIM3 := quadratic_dim_three M hs
  have hx : x M = 4 := rfl
  have hvdim : v M = n M - s M := rfl
  have hs0 : 0 ≤ s M := by unfold s; omega
  obtain ⟨hv, hg, hd, he, hh⟩ := koszul_defects_nonneg M hs
  by_cases h0 : s M = 0
  · left
    omega
  · have hv₂ := hK39a (by omega)
    by_cases h1 : s M = 1
    · right
      omega
    · have hv₃ := hK39b (by omega)
      omega

end Profiles

private theorem two_ne_zero_ratFunc (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0) :
    (2 : RatFunc K) ≠ 0 := by
  simpa only [map_ofNat, map_zero] using (algebraMap K (RatFunc K)).injective.ne hTwo

/-- T-75. K52 excludes both profiles in a scaled frame with the fibre property. -/
theorem exclude_nine_short_scaled {k : Type u} [Field k] [Infinite k]
    (alg : BilinearAlgorithm k 3 2 9 44) (hs : Scaled alg)
    (hf : FiberProp alg) (hTwo : (2 : k) ≠ 0) : False := by
  obtain ⟨M, hsM, hm⟩ := exists_moving_frame alg hs
  have hfM := moving_fiberProp hs hf hsM hm
  obtain ⟨t, ht⟩ := exists_good_direction M (k := k) hsM
  let l : Fin 2 → k := ![1, t]
  have hl : liftDirection l = ![1, algebraMap k (RatFunc k) t] := by
    funext i
    fin_cases i <;> simp [liftDirection, l]
  have hgood : GoodDirection M (liftDirection l) := by rwa [hl]
  have hTwoF := two_ne_zero_ratFunc k hTwo
  have hbudget := moving_joint_budget hm hsM hTwoF l hgood.1
  have hL3 := moving_direction_bound hm hsM (liftDirection l)
  have hk := quadratic_kernel_inequality M hsM hTwoF _ hgood hbudget hL3
  have hker : 5 * s M ≤ 12 * g M + 24 * d M + hStar M := by omega
  have hS : (finrank (RatFunc k) (Fam.subP1 M (S4BedingterAusschluss.Jspace M)) : ℤ) = 17 - g M := by
    have hK := decomp_finrank_Kprime M
    unfold g
    omega
  rcases nine_short_profiles M hsM hker (positive_s_defect hm) (large_s_defect hm) with
    ⟨-, hg, hd, -, -, hn, -⟩ | ⟨-, hg, hd, -, -, hn, -⟩
  all_goals
    have hK52 := zero_d_quadratic_bound hm hsM hfM hTwoF hd _ hgood.1
    omega

/-- T-76. Base change and removal of zero alpha forms reduce to the scaled short case. -/
theorem nine_algorithm_length_bound (K : Type u) [Field K]
    (hTwo : (2 : K) ≠ 0) {r : ℕ}
    (alg : BilinearAlgorithm K 3 2 9 r) :
    45 ≤ r := by
  classical
  let : Infinite (RatFunc K) := infinite_ratFunc K
  let base := alg.baseChange (RatFunc K)
  let r' := (Finset.univ.filter fun i => base.alpha i ≠ 0).card
  let trimmed : BilinearAlgorithm (RatFunc K) 3 2 9 r' := YangN3Teil2.removeZeroAlpha base
  have htrimmed : ∀ i, trimmed.alpha i ≠ 0 := YangN3Teil2.removeZeroAlpha_alpha_ne_zero base
  have hUpper : r' ≤ r := YangN3Teil2.removeZeroAlpha_length_le base
  have hYang := YangN3.yang_theorem_one_proof (RatFunc K) 9 (by decide)
  have hCeil : ⌈((24 * ((9 : ℕ) : ℚ) + 2) / 5)⌉₊ = 44 := by
    apply (Nat.ceil_eq_iff (by decide : 44 ≠ 0)).2
    norm_num
  rw [hCeil] at hYang
  have hLower : 44 ≤ r' := hYang.trans (tensorRank_le trimmed)
  by_contra! hShort
  have heq : r' = 44 := by omega
  obtain ⟨scaled, hs, -, hf⟩ := Fam.frame_gen trimmed htrimmed
  have exclude {a : ℕ} (h : a = 44) (A : BilinearAlgorithm (RatFunc K) 3 2 9 a)
      (hsA : Scaled A) (hfA : FiberProp A) : False := by
    subst a
    exact exclude_nine_short_scaled A hsA hfA (two_ne_zero_ratFunc K hTwo)
  exact exclude heq scaled hs hf

/-- T-77. The tensor rank for ⟨3,2,9⟩ is at least 45 when two is nonzero. -/
theorem rank_3_2_9 (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0) :
    45 ≤ YangBounds.tensorRank K 3 2 9 := by
  obtain ⟨alg⟩ := tensorRank_attained (K := K) (n := 3) (l := 2) (m := 9)
  exact nine_algorithm_length_bound K hTwo alg

#print axioms nine_short_profiles
#print axioms exclude_nine_short_scaled
#print axioms nine_algorithm_length_bound
#print axioms rank_3_2_9

end YangBounds
