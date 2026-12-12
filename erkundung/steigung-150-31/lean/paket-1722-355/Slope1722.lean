module

public import YangBounds.SlopePairSpacePlus

@[expose] public section

/-! The slope 1722/355 away from characteristic two.
The quadratic budget has no error term, so no return estimate is needed. -/

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open R328 (Dsp Gmap cLam lVec Usp)
open scoped BigOperators

universe u

section Moving

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r} {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k

/-- Certificate (★) with zero quadratic error, in the row order of L3. -/
theorem weighted_Z1722 (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) (hl : l 0 = 1)
    (hgood : GoodDirection M l)
    (hLPQ : 6 * (n M - (bE M : ℤ)) ≤
      (finrank F (HP2 M) : ℤ) + (qY M : ℤ) + 3 * (finrank F (EE M) : ℤ)) :
    1722 * (m : ℤ) ≤ 355 * (r : ℤ) := by
  have hN0 := N0plus_moving hm hs l hl hgood
  have hN0' : 2 * s M + (bE M : ℤ) + (rE M l : ℤ) + 2 * (aS M : ℤ) ≤
      3 * (dS M : ℤ) + 3 * (nu M l : ℤ) := by
    unfold s
    exact_mod_cast hN0
  have hEE : (finrank F (EE M) : ℤ) ≤ 2 * (rE M l : ℤ) := by
    exact_mod_cast rank_EE_le M l hgood
  have hBR := bE_add_rE_le_eps_add_sig hs l hgood.1
  have hνσ := nu_add_sigma_le hm hs l hgood.1
  have hε := eps_le_nu_add_uS hm hs l
  have hq := qOm_le (M := M) hs
  have huS := uS_add_nu_le hm hs l
  have hdS := dS_le (M := M) hs
  have hdS' := dS_le_u_add_uS_add_ell (M := M) hs
  have hν : (0 : ℤ) ≤ nu M l := Int.natCast_nonneg _
  have hQ12 := quadratic_target_bound (M := M)
  have hqY : (qY M : ℤ) ≤ (ell M : ℤ) := by exact_mod_cast qY_le_ell (M := M) hs
  have hell := ell_eq (M := M) hs
  have hqq : (qDim M : ℤ) = (qOm M : ℤ) := rfl
  have huu : (uDim M : ℤ) = (uU M : ℤ) := rfl
  obtain ⟨hDIM1, hDIM2⟩ := slope_dimension_identities (M := M) hs
  obtain ⟨hv, -, -, he, hh⟩ := koszul_defects_nonneg (M := M) hs
  have hx : x M = 5 * (r : ℤ) - 24 * (m : ℤ) := rfl
  have hvn : v M = n M - s M := rfl
  have h0aS : (0 : ℤ) ≤ aS M := Int.natCast_nonneg _
  rw [hqq, huu] at hell
  rw [hx] at hDIM1 hDIM2
  linear_combination -23 * hDIM1 - 6 * hDIM2 + 20 * hvn + 15 * hell +
    12 * hEE + 19 * hBR + 19 * hνσ + 49 * hq + 30 * huS + 4 * hdS +
    4 * hqY + 4 * hQ12 + 4 * hLPQ + 5 * hN0' + 19 * hε + 11 * hdS' +
    23 * hv + 15 * hν + 136 * he + 53 * hh + 10 * h0aS

theorem slope_1722_355_moving_ne_two (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : k) ≠ 0) :
    1722 * (m : ℤ) ≤ 355 * (r : ℤ) := by
  let : Infinite F := infinite_ratFunc k
  have hTwo' : (2 : F) ≠ 0 := two_ne_zero_ratFunc hTwo
  obtain ⟨t, hgood⟩ := exists_good_direction M (k := F) hs
  set l : Fin 2 → F := ![1, algebraMap F F t] with hldef
  exact weighted_Z1722 hm hs l (by simp [l]) hgood (quadratic_dimension_budget M hs hTwo')

end Moving

end YangBounds.Slope.Brent

namespace YangBounds

open Slope Slope.Brent K327 Module

universe u

theorem slope_1722_355_algorithm_length (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0) {m r : ℕ}
    (alg : BilinearAlgorithm K 3 2 m r) : 1722 * m ≤ 355 * r := by
  classical
  let : Infinite (RatFunc K) := infinite_ratFunc K
  let base := alg.baseChange (RatFunc K)
  let r' := (Finset.univ.filter fun i => base.alpha i ≠ 0).card
  let trimmed : BilinearAlgorithm (RatFunc K) 3 2 m r' := YangN3Teil2.removeZeroAlpha base
  have htrimmed : ∀ i, trimmed.alpha i ≠ 0 := YangN3Teil2.removeZeroAlpha_alpha_ne_zero base
  have hUpper : r' ≤ r := YangN3Teil2.removeZeroAlpha_length_le base
  obtain ⟨scaled, hs, -, -⟩ := Fam.frame_gen trimmed htrimmed
  obtain ⟨M, hsM, hMoves⟩ := exists_moving_frame scaled hs
  have h := slope_1722_355_moving_ne_two hMoves hsM (two_ne_zero_ratFunc hTwo)
  omega

theorem lower_bound_slope_1722_355 (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0) (m : ℕ) :
    1722 * m ≤ 355 * YangBounds.tensorRank K 3 2 m := by
  obtain ⟨alg⟩ := tensorRank_attained (K := K) (n := 3) (l := 2) (m := m)
  exact slope_1722_355_algorithm_length K hTwo alg

end YangBounds
