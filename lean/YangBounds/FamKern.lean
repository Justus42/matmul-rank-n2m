module

public import YangBounds.FamSatzG
public import YangBounds.FamG4
public import YangBounds.FamLocal

@[expose] public section

/-!
# F-20: the core for the family

Task S8-07 (stage 8, round 3): skeleton, composition F-20 of
`lean/prosa/s8_familie_bauplan.md` (Section 3.3 and 3.5, Glied 11). F-20 is **composed** here
from F-16, F-17 and F-19; it has no `sorry` of its own. Compared with `K327.kern` the
quantifiers are swapped: first `z ∈ Ω`, then `v ∈ V_0`.
-/

namespace YangBounds
namespace Fam

open S4BedingterAusschluss K327 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- **F-20** (Glied 11, the core). Over no field is there, for `k ≥ 1`, an algorithm of length
`24k + 10` for `⟨3,2,5k+2⟩` with (SC), (SN2), (FE). -/
theorem kern_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) : False := by
  obtain ⟨-, -, -, -, -, hO, -⟩ := satzG_G0_G3_fam k hk alg hs h2 hf
  obtain ⟨z, hz⟩ : (Om alg).Nonempty := by
    rw [← Finset.card_pos, hO]
    omega
  obtain ⟨v, hv, hvz⟩ := G4'_fam k hk alg hs h2 hf z hz
  exact hvz (local_fam k hk alg hs h2 hf v hv z hz)

end Fam
end YangBounds
