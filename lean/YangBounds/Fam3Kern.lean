module

public import YangBounds.Fam3SatzK
public import YangBounds.Fam3Spaces
public import YangBounds.Fam3Kpp
public import YangBounds.S8KppAnwendung

@[expose] public section

/-!
# D-10: the core for the family `⟨3,2,5k+3⟩`

Task S11-06 (stage 11, round 3): skeleton, composition D-10 of
`lean/prosa/s11_familie3_bauplan.md` (Section 8.2, Glied 7 (7a); Section 9, item 1). D-10 is
**composed** here from D-04 (`Fam3.satzK`), D-08, D-09 and `S8.kpp_dim_bound_alg`; it has no
`sorry` of its own.

Case 1: `dim K″ ≤ 15k + 10` by (★), `dim V_0 = 3k − 1`, and (K) gives `63k + 35 ≤ 60k + 40`.
Case 2: `dim K″ ≤ 15k + 9` by (★), `dim V_0 ≥ 3k − 3`, and (K) gives `63k + 33 ≤ 60k + 36`.
Both contradict `k ≥ 2`.
-/

namespace YangBounds
namespace Fam3

open S4BedingterAusschluss K327 Fam Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- **D-10** (Glied 7 (7a), the core). Over no field is there, for `k ≥ 2`, an algorithm of
length `24k + 15` for `⟨3,2,5k+3⟩` with (SC), (SN2), (FE). -/
theorem kern_fam3 (k : ℕ) (hk : 2 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 3) (24 * k + 15)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) : False := by
  have hk1 : 1 ≤ k := by omega
  obtain ⟨hKp, hcases⟩ := spaces_fam3 k hk1 alg hs h2
  have hstar := S8.kpp_dim_bound_alg alg hs
  have hK := satzK alg hs hf (kpp_fam3 k hk1 alg hs h2)
  rcases hcases with ⟨hN, hV, -⟩ | ⟨hN, hV, -⟩
  · omega
  · rcases hV with hV | hV <;> omega

end Fam3
end YangBounds
