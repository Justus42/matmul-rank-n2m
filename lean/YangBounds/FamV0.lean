module

public import YangBounds.FamDelta
public import YangBounds.FamRestfall
public import YangBounds.K327VectorW

@[expose] public section

/-!
# F-11, F-12: the space `V_0` and (KS′) for the family

Task S8-07 (stage 8, round 3): skeleton, statements F-11 and F-12 of
`lean/prosa/s8_familie_bauplan.md` (Section 3.3, Glied 4 and Glied 5). Both proofs are `sorry`
in the skeleton; a later task proves them in this file.
-/

namespace YangBounds
namespace Fam

open S4BedingterAusschluss K327 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- **F-11** (Glied 4). For a scaled algorithm of the family with (SN2):
`f_0(N) = V_0 + a_1·V_0 + a_2·V_0`, and `v·P_2 ⊆ J` for every `v ∈ V_0`. -/
theorem V0_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    f0N alg = subP1 alg (V0 alg) ∧ ∀ v ∈ V0 alg, wP alg v 2 ≤ Jspace alg := by
  sorry

/-- **F-12** (Glied 5, (KS′)). For a scaled algorithm of the family with (SN2):
`J³_0 = δ(f_0(N)³)`. -/
theorem KS'_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    J30 alg = (cube (f0N alg)).map (delta alg) := by
  sorry

end Fam
end YangBounds
