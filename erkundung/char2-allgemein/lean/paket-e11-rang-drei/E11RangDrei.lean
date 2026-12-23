module

public import YangBounds.E11Elf

@[expose] public section

/-! # E₁₁, the case `(k, L) = (11, 21)` with `u = 2`: rank three

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source for the outline: `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §4, paragraphs 8 and 9,
and the section "Nächster Schritt (genau benannt)" of `erkundung/char2-allgemein/opus-lean-e11-elf.md`.
-/

noncomputable section

namespace YangBounds.E11RangDrei

open Module S4BedingterAusschluss K327 Fam Fam3
open MovingFrame (mulP1 HP Hsp Tsp piU mem_Hsp mem_piU mul_mem_mulP1)
open E11Elf (crs3 Par)
open scoped Matrix

universe u

/-! ## The cubic identity `aᵀ B (a × a^[2]) = 0` (Astra §4, ninth paragraph) -/

section Cubic

variable {K : Type*} [Field K]

open MvPolynomial in
/-- The three Fano cubics `(X × X^[2])ⱼ` as polynomials. -/
def nPol : Fin 3 → MvPolynomial (Fin 3) K :=
  ![X 1 * X 2 ^ 2 - X 2 * X 1 ^ 2, X 2 * X 0 ^ 2 - X 0 * X 2 ^ 2, X 0 * X 1 ^ 2 - X 1 * X 0 ^ 2]

open MvPolynomial in
/-- The quartic `Xᵀ B (X × X^[2])`. -/
def quartic (B : Matrix (Fin 3) (Fin 3) K) : MvPolynomial (Fin 3) K :=
  ∑ i, ∑ j, X i * C (B i j) * nPol j

/-- The Fano cubics as functions (`E11Quadrik.N0`, `N1`, `N2`). -/
def nFun (x : Fin 3 → K) : Fin 3 → K :=
  ![E11Quadrik.N0 x, E11Quadrik.N1 x, E11Quadrik.N2 x]

open MvPolynomial in
theorem eval_quartic (B : Matrix (Fin 3) (Fin 3) K) (x : Fin 3 → K) :
    eval x (quartic B) = ∑ i, ∑ j, x i * B i j * nFun x j := by
  simp only [quartic, nPol, nFun, map_sum, map_mul, eval_X, eval_C]
  simp [Fin.sum_univ_three, E11Quadrik.N0, E11Quadrik.N1, E11Quadrik.N2]

open Polynomial in
/-- A linear polynomial `C p + X · C q` with zero product with `X² − X` is zero. -/
theorem lin_zero {p q : K} (h : (C p + X * C q) * (X ^ 2 - X) = 0) : p = 0 ∧ q = 0 := by
  have hX : (X ^ 2 - X : K[X]) ≠ 0 := by
    have e : (X ^ 2 - X : K[X]) = X * (X - C 1) := by rw [map_one]; ring
    rw [e]
    exact mul_ne_zero X_ne_zero (X_sub_C_ne_zero 1)
  have h0 := (mul_eq_zero.1 h).resolve_right hX
  have c0 := congrArg (fun p : Polynomial K => p.coeff 0) h0
  have c1 := congrArg (fun p : Polynomial K => p.coeff 1) h0
  simp at c0 c1
  exact ⟨c0, c1⟩

open MvPolynomial in
/-- Evaluation of `quartic B` along a line `![v₀, v₁, v₂]` of polynomials. -/
theorem aeval_quartic (B : Matrix (Fin 3) (Fin 3) K) (v : Fin 3 → Polynomial K) :
    aeval v (quartic B) = ∑ i, ∑ j, v i * Polynomial.C (B i j) *
      ![v 1 * v 2 ^ 2 - v 2 * v 1 ^ 2, v 2 * v 0 ^ 2 - v 0 * v 2 ^ 2,
        v 0 * v 1 ^ 2 - v 1 * v 0 ^ 2] j := by
  simp only [quartic, nPol, map_sum, map_mul, aeval_X, aeval_C]
  simp [Fin.sum_univ_three]

/-- **`aᵀ B (a × a^[2]) = 0` as a polynomial forces `B` scalar** (Astra §4, ninth paragraph,
"Die Identität aᵀB(a×a^[2])=0 zwingt B skalar"). Over any field: the coefficients along the
lines `(1, s, 0)`, `(1, 0, s)`, `(0, 1, s)`, `(1, 1, s)`, `(1, s, 1)`. -/
theorem scalar_of_quartic {B : Matrix (Fin 3) (Fin 3) K} (h : quartic B = 0) :
    ∀ i j, B i j = if i = j then B 0 0 else 0 := by
  open Polynomial in
  have line (v : Fin 3 → K[X]) := congrArg (MvPolynomial.aeval v) h
  have l1 := line ![1, X, 0]
  have l2 := line ![1, 0, X]
  have l3 := line ![0, 1, X]
  simp only [aeval_quartic, map_zero, Fin.sum_univ_three] at l1 l2 l3
  simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons,
    Matrix.tail_cons] at l1 l2 l3
  obtain ⟨b02, b12⟩ := lin_zero (p := B 0 2) (q := B 1 2) (by linear_combination l1)
  obtain ⟨b01, b21⟩ := lin_zero (p := B 0 1) (q := B 2 1) (by linear_combination -l2)
  obtain ⟨b10, b20⟩ := lin_zero (p := B 1 0) (q := B 2 0) (by linear_combination l3)
  have l4 := line ![1, 1, X]
  have l5 := line ![1, X, 1]
  simp only [aeval_quartic, map_zero, Fin.sum_univ_three] at l4 l5
  simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons,
    Matrix.tail_cons, b02, b12, b01, b21, b10, b20, map_zero] at l4 l5
  obtain ⟨b11, -⟩ := lin_zero (p := B 0 0 - B 1 1) (q := 0)
    (by rw [map_sub, map_zero]; linear_combination l4)
  obtain ⟨b22, -⟩ := lin_zero (p := B 2 2 - B 0 0) (q := 0)
    (by rw [map_sub, map_zero]; linear_combination l5)
  intro i j
  fin_cases i <;> fin_cases j <;> simp <;> first | assumption | linear_combination -b11 |
    linear_combination b22

/-- **Function form** over an infinite field: `Σ xᵢ Bᵢⱼ (x × x^[2])ⱼ = 0` for all `x` forces `B`
scalar. -/
theorem scalar_of_forall [Infinite K] {B : Matrix (Fin 3) (Fin 3) K}
    (h : ∀ x : Fin 3 → K, ∑ i, ∑ j, x i * B i j * nFun x j = 0) :
    ∀ i j, B i j = if i = j then B 0 0 else 0 :=
  scalar_of_quartic (MvPolynomial.funext fun x => by rw [eval_quartic, h, map_zero])

/-- The coefficients of the quadric `(v × L v)ᵢ` in the order of `E11Quadrik.Qe`. -/
def qcr (L : Matrix (Fin 3) (Fin 3) K) : Fin 3 → Fin 6 → K :=
  ![![0, L 2 1, -L 1 2, L 2 0, -L 1 0, L 2 2 - L 1 1],
    ![-L 2 0, 0, L 0 2, -L 2 1, L 0 0 - L 2 2, L 0 1],
    ![L 1 0, -L 0 1, 0, L 1 1 - L 0 0, L 1 2, -L 0 2]]

theorem Qe_qcr (L : Matrix (Fin 3) (Fin 3) K) (v : Fin 3 → K) (i : Fin 3) :
    E11Quadrik.Qe (qcr L i) v = crs3 v (L *ᵥ v) i := by
  fin_cases i <;>
    simp [qcr, E11Quadrik.Qe, crs3, Matrix.mulVec, dotProduct, Fin.sum_univ_three] <;> ring

/-- The cubic vector `C(v) = v × (X(v) L₀ v + Y(v) L₁ v)` with `X = Lf x`, `Y = Lf y`. -/
def Cv (L₀ L₁ : Matrix (Fin 3) (Fin 3) K) (x y v : Fin 3 → K) (i : Fin 3) : K :=
  crs3 v (L₀ *ᵥ v) i * E11Quadrik.Lf x v + crs3 v (L₁ *ᵥ v) i * E11Quadrik.Lf y v

theorem Cv_eq_fc (L₀ L₁ : Matrix (Fin 3) (Fin 3) K) (x y v : Fin 3 → K) (i : Fin 3) :
    Cv L₀ L₁ x y v i = E11Quadrik.fc (qcr L₀ i) (qcr L₁ i) x y v := by
  simp only [Cv, E11Quadrik.fc, Qe_qcr]

theorem Lf_crs3_left (x y : Fin 3 → K) : E11Quadrik.Lf x (crs3 x y) = 0 := by
  simp only [E11Quadrik.Lf, crs3, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
    Matrix.head_cons, Matrix.tail_cons]
  ring

theorem Lf_crs3_right (x y : Fin 3 → K) : E11Quadrik.Lf y (crs3 x y) = 0 := by
  simp only [E11Quadrik.Lf, crs3, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
    Matrix.head_cons, Matrix.tail_cons]
  ring

/-- **The cubic column vanishes identically** (Astra §4, ninth paragraph, "Bei d ist das linke
Kreuzprodukt null und d×d^[2]≠0. Also ist die kubische Spalte identisch null."). If
`C(v) = v × (X(v) L₀ v + Y(v) L₁ v)` vanishes at the seven binary points, then
`C = B (v × v^[2])` (`E11Quadrik.fc_eq`), `vᵀ C(v) = 0` makes `B` scalar, and `C(d) = 0` at
`d = x × y` with `d × d^[2] ≠ 0` makes it zero. -/
theorem Cv_eq_zero [Infinite K] {L₀ L₁ : Matrix (Fin 3) (Fin 3) K} {x y : Fin 3 → K}
    (hC : ∀ k i, Cv L₀ L₁ x y (E11Quadrik.bpt K k) i = 0) (hd : nFun (crs3 x y) ≠ 0)
    (v : Fin 3 → K) (i : Fin 3) : Cv L₀ L₁ x y v i = 0 := by
  set B : Matrix (Fin 3) (Fin 3) K := fun i =>
    ![E11Quadrik.n0c (qcr L₀ i) (qcr L₁ i) x y, E11Quadrik.n1c (qcr L₀ i) (qcr L₁ i) x y,
      E11Quadrik.n2c (qcr L₀ i) (qcr L₁ i) x y] with hB
  have hrep (v : Fin 3 → K) (i : Fin 3) : Cv L₀ L₁ x y v i = ∑ j, B i j * nFun v j := by
    rw [Cv_eq_fc, E11Quadrik.fc_eq (fun k => by rw [← Cv_eq_fc]; exact hC k i) v]
    simp [hB, nFun, Fin.sum_univ_three]
  have hdot (v : Fin 3 → K) : ∑ i, v i * Cv L₀ L₁ x y v i = 0 := by
    simp only [Cv, crs3, Matrix.mulVec, dotProduct, Fin.sum_univ_three, Matrix.cons_val_zero,
      Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons]
    ring
  have hq : ∀ v : Fin 3 → K, ∑ i, ∑ j, v i * B i j * nFun v j = 0 := fun v => by
    rw [← hdot v]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [hrep, Finset.mul_sum]
    exact Finset.sum_congr rfl fun j _ => by ring
  have hs := scalar_of_forall hq
  have hscal (v : Fin 3 → K) (i : Fin 3) : Cv L₀ L₁ x y v i = B 0 0 * nFun v i := by
    rw [hrep, Finset.sum_eq_single i]
    · rw [hs i i]; simp
    · intro j _ hj; rw [hs i j]; simp [Ne.symm hj]
    · simp
  have h0 : B 0 0 = 0 := by
    by_contra hb
    apply hd
    funext l
    have e := hscal (crs3 x y) l
    rw [Cv, Lf_crs3_left, Lf_crs3_right, mul_zero, mul_zero, add_zero] at e
    exact (mul_eq_zero.1 e.symm).resolve_left hb
  rw [hscal, h0, zero_mul]

/-- Three distinct nonzero elements of an infinite field. -/
theorem exists_three [Infinite K] :
    ∃ s₁ s₂ s₃ : K, s₁ ≠ 0 ∧ s₂ ≠ 0 ∧ s₃ ≠ 0 ∧ s₁ ≠ s₂ ∧ s₁ ≠ s₃ ∧ s₂ ≠ s₃ := by
  classical
  obtain ⟨s₁, h1⟩ := Infinite.exists_notMem_finset ({0} : Finset K)
  obtain ⟨s₂, h2⟩ := Infinite.exists_notMem_finset ({0, s₁} : Finset K)
  obtain ⟨s₃, h3⟩ := Infinite.exists_notMem_finset ({0, s₁, s₂} : Finset K)
  simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at h1 h2 h3
  exact ⟨s₁, s₂, s₃, h1, h2.1, h3.1, Ne.symm h2.2, Ne.symm h3.2.1, Ne.symm h3.2.2⟩

/-- A quadratic polynomial vanishing at three distinct points has constant term zero. -/
theorem vander {α β γ s₁ s₂ s₃ : K} (h12 : s₁ ≠ s₂) (h13 : s₁ ≠ s₃) (h23 : s₂ ≠ s₃)
    (e₁ : α + s₁ * β + s₁ ^ 2 * γ = 0) (e₂ : α + s₂ * β + s₂ ^ 2 * γ = 0)
    (e₃ : α + s₃ * β + s₃ ^ 2 * γ = 0) : α = 0 := by
  have hV : (s₁ - s₂) * (s₁ - s₃) * (s₂ - s₃) ≠ 0 :=
    mul_ne_zero (mul_ne_zero (sub_ne_zero.2 h12) (sub_ne_zero.2 h13)) (sub_ne_zero.2 h23)
  have : (s₁ - s₂) * (s₁ - s₃) * (s₂ - s₃) * α = 0 := by
    linear_combination s₂ * s₃ * (s₂ - s₃) * e₁ - s₁ * s₃ * (s₁ - s₃) * e₂ +
      s₁ * s₂ * (s₁ - s₂) * e₃
  exact (mul_eq_zero.1 this).resolve_left hV

theorem crs3_add_smul (L : Matrix (Fin 3) (Fin 3) K) (d e : Fin 3 → K) (s : K) (i : Fin 3) :
    crs3 (d + s • e) (L *ᵥ (d + s • e)) i =
      crs3 d (L *ᵥ d) i + s * (crs3 d (L *ᵥ e) i + crs3 e (L *ᵥ d) i) +
        s ^ 2 * crs3 e (L *ᵥ e) i := by
  fin_cases i <;>
    simp [crs3, Matrix.mulVec, dotProduct, Fin.sum_univ_three] <;> ring

/-- **The zero `d = x × y` is an eigenvector** of `L₀` and `L₁` once `C ≡ 0`. Along
`d + s e` with `X(e) ≠ 0 = Y(e)` the cubic is `s X(e) (v × L₀ v)`. -/
theorem eigen_d [Infinite K] {L₀ L₁ : Matrix (Fin 3) (Fin 3) K} {x y : Fin 3 → K}
    (hC : ∀ v i, Cv L₀ L₁ x y v i = 0) (hd : crs3 x y ≠ 0) :
    crs3 (crs3 x y) (L₀ *ᵥ crs3 x y) = 0 ∧ crs3 (crs3 x y) (L₁ *ᵥ crs3 x y) = 0 := by
  classical
  set d := crs3 x y with hdd
  obtain ⟨k, hk⟩ := Function.ne_iff.1 hd
  have hdk : d k ≠ 0 := hk
  obtain ⟨s₁, s₂, s₃, h1, h2, h3, h12, h13, h23⟩ := exists_three (K := K)
  -- `e = y × e_k` with `X(e) = d_k`, `Y(e) = 0`; `e' = x × e_k` with `X(e') = 0`, `Y(e') = -d_k`
  have key (L : Matrix (Fin 3) (Fin 3) K) (e : Fin 3 → K) (c : K) (hc : c ≠ 0)
      (hv : ∀ s, ∀ i, s * c * crs3 (d + s • e) (L *ᵥ (d + s • e)) i = 0) :
      crs3 d (L *ᵥ d) = 0 := by
    funext i
    have e1 := hv s₁ i; have e2 := hv s₂ i; have e3 := hv s₃ i
    rw [crs3_add_smul] at e1 e2 e3
    exact vander h12 h13 h23
      ((mul_eq_zero.1 e1).resolve_left (mul_ne_zero h1 hc))
      ((mul_eq_zero.1 e2).resolve_left (mul_ne_zero h2 hc))
      ((mul_eq_zero.1 e3).resolve_left (mul_ne_zero h3 hc))
  have hXd : E11Quadrik.Lf x d = 0 := Lf_crs3_left x y
  have hYd : E11Quadrik.Lf y d = 0 := Lf_crs3_right x y
  set e := crs3 y (Pi.single k 1) with he
  set e' := crs3 x (Pi.single k 1) with he'
  have hXe : E11Quadrik.Lf x e = d k := by
    fin_cases k <;> simp [he, hdd, E11Quadrik.Lf, crs3] <;> ring
  have hYe : E11Quadrik.Lf y e = 0 := by
    fin_cases k <;> simp [he, E11Quadrik.Lf, crs3] <;> ring
  have hXe' : E11Quadrik.Lf x e' = 0 := by
    fin_cases k <;> simp [he', E11Quadrik.Lf, crs3] <;> ring
  have hYe' : E11Quadrik.Lf y e' = -d k := by
    fin_cases k <;> simp [he', hdd, E11Quadrik.Lf, crs3] <;> ring
  have hlin (r v w : Fin 3 → K) (s : K) :
      E11Quadrik.Lf r (v + s • w) = E11Quadrik.Lf r v + s * E11Quadrik.Lf r w := by
    simp only [E11Quadrik.Lf, Pi.add_apply, Pi.smul_apply, smul_eq_mul]; ring
  refine ⟨key L₀ e (d k) hdk fun s i => ?_, key L₁ e' (-d k) (neg_ne_zero.2 hdk) fun s i => ?_⟩
  · have := hC (d + s • e) i
    rw [Cv, hlin, hlin, hXd, hYd, hXe, hYe] at this
    linear_combination this
  · have := hC (d + s • e') i
    rw [Cv, hlin, hlin, hXd, hYd, hXe', hYe'] at this
    linear_combination this

/-- **Pointwise conclusion.** With `C ≡ 0` and the relation `Y(a) h₀ = X(a) h₁`, the triple
`(a × L₀ a) h₀ + (a × L₁ a) h₁` vanishes. -/
theorem cross_zero [Infinite K] {L₀ L₁ : Matrix (Fin 3) (Fin 3) K} {x y : Fin 3 → K}
    (hC : ∀ v i, Cv L₀ L₁ x y v i = 0) (hd : crs3 x y ≠ 0) {a : Fin 3 → K} {h₀ h₁ : K}
    (hrel : E11Quadrik.Lf y a * h₀ = E11Quadrik.Lf x a * h₁) (i : Fin 3) :
    crs3 a (L₀ *ᵥ a) i * h₀ + crs3 a (L₁ *ᵥ a) i * h₁ = 0 := by
  by_cases hX : E11Quadrik.Lf x a = 0
  · by_cases hY : E11Quadrik.Lf y a = 0
    · -- `a ∥ d`
      have hpar : Par a (crs3 x y) := by
        refine E11Elf.par_of_perp ?_ ?_
        · simpa [E11Quadrik.Lf, Fin.sum_univ_three, mul_comm] using hX
        · simpa [E11Quadrik.Lf, Fin.sum_univ_three, mul_comm] using hY
      obtain ⟨k, hk⟩ := Function.ne_iff.1 hd
      have ha : a = (a k / crs3 x y k) • crs3 x y := by
        funext l
        simp only [Pi.smul_apply, smul_eq_mul]
        rw [div_mul_eq_mul_div, eq_div_iff hk]
        exact hpar l k
      obtain ⟨e0, e1⟩ := eigen_d hC hd
      have hs (L : Matrix (Fin 3) (Fin 3) K) (c : K) (hL : crs3 (crs3 x y) (L *ᵥ crs3 x y) = 0) :
          crs3 (c • crs3 x y) (L *ᵥ (c • crs3 x y)) i = 0 := by
        have := congrFun hL i
        rw [Matrix.mulVec_smul]
        fin_cases i <;> simp only [crs3, Pi.smul_apply, smul_eq_mul, Fin.zero_eta, Fin.mk_one,
          Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
          Matrix.head_cons, Matrix.tail_cons, Pi.zero_apply] at this ⊢ <;>
          linear_combination c ^ 2 * this
      rw [ha, hs L₀ _ e0, hs L₁ _ e1]
      ring
    · have := hC a i
      rw [Cv] at this
      apply mul_left_cancel₀ hY
      linear_combination h₁ * this + crs3 a (L₀ *ᵥ a) i * hrel
  · have := hC a i
    rw [Cv] at this
    apply mul_left_cancel₀ hX
    linear_combination h₀ * this - crs3 a (L₁ *ᵥ a) i * hrel


/-- `L` is a multiple of the identity (entrywise). -/
def IsScal (L : Matrix (Fin 3) (Fin 3) K) : Prop :=
  L 0 1 = 0 ∧ L 0 2 = 0 ∧ L 1 0 = 0 ∧ L 1 2 = 0 ∧ L 2 0 = 0 ∧ L 2 1 = 0 ∧ L 1 1 = L 0 0 ∧
    L 2 2 = L 0 0

theorem IsScal.mulVec {L : Matrix (Fin 3) (Fin 3) K} (h : IsScal L) (v : Fin 3 → K) :
    L *ᵥ v = L 0 0 • v := by
  obtain ⟨h01, h02, h10, h12, h20, h21, h11, h22⟩ := h
  funext i
  fin_cases i <;> simp [Matrix.mulVec, dotProduct, Fin.sum_univ_three, h01, h02, h10, h12, h20,
    h21, h11, h22]

/-- The seven quadruples of binary points off a Fano line (`E11Quadrik.bpt` numbering). -/
def quad : Fin 7 → Fin 4 → Fin 7 :=
  ![![2, 4, 5, 6], ![1, 3, 5, 6], ![0, 3, 4, 6], ![1, 2, 3, 4], ![0, 2, 3, 5], ![0, 1, 4, 5],
    ![0, 1, 2, 6]]

/-- **Two points miss some quadruple**: the complement of a line through them. -/
theorem exists_quad (i j : Fin 7) : ∃ l, ∀ m, quad l m ≠ i ∧ quad l m ≠ j := by
  revert i j; decide

macro "crs_norm" : tactic =>
  `(tactic| (simp only [crs3, E11Quadrik.bpt, Matrix.mulVec, dotProduct, Fin.sum_univ_three,
    Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons,
    Matrix.tail_cons, Matrix.cons_val, Pi.zero_apply]; ring))

theorem scalar_quad0 {L : Matrix (Fin 3) (Fin 3) K} (h0 : crs3 (E11Quadrik.bpt K 2) (L *ᵥ E11Quadrik.bpt K 2) = 0)
    (h1 : crs3 (E11Quadrik.bpt K 4) (L *ᵥ E11Quadrik.bpt K 4) = 0)
    (h2 : crs3 (E11Quadrik.bpt K 5) (L *ᵥ E11Quadrik.bpt K 5) = 0)
    (h3 : crs3 (E11Quadrik.bpt K 6) (L *ᵥ E11Quadrik.bpt K 6) = 0) :
    IsScal L := by
  have h00 := congrFun h0 0
  have h01 := congrFun h0 1
  have h02 := congrFun h0 2
  have h10 := congrFun h1 0
  have h11 := congrFun h1 1
  have h12 := congrFun h1 2
  have h20 := congrFun h2 0
  have h21 := congrFun h2 1
  have h22 := congrFun h2 2
  have h30 := congrFun h3 0
  have h31 := congrFun h3 1
  have h32 := congrFun h3 2
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · linear_combination (norm := crs_norm) (-1) * h01 + (1) * h21
  · linear_combination (norm := crs_norm) (1) * h01
  · linear_combination (norm := crs_norm) (1) * h00 + (-1) * h10
  · linear_combination (norm := crs_norm) (-1) * h00
  · linear_combination (norm := crs_norm) (1) * h00 + (-1) * h10 + (-1) * h20 + (1) * h30
  · linear_combination (norm := crs_norm) (-1) * h01 + (1) * h11 + (1) * h21 + (-1) * h31
  · linear_combination (norm := crs_norm) (1) * h10 + (1) * h21 + (-1) * h30 + (-1) * h31
  · linear_combination (norm := crs_norm) (-1) * h00 + (1) * h01 + (1) * h10 + (-1) * h11 + (1) * h20 + (-1) * h30

theorem scalar_quad1 {L : Matrix (Fin 3) (Fin 3) K} (h0 : crs3 (E11Quadrik.bpt K 1) (L *ᵥ E11Quadrik.bpt K 1) = 0)
    (h1 : crs3 (E11Quadrik.bpt K 3) (L *ᵥ E11Quadrik.bpt K 3) = 0)
    (h2 : crs3 (E11Quadrik.bpt K 5) (L *ᵥ E11Quadrik.bpt K 5) = 0)
    (h3 : crs3 (E11Quadrik.bpt K 6) (L *ᵥ E11Quadrik.bpt K 6) = 0) :
    IsScal L := by
  have h00 := congrFun h0 0
  have h01 := congrFun h0 1
  have h02 := congrFun h0 2
  have h10 := congrFun h1 0
  have h11 := congrFun h1 1
  have h12 := congrFun h1 2
  have h20 := congrFun h2 0
  have h21 := congrFun h2 1
  have h22 := congrFun h2 2
  have h30 := congrFun h3 0
  have h31 := congrFun h3 1
  have h32 := congrFun h3 2
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · linear_combination (norm := crs_norm) (-1) * h02
  · linear_combination (norm := crs_norm) (1) * h02 + (1) * h21
  · linear_combination (norm := crs_norm) (-1) * h00 + (1) * h10 + (1) * h20 + (-1) * h30
  · linear_combination (norm := crs_norm) (1) * h02 + (-1) * h12 + (1) * h21 + (-1) * h30 + (-1) * h31
  · linear_combination (norm := crs_norm) (-1) * h00 + (1) * h10
  · linear_combination (norm := crs_norm) (1) * h00
  · linear_combination (norm := crs_norm) (1) * h00 + (-1) * h02 + (-1) * h10 + (1) * h12 + (-1) * h20 + (1) * h30
  · linear_combination (norm := crs_norm) (-1) * h10 + (1) * h21 + (-1) * h31

theorem scalar_quad2 {L : Matrix (Fin 3) (Fin 3) K} (h0 : crs3 (E11Quadrik.bpt K 0) (L *ᵥ E11Quadrik.bpt K 0) = 0)
    (h1 : crs3 (E11Quadrik.bpt K 3) (L *ᵥ E11Quadrik.bpt K 3) = 0)
    (h2 : crs3 (E11Quadrik.bpt K 4) (L *ᵥ E11Quadrik.bpt K 4) = 0)
    (h3 : crs3 (E11Quadrik.bpt K 6) (L *ᵥ E11Quadrik.bpt K 6) = 0) :
    IsScal L := by
  have h00 := congrFun h0 0
  have h01 := congrFun h0 1
  have h02 := congrFun h0 2
  have h10 := congrFun h1 0
  have h11 := congrFun h1 1
  have h12 := congrFun h1 2
  have h20 := congrFun h2 0
  have h21 := congrFun h2 1
  have h22 := congrFun h2 2
  have h30 := congrFun h3 0
  have h31 := congrFun h3 1
  have h32 := congrFun h3 2
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · linear_combination (norm := crs_norm) (1) * h01 + (1) * h10 + (-1) * h21 + (1) * h31
  · linear_combination (norm := crs_norm) (-1) * h02 + (1) * h12 + (-1) * h20 + (1) * h30 + (1) * h31
  · linear_combination (norm := crs_norm) (1) * h02
  · linear_combination (norm := crs_norm) (-1) * h02 + (-1) * h20
  · linear_combination (norm := crs_norm) (-1) * h01
  · linear_combination (norm := crs_norm) (1) * h01 + (1) * h10
  · linear_combination (norm := crs_norm) (1) * h01 + (-1) * h02 + (1) * h10 + (1) * h12 + (-1) * h21 + (1) * h31
  · linear_combination (norm := crs_norm) (1) * h01 + (-1) * h02 + (1) * h12 + (-1) * h20 + (-1) * h21 + (1) * h30 + (1) * h31

theorem scalar_quad3 {L : Matrix (Fin 3) (Fin 3) K} (h0 : crs3 (E11Quadrik.bpt K 1) (L *ᵥ E11Quadrik.bpt K 1) = 0)
    (h1 : crs3 (E11Quadrik.bpt K 2) (L *ᵥ E11Quadrik.bpt K 2) = 0)
    (h2 : crs3 (E11Quadrik.bpt K 3) (L *ᵥ E11Quadrik.bpt K 3) = 0)
    (h3 : crs3 (E11Quadrik.bpt K 4) (L *ᵥ E11Quadrik.bpt K 4) = 0) :
    IsScal L := by
  have h00 := congrFun h0 0
  have h01 := congrFun h0 1
  have h02 := congrFun h0 2
  have h10 := congrFun h1 0
  have h11 := congrFun h1 1
  have h12 := congrFun h1 2
  have h20 := congrFun h2 0
  have h21 := congrFun h2 1
  have h22 := congrFun h2 2
  have h30 := congrFun h3 0
  have h31 := congrFun h3 1
  have h32 := congrFun h3 2
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · linear_combination (norm := crs_norm) (-1) * h02
  · linear_combination (norm := crs_norm) (1) * h11
  · linear_combination (norm := crs_norm) (1) * h10 + (-1) * h30
  · linear_combination (norm := crs_norm) (-1) * h10
  · linear_combination (norm := crs_norm) (-1) * h00 + (1) * h20
  · linear_combination (norm := crs_norm) (1) * h00
  · linear_combination (norm := crs_norm) (-1) * h02 + (-1) * h10 + (1) * h22 + (1) * h30
  · linear_combination (norm := crs_norm) (1) * h00 + (1) * h11 + (-1) * h20 + (-1) * h31

theorem scalar_quad4 {L : Matrix (Fin 3) (Fin 3) K} (h0 : crs3 (E11Quadrik.bpt K 0) (L *ᵥ E11Quadrik.bpt K 0) = 0)
    (h1 : crs3 (E11Quadrik.bpt K 2) (L *ᵥ E11Quadrik.bpt K 2) = 0)
    (h2 : crs3 (E11Quadrik.bpt K 3) (L *ᵥ E11Quadrik.bpt K 3) = 0)
    (h3 : crs3 (E11Quadrik.bpt K 5) (L *ᵥ E11Quadrik.bpt K 5) = 0) :
    IsScal L := by
  have h00 := congrFun h0 0
  have h01 := congrFun h0 1
  have h02 := congrFun h0 2
  have h10 := congrFun h1 0
  have h11 := congrFun h1 1
  have h12 := congrFun h1 2
  have h20 := congrFun h2 0
  have h21 := congrFun h2 1
  have h22 := congrFun h2 2
  have h30 := congrFun h3 0
  have h31 := congrFun h3 1
  have h32 := congrFun h3 2
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · linear_combination (norm := crs_norm) (-1) * h11 + (1) * h31
  · linear_combination (norm := crs_norm) (1) * h11
  · linear_combination (norm := crs_norm) (1) * h02
  · linear_combination (norm := crs_norm) (-1) * h10
  · linear_combination (norm := crs_norm) (-1) * h01
  · linear_combination (norm := crs_norm) (1) * h01 + (1) * h20
  · linear_combination (norm := crs_norm) (-1) * h02 + (-1) * h11 + (1) * h22 + (1) * h31
  · linear_combination (norm := crs_norm) (-1) * h01 + (-1) * h02 + (-1) * h10 + (-1) * h11 + (-1) * h20 + (1) * h22 + (1) * h30 + (1) * h31

theorem scalar_quad5 {L : Matrix (Fin 3) (Fin 3) K} (h0 : crs3 (E11Quadrik.bpt K 0) (L *ᵥ E11Quadrik.bpt K 0) = 0)
    (h1 : crs3 (E11Quadrik.bpt K 1) (L *ᵥ E11Quadrik.bpt K 1) = 0)
    (h2 : crs3 (E11Quadrik.bpt K 4) (L *ᵥ E11Quadrik.bpt K 4) = 0)
    (h3 : crs3 (E11Quadrik.bpt K 5) (L *ᵥ E11Quadrik.bpt K 5) = 0) :
    IsScal L := by
  have h00 := congrFun h0 0
  have h01 := congrFun h0 1
  have h02 := congrFun h0 2
  have h10 := congrFun h1 0
  have h11 := congrFun h1 1
  have h12 := congrFun h1 2
  have h20 := congrFun h2 0
  have h21 := congrFun h2 1
  have h22 := congrFun h2 2
  have h30 := congrFun h3 0
  have h31 := congrFun h3 1
  have h32 := congrFun h3 2
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · linear_combination (norm := crs_norm) (-1) * h12
  · linear_combination (norm := crs_norm) (1) * h12 + (1) * h31
  · linear_combination (norm := crs_norm) (1) * h02
  · linear_combination (norm := crs_norm) (-1) * h02 + (-1) * h20
  · linear_combination (norm := crs_norm) (-1) * h01
  · linear_combination (norm := crs_norm) (1) * h10
  · linear_combination (norm := crs_norm) (1) * h01 + (1) * h02 + (1) * h10 + (1) * h12 + (1) * h20 + (-1) * h21 + (-1) * h30 + (1) * h31
  · linear_combination (norm := crs_norm) (1) * h01 + (1) * h12 + (-1) * h21 + (1) * h31

theorem scalar_quad6 {L : Matrix (Fin 3) (Fin 3) K} (h0 : crs3 (E11Quadrik.bpt K 0) (L *ᵥ E11Quadrik.bpt K 0) = 0)
    (h1 : crs3 (E11Quadrik.bpt K 1) (L *ᵥ E11Quadrik.bpt K 1) = 0)
    (h2 : crs3 (E11Quadrik.bpt K 2) (L *ᵥ E11Quadrik.bpt K 2) = 0)
    (h3 : crs3 (E11Quadrik.bpt K 6) (L *ᵥ E11Quadrik.bpt K 6) = 0) :
    IsScal L := by
  have h00 := congrFun h0 0
  have h01 := congrFun h0 1
  have h02 := congrFun h0 2
  have h10 := congrFun h1 0
  have h11 := congrFun h1 1
  have h12 := congrFun h1 2
  have h20 := congrFun h2 0
  have h21 := congrFun h2 1
  have h22 := congrFun h2 2
  have h30 := congrFun h3 0
  have h31 := congrFun h3 1
  have h32 := congrFun h3 2
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · linear_combination (norm := crs_norm) (-1) * h12
  · linear_combination (norm := crs_norm) (1) * h21
  · linear_combination (norm := crs_norm) (1) * h02
  · linear_combination (norm := crs_norm) (-1) * h20
  · linear_combination (norm := crs_norm) (-1) * h01
  · linear_combination (norm := crs_norm) (1) * h10
  · linear_combination (norm := crs_norm) (-1) * h02 + (-1) * h12 + (1) * h20 + (1) * h21 + (-1) * h30 + (-1) * h31
  · linear_combination (norm := crs_norm) (1) * h01 + (-1) * h10 + (-1) * h12 + (1) * h21 + (-1) * h31


/-- **A matrix with the four binary points off a line as eigenvectors is scalar** (Astra §4,
ninth paragraph, "eine lineare Abbildung mit sechs festen Fano-Punkten ist skalar"; four points
in general position suffice). -/
theorem scalar_of_quad {L : Matrix (Fin 3) (Fin 3) K} (l : Fin 7)
    (h : ∀ m, crs3 (E11Quadrik.bpt K (quad l m)) (L *ᵥ E11Quadrik.bpt K (quad l m)) = 0) :
    IsScal L := by
  fin_cases l
  · exact scalar_quad0 (h 0) (h 1) (h 2) (h 3)
  · exact scalar_quad1 (h 0) (h 1) (h 2) (h 3)
  · exact scalar_quad2 (h 0) (h 1) (h 2) (h 3)
  · exact scalar_quad3 (h 0) (h 1) (h 2) (h 3)
  · exact scalar_quad4 (h 0) (h 1) (h 2) (h 3)
  · exact scalar_quad5 (h 0) (h 1) (h 2) (h 3)
  · exact scalar_quad6 (h 0) (h 1) (h 2) (h 3)

end Cubic

/-! ## The core of the non-binary case, in frame coordinates

`A` plays the role of the frame coordinates `ã`; on the places `Ys p` it is a nonzero multiple of
the binary point `bpt p`. The functions `b 0`, `b 1`, `b 2`, `b 3` stand for a basis
`h_x, h_y, h₃, h₄` of `H` with the relation `Y(A) h_x = X(A) h_y`, and the triple
`j = Σ_m (L_m A) b_m` for an element of `D` written over `H·P₁`. -/

section Core

variable {K : Type*} [Field K] {r : ℕ}

theorem crs3_eq (v w : Fin 3 → K) : crs3 v w = crossProduct v w := by
  rw [cross_apply]; rfl

/-- The triple `j(t) = Σ_m b_m(t) L_m A(t)`. -/
def jv (A : Fin 3 → Fin r → K) (b : Fin 4 → Fin r → K) (L : Fin 4 → Matrix (Fin 3) (Fin 3) K)
    (t : Fin r) : Fin 3 → K :=
  ∑ m, b m t • (L m *ᵥ fun i => A i t)

theorem crs3_jv (A : Fin 3 → Fin r → K) (b : Fin 4 → Fin r → K)
    (L : Fin 4 → Matrix (Fin 3) (Fin 3) K) (v : Fin 3 → K) (t : Fin r) :
    crs3 v (jv A b L t) = ∑ m, b m t • crs3 v (L m *ᵥ fun i => A i t) := by
  simp only [crs3_eq, jv, map_sum, map_smul]

theorem crs3_smul_smul (L : Matrix (Fin 3) (Fin 3) K) (s : K) (u : Fin 3 → K) :
    crs3 (s • u) (L *ᵥ (s • u)) = s ^ 2 • crs3 u (L *ᵥ u) := by
  simp only [crs3_eq, Matrix.mulVec_smul, map_smul, LinearMap.smul_apply, smul_smul, sq]

/-- **Core of Astra §4, ninth paragraph.** Let `A` be binary up to scaling on the places
`Ys p`, let `d = x × y` be non-binary (`d × d^[2] ≠ 0`) and `Y(A) b₀ = X(A) b₁` everywhere. Let
`j = Σ_m (L_m A) b_m` be parallel to `A` on all `Ys p`. Assume the local kernels
`K_p = {γ : Σ γ_m b_m = 0 on Ys p}` satisfy: at the four points of some quadruple `K_p` has no
`b₂, b₃` part (`hgood`, "the local kernel is the line of the relation"), and at every point
`K_p ∩ ⟨b₀, b₁⟩` lies on the relation (`hall`). Then `j ∥ A` everywhere. -/
theorem core [Infinite K] (A : Fin 3 → Fin r → K) {x y : Fin 3 → K}
    (hnb : nFun (crs3 x y) ≠ 0) (b : Fin 4 → Fin r → K)
    (hrel : ∀ t, E11Quadrik.Lf y (fun i => A i t) * b 0 t =
      E11Quadrik.Lf x (fun i => A i t) * b 1 t)
    (L : Fin 4 → Matrix (Fin 3) (Fin 3) K) (Ys : Fin 7 → Finset (Fin r))
    (hY : ∀ p, ∀ t ∈ Ys p, ∃ s : K, s ≠ 0 ∧ (fun i => A i t) = s • E11Quadrik.bpt K p)
    (hD : ∀ p, ∀ t ∈ Ys p, crs3 (fun i => A i t) (jv A b L t) = 0)
    (hgood : ∃ l : Fin 7, ∀ m, ∀ γ : Fin 4 → K,
      (∀ t ∈ Ys (quad l m), ∑ n, γ n * b n t = 0) → γ 2 = 0 ∧ γ 3 = 0)
    (hall : ∀ p, ∀ γ : Fin 4 → K, (∀ t ∈ Ys p, ∑ n, γ n * b n t = 0) → γ 2 = 0 → γ 3 = 0 →
      γ 0 * E11Quadrik.Lf x (E11Quadrik.bpt K p) + γ 1 * E11Quadrik.Lf y (E11Quadrik.bpt K p) = 0)
    (t : Fin r) : crs3 (fun i => A i t) (jv A b L t) = 0 := by
  have hd : crs3 x y ≠ 0 := by
    intro h0; apply hnb; rw [h0]; funext i
    fin_cases i <;> simp [nFun, E11Quadrik.N0, E11Quadrik.N1, E11Quadrik.N2]
  -- the local kernel vectors `γ⁽ᶜ⁾ = ((u × L_m u)_c)_m`
  have hker (p : Fin 7) (c : Fin 3) : ∀ t ∈ Ys p,
      ∑ n, crs3 (E11Quadrik.bpt K p) (L n *ᵥ E11Quadrik.bpt K p) c * b n t = 0 := by
    intro t ht
    obtain ⟨s, hs, hA⟩ := hY p t ht
    have e := congrFun (hD p t ht) c
    rw [crs3_jv, hA] at e
    simp only [crs3_smul_smul, Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at e
    have e2 : s ^ 2 * ∑ n, crs3 (E11Quadrik.bpt K p) (L n *ᵥ E11Quadrik.bpt K p) c * b n t = 0 := by
      rw [Finset.mul_sum, ← e]
      exact Finset.sum_congr rfl fun n _ => by ring
    exact (mul_eq_zero.1 e2).resolve_left (pow_ne_zero 2 hs)
  -- step 1: `L₂`, `L₃` are scalar
  obtain ⟨l, hl⟩ := hgood
  have hsc (n : Fin 4) (hn : n = 2 ∨ n = 3) : E11RangDrei.IsScal (L n) := by
    refine scalar_of_quad l fun m => funext fun c => ?_
    obtain ⟨h2, h3⟩ := hl m _ (hker (quad l m) c)
    rcases hn with rfl | rfl
    · exact h2
    · exact h3
  have hL2 := (hsc 2 (Or.inl rfl)).mulVec
  have hL3 := (hsc 3 (Or.inr rfl)).mulVec
  have hself (v : Fin 3 → K) (μ : K) : crs3 v (μ • v) = 0 := E11Elf.crs3_smul_self v μ
  -- step 2: the cubic column vanishes at the seven points, hence identically
  have hC : ∀ p c, Cv (L 0) (L 1) x y (E11Quadrik.bpt K p) c = 0 := by
    intro p c
    have := hall p _ (hker p c) (by rw [hL2, hself]; rfl) (by rw [hL3, hself]; rfl)
    rw [Cv]
    linear_combination this
  have hC0 := Cv_eq_zero hC hnb
  -- step 3: pointwise
  funext c
  rw [crs3_jv]
  simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Fin.sum_univ_four, hL2, hL3, hself,
    Pi.zero_apply, mul_zero, add_zero]
  have := cross_zero hC0 hd (hrel t) c
  linear_combination this

end Core

/-! ## Counting the local kernels (Astra §4, ninth paragraph)

`Ks p ⊆ K⁴` is the local kernel at the `p`-th point in a basis `h_x, h_y, h₃, h₄` of `H`, and
`rr p = (Y(P), −X(P), 0, 0)` the value of the relation there. -/

section Count

variable {K : Type*} [Field K]

theorem exists_two_cover {s : Finset (Fin 7)} (hs : s.card ≤ 2) :
    ∃ i j : Fin 7, ∀ p ∈ s, p = i ∨ p = j := by
  have h3 : s.card = 0 ∨ s.card = 1 ∨ s.card = 2 := by omega
  rcases h3 with h | h | h
  · refine ⟨0, 0, fun p hp => ?_⟩
    rw [Finset.card_eq_zero] at h
    simp [h] at hp
  · obtain ⟨i, rfl⟩ := Finset.card_eq_one.1 h
    exact ⟨i, i, fun p hp => Or.inl (Finset.mem_singleton.1 hp)⟩
  · obtain ⟨i, j, -, rfl⟩ := Finset.card_eq_two.1 h
    exact ⟨i, j, fun p hp => by simpa using hp⟩

/-- **At most two points lose more than the relation**, so some quadruple off a line consists
of points where the local kernel is the line of the relation. -/
theorem count_quad (Ks : Fin 7 → Submodule K (Fin 4 → K)) (rr : Fin 7 → Fin 4 → K)
    (hr : ∀ p, rr p ∈ Ks p) (hr0 : ∀ p, rr p ≠ 0) (hsum : ∑ p, finrank K (Ks p) ≤ 9) :
    ∃ l, ∀ m, Ks (quad l m) = K ∙ rr (quad l m) := by
  classical
  have h1 (p : Fin 7) : 1 ≤ finrank K (Ks p) := by
    have := Submodule.finrank_mono ((Submodule.span_singleton_le_iff_mem _ _).2 (hr p))
    rw [finrank_span_singleton (hr0 p)] at this
    exact this
  set bad := Finset.univ.filter fun p => 2 ≤ finrank K (Ks p) with hbad
  have hcard : bad.card ≤ 2 := by
    have : ∑ p, (1 + if p ∈ bad then 1 else 0) ≤ ∑ p, finrank K (Ks p) :=
      Finset.sum_le_sum fun p _ => by
        by_cases hp : p ∈ bad
        · simp only [hp, ↓reduceIte]; exact (Finset.mem_filter.1 hp).2
        · simp only [hp, ↓reduceIte, add_zero]; exact h1 p
    rw [Finset.sum_add_distrib, Finset.sum_boole] at this
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, smul_eq_mul, mul_one,
      Finset.filter_mem_eq_inter, Finset.univ_inter, Nat.cast_id] at this
    omega
  obtain ⟨i, j, hij⟩ := exists_two_cover hcard
  obtain ⟨l, hl⟩ := exists_quad i j
  refine ⟨l, fun m => ?_⟩
  have hnb : quad l m ∉ bad := fun h => by
    rcases hij _ h with e | e
    · exact (hl m).1 e
    · exact (hl m).2 e
  have hle : finrank K (Ks (quad l m)) ≤ 1 := by
    by_contra h
    exact hnb (Finset.mem_filter.2 ⟨Finset.mem_univ _, by omega⟩)
  symm
  refine Submodule.eq_of_le_of_finrank_le ((Submodule.span_singleton_le_iff_mem _ _).2 (hr _)) ?_
  rw [finrank_span_singleton (hr0 _)]
  exact hle

/-- The projection `K⁴ → K²` to the last two coordinates. -/
def prj23 : (Fin 4 → K) →ₗ[K] (Fin 2 → K) :=
  LinearMap.pi ![LinearMap.proj 2, LinearMap.proj 3]

theorem prj23_apply (γ : Fin 4 → K) : prj23 γ = ![γ 2, γ 3] := by
  funext i; fin_cases i <;> rfl

theorem prj23_surj : Function.Surjective (prj23 (K := K)) := fun w =>
  ⟨![0, 0, w 0, w 1], by rw [prj23_apply]; funext i; fin_cases i <;> rfl⟩

theorem finrank_iSup_le' {V : Type*} [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    (N : Fin 7 → Submodule K V) : finrank K ↥(⨆ p, N p) ≤ ∑ p, finrank K (N p) := by
  have := E11Sieben.finrank_biSup_le (K := K) Finset.univ N
  rwa [show (⨆ i ∈ Finset.univ, N i) = ⨆ i, N i by simp] at this

/-- **No point loses a second dimension inside the plane of the relation** (Astra §4, ninth
paragraph, "Die Abbildung dieser Ebene in die direkte Summe der sieben lokalen Quotienten …
ist injektiv, also bijektiv"): if the local kernels span `K⁴` and their dimensions add up to at
most `9 = 7 + 2`, every local kernel meets `K² × 0` only in the line of the relation. -/
theorem count_rel (Ks : Fin 7 → Submodule K (Fin 4 → K)) (rr : Fin 7 → Fin 4 → K)
    (hr : ∀ p, rr p ∈ Ks p) (hr0 : ∀ p, rr p ≠ 0) (hr23 : ∀ p, rr p 2 = 0 ∧ rr p 3 = 0)
    (hsum : ∑ p, finrank K (Ks p) ≤ 9) (htop : ⨆ p, Ks p = ⊤) (p₀ : Fin 7) {γ : Fin 4 → K}
    (hγ : γ ∈ Ks p₀) (h2 : γ 2 = 0) (h3 : γ 3 = 0) : γ ∈ K ∙ rr p₀ := by
  classical
  by_contra hγr
  have hrk (p : Fin 7) : rr p ∈ LinearMap.ker (prj23 (K := K)) := by
    rw [LinearMap.mem_ker, prj23_apply, (hr23 p).1, (hr23 p).2]
    funext i; fin_cases i <;> rfl
  have hγk : γ ∈ LinearMap.ker (prj23 (K := K)) := by
    rw [LinearMap.mem_ker, prj23_apply, h2, h3]
    funext i; fin_cases i <;> rfl
  have hloss (p : Fin 7) : (if p = p₀ then 2 else 1) ≤ finrank K ↥(Ks p ⊓ LinearMap.ker prj23) := by
    have hle : K ∙ rr p ≤ Ks p ⊓ LinearMap.ker prj23 :=
      (Submodule.span_singleton_le_iff_mem _ _).2 ⟨hr p, hrk p⟩
    split_ifs with hp
    · subst hp
      have hlt : K ∙ rr p < (K ∙ rr p) ⊔ (K ∙ γ) :=
        lt_of_le_of_ne le_sup_left fun h => hγr (h ▸ Submodule.mem_sup_right
          (Submodule.mem_span_singleton_self γ))
      have hle2 : (K ∙ rr p) ⊔ (K ∙ γ) ≤ Ks p ⊓ LinearMap.ker prj23 :=
        sup_le hle ((Submodule.span_singleton_le_iff_mem _ _).2 ⟨hγ, hγk⟩)
      have := Submodule.finrank_lt_finrank_of_lt (hlt.trans_le hle2)
      rw [finrank_span_singleton (hr0 p)] at this
      omega
    · have := Submodule.finrank_mono hle
      rw [finrank_span_singleton (hr0 p)] at this
      exact this
  have hmap (p : Fin 7) : finrank K ((Ks p).map prj23) + (if p = p₀ then 2 else 1) ≤
      finrank K (Ks p) := by
    have := MovingFrame.finrank_map_add_inf_ker prj23 (Ks p)
    have := hloss p
    omega
  have hsum2 : ∑ p, finrank K ((Ks p).map prj23) + ∑ p, (if p = p₀ then 2 else 1) ≤
      ∑ p, finrank K (Ks p) := by
    rw [← Finset.sum_add_distrib]; exact Finset.sum_le_sum fun p _ => hmap p
  have hc : ∑ p : Fin 7, (if p = p₀ then 2 else 1) = 8 := by
    fin_cases p₀ <;> decide
  have htop2 : (⨆ p, (Ks p).map prj23) = ⊤ := by
    rw [← Submodule.map_iSup, htop, Submodule.map_top, LinearMap.range_eq_top]
    exact prj23_surj
  have := finrank_iSup_le' (fun p => (Ks p).map (prj23 (K := K)))
  rw [htop2, finrank_top, Module.finrank_fin_fun] at this
  omega

end Count

/-! ## Coordinate changes -/

section Transport

variable {K : Type*} [Field K]

theorem crs3_mulVec (P : Matrix (Fin 3) (Fin 3) K) (u v : Fin 3 → K) :
    crs3 (P *ᵥ u) (P *ᵥ v) = (P.adjugate)ᵀ *ᵥ crs3 u v := by
  funext i
  fin_cases i <;>
    simp [crs3, Matrix.adjugate_fin_three, Matrix.mulVec, dotProduct, Fin.sum_univ_three,
      Matrix.transpose_apply] <;> ring

theorem Lf_mulVec (P : Matrix (Fin 3) (Fin 3) K) (x u : Fin 3 → K) :
    E11Quadrik.Lf x (Pᵀ *ᵥ u) = E11Quadrik.Lf (P *ᵥ x) u := by
  simp [E11Quadrik.Lf, Matrix.mulVec, dotProduct, Fin.sum_univ_three, Matrix.transpose_apply]
  ring

theorem nFun_smul (μ : K) (v : Fin 3 → K) : nFun (μ • v) = μ ^ 3 • nFun v := by
  funext i
  fin_cases i <;> simp [nFun, E11Quadrik.N0, E11Quadrik.N1, E11Quadrik.N2] <;> ring

theorem nFun_bpt (p : Fin 7) : nFun (E11Quadrik.bpt K p) = 0 := by
  funext i
  fin_cases p <;> fin_cases i <;>
    simp [nFun, E11Quadrik.N0, E11Quadrik.N1, E11Quadrik.N2, E11Quadrik.bpt]

theorem bpt_ne_zero (p : Fin 7) : E11Quadrik.bpt K p ≠ 0 := by
  intro h
  have h0 := congrFun h 0
  have h1 := congrFun h 1
  have h2 := congrFun h 2
  fin_cases p <;> simp [E11Quadrik.bpt] at h0 h1 h2

/-- **A non-binary common zero lies on no binary point**: if `d = x × y` is not binary, no binary
point is a common zero of `x` and `y`, i.e. the value `(Y(P), −X(P))` of the relation is
nonzero. -/
theorem Lf_ne_of_nb {x y : Fin 3 → K} (hnb : nFun (crs3 x y) ≠ 0) (p : Fin 7) :
    ¬ (E11Quadrik.Lf x (E11Quadrik.bpt K p) = 0 ∧ E11Quadrik.Lf y (E11Quadrik.bpt K p) = 0) := by
  rintro ⟨hx, hy⟩
  have hc : crs3 (E11Quadrik.bpt K p) (crs3 x y) = 0 := by
    have e : crs3 (E11Quadrik.bpt K p) (crs3 x y) =
        E11Quadrik.Lf y (E11Quadrik.bpt K p) • x - E11Quadrik.Lf x (E11Quadrik.bpt K p) • y := by
      funext i
      fin_cases i <;> simp [crs3, E11Quadrik.Lf] <;> ring
    rw [e, hx, hy, zero_smul, zero_smul, sub_zero]
  obtain ⟨μ, hμ⟩ := E11Elf.eq_smul_of_crs3 (bpt_ne_zero p) hc
  apply hnb
  rw [hμ, nFun_smul, nFun_bpt, smul_zero]

theorem zero_or_one {z : K} (h : z * z = z) : z = 0 ∨ z = 1 := by
  have : z * (z - 1) = 0 := by linear_combination h
  rcases mul_eq_zero.1 this with h0 | h1
  · exact Or.inl h0
  · exact Or.inr (sub_eq_zero.1 h1)

theorem idem_ratio {p q : K} (hp : p ≠ 0) (h : p * q ^ 2 - q * p ^ 2 = 0) :
    (q / p) * (q / p) = q / p ∧ q = (q / p) * p := by
  have r : q = (q / p) * p := by field_simp
  refine ⟨?_, r⟩
  have e : p ^ 3 * ((q / p) * (q / p) - q / p) = 0 := by
    rw [r] at h
    linear_combination h
  have := (mul_eq_zero.1 e).resolve_left (pow_ne_zero 3 hp)
  linear_combination this

/-- **Binary points**: `v × v^[2] = 0` and `v ≠ 0` mean that `v` is a multiple of one of the
seven binary points. -/
theorem binary_point {v : Fin 3 → K} (hv : nFun v = 0) (h0 : v ≠ 0) :
    ∃ p : Fin 7, ∃ μ : K, μ ≠ 0 ∧ v = μ • E11Quadrik.bpt K p := by
  have e0 := congrFun hv 0
  have e1 := congrFun hv 1
  have e2 := congrFun hv 2
  simp only [nFun, E11Quadrik.N0, E11Quadrik.N1, E11Quadrik.N2, Matrix.cons_val_zero,
    Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons,
    Pi.zero_apply] at e0 e1 e2
  by_cases hv0 : v 0 ≠ 0
  · obtain ⟨w1, r1⟩ := idem_ratio hv0 e2
    obtain ⟨w2, r2⟩ := idem_ratio (q := v 2) hv0 (by linear_combination (-1 : K) * e1)
    rcases zero_or_one w1 with a | a <;> rcases zero_or_one w2 with b | b <;>
      rw [a] at r1 <;> rw [b] at r2
    · refine ⟨0, v 0, hv0, ?_⟩
      funext i; fin_cases i <;> simp [E11Quadrik.bpt, r1, r2, mul_comm]
    · refine ⟨4, v 0, hv0, ?_⟩
      funext i; fin_cases i <;> simp [E11Quadrik.bpt, r1, r2, mul_comm]
    · refine ⟨3, v 0, hv0, ?_⟩
      funext i; fin_cases i <;> simp [E11Quadrik.bpt, r1, r2, mul_comm]
    · refine ⟨6, v 0, hv0, ?_⟩
      funext i; fin_cases i <;> simp [E11Quadrik.bpt, r1, r2, mul_comm]
  · push Not at hv0
    by_cases hv1 : v 1 ≠ 0
    · obtain ⟨w2, r2⟩ := idem_ratio hv1 e0
      rcases zero_or_one w2 with b | b <;> rw [b] at r2
      · refine ⟨1, v 1, hv1, ?_⟩
        funext i; fin_cases i <;> simp [E11Quadrik.bpt, hv0, r2, mul_comm]
      · refine ⟨5, v 1, hv1, ?_⟩
        funext i; fin_cases i <;> simp [E11Quadrik.bpt, hv0, r2, mul_comm]
    · push Not at hv1
      have hv2 : v 2 ≠ 0 := by
        intro h2'
        exact h0 (funext fun i => by fin_cases i <;> simp_all)
      refine ⟨2, v 2, hv2, ?_⟩
      funext i; fin_cases i <;> simp [E11Quadrik.bpt, hv0, hv1]

end Transport

/-! ## Cubic separation of the seven points (Astra §2, "zerfällt nach Punkten (Interpolation)") -/

section Separation

variable {K : Type*} [Field K]

/-- The three lines (given by their normals among the binary points) not through the `i`-th
binary point and covering the other six. -/
def sepLines : Fin 7 → Fin 3 → Fin 7 :=
  ![![0, 3, 4], ![1, 3, 5], ![2, 4, 5], ![0, 1, 4], ![0, 2, 3], ![1, 2, 3], ![0, 1, 2]]

/-- The separating cubic of the `i`-th binary point: a product of three linear forms. -/
def cub (i : Fin 7) (v : Fin 3 → K) : K :=
  E11Quadrik.Lf (E11Quadrik.bpt K (sepLines i 0)) v *
    E11Quadrik.Lf (E11Quadrik.bpt K (sepLines i 1)) v *
      E11Quadrik.Lf (E11Quadrik.bpt K (sepLines i 2)) v

theorem cub_bpt (h2 : (2 : K) = 0) (i q : Fin 7) :
    cub i (E11Quadrik.bpt K q) = if q = i then 1 else 0 := by
  fin_cases i <;> fin_cases q <;>
    simp [cub, sepLines, E11Quadrik.Lf, E11Quadrik.bpt] <;> norm_num <;>
    linear_combination h2

theorem cub_smul (i : Fin 7) (s : K) (v : Fin 3 → K) : cub i (s • v) = s ^ 3 * cub i v := by
  simp only [cub, E11Quadrik.Lf, Pi.smul_apply, smul_eq_mul]
  ring

variable {r : ℕ}

/-- **Disjointly supported subspaces add up**: if the `W i` are carried by pairwise disjoint
sets `Ys i` and all lie in `C`, then `Σ dim W i ≤ dim C`. -/
theorem sum_le_of_disj (Ys : Fin 7 → Finset (Fin r))
    (hdisj : ∀ i j, i ≠ j → ∀ t ∈ Ys i, t ∉ Ys j) (W : Fin 7 → Submodule K (Fin r → K))
    (hW : ∀ i, ∀ w ∈ W i, onSet (Ys i) w = w) (C : Submodule K (Fin r → K))
    (hC : ∀ i, W i ≤ C) : ∑ i, finrank K (W i) ≤ finrank K C := by
  classical
  let Q : Submodule K (Fin 7 → Fin r → K) := Submodule.pi Set.univ W
  let e : Q ≃ₗ[K] (∀ i, W i) :=
    { toFun := fun x i => ⟨x.1 i, (Submodule.mem_pi.1 x.2) i (Set.mem_univ _)⟩
      invFun := fun y => ⟨fun i => y i, Submodule.mem_pi.2 fun i _ => (y i).2⟩
      map_add' := fun x y => by ext; simp
      map_smul' := fun c x => by ext; simp
      left_inv := fun x => by ext; simp
      right_inv := fun y => by ext; simp }
  have hQ : finrank K Q = ∑ i, finrank K (W i) := by
    rw [e.finrank_eq, Module.finrank_pi_fintype]
  let Ψ : (Fin 7 → Fin r → K) →ₗ[K] (Fin r → K) := ∑ i, LinearMap.proj i
  have hΨ (w : Fin 7 → Fin r → K) : Ψ w = ∑ i, w i := by simp [Ψ, LinearMap.sum_apply]
  have hsupp (w : Fin 7 → Fin r → K) (hw : w ∈ Q) (j : Fin 7) : onSet (Ys j) (Ψ w) = w j := by
    rw [hΨ, map_sum, Finset.sum_eq_single j]
    · exact hW j _ ((Submodule.mem_pi.1 hw) j (Set.mem_univ _))
    · intro i _ hij
      rw [← hW i _ ((Submodule.mem_pi.1 hw) i (Set.mem_univ _))]
      funext t
      simp only [onSet_apply, Pi.zero_apply]
      split_ifs with h1 h2
      · exact absurd h1 (hdisj i j hij t h2)
      · rfl
      · rfl
    · simp
  have hker : Q ⊓ LinearMap.ker Ψ = ⊥ := by
    rw [eq_bot_iff]
    rintro w ⟨hw, hk⟩
    rw [Submodule.mem_bot]
    funext j
    rw [← hsupp w hw j, LinearMap.mem_ker.1 hk, map_zero]
    rfl
  have hmap : Q.map Ψ ≤ C := by
    rintro _ ⟨w, hw, rfl⟩
    rw [hΨ]
    exact Submodule.sum_mem _ fun i _ => hC i ((Submodule.mem_pi.1 hw) i (Set.mem_univ _))
  have := MovingFrame.finrank_map_add_inf_ker Ψ Q
  rw [hker, finrank_bot, add_zero, hQ] at this
  have := Submodule.finrank_mono hmap
  omega

end Separation

/-! ## The case `(11, 21)`: frame coordinates, a basis through `h_x, h_y` -/

section E11Frame

variable {k : Type u} [Field k] {alg : BilinearAlgorithm k 3 2 11 54}
  {M : BilinearAlgorithm (RatFunc k) 3 2 11 54}
  {c : Fin 54 → Fin 3 → Fin 2 → k} {S : Matrix (Fin 3) (Fin 3) k}
  {T : Matrix (Fin 2) (Fin 2) k} {ν : Fin 54 → k}

local notation "F" => RatFunc k
local notation "V" => (Fin 54 → RatFunc k)
local notation "ι" => algebraMap k (RatFunc k)
local notation "ã" => E11Rahmen.aT c S T
local notation "Hᴱ" => Hsp (aVec M) (Jspace M)
local notation "HP₁ᴱ" => mulP1 (aVec M) (Hsp (aVec M) (Jspace M))
local notation "HP₂ᴱ" => mulP1 (aVec M) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M)))
local notation "Dᴱ" => E11Sieben.Dloc (aVec M) (Yset M) (Hsp (aVec M) (Jspace M))

/-- **`h_x` and `h_y` are independent** if `x ↦ N x` has rank three. -/
theorem hxy_indep (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) {N : Fin 3 → Fin 3 → V}
    (h3 : finrank F (LinearMap.range (Fintype.linearCombination F N)) = 3)
    {x y : Fin 3 → F} (hxy : crs3 x y ≠ 0)
    (hx : Fintype.linearCombination F N x ∈ E11Elf.Dker M)
    (hy : Fintype.linearCombination F N y ∈ E11Elf.Dker M) :
    LinearIndependent F
      ![Fintype.linearCombination F N x 0, Fintype.linearCombination F N y 0] := by
  set φ := Fintype.linearCombination F N with hφ
  have r := LinearMap.finrank_range_add_finrank_ker φ
  rw [h3, Module.finrank_fin_fun] at r
  have hker : LinearMap.ker φ = ⊥ := Submodule.finrank_eq_zero.1 (by omega)
  rw [LinearIndependent.pair_iff]
  intro α β hαβ
  have hz : φ (α • x + β • y) ∈ E11Elf.Dker M := by
    rw [map_add, map_smul, map_smul]
    exact add_mem (Submodule.smul_mem _ _ hx) (Submodule.smul_mem _ _ hy)
  have h0 : φ (α • x + β • y) 0 = 0 := by
    rw [map_add, map_smul, map_smul]
    simpa using hαβ
  have hzk := (E11Elf.mem_Dker_iff hm hs hP hz).2
  have hφ0 : φ (α • x + β • y) = 0 := funext fun k => by rw [hzk k, h0, mul_zero]; rfl
  have hmem : α • x + β • y ∈ LinearMap.ker φ := hφ0
  rw [hker, Submodule.mem_bot] at hmem
  have e1 : crs3 x (α • x + β • y) = β • crs3 x y := by
    funext i; fin_cases i <;> simp [crs3] <;> ring
  have e2 : crs3 (α • x + β • y) y = α • crs3 x y := by
    funext i; fin_cases i <;> simp [crs3] <;> ring
  have c1 : crs3 x (0 : Fin 3 → F) = 0 := by funext i; fin_cases i <;> simp [crs3]
  have c2 : crs3 (0 : Fin 3 → F) y = 0 := by funext i; fin_cases i <;> simp [crs3]
  rw [hmem, c1] at e1
  rw [hmem, c2] at e2
  exact ⟨(smul_eq_zero.1 e2.symm).resolve_right hxy, (smul_eq_zero.1 e1.symm).resolve_right hxy⟩

/-- **A basis of `H` through two independent vectors.** -/
theorem exists_basis {H : Submodule F V} (dH : finrank F H = 4) {u v : V} (hu : u ∈ H)
    (hv : v ∈ H) (huv : LinearIndependent F ![u, v]) :
    ∃ b : Fin 4 → V, LinearIndependent F b ∧ Submodule.span F (Set.range b) = H ∧
      b 0 = u ∧ b 1 = v := by
  let w : Fin 2 → H := ![⟨u, hu⟩, ⟨v, hv⟩]
  have hw : LinearIndependent F w := by
    apply LinearIndependent.of_comp H.subtype
    convert huv using 1
    funext i; fin_cases i <;> rfl
  obtain ⟨x₂, h₂⟩ := exists_linearIndependent_snoc_of_lt_finrank hw (by rw [dH]; omega)
  obtain ⟨x₃, h₃⟩ := exists_linearIndependent_snoc_of_lt_finrank h₂ (by rw [dH]; omega)
  set b' : Fin 4 → H := Fin.snoc (Fin.snoc w x₂) x₃ with hb'
  refine ⟨fun i => (b' i : V), h₃.map' H.subtype (Submodule.ker_subtype H), ?_, rfl, rfl⟩
  have htop := h₃.span_eq_top_of_card_eq_finrank (by simp [dH])
  have e : Set.range (fun i => (b' i : V)) = H.subtype '' Set.range b' := by
    rw [← Set.range_comp]; rfl
  rw [e, Submodule.span_image, htop, Submodule.map_top, Submodule.range_subtype]

/-- **Representation of `j ∈ J³` over a basis of `H`** (Astra §4, ninth paragraph,
"jₖ = Σ ãᵢ gₖᵢ"): `j = Σ_m b_m (L_m ã)` with constant matrices `L_m`. -/
theorem exists_rep (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) {b : Fin 4 → V}
    (hb : Submodule.span F (Set.range b) = Hᴱ) {j : Fin 3 → V} (hj : j ∈ piU 3 (Jspace M)) :
    ∃ L : Fin 4 → Matrix (Fin 3) (Fin 3) F,
      ∀ t, (fun i => j i t) = ∑ m, b m t • (L m *ᵥ fun i => ã i t) := by
  have hJ : Jspace M = mulP1 ã Hᴱ := by
    rw [E11Quadrik.mulP1_aT_eq hF hm]
    exact (E11Elf.J_eq_HP1 hm hs hP hk).symm
  have h1 : ∀ i, ∃ g : Fin 3 → V, (∀ q, g q ∈ Hᴱ) ∧ j i = ∑ q, ã q * g q := by
    intro i
    have := mem_piU.1 hj i
    rw [hJ, ← MovingFrame.map_lin (K := F)] at this
    obtain ⟨g, hg, e⟩ := this
    exact ⟨g, mem_piU.1 hg, by rw [← e, MovingFrame.lin_apply]⟩
  choose g hg hgj using h1
  have h2 : ∀ i q, ∃ γ : Fin 4 → F, ∑ m, γ m • b m = g i q := fun i q =>
    (Submodule.mem_span_range_iff_exists_fun F).1 (by rw [hb]; exact hg i q)
  choose γ hγ using h2
  refine ⟨fun m => Matrix.of fun i q => γ i q m, fun t => ?_⟩
  funext i
  rw [hgj i]
  simp only [Finset.sum_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul, Matrix.mulVec,
    dotProduct, Matrix.of_apply]
  simp_rw [← hγ i, Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Finset.mul_sum]
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun m _ => Finset.sum_congr rfl fun q _ => by ring

/-- Where `Y` meets a frame point, `(Sᵀu)₀ ≠ 0`. -/
theorem sTu_ne_of_mem (hs : Scaled M) {i : Fin 7} {t : Fin 54}
    (ht : t ∈ E11Sieben.Yc (aVec M) (Yset M) (E11Sieben.framePt S (E11Quadrik.fano i))) :
    E11Quadrik.sTu S i ≠ 0 := by
  intro h0
  have e := congrFun (E11Sieben.mem_Yc.1 ht).2 0
  have e1 : aVec M 0 t = 1 := congrFun (decomp_aVec_zero M hs) t
  simp only [E11Sieben.val] at e
  rw [E11Quadrik.framePt_zero, h0, map_zero, div_zero, e1] at e
  exact one_ne_zero e

/-- A frame point not met by `Y` has local dimension zero. -/
theorem Dloc_eq_zero_of_empty {i : Fin 7}
    (h : E11Sieben.Yc (aVec M) (Yset M) (E11Sieben.framePt S (E11Quadrik.fano i)) = ∅) :
    Dᴱ (E11Sieben.framePt S (E11Quadrik.fano i)) = 0 := by
  unfold E11Sieben.Dloc
  rw [h]
  have : (Hᴱ).map (onSet (∅ : Finset (Fin 54))) = ⊥ := by
    rw [eq_bot_iff]
    rintro _ ⟨v, -, rfl⟩
    rw [Submodule.mem_bot]
    funext t
    simp [onSet_apply]
  rw [this, finrank_bot]

/-- **The local kernels span `H` in the case `(11, 21)`** (Astra §4, ninth paragraph, "Schnitt
null"), under the explicit assumption `Σ_P dim H_{Y_P} ≤ 19`, i.e. `(HP₂)_Y = ⊕_P H_{Y_P}`.
The argument is the one of `E11Quadrik.sup_ker_eq` (case `(10, 18)`), with `19 = dim (HP₂)_Y`
in place of `16`. -/
theorem sup_ker_e11 (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    (hsT : ∀ i, E11Quadrik.sTu S i ≠ 0)
    (hpts : ∀ i, E11Sieben.framePt S (E11Quadrik.fano i) ∈ E11Sieben.pts (aVec M) (Yset M))
    (hsum : ∑ q ∈ E11Sieben.pts (aVec M) (Yset M), Dᴱ q ≤ 19) :
    (⨆ i : Fin 7, Hᴱ ⊓ LinearMap.ker
      (onSet (E11Sieben.Yc (aVec M) (Yset M) (E11Sieben.framePt S (E11Quadrik.fano i))))) =
      Hᴱ := by
  classical
  set Yi : Fin 7 → Finset (Fin 54) := fun i =>
    E11Sieben.Yc (aVec M) (Yset M) (E11Sieben.framePt S (E11Quadrik.fano i)) with hYi
  set W' := ⨆ p ∈ E11Sieben.pts (aVec M) (Yset M),
    (Hᴱ).map (onSet (E11Sieben.Yc (aVec M) (Yset M) p)) with hW'
  have hsub : HP₂ᴱ.map (onSet (Yset M)) ≤ W' := by
    rintro _ ⟨v, hv, rfl⟩
    rw [E11Sieben.onSet_Y_sum (a := aVec M) (Yset M) v]
    refine Submodule.sum_mem _ fun p hp => ?_
    exact Submodule.mem_iSup_of_mem p (Submodule.mem_iSup_of_mem hp
      (E11Sieben.map_onSet_Yc_le (Yset M) p Hᴱ ⟨v, hv, rfl⟩))
  have hW'le : finrank F W' ≤ 19 := (E11Sieben.finrank_biSup_le _ _).trans hsum
  have h19 := E11Elf.finrank_SY hm hs hP hu
  rw [← E11Elf.J_eq_HP1 hm hs hP hk] at h19
  have heq : HP₂ᴱ.map (onSet (Yset M)) = W' :=
    Submodule.eq_of_le_of_finrank_le hsub (by omega)
  apply le_antisymm (iSup_le fun i => inf_le_left)
  intro h hh
  set i₀ : Fin 7 := 0
  have hmemW : onSet (Yi i₀) h ∈ W' :=
    Submodule.mem_iSup_of_mem _ (Submodule.mem_iSup_of_mem (hpts i₀) ⟨h, hh, rfl⟩)
  rw [← heq] at hmemW
  obtain ⟨z, hz, hzY⟩ := hmemW
  rw [← MovingFrame.map_eval2 (K := F)] at hz
  obtain ⟨g, hg, rfl⟩ := hz
  have hgH := mem_piU.1 hg
  let v : Fin 7 → Fin 54 → F := fun i =>
    ∑ m, E11Quadrik.w2c (E11Sieben.framePt S (E11Quadrik.fano i)) m • g m
  have hvH (i : Fin 7) : v i ∈ Hᴱ :=
    Submodule.sum_mem _ fun m _ => Submodule.smul_mem _ _ (hgH m)
  have hvY (i : Fin 7) :
      onSet (Yi i) (v i) = onSet (Yi i) (MovingFrame.eval2 F (aVec M) g) := by
    rw [MovingFrame.eval2_apply, map_sum, map_sum]
    refine Finset.sum_congr rfl fun m _ => ?_
    rw [E11Quadrik.onSet_w2 E11Sieben.val_eq_of_mem_Yc, map_smul]
  have hsubY (i : Fin 7) : Yi i ⊆ Yset M := fun t ht => (E11Sieben.mem_Yc.1 ht).1
  have hYY (i : Fin 7) : onSet (Yi i) (MovingFrame.eval2 F (aVec M) g) =
      if i = i₀ then onSet (Yi i₀) h else 0 := by
    rw [← E11Quadrik.onSet_onSet_of_subset (hsubY i), hzY]
    split_ifs with hi
    · rw [hi, E11Quadrik.onSet_onSet_of_subset (subset_refl _)]
    · refine E11Quadrik.onSet_onSet_of_disj (fun t ht ht' => hi ?_) h
      exact E11Quadrik.framePt_inj hF.2.1 (hsT i) (hsT i₀)
        ((E11Sieben.mem_Yc.1 ht).2.symm.trans (E11Sieben.mem_Yc.1 ht').2)
  have hK (i : Fin 7) : v i - (if i = i₀ then h else 0) ∈
      Hᴱ ⊓ LinearMap.ker (onSet (Yi i)) := by
    refine ⟨Submodule.sub_mem _ (hvH i) (by split_ifs; exacts [hh, Submodule.zero_mem _]), ?_⟩
    change onSet (Yi i) (v i - (if i = i₀ then h else 0)) = 0
    rw [map_sub, hvY, hYY]
    split_ifs with hi
    · rw [hi, sub_self]
    · rw [map_zero, sub_zero]
  have hrel : ∑ i, (ι (E11Quadrik.sTu S i)) ^ 2 • v i = 0 := by
    simp only [v, Finset.smul_sum, smul_smul]
    rw [Finset.sum_comm]
    refine Finset.sum_eq_zero fun m _ => ?_
    rw [← Finset.sum_smul, E11Quadrik.quad_rel_framePt h2 S hsT m, zero_smul]
  have hs0 : (ι (E11Quadrik.sTu S i₀)) ^ 2 ≠ 0 := pow_ne_zero _ ((map_ne_zero _).2 (hsT i₀))
  have key : (ι (E11Quadrik.sTu S i₀)) ^ 2 • h =
      -∑ i, (ι (E11Quadrik.sTu S i)) ^ 2 • (v i - (if i = i₀ then h else 0)) := by
    simp only [smul_sub, Finset.sum_sub_distrib, hrel, zero_sub, neg_neg]
    rw [Finset.sum_eq_single i₀ (fun j _ hj => by simp [hj]) (by simp)]
    simp
  have hmem : (ι (E11Quadrik.sTu S i₀)) ^ 2 • h ∈
      ⨆ i : Fin 7, Hᴱ ⊓ LinearMap.ker (onSet (Yi i)) := by
    rw [key]
    exact Submodule.neg_mem _ (Submodule.sum_mem _ fun i _ =>
      Submodule.smul_mem _ _ (Submodule.mem_iSup_of_mem i (hK i)))
  have := Submodule.smul_mem _ ((ι (E11Quadrik.sTu S i₀)) ^ 2)⁻¹ hmem
  rwa [smul_smul, inv_mul_cancel₀ hs0, one_smul] at this

theorem cross_eval (a j : Fin 3 → V) (i : Fin 3) (t : Fin 54) :
    MovingFrame.cross F a j i t = crs3 (fun l => a l t) (fun l => j l t) i := by
  fin_cases i <;> simp [MovingFrame.cross_apply, crs3]

theorem finrank_comap_of_le {W : Type*} [AddCommGroup W] [Module F W] [FiniteDimensional F W]
    {e : W →ₗ[F] V} (he : Function.Injective e) {P : Submodule F V}
    (hP : P ≤ LinearMap.range e) : finrank F (P.comap e) = finrank F P := by
  rw [LinearEquiv.finrank_eq (Submodule.equivMapOfInjective e he (P.comap e)),
    Submodule.map_comap_eq_self hP]

theorem Lf_smul (z u : Fin 3 → F) (s : F) :
    E11Quadrik.Lf z (s • u) = s * E11Quadrik.Lf z u := by
  simp [E11Quadrik.Lf]; ring

/-- **Rank three, non-binary common zero** (Astra §4, ninth paragraph), under the explicit
assumption `Σ_P dim H_{Y_P} ≤ 19`. Let `N` be symmetric with columns in `D`, of rank three, and
`x, y` independent with `N x, N y ∈ a·H`. If the common zero `d = x × y`, written in frame
coordinates (`d̃ = x̃ × ỹ`, `x̃ = S x`), is not binary (`d̃ × d̃^[2] ≠ 0`), we reach a
contradiction: every `j ∈ D` satisfies `a × j = 0`, against `dim D = 5 > 4 = dim a·H`. -/
theorem rank_three_nonbinary (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {N : Fin 3 → Fin 3 → V} (hsym : ∀ k l, N l k = N k l)
    (h3 : finrank F (LinearMap.range (Fintype.linearCombination F N)) = 3)
    {x y : Fin 3 → F} (hxy : crs3 x y ≠ 0)
    (hx : Fintype.linearCombination F N x ∈ E11Elf.Dker M)
    (hy : Fintype.linearCombination F N y ∈ E11Elf.Dker M)
    (hnb : nFun (crs3 (E11Rahmen.SF S *ᵥ x) (E11Rahmen.SF S *ᵥ y)) ≠ 0)
    (hsum : ∑ q ∈ E11Sieben.pts (aVec M) (Yset M), Dᴱ q ≤ 19) : False := by
  classical
  obtain ⟨h0, -, -, -, -, -, -, dS, -, dH, -⟩ := E11Bridge.e11_data hm hs hP
  set φ := Fintype.linearCombination F N with hφ
  set xt := E11Rahmen.SF S *ᵥ x with hxt
  set yt := E11Rahmen.SF S *ᵥ y with hyt
  set ST : Matrix (Fin 3) (Fin 3) F := (E11Rahmen.SF S)ᵀ with hST
  have hu' : IsUnit ST.det := by
    rw [hST, Matrix.det_transpose]; exact E11Rahmen.isUnit_det_SF hF.2.1
  have hRS : ST⁻¹ * ST = 1 := Matrix.nonsing_inv_mul _ hu'
  have haS (t : Fin 54) : (fun i => aVec M i t) = ST *ᵥ (fun i => ã i t) := by
    funext i
    rw [E11Rahmen.aVec_eq hF hm i t]
    simp only [hST, Matrix.mulVec, dotProduct, Matrix.transpose_apply, E11Rahmen.SF_apply]
  have hRa (t : Fin 54) : (fun i => ã i t) = ST⁻¹ *ᵥ (fun i => aVec M i t) := by
    rw [haS, Matrix.mulVec_mulVec, hRS, Matrix.one_mulVec]
  have hLf (z : Fin 3 → F) (t : Fin 54) : E11Quadrik.Lf z (fun i => aVec M i t) =
      E11Quadrik.Lf (E11Rahmen.SF S *ᵥ z) (fun i => ã i t) := by
    rw [haS, hST, Lf_mulVec]
  -- a basis `h_x, h_y, b₂, b₃` of `H`
  have hxk := (E11Elf.mem_Dker_iff hm hs hP hx).2
  have hyk := (E11Elf.mem_Dker_iff hm hs hP hy).2
  obtain ⟨b, hbli, hbH, hb0, hb1⟩ := exists_basis dH (E11Elf.mem_Dker_iff hm hs hP hx).1
    (E11Elf.mem_Dker_iff hm hs hP hy).1 (hxy_indep hm hs hP h3 hxy hx hy)
  -- the relation `(y·a) h_x = (x·a) h_y`
  have hrel (t : Fin 54) : E11Quadrik.Lf yt (fun i => ã i t) * b 0 t =
      E11Quadrik.Lf xt (fun i => ã i t) * b 1 t := by
    rw [← hLf, ← hLf, hb0, hb1]
    have e := congrFun (E11Elf.sym_pair hsym x y) t
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Fin.sum_univ_three] at e
    rw [hyk 1, hyk 2, hxk 1, hxk 2] at e
    have e0 : aVec M 0 t = 1 := congrFun h0 t
    simp only [Pi.mul_apply] at e
    simp only [E11Quadrik.Lf, e0]
    linear_combination -e
  -- local kernels in the coordinates of `b`
  set Ys : Fin 7 → Finset (Fin 54) := fun p =>
    E11Sieben.Yc (aVec M) (Yset M) (E11Sieben.framePt S (E11Quadrik.fano p)) with hYs
  set e := Fintype.linearCombination F b with he
  have heinj : Function.Injective e :=
    linearIndependent_iff_injective_fintypeLinearCombination.1 hbli
  have hrange : LinearMap.range e = Hᴱ := by rw [he, Fintype.range_linearCombination, hbH]
  set Kl : Fin 7 → Submodule F V := fun p => Hᴱ ⊓ LinearMap.ker (onSet (Ys p)) with hKl
  set Ks : Fin 7 → Submodule F (Fin 4 → F) := fun p => (Kl p).comap e with hKs
  have hev (γ : Fin 4 → F) (t : Fin 54) : e γ t = ∑ n, γ n * b n t := by
    simp [he, Fintype.linearCombination_apply, Finset.sum_apply]
  have hmemKs (p : Fin 7) (γ : Fin 4 → F) :
      γ ∈ Ks p ↔ ∀ t ∈ Ys p, ∑ n, γ n * b n t = 0 := by
    have hγH : e γ ∈ Hᴱ := hrange ▸ LinearMap.mem_range_self e γ
    change e γ ∈ Hᴱ ⊓ LinearMap.ker (onSet (Ys p)) ↔ _
    rw [Submodule.mem_inf, LinearMap.mem_ker]
    constructor
    · rintro ⟨-, hk0⟩ t ht
      have := congrFun hk0 t
      simp only [onSet_apply, ht, ↓reduceIte, Pi.zero_apply] at this
      rwa [← hev]
    · intro h
      refine ⟨hγH, funext fun t => ?_⟩
      simp only [onSet_apply, Pi.zero_apply]
      split_ifs with ht
      · rw [hev]; exact h t ht
      · rfl
  have hdim (p : Fin 7) :
      finrank F (Ks p) + Dᴱ (E11Sieben.framePt S (E11Quadrik.fano p)) = 4 := by
    have h1 : finrank F (Ks p) = finrank F (Kl p) :=
      finrank_comap_of_le heinj (hrange ▸ inf_le_left)
    have h2 := MovingFrame.finrank_map_add_inf_ker (onSet (Ys p)) Hᴱ
    rw [dH] at h2
    unfold E11Sieben.Dloc
    rw [h1, add_comm]
    exact h2
  -- the value of the relation at the seven points
  set rr : Fin 7 → Fin 4 → F := fun p =>
    ![E11Quadrik.Lf yt (E11Quadrik.bpt F p), -E11Quadrik.Lf xt (E11Quadrik.bpt F p), 0, 0]
    with hrr
  have hAY (p : Fin 7) (t : Fin 54) (ht : t ∈ Ys p) :
      (fun i => ã i t) = (ι (E11Quadrik.sTu S p))⁻¹ • E11Quadrik.bpt F p := by
    funext n
    rw [E11Quadrik.aT_on_Yc hF hm ht n]
    rfl
  have hrrK (p : Fin 7) : rr p ∈ Ks p := by
    rw [hmemKs]
    intro t ht
    have hs0 : (ι (E11Quadrik.sTu S p))⁻¹ ≠ 0 :=
      inv_ne_zero ((map_ne_zero _).2 (sTu_ne_of_mem hs ht))
    have e1 := hrel t
    rw [hAY p t ht, Lf_smul, Lf_smul] at e1
    have e2 : (ι (E11Quadrik.sTu S p))⁻¹ * (E11Quadrik.Lf yt (E11Quadrik.bpt F p) * b 0 t -
        E11Quadrik.Lf xt (E11Quadrik.bpt F p) * b 1 t) = 0 := by linear_combination e1
    have e3 := (mul_eq_zero.1 e2).resolve_left hs0
    simp only [rr, Fin.sum_univ_four, Matrix.cons_val_zero, Matrix.cons_val_one,
      Matrix.cons_val_two, Matrix.cons_val_three, Matrix.head_cons, Matrix.tail_cons]
    linear_combination e3
  have hrr0 (p : Fin 7) : rr p ≠ 0 := by
    intro h
    apply Lf_ne_of_nb hnb p
    have e0 := congrFun h 0
    have e1 := congrFun h 1
    simp [rr] at e0 e1
    exact ⟨e1, e0⟩
  have hrr23 (p : Fin 7) : rr p 2 = 0 ∧ rr p 3 = 0 := ⟨rfl, rfl⟩
  -- `Σ_P dim H_{Y_P} ≥ 19`, hence `Σ_P dim K_P ≤ 9`
  have hL : finrank F HP₂ᴱ = 21 := by
    have := dS
    rwa [← E11Elf.J_eq_HP1 hm hs hP hk] at this
  have hge := E11Sieben.sum_local_ge hm hs hP
  rw [hL, hu] at hge
  have hle7 : ∑ q ∈ E11Sieben.pts (aVec M) (Yset M), Dᴱ q ≤
      ∑ i : Fin 7, Dᴱ (E11Sieben.framePt S (E11Quadrik.fano i)) :=
    calc _ ≤ ∑ q ∈ Finset.univ.image (fun i => E11Sieben.framePt S (E11Quadrik.fano i)), Dᴱ q :=
          Finset.sum_le_sum_of_subset (E11Quadrik.pts_subset_fano hF hm hs)
      _ ≤ _ := Finset.sum_image_le_of_nonneg fun _ _ => Nat.zero_le _
  have hsum28 : ∑ p : Fin 7, (finrank F (Ks p) +
      Dᴱ (E11Sieben.framePt S (E11Quadrik.fano p))) = ∑ _p : Fin 7, 4 :=
    Finset.sum_congr rfl fun p _ => hdim p
  rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
    smul_eq_mul] at hsum28
  have hsumK : ∑ p, finrank F (Ks p) ≤ 9 := by omega
  -- every frame point is met by `Y`
  have hK1 (p : Fin 7) : 1 ≤ finrank F (Ks p) := by
    have := Submodule.finrank_mono ((Submodule.span_singleton_le_iff_mem _ _).2 (hrrK p))
    rwa [finrank_span_singleton (hrr0 p)] at this
  have hD1 (p : Fin 7) : 1 ≤ Dᴱ (E11Sieben.framePt S (E11Quadrik.fano p)) := by
    by_contra hlt
    have hb : ∀ i ∈ (Finset.univ : Finset (Fin 7)),
        Dᴱ (E11Sieben.framePt S (E11Quadrik.fano i)) ≤ if i = p then 0 else 3 := by
      intro i _
      split_ifs with hi
      · subst hi; omega
      · have := hdim i; have := hK1 i; omega
    have h18 : ∑ i : Fin 7, (if i = p then 0 else 3) = 18 := by fin_cases p <;> decide
    have := Finset.sum_le_sum hb
    omega
  have hne (p : Fin 7) : (Ys p).Nonempty := by
    rw [Finset.nonempty_iff_ne_empty]
    intro hem
    have := Dloc_eq_zero_of_empty hem
    have := hD1 p
    omega
  have hsT (p : Fin 7) : E11Quadrik.sTu S p ≠ 0 := by
    obtain ⟨t, ht⟩ := hne p
    exact sTu_ne_of_mem hs ht
  have hpts (p : Fin 7) :
      E11Sieben.framePt S (E11Quadrik.fano p) ∈ E11Sieben.pts (aVec M) (Yset M) := by
    obtain ⟨t, ht⟩ := hne p
    obtain ⟨htY, hval⟩ := E11Sieben.mem_Yc.1 ht
    exact hval ▸ E11Sieben.val_mem_pts htY
  -- the local kernels span
  have hsup := sup_ker_e11 h2 hF hm hs hP hk hu hsT hpts hsum
  have hmapK (p : Fin 7) : (Ks p).map e = Kl p :=
    Submodule.map_comap_eq_self (hrange ▸ inf_le_left)
  have htop : ⨆ p, Ks p = ⊤ := by
    apply Submodule.map_injective_of_injective heinj
    rw [Submodule.map_iSup, Submodule.map_top, hrange]
    simp only [hmapK]
    exact hsup
  -- the two counting conditions of the core
  obtain ⟨l, hl⟩ := count_quad Ks rr hrrK hrr0 hsumK
  have hgood : ∃ l : Fin 7, ∀ m, ∀ γ : Fin 4 → F,
      (∀ t ∈ Ys (quad l m), ∑ n, γ n * b n t = 0) → γ 2 = 0 ∧ γ 3 = 0 := by
    refine ⟨l, fun m γ hγ => ?_⟩
    have hγK : γ ∈ Ks (quad l m) := (hmemKs _ γ).2 hγ
    rw [hl m] at hγK
    obtain ⟨μ, rfl⟩ := Submodule.mem_span_singleton.1 hγK
    simp [rr]
  have hall : ∀ p, ∀ γ : Fin 4 → F, (∀ t ∈ Ys p, ∑ n, γ n * b n t = 0) → γ 2 = 0 →
      γ 3 = 0 → γ 0 * E11Quadrik.Lf xt (E11Quadrik.bpt F p) +
        γ 1 * E11Quadrik.Lf yt (E11Quadrik.bpt F p) = 0 := by
    intro p γ hγ g2 g3
    have := count_rel Ks rr hrrK hrr0 hrr23 hsumK htop p ((hmemKs p γ).2 hγ) g2 g3
    obtain ⟨μ, rfl⟩ := Submodule.mem_span_singleton.1 this
    simp [rr]
    ring
  have hY : ∀ p, ∀ t ∈ Ys p, ∃ s : F, s ≠ 0 ∧
      (fun i => ã i t) = s • E11Quadrik.bpt F p := fun p t ht =>
    ⟨_, inv_ne_zero ((map_ne_zero _).2 (sTu_ne_of_mem hs ht)), hAY p t ht⟩
  -- every `j ∈ D` is parallel to `a`
  have hle : E11Elf.Dtr M ≤ E11Elf.Dker M := by
    intro j hj
    refine ⟨hj.1, LinearMap.mem_ker.2 ?_⟩
    obtain ⟨L', hL'⟩ := exists_rep hF hm hs hP hk hbH hj.1
    set L : Fin 4 → Matrix (Fin 3) (Fin 3) F := fun m => ST⁻¹ * L' m with hL
    have hjv (t : Fin 54) : jv ã b L t = ST⁻¹ *ᵥ (fun i => j i t) := by
      rw [hL' t, jv, Matrix.mulVec_sum]
      refine Finset.sum_congr rfl fun m _ => ?_
      rw [Matrix.mulVec_smul, Matrix.mulVec_mulVec]
    have hjS (t : Fin 54) : (fun i => j i t) = ST *ᵥ jv ã b L t := by
      rw [hjv, Matrix.mulVec_mulVec, Matrix.mul_nonsing_inv _ hu', Matrix.one_mulVec]
    have hYc := (E11Elf.mem_Dtr_iff hm hs hP hj.1).1 hj
    have hD : ∀ p, ∀ t ∈ Ys p, crs3 (fun i => ã i t) (jv ã b L t) = 0 := by
      intro p t ht
      have htY : t ∈ Yset M := (E11Sieben.mem_Yc.1 ht).1
      have hz : crs3 (fun i => aVec M i t) (fun i => j i t) = 0 := by
        funext i
        have := congrFun (hYc i) t
        simp only [onSet_apply, htY, ↓reduceIte] at this
        rw [← cross_eval]
        exact this
      rw [hjv, hRa t, crs3_mulVec, hz, Matrix.mulVec_zero]
    have hcore := core ã hnb b hrel L Ys hY hD hgood hall
    funext i t
    rw [cross_eval, haS, hjS, crs3_mulVec, hcore t, Matrix.mulVec_zero]
    rfl
  obtain ⟨hlt, -⟩ := E11Elf.five_le_finrank_D hm hs hP hk hu
  exact hlt.ne (le_antisymm hlt.le hle)

/-- A constant linear form in `ã` times an element of `X` lies in `X·P₁`. -/
theorem lf_mem (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M)
    {X : Submodule F V} {v : V} (hv : v ∈ X) (n : Fin 3 → F) :
    (fun t => E11Quadrik.Lf n (fun i => ã i t) * v t) ∈ mulP1 (aVec M) X := by
  have e : (fun t => E11Quadrik.Lf n (fun i => ã i t) * v t) = ∑ j, n j • (ã j * v) := by
    funext t
    simp [E11Quadrik.Lf, Finset.sum_apply, Fin.sum_univ_three]
    ring
  rw [e]
  exact Submodule.sum_mem _ fun j _ => Submodule.smul_mem _ _ (E11Rahmen.aT_mul_mem hF hm hv j)

/-- The separating cubic in `ã` times `h ∈ H` lies in `HP₃`. -/
theorem cub_mem (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M) {h : V}
    (hh : h ∈ Hᴱ) (i : Fin 7) :
    (fun t => cub i (fun l => ã l t) * h t) ∈
      mulP1 (aVec M) (mulP1 (aVec M) (mulP1 (aVec M) Hᴱ)) := by
  have e : (fun t => cub i (fun l => ã l t) * h t) = fun t =>
      E11Quadrik.Lf (E11Quadrik.bpt F (sepLines i 0)) (fun l => ã l t) *
        (fun t => E11Quadrik.Lf (E11Quadrik.bpt F (sepLines i 1)) (fun l => ã l t) *
          (fun t => E11Quadrik.Lf (E11Quadrik.bpt F (sepLines i 2)) (fun l => ã l t) * h t) t)
          t := by
    funext t
    simp only [cub]
    ring
  rw [e]
  exact lf_mem hF hm (lf_mem hF hm (lf_mem hF hm hh _) _) _

/-- **Cubic separation** (Astra §2, "zerfällt nach Punkten (Interpolation)", and §4, ninth
paragraph, "C = HP₃"): `(HP₃)_Y ⊇ ⊕_P H_{Y_P}`, hence `Σ_P dim H_{Y_P} ≤ dim (HP₃)_Y`. For each
binary point a product of three lines off it and through the other six separates it. -/
theorem sum_D_le_CY (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M) :
    ∑ q ∈ E11Sieben.pts (aVec M) (Yset M), Dᴱ q ≤
      finrank F ((mulP1 (aVec M) (mulP1 (aVec M) (mulP1 (aVec M) Hᴱ))).map
        (onSet (Yset M))) := by
  classical
  set Ys : Fin 7 → Finset (Fin 54) := fun p =>
    E11Sieben.Yc (aVec M) (Yset M) (E11Sieben.framePt S (E11Quadrik.fano p)) with hYs
  have hdisj : ∀ i j, i ≠ j → ∀ t ∈ Ys i, t ∉ Ys j := by
    intro i j hij t hi hj
    exact hij (E11Quadrik.framePt_inj hF.2.1 (sTu_ne_of_mem hs hi) (sTu_ne_of_mem hs hj)
      ((E11Sieben.mem_Yc.1 hi).2.symm.trans (E11Sieben.mem_Yc.1 hj).2))
  set W : Fin 7 → Submodule F V := fun i => Hᴱ.map (onSet (Ys i)) with hW
  have hWs : ∀ i, ∀ w ∈ W i, onSet (Ys i) w = w := by
    rintro i _ ⟨h, -, rfl⟩
    exact E11Quadrik.onSet_onSet_of_subset (subset_refl _) h
  have hcover (t : Fin 54) (htY : t ∈ Yset M) : ∃ q, t ∈ Ys q := by
    have hv := E11Quadrik.pts_subset_fano hF hm hs (E11Sieben.val_mem_pts (a := aVec M) htY)
    obtain ⟨q, -, hq⟩ := Finset.mem_image.1 hv
    exact ⟨q, E11Sieben.mem_Yc.2 ⟨htY, hq.symm⟩⟩
  have hWC : ∀ i, W i ≤ (mulP1 (aVec M) (mulP1 (aVec M) (mulP1 (aVec M) Hᴱ))).map
      (onSet (Yset M)) := by
    rintro i _ ⟨h, hh, rfl⟩
    by_cases hne : (Ys i).Nonempty
    · obtain ⟨t₀, ht₀⟩ := hne
      have hsT := sTu_ne_of_mem hs ht₀
      set σ : F := (ι (E11Quadrik.sTu S i))⁻¹ with hσ
      have hσ0 : σ ≠ 0 := inv_ne_zero ((map_ne_zero _).2 hsT)
      have key : onSet (Yset M) (fun t => cub i (fun l => ã l t) * h t) =
          σ ^ 3 • onSet (Ys i) h := by
        funext t
        simp only [onSet_apply, Pi.smul_apply, smul_eq_mul]
        by_cases htY : t ∈ Yset M
        · obtain ⟨q, hq⟩ := hcover t htY
          have hA : (fun l => ã l t) = (ι (E11Quadrik.sTu S q))⁻¹ • E11Quadrik.bpt F q :=
            funext fun n => E11Quadrik.aT_on_Yc hF hm hq n
          simp only [htY, ↓reduceIte]
          rw [hA, cub_smul, cub_bpt (E11Rahmen.two_eq_zero_F h2)]
          by_cases hqi : q = i
          · subst hqi
            simp [hq, hσ]
          · have hti : t ∉ Ys i := fun h' => hdisj q i hqi t hq h'
            simp [hqi, hti]
        · have hti : t ∉ Ys i := fun h' => htY (E11Sieben.mem_Yc.1 h').1
          simp [htY, hti]
      have hmem : σ ^ 3 • onSet (Ys i) h ∈
          (mulP1 (aVec M) (mulP1 (aVec M) (mulP1 (aVec M) Hᴱ))).map (onSet (Yset M)) :=
        key ▸ ⟨_, cub_mem hF hm hh i, rfl⟩
      have := Submodule.smul_mem _ (σ ^ 3)⁻¹ hmem
      rwa [smul_smul, inv_mul_cancel₀ (pow_ne_zero 3 hσ0), one_smul] at this
    · rw [Finset.not_nonempty_iff_eq_empty] at hne
      have : onSet (Ys i) h = 0 := by
        funext t
        simp [onSet_apply, hne]
      rw [this]
      exact Submodule.zero_mem _
  have h1 := sum_le_of_disj Ys hdisj W hWs _ hWC
  have hle7 : ∑ q ∈ E11Sieben.pts (aVec M) (Yset M), Dᴱ q ≤
      ∑ i : Fin 7, Dᴱ (E11Sieben.framePt S (E11Quadrik.fano i)) :=
    calc _ ≤ ∑ q ∈ Finset.univ.image (fun i => E11Sieben.framePt S (E11Quadrik.fano i)), Dᴱ q :=
          Finset.sum_le_sum_of_subset (E11Quadrik.pts_subset_fano hF hm hs)
      _ ≤ _ := Finset.sum_image_le_of_nonneg fun _ _ => Nat.zero_le _
  exact hle7.trans h1

/-- **Rank three, non-binary common zero, with `C_Y` in place of the sum** (Astra §4, ninth
paragraph, "S = HP₂, C = HP₃ und S_Y = C_Y"): the assumption of `rank_three_nonbinary` follows
from `dim (HP₃)_Y ≤ 19` by the cubic separation. -/
theorem rank_three_nonbinary_CY (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {N : Fin 3 → Fin 3 → V} (hsym : ∀ k l, N l k = N k l)
    (h3 : finrank F (LinearMap.range (Fintype.linearCombination F N)) = 3)
    {x y : Fin 3 → F} (hxy : crs3 x y ≠ 0)
    (hx : Fintype.linearCombination F N x ∈ E11Elf.Dker M)
    (hy : Fintype.linearCombination F N y ∈ E11Elf.Dker M)
    (hnb : nFun (crs3 (E11Rahmen.SF S *ᵥ x) (E11Rahmen.SF S *ᵥ y)) ≠ 0)
    (hCY : finrank F ((mulP1 (aVec M) (mulP1 (aVec M) (mulP1 (aVec M) Hᴱ))).map
      (onSet (Yset M))) ≤ 19) : False :=
  rank_three_nonbinary h2 hF hm hs hP hk hu hsym h3 hxy hx hy hnb
    ((sum_D_le_CY h2 hF hm hs).trans hCY)

/-- **`C_Y = S_Y`** (Astra §2, "Bei dΩ = 1 ist S_Y = C_Y", and §4, ninth paragraph): in the case
`(11, 21)` with `u = 2`, `dim (HP₃)_Y ≤ 19`. From (20), `ℓ = g + d + q − u = q − 1 ≤ 0`, so
`M_Y = {f ∈ K′_Y : b₀f ∈ C_Y} = 0`. The Brent decomposition `Fʳ = K′ + span{bᵢ q_k}` restricts
on `Y` (where `bᵢ = aᵢ b₀`) to `C_Y ⊆ K′_Y + b₀ K′_Y`, and `M_Y = 0` removes the second part:
`C_Y ⊆ K′_Y = S_Y`, of dimension `21 − u = 19`. -/
theorem CY_le (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2) :
    finrank F ((mulP1 (aVec M) (mulP1 (aVec M) (mulP1 (aVec M) Hᴱ))).map
      (onSet (Yset M))) ≤ 19 := by
  obtain ⟨-, hKp, hKpp, -⟩ := E11Bridge.e11_data hm hs hP
  obtain ⟨hg, hd, -, -⟩ := E11Bridge.profile_components hP
  have hJ := E11Elf.J_eq_HP1 hm hs hP hk
  have hC : mulP1 (aVec M) (mulP1 (aVec M) (mulP1 (aVec M) Hᴱ)) = Kpp M := by
    rw [hKpp, hJ]
  -- `ℓ = 0`
  have hell := Slope.Brent.ell_eq M hs
  have hq := Slope.Brent.qOm_le (M := M) hs
  have hqq : (Slope.Brent.qDim M : ℤ) = (Slope.Brent.qOm M : ℤ) := rfl
  have hell0 : finrank F (Slope.Brent.MY M) = 0 := by
    change Slope.Brent.ell M = 0
    omega
  have hMY : Slope.Brent.MY M = ⊥ := Submodule.finrank_eq_zero.1 hell0
  -- `C_Y ⊆ K′_Y`
  have hspan : ∀ w ∈ Submodule.span F
      (Set.range fun ik : Fin 3 × Fin 11 => bVec M ik.1 * qVec M ik.2),
      ∃ w' ∈ Kprime M, onSet (Yset M) w = bVec M 0 * onSet (Yset M) w' := by
    intro w hw
    induction hw using Submodule.span_induction with
    | mem x hx =>
      obtain ⟨⟨i, k⟩, rfl⟩ := hx
      refine ⟨aVec M i * qVec M k,
        aVec_mul_mem_Kprime M i (Submodule.subset_span ⟨k, rfl⟩), ?_⟩
      funext t
      simp only [onSet_apply, Pi.mul_apply]
      split_ifs with ht
      · rw [E11Rahmen.b_eq_on_Y hs ht]; ring
      · simp
    | zero => exact ⟨0, Submodule.zero_mem _, by simp⟩
    | add x y _ _ hx hy =>
      obtain ⟨x', hx', ex⟩ := hx
      obtain ⟨y', hy', ey⟩ := hy
      exact ⟨x' + y', Submodule.add_mem _ hx' hy', by rw [map_add, map_add, ex, ey, mul_add]⟩
    | smul c x _ hx =>
      obtain ⟨x', hx', ex⟩ := hx
      exact ⟨c • x', Submodule.smul_mem _ c hx',
        by rw [map_smul, map_smul, ex, mul_smul_comm]⟩
  have hle : (Kpp M).map (onSet (Yset M)) ≤ (Kprime M).map (onSet (Yset M)) := by
    rintro _ ⟨v, hv, rfl⟩
    have hv' : v ∈ Kprime M ⊔ Submodule.span F
        (Set.range fun ik : Fin 3 × Fin 11 => bVec M ik.1 * qVec M ik.2) := by
      rw [decomp_Kprime_sup_span M]; trivial
    obtain ⟨k', hk', w, hw, rfl⟩ := Submodule.mem_sup.1 hv'
    have hw' := hspan w hw
    obtain ⟨w', hw'K, hw'Y⟩ := hw'
    have hmem : onSet (Yset M) w' ∈ Slope.Brent.MY M := by
      refine ⟨⟨w', hw'K, rfl⟩, ?_⟩
      show LinearMap.mulLeft F (bVec M 0) (onSet (Yset M) w') ∈ Slope.Brent.CY M
      rw [LinearMap.mulLeft_apply, ← hw'Y]
      have e : onSet (Yset M) w = onSet (Yset M) (k' + w) - onSet (Yset M) k' := by
        rw [map_add]; abel
      rw [e]
      exact Submodule.sub_mem _ ⟨k' + w, hv, rfl⟩ ⟨k', decomp_Kprime_le_Kpp M hk', rfl⟩
    rw [hMY, Submodule.mem_bot] at hmem
    refine ⟨k', hk', ?_⟩
    rw [map_add, hw'Y, hmem, mul_zero, add_zero]
  have h19 := E11Elf.finrank_SY hm hs hP hu
  rw [← hKp] at h19
  rw [hC]
  exact (Submodule.finrank_mono hle).trans h19.le

/-- **Rank three, non-binary common zero** (Astra §4, ninth paragraph), without further
assumption: `N` symmetric of rank three, `x, y` independent with `N x, N y ∈ a·H`, and the common
zero `d = x × y` non-binary in frame coordinates give a contradiction. -/
theorem rank_three_nonbinary_false (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {N : Fin 3 → Fin 3 → V} (hsym : ∀ k l, N l k = N k l)
    (h3 : finrank F (LinearMap.range (Fintype.linearCombination F N)) = 3)
    {x y : Fin 3 → F} (hxy : crs3 x y ≠ 0)
    (hx : Fintype.linearCombination F N x ∈ E11Elf.Dker M)
    (hy : Fintype.linearCombination F N y ∈ E11Elf.Dker M)
    (hnb : nFun (crs3 (E11Rahmen.SF S *ᵥ x) (E11Rahmen.SF S *ᵥ y)) ≠ 0) : False :=
  rank_three_nonbinary_CY h2 hF hm hs hP hk hu hsym h3 hxy hx hy hnb (CY_le hm hs hP hk hu)

/-- **Rank three reduces to a binary common zero** (Astra §4, eighth and ninth paragraphs): if
`x ↦ N x` has rank three, there are independent `x, y` with `N x, N y ∈ a·H` as in
`E11Elf.rank_three`, and every such pair has a binary common zero in frame coordinates,
`d̃ × d̃^[2] = 0` for `d̃ = x̃ × ỹ`. -/
theorem rank_three_binary (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {N : Fin 3 → Fin 3 → V} (hN : ∀ l, N l ∈ E11Elf.Dtr M) (hsym : ∀ k l, N l k = N k l)
    (h3 : finrank F (LinearMap.range (Fintype.linearCombination F N)) = 3) :
    (∃ x y : Fin 3 → F, crs3 x y ≠ 0 ∧ Fintype.linearCombination F N x ∈ E11Elf.Dker M ∧
      Fintype.linearCombination F N y ∈ E11Elf.Dker M) ∧
    ∀ x y : Fin 3 → F, crs3 x y ≠ 0 → Fintype.linearCombination F N x ∈ E11Elf.Dker M →
      Fintype.linearCombination F N y ∈ E11Elf.Dker M →
        nFun (crs3 (E11Rahmen.SF S *ᵥ x) (E11Rahmen.SF S *ᵥ y)) = 0 := by
  obtain ⟨h, hh⟩ := E11Elf.exists_span_H hm hs hP
  obtain ⟨-, R, -, -, -, hR1, -⟩ := E11Elf.e11_rel hm hs hP hk h hh
  obtain ⟨-, x, y, hxy, hx, hy, -⟩ := E11Elf.rank_three hm hs hP hk hu hN hsym h3 h R hR1 hh
  refine ⟨⟨x, y, hxy, hx, hy⟩, fun x y hxy hx hy => ?_⟩
  by_contra hnb
  exact rank_three_nonbinary_false h2 hF hm hs hP hk hu hsym h3 hxy hx hy hnb

/-- The common zero is a binary point: in the situation of `rank_three_binary`, the frame cross
product `x̃ × ỹ` is a nonzero multiple of one of the seven binary points. -/
theorem rank_three_binary_point (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {N : Fin 3 → Fin 3 → V} (hsym : ∀ k l, N l k = N k l)
    (h3 : finrank F (LinearMap.range (Fintype.linearCombination F N)) = 3)
    {x y : Fin 3 → F} (hxy : crs3 x y ≠ 0)
    (hx : Fintype.linearCombination F N x ∈ E11Elf.Dker M)
    (hy : Fintype.linearCombination F N y ∈ E11Elf.Dker M) :
    ∃ p : Fin 7, ∃ μ : F, μ ≠ 0 ∧
      crs3 (E11Rahmen.SF S *ᵥ x) (E11Rahmen.SF S *ᵥ y) = μ • E11Quadrik.bpt F p := by
  have hnb : nFun (crs3 (E11Rahmen.SF S *ᵥ x) (E11Rahmen.SF S *ᵥ y)) = 0 := by
    by_contra hnb
    exact rank_three_nonbinary_false h2 hF hm hs hP hk hu hsym h3 hxy hx hy hnb
  refine binary_point hnb ?_
  rw [crs3_mulVec]
  intro h0
  have hU : IsUnit ((E11Rahmen.SF S).adjugate)ᵀ.det := by
    rw [Matrix.det_transpose, Matrix.det_adjugate]
    exact (E11Rahmen.isUnit_det_SF hF.2.1).pow _
  exact hxy (Matrix.eq_zero_of_mulVec_eq_zero (hU.ne_zero) h0)

/-! ## Binary common zero: the normal columns (Astra §4, eighth paragraph, end) -/

/-- **Normal columns** (Astra §4, eighth paragraph, last sentence, with Astra §2, `Z₄`): an
`h ∈ H` that, outside `Y`, vanishes at every place where the raw line `ã ∧ b̃` does not pass
through `d` (i.e. `d · (ã × b̃) ≠ 0`), is zero. The triple `d ⊗ h ∈ H³` has normal image
`ℓ⁻¹ (d · (ã × b̃)) h`, which then vanishes everywhere (on `Y` because `ã × b̃ = 0` there), and
the normal map is injective on `H³`. -/
theorem normal_columns (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M)
    (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) {h : V} (hh : h ∈ Hᴱ) {d : Fin 3 → F} (hd : d ≠ 0)
    (hΩ : ∀ t, t ∉ Yset M →
      ∑ i, d i * MovingFrame.cross F ã (E11Rahmen.bT c S T) i t ≠ 0 → h t = 0) :
    h = 0 := by
  obtain ⟨-, -, -, -, -, -, -, -, -, -, -, hV, -⟩ := E11Bridge.e11_data hm hs hP
  set h' : Fin 3 → V := fun i => d i • h with hh'
  have hmem : h' ∈ piU 3 Hᴱ := mem_piU.2 fun i => Submodule.smul_mem _ _ hh
  have hN : E11Rahmen.nMap c S T h' = 0 := by
    rw [E11Rahmen.nMap_apply]
    funext t
    simp only [Finset.sum_apply, Pi.mul_apply, Pi.zero_apply, hh', Pi.smul_apply, smul_eq_mul]
    by_cases ht : t ∈ Yset M
    · simp [E11Rahmen.crossT_on_Y hF hm hs ht]
    · by_cases hc : ∑ i, d i * MovingFrame.cross F ã (E11Rahmen.bT c S T) i t = 0
      · have e : ∑ i, E11Rahmen.ellInv c S T t * MovingFrame.cross F ã (E11Rahmen.bT c S T) i t *
            (d i * h t) = E11Rahmen.ellInv c S T t * h t *
              ∑ i, d i * MovingFrame.cross F ã (E11Rahmen.bT c S T) i t := by
          rw [Finset.mul_sum]
          exact Finset.sum_congr rfl fun i _ => by ring
        rw [e, hc, mul_zero]
      · simp [hΩ t ht hc]
  have hz := E11Rahmen.nMap_injOn hF hm hs hV hmem hN
  obtain ⟨i, hi⟩ := Function.ne_iff.1 hd
  have e := congrFun hz i
  simp only [hh', Pi.zero_apply] at e
  exact (smul_eq_zero.1 e).resolve_left hi

/-- **Binary common zero, the place to work at** (Astra §4, eighth paragraph): in the rank-three
situation of `E11Elf.rank_three`, for every nonzero `d` there is a place `t ∉ Y` where the raw line
does not pass through `d` and `h_x = (N x)₀` does not vanish. Astra's degree `−1` argument has to
show `h_x(t) = 0` at exactly these places. -/
theorem exists_omega_place (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M)
    (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) {N : Fin 3 → Fin 3 → V}
    (h3 : finrank F (LinearMap.range (Fintype.linearCombination F N)) = 3)
    {x y : Fin 3 → F} (hxy : crs3 x y ≠ 0)
    (hx : Fintype.linearCombination F N x ∈ E11Elf.Dker M)
    (hy : Fintype.linearCombination F N y ∈ E11Elf.Dker M) {d : Fin 3 → F} (hd : d ≠ 0) :
    ∃ t, t ∉ Yset M ∧ ∑ i, d i * MovingFrame.cross F ã (E11Rahmen.bT c S T) i t ≠ 0 ∧
      Fintype.linearCombination F N x 0 t ≠ 0 := by
  have hli := hxy_indep hm hs hP h3 hxy hx hy
  have hne : Fintype.linearCombination F N x 0 ≠ 0 := by
    have := hli.ne_zero 0
    simpa using this
  by_contra hcon
  push Not at hcon
  exact hne (normal_columns hF hm hs hP (E11Elf.mem_Dker_iff hm hs hP hx).1 hd
    fun t ht hc => hcon t ht hc)

end E11Frame

end YangBounds.E11RangDrei
