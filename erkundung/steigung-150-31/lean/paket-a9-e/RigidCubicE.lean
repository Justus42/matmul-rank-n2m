module

public import YangBounds.RigidNormalC

@[expose] public section

set_option linter.unusedSimpArgs false

/-! # Profile A for ⟨3,2,9⟩: the cubic kernel and the first prolongation of `S` (item 11)

Let `f` be the diagonal witness (items 6, 7), a basis of `H` in characteristic 2, and
`R₀ = f₀X₀² + f₁X₁² + f₂X₂²` the diagonal quadric with coefficients in `H` (`diagLift f`).

* `mulR f c = (c₀X₀ + c₁X₁ + c₂X₂)·R₀` in the cubic monomial coordinates of `ev₃`.
* `cubic_kernel_eq`: `ker ev₃ = range mulR`. The products lie in the kernel by the diagonal
  relation `Σ aᵢ² fᵢ = 0`; `mulR` is injective because `f₀ ≠ 0`; and
  `dim ker ev₃ = 30 − dim K″ = 3` (item 5: `range ev₃ = K″`, `dim K″ = 27`).
* `firstProlong_eq`: `S⁽¹⁾ = {v ∈ S : a₁v ∈ S, a₂v ∈ S} = J`. For `v = ev₂ Q`,
  `aᵢv = ev₂ Qᵢ` the cubics `Xᵢ Q − X₀ Qᵢ` lie in `ker ev₃ = R₀·P₁`; comparing the coefficients
  free of `X₀` (reduction modulo `X₀`) gives `Q ≡ c·R₀ mod X₀`, so `v = ev₂ (Q − c R₀) ∈ J`. -/

noncomputable section

namespace YangBounds.Rigid

open S4BedingterAusschluss K327 Fam Fam3 Module
open Slope Slope.Brent
open Matrix

universe u

local notation "J" => S4BedingterAusschluss.Jspace
local notation "H" => S8.f0N

/-! ## Multiplication of forms -/

section Forms

variable {K : Type u} [Field K] {m r : ℕ}

local notation "V" => (Fin r → K)

variable (M : BilinearAlgorithm K 3 2 m r)

/-- `(c₀X₀ + c₁X₁ + c₂X₂)·(f₀X₀² + f₁X₁² + f₂X₂²)` in the cubic coordinates of `ev₃`
(`X₀³, X₀²X₁, X₀²X₂, X₀X₁², X₀X₁X₂, X₀X₂², X₁³, X₁²X₂, X₁X₂², X₂³`). -/
def mulR (f : Fin 3 → H M) : (Fin 3 → K) →ₗ[K] (Fin 10 → H M) where
  toFun c := ![c 0 • f 0, c 1 • f 0, c 2 • f 0, c 0 • f 1, 0, c 0 • f 2, c 1 • f 1, c 2 • f 1,
    c 1 • f 2, c 2 • f 2]
  map_add' c c' := by
    funext i
    fin_cases i <;> simp [add_smul]
  map_smul' a c := by
    funext i
    fin_cases i <;> simp [mul_smul]

theorem mulR_apply (f : Fin 3 → H M) (c : Fin 3 → K) :
    mulR M f c = ![c 0 • f 0, c 1 • f 0, c 2 • f 0, c 0 • f 1, 0, c 0 • f 2, c 1 • f 1,
      c 2 • f 1, c 1 • f 2, c 2 • f 2] := rfl

/-- `X₀ · Q` for a quadric `Q` in the coordinates of `ev₂`. -/
def mulX0 (Q : Fin 6 → H M) : Fin 10 → H M := ![Q 0, Q 1, Q 2, Q 3, Q 4, Q 5, 0, 0, 0, 0]

/-- `X₁ · Q`. -/
def mulX1 (Q : Fin 6 → H M) : Fin 10 → H M := ![0, Q 0, 0, Q 1, Q 2, 0, Q 3, Q 4, Q 5, 0]

/-- `X₂ · Q`. -/
def mulX2 (Q : Fin 6 → H M) : Fin 10 → H M := ![0, 0, Q 0, 0, Q 1, Q 2, 0, Q 3, Q 4, Q 5]

theorem ev3_mulX0 (Q : Fin 6 → H M) : ev3 M (mulX0 M Q) = ev2 M Q := by
  rw [ev3_apply, ev2_apply]
  funext t
  simp [mulX0]

theorem ev3_mulX1 (Q : Fin 6 → H M) : ev3 M (mulX1 M Q) = aVec M 1 * ev2 M Q := by
  rw [ev3_apply, ev2_apply]
  funext t
  simp [mulX1]
  ring

theorem ev3_mulX2 (Q : Fin 6 → H M) : ev3 M (mulX2 M Q) = aVec M 2 * ev2 M Q := by
  rw [ev3_apply, ev2_apply]
  funext t
  simp [mulX2]
  ring

/-- `ev₃ (ℓ · R₀) = ℓ(a) · (f₀ + a₁² f₁ + a₂² f₂)` (with `X₀ ↦ 1`). -/
theorem ev3_mulR (f : Fin 3 → H M) (c : Fin 3 → K) (t : Fin r) :
    ev3 M (mulR M f c) t = (c 0 + c 1 * aVec M 1 t + c 2 * aVec M 2 t) *
      ((f 0 : V) t + aVec M 1 t * aVec M 1 t * (f 1 : V) t +
        aVec M 2 t * aVec M 2 t * (f 2 : V) t) := by
  rw [ev3_apply, mulR_apply]
  simp
  ring

/-- The first prolongation `W⁽¹⁾ = {v ∈ W : a₁v ∈ W, a₂v ∈ W}` (`a₀ = 1` under (SC)). -/
def firstProlong (W : Submodule K V) : Submodule K V :=
  W ⊓ W.comap (LinearMap.mulLeft K (aVec M 1)) ⊓ W.comap (LinearMap.mulLeft K (aVec M 2))

theorem mem_firstProlong {W : Submodule K V} {v : V} :
    v ∈ firstProlong M W ↔ v ∈ W ∧ aVec M 1 * v ∈ W ∧ aVec M 2 * v ∈ W := by
  simp [firstProlong, and_assoc]

/-- `J ≤ (J·P₁)⁽¹⁾`, over every field and without hypotheses. -/
theorem J_le_firstProlong : J M ≤ firstProlong M (subP1 M (J M)) := by
  intro v hv
  rw [mem_firstProlong]
  refine ⟨Submodule.mem_sup_left (Submodule.mem_sup_left hv),
    Submodule.mem_sup_left (Submodule.mem_sup_right ⟨v, hv, rfl⟩),
    Submodule.mem_sup_right ⟨v, hv, rfl⟩⟩

end Forms

/-! ## Item 11 for ⟨3,2,9⟩ -/

section Nine

variable {k : Type u} [Field k]
variable {alg : BilinearAlgorithm k 3 2 9 44} {M : BilinearAlgorithm (RatFunc k) 3 2 9 44}

local notation "F" => RatFunc k
local notation "V" => (Fin 44 → RatFunc k)

variable {f : Fin 3 → H M}

/-- `ℓ · R₀ ∈ ker ev₃` (the diagonal relation `Σ aᵢ² fᵢ = 0`). -/
theorem mulR_mem_ker (hA : CaseA alg M) (hf : DiagWitness M f) (c : Fin 3 → F) :
    mulR M f c ∈ LinearMap.ker (ev3 M) := by
  rw [LinearMap.mem_ker]
  funext t
  rw [ev3_mulR]
  have h := hf.diagZeros.1 t
  have ha0 : aVec M 0 t = 1 := by rw [decomp_aVec_zero M hA.scaled]; rfl
  simp only [dotProduct, sqVec, Fin.sum_univ_three, Pi.mul_apply, vals, aPt] at h
  rw [ha0] at h
  rw [Pi.zero_apply]
  linear_combination (c 0 + c 1 * aVec M 1 t + c 2 * aVec M 2 t) * h

/-- `ev₂ R₀ = 0`. -/
theorem ev2_diagLift (hf : DiagWitness M f) : ev2 M (diagLift f) = 0 := by
  have : diagLift f ∈ LinearMap.ker (ev2 M) := hf.ker_eq ▸ Submodule.mem_span_singleton_self _
  exact this

section CharTwo

variable [CharP k 2]

theorem witness_ne_zero (hA : CaseA alg M) (hf : DiagWitness M f) (i : Fin 3) : f i ≠ 0 :=
  (witness_linearIndependent hA hf).ne_zero i

theorem mulR_injective (hA : CaseA alg M) (hf : DiagWitness M f) :
    Function.Injective (mulR M f) := by
  rw [← LinearMap.ker_eq_bot, Submodule.eq_bot_iff]
  intro c hc
  rw [LinearMap.mem_ker] at hc
  have hf0 := witness_ne_zero hA hf 0
  have e0 := congrFun hc 0
  have e1 := congrFun hc 1
  have e2 := congrFun hc 2
  simp only [mulR_apply, Pi.zero_apply] at e0 e1 e2
  simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two] at e0 e1 e2
  funext i
  fin_cases i
  · exact (smul_eq_zero.mp e0).resolve_right hf0
  · exact (smul_eq_zero.mp e1).resolve_right hf0
  · exact (smul_eq_zero.mp e2).resolve_right hf0

omit [CharP k 2] in
/-- `dim (Fin 10 → H) = 30`. -/
theorem finrank_cubics (hA : CaseA alg M) : finrank F (Fin 10 → H M) = 30 := by
  rw [Module.finrank_pi_fintype]
  simp [finrank_H hA]

/-- **Item 11, first part.** The kernel of cubic evaluation is `R₀·P₁`. -/
theorem cubic_kernel_eq (hA : CaseA alg M) (hf : DiagWitness M f) :
    LinearMap.ker (ev3 M) = LinearMap.range (mulR M f) := by
  have hle : LinearMap.range (mulR M f) ≤ LinearMap.ker (ev3 M) := by
    rintro _ ⟨c, rfl⟩
    exact mulR_mem_ker hA hf c
  have hrn := LinearMap.finrank_range_add_finrank_ker (ev3 M)
  rw [(eval_spaces hA).2.2.2, finrank_cubics hA] at hrn
  have hKpp : finrank F (Kpp M) = 27 := by
    have h := (frame_dims hA).2
    simp only [Prod.mk.injEq] at h
    exact h.2.2.2.2.2
  have hR : finrank F (LinearMap.range (mulR M f)) = 3 := by
    rw [LinearMap.finrank_range_of_inj (mulR_injective hA hf), Module.finrank_fin_fun]
  exact (Submodule.eq_of_le_of_finrank_eq hle (by omega)).symm

/-- **Item 11, second part.** `S⁽¹⁾ = J`. -/
theorem firstProlong_eq (hA : CaseA alg M) (hf : DiagWitness M f) :
    firstProlong M (subP1 M (J M)) = J M := by
  refine le_antisymm ?_ (J_le_firstProlong M)
  intro v hv
  rw [mem_firstProlong] at hv
  obtain ⟨hv0, hv1, hv2⟩ := hv
  have hrange := (eval_spaces hA).1
  rw [← hrange] at hv0 hv1 hv2
  obtain ⟨Q, hQ⟩ := hv0
  obtain ⟨Q1, hQ1⟩ := hv1
  obtain ⟨Q2, hQ2⟩ := hv2
  have hker := cubic_kernel_eq hA hf
  have hc : mulX1 M Q - mulX0 M Q1 ∈ LinearMap.ker (ev3 M) := by
    rw [LinearMap.mem_ker, map_sub, ev3_mulX1, ev3_mulX0, hQ, hQ1, sub_self]
  have hd : mulX2 M Q - mulX0 M Q2 ∈ LinearMap.ker (ev3 M) := by
    rw [LinearMap.mem_ker, map_sub, ev3_mulX2, ev3_mulX0, hQ, hQ2, sub_self]
  rw [hker] at hc hd
  obtain ⟨c, hc⟩ := hc
  obtain ⟨d, hd⟩ := hd
  -- the coefficients free of `X₀`
  have c6 := congrFun hc 6
  have c8 := congrFun hc 8
  have d6 := congrFun hd 6
  have d8 := congrFun hd 8
  simp [mulR_apply, mulX0, mulX1, mulX2] at c6 c8 d6 d8
  have hd1 : d 1 = 0 := d6.resolve_right (witness_ne_zero hA hf 1)
  rw [hd1, zero_smul] at d8
  -- `Q₃ = c₁ f₁`, `Q₄ = 0`, `Q₅ = c₁ f₂`
  have key : v = ev1 M ![Q 0 - c 1 • f 0, Q 1, Q 2] := by
    rw [← hQ]
    have h0 := congrFun (ev2_diagLift hf)
    funext t
    have h0t := h0 t
    rw [ev2_apply] at h0t
    rw [ev2_apply, ev1_apply, decomp_aVec_zero M hA.scaled]
    simp only [diagLift, Pi.zero_apply] at h0t
    simp only [Pi.add_apply, Pi.mul_apply, Pi.one_apply, one_mul, ← c6, ← c8, ← d8]
    simp at h0t ⊢
    linear_combination (c 1) * h0t
  rw [key]
  exact ev1_mem_J M hA.scaled _

/-- **Item 11.** `ker ev₃ = range mulR₀` and `S⁽¹⁾ = J`. -/
theorem cubic_kernel (hA : CaseA alg M) (hf : DiagWitness M f) :
    LinearMap.ker (ev3 M) = LinearMap.range (mulR M f) ∧
      firstProlong M (subP1 M (J M)) = J M :=
  ⟨cubic_kernel_eq hA hf, firstProlong_eq hA hf⟩

end CharTwo

end Nine

#print axioms mulR_apply
#print axioms ev3_mulX0
#print axioms ev3_mulX1
#print axioms ev3_mulX2
#print axioms ev3_mulR
#print axioms mem_firstProlong
#print axioms J_le_firstProlong
#print axioms mulR_mem_ker
#print axioms ev2_diagLift
#print axioms witness_ne_zero
#print axioms mulR_injective
#print axioms finrank_cubics
#print axioms cubic_kernel_eq
#print axioms firstProlong_eq
#print axioms cubic_kernel

end YangBounds.Rigid
