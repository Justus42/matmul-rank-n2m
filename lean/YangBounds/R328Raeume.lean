module

public import YangBounds.R328Defs
public import YangBounds.R328Fasern
public import YangBounds.Fam3K1
public import YangBounds.FamV0

@[expose] public section

/-!
# L-14, L-16, L-17, L-18: the spaces `Z`, `K^Ω`, `J³_0` and `D_N`

Task S12-10 (stage 12, round 3): skeleton, statements L-14, L-16, L-17 and L-18 of
`lean/prosa/s12_328_bauplan.md` (Section 6.3, steps (5.5), (5.7), (5.8), (5.9); Section 11.2),
for arbitrary `m`, `r`. Task S12-13 (stage 12, round 4): proofs of all four, following the plan
and the templates named there. L-16 uses L-15 (`KOn_Om_le_Kpp`, `R328Fasern.lean`), hence the
additional import.

* L-14 (`Z_le_KOn_Om`, (5.5)): `Z = Θ(J³_0) ⊆ K^Ω` (with `a_0 = 1`, the syzygy and
  `c_1 = c_2 = 0` on `Y`; `Fam.decomp_gen` part 3, `Fam.scaled_basics_gen`).
* L-16 (`KOn_Om_le_U_sup_Z`, (5.7)): if `K″ = K′ + Z`, then `K^Ω ⊆ U + Z` (with L-14 and L-15).
* L-17 (`J30_eq_delta`, (5.8)): `J³_0 = δ(D_N³)` under the dimension hypothesis
  `dim J³_0 + dim V_0 ≤ 3·dim D_N` (model: `Fam.KS'_fam`).
* L-18 (`f0N_eq_subP1`, (5.9)): `D_N = V_0 + a_1·V_0 + a_2·V_0` under (SN2), `V_0 ≠ 0` and
  `dim D_N ≤ dim V_0 + 2` (model: `Fam.V0_fam` via `YangN3Teil3.lemma_B`). The plan's second
  derivation uses a local letter `W` for a space of vectors; it is unrelated to the map `W` of
  Section 1 of the plan and does not occur in the Lean statement.
-/

namespace YangBounds
namespace R328

open S4BedingterAusschluss K327 Fam Fam3 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- **L-14** ((5.5)). Under (SC): `Θ(J³_0) ⊆ K^Ω`. -/
theorem Z_le_KOn_Om {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg) :
    (J30 alg).map (Theta alg) ≤ KOn (Om alg) := by
  obtain ⟨-, -, -, hrk, hc⟩ := scaled_basics_gen alg hs
  obtain ⟨-, -, hform, -⟩ := decomp_gen alg hs
  rintro _ ⟨j, hj, rfl⟩ t ht
  have hY : (coeffMat (alg.alpha t)).rank = 1 := by
    rcases hrk t with h | h
    · exact h
    · exact absurd (show t ∈ Om alg from Finset.mem_filter.mpr ⟨Finset.mem_univ _, h⟩) ht
  obtain ⟨h1, h2⟩ := (hc t).mp hY
  rw [hform j hj, Pi.add_apply, Pi.mul_apply, Pi.mul_apply, h1, h2, zero_mul, zero_mul,
    add_zero]

/-- **L-16** ((5.7)). Under (SC) and (FE), if `K″` is an `𝒜`-module and `K″ = K′ + Θ(J³_0)`,
then `K^Ω ⊆ U + Θ(J³_0)`. -/
theorem KOn_Om_le_U_sup_Z {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (hf : FiberProp alg) (hmod : IsAModule alg (Kpp alg))
    (hK : Kpp alg = Kprime alg ⊔ (J30 alg).map (Theta alg)) :
    KOn (Om alg) ≤ Usp alg ⊔ (J30 alg).map (Theta alg) := by
  intro w hw
  have hpp := KOn_Om_le_Kpp alg hs hf hmod hw
  rw [hK] at hpp
  obtain ⟨k, hk, ζ, hζ, rfl⟩ := Submodule.mem_sup.mp hpp
  have hζΩ := Z_le_KOn_Om alg hs hζ
  have hkΩ : k ∈ KOn (Om alg) := by
    have := sub_mem hw hζΩ
    rwa [add_sub_cancel_right] at this
  exact Submodule.mem_sup.mpr ⟨k, Submodule.mem_inf.mpr ⟨hk, hkΩ⟩, ζ, hζ, rfl⟩

/-- **L-17** ((5.8)). Under (SC), if `dim J³_0 + dim V_0 ≤ 3·dim D_N`, then `J³_0 = δ(D_N³)`. -/
theorem J30_eq_delta {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (hd : finrank K (J30 alg) + finrank K (V0 alg) ≤ 3 * finrank K (f0N alg)) :
    J30 alg = (cube (f0N alg)).map (delta alg) := by
  have hle : (cube (f0N alg)).map (delta alg) ≤ J30 alg := by
    rintro _ ⟨h, hh, rfl⟩
    obtain ⟨hsyz, -, -, hcube⟩ := delta_props alg h
    refine (mem_J30 alg).mpr ⟨mem_cube.mp (hcube hh), ?_⟩
    rw [← syzMap_apply]
    exact hsyz
  have hrk := LinearMap.finrank_range_add_finrank_ker ((delta alg).domRestrict (cube (f0N alg)))
  rw [LinearMap.range_domRestrict] at hrk
  have hcube := famV0_finrank_cube_ge (f0N alg)
  have hker := famV0_finrank_ker_le alg
  exact (Submodule.eq_of_le_of_finrank_le hle (by omega)).symm

/-- **L-18** ((5.9)). Under (SC) and (SN2), if `V_0 ≠ 0` and `dim D_N ≤ dim V_0 + 2`, then
`D_N = V_0 + a_1·V_0 + a_2·V_0`. -/
theorem f0N_eq_subP1 {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hV : V0 alg ≠ ⊥)
    (hd : finrank K (f0N alg) ≤ finrank K (V0 alg) + 2) :
    f0N alg = subP1 alg (V0 alg) := by
  obtain ⟨h1, -, -, -, -⟩ := scaled_basics_gen alg hs
  obtain ⟨-, -, -, -, hS, hfin, -⟩ := spaces_gen alg hs
  set S := (YangN3Teil3.Ssub alg).map (YangN3Teil3.emb (K := K) (m := m)) with hSdef
  have hSV : finrank K S = finrank K (V0 alg) := by
    rw [← hS, hfin]
    exact (LinearEquiv.finrank_eq
      (Submodule.equivMapOfInjective _ YangN3Teil3.emb_injective _)).symm
  have hSne : S ≠ ⊥ := by
    intro h
    rw [h, finrank_bot] at hSV
    exact hV (Submodule.finrank_eq_zero.mp hSV.symm)
  have hB := YangN3Teil3.lemma_B alg h1 h2 S hSne
  have hmapS : ∀ i, S.map (YangN3Teil3.f alg i) =
      (YangN3Teil3.Ssub alg).map (YangN3Teil3.φ alg i) := by
    intro i
    rw [hSdef, ← Submodule.map_comp]
    rfl
  rw [hmapS, hmapS, hmapS, famV0_map_phi alg hs 1, famV0_map_phi alg hs 2, hS] at hB
  change finrank K S + 2 ≤ finrank K (subP1 alg (V0 alg)) at hB
  exact (Submodule.eq_of_le_of_finrank_le (famV0_subP1_le alg) (by omega)).symm

end R328
end YangBounds
