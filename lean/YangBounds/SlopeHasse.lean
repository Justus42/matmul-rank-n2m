module

public import YangBounds.SlopeFiberK52
public import Mathlib.RingTheory.PowerSeries.Inverse

@[expose] public section

/-! # The second Hasse derivative and the second Brent error in every characteristic

The parameter derivation of `SlopeBrentMoving` is applied twice in `differentiated_second`,
which produces the factor `2` in `2 • brentQ j = -brentU j'`. Here the second Hasse derivative
replaces the second application, and the factor disappears. -/

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open R328 (Dsp Gmap cLam Usp)
open scoped BigOperators

universe u

section Hasse

variable {k : Type u} [Field k]

local notation "F" => RatFunc k

/-- The shift `p ↦ p(z + ε)` from polynomials to power series in `ε` over `F`. -/
def shiftPolynomial (k : Type u) [Field k] : Polynomial k →+* PowerSeries (RatFunc k) :=
  Polynomial.eval₂RingHom (PowerSeries.C.comp (algebraMap k (RatFunc k)))
    (PowerSeries.C (z k) + PowerSeries.X)

theorem constantCoeff_shiftPolynomial (p : Polynomial k) :
    PowerSeries.constantCoeff (shiftPolynomial k p) = algebraMap (Polynomial k) F p := by
  have h : PowerSeries.constantCoeff.comp (shiftPolynomial k) =
      algebraMap (Polynomial k) F := by
    apply Polynomial.ringHom_ext
    · intro a
      simp [shiftPolynomial, RatFunc.algebraMap_C, RatFunc.algebraMap_eq_C]
    · simp [shiftPolynomial, z, RatFunc.algebraMap_X]
  exact RingHom.congr_fun h p

theorem shiftPolynomial_isUnit (p : nonZeroDivisors (Polynomial k)) :
    IsUnit (shiftPolynomial k p) := by
  rw [PowerSeries.isUnit_iff_constantCoeff, constantCoeff_shiftPolynomial]
  exact isUnit_iff_ne_zero.mpr (IsFractionRing.to_map_ne_zero_of_mem_nonZeroDivisors p.2)

/-- The shift `f ↦ f(z + ε)` on rational functions. -/
def shiftRatFunc (k : Type u) [Field k] : RatFunc k →+* PowerSeries (RatFunc k) :=
  IsLocalization.lift (M := nonZeroDivisors (Polynomial k)) (shiftPolynomial_isUnit (k := k))

private theorem shiftRatFunc_algebraMap (p : Polynomial k) :
    shiftRatFunc k (algebraMap (Polynomial k) F p) = shiftPolynomial k p :=
  IsLocalization.lift_eq _ p

private theorem shiftRatFunc_const (c : k) :
    shiftRatFunc k (algebraMap k F c) = PowerSeries.C (algebraMap k F c) := by
  have he : algebraMap k F c = algebraMap (Polynomial k) F (Polynomial.C c) := by
    rw [RatFunc.algebraMap_C, RatFunc.algebraMap_eq_C]
  rw [he, shiftRatFunc_algebraMap]
  simp [shiftPolynomial, RatFunc.algebraMap_C, RatFunc.algebraMap_eq_C]

private theorem shiftRatFunc_z :
    shiftRatFunc k (z k) = PowerSeries.C (z k) + PowerSeries.X := by
  have he : z k = algebraMap (Polynomial k) F Polynomial.X := RatFunc.algebraMap_X.symm
  rw [he, shiftRatFunc_algebraMap]
  simp [shiftPolynomial, ← he]

private theorem constantCoeff_shiftRatFunc (f : F) :
    PowerSeries.constantCoeff (shiftRatFunc k f) = f := by
  have h : PowerSeries.constantCoeff.comp (shiftRatFunc k) = RingHom.id F := by
    apply IsLocalization.ringHom_ext (nonZeroDivisors (Polynomial k))
    refine RingHom.ext fun p => ?_
    simp [shiftRatFunc_algebraMap, constantCoeff_shiftPolynomial]
  exact RingHom.congr_fun h f

/-- The `n`-th Hasse derivative with respect to `z`, as the `n`-th coefficient of the shift. -/
def hasse (k : Type u) [Field k] (n : ℕ) (f : RatFunc k) : RatFunc k :=
  PowerSeries.coeff n (shiftRatFunc k f)

private theorem hasse_zero (f : F) : hasse k 0 f = f := by
  rw [hasse, PowerSeries.coeff_zero_eq_constantCoeff_apply, constantCoeff_shiftRatFunc]

private theorem hasse_one_mul (f g : F) :
    hasse k 1 (f * g) = f * hasse k 1 g + g * hasse k 1 f := by
  have h0 (x : F) : PowerSeries.coeff 0 (shiftRatFunc k x) = x := hasse_zero x
  simp only [hasse, map_mul, PowerSeries.coeff_mul,
    Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk, Finset.sum_range_succ,
    Finset.sum_range_zero, h0]
  simp only [Nat.sub_zero, zero_add]
  ring

private theorem hasse_two_mul (f g : F) :
    hasse k 2 (f * g) = hasse k 2 f * g + hasse k 1 f * hasse k 1 g + f * hasse k 2 g := by
  have h0 (x : F) : PowerSeries.coeff 0 (shiftRatFunc k x) = x := hasse_zero x
  simp only [hasse, map_mul, PowerSeries.coeff_mul,
    Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk, Finset.sum_range_succ,
    Finset.sum_range_zero]
  norm_num [h0]
  ring

private theorem hasse_const_mul (n : ℕ) (c : k) (f : F) :
    hasse k n (algebraMap k F c * f) = algebraMap k F c * hasse k n f := by
  simp only [hasse, map_mul, shiftRatFunc_const, PowerSeries.coeff_C_mul]

/-- The `n`-th Hasse derivative as a `k`-linear map. -/
def hasseLinear (k : Type u) [Field k] (n : ℕ) : RatFunc k →ₗ[k] RatFunc k where
  toFun := hasse k n
  map_add' f g := by simp only [hasse, map_add]
  map_smul' c f := by
    simp only [Algebra.smul_def, RingHom.id_apply, hasse_const_mul]

/-- The first Hasse derivative is a derivation. -/
def hasseDerivation (k : Type u) [Field k] : Derivation k (RatFunc k) (RatFunc k) :=
  Derivation.mk' (hasseLinear k 1) (fun f g => by
    change hasse k 1 (f * g) = f * hasse k 1 g + g * hasse k 1 f
    exact hasse_one_mul f g)

/-- The first and the second Hasse derivative on `k(z)` with the Leibniz rule of second order.
No assumption on the characteristic of `k`. -/
theorem exists_hasse_pair (k : Type u) [Field k] :
    ∃ (D₁ : Derivation k (RatFunc k) (RatFunc k)) (D₂ : RatFunc k →ₗ[k] RatFunc k),
      D₁ (z k) = 1 ∧ D₂ (z k) = 0 ∧
      ∀ f g, D₂ (f * g) = D₂ f * g + D₁ f * D₁ g + f * D₂ g := by
  refine ⟨hasseDerivation k, hasseLinear k 2, ?_, ?_, ?_⟩
  · change hasse k 1 (z k) = 1
    simp [hasse, shiftRatFunc_z]
  · change hasse k 2 (z k) = 0
    simp [hasse, shiftRatFunc_z, PowerSeries.coeff_X]
  · intro f g
    exact hasse_two_mul f g

end Hasse

section Moving

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r} {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "Tuple" => (Fin 3 → Fin m → F)
local notation "J" => S4BedingterAusschluss.Jspace

/-- Apply a `k`-linear map to each entry of a coefficient tuple. -/
def dotL (D : RatFunc k →ₗ[k] RatFunc k) (H : Fin m → RatFunc k) : Fin m → RatFunc k :=
  fun j => D (H j)

/-- The value `Σᵢ Aᵢ(z) Q(ξᵢ)`, as `unscaledValue` in `SlopeBrentMoving`. -/
def jetValue (alg : BilinearAlgorithm k 3 2 m r) (ξ : Fin 3 → Fin m → RatFunc k) :
    Fin r → RatFunc k :=
  ∑ i, shearedA alg i * Q alg (ξ i)

/-- The first jet `Σᵢ (Bᵢ Q(ξᵢ) − Aᵢ(z) p(ξᵢ))`, as `unscaledFirst` in `SlopeBrentMoving`. -/
def jetFirst (alg : BilinearAlgorithm k 3 2 m r) (ξ : Fin 3 → Fin m → RatFunc k) :
    Fin r → RatFunc k :=
  ∑ i, (Bcoeff alg i * Q alg (ξ i) - shearedA alg i * pLinear alg (ξ i))

private theorem second_one (D₁ : Derivation k F F) (D₂ : F →ₗ[k] F)
    (hL : ∀ f g : F, D₂ (f * g) = D₂ f * g + D₁ f * D₁ g + f * D₂ g) :
    D₂ 1 = 0 := by
  have h := hL 1 1
  rw [mul_one, Derivation.map_one_eq_zero, mul_zero, add_zero, mul_one, one_mul] at h
  linear_combination -h

private theorem second_algebraMap (D₁ : Derivation k F F) (D₂ : F →ₗ[k] F)
    (hL : ∀ f g : F, D₂ (f * g) = D₂ f * g + D₁ f * D₁ g + f * D₂ g) (c : k) :
    D₂ (algebraMap k F c) = 0 := by
  rw [Algebra.algebraMap_eq_smul_one, map_smul, second_one D₁ D₂ hL, smul_zero]

private theorem second_fixed_beta (D₁ : Derivation k F F) (D₂ : F →ₗ[k] F)
    (hL : ∀ f g : F, D₂ (f * g) = D₂ f * g + D₁ f * D₁ g + f * D₂ g)
    (f : Fin m → V) (hf : ∀ j t, ∃ c : k, f j t = algebraMap k F c)
    (H : Fin m → F) (t : Fin r) :
    D₂ (Fintype.linearCombination F f H t) = Fintype.linearCombination F f (dotL D₂ H) t := by
  simp only [Fintype.linearCombination_apply, Finset.sum_apply, Pi.smul_apply, smul_eq_mul,
    map_sum, dotL]
  apply Finset.sum_congr rfl
  intro j _
  obtain ⟨c, hc⟩ := hf j t
  rw [hL, hc, second_algebraMap D₁ D₂ hL, D₁.map_algebraMap]
  ring

private theorem p_second (D₁ : Derivation k F F) (D₂ : F →ₗ[k] F)
    (hL : ∀ f g : F, D₂ (f * g) = D₂ f * g + D₁ f * D₁ g + f * D₂ g) (H : Fin m → F) (t : Fin r) :
    D₂ (pLinear alg H t) = pLinear alg (dotL D₂ H) t :=
  second_fixed_beta D₁ D₂ hL (pCoeff alg) (fun _ _ => ⟨_, rfl⟩) H t

private theorem q_second (D₁ : Derivation k F F) (D₂ : F →ₗ[k] F)
    (hL : ∀ f g : F, D₂ (f * g) = D₂ f * g + D₁ f * D₁ g + f * D₂ g) (H : Fin m → F) (t : Fin r) :
    D₂ (Fintype.linearCombination F (qCoeff alg) H t) =
      Fintype.linearCombination F (qCoeff alg) (dotL D₂ H) t :=
  second_fixed_beta D₁ D₂ hL (qCoeff alg) (fun _ _ => ⟨_, rfl⟩) H t

private theorem fixed_beta_derivative (D : Derivation k F F) (f : Fin m → V)
    (hf : ∀ j t, D (f j t) = 0) (H : Fin m → F) (t : Fin r) :
    D (Fintype.linearCombination F f H t) = Fintype.linearCombination F f (dot D H) t := by
  simp only [Fintype.linearCombination_apply, Finset.sum_apply, Pi.smul_apply, smul_eq_mul,
    map_sum, Derivation.leibniz, hf, mul_zero, add_zero, dot, mul_comm]

private theorem p_derivative (D : Derivation k F F) (H : Fin m → F) (t : Fin r) :
    D (pLinear alg H t) = pLinear alg (dot D H) t :=
  fixed_beta_derivative D (pCoeff alg) (fun _ _ => D.map_algebraMap _) H t

private theorem Q_derivative (D : Derivation k F F) (hz : D (z k) = 1)
    (H : Fin m → F) (t : Fin r) :
    D (Q alg H t) = Q alg (dot D H) t - pLinear alg H t := by
  simp only [Q, LinearMap.sub_apply, LinearMap.smul_apply, Pi.sub_apply, Pi.smul_apply,
    smul_eq_mul, map_sub, Derivation.leibniz, hz, mul_one, p_derivative D,
    fixed_beta_derivative D (qCoeff alg) (fun _ _ => D.map_algebraMap _)]
  ring

private theorem alpha_parameter_derivative (D : Derivation k F F) (hz : D (z k) = 1)
    (i : Fin 3) (t : Fin r) : D (shearedA alg i t) = Bcoeff alg i t := by
  simp only [shearedA, Acoeff, Bcoeff, map_add, Derivation.leibniz, D.map_algebraMap, hz,
    smul_eq_mul, mul_zero, mul_one, zero_add]

private theorem Q_second (D₁ : Derivation k F F) (D₂ : F →ₗ[k] F) (hz : D₁ (z k) = 1)
    (hz₂ : D₂ (z k) = 0) (hL : ∀ f g : F, D₂ (f * g) = D₂ f * g + D₁ f * D₁ g + f * D₂ g)
    (H : Fin m → F) (t : Fin r) :
    D₂ (Q alg H t) = Q alg (dotL D₂ H) t - pLinear alg (dot D₁ H) t := by
  simp only [Q, LinearMap.sub_apply, LinearMap.smul_apply, Pi.sub_apply, Pi.smul_apply,
    smul_eq_mul, map_sub, hL, hz, hz₂, one_mul, zero_mul, zero_add, p_derivative D₁,
    p_second D₁ D₂ hL, q_second D₁ D₂ hL]
  ring

private theorem alpha_second (D₁ : Derivation k F F) (D₂ : F →ₗ[k] F) (hz : D₁ (z k) = 1)
    (hz₂ : D₂ (z k) = 0) (hL : ∀ f g : F, D₂ (f * g) = D₂ f * g + D₁ f * D₁ g + f * D₂ g)
    (i : Fin 3) (t : Fin r) : D₂ (shearedA alg i t) = 0 := by
  simp only [shearedA, Acoeff, Bcoeff, map_add, hL, second_algebraMap D₁ D₂ hL,
    D₁.map_algebraMap, hz₂, hz]
  ring

private theorem total_value (D : Derivation k F F) (hz : D (z k) = 1) (ξ : Tuple) (t : Fin r) :
    D (jetValue alg ξ t) =
      jetFirst alg ξ t + jetValue alg (fun i => dot D (ξ i)) t := by
  simp only [jetValue, jetFirst, Finset.sum_apply, Pi.mul_apply, Pi.sub_apply, map_sum,
    Derivation.leibniz, smul_eq_mul, alpha_parameter_derivative D hz, Q_derivative D hz,
    ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  ring

/-- The second Hasse derivative of the value: (H2) of the Fable answer, before normalization. -/
theorem total_second (D₁ : Derivation k F F) (D₂ : F →ₗ[k] F) (hz : D₁ (z k) = 1)
    (hz₂ : D₂ (z k) = 0) (hL : ∀ f g : F, D₂ (f * g) = D₂ f * g + D₁ f * D₁ g + f * D₂ g)
    (ξ : Tuple) (t : Fin r) :
    D₂ (jetValue alg ξ t) =
      jetValue alg (fun i => dotL D₂ (ξ i)) t + jetFirst alg (fun i => dot D₁ (ξ i)) t -
        ∑ i, Bcoeff alg i t * pLinear alg (ξ i) t := by
  simp only [jetValue, jetFirst, Finset.sum_apply, Pi.mul_apply, Pi.sub_apply, map_sum, hL,
    alpha_second D₁ D₂ hz hz₂ hL, alpha_parameter_derivative D₁ hz, Q_derivative D₁ hz,
    Q_second D₁ D₂ hz hz₂ hL, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  ring

private theorem a_scaled (hm : Moves alg M) (i : Fin 3) (t : Fin r) :
    shearedA alg 0 t * aVec M i t = shearedA alg i t := by
  rw [hm.a_eq, mul_comm, div_mul_cancel₀ _ (hm.a0_ne_zero t)]

private theorem b_scaled (hm : Moves alg M) (i : Fin 3) (t : Fin r) :
    shearedA alg 0 t * bVec M i t = Bcoeff alg i t := by
  rw [hm.b_eq, mul_comm, div_mul_cancel₀ _ (hm.a0_ne_zero t)]

private theorem sum_normalized (hm : Moves alg M) (ξ : Tuple) :
    jetValue alg ξ = shearedA alg 0 * (∑ i, aVec M i * Q alg (ξ i)) := by
  funext t
  simp only [jetValue, Finset.sum_apply, Pi.mul_apply, Finset.mul_sum, ← mul_assoc, a_scaled hm]

private theorem sum_zero_iff (hm : Moves alg M) (ξ : Tuple) :
    jetValue alg ξ = 0 ↔ (∑ i, aVec M i * Q alg (ξ i)) = 0 := by
  rw [sum_normalized hm]
  refine ⟨?_, fun h => by rw [h, mul_zero]⟩
  intro h
  funext t
  exact (mul_eq_zero.mp (congrFun h t)).resolve_left (hm.a0_ne_zero t)

private theorem sum_syzygy (hs : Scaled M) (j : Fin 3 → V) :
    (∑ i, aVec M i * j i) = syzMap M j := by
  rw [Fin.sum_univ_three, syzMap_apply, decomp_aVec_zero M hs, one_mul]

private theorem pi_coordinates (hm : Moves alg M) (j : J30 M) (ξ : Tuple)
    (hξ : ∀ i, Q alg (ξ i) = (j : Fin 3 → V) i) (i : Fin 3) :
    piSyzygy M i j = pLinear alg (ξ i) := by
  have he : (⟨(j : Fin 3 → V) i, ((mem_J30 M).mp j.2).1 i⟩ : J M) =
      ⟨Q alg (ξ i), hm.Q_mem (ξ i)⟩ := Subtype.ext (hξ i).symm
  change piJ M ⟨(j : Fin 3 → V) i, _⟩ = _
  rw [he]
  exact (moving_frame_coordinates hm).2.2.2.1 (ξ i)

private theorem first_normalized (hm : Moves alg M) (j : J30 M) (ξ : Tuple)
    (hξ : ∀ i, Q alg (ξ i) = (j : Fin 3 → V) i) :
    jetFirst alg ξ = -shearedA alg 0 * brentU M j := by
  rw [brentU_apply, Theta_apply, ← Finset.sum_sub_distrib]
  funext t
  simp only [Pi.mul_apply, Pi.neg_apply, Finset.mul_sum, Finset.sum_apply, Pi.sub_apply,
    jetFirst, pi_coordinates hm j ξ hξ, hξ]
  apply Finset.sum_congr rfl
  intro i _
  rw [← a_scaled hm i t, ← b_scaled hm i t]
  ring

private theorem second_normalized (hm : Moves alg M) (j : J30 M) (ξ : Tuple)
    (hξ : ∀ i, Q alg (ξ i) = (j : Fin 3 → V) i) (t : Fin r) :
    (∑ i, Bcoeff alg i t * pLinear alg (ξ i) t) = shearedA alg 0 t * brentQ M j t := by
  simp only [brentQ_apply, Finset.sum_apply, Pi.mul_apply, pi_coordinates hm j ξ hξ,
    Finset.mul_sum, ← mul_assoc, b_scaled hm]

private theorem syzygy_coordinates (hm : Moves alg M) (j : J30 M) :
    ∃ ξ : Tuple, ∀ i, Q alg (ξ i) = (j : Fin 3 → V) i := by
  have hrange := (moving_frame_coordinates hm).2.2.1
  have hex (i : Fin 3) : ∃ ξi, Q alg ξi = (j : Fin 3 → V) i :=
    LinearMap.mem_range.mp (hrange.symm ▸ ((mem_J30 M).mp j.2).1 i)
  choose ξ hξ using hex
  exact ⟨ξ, hξ⟩

private theorem moving_scaled (hm : Moves alg M) : Scaled M := by
  intro t
  change aVec M 0 t = 1
  rw [hm.a_eq, div_self (hm.a0_ne_zero t)]

private theorem second_mem_U (hs : Scaled M) {u w : V} (h : (u, w) ∈ Dsp M)
    (hu : u = 0) : w ∈ R328.Usp M := by
  obtain ⟨hK, hY⟩ := Submodule.mem_inf.mp h
  refine ⟨hK.2, mem_KOn.mpr ?_⟩
  intro t ht
  have htY : t ∈ Yset M :=
    ((scaled_basics_gen M hs).2.2.2.1 t).elim satzG_mem_Yset.mpr
      (fun he => (ht (satzG_mem_Om.mpr he)).elim)
  have he : onSet (Yset M) (Gmap M (u, w)) = 0 := hY
  have ht' := congrFun he t
  simpa [onSet_apply, htY, R328.Gmap_apply, hu] using ht'

/-- (H2′) of the Fable answer: on the kernel of the first Brent error, the second error is
a combination `Σᵢ aᵢ Q(ξᵢ^[2])` minus a first error. No assumption on the characteristic. -/
theorem second_hasse_relation (hm : Moves alg M)
    (D₁ : Derivation k F F) (D₂ : F →ₗ[k] F) (hz : D₁ (z k) = 1)
    (hz₂ : D₂ (z k) = 0) (hL : ∀ f g : F, D₂ (f * g) = D₂ f * g + D₁ f * D₁ g + f * D₂ g)
    (j : J30 M) (ξ : Tuple) (hξ : ∀ i, Q alg (ξ i) = (j : Fin 3 → V) i)
    (hu : brentU M j = 0) :
    ∃ j' : J30 M, (∀ i, (j' : Fin 3 → V) i = Q alg (dot D₁ (ξ i))) ∧
      brentQ M j = (∑ i, aVec M i * Q alg (dotL D₂ (ξ i))) - brentU M j' := by
  let ξ' : Tuple := fun i => dot D₁ (ξ i)
  let ξ'' : Tuple := fun i => dotL D₂ (ξ i)
  have hval : jetValue alg ξ = 0 := (sum_zero_iff hm ξ).2 (by
    simp only [hξ, sum_syzygy (moving_scaled hm), syzMap_apply, ((mem_J30 M).mp j.2).2])
  have hfirst : jetFirst alg ξ = 0 := by
    rw [first_normalized hm j ξ hξ, hu, mul_zero]
  have hval' : jetValue alg ξ' = 0 := by
    funext t
    have h := total_value (alg := alg) D₁ hz ξ t
    rw [hval, hfirst, Pi.zero_apply, map_zero, zero_add] at h
    exact h.symm
  have hsum : (∑ i, aVec M i * Q alg (ξ' i)) = 0 := (sum_zero_iff hm ξ').1 hval'
  let j' : J30 M := ⟨fun i => Q alg (ξ' i),
    (mem_J30 M).2 ⟨fun i => hm.Q_mem (ξ' i), by
      rwa [sum_syzygy (moving_scaled hm), syzMap_apply] at hsum⟩⟩
  refine ⟨j', fun _ => rfl, ?_⟩
  funext t
  have h := total_second (alg := alg) D₁ D₂ hz hz₂ hL ξ t
  change _ = jetValue alg ξ'' t + jetFirst alg ξ' t - _ at h
  rw [hval, Pi.zero_apply, map_zero, sum_normalized hm ξ'',
    first_normalized hm j' ξ' (fun _ => rfl), second_normalized hm j ξ hξ t] at h
  simp only [Pi.mul_apply, Pi.neg_apply] at h
  have hcancel : shearedA alg 0 t *
      (brentQ M j t - ((∑ i, aVec M i * Q alg (ξ'' i)) t - brentU M j' t)) = 0 := by
    linear_combination h
  rw [Pi.sub_apply]
  exact sub_eq_zero.mp ((mul_eq_zero.mp hcancel).resolve_left (hm.a0_ne_zero t))

/-- T-17′. The second Brent error on the kernel of the first lies in `S ⊓ U`,
without an assumption on the characteristic. -/
theorem moving_second_brent_range' (hm : Moves alg M) (hs : Scaled M) :
    (LinearMap.ker (brentU M)).map (brentQ M) ≤ subP1 M (J M) ⊓ R328.Usp M := by
  obtain ⟨D₁, D₂, hz, hz₂, hL⟩ := exists_hasse_pair k
  rintro _ ⟨j, hu, rfl⟩
  obtain ⟨ξ, hξ⟩ := syzygy_coordinates hm j
  obtain ⟨j', -, hrel⟩ := second_hasse_relation hm D₁ D₂ hz hz₂ hL j ξ hξ hu
  refine ⟨?_, second_mem_U hs (brent_pair_mem M hs j) hu⟩
  rw [hrel]
  refine (subP1 M (J M)).sub_mem ?_ (moving_brent_range hm (LinearMap.mem_range_self _ j'))
  rw [Fin.sum_univ_three, decomp_aVec_zero M (moving_scaled hm), one_mul]
  exact Submodule.add_mem_sup
    (Submodule.add_mem_sup (hm.Q_mem _) ⟨_, hm.Q_mem _, rfl⟩) ⟨_, hm.Q_mem _, rfl⟩

end Moving

section Fixed

variable {K : Type u} [Field K] {m r : ℕ}
variable (M : BilinearAlgorithm K 3 2 m r)
local notation "V" => (Fin r → K)
local notation "J" => S4BedingterAusschluss.Jspace
local notation "H" => S8.f0N

private theorem zero_d_inf_eq_bot (hs : Scaled M) (hd : d M = 0) :
    subP1 M (J M) ⊓ L0 M = ⊥ := by
  have he := finrank_S_inf_L0 M hs
  rw [hd] at he
  exact Submodule.finrank_eq_zero.mp (by exact_mod_cast he)

/-- `hInf` from the proof of `usp_le_g`: at zero defect, `S` and `U` meet only in zero. -/
theorem zero_d_S_inf_Usp (hs : Scaled M) (hf : FiberProp M) (hd : d M = 0) :
    subP1 M (J M) ⊓ Usp M = ⊥ := by
  have hOm := zero_d_omega_le_Kpp M hs hf hd
  have hUL : Usp M ≤ L0 M := by
    intro w hw
    refine ⟨hw.1, hOm (mem_KOn.mpr ?_)⟩
    intro t ht
    change bVec M 0 t * w t = 0
    rw [mem_KOn.mp hw.2 t ht, mul_zero]
  apply le_bot_iff.mp
  rw [← zero_d_inf_eq_bot M hs hd]
  exact inf_le_inf_left _ hUL

private theorem first_direction_zero (hs : Scaled M) (hu : brentU M = 0)
    (l : Fin 2 → K) : directionalU M l = 0 := by
  ext h : 1
  have hz := congrArg Prod.fst (directional_factor M hs l h)
  simpa [hu, directionalF] using hz

/-- The equation `hz` from the proof of `c_square_mem_usp`: for `h ∈ V₀` with `psi h = 0`,
the second directional error along `l = (1, 0)` at `a₁h` is `c₁² h`. It needs only `brentU = 0`. -/
theorem directional_square_eq (hs : Scaled M) (hu : brentU M = 0)
    (h : H M) (hV0 : (h : V) ∈ V0 M) (hE : psi M h = 0) :
    directionalW M ![1, 0] (Submodule.inclusion (f0N_le_HLambda M ![1, 0])
        ⟨aVec M 1 * (h : V), ((famV0_mem_V0 M).mp hV0).2.1⟩) =
      cVec M 1 * cVec M 1 * (h : V) := by
  let l : Fin 2 → K := ![1, 0]
  let h' : H M := ⟨aVec M 1 * (h : V), ((famV0_mem_V0 M).mp hV0).2.1⟩
  have hl : R328.lVec M l = aVec M 1 := by simp [R328.lVec, l]
  have hc : cLam M l = cVec M 1 := by simp [cLam, l]
  have hu' := first_direction_zero M hs hu l
  have hπ : piAlong M l (Submodule.inclusion (f0N_le_HLambda M l) h) = R328.piN M h' := by
    change piJ M _ = piJ M _
    congr 1
    apply Subtype.ext
    change R328.lVec M l * (h : V) = aVec M 1 * (h : V)
    rw [hl]
  have hU : directionalU M l (Submodule.inclusion (f0N_le_HLambda M l) h) = 0 := by
    rw [hu']; rfl
  change piAlong M l (Submodule.inclusion (f0N_le_HLambda M l) h) - R328.lVec M l * R328.piN M h +
    cLam M l * (h : V) = 0 at hU
  rw [hπ, hl, hc] at hU
  have hC : cVec M 1 * (R328.piN M h + bVec M 0 * (h : V)) = 0 := by
    funext t
    by_cases ht : t ∈ Om M
    · have hAt := congrFun hE t
      change onSet (Om M) (R328.piN M h + bVec M 0 * (h : V)) t = 0 at hAt
      rw [onSet_apply, ite_eq_left ht] at hAt
      rw [Pi.mul_apply, hAt, mul_zero, Pi.zero_apply]
    · have hy := (R328.fas_mem_Y_or_Om M hs t).resolve_right ht
      have hAt := ((scaled_basics_gen M hs).2.2.2.2 t).mp (satzG_mem_Yset.mp hy)
      rw [Pi.mul_apply, hAt.1, zero_mul, Pi.zero_apply]
  have hD := (directional_d2 M hs l (Submodule.inclusion (f0N_le_HLambda M l) h')).2
  rw [R328.Gmap_apply] at hD
  change bVec M 0 * directionalU M l (Submodule.inclusion (f0N_le_HLambda M l) h') -
      directionalW M l (Submodule.inclusion (f0N_le_HLambda M l) h') =
    cLam M l * (R328.piN M h' + bVec M 0 * (aVec M 1 * (h : V))) at hD
  rw [hu', LinearMap.zero_apply, mul_zero, zero_sub, hc] at hD
  change directionalW M l (Submodule.inclusion (f0N_le_HLambda M l) h') = _
  linear_combination -hD - cVec M 1 * hU - aVec M 1 * hC

end Fixed

section Moving

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r} {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N

/-- T-70′. At zero defect with the fibre property the second Brent error vanishes,
in every characteristic. -/
theorem zero_d_brentQ (hm : Moves alg M) (hs : Scaled M) (hf : FiberProp M)
    (hd : d M = 0) : brentQ M = 0 := by
  have h := moving_second_brent_range' hm hs
  rw [zero_d_brentU hm hs hf hd, LinearMap.ker_zero, Submodule.map_top,
    zero_d_S_inf_Usp M hs hf hd] at h
  exact LinearMap.range_eq_bot.mp (le_bot_iff.mp h)

/-- At zero defect with the fibre property `s = 0`, in every characteristic. -/
theorem zero_d_s_eq_zero (hm : Moves alg M) (hs : Scaled M) (hf : FiberProp M)
    (hd : d M = 0) : s M = 0 := by
  have hu := zero_d_brentU hm hs hf hd
  have hq := zero_d_brentQ hm hs hf hd
  let : Infinite F := infinite_ratFunc k
  obtain ⟨t, hgood⟩ := exists_good_direction M (k := F) hs
  obtain ⟨hb, -, -⟩ := zero_brent_quadratic_budgets M hs hu hq _ hgood.1
  have hpsi : psi M = 0 := by
    apply LinearMap.range_eq_bot.mp
    exact Submodule.finrank_eq_zero.mp hb
  have hV : V0 M = ⊥ := by
    rw [eq_bot_iff]
    intro v hv
    rw [Submodule.mem_bot]
    let h : H M := ⟨v, famV0_V0_le_f0N M hv⟩
    have hW := directional_square_eq M hs hu h hv (by rw [hpsi]; rfl)
    rw [(zero_brent_directional M hs hu hq _).2, LinearMap.zero_apply] at hW
    have hc : cVec M 1 * v = 0 := by
      funext t
      have ht := congrFun hW.symm t
      change (cVec M 1 t * cVec M 1 t) * v t = 0 at ht
      change cVec M 1 t * v t = 0
      rw [mul_assoc] at ht
      rcases mul_eq_zero.mp ht with hzero | hzero
      · rw [hzero, zero_mul]
      · exact hzero
    exact (c_comb_injective M hs h.2 ((H M).zero_mem) (by simpa using hc)).1
  unfold s
  rw [hV, finrank_bot]
  rfl

end Moving

#print axioms exists_hasse_pair
#print axioms total_second
#print axioms second_hasse_relation
#print axioms moving_second_brent_range'
#print axioms zero_d_S_inf_Usp
#print axioms directional_square_eq
#print axioms zero_d_brentQ
#print axioms zero_d_s_eq_zero

end YangBounds.Slope.Brent
