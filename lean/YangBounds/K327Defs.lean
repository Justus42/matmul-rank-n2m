module

public import YangBounds.YangN3Teil2
public import YangBounds.YangN3Teil3
public import YangBounds.S4BedingterAusschluss
public import Mathlib.LinearAlgebra.Matrix.Rank

@[expose] public section

/-!
# Definitions of the skeleton for `R(⟨3,2,7⟩) ≥ 35` on the short route

Task S6-04 (stage 6, round 2, role: formaliser). Plan: `lean/prosa/s6_327_bauplan.md`,
Section 3.2. This file contains only definitions and lemmas with complete proofs; no `sorry`.

Reused from the existing files (not redefined here):

* `S4BedingterAusschluss`: `aVec`, `bVec`, `pVec`, `qVec` (prose `a_i, b_i, p_k, q_k`),
  `Wmap` (`W`), `Kprime` (`K′ = ker W`), `Jspace` (`J = span q_k`), `cVec`
  (`c_i = b_i − a_i·b_0`), `ev` (evaluation of formal polynomials in `a_1, a_2` at the
  `a`-points) and `mulP` (`v·P_d`).
* `YangN3Teil3`: `SN1`, `SN2`, `f`, `φ`, `J`, `Kbar` (`Q`), `L`, `H`, `N`, `Ssub` (`Ŝ`).
* `YangN3Teil2`: `Var`, `matS`, `matT`, `rowT`, `changeBasis`, `IsNonzeroPolyFun`.

New (Section 3.2 of the plan): `coeffMat`, `Scaled` (SC), `aPoint` (`ξ(t)`), `FiberProp` (FE),
`Yset`, `Om` (`Y`, `Ω`), `onSet`, `KOn` (`K^X` inside `K^r`), `chi` (`χ_ξ·1`), `jv`, `piv`,
`kappa` (`j`, `π(j)`, `κ(j)` in the coordinates `y ∈ K^7`), `Kpp` (`K″`), `wP` (`v·P_d`),
`IsAModule`, `J30` (`J³_0`), `Theta` (`Θ`), `IsW` (the vector `w` of K-23), `Xa`
(`1, a_1, a_2` as polynomials), `KS` (condition (KS) of K-27), `scaleAlg` (scaling of K-12).
Added by the skeleton (not in the plan's table, needed to state K-6 for an arbitrary
`𝒜`-module): `pointOf`, `fiberSet`, `fiberInd`, `fiber`.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-! ## Forms and their coefficient matrices -/

/-- The coefficient matrix of a linear form on `n × l` matrices (prose 1.1): entry `(i, j)`
is the value at the matrix unit `e_{ij}`. -/
def coeffMat {n l : ℕ} (α : Matrix (Fin n) (Fin l) K →ₗ[K] K) : Matrix (Fin n) (Fin l) K :=
  Matrix.of fun i j => α (unitMatrix i j)

section Alg

variable {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)

/-- (SC): the algorithm is scaled, `α_t(e_{00}) = 1` for every `t`. -/
def Scaled : Prop := ∀ t, alg.alpha t (unitMatrix 0 0) = 1

/-! ## Points, fibres and indicators for arbitrary `a₁ a₂ : Fin r → K` -/

/-- The point `(a₁ t, a₂ t) ∈ K²`. -/
def pointOf (a₁ a₂ : Fin r → K) (t : Fin r) : Fin 2 → K := ![a₁ t, a₂ t]

open Classical in
/-- The fibre `T_ξ = {t : (a₁ t, a₂ t) = ξ}`. -/
noncomputable def fiberSet (a₁ a₂ : Fin r → K) (ξ : Fin 2 → K) : Finset (Fin r) :=
  Finset.univ.filter fun t => pointOf a₁ a₂ t = ξ

open Classical in
/-- The indicator vector of the fibre `T_ξ` (prose `χ_ξ·1`). -/
noncomputable def fiberInd (a₁ a₂ : Fin r → K) (ξ : Fin 2 → K) : Fin r → K :=
  fun t => if pointOf a₁ a₂ t = ξ then 1 else 0

/-- The `a`-point `ξ(t) = (a_1(t), a_2(t))`. -/
def aPoint (t : Fin r) : Fin 2 → K := ![aVec alg 1 t, aVec alg 2 t]

theorem aPoint_eq_pointOf (t : Fin r) : aPoint alg t = pointOf (aVec alg 1) (aVec alg 2) t :=
  rfl

/-- (FE), the fibre property: two different indices with the same `a`-point have equal forms
`α_t`, or both forms have rank 1. -/
def FiberProp : Prop :=
  ∀ t t', t ≠ t' → aPoint alg t = aPoint alg t' →
    alg.alpha t = alg.alpha t' ∨
      ((coeffMat (alg.alpha t)).rank = 1 ∧ (coeffMat (alg.alpha t')).rank = 1)

/-- `Y = {t : α_t has rank 1}`. -/
noncomputable def Yset : Finset (Fin r) :=
  Finset.univ.filter fun t => (coeffMat (alg.alpha t)).rank = 1

/-- `Ω = {t : α_t has rank 2}`. -/
noncomputable def Om : Finset (Fin r) :=
  Finset.univ.filter fun t => (coeffMat (alg.alpha t)).rank = 2

/-- The fibre `T_ξ` of the algorithm. -/
noncomputable def fiber (ξ : Fin 2 → K) : Finset (Fin r) := fiberSet (aVec alg 1) (aVec alg 2) ξ

/-- `χ_ξ·1`, the indicator of the fibre `T_ξ` of the algorithm. -/
noncomputable def chi (ξ : Fin 2 → K) : Fin r → K := fiberInd (aVec alg 1) (aVec alg 2) ξ

end Alg

/-! ## Vectors supported on a set of indices -/

section Support

variable {r : ℕ}

/-- Restriction to `X`, as a vector in `K^r` that is zero outside `X`. -/
def onSet (X : Finset (Fin r)) : (Fin r → K) →ₗ[K] (Fin r → K) where
  toFun v t := if t ∈ X then v t else 0
  map_add' v w := by
    funext t
    by_cases h : t ∈ X <;> simp [h]
  map_smul' c v := by
    funext t
    by_cases h : t ∈ X <;> simp [h]

theorem onSet_apply (X : Finset (Fin r)) (v : Fin r → K) (t : Fin r) :
    onSet X v t = if t ∈ X then v t else 0 := rfl

/-- `K^X ⊆ K^r`: the vectors that vanish outside `X`. -/
def KOn (X : Finset (Fin r)) : Submodule K (Fin r → K) where
  carrier := {v | ∀ t, t ∉ X → v t = 0}
  add_mem' {v w} hv hw t ht := by simp [hv t ht, hw t ht]
  zero_mem' t _ := rfl
  smul_mem' c v hv t ht := by simp [hv t ht]

theorem mem_KOn {X : Finset (Fin r)} {v : Fin r → K} : v ∈ KOn X ↔ ∀ t, t ∉ X → v t = 0 :=
  Iff.rfl

end Support

/-! ## Spaces of an algorithm for `⟨3,2,7⟩` -/

section Spaces

variable {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)

/-- `j = Σ_k y_k q_k`. -/
def jv (y : Fin m → K) : Fin r → K := ∑ k, y k • qVec alg k

/-- `π(j) = Σ_k y_k p_k`, defined through the coordinates `y` (plan, Section 8, note 3). -/
def piv (y : Fin m → K) : Fin r → K := ∑ k, y k • pVec alg k

/-- `κ(j) = π(j) − b_0·j`. -/
def kappa (y : Fin m → K) : Fin r → K := piv alg y - bVec alg 0 * jv alg y

/-- `K″ = K′ + a_1·K′ + a_2·K′`. -/
def Kpp : Submodule K (Fin r → K) :=
  Kprime alg ⊔ (Kprime alg).map (LinearMap.mulLeft K (aVec alg 1)) ⊔
    (Kprime alg).map (LinearMap.mulLeft K (aVec alg 2))

/-- `v·P_d = {v·f(a_1, a_2) : deg f ≤ d}`. -/
noncomputable def wP (v : Fin r → K) (d : ℕ) : Submodule K (Fin r → K) :=
  mulP (aVec alg 1) (aVec alg 2) v d

/-- `M` is an `𝒜`-module: `a_1·M ⊆ M` and `a_2·M ⊆ M`. -/
def IsAModule (M : Submodule K (Fin r → K)) : Prop :=
  ∀ x ∈ M, aVec alg 1 * x ∈ M ∧ aVec alg 2 * x ∈ M

/-- The projection `(j_0, j_1, j_2) ↦ j_i`. -/
def pr (i : Fin 3) : (Fin 3 → Fin r → K) →ₗ[K] (Fin r → K) := LinearMap.proj i

/-- The linear map `(j_0, j_1, j_2) ↦ j_0 + a_1·j_1 + a_2·j_2`. -/
def syzMap : (Fin 3 → Fin r → K) →ₗ[K] (Fin r → K) :=
  pr 0 + (LinearMap.mulLeft K (aVec alg 1)).comp (pr 1) +
    (LinearMap.mulLeft K (aVec alg 2)).comp (pr 2)

theorem syzMap_apply (j : Fin 3 → Fin r → K) :
    syzMap alg j = j 0 + aVec alg 1 * j 1 + aVec alg 2 * j 2 := rfl

/-- `J³_0 = {(j_0, j_1, j_2) ∈ J³ : j_0 + a_1·j_1 + a_2·j_2 = 0}`. -/
def J30 : Submodule K (Fin 3 → Fin r → K) :=
  (⨅ i : Fin 3, (Jspace alg).comap (pr i)) ⊓ LinearMap.ker (syzMap alg)

theorem mem_J30 {j : Fin 3 → Fin r → K} :
    j ∈ J30 alg ↔ (∀ i, j i ∈ Jspace alg) ∧ j 0 + aVec alg 1 * j 1 + aVec alg 2 * j 2 = 0 := by
  simp only [J30, Submodule.mem_inf, Submodule.mem_iInf, Submodule.mem_comap, pr,
    LinearMap.proj_apply, LinearMap.mem_ker, syzMap_apply]

/-- `Θ(j_0, j_1, j_2) = Σ_i b_i·j_i`. -/
def Theta : (Fin 3 → Fin r → K) →ₗ[K] (Fin r → K) :=
  ∑ i : Fin 3, (LinearMap.mulLeft K (bVec alg i)).comp (pr i)

theorem Theta_apply (j : Fin 3 → Fin r → K) : Theta alg j = ∑ i, bVec alg i * j i := by
  simp [Theta, pr]

/-- `w` as in K-23: `w = f_0(v)` for some `v ∈ Ŝ`, `v ≠ 0`. -/
def IsW (w : Fin r → K) : Prop :=
  ∃ v ∈ YangN3Teil3.Ssub alg, v ≠ 0 ∧ w = YangN3Teil3.φ alg 0 v

end Spaces

/-- `1, a_1, a_2` as formal polynomials (`X 0 ↔ a_1`, `X 1 ↔ a_2`). -/
noncomputable def Xa : Fin 3 → MvPolynomial (Fin 2) K := ![1, X 0, X 1]

/-- Condition (KS) of K-27: every `(j_0, j_1, j_2) ∈ J³_0` is `j_i = w·(Σ_k ψ_{ik} a_k)` with
`ψ_{ik} ∈ P_1`, `ψ_{ii} = 0`, `ψ_{ki} = −ψ_{ik}` (and `a_0 = 1`). -/
def KS {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (w : Fin r → K) : Prop :=
  ∀ j ∈ J30 alg, ∃ ψ : Fin 3 → Fin 3 → MvPolynomial (Fin 2) K,
    (∀ i k, (ψ i k).totalDegree ≤ 1) ∧ (∀ i, ψ i i = 0) ∧ (∀ i k, ψ k i = -ψ i k) ∧
      ∀ i, j i = w * ev (aVec alg 1) (aVec alg 2) (∑ k, ψ i k * Xa k)

/-! ## Scaling (K-12, construction) -/

/-- The scaled algorithm of K-12: `α̂_t = α_t / α_t(e_{00})`, `β̂_t = β_t`,
`Ĉ_t = α_t(e_{00})·C_t`. Needs (SN1). -/
noncomputable def scaleAlg {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (h1 : YangN3Teil3.SN1 alg) : BilinearAlgorithm K 3 2 m r where
  alpha t := (alg.alpha t (unitMatrix 0 0))⁻¹ • alg.alpha t
  beta t := alg.beta t
  coeff t := alg.alpha t (unitMatrix 0 0) • alg.coeff t
  correct A B := by
    rw [alg.correct A B]
    refine Finset.sum_congr rfl fun t _ => ?_
    have h := h1 t
    rw [LinearMap.smul_apply, smul_smul, smul_eq_mul]
    congr 1
    field_simp

/-! ## Bridges between the two existing versions (plan, Section 2, note 1) -/

theorem Wmap_eq_W {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) :
    Wmap alg = YangN3Teil3.W alg := rfl

theorem aVec_eq_avec {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (i : Fin 3) :
    aVec alg i = YangN3Teil3.avec alg (YangN3Teil3.e32 i 0) := rfl

theorem Kprime_eq_ker_W {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) :
    Kprime alg = LinearMap.ker (YangN3Teil3.W alg) := rfl

end K327
end YangBounds
