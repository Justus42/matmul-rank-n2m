module

public import YangBounds.Fam3K1
public import YangBounds.Fam3K2
public import YangBounds.Fam3K3

@[expose] public section

/-!
# D-04: Satz (K) for arbitrary `m`, `r`

Task S11-04 (stage 11, round 2, gate item 3). Plan: `lean/prosa/s11_familie3_bauplan.md`,
Section 4.5 and Section 6.2 (wording, identical to the statement in `PROTOKOLL.md`, stage 11):
for every field `K`, all `m`, `r` and every algorithm of length `r` for `⟨3,2,m⟩` with (SC) and
(FE): if `dim K″ = dim K′ + dim J³_0`, then `dim V_0 + 12m ≤ 4·dim K″`.

Composition of D-01 (`Fam3.k1`, part (iii)), D-02 (`Fam3.k2`), D-03 (`Fam3.k3`) and
`K327.decomp_finrank_Kprime` (`dim K′ + 3m = r`), steps (K.1) to (K.4) of the plan.
No `sorry`, no new axioms, no `native_decide`.
-/

namespace YangBounds
namespace Fam3

open S4BedingterAusschluss K327 Fam Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- **D-04, Satz (K).** For every field `K`, all `m`, `r` and every algorithm of length `r` for
`⟨3,2,m⟩` with (SC) and (FE): if `dim K″ = dim K′ + dim J³_0`, then
`dim V_0 + 12m ≤ 4·dim K″`. -/
theorem satzK {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (hf : FiberProp alg)
    (hK : finrank K (Kpp alg) = finrank K (Kprime alg) + finrank K (J30 alg)) :
    finrank K (V0 alg) + 12 * m ≤ 4 * finrank K (Kpp alg) := by
  -- (K.1)
  have hmod : IsAModule alg (Kpp alg) := (k1 alg hs).2.2.2 hK
  -- (K.2)
  have h2 := k2 alg hs hf hmod
  -- (K.3)
  have h3 := k3 alg hs
  -- (K.4)
  have hr := decomp_finrank_Kprime alg
  omega

end Fam3
end YangBounds
