module

public import YangBounds.FamDefs

@[expose] public section

/-!
# F-07: the map `δ`

Task S8-07 (stage 8, round 3): skeleton, statement F-07 of `lean/prosa/s8_familie_bauplan.md`
(Section 3.3, Glied 0-e). The proof is `sorry` in the skeleton; a later task proves it in this
file (a computation, plan Glied 0-e).
-/

namespace YangBounds
namespace Fam

open S4BedingterAusschluss K327 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- **F-07** (Glied 0-e). For `h ∈ (K^r)³`: `δ(h)_0 + a_1·δ(h)_1 + a_2·δ(h)_2 = 0`;
`Θ(δ(h)) = −(c_1·h_0 + c_2·h_1 + ω_12·h_2)`; `δ(h) = 0` iff `h_0 = a_2·h_2` and
`h_1 = −a_1·h_2`; `δ` maps `f_0(N)³` into `J³`. -/
theorem delta_props {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (h : Fin 3 → Fin r → K) :
    syzMap alg (delta alg h) = 0 ∧
      Theta alg (delta alg h) = -(cVec alg 1 * h 0 + cVec alg 2 * h 1 + omega12 alg * h 2) ∧
      (delta alg h = 0 ↔ h 0 = aVec alg 2 * h 2 ∧ h 1 = -(aVec alg 1 * h 2)) ∧
      (h ∈ cube (f0N alg) → delta alg h ∈ cube (Jspace alg)) := by
  sorry

end Fam
end YangBounds
