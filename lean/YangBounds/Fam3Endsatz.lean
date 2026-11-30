module

public import YangBounds.Fam3Kern
public import YangBounds.Fam3Frame
public import YangBounds.FamFrame
public import YangBounds.YangN3Teil1
public import YangBounds.YangN3

@[expose] public section

/-!
# D-11, D-12: no algorithm of length `24k + 15`, lower bound `24k + 16`

Task S11-06 (stage 11, round 3): skeleton, compositions D-11 and D-12 of
`lean/prosa/s11_familie3_bauplan.md` (Section 8.2, Glied 7 (7b), (7c); Section 9, items 2 to
4). Both are **composed** here from D-05, D-10, `Fam.frame_gen`, `YangN3.yang_n3_infinite` and
`le_tensorRank_of_infinite`; neither has a `sorry` of its own (model: `FamEndsatz.lean`).
-/

namespace YangBounds
namespace Fam3

open S4BedingterAusschluss K327 Fam Module

universe u

variable {K : Type u} [Field K]

/-- **D-11** (Glied 7 (7b)). Over an infinite field there is, for `k ≥ 2`, no algorithm of
length `24k + 15` for `⟨3,2,5k+3⟩` (D-05 and the frame `Fam.frame_gen`, then the core D-10). -/
theorem no_algorithm_family3 [Infinite K] (k : ℕ) (hk : 2 ≤ k) :
    IsEmpty (BilinearAlgorithm K 3 2 (5 * k + 3) (24 * k + 15)) :=
  ⟨fun alg => by
    obtain ⟨alg', hs, h2, hf⟩ := frame_gen alg (no_zero_forms_fam3 k alg)
    exact kern_fam3 k hk alg' hs h2 hf⟩

/-- **D-12** (Glied 7 (7c), in the project's definitions). For every field `K` and every
`k ≥ 2`: `24k + 16 ≤ R_K(⟨3,2,5k+3⟩)`. Over an infinite extension, Yang's bound gives length
`≥ 24k + 15`, and D-11 excludes length `24k + 15`. -/
theorem lower_bound_family3 (K : Type u) [Field K] (k : ℕ) (hk : 2 ≤ k) :
    24 * k + 16 ≤ tensorRank K 3 2 (5 * k + 3) := by
  refine le_tensorRank_of_infinite (fun L _ _ r alg => ?_) K
  have h := YangN3.yang_n3_infinite L (m := 5 * k + 3) (by omega) r alg
  rcases Nat.lt_or_ge r (24 * k + 16) with hr | hr
  · have hr' : r = 24 * k + 15 := by omega
    subst hr'
    exact ((no_algorithm_family3 (K := L) k hk).false alg).elim
  · exact hr

end Fam3
end YangBounds
