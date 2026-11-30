module

public import YangBounds.FamBasics
public import YangBounds.FamBrent
public import YangBounds.K327Restfall

@[expose] public section

/-!
# D-06: residual cases for the family `⟨3,2,5k+3⟩`

Task S11-06 (stage 11, round 3): skeleton, statement D-06 of
`lean/prosa/s11_familie3_bauplan.md` (Section 8.2, Glied 2; Section 3). The proof is `sorry` in
the skeleton; a later task proves it in this file (model: `Fam.restfall_fam`, three cases
instead of one).

Numbers of the family: `m = 5k + 3`, `r = 24k + 15`, `k ≥ 1`.
Case 1: `rk L = 4k + 2`, `rk H = 2k + 2`, `dim N = 3k + 1`, `dim Ŝ = 3k − 1`.
Case 2a/2b: `rk L = 4k + 3`, `rk H = 2k + 3`, `dim N = 3k`, `dim Ŝ = 3k − 3` or `3k − 2`.
-/

namespace YangBounds
namespace Fam3

open S4BedingterAusschluss K327 Fam Module

universe u

variable {K : Type u} [Field K]

/-- **D-06** (Glied 2, residual cases). For an algorithm of length `24k + 15` for
`⟨3,2,5k+3⟩` with (SN1), (SN2) and `k ≥ 1`: `dim Q = 4k + 3`, and either case 1
(`rk L = 4k + 2`, `rk H = 2k + 2`, `dim N = 3k + 1`, `dim Ŝ + 1 = 3k`) or case 2
(`rk L = 4k + 3`, `rk H = 2k + 3`, `dim N = 3k`, `dim Ŝ + 3 = 3k` or `dim Ŝ + 2 = 3k`). -/
theorem restfall_fam3 (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 3) (24 * k + 15)) (h1 : YangN3Teil3.SN1 alg)
    (h2 : YangN3Teil3.SN2 alg) :
    finrank K (YangN3Teil3.Kbar alg) = 4 * k + 3 ∧
      ((finrank K (LinearMap.range (YangN3Teil3.L alg)) = 4 * k + 2 ∧
          finrank K (LinearMap.range (YangN3Teil3.H alg)) = 2 * k + 2 ∧
          finrank K (YangN3Teil3.N alg) = 3 * k + 1 ∧
          finrank K (YangN3Teil3.Ssub alg) + 1 = 3 * k) ∨
        (finrank K (LinearMap.range (YangN3Teil3.L alg)) = 4 * k + 3 ∧
          finrank K (LinearMap.range (YangN3Teil3.H alg)) = 2 * k + 3 ∧
          finrank K (YangN3Teil3.N alg) = 3 * k ∧
          (finrank K (YangN3Teil3.Ssub alg) + 3 = 3 * k ∨
            finrank K (YangN3Teil3.Ssub alg) + 2 = 3 * k))) := by
  sorry

end Fam3
end YangBounds
