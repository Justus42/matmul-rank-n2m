module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.T425Generic

@[expose] public section

/-!
# `⟨4,2,5⟩`, stage E3: genericity in line coordinates `(α, β)` of `ℙ(X*)`

Exploration package `erkundung/n2n/lean/paket-425/`, stage E3 (outside the project stages,
not checked, no status).

Source: `erkundung/n2n/opus-bestandsaufnahme-lean-425.md` §3 Schritt 2 („Eine Gerade sei gegeben
durch `(α, β) ∈ F⁸`, `P₂ = ker α ∩ ker β` …“); `erkundung/chatgpt-425-geschlossene-beweisfassung.md`
§7.1 A1–A3 (generic lines `ℙ(P₂^⊥)` of `ℙ(X*)`).

## Setting

A pair `z = (α, β)` of linear forms on `X = K⁴` (as coefficient vectors, `α(x) = α ⬝ᵥ x`)
gives the plane `P₂ = ker α ∩ ker β` (`plane α β`) and the line `ℙ(⟨α, β⟩) = ℙ(P₂^⊥)` of
`ℙ(X*)`. The pairs are the points of `K^{2×4}` (`pt z 0 = α`, `pt z 1 = β`, as in
`T425Generic.lean`).

The Bestandsaufnahme writes the conditions with polynomial spanning vectors of `P₂`
(contractions of `α ∧ β`), a `29`-minor and Plücker coordinates. Here they come from the
semicontinuity lemma `exists_poly_finrank_ker_le` applied to two families that are linear in
`(α, β)`, so no spanning vectors and no minors are needed:

* `dualMap z : (μ, c₁, c₂) ↦ ([μ ⊙ a(e_i)] + α_i c₁ + β_i c₂)_i ∈ (F^r/𝓑)⁴`; for independent
  `α, β` its kernel has the dimension of `𝔐(P₂)` (`finrank_ker_dualMap`), for dependent ones
  it is large (`three_le_finrank_ker_dualMap`);
* `admMap z t : (c₀, c₁, c₂) ↦ c₀ α + c₁ β + c₂ a_t`; it is injective iff `α, β, a_t` are
  independent, and then `a_t` does not vanish on `P₂` (`exists_mem_plane_aform_ne_zero`).

## Main results

* `exists_poly_good_dual` (**R3 in line coordinates**): at length 31 with (SN1), (SN2) and
  `s = 0` there is a polynomial function `G` on `K^{2×4}`, not vanishing everywhere, such that
  for every `(α, β)` with `G ≠ 0`: `α, β` are independent, `dim P₂ = 2`, no `a_t` vanishes on
  `P₂`, and `dim 𝔐(P₂) ≤ 2`.
* `a1_of_poly_dual`: over an infinite field, for these `(α, β)` the plane `P₂` contains an
  admissible point, `dim 𝔐(P₂) = 2`, and the product span of `𝔐(P₂)` modulo `𝓑` is a line
  (the A1 structure of the prose on the line `ℙ(P₂^⊥)`).

No `sorry`, no own axiom, no `native_decide`.
-/

namespace YangBounds
namespace T425

open Module YangN4Haupt Rect Square N4 N425 Matrix
open YangN3Teil2 (IsPolyFun IsNonzeroPolyFun)

universe u

/-! ## Planes `ker α ∩ ker β` -/

section Plane

variable {K : Type u} [Field K]

/-- The linear form `x ↦ α ⬝ᵥ x`. -/
def dualL (α : Fin 4 → K) : (Fin 4 → K) →ₗ[K] K where
  toFun x := α ⬝ᵥ x
  map_add' x y := dotProduct_add α x y
  map_smul' c x := dotProduct_smul c α x

theorem dualL_apply (α x : Fin 4 → K) : dualL α x = α ⬝ᵥ x := rfl

/-- `P₂ = ker α ∩ ker β`. -/
def plane (α β : Fin 4 → K) : Submodule K (Fin 4 → K) :=
  LinearMap.ker (dualL α) ⊓ LinearMap.ker (dualL β)

theorem mem_plane {α β x : Fin 4 → K} : x ∈ plane α β ↔ α ⬝ᵥ x = 0 ∧ β ⬝ᵥ x = 0 :=
  Iff.rfl

/-- `x ↦ (α ⬝ᵥ x, β ⬝ᵥ x)`. -/
def pairL (α β : Fin 4 → K) : (Fin 4 → K) →ₗ[K] (Fin 2 → K) :=
  LinearMap.pi ![dualL α, dualL β]

theorem pairL_apply_zero (α β x : Fin 4 → K) : pairL α β x 0 = α ⬝ᵥ x := rfl

theorem pairL_apply_one (α β x : Fin 4 → K) : pairL α β x 1 = β ⬝ᵥ x := rfl

theorem ker_pairL (α β : Fin 4 → K) : LinearMap.ker (pairL α β) = plane α β := by
  ext x
  rw [LinearMap.mem_ker, mem_plane]
  constructor
  · intro h
    exact ⟨by rw [← pairL_apply_zero, h]; rfl, by rw [← pairL_apply_one, h]; rfl⟩
  · rintro ⟨h0, h1⟩
    funext k
    fin_cases k
    · exact h0
    · exact h1

/-- For independent `α, β`, `x ↦ (α(x), β(x))` is surjective. -/
theorem pairL_surjective {α β : Fin 4 → K} (hind : LinearIndependent K ![α, β]) :
    Function.Surjective (pairL α β) := by
  rw [← LinearMap.range_eq_top]
  by_contra hne
  obtain ⟨f, hf, hfr⟩ := Submodule.exists_dual_map_eq_bot_of_lt_top
    (lt_top_iff_ne_top.mpr hne) inferInstance
  set s := f (Pi.single 0 1)
  set t := f (Pi.single 1 1)
  have hfv : ∀ v : Fin 2 → K, f v = v 0 * s + v 1 * t := by
    intro v
    have := f.pi_apply_eq_sum_univ v
    rw [this, Fin.sum_univ_two]
    simp only [smul_eq_mul, s, t]
    congr 1 <;> congr 1 <;> congr 1 <;> funext j <;> fin_cases j <;> rfl
  have hzero : ∀ x, s * (α ⬝ᵥ x) + t * (β ⬝ᵥ x) = 0 := by
    intro x
    have : f (pairL α β x) ∈ (LinearMap.range (pairL α β)).map f := ⟨_, ⟨x, rfl⟩, rfl⟩
    rw [hfr, Submodule.mem_bot, hfv, pairL_apply_zero, pairL_apply_one] at this
    rw [← this]
    ring
  have hst : s • α + t • β = 0 := by
    funext i
    have := hzero (Pi.single i 1)
    simp only [dotProduct_single, mul_one] at this
    simpa using this
  obtain ⟨hs, ht⟩ := LinearIndependent.pair_iff.mp hind s t hst
  apply hf
  refine LinearMap.ext fun v => ?_
  rw [hfv, hs, ht]
  simp

/-- Points `x₀′, x₁′` with `(α, β)(x₀′) = (1, 0)` and `(α, β)(x₁′) = (0, 1)`. -/
theorem exists_dual_pair {α β : Fin 4 → K} (hind : LinearIndependent K ![α, β]) :
    ∃ x₀ x₁ : Fin 4 → K, α ⬝ᵥ x₀ = 1 ∧ β ⬝ᵥ x₀ = 0 ∧ α ⬝ᵥ x₁ = 0 ∧ β ⬝ᵥ x₁ = 1 := by
  obtain ⟨x₀, h₀⟩ := pairL_surjective hind (Pi.single 0 1)
  obtain ⟨x₁, h₁⟩ := pairL_surjective hind (Pi.single 1 1)
  refine ⟨x₀, x₁, ?_, ?_, ?_, ?_⟩
  · rw [← pairL_apply_zero, h₀]; rfl
  · rw [← pairL_apply_one, h₀]; rfl
  · rw [← pairL_apply_zero, h₁]; rfl
  · rw [← pairL_apply_one, h₁]; rfl

/-- The projection `x ↦ x − α(x) x₀′ − β(x) x₁′` lands in `P₂`. -/
theorem proj_mem_plane {α β x₀ x₁ : Fin 4 → K} (h₀ : α ⬝ᵥ x₀ = 1) (h₀' : β ⬝ᵥ x₀ = 0)
    (h₁ : α ⬝ᵥ x₁ = 0) (h₁' : β ⬝ᵥ x₁ = 1) (x : Fin 4 → K) :
    x - (α ⬝ᵥ x) • x₀ - (β ⬝ᵥ x) • x₁ ∈ plane α β := by
  rw [mem_plane]
  simp only [dotProduct_sub, dotProduct_smul, smul_eq_mul, h₀, h₀', h₁, h₁']
  constructor <;> ring

/-- **`dim P₂ = 2`** for independent `α, β`. -/
theorem finrank_plane {α β : Fin 4 → K} (hind : LinearIndependent K ![α, β]) :
    finrank K (plane α β) = 2 := by
  have h := LinearMap.finrank_range_add_finrank_ker (pairL α β)
  rw [LinearMap.range_eq_top.mpr (pairL_surjective hind), finrank_top, ker_pairL] at h
  simp only [Module.finrank_fin_fun] at h
  omega

end Plane

/-! ## The two families -/

section Families

variable {K : Type u} [Field K] {r : ℕ} (alg : BilinearAlgorithm K 4 2 5 r)

/-- `F^r / 𝓑`. -/
abbrev Qb := (Fin r → K) ⧸ Bsp alg

/-- `(μ, c₁, c₂) ↦ ([μ ⊙ a(e_i)] + α_i c₁ + β_i c₂)_i`. -/
def dualMap (z : Fin 2 × Fin 4 → K) : ((Fin r → K) × Qb alg × Qb alg) →ₗ[K] (Fin 4 → Qb alg) where
  toFun v i := (Bsp alg).mkQ (v.1 * aLin alg (Pi.single i 1)) + pt z 0 i • v.2.1 + pt z 1 i • v.2.2
  map_add' v w := by
    funext i
    simp only [Prod.fst_add, Prod.snd_add, add_mul, map_add, smul_add, Pi.add_apply]
    abel
  map_smul' c v := by
    funext i
    simp only [Prod.smul_fst, Prod.smul_snd, smul_mul_assoc, map_smul, smul_add, Pi.smul_apply,
      RingHom.id_apply]
    rw [smul_comm (pt z 0 i) c, smul_comm (pt z 1 i) c]

theorem dualMap_apply (z : Fin 2 × Fin 4 → K) (v : (Fin r → K) × Qb alg × Qb alg) (i : Fin 4) :
    dualMap alg z v i =
      (Bsp alg).mkQ (v.1 * aLin alg (Pi.single i 1)) + pt z 0 i • v.2.1 + pt z 1 i • v.2.2 := rfl

/-- `∑_i x_i (dualMap z v)_i = [μ ⊙ a(x)] + α(x) c₁ + β(x) c₂`. -/
theorem sum_smul_dualMap (z : Fin 2 × Fin 4 → K) (v : (Fin r → K) × Qb alg × Qb alg)
    (x : Fin 4 → K) :
    ∑ i, x i • dualMap alg z v i =
      (Bsp alg).mkQ (v.1 * aLin alg x) + (pt z 0 ⬝ᵥ x) • v.2.1 + (pt z 1 ⬝ᵥ x) • v.2.2 := by
  have hx : aLin alg x = ∑ i, x i • aLin alg (Pi.single i 1) := by
    conv_lhs => rw [pi_eq_sum_univ x]
    simp only [map_sum, map_smul]
    rfl
  simp only [dualMap_apply, smul_add, Finset.sum_add_distrib, smul_smul, hx, Finset.mul_sum,
    mul_smul_comm, map_sum, map_smul, dotProduct, Finset.sum_smul]
  congr 1
  · congr 1
    exact Finset.sum_congr rfl fun i _ => by rw [mul_comm]
  · exact Finset.sum_congr rfl fun i _ => by rw [mul_comm]

/-- The kernel of `dualMap` maps into `𝔐(P₂)`. -/
theorem fst_mem_transp_of_mem_ker {z : Fin 2 × Fin 4 → K} {v : (Fin r → K) × Qb alg × Qb alg}
    (hv : v ∈ LinearMap.ker (dualMap alg z)) : v.1 ∈ transp alg (plane (pt z 0) (pt z 1)) := by
  intro x hx
  have h := sum_smul_dualMap alg z v x
  rw [LinearMap.mem_ker.mp hv] at h
  rw [(mem_plane.mp hx).1, (mem_plane.mp hx).2] at h
  simp only [Pi.zero_apply, smul_zero, Finset.sum_const_zero, zero_smul, add_zero] at h
  exact (Submodule.Quotient.mk_eq_zero _).mp h.symm

/-- **The kernel of `dualMap` is `𝔐(P₂)`** for independent `α, β`. -/
theorem finrank_ker_dualMap {z : Fin 2 × Fin 4 → K} (hind : LinearIndependent K ![pt z 0, pt z 1]) :
    finrank K (LinearMap.ker (dualMap alg z)) =
      finrank K (transp alg (plane (pt z 0) (pt z 1))) := by
  obtain ⟨x₀, x₁, h₀, h₀', h₁, h₁'⟩ := exists_dual_pair hind
  let g : LinearMap.ker (dualMap alg z) →ₗ[K] (Fin r → K) :=
    LinearMap.fst K _ _ ∘ₗ (LinearMap.ker (dualMap alg z)).subtype
  have hg : Function.Injective g := by
    rw [← LinearMap.ker_eq_bot, eq_bot_iff]
    rintro ⟨v, hv⟩ hv0
    have hv1 : v.1 = 0 := hv0
    rw [Submodule.mem_bot]
    have h0 := sum_smul_dualMap alg z v x₀
    have h1 := sum_smul_dualMap alg z v x₁
    rw [LinearMap.mem_ker.mp hv] at h0 h1
    simp only [Pi.zero_apply, smul_zero, Finset.sum_const_zero, hv1, zero_mul, map_zero,
      zero_add, h₀, h₀', h₁, h₁', one_smul, zero_smul, add_zero] at h0 h1
    exact Subtype.ext (Prod.ext hv1 (Prod.ext h0.symm h1.symm))
  have hrange : LinearMap.range g = transp alg (plane (pt z 0) (pt z 1)) := by
    refine le_antisymm ?_ ?_
    · rintro _ ⟨⟨v, hv⟩, rfl⟩
      exact fst_mem_transp_of_mem_ker alg hv
    · intro μ hμ
      refine ⟨⟨(μ, -(Bsp alg).mkQ (μ * aLin alg x₀), -(Bsp alg).mkQ (μ * aLin alg x₁)), ?_⟩, rfl⟩
      rw [LinearMap.mem_ker]
      funext i
      have hp := hμ _ (proj_mem_plane h₀ h₀' h₁ h₁' (Pi.single i 1))
      rw [dualMap_apply, Pi.zero_apply]
      have hdot : ∀ γ : Fin 4 → K, γ ⬝ᵥ Pi.single i 1 = γ i := fun γ => by
        simp [dotProduct_single]
      rw [hdot, hdot] at hp
      rw [← (Submodule.Quotient.mk_eq_zero _).mpr hp]
      simp only [map_sub, map_smul, mul_sub, mul_smul_comm, Submodule.mkQ_apply,
        Submodule.Quotient.mk_sub, Submodule.Quotient.mk_smul, smul_neg]
      show (Submodule.Quotient.mk _ : Qb alg) + -_ + -_ = _
      abel
  rw [← hrange, LinearMap.finrank_range_of_inj hg]

/-- **For dependent `α, β` the kernel of `dualMap` is large** (at length 31, `m = 5`). -/
theorem three_le_finrank_ker_dualMap (hr : r = 31) {z : Fin 2 × Fin 4 → K}
    (hdep : ¬LinearIndependent K ![pt z 0, pt z 1]) :
    3 ≤ finrank K (LinearMap.ker (dualMap alg z)) := by
  subst hr
  rw [LinearIndependent.pair_iff] at hdep
  push Not at hdep
  obtain ⟨s, t, hst, hne⟩ := hdep
  have hst' : ∀ i, s * pt z 0 i + t * pt z 1 i = 0 := fun i => by
    have := congrFun hst i
    simpa using this
  let f : Qb alg →ₗ[K] ((Fin 31 → K) × Qb alg × Qb alg) :=
    LinearMap.prod 0 (LinearMap.prod (s • LinearMap.id) (t • LinearMap.id))
  have hf : Function.Injective f := by
    rw [← LinearMap.ker_eq_bot, eq_bot_iff]
    intro q hq
    rw [LinearMap.mem_ker] at hq
    have h1 : s • q = 0 := congrArg (fun v => v.2.1) hq
    have h2 : t • q = 0 := congrArg (fun v => v.2.2) hq
    rw [Submodule.mem_bot]
    by_cases hs : s = 0
    · exact (smul_eq_zero.mp h2).resolve_left (hne hs)
    · exact (smul_eq_zero.mp h1).resolve_left hs
  have hle : LinearMap.range f ≤ LinearMap.ker (dualMap alg z) := by
    rintro _ ⟨q, rfl⟩
    rw [LinearMap.mem_ker]
    funext i
    have hfq : f q = (0, s • q, t • q) := rfl
    rw [hfq, dualMap_apply]
    simp only [zero_mul, map_zero, zero_add, smul_smul, ← add_smul, Pi.zero_apply]
    rw [mul_comm (pt z 0 i), mul_comm (pt z 1 i), hst' i, zero_smul]
  have hQ : finrank K (Qb alg) = 26 := by
    have h := Submodule.finrank_quotient_add_finrank (Bsp alg)
    have hB : finrank K (Bsp alg) = 5 := by
      rw [Bsp, LinearMap.finrank_range_of_inj (bmap_injective alg), Module.finrank_fin_fun]
    rw [hB, Module.finrank_fin_fun] at h
    show finrank K ((Fin 31 → K) ⧸ Bsp alg) = 26
    omega
  have h1 := Submodule.finrank_mono hle
  rw [LinearMap.finrank_range_of_inj hf, hQ] at h1
  omega

/-- The vector `(α_t(e_{i,0}))_i` of `a_t`. -/
def avecT (t : Fin r) : Fin 4 → K := fun i => avecsR alg t i

theorem avecT_dotProduct (t : Fin r) (x : Fin 4 → K) : avecT alg t ⬝ᵥ x = aform alg t x := by
  rw [aform_apply, dotProduct]
  exact Finset.sum_congr rfl fun i _ => mul_comm _ _

/-- `(c₀, c₁, c₂) ↦ c₀ α + c₁ β + c₂ a_t`. -/
def admMap (z : Fin 2 × Fin 4 → K) (t : Fin r) : (Fin 3 → K) →ₗ[K] (Fin 4 → K) where
  toFun c := c 0 • pt z 0 + c 1 • pt z 1 + c 2 • avecT alg t
  map_add' c c' := by
    simp only [Pi.add_apply, add_smul]
    abel
  map_smul' a c := by
    simp only [Pi.smul_apply, smul_eq_mul, mul_smul, smul_add, RingHom.id_apply]

theorem admMap_apply (z : Fin 2 × Fin 4 → K) (t : Fin r) (c : Fin 3 → K) :
    admMap alg z t c = c 0 • pt z 0 + c 1 • pt z 1 + c 2 • avecT alg t := rfl

/-- If `α, β, a_t` are independent (`admMap` injective), then `a_t` does not vanish on `P₂`. -/
theorem exists_mem_plane_aform_ne_zero {z : Fin 2 × Fin 4 → K} {t : Fin r}
    (hinj : LinearMap.ker (admMap alg z t) = ⊥) :
    LinearIndependent K ![pt z 0, pt z 1] ∧ ∃ x ∈ plane (pt z 0) (pt z 1), aform alg t x ≠ 0 := by
  have hker : ∀ c, admMap alg z t c = 0 → c = 0 := fun c hc => by
    have : c ∈ LinearMap.ker (admMap alg z t) := hc
    rw [hinj] at this
    exact this
  have hind : LinearIndependent K ![pt z 0, pt z 1] := by
    rw [LinearIndependent.pair_iff]
    intro a b hab
    have := hker ![a, b, 0] (by simp [admMap_apply, hab])
    exact ⟨congrFun this 0, congrFun this 1⟩
  refine ⟨hind, ?_⟩
  by_contra hall
  push Not at hall
  obtain ⟨x₀, x₁, h₀, h₀', h₁, h₁'⟩ := exists_dual_pair hind
  -- `a_t = a_t(x₀′) α + a_t(x₁′) β`
  have hvec : avecT alg t = aform alg t x₀ • pt z 0 + aform alg t x₁ • pt z 1 := by
    funext i
    have hp := hall _ (proj_mem_plane h₀ h₀' h₁ h₁' (Pi.single i 1))
    have hdot : ∀ γ : Fin 4 → K, γ ⬝ᵥ Pi.single i 1 = γ i := fun γ => by
      simp [dotProduct_single]
    rw [hdot, hdot, map_sub, map_sub, map_smul, map_smul, smul_eq_mul, smul_eq_mul,
      ← avecT_dotProduct, hdot] at hp
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
    linear_combination hp
  have := hker ![aform alg t x₀, aform alg t x₁, -1] (by
    rw [admMap_apply, hvec]
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.head_cons, Matrix.tail_cons, neg_smul, one_smul]
    abel)
  have h2 := congrFun this 2
  simp at h2

end Families

/-! ## Polynomial genericity in line coordinates -/

section R3Dual

variable {K : Type u} [Field K]

theorem IsPolyFun.finset_prod {σ ι : Type*} (s : Finset ι) {f : ι → (σ → K) → K}
    (h : ∀ i ∈ s, IsPolyFun (f i)) : IsPolyFun (fun x => ∏ i ∈ s, f i x) := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa using IsPolyFun.const (σ := σ) (1 : K)
  | @insert a s ha ih =>
    simp only [Finset.prod_insert ha]
    exact (h _ (Finset.mem_insert_self _ _)).mul (ih fun i hi => h i (Finset.mem_insert_of_mem hi))

/-- An affine family: `T z v = T₀ v + ∑ coefficients linear in z` gives polynomial entries.
Stated as: if `z ↦ T z v - T 0 v` is additive and homogeneous, the entries are polynomial. -/
theorem isPolyFun_of_affine {σ : Type*} [Fintype σ] [DecidableEq σ] {W : Type*}
    [AddCommGroup W] [Module K W] (g : (σ → K) → W)
    (hadd : ∀ z z', g (z + z') - g 0 = (g z - g 0) + (g z' - g 0))
    (hsmul : ∀ (c : K) z, g (c • z) - g 0 = c • (g z - g 0)) (f : Module.Dual K W) :
    IsPolyFun (fun z => f (g z)) := by
  have h := IsPolyFun.of_linear (fun z => f (g z - g 0))
    (fun z z' => by rw [hadd, map_add]) (fun c z => by rw [hsmul, map_smul, smul_eq_mul])
  obtain ⟨P, hP⟩ := h
  refine ⟨P + MvPolynomial.C (f (g 0)), fun z => ?_⟩
  rw [map_add, MvPolynomial.eval_C, hP]
  show f (g z - g 0) + f (g 0) = f (g z)
  rw [map_sub, sub_add_cancel]

variable {r : ℕ} (alg : BilinearAlgorithm K 4 2 5 r)

theorem isPolyFun_dualMap (v : (Fin r → K) × Qb alg × Qb alg)
    (f : Module.Dual K (Fin 4 → Qb alg)) : IsPolyFun (fun z => f (dualMap alg z v)) := by
  classical
  refine isPolyFun_of_affine (fun z => dualMap alg z v) (fun z z' => ?_) (fun c z => ?_) f
  · funext i
    simp only [Pi.sub_apply, Pi.add_apply, dualMap_apply]
    have e0 : pt (z + z') 0 i = pt z 0 i + pt z' 0 i := rfl
    have e1 : pt (z + z') 1 i = pt z 1 i + pt z' 1 i := rfl
    have f0 : pt (0 : Fin 2 × Fin 4 → K) 0 i = 0 := rfl
    have f1 : pt (0 : Fin 2 × Fin 4 → K) 1 i = 0 := rfl
    rw [e0, e1, f0, f1, add_smul, add_smul]
    simp only [zero_smul, add_zero]
    abel
  · funext i
    simp only [Pi.sub_apply, Pi.smul_apply, dualMap_apply]
    have e0 : pt (c • z) 0 i = c * pt z 0 i := rfl
    have e1 : pt (c • z) 1 i = c * pt z 1 i := rfl
    have f0 : pt (0 : Fin 2 × Fin 4 → K) 0 i = 0 := rfl
    have f1 : pt (0 : Fin 2 × Fin 4 → K) 1 i = 0 := rfl
    rw [e0, e1, f0, f1, mul_smul, mul_smul]
    simp only [zero_smul, add_zero]
    rw [smul_sub, smul_add, smul_add]
    abel

theorem isPolyFun_admMap (t : Fin r) (c : Fin 3 → K) (f : Module.Dual K (Fin 4 → K)) :
    IsPolyFun (fun z => f (admMap alg z t c)) := by
  classical
  refine isPolyFun_of_affine (fun z => admMap alg z t c) (fun z z' => ?_) (fun a z => ?_) f
  · funext i
    simp only [Pi.sub_apply, Pi.add_apply, admMap_apply, Pi.smul_apply, smul_eq_mul]
    have e0 : pt (z + z') 0 i = pt z 0 i + pt z' 0 i := rfl
    have e1 : pt (z + z') 1 i = pt z 1 i + pt z' 1 i := rfl
    have f0 : pt (0 : Fin 2 × Fin 4 → K) 0 i = 0 := rfl
    have f1 : pt (0 : Fin 2 × Fin 4 → K) 1 i = 0 := rfl
    rw [e0, e1, f0, f1]
    ring
  · funext i
    simp only [Pi.sub_apply, Pi.smul_apply, admMap_apply, Pi.add_apply, smul_eq_mul]
    have e0 : pt (a • z) 0 i = a * pt z 0 i := rfl
    have e1 : pt (a • z) 1 i = a * pt z 1 i := rfl
    have f0 : pt (0 : Fin 2 × Fin 4 → K) 0 i = 0 := rfl
    have f1 : pt (0 : Fin 2 × Fin 4 → K) 1 i = 0 := rfl
    rw [e0, e1, f0, f1]
    ring

variable (h1 : SN1 alg) (h2 : SN2 alg)

include h1 h2

/-- **The witness**: a pair `(α*, β*)` with `ker α* ∩ ker β* = ⟨e₀, w₀⟩` for a direction `w₀`
of maximal star rank, from the dual basis of the completion `(e₀, w₀, w₁, w₂)`. -/
theorem exists_witness_dual (hr : r = 31) (hs : finrank K (commonKer alg) = 0) :
    ∃ z₀ : Fin 2 × Fin 4 → K, LinearIndependent K ![pt z₀ 0, pt z₀ 1] ∧
      (Pi.single 0 1 : Fin 4 → K) ∈ plane (pt z₀ 0) (pt z₀ 1) ∧
      finrank K (transp alg (plane (pt z₀ 0) (pt z₀ 1))) = 2 := by
  subst hr
  classical
  obtain ⟨w, hw, hmax⟩ := exists_maxRank_completion alg
  obtain ⟨e3, -⟩ := satzA425_profile alg h1 h2 hw hmax hs
  rw [finrank_range_fX_eq] at e3
  set v : Fin 4 → Fin 4 → K := Fin.cons (Pi.single 0 1) w with hv
  let b := basisOfLinearIndependentOfCardEqFinrank hw (by simp)
  have hb : ∀ k, b k = v k := fun k => by simp [b, hv]
  let cv : Fin 4 → Fin 4 → K := fun k i => b.coord k (Pi.single i 1)
  have hcv : ∀ k x, cv k ⬝ᵥ x = b.coord k x := by
    intro k x
    have hx : x = ∑ i, x i • (Pi.single i 1 : Fin 4 → K) := by
      funext j
      simp [Finset.sum_apply, Pi.single_apply]
    conv_rhs => rw [hx]
    simp only [map_sum, map_smul, smul_eq_mul, dotProduct, cv]
    exact Finset.sum_congr rfl fun i _ => mul_comm _ _
  refine ⟨ofPair (cv 2) (cv 3), ?_, ?_, ?_⟩
  · rw [pt_ofPair_zero, pt_ofPair_one, LinearIndependent.pair_iff]
    intro s t hst
    have h2 := congrArg (· ⬝ᵥ b 2) hst
    have h3 := congrArg (· ⬝ᵥ b 3) hst
    simp only [add_dotProduct, smul_dotProduct, hcv, Basis.coord_apply, Basis.repr_self,
      zero_dotProduct, smul_eq_mul] at h2 h3
    simp at h2 h3
    exact ⟨h2, h3⟩
  · rw [pt_ofPair_zero, pt_ofPair_one, mem_plane, hcv, hcv]
    have : (Pi.single 0 1 : Fin 4 → K) = b 0 := by rw [hb]; rfl
    rw [this]
    simp [Basis.coord_apply, Basis.repr_self]
  · rw [pt_ofPair_zero, pt_ofPair_one]
    have hpl : plane (cv 2) (cv 3) = Submodule.span K {(Pi.single 0 1 : Fin 4 → K), w 0} := by
      have hb0 : b 0 = Pi.single 0 1 := by rw [hb]; rfl
      have hb1 : b 1 = w 0 := by rw [hb]; rfl
      ext x
      rw [mem_plane, hcv, hcv, Submodule.mem_span_pair]
      constructor
      · rintro ⟨h2, h3⟩
        refine ⟨b.coord 0 x, b.coord 1 x, ?_⟩
        conv_rhs => rw [← b.sum_repr x]
        rw [Fin.sum_univ_four]
        simp only [Basis.coord_apply] at h2 h3
        rw [h2, h3, zero_smul, zero_smul, add_zero, add_zero, hb0, hb1]
        rfl
      · rintro ⟨c₀, c₁, rfl⟩
        rw [← hb0, ← hb1]
        simp [Basis.coord_apply, Basis.repr_self]
    rw [hpl]
    have := finrank_transp_pair alg h1 (w 0)
    omega

/-- **R3 in line coordinates** (Bestandsaufnahme §3 Schritt 2): at length 31 with (SN1), (SN2)
and `s = 0` there is a polynomial function `G` on the pairs `(α, β)`, not vanishing
everywhere, such that for every `(α, β)` with `G ≠ 0`: `α, β` are independent,
`P₂ = ker α ∩ ker β` has dimension 2, no `a_t` vanishes on `P₂`, and `dim 𝔐(P₂) ≤ 2`. -/
theorem exists_poly_good_dual (hr : r = 31) (hs : finrank K (commonKer alg) = 0) :
    ∃ G : (Fin 2 × Fin 4 → K) → K, IsNonzeroPolyFun G ∧ ∀ z, G z ≠ 0 →
      LinearIndependent K ![pt z 0, pt z 1] ∧ finrank K (plane (pt z 0) (pt z 1)) = 2 ∧
        (∀ t, ∃ x ∈ plane (pt z 0) (pt z 1), aform alg t x ≠ 0) ∧
        finrank K (transp alg (plane (pt z 0) (pt z 1))) ≤ 2 := by
  classical
  obtain ⟨z₀, hind₀, he₀, hdim₀⟩ := exists_witness_dual alg h1 h2 hr hs
  subst hr
  obtain ⟨G₁, hG₁, hG₁z, hG₁le⟩ :=
    exists_poly_finrank_ker_le (dualMap alg) (isPolyFun_dualMap alg) z₀
  rw [finrank_ker_dualMap alg hind₀, hdim₀] at hG₁le
  have hadm : ∀ t : Fin 31, ∃ Gt : (Fin 2 × Fin 4 → K) → K, IsPolyFun Gt ∧ Gt z₀ ≠ 0 ∧
      ∀ z, Gt z ≠ 0 → LinearMap.ker (admMap alg z t) = ⊥ := by
    intro t
    obtain ⟨Gt, hGt, hGtz, hGtle⟩ :=
      exists_poly_finrank_ker_le (fun z => admMap alg z t) (isPolyFun_admMap alg t) z₀
    have hker₀ : LinearMap.ker (admMap alg z₀ t) = ⊥ := by
      rw [eq_bot_iff]
      intro c hc
      rw [LinearMap.mem_ker, admMap_apply] at hc
      rw [Submodule.mem_bot]
      have hd := congrArg (· ⬝ᵥ (Pi.single 0 1 : Fin 4 → K)) hc
      simp only [add_dotProduct, smul_dotProduct, (mem_plane.mp he₀).1, (mem_plane.mp he₀).2,
        avecT_dotProduct, smul_eq_mul, mul_zero, zero_add, zero_dotProduct] at hd
      have hc2 : c 2 = 0 := (mul_eq_zero.mp hd).resolve_right ((sn1_iff alg).mp h1 t)
      rw [hc2, zero_smul, add_zero] at hc
      obtain ⟨hc0, hc1⟩ := LinearIndependent.pair_iff.mp hind₀ (c 0) (c 1) hc
      funext k
      fin_cases k
      · exact hc0
      · exact hc1
      · exact hc2
    refine ⟨Gt, hGt, hGtz, fun z hz => ?_⟩
    have := hGtle z hz
    rw [hker₀, finrank_bot] at this
    exact Submodule.finrank_eq_zero.mp (Nat.le_zero.mp this)
  choose Gt hGt hGtz hGtk using hadm
  refine ⟨fun z => G₁ z * ∏ t, Gt t z, ⟨hG₁.mul (IsPolyFun.finset_prod _ fun t _ => hGt t),
    z₀, mul_ne_zero hG₁z (Finset.prod_ne_zero_iff.mpr fun t _ => hGtz t)⟩, ?_⟩
  intro z hz
  have hz₁ : G₁ z ≠ 0 := left_ne_zero_of_mul hz
  have hz₂ : ∀ t, Gt t z ≠ 0 := fun t ht =>
    right_ne_zero_of_mul hz (Finset.prod_eq_zero (Finset.mem_univ t) ht)
  have hind : LinearIndependent K ![pt z 0, pt z 1] :=
    (exists_mem_plane_aform_ne_zero alg (hGtk 0 z (hz₂ 0))).1
  refine ⟨hind, finrank_plane hind, fun t => (exists_mem_plane_aform_ne_zero alg
    (hGtk t z (hz₂ t))).2, ?_⟩
  rw [← finrank_ker_dualMap alg hind]
  exact hG₁le z hz₁

omit h1 h2 in
/-- **An admissible point on `P₂`**: over an infinite field, if no `a_t` vanishes on
`P₂ = ker α ∩ ker β` (independent `α, β`), then `P₂` contains a point with `a(x₀)` without zero
coordinate. -/
theorem exists_admissible_mem_plane [Infinite K] {α β : Fin 4 → K}
    (hind : LinearIndependent K ![α, β]) (ha : ∀ t, ∃ x ∈ plane α β, aform alg t x ≠ 0) :
    ∃ x₀ ∈ plane α β, ∀ t, aform alg t x₀ ≠ 0 := by
  classical
  obtain ⟨y₀, y₁, h₀, h₀', h₁, h₁'⟩ := exists_dual_pair hind
  let p : (Fin 4 → K) →ₗ[K] (Fin 4 → K) :=
    LinearMap.id - (LinearMap.smulRight (dualL α) y₀) - (LinearMap.smulRight (dualL β) y₁)
  have hp : ∀ x, p x = x - (α ⬝ᵥ x) • y₀ - (β ⬝ᵥ x) • y₁ := fun x => rfl
  have hpP : ∀ x, p x ∈ plane α β := fun x => by
    rw [hp]
    exact proj_mem_plane h₀ h₀' h₁ h₁' x
  have hpid : ∀ x ∈ plane α β, p x = x := fun x hx => by
    rw [hp, (mem_plane.mp hx).1, (mem_plane.mp hx).2, zero_smul, zero_smul, sub_zero, sub_zero]
  have hnz : ∀ t ∈ (Finset.univ : Finset (Fin r)),
      IsNonzeroPolyFun (fun x : Fin 4 → K => aform alg t (p x)) := by
    intro t _
    obtain ⟨x, hx, hax⟩ := ha t
    refine ⟨isPolyFun_dual ((aform alg t) ∘ₗ p), x, ?_⟩
    show aform alg t (p x) ≠ 0
    rw [hpid x hx]
    exact hax
  obtain ⟨-, x, hx⟩ := IsNonzeroPolyFun.prod Finset.univ hnz
  refine ⟨p x, hpP x, fun t ht => hx (Finset.prod_eq_zero (Finset.mem_univ t) ht)⟩

/-- **The A1 structure on generic lines of `ℙ(X*)`**: over an infinite field, with `G` from
`exists_poly_good_dual`, for every `(α, β)` with `G ≠ 0` the plane `P₂ = ker α ∩ ker β` has
dimension 2, contains an admissible point, `dim 𝔐(P₂) = 2`, and the product span of `𝔐(P₂)`
modulo `𝓑` is a line. -/
theorem a1_of_poly_dual [Infinite K] (hr : r = 31) (hs : finrank K (commonKer alg) = 0) :
    ∃ G : (Fin 2 × Fin 4 → K) → K, IsNonzeroPolyFun G ∧ ∀ z, G z ≠ 0 →
      LinearIndependent K ![pt z 0, pt z 1] ∧ finrank K (plane (pt z 0) (pt z 1)) = 2 ∧
        (∃ x₀ ∈ plane (pt z 0) (pt z 1), ∀ t, aform alg t x₀ ≠ 0) ∧
        finrank K (transp alg (plane (pt z 0) (pt z 1))) = 2 ∧
        finrank K ((prodSpan alg (plane (pt z 0) (pt z 1))).map (Bsp alg).mkQ) = 1 := by
  obtain ⟨G, hG, hgood⟩ := exists_poly_good_dual alg h1 h2 hr hs
  refine ⟨G, hG, fun z hz => ?_⟩
  obtain ⟨hind, hP, ha, hle⟩ := hgood z hz
  obtain ⟨x₀, hx₀P, hx₀⟩ := exists_admissible_mem_plane alg hind ha
  subst hr
  have hA := a1_plane alg h1 h2 hs _ hP x₀ hx₀P hx₀
  have h2d : finrank K (transp alg (plane (pt z 0) (pt z 1))) = 2 := le_antisymm hle hA.1
  exact ⟨hind, hP, ⟨x₀, hx₀P, hx₀⟩, h2d, hA.2 h2d⟩

end R3Dual

end T425
end YangBounds

#print axioms YangBounds.T425.pairL_surjective
#print axioms YangBounds.T425.finrank_plane
#print axioms YangBounds.T425.finrank_ker_dualMap
#print axioms YangBounds.T425.three_le_finrank_ker_dualMap
#print axioms YangBounds.T425.exists_mem_plane_aform_ne_zero
#print axioms YangBounds.T425.exists_witness_dual
#print axioms YangBounds.T425.exists_poly_good_dual
#print axioms YangBounds.T425.exists_admissible_mem_plane
#print axioms YangBounds.T425.a1_of_poly_dual
