module

public import YangBounds.RigidWitnessB

@[expose] public section

set_option linter.unusedSimpArgs false

/-! # Profile A for ⟨3,2,9⟩: the witness basis and cubic unisolvence (item 7)

Let `f` be the diagonal witness of item 6. In characteristic 2:

* `witness_linearIndependent`: `f₀, f₁, f₂` are linearly independent, hence a basis of `H`
  (`witnessBasis`). If `Σ cᵢ fᵢ = 0` with `c ≠ 0`, the vectors `v` with `Σ cᵢ vᵢ² = 0` form a
  proper subspace (characteristic 2), all normals with `f(t) ≠ 0` lie in it, and a linear form
  vanishing on it gives a nonzero Koszul column `(φ(eₗ)·f_k)ₗ` whose `Θ`-image vanishes on `Ω`,
  against the bijectivity of `Θ` (item 3) and of `ev₁` (item 5). No square roots are needed.
* `PureRelation`: the quadric with `H`-coefficients whose `f`-coordinates are the coordinate
  squares `R₀ = (X₀², X₁², X₂²)` spans the kernel of `ev₂`.
* `lam_ne_zero`: the scalar `λ` with `f(t) = λ(t)·n(t)^[2]` is nonzero at every `t ∈ Ω`.
* `cubOm_bijective`: evaluation of ternary cubics at the ten normals is bijective. The nine
  Koszul columns `xₗ ↦ nₗ·fᵢ` give the monomials `λ·nₗnᵢ²`, the diagonal syzygy gives the tenth
  column `λ·n₀n₁n₂` (`theta_cubArg`).
* `cub_unisolvent_map`: the same injectivity over every field extension.
* `atMostFourThrough`: at most four normals pass through any projective point, also over every
  field extension. -/

noncomputable section

namespace YangBounds.Rigid

open S4BedingterAusschluss K327 Fam Fam3 Module
open Slope Slope.Brent
open Matrix

universe u w

local notation "J" => S4BedingterAusschluss.Jspace
local notation "H" => S8.f0N

/-! ## Monomials of degree two and three -/

section Monomials

variable {R : Type*} [CommRing R]

/-- The ten cubic monomials, in the order of `ev3`:
`X₀³, X₀²X₁, X₀²X₂, X₀X₁², X₀X₁X₂, X₀X₂², X₁³, X₁²X₂, X₁X₂², X₂³`. -/
def cubMono (x : Fin 3 → R) : Fin 10 → R :=
  ![x 0 * x 0 * x 0, x 0 * x 0 * x 1, x 0 * x 0 * x 2, x 0 * x 1 * x 1, x 0 * x 1 * x 2,
    x 0 * x 2 * x 2, x 1 * x 1 * x 1, x 1 * x 1 * x 2, x 1 * x 2 * x 2, x 2 * x 2 * x 2]

/-- The six quadratic monomials, in the order of `ev2`: `X₀², X₀X₁, X₀X₂, X₁², X₁X₂, X₂²`. -/
def quadMono (x : Fin 3 → R) : Fin 6 → R :=
  ![x 0 * x 0, x 0 * x 1, x 0 * x 2, x 1 * x 1, x 1 * x 2, x 2 * x 2]

/-- The coefficients of the product of the linear form `Σ pᵢXᵢ` and the quadric with
coefficients `q`. -/
def mulLin (p : Fin 3 → R) (q : Fin 6 → R) : Fin 10 → R :=
  ![p 0 * q 0, p 0 * q 1 + p 1 * q 0, p 0 * q 2 + p 2 * q 0, p 0 * q 3 + p 1 * q 1,
    p 0 * q 4 + p 1 * q 2 + p 2 * q 1, p 0 * q 5 + p 2 * q 2, p 1 * q 3, p 1 * q 4 + p 2 * q 3,
    p 1 * q 5 + p 2 * q 4, p 2 * q 5]

theorem cubMono_mulLin (x p : Fin 3 → R) (q : Fin 6 → R) :
    cubMono x ⬝ᵥ mulLin p q = (p ⬝ᵥ x) * (quadMono x ⬝ᵥ q) := by
  simp only [cubMono, quadMono, mulLin, dotProduct, Fin.sum_univ_succ, Fin.sum_univ_zero,
    Fin.succ_zero_eq_one, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_succ,
    Matrix.cons_val_two, Matrix.cons_val, Matrix.vecHead, Matrix.vecTail, Function.comp_apply]
  simp
  ring

theorem cubMono_map {S : Type*} [CommRing S] (φ : R →+* S) (x : Fin 3 → R) (i : Fin 10) :
    φ (cubMono x i) = cubMono (fun j => φ (x j)) i := by
  fin_cases i <;> simp [cubMono, map_mul]

/-- Over a domain, the product of a nonzero linear form and a nonzero quadric is nonzero. -/
theorem mulLin_eq_zero {D : Type*} [CommRing D] [IsDomain D] {p : Fin 3 → D} {q : Fin 6 → D}
    (hp : p ≠ 0) (h : mulLin p q = 0) : q = 0 := by
  have e (i : Fin 10) : mulLin p q i = 0 := congrFun h i
  have e0 := e 0
  have e1 := e 1
  have e2 := e 2
  have e3 := e 3
  have e4 := e 4
  have e5 := e 5
  have e6 := e 6
  have e7 := e 7
  have e8 := e 8
  have e9 := e 9
  simp only [mulLin, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_succ,
    Matrix.cons_val_two, Matrix.cons_val, Matrix.vecHead, Matrix.vecTail,
    Function.comp_apply] at e0 e1 e2 e3 e4 e5 e6 e7 e8 e9
  have key : q 0 = 0 ∧ q 1 = 0 ∧ q 2 = 0 ∧ q 3 = 0 ∧ q 4 = 0 ∧ q 5 = 0 := by
    by_cases h0 : p 0 = 0
    · by_cases h1 : p 1 = 0
      · have h2 : p 2 ≠ 0 := by
          intro h2
          apply hp
          funext i
          fin_cases i
          · exact h0
          · exact h1
          · exact h2
        simp only [h0, h1, zero_mul, zero_add] at e2 e4 e5 e7 e8 e9
        exact ⟨(mul_eq_zero.mp e2).resolve_left h2, (mul_eq_zero.mp e4).resolve_left h2,
          (mul_eq_zero.mp e5).resolve_left h2, (mul_eq_zero.mp e7).resolve_left h2,
          (mul_eq_zero.mp e8).resolve_left h2, (mul_eq_zero.mp e9).resolve_left h2⟩
      · simp only [h0, zero_mul, zero_add] at e1 e3 e4
        have q3 : q 3 = 0 := (mul_eq_zero.mp e6).resolve_left h1
        simp only [q3, mul_zero, add_zero] at e7
        have q4 : q 4 = 0 := (mul_eq_zero.mp e7).resolve_left h1
        simp only [q4, mul_zero, add_zero] at e8
        have q5 : q 5 = 0 := (mul_eq_zero.mp e8).resolve_left h1
        have q1 : q 1 = 0 := (mul_eq_zero.mp e3).resolve_left h1
        have q0 : q 0 = 0 := (mul_eq_zero.mp e1).resolve_left h1
        simp only [q1, mul_zero, add_zero] at e4
        have q2 : q 2 = 0 := (mul_eq_zero.mp e4).resolve_left h1
        exact ⟨q0, q1, q2, q3, q4, q5⟩
    · have q0 : q 0 = 0 := (mul_eq_zero.mp e0).resolve_left h0
      simp only [q0, mul_zero, add_zero] at e1 e2
      have q1 : q 1 = 0 := (mul_eq_zero.mp e1).resolve_left h0
      have q2 : q 2 = 0 := (mul_eq_zero.mp e2).resolve_left h0
      simp only [q1, mul_zero, add_zero] at e3
      have q3 : q 3 = 0 := (mul_eq_zero.mp e3).resolve_left h0
      simp only [q1, q2, mul_zero, add_zero] at e4
      have q4 : q 4 = 0 := (mul_eq_zero.mp e4).resolve_left h0
      simp only [q2, mul_zero, add_zero] at e5
      have q5 : q 5 = 0 := (mul_eq_zero.mp e5).resolve_left h0
      exact ⟨q0, q1, q2, q3, q4, q5⟩
  obtain ⟨q0, q1, q2, q3, q4, q5⟩ := key
  funext i
  fin_cases i
  · exact q0
  · exact q1
  · exact q2
  · exact q3
  · exact q4
  · exact q5

end Monomials

/-! ## Columns of `Θ` over any field -/

section Columns

variable {K : Type u} [Field K] {m r : ℕ}

local notation "V" => (Fin r → K)

variable (M : BilinearAlgorithm K 3 2 m r)

/-- A triple in `J³` from a `3 × 3` matrix with entries in `H`: row `i` goes to `ev₁` of it. -/
def jOf : (Fin 3 → Fin 3 → H M) →ₗ[K] (Fin 3 → V) :=
  LinearMap.pi fun i => (ev1 M).comp (LinearMap.proj i)

@[simp] theorem jOf_apply (x : Fin 3 → Fin 3 → H M) (i : Fin 3) : jOf M x i = ev1 M (x i) := rfl

/-- The Koszul matrix of `g ∈ H³`; `jOf` of it is `a × g`. -/
def koszulArg (g : Fin 3 → H M) : Fin 3 → Fin 3 → H M :=
  ![![0, g 2, -g 1], ![-g 2, 0, g 0], ![g 1, -g 0, 0]]

/-- The diagonal matrix of `f ∈ H³`; `jOf` of it is `(a₀f₀, a₁f₁, a₂f₂)`. -/
def diagArg (f : Fin 3 → H M) : Fin 3 → Fin 3 → H M :=
  ![![f 0, 0, 0], ![0, f 1, 0], ![0, 0, f 2]]

theorem jOf_mem_J (hs : Scaled M) (x : Fin 3 → Fin 3 → H M) (i : Fin 3) : jOf M x i ∈ J M :=
  ev1_mem_J M hs (x i)

theorem jOf_koszul_mem (hs : Scaled M) (g : Fin 3 → H M) : jOf M (koszulArg M g) ∈ J30 M := by
  rw [mem_J30]
  refine ⟨jOf_mem_J M hs _, ?_⟩
  have ha0 : aVec M 0 = 1 := basics_aVec_zero M hs
  funext t
  simp [jOf_apply, ev1_apply, koszulArg, ha0]
  ring

theorem jOf_diag_mem (hs : Scaled M) (f : Fin 3 → H M) (hf : ∀ t, sqVec (aPt M t) ⬝ᵥ vals M f t = 0) :
    jOf M (diagArg M f) ∈ J30 M := by
  rw [mem_J30]
  refine ⟨jOf_mem_J M hs _, ?_⟩
  have ha0 : aVec M 0 = 1 := basics_aVec_zero M hs
  funext t
  have h := hf t
  have ha0t : aVec M 0 t = 1 := by rw [ha0]; rfl
  simp only [sqVec, aPt, vals, dotProduct, Fin.sum_univ_three, Pi.mul_apply] at h
  simp [jOf_apply, ev1_apply, diagArg, ha0t] at h ⊢
  linear_combination h

/-- `Θ` of `jOf x`, pointwise. -/
theorem theta_jOf_apply (x : Fin 3 → Fin 3 → H M) (t : Fin r) :
    Theta M (jOf M x) t = ∑ i, bVec M i t * (aVec M 0 t * (x i 0 : V) t +
      aVec M 1 t * (x i 1 : V) t + aVec M 2 t * (x i 2 : V) t) := by
  rw [Theta_apply]
  simp [Finset.sum_apply, jOf_apply, ev1_apply]

/-- `Θ(a × g + β·(a₀f₀, a₁f₁, a₂f₂)) = −n·g + β·Σ aᵢbᵢfᵢ`, pointwise. -/
theorem theta_koszul_diag_apply (g f : Fin 3 → H M) (β : K) (t : Fin r) :
    Theta M (jOf M (koszulArg M g + β • diagArg M f)) t =
      -(normal M t ⬝ᵥ fun l => (g l : V) t) + β * (aVec M 0 t * bVec M 0 t * (f 0 : V) t +
        aVec M 1 t * bVec M 1 t * (f 1 : V) t + aVec M 2 t * bVec M 2 t * (f 2 : V) t) := by
  rw [theta_jOf_apply]
  simp [koszulArg, diagArg, normal, aPt, bPt, cross_apply, dotProduct, Fin.sum_univ_three]
  ring

/-- The index of the monomial `Xₗ·Xᵢ²` in the order of `cubMono`. -/
def cubIdx : Fin 3 → Fin 3 → Fin 10 := ![![0, 3, 5], ![1, 6, 8], ![2, 7, 9]]

/-- The Koszul part of the `J³₀`-element of a cubic `κ`: `gₗ = −Σᵢ κ(Xₗ Xᵢ²)·fᵢ`. -/
def cubG (f : Fin 3 → H M) (κ : Fin 10 → K) : Fin 3 → H M :=
  fun l => -(κ (cubIdx l 0) • f 0 + κ (cubIdx l 1) • f 1 + κ (cubIdx l 2) • f 2)

/-- The matrix of the `J³₀`-element of a cubic `κ`: nine Koszul columns and, with the
coefficient of `X₀X₁X₂`, the diagonal syzygy. -/
def cubArg (f : Fin 3 → H M) (κ : Fin 10 → K) : Fin 3 → Fin 3 → H M :=
  koszulArg M (cubG M f κ) + κ 4 • diagArg M f

theorem jOf_cubArg_mem (hs : Scaled M) (f : Fin 3 → H M)
    (hf : ∀ t, sqVec (aPt M t) ⬝ᵥ vals M f t = 0) (κ : Fin 10 → K) :
    jOf M (cubArg M f κ) ∈ J30 M := by
  rw [cubArg, map_add, map_smul]
  exact add_mem (jOf_koszul_mem M hs _) (Submodule.smul_mem _ _ (jOf_diag_mem M hs f hf))

/-- In characteristic 2: where `f(t) = c·n(t)^[2]`, the `Θ`-image of the `J³₀`-element of `κ` is
`c·κ(n(t))`. The coefficient `κ 4` of `X₀X₁X₂` comes from the diagonal syzygy through
`Σ aᵢbᵢnᵢ² = n₀n₁n₂`. -/
theorem theta_cubArg (hTwo : (2 : K) = 0) (f : Fin 3 → H M) (κ : Fin 10 → K) {t : Fin r} {c : K}
    (hv : vals M f t = c • sqVec (normal M t)) :
    Theta M (jOf M (cubArg M f κ)) t = c * (cubMono (normal M t) ⬝ᵥ κ) := by
  rw [cubArg, theta_koszul_diag_apply]
  have hi (i : Fin 3) : (f i : V) t = c * (normal M t i * normal M t i) := by
    have := congrFun hv i
    simpa [vals, sqVec] using this
  have hg (l : Fin 3) : (cubG M f κ l : V) t = -(κ (cubIdx l 0) * (f 0 : V) t +
      κ (cubIdx l 1) * (f 1 : V) t + κ (cubIdx l 2) * (f 2 : V) t) := by
    simp [cubG]
  simp only [dotProduct, Fin.sum_univ_three, hg, hi]
  simp only [cubMono, cubIdx, Fin.sum_univ_succ, Fin.sum_univ_zero, Fin.succ_zero_eq_one,
    Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_succ, Matrix.cons_val_two,
    Matrix.cons_val, Matrix.vecHead, Matrix.vecTail, Function.comp_apply]
  simp only [normal, aPt, bPt, cross_apply]
  simp
  set a0 := aVec M 0 t
  set a1 := aVec M 1 t
  set a2 := aVec M 2 t
  set b0 := bVec M 0 t
  set b1 := bVec M 1 t
  set b2 := bVec M 2 t
  linear_combination (c * κ 4 * (a0 ^ 2 * a1 * b1 * b2 ^ 2 - 3 * a0 * a1 * a2 * b0 * b1 * b2 +
    a0 * a2 ^ 2 * b0 * b1 ^ 2 + a1 ^ 2 * a2 * b0 ^ 2 * b2)) * hTwo

/-- Evaluation of ternary cubics at the normals on `Ω`, as a matrix. -/
def cubMat : Matrix {t // t ∈ Om M} (Fin 10) K := fun t i => cubMono (normal M t.1) i

/-- Evaluation of ternary cubics at the normals on `Ω`, with values in `K^Ω`. -/
def cubOm : (Fin 10 → K) →ₗ[K] KOn (K := K) (Om M) where
  toFun κ := ⟨fun t => if t ∈ Om M then cubMono (normal M t) ⬝ᵥ κ else 0,
    mem_KOn.mpr fun t ht => by simp [ht]⟩
  map_add' κ κ' := by
    apply Subtype.ext
    funext t
    by_cases ht : t ∈ Om M <;> simp [ht, dotProduct_add]
  map_smul' c κ := by
    apply Subtype.ext
    funext t
    by_cases ht : t ∈ Om M <;> simp [ht, dotProduct_smul]

@[simp] theorem cubOm_apply (κ : Fin 10 → K) (t : Fin r) :
    (cubOm M κ : V) t = if t ∈ Om M then cubMono (normal M t) ⬝ᵥ κ else 0 := rfl

/-- At most four normals on `Ω` pass through any projective point, over every field
extension `E`: a set of sites in `Ω` whose normals lie on the plane `p = 0` has at most four
elements. -/
def AtMostFourThrough (M : BilinearAlgorithm K 3 2 m r) : Prop :=
  ∀ (E : Type w) [Field E] [Algebra K E] (p : Fin 3 → E), p ≠ 0 →
    ∀ s : Finset (Fin r), s ⊆ Om M →
      (∀ t ∈ s, p ⬝ᵥ (fun i => algebraMap K E (normal M t i)) = 0) → s.card ≤ 4

/-- `f` is a basis family of `H`. -/
def IsBasisFamily (f : Fin 3 → H M) : Prop :=
  LinearIndependent K f ∧ Submodule.span K (Set.range f) = ⊤

/-- The pure vector quadric `R₀ = (X₀², X₁², X₂²)`, as three coefficient vectors of `ev2`. -/
def R0 : Fin 3 → Fin 6 → K := ![Pi.single 0 1, Pi.single 3 1, Pi.single 5 1]

/-- The quadric with coefficients in `H` whose coordinates in the family `f` are the scalar
quadrics `Q₀, Q₁, Q₂`. -/
def withCoords (f : Fin 3 → H M) (Q : Fin 3 → Fin 6 → K) : Fin 6 → H M :=
  fun i => Q 0 i • f 0 + Q 1 i • f 1 + Q 2 i • f 2

/-- `R₀`, read in the family `f`, is an evaluation relation and spans the kernel of `ev₂`. -/
def PureRelation (f : Fin 3 → H M) : Prop :=
  ev2 M (withCoords M f R0) = 0 ∧ LinearMap.ker (ev2 M) = K ∙ withCoords M f R0

end Columns

/-! ## Item 7 -/

section Nine

variable {k : Type u} [Field k]
variable {alg : BilinearAlgorithm k 3 2 9 44} {M : BilinearAlgorithm (RatFunc k) 3 2 9 44}

local notation "F" => RatFunc k
local notation "V" => (Fin 44 → RatFunc k)

/-- `ev₁` is injective under `CaseA`. -/
theorem ev1_injective_caseA (hA : CaseA alg M) : Function.Injective (ev1 M) := by
  intro x y hxy
  apply (eval_spaces hA).2.2.1.1
  exact Subtype.ext (by simpa using hxy)

theorem jOf_injective (hA : CaseA alg M) : Function.Injective (jOf M) := by
  intro x y hxy
  funext i
  exact ev1_injective_caseA hA (congrFun hxy i)

/-- A `J³₀`-element of the form `jOf x` whose `Θ`-image vanishes on `Ω` comes from `x = 0`. -/
theorem eq_zero_of_theta (hA : CaseA alg M) {x : Fin 3 → Fin 3 → H M} (hx : jOf M x ∈ J30 M)
    (h : ∀ t ∈ Om M, Theta M (jOf M x) t = 0) : x = 0 := by
  obtain ⟨hs, hbij⟩ := (frame_split hA).theta_bijective
  have hz : thetaOm M hs ⟨_, hx⟩ = 0 := by
    apply Subtype.ext
    funext t
    rw [thetaOm_apply]
    by_cases ht : t ∈ Om M
    · exact h t ht
    · have := (thetaOm M hs ⟨_, hx⟩).2 t ht
      simpa using this
  have h0 : (⟨_, hx⟩ : J30 M) = 0 := hbij.1 (by rw [hz, map_zero])
  apply jOf_injective hA
  rw [map_zero]
  exact congrArg Subtype.val h0

/-- The nine Koszul columns are injective: if `n·g` vanishes on `Ω`, then `g = 0`. -/
theorem koszul_injective (hA : CaseA alg M) (g : Fin 3 → H M)
    (h : ∀ t ∈ Om M, (normal M t ⬝ᵥ fun l => (g l : V) t) = 0) : g = 0 := by
  have hx := jOf_koszul_mem M hA.scaled g
  have h0 : koszulArg M g = 0 := by
    apply eq_zero_of_theta hA hx
    intro t ht
    have := theta_koszul_diag_apply M g 0 0 t
    simp only [zero_smul, add_zero, zero_mul] at this
    rw [this, h t ht, neg_zero]
  have e0 := congrFun (congrFun h0 1) 2
  have e1 := congrFun (congrFun h0 0) 2
  have e2 := congrFun (congrFun h0 0) 1
  simp [koszulArg] at e0 e1 e2
  funext l
  fin_cases l
  · exact e0
  · exact e1
  · exact e2

variable {f : Fin 3 → H M}

theorem lin3 (hli : LinearIndependent F f) {c0 c1 c2 : F}
    (h : c0 • f 0 + c1 • f 1 + c2 • f 2 = 0) : c0 = 0 ∧ c1 = 0 ∧ c2 = 0 := by
  have := Fintype.linearIndependent_iff.mp hli ![c0, c1, c2] (by simp [Fin.sum_univ_three, h])
  exact ⟨this 0, this 1, this 2⟩

section CharTwo

variable [CharP k 2]

/-- Item 7, first part: the diagonal witness is linearly independent. -/
theorem witness_linearIndependent (hA : CaseA alg M) (hf : DiagWitness M f) :
    LinearIndependent F f := by
  classical
  have hTwo : (2 : F) = 0 := two_eq_zero_ratFunc
  rw [Fintype.linearIndependent_iff]
  intro c hc
  by_contra hne
  push Not at hne
  obtain ⟨i0, hi0⟩ := hne
  -- in characteristic 2 the vectors `v` with `Σ cᵢ vᵢ² = 0` form a subspace
  let U : Submodule F (Fin 3 → F) :=
    { carrier := {v | ∑ i, c i * (v i * v i) = 0}
      add_mem' := by
        intro u v hu hv
        simp only [Set.mem_ofPred_eq, Fin.sum_univ_three, Pi.add_apply] at hu hv ⊢
        linear_combination hu + hv +
          (c 0 * u 0 * v 0 + c 1 * u 1 * v 1 + c 2 * u 2 * v 2) * hTwo
      zero_mem' := by simp
      smul_mem' := by
        intro a v hv
        simp only [Set.mem_ofPred_eq, Fin.sum_univ_three, Pi.smul_apply, smul_eq_mul] at hv ⊢
        linear_combination a * a * hv }
  have hU : U < ⊤ := by
    rw [lt_top_iff_ne_top]
    intro htop
    have hmem : (fun j : Fin 3 => if j = i0 then (1 : F) else 0) ∈ U := htop ▸ Submodule.mem_top
    change ∑ i, c i * ((if i = i0 then (1 : F) else 0) * (if i = i0 then (1 : F) else 0)) = 0
      at hmem
    fin_cases i0 <;> simp [Fin.sum_univ_three] at hmem <;> exact hi0 hmem
  obtain ⟨φ, hφ, hUφ⟩ := Submodule.exists_le_ker_of_lt_top U hU
  obtain ⟨k0, hk0⟩ : ∃ k0, f k0 ≠ 0 := by
    by_contra h
    push Not at h
    exact hf.ne_zero (funext h)
  let e : Fin 3 → Fin 3 → F := fun l j => if l = j then 1 else 0
  obtain ⟨l0, hl0⟩ : ∃ l, φ (e l) ≠ 0 := by
    by_contra h
    push Not at h
    apply hφ
    apply LinearMap.ext
    intro v
    rw [LinearMap.pi_apply_eq_sum_univ φ v]
    simp [e, h]
  let g : Fin 3 → H M := fun l => φ (e l) • f k0
  have hg : g ≠ 0 := by
    intro h
    have := congrFun h l0
    exact (smul_ne_zero hl0 hk0) this
  apply hg
  apply koszul_injective hA g
  intro t ht
  have e1 : (normal M t ⬝ᵥ fun l => (g l : V) t) = φ (normal M t) * (f k0 : V) t := by
    rw [LinearMap.pi_apply_eq_sum_univ φ (normal M t), Finset.sum_mul]
    simp only [dotProduct]
    refine Finset.sum_congr rfl fun l _ => ?_
    simp [g, e, smul_eq_mul]
    ring
  rw [e1]
  by_cases hft : (f k0 : V) t = 0
  · rw [hft, mul_zero]
  · obtain ⟨lam, hlam⟩ := hf.normal_form t ht
    have hvals (i : Fin 3) : (f i : V) t = lam * (normal M t i * normal M t i) := by
      have := congrFun hlam i
      simpa [vals, sqVec] using this
    have hlam0 : lam ≠ 0 := by
      rintro rfl
      apply hft
      rw [hvals k0, zero_mul]
    have hsum : ∑ i, c i * (f i : V) t = 0 := by
      have := congrFun (congrArg (fun h : H M => (h : V)) hc) t
      simpa [Submodule.coe_sum, Finset.sum_apply] using this
    have hmem : normal M t ∈ U := by
      change ∑ i, c i * (normal M t i * normal M t i) = 0
      simp only [hvals] at hsum
      have h2 : lam * ∑ i, c i * (normal M t i * normal M t i) = 0 := by
        rw [Finset.mul_sum]
        rw [← hsum]
        refine Finset.sum_congr rfl fun i _ => ?_
        ring
      exact (mul_eq_zero.mp h2).resolve_left hlam0
    have := hUφ hmem
    rw [LinearMap.mem_ker] at this
    rw [this, zero_mul]

omit [CharP k 2] in
theorem finrank_H (hA : CaseA alg M) : finrank F (H M) = 3 := by
  obtain ⟨-, hdims⟩ := frame_dims hA
  simp only [Prod.mk.injEq] at hdims
  exact hdims.2.2.1

/-- The basis of `H` given by the diagonal witness. -/
def witnessBasis (hA : CaseA alg M) (hf : DiagWitness M f) : Basis (Fin 3) F (H M) :=
  basisOfLinearIndependentOfCardEqFinrank (witness_linearIndependent hA hf)
    (by rw [finrank_H hA, Fintype.card_fin])

@[simp] theorem coe_witnessBasis (hA : CaseA alg M) (hf : DiagWitness M f) :
    ⇑(witnessBasis hA hf) = f :=
  coe_basisOfLinearIndependentOfCardEqFinrank _ _

theorem witness_isBasisFamily (hA : CaseA alg M) (hf : DiagWitness M f) : IsBasisFamily M f := by
  refine ⟨witness_linearIndependent hA hf, ?_⟩
  have := (witnessBasis hA hf).span_eq
  rwa [coe_witnessBasis] at this

/-- Item 7: `f(t) ≠ 0` on `Ω`. If `f(t) = 0`, every element of `H` vanishes at `t`, hence so
does every element of `J = H·P₁` and every `Θ`-image, against the surjectivity of `Θ`. -/
theorem vals_ne_zero (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M) :
    vals M f t ≠ 0 := by
  classical
  intro h0
  set b := witnessBasis hA hf
  have hH : ∀ h : H M, (h : V) t = 0 := by
    intro h
    rw [← b.sum_repr h]
    simp only [Submodule.coe_sum, Submodule.coe_smul, Finset.sum_apply, Pi.smul_apply,
      smul_eq_mul, coe_witnessBasis, b]
    refine Finset.sum_eq_zero fun i _ => ?_
    have := congrFun h0 i
    simp only [vals, Pi.zero_apply] at this
    rw [this, mul_zero]
  have hJ : ∀ v ∈ J M, v t = 0 := by
    intro v hv
    obtain ⟨x, hx⟩ := (eval_spaces hA).2.2.1.2 ⟨v, hv⟩
    have := congrArg Subtype.val hx
    simp only [evOneToJ_apply] at this
    rw [← this, ev1_apply]
    simp [hH]
  obtain ⟨hs, hbij⟩ := (frame_split hA).theta_bijective
  have hsingle : (Pi.single t 1 : V) ∈ KOn (K := F) (Om M) := by
    intro s hs'
    have : s ≠ t := fun h => hs' (h ▸ ht)
    simp [Pi.single_eq_of_ne this]
  obtain ⟨j, hj⟩ := hbij.2 ⟨_, hsingle⟩
  have h1 := congrFun (congrArg Subtype.val hj) t
  simp only [thetaOm_apply, Theta_apply, Pi.single_eq_same] at h1
  have hj' := ((mem_J30 M).mp j.2).1
  simp only [Finset.sum_apply, Pi.mul_apply] at h1
  rw [Finset.sum_eq_zero (fun i _ => by rw [hJ _ (hj' i), mul_zero])] at h1
  exact zero_ne_one h1

end CharTwo

/-- The scalar `λ` of the normal form: `f(t) = λ(t)·n(t)^[2]` on `Ω`, and `λ = 0` off `Ω`. -/
def lam (hf : DiagWitness M f) (t : Fin 44) : F :=
  if ht : t ∈ Om M then Classical.choose (hf.normal_form t ht) else 0

theorem vals_eq_lam (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M) :
    vals M f t = lam hf t • sqVec (normal M t) := by
  simp only [lam, ht, ↓reduceDIte]
  exact Classical.choose_spec (hf.normal_form t ht)

theorem lam_eq_of_vals (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M)
    {c : F} (hc : vals M f t = c • sqVec (normal M t)) : c = lam hf t := by
  have hn : sqVec (normal M t) ≠ 0 := by
    intro h0
    apply normal_ne_zero M hA.scaled ht
    funext i
    have := congrFun h0 i
    simpa [sqVec] using this
  have h := hc.symm.trans (vals_eq_lam hf ht)
  by_contra hne
  apply hn
  have : (c - lam hf t) • sqVec (normal M t) = 0 := by rw [sub_smul, h, sub_self]
  exact (smul_eq_zero.mp this).resolve_left (sub_ne_zero.mpr hne)

section CharTwo

variable [CharP k 2]

/-- Item 7: `λ ≠ 0` at every site of `Ω`. -/
theorem lam_ne_zero (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M) :
    lam hf t ≠ 0 := by
  intro h
  apply vals_ne_zero hA hf ht
  rw [vals_eq_lam hf ht, h, zero_smul]

/-- The `Θ`-image of the `J³₀`-element of a cubic `κ` on `Ω`: `λ(t)·κ(n(t))`. -/
theorem theta_cubArg_lam (hf : DiagWitness M f) (κ : Fin 10 → F) {t : Fin 44} (ht : t ∈ Om M) :
    Theta M (jOf M (cubArg M f κ)) t = lam hf t * (cubMono (normal M t) ⬝ᵥ κ) :=
  theta_cubArg M two_eq_zero_ratFunc f κ (vals_eq_lam hf ht)

/-- The tenth column: the diagonal syzygy has `Θ`-image `λ·n₀n₁n₂` on `Ω`. -/
theorem theta_diag_lam (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M) :
    Theta M (jOf M (diagArg M f)) t =
      lam hf t * (normal M t 0 * normal M t 1 * normal M t 2) := by
  have h := theta_cubArg_lam hf (Pi.single 4 1) ht
  have e : cubArg M f (Pi.single 4 1) = diagArg M f := by
    funext i j
    simp [cubArg, cubG, cubIdx, koszulArg]
    fin_cases i <;> fin_cases j <;> simp
  rw [e] at h
  rw [h, dotProduct_single, mul_one]
  rfl

/-- Item 7, unisolvence (injectivity): a cubic vanishing at the ten normals is zero. -/
theorem cub_unisolvent (hA : CaseA alg M) (hf : DiagWitness M f) (κ : Fin 10 → F)
    (h : ∀ t ∈ Om M, cubMono (normal M t) ⬝ᵥ κ = 0) : κ = 0 := by
  have hli := witness_linearIndependent hA hf
  have hx := jOf_cubArg_mem M hA.scaled f hf.diagZeros.1 κ
  have h0 : cubArg M f κ = 0 :=
    eq_zero_of_theta hA hx fun t ht => by rw [theta_cubArg_lam hf κ ht, h t ht, mul_zero]
  have e (i j : Fin 3) := congrFun (congrFun h0 i) j
  have d0 := e 0 0
  have d1 := e 1 1
  have d2 := e 2 2
  have g2 := e 0 1
  have g1 := e 0 2
  have g0 := e 1 2
  simp [cubArg, koszulArg, diagArg] at d0 d1 d2 g0 g1 g2
  -- the coefficient of `X₀X₁X₂`
  have h4 : κ 4 = 0 := by
    by_contra h4
    apply hf.ne_zero
    funext i
    fin_cases i
    · exact d0.resolve_left h4
    · exact d1.resolve_left h4
    · exact d2.resolve_left h4
  have c0 := lin3 hli (neg_eq_zero.mp g0 :
    κ (cubIdx 0 0) • f 0 + κ (cubIdx 0 1) • f 1 + κ (cubIdx 0 2) • f 2 = 0)
  have c1 := lin3 hli (neg_eq_zero.mp g1 :
    κ (cubIdx 1 0) • f 0 + κ (cubIdx 1 1) • f 1 + κ (cubIdx 1 2) • f 2 = 0)
  have c2 := lin3 hli (neg_eq_zero.mp g2 :
    κ (cubIdx 2 0) • f 0 + κ (cubIdx 2 1) • f 1 + κ (cubIdx 2 2) • f 2 = 0)
  simp only [cubIdx, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
    Matrix.cons_val, Matrix.vecHead, Matrix.vecTail, Function.comp_apply,
    Fin.succ_zero_eq_one] at c0 c1 c2
  funext i
  fin_cases i
  · exact c0.1
  · exact c1.1
  · exact c2.1
  · exact c0.2.1
  · exact h4
  · exact c0.2.2
  · exact c1.2.1
  · exact c2.2.1
  · exact c1.2.2
  · exact c2.2.2

theorem cubMat_mulVec_injective (hA : CaseA alg M) (hf : DiagWitness M f) :
    Function.Injective (cubMat M).mulVec := by
  intro κ κ' h
  have hz : κ - κ' = 0 := cub_unisolvent hA hf _ fun t ht => by
    have e : cubMono (normal M t) ⬝ᵥ κ = cubMono (normal M t) ⬝ᵥ κ' := congrFun h ⟨t, ht⟩
    rw [dotProduct_sub, e, sub_self]
  exact sub_eq_zero.mp hz

/-- Item 7, unisolvence: evaluation of cubics at the ten normals, `F¹⁰ → K^Ω`, is bijective. -/
theorem cubOm_bijective (hA : CaseA alg M) (hf : DiagWitness M f) :
    Function.Bijective (cubOm M) := by
  have hinj : Function.Injective (cubOm M) := by
    rw [← LinearMap.ker_eq_bot, Submodule.eq_bot_iff]
    intro κ hκ
    apply cub_unisolvent hA hf κ
    intro t ht
    have := congrFun (congrArg Subtype.val (LinearMap.mem_ker.mp hκ)) t
    simpa [cubOm_apply, ht] using this
  refine ⟨hinj, ?_⟩
  rw [← LinearMap.injective_iff_surjective_of_finrank_eq_finrank]
  · exact hinj
  · rw [Module.finrank_fin_fun, satzG_finrank_kOn, (frame_split hA).card_Om]

/-- Unisolvence over every field extension `E`: a cubic over `E` vanishing at the ten normals
is zero. The evaluation matrix has a left inverse over `F`, which maps to `E`. -/
theorem cub_unisolvent_map (hA : CaseA alg M) (hf : DiagWitness M f) (E : Type w) [Field E]
    [Algebra F E] (κ : Fin 10 → E)
    (h : ∀ t ∈ Om M, cubMono (fun i => algebraMap F E (normal M t i)) ⬝ᵥ κ = 0) : κ = 0 := by
  classical
  set A := cubMat M
  have hker : LinearMap.ker A.mulVecLin = ⊥ :=
    LinearMap.ker_eq_bot.mpr (cubMat_mulVec_injective hA hf)
  obtain ⟨g, hg⟩ := A.mulVecLin.exists_leftInverse_of_injective hker
  set B := LinearMap.toMatrix' g
  have hBA : B * A = 1 := by
    have := congrArg LinearMap.toMatrix' hg
    rwa [LinearMap.toMatrix'_comp, LinearMap.toMatrix'_id, ← Matrix.toLin'_apply',
      LinearMap.toMatrix'_toLin'] at this
  set φ := algebraMap F E
  have hBA' : B.map φ * A.map φ = 1 := by
    rw [← Matrix.map_mul, hBA, Matrix.map_one _ (map_zero φ) (map_one φ)]
  have hAκ : A.map φ *ᵥ κ = 0 := by
    funext t
    have hrow : (fun i => (A.map φ) t i) = cubMono (fun i => φ (normal M t.1 i)) :=
      funext fun i => cubMono_map φ _ i
    change (fun i => (A.map φ) t i) ⬝ᵥ κ = 0
    rw [hrow]
    exact h t.1 t.2
  calc κ = (B.map φ * A.map φ) *ᵥ κ := by rw [hBA', Matrix.one_mulVec]
    _ = B.map φ *ᵥ (A.map φ *ᵥ κ) := (Matrix.mulVec_mulVec _ _ _).symm
    _ = 0 := by rw [hAκ, Matrix.mulVec_zero]

/-- Item 7: at most four of the ten normals pass through any projective point, over every field
extension. Otherwise the at most five remaining normals impose at most five conditions on the
six-dimensional space of quadrics; a nonzero solution times the linear form of the point is a
nonzero cubic vanishing at all ten normals. -/
theorem atMostFourThrough (hA : CaseA alg M) (hf : DiagWitness M f) :
    AtMostFourThrough.{u, w} M := by
  classical
  intro E _ _ p hp s hsO hs
  by_contra hcard
  push Not at hcard
  set R := Om M \ s
  have hRcard : R.card ≤ 5 := by
    have h1 := Finset.card_sdiff_of_subset hsO
    rw [(frame_split hA).card_Om] at h1
    change R.card = 10 - s.card at h1
    omega
  set φ := algebraMap F E
  let nE : Fin 44 → Fin 3 → E := fun t i => φ (normal M t i)
  let L : Matrix {t // t ∈ R} (Fin 6) E := fun t j => (p ⬝ᵥ nE t.1) * quadMono (nE t.1) j
  have hlt : finrank E ({t // t ∈ R} → E) < finrank E (Fin 6 → E) := by
    rw [Module.finrank_fintype_fun_eq_card, Module.finrank_fin_fun, Fintype.card_coe]
    omega
  obtain ⟨q, hq, hq0⟩ :=
    Submodule.exists_mem_ne_zero_of_ne_bot
      (LinearMap.ker_ne_bot_of_finrank_lt (f := L.mulVecLin) hlt)
  have hκ : mulLin p q = 0 := by
    apply cub_unisolvent_map hA hf E
    intro t ht
    rw [cubMono_mulLin]
    by_cases hts : t ∈ s
    · rw [hs t hts, zero_mul]
    · have htR : t ∈ R := Finset.mem_sdiff.mpr ⟨ht, hts⟩
      have := congrFun (LinearMap.mem_ker.mp hq) ⟨t, htR⟩
      rw [Matrix.mulVecLin_apply] at this
      change (fun j => L ⟨t, htR⟩ j) ⬝ᵥ q = 0 at this
      refine Eq.trans ?_ this
      simp only [L, dotProduct, Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => ?_
      ring
  exact hq0 (mulLin_eq_zero hp hκ)

end CharTwo

theorem withCoords_R0 (f : Fin 3 → H M) : withCoords M f R0 = diagLift f := by
  funext i
  fin_cases i <;> simp [withCoords, R0, diagLift]

/-- Item 7: `R₀ = (X₀², X₁², X₂²)` in the coordinates of `f` is a relation and spans the kernel
of `ev₂`. -/
theorem pureRelation (hf : DiagWitness M f) : PureRelation M f := by
  rw [PureRelation, withCoords_R0]
  refine ⟨?_, hf.ker_eq⟩
  have : diagLift f ∈ LinearMap.ker (ev2 M) := hf.ker_eq ▸ Submodule.mem_span_singleton_self _
  exact this

section CharTwo

variable [CharP k 2]

/-- Item 7 (row 7 of the plan). For the diagonal witness `f` in characteristic 2: `f` is a basis
of `H`; `R₀` in the `f`-coordinates is a relation spanning the quadratic kernel; `λ ≠ 0` on `Ω`;
cubic evaluation at the ten normals is bijective; at most four normals pass through any
projective point, over every field extension. -/
theorem normal_basis (hA : CaseA alg M) (hf : DiagWitness M f) :
    IsBasisFamily M f ∧ PureRelation M f ∧ (∀ t ∈ Om M, lam hf t ≠ 0) ∧
      Function.Bijective (cubOm M) ∧ AtMostFourThrough.{u, w} M :=
  ⟨witness_isBasisFamily hA hf, pureRelation hf, fun _ ht => lam_ne_zero hA hf ht,
    cubOm_bijective hA hf, atMostFourThrough hA hf⟩

/-- Item 7 from `CaseA`: a diagonal witness with all properties of `normal_basis`. -/
theorem exists_normal_basis (hA : CaseA alg M) :
    ∃ (f : Fin 3 → H M) (hf : DiagWitness M f), IsBasisFamily M f ∧ PureRelation M f ∧
      (∀ t ∈ Om M, lam hf t ≠ 0) ∧ Function.Bijective (cubOm M) ∧ AtMostFourThrough.{u, w} M := by
  obtain ⟨f, hf⟩ := diagonal_witness hA
  exact ⟨f, hf, normal_basis hA hf⟩

end CharTwo

end Nine

#print axioms cubMono_mulLin
#print axioms cubMono_map
#print axioms mulLin_eq_zero
#print axioms jOf_apply
#print axioms jOf_mem_J
#print axioms jOf_koszul_mem
#print axioms jOf_diag_mem
#print axioms theta_jOf_apply
#print axioms theta_koszul_diag_apply
#print axioms jOf_cubArg_mem
#print axioms theta_cubArg
#print axioms cubOm_apply
#print axioms ev1_injective_caseA
#print axioms jOf_injective
#print axioms eq_zero_of_theta
#print axioms koszul_injective
#print axioms lin3
#print axioms witness_linearIndependent
#print axioms finrank_H
#print axioms coe_witnessBasis
#print axioms witness_isBasisFamily
#print axioms vals_ne_zero
#print axioms vals_eq_lam
#print axioms lam_eq_of_vals
#print axioms lam_ne_zero
#print axioms theta_cubArg_lam
#print axioms theta_diag_lam
#print axioms cub_unisolvent
#print axioms cubMat_mulVec_injective
#print axioms cubOm_bijective
#print axioms cub_unisolvent_map
#print axioms atMostFourThrough
#print axioms withCoords_R0
#print axioms pureRelation
#print axioms normal_basis
#print axioms exists_normal_basis

end YangBounds.Rigid
