module

public import YangBounds.BinaryFrameBeta

@[expose] public section

/-! # The point kernels in the tight profile

Prose sources: `erkundung/char2-allgemein/chatgpt-m19-f2-kopplungspreis-abschluss.md`, §2.1
(last paragraph: the point kernels are direct); `erkundung/char2-allgemein/opus-gegenlesung-
m19-abschluss.md`, 1.2, step 5; `erkundung/char2-allgemein/opus-lean-m19-straff.md`, Teil 1
(the row `HP₃ ⊆ K″` on `Y`, which gives `Σ_P dim H_P⁰ ≥ 7n − dim S`).

Setting: a scaled algorithm `M` over a field `K`, an invertible `C` with `FrobY M C`
(`frobY_of_moves`), the changed left values `ℓ = C·a`. Outside `Ω` the vector `ℓ(t)` is
`μ_t` times a nonzero binary vector, the Fano point of `t`. The seven Fano points are
indexed by `Fin 7` (`pts`). `Ypt P` is the set of indices outside `Ω` with point `P`, and
`HP0 P = {h ∈ H : h = 0 on Ypt P}` is the generic point kernel `H_P⁰`.

* `range_quadEvalL`: the quadratic evaluation in the coordinates `ℓ` has the range `HP₂`.
* `point_kernels_direct`: if the `ℓ`-quadratic evaluation is injective and
  `HP₂ ∩ F^Ω = 0`, then a family `h_P ∈ H_P⁰` with `Σ_P h_P = 0` is zero.
* `sum_point_kernels_ge`: if `K″ = S ⊔ F^Ω`, then `7n ≤ Σ_P dim H_P⁰ + dim S`
  (the cubic row: `δ_P(ℓ)·h ∈ HP₃ ⊆ K″` restricted to `Y`).
* `point_kernels_tight`: in the tight case (`dim S = 6n`) `Σ_P dim H_P⁰ = n`, and
  `(h_P) ↦ Σ_P h_P` is a bijection `Π_P H_P⁰ → H`: `H = ⊕_P H_P⁰`.
* `point_kernels_m19`: the same for the frame of `tight_m19_AB`, with `Σ_P dim H_P⁰ = 6`. -/

noncomputable section

namespace YangBounds.Slope.Binary

open S4BedingterAusschluss K327 Fam Module Matrix
open Brent

universe u

section Fano

/-- The seven Fano points as binary vectors. -/
def pts : Fin 7 → Fin 3 → Bool :=
  ![![true, false, false], ![false, true, false], ![false, false, true],
    ![true, true, false], ![true, false, true], ![false, true, true], ![true, true, true]]

/-- Inclusion of supports. -/
def sub (P Q : Fin 7) : Bool := decide (∀ i, pts P i = true → pts Q i = true)

/-- Three indices whose `ℓ`-product is the homogenised monomial of the support of `Q`. -/
def tri : Fin 7 → Fin 3 × Fin 3 × Fin 3 :=
  ![(0, 0, 0), (1, 1, 1), (2, 2, 2), (0, 0, 1), (0, 0, 2), (1, 1, 2), (0, 1, 2)]

theorem pts_surj : ∀ b : Fin 3 → Bool, (∃ i, b i = true) → ∃ P, pts P = b := by decide

theorem pts_inj : Function.Injective pts := by decide

theorem tri_val : ∀ Q P' : Fin 7,
    (pts P' (tri Q).1 && pts P' (tri Q).2.1 && pts P' (tri Q).2.2) = sub Q P' := by decide

theorem moebius_parity : ∀ P P' : Fin 7,
    (Finset.univ.filter fun Q => sub P Q = true ∧ sub Q P' = true).card % 2 =
      if P = P' then 1 else 0 := by decide

end Fano

section Kernels

variable {K : Type u} [Field K] {m r : ℕ}
variable (M : BilinearAlgorithm K 3 2 m r) (C : Matrix (Fin 3) (Fin 3) K)

local notation "V" => (Fin r → K)
local notation "H" => S8.f0N M
local notation "ℓ" => ellV M C

/-- The six quadratic index pairs in upper-triangular order. -/
def qi : Fin 6 → Fin 3 := ![0, 0, 0, 1, 1, 2]
def qj : Fin 6 → Fin 3 := ![0, 1, 2, 1, 2, 2]

/-- The quadratic evaluation in the coordinates `ℓ`. -/
def quadEvalL : (Fin 6 → H) →ₗ[K] V :=
  ∑ i : Fin 6, (LinearMap.mulLeft K (ℓ (qi i) * ℓ (qj i))).comp
    ((S8.f0N M).subtype.comp (LinearMap.proj i))

theorem quadEvalL_apply (g : Fin 6 → H) :
    quadEvalL M C g = ∑ i, ℓ (qi i) * ℓ (qj i) * (g i : V) := by
  simp [quadEvalL, LinearMap.sum_apply, mul_assoc]

theorem quadEvalL_single (k : Fin 6) (h : H) :
    quadEvalL M C (Pi.single k h) = ℓ (qi k) * ℓ (qj k) * (h : V) := by
  rw [quadEvalL_apply, Finset.sum_eq_single k]
  · simp
  · intro b _ hb
    simp [hb]
  · simp

theorem qe_apply (x : Fin 6 → H) :
    quadraticEval M (S8.f0N M).subtype x = ∑ i, quadWeight M i * (x i : V) := by
  simp [quadraticEval, LinearMap.sum_apply]

theorem quadraticEval_single (k : Fin 6) (h : H) :
    quadraticEval M (S8.f0N M).subtype (Pi.single k h) = quadWeight M k * (h : V) := by
  rw [qe_apply, Finset.sum_eq_single k]
  · simp
  · intro b _ hb
    simp [hb]
  · simp

theorem ellV_eq : ∀ i, ℓ i = ∑ a, C i a • aVec M a := by
  intro i
  funext t
  simp [ellV, Finset.sum_apply]

/-- `aₐ = Σᵢ (C⁻¹)ₐᵢ ℓᵢ`. -/
theorem aVec_eq_inv (hC : C.det ≠ 0) (a : Fin 3) :
    aVec M a = ∑ i, C⁻¹ a i • ℓ i := by
  have hCi : C⁻¹ * C = 1 := Matrix.nonsing_inv_mul C (isUnit_iff_ne_zero.mpr hC)
  funext t
  simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, ellV, Finset.mul_sum]
  rw [Finset.sum_comm]
  have : ∀ b, ∑ i, C⁻¹ a i * (C i b * aVec M b t) = (C⁻¹ * C) a b * aVec M b t := by
    intro b
    rw [Matrix.mul_apply, Finset.sum_mul]
    exact Finset.sum_congr rfl fun i _ => by ring
  simp_rw [this, hCi]
  simp [Matrix.one_apply]

theorem mul_sum_smul (c : Fin 3 → K) (f : Fin 3 → V) (v : V) :
    (∑ a, c a • f a) * v = ∑ a, c a • (f a * v) := by
  rw [Finset.sum_mul]
  exact Finset.sum_congr rfl fun a _ => by rw [smul_mul_assoc]

/-- `aₐ a_b h ∈ HP₂` for `h ∈ H`. -/
theorem aa_mem_HP2 (hs : Scaled M) (a b : Fin 3) (h : H) :
    aVec M a * aVec M b * (h : V) ∈ HP2 M := by
  have h0 : aVec M 0 = 1 := decomp_aVec_zero M hs
  have key : ∀ k : Fin 6, quadWeight M k * (h : V) ∈ HP2 M := fun k =>
    ⟨Pi.single k h, quadraticEval_single M k h⟩
  fin_cases a <;> fin_cases b
  · simpa [h0, quadWeight] using key 0
  · simpa [h0, quadWeight] using key 1
  · simpa [h0, quadWeight] using key 2
  · simpa [h0, quadWeight, mul_comm] using key 1
  · simpa [quadWeight] using key 3
  · simpa [quadWeight] using key 4
  · simpa [h0, quadWeight, mul_comm] using key 2
  · simpa [quadWeight, mul_comm] using key 4
  · simpa [quadWeight] using key 5

theorem ll_mem_range (i j : Fin 3) (h : H) :
    ℓ i * ℓ j * (h : V) ∈ LinearMap.range (quadEvalL M C) := by
  have key : ∀ k : Fin 6, ℓ (qi k) * ℓ (qj k) * (h : V) ∈ LinearMap.range (quadEvalL M C) :=
    fun k => ⟨Pi.single k h, quadEvalL_single M C k h⟩
  fin_cases i <;> fin_cases j
  · simpa [qi, qj] using key 0
  · simpa [qi, qj] using key 1
  · simpa [qi, qj] using key 2
  · rw [mul_comm (ℓ _) (ℓ _)]; simpa [qi, qj] using key 1
  · simpa [qi, qj] using key 3
  · simpa [qi, qj] using key 4
  · rw [mul_comm (ℓ _) (ℓ _)]; simpa [qi, qj] using key 2
  · rw [mul_comm (ℓ _) (ℓ _)]; simpa [qi, qj] using key 4
  · simpa [qi, qj] using key 5

/-- The `ℓ`-quadratic evaluation has the range `HP₂`. -/
theorem range_quadEvalL (hs : Scaled M) (hC : C.det ≠ 0) :
    LinearMap.range (quadEvalL M C) = HP2 M := by
  apply le_antisymm
  · rintro _ ⟨g, rfl⟩
    rw [quadEvalL_apply]
    refine Submodule.sum_mem _ fun k _ => ?_
    rw [ellV_eq M C (qi k), mul_sum_smul, Finset.sum_mul]
    refine Submodule.sum_mem _ fun a _ => ?_
    rw [smul_mul_assoc]
    refine Submodule.smul_mem _ _ ?_
    rw [mul_comm (aVec M a), ellV_eq M C (qj k), mul_sum_smul, Finset.sum_mul]
    refine Submodule.sum_mem _ fun b _ => ?_
    rw [smul_mul_assoc]
    refine Submodule.smul_mem _ _ ?_
    have := aa_mem_HP2 M hs b a (g k)
    simpa [mul_comm, mul_left_comm, mul_assoc] using this
  · rintro _ ⟨x, rfl⟩
    rw [qe_apply]
    refine Submodule.sum_mem _ fun k _ => ?_
    have hw : ∀ k : Fin 6, ∃ a b : Fin 3, quadWeight M k = aVec M a * aVec M b := by
      have h0 : aVec M 0 = 1 := decomp_aVec_zero M hs
      intro k
      fin_cases k
      · exact ⟨0, 0, by simp [quadWeight, h0]⟩
      · exact ⟨0, 1, by simp [quadWeight, h0]⟩
      · exact ⟨0, 2, by simp [quadWeight, h0]⟩
      · exact ⟨1, 1, by simp [quadWeight]⟩
      · exact ⟨1, 2, by simp [quadWeight]⟩
      · exact ⟨2, 2, by simp [quadWeight]⟩
    obtain ⟨a, b, hab⟩ := hw k
    change quadWeight M k * ((S8.f0N M).subtype (x k)) ∈ _
    rw [hab, aVec_eq_inv M C hC a, mul_sum_smul, Finset.sum_mul]
    refine Submodule.sum_mem _ fun i _ => ?_
    rw [smul_mul_assoc]
    refine Submodule.smul_mem _ _ ?_
    rw [mul_comm (ℓ i), aVec_eq_inv M C hC b, mul_sum_smul, Finset.sum_mul]
    refine Submodule.sum_mem _ fun j _ => ?_
    rw [smul_mul_assoc]
    refine Submodule.smul_mem _ _ ?_
    have := ll_mem_range M C j i (x k)
    simpa [mul_comm, mul_left_comm, mul_assoc] using this

/-- The binary value of a Boolean. -/
def bval (b : Bool) : K := if b then 1 else 0

open Classical in
/-- The Fano point of an index (as a Boolean support vector). -/
def bpt (t : Fin r) : Fin 3 → Bool := fun j => decide (ℓ j t ≠ 0)

/-- `Y_P`: the indices outside `Ω` with Fano point `P`. -/
def Ypt (P : Fin 7) : Finset (Fin r) :=
  Finset.univ.filter fun t => t ∉ Om M ∧ bpt M C t = pts P

/-- The generic point kernel `H_P⁰ = {h ∈ H : h = 0 on Y_P}`, as a subspace of `K^r`. -/
def HP0 (P : Fin 7) : Submodule K V where
  carrier := {v | v ∈ S8.f0N M ∧ ∀ t ∈ Ypt M C P, v t = 0}
  add_mem' {x y} hx hy := ⟨Submodule.add_mem _ hx.1 hy.1, fun t ht => by
    simp [hx.2 t ht, hy.2 t ht]⟩
  zero_mem' := ⟨Submodule.zero_mem _, fun _ _ => rfl⟩
  smul_mem' c x hx := ⟨Submodule.smul_mem _ c hx.1, fun t ht => by simp [hx.2 t ht]⟩

/-- Outside `Ω`, `ℓ(t) = μ_t · P_t` with `μ_t ≠ 0` and a nonzero binary `P_t`. -/
theorem ell_off_Omega (hs : Scaled M) (hC : C.det ≠ 0) (hY : FrobY M C) {t : Fin r}
    (ht : t ∉ Om M) :
    ∃ μ : K, μ ≠ 0 ∧ (∀ j, ℓ j t = μ * bval (bpt M C t j)) ∧ ∃ P, bpt M C t = pts P := by
  classical
  obtain ⟨μ, hμ⟩ := hY t ht
  have hval : ∀ j, ℓ j t = μ * bval (bpt M C t j) := by
    intro j
    by_cases hj : ℓ j t = 0
    · simp [bpt, bval, hj]
    · have h1 := hμ j
      have : ℓ j t = μ := by
        have h2 : ℓ j t * (ℓ j t - μ) = 0 := by rw [mul_sub, h1]; ring
        rcases mul_eq_zero.mp h2 with h3 | h3
        · exact (hj h3).elim
        · exact sub_eq_zero.mp h3
      simp [bpt, bval, this]
  -- `ℓ(t) ≠ 0`, since `a₀ = 1` and `C` is invertible.
  have hne : ∃ j, ℓ j t ≠ 0 := by
    by_contra hall
    simp only [not_exists, ne_eq, not_not] at hall
    have hv : C *ᵥ (fun i => aVec M i t) = 0 := by
      funext j
      simpa [Matrix.mulVec, dotProduct, ellV] using hall j
    have hz := Matrix.eq_zero_of_mulVec_eq_zero hC hv
    have h0 := congrFun hz 0
    have ha0 : aVec M 0 t = 1 := by rw [decomp_aVec_zero M hs]; rfl
    simp [ha0] at h0
  obtain ⟨j, hj⟩ := hne
  have hμ0 : μ ≠ 0 := by
    intro h
    apply hj
    rw [hval j, h, zero_mul]
  have hbj : bpt M C t j = true := by
    simp only [bpt]
    exact decide_eq_true hj
  obtain ⟨P, hP⟩ := pts_surj (bpt M C t) ⟨j, hbj⟩
  exact ⟨μ, hμ0, hval, P, hP.symm⟩

/-- The interpolating quadric of a parity family `(h_P)`. -/
def interp (h : Fin 7 → H) : Fin 6 → H :=
  ![h 0, h 3 + h 0 + h 1, h 4 + h 0 + h 2, h 1, h 5 + h 1 + h 2, h 2]

theorem two_V (hTwo : (2 : K) = 0) : (2 : V) = 0 := by
  funext t
  simp [hTwo]

/-- The interpolating quadric takes the value `h_P` at the point `P`. -/
theorem interp_value (hTwo : (2 : K) = 0) (h : Fin 7 → H) (hsum : ∑ P, (h P : V) = 0)
    (P : Fin 7) :
    ∑ k, (bval (pts P (qi k)) * bval (pts P (qj k)) : K) • ((interp M h k : H) : V) =
      (h P : V) := by
  have h2 := two_V (r := r) hTwo
  rw [Fin.sum_univ_seven] at hsum
  fin_cases P <;>
    simp [Fin.sum_univ_six, pts, qi, qj, bval, interp]
  all_goals first
    | linear_combination (↑(h 0) + ↑(h 1) : V) * h2
    | linear_combination (↑(h 0) + ↑(h 2) : V) * h2
    | linear_combination (↑(h 1) + ↑(h 2) : V) * h2
    | linear_combination hsum + (↑(h 0) + ↑(h 1) + ↑(h 2) - ↑(h 6) : V) * h2

/-- The `ℓ`-quadratic evaluation at an index outside `Ω` with point `P`. -/
theorem quadEvalL_off {t : Fin r} {μ : K} {P : Fin 7}
    (hμ : ∀ j, ℓ j t = μ * bval (bpt M C t j)) (hP : bpt M C t = pts P) (g : Fin 6 → H) :
    quadEvalL M C g t =
      μ ^ 2 * ∑ k, bval (pts P (qi k)) * bval (pts P (qj k)) * (g k : V) t := by
  rw [quadEvalL_apply, Finset.sum_apply, Finset.mul_sum]
  refine Finset.sum_congr rfl fun k _ => ?_
  simp only [Pi.mul_apply, hμ, hP]
  ring

/-- **Direct point kernels.** If the `ℓ`-quadratic evaluation is injective and
`HP₂ ∩ F^Ω = 0`, then `h_P ∈ H_P⁰` with `Σ_P h_P = 0` forces all `h_P = 0`. -/
theorem point_kernels_direct (hs : Scaled M) (hC : C.det ≠ 0) (hY : FrobY M C)
    (hTwo : (2 : K) = 0) (hinj : Function.Injective (quadEvalL M C))
    (hdisj : Disjoint (HP2 M) (KOn (Om M)))
    (h : Fin 7 → H) (hker : ∀ P, (h P : V) ∈ HP0 M C P) (hsum : ∑ P, (h P : V) = 0) :
    h = 0 := by
  have hmemK : quadEvalL M C (interp M h) ∈ KOn (Om M) := by
    intro t ht
    obtain ⟨μ, -, hμ, P, hP⟩ := ell_off_Omega M C hs hC hY ht
    rw [quadEvalL_off M C hμ hP]
    have hv := congrFun (interp_value M hTwo h hsum P) t
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul] at hv
    rw [hv, (hker P).2 t (by simp [Ypt, ht, hP]), mul_zero]
  have hmemS : quadEvalL M C (interp M h) ∈ HP2 M := by
    rw [← range_quadEvalL M C hs hC]
    exact ⟨_, rfl⟩
  have h0 : quadEvalL M C (interp M h) = 0 := Submodule.disjoint_def.mp hdisj _ hmemS hmemK
  have hg : interp M h = 0 := hinj (by rw [h0, map_zero])
  have e0 : h 0 = 0 := by simpa [interp] using congrFun hg 0
  have e1 : h 1 = 0 := by simpa [interp] using congrFun hg 3
  have e2 : h 2 = 0 := by simpa [interp] using congrFun hg 5
  have e3 : h 3 = 0 := by simpa [interp, e0, e1] using congrFun hg 1
  have e4 : h 4 = 0 := by simpa [interp, e0, e2] using congrFun hg 2
  have e5 : h 5 = 0 := by simpa [interp, e1, e2] using congrFun hg 4
  have e6 : h 6 = 0 := by
    apply Subtype.ext
    rw [Fin.sum_univ_seven] at hsum
    simpa [e0, e1, e2, e3, e4, e5] using hsum
  funext P
  fin_cases P <;> simp [e0, e1, e2, e3, e4, e5, e6]

/-! ### The cubic row on `Y` -/

theorem bval_mul (a b : Bool) : (bval a : K) * bval b = bval (a && b) := by
  cases a <;> cases b <;> simp [bval]

theorem natCast_mod_two (hTwo : (2 : K) = 0) (n : ℕ) : (n : K) = ((n % 2 : ℕ) : K) := by
  conv_lhs => rw [← Nat.mod_add_div n 2]
  push_cast
  rw [hTwo, zero_mul, add_zero]

theorem moebius_K (hTwo : (2 : K) = 0) (P P' : Fin 7) :
    ∑ Q, (bval (sub P Q) : K) * bval (sub Q P') = if P = P' then 1 else 0 := by
  classical
  have : ∑ Q, (bval (sub P Q) : K) * bval (sub Q P') =
      ∑ Q, if (sub P Q = true ∧ sub Q P' = true) then (1 : K) else 0 := by
    refine Finset.sum_congr rfl fun Q _ => ?_
    cases h1 : sub P Q <;> cases h2 : sub Q P' <;> simp [bval]
  rw [this, Finset.sum_boole, natCast_mod_two hTwo, moebius_parity]
  split_ifs <;> simp

/-- The cubic weight of the homogenised monomial of `Q`. -/
def cubW (Q : Fin 7) : V := ℓ (tri Q).1 * ℓ (tri Q).2.1 * ℓ (tri Q).2.2

theorem cubW_off {t : Fin r} {μ : K} {P' : Fin 7}
    (hμ : ∀ j, ℓ j t = μ * bval (bpt M C t j)) (hP : bpt M C t = pts P') (Q : Fin 7) :
    cubW M C Q t = μ ^ 3 * bval (sub Q P') := by
  simp only [cubW, Pi.mul_apply, hμ, hP]
  rw [← tri_val Q P', ← bval_mul, ← bval_mul]
  ring

/-- `Ψ(h) = Σ_P δ_P(ℓ)·h_P` with `δ_P = Σ_{Q ⊇ P} m_Q`. -/
def cubPsi : (Fin 7 → H) →ₗ[K] V :=
  ∑ P : Fin 7, ∑ Q : Fin 7, (bval (sub P Q) : K) •
    (LinearMap.mulLeft K (cubW M C Q)).comp ((S8.f0N M).subtype.comp (LinearMap.proj P))

theorem cubPsi_apply (h : Fin 7 → H) :
    cubPsi M C h = ∑ P, ∑ Q, (bval (sub P Q) : K) • (cubW M C Q * (h P : V)) := by
  simp [cubPsi, LinearMap.sum_apply]

theorem cubPsi_off (hTwo : (2 : K) = 0) {t : Fin r} {μ : K} {P' : Fin 7}
    (hμ : ∀ j, ℓ j t = μ * bval (bpt M C t j)) (hP : bpt M C t = pts P') (h : Fin 7 → H) :
    cubPsi M C h t = μ ^ 3 * (h P' : V) t := by
  rw [cubPsi_apply, Finset.sum_apply]
  have : ∀ P, (∑ Q, (bval (sub P Q) : K) • (cubW M C Q * (h P : V))) t =
      μ ^ 3 * (h P : V) t * ∑ Q, (bval (sub P Q) : K) * bval (sub Q P') := by
    intro P
    rw [Finset.sum_apply, Finset.mul_sum]
    refine Finset.sum_congr rfl fun Q _ => ?_
    simp only [Pi.smul_apply, Pi.mul_apply, smul_eq_mul, cubW_off M C hμ hP Q]
    ring
  simp_rw [this, moebius_K hTwo]
  simp

theorem ell_mul_mem {W W' : Submodule K V} (hW : ∀ a, ∀ x ∈ W, aVec M a * x ∈ W')
    (i : Fin 3) {x : V} (hx : x ∈ W) : ℓ i * x ∈ W' := by
  rw [ellV_eq M C i, mul_sum_smul]
  exact Submodule.sum_mem _ fun a _ => Submodule.smul_mem _ _ (hW a x hx)

/-- `δ_P(ℓ)·h ∈ HP₃ ⊆ K″`. -/
theorem cubPsi_mem_Kpp (hs : Scaled M) (h : Fin 7 → H) : cubPsi M C h ∈ Kpp M := by
  have h0 : aVec M 0 = 1 := decomp_aVec_zero M hs
  have hHJ : ∀ a, ∀ x ∈ (S8.f0N M), aVec M a * x ∈ S4BedingterAusschluss.Jspace M :=
    fun a x hx => a_mul_H_mem_J M hs a ⟨x, hx⟩
  have hJS : ∀ a, ∀ x ∈ S4BedingterAusschluss.Jspace M, aVec M a * x ∈ subP1 M (S4BedingterAusschluss.Jspace M) := by
    intro a x hx
    fin_cases a
    · have e : aVec M 0 * x = x := by simp [h0]
      simp only [Fin.zero_eta, Fin.isValue] at e ⊢
      rw [e]
      exact Submodule.mem_sup_left (Submodule.mem_sup_left hx)
    · exact Submodule.mem_sup_left (Submodule.mem_sup_right ⟨x, hx, rfl⟩)
    · exact Submodule.mem_sup_right ⟨x, hx, rfl⟩
  have hSK := (syzygy_dimension M hs).1
  have hSKpp : ∀ a, ∀ x ∈ subP1 M (S4BedingterAusschluss.Jspace M), aVec M a * x ∈ Kpp M := by
    intro a x hx
    have hx' := hSK hx
    fin_cases a
    · have e : aVec M 0 * x = x := by simp [h0]
      simp only [Fin.zero_eta, Fin.isValue] at e ⊢
      rw [e]
      exact Submodule.mem_sup_left (Submodule.mem_sup_left hx')
    · exact Submodule.mem_sup_left (Submodule.mem_sup_right ⟨x, hx', rfl⟩)
    · exact Submodule.mem_sup_right ⟨x, hx', rfl⟩
  rw [cubPsi_apply]
  refine Submodule.sum_mem _ fun P _ => Submodule.sum_mem _ fun Q _ => Submodule.smul_mem _ _ ?_
  have e : cubW M C Q * (h P : V) =
      ℓ (tri Q).1 * (ℓ (tri Q).2.1 * (ℓ (tri Q).2.2 * (h P : V))) := by
    simp only [cubW, mul_assoc]
  rw [e]
  exact ell_mul_mem M C hSKpp _ (ell_mul_mem M C hJS _ (ell_mul_mem M C hHJ _ (h P).2))

/-- **The cubic row.** If `K″ = S ⊔ F^Ω`, then `7n ≤ Σ_P dim H_P⁰ + dim S`. -/
theorem sum_point_kernels_ge (hs : Scaled M) (hC : C.det ≠ 0) (hY : FrobY M C)
    (hTwo : (2 : K) = 0) (hKpp : Kpp M = subP1 M (S4BedingterAusschluss.Jspace M) ⊔ KOn (Om M)) :
    7 * finrank K H ≤ ∑ P, finrank K (HP0 M C P) + finrank K (subP1 M (S4BedingterAusschluss.Jspace M)) := by
  classical
  let Φ : (Fin 7 → H) →ₗ[K] V := (onSet (Om M)ᶜ).comp (cubPsi M C)
  -- range
  have hrange : LinearMap.range Φ ≤ (subP1 M (S4BedingterAusschluss.Jspace M)).map (onSet (Om M)ᶜ) := by
    rintro _ ⟨h, rfl⟩
    have hmem := cubPsi_mem_Kpp M C hs h
    rw [hKpp] at hmem
    obtain ⟨x, hx, w, hw, hxw⟩ := Submodule.mem_sup.mp hmem
    refine ⟨x, hx, ?_⟩
    change onSet (Om M)ᶜ x = onSet (Om M)ᶜ (cubPsi M C h)
    rw [← hxw, map_add]
    have : onSet (Om M)ᶜ w = 0 := by
      funext t
      rw [onSet_apply]
      split_ifs with ht
      · exact hw t (Finset.mem_compl.mp ht)
      · rfl
    rw [this, add_zero]
  have hr := (Submodule.finrank_mono hrange).trans (Submodule.finrank_map_le _ _)
  -- kernel
  have hker : ∀ h ∈ LinearMap.ker Φ, ∀ P, (h P : V) ∈ HP0 M C P := by
    intro h hh P
    refine ⟨(h P).2, fun t ht => ?_⟩
    obtain ⟨-, htO, htP⟩ := Finset.mem_filter.mp ht
    obtain ⟨μ, hμ0, hμ, P', hP'⟩ := ell_off_Omega M C hs hC hY htO
    have hPP : P' = P := pts_inj (hP'.symm.trans htP)
    subst hPP
    have h1 := congrFun (LinearMap.mem_ker.mp hh) t
    change onSet (Om M)ᶜ (cubPsi M C h) t = 0 at h1
    rw [onSet_apply, ite_eq_left_of_eq_true _ _ (eq_true (Finset.mem_compl.mpr htO)),
      cubPsi_off M C hTwo hμ hP' h] at h1
    exact (mul_eq_zero.mp h1).resolve_left (pow_ne_zero 3 hμ0)
  let ι : LinearMap.ker Φ →ₗ[K] ((P : Fin 7) → HP0 M C P) :=
    { toFun := fun h P => ⟨(h.1 P : V), hker h.1 h.2 P⟩
      map_add' := fun _ _ => rfl
      map_smul' := fun _ _ => rfl }
  have hι : Function.Injective ι := by
    intro x y hxy
    apply Subtype.ext
    funext P
    have := congrArg (fun v : HP0 M C P => (v : V)) (congrFun hxy P)
    exact Subtype.ext this
  have hk := LinearMap.finrank_le_finrank_of_injective hι
  rw [Module.finrank_pi_fintype] at hk
  have hrn := LinearMap.finrank_range_add_finrank_ker Φ
  rw [Module.finrank_pi_fintype] at hrn
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, smul_eq_mul] at hrn
  omega

/-- The sum map `Π_P H_P⁰ → K^r`, `(h_P) ↦ Σ_P h_P`. -/
def sumMap : ((P : Fin 7) → HP0 M C P) →ₗ[K] V :=
  ∑ P : Fin 7, (HP0 M C P).subtype.comp (LinearMap.proj P)

theorem sumMap_apply (x : (P : Fin 7) → HP0 M C P) :
    sumMap M C x = ∑ P, ((x P : V)) := by
  simp [sumMap, LinearMap.sum_apply]

/-- **The tight point kernels.** With injective `ℓ`-quadratic evaluation, `HP₂ ∩ F^Ω = 0`,
`K″ = S ⊔ F^Ω` and `dim S = 6n`: `Σ_P dim H_P⁰ = n`, and `(h_P) ↦ Σ_P h_P` is injective with
image `H`; so `H = ⊕_P H_P⁰`. -/
theorem point_kernels_tight (hs : Scaled M) (hC : C.det ≠ 0) (hY : FrobY M C)
    (hTwo : (2 : K) = 0) (hinj : Function.Injective (quadEvalL M C))
    (hdisj : Disjoint (HP2 M) (KOn (Om M)))
    (hKpp : Kpp M = subP1 M (S4BedingterAusschluss.Jspace M) ⊔ KOn (Om M))
    (hS : finrank K (subP1 M (S4BedingterAusschluss.Jspace M)) = 6 * finrank K H) :
    ∑ P, finrank K (HP0 M C P) = finrank K H ∧ Function.Injective (sumMap M C) ∧
      LinearMap.range (sumMap M C) = S8.f0N M := by
  have hge := sum_point_kernels_ge M C hs hC hY hTwo hKpp
  have hsinj : Function.Injective (sumMap M C) := by
    intro x y hxy
    have hx : sumMap M C (x - y) = 0 := by rw [map_sub, hxy, sub_self]
    let h : Fin 7 → H := fun P => ⟨((x - y) P : V), ((x - y) P).2.1⟩
    have h0 := point_kernels_direct M C hs hC hY hTwo hinj hdisj h
      (fun P => ((x - y) P).2) (by rw [← hx, sumMap_apply])
    funext P
    have := congrArg Subtype.val (congrFun h0 P)
    simp only [h, Pi.sub_apply, Submodule.coe_sub, Pi.zero_apply, ZeroMemClass.coe_zero] at this
    exact Subtype.ext (sub_eq_zero.mp this)
  have hrange : LinearMap.range (sumMap M C) ≤ S8.f0N M := by
    rintro _ ⟨x, rfl⟩
    rw [sumMap_apply]
    exact Submodule.sum_mem _ fun P _ => (x P).2.1
  have hle := (LinearMap.finrank_range_of_inj hsinj).symm.trans_le
    (Submodule.finrank_mono hrange)
  rw [Module.finrank_pi_fintype] at hle
  have heq : ∑ P, finrank K (HP0 M C P) = finrank K H := by omega
  refine ⟨heq, hsinj, Submodule.eq_of_le_of_finrank_eq hrange ?_⟩
  rw [LinearMap.finrank_range_of_inj hsinj, Module.finrank_pi_fintype, heq]

/-- The `ℓ`-quadratic evaluation is injective when `dim HP₂ = 6n`. -/
theorem quadEvalL_injective (hs : Scaled M) (hC : C.det ≠ 0)
    (hHP2 : finrank K (HP2 M) = 6 * finrank K H) : Function.Injective (quadEvalL M C) := by
  have hrn := LinearMap.finrank_range_add_finrank_ker (quadEvalL M C)
  rw [range_quadEvalL M C hs hC, Module.finrank_pi_fintype] at hrn
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, smul_eq_mul] at hrn
  rw [← LinearMap.ker_eq_bot]
  exact Submodule.finrank_eq_zero.mp (by omega)

end Kernels

section M19

/-- **The point kernels at `m = 19`.** For every algorithm over `ZMod 2` of length `≤ 93`,
the frame of `tight_m19_AB` has an invertible `C` with `FrobY M C`, the seven generic point
kernels have `Σ_P dim H_P⁰ = 6`, and `H = ⊕_P H_P⁰`. -/
theorem point_kernels_m19 {r : ℕ} (hr : r ≤ 93) (alg0 : BilinearAlgorithm (ZMod 2) 3 2 19 r) :
    ∃ (alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 19 93)
      (M : BilinearAlgorithm (RatFunc (RatFunc (ZMod 2))) 3 2 19 93)
      (C : Matrix (Fin 3) (Fin 3) (RatFunc (RatFunc (ZMod 2)))),
      BinaryFrameAB alg ∧ Moves alg M ∧ Scaled M ∧ n M = 6 ∧ C.det ≠ 0 ∧ FrobY M C ∧
      Function.Injective (quadEvalL M C) ∧
      ∑ P, finrank (RatFunc (RatFunc (ZMod 2))) (HP0 M C P) = 6 ∧
      Function.Injective (sumMap M C) ∧ LinearMap.range (sumMap M C) = S8.f0N M := by
  obtain ⟨alg, M, hb, hm, hs, hf, hV0, hg, hd, he, hh, hn, hS, hHP2, hquad, hlin, hHP1, hHP1J,
    hJ, hOm, hJ30, hY, hTheta, hdisj, hKpp⟩ := tight_m19_AB hr alg0
  have hTwo : (2 : ZMod 2) = 0 := by decide
  have hTwo' : (2 : RatFunc (RatFunc (ZMod 2))) = 0 :=
    two_eq_zero_ratFunc (two_eq_zero_ratFunc hTwo)
  obtain ⟨C, hC, hFY⟩ := frobY_of_moves hTwo' hb.binaryFrame hm hs
  have hnH : finrank (RatFunc (RatFunc (ZMod 2))) (S8.f0N M) = 6 := by
    have : n M = (finrank (RatFunc (RatFunc (ZMod 2))) (S8.f0N M) : ℤ) := rfl
    omega
  have hHP2dim : finrank (RatFunc (RatFunc (ZMod 2))) (HP2 M) =
      6 * finrank (RatFunc (RatFunc (ZMod 2))) (S8.f0N M) := by
    rw [hHP2, hS, hnH]
  have hinj := quadEvalL_injective M C hs hC hHP2dim
  have hdisj' : Disjoint (HP2 M) (KOn (Om M)) := by rw [hHP2]; exact hdisj
  have hS' : finrank (RatFunc (RatFunc (ZMod 2))) (subP1 M (Jspace M)) =
      6 * finrank (RatFunc (RatFunc (ZMod 2))) (S8.f0N M) := by rw [hS, hnH]
  obtain ⟨hsum, hsinj, hrange⟩ := point_kernels_tight M C hs hC hFY hTwo' hinj hdisj' hKpp hS'
  exact ⟨alg, M, C, hb, hm, hs, hn, hC, hFY, hinj, by rw [hsum, hnH], hsinj, hrange⟩

end M19

#print axioms range_quadEvalL
#print axioms point_kernels_direct
#print axioms sum_point_kernels_ge
#print axioms point_kernels_tight
#print axioms point_kernels_m19

end YangBounds.Slope.Binary
