module

public import YangBounds.K327Defs

@[expose] public section

/-!
# G-23: properties of the scaling (K-12, frame part)

Task S6-04 (stage 6, round 2): skeleton, statement G-23 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3, frame), chain link K-12 (frame part). The proof is open (`sorry`); a later proof task changes
only this file.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-- **G-23** (K-12, frame part). For an algorithm with (SN1), the scaled algorithm satisfies
(SC), inherits (SN2), and its forms have the same ranks as the original forms. -/
theorem scale_props {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (h1 : YangN3Teil3.SN1 alg) :
    Scaled (scaleAlg alg h1) ∧
      (YangN3Teil3.SN2 alg → YangN3Teil3.SN2 (scaleAlg alg h1)) ∧
      ∀ t, (coeffMat ((scaleAlg alg h1).alpha t)).rank = (coeffMat (alg.alpha t)).rank := by
  sorry

end K327
end YangBounds
