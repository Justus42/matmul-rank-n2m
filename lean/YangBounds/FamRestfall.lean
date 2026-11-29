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

Task S8-14 (stage 8, round 5): proofs of F-09 and F-10. F-09 is the proof of `K327.restfall`
with the numbers in `k` (only `finrank_Kbar`, `rank_L_le_q`, `ineq_G`, `lemma_H`, `lemma_I`
and `K327.restfall_Ssub_add_two_le`). F-10 combines F-03, F-04, F-06, F-09 and
`K327.decomp_finrank_Kprime`.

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
  -- dim Q = 4k + 2, rk L ≤ 4k + 2, hence rk H ≤ 2k + 2 by (G) and dim N ≥ 3k ≥ 2;
  -- so `min 2 (dim N) = 2`
  have hN2 : 2 ≤ finrank K (YangN3Teil3.N alg) := by omega
  rw [min_eq_left hN2] at hI
  refine ⟨by omega, by omega, by omega, by omega, by omega⟩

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
  have h1 : YangN3Teil3.SN1 alg := (scaled_basics_gen alg hs).1
  obtain ⟨hq, hL, -, hN, hS⟩ := restfall_fam k hk alg h1 h2
  obtain ⟨-, -, -, hf0N, hV0, hfin, hK'⟩ := spaces_gen alg hs
  obtain ⟨-, -, -, hinj, -, hJ30, -⟩ := decomp_gen alg hs
  have hKp := decomp_finrank_Kprime alg
  have hKeq : Kprime alg = subP1 alg (Jspace alg) := hK' (by rw [hq, hL])
  have hJ := hJ30 hKeq
  have hTheta : finrank K ((J30 alg).map (Theta alg)) = finrank K (J30 alg) := by
    rw [← LinearMap.range_domRestrict]
    apply LinearMap.finrank_range_of_inj
    intro x y hxy
    exact Subtype.ext (hinj x.2 y.2 hxy)
  refine ⟨by omega, hKeq, ?_, ?_, by omega, by omega⟩
  · rw [← hf0N, hfin]; exact hN
  · rw [← hV0, hfin]; exact hS

end Fam
end YangBounds
