module

public import YangBounds.SlopeGrowthTwo
public import YangBounds.SlopeFiberK52

@[expose] public section

/-! # The short length for ⟨3,2,14⟩ in arbitrary characteristic -/

noncomputable section

namespace YangBounds

open Slope Slope.Brent K327 Module
open R328 (Usp)

universe u

private theorem exclude_fourteen_short_scaled {k : Type u} [Field k]
    (alg : BilinearAlgorithm k 3 2 14 68) (hs : Scaled alg) (hf : FiberProp alg) : False := by
  obtain ⟨M, hsM, hm⟩ := exists_moving_frame alg hs
  have hfM := moving_fiberProp hs hf hsM hm
  obtain ⟨hDIM1, hDIM2⟩ := slope_dimension_identities M hsM
  have hx : x M = 4 := rfl
  obtain ⟨hv, hg, hd, he, hh⟩ := koszul_defects_nonneg M hsM
  have hsDef : s M = 2 + 2 * g M + 3 * d M + 3 * e M + hStar M := by omega
  have hvThree := large_s_defect hm (by omega)
  have hdZero : d M = 0 := by omega
  have heZero : e M = 0 := by omega
  have hU := usp_le_g M hsM hfM hdZero
  have hsUpper := zero_d_s_bound hm hsM hfM hdZero
  omega

private theorem fourteen_algorithm_length_bound (K : Type u) [Field K]
    {r : ℕ} (alg : BilinearAlgorithm K 3 2 14 r) : 69 ≤ r := by
  classical
  let : Infinite (RatFunc K) := infinite_ratFunc K
  let base := alg.baseChange (RatFunc K)
  let r' := (Finset.univ.filter fun i => base.alpha i ≠ 0).card
  let trimmed : BilinearAlgorithm (RatFunc K) 3 2 14 r' := YangN3Teil2.removeZeroAlpha base
  have htrimmed : ∀ i, trimmed.alpha i ≠ 0 := YangN3Teil2.removeZeroAlpha_alpha_ne_zero base
  have hUpper : r' ≤ r := YangN3Teil2.removeZeroAlpha_length_le base
  have hYang := YangN3.yang_theorem_one_proof (RatFunc K) 14 (by decide)
  have hCeil : ⌈(24 * ((14 : ℕ) : ℚ) + 2) / 5⌉₊ = 68 := by
    apply (Nat.ceil_eq_iff (by decide : 68 ≠ 0)).2
    norm_num
  rw [hCeil] at hYang
  have hLower : 68 ≤ r' := hYang.trans (tensorRank_le trimmed)
  by_contra! hShort
  have heq : r' = 68 := by omega
  obtain ⟨scaled, hs, -, hf⟩ := Fam.frame_gen trimmed htrimmed
  have exclude {a : ℕ} (h : a = 68) (A : BilinearAlgorithm (RatFunc K) 3 2 14 a)
      (hsA : Scaled A) (hfA : FiberProp A) : False := by
    subst a
    exact exclude_fourteen_short_scaled A hsA hfA
  exact exclude heq scaled hs hf

/-- The tensor rank for ⟨3,2,14⟩ is at least 69 over every field. -/
theorem rank_3_2_14_any (K : Type u) [Field K] :
    69 ≤ YangBounds.tensorRank K 3 2 14 := by
  obtain ⟨alg⟩ := tensorRank_attained (K := K) (n := 3) (l := 2) (m := 14)
  exact fourteen_algorithm_length_bound K alg

#print axioms rank_3_2_14_any

end YangBounds
