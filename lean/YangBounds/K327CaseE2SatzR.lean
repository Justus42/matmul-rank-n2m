module

public import YangBounds.K327Defs
public import YangBounds.K327CaseE2Shape
public import YangBounds.K327Koszul

@[expose] public section

/-!
# G-13: Satz R for e = 2 (K-31)

Task S6-04 (stage 6, round 2): skeleton, statement G-13 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-31. The proof is open (`sorry`); a later proof task changes only
this file.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-- **G-13** (K-31). If `dim w·P_2 = 5` (`e = 2`), then (KS) holds for `w` and `dim K″ = 21`. -/
theorem satzR_e2 (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) {w : Fin 34 → K} (hw : IsW alg w)
    (he : finrank K (wP alg w 2) = 5) :
    KS alg w ∧ finrank K (Kpp alg) = 21 := by
  sorry

end K327
end YangBounds
