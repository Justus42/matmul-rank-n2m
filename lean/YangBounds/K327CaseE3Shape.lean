module

public import YangBounds.K327Defs
public import YangBounds.K327Spaces
public import YangBounds.K327VectorW
public import YangBounds.K327Decomp

@[expose] public section

/-!
# G-10: the shape for e = 3 (K-28)

Task S6-04 (stage 6, round 2): skeleton, statement G-10 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-28. The proof is open (`sorry`); a later proof task changes only
this file.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-- **G-10** (K-28). Let `dim w·P_2 = 6` (`e = 3`). There is `u ∈ J` with `J = w·P_2 + K·u`.
For every such `u`, `(F, G) ↦ w·F + u·G` is injective on `P_3 × P_1` (as formal polynomials),
and `dim K″ = 21`. -/
theorem shape_e3 (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) {w : Fin 34 → K} (hw : IsW alg w)
    (he : finrank K (wP alg w 2) = 6) :
    (∃ u ∈ Jspace alg, Jspace alg = wP alg w 2 ⊔ K ∙ u) ∧
      (∀ u ∈ Jspace alg, Jspace alg = wP alg w 2 ⊔ K ∙ u →
        ∀ F G : MvPolynomial (Fin 2) K, F.totalDegree ≤ 3 → G.totalDegree ≤ 1 →
          w * ev (aVec alg 1) (aVec alg 2) F + u * ev (aVec alg 1) (aVec alg 2) G = 0 →
            F = 0 ∧ G = 0) ∧
      finrank K (Kpp alg) = 21 := by
  sorry

end K327
end YangBounds
