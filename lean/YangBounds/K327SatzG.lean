module

public import YangBounds.K327Defs
public import YangBounds.K327Basics
public import YangBounds.K327Decomp
public import YangBounds.K327Fibers
public import YangBounds.K327SatzGM

@[expose] public section

/-!
# G-18: Satz G, parts (G0) to (G3) (K-35)

Task S6-04 (stage 6, round 2): skeleton, statement G-18 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-35 (G0) to (G3). The proof is open (`sorry`); a later proof task changes only
this file.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-- **G-18** (K-35 (G0) to (G3)). For a scaled algorithm with (SN2), (FE) and `w` as in K-23:
(G0) every fibre lies in `Y` or in `Ω`, and on a fibre in `Ω` the forms `α_t` agree;
(G1) `c_1 = c_2 = 0` on `Y` and `(c_1(z), c_2(z)) ≠ (0, 0)` on `Ω`;
(G2) `|Y| = 26`, `|Ω| = 8`, and `|T_ξ| = 2·dim χ_ξ·K″` for every fibre `T_ξ ⊆ Y`;
(G3) `K′ ∩ K^Ω = 0`, `K″ = K′ + K^Ω` and `Θ(J³_0) = K^Ω`. -/
theorem satzG_G0_G3 (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) {w : Fin 34 → K} (hw : IsW alg w) :
    (∀ t t', aPoint alg t = aPoint alg t' → (t ∈ Yset alg ↔ t' ∈ Yset alg)) ∧
      (∀ t ∈ Om alg, ∀ t' ∈ Om alg, aPoint alg t = aPoint alg t' →
        alg.alpha t = alg.alpha t') ∧
      (∀ t ∈ Yset alg, cVec alg 1 t = 0 ∧ cVec alg 2 t = 0) ∧
      (∀ z ∈ Om alg, cVec alg 1 z ≠ 0 ∨ cVec alg 2 z ≠ 0) ∧
      (Yset alg).card = 26 ∧ (Om alg).card = 8 ∧
      (∀ ξ : Fin 2 → K, fiber alg ξ ⊆ Yset alg →
        (fiber alg ξ).card =
          2 * finrank K ((Kpp alg).map (LinearMap.mulLeft K (chi alg ξ)))) ∧
      Disjoint (Kprime alg) (KOn (Om alg)) ∧
      Kpp alg = Kprime alg ⊔ KOn (Om alg) ∧
      (J30 alg).map (Theta alg) = KOn (Om alg) := by
  sorry

end K327
end YangBounds
