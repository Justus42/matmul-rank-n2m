module

public import YangBounds.FamGM
public import YangBounds.FamBasics
public import YangBounds.FamBrent
public import YangBounds.FamRestfall
public import YangBounds.K327Fibers
public import YangBounds.K327SatzG

@[expose] public section

/-!
# F-16: Satz G (G0) to (G3) for the family

Task S8-07 (stage 8, round 3): skeleton, statement F-16 of `lean/prosa/s8_familie_bauplan.md`
(Section 3.3, Glied 7). The proof is `sorry` in the skeleton; a later task proves it in this
file (model: `K327.satzG_G0_G3` in `K327SatzG.lean`, there for `m = 7`, `r = 34` and with the
hypothesis `IsW`, which is dropped here; (GM) comes from F-15).
-/

namespace YangBounds
namespace Fam

open S4BedingterAusschluss K327 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- **F-16** (Glied 7, Satz G (G0) to (G3) with the numbers of the family). (G0) fibres lie in
`Y` or in `Ω`, and on `Ω` equal `a`-points give equal forms; (G1) `c_1 = c_2 = 0` on `Y`,
`(c_1(z), c_2(z)) ≠ 0` on `Ω`; (G2) `|Y| = 18k + 8`, `|Ω| = 6k + 2`,
`|T_ξ| = 2·dim(χ_ξ·K″)` for fibres in `Y`; (G3) `K′ ∩ K^Ω = 0`, `K″ = K′ + K^Ω`,
`Θ(J³_0) = K^Ω`. -/
theorem satzG_G0_G3_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) :
    (∀ t t', aPoint alg t = aPoint alg t' → (t ∈ Yset alg ↔ t' ∈ Yset alg)) ∧
      (∀ t ∈ Om alg, ∀ t' ∈ Om alg, aPoint alg t = aPoint alg t' →
        alg.alpha t = alg.alpha t') ∧
      (∀ t ∈ Yset alg, cVec alg 1 t = 0 ∧ cVec alg 2 t = 0) ∧
      (∀ z ∈ Om alg, cVec alg 1 z ≠ 0 ∨ cVec alg 2 z ≠ 0) ∧
      (Yset alg).card = 18 * k + 8 ∧ (Om alg).card = 6 * k + 2 ∧
      (∀ ξ : Fin 2 → K, fiber alg ξ ⊆ Yset alg →
        (fiber alg ξ).card =
          2 * finrank K ((Kpp alg).map (LinearMap.mulLeft K (chi alg ξ)))) ∧
      Disjoint (Kprime alg) (KOn (Om alg)) ∧
      Kpp alg = Kprime alg ⊔ KOn (Om alg) ∧
      (J30 alg).map (Theta alg) = KOn (Om alg) := by
  sorry

end Fam
end YangBounds
