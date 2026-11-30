module

public import YangBounds.FamFrame

@[expose] public section

/-!
# D-05: no zero forms for the family `⟨3,2,5k+3⟩`

Task S11-06 (stage 11, round 3): skeleton, statement D-05 of
`lean/prosa/s11_familie3_bauplan.md` (Section 8.2, Glied 1 (1b)). The proof is `sorry` in the
skeleton; a later task proves it in this file (model: `Fam.no_zero_forms_fam`, with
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
  sorry

end Fam3
end YangBounds
