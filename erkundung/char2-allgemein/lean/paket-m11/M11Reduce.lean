module

public import YangBounds.BinaryRestProfiles

@[expose] public section

/-! # `m = 11` over `F₂`: reduction of `55 ≤ R(⟨3,2,11⟩)` to the profiles `A₁₁` and `E₁₁`

Außerhalb der Stufen, ungeprüft, kein Status.

`binary_rest_profile_eleven` (`paket-f2-rest`) leaves, at length 54, only the profiles
`A₁₁ = (3,0,0,0,3,3,0)` and `E₁₁ = (4,0,1,0,0,4,0)` of the moving frame, and `binary_slope`
(`paket-kubik`) excludes every length below 54. Hence the bound `55` follows as soon as both
profiles are excluded at length 54. -/

noncomputable section

namespace YangBounds.Slope.Binary

open S4BedingterAusschluss K327 Fam Module
open Brent

universe u

/-- The profile `A₁₁` in Dot's tuple order `(v, g, d, e, h*, n, s)`. -/
def profileA11 : ℤ × ℤ × ℤ × ℤ × ℤ × ℤ × ℤ := (3, 0, 0, 0, 3, 3, 0)

/-- The profile `E₁₁`. -/
def profileE11 : ℤ × ℤ × ℤ × ℤ × ℤ × ℤ × ℤ := (4, 0, 1, 0, 0, 4, 0)

/-- The open profile exclusion at `m = 11`, length 54, over the field `K`: no binary frame has
a moving frame with profile `P`. -/
def NoProfile11 (K : Type u) [Field K] (P : ℤ × ℤ × ℤ × ℤ × ℤ × ℤ × ℤ) : Prop :=
  ∀ (alg : BilinearAlgorithm (RatFunc K) 3 2 11 54)
    (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 11 54),
    BinaryFrame alg → Moves alg M → Scaled M → FiberProp M →
      (v M, g M, d M, e M, hStar M, n M, s M) ≠ P

/-- **Reduction at `m = 11`.** Over a field with `2 = 0`: if neither `A₁₁` nor `E₁₁` occurs at
length 54, every algorithm for `⟨3,2,11⟩` with binary coefficients has length at least 55. -/
theorem binary_eleven_length_of_no_A11_E11 {K : Type u} [Field K] (hTwo : (2 : K) = 0)
    (hA : NoProfile11 K profileA11) (hE : NoProfile11 K profileE11)
    {r : ℕ} (alg0 : BilinearAlgorithm K 3 2 11 r) (hbin : BinaryCoeffs alg0) : 55 ≤ r := by
  by_contra! hShort
  have hSlope := binary_slope hTwo alg0 hbin
  have hr : r = 54 := by omega
  subst hr
  obtain ⟨alg, M, h1, h2, h3, h4, h5⟩ := binary_rest_profile_eleven hTwo alg0 hbin
  simp only [List.mem_cons, List.not_mem_nil, or_false] at h5
  rcases h5 with h5 | h5
  · exact hA alg M h1 h2 h3 h4 h5
  · exact hE alg M h1 h2 h3 h4 h5

/-- Over `F₂`: `54 ≤ tensorRank (ZMod 2) 3 2 11` (no hypothesis). -/
theorem binary_eleven_rank_ge_54 : 54 ≤ YangBounds.tensorRank (ZMod 2) 3 2 11 := by
  obtain ⟨alg⟩ := tensorRank_attained (K := ZMod 2) (n := 3) (l := 2) (m := 11)
  have := binary_slope (by decide) alg (binaryCoeffs_zmod_two alg)
  omega

/-- Over `F₂`: `55 ≤ tensorRank (ZMod 2) 3 2 11`, under the exclusion of `A₁₁` and `E₁₁`. -/
theorem binary_eleven_rank_zmod_two_of_no_A11_E11
    (hA : NoProfile11 (ZMod 2) profileA11) (hE : NoProfile11 (ZMod 2) profileE11) :
    55 ≤ YangBounds.tensorRank (ZMod 2) 3 2 11 := by
  obtain ⟨alg⟩ := tensorRank_attained (K := ZMod 2) (n := 3) (l := 2) (m := 11)
  exact binary_eleven_length_of_no_A11_E11 (by decide) hA hE alg (binaryCoeffs_zmod_two alg)

end YangBounds.Slope.Binary
