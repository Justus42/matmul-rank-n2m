module

public import YangBounds.RigidNormalC

@[expose] public section

set_option linter.unusedSimpArgs false

/-! # Profile A for ⟨3,2,9⟩: the row model (item 8)

Let `f` be the diagonal witness (items 6, 7), a basis of `H` in characteristic 2.

* `rowSpace F ⊆ Ten3 F = A ⊗ A ⊗ B₀`: arrays symmetric in the first two indices with
  `u₀₀₀ + u₁₁₁ + u₂₂₂ = 0`, i.e. `V = ker tr ⊆ Γ²A ⊗ B₀`; `dim V = 17` (`finrank_rowSpace`).
  `quotMap` gives ten coordinates of `E / V` (nine antisymmetric differences and the trace).
* `rowZ M f s = a_s ⊗ q_s` with `q_s = a_s ⊗ h_s`, `h_s = (f₀(s), f₁(s), f₂(s))`; the `z_s` lie
  in `V` and span it (`span_rowZ`).
* The coefficient pairing turns a coefficient array `c` into the triple
  `jOf M (xOf M f c) ∈ J³` (`pairB_rowZ` etc.). Hence the row evaluation `φ ↦ (φ(z_s))_s` is a
  linear isomorphism `Module.Dual F V ≃ S` (`rowEval`).
* `p_s = (π(a_j f_l)(s))_{jl}`; `T z_s = b_s ⊗ q_s + a_s ⊗ p_s` and `N z_s = b_s ⊗ p_s` define
  endomorphisms of `V` (`rowT`, `rowN`). Well-definedness comes from the Brent groups
  (`a_i π(j) − b_i j ∈ K′`, `b_i π(j) ∈ K′`), invariance of `V` from `brentU = 0`, `brentQ = 0`.
* On `Ω`: `p = b ⊗ h`, `z = λ a² ⊗ ν` with `ν = n^[2]`, and
  `pencil x 1 z = λ (x a + b)² ⊗ ν` (`pencil_rowZ_omega`). On `Y`: `b = β a`, `p = a ⊗ g`, and
  `β T z − N z = β² z` with `β = b₀(s)` (`rowY_identity`). -/

noncomputable section

namespace YangBounds.Rigid

open S4BedingterAusschluss K327 Fam Fam3 Module
open Slope Slope.Brent
open Matrix
open R328 (piN)

universe u

local notation "J" => S4BedingterAusschluss.Jspace
local notation "H" => S8.f0N

section Tensors

variable {K : Type u} [Field K]

/-- `A ⊗ A ⊗ B₀ = K³ ⊗ K³ ⊗ K³` as arrays `u i j l`. -/
abbrev Ten3 (K : Type u) := Fin 3 → Fin 3 → Fin 3 → K

/-- `W = A ⊗ B₀ = K³ ⊗ K³` as arrays `w j l`. -/
abbrev Ten2 (K : Type u) := Fin 3 → Fin 3 → K

/-- `x ⊗ w ∈ A ⊗ W`. -/
def tens (x : Fin 3 → K) (w : Ten2 K) : Ten3 K := fun i j l => x i * w j l

/-- `x ⊗ h ∈ A ⊗ B₀`. -/
def tens2 (x h : Fin 3 → K) : Ten2 K := fun j l => x j * h l

/-- `x² ⊗ h = x ⊗ x ⊗ h`. -/
def pureSq (x h : Fin 3 → K) : Ten3 K := tens x (tens2 x h)

@[simp] theorem tens_apply (x : Fin 3 → K) (w : Ten2 K) (i j l : Fin 3) :
    tens x w i j l = x i * w j l := rfl

@[simp] theorem tens2_apply (x h : Fin 3 → K) (j l : Fin 3) : tens2 x h j l = x j * h l := rfl

theorem pureSq_apply (x h : Fin 3 → K) (i j l : Fin 3) :
    pureSq x h i j l = x i * (x j * h l) := rfl

/-- The coordinates of `E / V`: the nine antisymmetric differences `u_{k+1,k+2,l} − u_{k+2,k+1,l}`
and the diagonal contraction `u₀₀₀ + u₁₁₁ + u₂₂₂`. -/
def quotMap : Ten3 K →ₗ[K] (Fin 3 → Fin 3 → K) × K where
  toFun u := (fun k l => ![u 1 2 l - u 2 1 l, u 2 0 l - u 0 2 l, u 0 1 l - u 1 0 l] k,
    u 0 0 0 + u 1 1 1 + u 2 2 2)
  map_add' u v := by
    refine Prod.ext ?_ ?_
    · funext k l
      fin_cases k <;> simp <;> ring
    · simp only [Pi.add_apply, Prod.snd_add]
      ring
  map_smul' c u := by
    refine Prod.ext ?_ ?_
    · funext k l
      fin_cases k <;> simp <;> ring
    · simp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply, Prod.smul_snd]
      ring

theorem quotMap_apply (u : Ten3 K) :
    quotMap u = (fun k l => ![u 1 2 l - u 2 1 l, u 2 0 l - u 0 2 l, u 0 1 l - u 1 0 l] k,
      u 0 0 0 + u 1 1 1 + u 2 2 2) := rfl

/-- The row space `V = ker tr ⊆ Γ²A ⊗ B₀`: arrays symmetric in the first two indices with
`u₀₀₀ + u₁₁₁ + u₂₂₂ = 0`. -/
def rowSpace (K : Type u) [Field K] : Submodule K (Ten3 K) := LinearMap.ker (quotMap (K := K))

theorem mem_rowSpace {u : Ten3 K} :
    u ∈ rowSpace K ↔ (∀ i j l, u i j l = u j i l) ∧ u 0 0 0 + u 1 1 1 + u 2 2 2 = 0 := by
  rw [rowSpace, LinearMap.mem_ker, quotMap_apply, Prod.mk_eq_zero]
  constructor
  · rintro ⟨h1, ht⟩
    have e : ∀ k l, ![u 1 2 l - u 2 1 l, u 2 0 l - u 0 2 l, u 0 1 l - u 1 0 l] k = 0 :=
      fun k l => congrFun (congrFun h1 k) l
    have h0 : ∀ l, u 1 2 l = u 2 1 l := fun l => sub_eq_zero.mp (by simpa using e 0 l)
    have h1' : ∀ l, u 2 0 l = u 0 2 l := fun l => sub_eq_zero.mp (by simpa using e 1 l)
    have h2' : ∀ l, u 0 1 l = u 1 0 l := fun l => sub_eq_zero.mp (by simpa using e 2 l)
    refine ⟨fun i j l => ?_, ht⟩
    fin_cases i <;> fin_cases j <;> simp [h0, h1', h2']
  · rintro ⟨h, ht⟩
    refine ⟨?_, ht⟩
    funext k l
    fin_cases k <;> simp [h 1 2 l, h 2 0 l, h 0 1 l]

/-- A section of `quotMap`. -/
def quotSec (x : (Fin 3 → Fin 3 → K) × K) : Ten3 K :=
  fun i j l => if i = 1 ∧ j = 2 then x.1 0 l else if i = 2 ∧ j = 0 then x.1 1 l else
    if i = 0 ∧ j = 1 then x.1 2 l else if i = 0 ∧ j = 0 ∧ l = 0 then x.2 else 0

theorem quotMap_quotSec (x : (Fin 3 → Fin 3 → K) × K) : quotMap (quotSec x) = x := by
  obtain ⟨α, μ⟩ := x
  rw [quotMap_apply]
  refine Prod.ext ?_ ?_
  · funext k l
    fin_cases k <;> simp [quotSec]
  · simp [quotSec]

theorem quotMap_surjective : Function.Surjective (quotMap (K := K)) :=
  fun x => ⟨quotSec x, quotMap_quotSec x⟩

/-- `dim V = 17`. -/
theorem finrank_rowSpace : finrank K (rowSpace K) = 17 := by
  have h := LinearMap.finrank_range_add_finrank_ker (quotMap (K := K))
  rw [LinearMap.range_eq_top.mpr quotMap_surjective, finrank_top] at h
  simp only [Module.finrank_prod, Module.finrank_pi_fintype, Module.finrank_self,
    Finset.sum_const, Finset.card_univ, Fintype.card_fin, smul_eq_mul] at h
  change 10 + finrank K (rowSpace K) = 27 at h
  omega

/-- The coefficient pairing `⟪c, u⟫ = Σ c_{ijl} u_{ijl}`. -/
def pairB : Ten3 K →ₗ[K] Ten3 K →ₗ[K] K :=
  LinearMap.mk₂ K (fun c u => ∑ i, ∑ j, ∑ l, c i j l * u i j l)
    (fun c c' u => by simp only [Pi.add_apply, add_mul, Finset.sum_add_distrib])
    (fun a c u => by simp only [Pi.smul_apply, smul_eq_mul, mul_assoc, Finset.mul_sum])
    (fun c u u' => by simp only [Pi.add_apply, mul_add, Finset.sum_add_distrib])
    (fun a c u => by
      simp only [Pi.smul_apply, smul_eq_mul, Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ =>
        Finset.sum_congr rfl fun l _ => by ring)

theorem pairB_apply (c u : Ten3 K) : pairB c u = ∑ i, ∑ j, ∑ l, c i j l * u i j l := rfl

/-- The unit coefficient array at `(i, j, l)`. -/
def unit3 (i j l : Fin 3) : Ten3 K := Pi.single i (Pi.single j (Pi.single l 1))

@[simp] theorem pairB_unit3 (i j l : Fin 3) (u : Ten3 K) : pairB (unit3 i j l) u = u i j l := by
  simp [pairB_apply, unit3, Pi.single_apply, ite_apply, ite_mul, Finset.sum_ite_eq']

theorem eq_zero_of_pairB {u : Ten3 K} (h : ∀ c, pairB c u = 0) : u = 0 := by
  funext i j l
  simpa using h (unit3 i j l)

/-- Every coefficient array vanishing on `V` kills `u` exactly when `u ∈ V`. -/
theorem mem_rowSpace_of_pairB {u : Ten3 K}
    (h : ∀ c, (∀ v ∈ rowSpace K, pairB c v = 0) → pairB c u = 0) : u ∈ rowSpace K := by
  rw [mem_rowSpace]
  refine ⟨fun i j l => ?_, ?_⟩
  · have hc := h (unit3 i j l - unit3 j i l) (fun v hv => by
      rw [map_sub, LinearMap.sub_apply, pairB_unit3, pairB_unit3, (mem_rowSpace.mp hv).1 i j l,
        sub_self])
    rw [map_sub, LinearMap.sub_apply, pairB_unit3, pairB_unit3] at hc
    exact sub_eq_zero.mp hc
  · have hc := h (unit3 0 0 0 + unit3 1 1 1 + unit3 2 2 2) (fun v hv => by
      simp only [map_add, LinearMap.add_apply, pairB_unit3]
      exact (mem_rowSpace.mp hv).2)
    simpa only [map_add, LinearMap.add_apply, pairB_unit3] using hc

end Tensors

/-! ## Linear maps defined on a spanning family -/

section Lift

variable {K : Type u} [Field K] {E : Type*} [AddCommGroup E] [Module K E] {ι : Type*} [Fintype ι]

/-- If every linear relation among the `z s` holds among the `y s`, and the `y s` lie in
`V = span z`, there is an endomorphism of `V` with `z s ↦ y s`. -/
theorem exists_lift (z y : ι → E) (V : Submodule K E) (hspan : Submodule.span K (Set.range z) = V)
    (hy : ∀ s, y s ∈ V) (h : ∀ γ : ι → K, ∑ s, γ s • z s = 0 → ∑ s, γ s • y s = 0) :
    ∃ T : V →ₗ[K] V, ∀ s (hs : z s ∈ V), (T ⟨z s, hs⟩ : E) = y s := by
  classical
  set Z := Fintype.linearCombination K z with hZ
  set Y := Fintype.linearCombination K y with hY
  have hker : LinearMap.ker Z ≤ LinearMap.ker Y := by
    intro γ hγ
    rw [LinearMap.mem_ker, Fintype.linearCombination_apply] at hγ ⊢
    exact h γ hγ
  have hrange : LinearMap.range Z = V := by
    rw [hZ, Fintype.range_linearCombination, hspan]
  have hYV : LinearMap.range Y ≤ V := by
    rw [hY, Fintype.range_linearCombination, Submodule.span_le]
    rintro _ ⟨s, rfl⟩
    exact hy s
  let T0 : V →ₗ[K] E := ((LinearMap.ker Z).liftQ Y hker).comp
    ((Z.quotKerEquivRange.symm.toLinearMap).comp (LinearEquiv.ofEq _ _ hrange.symm).toLinearMap)
  have hT0 : ∀ v, T0 v ∈ V := by
    intro v
    apply hYV
    have : T0 v ∈ LinearMap.range ((LinearMap.ker Z).liftQ Y hker) := LinearMap.mem_range_self _ _
    rwa [Submodule.range_liftQ] at this
  refine ⟨T0.codRestrict V hT0, fun s hs => ?_⟩
  have hZs : Z (Pi.single s 1) = z s := by
    rw [hZ, Fintype.linearCombination_apply_single, one_smul]
  have hYs : Y (Pi.single s 1) = y s := by
    rw [hY, Fintype.linearCombination_apply_single, one_smul]
  simp only [LinearMap.codRestrict_apply, T0, LinearMap.comp_apply, LinearEquiv.coe_coe]
  have e : (LinearEquiv.ofEq V (LinearMap.range Z) hrange.symm) ⟨z s, hs⟩ =
      ⟨Z (Pi.single s 1), LinearMap.mem_range_self _ _⟩ := by
    ext
    simp [hZs]
  rw [e, LinearMap.quotKerEquivRange_symm_apply_image, Submodule.mkQ_apply,
    Submodule.liftQ_apply, hYs]

end Lift

/-- The pencil `M(x, y) = x² I + x y T + y² N`. -/
def pencil {K : Type u} [Field K] {V : Type*} [AddCommGroup V] [Module K V]
    (T N : Module.End K V) (x y : K) : Module.End K V :=
  (x ^ 2) • (1 : Module.End K V) + (x * y) • T + (y ^ 2) • N

theorem pencil_apply {K : Type u} [Field K] {V : Type*} [AddCommGroup V] [Module K V]
    (T N : Module.End K V) (x y : K) (v : V) :
    pencil T N x y v = (x ^ 2) • v + (x * y) • T v + (y ^ 2) • N v := rfl

/-! ## The vectors `q`, `z`, `p`, `T z`, `N z` and the coefficient pairing -/

section Row

variable {K : Type u} [Field K] {m r : ℕ}

local notation "V" => (Fin r → K)

variable (M : BilinearAlgorithm K 3 2 m r)

/-- `q_s = a_s ⊗ h_s ∈ A ⊗ B₀`, `h_s = (f₀(s), f₁(s), f₂(s))`. -/
def rowQ (f : Fin 3 → H M) (s : Fin r) : Ten2 K := tens2 (aPt M s) (vals M f s)

/-- `z_s = a_s ⊗ q_s = a_s² ⊗ h_s`. -/
def rowZ (f : Fin 3 → H M) (s : Fin r) : Ten3 K := tens (aPt M s) (rowQ M f s)

open Classical in
/-- `p_s ∈ A ⊗ B₀` with `(p_s)_{jl} = π(a_j f_l)(s)` (`a_j f_l ∈ J` under (SC)). -/
def rowP (f : Fin 3 → H M) (s : Fin r) : Ten2 K := fun j l =>
  if h : aVec M j * (f l : V) ∈ J M then piJ M ⟨_, h⟩ s else 0

/-- `T z_s := b_s ⊗ q_s + a_s ⊗ p_s`. -/
def rowTZ (f : Fin 3 → H M) (s : Fin r) : Ten3 K :=
  tens (bPt M s) (rowQ M f s) + tens (aPt M s) (rowP M f s)

/-- `N z_s := b_s ⊗ p_s`. -/
def rowNZ (f : Fin 3 → H M) (s : Fin r) : Ten3 K := tens (bPt M s) (rowP M f s)

theorem rowZ_eq_pureSq (f : Fin 3 → H M) (s : Fin r) :
    rowZ M f s = pureSq (aPt M s) (vals M f s) := rfl

theorem rowP_apply (hs : Scaled M) (f : Fin 3 → H M) (s : Fin r) (j l : Fin 3) :
    rowP M f s j l = piJ M ⟨_, a_mul_H_mem_J M hs j (f l)⟩ s := by
  simp only [rowP, a_mul_H_mem_J M hs j (f l), ↓reduceDIte]

/-- The matrix over `H` of a coefficient array: `x_{ij} = Σ_l c_{ijl} f_l`. -/
def xOf (f : Fin 3 → H M) (c : Ten3 K) : Fin 3 → Fin 3 → H M := fun i j => ∑ l, c i j l • f l

theorem coe_xOf (f : Fin 3 → H M) (c : Ten3 K) (i j : Fin 3) (t : Fin r) :
    ((xOf M f c i j : H M) : V) t = ∑ l, c i j l * (f l : V) t := by
  simp [xOf, Submodule.coe_sum, Finset.sum_apply]

/-- `⟪c, z_s⟫ = (Σᵢ aᵢ jᵢ)(s)` for the triple `j = jOf (xOf c) ∈ J³`. -/
theorem pairB_rowZ (f : Fin 3 → H M) (c : Ten3 K) (s : Fin r) :
    pairB c (rowZ M f s) = (∑ i, aVec M i * jOf M (xOf M f c) i) s := by
  simp only [pairB_apply, rowZ, rowQ, tens_apply, tens2_apply, aPt, vals, jOf_apply, ev1_apply,
    Finset.sum_apply, Pi.mul_apply, Pi.add_apply, coe_xOf, Fin.sum_univ_three]
  ring

/-- `⟪c, b_s ⊗ q_s⟫ = Θ(j)(s)`. -/
theorem pairB_b_rowQ (f : Fin 3 → H M) (c : Ten3 K) (s : Fin r) :
    pairB c (tens (bPt M s) (rowQ M f s)) = Theta M (jOf M (xOf M f c)) s := by
  simp only [pairB_apply, rowQ, tens_apply, tens2_apply, aPt, bPt, vals, Theta_apply, jOf_apply,
    ev1_apply, Finset.sum_apply, Pi.mul_apply, Pi.add_apply, coe_xOf, Fin.sum_univ_three]
  ring

/-- `π` on a row of `jOf (xOf c)`. -/
theorem piJ_jOf_xOf (hs : Scaled M) (f : Fin 3 → H M) (c : Ten3 K) (i : Fin 3) :
    piJ M ⟨jOf M (xOf M f c) i, jOf_mem_J M hs _ i⟩ =
      ∑ j, ∑ l, c i j l • piJ M ⟨_, a_mul_H_mem_J M hs j (f l)⟩ := by
  have e : (⟨jOf M (xOf M f c) i, jOf_mem_J M hs _ i⟩ : J M) =
      ∑ j, ∑ l, c i j l • (⟨_, a_mul_H_mem_J M hs j (f l)⟩ : J M) := by
    apply Subtype.ext
    funext t
    simp only [Fin.sum_univ_three, Submodule.coe_add, Submodule.coe_smul, Submodule.coe_mk,
      jOf_apply, ev1_apply, Pi.add_apply, Pi.smul_apply, Pi.mul_apply, coe_xOf, smul_eq_mul]
    ring
  rw [e]
  simp only [map_sum, map_smul]

/-- `⟪c, a_s ⊗ p_s⟫ = (Σᵢ aᵢ π(jᵢ))(s)`. -/
theorem pairB_a_rowP (hs : Scaled M) (f : Fin 3 → H M) (c : Ten3 K) (s : Fin r) :
    pairB c (tens (aPt M s) (rowP M f s)) =
      (∑ i, aVec M i * piJ M ⟨jOf M (xOf M f c) i, jOf_mem_J M hs _ i⟩) s := by
  simp only [piJ_jOf_xOf M hs, pairB_apply, tens_apply, rowP_apply M hs, aPt, Finset.sum_apply,
    Pi.mul_apply, Pi.smul_apply, smul_eq_mul, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ =>
    Finset.sum_congr rfl fun l _ => by ring

/-- `⟪c, b_s ⊗ p_s⟫ = (Σᵢ bᵢ π(jᵢ))(s)`. -/
theorem pairB_b_rowP (hs : Scaled M) (f : Fin 3 → H M) (c : Ten3 K) (s : Fin r) :
    pairB c (tens (bPt M s) (rowP M f s)) =
      (∑ i, bVec M i * piJ M ⟨jOf M (xOf M f c) i, jOf_mem_J M hs _ i⟩) s := by
  simp only [piJ_jOf_xOf M hs, pairB_apply, tens_apply, rowP_apply M hs, bPt, Finset.sum_apply,
    Pi.mul_apply, Pi.smul_apply, smul_eq_mul, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ =>
    Finset.sum_congr rfl fun l _ => by ring

/-- The evaluation of coefficient arrays at the `z_s`: `c ↦ (⟪c, z_s⟫)_s`. -/
def evC (f : Fin 3 → H M) : Ten3 K →ₗ[K] V :=
  LinearMap.pi fun s => pairB.flip (rowZ M f s)

@[simp] theorem evC_apply (f : Fin 3 → H M) (c : Ten3 K) (s : Fin r) :
    evC M f c s = pairB c (rowZ M f s) := rfl

theorem evC_eq (f : Fin 3 → H M) (c : Ten3 K) :
    evC M f c = ∑ i, aVec M i * jOf M (xOf M f c) i := by
  funext s
  rw [evC_apply, pairB_rowZ]

/-- The pairing with a linear combination. -/
theorem pairB_sum_smul {ι : Type*} [Fintype ι] (c : Ten3 K) (γ : ι → K) (u : ι → Ten3 K) :
    pairB c (∑ s, γ s • u s) = ∑ s, γ s * pairB c (u s) := by
  simp only [map_sum, map_smul, smul_eq_mul]

end Row

/-! ## A functional is determined by its values on a spanning set -/

section DualSpan

variable {K : Type u} [Field K] {E : Type*} [AddCommGroup E] [Module K E]

theorem dual_eq_of_span {W : Submodule K E} {S : Set E} (hS : ∀ u ∈ S, u ∈ W)
    (φ ψ : Module.Dual K W) (h : ∀ u (hu : u ∈ S), φ ⟨u, hS u hu⟩ = ψ ⟨u, hS u hu⟩)
    (x : W) (hx : (x : E) ∈ Submodule.span K S) : φ x = ψ x := by
  have hle : Submodule.span K S ≤ (LinearMap.ker (φ - ψ)).map W.subtype := by
    rw [Submodule.span_le]
    intro u hu
    exact ⟨⟨u, hS u hu⟩, by simp [sub_eq_zero, h u hu], rfl⟩
  obtain ⟨y, hy, hyx⟩ := hle hx
  have : y = x := Subtype.ext hyx
  subst this
  simpa [sub_eq_zero] using hy

end DualSpan

/-! ## The row model for ⟨3,2,9⟩ -/

section Nine

variable {k : Type u} [Field k]
variable {alg : BilinearAlgorithm k 3 2 9 44} {M : BilinearAlgorithm (RatFunc k) 3 2 9 44}

local notation "F" => RatFunc k
local notation "V" => (Fin 44 → RatFunc k)

variable {f : Fin 3 → H M}

/-- `z_s ∈ V`: symmetry is clear, the trace is `Σ aᵢ² fᵢ(s) = 0`. -/
theorem rowZ_mem (hf : DiagWitness M f) (s : Fin 44) : rowZ M f s ∈ rowSpace F := by
  rw [mem_rowSpace]
  refine ⟨fun i j l => ?_, ?_⟩
  · simp only [rowZ, rowQ, tens_apply, tens2_apply]
    ring
  · have h := hf.diagZeros.1 s
    simp only [dotProduct, sqVec, Fin.sum_univ_three, Pi.mul_apply, vals] at h
    simp only [rowZ, rowQ, tens_apply, tens2_apply, vals]
    linear_combination h

theorem syz_jOf (hs : Scaled M) (c : Ten3 F) :
    jOf M (xOf M f c) 0 + aVec M 1 * jOf M (xOf M f c) 1 + aVec M 2 * jOf M (xOf M f c) 2 =
      evC M f c := by
  rw [evC_eq, Fin.sum_univ_three, decomp_aVec_zero M hs, one_mul]

theorem jOf_xOf_mem_J30 (hs : Scaled M) {c : Ten3 F} (hc : evC M f c = 0) :
    jOf M (xOf M f c) ∈ J30 M :=
  (mem_J30 M).mpr ⟨fun i => jOf_mem_J M hs _ i, by rw [syz_jOf hs, hc]⟩

section CharTwo

variable [CharP k 2]

/-- Every matrix over `H` comes from a coefficient array (the `fᵢ` form a basis). -/
theorem exists_xOf (hA : CaseA alg M) (hf : DiagWitness M f) (X : Fin 3 → Fin 3 → H M) :
    ∃ c : Ten3 F, xOf M f c = X := by
  refine ⟨fun i j l => (witnessBasis hA hf).repr (X i j) l, ?_⟩
  funext i j
  have h := (witnessBasis hA hf).sum_repr (X i j)
  rw [coe_witnessBasis] at h
  exact h

omit [CharP k 2] in
/-- `dim S = 17`. -/
theorem finrank_S (hA : CaseA alg M) : finrank F (subP1 M (J M)) = 17 := by
  have h := (frame_dims hA).2
  simp only [Prod.mk.injEq] at h
  exact h.1

/-- The image of `evC` is `S = J + a₁J + a₂J`. -/
theorem range_evC (hA : CaseA alg M) (hf : DiagWitness M f) :
    LinearMap.range (evC M f) = subP1 M (J M) := by
  have hs := hA.scaled
  apply le_antisymm
  · rintro _ ⟨c, rfl⟩
    rw [← syz_jOf hs]
    refine Submodule.add_mem _ (Submodule.add_mem _ ?_ ?_) ?_
    · exact Submodule.mem_sup_left (Submodule.mem_sup_left (jOf_mem_J M hs _ 0))
    · exact Submodule.mem_sup_left (Submodule.mem_sup_right ⟨_, jOf_mem_J M hs _ 1, rfl⟩)
    · exact Submodule.mem_sup_right ⟨_, jOf_mem_J M hs _ 2, rfl⟩
  · intro v hv
    have hJ : ∀ j ∈ J M, ∃ x : Fin 3 → H M, ev1 M x = j := by
      intro j hj
      obtain ⟨x, hx⟩ := (eval_spaces hA).2.2.1.2 ⟨j, hj⟩
      exact ⟨x, by rw [← evOneToJ_apply M hs, hx]⟩
    obtain ⟨y, hy, z2, ⟨j2, hj2, rfl⟩, rfl⟩ := Submodule.mem_sup.mp hv
    obtain ⟨j0, hj0, z1, ⟨j1, hj1, rfl⟩, rfl⟩ := Submodule.mem_sup.mp hy
    obtain ⟨x0, rfl⟩ := hJ j0 hj0
    obtain ⟨x1, rfl⟩ := hJ j1 hj1
    obtain ⟨x2, rfl⟩ := hJ j2 hj2
    obtain ⟨c, hc⟩ := exists_xOf hA hf ![x0, x1, x2]
    refine ⟨c, ?_⟩
    rw [← syz_jOf hs, hc]
    simp

/-- The `z_s` span `V`. -/
theorem span_rowZ (hA : CaseA alg M) (hf : DiagWitness M f) :
    Submodule.span F (Set.range (rowZ M f)) = rowSpace F := by
  set Zs := Submodule.span F (Set.range (rowZ M f))
  have hle : Zs ≤ rowSpace F := by
    rw [Submodule.span_le]
    rintro _ ⟨s, rfl⟩
    exact rowZ_mem hf s
  let e : Module.Dual F Zs →ₗ[F] V :=
    { toFun := fun φ s => φ ⟨rowZ M f s, Submodule.subset_span ⟨s, rfl⟩⟩
      map_add' := fun _ _ => rfl
      map_smul' := fun _ _ => rfl }
  have hfac : LinearMap.range (evC M f) ≤ LinearMap.range e := by
    rintro _ ⟨c, rfl⟩
    exact ⟨(pairB c).comp Zs.subtype, rfl⟩
  have h1 : 17 ≤ finrank F Zs := by
    have := Submodule.finrank_mono hfac
    rw [range_evC hA hf, finrank_S hA] at this
    have h2 := LinearMap.finrank_range_le e
    rw [Subspace.dual_finrank_eq] at h2
    omega
  have h2 := Submodule.finrank_mono hle
  rw [finrank_rowSpace] at h2
  exact Submodule.eq_of_le_of_finrank_eq hle (by rw [finrank_rowSpace]; omega)

/-- The row evaluation `φ ↦ (φ(z_s))_s` as a linear map. -/
def rowEvalL (hf : DiagWitness M f) : Module.Dual F (rowSpace F) →ₗ[F] V where
  toFun φ s := φ ⟨rowZ M f s, rowZ_mem hf s⟩
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

theorem rowEvalL_injective (hA : CaseA alg M) (hf : DiagWitness M f) :
    Function.Injective (rowEvalL hf) := by
  rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
  intro φ hφ
  ext x
  have hx : (x : Ten3 F) ∈ Submodule.span F (Set.range (rowZ M f)) := by
    rw [span_rowZ hA hf]
    exact x.2
  refine dual_eq_of_span (fun u hu => by obtain ⟨s, rfl⟩ := hu; exact rowZ_mem hf s) φ 0
    (fun u hu => ?_) x hx
  obtain ⟨s, rfl⟩ := hu
  exact congrFun hφ s

omit [CharP k 2] in
theorem rowEvalL_pairB (hf : DiagWitness M f) (c : Ten3 F) :
    rowEvalL hf ((pairB c).comp (rowSpace F).subtype) = evC M f c := rfl

theorem range_rowEvalL (hA : CaseA alg M) (hf : DiagWitness M f) :
    LinearMap.range (rowEvalL hf) = subP1 M (J M) := by
  have hle : subP1 M (J M) ≤ LinearMap.range (rowEvalL hf) := by
    rw [← range_evC hA hf]
    rintro _ ⟨c, rfl⟩
    exact ⟨_, rowEvalL_pairB hf c⟩
  refine (Submodule.eq_of_le_of_finrank_eq hle ?_).symm
  rw [LinearMap.finrank_range_of_inj (rowEvalL_injective hA hf), Subspace.dual_finrank_eq,
    finrank_rowSpace, finrank_S hA]

/-- **Row evaluation**: `Module.Dual F V ≃ S`, `φ ↦ (φ(z_s))_s`. -/
def rowEval (hA : CaseA alg M) (hf : DiagWitness M f) :
    Module.Dual F (rowSpace F) ≃ₗ[F] subP1 M (J M) :=
  (LinearEquiv.ofInjective _ (rowEvalL_injective hA hf)).trans
    (LinearEquiv.ofEq _ _ (range_rowEvalL hA hf))

@[simp] theorem rowEval_apply (hA : CaseA alg M) (hf : DiagWitness M f)
    (φ : Module.Dual F (rowSpace F)) (s : Fin 44) :
    (rowEval hA hf φ : V) s = φ ⟨rowZ M f s, rowZ_mem hf s⟩ := rfl

theorem rowEval_mem (hA : CaseA alg M) (hf : DiagWitness M f) (φ : Module.Dual F (rowSpace F)) :
    (fun s => φ ⟨rowZ M f s, rowZ_mem hf s⟩) ∈ subP1 M (J M) :=
  (rowEval hA hf φ).2

theorem exists_rowEval_eq (hA : CaseA alg M) (hf : DiagWitness M f) {v : V}
    (hv : v ∈ subP1 M (J M)) : ∃ φ : Module.Dual F (rowSpace F), ∀ s,
      φ ⟨rowZ M f s, rowZ_mem hf s⟩ = v s := by
  obtain ⟨φ, hφ⟩ := (rowEval hA hf).surjective ⟨v, hv⟩
  exact ⟨φ, fun s => congrFun (congrArg Subtype.val hφ) s⟩

/-- For a coefficient array killing every `z_s`, `brentU = 0` and `brentQ = 0` give
`⟪c, T z_s⟫ = 0` and `⟪c, N z_s⟫ = 0`. -/
theorem pairB_rowTZ_rowNZ_of_evC (hA : CaseA alg M) {c : Ten3 F} (hc : evC M f c = 0)
    (s : Fin 44) : pairB c (rowTZ M f s) = 0 ∧ pairB c (rowNZ M f s) = 0 := by
  have hs := hA.scaled
  have hJ := jOf_xOf_mem_J30 hs hc
  have hU := congrArg (fun φ => φ ⟨_, hJ⟩) hA.brentU_eq_zero
  have hQ := congrArg (fun φ => φ ⟨_, hJ⟩) hA.brentQ_eq_zero
  simp only [LinearMap.zero_apply, brentU_apply, brentQ_apply] at hU hQ
  have hU' : ∑ i, aVec M i * piJ M ⟨jOf M (xOf M f c) i, jOf_mem_J M hs _ i⟩ =
      Theta M (jOf M (xOf M f c)) := sub_eq_zero.mp hU
  constructor
  · rw [rowTZ, map_add, pairB_b_rowQ, pairB_a_rowP M hs, hU', ← two_mul,
      two_eq_zero_ratFunc, zero_mul]
  · rw [rowNZ, pairB_b_rowP M hs]
    exact congrFun hQ s

theorem rowTZ_mem (hA : CaseA alg M) (hf : DiagWitness M f) (s : Fin 44) :
    rowTZ M f s ∈ rowSpace F := by
  refine mem_rowSpace_of_pairB fun c hc => ?_
  have hev : evC M f c = 0 := funext fun t => hc _ (rowZ_mem hf t)
  exact (pairB_rowTZ_rowNZ_of_evC hA hev s).1

theorem rowNZ_mem (hA : CaseA alg M) (hf : DiagWitness M f) (s : Fin 44) :
    rowNZ M f s ∈ rowSpace F := by
  refine mem_rowSpace_of_pairB fun c hc => ?_
  have hev : evC M f c = 0 := funext fun t => hc _ (rowZ_mem hf t)
  exact (pairB_rowTZ_rowNZ_of_evC hA hev s).2

/-- `a π(j) + b j ∈ K′` and `b π(j) ∈ K′` for `j ∈ J` (Brent groups, characteristic 2). -/
theorem brent_pi_mem (hA : CaseA alg M) (i : Fin 3) (j : J M) :
    aVec M i * piJ M j + bVec M i * (j : V) ∈ Kprime M ∧ bVec M i * piJ M j ∈ Kprime M := by
  obtain ⟨-, -, -, -, -, -, -, hbπ, haπ, -⟩ := brent_groups_gen M hA.scaled
  have hj : (j : V) ∈ LinearMap.range (jL M) := by rw [range_jL]; exact j.2
  obtain ⟨y, hy⟩ := hj
  rw [jL_apply] at hy
  have hπ : piJ M j = piv M y := piJ_eq M j y hy
  refine ⟨?_, hπ ▸ hbπ i y⟩
  have e : aVec M i * piJ M j + bVec M i * (j : V) = aVec M i * piv M y - bVec M i * jv M y := by
    rw [hπ, hy, sub_eq_add_neg]
    congr 1
    funext t
    simp only [Pi.neg_apply, CharTwo.neg_eq]
  rw [e]
  exact haπ i y

theorem pairB_rowTZ_mem_S (hA : CaseA alg M) (c : Ten3 F) :
    (fun s => pairB c (rowTZ M f s)) ∈ subP1 M (J M) ∧
      (fun s => pairB c (rowNZ M f s)) ∈ subP1 M (J M) := by
  have hs := hA.scaled
  rw [(frame_dims hA).1]
  constructor
  · have e : (fun s => pairB c (rowTZ M f s)) = ∑ i,
        (aVec M i * piJ M ⟨_, jOf_mem_J M hs (xOf M f c) i⟩ +
          bVec M i * jOf M (xOf M f c) i) := by
      funext s
      rw [rowTZ, map_add, pairB_b_rowQ, pairB_a_rowP M hs, Theta_apply]
      simp only [Finset.sum_apply, Pi.add_apply, Pi.mul_apply, Finset.sum_add_distrib]
      ring
    rw [e]
    exact Submodule.sum_mem _ fun i _ => (brent_pi_mem hA i _).1
  · have e : (fun s => pairB c (rowNZ M f s)) = ∑ i,
        bVec M i * piJ M ⟨_, jOf_mem_J M hs (xOf M f c) i⟩ := by
      funext s
      rw [rowNZ, pairB_b_rowP M hs]
    rw [e]
    exact Submodule.sum_mem _ fun i _ => (brent_pi_mem hA i _).2

/-- Relations among the `z_s` hold among the `T z_s` and the `N z_s`. -/
theorem rowTZ_rowNZ_relations (hA : CaseA alg M) (hf : DiagWitness M f) (γ : Fin 44 → F)
    (hγ : ∑ s, γ s • rowZ M f s = 0) :
    ∑ s, γ s • rowTZ M f s = 0 ∧ ∑ s, γ s • rowNZ M f s = 0 := by
  have key : ∀ w : V, w ∈ subP1 M (J M) → ∑ s, γ s * w s = 0 := by
    intro w hw
    rw [← range_evC hA hf] at hw
    obtain ⟨c', rfl⟩ := hw
    simp only [evC_apply]
    rw [← pairB_sum_smul, hγ, map_zero]
  constructor
  · refine eq_zero_of_pairB fun c => ?_
    rw [pairB_sum_smul]
    exact key _ (pairB_rowTZ_mem_S hA c).1
  · refine eq_zero_of_pairB fun c => ?_
    rw [pairB_sum_smul]
    exact key _ (pairB_rowTZ_mem_S hA c).2

theorem exists_rowT (hA : CaseA alg M) (hf : DiagWitness M f) :
    ∃ T : Module.End F (rowSpace F), ∀ s (hs : rowZ M f s ∈ rowSpace F),
      (T ⟨rowZ M f s, hs⟩ : Ten3 F) = rowTZ M f s :=
  exists_lift _ _ _ (span_rowZ hA hf) (rowTZ_mem hA hf)
    (fun γ hγ => (rowTZ_rowNZ_relations hA hf γ hγ).1)

theorem exists_rowN (hA : CaseA alg M) (hf : DiagWitness M f) :
    ∃ N : Module.End F (rowSpace F), ∀ s (hs : rowZ M f s ∈ rowSpace F),
      (N ⟨rowZ M f s, hs⟩ : Ten3 F) = rowNZ M f s :=
  exists_lift _ _ _ (span_rowZ hA hf) (rowNZ_mem hA hf)
    (fun γ hγ => (rowTZ_rowNZ_relations hA hf γ hγ).2)

/-- The operator `T` on `V`. -/
def rowT (hA : CaseA alg M) (hf : DiagWitness M f) : Module.End F (rowSpace F) :=
  Classical.choose (exists_rowT hA hf)

/-- The operator `N` on `V`. -/
def rowN (hA : CaseA alg M) (hf : DiagWitness M f) : Module.End F (rowSpace F) :=
  Classical.choose (exists_rowN hA hf)

theorem rowT_rowZ (hA : CaseA alg M) (hf : DiagWitness M f) (s : Fin 44) :
    (rowT hA hf ⟨rowZ M f s, rowZ_mem hf s⟩ : Ten3 F) = rowTZ M f s :=
  Classical.choose_spec (exists_rowT hA hf) s _

theorem rowN_rowZ (hA : CaseA alg M) (hf : DiagWitness M f) (s : Fin 44) :
    (rowN hA hf ⟨rowZ M f s, rowZ_mem hf s⟩ : Ten3 F) = rowNZ M f s :=
  Classical.choose_spec (exists_rowN hA hf) s _

/-- An endomorphism of `V` is determined by its values on the `z_s`. -/
theorem rowEnd_ext (hA : CaseA alg M) (hf : DiagWitness M f) {A B : Module.End F (rowSpace F)}
    (h : ∀ s, A ⟨rowZ M f s, rowZ_mem hf s⟩ = B ⟨rowZ M f s, rowZ_mem hf s⟩) : A = B := by
  ext x : 1
  have hx : (x : Ten3 F) ∈ Submodule.span F (Set.range (rowZ M f)) := by
    rw [span_rowZ hA hf]
    exact x.2
  rw [← sub_eq_zero, ← Module.forall_dual_apply_eq_zero_iff F (A x - B x)]
  intro φ
  rw [map_sub, sub_eq_zero]
  exact dual_eq_of_span (fun u hu => by obtain ⟨s, rfl⟩ := hu; exact rowZ_mem hf s)
    (φ.comp A) (φ.comp B) (fun u hu => by obtain ⟨s, rfl⟩ := hu; simp [h s]) x hx

/-! ### Values on `Ω` -/

theorem rowP_omega (hA : CaseA alg M) {t : Fin 44} (ht : t ∈ Om M) :
    rowP M f t = tens2 (bPt M t) (vals M f t) := by
  funext j l
  rw [rowP_apply M hA.scaled]
  have h := (((pi_on_parts hA).2 (f l)).2 j (a_mul_H_mem_J M hA.scaled j (f l))).1 t ht
  rw [h, CharTwo.neg_eq]
  rfl

omit [CharP k 2] in
theorem rowZ_omega (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M) :
    rowZ M f t = lam hf t • pureSq (aPt M t) (sqVec (normal M t)) := by
  rw [rowZ_eq_pureSq, vals_eq_lam hf ht]
  funext i j l
  simp only [pureSq_apply, Pi.smul_apply, smul_eq_mul]
  ring

theorem rowTZ_omega (hA : CaseA alg M) {t : Fin 44} (ht : t ∈ Om M) :
    rowTZ M f t = tens (bPt M t) (tens2 (aPt M t) (vals M f t)) +
      tens (aPt M t) (tens2 (bPt M t) (vals M f t)) := by
  rw [rowTZ, rowP_omega hA ht]
  rfl

theorem rowNZ_omega (hA : CaseA alg M) {t : Fin 44} (ht : t ∈ Om M) :
    rowNZ M f t = pureSq (bPt M t) (vals M f t) := by
  rw [rowNZ, rowP_omega hA ht]
  rfl

/-- On `Ω`: `pencil x 1 (z L) = λ_L (x a_L + b_L)² ⊗ ν_L` with `ν_L = n_L^[2]`. -/
theorem pencil_rowZ_omega (hA : CaseA alg M) (hf : DiagWitness M f) (x : F) {t : Fin 44}
    (ht : t ∈ Om M) :
    (pencil (rowT hA hf) (rowN hA hf) x 1 ⟨rowZ M f t, rowZ_mem hf t⟩ : Ten3 F) =
      lam hf t • pureSq (x • aPt M t + bPt M t) (sqVec (normal M t)) := by
  rw [pencil_apply, Submodule.coe_add, Submodule.coe_add, Submodule.coe_smul,
    Submodule.coe_smul, Submodule.coe_smul, rowT_rowZ, rowN_rowZ]
  simp only [Submodule.coe_mk, rowTZ_omega hA ht, rowNZ_omega hA ht, rowZ_eq_pureSq,
    vals_eq_lam hf ht]
  funext i j l
  simp only [pureSq_apply, Pi.smul_apply, Pi.add_apply, tens_apply, tens2_apply, smul_eq_mul]
  ring

/-! ### Values on `Y` -/

omit [CharP k 2] in
theorem bPt_Y (hs : Scaled M) {t : Fin 44} (ht : t ∈ Yset M) :
    bPt M t = bVec M 0 t • aPt M t := by
  have hc := ((scaled_basics_gen M hs).2.2.2.2 t).1 (satzG_mem_Yset.1 ht)
  have ha0 := congrFun (decomp_aVec_zero M hs) t
  funext i
  simp only [bPt, aPt, Pi.smul_apply, smul_eq_mul]
  fin_cases i
  · simp only [Fin.zero_eta, Fin.isValue] at ha0 ⊢
    rw [ha0, Pi.one_apply, mul_one]
  · have h := hc.1
    simp only [cVec, Pi.sub_apply, Pi.mul_apply, sub_eq_zero] at h
    simp only [Fin.mk_one, Fin.isValue, h]
    ring
  · have h := hc.2
    simp only [cVec, Pi.sub_apply, Pi.mul_apply, sub_eq_zero] at h
    simp only [Fin.reduceFinMk, Fin.isValue, h]
    ring

omit [CharP k 2] in
theorem rowP_Y (hA : CaseA alg M) {t : Fin 44} (ht : t ∈ Yset M) :
    rowP M f t = tens2 (aPt M t) (fun l => piN M (f l) t) := by
  funext j l
  rw [rowP_apply M hA.scaled]
  exact (((pi_on_parts hA).2 (f l)).2 j (a_mul_H_mem_J M hA.scaled j (f l))).2 t ht

omit [CharP k 2] in
/-- On `Y`, with `β = b₀(s)`: `β T z_s − N z_s = β² z_s`. -/
theorem rowY_identity (hA : CaseA alg M) {t : Fin 44} (ht : t ∈ Yset M) :
    bVec M 0 t • rowTZ M f t - rowNZ M f t = (bVec M 0 t) ^ 2 • rowZ M f t := by
  rw [rowTZ, rowNZ, rowZ, rowP_Y hA ht, bPt_Y hA.scaled ht]
  funext i j l
  simp only [Pi.smul_apply, Pi.add_apply, Pi.sub_apply, tens_apply, tens2_apply, rowQ,
    smul_eq_mul]
  ring

/-! ### The bundled row model -/

/-- The row model of item 8: `V = ker tr ⊆ Γ²A ⊗ B₀` with the operators `T`, `N`, the row
evaluation `V* ≃ S`, the values `T z = b ⊗ q + a ⊗ p`, `N z = b ⊗ p` at all sites and the
pencil on `Ω`. The vectors `z = a ⊗ q`, `q`, `p` are the fixed `rowZ`, `rowQ`, `rowP`. -/
structure RowModel (hf : DiagWitness M f) where
  T : Module.End F (rowSpace F)
  N : Module.End F (rowSpace F)
  rowEval : Module.Dual F (rowSpace F) ≃ₗ[F] subP1 M (J M)
  rowEval_apply : ∀ φ s, (rowEval φ : V) s = φ ⟨rowZ M f s, rowZ_mem hf s⟩
  T_rowZ : ∀ s, (T ⟨rowZ M f s, rowZ_mem hf s⟩ : Ten3 F) =
    tens (bPt M s) (rowQ M f s) + tens (aPt M s) (rowP M f s)
  N_rowZ : ∀ s, (N ⟨rowZ M f s, rowZ_mem hf s⟩ : Ten3 F) = tens (bPt M s) (rowP M f s)
  rowZ_omega : ∀ t ∈ Om M, rowZ M f t = lam hf t • pureSq (aPt M t) (sqVec (normal M t))
  pencil_omega : ∀ (x : F), ∀ t ∈ Om M, (pencil T N x 1 ⟨rowZ M f t, rowZ_mem hf t⟩ : Ten3 F) =
    lam hf t • pureSq (x • aPt M t + bPt M t) (sqVec (normal M t))

/-- The row model built from `rowT`, `rowN`, `rowEval`. -/
def rowModel (hA : CaseA alg M) (hf : DiagWitness M f) : RowModel hf where
  T := rowT hA hf
  N := rowN hA hf
  rowEval := rowEval hA hf
  rowEval_apply := rowEval_apply hA hf
  T_rowZ := rowT_rowZ hA hf
  N_rowZ := rowN_rowZ hA hf
  rowZ_omega := fun _ ht => rowZ_omega hf ht
  pencil_omega := fun x _ ht => pencil_rowZ_omega hA hf x ht

/-- Any two row models have the same `T` and `N`. -/
theorem RowModel.T_eq (hA : CaseA alg M) {hf : DiagWitness M f} (R : RowModel hf) :
    R.T = rowT hA hf :=
  rowEnd_ext hA hf fun s => Subtype.ext (by rw [R.T_rowZ, rowT_rowZ]; rfl)

theorem RowModel.N_eq (hA : CaseA alg M) {hf : DiagWitness M f} (R : RowModel hf) :
    R.N = rowN hA hf :=
  rowEnd_ext hA hf fun s => Subtype.ext (by rw [R.N_rowZ, rowN_rowZ]; rfl)

/-- **Item 8.** -/
theorem row_model (hA : CaseA alg M) (hf : DiagWitness M f) :
    finrank F (rowSpace F) = 17 ∧ (∀ s, rowZ M f s ∈ rowSpace F) ∧
      Submodule.span F (Set.range (rowZ M f)) = rowSpace F ∧ Nonempty (RowModel hf) :=
  ⟨finrank_rowSpace, rowZ_mem hf, span_rowZ hA hf, ⟨rowModel hA hf⟩⟩

theorem exists_row_model (hA : CaseA alg M) :
    ∃ (f : Fin 3 → H M) (hf : DiagWitness M f), Nonempty (RowModel hf) := by
  obtain ⟨f, hf⟩ := diagonal_witness hA
  exact ⟨f, hf, ⟨rowModel hA hf⟩⟩

end CharTwo

end Nine


#print axioms tens_apply
#print axioms tens2_apply
#print axioms pureSq_apply
#print axioms quotMap_apply
#print axioms mem_rowSpace
#print axioms quotMap_quotSec
#print axioms quotMap_surjective
#print axioms finrank_rowSpace
#print axioms pairB_apply
#print axioms pairB_unit3
#print axioms eq_zero_of_pairB
#print axioms mem_rowSpace_of_pairB
#print axioms exists_lift
#print axioms pencil_apply
#print axioms rowZ_eq_pureSq
#print axioms rowP_apply
#print axioms coe_xOf
#print axioms pairB_rowZ
#print axioms pairB_b_rowQ
#print axioms piJ_jOf_xOf
#print axioms pairB_a_rowP
#print axioms pairB_b_rowP
#print axioms evC_apply
#print axioms evC_eq
#print axioms pairB_sum_smul
#print axioms dual_eq_of_span
#print axioms rowZ_mem
#print axioms syz_jOf
#print axioms jOf_xOf_mem_J30
#print axioms exists_xOf
#print axioms finrank_S
#print axioms range_evC
#print axioms span_rowZ
#print axioms rowEvalL_injective
#print axioms rowEvalL_pairB
#print axioms range_rowEvalL
#print axioms rowEval_apply
#print axioms rowEval_mem
#print axioms exists_rowEval_eq
#print axioms pairB_rowTZ_rowNZ_of_evC
#print axioms rowTZ_mem
#print axioms rowNZ_mem
#print axioms brent_pi_mem
#print axioms pairB_rowTZ_mem_S
#print axioms rowTZ_rowNZ_relations
#print axioms exists_rowT
#print axioms exists_rowN
#print axioms rowT_rowZ
#print axioms rowN_rowZ
#print axioms rowEnd_ext
#print axioms rowP_omega
#print axioms rowZ_omega
#print axioms rowTZ_omega
#print axioms rowNZ_omega
#print axioms pencil_rowZ_omega
#print axioms bPt_Y
#print axioms rowP_Y
#print axioms rowY_identity
#print axioms RowModel.T_eq
#print axioms RowModel.N_eq
#print axioms row_model
#print axioms exists_row_model

end YangBounds.Rigid
