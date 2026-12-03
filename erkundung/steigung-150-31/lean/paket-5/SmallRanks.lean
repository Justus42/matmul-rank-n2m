module

public import YangBounds.SlopeQuadraticBound
public import YangBounds.SlopeGrowth
public import YangBounds.FamFrame

@[expose] public section

/-! # Rank lower bounds for the two exceptional lengths -/

noncomputable section

namespace YangBounds

open Slope Slope.Brent K327

universe u

private theorem two_ne_zero_ratFunc (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0) :
    (2 : RatFunc K) ≠ 0 := by
  simpa only [map_ofNat, map_zero] using (algebraMap K (RatFunc K)).injective.ne hTwo

private theorem exclude_short_scaled {k : Type u} [Field k] [Infinite k] {m r : ℕ}
    (alg : BilinearAlgorithm k 3 2 m r) (hs : Scaled alg) (hTwo : (2 : k) ≠ 0)
    (hcase : (m = 14 ∧ r = 68) ∨ (m = 20 ∧ r = 97)) : False := by
  obtain ⟨M, hsM, hm⟩ := exists_moving_frame alg hs
  obtain ⟨t, ht⟩ := exists_good_direction M (k := k) hsM
  let l : Fin 2 → k := ![1, t]
  have hl : liftDirection l = ![1, algebraMap k (RatFunc k) t] := by
    funext i
    fin_cases i <;> simp [liftDirection, l]
  have hgood : GoodDirection M (liftDirection l) := by
    rwa [hl]
  have hTwoF := two_ne_zero_ratFunc k hTwo
  have hbudget := moving_joint_budget hm hsM hTwoF l hgood.1
  have hL3 := moving_direction_bound hm hsM (liftDirection l)
  have hkernel := quadratic_kernel_inequality M hsM hTwoF (liftDirection l) hgood hbudget hL3
  obtain ⟨hDIM1, hDIM2⟩ := slope_dimension_identities M hsM
  obtain ⟨hv, hg, hd, he, hh⟩ := koszul_defects_nonneg M hsM
  have hx : x M = 5 * (r : ℤ) - 24 * (m : ℤ) := rfl
  have hB1 : 3 * (m : ℤ) - 8 * x M ≤ 2 * g M + 9 * d M - 15 * e M - 4 * hStar M := by
    omega
  have hRemaining : 0 < s M ∧ v M ≤ 1 := by
    rcases hcase with ⟨hm', hr'⟩ | ⟨hm', hr'⟩
    · constructor <;> omega
    · have hProfile : v M = 0 ∧ s M = 12 := by constructor <;> omega
      omega
  have hvTwo := positive_s_defect hm hRemaining.1
  omega

private theorem length_from_small_profile (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0)
    {m r a : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (hcase : (m = 14 ∧ a = 68) ∨ (m = 20 ∧ a = 97)) : a + 1 ≤ r := by
  classical
  let : Infinite (RatFunc K) := infinite_ratFunc K
  let base := alg.baseChange (RatFunc K)
  let r' := (Finset.univ.filter fun i => base.alpha i ≠ 0).card
  let trimmed : BilinearAlgorithm (RatFunc K) 3 2 m r' := YangN3Teil2.removeZeroAlpha base
  have htrimmed : ∀ i, trimmed.alpha i ≠ 0 :=
    YangN3Teil2.removeZeroAlpha_alpha_ne_zero base
  have hUpper : r' ≤ r := YangN3Teil2.removeZeroAlpha_length_le base
  have hm : 3 ≤ m := by
    rcases hcase with ⟨hm, _⟩ | ⟨hm, _⟩ <;> omega
  have hYang := YangN3.yang_theorem_one_proof (RatFunc K) m hm
  have hCeil : a = ⌈((24 * m + 2 : ℚ) / 5)⌉₊ := by
    rcases hcase with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
    · symm
      apply (Nat.ceil_eq_iff (by decide : 68 ≠ 0)).2
      norm_num
    · symm
      apply (Nat.ceil_eq_iff (by decide : 97 ≠ 0)).2
      norm_num
  have hLower : a ≤ r' := (hCeil.le.trans hYang).trans (tensorRank_le trimmed)
  by_contra! hShort
  have heq : r' = a := by omega
  obtain ⟨scaled, hs, -, -⟩ := Fam.frame_gen trimmed htrimmed
  apply exclude_short_scaled scaled hs (two_ne_zero_ratFunc K hTwo)
  rcases hcase with ⟨hm, ha⟩ | ⟨hm, ha⟩
  · exact Or.inl ⟨hm, heq.trans ha⟩
  · exact Or.inr ⟨hm, heq.trans ha⟩

theorem rank_3_2_14 (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0) :
    69 ≤ YangBounds.tensorRank K 3 2 14 := by
  obtain ⟨alg⟩ := tensorRank_attained (K := K) (n := 3) (l := 2) (m := 14)
  exact length_from_small_profile K hTwo alg (Or.inl ⟨rfl, rfl⟩)

theorem rank_3_2_20 (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0) :
    98 ≤ YangBounds.tensorRank K 3 2 20 := by
  obtain ⟨alg⟩ := tensorRank_attained (K := K) (n := 3) (l := 2) (m := 20)
  exact length_from_small_profile K hTwo alg (Or.inr ⟨rfl, rfl⟩)

#print axioms two_ne_zero_ratFunc
#print axioms exclude_short_scaled
#print axioms length_from_small_profile
#print axioms rank_3_2_14
#print axioms rank_3_2_20

end YangBounds
