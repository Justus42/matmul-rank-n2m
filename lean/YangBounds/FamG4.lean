module

public import YangBounds.FamSatzG
public import YangBounds.FamV0
public import YangBounds.FamDelta

@[expose] public section

/-!
# F-17: (G4′) for the family

Task S8-07 (stage 8, round 3): skeleton, statement F-17 of `lean/prosa/s8_familie_bauplan.md`
(Section 3.3, Glied 8). The proof is `sorry` in the skeleton; a later task proves it in this
file.
-/

namespace YangBounds
namespace Fam

open S4BedingterAusschluss K327 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- **F-17** (Glied 8, (G4′)). For every `z ∈ Ω` there is `v ∈ V_0` with `v(z) ≠ 0`. -/
theorem G4'_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) :
    ∀ z ∈ Om alg, ∃ v ∈ V0 alg, v z ≠ 0 := by
  sorry

end Fam
end YangBounds
