module

public import YangBounds.Fam3Restfall
public import YangBounds.Fam3J30
public import YangBounds.S8KppAnwendung

@[expose] public section

/-!
# D-08: dimensions of the spaces for the family `⟨3,2,5k+3⟩`

Task S11-06 (stage 11, round 3): skeleton, statement D-08 of
`lean/prosa/s11_familie3_bauplan.md` (Section 8.2, consequences of Glied 2 and step (3.1)).
Task S11-12 (stage 11, round 4): proof of D-08 from D-06, D-07, `Fam.scaled_basics_gen`,
`Fam.spaces_gen`, `K327.decomp_finrank_Kprime`.

Numbers of the family: `m = 5k + 3`, `r = 24k + 15`, `k ≥ 1`.
-/

namespace YangBounds
namespace Fam3

open S4BedingterAusschluss K327 Fam Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- **D-08** (Glied 2, consequences under (SC), and (3.1)). For a scaled algorithm of length
`24k + 15` for `⟨3,2,5k+3⟩` with (SN2) and `k ≥ 1`: `dim K′ = 9k + 6`, and either case 1
(`dim f_0(N) = 3k + 1`, `dim V_0 + 1 = 3k`, `dim J³_0 = 6k + 4`) or case 2
(`dim f_0(N) = 3k`, `dim V_0 + 3 = 3k` or `dim V_0 + 2 = 3k`, `dim J³_0 = 6k + 3`). -/
theorem spaces_fam3 (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 3) (24 * k + 15)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    finrank K (Kprime alg) = 9 * k + 6 ∧
      ((finrank K (f0N alg) = 3 * k + 1 ∧ finrank K (V0 alg) + 1 = 3 * k ∧
          finrank K (J30 alg) = 6 * k + 4) ∨
        (finrank K (f0N alg) = 3 * k ∧
          (finrank K (V0 alg) + 3 = 3 * k ∨ finrank K (V0 alg) + 2 = 3 * k) ∧
          finrank K (J30 alg) = 6 * k + 3)) := by
  have h1 : YangN3Teil3.SN1 alg := (scaled_basics_gen alg hs).1
  obtain ⟨-, -, -, hf0N, hV0, hfin, -⟩ := spaces_gen alg hs
  have hN : finrank K (f0N alg) = finrank K (YangN3Teil3.N alg) := by rw [← hf0N, hfin]
  have hS : finrank K (V0 alg) = finrank K (YangN3Teil3.Ssub alg) := by rw [← hV0, hfin]
  have hKp := decomp_finrank_Kprime alg
  have hJ := finrank_J30_add_rank_L alg hs
  refine ⟨by omega, ?_⟩
  rcases (restfall_fam3 k hk alg h1 h2).2 with ⟨hL, -, hN', hS'⟩ | ⟨hL, -, hN', hS'⟩
  · exact Or.inl ⟨by omega, by omega, by omega⟩
  · exact Or.inr ⟨by omega, by omega, by omega⟩

end Fam3
end YangBounds
