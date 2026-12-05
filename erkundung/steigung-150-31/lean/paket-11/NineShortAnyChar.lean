module

public import YangBounds.SlopeHasse
public import YangBounds.SlopeGrowthTwo

@[expose] public section

/-! # The short length for ⟨3,2,9⟩ without an assumption on the characteristic

The profile reduction for length 44 uses `zero_d_s_eq_zero` in place of the quadratic kernel
inequality. Only profile A `(v, g, d, e, h*, n, s) = (3, 0, 0, 0, 1, 3, 0)` remains. -/

noncomputable section

namespace YangBounds

open Slope Slope.Brent K327 Module

universe u

section Profiles

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r} {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

/-- At zero defect with the fibre property there is no profile with positive `s`.
In particular profile B `(3, 1, 0, 0, 0, 4, 1)` does not occur, in every characteristic. -/
theorem zero_d_no_positive_s (hm : Moves alg M) (hs : Scaled M) (hf : FiberProp M) :
    ¬ (d M = 0 ∧ 0 < s M) := by
  rintro ⟨hd, hpos⟩
  have h := zero_d_s_eq_zero hm hs hf hd
  omega

end Profiles

section Nine

variable {k : Type u} [Field k]
variable {alg : BilinearAlgorithm k 3 2 9 44} {M : BilinearAlgorithm (RatFunc k) 3 2 9 44}

/-- L1 without `2 ≠ 0`. For length 44 only profile A remains. -/
theorem nine_short_profile_any (hm : Moves alg M) (hs : Scaled M) (hf : FiberProp M) :
    v M = 3 ∧ g M = 0 ∧ d M = 0 ∧ e M = 0 ∧ hStar M = 1 ∧ n M = 3 ∧ s M = 0 := by
  obtain ⟨hDIM1, hDIM2⟩ := slope_dimension_identities M hs
  have hx : x M = 4 := rfl
  have hvdim : v M = n M - s M := rfl
  have hs0 : 0 ≤ s M := by unfold s; omega
  obtain ⟨hv, hg, hd, he, hh⟩ := koszul_defects_nonneg M hs
  by_cases hd0 : d M = 0
  · have hs1 := zero_d_s_eq_zero hm hs hf hd0
    omega
  · by_cases hpos : 0 < s M
    · have hv₂ := positive_s_defect hm hpos
      by_cases h2 : 2 ≤ s M
      · have hv₃ := large_s_defect hm h2
        omega
      · omega
    · omega

/-- A scaled length-44 algorithm with the fibre property has a moving frame with profile A. -/
theorem nine_short_scaled_caseA (alg : BilinearAlgorithm k 3 2 9 44) (hs : Scaled alg)
    (hf : FiberProp alg) :
    ∃ M : BilinearAlgorithm (RatFunc k) 3 2 9 44, Scaled M ∧ Moves alg M ∧ FiberProp M ∧
      (v M = 3 ∧ g M = 0 ∧ d M = 0 ∧ e M = 0 ∧ hStar M = 1 ∧ n M = 3 ∧ s M = 0) := by
  obtain ⟨M, hsM, hm⟩ := exists_moving_frame alg hs
  have hfM := moving_fiberProp hs hf hsM hm
  exact ⟨M, hsM, hm, hfM, nine_short_profile_any hm hsM hfM⟩

end Nine

/-- The statement that profile A does not occur for length-44 algorithms over `k`. -/
def NoCaseA (k : Type u) [Field k] : Prop :=
  ∀ (alg : BilinearAlgorithm k 3 2 9 44) (M : BilinearAlgorithm (RatFunc k) 3 2 9 44),
    Scaled alg → FiberProp alg → Scaled M → Moves alg M → FiberProp M →
    (v M = 3 ∧ g M = 0 ∧ d M = 0 ∧ e M = 0 ∧ hStar M = 1 ∧ n M = 3 ∧ s M = 0) → False

/-- L2 up to profile A: without `2 ≠ 0`, excluding profile A suffices for length 45. -/
theorem nine_algorithm_length_bound_of_noCaseA (K : Type u) [Field K]
    (hA : NoCaseA (RatFunc K)) {r : ℕ} (alg : BilinearAlgorithm K 3 2 9 r) :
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
    obtain ⟨M, hsM, hm, hfM, hprof⟩ := nine_short_scaled_caseA A hsA hfA
    exact hA A M hsA hfA hsM hm hfM hprof
  exact exclude heq scaled hs hf

/-- The tensor rank for ⟨3,2,9⟩ is at least 45 over every field for which profile A is
excluded. No assumption on the characteristic. -/
theorem rank_3_2_9_of_noCaseA (K : Type u) [Field K] (hA : NoCaseA (RatFunc K)) :
    45 ≤ YangBounds.tensorRank K 3 2 9 := by
  obtain ⟨alg⟩ := tensorRank_attained (K := K) (n := 3) (l := 2) (m := 9)
  exact nine_algorithm_length_bound_of_noCaseA K hA alg

#print axioms zero_d_no_positive_s
#print axioms nine_short_profile_any
#print axioms nine_short_scaled_caseA
#print axioms nine_algorithm_length_bound_of_noCaseA
#print axioms rank_3_2_9_of_noCaseA

end YangBounds
