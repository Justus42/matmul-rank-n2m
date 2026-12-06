module

public import YangBounds.Fam3K3
public import YangBounds.K327APoints
public import YangBounds.YangN3Teil1
public import Mathlib.FieldTheory.RatFunc.AsPolynomial

@[expose] public section

/-! # The moving frame over the rational function field -/

noncomputable section

namespace YangBounds.Slope

open S4BedingterAusschluss K327
open scoped BigOperators

universe u

/-- The parameter of the moving frame. -/
def z (k : Type u) [Field k] : RatFunc k := RatFunc.X

variable {k : Type u} [Field k] {m r : ℕ}

local notation "F" => RatFunc k

/-- The first alpha column at row `i`, embedded as constants. -/
def Acoeff (alg : BilinearAlgorithm k 3 2 m r) (i : Fin 3) : Fin r → F :=
  fun t => algebraMap k F (aVec alg i t)

/-- The second alpha column at row `i`, embedded as constants. -/
def Bcoeff (alg : BilinearAlgorithm k 3 2 m r) (i : Fin 3) : Fin r → F :=
  fun t => algebraMap k F (bVec alg i t)

/-- The beta coefficients from row zero, embedded as constants. -/
def pCoeff (alg : BilinearAlgorithm k 3 2 m r) (j : Fin m) : Fin r → F :=
  fun t => algebraMap k F (pVec alg j t)

/-- The beta coefficients from row one, embedded as constants. -/
def qCoeff (alg : BilinearAlgorithm k 3 2 m r) (j : Fin m) : Fin r → F :=
  fun t => algebraMap k F (qVec alg j t)

/-- The unscaled first alpha column after the shear, `Aᵢ(z) = Aᵢ + z Bᵢ`. -/
def shearedA (alg : BilinearAlgorithm k 3 2 m r) (i : Fin 3) : Fin r → F :=
  fun t => Acoeff alg i t + z k * Bcoeff alg i t

/-- The five coordinate identities for the scaled moving frame. -/
structure Moves (alg : BilinearAlgorithm k 3 2 m r)
    (M : BilinearAlgorithm F 3 2 m r) : Prop where
  a0_ne_zero : ∀ t : Fin r, shearedA alg 0 t ≠ 0
  a_eq : ∀ (i : Fin 3) (t : Fin r), aVec M i t = shearedA alg i t / shearedA alg 0 t
  b_eq : ∀ (i : Fin 3) (t : Fin r), bVec M i t = Bcoeff alg i t / shearedA alg 0 t
  p_eq : ∀ (j : Fin m) (t : Fin r), pVec M j t = pCoeff alg j t
  q_eq : ∀ (j : Fin m) (t : Fin r), qVec M j t = qCoeff alg j t - z k * pCoeff alg j t

/-- Apply the original row-zero beta coefficients to `H`, giving `p H`. -/
def pLinear (alg : BilinearAlgorithm k 3 2 m r) : (Fin m → F) →ₗ[F] (Fin r → F) :=
  Fintype.linearCombination F (pCoeff alg)

/-- The moving coordinate map `H ↦ q H − z p H`. -/
def Q (alg : BilinearAlgorithm k 3 2 m r) : (Fin m → F) →ₗ[F] (Fin r → F) :=
  Fintype.linearCombination F (qCoeff alg) - z k • pLinear alg

/-- The span of the row-one beta coefficient vectors of the moving algorithm. -/
abbrev Jspace (M : BilinearAlgorithm F 3 2 m r) : Submodule F (Fin r → F) :=
  S4BedingterAusschluss.Jspace M

/-- Recover `p H` from the row-one beta coordinates of the moving algorithm. -/
abbrev π (M : BilinearAlgorithm F 3 2 m r) : Jspace M →ₗ[F] (Fin r → F) := Fam3.piJ M

/-- The vectors `cᵢ = bᵢ − aᵢ b₀` of the moving algorithm. -/
abbrev c (M : BilinearAlgorithm F 3 2 m r) (i : Fin 3) : Fin r → F := cVec M i

variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

private theorem Moves.Q_eq_jL (hm : Moves alg M) : Q alg = Fam3.jL M := by
  apply LinearMap.ext
  intro H
  funext t
  rw [Fam3.jL_apply]
  simp only [Q, pLinear, LinearMap.sub_apply, LinearMap.smul_apply,
    Fintype.linearCombination_apply, jv, Finset.sum_apply, Pi.sub_apply, Pi.smul_apply,
    smul_eq_mul, hm.q_eq, Finset.mul_sum, ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro j _
  ring

/-- The `Jspace` membership witness for the coordinate vector `Q H`. -/
theorem Moves.Q_mem (hm : Moves alg M) (H : Fin m → F) : Q alg H ∈ Jspace M := by
  change Q alg H ∈ S4BedingterAusschluss.Jspace M
  rw [← Fam3.range_jL M, hm.Q_eq_jL]
  exact LinearMap.mem_range_self _ _

/-- S-06. The moving coordinates give the existing `Jspace` parametrization,
the row-zero beta values, and the coordinate formula for each `cᵢ`. -/
theorem moving_frame_coordinates (hm : Moves alg M) :
    Q alg = Fam3.jL M ∧ Function.Injective (Q alg) ∧ LinearMap.range (Q alg) = Jspace M ∧
      (∀ H : Fin m → F, π M ⟨Q alg H, hm.Q_mem H⟩ = pLinear alg H) ∧
      ∀ i : Fin 3, shearedA alg 0 ^ 2 * c M i =
        Acoeff alg 0 * Bcoeff alg i - Acoeff alg i * Bcoeff alg 0 := by
  have hQ := hm.Q_eq_jL
  refine ⟨hQ, hQ ▸ Fam3.jL_injective M, hQ ▸ Fam3.range_jL M, ?_, ?_⟩
  · intro H
    have hj : jv M H = Q alg H := by rw [hQ, Fam3.jL_apply]
    rw [Fam3.piJ_eq M _ H hj]
    funext t
    simp only [piv, pLinear, Fintype.linearCombination_apply, Finset.sum_apply, Pi.smul_apply,
      hm.p_eq]
  · intro i
    funext t
    change shearedA alg 0 t ^ 2 * (bVec M i t - aVec M i t * bVec M 0 t) =
      Acoeff alg 0 t * Bcoeff alg i t - Acoeff alg i t * Bcoeff alg 0 t
    rw [hm.b_eq i t, hm.a_eq i t, hm.b_eq 0 t]
    calc
      _ = shearedA alg 0 t * Bcoeff alg i t - shearedA alg i t * Bcoeff alg 0 t := by
        field_simp [hm.a0_ne_zero t]
      _ = _ := by
        simp only [shearedA]
        ring

private theorem map_unitMatrix {n l : ℕ} (i : Fin n) (j : Fin l) :
    (unitMatrix i j : Matrix (Fin n) (Fin l) k).map (algebraMap k F) =
      (unitMatrix i j : Matrix (Fin n) (Fin l) F) := by
  ext i' j'
  simp only [Matrix.map_apply, unitMatrix, Matrix.of_apply]
  split <;> simp

private theorem shearedA_zero_ne (hs : Scaled alg) (t : Fin r) : shearedA alg 0 t ≠ 0 := by
  intro h
  let p : Polynomial k := Polynomial.C (aVec alg 0 t) + Polynomial.X * Polynomial.C (bVec alg 0 t)
  have hemb : algebraMap (Polynomial k) F p = shearedA alg 0 t := by
    simp only [p, map_add, map_mul, RatFunc.algebraMap_C, RatFunc.algebraMap_X,
      shearedA, Acoeff, Bcoeff, z, RatFunc.algebraMap_eq_C]
  have hp : p = 0 := (RatFunc.algebraMap_injective k) (by rwa [map_zero, hemb])
  have hc := congrArg (Polynomial.eval (0 : k)) hp
  have ha : aVec alg 0 t = 1 := hs t
  simp [p, ha] at hc

/-- S-05. Base change, shear and scaling produce the moving frame over any field. -/
theorem exists_moving_frame (alg : BilinearAlgorithm k 3 2 m r) (hs : Scaled alg) :
    ∃ M : BilinearAlgorithm F 3 2 m r, Scaled M ∧ Moves alg M := by
  let base := alg.baseChange F
  let T : Matrix (Fin 2) (Fin 2) F := !![1, z k; 0, 1]
  let Tinv : Matrix (Fin 2) (Fin 2) F := !![1, -z k; 0, 1]
  have hS : IsUnit (1 : Matrix (Fin 3) (Fin 3) F).det := by simp
  have hT : IsUnit T.det := by simp [T, Matrix.det_fin_two]
  have hTinv : T⁻¹ = Tinv := by
    apply Matrix.inv_eq_right_inv
    ext i j
    fin_cases i <;> fin_cases j <;> simp [T, Tinv, Matrix.mul_apply, Fin.sum_univ_two]
  let changed := YangN3Teil2.changeBasis base 1 T hS hT
  have hBaseAlpha (t : Fin r) (i : Fin 3) (j : Fin 2) :
      base.alpha t (unitMatrix i j) = algebraMap k F (alg.alpha t (unitMatrix i j)) := by
    simpa only [map_unitMatrix] using alg.baseChange_alpha_map (L := F) t (unitMatrix i j)
  have hBaseBeta (t : Fin r) (i : Fin 2) (j : Fin m) :
      base.beta t (unitMatrix i j) = algebraMap k F (alg.beta t (unitMatrix i j)) := by
    simpa only [map_unitMatrix] using alg.baseChange_beta_map (L := F) t (unitMatrix i j)
  -- The alpha entries are obtained from the two rows of the shear.
  have hAlpha (t : Fin r) (i : Fin 3) (j : Fin 2) :
      changed.alpha t (unitMatrix i j) = Acoeff alg i t * T j 0 + Bcoeff alg i t * T j 1 := by
    change (YangN3Teil2.changeBasis base 1 T hS hT).alpha t (unitMatrix i j) = _
    rw [apoints_change_unit, Matrix.vecMul_one]
    simp only [Matrix.mulVec, dotProduct, Fin.sum_univ_two, coeffMat, Matrix.of_apply,
      hBaseAlpha, Acoeff, Bcoeff, aVec, bVec]
  have hAlpha0 (t : Fin r) (i : Fin 3) :
      changed.alpha t (unitMatrix i 0) = shearedA alg i t := by
    rw [hAlpha]
    simp [T, shearedA, mul_comm]
  have hAlpha1 (t : Fin r) (i : Fin 3) :
      changed.alpha t (unitMatrix i 1) = Bcoeff alg i t := by
    rw [hAlpha]
    simp [T]
  -- The beta entries use the corresponding columns of the inverse shear.
  have hBeta (t : Fin r) (i : Fin 2) (j : Fin m) :
      changed.beta t (unitMatrix i j) = Tinv 0 i * pCoeff alg j t + Tinv 1 i * qCoeff alg j t := by
    have hunit : Tinv * (unitMatrix i j : Matrix (Fin 2) (Fin m) F) =
        Tinv 0 i • unitMatrix 0 j + Tinv 1 i • unitMatrix 1 j := by
      ext i' j'
      fin_cases i' <;> fin_cases i <;> by_cases he : j' = j <;>
        simp [Matrix.mul_apply, unitMatrix, smul_eq_mul, he]
    change base.beta t (T⁻¹ * unitMatrix i j) = _
    rw [hTinv, hunit]
    simp only [map_add, map_smul, smul_eq_mul, hBaseBeta, pCoeff, qCoeff, pVec, qVec]
  have hSN1 : YangN3Teil3.SN1 changed := by
    intro t
    change changed.alpha t (unitMatrix 0 0) ≠ 0
    rw [hAlpha0]
    exact shearedA_zero_ne hs t
  refine ⟨scaleAlg changed hSN1, (scale_props changed hSN1).1, ⟨shearedA_zero_ne hs, ?_, ?_, ?_, ?_⟩⟩
  · intro i t
    change (scaleAlg changed hSN1).alpha t (unitMatrix i 0) = _
    rw [apoints_scale_alpha_apply, hAlpha0 t i, hAlpha0 t 0]
  · intro i t
    change (scaleAlg changed hSN1).alpha t (unitMatrix i 1) = _
    rw [apoints_scale_alpha_apply, hAlpha1, hAlpha0]
  · intro j t
    change changed.beta t (unitMatrix 0 j) = _
    rw [hBeta]
    simp [Tinv]
  · intro j t
    change changed.beta t (unitMatrix 1 j) = _
    rw [hBeta]
    simp [Tinv, sub_eq_add_neg, add_comm]

#print axioms moving_frame_coordinates
#print axioms exists_moving_frame

end YangBounds.Slope
