module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.PlusOneFrame
public import YangBounds.N4Quadric

@[expose] public section

/-!
# Stapleton plus one, stage E3: (9) for every derivation and the weighted quadrics

Exploration package `erkundung/format-npm/lean/paket-stapleton/`, outside the project stages,
not checked, no status. Prose source: `erkundung/format-npm/chatgpt-stapleton-plus-eins.md`
(S1), §5.1. Template: `erkundung/n2n/lean/paket-n4/N4Quadric.lean` (one derivation, `p = 2`).

## Main results

* `polar_return_gen` (S1 (9), for one derivation `D`): over a field with a derivation, let the
  inner row `p ∈ F^{a+1}` and a linear map `R : X → F^{(a+1)×m}` satisfy `p·R(x) = 0` (S1:
  `P₀ v_i = 0`) and the return identity `β_t(R x) = μ_t α_t(x pᵀ)`. Then
  `∑_t D(μ_t) α_t(x pᵀ) α_t(x' pᵀ) C_t = −(x' ⊗ (Dp)·R(x) + x ⊗ (Dp)·R(x'))`.
  With `R(x) = ∑_i v_i (E x)_iᵀ` and `D = ∂/∂z_i` this is S1 (9): `(Dp)·R(x) = ∑_j (Dp·v_j)
  π_j E x`, and in S1's normal form `Dp·v_j = δ_ij`.
* `polar_zero_gen`: with a family of derivations `D_i` whose vectors `(D_i p)·R(x)` jointly
  determine `x` (S1: `E` injective and the matrix `(D_i p · v_j)` invertible), every quadric
  `∑_j ξ_j ξ'_j` with `μ_t ∑_j a_t(ξ_j) a_t(ξ'_j) = 0` has vanishing polar vector. This is
  S1's step `(T + Tᵀ)(π_i E)ᵀ = 0 for all i ⟹ T + Tᵀ = 0`.
* `QuadPolar alg` for `alg : BilinearAlgorithm K (d+1) (a+1) m r` in the normal form of
  `PlusOneFrame` (inner row `e₀`, `U = Y^a` in rows `1, …, a`); `quad_vanish` and
  `quadric_injective` (S1 §5.1, "gewichtete Quadrikeninjektivität") under `QuadPolar`, in every
  characteristic. Copies of `N4.quad_vanish`, `N4.quadric_injective` with `Y` replaced by `U`.

## Deviations from the prose

1. **(9) for an arbitrary right input `R(x)`.** S1 differentiates `B_{E_η x}` with
   `∂_i v_j = −δ_ij v₀`. Here the only facts used are `p·R(x) = 0` for all `x` and its
   derivative `(Dp)·R(x) + p·(D R(x)) = 0`. The term `p·R(Dx)` vanishes by the same identity,
   so the derivative of `x` drops out (as in `Rect.polar_return`).
2. **Spanning instead of a surjective concatenation.** S1 concludes from the surjectivity of
   the concatenation of the `(π_i E_η)ᵀ`. Here the linear forms `x ↦ ((D_i p)·R(x))_l`
   (all `i`, all columns `l`) span the dual space because their common kernel is zero, and the
   polar vector is linear in the form.
3. Where S1 works in `K(z₁, …, z_a)` with `P₀ = (1, z)`, the generic point of the later file
   uses the entries of a generic `(a+1) × (a+1)` matrix `T`, as in the square and rectangle
   packages. This file is independent of that choice.

No `sorry`, no own axiom, no `native_decide`.
-/

namespace YangBounds
namespace PlusOne

open Module Matrix
open YangN3Teil2 (outer outer_apply outer_mul)
open SatzC444 (IsDeriv)

universe u

/-! ## Derivations of constant linear forms on arbitrary matrices -/

section Deriv

variable {F : Type u} [Field F]

theorem matrix_eq_sum_unit {p q : ℕ} (M : Matrix (Fin p) (Fin q) F) :
    M = ∑ i, ∑ j, M i j • (unitMatrix i j : Matrix (Fin p) (Fin q) F) := by
  ext k l
  simp only [Matrix.sum_apply, Matrix.smul_apply, unitMatrix, Matrix.of_apply, smul_eq_mul,
    mul_ite, mul_one, mul_zero]
  rw [Finset.sum_eq_single k]
  · rw [Finset.sum_eq_single l]
    · simp
    · intro j _ hj; simp [Ne.symm hj]
    · simp
  · intro i _ hi
    refine Finset.sum_eq_zero fun j _ => ?_
    simp [Ne.symm hi]
  · simp

theorem form_eq_sum_unit {p q : ℕ} (φ : Matrix (Fin p) (Fin q) F →ₗ[F] F)
    (M : Matrix (Fin p) (Fin q) F) :
    φ M = ∑ i, ∑ j, M i j * φ (unitMatrix i j) := by
  conv_lhs => rw [matrix_eq_sum_unit M]
  simp only [map_sum, map_smul, smul_eq_mul]

/-- **Product rule for a constant linear form on an arbitrary matrix**: `D(φ(M)) = φ(DM)`,
`DM` entrywise. -/
theorem form_deriv {D : F → F} (hD : IsDeriv D) {p q : ℕ}
    (φ : Matrix (Fin p) (Fin q) F →ₗ[F] F) (hφ : ∀ i j, D (φ (unitMatrix i j)) = 0)
    (M : Matrix (Fin p) (Fin q) F) :
    D (φ M) = φ (M.map D) := by
  rw [form_eq_sum_unit φ M, form_eq_sum_unit φ (M.map D), hD.map_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [hD.map_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [hD.mul, hφ i j, mul_zero, zero_add, Matrix.map_apply]

/-- `D(p·M) = (Dp)·M + p·(DM)` for a row vector `p` and a matrix `M`. -/
theorem vecMul_deriv {D : F → F} (hD : IsDeriv D) {p q : ℕ} (v : Fin p → F)
    (M : Matrix (Fin p) (Fin q) F) (l : Fin q) :
    D ((v ᵥ* M) l) = ((fun k => D (v k)) ᵥ* M) l + (v ᵥ* M.map D) l := by
  simp only [Matrix.vecMul, dotProduct, hD.map_sum, hD.mul, Matrix.map_apply,
    Finset.sum_add_distrib]
  rw [add_comm]

end Deriv

/-! ## (9) for one derivation and the polar identity for several derivations -/

section Polar

variable {F : Type u} [Field F] {d a m r : ℕ} (alg : BilinearAlgorithm F (d + 1) (a + 1) m r)

/-- **The Brent identity** with an inner row `p` and an arbitrary right matrix:
`∑_t α_t(x pᵀ) β_t(M) C_t = x ⊗ (p·M)`. -/
theorem identD_gen (x : Fin (d + 1) → F) (p : Fin (a + 1) → F)
    (M : Matrix (Fin (a + 1)) (Fin m) F) :
    ∑ t, (alg.alpha t (outer x p) * alg.beta t M) • alg.coeff t = outer x (p ᵥ* M) := by
  rw [← alg.correct, outer_mul]

variable {D : F → F}

/-- **S1 (9) for one derivation** (see the module documentation). -/
theorem polar_return_gen (hD : IsDeriv D)
    (hα : ∀ t i j, D (alg.alpha t (unitMatrix i j)) = 0)
    (hβ : ∀ t i j, D (alg.beta t (unitMatrix i j)) = 0)
    (p : Fin (a + 1) → F) (R : (Fin (d + 1) → F) →ₗ[F] Matrix (Fin (a + 1)) (Fin m) F)
    (hpR : ∀ x, p ᵥ* R x = 0) (μ : Fin r → F)
    (hS : ∀ t x, alg.beta t (R x) = μ t * alg.alpha t (outer x p))
    (x x' : Fin (d + 1) → F) :
    ∑ t, (D (μ t) * (alg.alpha t (outer x p) * alg.alpha t (outer x' p))) • alg.coeff t =
      -(outer x' ((fun j => D (p j)) ᵥ* R x) + outer x ((fun j => D (p j)) ᵥ* R x')) := by
  set Dp : Fin (a + 1) → F := fun j => D (p j) with hDp
  set Dx : Fin (d + 1) → F := fun i => D (x i) with hDx
  -- the derivative of (S) at `x`
  have hS' : ∀ t, alg.beta t ((R x).map D) =
      D (μ t) * alg.alpha t (outer x p) +
        μ t * (alg.alpha t (outer Dx p) + alg.alpha t (outer x Dp)) := by
    intro t
    have h := congrArg D (hS t x)
    rw [form_deriv hD _ (hβ t), hD.mul, hD.form_outer _ (hα t)] at h
    rw [h]
    ring
  have key : ∀ t, D (μ t) * (alg.alpha t (outer x p) * alg.alpha t (outer x' p)) =
      alg.alpha t (outer x' p) * alg.beta t ((R x).map D) -
        alg.alpha t (outer x' p) * alg.beta t (R Dx) -
        alg.alpha t (outer x Dp) * alg.beta t (R x') := by
    intro t
    linear_combination (-(alg.alpha t (outer x' p))) * hS' t +
      alg.alpha t (outer x' p) * hS t Dx + alg.alpha t (outer x Dp) * hS t x'
  -- `p·(D R x) = −(Dp)·R x`
  have hpD : p ᵥ* (R x).map D = -(Dp ᵥ* R x) := by
    funext l
    have h := vecMul_deriv hD p (R x) l
    rw [hpR x, Pi.zero_apply, hD.map_zero] at h
    rw [Pi.neg_apply]
    linear_combination -h
  simp_rw [key, sub_smul, Finset.sum_sub_distrib]
  have e1 : ∑ t, (alg.alpha t (outer x' p) * alg.beta t ((R x).map D)) • alg.coeff t =
      outer x' (p ᵥ* (R x).map D) := identD_gen alg x' p _
  have e2 : ∑ t, (alg.alpha t (outer x' p) * alg.beta t (R Dx)) • alg.coeff t =
      outer x' (p ᵥ* R Dx) := identD_gen alg x' p _
  have e3 : ∑ t, (alg.alpha t (outer x Dp) * alg.beta t (R x')) • alg.coeff t =
      outer x (Dp ᵥ* R x') := identD_gen alg x Dp _
  rw [e1, e2, e3, hpD, hpR Dx]
  have h0 : outer x' (0 : Fin m → F) = 0 := by ext i j; simp [outer]
  have hneg : outer x' (-(Dp ᵥ* R x)) = -outer x' (Dp ᵥ* R x) := by
    ext i j; simp [outer]
  rw [h0, hneg]
  abel

/-- **The polar identity for several derivations** (S1 §5.1; see the module documentation). -/
theorem polar_zero_gen {ι₀ : Type} (D : ι₀ → F → F) (hD : ∀ i, IsDeriv (D i))
    (hα : ∀ i t k j, D i (alg.alpha t (unitMatrix k j)) = 0)
    (hβ : ∀ i t k j, D i (alg.beta t (unitMatrix k j)) = 0)
    (p : Fin (a + 1) → F) (R : (Fin (d + 1) → F) →ₗ[F] Matrix (Fin (a + 1)) (Fin m) F)
    (hpR : ∀ x, p ᵥ* R x = 0)
    (hinj : ∀ x, (∀ i, (fun j => D i (p j)) ᵥ* R x = 0) → x = 0) (μ : Fin r → F)
    (hS : ∀ t x, alg.beta t (R x) = μ t * alg.alpha t (outer x p))
    {ι : Type} [Fintype ι] (ξ ξ' : ι → Fin (d + 1) → F)
    (hq : ∀ t, μ t * ∑ j, alg.alpha t (outer (ξ j) p) * alg.alpha t (outer (ξ' j) p) = 0)
    (f : Module.Dual F (Fin (d + 1) → F)) :
    ∑ j, (f (ξ j) • ξ' j + f (ξ' j) • ξ j) = 0 := by
  classical
  -- the linear maps `G_i x = (D_i p)·R(x)`
  let G : ι₀ → (Fin (d + 1) → F) →ₗ[F] (Fin m → F) := fun i =>
    { toFun := fun x => (fun j => D i (p j)) ᵥ* R x
      map_add' := fun x y => by rw [map_add, Matrix.vecMul_add]
      map_smul' := fun c x => by rw [map_smul, Matrix.vecMul_smul]; rfl }
  have hG : ∀ i x, G i x = (fun j => D i (p j)) ᵥ* R x := fun i x => rfl
  -- for each `i`: `∑_j (ξ'_j ⊗ G_i ξ_j + ξ_j ⊗ G_i ξ'_j) = 0`
  have hrel : ∀ i, ∑ j, (outer (ξ' j) (G i (ξ j)) + outer (ξ j) (G i (ξ' j))) = 0 := by
    intro i
    have hsum : ∑ j, ∑ t, (D i (μ t) * (alg.alpha t (outer (ξ j) p) *
        alg.alpha t (outer (ξ' j) p))) • alg.coeff t = 0 := by
      rw [Finset.sum_comm]
      refine Finset.sum_eq_zero fun t _ => ?_
      rw [← Finset.sum_smul, ← Finset.mul_sum]
      by_cases ht : μ t = 0
      · rw [ht, (hD i).map_zero, zero_mul, zero_smul]
      · rw [(mul_eq_zero.mp (hq t)).resolve_left ht, mul_zero, zero_smul]
    have h2 : ∑ j, -(outer (ξ' j) (G i (ξ j)) + outer (ξ j) (G i (ξ' j))) = 0 := by
      rw [← hsum]
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [polar_return_gen alg (hD i) (hα i) (hβ i) p R hpR μ hS]
      rfl
    rw [Finset.sum_neg_distrib, neg_eq_zero] at h2
    exact h2
  -- the polar vector is linear in the form; the forms `x ↦ (G_i x)_l` span the dual space
  let Z : Submodule F (Module.Dual F (Fin (d + 1) → F)) :=
    { carrier := {g | ∑ j, (g (ξ j) • ξ' j + g (ξ' j) • ξ j) = 0}
      zero_mem' := by simp
      add_mem' := fun {g g'} hg hg' => by
        simp only [Set.mem_ofPred_eq] at hg hg' ⊢
        simp only [LinearMap.add_apply, add_smul]
        rw [show ∑ j, (g (ξ j) • ξ' j + g' (ξ j) • ξ' j + (g (ξ' j) • ξ j + g' (ξ' j) • ξ j)) =
            ∑ j, (g (ξ j) • ξ' j + g (ξ' j) • ξ j) + ∑ j, (g' (ξ j) • ξ' j + g' (ξ' j) • ξ j) by
          rw [← Finset.sum_add_distrib]
          exact Finset.sum_congr rfl fun j _ => by abel, hg, hg', add_zero]
      smul_mem' := fun c g hg => by
        simp only [Set.mem_ofPred_eq] at hg ⊢
        simp only [LinearMap.smul_apply, smul_eq_mul, mul_smul]
        rw [show ∑ j, (c • g (ξ j) • ξ' j + c • g (ξ' j) • ξ j) =
            c • ∑ j, (g (ξ j) • ξ' j + g (ξ' j) • ξ j) by
          rw [Finset.smul_sum]; exact Finset.sum_congr rfl fun j _ => by rw [smul_add], hg,
          smul_zero] }
  have hspan : Submodule.span F {g | ∃ i l, (LinearMap.proj l : (Fin m → F) →ₗ[F] F) ∘ₗ G i = g}
      ≤ Z := by
    rw [Submodule.span_le]
    rintro _ ⟨i, l, rfl⟩
    have h := congrArg (fun M : Matrix (Fin (d + 1)) (Fin m) F => fun k => M k l) (hrel i)
    show ∑ j, ((G i (ξ j)) l • ξ' j + (G i (ξ' j)) l • ξ j) = 0
    funext k
    have hk := congrFun h k
    simp only [Matrix.sum_apply, Matrix.add_apply, outer_apply, Matrix.zero_apply,
      Finset.sum_apply] at hk
    simp only [Finset.sum_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply]
    rw [← hk]
    refine Finset.sum_congr rfl fun j _ => ?_
    ring
  have htop : Submodule.span F {g | ∃ i l,
      (LinearMap.proj l : (Fin m → F) →ₗ[F] F) ∘ₗ G i = g} = ⊤ := by
    refine Submodule.span_eq_top_of_ne_zero fun x hx => ?_
    by_contra h
    push Not at h
    apply hx
    apply hinj
    intro i
    funext l
    have := h _ ⟨i, l, rfl⟩
    simpa [hG] using this
  rw [htop, top_le_iff] at hspan
  have hf : f ∈ Z := by rw [hspan]; exact Submodule.mem_top
  exact hf

end Polar

/-! ## The polar property of a normalized decomposition with `p = a + 1` rows -/

section Abstract

variable {K : Type u} [Field K] {d a m r : ℕ} (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)

/-- `a_t = (α_t(e_{i,0}))_i` (copy of `Rect.avecsR`). -/
def avecs (t : Fin r) : Fin (d + 1) → K := fun i => alg.alpha t (eA i 0)

/-- `a_t(x) = ∑_i x_i α_t(e_{i,0}) = α_t(x e₀ᵀ)` as a linear form (copy of `Rect.aform`). -/
def aform (t : Fin r) : (Fin (d + 1) → K) →ₗ[K] K where
  toFun x := ∑ i, x i * avecs alg t i
  map_add' x y := by simp [add_mul, Finset.sum_add_distrib]
  map_smul' c x := by simp [Finset.mul_sum, mul_assoc]

theorem aform_apply (t : Fin r) (x : Fin (d + 1) → K) :
    aform alg t x = ∑ i, x i * avecs alg t i := rfl

/-- `B_η = (β_t(emb η))_t` on `U = Y^a` (copy of `Rect.bmap`). -/
def bmap : (Fin a → Fin m → K) →ₗ[K] (Fin r → K) := bvec alg ∘ₗ emb

theorem bmap_apply (y : Fin a → Fin m → K) (t : Fin r) :
    bmap alg y t = alg.beta t (emb y) := rfl

theorem bmap_injective : Function.Injective (bmap alg) :=
  (G1 alg).comp emb_injective

/-- **The polar property** of a normalized decomposition (copy of `N4.QuadPolar`, with the
return map `E : X → U`): for an injective `E` with `B_{E x} = μ ⊙ A_x` and a quadric
`∑_j ξ_j ξ'_j` with `μ_t ∑_j a_t(ξ_j) a_t(ξ'_j) = 0` for all `t`, the polar vector
`∑_j (f(ξ_j) ξ'_j + f(ξ'_j) ξ_j)` vanishes for every `f`. -/
def QuadPolar : Prop :=
  ∀ (E : (Fin (d + 1) → K) →ₗ[K] (Fin a → Fin m → K)) (μ : Fin r → K), Function.Injective E →
    (∀ t x, alg.beta t (emb (E x)) = μ t * aform alg t x) →
    ∀ (ι : Type) [Fintype ι] (ξ ξ' : ι → Fin (d + 1) → K),
      (∀ t, μ t * ∑ j, aform alg t (ξ j) * aform alg t (ξ' j) = 0) →
      ∀ f : Module.Dual K (Fin (d + 1) → K), ∑ j, (f (ξ j) • ξ' j + f (ξ' j) • ξ j) = 0

/-- **The active forms span** (copy of `N4.span_active_eq_top`): S1 §5.1, "die aktiven linken
Formen spannen X*". -/
theorem span_active_eq_top (E : (Fin (d + 1) → K) →ₗ[K] (Fin a → Fin m → K)) (μ : Fin r → K)
    (hE : Function.Injective E) (hS : ∀ t x, alg.beta t (emb (E x)) = μ t * aform alg t x) :
    Submodule.span K {f | ∃ t, μ t ≠ 0 ∧ aform alg t = f} = ⊤ := by
  refine Submodule.span_eq_top_of_ne_zero fun x hx => ?_
  by_contra h
  push Not at h
  apply hx
  apply hE
  apply bmap_injective alg
  funext t
  rw [map_zero, map_zero, Pi.zero_apply, bmap_apply, hS]
  by_cases ht : μ t = 0
  · rw [ht, zero_mul]
  · rw [h _ ⟨t, ht, rfl⟩, mul_zero]

/-- **The weighted quadric vanishes** (copy of `N4.quad_vanish`). -/
theorem quad_vanish (hQ : QuadPolar alg) (E : (Fin (d + 1) → K) →ₗ[K] (Fin a → Fin m → K))
    (μ : Fin r → K) (hE : Function.Injective E)
    (hS : ∀ t x, alg.beta t (emb (E x)) = μ t * aform alg t x)
    {ι : Type} [Fintype ι] (ξ ξ' : ι → Fin (d + 1) → K)
    (hq : ∀ t, μ t * ∑ j, aform alg t (ξ j) * aform alg t (ξ' j) = 0)
    (f : Module.Dual K (Fin (d + 1) → K)) : ∑ j, f (ξ j) * f (ξ' j) = 0 := by
  classical
  have hP := hQ E μ hE hS ι ξ ξ' hq
  have hadd : ∀ f g : Module.Dual K (Fin (d + 1) → K), ∑ j, (f + g) (ξ j) * (f + g) (ξ' j) =
      ∑ j, f (ξ j) * f (ξ' j) + ∑ j, g (ξ j) * g (ξ' j) := by
    intro f g
    have h := congrArg g (hP f)
    rw [map_sum, map_zero] at h
    rw [← Finset.sum_add_distrib, ← sub_eq_zero, ← Finset.sum_sub_distrib, ← h]
    refine Finset.sum_congr rfl fun j _ => ?_
    simp only [LinearMap.add_apply, map_add, map_smul, smul_eq_mul]
    ring
  let Z : Submodule K (Module.Dual K (Fin (d + 1) → K)) :=
    { carrier := {f | ∑ j, f (ξ j) * f (ξ' j) = 0}
      zero_mem' := by simp
      add_mem' := fun {f g} hf hg => by
        simp only [Set.mem_ofPred_eq] at hf hg ⊢
        rw [hadd, hf, hg, add_zero]
      smul_mem' := fun c f hf => by
        simp only [Set.mem_ofPred_eq] at hf ⊢
        simp only [LinearMap.smul_apply, smul_eq_mul]
        rw [show ∑ j, c * f (ξ j) * (c * f (ξ' j)) = c * c * ∑ j, f (ξ j) * f (ξ' j) by
          rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun j _ => by ring, hf, mul_zero] }
  have hspan : Submodule.span K {f | ∃ t, μ t ≠ 0 ∧ aform alg t = f} ≤ Z := by
    rw [Submodule.span_le]
    rintro _ ⟨t, ht, rfl⟩
    exact (mul_eq_zero.mp (hq t)).resolve_left ht
  rw [span_active_eq_top alg E μ hE hS, top_le_iff] at hspan
  have hf : f ∈ Z := by rw [hspan]; exact Submodule.mem_top
  exact hf

/-- **Weighted quadric injectivity** (S1 §5.1; copy of `N4.quadric_injective`): an upper
triangular coefficient matrix `c` with `μ_t ∑_{i,j} c_{ij} a_{t,i} a_{t,j} = 0` for all `t` is
zero. -/
theorem quadric_injective (hQ : QuadPolar alg)
    (E : (Fin (d + 1) → K) →ₗ[K] (Fin a → Fin m → K))
    (μ : Fin r → K) (hE : Function.Injective E)
    (hS : ∀ t x, alg.beta t (emb (E x)) = μ t * aform alg t x)
    (c : Fin (d + 1) → Fin (d + 1) → K) (hc : ∀ i j, j < i → c i j = 0)
    (hq : ∀ t, μ t * ∑ i, ∑ j, c i j * avecs alg t i * avecs alg t j = 0) : c = 0 := by
  classical
  set e : Fin (d + 1) → Fin (d + 1) → K := fun i => Pi.single i 1 with he
  let ξ : Fin (d + 1) × Fin (d + 1) → Fin (d + 1) → K := fun ij => c ij.1 ij.2 • e ij.1
  let ξ' : Fin (d + 1) × Fin (d + 1) → Fin (d + 1) → K := fun ij => e ij.2
  have hae : ∀ t i, aform alg t (e i) = avecs alg t i := by
    intro t i
    rw [aform_apply, Finset.sum_eq_single i]
    · simp [he]
    · intro j _ hj
      simp [he, hj]
    · simp
  have hq' : ∀ t, μ t * ∑ j, aform alg t (ξ j) * aform alg t (ξ' j) = 0 := by
    intro t
    rw [← hq t, Fintype.sum_prod_type]
    congr 1
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    simp only [ξ, ξ', map_smul, smul_eq_mul, hae]
  let ev : Fin (d + 1) → Module.Dual K (Fin (d + 1) → K) := fun a => LinearMap.proj a
  have hev : ∀ a i, ev a (e i) = if a = i then 1 else 0 := by
    intro a i
    simp [ev, he, Pi.single_apply]
  have hsum2 : ∀ a b, ∑ i, ∑ j, (if a = i then (1 : K) else 0) * (if b = j then 1 else 0) *
      c i j = c a b := by
    intro a b
    simp only [ite_mul, one_mul, zero_mul]
    simp [Finset.sum_ite_eq]
  have hdiag : ∀ a, c a a = 0 := by
    intro a
    have h := quad_vanish alg hQ E μ hE hS ξ ξ' hq' (ev a)
    rw [Fintype.sum_prod_type] at h
    have e1 : ∑ i, ∑ j, ev a (ξ (i, j)) * ev a (ξ' (i, j)) = ∑ i, ∑ j,
        (if a = i then (1 : K) else 0) * (if a = j then 1 else 0) * c i j := by
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
      simp only [ξ, ξ', map_smul, smul_eq_mul, hev]
      ring
    rw [← hsum2 a a, ← e1, h]
  have hoff : ∀ a b, c a b + c b a = 0 := by
    intro a b
    have h := congrArg (ev b) (hQ E μ hE hS _ ξ ξ' hq' (ev a))
    rw [map_sum, map_zero, Fintype.sum_prod_type] at h
    have e1 : ∑ i, ∑ j, ev b (ev a (ξ (i, j)) • ξ' (i, j) + ev a (ξ' (i, j)) • ξ (i, j)) =
        ∑ i, ∑ j, ((if a = i then (1 : K) else 0) * (if b = j then 1 else 0) * c i j +
          (if b = i then (1 : K) else 0) * (if a = j then 1 else 0) * c i j) := by
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
      simp only [ξ, ξ', map_add, map_smul, smul_eq_mul, hev]
      ring
    simp only [Finset.sum_add_distrib] at e1
    rw [← hsum2 a b, ← hsum2 b a, ← e1, h]
  funext i j
  rcases lt_trichotomy i j with h | h | h
  · have := hoff i j
    rw [hc j i h, add_zero] at this
    exact this
  · subst h; exact hdiag i
  · exact hc i j h

end Abstract

end PlusOne
end YangBounds

/-! ## Axiom check (output appears in the build log)

Expected for each: `[propext, Classical.choice, Quot.sound]`. -/

#print axioms YangBounds.PlusOne.form_deriv
#print axioms YangBounds.PlusOne.polar_return_gen
#print axioms YangBounds.PlusOne.polar_zero_gen
#print axioms YangBounds.PlusOne.span_active_eq_top
#print axioms YangBounds.PlusOne.quad_vanish
#print axioms YangBounds.PlusOne.quadric_injective
