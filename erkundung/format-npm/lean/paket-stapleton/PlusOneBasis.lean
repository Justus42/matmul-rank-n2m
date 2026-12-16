module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.PlusOneFrame
public import YangBounds.N4Basis

@[expose] public section

/-!
# Stapleton plus one, stage E1: star maps and basis invariance with `p = a + 1` inner rows

Exploration package `erkundung/format-npm/lean/paket-stapleton/`, outside the project stages,
not checked, no status. Prose source: `erkundung/format-npm/chatgpt-stapleton-plus-eins.md`
(S1), §3: `F_x : U → P/B`, `ρ = max_x rk F_x`, the completion of `x₀` to a basis
`x₀, x₁, …, x_d` with `x₁` of maximal rank, `D_R = ⋂ ker F_i`, `h = rk H`.

Taken over unchanged by import from `erkundung/n2n/lean/paket-n4/N4Basis.lean` (they are
abstract in `U` and `Q`): `range_sumMap_mixF_eq`, `finrank_range_skewExt_mixF_eq`,
`iInf_ker_mixF_eq`, `range_rkComb_mixF`, `tailMat`, `linearIndependent_cons_iff`,
`exists_completion`, and `YangN4Lemma13.mixF`.

Copied from the sections `Star` and `StarFamily` of `N4Basis.lean`, with `Fin 2` replaced by
`Fin (a + 1)` and `Y = K^m` by `U = Y^a` (no other change of the proofs): `starMap`,
`starMap_eq_sum`, `starMap_single_succ`, `finrank_starMap`, `isGreatest_starRank_iff`,
`starFamily_eq_mixF`, `range_sumMap_starFamily`, `finrank_skewExt_starFamily`,
`iInf_ker_starFamily`; `commonKer` is defined here as `⋂_i ker F_i`.

Results (basis invariance): for every completion `w` of `x₀ = e₀` to a basis, the image of
`L` (hence `l`), the rank `h` of `H` and the common kernel `D_R` of the star maps of `w` are those
of the standard basis; `ρ = max_x rk F_x` is the maximum of `rkComb (Fq alg)`; and every
`x ∉ K x₀` (in particular one of maximal rank) is the first vector of a completion.
-/

namespace YangBounds
namespace PlusOne

open Module YangN4Haupt
open YangN4Lemma13 (mixF)

universe u

section Star

variable {K : Type u} [Field K] {d a m r : ℕ} (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)

/-- **The star map** `F_x : U → Q`, `F_x(η) = [A_x B_η]` (S1 §3; copy of `N4.starMap`). -/
noncomputable def starMap (x : Fin (d + 1) → K) :
    (Fin a → Fin m → K) →ₗ[K] (Fin r → K) ⧸ J alg :=
  ∑ i, x i • (π alg ∘ₗ φ alg i)

theorem starMap_eq_sum (x : Fin (d + 1) → K) :
    starMap alg x = ∑ i : Fin d, x i.succ • Fq alg i := by
  rw [starMap, Fin.sum_univ_succ]
  have h0 : π alg ∘ₗ φ alg 0 = 0 := LinearMap.ext fun y => π_φ0 alg y
  rw [h0, smul_zero, zero_add]
  rfl

/-- `F_x(η) = [A_x B_η]` with `A_x = avec (x e₀ᵀ) = ∑ x_i A_{e_i}`. -/
theorem starMap_apply (x : Fin (d + 1) → K) (y : Fin a → Fin m → K) :
    starMap alg x y = π alg (∑ i, x i • φ alg i y) := by
  rw [map_sum]
  simp only [starMap, LinearMap.sum_apply, LinearMap.smul_apply, LinearMap.comp_apply, map_smul]

theorem starMap_single_succ (i : Fin d) : starMap alg (Pi.single i.succ 1) = Fq alg i := by
  classical
  rw [starMap_eq_sum, Finset.sum_eq_single i]
  · simp
  · intro j _ hj
    simp [hj]
  · simp

/-- `D_R = ⋂_i ker F_i` (S1 §3). -/
def commonKer : Submodule K (Fin a → Fin m → K) := ⨅ i, LinearMap.ker (Fq alg i)

/-- `D_R = ⋂_x ker F_x`: the common kernel does not depend on a basis. -/
theorem commonKer_eq_iInf_starMap : commonKer alg = ⨅ x, LinearMap.ker (starMap alg x) := by
  refine le_antisymm ?_ ?_
  · intro y hy
    simp only [commonKer, Submodule.mem_iInf, LinearMap.mem_ker] at hy ⊢
    intro x
    rw [starMap_eq_sum]
    simp only [LinearMap.sum_apply, LinearMap.smul_apply]
    exact Finset.sum_eq_zero fun i _ => by rw [hy i, smul_zero]
  · intro y hy
    simp only [Submodule.mem_iInf, LinearMap.mem_ker] at hy
    simp only [commonKer, Submodule.mem_iInf, LinearMap.mem_ker]
    intro i
    rw [← starMap_single_succ]
    exact hy _

/-- `rk F_x = rkComb (Fq alg) (x_1, …, x_d)` (copy of `N4.finrank_starMap`). -/
theorem finrank_starMap (x : Fin (d + 1) → K) :
    finrank K (LinearMap.range (starMap alg x)) = rkComb (Fq alg) (Fin.tail x) := by
  rw [starMap_eq_sum, rkComb]
  rfl

/-- `ρ = max_x rk F_x` is the maximum of `rkComb (Fq alg)` (copy of
`N4.isGreatest_starRank_iff`). -/
theorem isGreatest_starRank_iff (ρ : ℕ) :
    IsGreatest (Set.range fun x => finrank K (LinearMap.range (starMap alg x))) ρ ↔
      IsGreatest (Set.range (rkComb (Fq alg))) ρ := by
  have h : (Set.range fun x => finrank K (LinearMap.range (starMap alg x))) =
      Set.range (rkComb (Fq alg)) := by
    ext n
    constructor
    · rintro ⟨x, rfl⟩
      exact ⟨Fin.tail x, (finrank_starMap alg x).symm⟩
    · rintro ⟨γ, rfl⟩
      refine ⟨Fin.cons 0 γ, ?_⟩
      show finrank K (LinearMap.range (starMap alg (Fin.cons 0 γ))) = _
      rw [finrank_starMap, Fin.tail_cons]
  rw [h]

end Star

section StarFamily

variable {K : Type u} [Field K] {d a m r : ℕ} (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)

/-- The star maps `F_{w_1}, …, F_{w_d}` of a completion are `ξ F` with `ξ = tailMat w`
(copy of `N4.starFamily_eq_mixF`). -/
theorem starFamily_eq_mixF (w : Fin d → Fin (d + 1) → K) :
    (fun j => starMap alg (w j)) = mixF (N4.tailMat w) (Fq alg) := by
  funext j
  rw [starMap_eq_sum]
  rfl

variable {w : Fin d → Fin (d + 1) → K}

/-- **`im L` (hence `l`) does not depend on the completion.** -/
theorem range_sumMap_starFamily
    (hw : LinearIndependent K (Fin.cons (Pi.single 0 1) w : Fin (d + 1) → Fin (d + 1) → K)) :
    LinearMap.range (sumMap fun j => starMap alg (w j)) = LinearMap.range (Lq alg) := by
  rw [starFamily_eq_mixF]
  exact N4.range_sumMap_mixF_eq ((N4.linearIndependent_cons_iff w).mp hw) _

/-- **`h = rk H` does not depend on the completion.** -/
theorem finrank_skewExt_starFamily
    (hw : LinearIndependent K (Fin.cons (Pi.single 0 1) w : Fin (d + 1) → Fin (d + 1) → K)) :
    finrank K (LinearMap.range (skewExt (sumMap fun j => starMap alg (w j)))) =
      finrank K (LinearMap.range (Hq alg)) := by
  rw [starFamily_eq_mixF]
  exact N4.finrank_range_skewExt_mixF_eq ((N4.linearIndependent_cons_iff w).mp hw) _

/-- **`D_R` does not depend on the completion.** -/
theorem iInf_ker_starFamily
    (hw : LinearIndependent K (Fin.cons (Pi.single 0 1) w : Fin (d + 1) → Fin (d + 1) → K)) :
    (⨅ j, LinearMap.ker (starMap alg (w j))) = commonKer alg := by
  have h := N4.iInf_ker_mixF_eq ((N4.linearIndependent_cons_iff w).mp hw) (Fq alg)
  rw [← starFamily_eq_mixF] at h
  exact h

/-- **`ρ` does not depend on the completion**: the ranks of the combinations of the star maps
of `w` are those of the standard basis. -/
theorem range_rkComb_starFamily
    (hw : LinearIndependent K (Fin.cons (Pi.single 0 1) w : Fin (d + 1) → Fin (d + 1) → K)) :
    Set.range (rkComb fun j => starMap alg (w j)) = Set.range (rkComb (Fq alg)) := by
  rw [starFamily_eq_mixF]
  exact N4.range_rkComb_mixF ((N4.linearIndependent_cons_iff w).mp hw) _

end StarFamily

end PlusOne
end YangBounds
