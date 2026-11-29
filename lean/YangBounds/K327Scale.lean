module

public import YangBounds.K327Defs

@[expose] public section

/-!
# G-23: properties of the scaling (K-12, frame part)

Task S6-04 (stage 6, round 2): skeleton, statement G-23 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3, frame), chain link K-12 (frame part). The proof is open (`sorry`); a later proof task changes
only this file.

Task S6-23 (stage 6, round 6): proof of G-23. Helper lemmas carry the prefix `scale_`.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-- The diagonal map `x ↦ D(e_{00})⁻¹ x`, i.e. `x t ↦ (α_t(e_{00}))⁻¹ * x t` (prose K-12). -/
def scale_diagInv {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) :
    (Fin r → K) →ₗ[K] (Fin r → K) :=
  LinearMap.pi fun t => (alg.alpha t (unitMatrix 0 0))⁻¹ • LinearMap.proj t

theorem scale_diagInv_apply {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (x : Fin r → K)
    (t : Fin r) : scale_diagInv alg x t = (alg.alpha t (unitMatrix 0 0))⁻¹ * x t := by
  simp [scale_diagInv]

/-- Under (SN1) the diagonal map `D(e_{00})⁻¹` is injective. -/
theorem scale_diagInv_ker {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (h1 : YangN3Teil3.SN1 alg) : LinearMap.ker (scale_diagInv alg) = ⊥ := by
  rw [LinearMap.ker_eq_bot']
  intro x hx
  funext t
  have h := congrFun hx t
  rw [scale_diagInv_apply] at h
  have hc : (alg.alpha t (unitMatrix 0 0))⁻¹ ≠ 0 := inv_ne_zero (h1 t)
  simpa [hc] using h

/-- `f̂_i = D(e_{00})⁻¹ f_i` for the scaled algorithm (prose K-12). -/
theorem scale_f_apply {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (h1 : YangN3Teil3.SN1 alg) (i : Fin 3) (v : Matrix (Fin 2) (Fin m) K) :
    YangN3Teil3.f (scaleAlg alg h1) i v = scale_diagInv alg (YangN3Teil3.f alg i v) := by
  funext t
  rw [scale_diagInv_apply]
  simp [YangN3Teil3.f, YangN3Teil3.prodMap, scaleAlg, mul_assoc]

theorem scale_vec3 {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (v : Matrix (Fin 2) (Fin m) K) :
    ![YangN3Teil3.f alg 0 v, YangN3Teil3.f alg 1 v, YangN3Teil3.f alg 2 v] =
      fun j => YangN3Teil3.f alg j v := by
  funext j
  fin_cases j <;> rfl

/-- The coefficient matrix of `c • α` is `c •` the coefficient matrix of `α`. -/
theorem scale_coeffMat_smul {n l : ℕ} (c : K) (α : Matrix (Fin n) (Fin l) K →ₗ[K] K) :
    coeffMat (c • α) = c • coeffMat α := by
  ext i j
  simp [coeffMat]

/-- **G-23** (K-12, frame part). For an algorithm with (SN1), the scaled algorithm satisfies
(SC), inherits (SN2), and its forms have the same ranks as the original forms. -/
theorem scale_props {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (h1 : YangN3Teil3.SN1 alg) :
    Scaled (scaleAlg alg h1) ∧
      (YangN3Teil3.SN2 alg → YangN3Teil3.SN2 (scaleAlg alg h1)) ∧
      ∀ t, (coeffMat ((scaleAlg alg h1).alpha t)).rank = (coeffMat (alg.alpha t)).rank := by
  refine ⟨?_, ?_, ?_⟩
  · intro t
    show ((alg.alpha t (unitMatrix 0 0))⁻¹ • alg.alpha t) (unitMatrix 0 0) = 1
    rw [LinearMap.smul_apply, smul_eq_mul]
    exact inv_mul_cancel₀ (h1 t)
  · intro h2 v hv
    rw [scale_vec3]
    have hfun : (fun j => YangN3Teil3.f (scaleAlg alg h1) j v) =
        scale_diagInv alg ∘ fun j => YangN3Teil3.f alg j v := by
      funext j
      exact scale_f_apply alg h1 j v
    rw [hfun]
    have h := h2 v hv
    rw [scale_vec3] at h
    exact h.map' _ (scale_diagInv_ker alg h1)
  · intro t
    show (coeffMat ((alg.alpha t (unitMatrix 0 0))⁻¹ • alg.alpha t)).rank = _
    rw [scale_coeffMat_smul]
    exact Matrix.rank_smul_of_mem_nonZeroDivisors _
      (mem_nonZeroDivisors_of_ne_zero (inv_ne_zero (h1 t)))

end K327
end YangBounds
