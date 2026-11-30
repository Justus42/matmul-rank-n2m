module

public import YangBounds.FamBasics
public import YangBounds.FamBrent
public import YangBounds.FamDefs

@[expose] public section

/-!
# D-01: statement (K1) for arbitrary `m`, `r`

Task S11-04 (stage 11, round 2, gate item 3). Plan: `lean/prosa/s11_familie3_bauplan.md`,
Section 4.2 (Glied 4) and Section 6.2 (wording).

For a scaled algorithm of length `r` for `⟨3,2,m⟩` (arbitrary `m`, `r`):
(i) `a_l·Θ(j) ∈ K″` for every `j ∈ J³_0` and `l = 0, 1, 2`, from the identity
`a_l·Θ(j) = Σ_i (a_l·b_i − a_i·b_l)·j_i` (steps (4.1), (4.2));
(ii) `K′ ∩ Θ(J³_0) = 0` and `dim K′ + dim J³_0 ≤ dim K″` (steps (4.3), (4.4));
(iii) if `dim K″ = dim K′ + dim J³_0`, then `K″` is an `𝒜`-module (step (4.5)).

Inputs: `Fam.decomp_gen` (parts 4, 5, 7), `K327.decomp_Kprime_le_Kpp`,
`K327.decomp_mul_mem_Kpp`, `Fam.basics_aVec_zero`. No `sorry`, no new axioms,
no `native_decide`.
-/

namespace YangBounds
namespace Fam3

open S4BedingterAusschluss K327 Fam Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- Step (4.1): under (SC), for `j ∈ J³_0`,
`a_l·Θ(j) = Σ_i (a_l·b_i − a_i·b_l)·j_i`. -/
theorem k1_theta_identity {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    {j : Fin 3 → Fin r → K} (hj : j ∈ J30 alg) (l : Fin 3) :
    aVec alg l * Theta alg j =
      ∑ i : Fin 3, (aVec alg l * bVec alg i - aVec alg i * bVec alg l) * j i := by
  obtain ⟨-, hsyz⟩ := (mem_J30 alg).mp hj
  have ha0 : aVec alg 0 = 1 := basics_aVec_zero alg hs
  rw [Theta_apply]
  simp only [Fin.sum_univ_three]
  rw [ha0]
  linear_combination bVec alg l * hsyz

/-- **D-01, (K1)** (Glied 4). For a scaled algorithm of length `r` for `⟨3,2,m⟩`:
`a_l·Θ(j) ∈ K″` for `j ∈ J³_0` and `l = 0, 1, 2`; `K′` and `Θ(J³_0)` are disjoint;
`dim K′ + dim J³_0 ≤ dim K″`; and if equality holds, `K″` is an `𝒜`-module. -/
theorem k1 {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg) :
    (∀ j ∈ J30 alg, ∀ l : Fin 3, aVec alg l * Theta alg j ∈ Kpp alg) ∧
      Disjoint (Kprime alg) ((J30 alg).map (Theta alg)) ∧
      finrank K (Kprime alg) + finrank K (J30 alg) ≤ finrank K (Kpp alg) ∧
      (finrank K (Kpp alg) = finrank K (Kprime alg) + finrank K (J30 alg) →
        IsAModule alg (Kpp alg)) := by
  obtain ⟨-, -, -, hinj, hdisj, -, hω⟩ := decomp_gen alg hs
  have ha0 : aVec alg 0 = 1 := basics_aVec_zero alg hs
  -- (i), steps (4.1) and (4.2)
  have hi : ∀ j ∈ J30 alg, ∀ l : Fin 3, aVec alg l * Theta alg j ∈ Kpp alg := by
    intro j hj l
    have hjJ := ((mem_J30 alg).mp hj).1
    rw [k1_theta_identity alg hs hj l]
    exact Submodule.sum_mem _ fun i _ => hω l i (j i) (hjJ i)
  -- (ii), steps (4.3) and (4.4)
  have hdisj' : Disjoint (Kprime alg) ((J30 alg).map (Theta alg)) := hdisj.symm
  have hinj' : Function.Injective ((Theta alg).domRestrict (J30 alg)) :=
    fun x y h => Subtype.ext (hinj x.2 y.2 h)
  have hfinT : finrank K ((J30 alg).map (Theta alg)) = finrank K (J30 alg) := by
    rw [← LinearMap.range_domRestrict]
    exact LinearMap.finrank_range_of_inj hinj'
  have hThle : (J30 alg).map (Theta alg) ≤ Kpp alg := by
    rintro _ ⟨j, hj, rfl⟩
    have h := hi j hj 0
    rwa [ha0, one_mul] at h
  have hle : Kprime alg ⊔ (J30 alg).map (Theta alg) ≤ Kpp alg :=
    sup_le (decomp_Kprime_le_Kpp alg) hThle
  have hsupdim : finrank K ↥(Kprime alg ⊔ (J30 alg).map (Theta alg)) =
      finrank K (Kprime alg) + finrank K (J30 alg) := by
    have h := Submodule.finrank_sup_add_finrank_inf_eq (Kprime alg) ((J30 alg).map (Theta alg))
    rw [hdisj'.eq_bot, finrank_bot, hfinT] at h
    omega
  have hdim : finrank K (Kprime alg) + finrank K (J30 alg) ≤ finrank K (Kpp alg) := by
    rw [← hsupdim]
    exact Submodule.finrank_mono hle
  refine ⟨hi, hdisj', hdim, ?_⟩
  -- (iii), step (4.5)
  intro hEq
  have heq : Kpp alg = Kprime alg ⊔ (J30 alg).map (Theta alg) :=
    (Submodule.eq_of_le_of_finrank_eq hle (by rw [hsupdim, hEq])).symm
  intro x hx
  rw [heq] at hx
  obtain ⟨y, hy, z, hz, rfl⟩ := Submodule.mem_sup.1 hx
  obtain ⟨j, hj, rfl⟩ := Submodule.mem_map.1 hz
  refine ⟨?_, ?_⟩
  · rw [mul_add]
    exact (Kpp alg).add_mem (decomp_mul_mem_Kpp alg hs 1 hy) (hi j hj 1)
  · rw [mul_add]
    exact (Kpp alg).add_mem (decomp_mul_mem_Kpp alg hs 2 hy) (hi j hj 2)

end Fam3
end YangBounds
