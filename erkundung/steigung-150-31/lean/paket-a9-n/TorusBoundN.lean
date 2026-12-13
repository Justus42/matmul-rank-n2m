module

public import YangBounds.RigidQuadricM
public import YangBounds.TorusCoreN

@[expose] public section

set_option linter.unusedSimpArgs false

/-! # Profile A for ⟨3,2,9⟩: the torus bound for independent linear forms (item 31)

**Generic part** (`torus_bound`, any field `K` with `2 = 0`): for linear forms `Lf_i` with
`x_i`-coefficient zero and linearly independent, the cubics `f₀ + f₁` and `f₀ + f₂`
(`f_i(x) = x_i² Lf_i(x)`, `fCub`) have at most three common zeros in the torus `x₀x₁x₂ ≠ 0`,
counted as pairwise nonproportional representatives. Steps:
* `delta_ne_zero`: linear independence gives `Δ = a d e + b c f = det Lf ≠ 0` with
  `a = Lf₀₁, b = Lf₀₂, c = Lf₁₀, d = Lf₁₂, e = Lf₂₀, f = Lf₂₁`;
* `chart_equations`: in the chart `x = x₁ (u, 1, t)` the two cubic equations become (2) of
  the scalar core;
* `chart_eq_smul`: equal chart coordinates mean proportional representatives;
* `torus_bound_affine` (file `TorusCoreN`) gives the bound.

**Frame part** (`defective_card_le_three`, `caseA_contradiction`): the defective normals
`x_t = rootCrd μ (nrm t)` lie in the torus (`CubicData.crd_ne_zero`), all `f_i` take the same
value there (`def_val`), so `f₀ + f₁` and `f₀ + f₂` vanish in characteristic two; distinct
normals are nonproportional (`liftV_normal_nonprop`, `RootBasis.rootCrd_nonprop`). So
`|defSet| ≤ 3`, against `5 ≤ |defSet|` (`card_dfc`). With `outer_cubics_independent_exists`
this contradicts `CaseA alg M` and `DiagWitness M f`. -/

noncomputable section

namespace YangBounds.Rigid

open S4BedingterAusschluss K327 Fam Fam3 Module
open Slope Slope.Brent
open Matrix

universe u v w

local notation "H" => S8.f0N

/-! ## Generic part -/

section Generic

variable {K : Type u} [Field K]

/-- Linearly independent rows have nonzero determinant. -/
theorem det_ne_zero_of_linearIndependent {Lf : Fin 3 → Fin 3 → K}
    (hi : LinearIndependent K Lf) : (Matrix.of Lf).det ≠ 0 := by
  have hu : IsUnit (Matrix.of Lf) := Matrix.linearIndependent_row_iff_isUnit.mp hi
  exact ((Matrix.isUnit_iff_isUnit_det _).mp hu).ne_zero

/-- (1): with zero diagonal, `Δ = a d e + b c f = det Lf ≠ 0`. -/
theorem delta_ne_zero {Lf : Fin 3 → Fin 3 → K} (hself : ∀ i, Lf i i = 0)
    (hi : LinearIndependent K Lf) :
    Lf 0 1 * Lf 1 2 * Lf 2 0 + Lf 0 2 * Lf 1 0 * Lf 2 1 ≠ 0 := by
  have h := det_ne_zero_of_linearIndependent hi
  rw [Matrix.det_fin_three] at h
  simp only [Matrix.of_apply, hself 0, hself 1, hself 2] at h
  intro h0
  apply h
  linear_combination h0

/-- The chart `x = x₁ (u, 1, t)`: the equations `f₀ + f₁ = 0` and `f₀ + f₂ = 0` become (2). -/
theorem chart_equations (h2 : (2 : K) = 0) {Lf : Fin 3 → Fin 3 → K} (hself : ∀ i, Lf i i = 0)
    {x : Fin 3 → K} {u t : K} (hx1 : x 1 ≠ 0) (hx0 : x 0 = u * x 1) (hx2 : x 2 = t * x 1)
    (h01 : fCub Lf 0 x + fCub Lf 1 x = 0) (h02 : fCub Lf 0 x + fCub Lf 2 x = 0) :
    u ^ 2 * (Lf 0 1 + Lf 0 2 * t) = Lf 1 0 * u + Lf 1 2 * t ∧
      Lf 1 0 * u + Lf 1 2 * t = t ^ 2 * (Lf 2 0 * u + Lf 2 1) := by
  simp only [fCub, dotProduct, Fin.sum_univ_three, hself 0, hself 1, hself 2] at h01 h02
  rw [hx0, hx2] at h01 h02
  have hx3 : x 1 ^ 3 ≠ 0 := pow_ne_zero 3 hx1
  have k1 : x 1 ^ 3 * (u ^ 2 * (Lf 0 1 + Lf 0 2 * t) - (Lf 1 0 * u + Lf 1 2 * t)) = 0 := by
    linear_combination h01 + (-Lf 1 0 * u * x 1 ^ 3 - Lf 1 2 * t * x 1 ^ 3) * h2
  have k2 : x 1 ^ 3 * (u ^ 2 * (Lf 0 1 + Lf 0 2 * t) - t ^ 2 * (Lf 2 0 * u + Lf 2 1)) = 0 := by
    linear_combination h02 + (-Lf 2 0 * t ^ 2 * u * x 1 ^ 3 - Lf 2 1 * t ^ 2 * x 1 ^ 3) * h2
  have e1 := sub_eq_zero.mp ((mul_eq_zero.mp k1).resolve_left hx3)
  have e2 := sub_eq_zero.mp ((mul_eq_zero.mp k2).resolve_left hx3)
  exact ⟨e1, e1.symm.trans e2⟩

/-- Equal chart coordinates mean proportional representatives. -/
theorem chart_eq_smul {x y : Fin 3 → K} (hx1 : x 1 ≠ 0) (hy1 : y 1 ≠ 0)
    (h0 : x 0 / x 1 = y 0 / y 1) (h2 : x 2 / x 1 = y 2 / y 1) : x = (x 1 / y 1) • y := by
  rw [div_eq_div_iff hx1 hy1] at h0 h2
  funext l
  simp only [Pi.smul_apply, smul_eq_mul]
  fin_cases l
  · change x 0 = x 1 / y 1 * y 0
    field_simp
    linear_combination h0
  · change x 1 = x 1 / y 1 * y 1
    field_simp
  · change x 2 = x 1 / y 1 * y 2
    field_simp
    linear_combination h2

/-- **N8, coefficient form.** Over a field with `2 = 0`, let `Lf` be linearly independent with
zero diagonal. A finite family of pairwise nonproportional points `p s` in the torus with
`f₀ + f₁ = 0` and `f₀ + f₂ = 0` has at most three members. -/
theorem torus_bound_of_coeff (h2 : (2 : K) = 0) {Lf : Fin 3 → Fin 3 → K}
    (hself : ∀ i, Lf i i = 0) (hi : LinearIndependent K Lf) {κ : Type w} (S : Finset κ)
    (p : κ → Fin 3 → K) (htor : ∀ s ∈ S, ∀ i, p s i ≠ 0)
    (h01 : ∀ s ∈ S, fCub Lf 0 (p s) + fCub Lf 1 (p s) = 0)
    (h02 : ∀ s ∈ S, fCub Lf 0 (p s) + fCub Lf 2 (p s) = 0)
    (hnp : ∀ s ∈ S, ∀ s' ∈ S, s ≠ s' → ∀ c : K, p s ≠ c • p s') : S.card ≤ 3 := by
  have hx0 : ∀ s ∈ S, p s 0 = p s 0 / p s 1 * p s 1 := fun s hs =>
    (div_mul_cancel₀ _ (htor s hs 1)).symm
  have hx2 : ∀ s ∈ S, p s 2 = p s 2 / p s 1 * p s 1 := fun s hs =>
    (div_mul_cancel₀ _ (htor s hs 1)).symm
  refine torus_bound_affine h2 (delta_ne_zero hself hi) S (fun s => p s 0 / p s 1)
    (fun s => p s 2 / p s 1) (fun s hs => div_ne_zero (htor s hs 2) (htor s hs 1))
    (fun s hs => (chart_equations h2 hself (htor s hs 1) (hx0 s hs) (hx2 s hs) (h01 s hs)
      (h02 s hs)).1)
    (fun s hs => (chart_equations h2 hself (htor s hs 1) (hx0 s hs) (hx2 s hs) (h01 s hs)
      (h02 s hs)).2) ?_
  intro s hs s' hs' hu ht
  by_contra hne
  exact hnp s hs s' hs' hne _ (chart_eq_smul (htor s hs 1) (htor s' hs' 1) hu ht)

/-- **N8 (`torus_bound`).** For data of G8 with linearly independent linear forms, `f₀ + f₁`
and `f₀ + f₂` have at most three common zeros in the torus, counted as pairwise nonproportional
representatives. -/
theorem torus_bound (h2 : (2 : K) = 0) {ι : Type v} {m μ Lf : Fin 3 → Fin 3 → K}
    {nrm : ι → Fin 3 → K} {Om exc reg dfc : Finset ι}
    (h : CubicData m μ Lf nrm Om exc reg dfc) (hi : LinearIndependent K Lf) {κ : Type w}
    (S : Finset κ) (p : κ → Fin 3 → K) (htor : ∀ s ∈ S, ∀ i, p s i ≠ 0)
    (h01 : ∀ s ∈ S, fCub Lf 0 (p s) + fCub Lf 1 (p s) = 0)
    (h02 : ∀ s ∈ S, fCub Lf 0 (p s) + fCub Lf 2 (p s) = 0)
    (hnp : ∀ s ∈ S, ∀ s' ∈ S, s ≠ s' → ∀ c : K, p s ≠ c • p s') : S.card ≤ 3 :=
  torus_bound_of_coeff h2 h.coeff_self hi S p htor h01 h02 hnp

/-- `torus_bound` with the characteristic as an instance. -/
theorem torus_bound_charP [CharP K 2] {ι : Type v} {m μ Lf : Fin 3 → Fin 3 → K}
    {nrm : ι → Fin 3 → K} {Om exc reg dfc : Finset ι}
    (h : CubicData m μ Lf nrm Om exc reg dfc) (hi : LinearIndependent K Lf) {κ : Type w}
    (S : Finset κ) (p : κ → Fin 3 → K) (htor : ∀ s ∈ S, ∀ i, p s i ≠ 0)
    (h01 : ∀ s ∈ S, fCub Lf 0 (p s) + fCub Lf 1 (p s) = 0)
    (h02 : ∀ s ∈ S, fCub Lf 0 (p s) + fCub Lf 2 (p s) = 0)
    (hnp : ∀ s ∈ S, ∀ s' ∈ S, s ≠ s' → ∀ c : K, p s ≠ c • p s') : S.card ≤ 3 :=
  torus_bound (by exact_mod_cast CharP.cast_eq_zero K 2) h hi S p htor h01 h02 hnp

/-- Nonproportional vectors have nonproportional coordinates in a basis. -/
theorem RootBasis.rootCrd_nonprop {m μ : Fin 3 → Fin 3 → K} (hb : RootBasis m μ)
    {v w : Fin 3 → K} (h : ∀ c : K, v ≠ c • w) (c : K) : rootCrd μ v ≠ c • rootCrd μ w := by
  intro e
  apply h c
  have h0 : rootCrd μ (v - c • w) = 0 := by
    funext i
    have ei := congrFun e i
    simp only [rootCrd, Pi.smul_apply, smul_eq_mul] at ei
    simp only [rootCrd, dotProduct_sub, dotProduct_smul, smul_eq_mul, ei, sub_self,
      Pi.zero_apply]
  exact sub_eq_zero.mp (hb.eq_zero_of_rootCrd h0)

/-- **Connection, generic.** If the points `nrm t` (`t ∈ dfc`) are pairwise nonproportional,
then `|dfc| ≤ 3`; with `5 ≤ |dfc|` this is a contradiction. -/
theorem CubicData.dfc_card_le_three (h2 : (2 : K) = 0) {ι : Type v}
    {m μ Lf : Fin 3 → Fin 3 → K} {nrm : ι → Fin 3 → K} {Om exc reg dfc : Finset ι}
    (h : CubicData m μ Lf nrm Om exc reg dfc) (hi : LinearIndependent K Lf)
    (hnp : ∀ t ∈ dfc, ∀ t' ∈ dfc, t ≠ t' → ∀ c : K, nrm t ≠ c • nrm t') : dfc.card ≤ 3 := by
  refine torus_bound h2 h hi dfc (fun t => rootCrd μ (nrm t)) (fun t ht i => h.crd_ne_zero ht i)
    ?_ ?_ ?_
  · intro t ht
    obtain ⟨c, -, hv⟩ := h.def_val t ht
    rw [hv 0, hv 1]
    linear_combination c * h2
  · intro t ht
    obtain ⟨c, -, hv⟩ := h.def_val t ht
    rw [hv 0, hv 2]
    linear_combination c * h2
  · intro t ht t' ht' hne c
    exact h.basis.rootCrd_nonprop (hnp t ht t' ht' hne) c

/-- **Connection, generic.** Independent linear forms contradict `5 ≤ |dfc|` when the points of
`dfc` are pairwise nonproportional. -/
theorem CubicData.false_of_independent (h2 : (2 : K) = 0) {ι : Type v}
    {m μ Lf : Fin 3 → Fin 3 → K} {nrm : ι → Fin 3 → K} {Om exc reg dfc : Finset ι}
    (h : CubicData m μ Lf nrm Om exc reg dfc) (hi : LinearIndependent K Lf)
    (hnp : ∀ t ∈ dfc, ∀ t' ∈ dfc, t ≠ t' → ∀ c : K, nrm t ≠ c • nrm t') : False := by
  have h3 := h.dfc_card_le_three h2 hi hnp
  have h5 := h.card_dfc
  omega

end Generic

/-! ## The frame -/

section Nine

variable {k : Type u} [Field k]
variable {alg : BilinearAlgorithm k 3 2 9 44} {M : BilinearAlgorithm (RatFunc k) 3 2 9 44}

local notation "F" => RatFunc k
local notation "E" => AlgebraicClosure (RatFunc k)

variable {f : Fin 3 → H M}

section CharTwo

variable [CharP k 2]

/-- Item 31 in the frame: for any data of G8 at the normals of `Ω` over the algebraic closure
with linearly independent linear forms, at most three defective normals. -/
theorem defective_card_le_three (hA : CaseA alg M) (hf : DiagWitness M f)
    {m μ Lf : Fin 3 → Fin 3 → E} {exc reg dfc : Finset (Fin 44)}
    (h : CubicData m μ Lf (fun t => liftV (normal M t)) (Om M) exc reg dfc)
    (hi : LinearIndependent E Lf) : dfc.card ≤ 3 :=
  h.dfc_card_le_three two_eq_zero_closure hi fun _ ht _ ht' hne c =>
    liftV_normal_nonprop hA hf (h.dfc_sub ht') (h.dfc_sub ht) (Ne.symm hne) c

/-- **Item 31 (independent branch) and the end of profile A in the frame.** Items 29–30
(`outer_cubics_independent_exists`) and the torus bound contradict `CaseA` with a diagonal
witness. -/
theorem caseA_contradiction (hA : CaseA alg M) (hf : DiagWitness M f) : False := by
  obtain ⟨m, μ, Lf, h, hi⟩ := outer_cubics_independent_exists hA hf
  have h3 := defective_card_le_three hA hf h hi
  have h5 := h.card_dfc
  omega

end CharTwo

end Nine

end YangBounds.Rigid

#print axioms YangBounds.Rigid.det_ne_zero_of_linearIndependent
#print axioms YangBounds.Rigid.delta_ne_zero
#print axioms YangBounds.Rigid.chart_equations
#print axioms YangBounds.Rigid.chart_eq_smul
#print axioms YangBounds.Rigid.torus_bound_of_coeff
#print axioms YangBounds.Rigid.torus_bound
#print axioms YangBounds.Rigid.torus_bound_charP
#print axioms YangBounds.Rigid.RootBasis.rootCrd_nonprop
#print axioms YangBounds.Rigid.CubicData.dfc_card_le_three
#print axioms YangBounds.Rigid.CubicData.false_of_independent
#print axioms YangBounds.Rigid.defective_card_le_three
#print axioms YangBounds.Rigid.caseA_contradiction
