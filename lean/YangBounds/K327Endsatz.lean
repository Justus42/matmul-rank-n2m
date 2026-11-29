module

public import YangBounds.K327Defs
public import YangBounds.YangN3Teil1
public import YangBounds.YangN3
public import YangBounds.Upper3x2x7
public import YangBounds.K327Kern
public import YangBounds.K327Frame

@[expose] public section

/-!
# G-29, G-30, G-31: no algorithm of length 34, lower bound 35, rank 35

Task S6-04 (stage 6, round 2): skeleton, compositions G-29, G-30 and G-31 of
`lean/prosa/s6_327_bauplan.md` (Section 3.4, chain link K-41′ in the short version). All
three are **proved** here from G-22, G-28, `YangN3.yang_n3_infinite`,
`le_tensorRank_of_infinite` and the upper bound
`Upper3x2x7.rank_three_two_seven_le_35`; none has a `sorry` of its own.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-- **G-29.** Over an infinite field there is no algorithm of length 34 for `⟨3,2,7⟩`
(frame G-28, then core G-22). -/
theorem no_algorithm_34 [Infinite K] : IsEmpty (BilinearAlgorithm K 3 2 7 34) :=
  ⟨fun alg => by
    obtain ⟨alg', hs, h2, hf⟩ := frame alg
    exact kern alg' hs h2 hf⟩

/-- **G-30** (K-41′). For every field `K`: `35 ≤ R_K(⟨3,2,7⟩)`. Over an infinite extension,
Yang's bound gives length `≥ 34`, and G-29 excludes length 34. -/
theorem lower_bound_35 (K : Type u) [Field K] : 35 ≤ tensorRank K 3 2 7 := by
  refine le_tensorRank_of_infinite (fun L _ _ r alg => ?_) K
  have h := YangN3.yang_n3_infinite L (m := 7) (by norm_num) r alg
  rcases Nat.lt_or_ge r 35 with hr | hr
  · have hr34 : r = 34 := by omega
    subst hr34
    exact ((no_algorithm_34 (K := L)).false alg).elim
  · exact hr

/-- **G-31** (final theorem in the project's definitions). For every field `K`:
`R_K(⟨3,2,7⟩) = 35`. -/
theorem rank_eq_35 (K : Type u) [Field K] : tensorRank K 3 2 7 = 35 :=
  le_antisymm (Upper3x2x7.rank_three_two_seven_le_35 K) (lower_bound_35 K)

end K327
end YangBounds
