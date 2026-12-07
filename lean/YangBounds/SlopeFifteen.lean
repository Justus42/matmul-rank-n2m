module

public import YangBounds.SlopeTwentyOne
public import Mathlib.RingTheory.MvPolynomial.Homogeneous
public import Mathlib.RingTheory.Polynomial.UniqueFactorization
public import Mathlib.Algebra.MvPolynomial.NoZeroDivisors
public import Mathlib.Algebra.MvPolynomial.Nilpotent

@[expose] public section

/-! # Cubic and quartic independence, the inner space `I`, and the profiles at `m = 15, 16`

Prose source: `erkundung/char2-allgemein/chatgpt-restprofile-15-16.md`, §1 and §2.

* (10) For `0 ≠ h ∈ V₀` the ten cubic multiples `a^α h` are independent; for `0 ≠ h ∈ I`
  the fifteen quartic multiples are independent. The proof differentiates the relation in
  the moving parameter, as for K35b: the gradient is a syzygy in `J³₀` whose `Θ`-image lies
  in `K′`, so it vanishes. Then the lower degree independence kills every coefficient whose
  monomial has an exponent not divisible by the characteristic. The rest are pure cubes in
  characteristic 3 and pure squares of quadratic monomials in characteristic 2, and a
  Frobenius argument on the evaluation matrix removes them.
* (7) `I = {h ∈ V₀ : a₁h, a₂h ∈ V₀}` is the kernel of the Koszul map on `V₀³`, whose image
  lies in the kernel of the sum map `H³ → HP₁`. Hence `dim HP₁ ≤ 3v + w`, `w = dim I`.
* (11), (12) The profiles with `(n, s) = (7, 4)` and `(8, 5)` fall in every characteristic.
* Goal 5 for `m = 15`: `24·15 + 7 ≤ 5 R(⟨3,2,15⟩)` over every field. -/

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module Matrix
open scoped BigOperators

universe u

/-! ### Frobenius for a prime characteristic -/

/-- Coordinatewise `p`-th powers of independent columns stay independent in characteristic
`p`: a nonzero maximal minor stays nonzero after raising every entry to the `p`-th power. -/
theorem pow_columns_independent {F : Type u} [Field F] {r n : ℕ} (p : ℕ) [Fact p.Prime]
    [CharP F p] (f : Fin n → (Fin r → F)) (hf : LinearIndependent F f) (q : Fin n → F)
    (hq : ∀ t, ∑ i, f i t ^ p * q i = 0) : q = 0 := by
  classical
  let A : Matrix (Fin r) (Fin n) F := Matrix.of fun t i => f i t
  have hdim : finrank F (Submodule.span F (Set.range A.row)) = n := by
    rw [← A.rank_eq_finrank_span_row, ← A.rank_transpose]
    simpa only [Fintype.card_fin] using (LinearIndependent.rank_matrix (M := Aᵀ) hf)
  have he := Submodule.exists_fun_fin_finrank_span_eq F (Set.range A.row)
  rw [hdim] at he
  obtain ⟨rows, hrows, -, hi⟩ := he
  choose pr hpr using hrows
  let P : Matrix (Fin n) (Fin n) F := A.submatrix pr id
  have hrow : P.row = rows := funext hpr
  have hdet : P.det ≠ 0 := by
    intro hz
    obtain ⟨w, hw, hP⟩ := (Matrix.exists_vecMul_eq_zero_iff (M := P)).2 hz
    apply hw
    have hinj := Matrix.vecMul_injective_iff.mpr (hrow.symm ▸ hi)
    exact hinj (by simpa only [zero_vecMul] using hP)
  let Q := (frobenius F p).mapMatrix P
  have hQ : Q.det ≠ 0 := by
    rw [← (frobenius F p).map_det P]
    exact pow_ne_zero _ hdet
  apply Matrix.eq_zero_of_mulVec_eq_zero hQ
  funext t
  simpa [Q, P, A, Matrix.mulVec, dotProduct, frobenius_def] using hq (pr t)

theorem fin_sum_ten {β : Type*} [AddCommMonoid β] (f : Fin 10 → β) :
    ∑ i, f i = f 0 + f 1 + f 2 + f 3 + f 4 + f 5 + f 6 + f 7 + f 8 + f 9 := by
  simp [Fin.sum_univ_succ, add_assoc]

theorem fin_sum_fifteen {β : Type*} [AddCommMonoid β] (f : Fin 15 → β) :
    ∑ i, f i = f 0 + f 1 + f 2 + f 3 + f 4 + f 5 + f 6 + f 7 + f 8 + f 9 + f 10 + f 11 +
      f 12 + f 13 + f 14 := by
  simp [Fin.sum_univ_succ, add_assoc]

/-- A prime that vanishes in a field is its characteristic. -/
theorem charP_of_prime_eq_zero {F : Type u} [Field F] {p : ℕ} (hp : p.Prime)
    (h : (p : F) = 0) : CharP F p := by
  have hdvd : ringChar F ∣ p := (CharP.cast_eq_zero_iff F (ringChar F) p).mp h
  have hne : ringChar F ≠ 1 := CharP.ringChar_ne_one
  rcases (Nat.Prime.eq_one_or_self_of_dvd hp _ hdvd) with h1 | h1
  · exact absurd h1 hne
  · rw [← h1]
    exact ringChar.charP F

/-! ### Linear and quadratic forms as polynomials -/

section Poly

open MvPolynomial

variable {F : Type u} [Field F]

/-- The linear form `l₀X₀ + l₁X₁ + l₂X₂`. -/
def toP3 (l : Fin 3 → F) : MvPolynomial (Fin 3) F := ∑ i, C (l i) * X i

/-- The quadratic form with coefficients in the order `X₀², X₀X₁, X₀X₂, X₁², X₁X₂, X₂²`. -/
def toP6 (Q : Fin 6 → F) : MvPolynomial (Fin 3) F :=
  C (Q 0) * X 0 * X 0 + C (Q 1) * X 0 * X 1 + C (Q 2) * X 0 * X 2 +
    C (Q 3) * X 1 * X 1 + C (Q 4) * X 1 * X 2 + C (Q 5) * X 2 * X 2

/-- The cubic form with coefficients in the order of `cubeWeight`. -/
def toP10 (c : Fin 10 → F) : MvPolynomial (Fin 3) F :=
  C (c 0) * X 0 * X 0 * X 0 + C (c 1) * X 0 * X 0 * X 1 + C (c 2) * X 0 * X 0 * X 2 +
    C (c 3) * X 0 * X 1 * X 1 + C (c 4) * X 0 * X 1 * X 2 + C (c 5) * X 0 * X 2 * X 2 +
    C (c 6) * X 1 * X 1 * X 1 + C (c 7) * X 1 * X 1 * X 2 + C (c 8) * X 1 * X 2 * X 2 +
    C (c 9) * X 2 * X 2 * X 2

/-- Coefficients of the product of a linear and a quadratic form. -/
def lqCoeff (l : Fin 3 → F) (Q : Fin 6 → F) : Fin 10 → F :=
  ![l 0 * Q 0,
    l 0 * Q 1 + l 1 * Q 0,
    l 0 * Q 2 + l 2 * Q 0,
    l 0 * Q 3 + l 1 * Q 1,
    l 0 * Q 4 + l 1 * Q 2 + l 2 * Q 1,
    l 0 * Q 5 + l 2 * Q 2,
    l 1 * Q 3,
    l 1 * Q 4 + l 2 * Q 3,
    l 1 * Q 5 + l 2 * Q 4,
    l 2 * Q 5]

/-- Coefficients of the product of two linear forms. -/
def llCoeff (l L : Fin 3 → F) : Fin 6 → F :=
  ![l 0 * L 0, l 0 * L 1 + l 1 * L 0, l 0 * L 2 + l 2 * L 0, l 1 * L 1,
    l 1 * L 2 + l 2 * L 1, l 2 * L 2]

theorem toP10_lqCoeff (l : Fin 3 → F) (Q : Fin 6 → F) :
    toP10 (lqCoeff l Q) = toP3 l * toP6 Q := by
  simp [toP10, lqCoeff, toP3, toP6, Fin.sum_univ_three, map_add, map_mul]
  ring

theorem toP6_llCoeff (l L : Fin 3 → F) : toP6 (llCoeff l L) = toP3 l * toP3 L := by
  simp [toP6, llCoeff, toP3, Fin.sum_univ_three, map_add, map_mul]
  ring

theorem eval_toP3 (l x : Fin 3 → F) :
    eval x (toP3 l) = l 0 * x 0 + l 1 * x 1 + l 2 * x 2 := by
  simp [toP3, Fin.sum_univ_three]

theorem eval_toP6 (Q : Fin 6 → F) (x : Fin 3 → F) :
    eval x (toP6 Q) = Q 0 * x 0 * x 0 + Q 1 * x 0 * x 1 + Q 2 * x 0 * x 2 +
      Q 3 * x 1 * x 1 + Q 4 * x 1 * x 2 + Q 5 * x 2 * x 2 := by
  simp [toP6]

theorem toP3_isHomogeneous (l : Fin 3 → F) : (toP3 l).IsHomogeneous 1 :=
  IsHomogeneous.sum _ _ _ fun _ _ => isHomogeneous_C_mul_X _ _

theorem toP6_isHomogeneous (Q : Fin 6 → F) : (toP6 Q).IsHomogeneous 2 := by
  have h (a : F) (i j : Fin 3) : (C a * X i * X j : MvPolynomial (Fin 3) F).IsHomogeneous 2 :=
    (isHomogeneous_C_mul_X a i).mul (isHomogeneous_X F j)
  exact (((((h _ _ _).add (h _ _ _)).add (h _ _ _)).add (h _ _ _)).add (h _ _ _)).add
    (h _ _ _)

theorem toP3_injective {l l' : Fin 3 → F} (h : toP3 l = toP3 l') : l = l' := by
  funext i
  have := congrArg (eval (Pi.single i 1)) h
  fin_cases i <;> simpa [eval_toP3] using this

theorem toP3_smul (c : F) (l : Fin 3 → F) : toP3 (c • l) = C c * toP3 l := by
  simp [toP3, Finset.mul_sum, mul_assoc]

theorem toP3_ne_zero {l : Fin 3 → F} (hl : l ≠ 0) : toP3 l ≠ 0 := by
  intro h
  apply hl
  apply toP3_injective
  rw [h]
  simp [toP3]

theorem eq_toP3_of_isHomogeneous {p : MvPolynomial (Fin 3) F} (hp : p.IsHomogeneous 1) :
    ∃ L : Fin 3 → F, p = toP3 L := by
  have hmem : p ∈ homogeneousSubmodule (Fin 3) F 1 := hp
  rw [homogeneousSubmodule_one_eq_span_X] at hmem
  obtain ⟨c, hc⟩ := (Submodule.mem_span_range_iff_exists_fun F).mp hmem
  exact ⟨c, by rw [← hc]; simp [toP3, smul_eq_C_mul]⟩

theorem totalDegree_toP3 {l : Fin 3 → F} (hl : l ≠ 0) : (toP3 l).totalDegree = 1 :=
  (toP3_isHomogeneous l).totalDegree (toP3_ne_zero hl)

theorem toP3_irreducible {l : Fin 3 → F} (hl : l ≠ 0) : Irreducible (toP3 l) := by
  have hdeg := totalDegree_toP3 hl
  have hunit (p : MvPolynomial (Fin 3) F) (hp : p ≠ 0) (h0 : p.totalDegree = 0) : IsUnit p := by
    rw [totalDegree_eq_zero_iff_eq_C] at h0
    rw [h0] at hp ⊢
    exact (isUnit_iff_ne_zero.mpr fun hc => hp (by rw [hc, map_zero])).map C
  refine ⟨fun hu => ?_, fun a b hab => ?_⟩
  · obtain ⟨c, -, hc⟩ := (isUnit_iff_eq_C_of_isReduced).mp hu
    rw [hc, totalDegree_C] at hdeg
    exact absurd hdeg (by norm_num)
  · have ha : a ≠ 0 := by
      rintro rfl
      exact toP3_ne_zero hl (by rw [hab, zero_mul])
    have hb : b ≠ 0 := by
      rintro rfl
      exact toP3_ne_zero hl (by rw [hab, mul_zero])
    have hsum := totalDegree_mul_of_isDomain ha hb
    rw [← hab, hdeg] at hsum
    rcases Nat.eq_zero_or_pos a.totalDegree with h0 | h0
    · exact Or.inl (hunit a ha h0)
    · exact Or.inr (hunit b hb (by omega))

/-- The homogeneous component of degree `n + 1` of `q * P` for a linear form `q`. -/
theorem homogeneousComponent_mul_linear {q P : MvPolynomial (Fin 3) F}
    (hq : q.IsHomogeneous 1) (n : ℕ) :
    homogeneousComponent (n + 1) (q * P) = q * homogeneousComponent n P := by
  conv_lhs => rw [← sum_homogeneousComponent P]
  rw [Finset.mul_sum, map_sum]
  have hterm (i : ℕ) : homogeneousComponent (n + 1) (q * homogeneousComponent i P) =
      if i = n then q * homogeneousComponent n P else 0 := by
    have hmem : q * homogeneousComponent i P ∈ homogeneousSubmodule (Fin 3) F (1 + i) :=
      hq.mul (homogeneousComponent_isHomogeneous i P)
    rw [homogeneousComponent_of_mem hmem]
    by_cases hi : i = n
    · subst hi
      simp [add_comm]
    · simp only [hi, ite_false]
      rw [ite_eq_right_iff.mpr (fun h => absurd h (by omega))]
  simp only [hterm]
  rw [Finset.sum_ite_eq']
  split_ifs with hn
  · rfl
  · have hz : homogeneousComponent n P = 0 :=
      homogeneousComponent_eq_zero _ _ (by simp at hn; omega)
    rw [hz, mul_zero]

/-- Koszul exactness for two independent linear forms: `l₂P₁ = l₁P₂` with `P₁` a quadratic
form forces `P₁ = l₁L` and `P₂ = l₂L` for a linear form `L`. -/
theorem koszul_factor {l₁ l₂ : Fin 3 → F} {P₁ P₂ : MvPolynomial (Fin 3) F}
    (hP₁ : P₁.IsHomogeneous 2) (hl₁ : l₁ ≠ 0) (hl₂ : ∀ c : F, l₂ ≠ c • l₁)
    (h : toP3 l₂ * P₁ = toP3 l₁ * P₂) :
    ∃ L : Fin 3 → F, P₁ = toP3 l₁ * toP3 L ∧ P₂ = toP3 l₂ * toP3 L := by
  have hprime := UniqueFactorizationMonoid.irreducible_iff_prime.mp (toP3_irreducible hl₁)
  have hl₂0 : l₂ ≠ 0 := by simpa using hl₂ 0
  rcases hprime.dvd_or_dvd ⟨P₂, h⟩ with ⟨u, hu⟩ | ⟨P, hP⟩
  · exfalso
    have hu0 : u ≠ 0 := by
      rintro rfl
      exact toP3_ne_zero hl₂0 (by rw [hu, mul_zero])
    have hsum := totalDegree_mul_of_isDomain (toP3_ne_zero hl₁) hu0
    rw [← hu, totalDegree_toP3 hl₁, totalDegree_toP3 hl₂0] at hsum
    have hC := totalDegree_eq_zero_iff_eq_C.mp (by omega : u.totalDegree = 0)
    apply hl₂ (u.coeff 0)
    apply toP3_injective
    rw [hu, toP3_smul, mul_comm]
    exact congrArg (· * toP3 l₁) hC
  · have hP' : P₁ = toP3 l₁ * homogeneousComponent 1 P := by
      rw [← homogeneousComponent_eq_self hP₁, hP]
      exact homogeneousComponent_mul_linear (toP3_isHomogeneous l₁) 1
    obtain ⟨L, hL⟩ := eq_toP3_of_isHomogeneous (homogeneousComponent_isHomogeneous 1 P)
    rw [hL] at hP'
    refine ⟨L, hP', ?_⟩
    apply mul_left_cancel₀ (toP3_ne_zero hl₁)
    rw [← h, hP']
    ring

end Poly

section Moving

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "J" => S4BedingterAusschluss.Jspace
local notation "H" => S8.f0N

theorem scaled_of_moves' (hm : Moves alg M) : Scaled M := by
  intro t
  change aVec M 0 t = 1
  rw [hm.a_eq, div_self (hm.a0_ne_zero t)]

/-! ### Weights of degree three and four -/

/-- The ten cubic evaluation weights, ordered as the monomials
`X₀³, X₀²X₁, X₀²X₂, X₀X₁², X₀X₁X₂, X₀X₂², X₁³, X₁²X₂, X₁X₂², X₂³` with `X₀ = 1`. -/
def cubeWeight (M : BilinearAlgorithm F 3 2 m r) : Fin 10 → V :=
  ![1, aVec M 1, aVec M 2, aVec M 1 * aVec M 1, aVec M 1 * aVec M 2, aVec M 2 * aVec M 2,
    aVec M 1 * aVec M 1 * aVec M 1, aVec M 1 * aVec M 1 * aVec M 2,
    aVec M 1 * aVec M 2 * aVec M 2, aVec M 2 * aVec M 2 * aVec M 2]

/-- The fifteen quartic evaluation weights: first `X₀` times the ten cubic monomials, then
`X₁⁴, X₁³X₂, X₁²X₂², X₁X₂³, X₂⁴`. -/
def quartWeight (M : BilinearAlgorithm F 3 2 m r) : Fin 15 → V :=
  ![1, aVec M 1, aVec M 2, aVec M 1 * aVec M 1, aVec M 1 * aVec M 2, aVec M 2 * aVec M 2,
    aVec M 1 * aVec M 1 * aVec M 1, aVec M 1 * aVec M 1 * aVec M 2,
    aVec M 1 * aVec M 2 * aVec M 2, aVec M 2 * aVec M 2 * aVec M 2,
    aVec M 1 * aVec M 1 * aVec M 1 * aVec M 1, aVec M 1 * aVec M 1 * aVec M 1 * aVec M 2,
    aVec M 1 * aVec M 1 * aVec M 2 * aVec M 2, aVec M 1 * aVec M 2 * aVec M 2 * aVec M 2,
    aVec M 2 * aVec M 2 * aVec M 2 * aVec M 2]

/-- The second inner space `I = {h ∈ V₀ : a₁h, a₂h ∈ V₀}`. -/
def Isp (M : BilinearAlgorithm F 3 2 m r) : Submodule F V :=
  V0 M ⊓ (V0 M).comap (LinearMap.mulLeft F (aVec M 1)) ⊓
    (V0 M).comap (LinearMap.mulLeft F (aVec M 2))

theorem mem_V0_iff {h : V} :
    h ∈ V0 M ↔ h ∈ H M ∧ aVec M 1 * h ∈ H M ∧ aVec M 2 * h ∈ H M := by
  simp only [V0, Submodule.mem_inf, Submodule.mem_comap, LinearMap.mulLeft_apply, and_assoc]

theorem mem_Isp_iff {h : V} :
    h ∈ Isp M ↔ h ∈ V0 M ∧ aVec M 1 * h ∈ V0 M ∧ aVec M 2 * h ∈ V0 M := by
  simp only [Isp, Submodule.mem_inf, Submodule.mem_comap, LinearMap.mulLeft_apply, and_assoc]

theorem Isp_le_V0 : Isp M ≤ V0 M := fun _ hh => (mem_Isp_iff.mp hh).1

theorem H_mem_J {h : V} (hh : h ∈ H M) : h ∈ J M := famV0_f0N_le_J M hh

theorem quad_mul_mem_J (hs : Scaled M) {h : V} (hV : h ∈ V0 M) (i : Fin 6) :
    quadWeight M i * h ∈ J M := by
  obtain ⟨hH, h1, h2⟩ := mem_V0_iff.mp hV
  have hJ (x : V) (hx : x ∈ H M) (j : Fin 3) : aVec M j * x ∈ J M := a_mul_H_mem_J M hs j ⟨x, hx⟩
  fin_cases i
  · change (1 : V) * h ∈ J M
    rw [one_mul]
    exact H_mem_J hH
  · exact hJ h hH 1
  · exact hJ h hH 2
  · change aVec M 1 * aVec M 1 * h ∈ J M
    rw [mul_assoc]
    exact hJ _ h1 1
  · change aVec M 1 * aVec M 2 * h ∈ J M
    rw [mul_assoc]
    exact hJ _ h2 1
  · change aVec M 2 * aVec M 2 * h ∈ J M
    rw [mul_assoc]
    exact hJ _ h2 2

theorem cube_mul_mem_Kprime (hs : Scaled M) {h : V} (hV : h ∈ V0 M) (i : Fin 10) :
    cubeWeight M i * h ∈ Kprime M := by
  have hq := quad_mul_mem_J hs hV
  have h0 (j : Fin 6) : quadWeight M j * h ∈ Kprime M := by
    simpa only [decomp_aVec_zero M hs, one_mul] using aVec_mul_mem_Kprime M 0 (hq j)
  have hK (a : Fin 3) (j : Fin 6) : aVec M a * (quadWeight M j * h) ∈ Kprime M :=
    aVec_mul_mem_Kprime M a (hq j)
  fin_cases i
  · exact h0 0
  · exact h0 1
  · exact h0 2
  · exact h0 3
  · exact h0 4
  · exact h0 5
  · have := hK 1 3
    simp only [quadWeight] at this
    change aVec M 1 * aVec M 1 * aVec M 1 * h ∈ Kprime M
    convert this using 1
    simp only [Matrix.cons_val]; ring
  · have := hK 1 4
    change aVec M 1 * aVec M 1 * aVec M 2 * h ∈ Kprime M
    convert this using 1
    simp only [quadWeight, Matrix.cons_val]; ring
  · have := hK 1 5
    change aVec M 1 * aVec M 2 * aVec M 2 * h ∈ Kprime M
    convert this using 1
    simp only [quadWeight, Matrix.cons_val]; ring
  · have := hK 2 5
    change aVec M 2 * aVec M 2 * aVec M 2 * h ∈ Kprime M
    convert this using 1
    simp only [quadWeight, Matrix.cons_val]; ring

/-- `I · P₂ ⊆ … `: every cubic multiple of `h ∈ I` lies in `J`. -/
theorem cube_mul_mem_J (hs : Scaled M) {h : V} (hI : h ∈ Isp M) (i : Fin 10) :
    cubeWeight M i * h ∈ J M := by
  obtain ⟨hV, h1, h2⟩ := mem_Isp_iff.mp hI
  have hq := quad_mul_mem_J hs hV
  fin_cases i
  · exact hq 0
  · exact hq 1
  · exact hq 2
  · exact hq 3
  · exact hq 4
  · exact hq 5
  · have := quad_mul_mem_J hs h1 3
    change aVec M 1 * aVec M 1 * aVec M 1 * h ∈ J M
    convert this using 1
    simp only [quadWeight, Matrix.cons_val]; ring
  · have := quad_mul_mem_J hs h2 3
    change aVec M 1 * aVec M 1 * aVec M 2 * h ∈ J M
    convert this using 1
    simp only [quadWeight, Matrix.cons_val]; ring
  · have := quad_mul_mem_J hs h1 5
    change aVec M 1 * aVec M 2 * aVec M 2 * h ∈ J M
    convert this using 1
    simp only [quadWeight, Matrix.cons_val]; ring
  · have := quad_mul_mem_J hs h2 5
    change aVec M 2 * aVec M 2 * aVec M 2 * h ∈ J M
    convert this using 1
    simp only [quadWeight, Matrix.cons_val]; ring

theorem quart_mul_mem_Kprime (hs : Scaled M) {h : V} (hI : h ∈ Isp M) (i : Fin 15) :
    quartWeight M i * h ∈ Kprime M := by
  have hc := cube_mul_mem_J hs hI
  have h0 (j : Fin 10) : cubeWeight M j * h ∈ Kprime M := by
    simpa only [decomp_aVec_zero M hs, one_mul] using aVec_mul_mem_Kprime M 0 (hc j)
  have hK (a : Fin 3) (j : Fin 10) : aVec M a * (cubeWeight M j * h) ∈ Kprime M :=
    aVec_mul_mem_Kprime M a (hc j)
  fin_cases i
  · exact h0 0
  · exact h0 1
  · exact h0 2
  · exact h0 3
  · exact h0 4
  · exact h0 5
  · exact h0 6
  · exact h0 7
  · exact h0 8
  · exact h0 9
  · have := hK 1 6
    change aVec M 1 * aVec M 1 * aVec M 1 * aVec M 1 * h ∈ Kprime M
    convert this using 1
    simp only [cubeWeight, Matrix.cons_val]; ring
  · have := hK 1 7
    change aVec M 1 * aVec M 1 * aVec M 1 * aVec M 2 * h ∈ Kprime M
    convert this using 1
    simp only [cubeWeight, Matrix.cons_val]; ring
  · have := hK 1 8
    change aVec M 1 * aVec M 1 * aVec M 2 * aVec M 2 * h ∈ Kprime M
    convert this using 1
    simp only [cubeWeight, Matrix.cons_val]; ring
  · have := hK 1 9
    change aVec M 1 * aVec M 2 * aVec M 2 * aVec M 2 * h ∈ Kprime M
    convert this using 1
    simp only [cubeWeight, Matrix.cons_val]; ring
  · have := hK 2 9
    change aVec M 2 * aVec M 2 * aVec M 2 * aVec M 2 * h ∈ Kprime M
    convert this using 1
    simp only [cubeWeight, Matrix.cons_val]; ring

/-! ### (10): cubic independence -/

/-- A gradient syzygy whose `Θ`-image lies in `K′` vanishes. -/
theorem syzygy_zero_of_Theta_mem (hs : Scaled M) {j : Fin 3 → V} (hj : j ∈ J30 M)
    (hK : Theta M j ∈ Kprime M) : j = 0 := by
  have hZ : Theta M j ∈ Z M := ⟨j, hj, rfl⟩
  have hzero := Submodule.disjoint_def.mp (decomp_gen M hs).2.2.2.2.1 (Theta M j) hZ hK
  exact (decomp_gen M hs).2.2.2.1 hj ((J30 M).zero_mem) (by rwa [map_zero])

/-- (10), first half. For `0 ≠ h ∈ V₀` the ten cubic multiples are independent, in every
characteristic. -/
theorem degree_three_independent (hm : Moves alg M) {h : V}
    (hV : h ∈ V0 M) (h0 : h ≠ 0) :
    LinearIndependent F (fun i : Fin 10 => cubeWeight M i * h) := by
  have hs := scaled_of_moves' hm
  have hH : h ∈ H M := famV0_V0_le_f0N M hV
  have hqJ := quad_mul_mem_J hs hV
  rw [Fintype.linearIndependent_iff]
  intro q hq i
  obtain ⟨D, hz⟩ := exists_parameter_derivation k
  have hre (t : Fin r) :
      q 0 * h t + q 1 * aVec M 1 t * h t + q 2 * aVec M 2 t * h t +
        q 3 * (aVec M 1 t * aVec M 1 t) * h t + q 4 * (aVec M 1 t * aVec M 2 t) * h t +
        q 5 * (aVec M 2 t * aVec M 2 t) * h t +
        q 6 * (aVec M 1 t * aVec M 1 t * aVec M 1 t) * h t +
        q 7 * (aVec M 1 t * aVec M 1 t * aVec M 2 t) * h t +
        q 8 * (aVec M 1 t * aVec M 2 t * aVec M 2 t) * h t +
        q 9 * (aVec M 2 t * aVec M 2 t * aVec M 2 t) * h t = 0 := by
    have ht := congrFun hq t
    rw [fin_sum_ten] at ht
    simp [cubeWeight] at ht
    linear_combination ht
  let qe : (Fin 6 → F) → V := fun g => ∑ b, g b • (quadWeight M b * h)
  let g0 : Fin 6 → F := ![3 * q 0, 2 * q 1, 2 * q 2, q 3, q 4, q 5]
  let g1 : Fin 6 → F := ![q 1, 2 * q 3, q 4, 3 * q 6, 2 * q 7, q 8]
  let g2 : Fin 6 → F := ![q 2, q 4, 2 * q 5, q 7, 2 * q 8, 3 * q 9]
  let j : Fin 3 → V := ![qe g0, qe g1, qe g2]
  have hqe (g : Fin 6 → F) (t : Fin r) :
      qe g t = g 0 * h t + g 1 * aVec M 1 t * h t + g 2 * aVec M 2 t * h t +
        g 3 * (aVec M 1 t * aVec M 1 t) * h t + g 4 * (aVec M 1 t * aVec M 2 t) * h t +
        g 5 * (aVec M 2 t * aVec M 2 t) * h t := by
    simp [qe, Fin.sum_univ_six, quadWeight]
    ring
  have hqeJ (g : Fin 6 → F) : qe g ∈ J M :=
    (J M).sum_mem fun b _ => (J M).smul_mem (g b) (hqJ b)
  have hj : j ∈ J30 M := by
    apply (mem_J30 M).2
    refine ⟨fun a => ?_, ?_⟩
    · fin_cases a <;> exact hqeJ _
    · funext t
      simp only [j, Pi.add_apply, Pi.mul_apply, Pi.zero_apply, Matrix.cons_val_zero,
        Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, hqe]
      simp [g0, g1, g2]
      linear_combination 3 * hre t
  have htheta : Theta M j = -(∑ a, D (q a) • (cubeWeight M a * h)) := by
    rw [Theta_apply]
    funext t
    rw [Finset.sum_apply, Pi.neg_apply, Finset.sum_apply, fin_sum_ten, Fin.sum_univ_three]
    simp only [Pi.mul_apply, Pi.smul_apply, smul_eq_mul, j, Matrix.cons_val_zero,
      Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, hqe]
    simp [g0, g1, g2, cubeWeight]
    by_cases ht : h t = 0
    · simp [ht]
    · have hpol :
          q 0 + q 1 * aVec M 1 t + q 2 * aVec M 2 t +
            q 3 * (aVec M 1 t * aVec M 1 t) + q 4 * (aVec M 1 t * aVec M 2 t) +
            q 5 * (aVec M 2 t * aVec M 2 t) +
            q 6 * (aVec M 1 t * aVec M 1 t * aVec M 1 t) +
            q 7 * (aVec M 1 t * aVec M 1 t * aVec M 2 t) +
            q 8 * (aVec M 1 t * aVec M 2 t * aVec M 2 t) +
            q 9 * (aVec M 2 t * aVec M 2 t * aVec M 2 t) = 0 := by
        apply (mul_eq_zero.mp ?_).resolve_right ht
        linear_combination hre t
      have hd := congrArg (fun x : F => D x) hpol
      simp only [map_add, Derivation.leibniz, smul_eq_mul, alpha_derivative hm D hz,
        map_zero, cVec, Pi.sub_apply, Pi.mul_apply] at hd
      linear_combination h t * hd + 3 * bVec M 0 t * hre t
  have hK : Theta M j ∈ Kprime M := by
    rw [htheta]
    exact (Kprime M).neg_mem ((Kprime M).sum_mem fun a _ =>
      (Kprime M).smul_mem (D (q a)) (cube_mul_mem_Kprime hs hV a))
  have hj0 := syzygy_zero_of_Theta_mem hs hj hK
  have hind := degree_two_independent hm hH h0
  have grad (g : Fin 6 → F) (hg : qe g = 0) (b : Fin 6) : g b = 0 :=
    Fintype.linearIndependent_iff.mp hind g hg b
  have e0 := grad g0 (congrFun hj0 0)
  have e1 := grad g1 (congrFun hj0 1)
  have e2 := grad g2 (congrFun hj0 2)
  have hq1 : q 1 = 0 := by simpa [g1] using e1 0
  have hq2 : q 2 = 0 := by simpa [g2] using e2 0
  have hq3 : q 3 = 0 := by simpa [g0] using e0 3
  have hq4 : q 4 = 0 := by simpa [g0] using e0 4
  have hq5 : q 5 = 0 := by simpa [g0] using e0 5
  have hq7 : q 7 = 0 := by simpa [g2] using e2 3
  have hq8 : q 8 = 0 := by simpa [g1] using e1 5
  have h30 : 3 * q 0 = 0 := by simpa [g0] using e0 0
  have h36 : 3 * q 6 = 0 := by simpa [g1] using e1 3
  have h39 : 3 * q 9 = 0 := by simpa [g2] using e2 5
  by_cases hThree : (3 : F) = 0
  · have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
    have : CharP F 3 := charP_of_prime_eq_zero Nat.prime_three (by exact_mod_cast hThree)
    let f : Fin 3 → V := ![h, aVec M 1 * h, aVec M 2 * h]
    have hf : LinearIndependent F f := degree_one_independent hm (H_mem_J hH) h0
    have hcube := pow_columns_independent 3 f hf ![q 0, q 6, q 9] (by
      intro t
      have ht := hre t
      rw [hq1, hq2, hq3, hq4, hq5, hq7, hq8] at ht
      simp only [Fin.sum_univ_three, f, Matrix.cons_val_zero, Matrix.cons_val_one,
        Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Pi.mul_apply]
      linear_combination h t ^ 2 * ht)
    have hq0 : q 0 = 0 := congrFun hcube 0
    have hq6 : q 6 = 0 := congrFun hcube 1
    have hq9 : q 9 = 0 := congrFun hcube 2
    fin_cases i <;> assumption
  · have hq0 : q 0 = 0 := (mul_eq_zero.mp h30).resolve_left hThree
    have hq6 : q 6 = 0 := (mul_eq_zero.mp h36).resolve_left hThree
    have hq9 : q 9 = 0 := (mul_eq_zero.mp h39).resolve_left hThree
    fin_cases i <;> assumption

/-! ### (10): quartic independence -/

/-- (10), second half. For `0 ≠ h ∈ I` the fifteen quartic multiples are independent, in
every characteristic. -/
theorem degree_four_independent (hm : Moves alg M) {h : V}
    (hI : h ∈ Isp M) (h0 : h ≠ 0) :
    LinearIndependent F (fun i : Fin 15 => quartWeight M i * h) := by
  have hs := scaled_of_moves' hm
  have hV : h ∈ V0 M := Isp_le_V0 hI
  have hH : h ∈ H M := famV0_V0_le_f0N M hV
  have hcJ := cube_mul_mem_J hs hI
  rw [Fintype.linearIndependent_iff]
  intro q hq i
  obtain ⟨D, hz⟩ := exists_parameter_derivation k
  have hre (t : Fin r) :
      q 0 * h t + q 1 * aVec M 1 t * h t + q 2 * aVec M 2 t * h t +
        q 3 * (aVec M 1 t * aVec M 1 t) * h t + q 4 * (aVec M 1 t * aVec M 2 t) * h t +
        q 5 * (aVec M 2 t * aVec M 2 t) * h t +
        q 6 * (aVec M 1 t * aVec M 1 t * aVec M 1 t) * h t +
        q 7 * (aVec M 1 t * aVec M 1 t * aVec M 2 t) * h t +
        q 8 * (aVec M 1 t * aVec M 2 t * aVec M 2 t) * h t +
        q 9 * (aVec M 2 t * aVec M 2 t * aVec M 2 t) * h t +
        q 10 * (aVec M 1 t * aVec M 1 t * aVec M 1 t * aVec M 1 t) * h t +
        q 11 * (aVec M 1 t * aVec M 1 t * aVec M 1 t * aVec M 2 t) * h t +
        q 12 * (aVec M 1 t * aVec M 1 t * aVec M 2 t * aVec M 2 t) * h t +
        q 13 * (aVec M 1 t * aVec M 2 t * aVec M 2 t * aVec M 2 t) * h t +
        q 14 * (aVec M 2 t * aVec M 2 t * aVec M 2 t * aVec M 2 t) * h t = 0 := by
    have ht := congrFun hq t
    rw [fin_sum_fifteen] at ht
    simp [quartWeight] at ht
    linear_combination ht
  let ce : (Fin 10 → F) → V := fun g => ∑ b, g b • (cubeWeight M b * h)
  let g0 : Fin 10 → F :=
    ![4 * q 0, 3 * q 1, 3 * q 2, 2 * q 3, 2 * q 4, 2 * q 5, q 6, q 7, q 8, q 9]
  let g1 : Fin 10 → F :=
    ![q 1, 2 * q 3, q 4, 3 * q 6, 2 * q 7, q 8, 4 * q 10, 3 * q 11, 2 * q 12, q 13]
  let g2 : Fin 10 → F :=
    ![q 2, q 4, 2 * q 5, q 7, 2 * q 8, 3 * q 9, q 11, 2 * q 12, 3 * q 13, 4 * q 14]
  let j : Fin 3 → V := ![ce g0, ce g1, ce g2]
  have hce (g : Fin 10 → F) (t : Fin r) :
      ce g t = g 0 * h t + g 1 * aVec M 1 t * h t + g 2 * aVec M 2 t * h t +
        g 3 * (aVec M 1 t * aVec M 1 t) * h t + g 4 * (aVec M 1 t * aVec M 2 t) * h t +
        g 5 * (aVec M 2 t * aVec M 2 t) * h t +
        g 6 * (aVec M 1 t * aVec M 1 t * aVec M 1 t) * h t +
        g 7 * (aVec M 1 t * aVec M 1 t * aVec M 2 t) * h t +
        g 8 * (aVec M 1 t * aVec M 2 t * aVec M 2 t) * h t +
        g 9 * (aVec M 2 t * aVec M 2 t * aVec M 2 t) * h t := by
    simp only [ce, Finset.sum_apply]
    rw [fin_sum_ten]
    simp [cubeWeight]
    ring
  have hceJ (g : Fin 10 → F) : ce g ∈ J M :=
    (J M).sum_mem fun b _ => (J M).smul_mem (g b) (hcJ b)
  have hj : j ∈ J30 M := by
    apply (mem_J30 M).2
    refine ⟨fun a => ?_, ?_⟩
    · fin_cases a <;> exact hceJ _
    · funext t
      simp only [j, Pi.add_apply, Pi.mul_apply, Pi.zero_apply, Matrix.cons_val_zero,
        Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, hce]
      simp [g0, g1, g2]
      linear_combination 4 * hre t
  have htheta : Theta M j = -(∑ a, D (q a) • (quartWeight M a * h)) := by
    rw [Theta_apply]
    funext t
    rw [Finset.sum_apply, Pi.neg_apply, Finset.sum_apply, fin_sum_fifteen, Fin.sum_univ_three]
    simp only [Pi.mul_apply, Pi.smul_apply, smul_eq_mul, j, Matrix.cons_val_zero,
      Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, hce]
    simp [g0, g1, g2, quartWeight]
    by_cases ht : h t = 0
    · simp [ht]
    · have hpol :
          q 0 + q 1 * aVec M 1 t + q 2 * aVec M 2 t +
            q 3 * (aVec M 1 t * aVec M 1 t) + q 4 * (aVec M 1 t * aVec M 2 t) +
            q 5 * (aVec M 2 t * aVec M 2 t) +
            q 6 * (aVec M 1 t * aVec M 1 t * aVec M 1 t) +
            q 7 * (aVec M 1 t * aVec M 1 t * aVec M 2 t) +
            q 8 * (aVec M 1 t * aVec M 2 t * aVec M 2 t) +
            q 9 * (aVec M 2 t * aVec M 2 t * aVec M 2 t) +
            q 10 * (aVec M 1 t * aVec M 1 t * aVec M 1 t * aVec M 1 t) +
            q 11 * (aVec M 1 t * aVec M 1 t * aVec M 1 t * aVec M 2 t) +
            q 12 * (aVec M 1 t * aVec M 1 t * aVec M 2 t * aVec M 2 t) +
            q 13 * (aVec M 1 t * aVec M 2 t * aVec M 2 t * aVec M 2 t) +
            q 14 * (aVec M 2 t * aVec M 2 t * aVec M 2 t * aVec M 2 t) = 0 := by
        apply (mul_eq_zero.mp ?_).resolve_right ht
        linear_combination hre t
      have hd := congrArg (fun x : F => D x) hpol
      simp only [map_add, Derivation.leibniz, smul_eq_mul, alpha_derivative hm D hz,
        map_zero, cVec, Pi.sub_apply, Pi.mul_apply] at hd
      linear_combination h t * hd + 4 * bVec M 0 t * hre t
  have hK : Theta M j ∈ Kprime M := by
    rw [htheta]
    exact (Kprime M).neg_mem ((Kprime M).sum_mem fun a _ =>
      (Kprime M).smul_mem (D (q a)) (quart_mul_mem_Kprime hs hI a))
  have hj0 := syzygy_zero_of_Theta_mem hs hj hK
  have hind := degree_three_independent hm hV h0
  have grad (g : Fin 10 → F) (hg : ce g = 0) (b : Fin 10) : g b = 0 :=
    Fintype.linearIndependent_iff.mp hind g hg b
  have e0 := grad g0 (congrFun hj0 0)
  have e1 := grad g1 (congrFun hj0 1)
  have e2 := grad g2 (congrFun hj0 2)
  have hq1 : q 1 = 0 := by simpa [g1] using e1 0
  have hq2 : q 2 = 0 := by simpa [g2] using e2 0
  have hq4 : q 4 = 0 := by simpa [g1] using e1 2
  have hq6 : q 6 = 0 := by simpa [g0] using e0 6
  have hq7 : q 7 = 0 := by simpa [g0] using e0 7
  have hq8 : q 8 = 0 := by simpa [g0] using e0 8
  have hq9 : q 9 = 0 := by simpa [g0] using e0 9
  have hq11 : q 11 = 0 := by simpa [g2] using e2 6
  have hq13 : q 13 = 0 := by simpa [g1] using e1 9
  have h20 : 4 * q 0 = 0 := by simpa [g0] using e0 0
  have h23 : 2 * q 3 = 0 := by simpa [g0] using e0 3
  have h25 : 2 * q 5 = 0 := by simpa [g0] using e0 5
  have h210 : 4 * q 10 = 0 := by simpa [g1] using e1 6
  have h212 : 2 * q 12 = 0 := by simpa [g1] using e1 8
  have h214 : 4 * q 14 = 0 := by simpa [g2] using e2 9
  by_cases hTwo : (2 : F) = 0
  · have : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
    have : CharP F 2 := charP_of_prime_eq_zero Nat.prime_two (by exact_mod_cast hTwo)
    let f : Fin 6 → V := fun b => quadWeight M b * h
    have hf : LinearIndependent F f := degree_two_independent hm hH h0
    have hsq := pow_columns_independent 2 f hf ![q 0, q 3, q 5, q 10, q 12, q 14] (by
      intro t
      have ht := hre t
      rw [hq1, hq2, hq4, hq6, hq7, hq8, hq9, hq11, hq13] at ht
      simp [Fin.sum_univ_six, f, quadWeight]
      linear_combination h t * ht)
    have hq0 : q 0 = 0 := congrFun hsq 0
    have hq3 : q 3 = 0 := congrFun hsq 1
    have hq5 : q 5 = 0 := congrFun hsq 2
    have hq10 : q 10 = 0 := congrFun hsq 3
    have hq12 : q 12 = 0 := congrFun hsq 4
    have hq14 : q 14 = 0 := congrFun hsq 5
    fin_cases i <;> assumption
  · have hFour : (4 : F) ≠ 0 := by
      have : (4 : F) = 2 * 2 := by norm_num
      rw [this]
      exact mul_ne_zero hTwo hTwo
    have hq0 : q 0 = 0 := (mul_eq_zero.mp h20).resolve_left hFour
    have hq3 : q 3 = 0 := (mul_eq_zero.mp h23).resolve_left hTwo
    have hq5 : q 5 = 0 := (mul_eq_zero.mp h25).resolve_left hTwo
    have hq10 : q 10 = 0 := (mul_eq_zero.mp h210).resolve_left hFour
    have hq12 : q 12 = 0 := (mul_eq_zero.mp h212).resolve_left hTwo
    have hq14 : q 14 = 0 := (mul_eq_zero.mp h214).resolve_left hFour
    fin_cases i <;> assumption

/-! ### (7): the inner space `I` -/

/-- (7): `dim HP₁ + 3s ≤ 3n + w`. The Koszul map on `V₀³` lands in the kernel of the sum map
`H³ → HP₁`, and its own kernel embeds into `I`. -/
theorem finrank_HP1_le :
    finrank F (subP1 M (H M)) + 3 * finrank F (V0 M) ≤
      3 * finrank F (H M) + finrank F (Isp M) := by
  classical
  let σ := syzMap M
  let A := cube (H M)
  have hv (f : Fin 3 → V) (hf : ∀ i, f i ∈ H M) : σ f ∈ A.map σ := ⟨f, mem_cube.mpr hf, rfl⟩
  have hsurj : subP1 M (H M) ≤ A.map σ := by
    refine sup_le (sup_le ?_ ?_) ?_
    · intro x hx
      have := hv ![x, 0, 0] (fun i => by fin_cases i <;> first | exact hx | simp)
      simpa [σ, syzMap_apply] using this
    · rintro _ ⟨x, hx, rfl⟩
      have := hv ![0, x, 0] (fun i => by fin_cases i <;> first | exact hx | simp)
      simpa [σ, syzMap_apply] using this
    · rintro _ ⟨x, hx, rfl⟩
      have := hv ![0, 0, x] (fun i => by fin_cases i <;> first | exact hx | simp)
      simpa [σ, syzMap_apply] using this
  have hΔ : (cube (V0 M)).map (delta M) ≤ A ⊓ LinearMap.ker σ := by
    rintro _ ⟨f, hf, rfl⟩
    have hc := mem_cube.mp hf
    obtain ⟨h0H, h01, h02⟩ := mem_V0_iff.mp (hc 0)
    obtain ⟨h1H, h11, h12⟩ := mem_V0_iff.mp (hc 1)
    obtain ⟨h2H, h21, h22⟩ := mem_V0_iff.mp (hc 2)
    refine ⟨mem_cube.mpr fun i => ?_, (delta_props M f).1⟩
    rw [delta_apply]
    fin_cases i
    · exact (H M).add_mem h01 h12
    · exact (H M).add_mem ((H M).neg_mem h0H) h22
    · exact (H M).sub_mem ((H M).neg_mem h1H) h21
  have hker : finrank F ↥(cube (V0 M) ⊓ LinearMap.ker (delta M)) ≤ finrank F (Isp M) := by
    set B := cube (V0 M) ⊓ LinearMap.ker (delta M) with hB
    let p2 : (Fin 3 → V) →ₗ[F] V := LinearMap.proj 2
    have hrk := YangN3Teil3.finrank_map_add_finrank_inf_ker p2 B
    have hmap : B.map p2 ≤ Isp M := by
      rintro _ ⟨f, ⟨hf, hk⟩, rfl⟩
      obtain ⟨e0, e1⟩ := (delta_props M f).2.2.1.mp hk
      have hc := mem_cube.mp hf
      refine mem_Isp_iff.mpr ⟨hc 2, ?_, ?_⟩
      · have : aVec M 1 * f 2 = -(f 1) := by rw [e1, neg_neg]
        change aVec M 1 * f 2 ∈ V0 M
        rw [this]
        exact (V0 M).neg_mem (hc 1)
      · change aVec M 2 * f 2 ∈ V0 M
        rw [← e0]
        exact hc 0
    have hbot : B ⊓ LinearMap.ker p2 = ⊥ := by
      rw [eq_bot_iff]
      rintro f ⟨⟨-, hk⟩, h2⟩
      obtain ⟨e0, e1⟩ := (delta_props M f).2.2.1.mp hk
      have h2' : f 2 = 0 := h2
      rw [h2', mul_zero] at e0 e1
      rw [Submodule.mem_bot]
      funext i
      fin_cases i
      · exact e0
      · simpa using e1
      · exact h2'
    rw [hbot, finrank_bot] at hrk
    have := Submodule.finrank_mono hmap
    omega
  have hr1 := YangN3Teil3.finrank_map_add_finrank_inf_ker σ A
  have hr2 := YangN3Teil3.finrank_map_add_finrank_inf_ker (delta M) (cube (V0 M))
  rw [j30_finrank_cube] at hr1 hr2
  have h1 := Submodule.finrank_mono hsurj
  have h2 := Submodule.finrank_mono hΔ
  have h3 := Submodule.finrank_mono (inf_le_right : A ⊓ LinearMap.ker σ ≤ LinearMap.ker σ)
  have h4 : finrank F ↥(A ⊓ LinearMap.ker σ) = finrank F ↥(A ⊓ LinearMap.ker σ) := rfl
  omega

/-- (7), second form: `n + 3 ≤ 3v + w` when `n ≥ 2`. -/
theorem inner_space_bound (hm : Moves alg M) (h2 : 2 ≤ finrank F (H M)) :
    finrank F (H M) + 3 + 3 * finrank F (V0 M) ≤ 3 * finrank F (H M) + finrank F (Isp M) := by
  have hg := degree_two_growth hm (H M) le_rfl h2
  have hb := finrank_HP1_le (M := M)
  omega

/-! ### Evaluation of forms along the frame -/

/-- The evaluation point `(1, a₁(t), a₂(t))`. -/
def ptv (M : BilinearAlgorithm F 3 2 m r) (t : Fin r) : Fin 3 → F := ![1, aVec M 1 t, aVec M 2 t]

/-- `hP₂`: the span of the six quadratic multiples of `h`. -/
def quadSpan (M : BilinearAlgorithm F 3 2 m r) (h : V) : Submodule F V :=
  Submodule.span F (Set.range fun b : Fin 6 => quadWeight M b * h)

theorem line_span' (M : BilinearAlgorithm F 3 2 m r) (h : V) :
    subP1 M (Submodule.span F {h}) =
      Submodule.span F (Set.range (![h, aVec M 1 * h, aVec M 2 * h] : Fin 3 → V)) := by
  simp only [subP1, Submodule.map_span, Set.image_singleton, LinearMap.mulLeft_apply,
    ← Submodule.span_union]
  congr 1
  ext w
  constructor
  · intro hw
    simp only [Set.mem_union, Set.mem_singleton_iff] at hw
    rcases hw with (rfl | rfl) | rfl
    · exact ⟨0, rfl⟩
    · exact ⟨1, rfl⟩
    · exact ⟨2, rfl⟩
  · rintro ⟨i, rfl⟩
    fin_cases i <;> simp

theorem eval_ptv_toP3 (l : Fin 3 → F) (t : Fin r) :
    MvPolynomial.eval (ptv M t) (toP3 l) = l 0 + l 1 * aVec M 1 t + l 2 * aVec M 2 t := by
  simp [eval_toP3, ptv]

theorem line_vec_apply (l : Fin 3 → F) (h : V) (t : Fin r) :
    (∑ i, l i • (![h, aVec M 1 * h, aVec M 2 * h] : Fin 3 → V) i) t =
      h t * MvPolynomial.eval (ptv M t) (toP3 l) := by
  rw [eval_ptv_toP3]
  simp [Fin.sum_univ_three, Pi.mul_apply, Pi.smul_apply]
  ring

theorem mem_line_eval' {h w : V} (hw : w ∈ subP1 M (Submodule.span F {h})) :
    ∃ l : Fin 3 → F, ∀ t, w t = h t * MvPolynomial.eval (ptv M t) (toP3 l) := by
  rw [line_span'] at hw
  obtain ⟨l, hl⟩ := (Submodule.mem_span_range_iff_exists_fun F).mp hw
  exact ⟨l, fun t => by rw [← hl, line_vec_apply]⟩

theorem quad_vec_apply (Q : Fin 6 → F) (h : V) (t : Fin r) :
    (∑ b, Q b • (quadWeight M b * h)) t = h t * MvPolynomial.eval (ptv M t) (toP6 Q) := by
  rw [eval_toP6]
  simp [Fin.sum_univ_six, quadWeight, ptv, Pi.mul_apply, Pi.smul_apply]
  ring

theorem mem_quad_eval {h w : V} (hw : w ∈ quadSpan M h) :
    ∃ Q : Fin 6 → F, ∀ t, w t = h t * MvPolynomial.eval (ptv M t) (toP6 Q) := by
  obtain ⟨Q, hQ⟩ := (Submodule.mem_span_range_iff_exists_fun F).mp hw
  exact ⟨Q, fun t => by rw [← hQ, quad_vec_apply]⟩

theorem cube_vec_apply (c : Fin 10 → F) (h : V) (t : Fin r) :
    (∑ a, c a • (cubeWeight M a * h)) t = h t * MvPolynomial.eval (ptv M t) (toP10 c) := by
  rw [Finset.sum_apply, fin_sum_ten]
  simp [toP10, cubeWeight, ptv, Pi.mul_apply, Pi.smul_apply]
  ring

/-- (10) in polynomial form: a cubic form that kills `0 ≠ h ∈ V₀` along the frame is zero. -/
theorem cubic_form_zero (hm : Moves alg M) {h : V} (hV : h ∈ V0 M) (h0 : h ≠ 0)
    (c : Fin 10 → F) (hc : ∀ t, h t * MvPolynomial.eval (ptv M t) (toP10 c) = 0) : c = 0 := by
  funext a
  apply Fintype.linearIndependent_iff.mp (degree_three_independent hm hV h0) c
  funext t
  rw [cube_vec_apply, hc t, Pi.zero_apply]

theorem toP10_sub (c c' : Fin 10 → F) : toP10 (c - c') = toP10 c - toP10 c' := by
  simp [toP10, map_sub]
  ring

theorem toP10_injective {c c' : Fin 10 → F} (h : c - c' = 0) : toP10 c = toP10 c' := by
  rw [sub_eq_zero.mp h]

/-- Cross multiplication: if `l(a)h' = Q(a)h` and `l'(a)h' = Q'(a)h` along the frame, then the
cubic form `l'Q - lQ'` kills `h`. -/
theorem cross_relation (hm : Moves alg M) {h h' : V} (hV : h ∈ V0 M) (h0 : h ≠ 0)
    {l l' : Fin 3 → F} {Q Q' : Fin 6 → F}
    (e : ∀ t, h' t * MvPolynomial.eval (ptv M t) (toP3 l) =
      h t * MvPolynomial.eval (ptv M t) (toP6 Q))
    (e' : ∀ t, h' t * MvPolynomial.eval (ptv M t) (toP3 l') =
      h t * MvPolynomial.eval (ptv M t) (toP6 Q')) :
    toP3 l' * toP6 Q = toP3 l * toP6 Q' := by
  have hc := cubic_form_zero hm hV h0 (lqCoeff l' Q - lqCoeff l Q') (by
    intro t
    rw [toP10_sub, toP10_lqCoeff, toP10_lqCoeff, map_sub, map_mul, map_mul]
    linear_combination MvPolynomial.eval (ptv M t) (toP3 l) * e' t -
      MvPolynomial.eval (ptv M t) (toP3 l') * e t)
  have := toP10_injective hc
  rwa [toP10_lqCoeff, toP10_lqCoeff] at this

/-- K35a in polynomial form: a linear form that kills `0 ≠ g ∈ J` along the frame is zero. -/
theorem linear_form_zero (hm : Moves alg M) {g : V} (hJ : g ∈ J M) (l : Fin 3 → F)
    (hl : ∀ t, g t * MvPolynomial.eval (ptv M t) (toP3 l) = 0) (hl0 : l ≠ 0) : g = 0 := by
  by_contra hg
  apply hl0
  funext i
  apply Fintype.linearIndependent_iff.mp (degree_one_independent hm hJ hg) l
  funext t
  rw [line_vec_apply, hl t, Pi.zero_apply]

theorem line_vec_mem (h : V) (L : Fin 3 → F) :
    ∑ i, L i • (![h, aVec M 1 * h, aVec M 2 * h] : Fin 3 → V) i ∈ subP1 M (Submodule.span F {h}) := by
  rw [line_span']
  exact Submodule.sum_mem _ fun i _ => Submodule.smul_mem _ _ (Submodule.subset_span ⟨i, rfl⟩)

theorem line_vec_mem_J (hs : Scaled M) {h : V} (hH : h ∈ H M) (L : Fin 3 → F) :
    ∑ i, L i • (![h, aVec M 1 * h, aVec M 2 * h] : Fin 3 → V) i ∈ J M := by
  refine (J M).sum_mem fun i _ => (J M).smul_mem _ ?_
  fin_cases i
  · exact H_mem_J hH
  · exact a_mul_H_mem_J M hs 1 ⟨h, hH⟩
  · exact a_mul_H_mem_J M hs 2 ⟨h, hH⟩

/-- Two independent vectors of a subspace of dimension at least two. -/
theorem exists_two_independent (P : Submodule F V) (hP : 2 ≤ finrank F P) :
    ∃ w₁ w₂ : V, w₁ ∈ P ∧ w₂ ∈ P ∧ LinearIndependent F ![w₁, w₂] := by
  let w := Module.finBasis F P
  let e : Fin 2 → Fin (finrank F P) := Fin.castLE hP
  have hi := (w.linearIndependent.comp e (Fin.castLE_injective hP)).map' P.subtype (by simp)
  refine ⟨w (e 0), w (e 1), (w (e 0)).2, (w (e 1)).2, ?_⟩
  convert hi using 1
  funext j
  fin_cases j <;> rfl

/-- (11), the intersection step. For `0 ≠ h ∈ V₀` and `h' ∈ J` outside `hP₁`, the spaces
`h'P₁` and `hP₂` meet in dimension at most one. -/
theorem line_quad_inter_le_one (hm : Moves alg M) {h h' : V} (hV : h ∈ V0 M) (h0 : h ≠ 0)
    (hJ' : h' ∈ J M) (hnot : h' ∉ subP1 M (Submodule.span F {h})) :
    finrank F ↥(subP1 M (Submodule.span F {h'}) ⊓ quadSpan M h) ≤ 1 := by
  have hs := scaled_of_moves' hm
  have hH : h ∈ H M := famV0_V0_le_f0N M hV
  by_contra! hdim
  obtain ⟨w₁, w₂, hw₁, hw₂, hind⟩ := exists_two_independent _ hdim
  have hne := linearIndependent_fin2.mp hind
  simp only [Matrix.cons_val_one, Matrix.cons_val_zero] at hne
  obtain ⟨hw₂0, hprop'⟩ := hne
  obtain ⟨la, hla⟩ := mem_line_eval' hw₁.1
  obtain ⟨lb, hlb⟩ := mem_line_eval' hw₂.1
  obtain ⟨Qa, hQa⟩ := mem_quad_eval hw₁.2
  obtain ⟨Qb, hQb⟩ := mem_quad_eval hw₂.2
  have ea (t : Fin r) := (hla t).symm.trans (hQa t)
  have eb (t : Fin r) := (hlb t).symm.trans (hQb t)
  have hcross := cross_relation hm hV h0 eb ea
  have hlb0 : lb ≠ 0 := by
    rintro rfl
    apply hw₂0
    funext t
    rw [hlb t]
    simp [toP3]
  have hprop (c : F) : la ≠ c • lb := by
    rintro rfl
    apply hprop' c
    funext t
    rw [Pi.smul_apply, hla t, hlb t, toP3_smul, map_mul, MvPolynomial.eval_C, smul_eq_mul]
    ring
  obtain ⟨L, hL, -⟩ := koszul_factor (toP6_isHomogeneous Qb) hlb0 hprop hcross
  let g : V := h' - ∑ i, L i • (![h, aVec M 1 * h, aVec M 2 * h] : Fin 3 → V) i
  have hgJ : g ∈ J M := (J M).sub_mem hJ' (line_vec_mem_J hs hH L)
  have hg0 : g = 0 := linear_form_zero hm hgJ lb (fun t => by
    have ht := eb t
    rw [hL, map_mul] at ht
    simp only [g, Pi.sub_apply, line_vec_apply]
    linear_combination ht) hlb0
  apply hnot
  rw [sub_eq_zero.mp hg0]
  exact line_vec_mem h L

/-! ### (11) and (12): the profiles with `(n, s) = (7, 4)` and `(8, 5)` -/

theorem quad_mul_mem_H {h : V} (hI : h ∈ Isp M) (b : Fin 6) : quadWeight M b * h ∈ H M := by
  obtain ⟨hV, h1, h2⟩ := mem_Isp_iff.mp hI
  have e := mem_V0_iff.mp hV
  have e1 := mem_V0_iff.mp h1
  have e2 := mem_V0_iff.mp h2
  fin_cases b
  · change (1 : V) * h ∈ H M
    rw [one_mul]
    exact e.1
  · exact e.2.1
  · exact e.2.2
  · change aVec M 1 * aVec M 1 * h ∈ H M
    rw [mul_assoc]
    exact e1.2.1
  · change aVec M 1 * aVec M 2 * h ∈ H M
    rw [mul_assoc]
    exact e2.2.1
  · change aVec M 2 * aVec M 2 * h ∈ H M
    rw [mul_assoc]
    exact e2.2.2

theorem quadSpan_le_H {h : V} (hI : h ∈ Isp M) : quadSpan M h ≤ H M :=
  Submodule.span_le.mpr (by rintro _ ⟨b, rfl⟩; exact quad_mul_mem_H hI b)

theorem finrank_quadSpan (hm : Moves alg M) {h : V} (hH : h ∈ H M) (h0 : h ≠ 0) :
    finrank F (quadSpan M h) = 6 := by
  rw [quadSpan, finrank_span_eq_card (degree_two_independent hm hH h0), Fintype.card_fin]

theorem finrank_line (hm : Moves alg M) {h : V} (hJ : h ∈ J M) (h0 : h ≠ 0) :
    finrank F (subP1 M (Submodule.span F {h})) = 3 := by
  rw [line_span', finrank_span_eq_card (degree_one_independent hm hJ h0), Fintype.card_fin]

theorem line_le {X : Submodule F V} {h : V} (h0 : h ∈ X) (h1 : aVec M 1 * h ∈ X)
    (h2 : aVec M 2 * h ∈ X) : subP1 M (Submodule.span F {h}) ≤ X := by
  rw [line_span']
  refine Submodule.span_le.mpr ?_
  rintro _ ⟨i, rfl⟩
  fin_cases i
  · exact h0
  · exact h1
  · exact h2

/-- Profiles A15 and A16: `(n, s) = (7, 4)` is impossible in the moving frame, in every
characteristic. -/
theorem exclude_n7_s4 (hm : Moves alg M) (hn : finrank F (H M) = 7)
    (hs4 : finrank F (V0 M) = 4) : False := by
  have hb := inner_space_bound hm (by omega)
  have hw : 1 ≤ finrank F (Isp M) := by omega
  obtain ⟨h, hI, h0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot (p := Isp M)
    (fun hbot => by rw [hbot, finrank_bot] at hw; omega)
  have hV := Isp_le_V0 hI
  have hH : h ∈ H M := famV0_V0_le_f0N M hV
  obtain ⟨-, hI1, hI2⟩ := mem_Isp_iff.mp hI
  have hline : subP1 M (Submodule.span F {h}) ≤ V0 M := line_le hV hI1 hI2
  have h3 := finrank_line hm (H_mem_J hH) h0
  obtain ⟨h', hV', hnot⟩ : ∃ h' ∈ V0 M, h' ∉ subP1 M (Submodule.span F {h}) := by
    by_contra! hall
    have := Submodule.finrank_mono (show V0 M ≤ subP1 M (Submodule.span F {h}) from hall)
    omega
  have hH' := famV0_V0_le_f0N M hV'
  have h'0 : h' ≠ 0 := fun hz => hnot (hz ▸ Submodule.zero_mem _)
  obtain ⟨-, hV'1, hV'2⟩ := mem_V0_iff.mp hV'
  have hA3 := finrank_line hm (H_mem_J hH') h'0
  have hB6 := finrank_quadSpan hm hH h0
  have hAH : subP1 M (Submodule.span F {h'}) ≤ H M := line_le hH' hV'1 hV'2
  have hint := line_quad_inter_le_one hm hV h0 (H_mem_J hH') hnot
  have hsum := Submodule.finrank_sup_add_finrank_inf_eq (subP1 M (Submodule.span F {h'}))
    (quadSpan M h)
  have hsup := Submodule.finrank_mono (sup_le hAH (quadSpan_le_H hI))
  omega

/-- Cross multiplication for two lines and two quadratic relations. -/
theorem cross_relation' (hm : Moves alg M) {h h' : V} (hV : h ∈ V0 M) (h0 : h ≠ 0)
    {l l' : Fin 3 → F} {Q Q' : Fin 6 → F}
    (e : ∀ t, h t * MvPolynomial.eval (ptv M t) (toP3 l) =
      h' t * MvPolynomial.eval (ptv M t) (toP3 l'))
    (e' : ∀ t, h t * MvPolynomial.eval (ptv M t) (toP6 Q) =
      h' t * MvPolynomial.eval (ptv M t) (toP6 Q')) :
    toP3 l' * toP6 Q = toP3 l * toP6 Q' := by
  have hc := cubic_form_zero hm hV h0 (lqCoeff l' Q - lqCoeff l Q') (by
    intro t
    rw [toP10_sub, toP10_lqCoeff, toP10_lqCoeff, map_sub, map_mul, map_mul]
    linear_combination MvPolynomial.eval (ptv M t) (toP3 l') * e' t -
      MvPolynomial.eval (ptv M t) (toP6 Q') * e t)
  have := toP10_injective hc
  rwa [toP10_lqCoeff, toP10_lqCoeff] at this

/-- (12), the intersection step: for independent `h, h' ∈ I` the spaces `hP₂` and `h'P₂` meet
in dimension at most three. -/
theorem quad_quad_inter_le_three (hm : Moves alg M) {h h' : V} (hI : h ∈ Isp M)
    (hI' : h' ∈ Isp M) (hind : LinearIndependent F ![h, h']) (hs5 : finrank F (V0 M) ≤ 5) :
    finrank F ↥(quadSpan M h ⊓ quadSpan M h') ≤ 3 := by
  have hs := scaled_of_moves' hm
  have hne := linearIndependent_fin2.mp hind
  simp only [Matrix.cons_val_one, Matrix.cons_val_zero] at hne
  obtain ⟨h'0, hprop'⟩ := hne
  have h0 : h ≠ 0 := fun hz => hprop' 0 (by rw [zero_smul, hz])
  have hV := Isp_le_V0 hI
  have hV' := Isp_le_V0 hI'
  have hH : h ∈ H M := famV0_V0_le_f0N M hV
  have hH' : h' ∈ H M := famV0_V0_le_f0N M hV'
  obtain ⟨-, hI1, hI2⟩ := mem_Isp_iff.mp hI
  obtain ⟨-, hI'1, hI'2⟩ := mem_Isp_iff.mp hI'
  -- the two lines in `V₀` meet
  have hA := finrank_line hm (H_mem_J hH) h0
  have hA' := finrank_line hm (H_mem_J hH') h'0
  have hsum := Submodule.finrank_sup_add_finrank_inf_eq (subP1 M (Submodule.span F {h}))
    (subP1 M (Submodule.span F {h'}))
  have hsup := Submodule.finrank_mono (sup_le (line_le hV hI1 hI2) (line_le hV' hI'1 hI'2))
  obtain ⟨w0, hw0, hw00⟩ := Submodule.exists_mem_ne_zero_of_ne_bot
    (p := subP1 M (Submodule.span F {h}) ⊓ subP1 M (Submodule.span F {h'}))
    (fun hbot => by rw [hbot, finrank_bot] at hsum; omega)
  obtain ⟨l, hl⟩ := mem_line_eval' hw0.1
  obtain ⟨l', hl'⟩ := mem_line_eval' hw0.2
  have e0 (t : Fin r) := (hl t).symm.trans (hl' t)
  have hl0 : l ≠ 0 := by
    rintro rfl
    apply hw00
    funext t
    rw [hl t]
    simp [toP3]
  have hprop (c : F) : l' ≠ c • l := by
    rintro rfl
    have hg : h - c • h' = 0 := linear_form_zero hm
      ((J M).sub_mem (H_mem_J hH) ((J M).smul_mem c (H_mem_J hH'))) l (fun t => by
        have ht := e0 t
        rw [toP3_smul, map_mul, MvPolynomial.eval_C] at ht
        simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
        linear_combination ht) hl0
    exact hprop' c (sub_eq_zero.mp hg).symm
  -- every element of the intersection is `(lL)(a)h` for a linear form `L`
  let vv : Fin 3 → V := fun i t => h t * MvPolynomial.eval (ptv M t) (toP3 l) * ptv M t i
  have hle : quadSpan M h ⊓ quadSpan M h' ≤ Submodule.span F (Set.range vv) := by
    rintro w ⟨hw, hw'⟩
    obtain ⟨Q, hQ⟩ := mem_quad_eval hw
    obtain ⟨Q', hQ'⟩ := mem_quad_eval hw'
    have e' (t : Fin r) := (hQ t).symm.trans (hQ' t)
    obtain ⟨L, hL, -⟩ := koszul_factor (toP6_isHomogeneous Q) hl0 hprop
      (cross_relation' hm hV h0 e0 e')
    have hw_eq : w = ∑ i, L i • vv i := by
      funext t
      rw [hQ t, hL, map_mul, Finset.sum_apply]
      simp only [Fin.sum_univ_three, Pi.smul_apply, smul_eq_mul, vv, eval_ptv_toP3]
      simp [ptv]
      ring
    rw [hw_eq]
    exact Submodule.sum_mem _ fun i _ => Submodule.smul_mem _ _ (Submodule.subset_span ⟨i, rfl⟩)
  have := Submodule.finrank_mono hle
  have h3 : finrank F ↥(Submodule.span F (Set.range vv)) ≤ 3 := by
    simpa [Set.finrank] using finrank_range_le_card (R := F) vv
  omega

/-- Profile B16: `(n, s) = (8, 5)` is impossible in the moving frame, in every
characteristic. -/
theorem exclude_n8_s5 (hm : Moves alg M) (hn : finrank F (H M) = 8)
    (hs5 : finrank F (V0 M) = 5) : False := by
  have hb := inner_space_bound hm (by omega)
  obtain ⟨h, h', hI, hI', hind⟩ := exists_two_independent (Isp M) (by omega)
  have hne := linearIndependent_fin2.mp hind
  simp only [Matrix.cons_val_one, Matrix.cons_val_zero] at hne
  have h'0 := hne.1
  have h0 : h ≠ 0 := fun hz => hne.2 0 (by rw [zero_smul, hz])
  have hH : h ∈ H M := famV0_V0_le_f0N M (Isp_le_V0 hI)
  have hH' : h' ∈ H M := famV0_V0_le_f0N M (Isp_le_V0 hI')
  have hint := quad_quad_inter_le_three hm hI hI' hind (by omega)
  have hA := finrank_quadSpan hm hH h0
  have hA' := finrank_quadSpan hm hH' h'0
  have hsum := Submodule.finrank_sup_add_finrank_inf_eq (quadSpan M h) (quadSpan M h')
  have hsup := Submodule.finrank_mono (sup_le (quadSpan_le_H hI) (quadSpan_le_H hI'))
  omega

end Moving

/-! ### (16) in the case `B = 0`, `EE = 0`, `h* = 0` -/

section Fixed

open R328 (cLam lVec)

variable {K : Type u} [Field K] {m r : ℕ} (M : BilinearAlgorithm K 3 2 m r)

local notation "V" => (Fin r → K)
local notation "J" => S4BedingterAusschluss.Jspace
local notation "H" => S8.f0N

theorem lVec_direction' (i : Fin 2) : lVec M (direction i) = aVec M i.succ := by
  fin_cases i <;> funext t <;> simp [R328.lVec, direction]

theorem cLam_direction' (i : Fin 2) : cLam M (direction i) = cVec M i.succ := by
  fin_cases i <;> funext t <;> simp [R328.cLam, direction]

/-- `π : J → V` extended linearly to all of `V`. -/
theorem exists_piExt : ∃ g : V →ₗ[K] V, ∀ (v : V) (hv : v ∈ J M), g v = piJ M ⟨v, hv⟩ := by
  obtain ⟨g, hg⟩ := LinearMap.exists_extend (piJ M)
  exact ⟨g, fun v hv => by rw [← hg]; rfl⟩

/-- `ψ_J(j) = (π(j) + b₀j)|_Ω`, extended to `V` through an extension `g` of `π`. -/
def psiAmb (g : V →ₗ[K] V) : V →ₗ[K] V :=
  (onSet (Om M)).comp (g + LinearMap.mulLeft K (bVec M 0))

theorem psiAmb_H {g : V →ₗ[K] V} (hg : ∀ (v : V) (hv : v ∈ J M), g v = piJ M ⟨v, hv⟩)
    (h : H M) : psiAmb M g h = psi M h := by
  simp only [psiAmb, psi, LinearMap.comp_apply, LinearMap.add_apply, LinearMap.mulLeft_apply,
    Submodule.coe_subtype]
  rw [hg _ (famV0_f0N_le_J M h.2)]
  rfl

/-- (13): `ψ_J(a_λ h) = a_λ ψ(h) + u_λ(h)|_Ω - c_λ h` for every `h ∈ H`. -/
theorem psiAmb_lift (hs : Scaled M) {g : V →ₗ[K] V}
    (hg : ∀ (v : V) (hv : v ∈ J M), g v = piJ M ⟨v, hv⟩) (l : Fin 2 → K) (h : H M) :
    psiAmb M g (lVec M l * h) =
      lVec M l * psi M h + onSet (Om M) (uOnH M l h) - cLam M l * (h : V) := by
  have hJ : lVec M l * (h : V) ∈ J M := R328.lVec_mul_mem_J M l h.2
  have hpiNl : g (lVec M l * h) = R328.piNl M l h := by
    rw [hg _ hJ]
    rfl
  have hpiN : g h = R328.piN M h := by
    rw [hg _ (famV0_f0N_le_J M h.2)]
    rfl
  have hu := uOnH_formula' M l h
  simp only [psiAmb, psi, LinearMap.comp_apply, LinearMap.add_apply, LinearMap.mulLeft_apply,
    Submodule.coe_subtype, hpiNl]
  have e : R328.piNl M l h + bVec M 0 * (lVec M l * (h : V)) =
      lVec M l * (R328.piN M h + bVec M 0 * (h : V)) + uOnH M l h - cLam M l * (h : V) := by
    rw [hu]
    ring
  rw [e, map_sub, map_add, onSet_mul_left', onSet_Om_cLam_mul M hs]

/-- (16) with `B = 0`, `EE = 0` and `h* = 0`: the quadratic evaluation on `H⁶` is injective.
This is the kernel count of §2.1 when every `ψ`, `u_i` and the defect `h*` vanish. -/
theorem quadEval_H_injective (hs : Scaled M) (hpsi : ∀ h : H M, psi M h = 0)
    (hu : ∀ (i : Fin 2) (h : H M), uOnH M (direction i) h = 0)
    (hJ : J30 M ≤ (cube (H M)).map (delta M)) :
    Function.Injective (quadraticEval M (H M).subtype) := by
  obtain ⟨g, hg⟩ := exists_piExt M
  rw [← LinearMap.ker_eq_bot, eq_bot_iff]
  intro x hx
  rw [LinearMap.mem_ker] at hx
  have hxH (b : Fin 6) : (x b : V) ∈ H M := (x b).2
  have hsum : (x 0 : V) + aVec M 1 * x 1 + aVec M 2 * x 2 + aVec M 1 * aVec M 1 * x 3 +
      aVec M 1 * aVec M 2 * x 4 + aVec M 2 * aVec M 2 * x 5 = 0 := by
    rw [← hx]
    simp [quadraticEval, Fin.sum_univ_six, quadWeight]
    ring
  have haJ (i : Fin 3) {y : V} (hy : y ∈ H M) : aVec M i * y ∈ J M :=
    a_mul_H_mem_J M hs i ⟨y, hy⟩
  let j : Fin 3 → V := ![(x 0 : V) + aVec M 1 * x 1 + aVec M 2 * x 2,
    aVec M 1 * x 3 + aVec M 2 * x 4, aVec M 2 * x 5]
  have hj : j ∈ J30 M := by
    refine (mem_J30 M).2 ⟨fun i => ?_, ?_⟩
    · fin_cases i
      · exact (J M).add_mem ((J M).add_mem (famV0_f0N_le_J M (hxH 0)) (haJ 1 (hxH 1)))
          (haJ 2 (hxH 2))
      · exact (J M).add_mem (haJ 1 (hxH 3)) (haJ 2 (hxH 4))
      · exact haJ 2 (hxH 5)
    · simp only [j, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
        Matrix.head_cons, Matrix.tail_cons]
      linear_combination hsum
  obtain ⟨f, hf, hfj⟩ := hJ hj
  have hfc := mem_cube.mp hf
  rw [delta_apply] at hfj
  have E1 := congrFun hfj 0
  have E2 := congrFun hfj 1
  have E3 := congrFun hfj 2
  simp only [j, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
    Matrix.head_cons, Matrix.tail_cons] at E1 E2 E3
  let ψ := psiAmb M g
  have h0 {y : V} (hy : y ∈ H M) : ψ y = 0 := by
    rw [show y = ((⟨y, hy⟩ : H M) : V) from rfl, psiAmb_H M hg, hpsi]
  have h1 (i : Fin 2) {y : V} (hy : y ∈ H M) : ψ (aVec M i.succ * y) = -(cVec M i.succ * y) := by
    have := psiAmb_lift M hs hg (direction i) ⟨y, hy⟩
    rw [lVec_direction', cLam_direction', hpsi, hu, map_zero, mul_zero, zero_add, zero_sub]
      at this
    exact this
  have h11 {y : V} (hy : y ∈ H M) : ψ (aVec M 1 * y) = -(cVec M 1 * y) := h1 0 hy
  have h12 {y : V} (hy : y ∈ H M) : ψ (aVec M 2 * y) = -(cVec M 2 * y) := h1 1 hy
  have P1 := congrArg ψ E1
  have P2 := congrArg ψ E2
  have P3 := congrArg ψ E3
  simp only [map_add, map_sub, map_neg] at P1 P2 P3
  rw [h0 (hxH 0), h11 (hxH 1), h12 (hxH 2), h11 (hfc 0), h12 (hfc 1)] at P1
  rw [h11 (hxH 3), h12 (hxH 4), h0 (hfc 0), h12 (hfc 2)] at P2
  rw [h12 (hxH 5), h0 (hfc 1), h11 (hfc 2)] at P3
  -- third row: `c₁f₂ + c₂x₅ = 0`
  obtain ⟨hf2, hx5⟩ := c_comb_injective M hs (hfc 2) (hxH 5) (by linear_combination P3)
  -- second row: `c₁x₃ + c₂(x₄ - f₂) = 0`
  obtain ⟨hx3, hx4f⟩ := c_comb_injective M hs (hxH 3) ((H M).sub_mem (hxH 4) (hfc 2))
    (by linear_combination P2)
  -- first row: `c₁(x₁ - f₀) + c₂(x₂ - f₁) = 0`
  obtain ⟨hx1f, hx2f⟩ := c_comb_injective M hs ((H M).sub_mem (hxH 1) (hfc 0))
    ((H M).sub_mem (hxH 2) (hfc 1)) (by linear_combination P1)
  have hx4 : (x 4 : V) = 0 := by linear_combination hx4f + hf2
  have hf0 : f 0 = 0 := by
    linear_combination -E2 + aVec M 2 * hf2 - aVec M 1 * hx3 - aVec M 2 * hx4
  have hf1 : f 1 = 0 := by linear_combination -E3 - aVec M 1 * hf2 - aVec M 2 * hx5
  have hx1 : (x 1 : V) = 0 := by linear_combination hx1f + hf0
  have hx2 : (x 2 : V) = 0 := by linear_combination hx2f + hf1
  have hx0 : (x 0 : V) = 0 := by
    linear_combination -E1 + aVec M 1 * hf0 + aVec M 2 * hf1 - aVec M 1 * hx1 - aVec M 2 * hx2
  rw [Submodule.mem_bot]
  funext b
  apply Subtype.ext
  fin_cases b
  · exact hx0
  · exact hx1
  · exact hx2
  · exact hx3
  · exact hx4
  · exact hx5

/-- `h* = 0` gives `J³₀ = Δ(H³)`. -/
theorem J30_le_delta_of_hStar (hh : hStar M = 0) : J30 M ≤ (cube (H M)).map (delta M) := by
  have hImage : (cube (H M)).map (delta M) ≤ J30 M := by
    rintro _ ⟨h, hh, rfl⟩
    obtain ⟨hSyz, -, -, hCube⟩ := delta_props M h
    exact (mem_J30 M).mpr ⟨mem_cube.mp (hCube hh), by rwa [← syzMap_apply]⟩
  have hKer := famV0_finrank_ker_le M
  have hRank := LinearMap.finrank_range_add_finrank_ker ((delta M).domRestrict (cube (H M)))
  rw [LinearMap.range_domRestrict, j30_finrank_cube] at hRank
  have hle : finrank K (J30 M) ≤ finrank K ((cube (H M)).map (delta M)) := by
    simp only [hStar, ρ, n, s] at hh
    omega
  exact (Submodule.eq_of_le_of_finrank_le hImage hle).symm.le

end Fixed

section Moving16

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N

/-- §2.2: with `d = g = h* = 0` the quadratic evaluation on `H⁶` is injective, so
`6n ≤ dim S = r - 3m`. -/
theorem six_n_le_of_null_defects (hm : Moves alg M) (hs : Scaled M) (hd : d M = 0)
    (hg : g M = 0) (hh : hStar M = 0) : 6 * n M ≤ (r : ℤ) - 3 * (m : ℤ) := by
  let : Infinite F := infinite_ratFunc k
  obtain ⟨t, hgood⟩ := exists_good_direction M (k := F) hs
  have hb := bE_add_rE_le hm hs _ hgood.1
  have hbE : bE M = 0 := by omega
  have hpsi (h : H M) : psi M h = 0 := by
    have hr : LinearMap.range (psi M) = ⊥ := Submodule.finrank_eq_zero.mp hbE
    have : psi M h ∈ LinearMap.range (psi M) := ⟨h, rfl⟩
    rw [hr] at this
    exact (Submodule.mem_bot _).mp this
  have hEE := finrank_EE_le_d hm hs
  have hEE0 : EE M = ⊥ := Submodule.finrank_eq_zero.mp (by omega)
  have hu (i : Fin 2) (h : H M) : uOnH M (direction i) h = 0 := by
    have hE : h ∈ HE M := hpsi h
    have hmem : uOnHE M (direction i) ⟨h, hE⟩ ∈ EE M := by
      fin_cases i
      · exact Submodule.mem_sup_left ⟨⟨h, hE⟩, rfl⟩
      · exact Submodule.mem_sup_right ⟨⟨h, hE⟩, rfl⟩
    rw [hEE0] at hmem
    exact (Submodule.mem_bot _).mp hmem
  have hinj := quadEval_H_injective M hs hpsi hu (J30_le_delta_of_hStar M hh)
  have hHP2 : finrank F (HP2 M) = 6 * finrank F (H M) := by
    rw [HP2, LinearMap.finrank_range_of_inj hinj, Module.finrank_pi_fintype]
    simp
  have hS := Submodule.finrank_mono (HP2_le_S M hs)
  have hK := decomp_finrank_Kprime M
  have hgdef : g M = (finrank F (Kprime M) : ℤ) -
      finrank F (subP1 M (S4BedingterAusschluss.Jspace M)) := rfl
  unfold n
  omega

end Moving16

end YangBounds.Slope.Brent

namespace YangBounds

open Slope Slope.Brent K327 Module

universe u

/-- The finite case check at `m = 15`: only `(v, s) = (3, 4)` fits a length `5r ≤ 24·15 + 6`. -/
theorem fifteen_profile {r x v g d e hStar s : ℤ}
    (hx : x = 5 * r - 24 * 15) (hShort : x ≤ 6)
    (hv : 0 ≤ v) (hg : 0 ≤ g) (hd : 0 ≤ d) (he : 0 ≤ e) (hh : 0 ≤ hStar) (hs0 : 0 ≤ s)
    (hDIM1 : x = v + g + 2 * d + 2 * e + hStar)
    (hDIM2 : 5 * s = 3 * 15 - 8 * x + 10 * g + 15 * d + 15 * e + 5 * hStar)
    (hK39b : 2 ≤ s → 3 ≤ v) (hP11 : d = 0 → s = 0) (hS : s ≤ 3 * g + 6 * d) :
    v = 3 ∧ g = 0 ∧ d = 1 ∧ e = 0 ∧ hStar = 0 ∧ s = 4 := by
  have hxv : x = 0 ∨ x = 5 := by omega
  have hd3 : d ≤ 3 := by omega
  have hg6 : g ≤ 6 := by omega
  have he3 : e ≤ 3 := by omega
  rcases hxv with hx' | hx' <;> subst hx' <;>
    interval_cases d <;> interval_cases g <;> interval_cases e <;> omega

/-- The finite case check at `m = 16`: only the four profiles A16, B16, C16, D16 fit a length
`5r ≤ 24·16 + 6`. -/
theorem sixteen_profile {r x v g d e hStar s : ℤ}
    (hx : x = 5 * r - 24 * 16) (hShort : x ≤ 6)
    (hv : 0 ≤ v) (hg : 0 ≤ g) (hd : 0 ≤ d) (he : 0 ≤ e) (hh : 0 ≤ hStar) (hs0 : 0 ≤ s)
    (hDIM1 : x = v + g + 2 * d + 2 * e + hStar)
    (hDIM2 : 5 * s = 3 * 16 - 8 * x + 10 * g + 15 * d + 15 * e + 5 * hStar)
    (hK39b : 2 ≤ s → 3 ≤ v) (hP11 : d = 0 → s = 0) (hS : s ≤ 3 * g + 6 * d) :
    x = 6 ∧ ((v = 3 ∧ g = 0 ∧ d = 1 ∧ e = 0 ∧ hStar = 1 ∧ s = 4) ∨
      (v = 3 ∧ g = 1 ∧ d = 1 ∧ e = 0 ∧ hStar = 0 ∧ s = 5) ∨
      (v = 4 ∧ g = 0 ∧ d = 1 ∧ e = 0 ∧ hStar = 0 ∧ s = 3) ∨
      (v = 6 ∧ g = 0 ∧ d = 0 ∧ e = 0 ∧ hStar = 0 ∧ s = 0)) := by
  have hx6 : x = 6 := by
    have hxv : x = 1 ∨ x = 6 := by omega
    rcases hxv with hx' | hx'
    · subst hx'
      have hd0 : d = 0 := by omega
      have := hP11 hd0
      omega
    · exact hx'
  subst hx6
  refine ⟨rfl, ?_⟩
  have hd3 : d ≤ 3 := by omega
  have hg6 : g ≤ 6 := by omega
  have he3 : e ≤ 3 := by omega
  interval_cases d <;> interval_cases g <;> interval_cases e <;> norm_num <;> omega

/-- The profile filters of package 14 in a moving frame. -/
theorem moving_profile_filters {k : Type u} [Field k] {m r : ℕ}
    {alg : BilinearAlgorithm k 3 2 m r} {M : BilinearAlgorithm (RatFunc k) 3 2 m r}
    (hs : Scaled alg) (hf : FiberProp alg) (hsM : Scaled M) (hMoves : Moves alg M) :
    x M = 5 * (r : ℤ) - 24 * (m : ℤ) ∧ 0 ≤ v M ∧ 0 ≤ g M ∧ 0 ≤ d M ∧ 0 ≤ e M ∧
      0 ≤ hStar M ∧ 0 ≤ s M ∧
      x M = v M + g M + 2 * d M + 2 * e M + hStar M ∧
      5 * s M = 3 * (m : ℤ) - 8 * x M + 10 * g M + 15 * d M + 15 * e M + 5 * hStar M ∧
      (2 ≤ s M → 3 ≤ v M) ∧ (d M = 0 → s M = 0) ∧ s M ≤ 3 * g M + 6 * d M := by
  have hfM := moving_fiberProp hs hf hsM hMoves
  obtain ⟨hDIM1, hDIM2⟩ := slope_dimension_identities M hsM
  obtain ⟨hv, hg, hd, he, hh⟩ := koszul_defects_nonneg M hsM
  have hs0 : 0 ≤ s M := by unfold s; omega
  exact ⟨rfl, hv, hg, hd, he, hh, hs0, hDIM1, hDIM2, large_s_defect hMoves,
    fun hdZero => zero_d_s_eq_zero hMoves hsM hfM hdZero, s_bound_three hMoves hsM⟩

/-- Apply the case check at `m = 15` to a moving frame. -/
theorem exclude_short_scaled_fifteen {k : Type u} [Field k] {r : ℕ}
    (alg : BilinearAlgorithm k 3 2 15 r) (hs : Scaled alg) (hf : FiberProp alg)
    (hShort : 5 * r ≤ 24 * 15 + 6) : False := by
  obtain ⟨M, hsM, hMoves⟩ := exists_moving_frame alg hs
  obtain ⟨hx, hv, hg, hd, he, hh, hs0, hDIM1, hDIM2, hK39b, hP11, hS⟩ :=
    moving_profile_filters hs hf hsM hMoves
  obtain ⟨hv3, -, -, -, -, hs4⟩ := fifteen_profile hx (by omega) hv hg hd he hh hs0
    hDIM1 (by simpa using hDIM2) hK39b hP11 hS
  have hn : finrank (RatFunc k) (S8.f0N M) = 7 := by
    have : n M = 7 := by unfold v at hv3; omega
    unfold n at this
    omega
  have hs4' : finrank (RatFunc k) (Fam.V0 M) = 4 := by
    unfold s at hs4
    omega
  exact exclude_n7_s4 hMoves hn hs4'

/-- One step above Yang at `m = 15` for any algorithm, in every characteristic. -/
theorem yang_plus_one_fifteen_algorithm_length (K : Type u) [Field K] {r : ℕ}
    (alg : BilinearAlgorithm K 3 2 15 r) : 24 * 15 + 7 ≤ 5 * r := by
  classical
  by_contra! hShort
  let : Infinite (RatFunc K) := infinite_ratFunc K
  let base := alg.baseChange (RatFunc K)
  let r' := (Finset.univ.filter fun i => base.alpha i ≠ 0).card
  let trimmed : BilinearAlgorithm (RatFunc K) 3 2 15 r' := YangN3Teil2.removeZeroAlpha base
  have htrimmed : ∀ i, trimmed.alpha i ≠ 0 := YangN3Teil2.removeZeroAlpha_alpha_ne_zero base
  have hUpper : r' ≤ r := YangN3Teil2.removeZeroAlpha_length_le base
  obtain ⟨scaled, hs, -, hf⟩ := Fam.frame_gen trimmed htrimmed
  exact exclude_short_scaled_fifteen scaled hs hf (by omega)

/-- Goal 5 for `m = 15`: `24·15 + 7 ≤ 5 R_K(⟨3,2,15⟩)`, so `R_K(⟨3,2,15⟩) ≥ 74`, over every
field. -/
theorem lower_bound_yang_plus_one_fifteen (K : Type u) [Field K] :
    24 * 15 + 7 ≤ 5 * YangBounds.tensorRank K 3 2 15 := by
  obtain ⟨alg⟩ := tensorRank_attained (K := K) (n := 3) (l := 2) (m := 15)
  exact yang_plus_one_fifteen_algorithm_length K alg

/-- Profile D16 `(6,0,0,0,0,6,0)` at `m = 16`, `r = 78` falls: `36 = 6n ≤ r - 3m = 30`. -/
theorem exclude_D16_moving {k : Type u} [Field k] {r : ℕ}
    {alg : BilinearAlgorithm k 3 2 16 r} {M : BilinearAlgorithm (RatFunc k) 3 2 16 r}
    (hMoves : Moves alg M) (hsM : Scaled M) (hr : r = 78) (hn : n M = 6) (hd : d M = 0)
    (hg : g M = 0) (hh : hStar M = 0) : False := by
  have := six_n_le_of_null_defects hMoves hsM hd hg hh
  subst hr
  push_cast at this
  omega

/-- Goal 5 for `m = 16`: in every characteristic, an algorithm for `⟨3,2,16⟩` of length
`r ≤ 78` has length exactly 78, and its moving frame (after base change to `K(z)`, removal
of zero terms and the frame normalisation of package 11) has the profile
C16 = `(v,g,d,e,h*,n,s) = (4,0,1,0,0,7,3)`. The profiles A16, B16 and D16 are excluded. -/
theorem sixteen_short_profile (K : Type u) [Field K] {r : ℕ}
    (alg : BilinearAlgorithm K 3 2 16 r) (hShort : 5 * r ≤ 24 * 16 + 6) :
    ∃ (r' : ℕ) (scaled : BilinearAlgorithm (RatFunc K) 3 2 16 r')
      (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 16 r'),
      r' ≤ r ∧ Scaled scaled ∧ FiberProp scaled ∧ Moves scaled M ∧ Scaled M ∧ r' = 78 ∧
      v M = 4 ∧ g M = 0 ∧ d M = 1 ∧ e M = 0 ∧ hStar M = 0 ∧ n M = 7 ∧ s M = 3 := by
  classical
  let : Infinite (RatFunc K) := infinite_ratFunc K
  let base := alg.baseChange (RatFunc K)
  let r' := (Finset.univ.filter fun i => base.alpha i ≠ 0).card
  let trimmed : BilinearAlgorithm (RatFunc K) 3 2 16 r' := YangN3Teil2.removeZeroAlpha base
  have htrimmed : ∀ i, trimmed.alpha i ≠ 0 := YangN3Teil2.removeZeroAlpha_alpha_ne_zero base
  have hUpper : r' ≤ r := YangN3Teil2.removeZeroAlpha_length_le base
  obtain ⟨scaled, hs, -, hf⟩ := Fam.frame_gen trimmed htrimmed
  obtain ⟨M, hsM, hMoves⟩ := exists_moving_frame scaled hs
  obtain ⟨hx, hv, hg, hd, he, hh, hs0, hDIM1, hDIM2, hK39b, hP11, hS⟩ :=
    moving_profile_filters hs hf hsM hMoves
  obtain ⟨hx6, hcase⟩ := sixteen_profile hx (by omega) hv hg hd he hh hs0
    hDIM1 (by simpa using hDIM2) hK39b hP11 hS
  have hr' : r' = 78 := by omega
  have hnv : n M = v M + s M := by unfold v; ring
  rcases hcase with ⟨hv', hg', hd', he', hh', hs'⟩ | ⟨hv', hg', hd', he', hh', hs'⟩ |
      ⟨hv', hg', hd', he', hh', hs'⟩ | ⟨hv', hg', hd', he', hh', hs'⟩
  · exfalso
    have hn : finrank (RatFunc (RatFunc K)) (S8.f0N M) = 7 := by
      have : n M = 7 := by omega
      unfold n at this
      omega
    have hs4 : finrank (RatFunc (RatFunc K)) (Fam.V0 M) = 4 := by
      unfold s at hs'
      omega
    exact exclude_n7_s4 hMoves hn hs4
  · exfalso
    have hn : finrank (RatFunc (RatFunc K)) (S8.f0N M) = 8 := by
      have : n M = 8 := by omega
      unfold n at this
      omega
    have hs5 : finrank (RatFunc (RatFunc K)) (Fam.V0 M) = 5 := by
      unfold s at hs'
      omega
    exact exclude_n8_s5 hMoves hn hs5
  · exact ⟨r', scaled, M, hUpper, hs, hf, hMoves, hsM, hr', hv', hg', hd', he', hh',
      by omega, hs'⟩
  · exact (exclude_D16_moving hMoves hsM hr' (by omega) hd' hg' hh').elim

end YangBounds

open YangBounds.Slope.Brent in
#print axioms pow_columns_independent
open YangBounds.Slope.Brent in
#print axioms degree_three_independent
open YangBounds.Slope.Brent in
#print axioms degree_four_independent
open YangBounds.Slope.Brent in
#print axioms koszul_factor
open YangBounds.Slope.Brent in
#print axioms finrank_HP1_le
open YangBounds.Slope.Brent in
#print axioms inner_space_bound
open YangBounds.Slope.Brent in
#print axioms line_quad_inter_le_one
open YangBounds.Slope.Brent in
#print axioms exclude_n7_s4
open YangBounds.Slope.Brent in
#print axioms quad_quad_inter_le_three
open YangBounds.Slope.Brent in
#print axioms exclude_n8_s5
open YangBounds.Slope.Brent in
#print axioms psiAmb_lift
open YangBounds.Slope.Brent in
#print axioms quadEval_H_injective
open YangBounds.Slope.Brent in
#print axioms J30_le_delta_of_hStar
open YangBounds.Slope.Brent in
#print axioms six_n_le_of_null_defects
#print axioms YangBounds.fifteen_profile
#print axioms YangBounds.sixteen_profile
#print axioms YangBounds.moving_profile_filters
#print axioms YangBounds.exclude_short_scaled_fifteen
#print axioms YangBounds.yang_plus_one_fifteen_algorithm_length
#print axioms YangBounds.lower_bound_yang_plus_one_fifteen
#print axioms YangBounds.exclude_D16_moving
#print axioms YangBounds.sixteen_short_profile
