module

public import YangBounds.Slope626

@[expose] public section

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open R328 (Gmap cLam lVec Usp)

universe u

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r} {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k

/-- The rows (7), (11′) and (13′) in one moving frame, with weights 5, 20 and 5.
The terms in `bE` and `qY` cancel; the two dimension identities remove `s` and `d`. -/
theorem slope_165_moving (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0) :
    165 * m ≤ 34 * r := by
  let : Infinite F := infinite_ratFunc k
  obtain ⟨t, hgood⟩ := exists_good_direction M (k := F) hs
  let l : Fin 2 → F := ![1, algebraMap F F t]
  have h7 := brent_row_seven hm hs l hgood
  have h11 := brent_row_eleven_pure hm hs l (by simp [l]) hgood
  have h13 := quadratic_row_pure hm hs hTwo
  obtain ⟨h1, h2⟩ := slope_dimension_identities (M := M) hs
  unfold x at h1 h2
  have hb : 30 * g M + 15 * v M + 260 * e M + 100 * hStar M +
      15 * aStar M + 30 * finrank F (EE M) + 35 * pY M ≤
      680 * (r : ℤ) - 3300 * m := by
    linear_combination 5 * h7 + 20 * h11 + 5 * h13 - 40 * h1 - 12 * h2
  obtain ⟨hv, hg, -, he, hh⟩ := koszul_defects_nonneg (M := M) hs
  omega

end YangBounds.Slope.Brent

namespace YangBounds

open Slope Slope.Brent K327

universe u

theorem brent_length_165 {K : Type u} [Field K] {m r : ℕ}
    (alg : BilinearAlgorithm K 3 2 m r) (h : (2 : K) = 0) : 165 * m ≤ 34 * r := by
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
  have := slope_165_moving hMoves hsM ht
  omega

theorem lower_bound_slope_165_34 (K : Type u) [Field K] [CharP K 2] (m : ℕ) :
    165 * m ≤ 34 * tensorRank K 3 2 m := by
  obtain ⟨alg⟩ := tensorRank_attained (K := K) (n := 3) (l := 2) (m := m)
  exact brent_length_165 alg (by simpa using CharP.cast_eq_zero K 2)

theorem lower_bound_slope_165_34_all (K : Type u) [Field K] (m : ℕ) :
    165 * m ≤ 34 * tensorRank K 3 2 m := by
  by_cases h : (2 : K) = 0
  · have : CharP K 2 := (CharP.charP_iff_prime_eq_zero Nat.prime_two).2 (by simpa using h)
    exact lower_bound_slope_165_34 K m
  · have := lower_bound_slope_1626_335 K h m
    omega

#print axioms Brent.slope_165_moving
#print axioms brent_length_165
#print axioms lower_bound_slope_165_34
#print axioms lower_bound_slope_165_34_all

end YangBounds
