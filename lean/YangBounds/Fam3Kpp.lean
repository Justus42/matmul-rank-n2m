module

public import YangBounds.Fam3K1
public import YangBounds.Fam3Spaces
public import YangBounds.S8KppAnwendung

@[expose] public section

/-!
# D-09: `dim K″ = dim K′ + dim J³_0` for the family `⟨3,2,5k+3⟩`

Task S11-06 (stage 11, round 3): skeleton, statement D-09 of
`lean/prosa/s11_familie3_bauplan.md` (Section 8.2, Glied 3). The proof is `sorry` in the
skeleton; a later task proves it in this file (lower bound from D-01, part 3; upper bound from
(★) `S8.kpp_dim_bound_alg` and D-08).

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
  sorry

end Fam3
end YangBounds
