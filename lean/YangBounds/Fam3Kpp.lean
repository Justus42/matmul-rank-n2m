module

public import YangBounds.Fam3K1
public import YangBounds.Fam3Spaces
public import YangBounds.S8KppAnwendung

@[expose] public section

/-!
# D-09: `dim K″ = dim K′ + dim J³_0` for the family `⟨3,2,5k+3⟩`

Task S11-06 (stage 11, round 3): skeleton, statement D-09 of
`lean/prosa/s11_familie3_bauplan.md` (Section 8.2, Glied 3). Task S11-13 (stage 11, round 4):
proof, following Section 4.1 of the plan (steps (3.2) to (3.5)): the lower bound
`dim K′ + dim J³_0 ≤ dim K″` is D-01, part 3; the upper bound comes from (★)
`S8.kpp_dim_bound_alg` with the numbers of D-08 (`dim K′ = 9k + 6`, `dim f_0(N)` and
`dim J³_0` in each residual case). The case split of D-08 closes by `omega`.

Numbers of the family: `m = 5k + 3`, `r = 24k + 15`, `k ≥ 1`.
-/

namespace YangBounds
namespace Fam3

open S4BedingterAusschluss K327 Fam Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- **D-09** (Glied 3). For a scaled algorithm of length `24k + 15` for `⟨3,2,5k+3⟩` with
(SN2) and `k ≥ 1`: `dim K″ = dim K′ + dim J³_0`. -/
theorem kpp_fam3 (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 3) (24 * k + 15)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    finrank K (Kpp alg) = finrank K (Kprime alg) + finrank K (J30 alg) := by
  -- (3.2) lower bound: D-01, part 3
  have hlow := (k1 alg hs).2.2.1
  -- (3.3) upper bound: (★)
  have hstar := S8.kpp_dim_bound_alg alg hs
  -- numbers of the residual cases: D-08
  obtain ⟨hKp, hcases⟩ := spaces_fam3 k hk alg hs h2
  -- (3.4) case 1, (3.5) cases 2a and 2b
  rcases hcases with ⟨hN, -, hJ⟩ | ⟨hN, -, hJ⟩ <;> omega

end Fam3
end YangBounds
