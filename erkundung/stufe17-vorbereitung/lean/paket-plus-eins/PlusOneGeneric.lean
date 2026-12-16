module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.PlusOneQuadric
public import YangBounds.PlusOneNormal
public import YangBounds.SquareGeneric

@[expose] public section

/-!
# Stapleton plus one: the generic point with `a` derivations

Package `paket-plus-eins` (`erkundung/stufe17-vorbereitung/lean/paket-plus-eins/`), outside the
project stages, not checked, no status.

Role in this package: the generic point with `a` derivations, used by `PlusOneBarrier.lean`. Needed
for the end theorems `stapleton_plus_one_all`, `plus_one_bundle`, `three_three_plus_one_ge_five`
(`PlusOneFamilySolution.lean`).

Origin: `erkundung/format-npm/lean/paket-stapleton/PlusOneGeneric.lean`. Declarations that no end
theorem needs were removed in the clean-up round; sources, plans, tasks and stage names below refer
to that origin.

Prose source: `erkundung/format-npm/chatgpt-stapleton-plus-eins.md` (S1), §3 (normal form over
`K(z₁, …, z_a)`) and §5.1. Template: `erkundung/n2n/lean/paket-quadrat/SquareGeneric.lean` (generic
`2 × 2` matrix `T`, one derivation `∂/∂T₀₁`) and `paket-n4/N4Quadric.lean` (`quadPolar_genAlgR`).

## Construction

The function field `GField K d a` in the entries of a generic `(d+1) × (d+1)` matrix `S` and a
generic `(a+1) × (a+1)` matrix `T` (variables `PlusOne.Var d a` from `PlusOneNormal`). The
generic normal form of `alg` is the change of basis with `S` and `T` after extending the
field (`genAlg`). The inner row is `p = row 0 of T` (`prow`), the inner columns are the columns
`1, …, a` of `T⁻¹`, and the derivations are `D_i = ∂/∂T_{0,i+1}` (`Dg`), `i = 0, …, a − 1`.
`D_i p = e_{i+1}`, so `(D_i p)·T⁻¹ M` is row `i+1` of `T⁻¹ M`.

Copied from `SquareGeneric.lean` with `Var d` replaced by `Var d a` and `Fin 2` by
`Fin (a + 1)`: `GPoly`, `GField`, `xg`, `evL`, `algebraMap_C`, `poly_eq_zero_of_algebraMap`,
`algebraMap_ne_zero_of_eval`, `xg_ne_zero`, `Sg`, `Tg`, `det_Sg_ne_zero`, `det_Tg_ne_zero`,
`prow`, the derivation (`φ0`, `ψ`, `Dg`, `isDeriv_Dg`, `Dg_algebraMap`, `Dg_xg`).

## Main result

* `quadPolar_genAlg`: over every field `K`, the generic normal form of a decomposition of
  `⟨d+1, a+1, m⟩` has the polar property `QuadPolar` (S1 §5.1 with all `a` derivations).
  Together with `PlusOneQuadric.quadric_injective` this is S1's weighted quadric injectivity,
  and with `PlusOneBarrier` the two-kernel barrier and (10).

## Deviation from the prose

S1 uses `P₀ = (1, z₁, …, z_a)`, `v_i = e_i − z_i e₀` and `∂/∂z_i`, so that `(∂_i P₀)·v_j = δ_ij`.
Here `(D_i p)·(T⁻¹)_{·, j+1} = (T⁻¹)_{i+1, j+1}`. The invertibility of this `a × a` block of `T⁻¹`
is not proved as a determinant identity. `hinj` in the proof uses it in the form: if rows
`1, …, a` of `T⁻¹ M` vanish and row `0` of `M` vanishes, then `M = 0`, because `T₀₀ ≠ 0`.

* `genSN1`, `genSN2`: (SN1) and (SN2) of `PlusOneFrame` at this generic point (copies of
  `Rect.genSN1R`, `Rect.genInjR`, `Rect.genSN2R`), so that `PlusOneBarrier` applies to `genAlg`.

No `sorry`, no own axiom, no `native_decide`.
-/

namespace YangBounds
namespace PlusOne

open Module MvPolynomial Matrix
open YangN3Teil2 (outer outer_apply basisVec changeBasis changeBasis_alpha_apply
  changeBasis_beta_apply mul_unitMatrix_mul sum_smul_outer outer_basisVec
  linearForm_eq_zero_of_unitMatrix)
open SatzC444 (IsDeriv form_outer exists_submatrix_det_ne_zero)

universe u

section Generic

variable (K : Type u) [Field K] (d a : ℕ)

/-- Polynomials over `K` in the entries of `S` and `T`. -/
abbrev GPoly := MvPolynomial (Var d a) K

/-- The field of rational functions in the entries of `S` and `T`. -/
abbrev GField := FractionRing (GPoly K d a)

/-- The generic point: every variable as an element of `GField K d a`. -/
noncomputable def xg : Var d a → GField K d a :=
  fun w => algebraMap (GPoly K d a) (GField K d a) (X w)

theorem algebraMap_C (c : K) :
    algebraMap (GPoly K d a) (GField K d a) (C c) = algebraMap K (GField K d a) c := by
  rw [IsScalarTower.algebraMap_apply K (GPoly K d a) (GField K d a), MvPolynomial.algebraMap_eq]

theorem poly_eq_zero_of_algebraMap {P : GPoly K d a}
    (h : algebraMap (GPoly K d a) (GField K d a) P = 0) : P = 0 :=
  IsFractionRing.injective (GPoly K d a) (GField K d a) (by rw [h, map_zero])

theorem algebraMap_ne_zero_of_eval {P : GPoly K d a} (pt : Var d a → K) (h : eval pt P ≠ 0) :
    algebraMap (GPoly K d a) (GField K d a) P ≠ 0 := by
  intro h0
  apply h
  rw [poly_eq_zero_of_algebraMap K d a h0, map_zero]

theorem xg_ne_zero (w : Var d a) : xg K d a w ≠ 0 :=
  algebraMap_ne_zero_of_eval K d a (fun _ => 1) (by simp)

/-- Evaluation of polynomials over `K` at a point of `GField K d a`. -/
noncomputable def evL (x : Var d a → GField K d a) : GPoly K d a →+* GField K d a :=
  eval₂Hom (algebraMap K (GField K d a)) x

theorem evL_xg : evL K d a (xg K d a) = algebraMap (GPoly K d a) (GField K d a) := by
  apply MvPolynomial.ringHom_ext
  · intro c
    simp only [evL, coe_eval₂Hom, eval₂_C, algebraMap_C]
  · intro w
    simp only [evL, coe_eval₂Hom, eval₂_X, xg]

/-- `∑_{i,j} φ(e_{ij}) U_i W_j` as a polynomial. -/
noncomputable def polyForm {p₁ q₁ : ℕ} (φ : Matrix (Fin p₁) (Fin q₁) K →ₗ[K] K)
    (U : Fin p₁ → GPoly K d a) (W : Fin q₁ → GPoly K d a) : GPoly K d a :=
  ∑ i, ∑ j, C (φ (unitMatrix i j)) * (U i * W j)

theorem evL_polyForm (x : Var d a → GField K d a) {p₁ q₁ : ℕ}
    (φ : Matrix (Fin p₁) (Fin q₁) K →ₗ[K] K) (U : Fin p₁ → GPoly K d a) (W : Fin q₁ → GPoly K d a) :
    evL K d a x (polyForm K d a φ U W) =
      extendForm (L := GField K d a) φ
        (outer (fun i => evL K d a x (U i)) (fun j => evL K d a x (W j))) := by
  rw [extendForm_apply]
  simp only [polyForm, map_sum, map_mul, outer_apply]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  simp [evL]

theorem eval_polyForm (pt : Var d a → K) {p₁ q₁ : ℕ}
    (φ : Matrix (Fin p₁) (Fin q₁) K →ₗ[K] K) (U : Fin p₁ → GPoly K d a) (W : Fin q₁ → GPoly K d a) :
    eval pt (polyForm K d a φ U W) = φ (outer (fun i => eval pt (U i)) (fun j => eval pt (W j))) := by
  rw [form_outer]
  simp only [polyForm, map_sum, map_mul, eval_C]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  ring

/-- The generic `(d+1) × (d+1)` matrix `S`. -/
noncomputable def Sg : Matrix (Fin (d + 1)) (Fin (d + 1)) (GField K d a) :=
  matS (d := d) (a := a) (xg K d a)

/-- The generic `(a+1) × (a+1)` matrix `T`. -/
noncomputable def Tg : Matrix (Fin (a + 1)) (Fin (a + 1)) (GField K d a) :=
  matT (d := d) (a := a) (xg K d a)

theorem det_Sg_ne_zero : (Sg K d a).det ≠ 0 := by
  classical
  have h : Sg K d a = (algebraMap (GPoly K d a) (GField K d a)).mapMatrix
      (matS (d := d) (a := a) (fun w => (X w : GPoly K d a))) := by
    ext i j; rfl
  rw [h, ← RingHom.map_det]
  apply algebraMap_ne_zero_of_eval K d a
    (Sum.elim (fun ab => (1 : Matrix (Fin (d + 1)) (Fin (d + 1)) K) ab.1 ab.2) 0)
  rw [RingHom.map_det]
  have h1 : (eval (Sum.elim (fun ab => (1 : Matrix (Fin (d + 1)) (Fin (d + 1)) K) ab.1 ab.2)
      0)).mapMatrix (matS (d := d) (a := a) (fun w => (X w : GPoly K d a))) = 1 := by
    ext i j
    simp [matS]
  rw [h1, Matrix.det_one]
  exact one_ne_zero

theorem det_Tg_ne_zero : (Tg K d a).det ≠ 0 := by
  classical
  have h : Tg K d a = (algebraMap (GPoly K d a) (GField K d a)).mapMatrix
      (matT (d := d) (a := a) (fun w => (X w : GPoly K d a))) := by
    ext i j; rfl
  rw [h, ← RingHom.map_det]
  apply algebraMap_ne_zero_of_eval K d a
    (Sum.elim 0 (fun ab => (1 : Matrix (Fin (a + 1)) (Fin (a + 1)) K) ab.1 ab.2))
  rw [RingHom.map_det]
  have h1 : (eval (Sum.elim 0
      (fun ab => (1 : Matrix (Fin (a + 1)) (Fin (a + 1)) K) ab.1 ab.2))).mapMatrix
        (matT (d := d) (a := a) (fun w => (X w : GPoly K d a))) = 1 := by
    ext i j
    simp [matT]
  rw [h1, Matrix.det_one]
  exact one_ne_zero

theorem isUnit_det_Sg : IsUnit (Sg K d a).det := isUnit_iff_ne_zero.mpr (det_Sg_ne_zero K d a)

theorem isUnit_det_Tg : IsUnit (Tg K d a).det := isUnit_iff_ne_zero.mpr (det_Tg_ne_zero K d a)

/-- The generic inner row `p = (T₀₀, …, T₀ₐ)` (row `0` of `T`). -/
noncomputable def prow : Fin (a + 1) → GField K d a := fun j => xg K d a (Sum.inr (0, j))

/-- `p · T⁻¹ = e₀`. -/
theorem prow_vecMul_inv (k : Fin (a + 1)) :
    (prow K d a ᵥ* (Tg K d a)⁻¹) k = if k = 0 then 1 else 0 := by
  have h := congrFun (congrFun (Matrix.mul_nonsing_inv (Tg K d a) (isUnit_det_Tg K d a)) 0) k
  rw [Matrix.mul_apply, Matrix.one_apply] at h
  rw [Matrix.vecMul, dotProduct,
    show (if k = 0 then (1 : GField K d a) else 0) = if 0 = k then 1 else 0 by
      simp only [eq_comm]]
  exact h

end Generic

/-! ## The derivations `∂/∂T_{0j}` on `GField K d a` -/

section Derivation

variable (K : Type u) [Field K] (d a : ℕ) (w0 : Var d a)

/-- `f ↦ f + ε ∂f/∂X_{w0}` on polynomials (copy of `Square.φ0`). -/
noncomputable def φ0 : GPoly K d a →+* DualNumber (GField K d a) :=
  eval₂Hom ((TrivSqZeroExt.inlHom (GField K d a) (GField K d a)).comp
    (algebraMap K (GField K d a)))
    (fun w => TrivSqZeroExt.inl (xg K d a w) + if w = w0 then TrivSqZeroExt.inr 1 else 0)

theorem fst_φ0 (f : GPoly K d a) :
    (φ0 K d a w0 f).fst = algebraMap (GPoly K d a) (GField K d a) f := by
  induction f using MvPolynomial.induction_on with
  | C c =>
    simp [φ0, algebraMap_C]
  | add p q hp hq =>
    rw [RingHom.map_add, TrivSqZeroExt.fst_add, hp, hq, RingHom.map_add]
  | mul_X p w hp =>
    rw [RingHom.map_mul, TrivSqZeroExt.fst_mul, hp, RingHom.map_mul]
    congr 1
    simp only [φ0, coe_eval₂Hom, eval₂_X, TrivSqZeroExt.fst_add, TrivSqZeroExt.fst_inl, xg]
    split_ifs <;> simp

theorem φ0_units (y : nonZeroDivisors (GPoly K d a)) : IsUnit (φ0 K d a w0 y) := by
  rw [TrivSqZeroExt.isUnit_iff_isUnit_fst, fst_φ0, isUnit_iff_ne_zero]
  exact IsFractionRing.to_map_ne_zero_of_mem_nonZeroDivisors y.2

/-- `φ0` extended to the fraction field (copy of `Square.ψ`). -/
noncomputable def ψ : GField K d a →+* DualNumber (GField K d a) :=
  IsLocalization.lift (M := nonZeroDivisors (GPoly K d a)) (φ0_units K d a w0)

theorem ψ_algebraMap (f : GPoly K d a) :
    ψ K d a w0 (algebraMap (GPoly K d a) (GField K d a) f) = φ0 K d a w0 f :=
  IsLocalization.lift_eq _ f

theorem fst_ψ (z : GField K d a) : (ψ K d a w0 z).fst = z := by
  have h : ((TrivSqZeroExt.fstHom (GField K d a) (GField K d a) (GField K d a)).toRingHom.comp
      (ψ K d a w0)) =
      RingHom.id (GField K d a) := by
    apply IsLocalization.ringHom_ext (nonZeroDivisors (GPoly K d a))
    refine RingHom.ext fun f => ?_
    show (ψ K d a w0 (algebraMap (GPoly K d a) (GField K d a) f)).fst =
      algebraMap (GPoly K d a) (GField K d a) f
    rw [ψ_algebraMap, fst_φ0]
  exact congrArg (fun F : GField K d a →+* GField K d a => F z) h

/-- The derivation `∂/∂X_{w0}` on `GField K d a` (copy of `Square.Dg`). -/
noncomputable def Dg (z : GField K d a) : GField K d a := (ψ K d a w0 z).snd

theorem isDeriv_Dg : IsDeriv (Dg K d a w0) where
  add a b := by simp only [Dg, RingHom.map_add, TrivSqZeroExt.snd_add]
  mul a b := by
    simp only [Dg, RingHom.map_mul, TrivSqZeroExt.snd_mul, fst_ψ, smul_eq_mul, op_smul_eq_mul]

theorem Dg_algebraMap (c : K) : Dg K d a w0 (algebraMap K (GField K d a) c) = 0 := by
  rw [← algebraMap_C, Dg, ψ_algebraMap]
  simp [φ0]

theorem Dg_xg (w : Var d a) : Dg K d a w0 (xg K d a w) = if w = w0 then 1 else 0 := by
  rw [xg, Dg, ψ_algebraMap]
  simp only [φ0, coe_eval₂Hom, eval₂_X, TrivSqZeroExt.snd_add, TrivSqZeroExt.snd_inl, zero_add]
  split_ifs <;> simp

end Derivation

/-! ## The generic normal form -/

section Normal

variable {K : Type u} [Field K] {d a m r : ℕ}

/-- **The generic normal form** of `alg` (copy of `Rect.genAlgR`): the change of basis with the
generic matrices `S`, `T`, after extending the field to `GField K d a`. -/
noncomputable def genAlg (alg : BilinearAlgorithm K (d + 1) (a + 1) m r) :
    BilinearAlgorithm (GField K d a) (d + 1) (a + 1) m r :=
  changeBasis (alg.baseChange (GField K d a)) (Sg K d a) (Tg K d a) (isUnit_det_Sg K d a)
    (isUnit_det_Tg K d a)

variable (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)

theorem unitMatrix_mapG {p q : ℕ} (i : Fin p) (j : Fin q) :
    (unitMatrix i j : Matrix (Fin p) (Fin q) K).map (algebraMap K (GField K d a)) =
      unitMatrix i j := by
  ext x y
  simp only [Matrix.map_apply, unitMatrix, Matrix.of_apply]
  split_ifs <;> simp

theorem baseChange_alpha_unit (t : Fin r) (i : Fin (d + 1)) (j : Fin (a + 1)) :
    (alg.baseChange (GField K d a)).alpha t (unitMatrix i j) =
      algebraMap K (GField K d a) (alg.alpha t (unitMatrix i j)) := by
  rw [← unitMatrix_mapG, BilinearAlgorithm.baseChange_alpha_map]

theorem baseChange_beta_unit (t : Fin r) (i : Fin (a + 1)) (j : Fin m) :
    (alg.baseChange (GField K d a)).beta t (unitMatrix i j) =
      algebraMap K (GField K d a) (alg.beta t (unitMatrix i j)) := by
  rw [← unitMatrix_mapG, BilinearAlgorithm.baseChange_beta_map]

/-- `a_t(x)` of the generic normal form is `α_t((S x) pᵀ)` (copy of `Rect.genAlgR_avecs`). -/
theorem genAlg_aform (t : Fin r) (x : Fin (d + 1) → GField K d a) :
    aform (genAlg alg) t x =
      (alg.baseChange (GField K d a)).alpha t (outer (Sg K d a *ᵥ x) (prow K d a)) := by
  rw [aform_apply, ← sum_smul_outer, map_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [map_smul, smul_eq_mul]
  simp only [avecs, genAlg, changeBasis_alpha_apply, mul_unitMatrix_mul]
  rfl

theorem baseChange_alpha (t : Fin r) :
    (alg.baseChange (GField K d a)).alpha t = extendForm (alg.alpha t) := rfl

/-- `B_η` of the generic normal form is `β_t(T⁻¹ emb η)`. -/
theorem genAlg_beta (t : Fin r) (M : Matrix (Fin (a + 1)) (Fin m) (GField K d a)) :
    (genAlg alg).beta t M = (alg.baseChange (GField K d a)).beta t ((Tg K d a)⁻¹ * M) := rfl

/-! ### (SN1) and (SN2) at the generic point (copies of `Rect.genSN1R`, `Rect.genInjR`,
`Rect.genSN2R`) -/

/-- **(N1) at the generic point.** -/
theorem genSN1 (hα : ∀ t, alg.alpha t ≠ 0) : SN1 (genAlg alg) := by
  intro k
  show (genAlg alg).alpha k (unitMatrix 0 0) ≠ 0
  rw [genAlg, changeBasis_alpha_apply, mul_unitMatrix_mul]
  obtain ⟨i0, j0, hij⟩ : ∃ i j, alg.alpha k (unitMatrix i j) ≠ 0 := by
    by_contra h
    push Not at h
    exact hα k (linearForm_eq_zero_of_unitMatrix _ h)
  have e : (alg.baseChange (GField K d a)).alpha k
      (outer (fun x => Sg K d a x 0) (fun y => Tg K d a 0 y)) =
      algebraMap (GPoly K d a) (GField K d a) (polyForm K d a (alg.alpha k)
        (fun i => X (Sum.inl (i, 0))) (fun j => X (Sum.inr (0, j)))) := by
    rw [← evL_xg, evL_polyForm, baseChange_alpha]
    congr 2
    all_goals
      funext i
      simp [evL, xg, Sg, Tg, matS, matT]
  rw [e]
  apply algebraMap_ne_zero_of_eval K d a (Sum.elim (fun ab => basisVec i0 ab.1)
    (fun ab => basisVec j0 ab.2))
  rw [eval_polyForm]
  simp only [eval_X, Sum.elim_inl, Sum.elim_inr]
  rw [outer_basisVec]
  exact hij

/-- At the generic point `p`, the map `a ↦ (α_t(a pᵀ) β_t(w))_t` is injective for every
`w ≠ 0`. -/
theorem genInj (w : Matrix (Fin (a + 1)) (Fin m) (GField K d a)) (hw : w ≠ 0) :
    Function.Injective (lmap (alg.baseChange (GField K d a)) (prow K d a) w) := by
  classical
  set algL := alg.baseChange (GField K d a) with halgL
  obtain ⟨p0, hp0⟩ := exists_vecMul_ne_zero' hw
  have hinj0 := lmap_injective (d := d) algL hp0
  let N : (Fin (a + 1) → GField K d a) → Matrix (Fin r) (Fin (d + 1)) (GField K d a) := fun p k c =>
    if algL.beta k w ≠ 0 then algL.alpha k (outer (basisVec c) p) else 0
  have hNa : ∀ p c k, (N p *ᵥ c) k =
      if algL.beta k w ≠ 0 then algL.alpha k (outer c p) else 0 := by
    intro p c k
    simp only [Matrix.mulVec, dotProduct, N]
    split_ifs with h
    · rw [linearForm_outer_eq_sum' (algL.alpha k) c p]
      refine Finset.sum_congr rfl fun i _ => ?_
      ring
    · simp
  have hN : ∀ p c, lmap algL p w c = 0 ↔ N p *ᵥ c = 0 := by
    intro p c
    constructor
    · intro h
      funext k
      have hk := congrFun h k
      rw [lmap_apply, Pi.zero_apply] at hk
      rw [hNa, Pi.zero_apply]
      split_ifs with hb
      · exact (mul_eq_zero.mp hk).resolve_right hb
      · rfl
    · intro h
      funext k
      have hk := congrFun h k
      rw [hNa, Pi.zero_apply] at hk
      rw [lmap_apply, Pi.zero_apply]
      by_cases hb : algL.beta k w = 0
      · rw [hb, mul_zero]
      · rw [ite_eq_left hb] at hk
        rw [hk, zero_mul]
  have hinjN0 : ∀ c, N p0 *ᵥ c = 0 → c = 0 := by
    intro c ha
    apply hinj0
    rw [(hN p0 c).mpr ha, map_zero]
  obtain ⟨f, hf⟩ := exists_submatrix_det_ne_zero (N p0) hinjN0
  -- the minor as c polynomial with coefficients in `K`
  let Npoly : Matrix (Fin (d + 1)) (Fin (d + 1)) (GPoly K d a) := fun i c =>
    if algL.beta (f i) w ≠ 0 then
      polyForm K d a (alg.alpha (f i)) (fun i' => if c = i' then 1 else 0)
        (fun j => X (Sum.inr (0, j)))
    else 0
  have hev : ∀ x : Var d a → GField K d a, (evL K d a x).mapMatrix Npoly =
      (N (fun j => x (Sum.inr (0, j)))).submatrix f id := by
    intro x
    ext i c
    change evL K d a x (Npoly i c) = N (fun j => x (Sum.inr (0, j))) (f i) c
    simp only [Npoly, N]
    split_ifs with hb
    · rw [evL_polyForm, halgL, baseChange_alpha]
      have hU : (fun i' => evL K d a x (if c = i' then 1 else 0)) = basisVec c := by
        funext i'
        simp only [YangN3Teil2.basisVec]
        split_ifs <;> simp
      have hW : (fun j => evL K d a x (X (Sum.inr (0, j)))) = fun j => x (Sum.inr (0, j)) := by
        funext j
        simp [evL]
      rw [hU, hW]
    · exact map_zero _
  let x0 : Var d a → GField K d a := Sum.elim 0 (fun ab => p0 ab.2)
  have hP0 : evL K d a x0 Npoly.det ≠ 0 := by
    rw [RingHom.map_det, hev]
    exact hf
  have hPne : Npoly.det ≠ 0 := fun h => hP0 (by rw [h, map_zero])
  have hgen : ((N (prow K d a)).submatrix f id).det ≠ 0 := by
    have h := hev (xg K d a)
    rw [show (fun j => xg K d a (Sum.inr (0, j))) = prow K d a from rfl] at h
    rw [← h, ← RingHom.map_det, evL_xg]
    intro h0
    exact hPne (poly_eq_zero_of_algebraMap K d a h0)
  rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
  intro c ha
  have hNa0 : N (prow K d a) *ᵥ c = 0 := (hN _ c).mp ha
  have hsub : (N (prow K d a)).submatrix f id *ᵥ c = 0 := by
    funext i
    have := congrFun hNa0 (f i)
    simp only [Matrix.mulVec, dotProduct, Matrix.submatrix_apply, id, Pi.zero_apply] at this ⊢
    exact this
  exact Matrix.eq_zero_of_mulVec_eq_zero hgen hsub

/-- **(N2) at the generic point.** -/
theorem genSN2 : SN2 (genAlg alg) := by
  intro v hv
  rw [Fintype.linearIndependent_iff]
  intro g hg
  have hT := isUnit_det_Tg K d a
  have hS := isUnit_det_Sg K d a
  have hw : (Tg K d a)⁻¹ * v ≠ 0 := by
    intro h0
    apply hv
    rw [← Matrix.one_mul v, ← Matrix.mul_nonsing_inv (Tg K d a) hT, Matrix.mul_assoc, h0,
      Matrix.mul_zero]
  have hinj := genInj alg _ hw
  have hL : lmap (alg.baseChange (GField K d a)) (prow K d a) ((Tg K d a)⁻¹ * v)
      (Sg K d a *ᵥ g) = 0 := by
    funext k
    have hk := congrFun hg k
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply, fv_apply_apply,
      genAlg, changeBasis_alpha_apply, changeBasis_beta_apply, mul_unitMatrix_mul] at hk
    rw [Pi.zero_apply, ← hk, lmap_apply, ← sum_smul_outer, map_sum, Finset.sum_mul]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [map_smul, smul_eq_mul, mul_assoc]
    rfl
  have hSg : Sg K d a *ᵥ g = 0 := hinj (hL.trans (map_zero _).symm)
  have hg0 : g = 0 := by
    have := congrArg (fun y => (Sg K d a)⁻¹ *ᵥ y) hSg
    simpa [Matrix.mulVec_mulVec, Matrix.nonsing_inv_mul _ hS] using this
  intro i
  simp [hg0]


end Normal

/-! ## The polar property at the generic point -/

section Main

variable {K : Type u} [Field K] {d a m r : ℕ}

/-- If rows `1, …, a` of `T⁻¹ M` vanish and row `0` of `M` vanishes, then `M = 0`
(`T₀₀ ≠ 0`). This replaces the invertibility of the `a × a` block `((T⁻¹)_{i+1, j+1})`. -/
theorem eq_zero_of_rows (M : Matrix (Fin (a + 1)) (Fin m) (GField K d a))
    (h0 : ∀ l, M 0 l = 0) (hrows : ∀ (i : Fin a) l, ((Tg K d a)⁻¹ * M) i.succ l = 0) :
    M = 0 := by
  set T := Tg K d a with hT
  set N := T⁻¹ * M with hN
  have hTN : T * N = M := by
    rw [hN, ← Matrix.mul_assoc, Matrix.mul_nonsing_inv _ (isUnit_det_Tg K d a), Matrix.one_mul]
  -- row `0` of `N`
  have hN0 : ∀ l, N 0 l = 0 := by
    intro l
    have h := h0 l
    rw [← hTN, Matrix.mul_apply, Fin.sum_univ_succ] at h
    have hrest : ∑ i : Fin a, T 0 i.succ * N i.succ l = 0 :=
      Finset.sum_eq_zero fun i _ => by rw [hrows i l, mul_zero]
    rw [hrest, add_zero] at h
    have hT00 : T 0 0 ≠ 0 := xg_ne_zero K d a _
    exact (mul_eq_zero.mp h).resolve_left hT00
  have hNz : N = 0 := by
    ext i l
    refine Fin.cases ?_ (fun i => ?_) i
    · exact hN0 l
    · exact hrows i l
  rw [← hTN, hNz, Matrix.mul_zero]

/-- **`QuadPolar` at the generic point** (S1 §5.1 with `a` derivations): over every field `K`,
the generic normal form of a decomposition of `⟨d+1, a+1, m⟩` has the polar property. -/
theorem quadPolar_genAlg (alg : BilinearAlgorithm K (d + 1) (a + 1) m r) :
    QuadPolar (genAlg alg) := by
  classical
  intro e μ he hSe ι _ ξ ξ' hq f
  set algL := alg.baseChange (GField K d a) with halgL
  have hS := isUnit_det_Sg K d a
  set S := Sg K d a with hSdef
  set T := Tg K d a with hTdef
  have hSinv : ∀ x, S⁻¹ *ᵥ (S *ᵥ x) = x := fun x => by
    rw [Matrix.mulVec_mulVec, Matrix.nonsing_inv_mul _ hS, Matrix.one_mulVec]
  have hSinv' : ∀ x, S *ᵥ (S⁻¹ *ᵥ x) = x := fun x => by
    rw [Matrix.mulVec_mulVec, Matrix.mul_nonsing_inv _ hS, Matrix.one_mulVec]
  have hav : ∀ t x, aform (genAlg alg) t x = algL.alpha t (outer (S *ᵥ x) (prow K d a)) :=
    fun t x => genAlg_aform alg t x
  -- the right input `R x = T⁻¹ emb (e (S⁻¹ x))`
  let R : (Fin (d + 1) → GField K d a) →ₗ[GField K d a]
      Matrix (Fin (a + 1)) (Fin m) (GField K d a) :=
    { toFun := fun x => T⁻¹ * emb (e (S⁻¹ *ᵥ x))
      map_add' := fun x y => by rw [Matrix.mulVec_add, map_add, map_add, Matrix.mul_add]
      map_smul' := fun c x => by
        rw [Matrix.mulVec_smul, map_smul, map_smul, Matrix.mul_smul]; rfl }
  have hR : ∀ x, R x = T⁻¹ * emb (e (S⁻¹ *ᵥ x)) := fun x => rfl
  -- the form `f ∘ S⁻¹`
  let f' : Module.Dual (GField K d a) (Fin (d + 1) → GField K d a) :=
    f ∘ₗ Matrix.mulVecLin S⁻¹
  have hf' : ∀ x, f' (S *ᵥ x) = f x := fun x => by
    simp only [f', LinearMap.comp_apply, Matrix.mulVecLin_apply, hSinv]
  -- the derivations `D_i = ∂/∂T_{0,i+1}`
  let D : Fin a → GField K d a → GField K d a := fun i => Dg K d a (Sum.inr (0, i.succ))
  have hDp : ∀ i, (fun j => D i (prow K d a j)) = fun j => if j = i.succ then 1 else 0 := by
    intro i
    funext j
    simp only [D, prow, Dg_xg, Sum.inr.injEq, Prod.mk.injEq, true_and]
  have h := polar_zero_gen algL D (fun i => isDeriv_Dg K d a _) ?_ ?_ (prow K d a) R ?_ ?_ μ ?_
    (fun j => S *ᵥ ξ j) (fun j => S *ᵥ ξ' j) ?_ f'
  · -- transport back with `S⁻¹`
    have h2 := congrArg (fun y => S⁻¹ *ᵥ y) h
    simp only [Matrix.mulVec_sum, Matrix.mulVec_add, Matrix.mulVec_smul, hSinv, hf',
      Matrix.mulVec_zero] at h2
    exact h2
  · intro i t k j
    rw [baseChange_alpha_unit]
    exact Dg_algebraMap K d a _ _
  · intro i t k j
    rw [baseChange_beta_unit]
    exact Dg_algebraMap K d a _ _
  · -- `p · R x = 0`: `p T⁻¹ = e₀` and row `0` of `emb` is zero
    intro x
    funext l
    rw [hR, ← Matrix.vecMul_vecMul]
    simp only [Matrix.vecMul, dotProduct, Pi.zero_apply]
    rw [Fin.sum_univ_succ]
    have h0 : (fun k => (prow K d a ᵥ* T⁻¹) k) 0 = 1 := by
      simp only [hTdef, prow_vecMul_inv, ite_true]
    have hs : ∀ i : Fin a, (prow K d a ᵥ* T⁻¹) i.succ = 0 := fun i => by
      rw [hTdef, prow_vecMul_inv, ite_eq_right_iff.mpr fun h => absurd h (Fin.succ_ne_zero i)]
    simp only [Matrix.vecMul, dotProduct] at h0 hs
    rw [h0, one_mul, emb_apply_zero]
    simp only [hs, zero_mul, Finset.sum_const_zero, add_zero]
  · -- the joint injectivity
    intro x hx
    have hrows : ∀ (i : Fin a) l, (T⁻¹ * emb (e (S⁻¹ *ᵥ x))) i.succ l = 0 := by
      intro i l
      have h1 := congrFun (hx i) l
      rw [hDp i, hR] at h1
      simp only [Matrix.vecMul, dotProduct, ite_mul, one_mul, zero_mul,
        Finset.sum_ite_eq', Finset.mem_univ, ite_true, Pi.zero_apply] at h1
      exact h1
    have hM := eq_zero_of_rows (K := K) (d := d) (emb (e (S⁻¹ *ᵥ x)))
      (fun l => emb_apply_zero _ l) hrows
    have he0 : e (S⁻¹ *ᵥ x) = 0 := emb_injective (by rw [hM, map_zero])
    have hx0 : S⁻¹ *ᵥ x = 0 := he (by rw [he0, map_zero])
    rw [← hSinv' x, hx0, Matrix.mulVec_zero]
  · intro t x
    have h1 := hSe t (S⁻¹ *ᵥ x)
    rw [genAlg_beta, hav, hSinv'] at h1
    exact h1
  · intro t
    have h1 := hq t
    simp only [hav] at h1
    exact h1

end Main

end PlusOne
end YangBounds

/-! ## Axiom check (output appears in the build log)

Expected for each: `[propext, Classical.choice, Quot.sound]`. -/

#print axioms YangBounds.PlusOne.det_Tg_ne_zero
#print axioms YangBounds.PlusOne.isDeriv_Dg
#print axioms YangBounds.PlusOne.Dg_xg
#print axioms YangBounds.PlusOne.genAlg_aform
#print axioms YangBounds.PlusOne.eq_zero_of_rows
#print axioms YangBounds.PlusOne.quadPolar_genAlg
#print axioms YangBounds.PlusOne.genSN1
#print axioms YangBounds.PlusOne.genSN2
