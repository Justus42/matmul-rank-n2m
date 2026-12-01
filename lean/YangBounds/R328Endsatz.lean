module

public import YangBounds.R328Kern
public import YangBounds.R328Frame
public import YangBounds.Fam3Frame
public import YangBounds.Upper3x2x8
public import YangBounds.YangN3Teil1
public import YangBounds.YangN3

@[expose] public section

/-!
# L-29, L-30, L-31, L-33: lower bound 40 and `R(⟨3,2,8⟩) = 40`

Task S12-10 (stage 12, round 3): skeleton, compositions L-29, L-30, L-31 and L-33 of
`lean/prosa/s12_328_bauplan.md` (Section 7.1 (6b), (6c), (6d), Section 7.3; Section 12,
items 2 to 5). All four are **composed** here from L-10 (`frame_b0`), L-28 (`kern_328`), L-32
(`Upper3x2x8.rank_three_two_eight_le_40`), `Fam3.no_zero_forms_fam3` (`k = 1`),
`YangN3.yang_n3_infinite` and `le_tensorRank_of_infinite`; none has a `sorry` of its own
(models: `Fam3Endsatz.lean`, `K327Endsatz.lean`).
-/

namespace YangBounds
namespace R328

open S4BedingterAusschluss K327 Fam Fam3 Module

universe u

variable {K : Type u} [Field K]

/-- **L-29** ((6b), wording of the protocol). Over no infinite field is there an algorithm of
length 39 for `⟨3,2,8⟩` with (SC), (SN2), (FE). -/
theorem kern_328_infinite [Infinite K] (alg : BilinearAlgorithm K 3 2 8 39) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) : False := by
  -- Under (SC) no form is zero: its value at `e_{00}` is `1`.
  have h0 : ∀ t, alg.alpha t ≠ 0 := fun t ht => by
    have h := hs t
    rw [ht] at h
    exact zero_ne_one h
  obtain ⟨alg', hs', h2', hf', hb'⟩ := frame_b0 alg h0
  exact kern_328 alg' hs' h2' hf' hb'

/-- **L-30** ((6c)). Over an infinite field there is no algorithm of length 39 for `⟨3,2,8⟩`
(`Fam3.no_zero_forms_fam3` with `k = 1`, the frame L-10, then the core L-28). -/
theorem no_algorithm_328 [Infinite K] : IsEmpty (BilinearAlgorithm K 3 2 8 39) :=
  ⟨fun alg => by
    obtain ⟨alg', hs, h2, hf, hb⟩ :=
      frame_b0 alg (no_zero_forms_fam3 (K := K) 1 alg)
    exact kern_328 alg' hs h2 hf hb⟩

/-- **L-31** ((6d)). For every field `K`: `40 ≤ R_K(⟨3,2,8⟩)`. Over an infinite extension,
Yang's bound gives length `≥ 39`, and L-30 excludes length 39. -/
theorem lower_bound_328 (K : Type u) [Field K] : 40 ≤ tensorRank K 3 2 8 := by
  refine le_tensorRank_of_infinite (fun L _ _ r alg => ?_) K
  have h := YangN3.yang_n3_infinite L (m := 8) (by norm_num) r alg
  rcases Nat.lt_or_ge r 40 with hr | hr
  · have hr' : r = 39 := by omega
    subst hr'
    exact ((no_algorithm_328 (K := L)).false alg).elim
  · exact hr

/-- **L-33** (final theorem in the project's definitions). For every field `K`:
`R_K(⟨3,2,8⟩) = 40`. -/
theorem rank_eq_40 (K : Type u) [Field K] : tensorRank K 3 2 8 = 40 :=
  le_antisymm (Upper3x2x8.rank_three_two_eight_le_40 K) (lower_bound_328 K)

end R328
end YangBounds
