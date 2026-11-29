module

public import YangBounds.K327Defs

@[expose] public section

/-!
# G-01: the residual case (K-19)

Task S6-04 (stage 6, round 2): skeleton, statement G-01 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-19. The proof is open (`sorry`); a later proof task changes only
this file.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-- **G-01** (K-19). For an algorithm of length 34 for `⟨3,2,7⟩` over any field with (SN1) and
(SN2): `dim Q = 6`, `rk L = 6`, `rk H = 4`, `dim N = 3`, `dim Ŝ = 1` (so `Δ = 2`). -/
theorem restfall (alg : BilinearAlgorithm K 3 2 7 34) (h1 : YangN3Teil3.SN1 alg)
    (h2 : YangN3Teil3.SN2 alg) :
    finrank K (YangN3Teil3.Kbar alg) = 6 ∧
      finrank K (LinearMap.range (YangN3Teil3.L alg)) = 6 ∧
      finrank K (LinearMap.range (YangN3Teil3.H alg)) = 4 ∧
      finrank K (YangN3Teil3.N alg) = 3 ∧
      finrank K (YangN3Teil3.Ssub alg) = 1 := by
  sorry

end K327
end YangBounds
