module

public import YangBounds.FamBasics
public import YangBounds.FamBrent
public import YangBounds.K327Restfall

@[expose] public section

/-!
# F-09, F-10: residual case and spaces for the family

Task S8-07 (stage 8, round 3): skeleton, statements F-09 and F-10 of
`lean/prosa/s8_familie_bauplan.md` (Section 3.3, Glied 2 and its consequences). Both proofs
are `sorry` in the skeleton; a later task proves them in this file (model: `K327.restfall`).

Numbers of the family: `m = 5k + 2`, `r = 24k + 10`, `k ≥ 1`.
-/

namespace YangBounds
namespace Fam

open S4BedingterAusschluss K327 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- **F-09** (Glied 2, residual case). For an algorithm of length `24k + 10` for
`⟨3,2,5k+2⟩` with (SN1), (SN2): `dim Q = 4k + 2`, `rk L = 4k + 2`, `rk H = 2k + 2`,
`dim N = 3k`, `dim Ŝ + 2 = 3k`. -/
theorem restfall_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (h1 : YangN3Teil3.SN1 alg)
    (h2 : YangN3Teil3.SN2 alg) :
    finrank K (YangN3Teil3.Kbar alg) = 4 * k + 2 ∧
      finrank K (LinearMap.range (YangN3Teil3.L alg)) = 4 * k + 2 ∧
      finrank K (LinearMap.range (YangN3Teil3.H alg)) = 2 * k + 2 ∧
      finrank K (YangN3Teil3.N alg) = 3 * k ∧
      finrank K (YangN3Teil3.Ssub alg) + 2 = 3 * k := by
  sorry

/-- **F-10** (Glied 2, consequences). For a scaled algorithm of the family with (SN2):
`dim K′ = 9k + 4`, `K′ = J + a_1·J + a_2·J`, `dim f_0(N) = 3k`, `dim V_0 + 2 = 3k`,
`dim J³_0 = 6k + 2`, `dim Θ(J³_0) = 6k + 2`. -/
theorem spaces_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    finrank K (Kprime alg) = 9 * k + 4 ∧
      Kprime alg = subP1 alg (Jspace alg) ∧
      finrank K (f0N alg) = 3 * k ∧
      finrank K (V0 alg) + 2 = 3 * k ∧
      finrank K (J30 alg) = 6 * k + 2 ∧
      finrank K ((J30 alg).map (Theta alg)) = 6 * k + 2 := by
  sorry

end Fam
end YangBounds
