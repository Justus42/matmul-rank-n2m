module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.PlusOneGeneric
public import YangBounds.N4Barrier

@[expose] public section

/-!
# Stapleton plus one, stage E3: return maps, the two-kernel barrier and (10)

Exploration package `erkundung/format-npm/lean/paket-stapleton/`, outside the project stages,
not checked, no status. Prose source: `erkundung/format-npm/chatgpt-stapleton-plus-eins.md`
(S1), §5 and §5.2. Templates: `erkundung/n2n/lean/paket-rechteck/RectFamily.lean` (return maps)
and `erkundung/n2n/lean/paket-n4/N4Barrier.lean` (barrier, (P_s), (K5)); both for `p = 2`.

Every definition and proof below is a copy of the one named in its docstring, with `Fin 2`
replaced by `Fin (a + 1)` and `Y = K^m` replaced by `U = Y^a` (`Fin a → Fin m → K`) on the
side of the second factor, and `m` replaced by `a·m` where `dim U` occurs. `N4.exists_dual_one_zero`
and `N4.proportional_of_polar` are about `X` only and are used unchanged.

## Notation

* `X = K^n`, `n = d + 1`, `U = Y^a`; `a_t(x) = aform alg t x = α_t(x e₀ᵀ)`,
  `B_η = β_t(emb η)` (`bmap`); `u_t = a_t(e₀) = avecs alg t 0`.
* `D_R = kerR alg`, the common kernel of `F_1, …, F_d` on `U`. Same definition as
  `PlusOneBasis.commonKer` (equal by `rfl`); renamed because this file does not import
  `PlusOneBasis` and both are imported together in the axiom check.
* `IsFamily alg η E`: `u_t B_{E x} = a_t(x) B_η` for all `x, t`. This is S1 §5:
  `B_{E_η x} = q_x B_η = μ_η A_x` with `μ_η = B_η / u`.
* `prodSpan alg D = 𝒜 B(D)`, the span of all `a(x) ⊘ u ⊙ B_η` with `η ∈ D`.

## Main results

* `exists_family`, `family_injective` (S1 §5, first paragraph): every `η ∈ D_R` has a return
  map `E_η : X → U`, injective for `η ≠ 0`.
* `two_kernel_barrier` (S1 §5.2): for independent `η, η'` in `U` with return maps, the return
  images meet in dimension at most one. It needs `QuadPolar` (`PlusOneQuadric`).
* `multi_kernel_bound` (S1 §5.2): for `D ≤ D_R` with `s = dim D ≥ 2`,
  `dim 𝒜B(D) ≥ s + 2n − 3`.
* `kernel_bound` (S1 (10)): `s = dim D_R ≥ 2` implies `s + 2d ≤ a·m + 1`, i.e.
  `k = b − s ≥ 2d − 1`.
* `gen_two_kernel_barrier`, `gen_multi_kernel_bound`, `gen_kernel_bound`: the same at the
  generic point `genAlg alg` of `PlusOneGeneric`, for every decomposition with nonzero left
  forms over every field `K`.
* `family_comm`, `Fq_family_comm` (S1 (11)): `F_i(E_η e_j) = F_j(E_η e_i)`; `family_zero`:
  `E_η e₀ = η`.

Not in this file: the equality case of (10) (`𝒜B(D_R) = B`, so that the `G_i` jointly span
`U'`); it is needed only for `⟨4,3,m⟩` (stage E5).

No `sorry`, no own axiom, no `native_decide`.
-/

namespace YangBounds
namespace PlusOne

open Module YangN4Haupt Matrix
open N4 (exists_dual_one_zero proportional_of_polar exists_pair_of_two_le_finrank)

universe u

/-! ## Return maps on `U = Y^a` -/

section Family

variable {K : Type u} [Field K] {d a m r : ℕ} (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)

theorem φ_apply_apply (i : Fin (d + 1)) (y : Fin a → Fin m → K) (t : Fin r) :
    φ alg i y t = avecs alg t i * alg.beta t (emb y) := rfl

theorem emb_ne_zero {y : Fin a → Fin m → K} (hy : y ≠ 0) :
    (emb y : Matrix (Fin (a + 1)) (Fin m) K) ≠ 0 := by
  intro h
  apply hy
  apply emb_injective (K := K) (m := m)
  rw [h, map_zero]

theorem finrank_U : finrank K (Fin a → Fin m → K) = a * m := by
  rw [Module.finrank_pi_fintype]
  simp

/-- **(SN)** from (N2): if `a_t(u) b_t(y) = 0` for all `t` and `y ≠ 0`, then `u = 0`. -/
theorem psi_nonsing (h2 : SN2 alg) (u : Fin (d + 1) → K) (y : Fin a → Fin m → K) (hy : y ≠ 0)
    (h : ∀ t, aform alg t u * alg.beta t (emb y) = 0) : u = 0 := by
  have hli := h2 (emb y) (emb_ne_zero hy)
  rw [Fintype.linearIndependent_iff] at hli
  funext i
  apply hli u
  funext t
  have := h t
  simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply]
  rw [← this, aform_apply, Finset.sum_mul]
  refine Finset.sum_congr rfl fun j _ => ?_
  show u j * (alg.alpha t (eA j 0) * alg.beta t (emb y)) = _
  simp only [avecs]
  ring

/-- **The family `E_y`** (prose (6), (S_y)): for `y` with `F_i(y) = 0` for all `i` there is a
linear `E : K^n → K^m` with `a_{t,0} b_t(E u) = a_t(u) b_t(y)`. -/
theorem exists_family (y : Fin a → Fin m → K) (hN : ∀ i, Fq alg i y = 0) :
    ∃ E : (Fin (d + 1) → K) →ₗ[K] (Fin a → Fin m → K),
      ∀ u t, avecs alg t 0 * alg.beta t (emb (E u)) = aform alg t u * alg.beta t (emb y) := by
  classical
  -- `f_j(y) ∈ J = f_0(U)` for every `j` (prose: `Ψ(X, y) ⊆ J`)
  have hz : ∀ j : Fin (d + 1), ∃ z, φ alg 0 z = φ alg j y := by
    intro j
    refine Fin.cases ⟨y, rfl⟩ (fun i => ?_) j
    have h0 := hN i
    have : φ alg i.succ y ∈ J alg := by
      rw [← π_eq_zero_iff]
      exact h0
    obtain ⟨z, hz⟩ := this
    exact ⟨z, hz⟩
  choose z hz using hz
  let g : (Fin (d + 1) → K) →ₗ[K] (Fin a → Fin m → K) :=
    { toFun := fun u => ∑ j, u j • z j
      map_add' := fun u v => by simp [add_smul, Finset.sum_add_distrib]
      map_smul' := fun c u => by simp [Finset.smul_sum, smul_smul] }
  have hg : ∀ u, g u = ∑ j, u j • z j := fun _ => rfl
  refine ⟨g, fun u t => ?_⟩
  have h := congrFun (congrArg (φ alg 0) (hg u)) t
  rw [map_sum] at h
  simp only [map_smul] at h
  rw [Finset.sum_apply] at h
  simp only [Pi.smul_apply, smul_eq_mul, hz] at h
  rw [← φ_apply_apply, h, aform_apply, Finset.sum_mul]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [φ_apply_apply]
  ring

/-- `E_y` is injective for `y ≠ 0` (by (SN)). -/
theorem family_injective (h2 : SN2 alg) {y : Fin a → Fin m → K} (hy : y ≠ 0)
    (E : (Fin (d + 1) → K) →ₗ[K] (Fin a → Fin m → K))
    (hE : ∀ u t, avecs alg t 0 * alg.beta t (emb (E u)) = aform alg t u * alg.beta t (emb y)) :
    Function.Injective E := by
  rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
  intro u hu
  apply psi_nonsing alg h2 u y hy
  intro t
  rw [← hE u t, hu, map_zero, map_zero, mul_zero]

/-- The subspace `Y_Z = {y : b_t(y) = 0 for t ∈ Z}`. -/
def ySub (Z : Finset (Fin r)) : Submodule K (Fin a → Fin m → K) := (coordZero Z).comap (bmap alg)

theorem mem_ySub {Z : Finset (Fin r)} {y : Fin a → Fin m → K} :
    y ∈ ySub alg Z ↔ ∀ t ∈ Z, alg.beta t (emb y) = 0 := Iff.rfl

/-- `dim U_Z ≥ a·m − |Z|`. -/
theorem finrank_ySub_ge (Z : Finset (Fin r)) : a * m ≤ finrank K (ySub alg Z) + Z.card := by
  classical
  let pr : (Fin r → K) →ₗ[K] (Z → K) := LinearMap.pi fun t : Z => LinearMap.proj (t : Fin r)
  have hker : LinearMap.ker (pr ∘ₗ bmap alg) = ySub alg Z := by
    ext y
    simp only [LinearMap.mem_ker, LinearMap.comp_apply, mem_ySub]
    constructor
    · intro h t ht
      have := congrFun h ⟨t, ht⟩
      simpa [pr, bmap_apply] using this
    · intro h
      funext t
      simpa [pr, bmap_apply] using h t t.2
  have hrn := LinearMap.finrank_range_add_finrank_ker (pr ∘ₗ bmap alg)
  rw [hker, finrank_U] at hrn
  have hle : finrank K (LinearMap.range (pr ∘ₗ bmap alg)) ≤ Z.card := by
    refine (Submodule.finrank_le _).trans ?_
    rw [Module.finrank_fintype_fun_eq_card, Fintype.card_coe]
  omega


end Family

/-! ## The return maps, the product span and the common kernel -/

section Family2

variable {K : Type u} [Field K] {d a m r : ℕ} (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)

/-- **The return map** `E_y` (prose (S_y)): `a_{t,0} b_t(E x) = a_t(x) b_t(y)` for all `x, t`. -/
def IsFamily (y : Fin a → Fin m → K) (E : (Fin (d + 1) → K) →ₗ[K] (Fin a → Fin m → K)) : Prop :=
  ∀ x t, avecs alg t 0 * alg.beta t (emb (E x)) = aform alg t x * alg.beta t (emb y)

/-- The common kernel `D_R` of `F_1, …, F_d` (as `PlusOneBasis.commonKer`). -/
def kerR : Submodule K (Fin a → Fin m → K) := ⨅ i, LinearMap.ker (Fq alg i)

theorem mem_kerR {y : Fin a → Fin m → K} : y ∈ kerR alg ↔ ∀ i, Fq alg i y = 0 := by
  simp [kerR, Submodule.mem_iInf]

/-- Every `y ∈ D` has a return map (prose §3.1, from `Rect.exists_family`). -/
theorem exists_isFamily {y : Fin a → Fin m → K} (hy : y ∈ kerR alg) :
    ∃ E, IsFamily alg y E :=
  exists_family alg y ((mem_kerR alg).mp hy)

/-- `E_y` is injective for `y ≠ 0`. -/
theorem isFamily_injective (h2 : SN2 alg) {y : Fin a → Fin m → K} (hy : y ≠ 0)
    {E : (Fin (d + 1) → K) →ₗ[K] (Fin a → Fin m → K)} (hE : IsFamily alg y E) : Function.Injective E :=
  family_injective alg h2 hy E hE

/-- (S_y) with `μ_t = b_t(y) / a_{t,0}`: `b_t(E x) = μ_t a_t(x)`. -/
theorem isFamily_mu (h1 : SN1 alg) {y : Fin a → Fin m → K}
    {E : (Fin (d + 1) → K) →ₗ[K] (Fin a → Fin m → K)} (hE : IsFamily alg y E) (t : Fin r)
    (x : Fin (d + 1) → K) :
    alg.beta t (emb (E x)) = alg.beta t (emb y) / avecs alg t 0 * aform alg t x := by
  have ha : avecs alg t 0 ≠ 0 := h1 t
  have h := hE x t
  field_simp
  linear_combination h

/-- `a(x) ⊘ u ⊙ b(y)`. -/
def psiU (x : Fin (d + 1) → K) (y : Fin a → Fin m → K) : Fin r → K :=
  fun t => aform alg t x * alg.beta t (emb y) / avecs alg t 0

/-- `𝒜 ⊙ b(D)`: the span of all `a(x) ⊘ u ⊙ b(y)` with `y ∈ D`. -/
def prodSpan (D : Submodule K (Fin a → Fin m → K)) : Submodule K (Fin r → K) :=
  Submodule.span K {w | ∃ x, ∃ y ∈ D, psiU alg x y = w}

theorem psiU_mem_prodSpan {D : Submodule K (Fin a → Fin m → K)} (x : Fin (d + 1) → K) {y : Fin a → Fin m → K}
    (hy : y ∈ D) : psiU alg x y ∈ prodSpan alg D :=
  Submodule.subset_span ⟨x, y, hy, rfl⟩

theorem prodSpan_mono {D D' : Submodule K (Fin a → Fin m → K)} (h : D ≤ D') :
    prodSpan alg D ≤ prodSpan alg D' := by
  refine Submodule.span_mono ?_
  rintro _ ⟨x, y, hy, rfl⟩
  exact ⟨x, y, h hy, rfl⟩

/-- `b(E_y x) = a(x) ⊘ u ⊙ b(y)`. -/
theorem bmap_family (h1 : SN1 alg) {y : Fin a → Fin m → K}
    {E : (Fin (d + 1) → K) →ₗ[K] (Fin a → Fin m → K)} (hE : IsFamily alg y E) (x : Fin (d + 1) → K) :
    bmap alg (E x) = psiU alg x y := by
  funext t
  rw [bmap_apply, isFamily_mu alg h1 hE, psiU]
  ring

/-- `1 ∈ 𝒜`: `b(D) ⊆ 𝒜 ⊙ b(D)`. -/
theorem map_bmap_le_prodSpan (h1 : SN1 alg) (D : Submodule K (Fin a → Fin m → K)) :
    D.map (bmap alg) ≤ prodSpan alg D := by
  rintro _ ⟨y, hy, rfl⟩
  have he : psiU alg (Pi.single 0 1) y = bmap alg y := by
    funext t
    have ha : avecs alg t 0 ≠ 0 := h1 t
    have hae : aform alg t (Pi.single 0 1) = avecs alg t 0 := by
      rw [aform_apply, Finset.sum_eq_single 0]
      · simp
      · intro j _ hj
        simp [hj]
      · simp
    rw [psiU, hae, bmap_apply]
    field_simp
  rw [← he]
  exact psiU_mem_prodSpan alg _ hy

/-- On `D ∩ Y_Z` the products vanish on the coordinates `Z`. -/
theorem prodSpan_le_coordZero {D : Submodule K (Fin a → Fin m → K)} {Z : Finset (Fin r)}
    (h : D ≤ ySub alg Z) : prodSpan alg D ≤ coordZero Z := by
  rw [prodSpan, Submodule.span_le]
  rintro _ ⟨x, y, hy, rfl⟩ t ht
  simp only [psiU, (mem_ySub alg).mp (h hy) t ht, mul_zero, zero_div]

/-- `𝒜 ⊙ b(D) ⊆ ℬ` for `D` inside the common kernel. -/
theorem prodSpan_le_range_bmap (h1 : SN1 alg) {D : Submodule K (Fin a → Fin m → K)}
    (hD : D ≤ kerR alg) : prodSpan alg D ≤ LinearMap.range (bmap alg) := by
  rw [prodSpan, Submodule.span_le]
  rintro _ ⟨x, y, hy, rfl⟩
  obtain ⟨E, hE⟩ := exists_isFamily alg (hD hy)
  exact ⟨E x, bmap_family alg h1 hE x⟩

end Family2

/-! ## The two-kernel barrier (I1) -/

section Barrier

variable {K : Type u} [Field K] {d a m r : ℕ} (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)

/-- Two independent vectors in a subspace of dimension at least two. -/
theorem exists_pair_of_two_le_finrank {V : Type*} [AddCommGroup V] [Module K V]
    (N : Submodule K V) [FiniteDimensional K N] (h : 2 ≤ finrank K N) :
    ∃ y₀ ∈ N, ∃ y₁ ∈ N, LinearIndependent K ![y₀, y₁] := by
  have : Nontrivial N := Module.nontrivial_of_finrank_pos (R := K) (by omega)
  obtain ⟨y₀, hy₀⟩ := exists_ne (0 : N)
  obtain ⟨y₁, h⟩ := exists_linearIndependent_pair_of_one_lt_finrank (R := K) (by omega) hy₀
  refine ⟨y₀, y₀.2, y₁, y₁.2, ?_⟩
  have := h.map' N.subtype (Submodule.ker_subtype N)
  convert this using 1
  funext i
  fin_cases i <;> rfl

/-- **The two-kernel barrier (I1)** (prose §3.4): for independent `y', y''` with return maps
`E', E''`, the images meet in dimension at most one. -/
theorem two_kernel_barrier (h1 : SN1 alg) (h2 : SN2 alg) (hQ : QuadPolar alg)
    {y' y'' : Fin a → Fin m → K} (hy : LinearIndependent K ![y', y''])
    {E' E'' : (Fin (d + 1) → K) →ₗ[K] (Fin a → Fin m → K)} (hE' : IsFamily alg y' E')
    (hE'' : IsFamily alg y'' E'') :
    finrank K (LinearMap.range E' ⊓ LinearMap.range E'' : Submodule K (Fin a → Fin m → K)) ≤ 1 := by
  classical
  by_contra hlt
  push Not at hlt
  set V := (LinearMap.range E' ⊓ LinearMap.range E'' : Submodule K (Fin a → Fin m → K)) with hV
  -- two independent vectors `w₁, w₂` in the intersection
  obtain ⟨w₁, hw₁, w₂, hw₂, hw⟩ := exists_pair_of_two_le_finrank V (by omega)
  obtain ⟨x₁, rfl⟩ := hw₁.1
  obtain ⟨x₂, rfl⟩ := hw₂.1
  obtain ⟨z₁, hz₁⟩ := hw₁.2
  obtain ⟨z₂, hz₂⟩ := hw₂.2
  have hy'0 : y' ≠ 0 := hy.ne_zero 0
  have hinj' := isFamily_injective alg h2 hy'0 hE'
  -- `x₁, x₂` are independent
  have hx : LinearIndependent K ![x₁, x₂] := by
    refine LinearIndependent.of_comp E' ?_
    convert hw using 1
    funext i
    fin_cases i <;> rfl
  -- coordinates: `a_t(x_i) b_t(y') = a_t(z_i) b_t(y'')`
  have coord : ∀ (x z : Fin (d + 1) → K), E'' z = E' x →
      ∀ t, aform alg t x * alg.beta t (emb y') = aform alg t z * alg.beta t (emb y'') := by
    intro x z h t
    rw [← hE' x t, ← hE'' z t, h]
  have c₁ := coord x₁ z₁ hz₁
  have c₂ := coord x₂ z₂ hz₂
  -- the quadric `x₁ z₂ − x₂ z₁` with weight `μ' = b(y') ⊘ u`
  set μ : Fin r → K := fun t => alg.beta t (emb y') / avecs alg t 0 with hμ
  have hS : ∀ t x, alg.beta t (emb (E' x)) = μ t * aform alg t x :=
    fun t x => isFamily_mu alg h1 hE' t x
  have hq : ∀ t, μ t * ∑ j, aform alg t (![x₁, x₂] j) * aform alg t (![z₂, -z₁] j) = 0 := by
    intro t
    rw [Fin.sum_univ_two]
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, map_neg]
    rw [hμ, div_mul_eq_mul_div, div_eq_zero_iff]
    left
    linear_combination aform alg t z₂ * c₁ t - aform alg t z₁ * c₂ t
  have hP := hQ E' μ hinj' hS (Fin 2) ![x₁, x₂] ![z₂, -z₁] hq
  have hq0 := quad_vanish alg hQ E' μ hinj' hS ![x₁, x₂] ![z₂, -z₁] hq
  obtain ⟨c, hcz₁, -⟩ := proportional_of_polar (z₁ := z₁) (z₂ := z₂) hx
    (fun f => by
      have h := hP f
      rw [Fin.sum_univ_two] at h
      simp only [Matrix.cons_val_zero, Matrix.cons_val_one, map_neg, smul_neg, neg_smul] at h
      linear_combination (norm := module) h)
    (fun f => by
      have h := hq0 f
      rw [Fin.sum_univ_two] at h
      simp only [Matrix.cons_val_zero, Matrix.cons_val_one, map_neg] at h
      linear_combination h)
  -- then `a(x₁) ⊙ b(y' − c y'') = 0`, so `x₁ = 0` by (SN)
  have hyc : y' - c • y'' ≠ 0 := by
    intro h0
    have := (LinearIndependent.pair_iff.mp hy) 1 (-c)
      (by rw [one_smul, neg_smul, ← sub_eq_add_neg]; exact h0)
    exact one_ne_zero this.1
  have hx₁ : x₁ = 0 := by
    refine psi_nonsing alg h2 x₁ (y' - c • y'') hyc fun t => ?_
    have h := c₁ t
    rw [hcz₁, map_smul, smul_eq_mul] at h
    rw [map_sub, map_smul, map_sub, map_smul, smul_eq_mul]
    linear_combination h
  exact hx.ne_zero 0 (by simpa using hx₁)

end Barrier

/-! ## (P7), (P_s) and (K5) -/

section Bounds

variable {K : Type u} [Field K] {d a m r : ℕ} (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)

/-- `dim (E'(X) + E''(X)) ≥ 2n − 1`, from (I1). -/
theorem finrank_sup_ranges_ge (h1 : SN1 alg) (h2 : SN2 alg) (hQ : QuadPolar alg)
    {y' y'' : Fin a → Fin m → K} (hy : LinearIndependent K ![y', y''])
    {E' E'' : (Fin (d + 1) → K) →ₗ[K] (Fin a → Fin m → K)} (hE' : IsFamily alg y' E')
    (hE'' : IsFamily alg y'' E'') :
    2 * d + 1 ≤
      finrank K (LinearMap.range E' ⊔ LinearMap.range E'' : Submodule K (Fin a → Fin m → K)) := by
  have hb := two_kernel_barrier alg h1 h2 hQ hy hE' hE''
  have hy'0 : y' ≠ 0 := by simpa using hy.ne_zero 0
  have hy''0 : y'' ≠ 0 := by simpa using hy.ne_zero 1
  have hr' : finrank K (LinearMap.range E') = d + 1 := by
    rw [LinearMap.finrank_range_of_inj (isFamily_injective alg h2 hy'0 hE'),
      Module.finrank_fin_fun]
  have hr'' : finrank K (LinearMap.range E'') = d + 1 := by
    rw [LinearMap.finrank_range_of_inj (isFamily_injective alg h2 hy''0 hE''),
      Module.finrank_fin_fun]
  have := Submodule.finrank_sup_add_finrank_inf_eq (LinearMap.range E') (LinearMap.range E'')
  omega

/-- `b(E'(X) + E''(X)) ⊆ 𝒜 ⊙ b(D)` for `y', y'' ∈ D`. -/
theorem map_sup_ranges_le_prodSpan (h1 : SN1 alg) {D : Submodule K (Fin a → Fin m → K)}
    {y' y'' : Fin a → Fin m → K} (hy' : y' ∈ D) (hy'' : y'' ∈ D)
    {E' E'' : (Fin (d + 1) → K) →ₗ[K] (Fin a → Fin m → K)} (hE' : IsFamily alg y' E')
    (hE'' : IsFamily alg y'' E'') :
    (LinearMap.range E' ⊔ LinearMap.range E'').map (bmap alg) ≤ prodSpan alg D := by
  rw [Submodule.map_sup, sup_le_iff]
  constructor
  · rintro _ ⟨_, ⟨x, rfl⟩, rfl⟩
    rw [bmap_family alg h1 hE']
    exact psiU_mem_prodSpan alg x hy'
  · rintro _ ⟨_, ⟨x, rfl⟩, rfl⟩
    rw [bmap_family alg h1 hE'']
    exact psiU_mem_prodSpan alg x hy''

/-- **(P7)** for the span of two return pairs (prose §3.4): for `D' = span {y', y''}`,
`𝒜 ⊙ b(D') = b(E'(X) + E''(X))`. -/
theorem prodSpan_pair_eq (h1 : SN1 alg) {y' y'' : Fin a → Fin m → K}
    {E' E'' : (Fin (d + 1) → K) →ₗ[K] (Fin a → Fin m → K)} (hE' : IsFamily alg y' E')
    (hE'' : IsFamily alg y'' E'') :
    prodSpan alg (Submodule.span K {y', y''}) =
      (LinearMap.range E' ⊔ LinearMap.range E'').map (bmap alg) := by
  refine le_antisymm ?_ (map_sup_ranges_le_prodSpan alg h1
    (Submodule.subset_span (by simp)) (Submodule.subset_span (by simp)) hE' hE'')
  rw [prodSpan, Submodule.span_le]
  rintro _ ⟨x, y, hy, rfl⟩
  obtain ⟨a, b, rfl⟩ := Submodule.mem_span_pair.mp hy
  refine ⟨E' (a • x) + E'' (b • x), Submodule.add_mem_sup ⟨_, rfl⟩ ⟨_, rfl⟩, ?_⟩
  rw [map_add, bmap_family alg h1 hE', bmap_family alg h1 hE'']
  funext t
  simp only [psiU, Pi.add_apply, map_smul, map_add, smul_eq_mul]
  ring

/-- **(P7)** (prose §3.4): if `D` contains independent `y', y''` and lies in the common kernel,
then `dim (𝒜 ⊙ b(D)) ≥ 2n − 1` (`= 7` for `n = 4`). -/
theorem finrank_prodSpan_ge_of_pair (h1 : SN1 alg) (h2 : SN2 alg) (hQ : QuadPolar alg)
    {D : Submodule K (Fin a → Fin m → K)} (hD : D ≤ kerR alg) {y' y'' : Fin a → Fin m → K}
    (hy' : y' ∈ D) (hy'' : y'' ∈ D) (hy : LinearIndependent K ![y', y'']) :
    2 * d + 1 ≤ finrank K (prodSpan alg D) := by
  obtain ⟨E', hE'⟩ := exists_isFamily alg (hD hy')
  obtain ⟨E'', hE''⟩ := exists_isFamily alg (hD hy'')
  have hle := Submodule.finrank_mono (map_sup_ranges_le_prodSpan alg h1 hy' hy'' hE' hE'')
  have heq : finrank K ((LinearMap.range E' ⊔ LinearMap.range E'').map (bmap alg)) =
      finrank K (LinearMap.range E' ⊔ LinearMap.range E'' : Submodule K (Fin a → Fin m → K)) :=
    ((Submodule.equivMapOfInjective _ (bmap_injective alg) _).finrank_eq).symm
  have := finrank_sup_ranges_ge alg h1 h2 hQ hy hE' hE''
  omega

/-- **The multi-kernel bound (P_s)** (prose §3.4): for a subspace `D` of the common kernel with
`s = dim D ≥ 2`, `dim (𝒜 ⊙ b(D)) ≥ s + 2n − 3` (`= s + 5` for `n = 4`). -/
theorem multi_kernel_bound (h1 : SN1 alg) (h2 : SN2 alg) (hQ : QuadPolar alg)
    {D : Submodule K (Fin a → Fin m → K)} (hD : D ≤ kerR alg) (hs : 2 ≤ finrank K D) :
    finrank K D + 2 * d ≤ finrank K (prodSpan alg D) + 1 := by
  classical
  set s := finrank K D with hsdef
  -- `b(D)` and `s − 2` coordinates on which it projects onto `F^{s−2}`
  set A : Submodule K (Fin r → K) := D.map (bmap alg) with hA
  have hAdim : finrank K A = s :=
    ((Submodule.equivMapOfInjective _ (bmap_injective alg) D).finrank_eq).symm
  obtain ⟨Z, hZc, hZ⟩ := exists_coords A (s - 2) (by omega)
  -- `D' = D ∩ Y_Z` has dimension at least two
  have hD'2 : 2 ≤ finrank K (D ⊓ ySub alg Z : Submodule K (Fin a → Fin m → K)) := by
    have h1' := finrank_ySub_ge alg Z
    have h2' := Submodule.finrank_sup_add_finrank_inf_eq D (ySub alg Z)
    have h3 : finrank K (D ⊔ ySub alg Z : Submodule K _) ≤ a * m := by
      refine (Submodule.finrank_le _).trans ?_
      rw [finrank_U]
    omega
  obtain ⟨y₀, hy₀, y₁, hy₁, hind⟩ := exists_pair_of_two_le_finrank _ hD'2
  have hP7 := finrank_prodSpan_ge_of_pair alg h1 h2 hQ (le_trans inf_le_left hD) hy₀ hy₁ hind
  -- `𝒜 ⊙ b(D')` lies in `V_D` and vanishes on `Z`
  set B := prodSpan alg D with hB
  have hAB : A ≤ B := map_bmap_le_prodSpan alg h1 D
  have hD'BC : prodSpan alg (D ⊓ ySub alg Z) ≤ B ⊓ coordZero Z :=
    le_inf (prodSpan_mono alg inf_le_left) (prodSpan_le_coordZero alg inf_le_right)
  -- the modular count `dim A + dim (B ∩ C) ≤ dim B + dim (A ∩ C)`
  have hmod := Submodule.finrank_sup_add_finrank_inf_eq A (B ⊓ coordZero Z)
  have hsup : finrank K (A ⊔ (B ⊓ coordZero Z) : Submodule K _) ≤ finrank K B :=
    Submodule.finrank_mono (sup_le hAB inf_le_left)
  have hinf : A ⊓ (B ⊓ coordZero Z) = A ⊓ coordZero Z := by
    rw [← inf_assoc, inf_eq_left.mpr hAB]
  rw [hinf] at hmod
  have := Submodule.finrank_mono hD'BC
  omega

/-- **(K5)** (prose §3.4): if the common kernel has dimension `s ≥ 2`, then
`s ≤ a·m − (2n − 3)`, S1 (10): `k = a·m − s ≥ 2d − 1`, because `𝒜 ⊙ b(D) ⊆ ℬ`. -/
theorem kernel_bound (h1 : SN1 alg) (h2 : SN2 alg) (hQ : QuadPolar alg)
    (hs : 2 ≤ finrank K (kerR alg)) : finrank K (kerR alg) + 2 * d ≤ a * m + 1 := by
  have h := multi_kernel_bound alg h1 h2 hQ le_rfl hs
  have hle := Submodule.finrank_mono (prodSpan_le_range_bmap alg h1 (le_refl (kerR alg)))
  have hr : finrank K (LinearMap.range (bmap alg)) = a * m := by
    rw [LinearMap.finrank_range_of_inj (bmap_injective alg), finrank_U]
  omega

end Bounds


/-! ## The coupling (11) -/

section Coupling

variable {K : Type u} [Field K] {d a m r : ℕ} (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)

theorem aform_single (t : Fin r) (j : Fin (d + 1)) :
    aform alg t (Pi.single j 1) = avecs alg t j := by
  rw [aform_apply, Finset.sum_eq_single j]
  · simp
  · intro i _ hi
    simp [hi]
  · simp

/-- **The coupling (11), before the quotients** (S1 §5.2): for a return map `E_η`,
`f_i(E_η e_j) = f_j(E_η e_i)`, because both are `A_{e_i} A_{e_j} B_η / u`. -/
theorem family_comm (h1 : SN1 alg) {y : Fin a → Fin m → K}
    {E : (Fin (d + 1) → K) →ₗ[K] (Fin a → Fin m → K)} (hE : IsFamily alg y E)
    (i j : Fin (d + 1)) :
    φ alg i (E (Pi.single j 1)) = φ alg j (E (Pi.single i 1)) := by
  funext t
  rw [φ_apply_apply, φ_apply_apply, isFamily_mu alg h1 hE, isFamily_mu alg h1 hE,
    aform_single, aform_single]
  ring

/-- **The coupling (11)** (S1 §5.2): with `G_j(η) = E_η e_j`, `F_i G_j = F_j G_i` for
`i, j = 1, …, d`. Since every `F_i` vanishes on `D_R`, this is the identity `f_i G_j = f_j G_i`
on `U' = U / D_R`. -/
theorem Fq_family_comm (h1 : SN1 alg) {y : Fin a → Fin m → K}
    {E : (Fin (d + 1) → K) →ₗ[K] (Fin a → Fin m → K)} (hE : IsFamily alg y E) (i j : Fin d) :
    Fq alg i (E (Pi.single j.succ 1)) = Fq alg j (E (Pi.single i.succ 1)) := by
  simp only [Fq, LinearMap.comp_apply]
  rw [family_comm alg h1 hE]

/-- `E_η e₀ = η` (S1 §5: `E_η x₀ = η`), up to the injectivity of `f_0`. -/
theorem family_zero (h1 : SN1 alg) {y : Fin a → Fin m → K}
    {E : (Fin (d + 1) → K) →ₗ[K] (Fin a → Fin m → K)} (hE : IsFamily alg y E) :
    E (Pi.single 0 1) = y := by
  apply bmap_injective alg
  funext t
  rw [bmap_apply, bmap_apply, isFamily_mu alg h1 hE, aform_single]
  have ha : avecs alg t 0 ≠ 0 := h1 t
  field_simp

end Coupling

/-! ## At the generic point of an arbitrary decomposition -/

section Generic

variable {K : Type u} [Field K] {d a m r : ℕ} (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)

/-- **The two-kernel barrier at the generic point** of a decomposition with nonzero left forms,
over every field `K` (S1 §5.2). -/
theorem gen_two_kernel_barrier (hα : ∀ t, alg.alpha t ≠ 0)
    {y' y'' : Fin a → Fin m → GField K d a} (hy : LinearIndependent (GField K d a) ![y', y''])
    {E' E'' : (Fin (d + 1) → GField K d a) →ₗ[GField K d a] (Fin a → Fin m → GField K d a)}
    (hE' : IsFamily (genAlg alg) y' E') (hE'' : IsFamily (genAlg alg) y'' E'') :
    finrank (GField K d a) (LinearMap.range E' ⊓ LinearMap.range E'' :
      Submodule (GField K d a) (Fin a → Fin m → GField K d a)) ≤ 1 :=
  two_kernel_barrier (genAlg alg) (genSN1 alg hα) (genSN2 alg) (quadPolar_genAlg alg) hy hE' hE''

/-- **(P_s) at the generic point** (S1 §5.2). -/
theorem gen_multi_kernel_bound (hα : ∀ t, alg.alpha t ≠ 0)
    {D : Submodule (GField K d a) (Fin a → Fin m → GField K d a)}
    (hD : D ≤ kerR (genAlg alg)) (hs : 2 ≤ finrank (GField K d a) D) :
    finrank (GField K d a) D + 2 * d ≤ finrank (GField K d a) (prodSpan (genAlg alg) D) + 1 :=
  multi_kernel_bound (genAlg alg) (genSN1 alg hα) (genSN2 alg) (quadPolar_genAlg alg) hD hs

/-- **S1 (10) at the generic point**: if `s = dim D_R ≥ 2`, then `s + 2d ≤ a·m + 1`, i.e.
`k = a·m − s ≥ 2d − 1`. -/
theorem gen_kernel_bound (hα : ∀ t, alg.alpha t ≠ 0)
    (hs : 2 ≤ finrank (GField K d a) (kerR (genAlg alg))) :
    finrank (GField K d a) (kerR (genAlg alg)) + 2 * d ≤ a * m + 1 :=
  kernel_bound (genAlg alg) (genSN1 alg hα) (genSN2 alg) (quadPolar_genAlg alg) hs

end Generic

end PlusOne
end YangBounds

/-! ## Axiom check (output appears in the build log)

Expected for each: `[propext, Classical.choice, Quot.sound]`. -/

#print axioms YangBounds.PlusOne.psi_nonsing
#print axioms YangBounds.PlusOne.exists_family
#print axioms YangBounds.PlusOne.family_injective
#print axioms YangBounds.PlusOne.two_kernel_barrier
#print axioms YangBounds.PlusOne.finrank_prodSpan_ge_of_pair
#print axioms YangBounds.PlusOne.multi_kernel_bound
#print axioms YangBounds.PlusOne.kernel_bound
#print axioms YangBounds.PlusOne.family_comm
#print axioms YangBounds.PlusOne.Fq_family_comm
#print axioms YangBounds.PlusOne.family_zero
#print axioms YangBounds.PlusOne.gen_two_kernel_barrier
#print axioms YangBounds.PlusOne.gen_multi_kernel_bound
#print axioms YangBounds.PlusOne.gen_kernel_bound
