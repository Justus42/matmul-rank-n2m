module

public import YangBounds.K327Defs
public import YangBounds.K327Spaces
public import YangBounds.K327Brent
public import YangBounds.K327VectorW
public import YangBounds.K327SatzGM
public import YangBounds.K327SatzG
public import YangBounds.K327Operators

@[expose] public section

/-!
# G-21: the local contradiction (K-37)

Task S6-04 (stage 6, round 2): skeleton, statement G-21 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-37. The proof is open (`sorry`); a later proof task changes only
this file.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-- **G-21** (K-37). For a scaled algorithm with (SN2), (FE) and `w` as in K-23:
`w(z) = 0` for every `z ∈ Ω`. -/
theorem local_contradiction (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) {w : Fin 34 → K} (hw : IsW alg w) :
    ∀ z ∈ Om alg, w z = 0 := by
  sorry

end K327
end YangBounds
