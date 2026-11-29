module

public import YangBounds.FamKern
public import YangBounds.FamFrame
public import YangBounds.YangN3Teil1
public import YangBounds.YangN3

@[expose] public section

/-!
# F-22, F-23: no algorithm of length `24k + 10`, lower bound `24k + 11`

Task S8-07 (stage 8, round 3): skeleton, compositions F-22 and F-23 of
`lean/prosa/s8_familie_bauplan.md` (Section 3.3 and 3.5, Endsatz (E-a), (E-b)). Both are
**composed** here from F-08, F-20, F-21, `YangN3.yang_n3_infinite` and
`le_tensorRank_of_infinite`; neither has a `sorry` of its own (model: `K327Endsatz.lean`).
-/

namespace YangBounds
namespace Fam

open S4BedingterAusschluss K327 Module

universe u

variable {K : Type u} [Field K]

/-- **F-22** (Endsatz (E-a)). Over an infinite field there is, for `k ≥ 1`, no algorithm of
length `24k + 10` for `⟨3,2,5k+2⟩` (F-21 and the frame F-08, then the core F-20). -/
theorem no_algorithm_family [Infinite K] (k : ℕ) (hk : 1 ≤ k) :
    IsEmpty (BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) :=
  ⟨fun alg => by
    obtain ⟨alg', hs, h2, hf⟩ := frame_gen alg (no_zero_forms_fam k hk alg)
    exact kern_fam k hk alg' hs h2 hf⟩

/-- **F-23** (Endsatz (E-b), in the project's definitions). For every field `K` and every
`k ≥ 1`: `24k + 11 ≤ R_K(⟨3,2,5k+2⟩)`. Over an infinite extension, Yang's bound gives length
`≥ 24k + 10`, and F-22 excludes length `24k + 10`. -/
theorem lower_bound_family (K : Type u) [Field K] (k : ℕ) (hk : 1 ≤ k) :
    24 * k + 11 ≤ tensorRank K 3 2 (5 * k + 2) := by
  refine le_tensorRank_of_infinite (fun L _ _ r alg => ?_) K
  have h := YangN3.yang_n3_infinite L (m := 5 * k + 2) (by omega) r alg
  rcases Nat.lt_or_ge r (24 * k + 11) with hr | hr
  · have hr' : r = 24 * k + 10 := by omega
    subst hr'
    exact ((no_algorithm_family (K := L) k hk).false alg).elim
  · exact hr

end Fam
end YangBounds
