module

public import YangBounds.SlopePureLift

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

/-- Row (13′): only the return term is reduced to the pure rank. -/
theorem quadratic_row_pure (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0) :
    4 * s M ≤ 5 * (bE M : ℤ) + 5 * v M + qY M + pY M + 3 * finrank F (EE M) + aStar M := by
  have hq := quadratic_budget_two hm hs hTwo
  have ht := quadratic_target_bound (M := M)
  have hr := ret20 (M := M)
  have hd := ret0_v_pure hm hTwo
  have ha := finrank_E0V_add_aStar (M := M)
  have hn := finrank_HE_add_bE_n (M := M)
  have hp := pair_rank_le (M := M)
  have hv : v M = n M - s M := rfl
  omega

/-- The two sharpened rows charge the full Y-rank against the old slack. -/
theorem pure_slack (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0) :
    5 * g M + 2 * v M + 44 * e M + 17 * hStar M + 2 * aStar M +
      5 * finrank F (EE M) + qY M + 5 * pY M ≤ 115 * (r : ℤ) - 558 * m := by
  let : Infinite F := infinite_ratFunc k
  obtain ⟨t, hgood⟩ := exists_good_direction M (k := F) hs
  let l : Fin 2 → F := ![1, algebraMap F F t]
  have h7 := brent_row_seven hm hs l hgood
  have h11 := brent_row_eleven_pure hm hs l (by simp [l]) hgood
  have h13 := quadratic_row_pure hm hs hTwo
  obtain ⟨h1, h2⟩ := slope_dimension_identities (M := M) hs
  unfold x at h1 h2
  linear_combination 3 * h11 + 2 * h7 + h13 - 7 * h1 - 2 * h2

/-- The old rows give the other side of the estimate on qY, with denominators cleared. -/
theorem slope_626_moving (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0) :
    626 * m ≤ 129 * r := by
  have h11 := (brent_rows hm hs).2
  have h13 := quadratic_row_two hm hs hTwo
  obtain ⟨h1, h2⟩ := slope_dimension_identities (M := M) hs
  have hR : 70 * g M + 40 * v M + 600 * e M + 230 * hStar M + 40 * aStar M +
      70 * finrank F (EE M) + 84 * m ≤ 314 * x M + 20 * qY M := by
    linear_combination 50 * h11 + 10 * h13 - 90 * h1 - 28 * h2
  unfold x at hR
  have hS := pure_slack hm hs hTwo
  obtain ⟨hv, hg, -, he, hh⟩ := koszul_defects_nonneg (M := M) hs
  omega

end YangBounds.Slope.Brent

namespace YangBounds

open Slope Slope.Brent K327

universe u

theorem brent_length_626 {K : Type u} [Field K] {m r : ℕ}
    (alg : BilinearAlgorithm K 3 2 m r) (h : (2 : K) = 0) : 626 * m ≤ 129 * r := by
  classical
  let : Infinite (RatFunc K) := infinite_ratFunc K
  let base := alg.baseChange (RatFunc K)
  let r' := (Finset.univ.filter fun i => base.alpha i ≠ 0).card
  let trimmed : BilinearAlgorithm (RatFunc K) 3 2 m r' := YangN3Teil2.removeZeroAlpha base
  have htrimmed : ∀ i, trimmed.alpha i ≠ 0 := YangN3Teil2.removeZeroAlpha_alpha_ne_zero base
  have hUpper : r' ≤ r := YangN3Teil2.removeZeroAlpha_length_le base
  obtain ⟨scaled, hs, -, -⟩ := Fam.frame_gen trimmed htrimmed
  obtain ⟨M, hsM, hMoves⟩ := exists_moving_frame scaled hs
  have ht : (2 : RatFunc (RatFunc K)) = 0 := by
    rw [← map_ofNat (algebraMap K (RatFunc (RatFunc K))) 2, h, map_zero]
  have := slope_626_moving hMoves hsM ht
  omega

theorem lower_bound_slope_626_129 (K : Type u) [Field K] [CharP K 2] (m : ℕ) :
    626 * m ≤ 129 * tensorRank K 3 2 m := by
  obtain ⟨alg⟩ := tensorRank_attained (K := K) (n := 3) (l := 2) (m := m)
  exact brent_length_626 alg (by simpa using CharP.cast_eq_zero K 2)

theorem lower_bound_slope_626_129_all (K : Type u) [Field K] (m : ℕ) :
    626 * m ≤ 129 * tensorRank K 3 2 m := by
  by_cases h : (2 : K) = 0
  · have : CharP K 2 := (CharP.charP_iff_prime_eq_zero Nat.prime_two).2 (by simpa using h)
    exact lower_bound_slope_626_129 K m
  · have := lower_bound_slope_1626_335 K h m
    omega

#print axioms Brent.retJ_pure
#print axioms Brent.Mret0_cost_pure
#print axioms Brent.residualY_rank
#print axioms Brent.residualY_kernel
#print axioms Brent.lift_budget_pure
#print axioms Brent.pure_slack
#print axioms lower_bound_slope_626_129
#print axioms lower_bound_slope_626_129_all

end YangBounds
