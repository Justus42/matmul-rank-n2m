module

public import YangBounds.RigidFrameA
public import YangBounds.SlopeQuadraticReturn
public import Mathlib.LinearAlgebra.CrossProduct

@[expose] public section

set_option linter.unusedSimpArgs false

/-! # Profile A for ⟨3,2,9⟩: formal evaluation and the diagonal witness (items 5–6)

Item 5 identifies the images of the formal evaluation maps of forms with coefficients in
`H`: degree one gives `J` bijectively (so every basis of `H` gives the basis `aᵢhⱼ` of `J`),
degree two gives `S = J·P₁` with a one-dimensional kernel, degree three gives `K″`.
Item 6 (characteristic 2) produces a nonzero `f ∈ H³` with `Σ aᵢ² fᵢ = 0` everywhere and
`Σ bᵢ² fᵢ = 0` on `Ω`; at every `t ∈ Ω` the value `f(t)` is a multiple of the square of the
normal `a(t) × b(t)`. -/

noncomputable section

namespace YangBounds.Rigid

open S4BedingterAusschluss K327 Fam Fam3 Module
open Slope Slope.Brent
open Matrix

universe u

local notation "J" => S4BedingterAusschluss.Jspace
local notation "H" => S8.f0N

/-! ## Item 5: the formal evaluation maps -/

section Eval

variable {K : Type u} [Field K] {m r : ℕ}

local notation "V" => (Fin r → K)

variable (M : BilinearAlgorithm K 3 2 m r)

/-- Formal evaluation of linear forms `Σ xᵢ Xᵢ` with coefficients in `H` at the points `a(t)`. -/
def ev1 : (Fin 3 → H M) →ₗ[K] V where
  toFun x := aVec M 0 * (x 0 : V) + aVec M 1 * (x 1 : V) + aVec M 2 * (x 2 : V)
  map_add' x y := by
    funext t
    simp only [Pi.add_apply, Submodule.coe_add, Pi.mul_apply]
    ring
  map_smul' c x := by
    funext t
    simp only [Pi.smul_apply, Submodule.coe_smul, Pi.add_apply, Pi.mul_apply, smul_eq_mul,
      RingHom.id_apply]
    ring

theorem ev1_apply (x : Fin 3 → H M) :
    ev1 M x = aVec M 0 * (x 0 : V) + aVec M 1 * (x 1 : V) + aVec M 2 * (x 2 : V) := rfl

/-- Formal evaluation of quadratic forms: the existing `quadraticEval` on `H⁶`, with the
monomials in the order `X₀², X₀X₁, X₀X₂, X₁², X₁X₂, X₂²`. -/
abbrev ev2 : (Fin 6 → H M) →ₗ[K] V := quadraticEval M (H M).subtype

/-- Formal evaluation of cubic forms with coefficients in `H`, monomials in the order
`X₀³, X₀²X₁, X₀²X₂, X₀X₁², X₀X₁X₂, X₀X₂², X₁³, X₁²X₂, X₁X₂², X₂³` (`X₀ ↦ 1`). -/
def ev3 : (Fin 10 → H M) →ₗ[K] V where
  toFun x := (x 0 : V) + aVec M 1 * (x 1 : V) + aVec M 2 * (x 2 : V) +
    aVec M 1 * aVec M 1 * (x 3 : V) + aVec M 1 * aVec M 2 * (x 4 : V) +
    aVec M 2 * aVec M 2 * (x 5 : V) + aVec M 1 * aVec M 1 * aVec M 1 * (x 6 : V) +
    aVec M 1 * aVec M 1 * aVec M 2 * (x 7 : V) + aVec M 1 * aVec M 2 * aVec M 2 * (x 8 : V) +
    aVec M 2 * aVec M 2 * aVec M 2 * (x 9 : V)
  map_add' x y := by
    funext t
    simp only [Pi.add_apply, Submodule.coe_add, Pi.mul_apply]
    ring
  map_smul' c x := by
    funext t
    simp only [Pi.smul_apply, Submodule.coe_smul, Pi.add_apply, Pi.mul_apply, smul_eq_mul,
      RingHom.id_apply]
    ring

theorem ev3_apply (x : Fin 10 → H M) :
    ev3 M x = (x 0 : V) + aVec M 1 * (x 1 : V) + aVec M 2 * (x 2 : V) +
      aVec M 1 * aVec M 1 * (x 3 : V) + aVec M 1 * aVec M 2 * (x 4 : V) +
      aVec M 2 * aVec M 2 * (x 5 : V) + aVec M 1 * aVec M 1 * aVec M 1 * (x 6 : V) +
      aVec M 1 * aVec M 1 * aVec M 2 * (x 7 : V) + aVec M 1 * aVec M 2 * aVec M 2 * (x 8 : V) +
      aVec M 2 * aVec M 2 * aVec M 2 * (x 9 : V) := rfl

theorem ev2_apply (x : Fin 6 → H M) :
    ev2 M x = (x 0 : V) + aVec M 1 * (x 1 : V) + aVec M 2 * (x 2 : V) +
      aVec M 1 * aVec M 1 * (x 3 : V) + aVec M 1 * aVec M 2 * (x 4 : V) +
      aVec M 2 * aVec M 2 * (x 5 : V) :=
  quadraticEval_H_apply M x

/-- `ev₁` lands in `J` (needs (SC)). -/
theorem ev1_mem_J (hs : Scaled M) (x : Fin 3 → H M) : ev1 M x ∈ J M :=
  add_mem (add_mem (a_mul_H_mem_J M hs 0 (x 0)) (a_mul_H_mem_J M hs 1 (x 1)))
    (a_mul_H_mem_J M hs 2 (x 2))

/-- `ev₁` with codomain `J`. -/
def evOneToJ (hs : Scaled M) : (Fin 3 → H M) →ₗ[K] J M :=
  LinearMap.codRestrict (J M) (ev1 M) (ev1_mem_J M hs)

@[simp] theorem evOneToJ_apply (hs : Scaled M) (x : Fin 3 → H M) :
    (evOneToJ M hs x : V) = ev1 M x := rfl

/-- The image of cubic evaluation is `HP₂·P₁`, over every field and without hypotheses. -/
theorem range_ev3 : LinearMap.range (ev3 M) = subP1 M (HP2 M) := by
  apply le_antisymm
  · rintro _ ⟨x, rfl⟩
    have hq (y : Fin 6 → H M) : ev2 M y ∈ subP1 M (HP2 M) :=
      Submodule.mem_sup_left (Submodule.mem_sup_left ⟨y, rfl⟩)
    have hq1 (y : Fin 6 → H M) : aVec M 1 * ev2 M y ∈ subP1 M (HP2 M) :=
      Submodule.mem_sup_left (Submodule.mem_sup_right ⟨_, ⟨y, rfl⟩, rfl⟩)
    have hq2 (y : Fin 6 → H M) : aVec M 2 * ev2 M y ∈ subP1 M (HP2 M) :=
      Submodule.mem_sup_right ⟨_, ⟨y, rfl⟩, rfl⟩
    have e1 := hq ![x 0, x 1, x 2, x 3, x 4, x 5]
    have e2 := hq1 ![0, 0, 0, x 6, x 7, x 8]
    have e3 := hq2 ![0, 0, 0, 0, 0, x 9]
    have hsum := add_mem (add_mem e1 e2) e3
    convert hsum using 1
    rw [ev3_apply, ev2_apply, ev2_apply, ev2_apply]
    funext t
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.cons_val,
      Matrix.vecHead, Matrix.vecTail, Function.comp_apply, Fin.succ_zero_eq_one, Submodule.coe_zero, Pi.add_apply, Pi.mul_apply, Pi.zero_apply]
    ring
  · refine sup_le (sup_le ?_ ?_) ?_
    · rintro _ ⟨y, rfl⟩
      refine ⟨![y 0, y 1, y 2, y 3, y 4, y 5, 0, 0, 0, 0], ?_⟩
      rw [ev3_apply, ev2_apply]
      funext t
      simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.cons_val,
      Matrix.vecHead, Matrix.vecTail, Function.comp_apply, Fin.succ_zero_eq_one, Submodule.coe_zero, Pi.add_apply, Pi.mul_apply, Pi.zero_apply]
      ring
    · rintro _ ⟨_, ⟨y, rfl⟩, rfl⟩
      refine ⟨![0, y 0, 0, y 1, y 2, 0, y 3, y 4, y 5, 0], ?_⟩
      rw [ev3_apply, LinearMap.mulLeft_apply, ev2_apply]
      funext t
      simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.cons_val,
      Matrix.vecHead, Matrix.vecTail, Function.comp_apply, Fin.succ_zero_eq_one, Submodule.coe_zero, Pi.add_apply, Pi.mul_apply, Pi.zero_apply]
      ring
    · rintro _ ⟨_, ⟨y, rfl⟩, rfl⟩
      refine ⟨![0, 0, y 0, 0, y 1, y 2, 0, y 3, y 4, y 5], ?_⟩
      rw [ev3_apply, LinearMap.mulLeft_apply, ev2_apply]
      funext t
      simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.cons_val,
      Matrix.vecHead, Matrix.vecTail, Function.comp_apply, Fin.succ_zero_eq_one, Submodule.coe_zero, Pi.add_apply, Pi.mul_apply, Pi.zero_apply]
      ring

/-- The three formal multiples `Xⱼ · (Σ xᵢ Xᵢ)` of a linear form, as quadratic forms. -/
def formalMultiples (x : Fin 3 → H M) : (Fin 3 → K) →ₗ[K] (Fin 6 → H M) where
  toFun c := ![c 0 • x 0, c 0 • x 1 + c 1 • x 0, c 0 • x 2 + c 2 • x 0,
    c 1 • x 1, c 1 • x 2 + c 2 • x 1, c 2 • x 2]
  map_add' c c' := by
    funext i
    fin_cases i <;> simp [add_smul] <;> abel
  map_smul' a c := by
    funext i
    fin_cases i <;> simp [mul_smul, smul_add]

/-- A linear relation `ev₁ x = 0` gives three relations of degree two. -/
theorem formalMultiples_mem_ker (hs : Scaled M) {x : Fin 3 → H M} (hx : ev1 M x = 0)
    (c : Fin 3 → K) : formalMultiples M x c ∈ LinearMap.ker (ev2 M) := by
  have ha0 : aVec M 0 = 1 := basics_aVec_zero M hs
  rw [ev1_apply, ha0] at hx
  rw [LinearMap.mem_ker, ev2_apply]
  funext t
  have h := congrFun hx t
  simp only [formalMultiples, LinearMap.coe_mk, AddHom.coe_mk, Matrix.cons_val_zero,
    Matrix.cons_val_one, Matrix.cons_val_two, Matrix.cons_val, Matrix.vecHead, Matrix.vecTail,
    Function.comp_apply, Fin.succ_zero_eq_one, Submodule.coe_add,
    Submodule.coe_smul, Pi.add_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul, Pi.one_apply,
    Pi.zero_apply] at h ⊢
  linear_combination (c 0 + c 1 * aVec M 1 t + c 2 * aVec M 2 t) * h

/-- For `x ≠ 0` the three formal multiples are linearly independent. -/
theorem formalMultiples_injective {x : Fin 3 → H M} (hx : x ≠ 0) :
    Function.Injective (formalMultiples M x) := by
  rw [← LinearMap.ker_eq_bot, Submodule.eq_bot_iff]
  intro c hc
  rw [LinearMap.mem_ker] at hc
  have e (i : Fin 6) := congrFun hc i
  simp only [formalMultiples, LinearMap.coe_mk, AddHom.coe_mk, Pi.zero_apply] at e
  have e0 := e 0
  have e1 := e 1
  have e2 := e 2
  have e3 := e 3
  have e4 := e 4
  have e5 := e 5
  simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
    Matrix.cons_val, Matrix.vecHead, Matrix.vecTail, Function.comp_apply,
    Fin.succ_zero_eq_one] at e0 e1 e2 e3 e4 e5
  have hx' : ¬ (x 0 = 0 ∧ x 1 = 0 ∧ x 2 = 0) := by
    rintro ⟨h0, h1, h2⟩
    apply hx
    funext i
    fin_cases i
    · exact h0
    · exact h1
    · exact h2
  have c0 : c 0 = 0 := by
    by_contra hc0
    have h0 : x 0 = 0 := (smul_eq_zero.mp e0).resolve_left hc0
    rw [h0, smul_zero, add_zero] at e1 e2
    exact hx' ⟨h0, (smul_eq_zero.mp e1).resolve_left hc0, (smul_eq_zero.mp e2).resolve_left hc0⟩
  rw [c0, zero_smul, zero_add] at e1 e2
  have c1 : c 1 = 0 := by
    by_contra hc1
    have h0 : x 0 = 0 := (smul_eq_zero.mp e1).resolve_left hc1
    have h1 : x 1 = 0 := (smul_eq_zero.mp e3).resolve_left hc1
    rw [h1, smul_zero, add_zero] at e4
    exact hx' ⟨h0, h1, (smul_eq_zero.mp e4).resolve_left hc1⟩
  rw [c1, zero_smul, zero_add] at e4
  have c2 : c 2 = 0 := by
    by_contra hc2
    exact hx' ⟨(smul_eq_zero.mp e2).resolve_left hc2, (smul_eq_zero.mp e4).resolve_left hc2,
      (smul_eq_zero.mp e5).resolve_left hc2⟩
  funext i
  fin_cases i
  · exact c0
  · exact c1
  · exact c2

/-- If the quadratic kernel has dimension at most two, `ev₁` is injective. -/
theorem ev1_injective (hs : Scaled M) (hk : finrank K (LinearMap.ker (ev2 M)) < 3) :
    Function.Injective (ev1 M) := by
  rw [← LinearMap.ker_eq_bot, Submodule.eq_bot_iff]
  intro x hx
  by_contra hx0
  rw [LinearMap.mem_ker] at hx
  let φ : (Fin 3 → K) →ₗ[K] LinearMap.ker (ev2 M) :=
    LinearMap.codRestrict _ (formalMultiples M x) (formalMultiples_mem_ker M hs hx)
  have hφ : Function.Injective φ := by
    intro c c' h
    exact formalMultiples_injective M hx0 (congrArg Subtype.val h)
  have := LinearMap.finrank_le_finrank_of_injective hφ
  simp at this
  omega

/-- A basis of `H` and a bijective `ev₁` give the basis `aᵢhⱼ` of `J`. -/
theorem exists_J_basis (hs : Scaled M) (hbij : Function.Bijective (evOneToJ M hs))
    {ι : Type*} [Fintype ι] [DecidableEq ι] (b : Basis ι K (H M)) :
    ∃ B : Basis (Fin 3 × ι) K (J M), ∀ i j, (B (i, j) : V) = aVec M i * (b j : V) := by
  let e := LinearEquiv.ofBijective (evOneToJ M hs) hbij
  refine ⟨((Pi.basis fun _ : Fin 3 => b).map e).reindex (Equiv.sigmaEquivProd _ _), ?_⟩
  intro i j
  rw [Basis.reindex_apply, Basis.map_apply]
  have hsym : (Equiv.sigmaEquivProd (Fin 3) ι).symm (i, j) = ⟨i, j⟩ := rfl
  rw [hsym, Pi.basis_apply]
  change ev1 M (Pi.single i (b j)) = _
  rw [ev1_apply]
  fin_cases i <;> simp

end Eval

section EvalNine

variable {k : Type u} [Field k]
variable {alg : BilinearAlgorithm k 3 2 9 44} {M : BilinearAlgorithm (RatFunc k) 3 2 9 44}

local notation "F" => RatFunc k

/-- `η = 0` once the first errors on `E` vanish. -/
theorem eta_eq_zero (hEE : EE M = ⊥) : eta M = 0 := by
  unfold eta EEOm
  rw [hEE, Submodule.map_bot, bot_inf_eq, finrank_bot]

/-- `HE = ⊤` makes `E⁶` everything. -/
theorem Epow_eq_top (hHE : HE M = ⊤) : Epow M = ⊤ := by
  rw [eq_top_iff]
  intro x _
  rw [mem_Epow]
  intro b
  have : x b ∈ HE M := hHE ▸ Submodule.mem_top
  exact this

/-- Under `CaseA`: the quadratic kernel is `K₂(E)`. -/
theorem ker_ev2_eq_K2E (hA : CaseA alg M) : LinearMap.ker (ev2 M) = K2E M := by
  rw [K2E, Epow_eq_top (pi_on_parts hA).1, top_inf_eq]

/-- Item 5, the quadratic part: `HP₂ = S` and the quadratic kernel is one-dimensional. -/
theorem quadratic_spaces (hA : CaseA alg M) :
    HP2 M = subP1 M (J M) ∧ finrank F (LinearMap.ker (ev2 M)) = 1 := by
  obtain ⟨hbE, hEE, -⟩ := quadratic_budgets hA
  obtain ⟨hHE, -⟩ := pi_on_parts hA
  obtain ⟨-, hdims⟩ := frame_dims hA
  simp only [Prod.mk.injEq] at hdims
  obtain ⟨hS, -, hH, -, -, -⟩ := hdims
  have h6 := six_E_le M
  have hkc := kernel_count M hA.scaled
  rw [hbE, eta_eq_zero hEE, hA.hStar_eq, hA.s_eq] at hkc
  rw [hHE, finrank_top, hH] at h6
  have hle := HP2_le_S M hA.scaled
  have hdimHP2 : finrank F (HP2 M) = 17 := by
    have := Submodule.finrank_mono hle
    omega
  have hHP2 : HP2 M = subP1 M (J M) := Submodule.eq_of_le_of_finrank_eq hle (by omega)
  refine ⟨hHP2, ?_⟩
  have hrn := LinearMap.finrank_range_add_finrank_ker (ev2 M)
  have hdom : finrank F (Fin 6 → H M) = 18 := by
    rw [Module.finrank_pi_fintype]
    simp [hH]
  change finrank F (HP2 M) + _ = _ at hrn
  omega

/-- Item 5. `range ev₂ = S`, `dim ker ev₂ = 1`, `ev₁ : H³ → J` is bijective and
`range ev₃ = C = K″`. -/
theorem eval_spaces (hA : CaseA alg M) :
    LinearMap.range (ev2 M) = subP1 M (J M) ∧ finrank F (LinearMap.ker (ev2 M)) = 1 ∧
      Function.Bijective (evOneToJ M hA.scaled) ∧ LinearMap.range (ev3 M) = Kpp M := by
  obtain ⟨hHP2, hker⟩ := quadratic_spaces hA
  obtain ⟨hS, hdims⟩ := frame_dims hA
  simp only [Prod.mk.injEq] at hdims
  obtain ⟨-, hJ, hH, -, -, -⟩ := hdims
  refine ⟨hHP2, hker, ?_, ?_⟩
  · have hinj : Function.Injective (evOneToJ M hA.scaled) := by
      intro x y hxy
      exact ev1_injective M hA.scaled (by omega) (congrArg Subtype.val hxy)
    refine ⟨hinj, ?_⟩
    rw [← LinearMap.injective_iff_surjective_of_finrank_eq_finrank]
    · exact hinj
    · rw [Module.finrank_pi_fintype, hJ]
      simp [hH]
  · rw [range_ev3, hHP2, hS]
    rfl

/-- Item 5, the basis statement: every basis `h` of `H` gives the basis `aᵢhⱼ` of `J`. -/
theorem J_basis_of_H_basis (hA : CaseA alg M) {ι : Type*} [Fintype ι] [DecidableEq ι]
    (b : Basis ι F (H M)) :
    ∃ B : Basis (Fin 3 × ι) F (J M), ∀ i j, (B (i, j) : Fin 44 → F) = aVec M i * (b j : _) :=
  exists_J_basis M hA.scaled (eval_spaces hA).2.2.1 b

end EvalNine

/-! ## Item 6: the diagonal witness and the normal form -/

section Normal

variable {K : Type u} [Field K] {m r : ℕ}

local notation "V" => (Fin r → K)

variable (M : BilinearAlgorithm K 3 2 m r)

/-- The left point `a(t) = (a₀(t), a₁(t), a₂(t))`. -/
def aPt (t : Fin r) : Fin 3 → K := fun i => aVec M i t

/-- The second left column `b(t) = (b₀(t), b₁(t), b₂(t))`. -/
def bPt (t : Fin r) : Fin 3 → K := fun i => bVec M i t

/-- The normal `n(t) = a(t) × b(t)`. -/
def normal (t : Fin r) : Fin 3 → K := crossProduct (aPt M t) (bPt M t)

/-- Coordinatewise square. -/
def sqVec (v : Fin 3 → K) : Fin 3 → K := v * v

/-- The values `f(t) = (f₀(t), f₁(t), f₂(t))` of a triple `f ∈ H³`. -/
def vals (f : Fin 3 → H M) (t : Fin r) : Fin 3 → K := fun i => (f i : V) t

/-- The two diagonal relations: `Σ aᵢ² fᵢ = 0` at every site, `Σ bᵢ² fᵢ = 0` on `Ω`. -/
def DiagZeros (f : Fin 3 → H M) : Prop :=
  (∀ t, sqVec (aPt M t) ⬝ᵥ vals M f t = 0) ∧ ∀ t ∈ Om M, sqVec (bPt M t) ⬝ᵥ vals M f t = 0

/-- In characteristic 2 the square of a cross product is the cross product of the squares. -/
theorem sqVec_cross (hTwo : (2 : K) = 0) (u w : Fin 3 → K) :
    sqVec (crossProduct u w) = crossProduct (sqVec u) (sqVec w) := by
  funext i
  simp only [sqVec, cross_apply, Pi.mul_apply]
  fin_cases i <;> simp
  · linear_combination (u 2 * w 1 * (u 2 * w 1) - u 1 * w 2 * (u 2 * w 1)) * hTwo
  · linear_combination (u 0 * w 2 * (u 0 * w 2) - u 2 * w 0 * (u 0 * w 2)) * hTwo
  · linear_combination (u 1 * w 0 * (u 1 * w 0) - u 0 * w 1 * (u 1 * w 0)) * hTwo

/-- On `Ω` the normal does not vanish (needs (SC)). -/
theorem normal_ne_zero (hs : Scaled M) {t : Fin r} (ht : t ∈ Om M) : normal M t ≠ 0 := by
  obtain ⟨-, -, -, hrk12, hrk1⟩ := scaled_basics_gen M hs
  have ha0 : aVec M 0 = 1 := basics_aVec_zero M hs
  have h2 := satzG_mem_Om.mp ht
  intro hn
  have hc : cVec M 1 t = 0 ∧ cVec M 2 t = 0 := by
    have e1 := congrFun hn 1
    have e2 := congrFun hn 2
    simp only [normal, aPt, bPt, cross_apply, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.cons_val_zero, Matrix.cons_val, Matrix.vecHead, Matrix.vecTail, Function.comp_apply,
      Fin.succ_zero_eq_one, Pi.zero_apply] at e1 e2
    have ha0t : aVec M 0 t = 1 := by rw [ha0]; rfl
    rw [ha0t] at e1 e2
    simp only [cVec, Pi.sub_apply, Pi.mul_apply]
    constructor
    · linear_combination e2
    · linear_combination -e1
  have := (hrk1 t).mpr hc
  omega

/-- A vector orthogonal to `u` and `w`, with `u × w ≠ 0`, is a multiple of `u × w`. -/
theorem eq_smul_cross_of_dot (u w x : Fin 3 → K) (hn : crossProduct u w ≠ 0)
    (hu : u ⬝ᵥ x = 0) (hw : w ⬝ᵥ x = 0) : ∃ c : K, x = c • crossProduct u w := by
  have hcc : crossProduct (crossProduct u w) x = 0 := by
    rw [cross_cross_eq_smul_sub_smul, hu, hw, zero_smul, zero_smul, sub_zero]
  have hdep : ¬ LinearIndependent K ![crossProduct u w, x] :=
    fun h => (crossProduct_ne_zero_iff_linearIndependent.mpr h) hcc
  rw [LinearIndependent.pair_iff' hn] at hdep
  simp only [not_forall, not_not] at hdep
  obtain ⟨c, hc⟩ := hdep
  exact ⟨c, hc.symm⟩

/-- The normal form: in characteristic 2, under (SC), a triple with both diagonal relations has
`f(t) = c · n(t)^[2]` at every `t ∈ Ω`. -/
theorem vals_eq_smul_sq_normal (hTwo : (2 : K) = 0) (hs : Scaled M) {f : Fin 3 → H M}
    (hf : DiagZeros M f) {t : Fin r} (ht : t ∈ Om M) :
    ∃ c : K, vals M f t = c • sqVec (normal M t) := by
  have hsq : sqVec (normal M t) = crossProduct (sqVec (aPt M t)) (sqVec (bPt M t)) :=
    sqVec_cross hTwo _ _
  have hne : sqVec (normal M t) ≠ 0 := by
    intro h0
    apply normal_ne_zero M hs ht
    funext i
    have := congrFun h0 i
    simp only [sqVec, Pi.mul_apply, Pi.zero_apply, mul_self_eq_zero] at this
    exact this
  rw [hsq] at hne ⊢
  exact eq_smul_cross_of_dot _ _ _ hne (hf.1 t) (hf.2 t ht)

end Normal

section WitnessDef

variable {k : Type u} [Field k]

local notation "F" => RatFunc k

/-- The diagonal quadratic form `f₀X₀² + f₁X₁² + f₂X₂²` in the coordinates of `ev₂`. -/
def diagLift {M : BilinearAlgorithm (RatFunc k) 3 2 9 44} (f : Fin 3 → H M) : Fin 6 → H M := ![f 0, 0, 0, f 1, 0, f 2]

/-- The diagonal witness of item 6, exported for item 7. Besides the three requirements of the
plan (`f ≠ 0`, the diagonal relations, the normal form on `Ω`) it records that the diagonal
quadratic form of `f` spans the quadratic kernel. -/
structure DiagWitness (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) (f : Fin 3 → H M) :
    Prop where
  ne_zero : f ≠ 0
  diagZeros : DiagZeros M f
  normal_form : ∀ t ∈ Om M, ∃ c : F, vals M f t = c • sqVec (normal M t)
  ker_eq : LinearMap.ker (ev2 M) = F ∙ diagLift f

end WitnessDef

section WitnessNine

variable {k : Type u} [Field k] [CharP k 2]
variable {alg : BilinearAlgorithm k 3 2 9 44} {M : BilinearAlgorithm (RatFunc k) 3 2 9 44}

local notation "F" => RatFunc k
local notation "V" => (Fin 44 → RatFunc k)

theorem two_eq_zero_ratFunc : (2 : RatFunc k) = 0 := CharTwo.two_eq_zero

/-- Item 6. Under `CaseA` in characteristic 2 a diagonal witness exists. -/
theorem diagonal_witness (hA : CaseA alg M) : ∃ f : Fin 3 → H M, DiagWitness M f := by
  classical
  have hTwo : (2 : F) = 0 := two_eq_zero_ratFunc
  have hs := hA.scaled
  have ha0 : aVec M 0 = 1 := basics_aVec_zero M hs
  obtain ⟨-, hker1⟩ := quadratic_spaces hA
  obtain ⟨-, hEE, -⟩ := quadratic_budgets hA
  have hU := hA.brentU_eq_zero
  have hQ := hA.brentQ_eq_zero
  have hdir : ∀ l, directionalU M l = 0 := fun l =>
    (zero_brent_directional M hs hU hQ l).1
  have huH : ∀ (l : Fin 2 → F) (h : H M), uOnH M l h = 0 := by
    intro l h
    simp [uOnH, hdir l]
  -- a nonzero element of the quadratic kernel
  have hne : LinearMap.ker (ev2 M) ≠ ⊥ := by
    intro h
    rw [h, finrank_bot] at hker1
    exact zero_ne_one hker1
  obtain ⟨x, hxk, hx0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hne
  have hx : x ∈ K2E M := ker_ev2_eq_K2E hA ▸ hxk
  have hrow : rowErr M x = 0 := by
    funext i
    have := rowErr_mem_EE (Submodule.mem_inf.mp hx).1 i
    rw [hEE] at this
    exact (Submodule.mem_bot _).mp this
  have hY : onSet (Yset M) (brentU M ⟨_, triJ_mem hs hx⟩) = 0 := by
    rw [hU]
    simp
  obtain ⟨hDE, z1, z2, z4⟩ := witness_kernel_diag hA.moves hs hTwo hx hrow hY
  set f := diagPart M x with hfdef
  have hxeq : x = diagLift f := by
    funext i
    fin_cases i
    · rfl
    · change x 1 = 0
      exact Subtype.ext z1
    · change x 2 = 0
      exact Subtype.ext z2
    · rfl
    · change x 4 = 0
      exact Subtype.ext z4
    · rfl
  have hfne : f ≠ 0 := by
    intro h
    apply hx0
    rw [hxeq, h]
    funext i
    fin_cases i <;> rfl
  have hdiag := (mem_DE.mp hDE).1
  rw [diagEval_apply] at hdiag
  have hJ30 : jDiag M f ∈ J30 M := by
    refine (mem_J30 M).mpr ⟨fun i => ?_, ?_⟩
    · fin_cases i
      · simpa [jDiag, ha0] using a_mul_H_mem_J M hs 0 (f 0)
      · exact a_mul_H_mem_J M hs 1 (f 1)
      · exact a_mul_H_mem_J M hs 2 (f 2)
    · simp only [jDiag, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
        Matrix.vecHead, Matrix.vecTail, Function.comp_apply, Fin.succ_zero_eq_one]
      linear_combination hdiag
  have hHE := (pi_on_parts hA).1
  have hE0 (i : Fin 3) : f i ∈ E0 M :=
    Submodule.mem_inf.mpr ⟨Submodule.mem_inf.mpr ⟨hHE ▸ Submodule.mem_top, huH _ _⟩, huH _ _⟩
  have hD0 : f ∈ D0 M :=
    mem_D0.mpr ⟨mem_DEprime.mpr ⟨hDE, huH _ _, huH _ _, hJ30, by rw [hU]; rfl⟩, hE0⟩
  have hZ : DiagZeros M f := by
    constructor
    · intro t
      have h := congrFun hdiag t
      have ha0t : aVec M 0 t = 1 := by rw [ha0]; rfl
      simp only [Pi.add_apply, Pi.mul_apply, Pi.zero_apply] at h
      simp only [sqVec, aPt, vals, dotProduct, Fin.sum_univ_three, Pi.mul_apply, ha0t]
      linear_combination h
    · intro t ht
      have hw := w_omega hA.moves hTwo hD0 hJ30 ht
      rw [hQ] at hw
      simp only [LinearMap.zero_apply, Pi.zero_apply] at hw
      simp only [sqVec, bPt, vals, dotProduct, Fin.sum_univ_three, Pi.mul_apply]
      linear_combination -hw
  refine ⟨f, hfne, hZ, fun t ht => vals_eq_smul_sq_normal M hTwo hs hZ ht, ?_⟩
  have hl0 : diagLift f ≠ 0 := hxeq ▸ hx0
  symm
  apply Submodule.eq_of_le_of_finrank_eq
  · rw [Submodule.span_singleton_le_iff_mem]
    exact hxeq ▸ hxk
  · rw [finrank_span_singleton hl0, hker1]

/-- Item 6 in the form of the plan: `f ≠ 0`, `DiagZeros f` and the normal form on `Ω`. -/
theorem diagonal_witness_spec (hA : CaseA alg M) :
    ∃ f : Fin 3 → H M, f ≠ 0 ∧ DiagZeros M f ∧
      ∀ t ∈ Om M, ∃ c : F, vals M f t = c • sqVec (normal M t) := by
  obtain ⟨f, hf⟩ := diagonal_witness hA
  exact ⟨f, hf.ne_zero, hf.diagZeros, hf.normal_form⟩

end WitnessNine

#print axioms ev1_apply
#print axioms ev3_apply
#print axioms ev2_apply
#print axioms ev1_mem_J
#print axioms evOneToJ_apply
#print axioms range_ev3
#print axioms formalMultiples_mem_ker
#print axioms formalMultiples_injective
#print axioms ev1_injective
#print axioms exists_J_basis
#print axioms eta_eq_zero
#print axioms Epow_eq_top
#print axioms ker_ev2_eq_K2E
#print axioms quadratic_spaces
#print axioms eval_spaces
#print axioms J_basis_of_H_basis
#print axioms sqVec_cross
#print axioms normal_ne_zero
#print axioms eq_smul_cross_of_dot
#print axioms vals_eq_smul_sq_normal
#print axioms two_eq_zero_ratFunc
#print axioms diagonal_witness
#print axioms diagonal_witness_spec

end YangBounds.Rigid
