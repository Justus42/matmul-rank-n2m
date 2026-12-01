module

public import YangBounds.R328E0
public import YangBounds.R328E1
public import YangBounds.R328Haupt

@[expose] public section

/-!
# L-28: the core for `⟨3,2,8⟩`, length 39 (6a)

Task S12-10 (stage 12, round 3): skeleton, composition L-28 of `lean/prosa/s12_328_bauplan.md`
(Section 7.1 (6a), Section 12 item 1). **Composed** here from the stage-11 theorems with `k = 1`
(`Fam3.spaces_fam3`, `Fam3.kpp_fam3`, `Fam3.k1`, `Fam3.k2`, `Fam3.k3`), the side cases L-06
(`nebenfall_V0`), L-08 (`nebenfall_Y29`) and the main case L-27 (`haupt`). No `sorry` of its own.
-/

namespace YangBounds
namespace R328

open S4BedingterAusschluss K327 Fam Fam3 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- **L-28** ((6a)). Over no field is there an algorithm of length 39 for `⟨3,2,8⟩` with (SC),
(SN2), (FE) and (FB). -/
theorem kern_328 (alg : BilinearAlgorithm K 3 2 8 39) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) (hb : B0Sep alg) : False := by
  -- (1c): `dim K′ = 15` and the two residual cases (stage 11, `k = 1`)
  obtain ⟨hKp, hcases⟩ := spaces_fam3 1 le_rfl alg hs h2
  have hKp' : finrank K (Kprime alg) = 15 := hKp
  -- (1e): `K″` is an `𝒜`-module, (K2) and (K3)
  have hkpp : finrank K (Kpp alg) = finrank K (Kprime alg) + finrank K (J30 alg) :=
    kpp_fam3 1 le_rfl alg hs h2
  have hmod := (k1 alg hs).2.2.2 hkpp
  have hk2 : 2 * 39 ≤ 2 * finrank K (Kpp alg) + (Yset alg).card := k2 alg hs hf hmod
  have hk3 : finrank K (V0 alg) + 2 * (Yset alg).card ≤ 4 * finrank K (Kprime alg) := k3 alg hs
  rcases hcases with ⟨-, hV, hJ⟩ | ⟨-, hV, hJ⟩
  · -- case 1: `dim V_0 = 2`, `dim K″ = 25`, so `|Y| ∈ {28, 29}`
    have hV' : finrank K (V0 alg) + 1 = 3 := hV
    have hJ' : finrank K (J30 alg) = 10 := hJ
    rcases (by omega : (Yset alg).card = 28 ∨ (Yset alg).card = 29) with hY | hY
    · exact haupt alg hs h2 hf hb hY
    · exact nebenfall_Y29 alg hs h2 hf hY
  · -- case 2: `dim K″ = 24`, so `|Y| ≥ 30` and `dim V_0 = 0`
    have hJ' : finrank K (J30 alg) = 9 := hJ
    exact nebenfall_V0 alg hs h2 hf (by omega)

end R328
end YangBounds
