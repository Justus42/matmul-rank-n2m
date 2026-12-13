module

public import YangBounds.SlopeBrentLift

@[expose] public section

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open R328 (Gmap cLam lVec Usp)

universe u

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r} {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N

theorem pair_rank_le :
    aStar M ≤ rE M (direction 0) + rE M (direction 1) := by
  have hi : pairSpace M ⊓ LinearMap.ker (LinearMap.fst F V V) ≤
      (LinearMap.range (uOnHE M (direction 1))).map (LinearMap.inr F V V) := by
    rintro _ ⟨⟨x, hx, rfl⟩, h0⟩
    refine ⟨_, ⟨⟨x, hx⟩, rfl⟩, ?_⟩
    exact Prod.ext (show uOnH M (direction 0) x = 0 from h0).symm rfl
  have h1 := finrank_pairSpace_fst (M := M)
  have h2 := (Submodule.finrank_mono hi).trans (Submodule.finrank_map_le _ _)
  change _ ≤ rE M (direction 1) at h2
  omega

/-- Row (13) with the full Y-rank. -/
theorem quadratic_row_two (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0) :
    4 * s M ≤ 5 * (bE M : ℤ) + 5 * v M + 2 * qY M + 3 * finrank F (EE M) + aStar M := by
  have hq := quadratic_budget_two hm hs hTwo
  have ht := quadratic_target_bound (M := M)
  have hr := ret20 (M := M)
  have hd := ret0_v hm hTwo
  have ha := finrank_E0V_add_aStar (M := M)
  have hn := finrank_HE_add_bE_n (M := M)
  have hp := pair_rank_le (M := M)
  have hv : v M = n M - s M := rfl
  omega

/-- Both rows use the same direction. -/
theorem brent_rows (hm : Moves alg M) (hs : Scaled M) :
    (bE M : ℤ) + finrank F (EE M) + qY M ≤ 2 * (g M + 2 * d M) ∧
    2 * s M + bE M + aStar M + 2 * (finrank F (EE M) : ℤ) ≤ 6 * (g M + 2 * d M) := by
  let : Infinite F := infinite_ratFunc k
  obtain ⟨t, hgood⟩ := exists_good_direction M (k := F) hs
  let l : Fin 2 → F := ![1, algebraMap F F t]
  exact ⟨brent_row_seven hm hs l hgood, brent_row_eleven hm hs l (by simp [l]) hgood⟩

/-- Row (14), retaining the nonnegative defects of the moving frame. -/
theorem slope_558_moving (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0) :
    5 * g M + 2 * v M + 44 * e M + 17 * hStar M + 2 * aStar M +
      5 * finrank F (EE M) ≤ 115 * (r : ℤ) - 558 * m := by
  obtain ⟨h7, h11⟩ := brent_rows hm hs
  have h13 := quadratic_row_two hm hs hTwo
  obtain ⟨h1, h2⟩ := slope_dimension_identities (M := M) hs
  unfold x at h1 h2
  linear_combination 3 * h11 + 2 * h7 + h13 - 7 * h1 - 2 * h2

/-- Row (16), using the error-free quadratic budget away from characteristic two. -/
theorem slope_1626_moving (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) ≠ 0) :
    15 * g M + 7 * v M + 128 * e M + 49 * hStar M + 10 * aStar M +
      16 * finrank F (EE M) ≤ 335 * (r : ℤ) - 1626 * m := by
  obtain ⟨h7, h11⟩ := brent_rows hm hs
  have h15 : 5 * s M ≤ 6 * (bE M : ℤ) + 6 * v M + qY M + 3 * finrank F (EE M) := by
    have hv0 := (koszul_defects_nonneg (M := M) hs).1
    have hq := quadratic_dimension_budget M hs hTwo
    have ht := quadratic_target_bound (M := M)
    have hv : v M = n M - s M := rfl
    omega
  obtain ⟨h1, h2⟩ := slope_dimension_identities (M := M) hs
  unfold x at h1 h2
  linear_combination 10 * h11 + 2 * h7 + 2 * h15 - 19 * h1 - 6 * h2

end YangBounds.Slope.Brent

namespace YangBounds

open Slope Slope.Brent K327

universe u

/-- Trim zero left forms and pass to a moving frame once for both characteristics. -/
theorem brent_slope_lengths {K : Type u} [Field K] {m r : ℕ}
    (alg : BilinearAlgorithm K 3 2 m r) :
    ((2 : K) = 0 → 558 * m ≤ 115 * r) ∧ ((2 : K) ≠ 0 → 1626 * m ≤ 335 * r) := by
  classical
  let : Infinite (RatFunc K) := infinite_ratFunc K
  let base := alg.baseChange (RatFunc K)
  let r' := (Finset.univ.filter fun i => base.alpha i ≠ 0).card
  let trimmed : BilinearAlgorithm (RatFunc K) 3 2 m r' := YangN3Teil2.removeZeroAlpha base
  have htrimmed : ∀ i, trimmed.alpha i ≠ 0 := YangN3Teil2.removeZeroAlpha_alpha_ne_zero base
  have hUpper : r' ≤ r := YangN3Teil2.removeZeroAlpha_length_le base
  obtain ⟨scaled, hs, -, -⟩ := Fam.frame_gen trimmed htrimmed
  obtain ⟨M, hsM, hMoves⟩ := exists_moving_frame scaled hs
  obtain ⟨hv, hg, -, he, hh⟩ := koszul_defects_nonneg (M := M) hsM
  constructor
  · intro h
    have ht : (2 : RatFunc (RatFunc K)) = 0 := by
      rw [← map_ofNat (algebraMap K (RatFunc (RatFunc K))) 2, h, map_zero]
    have := slope_558_moving hMoves hsM ht
    omega
  · intro h
    have := slope_1626_moving hMoves hsM (two_ne_zero_ratFunc (two_ne_zero_ratFunc h))
    omega

theorem lower_bound_slope_558_115 (K : Type u) [Field K] [CharP K 2] (m : ℕ) :
    558 * m ≤ 115 * tensorRank K 3 2 m := by
  obtain ⟨alg⟩ := tensorRank_attained (K := K) (n := 3) (l := 2) (m := m)
  exact (brent_slope_lengths alg).1 (by simpa using CharP.cast_eq_zero K 2)

theorem lower_bound_slope_1626_335 (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0) (m : ℕ) :
    1626 * m ≤ 335 * tensorRank K 3 2 m := by
  obtain ⟨alg⟩ := tensorRank_attained (K := K) (n := 3) (l := 2) (m := m)
  exact (brent_slope_lengths alg).2 hTwo

#print axioms Brent.brent_row_seven
#print axioms Brent.brent_row_eleven
#print axioms lower_bound_slope_558_115
#print axioms lower_bound_slope_1626_335

end YangBounds
