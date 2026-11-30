module

public import YangBounds.R328HauptBuendel
public import YangBounds.R328Einschr

@[expose] public section

/-!
# L-27: the main case `|Y| = 28` is impossible (5H)

Task S12-10 (stage 12, round 3): skeleton, statement L-27 of `lean/prosa/s12_328_bauplan.md`
(Section 6.1 (5H), Section 6.3 step (5.18); Section 11.2). Carries a `sorry`.

Proof plan (5.18): L-26 gives `R`, `S`, `x` and three values `X_i`; L-21 gives (A1) or (A2).
(A1): with L-22, `F_λ = 0` on `D_N`; L-23 on `v, ℓ·v` gives `V_0 = 0`, against `dim V_0 = 2`
(L-24). (A2): `dim (V_0 ∩ ker f) ≥ 1`; choose `λ ≠ 0` with `f(ℓ·v) = 0`; L-22 and L-23 give
`v = 0`.
-/

namespace YangBounds
namespace R328

open S4BedingterAusschluss K327 Fam Fam3 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- **L-27** ((5H)). No algorithm of length 39 for `⟨3,2,8⟩` with (SC), (SN2), (FE) and (FB)
has `|Y| = 28`. -/
theorem haupt (alg : BilinearAlgorithm K 3 2 8 39) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) (hb : B0Sep alg)
    (hY : (Yset alg).card = 28) : False := by
  sorry

end R328
end YangBounds
