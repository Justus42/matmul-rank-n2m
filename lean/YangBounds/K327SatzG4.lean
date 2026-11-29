module

public import YangBounds.K327Defs
public import YangBounds.K327Decomp
public import YangBounds.K327Fibers
public import YangBounds.K327SatzGM
public import YangBounds.K327SatzG

@[expose] public section

/-!
# G-19: Satz G, part (G4) (K-35)

Task S6-04 (stage 6, round 2): skeleton, statement G-19 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-35 (G4). The proof is open (`sorry`); a later proof task changes only
this file.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-- **G-19** (K-35 (G4)). For a scaled algorithm with (SN2), (FE) and `w` as in K-23:
every `z ∈ Ω` is alone in its fibre, and `w(z) ≠ 0`. -/
theorem satzG_G4 (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) {w : Fin 34 → K} (hw : IsW alg w) :
    ∀ z ∈ Om alg, (∀ t, aPoint alg t = aPoint alg z → t = z) ∧ w z ≠ 0 := by
  sorry

end K327
end YangBounds
