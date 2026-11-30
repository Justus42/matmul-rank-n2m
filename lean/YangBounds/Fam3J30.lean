module

public import YangBounds.FamBasics
public import YangBounds.FamBrent

@[expose] public section

/-!
# D-07: `dim J³_0 + rk L = 2m` for arbitrary `m`, `r`

Task S11-06 (stage 11, round 3): skeleton, statement D-07 of
`lean/prosa/s11_familie3_bauplan.md` (Section 8.2, Glied 3, step (3.1)).
Task S11-11 (stage 11, round 4): proof.

Proof (plan, step (3.1)): the map `σ = syzMap`, `(j_0, j_1, j_2) ↦ j_0 + a_1·j_1 + a_2·j_2`,
restricted to `J³ = cube J` has kernel `J³_0` and image `JP_1`; `dim J³ = 3m`. The image of
`JP_1` in `K^r ⧸ J` is the range of `L`, so `dim JP_1 = m + rk L`. Building blocks:
`YangN3Teil3.finrank_map_add_finrank_inf_ker`, `YangN3Teil3.finrank_map_mkQ_add`,
`Fam.basics_J_eq`, `Fam.basics_phi_eq'`, `S8.finrank_Jspace`. Auxiliary lemmas carry the
prefix `j30_`.
-/

namespace YangBounds
namespace Fam3

open S4BedingterAusschluss K327 Fam Module

universe u

variable {K : Type u} [Field K]

/-- `dim M³ = 3·dim M` for a subspace `M ⊆ K^r`. -/
theorem j30_finrank_cube {r : ℕ} (M : Submodule K (Fin r → K)) :
    finrank K (cube M) = 3 * finrank K M := by
  let e : cube M ≃ₗ[K] (Fin 3 → M) :=
    { toFun := fun x i => ⟨x.1 i, mem_cube.mp x.2 i⟩
      invFun := fun y => ⟨fun i => (y i).1, mem_cube.mpr fun i => (y i).2⟩
      map_add' := fun x y => by ext; rfl
      map_smul' := fun c x => by ext; rfl
      left_inv := fun x => rfl
      right_inv := fun y => rfl }
  rw [e.finrank_eq, Module.finrank_pi_fintype, Finset.sum_const, Finset.card_univ,
    Fintype.card_fin, smul_eq_mul]

/-- Under (SC): the image of `J³` under `σ`, taken modulo `J`, is the range of `L`. -/
theorem j30_range_L {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg) :
    LinearMap.range (YangN3Teil3.L alg) =
      ((cube (Jspace alg)).map (syzMap alg)).map (YangN3Teil3.J alg).mkQ := by
  have hJ := basics_J_eq alg hs
  apply le_antisymm
  · rintro _ ⟨⟨y₁, y₂⟩, rfl⟩
    refine ⟨syzMap alg ![0, YangN3Teil3.φ alg 0 y₁, YangN3Teil3.φ alg 0 y₂],
      ⟨_, mem_cube.mpr fun i => ?_, rfl⟩, ?_⟩
    · fin_cases i
      · exact (Jspace alg).zero_mem
      · exact basics_phi_zero_mem alg hs y₁
      · exact basics_phi_zero_mem alg hs y₂
    · rw [syzMap_apply]
      simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
        Matrix.head_cons, Matrix.tail_cons, zero_add]
      rw [← basics_phi_eq' alg hs 1 y₁, ← basics_phi_eq' alg hs 2 y₂, map_add]
      rfl
  · rintro _ ⟨x, ⟨j, hj, rfl⟩, rfl⟩
    have hj' : ∀ i, j i ∈ LinearMap.range (YangN3Teil3.φ alg 0) := fun i => by
      change j i ∈ YangN3Teil3.J alg
      rw [hJ]
      exact mem_cube.mp hj i
    choose y hy using hj'
    refine ⟨(y 1, y 2), ?_⟩
    have h0 : (YangN3Teil3.J alg).mkQ (j 0) = 0 := by
      rw [Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero, ← hy 0]
      exact LinearMap.mem_range_self _ _
    rw [syzMap_apply, map_add, map_add, h0, zero_add, ← hy 1, ← hy 2,
      ← basics_phi_eq' alg hs 1, ← basics_phi_eq' alg hs 2]
    rfl

/-- **D-07** (Glied 3, step (3.1)). For every scaled algorithm of length `r` for `⟨3,2,m⟩`:
`dim J³_0 + rk L = 2m`. -/
theorem finrank_J30_add_rank_L {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (hs : Scaled alg) :
    finrank K (J30 alg) + finrank K (LinearMap.range (YangN3Teil3.L alg)) = 2 * m := by
  have hJ := basics_J_eq alg hs
  have hJm : finrank K (Jspace alg) = m := S8.finrank_Jspace alg
  have hC : finrank K (cube (Jspace alg)) = 3 * m := by
    rw [j30_finrank_cube, hJm]
  have hJ30 : J30 alg = cube (Jspace alg) ⊓ LinearMap.ker (syzMap alg) := rfl
  -- rank–nullity for `σ` on `J³`
  have h1 := YangN3Teil3.finrank_map_add_finrank_inf_ker (syzMap alg) (cube (Jspace alg))
  -- `J ⊆ σ(J³)`
  have hle : YangN3Teil3.J alg ≤ (cube (Jspace alg)).map (syzMap alg) := by
    rw [hJ]
    intro x hx
    refine ⟨![x, 0, 0], mem_cube.mpr fun i => ?_, ?_⟩
    · fin_cases i
      · exact hx
      · exact (Jspace alg).zero_mem
      · exact (Jspace alg).zero_mem
    · rw [syzMap_apply]
      simp
  have h2 := YangN3Teil3.finrank_map_mkQ_add _ _ hle
  have hJm' : finrank K (YangN3Teil3.J alg) = m := by rw [hJ, hJm]
  rw [hJ30, j30_range_L alg hs]
  omega

end Fam3
end YangBounds
