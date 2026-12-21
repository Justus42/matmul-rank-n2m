module

public import YangBounds.RBFrame
public import YangBounds.M11Dict

@[expose] public section

/-! # K3 and K4 together: the first two parts of `OpenA10` and `OpenA11`

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source: `erkundung/a10-a12/fable-beweisarchitektur.md`, §2 (Satz 1, straff, Satz 1′ (T3)),
§7 (`g = d = 0 ⇒ |Ω| = m + 1`), §9.1 (K3, K4).

* `rahmenbruecke` (every `m`, `r`): an algorithm over `ZMod 2` of minimal length `r` has a binary
  frame with moving frame `M` such that `6m ≤ |Ω| + r ≤ 6m + 4g(M) + 4d(M)`; at
  `g(M) = d(M) = 0` (profile A) the algorithm is tight, `|Ω| + r = 6m`, and every right value of
  every rank-two term is nonzero.
* `ten_omega_rval`: at `m = 10`, every algorithm of length 49 over `ZMod 2` has exactly eleven
  rank-two terms and nonzero right values on them (the first two parts of `OpenA10`).
  `ten_rank_of_rest` reduces `50 ≤ R_{F₂}(⟨3,2,10⟩)` to the remaining three parts.
* `eleven_omega_rval`: at `m = 11`, every algorithm of length 54 over `ZMod 2` has exactly twelve
  rank-two terms and nonzero right values on them (the first two parts of `OpenA11`), or a
  frame of profile `E₁₁`. `eleven_rank_of_rest` reduces `55 ≤ R_{F₂}(⟨3,2,11⟩)` to the
  remaining three parts and the exclusion of `E₁₁`. -/

namespace YangBounds.A10

open Finset Module

section General

variable {m r : ℕ} (alg : BilinearAlgorithm (ZMod 2) 3 2 m r)

/-- **K3 and K4** for every `m`: frame bound, counting inequality, and the tight case at
`g = d = 0`. -/
theorem rahmenbruecke (hR : r ≤ tensorRank (ZMod 2) 3 2 m) :
    ∃ (alg' : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 m r)
      (M : BilinearAlgorithm (RatFunc (RatFunc (ZMod 2))) 3 2 m r),
      Slope.Binary.BinaryFrame alg' ∧ Slope.Moves alg' M ∧ K327.Scaled M ∧ K327.FiberProp M ∧
        6 * m ≤ Fintype.card (OmegaT alg) + r ∧
        (Fintype.card (OmegaT alg) : ℤ) + r ≤ 6 * m + 4 * Slope.g M + 4 * Slope.d M ∧
        (Slope.g M = 0 → Slope.d M = 0 →
          Fintype.card (OmegaT alg) + r = 6 * m ∧ ∀ t c, rval alg t c ≠ 0) := by
  have hI := indepProducts_of_le alg hR
  obtain ⟨alg', M, hb, hm, hs, hf, hc⟩ := Slope.Binary.binary_frame_omega alg hI
  have hlow := six_mul_le alg hI
  refine ⟨alg', M, hb, hm, hs, hf, by omega, hc, fun hg hd => ?_⟩
  rw [hg, hd] at hc
  have hle : Fintype.card (OmegaT alg) + r ≤ 6 * m := by omega
  exact ⟨by omega, rightVal_ne_zero_of_card_le alg hI hle⟩

end General

/-! ## `m = 10` -/

theorem ten_rank_ge_49 : 49 ≤ tensorRank (ZMod 2) 3 2 10 := by
  obtain ⟨alg⟩ := tensorRank_attained (K := ZMod 2) (n := 3) (l := 2) (m := 10)
  have := Slope.Binary.binary_slope (by decide) alg (Slope.Binary.binaryCoeffs_zmod_two alg)
  omega

/-- **The first two parts of `OpenA10`**: every algorithm of length 49 for `⟨3,2,10⟩` over
`ZMod 2` has exactly eleven rank-two terms, and their right values are nonzero. -/
theorem ten_omega_rval (alg : BilinearAlgorithm (ZMod 2) 3 2 10 49) :
    Fintype.card (OmegaT alg) = 11 ∧ ∀ t c, rval alg t c ≠ 0 := by
  have hI := indepProducts_of_le alg ten_rank_ge_49
  obtain ⟨alg', M, -, -, -, -, hP, hc⟩ :=
    Slope.Binary.binary_rest_profile_omega (by norm_num) (by norm_num) (by norm_num) alg hI
  simp only [Slope.Binary.restProfiles, List.mem_cons, List.not_mem_nil, or_false,
    Prod.mk.injEq] at hP
  obtain ⟨-, hg, hd, -⟩ := hP
  have hlow := six_mul_le alg hI
  rw [hg, hd] at hc
  have hle : Fintype.card (OmegaT alg) + 49 ≤ 6 * 10 := by omega
  exact ⟨by omega, rightVal_ne_zero_of_card_le alg hI hle⟩

/-- The three parts of `OpenA10` that remain open. -/
def RestA10 {m r : ℕ} (alg : BilinearAlgorithm (ZMod 2) 3 2 m r) : Prop :=
  (∀ T, IsMinRel (frameOf alg) (rval alg) T → 6 ≤ (lines (frameOf alg) T).card) ∧
    PointS1 (frameOf alg) (rval alg) ∧
    ∃ T₁ T₂ : Finset (OmegaT alg), IsRel (frameOf alg) (rval alg) T₁ ∧
      IsRel (frameOf alg) (rval alg) T₂ ∧ T₁.Nonempty ∧ T₂.Nonempty ∧ T₁ ≠ T₂

theorem openA10_iff (alg : BilinearAlgorithm (ZMod 2) 3 2 10 49) : OpenA10 alg ↔ RestA10 alg := by
  obtain ⟨h1, h2⟩ := ten_omega_rval alg
  constructor
  · rintro ⟨-, -, hL, hPS, hT⟩
    exact ⟨hL, hPS, hT⟩
  · rintro ⟨hL, hPS, hT⟩
    exact ⟨h1.le, h2, hL, hPS, hT⟩

/-- **Reduction at `m = 10`**: the three remaining parts of `OpenA10` for every algorithm of
length 49 give `50 ≤ R_{F₂}(⟨3,2,10⟩)`. -/
theorem ten_rank_of_rest (hRest : ∀ alg : BilinearAlgorithm (ZMod 2) 3 2 10 49, RestA10 alg) :
    50 ≤ tensorRank (ZMod 2) 3 2 10 :=
  ten_rank_of_openA10 ten_rank_ge_49 fun alg => (openA10_iff alg).mpr (hRest alg)

/-! ## `m = 11` -/

/-- **The first two parts of `OpenA11`, or `E₁₁`**: every algorithm of length 54 for
`⟨3,2,11⟩` over `ZMod 2` has exactly twelve rank-two terms with nonzero right values, or a
binary frame whose moving frame has the profile `E₁₁`. -/
theorem eleven_omega_rval (alg : BilinearAlgorithm (ZMod 2) 3 2 11 54) :
    (Fintype.card (OmegaT alg) = 12 ∧ ∀ t c, rval alg t c ≠ 0) ∨
      ∃ (alg' : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 11 54)
        (M : BilinearAlgorithm (RatFunc (RatFunc (ZMod 2))) 3 2 11 54),
        Slope.Binary.BinaryFrame alg' ∧ Slope.Moves alg' M ∧ K327.Scaled M ∧
          K327.FiberProp M ∧
          (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
            Slope.Binary.profileE11 := by
  have hI := indepProducts_of_le alg Slope.Binary.binary_eleven_rank_ge_54
  obtain ⟨alg', M, hb, hm, hs, hf, hP, hc⟩ :=
    Slope.Binary.binary_rest_profile_omega (by norm_num) (by norm_num) (by norm_num) alg hI
  simp only [Slope.Binary.restProfiles, List.mem_cons, List.not_mem_nil, or_false] at hP
  rcases hP with hP | hP
  · left
    simp only [Prod.mk.injEq] at hP
    obtain ⟨-, hg, hd, -⟩ := hP
    have hlow := six_mul_le alg hI
    rw [hg, hd] at hc
    have hle : Fintype.card (OmegaT alg) + 54 ≤ 6 * 11 := by omega
    exact ⟨by omega, rightVal_ne_zero_of_card_le alg hI hle⟩
  · right
    exact ⟨alg', M, hb, hm, hs, hf, hP⟩

/-- **Reduction at `m = 11`**: the exclusion of `E₁₁` and the three remaining parts of `OpenA11`
for every algorithm of length 54 give `55 ≤ R_{F₂}(⟨3,2,11⟩)`. -/
theorem eleven_rank_of_rest (hE : Slope.Binary.NoProfile11 (ZMod 2) Slope.Binary.profileE11)
    (hRest : ∀ alg : BilinearAlgorithm (ZMod 2) 3 2 11 54, RestA10 alg) :
    55 ≤ tensorRank (ZMod 2) 3 2 11 := by
  refine eleven_rank_of_openA11 fun alg => ?_
  obtain ⟨hL, hPS, hT⟩ := hRest alg
  rcases eleven_omega_rval alg with ⟨h1, h2⟩ | ⟨alg', M, hb, hm, hs, hf, hP⟩
  · exact ⟨h1.le, h2, hL, hPS, hT⟩
  · exact absurd hP (hE alg' M hb hm hs hf)

end YangBounds.A10
