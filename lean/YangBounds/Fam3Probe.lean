module

public import YangBounds.Fam3SatzK
public import YangBounds.FamGM

@[expose] public section

/-!
# D-14: the probe, a second proof of the statement of `Fam.kern_fam` from Satz (K)

Task S11-07 (stage 11, round 3). Plan: `lean/prosa/s11_familie3_bauplan.md`, Section 12 and
Section 8.2 (row D-14). The statement has the same wording as `Fam.kern_fam`
(`FamKern.lean`, family `⟨3,2,5k+2⟩`) under its own name.

The proof uses only
* `Fam3.satzK` (D-04, Satz (K)),
* `Fam.kpp_fam` (F-14, `dim K″ = 15k + 6`, `FamGM.lean`),
* `Fam.spaces_fam` (`dim K′ = 9k + 4`, `dim V_0 + 2 = 3k`, `dim J³_0 = 6k + 2`,
  `FamRestfall.lean`),

and `omega`. It does not use `Fam.kern_fam`, `Fam.satzG_G0_G3_fam`, `Fam.G4'_fam` or
`Fam.local_fam` (the way through Satz G, (G4′) and (G21′) of stage 8); this file imports none of
`FamKern`, `FamSatzG`, `FamG4`, `FamLocal`. No `sorry`, no new axioms, no `native_decide`.
-/

namespace YangBounds
namespace Fam3

open S4BedingterAusschluss K327 Fam Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- **D-14** (probe). Same statement as `Fam.kern_fam`: over no field is there, for `k ≥ 1`, an
algorithm of length `24k + 10` for `⟨3,2,5k+2⟩` with (SC), (SN2), (FE). Proved from Satz (K). -/
theorem kern_fam_via_K (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) : False := by
  -- Step 1: the dimensions for the family.
  have hKpp := kpp_fam k hk alg hs h2
  obtain ⟨hKp, -, -, hV0, hJ, -⟩ := spaces_fam k hk alg hs h2
  -- Step 2: `dim K″ = dim K′ + dim J³_0` (`15k + 6 = (9k + 4) + (6k + 2)`).
  have hK : finrank K (Kpp alg) = finrank K (Kprime alg) + finrank K (J30 alg) := by
    omega
  -- Step 3: Satz (K) gives `dim V_0 + 12(5k + 2) ≤ 4(15k + 6)`, so `dim V_0 = 0`,
  -- against `dim V_0 + 2 = 3k` with `k ≥ 1`.
  have h := satzK alg hs hf hK
  omega

end Fam3
end YangBounds
