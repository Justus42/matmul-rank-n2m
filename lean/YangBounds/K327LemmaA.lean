module

public import YangBounds.K327Defs

@[expose] public section

/-!
# G-25: Lemma A with an additional factor (K-11, K-1)

Task S6-04 (stage 6, round 2): skeleton, statement G-25 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3, frame), chain link K-11 and K-1. The proof is open (`sorry`); a later proof task changes
only this file. The proof of `YangN3Teil2.lemmaA` carries over with one more factor.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-- **G-25** (K-11 with additional factor). Over an infinite field, let no `α_t` be zero and
let `g` be a polynomial function in the 13 entries of `(S, T)` that does not vanish
everywhere. Then there is a point `x` with `det S ≠ 0`, `det T ≠ 0` and `g(x) ≠ 0` at which
the change of basis is strongly normalized ((SN1) and (SN2)). -/
theorem lemmaA_with_factor [Infinite K] {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (h : ∀ t, alg.alpha t ≠ 0) (g : (YangN3Teil2.Var → K) → K)
    (hg : YangN3Teil2.IsNonzeroPolyFun g) :
    ∃ (x : YangN3Teil2.Var → K) (hS : IsUnit (YangN3Teil2.matS x).det)
      (hT : IsUnit (YangN3Teil2.matT x).det),
      g x ≠ 0 ∧
        YangN3Teil2.StronglyNormalized
          (YangN3Teil2.changeBasis alg (YangN3Teil2.matS x) (YangN3Teil2.matT x) hS hT) := by
  sorry

end K327
end YangBounds
