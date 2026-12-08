module

public import YangBounds.SlopeHasse
public import YangBounds.SlopeSixtyThreeCharTwo

@[expose] public section

/-! # Constant error-free inputs and the Hasse lift (Lean package 21)

Prose sources: `erkundung/char2-allgemein/chatgpt-diagonalkern-2.md` (RET) §2.1,
`erkundung/char2-allgemein/chatgpt-diagonalkern.md` (DK) §3.2, §3.3,
`erkundung/char2-allgemein/bauplan-rueckkehrkette.md` §1. Frame: the moving frame `Moves alg M`
over `F = k(z)`; `E₀ = E ∩ ker u₁ ∩ ker u₂` (`E0`, `E0V`), `𝒟₀ = 𝒟′ ∩ E₀³` (`D0`) with
`𝒟′ = DEprime` from package 20.

* Goal 1, `hasse_mulVec_const`, `hasse_comm_of_toMatrix'`: a linear map whose matrix has entries
  in the constant field `k` commutes with the coordinatewise Hasse derivative `hasse k n`.
* Goal 2, `mem_E0V_iff`: `q_z ξ ∈ E₀` iff `ξ` is the input of a solution of the constant lift
  system `LiftSys` (RET §2.1, DK §3.2, with the choice of the denominator per index in `phiOm`,
  which is `F_Ω`). `liftSys_hasse`, `hasse_mem_E0V`: the system and `E₀` are stable under Hasse
  derivatives of the input. No assumption on the characteristic.
* Goal 3, `sharp_mem_D0` (RET (6), (7)): for `f ∈ 𝒟₀` with inputs `ξᵢ`, the triple
  `f^♯ = (q_z ξᵢ^[1])ᵢ` lies in `𝒟₀`. Characteristic two.
* Goal 4, `w_formula`, `w_mem_Q0V` (RET (8)): `w(f) = Σ aᵢ² q_z ξᵢ^[2] ∈ 𝒬₀ = E₀ + a₁²E₀ + a₂²E₀`,
  and `nabla_w` (RET before H1): `w(f)^[1] + b₀ w(f) = w(f^♯)` at every index. Characteristic
  two. -/

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open scoped BigOperators

universe u

section Constancy

variable {k : Type u} [Field k]

local notation "F" => RatFunc k

theorem hasse_algebraMap_mul (n : ℕ) (c : k) (f : F) :
    hasse k n (algebraMap k F c * f) = algebraMap k F c * hasse k n f := by
  have h : hasse k n (c • f) = c • hasse k n f := (hasseLinear k n).map_smul c f
  rwa [Algebra.smul_def, Algebra.smul_def] at h

theorem hasse_add (n : ℕ) (f g : F) : hasse k n (f + g) = hasse k n f + hasse k n g :=
  (hasseLinear k n).map_add f g

theorem hasse_neg (n : ℕ) (f : F) : hasse k n (-f) = -hasse k n f :=
  (hasseLinear k n).map_neg f

theorem hasse_sum {ι : Type*} (s : Finset ι) (n : ℕ) (f : ι → F) :
    hasse k n (∑ i ∈ s, f i) = ∑ i ∈ s, hasse k n (f i) :=
  map_sum (hasseLinear k n) f s

/-- Goal 1. A matrix with entries in the constant field `k` commutes with the coordinatewise
Hasse derivative. -/
theorem hasse_mulVec_const {ι κ : Type*} [Fintype κ] (C : Matrix ι κ k) (n : ℕ) (x : κ → F)
    (i : ι) :
    hasse k n ((C.map (algebraMap k F)).mulVec x i) =
      (C.map (algebraMap k F)).mulVec (fun j => hasse k n (x j)) i := by
  simp only [Matrix.mulVec, dotProduct, Matrix.map_apply, hasse_sum, hasse_algebraMap_mul]

/-- Goal 1, for linear maps: an `F`-linear map whose matrix has entries in `k` commutes with the
coordinatewise Hasse derivative. -/
theorem hasse_comm_of_toMatrix' {ι κ : Type*} [Fintype κ] [DecidableEq κ]
    (f : (κ → F) →ₗ[F] (ι → F)) (C : Matrix ι κ k)
    (hf : LinearMap.toMatrix' f = C.map (algebraMap k F)) (n : ℕ) (x : κ → F) (i : ι) :
    hasse k n (f x i) = f (fun j => hasse k n (x j)) i := by
  have he : f = Matrix.toLin' (C.map (algebraMap k F)) := by
    rw [← hf, Matrix.toLin'_toMatrix']
  rw [he, Matrix.toLin'_apply, Matrix.toLin'_apply]
  exact hasse_mulVec_const C n x i

end Constancy

section Pointwise

variable {K : Type*} [Field K]

/-- The input equation at an `Ω`-index: `ψ(q_z ξ) = 0` there iff `pξ = B₀φ` and `q_raw ξ = -A₀φ`,
with the denominator `B₀` or `A₀` chosen at the index. Here `D = A₀ + z B₀` and `b₀ D = B₀`. -/
theorem input_point_iff {A0 B0 z P R φ b0 : K} (hD : A0 + z * B0 ≠ 0)
    (hb0 : b0 * (A0 + z * B0) = B0)
    (hφ0 : B0 = 0 → φ = -R / A0) (hφ1 : B0 ≠ 0 → φ = P / B0) :
    P + b0 * (R - z * P) = 0 ↔ P = B0 * φ ∧ R = -(A0 * φ) := by
  have key : (P + b0 * (R - z * P)) * (A0 + z * B0) = A0 * P + B0 * R := by
    linear_combination (R - z * P) * hb0
  rw [← mul_left_inj' hD, key, zero_mul]
  by_cases hB : B0 = 0
  · have hA : A0 ≠ 0 := by simpa [hB] using hD
    rw [hφ0 hB, hB]
    constructor
    · intro h
      refine ⟨by simpa [hA] using h, by field_simp⟩
    · rintro ⟨h, -⟩
      rw [h]
      ring
  · rw [hφ1 hB]
    constructor
    · intro h
      refine ⟨by field_simp, ?_⟩
      field_simp
      linear_combination h
    · rintro ⟨-, h⟩
      field_simp at h
      linear_combination h

/-- The lift equations at an `Ω`-index, once `pξ = B₀φ` and `q_raw ξ = -A₀φ`. Here
`D = A₀ + z B₀`, `a D = Aᵢ + z Bᵢ`, `bᵢ D = Bᵢ` and `b₀ D = B₀`. -/
theorem lift_point_omega_iff {A0 B0 Ai Bi z P R Pi Ri φ a bi b0 : K}
    (ha : a * (A0 + z * B0) = Ai + z * Bi) (hbi : bi * (A0 + z * B0) = Bi)
    (hb0 : b0 * (A0 + z * B0) = B0) (hP : P = B0 * φ) (hR : R = -(A0 * φ)) :
    (Ri - z * Pi = a * (R - z * P) ∧ Pi - a * P + (bi - a * b0) * (R - z * P) = 0) ↔
      Pi = Bi * φ ∧ Ri = -(Ai * φ) := by
  subst hP hR
  have hu : Pi - a * (B0 * φ) + (bi - a * b0) * (-(A0 * φ) - z * (B0 * φ)) = Pi - Bi * φ := by
    linear_combination (-φ) * hbi + (a * φ) * hb0
  have hl : a * (-(A0 * φ) - z * (B0 * φ)) = -((Ai + z * Bi) * φ) := by
    linear_combination (-φ) * ha
  rw [hu, hl, sub_eq_zero]
  constructor
  · rintro ⟨h1, h2⟩
    refine ⟨h2, ?_⟩
    rw [h2] at h1
    linear_combination h1
  · rintro ⟨h1, h2⟩
    refine ⟨?_, h1⟩
    rw [h1, h2]
    ring

/-- The lift equations at an index where `c_i = 0` and `a_i = λ`. -/
theorem lift_point_Y_iff {z P R Pi Ri lam : K} :
    (Ri - z * Pi = lam * (R - z * P) ∧ Pi - lam * P + 0 * (R - z * P) = 0) ↔
      Pi = lam * P ∧ Ri = lam * R := by
  constructor
  · rintro ⟨h1, h2⟩
    have h2' : Pi = lam * P := by linear_combination h2
    refine ⟨h2', ?_⟩
    rw [h2'] at h1
    linear_combination h1
  · rintro ⟨h1, h2⟩
    refine ⟨?_, ?_⟩
    · rw [h1, h2]; ring
    · rw [h1]; ring

end Pointwise

section Frame

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r} {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N
local notation "J" => S4BedingterAusschluss.Jspace

/-- The coordinatewise Hasse derivative of an input vector. -/
abbrev hv (n : ℕ) (ξ : Fin m → F) : Fin m → F := dotL (hasseLinear k n) ξ

variable (alg) in
/-- The raw input map `q_raw ξ = Σⱼ ξⱼ qⱼ`, with constant coefficients. -/
def qRaw : (Fin m → F) →ₗ[F] V := Fintype.linearCombination F (qCoeff alg)

variable (alg) in
/-- The constant matrix of `p`. -/
def pMat : Matrix (Fin r) (Fin m) k := Matrix.of fun t j => pVec alg j t

variable (alg) in
/-- The constant matrix of `q_raw`. -/
def qMat : Matrix (Fin r) (Fin m) k := Matrix.of fun t j => qVec alg j t

theorem pLinear_eq_mulVec (ξ : Fin m → F) :
    pLinear alg ξ = ((pMat alg).map (algebraMap k F)).mulVec ξ := by
  funext t
  simp [pLinear, pMat, pCoeff, Fintype.linearCombination_apply, Matrix.mulVec, dotProduct,
    mul_comm]

theorem qRaw_eq_mulVec (ξ : Fin m → F) :
    qRaw alg ξ = ((qMat alg).map (algebraMap k F)).mulVec ξ := by
  funext t
  simp [qRaw, qMat, qCoeff, Fintype.linearCombination_apply, Matrix.mulVec, dotProduct,
    mul_comm]

theorem Q_apply_raw (ξ : Fin m → F) (t : Fin r) :
    Q alg ξ t = qRaw alg ξ t - z k * pLinear alg ξ t := by
  simp [Q, qRaw, LinearMap.sub_apply, LinearMap.smul_apply, Pi.sub_apply, Pi.smul_apply,
    smul_eq_mul]

open Classical in
variable (alg) in
/-- The constant matrix of `F_Ω`, with the denominator chosen per index: `B₀` where it is
nonzero, `A₀` otherwise (DK §3.2, (11)). -/
def phiMat : Matrix (Fin r) (Fin m) k := Matrix.of fun t j =>
  if bVec alg 0 t = 0 then -qVec alg j t / aVec alg 0 t else pVec alg j t / bVec alg 0 t

variable (alg) in
/-- `F_Ω`, a linear map with constant matrix. -/
def phiOm (ξ : Fin m → F) : V := ((phiMat alg).map (algebraMap k F)).mulVec ξ

theorem phiOm_of_B0_eq_zero (ξ : Fin m → F) {t : Fin r} (h : Bcoeff alg 0 t = 0) :
    phiOm alg ξ t = -qRaw alg ξ t / Acoeff alg 0 t := by
  have h' : bVec alg 0 t = 0 := by
    simpa [Bcoeff] using h
  rw [qRaw_eq_mulVec]
  simp only [phiOm, phiMat, Matrix.mulVec, dotProduct, Matrix.map_apply, Matrix.of_apply, h',
    ite_true, qMat, Acoeff, div_eq_mul_inv, Finset.sum_mul,
    ← Finset.sum_neg_distrib]
  apply Finset.sum_congr rfl
  intro j _
  rw [map_mul, map_neg, map_inv₀]
  ring

theorem phiOm_of_B0_ne_zero (ξ : Fin m → F) {t : Fin r} (h : Bcoeff alg 0 t ≠ 0) :
    phiOm alg ξ t = pLinear alg ξ t / Bcoeff alg 0 t := by
  have h' : bVec alg 0 t ≠ 0 := by
    intro h0
    exact h (by simp [Bcoeff, h0])
  rw [pLinear_eq_mulVec]
  simp only [phiOm, phiMat, Matrix.mulVec, dotProduct, Matrix.map_apply, Matrix.of_apply, h',
    ite_false, pMat, Bcoeff, div_eq_mul_inv, Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro j _
  rw [map_mul, map_inv₀]
  ring

open Classical in
variable (alg) in
/-- The constant value of `aᵢ` at an index where `cᵢ = 0`, with the same choice of denominator. -/
def lamY (i : Fin 3) (t : Fin r) : k :=
  if bVec alg 0 t = 0 then aVec alg i t / aVec alg 0 t else bVec alg i t / bVec alg 0 t

/-- Hasse derivatives commute with `p`, `q_raw` and `F_Ω`. -/
theorem hasse_pLinear (n : ℕ) (ξ : Fin m → F) (t : Fin r) :
    hasse k n (pLinear alg ξ t) = pLinear alg (hv n ξ) t := by
  rw [pLinear_eq_mulVec, pLinear_eq_mulVec, hasse_mulVec_const]
  rfl

theorem hasse_qRaw (n : ℕ) (ξ : Fin m → F) (t : Fin r) :
    hasse k n (qRaw alg ξ t) = qRaw alg (hv n ξ) t := by
  rw [qRaw_eq_mulVec, qRaw_eq_mulVec, hasse_mulVec_const]
  rfl

theorem hasse_phiOm (n : ℕ) (ξ : Fin m → F) (t : Fin r) :
    hasse k n (phiOm alg ξ t) = phiOm alg (hv n ξ) t := by
  rw [phiOm, phiOm, hasse_mulVec_const]
  rfl

variable (alg M) in
/-- The constant lift system (RET §2.1, DK §3.2) for `η = (ξ, ξ₁, ξ₂)`: `ξ` is the input,
`ξ₁, ξ₂` are the lift inputs with `q_z ξᵢ = aᵢ q_z ξ`. On `Ω`, with `φ = F_Ω(ξ)`,
`p ηᵢ = Bᵢ φ` and `q_raw ηᵢ = -Aᵢ φ` (for `i = 0` this is the input equation (10), (11));
on `Y`, `p ηᵢ = λᵢ p ξ` and `q_raw ηᵢ = λᵢ q_raw ξ` with the constant `λᵢ = aᵢ|_Y`. All
coefficients lie in `k`. -/
def LiftSys (η : Fin 3 → Fin m → F) : Prop :=
  (∀ i, ∀ t ∈ Om M, pLinear alg (η i) t = Bcoeff alg i t * phiOm alg (η 0) t ∧
      qRaw alg (η i) t = -(Acoeff alg i t * phiOm alg (η 0) t)) ∧
    ∀ i, ∀ t ∈ Yset M, pLinear alg (η i) t = algebraMap k F (lamY alg i t) * pLinear alg (η 0) t ∧
      qRaw alg (η i) t = algebraMap k F (lamY alg i t) * qRaw alg (η 0) t

/-- Goal 2, second part: the lift system is stable under coordinatewise Hasse derivatives,
by goal 1. -/
theorem liftSys_hasse {η : Fin 3 → Fin m → F} (h : LiftSys alg M η) (n : ℕ) :
    LiftSys alg M (fun i => hv n (η i)) := by
  obtain ⟨hO, hY⟩ := h
  refine ⟨fun i t ht => ?_, fun i t ht => ?_⟩
  · obtain ⟨h1, h2⟩ := hO i t ht
    refine ⟨?_, ?_⟩
    · rw [← hasse_pLinear, ← hasse_phiOm, h1, Bcoeff, hasse_algebraMap_mul]
    · rw [← hasse_qRaw, ← hasse_phiOm, h2, Acoeff, hasse_neg, hasse_algebraMap_mul]
  · obtain ⟨h1, h2⟩ := hY i t ht
    refine ⟨?_, ?_⟩
    · rw [← hasse_pLinear, ← hasse_pLinear, h1, hasse_algebraMap_mul]
    · rw [← hasse_qRaw, ← hasse_qRaw, h2, hasse_algebraMap_mul]

end Frame

section E0

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r} {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N
local notation "J" => S4BedingterAusschluss.Jspace

variable (M) in
/-- `E₀ = E ∩ ker u₁ ∩ ker u₂`, with the full first errors (RET §2.1). -/
def E0 : Submodule F (H M) :=
  HE M ⊓ LinearMap.ker (uOnH M (direction 0)) ⊓ LinearMap.ker (uOnH M (direction 1))

variable (M) in
/-- `E₀` as a subspace of `F^r`. -/
def E0V : Submodule F V := (E0 M).map (H M).subtype

theorem scaled_of_moves (hm : Moves alg M) : Scaled M := by
  intro t
  change aVec M 0 t = 1
  rw [hm.a_eq, div_self (hm.a0_ne_zero t)]

theorem D_ne_zero (hm : Moves alg M) (t : Fin r) :
    Acoeff alg 0 t + z k * Bcoeff alg 0 t ≠ 0 := hm.a0_ne_zero t

theorem a_mul_D (hm : Moves alg M) (i : Fin 3) (t : Fin r) :
    aVec M i t * (Acoeff alg 0 t + z k * Bcoeff alg 0 t) = Acoeff alg i t + z k * Bcoeff alg i t := by
  rw [hm.a_eq]
  exact div_mul_cancel₀ _ (hm.a0_ne_zero t)

theorem b_mul_D (hm : Moves alg M) (i : Fin 3) (t : Fin r) :
    bVec M i t * (Acoeff alg 0 t + z k * Bcoeff alg 0 t) = Bcoeff alg i t := by
  rw [hm.b_eq]
  exact div_mul_cancel₀ _ (hm.a0_ne_zero t)

theorem not_mem_Y_of_mem_Om {t : Fin r} (ht : t ∈ Om M) : t ∉ Yset M := by
  intro hY
  have h1 := satzG_mem_Yset.mp hY
  have h2 := satzG_mem_Om.mp ht
  omega

theorem mem_Y_of_not_mem_Om (hm : Moves alg M) {t : Fin r} (ht : t ∉ Om M) : t ∈ Yset M :=
  ((scaled_basics_gen M (scaled_of_moves hm)).2.2.2.1 t).elim satzG_mem_Yset.mpr
    (fun h => (ht (satzG_mem_Om.mpr h)).elim)

theorem c_eq_zero_of_mem_Y (hm : Moves alg M) {t : Fin r} (ht : t ∈ Yset M) (i : Fin 3) :
    cVec M i t = 0 := by
  have hs := scaled_of_moves hm
  obtain ⟨h₁, h₂⟩ := ((scaled_basics_gen M hs).2.2.2.2 t).mp (satzG_mem_Yset.mp ht)
  fin_cases i
  · simp [cVec, decomp_aVec_zero M hs]
  · exact h₁
  · exact h₂

theorem algebraMap_eq_zero_iff' (x : k) : algebraMap k F x = 0 ↔ x = 0 :=
  map_eq_zero_iff _ (algebraMap k F).injective

/-- `aᵢ` is the constant `λᵢ` at an index where `cᵢ = 0`. -/
theorem aVec_eq_lamY (hm : Moves alg M) {i : Fin 3} {t : Fin r} (hc : cVec M i t = 0) :
    aVec M i t = algebraMap k F (lamY alg i t) := by
  have hD := D_ne_zero hm t
  have ha := a_mul_D hm i t
  have hbi := b_mul_D hm i t
  have hb0 := b_mul_D hm 0 t
  have hc' : bVec M i t = aVec M i t * bVec M 0 t := by
    simp only [cVec, Pi.sub_apply, Pi.mul_apply] at hc
    linear_combination hc
  -- `A₀ Bᵢ = Aᵢ B₀`
  have hcross : Acoeff alg 0 t * Bcoeff alg i t = Acoeff alg i t * Bcoeff alg 0 t := by
    linear_combination (-(Acoeff alg 0 t + z k * Bcoeff alg 0 t)) * hbi +
      (Acoeff alg 0 t + z k * Bcoeff alg 0 t) ^ 2 * hc' +
      (bVec M 0 t * (Acoeff alg 0 t + z k * Bcoeff alg 0 t)) * ha +
      (Acoeff alg i t + z k * Bcoeff alg i t) * hb0
  unfold lamY
  split_ifs with hB
  · have hB' : Bcoeff alg 0 t = 0 := by simp [Bcoeff, hB]
    have hA : Acoeff alg 0 t ≠ 0 := by simpa [hB'] using hD
    rw [map_div₀]
    change aVec M i t = Acoeff alg i t / Acoeff alg 0 t
    rw [eq_div_iff hA]
    have hBi : Bcoeff alg i t = 0 := by
      rw [hB', mul_zero] at hcross
      exact (mul_eq_zero.mp hcross).resolve_left hA
    rw [hB', hBi] at ha
    linear_combination ha
  · have hB' : Bcoeff alg 0 t ≠ 0 := by
      intro h0
      exact hB ((algebraMap_eq_zero_iff' _).mp h0)
    rw [map_div₀]
    change aVec M i t = Bcoeff alg i t / Bcoeff alg 0 t
    rw [eq_div_iff hB']
    have : (aVec M i t * Bcoeff alg 0 t - Bcoeff alg i t) *
        (Acoeff alg 0 t + z k * Bcoeff alg 0 t) = 0 := by
      linear_combination Bcoeff alg 0 t * ha - hcross
    exact sub_eq_zero.mp ((mul_eq_zero.mp this).resolve_right hD)

theorem piJ_of_eq_Q (hm : Moves alg M) (x : J M) {η : Fin m → F}
    (he : (x : V) = Q alg η) : piJ M x = pLinear alg η := by
  obtain ⟨v, hv⟩ := x
  change v = Q alg η at he
  subst he
  exact (moving_frame_coordinates hm).2.2.2.1 η

/-- `ψ(q_z ξ) = (p ξ + b₀ q_z ξ)|_Ω`. -/
theorem psi_eq_of_Q (hm : Moves alg M) (h : H M) {ξ : Fin m → F} (hξ : (h : V) = Q alg ξ) :
    psi M h = onSet (Om M) (pLinear alg ξ + bVec M 0 * Q alg ξ) := by
  simp only [psi, LinearMap.comp_apply, LinearMap.add_apply, LinearMap.mulLeft_apply,
    Submodule.subtype_apply, R328.piN]
  rw [piJ_of_eq_Q hm _ (by simpa using hξ), hξ]

/-- `uᵢ(q_z ξ) = p ξᵢ − aᵢ p ξ + cᵢ q_z ξ` for the lift input `ξᵢ`, `q_z ξᵢ = aᵢ q_z ξ`. -/
theorem uOnH_eq_of_Q (hm : Moves alg M) (i : Fin 2) (h : H M) {ξ ξ' : Fin m → F}
    (hξ : (h : V) = Q alg ξ) (hξ' : aVec M i.succ * Q alg ξ = Q alg ξ') :
    uOnH M (direction i) h =
      pLinear alg ξ' - aVec M i.succ * pLinear alg ξ + cVec M i.succ * Q alg ξ := by
  have hl : R328.lVec M (direction i) = aVec M i.succ := by
    fin_cases i <;> simp [R328.lVec, direction]
  have hc : R328.cLam M (direction i) = cVec M i.succ := by
    fin_cases i <;> simp [R328.cLam, direction]
  simp only [uOnH, directionalU, piAlong, piBase, LinearMap.comp_apply, LinearMap.add_apply,
    LinearMap.sub_apply, LinearMap.mulLeft_apply, Submodule.subtype_apply,
    Submodule.coe_inclusion]
  rw [piJ_of_eq_Q hm _ (η := ξ') (by simp [hl, hξ, hξ']),
    piJ_of_eq_Q hm _ (η := ξ) (by exact hξ),
    hl, hc, hξ]

/-- The input equation (10), (11) at an `Ω`-index, in terms of `F_Ω`. -/
theorem input_cond_iff (hm : Moves alg M) (ξ : Fin m → F) (t : Fin r) :
    pLinear alg ξ t + bVec M 0 t * Q alg ξ t = 0 ↔
      pLinear alg ξ t = Bcoeff alg 0 t * phiOm alg ξ t ∧
        qRaw alg ξ t = -(Acoeff alg 0 t * phiOm alg ξ t) := by
  rw [Q_apply_raw]
  exact input_point_iff (D_ne_zero hm t) (b_mul_D hm 0 t) (phiOm_of_B0_eq_zero ξ)
    (phiOm_of_B0_ne_zero ξ)

/-- The lift and first-error equations at one index, as constant equations. -/
theorem cond_point_iff (hm : Moves alg M) {ξ ξ' : Fin m → F} (i : Fin 3) {t : Fin r}
    (h0 : t ∈ Om M → pLinear alg ξ t = Bcoeff alg 0 t * phiOm alg ξ t ∧
      qRaw alg ξ t = -(Acoeff alg 0 t * phiOm alg ξ t)) :
    (Q alg ξ' t = aVec M i t * Q alg ξ t ∧
      pLinear alg ξ' t - aVec M i t * pLinear alg ξ t + cVec M i t * Q alg ξ t = 0) ↔
      ((t ∈ Om M → pLinear alg ξ' t = Bcoeff alg i t * phiOm alg ξ t ∧
          qRaw alg ξ' t = -(Acoeff alg i t * phiOm alg ξ t)) ∧
        (t ∈ Yset M → pLinear alg ξ' t = algebraMap k F (lamY alg i t) * pLinear alg ξ t ∧
          qRaw alg ξ' t = algebraMap k F (lamY alg i t) * qRaw alg ξ t)) := by
  rw [Q_apply_raw, Q_apply_raw]
  by_cases ht : t ∈ Om M
  · obtain ⟨hP, hR⟩ := h0 ht
    have hc : cVec M i t = bVec M i t - aVec M i t * bVec M 0 t := rfl
    rw [hc, lift_point_omega_iff (a_mul_D hm i t) (b_mul_D hm i t) (b_mul_D hm 0 t) hP hR]
    simp [ht, not_mem_Y_of_mem_Om ht]
  · have hY := mem_Y_of_not_mem_Om hm ht
    have hc := c_eq_zero_of_mem_Y hm hY i
    rw [hc, aVec_eq_lamY hm hc, lift_point_Y_iff]
    simp [ht, hY]

/-- Goal 2: `q_z ξ ∈ E₀` iff `ξ` is the input of a solution of the constant lift system. -/
theorem mem_E0V_iff (hm : Moves alg M) (ξ : Fin m → F) :
    Q alg ξ ∈ E0V M ↔ ∃ η : Fin 3 → Fin m → F, η 0 = ξ ∧ LiftSys alg M η := by
  constructor
  · rintro ⟨h, hE, hhξ⟩
    have hhξ' : (h : V) = Q alg ξ := hhξ
    obtain ⟨⟨hpsi, hu1⟩, hu2⟩ := hE
    have hpsi' : psi M h = 0 := hpsi
    have hu : ∀ i : Fin 2, uOnH M (direction i) h = 0 := by
      intro i
      fin_cases i
      · exact hu1
      · exact hu2
    have hH := h.2
    simp only [S8.f0N, Submodule.mem_inf, Submodule.mem_comap, LinearMap.mulLeft_apply] at hH
    have hJ : ∀ i : Fin 2, ∃ ξ', aVec M i.succ * Q alg ξ = Q alg ξ' := by
      have hrange := (moving_frame_coordinates hm).2.2.1
      intro i
      have hmem : aVec M i.succ * Q alg ξ ∈ J M := by
        rw [← hhξ']
        fin_cases i
        · exact hH.1.2
        · exact hH.2
      have hmem' : aVec M i.succ * Q alg ξ ∈ LinearMap.range (Q alg) := by
        rw [hrange]
        exact hmem
      obtain ⟨ξ', hξ'⟩ := hmem'
      exact ⟨ξ', hξ'.symm⟩
    choose ξs hξs using hJ
    have h0 : ∀ t ∈ Om M, pLinear alg ξ t = Bcoeff alg 0 t * phiOm alg ξ t ∧
        qRaw alg ξ t = -(Acoeff alg 0 t * phiOm alg ξ t) := by
      intro t ht
      have := congrFun (psi_eq_of_Q hm h hhξ') t
      rw [hpsi', onSet_apply, ite_eq_left ht] at this
      exact (input_cond_iff hm ξ t).mp this.symm
    have hcond : ∀ (i : Fin 2) (t : Fin r), Q alg (ξs i) t = aVec M i.succ t * Q alg ξ t ∧
        pLinear alg (ξs i) t - aVec M i.succ t * pLinear alg ξ t +
          cVec M i.succ t * Q alg ξ t = 0 := by
      intro i t
      refine ⟨(congrFun (hξs i) t).symm, ?_⟩
      have := congrFun (uOnH_eq_of_Q hm i h hhξ' (hξs i)) t
      rw [hu i] at this
      exact this.symm
    have hlam0 : ∀ t ∈ Yset M, algebraMap k F (lamY alg 0 t) = 1 := by
      intro t ht
      rw [← aVec_eq_lamY hm (c_eq_zero_of_mem_Y hm ht 0), decomp_aVec_zero M (scaled_of_moves hm)]
      rfl
    refine ⟨![ξ, ξs 0, ξs 1], rfl, ?_, ?_⟩
    · intro i t ht
      fin_cases i
      · exact h0 t ht
      · exact ((cond_point_iff hm 1 (h0 t)).mp (hcond 0 t)).1 ht
      · exact ((cond_point_iff hm 2 (h0 t)).mp (hcond 1 t)).1 ht
    · intro i t ht
      fin_cases i
      · simp only [Fin.zero_eta, Matrix.cons_val_zero]
        rw [hlam0 t ht, one_mul, one_mul]
        exact ⟨rfl, rfl⟩
      · exact ((cond_point_iff hm 1 (h0 t)).mp (hcond 0 t)).2 ht
      · exact ((cond_point_iff hm 2 (h0 t)).mp (hcond 1 t)).2 ht
  · rintro ⟨η, rfl, hO, hY⟩
    have h0 : ∀ t, t ∈ Om M → pLinear alg (η 0) t = Bcoeff alg 0 t * phiOm alg (η 0) t ∧
        qRaw alg (η 0) t = -(Acoeff alg 0 t * phiOm alg (η 0) t) := fun t ht => hO 0 t ht
    have hcond : ∀ (i : Fin 2) (t : Fin r),
        Q alg (η i.succ) t = aVec M i.succ t * Q alg (η 0) t ∧
          pLinear alg (η i.succ) t - aVec M i.succ t * pLinear alg (η 0) t +
            cVec M i.succ t * Q alg (η 0) t = 0 :=
      fun i t => (cond_point_iff hm i.succ (h0 t)).mpr
        ⟨fun ht => hO i.succ t ht, fun ht => hY i.succ t ht⟩
    have hlift : ∀ i : Fin 2, aVec M i.succ * Q alg (η 0) = Q alg (η i.succ) :=
      fun i => funext fun t => (hcond i t).1.symm
    have hmemH : Q alg (η 0) ∈ H M := by
      simp only [S8.f0N, Submodule.mem_inf, Submodule.mem_comap, LinearMap.mulLeft_apply]
      refine ⟨⟨hm.Q_mem _, ?_⟩, ?_⟩
      · rw [show aVec M 1 = aVec M (0 : Fin 2).succ from rfl, hlift 0]
        exact hm.Q_mem _
      · rw [show aVec M 2 = aVec M (1 : Fin 2).succ from rfl, hlift 1]
        exact hm.Q_mem _
    let h : H M := ⟨Q alg (η 0), hmemH⟩
    have hu : ∀ i : Fin 2, uOnH M (direction i) h = 0 := by
      intro i
      rw [uOnH_eq_of_Q hm i h rfl (hlift i)]
      funext t
      exact (hcond i t).2
    refine ⟨h, ⟨⟨?_, hu 0⟩, hu 1⟩, rfl⟩
    change psi M h = 0
    rw [psi_eq_of_Q hm h rfl]
    funext t
    rw [onSet_apply]
    split_ifs with ht
    · exact (input_cond_iff hm (η 0) t).mpr (h0 t ht)
    · rfl

/-- Goal 2, corollary with goal 1: `E₀` is stable under Hasse derivatives of the input. -/
theorem hasse_mem_E0V (hm : Moves alg M) {ξ : Fin m → F} (h : Q alg ξ ∈ E0V M) (n : ℕ) :
    Q alg (hv n ξ) ∈ E0V M := by
  obtain ⟨η, hη0, hη⟩ := (mem_E0V_iff hm ξ).mp h
  refine (mem_E0V_iff hm _).mpr ⟨fun i => hv n (η i), ?_, liftSys_hasse hη n⟩
  change hv n (η 0) = hv n ξ
  rw [hη0]

/-- A solution of the lift system gives the lifts: `q_z ηᵢ = aᵢ q_z η₀`. -/
theorem liftSys_Q (hm : Moves alg M) {η : Fin 3 → Fin m → F} (h : LiftSys alg M η) (i : Fin 2) :
    aVec M i.succ * Q alg (η 0) = Q alg (η i.succ) :=
  funext fun t => ((cond_point_iff hm i.succ (fun ht => h.1 0 t ht)).mpr
    ⟨fun ht => h.1 i.succ t ht, fun ht => h.2 i.succ t ht⟩).1.symm

end E0

section HasseCopies

variable {k : Type u} [Field k]

local notation "F" => RatFunc k

/-! Copies of private lemmas of `SlopeHasse.lean`, under primed names; proofs unchanged. -/

private theorem shiftRatFunc_algebraMap' (p : Polynomial k) :
    shiftRatFunc k (algebraMap (Polynomial k) F p) = shiftPolynomial k p :=
  IsLocalization.lift_eq _ p

private theorem shiftRatFunc_z' :
    shiftRatFunc k (z k) = PowerSeries.C (z k) + PowerSeries.X := by
  have he : z k = algebraMap (Polynomial k) F Polynomial.X := RatFunc.algebraMap_X.symm
  rw [he, shiftRatFunc_algebraMap']
  simp [shiftPolynomial, ← he]

private theorem constantCoeff_shiftRatFunc' (f : F) :
    PowerSeries.constantCoeff (shiftRatFunc k f) = f := by
  have h : PowerSeries.constantCoeff.comp (shiftRatFunc k) = RingHom.id F := by
    apply IsLocalization.ringHom_ext (nonZeroDivisors (Polynomial k))
    refine RingHom.ext fun p => ?_
    simp [shiftRatFunc_algebraMap', constantCoeff_shiftPolynomial]
  exact RingHom.congr_fun h f

private theorem hasse_zero' (f : F) : hasse k 0 f = f := by
  rw [hasse, PowerSeries.coeff_zero_eq_constantCoeff_apply, constantCoeff_shiftRatFunc']

private theorem hasse_two_mul' (f g : F) :
    hasse k 2 (f * g) = hasse k 2 f * g + hasse k 1 f * hasse k 1 g + f * hasse k 2 g := by
  have h0 (x : F) : PowerSeries.coeff 0 (shiftRatFunc k x) = x := hasse_zero' x
  simp only [hasse, map_mul, PowerSeries.coeff_mul,
    Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk, Finset.sum_range_succ,
    Finset.sum_range_zero]
  norm_num [h0]
  ring

theorem hasse_one_z : hasse k 1 (z k) = 1 := by
  simp [hasse, shiftRatFunc_z']

theorem hasse_two_z : hasse k 2 (z k) = 0 := by
  simp [hasse, shiftRatFunc_z', PowerSeries.coeff_X]

theorem hasse_two_mul_eq (f g : F) :
    hasse k 2 (f * g) = hasse k 2 f * g + hasse k 1 f * hasse k 1 g + f * hasse k 2 g :=
  hasse_two_mul' f g

end HasseCopies

section Lifts

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r} {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N
local notation "J" => S4BedingterAusschluss.Jspace

variable (M) in
/-- `𝒟₀ = 𝒟′ ∩ E₀³`. -/
def D0 : Submodule F (Fin 3 → H M) := DEprime M ⊓ ⨅ i : Fin 3, (E0 M).comap (LinearMap.proj i)

theorem mem_D0 {f : Fin 3 → H M} : f ∈ D0 M ↔ f ∈ DEprime M ∧ ∀ i, f i ∈ E0 M := by
  simp only [D0, Submodule.mem_inf, Submodule.mem_iInf, Submodule.mem_comap, LinearMap.proj_apply]

theorem hasse_one_eq (f : F) : hasseDerivation k f = hasse k 1 f := rfl

/-- In characteristic two the first Hasse derivative kills squares as factors. -/
theorem hasse_one_sq_mul (hTwo : (2 : F) = 0) (x f : F) :
    hasse k 1 (x * x * f) = x * x * hasse k 1 f := by
  rw [← hasse_one_eq, ← hasse_one_eq, Derivation.leibniz, Derivation.leibniz]
  simp only [smul_eq_mul]
  linear_combination (f * x * hasseDerivation k x) * hTwo

theorem mem_E0V_of_mem_E0 {h : H M} (hh : h ∈ E0 M) : (h : V) ∈ E0V M := ⟨h, hh, rfl⟩

/-- The input equation of an element of `E₀` at an `Ω`-index, and `q_z ξ = -D φ` there. -/
theorem input_of_mem_E0V (hm : Moves alg M) {ξ : Fin m → F} (h : Q alg ξ ∈ E0V M) {t : Fin r}
    (ht : t ∈ Om M) :
    Q alg ξ t = -((Acoeff alg 0 t + z k * Bcoeff alg 0 t) * phiOm alg ξ t) := by
  obtain ⟨η, hη0, hO, -⟩ := (mem_E0V_iff hm ξ).mp h
  obtain ⟨hP, hR⟩ := hO 0 t ht
  rw [hη0] at hP hR
  rw [Q_apply_raw, hP, hR]
  ring

theorem theta_zero_on_Y (hm : Moves alg M) {j : Fin 3 → V} (hj : j ∈ J30 M) {t : Fin r}
    (ht : t ∈ Yset M) : Theta M j t = 0 := by
  have hs := scaled_of_moves hm
  rw [(decomp_gen M hs).2.2.1 j hj]
  simp [Pi.add_apply, Pi.mul_apply, c_eq_zero_of_mem_Y hm ht]

/-- The `Y`-part of the first Brent error of `j(g)` for `g` with components in `E₀`. -/
theorem brentU_jDiag_Y (hm : Moves alg M) {g : Fin 3 → H M} (hg : ∀ i, g i ∈ E0 M)
    {ζ : Fin 3 → Fin m → F} (hζ : ∀ i, (g i : V) = Q alg (ζ i)) (hj : jDiag M g ∈ J30 M)
    {t : Fin r} (ht : t ∈ Yset M) :
    brentU M ⟨_, hj⟩ t = pLinear alg (ζ 0) t + aVec M 1 t * aVec M 1 t * pLinear alg (ζ 1) t +
      aVec M 2 t * aVec M 2 t * pLinear alg (ζ 2) t := by
  have hs := scaled_of_moves hm
  have ha0 : aVec M 0 = 1 := decomp_aVec_zero M hs
  have hrange := (moving_frame_coordinates hm).2.2.1
  -- the lift inputs of `a₁ g₁` and `a₂ g₂`
  have hlift : ∀ i : Fin 2, ∃ ξ', aVec M i.succ * Q alg (ζ i.succ) = Q alg ξ' := by
    intro i
    have hmem : aVec M i.succ * Q alg (ζ i.succ) ∈ LinearMap.range (Q alg) := by
      rw [hrange, ← hζ]
      exact a_mul_H_mem_J M hs _ _
    obtain ⟨ξ', hξ'⟩ := hmem
    exact ⟨ξ', hξ'.symm⟩
  choose ξs hξs using hlift
  have hu : ∀ i : Fin 2, pLinear alg (ξs i) t = aVec M i.succ t * pLinear alg (ζ i.succ) t := by
    intro i
    have hE : uOnH M (direction i) (g i.succ) = 0 := by
      have := hg i.succ
      fin_cases i
      · exact this.1.2
      · exact this.2
    have := congrFun (uOnH_eq_of_Q hm i (g i.succ) (hζ i.succ) (hξs i)) t
    rw [hE, Pi.zero_apply, Pi.add_apply, Pi.sub_apply, Pi.mul_apply, Pi.mul_apply,
      c_eq_zero_of_mem_Y hm ht, zero_mul, add_zero] at this
    linear_combination -this
  rw [brentU_apply, Pi.sub_apply, theta_zero_on_Y hm hj ht, sub_zero]
  simp only [Finset.sum_apply, Fin.sum_univ_three, Pi.mul_apply, ha0, Pi.one_apply, one_mul]
  have p0 : piSyzygy M 0 ⟨_, hj⟩ = pLinear alg (ζ 0) := by
    apply piJ_of_eq_Q hm
    change jDiag M g 0 = _
    simp [jDiag, hζ 0]
  have p1 : piSyzygy M 1 ⟨_, hj⟩ = pLinear alg (ξs 0) := by
    apply piJ_of_eq_Q hm
    change jDiag M g 1 = _
    rw [← hξs 0]
    simp [jDiag, hζ 1]
  have p2 : piSyzygy M 2 ⟨_, hj⟩ = pLinear alg (ξs 1) := by
    apply piJ_of_eq_Q hm
    change jDiag M g 2 = _
    rw [← hξs 1]
    simp [jDiag, hζ 2]
  rw [p0, p1, p2, hu 0, hu 1]
  simp only [Fin.succ_zero_eq_one, Fin.succ_one_eq_two]
  ring

theorem hasse_zero_eq (n : ℕ) : hasse k n (0 : F) = 0 := (hasseLinear k n).map_zero

/-- Hasse derivatives of a constant combination `P₀ + λ₁²P₁ + λ₂²P₂`. -/
theorem hasse_const_comb (n : ℕ) (l1 l2 : k) (x0 x1 x2 : F) :
    hasse k n (x0 + algebraMap k F l1 * algebraMap k F l1 * x1 +
      algebraMap k F l2 * algebraMap k F l2 * x2) =
      hasse k n x0 + algebraMap k F l1 * algebraMap k F l1 * hasse k n x1 +
        algebraMap k F l2 * algebraMap k F l2 * hasse k n x2 := by
  simp only [← map_mul, hasse_add, hasse_algebraMap_mul]

/-- The constant equations of `f ∈ 𝒟₀` on `Y`, for every Hasse order (RET (5)). -/
theorem D0_Y_eqs (hm : Moves alg M) {f : Fin 3 → H M} (hf : f ∈ D0 M) {ξ : Fin 3 → Fin m → F}
    (hξ : ∀ i, (f i : V) = Q alg (ξ i)) (n : ℕ) {t : Fin r} (ht : t ∈ Yset M) :
    pLinear alg (hv n (ξ 0)) t + aVec M 1 t * aVec M 1 t * pLinear alg (hv n (ξ 1)) t +
        aVec M 2 t * aVec M 2 t * pLinear alg (hv n (ξ 2)) t = 0 ∧
      qRaw alg (hv n (ξ 0)) t + aVec M 1 t * aVec M 1 t * qRaw alg (hv n (ξ 1)) t +
        aVec M 2 t * aVec M 2 t * qRaw alg (hv n (ξ 2)) t = 0 := by
  obtain ⟨hD', hE⟩ := mem_D0.mp hf
  obtain ⟨hDE, -, -, hj, hb⟩ := (mem_DEprime).mp hD'
  have hdiag : diagEval M f = 0 := ((mem_DE).mp hDE).1
  have hP := brentU_jDiag_Y hm hE hξ hj ht
  rw [hb, Pi.zero_apply] at hP
  replace hP := hP.symm
  have hQ := congrFun hdiag t
  rw [diagEval_apply] at hQ
  simp only [Pi.add_apply, Pi.mul_apply, Pi.zero_apply, hξ, Q_apply_raw] at hQ
  have hR : qRaw alg (ξ 0) t + aVec M 1 t * aVec M 1 t * qRaw alg (ξ 1) t +
      aVec M 2 t * aVec M 2 t * qRaw alg (ξ 2) t = 0 := by
    linear_combination hQ + z k * hP
  rw [aVec_eq_lamY hm (c_eq_zero_of_mem_Y hm ht 1),
    aVec_eq_lamY hm (c_eq_zero_of_mem_Y hm ht 2)] at hP hR ⊢
  refine ⟨?_, ?_⟩
  · have := congrArg (hasse k n) hP
    rwa [hasse_const_comb, hasse_zero_eq, hasse_pLinear, hasse_pLinear, hasse_pLinear] at this
  · have := congrArg (hasse k n) hR
    rwa [hasse_const_comb, hasse_zero_eq, hasse_qRaw, hasse_qRaw, hasse_qRaw] at this

/-- The equation (4) of `f ∈ 𝒟₀` on `Ω`: `Σ Aᵢ(z)² F_Ω(ξᵢ) = 0`. -/
theorem D0_omega_eq (hm : Moves alg M) {f : Fin 3 → H M} (hf : f ∈ D0 M)
    {ξ : Fin 3 → Fin m → F} (hξ : ∀ i, (f i : V) = Q alg (ξ i)) {t : Fin r} (ht : t ∈ Om M) :
    (Acoeff alg 0 t + z k * Bcoeff alg 0 t) * (Acoeff alg 0 t + z k * Bcoeff alg 0 t) *
        phiOm alg (ξ 0) t +
      (Acoeff alg 1 t + z k * Bcoeff alg 1 t) * (Acoeff alg 1 t + z k * Bcoeff alg 1 t) *
        phiOm alg (ξ 1) t +
      (Acoeff alg 2 t + z k * Bcoeff alg 2 t) * (Acoeff alg 2 t + z k * Bcoeff alg 2 t) *
        phiOm alg (ξ 2) t = 0 := by
  obtain ⟨hD', hE⟩ := mem_D0.mp hf
  have hdiag : diagEval M f = 0 := ((mem_DE).mp (DEprime_le_DE hD')).1
  have hE0V : ∀ i, Q alg (ξ i) ∈ E0V M := fun i => hξ i ▸ mem_E0V_of_mem_E0 (hE i)
  have hf_t := congrFun hdiag t
  rw [diagEval_apply] at hf_t
  simp only [Pi.add_apply, Pi.mul_apply, Pi.zero_apply, hξ] at hf_t
  rw [input_of_mem_E0V hm (hE0V 0) ht, input_of_mem_E0V hm (hE0V 1) ht,
    input_of_mem_E0V hm (hE0V 2) ht] at hf_t
  have hD := D_ne_zero hm t
  have ha1 := a_mul_D hm 1 t
  have ha2 := a_mul_D hm 2 t
  set D := Acoeff alg 0 t + z k * Bcoeff alg 0 t
  have e1 : phiOm alg (ξ 0) t + aVec M 1 t * aVec M 1 t * phiOm alg (ξ 1) t +
      aVec M 2 t * aVec M 2 t * phiOm alg (ξ 2) t = 0 := by
    have : D * (phiOm alg (ξ 0) t + aVec M 1 t * aVec M 1 t * phiOm alg (ξ 1) t +
        aVec M 2 t * aVec M 2 t * phiOm alg (ξ 2) t) = 0 := by
      linear_combination -hf_t
    exact (mul_eq_zero.mp this).resolve_left hD
  linear_combination D * D * e1 -
    (Acoeff alg 1 t + z k * Bcoeff alg 1 t + aVec M 1 t * D) * phiOm alg (ξ 1) t * ha1 -
    (Acoeff alg 2 t + z k * Bcoeff alg 2 t + aVec M 2 t * D) * phiOm alg (ξ 2) t * ha2

/-- Goal 3 (RET (6), (7)): for `f ∈ 𝒟₀` with inputs `ξᵢ`, the triple
`f^♯ = (q_z ξ₀^[1], q_z ξ₁^[1], q_z ξ₂^[1])` lies in `𝒟₀`. Characteristic two. -/
theorem sharp_mem_D0 (hm : Moves alg M) (hTwo : (2 : F) = 0) {f : Fin 3 → H M}
    (hf : f ∈ D0 M) {ξ : Fin 3 → Fin m → F} (hξ : ∀ i, (f i : V) = Q alg (ξ i)) :
    ∃ g ∈ D0 M, ∀ i, (g i : V) = Q alg (hv 1 (ξ i)) := by
  have hs := scaled_of_moves hm
  obtain ⟨hD', hE⟩ := mem_D0.mp hf
  obtain ⟨hDE, -, -, hj, hb⟩ := (mem_DEprime).mp hD'
  have hdiag : diagEval M f = 0 := ((mem_DE).mp hDE).1
  have hE0V : ∀ i, Q alg (ξ i) ∈ E0V M := fun i => hξ i ▸ mem_E0V_of_mem_E0 (hE i)
  have hS : ∀ i, Q alg (hv 1 (ξ i)) ∈ E0V M := fun i => hasse_mem_E0V hm (hE0V i) 1
  choose g hg hgv using hS
  have hgv' : ∀ i, (g i : V) = Q alg (hv 1 (ξ i)) := hgv
  -- the constant equations on `Y`
  have hY : ∀ t ∈ Yset M,
      pLinear alg (hv 1 (ξ 0)) t + aVec M 1 t * aVec M 1 t * pLinear alg (hv 1 (ξ 1)) t +
          aVec M 2 t * aVec M 2 t * pLinear alg (hv 1 (ξ 2)) t = 0 ∧
        qRaw alg (hv 1 (ξ 0)) t + aVec M 1 t * aVec M 1 t * qRaw alg (hv 1 (ξ 1)) t +
          aVec M 2 t * aVec M 2 t * qRaw alg (hv 1 (ξ 2)) t = 0 :=
    fun t ht => D0_Y_eqs hm hf hξ 1 ht
  -- the diagonal relation for `g`
  have hdiag_g : diagEval M g = 0 := by
    funext t
    rw [diagEval_apply]
    simp only [Pi.add_apply, Pi.mul_apply, Pi.zero_apply, hgv']
    by_cases ht : t ∈ Om M
    · rw [input_of_mem_E0V hm (hasse_mem_E0V hm (hE0V 0) 1) ht,
        input_of_mem_E0V hm (hasse_mem_E0V hm (hE0V 1) 1) ht,
        input_of_mem_E0V hm (hasse_mem_E0V hm (hE0V 2) 1) ht,
        ← hasse_phiOm, ← hasse_phiOm, ← hasse_phiOm]
      have hD := D_ne_zero hm t
      have ha1 := a_mul_D hm 1 t
      have ha2 := a_mul_D hm 2 t
      have e2 := D0_omega_eq hm hf hξ ht
      set D := Acoeff alg 0 t + z k * Bcoeff alg 0 t
      set φ0 := phiOm alg (ξ 0) t
      set φ1 := phiOm alg (ξ 1) t
      set φ2 := phiOm alg (ξ 2) t
      set A1 := Acoeff alg 1 t + z k * Bcoeff alg 1 t
      set A2 := Acoeff alg 2 t + z k * Bcoeff alg 2 t
      have e3 := congrArg (hasse k 1) e2
      rw [hasse_add, hasse_add, hasse_one_sq_mul hTwo, hasse_one_sq_mul hTwo,
        hasse_one_sq_mul hTwo, hasse_zero_eq] at e3
      have : D * (-(D * hasse k 1 φ0) + aVec M 1 t * aVec M 1 t * -(D * hasse k 1 φ1) +
          aVec M 2 t * aVec M 2 t * -(D * hasse k 1 φ2)) = 0 := by
        linear_combination -e3 - (aVec M 1 t * D + A1) * hasse k 1 φ1 * ha1 -
          (aVec M 2 t * D + A2) * hasse k 1 φ2 * ha2
      exact (mul_eq_zero.mp this).resolve_left hD
    · have ht' := mem_Y_of_not_mem_Om hm ht
      obtain ⟨hP, hR⟩ := hY t ht'
      simp only [Q_apply_raw]
      linear_combination hR - z k * hP
  have hjg : jDiag M g ∈ J30 M := by
    rw [mem_J30]
    refine ⟨fun i => ?_, ?_⟩
    · fin_cases i
      · exact (g 0).2.1.1
      · exact a_mul_H_mem_J M hs 1 (g 1)
      · exact a_mul_H_mem_J M hs 2 (g 2)
    · have := hdiag_g
      rw [diagEval_apply] at this
      simp only [jDiag, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
        Matrix.vecHead, Matrix.vecTail, Function.comp_apply, Fin.succ_zero_eq_one]
      rw [← this]
      ring
  have hYg : onSet (Yset M) (brentU M ⟨_, hjg⟩) = 0 := by
    funext t
    rw [onSet_apply]
    split_ifs with ht
    · rw [brentU_jDiag_Y hm hg hgv' hjg ht]
      exact (hY t ht).1
    · rfl
  have hDEg : g ∈ DE M := (mem_DE).mpr ⟨hdiag_g, fun i => (hg i).1.1⟩
  have hu1 : uOnH M (direction 0) (g 1) = 0 := (hg 1).1.2
  have hu2 : uOnH M (direction 1) (g 2) = 0 := (hg 2).2
  exact ⟨g, mem_D0.mpr ⟨(mem_DEprime).mpr ⟨hDEg, hu1, hu2, hjg,
    brentU_jDiag_eq_zero hs hTwo hDEg hu1 hu2 hjg hYg⟩, hg⟩, hgv'⟩

/-- In characteristic two: `(x² f)^[2] = x² f^[2] + (x^[1])² f`. -/
theorem hasse_two_sq_mul (hTwo : (2 : F) = 0) (x f : F) :
    hasse k 2 (x * x * f) = x * x * hasse k 2 f + hasse k 1 x * hasse k 1 x * f := by
  have h1 : hasse k 1 (x * x) = x * hasse k 1 x + x * hasse k 1 x := by
    rw [← hasse_one_eq, Derivation.leibniz]
    simp [hasse_one_eq]
  rw [hasse_two_mul_eq, hasse_two_mul_eq, h1]
  linear_combination (x * hasse k 2 x * f + x * hasse k 1 x * hasse k 1 f) * hTwo

theorem hasse_one_shear (a b : k) :
    hasse k 1 (algebraMap k F a + z k * algebraMap k F b) = algebraMap k F b := by
  rw [← hasse_one_eq, map_add, Derivation.map_algebraMap, Derivation.leibniz,
    Derivation.map_algebraMap, hasse_one_eq, hasse_one_z]
  simp

variable (M) in
/-- `𝒬₀ = E₀ + a₁²E₀ + a₂²E₀`. -/
def Q0V : Submodule F V :=
  E0V M ⊔ (E0V M).map (LinearMap.mulLeft F (aVec M 1 * aVec M 1)) ⊔
    (E0V M).map (LinearMap.mulLeft F (aVec M 2 * aVec M 2))

/-- Goal 4 (RET (8)): the second error `w(f)` of `f ∈ 𝒟₀` is `Σ aᵢ² q_z ξᵢ^[2]`.
Characteristic two (it uses goal 3). -/
theorem w_formula (hm : Moves alg M) (hTwo : (2 : F) = 0) {f : Fin 3 → H M} (hf : f ∈ D0 M)
    {ξ : Fin 3 → Fin m → F} (hξ : ∀ i, (f i : V) = Q alg (ξ i)) (hj : jDiag M f ∈ J30 M) :
    brentQ M ⟨_, hj⟩ = Q alg (hv 2 (ξ 0)) + aVec M 1 * aVec M 1 * Q alg (hv 2 (ξ 1)) +
      aVec M 2 * aVec M 2 * Q alg (hv 2 (ξ 2)) := by
  have hs := scaled_of_moves hm
  have ha0 : aVec M 0 = 1 := decomp_aVec_zero M hs
  obtain ⟨hD', hE⟩ := mem_D0.mp hf
  obtain ⟨-, -, -, hj0, hb⟩ := (mem_DEprime).mp hD'
  have hb' : brentU M ⟨_, hj⟩ = 0 := hb
  have hE0V : ∀ i, Q alg (ξ i) ∈ E0V M := fun i => hξ i ▸ mem_E0V_of_mem_E0 (hE i)
  have hL : ∀ i, ∃ η : Fin 3 → Fin m → F, η 0 = ξ i ∧ LiftSys alg M η :=
    fun i => (mem_E0V_iff hm (ξ i)).mp (hE0V i)
  choose η hη0 hη using hL
  -- the lifts `a₁ξ₁`, `a₂ξ₂` at every Hasse order
  have hlift : ∀ (n : ℕ) (i : Fin 2),
      aVec M i.succ * Q alg (hv n (ξ i.succ)) = Q alg (hv n (η i.succ i.succ)) := by
    intro n i
    have := liftSys_Q hm (liftSys_hasse (hη i.succ) n) i
    simpa [hη0] using this
  have hl1 : ∀ n, aVec M 1 * Q alg (hv n (ξ 1)) = Q alg (hv n (η 1 1)) := fun n => hlift n 0
  have hl2 : ∀ n, aVec M 2 * Q alg (hv n (ξ 2)) = Q alg (hv n (η 2 2)) := fun n => hlift n 1
  let ζ : Fin 3 → Fin m → F := ![ξ 0, η 1 1, η 2 2]
  have hζ : ∀ i, Q alg (ζ i) = (⟨_, hj⟩ : J30 M).1 i := by
    intro i
    fin_cases i
    · simp [ζ, jDiag, hξ 0]
    · change Q alg (η 1 1) = aVec M 1 * (f 1 : V)
      have := liftSys_Q hm (hη 1) 0
      rw [hη0 1] at this
      rw [hξ 1]
      exact this.symm
    · change Q alg (η 2 2) = aVec M 2 * (f 2 : V)
      have := liftSys_Q hm (hη 2) 1
      rw [hη0 2] at this
      rw [hξ 2]
      exact this.symm
  obtain ⟨j', hj', hrel⟩ := second_hasse_relation hm (hasseDerivation k) (hasseLinear k 2)
    hasse_one_z hasse_two_z hasse_two_mul_eq ⟨_, hj⟩ ζ hζ hb'
  obtain ⟨g, hg, hgv⟩ := sharp_mem_D0 hm hTwo hf hξ
  obtain ⟨-, -, -, hjg, hbg⟩ := (mem_DEprime).mp (mem_D0.mp hg).1
  have hj'g : j' = ⟨jDiag M g, hjg⟩ := by
    apply Subtype.ext
    funext i
    rw [hj' i]
    fin_cases i
    · simp only [jDiag, ζ, Matrix.cons_val_zero, Fin.zero_eta]
      rw [hgv 0]
      rfl
    · change Q alg (hv 1 (η 1 1)) = aVec M 1 * (g 1 : V)
      rw [hgv 1, hl1 1]
    · change Q alg (hv 1 (η 2 2)) = aVec M 2 * (g 2 : V)
      rw [hgv 2, hl2 1]
  rw [hrel, hj'g, hbg, sub_zero, Fin.sum_univ_three, ha0, one_mul]
  change Q alg (hv 2 (ξ 0)) + aVec M 1 * Q alg (hv 2 (η 1 1)) +
    aVec M 2 * Q alg (hv 2 (η 2 2)) = _
  rw [← hl1 2, ← hl2 2]
  ring

/-- Goal 4 (RET (8)): `w(f) ∈ 𝒬₀ = E₀ + a₁²E₀ + a₂²E₀`. -/
theorem w_mem_Q0V (hm : Moves alg M) (hTwo : (2 : F) = 0) {f : Fin 3 → H M} (hf : f ∈ D0 M)
    {ξ : Fin 3 → Fin m → F} (hξ : ∀ i, (f i : V) = Q alg (ξ i)) (hj : jDiag M f ∈ J30 M) :
    brentQ M ⟨_, hj⟩ ∈ Q0V M := by
  have hE0V : ∀ i, Q alg (ξ i) ∈ E0V M :=
    fun i => hξ i ▸ mem_E0V_of_mem_E0 ((mem_D0.mp hf).2 i)
  rw [w_formula hm hTwo hf hξ hj]
  refine Submodule.add_mem _ (Submodule.add_mem _ ?_ ?_) ?_
  · exact Submodule.mem_sup_left (Submodule.mem_sup_left (hasse_mem_E0V hm (hE0V 0) 2))
  · exact Submodule.mem_sup_left (Submodule.mem_sup_right
      ⟨_, hasse_mem_E0V hm (hE0V 1) 2, rfl⟩)
  · exact Submodule.mem_sup_right ⟨_, hasse_mem_E0V hm (hE0V 2) 2, rfl⟩

theorem Bcoeff_sq (i : Fin 3) (t : Fin r) :
    Bcoeff alg i t * Bcoeff alg i t = algebraMap k F (bVec alg i t * bVec alg i t) := by
  simp [Bcoeff]

/-- RET before H1: on `Ω`, `D·w(f) = Σ Bᵢ² F_Ω(ξᵢ)` for `f ∈ 𝒟₀`, written with the formula of
`w_formula`. Characteristic two. -/
theorem D_mul_w_omega (hm : Moves alg M) (hTwo : (2 : F) = 0) {f : Fin 3 → H M} (hf : f ∈ D0 M)
    {ξ : Fin 3 → Fin m → F} (hξ : ∀ i, (f i : V) = Q alg (ξ i)) {t : Fin r} (ht : t ∈ Om M) :
    (Acoeff alg 0 t + z k * Bcoeff alg 0 t) *
        (Q alg (hv 2 (ξ 0)) t + aVec M 1 t * aVec M 1 t * Q alg (hv 2 (ξ 1)) t +
          aVec M 2 t * aVec M 2 t * Q alg (hv 2 (ξ 2)) t) =
      Bcoeff alg 0 t * Bcoeff alg 0 t * phiOm alg (ξ 0) t +
        Bcoeff alg 1 t * Bcoeff alg 1 t * phiOm alg (ξ 1) t +
        Bcoeff alg 2 t * Bcoeff alg 2 t * phiOm alg (ξ 2) t := by
  have hE0V : ∀ i, Q alg (ξ i) ∈ E0V M :=
    fun i => hξ i ▸ mem_E0V_of_mem_E0 ((mem_D0.mp hf).2 i)
  have e2 := congrArg (hasse k 2) (D0_omega_eq hm hf hξ ht)
  rw [hasse_add, hasse_add, hasse_two_sq_mul hTwo, hasse_two_sq_mul hTwo, hasse_two_sq_mul hTwo,
    hasse_zero_eq] at e2
  simp only [Acoeff, Bcoeff, hasse_one_shear] at e2
  rw [input_of_mem_E0V hm (hasse_mem_E0V hm (hE0V 0) 2) ht,
    input_of_mem_E0V hm (hasse_mem_E0V hm (hE0V 1) 2) ht,
    input_of_mem_E0V hm (hasse_mem_E0V hm (hE0V 2) 2) ht,
    ← hasse_phiOm, ← hasse_phiOm, ← hasse_phiOm]
  have ha1 := a_mul_D hm 1 t
  have ha2 := a_mul_D hm 2 t
  simp only [Acoeff, Bcoeff] at ha1 ha2 ⊢
  linear_combination -e2 -
    (aVec M 1 t * (algebraMap k F (aVec alg 0 t) + z k * algebraMap k F (bVec alg 0 t)) +
      (algebraMap k F (aVec alg 1 t) + z k * algebraMap k F (bVec alg 1 t))) *
      hasse k 2 (phiOm alg (ξ 1) t) * ha1 -
    (aVec M 2 t * (algebraMap k F (aVec alg 0 t) + z k * algebraMap k F (bVec alg 0 t)) +
      (algebraMap k F (aVec alg 2 t) + z k * algebraMap k F (bVec alg 2 t))) *
      hasse k 2 (phiOm alg (ξ 2) t) * ha2

/-- Goal 4, RET before H1: `∇w(f) = w(f^♯)` pointwise, with `∇h = h^[1] + b₀h`.
Characteristic two. -/
theorem nabla_w (hm : Moves alg M) (hTwo : (2 : F) = 0) {f : Fin 3 → H M} (hf : f ∈ D0 M)
    {ξ : Fin 3 → Fin m → F} (hξ : ∀ i, (f i : V) = Q alg (ξ i)) {g : Fin 3 → H M}
    (hg : g ∈ D0 M) (hgv : ∀ i, (g i : V) = Q alg (hv 1 (ξ i))) (hj : jDiag M f ∈ J30 M)
    (hjg : jDiag M g ∈ J30 M) (t : Fin r) :
    hasse k 1 (brentQ M ⟨_, hj⟩ t) + bVec M 0 t * brentQ M ⟨_, hj⟩ t = brentQ M ⟨_, hjg⟩ t := by
  rw [w_formula hm hTwo hf hξ hj, w_formula hm hTwo hg hgv hjg]
  simp only [Pi.add_apply, Pi.mul_apply]
  set W := Q alg (hv 2 (ξ 0)) t + aVec M 1 t * aVec M 1 t * Q alg (hv 2 (ξ 1)) t +
    aVec M 2 t * aVec M 2 t * Q alg (hv 2 (ξ 2)) t with hW
  set Wg := Q alg (hv 2 (hv 1 (ξ 0))) t + aVec M 1 t * aVec M 1 t * Q alg (hv 2 (hv 1 (ξ 1))) t +
    aVec M 2 t * aVec M 2 t * Q alg (hv 2 (hv 1 (ξ 2))) t with hWg
  by_cases ht : t ∈ Om M
  · have hD := D_ne_zero hm t
    have hb0 := b_mul_D hm 0 t
    have hDW := D_mul_w_omega hm hTwo hf hξ ht
    have hDWg := D_mul_w_omega hm hTwo hg hgv ht
    rw [← hW] at hDW
    rw [← hWg] at hDWg
    have h1 := congrArg (hasse k 1) hDW
    rw [hasse_add, hasse_add, Bcoeff_sq, Bcoeff_sq, Bcoeff_sq, hasse_algebraMap_mul,
      hasse_algebraMap_mul, hasse_algebraMap_mul, hasse_phiOm, hasse_phiOm, hasse_phiOm,
      ← Bcoeff_sq, ← Bcoeff_sq, ← Bcoeff_sq, ← hDWg, ← hasse_one_eq, Derivation.leibniz,
      hasse_one_eq, hasse_one_eq] at h1
    simp only [smul_eq_mul] at h1
    have hshear : hasse k 1 (Acoeff alg 0 t + z k * Bcoeff alg 0 t) = Bcoeff alg 0 t :=
      hasse_one_shear _ _
    rw [hshear] at h1
    apply mul_left_cancel₀ hD
    linear_combination h1 + W * hb0
  · have ht' := mem_Y_of_not_mem_Om hm ht
    have hW0 : W = 0 := by
      obtain ⟨hP, hR⟩ := D0_Y_eqs hm hf hξ 2 ht'
      simp only [hW, Q_apply_raw]
      linear_combination hR - z k * hP
    have hWg0 : Wg = 0 := by
      obtain ⟨hP, hR⟩ := D0_Y_eqs hm hg hgv 2 ht'
      simp only [hWg, Q_apply_raw]
      linear_combination hR - z k * hP
    rw [hW0, hWg0, hasse_zero_eq, mul_zero, add_zero]

end Lifts

end YangBounds.Slope.Brent

#print axioms YangBounds.Slope.Brent.hasse_mulVec_const
#print axioms YangBounds.Slope.Brent.hasse_comm_of_toMatrix'
#print axioms YangBounds.Slope.Brent.liftSys_hasse
#print axioms YangBounds.Slope.Brent.mem_E0V_iff
#print axioms YangBounds.Slope.Brent.hasse_mem_E0V
#print axioms YangBounds.Slope.Brent.sharp_mem_D0
#print axioms YangBounds.Slope.Brent.w_formula
#print axioms YangBounds.Slope.Brent.w_mem_Q0V
#print axioms YangBounds.Slope.Brent.nabla_w
