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

Task S11-10 (stage 11, round 4): proof of D-06. It is the proof of `Fam.restfall_fam` with the
numbers of this family (only `finrank_Kbar`, `rank_L_le_q`, `ineq_G`, `lemma_H`, `lemma_I`,
`K327.restfall_Ssub_add_two_le` and rank-nullity for `H`), followed by a case split on
`rk L ∈ {4k + 2, 4k + 3}` and on `Ŝ = 0`; every step is linear arithmetic (`omega`).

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
  have hq := YangN3Teil3.finrank_Kbar alg h1
  have hLq := YangN3Teil3.rank_L_le_q alg
  have hG := YangN3Teil3.ineq_G alg h1
  have hI := YangN3Teil3.lemma_I alg h1 h2
  have hH := YangN3Teil3.lemma_H alg h1
  have hNH := LinearMap.finrank_range_add_finrank_ker (YangN3Teil3.H alg)
  rw [Module.finrank_fin_fun] at hNH
  have hNk : finrank K (YangN3Teil3.N alg) =
      finrank K (LinearMap.ker (YangN3Teil3.H alg)) := rfl
  have hSN : finrank K (YangN3Teil3.Ssub alg) = 0 ∨
      finrank K (YangN3Teil3.Ssub alg) + 2 ≤ finrank K (YangN3Teil3.N alg) := by
    by_cases hS : YangN3Teil3.Ssub alg = ⊥
    · left; rw [hS, finrank_bot]
    · right; exact restfall_Ssub_add_two_le alg h1 h2 hS
  -- dim Q = 4k + 3 and rk L ≤ 4k + 3, hence rk H ≤ 2k + 3 by (G) and dim N ≥ 3k ≥ 3;
  -- so `min 2 (dim N) = 2`
  have hN2 : 2 ≤ finrank K (YangN3Teil3.N alg) := by omega
  rw [min_eq_left hN2] at hI
  -- (I) gives rk L ≥ 4k + 2; split on rk L ∈ {4k + 2, 4k + 3} and on Ŝ = 0
  refine ⟨by omega, ?_⟩
  rcases hSN with hS0 | hS2
  · -- Ŝ = 0: then (H) forces rk L = 4k + 3 and k = 1 (case 2a with dim Ŝ = 0)
    right
    refine ⟨by omega, by omega, by omega, Or.inl (by omega)⟩
  · by_cases hL : finrank K (LinearMap.range (YangN3Teil3.L alg)) = 4 * k + 2
    · left
      refine ⟨hL, by omega, by omega, by omega⟩
    · right
      refine ⟨by omega, by omega, by omega, by omega⟩

end Fam3
end YangBounds
