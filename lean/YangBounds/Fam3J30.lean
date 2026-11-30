module

public import YangBounds.FamBasics
public import YangBounds.FamBrent

@[expose] public section

/-!
# D-07: `dim J³_0 + rk L = 2m` for arbitrary `m`, `r`

Task S11-06 (stage 11, round 3): skeleton, statement D-07 of
`lean/prosa/s11_familie3_bauplan.md` (Section 8.2, Glied 3, step (3.1)). The proof is `sorry`
in the skeleton; a later task proves it in this file (building blocks:
`YangN3Teil3.finrank_map_mkQ_add`, `Fam.basics_J_eq`, `Fam.basics_phi_eq'`,
`S8.finrank_Jspace`).
-/

namespace YangBounds
namespace Fam3

open S4BedingterAusschluss K327 Fam Module

universe u

variable {K : Type u} [Field K]

/-- **D-07** (Glied 3, step (3.1)). For every scaled algorithm of length `r` for `⟨3,2,m⟩`:
`dim J³_0 + rk L = 2m`. -/
theorem finrank_J30_add_rank_L {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (hs : Scaled alg) :
    finrank K (J30 alg) + finrank K (LinearMap.range (YangN3Teil3.L alg)) = 2 * m := by
  sorry

end Fam3
end YangBounds
