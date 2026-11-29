module

public import YangBounds.FamSatzG
public import YangBounds.FamV0
public import YangBounds.FamDelta

@[expose] public section

/-!
# F-17: (G4′) for the family

Task S8-07 (stage 8, round 3): skeleton, statement F-17 of `lean/prosa/s8_familie_bauplan.md`
(Section 3.3, Glied 8). Task S8-10 (stage 8, round 4): proof.

Proof (plan, Glied 8): suppose every `v ∈ V_0` vanishes at `z`. Then so does every element of
`f_0(N) = V_0 + a_1·V_0 + a_2·V_0` (F-11). The unit vector `e_z` lies in `K^Ω = Θ(J³_0)` (F-16,
(G3)), and `J³_0 = δ(f_0(N)³)` (F-12), so `e_z = Θ(δ(h))` with `h ∈ f_0(N)³`. By F-07,
`Θ(δ(h)) = −(c_1·h_0 + c_2·h_1 + ω_12·h_2)`, which vanishes at `z`; but `e_z(z) = 1`.
-/

namespace YangBounds
namespace Fam

open S4BedingterAusschluss K327 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- Helper for F-17: if every `v ∈ V_0` vanishes at `z`, then so does every element of a
subspace contained in `V_0 + a_1·V_0 + a_2·V_0`. -/
theorem G4fam_vanish_of_le_subP1 {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (z : Fin r)
    {X : Submodule K (Fin r → K)} (hX : X ≤ subP1 alg (V0 alg))
    (hV : ∀ v ∈ V0 alg, v z = 0) : ∀ g ∈ X, g z = 0 := by
  let P : Submodule K (Fin r → K) :=
    { carrier := {g | g z = 0}
      add_mem' := fun {a b} ha hb => by
        simp only [Set.mem_setOf_eq] at ha hb ⊢
        simp [ha, hb]
      zero_mem' := by simp
      smul_mem' := fun c a ha => by
        simp only [Set.mem_setOf_eq] at ha ⊢
        simp [ha] }
  have hmem : ∀ g, g ∈ P ↔ g z = 0 := fun g => Iff.rfl
  have hV0 : V0 alg ≤ P := fun v hv => (hmem v).2 (hV v hv)
  have hmul : ∀ i : Fin 3, (V0 alg).map (LinearMap.mulLeft K (aVec alg i)) ≤ P := by
    intro i
    rw [Submodule.map_le_iff_le_comap]
    intro v hv
    rw [Submodule.mem_comap, hmem, LinearMap.mulLeft_apply, Pi.mul_apply, hV v hv, mul_zero]
  have hP : subP1 alg (V0 alg) ≤ P := sup_le (sup_le hV0 (hmul 1)) (hmul 2)
  intro g hg
  exact (hmem g).1 (hP (hX hg))

/-- **F-17** (Glied 8, (G4′)). For every `z ∈ Ω` there is `v ∈ V_0` with `v(z) ≠ 0`. -/
theorem G4'_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) :
    ∀ z ∈ Om alg, ∃ v ∈ V0 alg, v z ≠ 0 := by
  intro z hz
  by_contra hcon
  push_neg at hcon
  obtain ⟨-, -, -, -, -, -, -, -, -, hG3⟩ := satzG_G0_G3_fam k hk alg hs h2 hf
  obtain ⟨hf0N, -⟩ := V0_fam k hk alg hs h2
  have hKS := KS'_fam k hk alg hs h2
  -- every element of `f_0(N)` vanishes at `z`
  have hf0Nz : ∀ g ∈ f0N alg, g z = 0 :=
    G4fam_vanish_of_le_subP1 alg z (le_of_eq hf0N) hcon
  -- the unit vector `e_z` lies in `K^Ω = Θ(J³_0) = Θ(δ(f_0(N)³))`
  have hez : (Pi.single z (1 : K) : Fin (24 * k + 10) → K) ∈ KOn (Om alg) := by
    rw [mem_KOn]
    intro t ht
    have htz : t ≠ z := by
      rintro rfl
      exact ht hz
    simp [htz]
  rw [← hG3, Submodule.mem_map] at hez
  obtain ⟨j, hj, hjz⟩ := hez
  rw [hKS, Submodule.mem_map] at hj
  obtain ⟨h, hh, rfl⟩ := hj
  rw [mem_cube] at hh
  have hhz : ∀ i, h i z = 0 := fun i => hf0Nz (h i) (hh i)
  have hval := congrFun ((delta_props alg h).2.1.symm.trans hjz) z
  simp [hhz] at hval

end Fam
end YangBounds
