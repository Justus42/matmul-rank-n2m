module

public import YangBounds.FamFrame

@[expose] public section

/-!
# D-05: no zero forms for the family `⟨3,2,5k+3⟩`

Task S11-06 (stage 11, round 3): skeleton, statement D-05 of
`lean/prosa/s11_familie3_bauplan.md` (Section 8.2, Glied 1 (1b)). Proved by task S11-09
(stage 11, round 4) from `YangN3Teil2.removeZeroAlpha`, `K327.noZero_card_filter_lt` and
`YangN3.yang_n3_infinite` (model: `Fam.no_zero_forms_fam`, with
`5 (24k + 14) = 120k + 70 < 120k + 74`).

Numbers of the family: `m = 5k + 3`, `r = 24k + 15`.
-/

namespace YangBounds
namespace Fam3

open S4BedingterAusschluss K327 Fam Module

universe u

variable {K : Type u} [Field K]

/-- **D-05** (Glied 1 (1b)). Over an infinite field, no form `α_t` of an algorithm of length
`24k + 15` for `⟨3,2,5k+3⟩` is zero. -/
theorem no_zero_forms_fam3 [Infinite K] (k : ℕ)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 3) (24 * k + 15)) :
    ∀ t, alg.alpha t ≠ 0 := by
  classical
  intro t ht
  -- Dropping the zero forms gives an algorithm of length `#{j | α_j ≠ 0}`, and `t` is not
  -- counted, so this length is at most `24k + 14`.
  have hlt : (Finset.univ.filter fun j => alg.alpha j ≠ 0).card < 24 * k + 15 :=
    noZero_card_filter_lt (fun j => alg.alpha j ≠ 0) t (not_not.mpr ht)
  -- Yang over the infinite field `K` (`m = 5k + 3 ≥ 2`): `24m + 2 ≤ 5r`.
  have h : 24 * (5 * k + 3) + 2 ≤ 5 * (Finset.univ.filter fun j => alg.alpha j ≠ 0).card := by
    convert YangN3.yang_n3_infinite K (by omega : 2 ≤ 5 * k + 3) _
      (YangN3Teil2.removeZeroAlpha alg)
  -- `5 (24k + 14) = 120k + 70 < 120k + 74`.
  omega

end Fam3
end YangBounds
