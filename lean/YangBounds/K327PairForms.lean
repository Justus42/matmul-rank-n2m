module

public import YangBounds.K327Defs

@[expose] public section

/-!
# G-24: pairs of forms, Lemma F corrected (K-32)

Task S6-04 (stage 6, round 2): skeleton, statement G-24 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3, frame), chain link K-32. The proof is open (`sorry`); a later proof task changes
only this file. Only the direction needed by the frame is stated.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module Matrix

universe u

variable {K : Type u} [Field K]

/-- **G-24** (K-32, direction "neither (I) nor (II) ⇒ (2)"). Over an infinite field, let `α, α′`
be nonzero linear forms on `3 × 2` matrices such that neither (I) `α′ = c·α` with `c ≠ 0`
nor (II) both have rank 1 with the same column space holds. Then there is a polynomial
function `g` in the 13 entries of `(S, T)`, not vanishing everywhere, such that
`α·pᵀ` and `α′·pᵀ` are linearly independent whenever `g(S, T) ≠ 0` (`p` the first row
of `T`). -/
theorem pair_forms [Infinite K] (α α' : Matrix (Fin 3) (Fin 2) K →ₗ[K] K) (hα : α ≠ 0)
    (hα' : α' ≠ 0) (hI : ¬ ∃ c : K, c ≠ 0 ∧ α' = c • α)
    (hII : ¬ ((coeffMat α).rank = 1 ∧ (coeffMat α').rank = 1 ∧
      LinearMap.range (coeffMat α).mulVecLin = LinearMap.range (coeffMat α').mulVecLin)) :
    ∃ g : (YangN3Teil2.Var → K) → K, YangN3Teil2.IsNonzeroPolyFun g ∧
      ∀ x, g x ≠ 0 →
        LinearIndependent K ![coeffMat α *ᵥ YangN3Teil2.rowT x,
          coeffMat α' *ᵥ YangN3Teil2.rowT x] := by
  sorry

end K327
end YangBounds
