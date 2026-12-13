module

public import YangBounds.RigidCubicsM

@[expose] public section

set_option linter.unusedSimpArgs false

/-! # Profile A for ⟨3,2,9⟩: dependent linear forms (item 30, G8 case 1)

**Generic part** (`dependent_cubics`, any algebraically closed field `K` of characteristic two):
from `CubicData m μ Lf nrm Om exc reg dfc`, a linear relation `∑ dᵢ Lfᵢ = 0` and cubic
unisolvence of the points `nrm t` (`t ∈ Om`) one gets a contradiction:
* pairwise nonproportionality forces every `dᵢ ≠ 0` (`CubicData.relation_ne_zero`);
* at a point of `dfc`, `xᵢ² Lfᵢ(x) = c ≠ 0` and `∑ dᵢ Lfᵢ(x) = 0` give
  `d₀ x₁²x₂² + d₁ x₀²x₂² + d₂ x₀²x₁² = 0`, i.e. with `rᵢ² = dᵢ` the quadric
  `q(x) = r₀ x₁x₂ + r₁ x₀x₂ + r₂ x₀x₁` vanishes (characteristic two);
* `q` also vanishes at the coordinate points of `reg`, so on all of `Om` but the two exception
  points;
* a nonzero linear form `ℓ` through the (at most two) exception points makes `ℓ · q` a cubic
  vanishing on `Om`; unisolvence gives `ℓ q = 0`, so `q = 0`; but `q(m₁ + m₂) = r₀ ≠ 0`.

The quadric is written in the coordinates of `nrm` through the dual family `μ`
(`quadQ μ r = r₀ μ₁μ₂ + r₁ μ₀μ₂ + r₂ μ₀μ₁`), so no change of the cubic coordinates is needed.

**Frame part** (`dependent_cubics_frame`, `outer_cubics_independent`): with the unisolvence of
package C over the algebraic closure, the linear forms of item 29 are linearly independent. -/

noncomputable section

namespace YangBounds.Rigid

open S4BedingterAusschluss K327 Fam Fam3 Module
open Slope Slope.Brent
open Matrix

universe u v

local notation "H" => S8.f0N

/-! ## Generic part -/

section Generic

variable {K : Type u} [Field K]

/-- `a A + b B = 0` with `A, B` mutually nonproportional forces `a = b = 0`. -/
theorem eq_zero_of_two_term {A B : Fin 3 → K} (hAB : ∀ c : K, A ≠ c • B)
    (hBA : ∀ c : K, B ≠ c • A) {a b : K} (h : a • A + b • B = 0) : a = 0 ∧ b = 0 := by
  have ha : a = 0 := by
    by_contra ha
    apply hAB (-b / a)
    have e : a • A = (-b) • B := by rw [neg_smul]; exact eq_neg_of_add_eq_zero_left h
    rw [div_eq_inv_mul, ← smul_smul, ← e, smul_smul, inv_mul_cancel₀ ha, one_smul]
  refine ⟨ha, ?_⟩
  rw [ha, zero_smul, zero_add] at h
  by_contra hb
  apply hBA 0
  rw [zero_smul]
  exact (smul_eq_zero.mp h).resolve_left hb

namespace CubicData

variable {ι : Type v} {m μ Lf : Fin 3 → Fin 3 → K} {nrm : ι → Fin 3 → K}
  {Om exc reg dfc : Finset ι}

/-- Every coefficient of a nontrivial linear relation between the `Lfᵢ` is nonzero. -/
theorem relation_ne_zero (h : CubicData m μ Lf nrm Om exc reg dfc) {d : Fin 3 → K}
    (hd : ∑ i, d i • Lf i = 0) (hne : ∃ i, d i ≠ 0) (i : Fin 3) : d i ≠ 0 := by
  rw [Fin.sum_univ_three] at hd
  obtain ⟨j, hj⟩ := hne
  have h0 : d 0 ≠ 0 := by
    intro h0
    rw [h0, zero_smul, zero_add] at hd
    obtain ⟨h1, h2⟩ := eq_zero_of_two_term (h.nonprop 1 2 (by decide)) (h.nonprop 2 1 (by decide))
      hd
    fin_cases j <;> simp_all
  have h1 : d 1 ≠ 0 := by
    intro h1
    rw [h1, zero_smul, add_zero] at hd
    obtain ⟨h0', h2⟩ := eq_zero_of_two_term (h.nonprop 0 2 (by decide)) (h.nonprop 2 0 (by decide))
      hd
    exact h0 h0'
  have h2 : d 2 ≠ 0 := by
    intro h2
    rw [h2, zero_smul, add_zero] at hd
    obtain ⟨h0', h1'⟩ := eq_zero_of_two_term (h.nonprop 0 1 (by decide)) (h.nonprop 1 0 (by decide))
      hd
    exact h0 h0'
  fin_cases i
  · exact h0
  · exact h1
  · exact h2

end CubicData

/-- The quadric `r₀ x₁x₂ + r₁ x₀x₂ + r₂ x₀x₁` in the coordinates `x = rootCrd μ v`, as coefficients
of the six quadratic monomials of `v`. -/
def quadQ (μ : Fin 3 → Fin 3 → K) (r : Fin 3 → K) : Fin 6 → K :=
  r 0 • linLin (μ 1) (μ 2) + r 1 • linLin (μ 0) (μ 2) + r 2 • linLin (μ 0) (μ 1)

theorem quadMono_quadQ (μ : Fin 3 → Fin 3 → K) (r v : Fin 3 → K) :
    quadMono v ⬝ᵥ quadQ μ r = r 0 * (rootCrd μ v 1 * rootCrd μ v 2) + r 1 * (rootCrd μ v 0 * rootCrd μ v 2) +
      r 2 * (rootCrd μ v 0 * rootCrd μ v 1) := by
  simp only [quadQ, dotProduct_add, dotProduct_smul, quadMono_linLin, smul_eq_mul, rootCrd]

/-- At a point of `dfc`, the quadric of a relation `∑ dᵢ Lfᵢ = 0` (with `rᵢ² = dᵢ`) vanishes. -/
theorem quad_zero_of_def {Lf : Fin 3 → Fin 3 → K} (h2 : (2 : K) = 0) {d r x : Fin 3 → K}
    (hd : ∑ i, d i • Lf i = 0) (hr : ∀ i, r i ^ 2 = d i) {c : K} (hc : c ≠ 0)
    (hv : ∀ i, fCub Lf i x = c) :
    r 0 * (x 1 * x 2) + r 1 * (x 0 * x 2) + r 2 * (x 0 * x 1) = 0 := by
  have hsum : d 0 * (Lf 0 ⬝ᵥ x) + d 1 * (Lf 1 ⬝ᵥ x) + d 2 * (Lf 2 ⬝ᵥ x) = 0 := by
    have e := congrArg (fun w => w ⬝ᵥ x) hd
    simp only [Fin.sum_univ_three, add_dotProduct, smul_dotProduct, smul_eq_mul,
      zero_dotProduct] at e
    exact e
  have hv0 := hv 0
  have hv1 := hv 1
  have hv2 := hv 2
  simp only [fCub] at hv0 hv1 hv2
  have hr0 := hr 0
  have hr1 := hr 1
  have hr2 := hr 2
  set q := r 0 * (x 1 * x 2) + r 1 * (x 0 * x 2) + r 2 * (x 0 * x 1)
  have hqq : c * (q * q) = 0 := by
    linear_combination (c * (x 1 ^ 2 * x 2 ^ 2)) * hr0 + (c * (x 0 ^ 2 * x 2 ^ 2)) * hr1 +
      (c * (x 0 ^ 2 * x 1 ^ 2)) * hr2 - (d 0 * (x 1 ^ 2 * x 2 ^ 2)) * hv0 -
      (d 1 * (x 0 ^ 2 * x 2 ^ 2)) * hv1 - (d 2 * (x 0 ^ 2 * x 1 ^ 2)) * hv2 +
      (x 0 ^ 2 * x 1 ^ 2 * x 2 ^ 2) * hsum +
      (c * (r 0 * (x 1 * x 2) * (r 1 * (x 0 * x 2)) + r 0 * (x 1 * x 2) * (r 2 * (x 0 * x 1)) +
        r 1 * (x 0 * x 2) * (r 2 * (x 0 * x 1)))) * h2
  exact mul_self_eq_zero.mp ((mul_eq_zero.mp hqq).resolve_left hc)

/-- **Item 30 (`dependent_cubics`).** Over an algebraically closed field of characteristic two,
the data of G8 with linearly dependent `Lfᵢ` contradict cubic unisolvence of the points of
`Om`. -/
theorem dependent_cubics [IsAlgClosed K] (h2 : (2 : K) = 0) {ι : Type v}
    {m μ Lf : Fin 3 → Fin 3 → K} {nrm : ι → Fin 3 → K} {Om exc reg dfc : Finset ι}
    (h : CubicData m μ Lf nrm Om exc reg dfc) (hd : ¬ LinearIndependent K Lf)
    (hu : ∀ κ : Fin 10 → K, (∀ t ∈ Om, cubMono (nrm t) ⬝ᵥ κ = 0) → κ = 0) : False := by
  classical
  obtain ⟨d, hd0, hne⟩ := Fintype.not_linearIndependent_iff.mp hd
  have hdne := h.relation_ne_zero hd0 hne
  choose r hr using fun i => IsAlgClosed.exists_pow_nat_eq (d i) (n := 2) two_pos
  -- the quadric vanishes at the points of `reg` and `dfc`
  have hq : ∀ t, t ∈ reg ∨ t ∈ dfc → quadMono (nrm t) ⬝ᵥ quadQ μ r = 0 := by
    intro t ht
    rw [quadMono_quadQ]
    rcases ht with ht | ht
    · obtain ⟨i, -, hi⟩ := h.reg_coord t ht
      fin_cases i
      · rw [hi 1 (by decide), hi 2 (by decide)]; ring
      · rw [hi 0 (by decide), hi 2 (by decide)]; ring
      · rw [hi 0 (by decide), hi 1 (by decide)]; ring
    · obtain ⟨c, hc, hv⟩ := h.def_val t ht
      exact quad_zero_of_def h2 hd0 hr hc hv
  -- a nonzero linear form through the exception points
  have hW : Submodule.span K ((exc.image nrm : Finset (Fin 3 → K)) : Set (Fin 3 → K)) ≠ ⊤ := by
    intro htop
    have h1 := finrank_span_finset_le_card (R := K) (exc.image nrm)
    rw [Set.finrank, htop, finrank_top, Module.finrank_fin_fun] at h1
    have h3 := Finset.card_image_le (s := exc) (f := nrm)
    rw [h.card_exc] at h3
    omega
  obtain ⟨ℓ, hℓ0, hℓ⟩ := exists_dot_zero_of_ne_top hW
  -- `ℓ q` vanishes on `Om`
  have hκ := hu (mulLin ℓ (quadQ μ r)) fun t ht => by
    rw [cubMono_mulLin]
    rcases h.cover t ht with he | hr' | h'
    · rw [hℓ _ (Submodule.subset_span (Finset.mem_coe.mpr (Finset.mem_image_of_mem nrm he))),
        zero_mul]
    · rw [hq t (Or.inl hr'), mul_zero]
    · rw [hq t (Or.inr h'), mul_zero]
  have hq0 := mulLin_eq_zero hℓ0 hκ
  -- but `q(m₁ + m₂) = r₀ ≠ 0`
  have hev := quadMono_quadQ μ r (m 1 + m 2)
  rw [hq0, dotProduct_zero] at hev
  have x0 : rootCrd μ (m 1 + m 2) 0 = 0 := by simp [rootCrd, dotProduct_add, h.basis.dual]
  have x1 : rootCrd μ (m 1 + m 2) 1 = 1 := by simp [rootCrd, dotProduct_add, h.basis.dual]
  have x2 : rootCrd μ (m 1 + m 2) 2 = 1 := by simp [rootCrd, dotProduct_add, h.basis.dual]
  rw [x0, x1, x2] at hev
  have hr0 : r 0 = 0 := by linear_combination -hev
  apply hdne 0
  rw [← hr 0, hr0, zero_pow two_ne_zero]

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

/-- Item 30 in the frame: for any data of G8 at the normals of `Ω` over the algebraic closure,
the linear forms are linearly independent (cubic unisolvence of package C). -/
theorem dependent_cubics_frame (hA : CaseA alg M) (hf : DiagWitness M f)
    {m μ Lf : Fin 3 → Fin 3 → E} {exc reg dfc : Finset (Fin 44)}
    (h : CubicData m μ Lf (fun t => liftV (normal M t)) (Om M) exc reg dfc) :
    LinearIndependent E Lf := by
  by_contra hd
  exact dependent_cubics two_eq_zero_closure h hd fun κ hκ => cub_unisolvent_map hA hf E κ hκ

/-- Items 29 and 30 together: the data of G8 with linearly independent linear forms. -/
theorem outer_cubics_independent (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) {k₀ : rowSpace F}
    (hk : k₀ ≠ 0) (hG : G0 hA hf k₀) :
    CubicData (rootM hA hf E₁ E₂ k₀) (rootMu hA hf E₁ E₂ k₀) (linF hA hf E₁ E₂ k₀)
        (fun t => liftV (normal M t)) (Om M) (excSet hA hf) (regSet hA hf) (defSet hA hf) ∧
      LinearIndependent E (linF hA hf E₁ E₂ k₀) := by
  have h := outer_cubics hA hf h₁ h₂ h12 hk hG
  exact ⟨h, dependent_cubics_frame hA hf h⟩

/-- Items 29 and 30 in the form of the plan. -/
theorem outer_cubics_independent_exists (hA : CaseA alg M) (hf : DiagWitness M f) :
    ∃ m μ Lf : Fin 3 → Fin 3 → AlgebraicClosure (RatFunc k),
      CubicData m μ Lf (fun t => liftV (normal M t)) (Om M) (excSet hA hf) (regSet hA hf)
        (defSet hA hf) ∧ LinearIndependent (AlgebraicClosure (RatFunc k)) Lf := by
  obtain ⟨m, μ, Lf, h⟩ := outer_cubics_exists hA hf
  exact ⟨m, μ, Lf, h, dependent_cubics_frame hA hf h⟩

end CharTwo

end Nine

end YangBounds.Rigid

#print axioms YangBounds.Rigid.eq_zero_of_two_term
#print axioms YangBounds.Rigid.CubicData.relation_ne_zero
#print axioms YangBounds.Rigid.quadMono_quadQ
#print axioms YangBounds.Rigid.quad_zero_of_def
#print axioms YangBounds.Rigid.dependent_cubics
#print axioms YangBounds.Rigid.dependent_cubics_frame
#print axioms YangBounds.Rigid.outer_cubics_independent
#print axioms YangBounds.Rigid.outer_cubics_independent_exists
