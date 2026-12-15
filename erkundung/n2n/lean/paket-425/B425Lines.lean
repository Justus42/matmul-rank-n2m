module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import Mathlib

@[expose] public section

/-!
# `⟨4,2,5⟩`, step B2: polynomials on lines and a common factor

Exploration package `erkundung/n2n/lean/paket-425/`, stage 1 (outside the project stages,
not checked, no status).

Source: the reading `erkundung/opus-gegenlesung-425-b2-minoren.md`, §3 and §7, items 7, 9, 10
and 12.

## Setting

A line through `β` in direction `α` is parametrised by `s ↦ s • α + β`. For a polynomial `p` in
the variables `ξ₁, …, ξ₄` its restriction is `lineSubst α β p = p(s α + β) ∈ k[s]`. The same map
with `β` replaced by the variables `X i` of `R = k[β]` gives the "generic line in direction `α`",
a polynomial in `s` over `R`.

The reading restricts homogeneous forms to the projective line with coordinates `(s, t)`. Here the
restriction is to the affine chart `t = 1`, so that `k[s]` is a Euclidean domain. The lower bound
(reading §3.2) is proved without two combinations and without a resultant: over the fraction
field `K = Frac(k[β])` the restrictions of the whole family generate a principal ideal; if it is
the unit ideal, clearing denominators gives a nonzero polynomial `D(β)` in the ideal, which is
then evaluated at a common zero on a line; otherwise its generator gives, by Gauss's lemma for the
monic restriction of one member, a common factor over `R`, and the shear `β ↦ β − s α` turns it
into a common factor in `k[ξ]`.

## Main results

* `lineSubst_natDegree_le_and_coeff`: the restriction of `p` has degree at most
  `totalDegree p`, and its coefficient in that degree is the top homogeneous component of `p`
  at `α` (reading, item 7).
* `eval_lineSubst`: `p(s α + β)` evaluated at `s` is `p` evaluated at `s • α + β`.
* `exists_common_factor`: lower bound, reading §3.2 and items 9–11 in a different form. If one
  member has nonvanishing top component at `α`, and for every nonzero `D` there is a `β` with
  `D(β) ≠ 0` such that the line through `β` in direction `α` contains a common zero of the family,
  then the family has a common factor that is not a unit.
* `eq_C_add_sum_of_totalDegree_le_one`: a polynomial of total degree at most one is
  `c + ∑ aᵢ ξᵢ`.
-/

namespace YangBounds
namespace B425

open Polynomial

section Subst

variable {k : Type*} [Field k]

/-- Restriction of a polynomial in `σ` variables to the line `s ↦ s • a + b`, as a polynomial in
`s` over the `k`-algebra `A` of the base point. -/
noncomputable def lineSubst {σ A : Type*} [CommRing A] [Algebra k A] (a : σ → k) (b : σ → A) :
    MvPolynomial σ k →ₐ[k] A[X] :=
  MvPolynomial.aeval fun i => C (b i) + C (algebraMap k A (a i)) * X

theorem lineSubst_X {σ A : Type*} [CommRing A] [Algebra k A] (a : σ → k) (b : σ → A) (i : σ) :
    lineSubst a b (MvPolynomial.X i) = C (b i) + C (algebraMap k A (a i)) * X :=
  MvPolynomial.aeval_X _ _

theorem lineSubst_C {σ A : Type*} [CommRing A] [Algebra k A] (a : σ → k) (b : σ → A) (c : k) :
    lineSubst a b (MvPolynomial.C c) = C (algebraMap k A c) := by
  rw [lineSubst, MvPolynomial.aeval_C, Polynomial.algebraMap_apply]

/-- Degree and top coefficient of a finite product, with individual degree bounds. -/
theorem natDegree_prod_le_and_coeff {ι R : Type*} [CommSemiring R] (s : Finset ι)
    (f : ι → R[X]) (n : ι → ℕ) (h : ∀ i ∈ s, (f i).natDegree ≤ n i) :
    (∏ i ∈ s, f i).natDegree ≤ ∑ i ∈ s, n i ∧
      (∏ i ∈ s, f i).coeff (∑ i ∈ s, n i) = ∏ i ∈ s, (f i).coeff (n i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert j s hj ih =>
    have hs := ih (fun i hi => h i (Finset.mem_insert_of_mem hi))
    have hjn := h j (Finset.mem_insert_self j s)
    rw [Finset.prod_insert hj, Finset.sum_insert hj, Finset.prod_insert hj]
    refine ⟨natDegree_mul_le.trans (add_le_add hjn hs.1), ?_⟩
    rw [coeff_mul_add_eq_of_natDegree_le hjn hs.1, hs.2]

theorem natDegree_linear_le' {A : Type*} [CommRing A] (b a : A) :
    (C b + C a * X).natDegree ≤ 1 := by
  rw [add_comm]
  exact natDegree_linear_le

theorem coeff_linear_one {A : Type*} [CommRing A] (b a : A) : (C b + C a * X).coeff 1 = a := by
  simp [coeff_C, coeff_X]

/-- Restriction of a single monomial. -/
theorem lineSubst_monomial {σ A : Type*} [CommRing A] [Algebra k A] (a : σ → k) (b : σ → A)
    (d : σ →₀ ℕ) (c : k) :
    (lineSubst a b (MvPolynomial.monomial d c)).natDegree ≤ d.degree ∧
      (lineSubst a b (MvPolynomial.monomial d c)).coeff d.degree =
        algebraMap k A (c * ∏ i ∈ d.support, a i ^ d i) := by
  have hprod := natDegree_prod_le_and_coeff d.support
    (fun i => (C (b i) + C (algebraMap k A (a i)) * X) ^ d i) (fun i => d i * 1)
    (fun i _ => natDegree_pow_le_of_le _ (natDegree_linear_le' _ _))
  simp only [mul_one] at hprod
  rw [lineSubst, MvPolynomial.aeval_monomial, Polynomial.algebraMap_apply, Finsupp.prod,
    Finsupp.degree_apply]
  refine ⟨natDegree_C_mul_le _ _ |>.trans hprod.1, ?_⟩
  rw [coeff_C_mul, hprod.2, map_mul, map_prod]
  congr 1
  refine Finset.prod_congr rfl fun i _ => ?_
  have := coeff_pow_of_natDegree_le (m := d i) (natDegree_linear_le' (b i) (algebraMap k A (a i)))
  rw [mul_one, coeff_linear_one] at this
  rw [this, map_pow]

theorem lineSubst_natDegree_le_and_coeff {σ A : Type*} [CommRing A] [Algebra k A] (a : σ → k)
    (b : σ → A) (p : MvPolynomial σ k) {e : ℕ} (he : p.totalDegree ≤ e) :
    (lineSubst a b p).natDegree ≤ e ∧
      (lineSubst a b p).coeff e =
        algebraMap k A (MvPolynomial.eval a (MvPolynomial.homogeneousComponent e p)) := by
  classical
  have hdeg : ∀ d ∈ p.support, d.degree ≤ e := fun d hd =>
    (MvPolynomial.le_totalDegree hd).trans he
  have hsum : lineSubst a b p =
      ∑ d ∈ p.support, lineSubst a b (MvPolynomial.monomial d (p.coeff d)) := by
    conv_lhs => rw [← p.support_sum_monomial_coeff]
    rw [map_sum]
  rw [hsum]
  refine ⟨natDegree_sum_le_of_forall_le _ _ fun d hd =>
    (lineSubst_monomial a b d _).1.trans (hdeg d hd), ?_⟩
  rw [finsetSum_coeff, MvPolynomial.homogeneousComponent_apply, map_sum, map_sum,
    Finset.sum_filter]
  refine Finset.sum_congr rfl fun d hd => ?_
  split_ifs with hde
  · rw [← hde, (lineSubst_monomial a b d _).2, MvPolynomial.eval_monomial, Finsupp.prod]
  · exact coeff_eq_zero_of_natDegree_lt
      ((lineSubst_monomial a b d _).1.trans_lt (lt_of_le_of_ne (hdeg d hd) hde))

/-- Evaluating the restriction at `s` is evaluating at the point `s • α + β`. -/
theorem eval_lineSubst {σ : Type*} (a b : σ → k) (p : MvPolynomial σ k) (s : k) :
    (lineSubst a b p).eval s = MvPolynomial.eval (s • a + b) p := by
  have : (evalRingHom s).comp (lineSubst a b).toRingHom = MvPolynomial.eval (s • a + b) := by
    refine MvPolynomial.ringHom_ext (fun c => ?_) (fun i => ?_)
    · simp [lineSubst_C]
    · simp [lineSubst_X]
      ring
  exact congr($this p)

end Subst

section CommonFactor

variable {k : Type*} [Field k]

/-- The shear `β ↦ β + s α` on `k[β][s]` and its inverse. -/
noncomputable def shear (α : Fin 4 → k) (ε : k) :
    (MvPolynomial (Fin 4) k)[X] →+* (MvPolynomial (Fin 4) k)[X] :=
  eval₂RingHom (MvPolynomial.eval₂Hom (C.comp MvPolynomial.C)
    fun i => C (MvPolynomial.X i) + C (MvPolynomial.C (ε * α i)) * X) X

theorem shear_C_X (α : Fin 4 → k) (ε : k) (i : Fin 4) :
    shear α ε (C (MvPolynomial.X i)) = C (MvPolynomial.X i) + C (MvPolynomial.C (ε * α i)) * X := by
  simp [shear]

theorem shear_X (α : Fin 4 → k) (ε : k) : shear α ε X = X := by
  simp [shear]

theorem shear_CC (α : Fin 4 → k) (ε : k) (c : k) :
    shear α ε (C (MvPolynomial.C c)) = C (MvPolynomial.C c) := by
  simp [shear]

theorem shear_neg_comp_lineSubst (α : Fin 4 → k) :
    (shear α (-1)).comp (lineSubst α (MvPolynomial.X : Fin 4 → MvPolynomial (Fin 4) k)).toRingHom =
      C := by
  refine MvPolynomial.ringHom_ext (fun c => ?_) (fun i => ?_)
  · simp [lineSubst_C, shear_CC]
  · simp only [RingHom.coe_comp, Function.comp_apply, AlgHom.toRingHom_eq_coe, RingHom.coe_coe,
      lineSubst_X, map_add, map_mul, shear_C_X, shear_X, MvPolynomial.algebraMap_eq, shear_CC]
    simp only [map_neg, map_one, one_mul, neg_mul]
    ring

theorem shear_comp_shear_neg (α : Fin 4 → k) :
    (shear α 1).comp (shear α (-1)) = RingHom.id _ := by
  refine Polynomial.ringHom_ext (fun r => ?_) ?_
  · have : ((shear α 1).comp (shear α (-1))).comp C = (RingHom.id _).comp C := by
      refine MvPolynomial.ringHom_ext (fun c => ?_) (fun i => ?_)
      · simp [shear_CC]
      · simp only [RingHom.coe_comp, Function.comp_apply, shear_C_X, map_add, map_mul, shear_X,
          shear_CC, RingHom.id_apply]
        simp only [map_neg, map_one, one_mul, neg_mul]
        ring
    exact congr($this r)
  · simp [shear_X]

/-- **Lower bound** (reading §3.2, items 9–11, in the principal-ideal form). Let `m` be a finite
family of polynomials in `ξ₁, …, ξ₄`, with a member `m j0 ≠ 0` whose top homogeneous component does
not vanish at `α`. Suppose that for every nonzero `D(β)` there is a base point `β` with
`D(β) ≠ 0` such that the line `s ↦ s α + β` contains a common zero of the family. Then the family
has a common factor that is not a unit. -/
local notation "Rβ" => MvPolynomial (Fin 4) k
local notation "Kβ" => FractionRing (MvPolynomial (Fin 4) k)

theorem exists_common_factor {ι : Type*} [Fintype ι] (m : ι → MvPolynomial (Fin 4) k) (j0 : ι)
    (hj0 : m j0 ≠ 0) (α : Fin 4 → k)
    (htop : MvPolynomial.eval α (MvPolynomial.homogeneousComponent (m j0).totalDegree (m j0)) ≠ 0)
    (H : ∀ D : MvPolynomial (Fin 4) k, D ≠ 0 → ∃ β : Fin 4 → k, MvPolynomial.eval β D ≠ 0 ∧
      ∃ s : k, ∀ j, MvPolynomial.eval (s • α + β) (m j) = 0) :
    ∃ h : MvPolynomial (Fin 4) k, ¬ IsUnit h ∧ ∀ j, h ∣ m j := by
  classical
  set σα := lineSubst α (MvPolynomial.X : Fin 4 → Rβ)
  set F : ι → Rβ[X] := fun j => σα (m j)
  set u := MvPolynomial.eval α (MvPolynomial.homogeneousComponent (m j0).totalDegree (m j0))
  have hF0 := lineSubst_natDegree_le_and_coeff α (MvPolynomial.X : Fin 4 → Rβ) (m j0) le_rfl
  have hinj : Function.Injective (algebraMap Rβ Kβ) := IsFractionRing.injective Rβ Kβ
  -- the restriction of `m j0`, scaled to be monic
  set F0 : Rβ[X] := C (algebraMap k Rβ u⁻¹) * F j0
  have hF0m : F0.Monic := by
    refine monic_of_natDegree_le_of_coeff_eq_one (m j0).totalDegree
      ((natDegree_C_mul_le _ _).trans hF0.1) ?_
    rw [coeff_C_mul, hF0.2, ← map_mul, inv_mul_cancel₀ htop, map_one]
  set FK : ι → Kβ[X] := fun j => (F j).map (algebraMap Rβ Kβ)
  set I : Ideal Kβ[X] := Ideal.span (Set.range FK)
  by_cases hI : I = ⊤
  · -- unit ideal: a nonzero `D(β)` lies in the ideal of the restrictions
    exfalso
    have h1 : (1 : Kβ[X]) ∈ I := hI ▸ Submodule.mem_top
    obtain ⟨a, ha⟩ := (Ideal.mem_span_range_iff_exists_fun).mp h1
    have hnorm := fun j => IsLocalization.integerNormalization_spec (nonZeroDivisors Rβ) (a j)
    choose b hb hq using hnorm
    set q := fun j => IsLocalization.integerNormalization (nonZeroDivisors Rβ) (a j)
    set D : Rβ := ∏ j, b j
    have hD : D ≠ 0 := Finset.prod_ne_zero_iff.mpr fun j _ => nonZeroDivisors.ne_zero (hb j)
    have hid : ∑ j, C (∏ i ∈ Finset.univ.erase j, b i) * q j * F j = C D := by
      apply map_injective _ hinj
      simp only [Polynomial.map_sum, Polynomial.map_mul, map_C]
      have : ∀ j, C (algebraMap Rβ Kβ (∏ i ∈ Finset.univ.erase j, b i)) *
          (q j).map (algebraMap Rβ Kβ) * FK j = C (algebraMap Rβ Kβ D) * (a j * FK j) := by
        intro j
        rw [hq j, Algebra.smul_def, Polynomial.algebraMap_apply, ← mul_assoc, ← mul_assoc,
          ← C_mul, ← map_mul, Finset.prod_erase_mul _ _ (Finset.mem_univ j)]
      simp only [FK] at this
      rw [Finset.sum_congr rfl fun j _ => this j, ← Finset.mul_sum, ha, mul_one]
    obtain ⟨β, hβ, s, hs⟩ := H D hD
    set ψ : Rβ[X] →+* k := eval₂RingHom (MvPolynomial.eval β) s
    have hψ : ∀ p, ψ (σα p) = MvPolynomial.eval (s • α + β) p := by
      have : ψ.comp σα.toRingHom = MvPolynomial.eval (s • α + β) := by
        refine MvPolynomial.ringHom_ext (fun c => ?_) (fun i => ?_)
        · simp [ψ, σα, lineSubst_C]
        · simp [ψ, σα, lineSubst_X]
          ring
      exact fun p => congr($this p)
    have := congr_arg ψ hid
    rw [map_sum] at this
    simp only [map_mul, F, hψ, hs, mul_zero, Finset.sum_const_zero] at this
    exact hβ (by simpa [ψ] using this.symm)
  · -- proper ideal: its generator gives a common factor
    set g := Submodule.IsPrincipal.generator I
    have hIg : Ideal.span {g} = I := Ideal.span_singleton_generator I
    have hgF : ∀ j, g ∣ FK j := fun j => by
      rw [← Ideal.mem_span_singleton, hIg]
      exact Ideal.subset_span ⟨j, rfl⟩
    have hgu : ¬ IsUnit g := fun hu => hI (by rw [← hIg, Ideal.span_singleton_eq_top.mpr hu])
    have hgF0 : g ∣ F0.map (algebraMap Rβ Kβ) := by
      rw [Polynomial.map_mul]
      exact dvd_mul_of_dvd_right (hgF j0) _
    have hg0 : g ≠ 0 := ne_zero_of_dvd_ne_zero (hF0m.map _).ne_zero hgF0
    obtain ⟨g', hg'⟩ := IsIntegrallyClosed.eq_map_mul_C_of_dvd Kβ hF0m hgF0
    have hlc : g.leadingCoeff ≠ 0 := leadingCoeff_ne_zero.mpr hg0
    have hdeg : g.natDegree = g'.natDegree := by
      rw [← hg', natDegree_mul_C hlc, natDegree_map_eq_of_injective hinj]
    have hg'pos : 0 < g'.natDegree := by
      rw [← hdeg]
      by_contra h0
      rw [not_lt, Nat.le_zero] at h0
      have hc : g.coeff 0 ≠ 0 := by
        intro hc
        apply hg0
        rw [eq_C_of_natDegree_eq_zero h0, hc, C_0]
      exact hgu (by rw [eq_C_of_natDegree_eq_zero h0]; exact isUnit_C.mpr hc.isUnit)
    have hg'm : g'.Monic := by
      have hmap : (g'.map (algebraMap Rβ Kβ)).Monic := by
        have : g'.map (algebraMap Rβ Kβ) = g * C g.leadingCoeff⁻¹ := by
          calc g'.map (algebraMap Rβ Kβ)
              = g'.map (algebraMap Rβ Kβ) * C g.leadingCoeff * C g.leadingCoeff⁻¹ := by
                rw [mul_assoc, ← C_mul, mul_inv_cancel₀ hlc, C_1, mul_one]
            _ = g * C g.leadingCoeff⁻¹ := by rw [hg']
        rw [this, Monic, leadingCoeff_mul, leadingCoeff_C, mul_inv_cancel₀ hlc]
      exact (hinj.monic_map_iff).mpr hmap
    have hg'F : ∀ j, g' ∣ F j := fun j => by
      rw [← map_dvd_map _ hinj hg'm]
      exact (dvd_mul_right _ _).trans (hg' ▸ hgF j)
    -- undo the shear
    have hsh : ∀ j, shear α (-1) g' ∣ C (m j) := fun j => by
      have := map_dvd (shear α (-1)) (hg'F j)
      rwa [show shear α (-1) (F j) = C (m j) from congr($(shear_neg_comp_lineSubst α) (m j))]
        at this
    have hdeg0 : (shear α (-1) g').natDegree = 0 :=
      Nat.le_zero.mp ((natDegree_le_of_dvd (hsh j0) (C_ne_zero.mpr hj0)).trans
        (natDegree_C _).le)
    refine ⟨(shear α (-1) g').coeff 0, fun hu => ?_, fun j => ?_⟩
    · have hu' : IsUnit (shear α (-1) g') := by
        rw [eq_C_of_natDegree_eq_zero hdeg0]
        exact isUnit_C.mpr hu
      have : IsUnit g' := by
        have := hu'.map (shear α 1)
        rwa [show shear α 1 (shear α (-1) g') = g' from congr($(shear_comp_shear_neg α) g')]
          at this
      exact (natDegree_eq_zero_of_isUnit this ▸ hg'pos).false
    · have := map_dvd (evalRingHom 0) (hsh j)
      rw [eq_C_of_natDegree_eq_zero hdeg0] at this
      simpa using this

end CommonFactor

section DegreeOne

variable {k : Type*} [Field k]

/-- A polynomial of total degree at most one is `c + ∑ aᵢ ξᵢ`. -/
theorem eq_C_add_sum_of_totalDegree_le_one {σ : Type*} [Fintype σ] [DecidableEq σ]
    (h : MvPolynomial σ k) (hd : h.totalDegree ≤ 1) :
    h = MvPolynomial.C (h.coeff 0) +
      ∑ i, MvPolynomial.C (h.coeff (Finsupp.single i 1)) * MvPolynomial.X i := by
  ext d
  simp only [MvPolynomial.coeff_add, MvPolynomial.coeff_C, MvPolynomial.coeff_sum,
    MvPolynomial.coeff_C_mul, MvPolynomial.coeff_X']
  by_cases h0 : d = 0
  · subst h0
    simp
  rw [if_neg (Ne.symm h0), zero_add]
  by_cases hs : ∃ i, d = Finsupp.single i 1
  · obtain ⟨i, rfl⟩ := hs
    rw [Finset.sum_eq_single i]
    · simp
    · intro j _ hj
      rw [if_neg]
      · simp
      · intro hji
        exact hj (Finsupp.single_left_injective one_ne_zero hji)
    · simp
  · push_neg at hs
    rw [Finset.sum_eq_zero fun i _ => by rw [if_neg (Ne.symm (hs i)), mul_zero]]
    apply MvPolynomial.coeff_eq_zero_of_totalDegree_lt
    -- the degree of `d` is at least two
    obtain ⟨i, hi⟩ : ∃ i, d i ≠ 0 := by
      by_contra hc
      push_neg at hc
      exact h0 (Finsupp.ext hc)
    have hsum : (∑ j ∈ d.support, d j) = Finsupp.degree d := rfl
    rw [hsum]
    by_contra hle
    push_neg at hle
    have hdi : d i ≤ Finsupp.degree d := Finsupp.le_degree i d
    have hdi1 : d i = 1 := by omega
    apply hs i
    ext j
    by_cases hji : j = i
    · subst hji
      simp [hdi1]
    · rw [Finsupp.single_apply, if_neg (fun h => hji h.symm)]
      by_contra hj
      have : d i + d j ≤ Finsupp.degree d := by
        rw [Finsupp.degree_eq_sum]
        exact Finset.add_le_sum (fun _ _ => Nat.zero_le _) (Finset.mem_univ i)
          (Finset.mem_univ j) (Ne.symm hji)
      omega

theorem eval_eq_of_totalDegree_le_one {σ : Type*} [Fintype σ] [DecidableEq σ]
    (h : MvPolynomial σ k) (hd : h.totalDegree ≤ 1) (ξ : σ → k) :
    MvPolynomial.eval ξ h = h.coeff 0 + ∑ i, h.coeff (Finsupp.single i 1) * ξ i := by
  conv_lhs => rw [eq_C_add_sum_of_totalDegree_le_one h hd]
  simp

end DegreeOne

end B425
end YangBounds
