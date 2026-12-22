module

public import YangBounds.E11Sieben

@[expose] public section

/-! # E₁₁ in the frame `BinaryFrame`: quadrics, projective zeros, cubics, rank 13

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source for the outline: `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §3 and the section
"Nächster Schritt" (steps 1 to 4) of `erkundung/char2-allgemein/opus-lean-e11-sieben.md`.

Throughout, `(2 : k) = 0`, `alg` is a frame algorithm (`E11Rahmen.IsFrame`), `ã` are the frame
coordinates and `u` runs over the seven binary points `bpt`.

* `qint_eval`: quadric interpolation at the seven binary points (values with sum zero).
* `fc_eq`, `minor_eq_zero`: a cubic `Q₁L₁ + Q₂L₂` vanishing at the seven points is a combination
  of the three Fano cubics `(x × x^[2])ₖ`; over an infinite field the coefficients are minors.
* `eq_zero_of_two_zeros` (step 2): by K35a a linear relation has at most one projective zero.
* `no_three`, `sum_lam_ge` (step 3, `b ≤ 2`): with `Tsp` of dimension two, `Σ_u λ̃_u ≥ 12`.
* `exhaust`: in the case `(10, 18, 2)` all seven `(Sᵀu)₀ ≠ 0`, `D_P + λ_P = 4`, `Σ D_P = 16`,
  `Σ λ_P = 12`; `ker_eq_lam`, `ker_eq_lamT`: `H ∩ ker(·)_{Y_P} = (Tsp a)(P) = (Tsp ã)(u)`.
* `quad_rel`, `quad_rel_framePt`, `sup_ker_eq` (step 1, in the form used): the quadric relation
  `Σ_u (Sᵀu)₀² Q(P_u) = 0` and `⨆_P H ∩ ker(·)_{Y_P} = H`, i.e. `⋂_P D_P = 0`.
* `coord`, `plane` (step 4, rank 13): on a plane whose relation has a binary zero, the linear
  triples parallel to the point modulo the relation at all seven points are the trivial ones.
* `two_relations`, `planes`: two independent relations with binary zeros; their image planes
  are complementary in `H`.
* `crossY_frame`: `E11KZehn.CrossY` in the case `(10, 18, 2)`.
* `e11_k11_frame`, `e11_k11_noProfile`: only `(11, 21)` remains. -/

noncomputable section

namespace YangBounds.E11Quadrik

open Module S4BedingterAusschluss K327 Fam
open MovingFrame (mulP1 HP Hsp Tsp piU mem_Hsp mem_piU mul_mem_mulP1)
open E11Sieben (evalPt evalPt_apply framePt pts Yc Dloc lam)
open scoped Matrix

universe u

/-! ## The seven binary points, quadrics and cubics (general) -/

section Fano

variable {K : Type*} [Field K]

/-- The seven nonzero binary vectors. -/
def fano : Fin 7 → Fin 3 → Fin 2 :=
  ![![1, 0, 0], ![0, 1, 0], ![0, 0, 1], ![1, 1, 0], ![1, 0, 1], ![0, 1, 1], ![1, 1, 1]]

variable (K) in
/-- The seven binary points in `K³`. -/
def bpt : Fin 7 → Fin 3 → K :=
  ![![1, 0, 0], ![0, 1, 0], ![0, 0, 1], ![1, 1, 0], ![1, 0, 1], ![0, 1, 1], ![1, 1, 1]]

theorem bpt_eq (i : Fin 7) (a : Fin 3) : bpt K i a = ((fano i a).val : K) := by
  fin_cases i <;> fin_cases a <;> simp [bpt, fano]

/-- A quadric `q₀x₀² + q₁x₁² + q₂x₂² + q₃x₀x₁ + q₄x₀x₂ + q₅x₁x₂`. -/
def Qe (q : Fin 6 → K) (x : Fin 3 → K) : K :=
  q 0 * x 0 ^ 2 + q 1 * x 1 ^ 2 + q 2 * x 2 ^ 2 + q 3 * (x 0 * x 1) + q 4 * (x 0 * x 2) +
    q 5 * (x 1 * x 2)

/-- The interpolating quadric for values `y` at the seven binary points. -/
def qint (y : Fin 7 → K) : Fin 6 → K :=
  ![y 0, y 1, y 2, y 3 - y 0 - y 1, y 4 - y 0 - y 2, y 5 - y 1 - y 2]

/-- **Quadric interpolation** in characteristic two: values with sum zero at the seven binary
points are taken by a quadric. -/
theorem qint_eval (h2 : (2 : K) = 0) {y : Fin 7 → K} (hy : ∑ i, y i = 0) (i : Fin 7) :
    Qe (qint y) (bpt K i) = y i := by
  rw [Fin.sum_univ_seven] at hy
  fin_cases i <;> simp [Qe, qint, bpt]
  linear_combination hy - (y 0 + y 1 + y 2 + y 6) * h2

/-- A linear form. -/
def Lf (r x : Fin 3 → K) : K := r 0 * x 0 + r 1 * x 1 + r 2 * x 2

/-- The three Fano cubics `(x × x^[2])ₖ`. -/
def N0 (x : Fin 3 → K) : K := x 1 * x 2 ^ 2 - x 2 * x 1 ^ 2
def N1 (x : Fin 3 → K) : K := x 2 * x 0 ^ 2 - x 0 * x 2 ^ 2
def N2 (x : Fin 3 → K) : K := x 0 * x 1 ^ 2 - x 1 * x 0 ^ 2

/-- The cubic `Q L + Q' L'`. -/
def fc (q q' : Fin 6 → K) (r r' x : Fin 3 → K) : K := Qe q x * Lf r x + Qe q' x * Lf r' x

/-- Its coefficients at `x₁x₂²`, `x₀²x₂`, `x₀x₁²`. -/
def n0c (q q' : Fin 6 → K) (r r' : Fin 3 → K) : K :=
  q 2 * r 1 + q 5 * r 2 + q' 2 * r' 1 + q' 5 * r' 2
def n1c (q q' : Fin 6 → K) (r r' : Fin 3 → K) : K :=
  q 0 * r 2 + q 4 * r 0 + q' 0 * r' 2 + q' 4 * r' 0
def n2c (q q' : Fin 6 → K) (r r' : Fin 3 → K) : K :=
  q 1 * r 0 + q 3 * r 1 + q' 1 * r' 0 + q' 3 * r' 1

/-- **A cubic vanishing at the seven binary points lies in the span of the Fano cubics.** -/
theorem fc_eq {q q' : Fin 6 → K} {r r' : Fin 3 → K} (h : ∀ i, fc q q' r r' (bpt K i) = 0)
    (x : Fin 3 → K) :
    fc q q' r r' x = n0c q q' r r' * N0 x + n1c q q' r r' * N1 x + n2c q q' r r' * N2 x := by
  have h0 := h 0; have h1 := h 1; have h2 := h 2; have h3 := h 3
  have h4 := h 4; have h5 := h 5; have h6 := h 6
  rw [show bpt K 0 = ![1, 0, 0] from rfl] at h0
  rw [show bpt K 1 = ![0, 1, 0] from rfl] at h1
  rw [show bpt K 2 = ![0, 0, 1] from rfl] at h2
  rw [show bpt K 3 = ![1, 1, 0] from rfl] at h3
  rw [show bpt K 4 = ![1, 0, 1] from rfl] at h4
  rw [show bpt K 5 = ![0, 1, 1] from rfl] at h5
  rw [show bpt K 6 = ![1, 1, 1] from rfl] at h6
  simp only [fc, Qe, Lf, Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons] at h0 h1 h2 h3 h4 h5 h6
  simp only [fc, Qe, Lf, N0, N1, N2, n0c, n1c, n2c]
  linear_combination x 0 ^ 3 * h0 + x 1 ^ 3 * h1 + x 2 ^ 3 * h2 +
    x 0 ^ 2 * x 1 * (h3 - h0 - h1) + x 0 * x 2 ^ 2 * (h4 - h0 - h2) +
    x 1 ^ 2 * x 2 * (h5 - h1 - h2) + x 0 * x 1 * x 2 * (h6 - h3 - h4 - h5 + h0 + h1 + h2)

open MvPolynomial in
/-- Over an infinite field, `Q · m = 0` everywhere with `Q ≠ 0` somewhere forces `m = 0`, for a
quadric `Q` and `m = L_r L_s − L_{r'} L_{s'}`. -/
theorem minor_eq_zero [Infinite K] (q : Fin 6 → K) (r s r' s' : Fin 3 → K)
    (h : ∀ x, Qe q x * (Lf r x * Lf s x - Lf r' x * Lf s' x) = 0) {x₀ : Fin 3 → K}
    (h0 : Qe q x₀ ≠ 0) (x : Fin 3 → K) : Lf r x * Lf s x - Lf r' x * Lf s' x = 0 := by
  let lp : (Fin 3 → K) → MvPolynomial (Fin 3) K := fun r =>
    C (r 0) * X 0 + C (r 1) * X 1 + C (r 2) * X 2
  let qp : MvPolynomial (Fin 3) K :=
    C (q 0) * X 0 ^ 2 + C (q 1) * X 1 ^ 2 + C (q 2) * X 2 ^ 2 + C (q 3) * (X 0 * X 1) +
      C (q 4) * (X 0 * X 2) + C (q 5) * (X 1 * X 2)
  have hl (r x : Fin 3 → K) : eval x (lp r) = Lf r x := by simp [lp, Lf]
  have hq (x : Fin 3 → K) : eval x qp = Qe q x := by simp [qp, Qe]
  have hp : qp * (lp r * lp s - lp r' * lp s') = 0 := MvPolynomial.funext fun x => by
    simp only [map_mul, map_sub, hl, hq, map_zero]
    exact h x
  rcases mul_eq_zero.1 hp with h1 | h1
  · exact absurd (by rw [← hq, h1, map_zero]) h0
  · have := congrArg (eval x) h1
    simpa [hl] using this

end Fano

/-! ## Linear relations with values in `H` at the binary points (general) -/

/-- The cross product of two points. -/
def crs {K : Type*} [CommRing K] (u v : Fin 3 → K) : Fin 3 → K :=
  ![u 1 * v 2 - u 2 * v 1, u 2 * v 0 - u 0 * v 2, u 0 * v 1 - u 1 * v 0]

section Relations

variable {K : Type*} [Field K] {r : ℕ} (x : Fin 3 → Fin r → K) (H : Submodule K (Fin r → K))

/-- K35a for the coordinates `x`: no nonzero linear form `β(x)` annihilates a nonzero `g ∈ H`. -/
def Indep : Prop :=
  ∀ g ∈ H, g ≠ 0 → ∀ β : Fin 3 → K, (∑ a, β a • (x a * g)) = 0 → β = 0

/-- Injectivity of `h ↦ Σₖ Nₖ(x) hₖ` on `H³` (the twelve cubics `Z₄`). -/
def NInj : Prop :=
  ∀ h : Fin 3 → Fin r → K, (∀ k, h k ∈ H) →
    (fun t => N0 (fun a => x a t) * h 0 t + N1 (fun a => x a t) * h 1 t +
      N2 (fun a => x a t) * h 2 t) = 0 → h = 0

variable {x H}

/-- A relation of rank at most one vanishes (K35a). -/
theorem eq_zero_of_rank_one (hI : Indep x H) {w : Fin 3 → Fin r → K} (hw : w ∈ Tsp x H)
    {γ : Fin 3 → K} {a₀ : Fin 3} (hγ : γ a₀ ≠ 0) (hpar : ∀ b, γ a₀ • w b = γ b • w a₀) :
    w = 0 := by
  obtain ⟨hH, hsum⟩ := MovingFrame.mem_Tsp.1 hw
  have hb (b : Fin 3) : w b = (γ b / γ a₀) • w a₀ := by
    rw [div_eq_inv_mul, mul_smul, ← hpar b, smul_smul, inv_mul_cancel₀ hγ, one_smul]
  by_cases h0 : w a₀ = 0
  · funext b
    rw [hb b, h0, smul_zero]
    rfl
  · have hz : (∑ b, (γ b / γ a₀) • (x b * w a₀)) = 0 := by
      rw [← hsum, Fin.sum_univ_three]
      rw [hb 0, hb 1, hb 2]
      simp only [mul_smul_comm]
    have := congrFun (hI _ (hH a₀) h0 _ hz) a₀
    simp only [Pi.zero_apply, div_self hγ] at this
    exact absurd this one_ne_zero

omit [Field K] in
theorem crs_par' {K : Type*} [CommRing K] {u v : Fin 3 → K} {w : Fin 3 → Fin r → K}
    (hu : ∀ t, u 0 * w 0 t + u 1 * w 1 t + u 2 * w 2 t = 0)
    (hv : ∀ t, v 0 * w 0 t + v 1 * w 1 t + v 2 * w 2 t = 0) (a b : Fin 3) (t : Fin r) :
    crs u v a * w b t = crs u v b * w a t := by
  have hu' := hu t
  have hv' := hv t
  fin_cases a <;> fin_cases b <;> simp only [crs, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk,
    Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons,
    Matrix.tail_cons] <;>
    first
    | linear_combination v 2 * hu' - u 2 * hv'
    | linear_combination -(v 2 * hu' - u 2 * hv')
    | linear_combination v 0 * hu' - u 0 * hv'
    | linear_combination -(v 0 * hu' - u 0 * hv')
    | linear_combination v 1 * hu' - u 1 * hv'
    | linear_combination -(v 1 * hu' - u 1 * hv')

theorem evalPt_pt {c : Fin 3 → K} {w : Fin 3 → Fin r → K} (h : evalPt c w = 0) (t : Fin r) :
    c 0 * w 0 t + c 1 * w 1 t + c 2 * w 2 t = 0 := by
  have := congrFun h t
  simpa [evalPt_apply, Fin.sum_univ_three] using this

theorem crs_ne (i j : Fin 7) (hij : i ≠ j) : crs (bpt K i) (bpt K j) ≠ 0 := by
  intro h
  have h0 := congrFun h 0
  have h1 := congrFun h 1
  have h2 := congrFun h 2
  fin_cases i <;> fin_cases j <;> simp [crs, bpt] at hij h0 h1 h2

/-- **At most one projective zero (K35a).** A linear relation vanishing at two distinct binary
points is zero. -/
theorem eq_zero_of_two_zeros (hI : Indep x H) {w : Fin 3 → Fin r → K} (hw : w ∈ Tsp x H)
    {i j : Fin 7} (hij : i ≠ j) (hi : evalPt (bpt K i) w = 0) (hj : evalPt (bpt K j) w = 0) :
    w = 0 := by
  obtain ⟨a, ha⟩ := Function.ne_iff.1 (crs_ne (K := K) i j hij)
  refine eq_zero_of_rank_one hI hw ha fun b => ?_
  funext t
  simp only [Pi.smul_apply, smul_eq_mul]
  exact crs_par' (evalPt_pt hi) (evalPt_pt hj) a b t

end Relations


/-! ## `b ≤ 2` over the cubics (general) -/

section BoundB

variable {K : Type*} [Field K] {r : ℕ} {x : Fin 3 → Fin r → K} {H : Submodule K (Fin r → K)}

theorem evalPt_mem_H {c : Fin 3 → K} {w : Fin 3 → Fin r → K} (hw : w ∈ Tsp x H) :
    evalPt c w ∈ H := by
  rw [evalPt_apply]
  exact Submodule.sum_mem _ fun i _ => H.smul_mem _ ((MovingFrame.mem_Tsp.1 hw).1 i)

theorem Lf_bpt (w : Fin 3 → Fin r → K) (i : Fin 7) (t : Fin r) :
    Lf (fun a => w a t) (bpt K i) = evalPt (bpt K i) w t := by
  simp [Lf, evalPt_apply, Fin.sum_univ_three]
  ring

/-- **No three points with local losses** (Astra §3, third paragraph, `b ≤ 2`): two nonzero
relations `w₁, w₂` vanishing at the binary points `i₁`, `i₂`, with `w₁ + w₂` vanishing at a third
point `i₃`, contradict K35a and the injectivity on the Fano cubics. -/
theorem no_three [Infinite K] (h2 : (2 : K) = 0) (hI : Indep x H) (hN : NInj x H)
    {w₁ w₂ : Fin 3 → Fin r → K} (hw₁ : w₁ ∈ Tsp x H) (hw₂ : w₂ ∈ Tsp x H) (hw₁0 : w₁ ≠ 0)
    (hw₂0 : w₂ ≠ 0) {i₁ i₂ i₃ : Fin 7} (h12 : i₁ ≠ i₂) (h13 : i₁ ≠ i₃) (h23 : i₂ ≠ i₃)
    (e₁ : evalPt (bpt K i₁) w₁ = 0) (e₂ : evalPt (bpt K i₂) w₂ = 0)
    (e₃ : evalPt (bpt K i₃) (w₁ + w₂) = 0) : False := by
  classical
  -- the interpolating quadrics
  set y₁ : Fin 7 → K := fun i => (if i = i₁ then 1 else 0) + (if i = i₃ then 1 else 0)
    with hy₁
  set y₂ : Fin 7 → K := fun i => (if i = i₂ then 1 else 0) + (if i = i₃ then 1 else 0)
    with hy₂
  have hs₁ : ∑ i, y₁ i = 0 := by
    simp only [hy₁, Finset.sum_add_distrib, Finset.sum_ite_eq', Finset.mem_univ, ↓reduceIte]
    linear_combination h2
  have hs₂ : ∑ i, y₂ i = 0 := by
    simp only [hy₂, Finset.sum_add_distrib, Finset.sum_ite_eq', Finset.mem_univ, ↓reduceIte]
    linear_combination h2
  set q₁ := qint y₁ with hq₁def
  set q₂ := qint y₂ with hq₂def
  have hq₁ : ∀ i, Qe q₁ (bpt K i) = y₁ i := qint_eval h2 hs₁
  have hq₂ : ∀ i, Qe q₂ (bpt K i) = y₂ i := qint_eval h2 hs₂
  let ρ₁ : Fin r → Fin 3 → K := fun t a => w₁ a t
  let ρ₂ : Fin r → Fin 3 → K := fun t a => w₂ a t
  -- the cubic vanishes at the seven binary points
  have hvan (t : Fin r) (i : Fin 7) : fc q₁ q₂ (ρ₁ t) (ρ₂ t) (bpt K i) = 0 := by
    have E1 := congrFun e₁ t
    have E2 := congrFun e₂ t
    have E3 := congrFun e₃ t
    rw [map_add, Pi.add_apply] at E3
    simp only [fc, hq₁, hq₂, ρ₁, ρ₂, Lf_bpt]
    simp only [Pi.zero_apply] at E1 E2 E3
    by_cases hi1 : i = i₁
    · subst hi1; simp [hy₁, hy₂, h12, h13, E1]
    by_cases hi2 : i = i₂
    · subst hi2; simp [hy₁, hy₂, Ne.symm h12, h23, E2]
    by_cases hi3 : i = i₃
    · subst hi3; simp [hy₁, hy₂, Ne.symm h13, Ne.symm h23, E3]
    simp [hy₁, hy₂, hi1, hi2, hi3]
  -- the coefficients at the Fano cubics
  let n : Fin 3 → Fin r → K := ![fun t => n0c q₁ q₂ (ρ₁ t) (ρ₂ t),
    fun t => n1c q₁ q₂ (ρ₁ t) (ρ₂ t), fun t => n2c q₁ q₂ (ρ₁ t) (ρ₂ t)]
  have hH₁ := (MovingFrame.mem_Tsp.1 hw₁).1
  have hH₂ := (MovingFrame.mem_Tsp.1 hw₂).1
  have hn : ∀ k, n k ∈ H := by
    intro k
    fin_cases k
    · have e : n 0 = q₁ 2 • w₁ 1 + q₁ 5 • w₁ 2 + q₂ 2 • w₂ 1 + q₂ 5 • w₂ 2 := by
        funext t; simp [n, n0c, ρ₁, ρ₂]
      rw [show (⟨0, by norm_num⟩ : Fin 3) = 0 from rfl, e]
      exact H.add_mem (H.add_mem (H.add_mem (H.smul_mem _ (hH₁ 1)) (H.smul_mem _ (hH₁ 2)))
        (H.smul_mem _ (hH₂ 1))) (H.smul_mem _ (hH₂ 2))
    · have e : n 1 = q₁ 0 • w₁ 2 + q₁ 4 • w₁ 0 + q₂ 0 • w₂ 2 + q₂ 4 • w₂ 0 := by
        funext t; simp [n, n1c, ρ₁, ρ₂]
      rw [show (⟨1, by norm_num⟩ : Fin 3) = 1 from rfl, e]
      exact H.add_mem (H.add_mem (H.add_mem (H.smul_mem _ (hH₁ 2)) (H.smul_mem _ (hH₁ 0)))
        (H.smul_mem _ (hH₂ 2))) (H.smul_mem _ (hH₂ 0))
    · have e : n 2 = q₁ 1 • w₁ 0 + q₁ 3 • w₁ 1 + q₂ 1 • w₂ 0 + q₂ 3 • w₂ 1 := by
        funext t; simp [n, n2c, ρ₁, ρ₂]
      rw [show (⟨2, by norm_num⟩ : Fin 3) = 2 from rfl, e]
      exact H.add_mem (H.add_mem (H.add_mem (H.smul_mem _ (hH₁ 0)) (H.smul_mem _ (hH₁ 1)))
        (H.smul_mem _ (hH₂ 0))) (H.smul_mem _ (hH₂ 1))
  -- at `x` the cubic is zero, since `w₁`, `w₂` are relations
  have hrel : (fun t => N0 (fun a => x a t) * n 0 t + N1 (fun a => x a t) * n 1 t +
      N2 (fun a => x a t) * n 2 t) = 0 := by
    funext t
    have e := fc_eq (hvan t) (fun a => x a t)
    have r1 := congrFun (MovingFrame.mem_Tsp.1 hw₁).2 t
    have r2 := congrFun (MovingFrame.mem_Tsp.1 hw₂).2 t
    simp only [Pi.add_apply, Pi.mul_apply, Pi.zero_apply] at r1 r2
    have hz : fc q₁ q₂ (ρ₁ t) (ρ₂ t) (fun a => x a t) = 0 := by
      simp only [fc, Lf, ρ₁, ρ₂]
      linear_combination Qe q₁ (fun a => x a t) * r1 + Qe q₂ (fun a => x a t) * r2
    simp only [Pi.zero_apply, n, Matrix.cons_val_zero, Matrix.cons_val_one,
      Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons]
    rw [← hz, e]; ring
  have hn0 := hN n hn hrel
  -- hence the cubic vanishes identically
  have hall (t : Fin r) (y : Fin 3 → K) : fc q₁ q₂ (ρ₁ t) (ρ₂ t) y = 0 := by
    rw [fc_eq (hvan t) y]
    have a0 := congrFun (congrFun hn0 0) t
    have a1 := congrFun (congrFun hn0 1) t
    have a2 := congrFun (congrFun hn0 2) t
    simp only [n, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.head_cons, Matrix.tail_cons, Pi.zero_apply] at a0 a1 a2
    rw [a0, a1, a2]; ring
  -- the minors of `(L₁, L₂)` vanish
  have hQ : Qe q₁ (bpt K i₁) ≠ 0 := by
    rw [hq₁]; simp [hy₁, h13]
  have hmin (t t' : Fin r) (y : Fin 3 → K) :
      Lf (ρ₁ t) y * Lf (ρ₂ t') y - Lf (ρ₁ t') y * Lf (ρ₂ t) y = 0 := by
    refine minor_eq_zero q₁ _ _ _ _ (fun y => ?_) hQ y
    have f1 := hall t y
    have f2 := hall t' y
    simp only [fc] at f1 f2
    linear_combination Lf (ρ₂ t') y * f1 - Lf (ρ₂ t) y * f2
  -- `g = w₁(P_{i₂})` is nonzero and spans the values of `w₂`
  set g := evalPt (bpt K i₂) w₁ with hg
  have hg0 : g ≠ 0 := fun h => hw₁0 (eq_zero_of_two_zeros hI hw₁ h12 e₁ h)
  have hgH : g ∈ H := evalPt_mem_H hw₁
  have hpar (a : Fin 3) (t t' : Fin r) : g t * w₂ a t' = g t' * w₂ a t := by
    have m := hmin t t' (bpt K i₂ + Pi.single a 1)
    have m0 := hmin t t' (Pi.single a 1)
    have z (s : Fin r) : Lf (ρ₂ s) (bpt K i₂) = 0 := by
      rw [Lf_bpt, e₂]; rfl
    have lin (ρ : Fin 3 → K) (u v : Fin 3 → K) : Lf ρ (u + v) = Lf ρ u + Lf ρ v := by
      simp only [Lf, Pi.add_apply]; ring
    have sing (s : Fin r) (ρ : Fin r → Fin 3 → K) (w : Fin 3 → Fin r → K)
        (hρ : ρ = fun t a => w a t) : Lf (ρ s) (Pi.single a 1) = w a s := by
      subst hρ
      fin_cases a <;> simp [Lf]
    rw [lin, lin, lin, lin, z, z] at m
    have gt (s : Fin r) : Lf (ρ₁ s) (bpt K i₂) = g s := by rw [Lf_bpt]
    rw [gt, gt, sing t' ρ₂ w₂ rfl, sing t ρ₂ w₂ rfl] at m
    rw [sing t' ρ₂ w₂ rfl, sing t ρ₂ w₂ rfl] at m0
    linear_combination m - m0
  obtain ⟨t₀, ht₀⟩ := Function.ne_iff.1 hg0
  have hw₂g (a : Fin 3) : w₂ a = (w₂ a t₀ / g t₀) • g := by
    funext t'
    have := hpar a t₀ t'
    simp only [Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at this ht₀ ⊢
    field_simp
    linear_combination this
  have hsum : (∑ a, (w₂ a t₀ / g t₀) • (x a * g)) = 0 := by
    rw [← (MovingFrame.mem_Tsp.1 hw₂).2, Fin.sum_univ_three]
    conv_rhs => rw [hw₂g 0, hw₂g 1, hw₂g 2]
    simp only [mul_smul_comm]
  have hβ := hI g hgH hg0 _ hsum
  apply hw₂0
  funext a
  rw [hw₂g a, show w₂ a t₀ / g t₀ = 0 from congrFun hβ a, zero_smul]
  rfl

/-- The local loss at the binary point `i`: `λ̃_i = dim (Tsp x H)(i)`. -/
def lamT (x : Fin 3 → Fin r → K) (H : Submodule K (Fin r → K)) (i : Fin 7) : ℕ :=
  finrank K ((Tsp x H).map (evalPt (bpt K i)))

theorem evalPt_eq_zero_of_smul {c : K} (hc : c ≠ 0) {p : Fin 3 → K} {w : Fin 3 → Fin r → K}
    (h : evalPt p (c • w) = 0) : evalPt p w = 0 := by
  rw [map_smul] at h
  exact (smul_eq_zero.1 h).resolve_left hc

/-- Two relations with zeros at distinct binary points are independent. -/
theorem pair_indep (hI : Indep x H) {w w' : Fin 3 → Fin r → K} (hw : w ∈ Tsp x H)
    (hw0 : w ≠ 0) (hw'0 : w' ≠ 0) {i j : Fin 7} (hij : i ≠ j)
    (ei : evalPt (bpt K i) w = 0) (ej : evalPt (bpt K j) w' = 0) {c c' : K}
    (h : c • w + c' • w' = 0) : c = 0 ∧ c' = 0 := by
  by_cases hc : c = 0
  · subst hc
    rw [zero_smul, zero_add] at h
    exact ⟨rfl, (smul_eq_zero.1 h).resolve_right hw'0⟩
  · exfalso
    have e : c • w = -(c' • w') := eq_neg_of_add_eq_zero_left h
    have hj : evalPt (bpt K j) (c • w) = 0 := by rw [e, map_neg, map_smul, ej, smul_zero, neg_zero]
    exact hw0 (eq_zero_of_two_zeros hI hw hij ei (evalPt_eq_zero_of_smul hc hj))

/-- **`b ≤ 2`, counted** (Astra §3, third paragraph): with a two-dimensional space of relations,
`Σ_P λ_P ≥ 12` over the seven binary points, where `λ_P = dim (Tsp)(P)`. -/
theorem sum_lam_ge [Infinite K] (h2 : (2 : K) = 0) (hI : Indep x H) (hN : NInj x H)
    (hT : finrank K (Tsp x H) = 2) :
    12 ≤ ∑ i : Fin 7, lamT x H i := by
  classical
  unfold lamT
  set d : Fin 7 → ℕ := fun i => finrank K ↥(Tsp x H ⊓ LinearMap.ker (evalPt (bpt K i)))
    with hd
  have hrn (i : Fin 7) : finrank K ((Tsp x H).map (evalPt (bpt K i))) + d i = 2 := by
    rw [← hT]; exact MovingFrame.finrank_map_add_inf_ker _ _
  have hle (i : Fin 7) : d i ≤ 2 := by have := hrn i; omega
  have ex (i : Fin 7) (hi : d i ≠ 0) :
      ∃ w ∈ Tsp x H, w ≠ 0 ∧ evalPt (bpt K i) w = 0 := by
    have hne : Tsp x H ⊓ LinearMap.ker (evalPt (bpt K i)) ≠ ⊥ := fun h0 => hi (by
      change finrank K ↥(Tsp x H ⊓ LinearMap.ker (evalPt (bpt K i))) = 0
      rw [h0, finrank_bot])
    obtain ⟨w, ⟨hw, hwk⟩, hw0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hne
    exact ⟨w, hw, hw0, hwk⟩
  have key : ∑ i, d i ≤ 2 := by
    by_cases hA : ∃ i₀, d i₀ = 2
    · obtain ⟨i₀, hi₀⟩ := hA
      have hall : Tsp x H ⊓ LinearMap.ker (evalPt (bpt K i₀)) = Tsp x H :=
        Submodule.eq_of_le_of_finrank_eq inf_le_left (by rw [hT]; exact hi₀)
      have hz (j : Fin 7) (hj : j ≠ i₀) : d j = 0 := by
        by_contra hj0
        obtain ⟨w, hw, hw0, hwj⟩ := ex j hj0
        have hwi : w ∈ Tsp x H ⊓ LinearMap.ker (evalPt (bpt K i₀)) := by rw [hall]; exact hw
        exact hw0 (eq_zero_of_two_zeros hI hw hj hwj hwi.2)
      rw [Finset.sum_eq_single i₀ (fun j _ hj => hz j hj) (by simp)]
      omega
    · push Not at hA
      have h1 (i : Fin 7) : d i ≤ 1 := by have := hle i; have := hA i; omega
      set s := Finset.univ.filter (fun i => d i ≠ 0) with hsdef
      have hs : s.card ≤ 2 := by
        by_contra hc
        push Not at hc
        obtain ⟨i₁, hi₁, i₂, hi₂, i₃, hi₃, h12, h13, h23⟩ := Finset.two_lt_card.1 hc
        obtain ⟨w₁, hw₁, hw₁0, e₁⟩ := ex i₁ (Finset.mem_filter.1 hi₁).2
        obtain ⟨w₂, hw₂, hw₂0, e₂⟩ := ex i₂ (Finset.mem_filter.1 hi₂).2
        obtain ⟨w₃, hw₃, hw₃0, e₃⟩ := ex i₃ (Finset.mem_filter.1 hi₃).2
        -- three vectors in a two-dimensional space are dependent
        let v : Fin 3 → Tsp x H := ![⟨w₁, hw₁⟩, ⟨w₂, hw₂⟩, ⟨w₃, hw₃⟩]
        have hnli : ¬ LinearIndependent K v := fun hli => by
          have := hli.fintype_card_le_finrank
          rw [hT] at this
          simp at this
        obtain ⟨g, hg, i, hgi⟩ := Fintype.not_linearIndependent_iff.1 hnli
        have hg' : g 0 • w₁ + g 1 • w₂ + g 2 • w₃ = 0 := by
          have := congrArg Subtype.val hg
          simpa [Fin.sum_univ_three, v] using this
        by_cases g2 : g 2 = 0
        · rw [g2, zero_smul, add_zero] at hg'
          obtain ⟨a0, a1⟩ := pair_indep hI hw₁ hw₁0 hw₂0 h12 e₁ e₂ hg'
          fin_cases i <;> simp_all
        by_cases g0 : g 0 = 0
        · rw [g0, zero_smul, zero_add] at hg'
          obtain ⟨a1, a2⟩ := pair_indep hI hw₂ hw₂0 hw₃0 h23 e₂ e₃ hg'
          exact g2 a2
        by_cases g1 : g 1 = 0
        · rw [g1, zero_smul, add_zero] at hg'
          obtain ⟨a0, a2⟩ := pair_indep hI hw₁ hw₁0 hw₃0 h13 e₁ e₃ hg'
          exact g2 a2
        refine no_three h2 hI hN (Submodule.smul_mem _ (g 0) hw₁)
          (Submodule.smul_mem _ (g 1) hw₂) (smul_ne_zero g0 hw₁0) (smul_ne_zero g1 hw₂0)
          h12 h13 h23 (by rw [map_smul, e₁, smul_zero]) (by rw [map_smul, e₂, smul_zero]) ?_
        rw [eq_neg_of_add_eq_zero_left hg', map_neg, map_smul, e₃, smul_zero, neg_zero]
      calc ∑ i, d i = ∑ i ∈ s, d i := (Finset.sum_filter_ne_zero _).symm
        _ ≤ ∑ i ∈ s, 1 := Finset.sum_le_sum fun i _ => h1 i
        _ = s.card := by simp
        _ ≤ 2 := hs
  have htot : ∑ i, (finrank K ((Tsp x H).map (evalPt (bpt K i))) + d i) = 14 := by
    rw [Finset.sum_congr rfl fun i _ => hrn i]
    simp
  rw [Finset.sum_add_distrib] at htot
  omega

end BoundB

/-! ## In the frame `BinaryFrame`: K35a and the Fano cubics for `ã` -/

section Frame

variable {k : Type u} [Field k] {m r : ℕ} {alg : BilinearAlgorithm k 3 2 m r}
  {M : BilinearAlgorithm (RatFunc k) 3 2 m r}
  {c : Fin r → Fin 3 → Fin 2 → k} {S : Matrix (Fin 3) (Fin 3) k}
  {T : Matrix (Fin 2) (Fin 2) k} {ν : Fin r → k}

local notation "F" => RatFunc k
local notation "ι" => algebraMap k (RatFunc k)
local notation "ã" => E11Rahmen.aT c S T
local notation "Hᴿ" => Hsp (aVec M) (Jspace M)

instance infinite_ratFunc : Infinite (RatFunc k) :=
  Infinite.of_injective _ (RatFunc.algebraMap_injective k)

theorem aT_eq_R (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M) (a : Fin 3)
    (t : Fin r) : ã a t = ∑ i, (E11Rahmen.SF S)ᵀ⁻¹ a i * aVec M i t :=
  E11Rahmen.inv_formula_SF hF.2.1
    (fun i => by simp only [E11Rahmen.SF_apply]; exact E11Rahmen.aVec_eq hF hm i t) a

/-- **K35a for the frame coordinates `ã`.** -/
theorem indep_frame (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M)
    (hs : Scaled M) : Indep ã Hᴿ := by
  intro g hg hg0 β hβ
  have hJ : g ∈ Jspace M := MovingFrame.Hsp_le _ hg
  have hli := Slope.Brent.degree_one_independent hm hJ hg0
  have h0 := decomp_aVec_zero M hs
  set R := (E11Rahmen.SF S)ᵀ⁻¹ with hRdef
  set γ := Matrix.vecMul β R with hγdef
  have hγ : ∑ i, γ i • ![g, aVec M 1 * g, aVec M 2 * g] i = 0 := by
    rw [← hβ]
    funext t
    have e0 : aVec M 0 t = 1 := congrFun h0 t
    simp only [Finset.sum_apply, Pi.smul_apply, Pi.mul_apply, smul_eq_mul, Fin.sum_univ_three,
      Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons,
      Matrix.tail_cons, aT_eq_R hF hm, hγdef, Matrix.vecMul, dotProduct, e0]
    ring
  have hz := Fintype.linearIndependent_iff.1 hli γ hγ
  have hγ0 : γ = 0 := funext hz
  have hu : IsUnit (E11Rahmen.SF S)ᵀ.det := by
    rw [Matrix.det_transpose]; exact E11Rahmen.isUnit_det_SF hF.2.1
  have e : Matrix.vecMul γ (E11Rahmen.SF S)ᵀ = β := by
    rw [hγdef, Matrix.vecMul_vecMul, hRdef, Matrix.nonsing_inv_mul _ hu, Matrix.vecMul_one]
  rw [← e, hγ0, Matrix.zero_vecMul]

/-- **Injectivity on the Fano cubics for `ã`** (`Z₄` of the frame). -/
theorem ninj_frame (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M) (hV : Hsp (aVec M) Hᴿ = ⊥) : NInj ã Hᴿ := by
  intro h hh hz
  have hk := E11Rahmen.kap_ne_zero hF.2.2.1
  refine E11Rahmen.nMap_injOn hF hm hs hV (mem_piU.2 hh) ?_
  rw [E11Rahmen.nMap_apply]
  have e1 (i : Fin 3) : E11Rahmen.ellInv c S T * MovingFrame.cross F ã (E11Rahmen.bT c S T) i =
      ((E11Rahmen.kap T)⁻¹ * ι T.det) • MovingFrame.cross F ã (E11Kubik.sq ã) i := by
    rw [mul_smul, ← E11Rahmen.frame_normal_identity h2 hF i, smul_smul, inv_mul_cancel₀ hk,
      one_smul]
  simp only [e1, smul_mul_assoc, ← Finset.smul_sum]
  convert smul_zero ((E11Rahmen.kap T)⁻¹ * ι T.det)
  funext t
  have := congrFun hz t
  simp only [Pi.zero_apply, N0, N1, N2] at this
  simp only [Finset.sum_apply, Pi.mul_apply, Pi.zero_apply, Fin.sum_univ_three,
    MovingFrame.cross_apply, E11Kubik.sq, Pi.sub_apply, Matrix.cons_val_zero,
    Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons]
  linear_combination this

/-- `ã` and `a` give the same space `H·P₁`. -/
theorem mulP1_aT_eq (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M)
    (X : Submodule F (Fin r → F)) : mulP1 ã X = mulP1 (aVec M) X := by
  apply le_antisymm
  · exact MovingFrame.mulP1_le_iff.2 fun a v hv => E11Rahmen.aT_mul_mem hF hm hv a
  · refine MovingFrame.mulP1_le_iff.2 fun i v hv => ?_
    have e : aVec M i * v = ∑ a, (ι (S a i)) • (ã a * v) := by
      funext t
      simp only [Pi.mul_apply, Finset.sum_apply, Pi.smul_apply, smul_eq_mul,
        E11Rahmen.aVec_eq hF hm i t, Finset.sum_mul]
      exact Finset.sum_congr rfl fun a _ => by ring
    rw [e]
    exact Submodule.sum_mem _ fun a _ => Submodule.smul_mem _ _ (mul_mem_mulP1 hv a)

/-- The binary point `i` in the original coordinates: `Sᵀu`. -/
def sTu (S : Matrix (Fin 3) (Fin 3) k) (i : Fin 7) : k := ∑ a, ((fano i a).val : k) * S a 0

/-- **Values of the relations of `ã` are values of relations of `a`:** at the frame point
`Sᵀu/(Sᵀu)₀` of the binary point `u`, `(Tsp ã)(u) ⊆ (Tsp a)(Sᵀu/(Sᵀu)₀)`. -/
theorem map_frame_le (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M)
    (W : Submodule F (Fin r → F)) (i : Fin 7) (hsi : sTu S i ≠ 0) :
    (Tsp ã W).map (evalPt (bpt F i)) ≤
      (Tsp (aVec M) W).map (evalPt (framePt S (fano i))) := by
  rintro _ ⟨v, hv, rfl⟩
  obtain ⟨hvW, hvs⟩ := MovingFrame.mem_Tsp.1 hv
  set B := (E11Rahmen.SF S)⁻¹ with hBdef
  have hu : IsUnit (E11Rahmen.SF S).det := E11Rahmen.isUnit_det_SF hF.2.1
  have hSB : E11Rahmen.SF S * B = 1 := Matrix.mul_nonsing_inv _ hu
  have hSB' (b a : Fin 3) : ∑ i, E11Rahmen.SF S b i * B i a = if b = a then 1 else 0 := by
    have := congrFun (congrFun hSB b) a
    rw [Matrix.mul_apply] at this
    rw [this, Matrix.one_apply]
  let w : Fin 3 → Fin r → F := fun i => ∑ a, B i a • v a
  have hw : w ∈ Tsp (aVec M) W := by
    refine MovingFrame.mem_Tsp.2 ⟨fun i => Submodule.sum_mem _ fun a _ =>
      Submodule.smul_mem _ _ (hvW a), ?_⟩
    rw [← hvs]
    funext t
    have e (j : Fin 3) : aVec M j t = ∑ b, E11Rahmen.SF S b j * ã b t := by
      simp only [E11Rahmen.SF_apply]; exact E11Rahmen.aVec_eq hF hm j t
    simp only [Pi.add_apply, Pi.mul_apply, w, Finset.sum_apply, Pi.smul_apply, smul_eq_mul, e]
    have := hSB'
    simp only [Fin.sum_univ_three] at this ⊢
    have t00 := this 0 0; have t01 := this 0 1; have t02 := this 0 2
    have t10 := this 1 0; have t11 := this 1 1; have t12 := this 1 2
    have t20 := this 2 0; have t21 := this 2 1; have t22 := this 2 2
    simp only [ite_true, Fin.reduceEq, ite_false] at t00 t01 t02 t10 t11 t12 t20 t21 t22
    linear_combination (ã 0 t * v 0 t) * t00 + (ã 0 t * v 1 t) * t01 + (ã 0 t * v 2 t) * t02 +
      (ã 1 t * v 0 t) * t10 + (ã 1 t * v 1 t) * t11 + (ã 1 t * v 2 t) * t12 +
      (ã 2 t * v 0 t) * t20 + (ã 2 t * v 1 t) * t21 + (ã 2 t * v 2 t) * t22
  have hs' : (ι (sTu S i)) ≠ 0 := (map_ne_zero _).2 hsi
  refine ⟨(ι (sTu S i)) • w, Submodule.smul_mem _ _ hw, ?_⟩
  rw [map_smul]
  funext t
  have hf (j : Fin 3) : framePt S (fano i) j = (∑ b, bpt F i b * E11Rahmen.SF S b j) /
      ι (sTu S i) := by
    simp only [framePt, sTu, E11Rahmen.SF_apply, bpt_eq, map_sum, map_mul, map_natCast]
  simp only [Pi.smul_apply, smul_eq_mul, evalPt_apply, Finset.sum_apply, hf, w]
  have := hSB'
  simp only [Fin.sum_univ_three] at this ⊢
  have t00 := this 0 0; have t01 := this 0 1; have t02 := this 0 2
  have t10 := this 1 0; have t11 := this 1 1; have t12 := this 1 2
  have t20 := this 2 0; have t21 := this 2 1; have t22 := this 2 2
  simp only [ite_true, Fin.reduceEq, ite_false] at t00 t01 t02 t10 t11 t12 t20 t21 t22
  field_simp
  linear_combination (bpt F i 0 * v 0 t) * t00 + (bpt F i 0 * v 1 t) * t01 +
    (bpt F i 0 * v 2 t) * t02 + (bpt F i 1 * v 0 t) * t10 + (bpt F i 1 * v 1 t) * t11 +
    (bpt F i 1 * v 2 t) * t12 + (bpt F i 2 * v 0 t) * t20 + (bpt F i 2 * v 1 t) * t21 +
    (bpt F i 2 * v 2 t) * t22

/-- **Local losses in `ã` bound those in `a`:** at the frame point `Sᵀu/(Sᵀu)₀` of the binary
point `u`, `dim (Tsp ã)(u) ≤ dim (Tsp a)(Sᵀu/(Sᵀu)₀)`. -/
theorem lam_frame_ge (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M)
    (W : Submodule F (Fin r → F)) (i : Fin 7) (hsi : sTu S i ≠ 0) :
    finrank F ((Tsp ã W).map (evalPt (bpt F i))) ≤
      finrank F ((Tsp (aVec M) W).map (evalPt (framePt S (fano i)))) :=
  Submodule.finrank_mono (map_frame_le hF hm W i hsi)

end Frame

/-! ## E₁₁, case `(10, 18, 2)`: `b = 2` and the full local annihilators -/

section E11

variable {k : Type u} [Field k] {alg : BilinearAlgorithm k 3 2 11 54}
  {M : BilinearAlgorithm (RatFunc k) 3 2 11 54}
  {c : Fin 54 → Fin 3 → Fin 2 → k} {S : Matrix (Fin 3) (Fin 3) k}
  {T : Matrix (Fin 2) (Fin 2) k} {ν : Fin 54 → k}

local notation "F" => RatFunc k
local notation "ι" => algebraMap k (RatFunc k)
local notation "ã" => E11Rahmen.aT c S T
local notation "Hᴱ" => Hsp (aVec M) (Jspace M)
local notation "HP₁ᴱ" => mulP1 (aVec M) (Hsp (aVec M) (Jspace M))
local notation "HP₂ᴱ" => mulP1 (aVec M) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M)))
local notation "Dᴱ" => Dloc (aVec M) (Yset M) (Hsp (aVec M) (Jspace M))
local notation "λᴱ" => lam (aVec M) (Hsp (aVec M) (Jspace M))
local notation "λ̃" => lamT (E11Rahmen.aT c S T) (Hsp (aVec M) (Jspace M))

/-- In the case `k = 10` the relations of `ã` on `H` form a plane. -/
theorem finrank_Tsp_aT (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M)
    (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 10) : finrank F (Tsp ã Hᴱ) = 2 := by
  obtain ⟨-, -, -, -, -, -, -, -, -, dH, -, -, -⟩ := E11Bridge.e11_data hm hs hP
  have hc := MovingFrame.finrank_Tsp (K := F) (a := ã) (J := Hᴱ)
  rw [mulP1_aT_eq hF hm, hk, dH] at hc
  omega

/-- **`b = 2`** (Astra §3, third paragraph), in the frame coordinates: `Σ_P λ̃_P ≥ 12`. -/
theorem sum_lamT_ge (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 10) : 12 ≤ ∑ i : Fin 7, λ̃ i := by
  obtain ⟨-, -, -, -, -, -, -, -, -, -, -, hV, -⟩ := E11Bridge.e11_data hm hs hP
  exact sum_lam_ge (E11Rahmen.two_eq_zero_F h2) (indep_frame hF hm hs)
    (ninj_frame h2 hF hm hs hV) (finrank_Tsp_aT hF hm hs hP hk)

theorem univ_erase_zero : (Finset.univ.erase (0 : Fin 3 → Fin 2)) = Finset.univ.image fano := by
  decide

open Classical in
theorem pts_subset_fano (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M)
    (hs : Scaled M) :
    pts (aVec M) (Yset M) ⊆ Finset.univ.image fun i => framePt S (fano i) := by
  have h := E11Sieben.pts_subset_frame hF hm hs
  rw [univ_erase_zero, Finset.image_image] at h
  exact h

theorem sum_D_ge (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 10) (hL : finrank F HP₂ᴱ = 18) (hu : Slope.Brent.uDim M = 2) :
    16 ≤ ∑ i : Fin 7, Dᴱ (framePt S (fano i)) := by
  classical
  have h := (E11Sieben.k10_seven ⟨c, S, T, ν, hF⟩ hm hs hP hk hL hu).2.1
  calc 16 ≤ _ := h
    _ ≤ ∑ p ∈ Finset.univ.image (fun i => framePt S (fano i)), Dᴱ p := by
        exact Finset.sum_le_sum_of_subset (pts_subset_fano hF hm hs)
    _ ≤ _ := Finset.sum_image_le_of_nonneg fun _ _ => Nat.zero_le _

theorem framePt_zero (i : Fin 7) : framePt S (fano i) 0 = ι (sTu S i) / ι (sTu S i) := rfl

/-- Where `(Sᵀu)₀ = 0` the frame point is not hit by `Y`. -/
theorem D_eq_zero (hs : Scaled M) {i : Fin 7} (h0 : sTu S i = 0) :
    Dᴱ (framePt S (fano i)) = 0 := by
  have hY : Yc (aVec M) (Yset M) (framePt S (fano i)) = ∅ := by
    ext t
    simp only [Finset.notMem_empty, iff_false]
    intro ht
    have e := congrFun (E11Sieben.mem_Yc.1 ht).2 0
    have e1 : aVec M 0 t = 1 := congrFun (decomp_aVec_zero M hs) t
    simp only [E11Sieben.val] at e
    rw [framePt_zero, h0, map_zero, div_zero, e1] at e
    exact one_ne_zero e
  unfold Dloc
  rw [hY]
  have : (Hᴱ).map (onSet (∅ : Finset (Fin 54))) = ⊥ := by
    rw [eq_bot_iff]
    rintro _ ⟨v, -, rfl⟩
    rw [Submodule.mem_bot]
    funext t
    simp [onSet_apply]
  rw [this, finrank_bot]

theorem D_add_lamT_le (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M)
    (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 10) (i : Fin 7) :
    Dᴱ (framePt S (fano i)) + λ̃ i ≤ 4 := by
  have h2T := finrank_Tsp_aT hF hm hs hP hk
  have hle : λ̃ i ≤ 2 := by
    rw [← h2T]; exact Submodule.finrank_map_le _ _
  by_cases hsi : sTu S i = 0
  · rw [D_eq_zero hs hsi]; omega
  · have := lam_frame_ge hF hm Hᴱ i hsi
    have := E11Sieben.local_loss_e11 hm hs hP (framePt S (fano i))
    unfold lam lamT at *
    omega

/-- **Full exhaustion** (Astra §3, end of the third paragraph): in the case `(10, 18, 2)` every
binary point is hit by `Y`, and at each of the seven frame points
`dim H_{Y_P} + λ_P = 4` with `λ_P = λ̃_P`, `Σ_P dim H_{Y_P} = 16`, `Σ_P λ_P = 12`. -/
theorem exhaust (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 10) (hL : finrank F HP₂ᴱ = 18) (hu : Slope.Brent.uDim M = 2) :
    (∀ i, sTu S i ≠ 0 ∧ Dᴱ (framePt S (fano i)) + λᴱ (framePt S (fano i)) = 4 ∧
      λᴱ (framePt S (fano i)) = λ̃ i) ∧
    ∑ i : Fin 7, Dᴱ (framePt S (fano i)) = 16 ∧ ∑ i : Fin 7, λ̃ i = 12 := by
  have hD := sum_D_ge hF hm hs hP hk hL hu
  have hl := sum_lamT_ge h2 hF hm hs hP hk
  have hle := D_add_lamT_le hF hm hs hP hk
  have h2T := finrank_Tsp_aT hF hm hs hP hk
  have hsum : ∑ i : Fin 7, (Dᴱ (framePt S (fano i)) + λ̃ i) = 28 := by
    have hlt : ∑ i : Fin 7, (Dᴱ (framePt S (fano i)) + λ̃ i) ≤ ∑ _i : Fin 7, 4 :=
      Finset.sum_le_sum fun i _ => hle i
    rw [Finset.sum_add_distrib] at hlt ⊢
    simp at hlt
    omega
  have heq (i : Fin 7) : Dᴱ (framePt S (fano i)) + λ̃ i = 4 := by
    by_contra hne
    have hlt : ∑ j : Fin 7, (Dᴱ (framePt S (fano j)) + λ̃ j) < ∑ _j : Fin 7, 4 :=
      Finset.sum_lt_sum (fun j _ => hle j) ⟨i, Finset.mem_univ _, by have := hle i; omega⟩
    simp at hlt
    omega
  refine ⟨fun i => ?_, ?_, ?_⟩
  · have hli : λ̃ i ≤ 2 := by rw [← h2T]; exact Submodule.finrank_map_le _ _
    have hsi : sTu S i ≠ 0 := fun h0 => by
      have := heq i
      rw [D_eq_zero hs h0] at this
      omega
    have h1 := lam_frame_ge hF hm Hᴱ i hsi
    have h3 := E11Sieben.local_loss_e11 hm hs hP (framePt S (fano i))
    have h4 := heq i
    unfold lam lamT at *
    exact ⟨hsi, by omega, by omega⟩
  · rw [Finset.sum_add_distrib] at hsum; omega
  · rw [Finset.sum_add_distrib] at hsum; omega

/-- **The local kernels are the values of the relations**: `H ∩ ker(·)_{Y_P} = (Tsp)(P)` at each
of the seven frame points. -/
theorem ker_eq_lam (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 10) (hL : finrank F HP₂ᴱ = 18) (hu : Slope.Brent.uDim M = 2)
    (i : Fin 7) :
    Hᴱ ⊓ LinearMap.ker (onSet (Yc (aVec M) (Yset M) (framePt S (fano i)))) =
      (Tsp (aVec M) Hᴱ).map (evalPt (framePt S (fano i))) := by
  obtain ⟨-, -, -, -, -, -, -, -, -, dH, -, -, -⟩ := E11Bridge.e11_data hm hs hP
  obtain ⟨-, hDl, -⟩ := (exhaust h2 hF hm hs hP hk hL hu).1 i
  have hle : (Tsp (aVec M) Hᴱ).map (evalPt (framePt S (fano i))) ≤
      Hᴱ ⊓ LinearMap.ker (onSet (Yc (aVec M) (Yset M) (framePt S (fano i)))) := by
    rintro _ ⟨w, hw, rfl⟩
    exact E11Sieben.evalPt_mem E11Sieben.val_eq_of_mem_Yc hw
  have hr := MovingFrame.finrank_map_add_inf_ker
    (onSet (Yc (aVec M) (Yset M) (framePt S (fano i)))) Hᴱ
  unfold Dloc lam at hDl
  refine (Submodule.eq_of_le_of_finrank_eq hle ?_).symm
  omega

end E11

/-! ## Step 1: the quadric relation and `⋂ D_P = 0` -/

section Quadric

variable {k : Type u} [Field k]

local notation "ι" => algebraMap k (RatFunc k)

/-- The six quadratic monomials at a point, in the order of `MovingFrame.w2`. -/
def w2c {K : Type*} [Field K] (p : Fin 3 → K) : Fin 6 → K :=
  ![p 0 * p 0, p 0 * p 1, p 0 * p 2, p 1 * p 1, p 1 * p 2, p 2 * p 2]

/-- `(Sᵀu)_l` for the binary point `i`. -/
def sTuL (S : Matrix (Fin 3) (Fin 3) k) (i : Fin 7) (l : Fin 3) : k :=
  ∑ a, ((fano i a).val : k) * S a l

/-- **The quadric relation** in characteristic two: `Σ_u Q(Sᵀu) = 0` over the seven binary
points, for each quadratic monomial `Q`. -/
theorem quad_rel (h2 : (2 : k) = 0) (S : Matrix (Fin 3) (Fin 3) k) (j l : Fin 3) :
    ∑ i : Fin 7, sTuL S i j * sTuL S i l = 0 := by
  simp only [sTuL, ← bpt_eq, Fin.sum_univ_seven, Fin.sum_univ_three]
  simp only [bpt, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
    Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val]
  linear_combination (2 * (S 0 j * S 0 l + S 1 j * S 1 l + S 2 j * S 2 l) +
    (S 0 j * S 1 l + S 0 j * S 2 l + S 1 j * S 0 l + S 1 j * S 2 l + S 2 j * S 0 l +
      S 2 j * S 1 l)) * h2

theorem framePt_eq (S : Matrix (Fin 3) (Fin 3) k) (i : Fin 7) (l : Fin 3) :
    framePt S (fano i) l = ι (sTuL S i l) / ι (sTu S i) := rfl

theorem quad_rel_framePt (h2 : (2 : k) = 0) (S : Matrix (Fin 3) (Fin 3) k)
    (hs : ∀ i, sTu S i ≠ 0) (m : Fin 6) :
    ∑ i : Fin 7, (ι (sTu S i)) ^ 2 * w2c (framePt S (fano i)) m = 0 := by
  have key (j l : Fin 3) :
      ∑ i : Fin 7, (ι (sTu S i)) ^ 2 * (framePt S (fano i) j * framePt S (fano i) l) = 0 := by
    have e (i : Fin 7) : (ι (sTu S i)) ^ 2 * (framePt S (fano i) j * framePt S (fano i) l) =
        ι (sTuL S i j * sTuL S i l) := by
      have h0 : ι (sTu S i) ≠ 0 := (map_ne_zero _).2 (hs i)
      rw [framePt_eq, framePt_eq, map_mul]
      field_simp
    simp only [e, ← map_sum, quad_rel h2 S j l, map_zero]
  fin_cases m <;> simp only [w2c, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk,
    Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons,
    Matrix.tail_cons, Matrix.cons_val] <;> exact key _ _

/-- Two binary points with the same frame point are equal. -/
theorem framePt_inj {S : Matrix (Fin 3) (Fin 3) k} (hS : S.det ≠ 0) {i j : Fin 7}
    (hsi : sTu S i ≠ 0) (hsj : sTu S j ≠ 0) (h : framePt S (fano i) = framePt S (fano j)) :
    i = j := by
  have hl (l : Fin 3) : sTuL S i l * sTu S j = sTuL S j l * sTu S i := by
    have e := congrFun h l
    rw [framePt_eq, framePt_eq] at e
    have hi : ι (sTu S i) ≠ 0 := (map_ne_zero _).2 hsi
    have hj : ι (sTu S j) ≠ 0 := (map_ne_zero _).2 hsj
    rw [div_eq_div_iff hi hj, ← map_mul, ← map_mul] at e
    exact (algebraMap k (RatFunc k)).injective e
  let v : Fin 3 → k := fun a => sTu S j * bpt k i a - sTu S i * bpt k j a
  have hv : Matrix.vecMul v S = 0 := by
    funext l
    have := hl l
    simp only [sTuL, ← bpt_eq, Fin.sum_univ_three] at this
    simp only [Matrix.vecMul, dotProduct, v, Pi.zero_apply, Fin.sum_univ_three]
    linear_combination this
  have hv0 := Matrix.eq_zero_of_vecMul_eq_zero hS hv
  have e0 := congrFun hv0 0
  have e1 := congrFun hv0 1
  have e2 := congrFun hv0 2
  simp only [v, Pi.zero_apply] at e0 e1 e2
  by_contra hij
  fin_cases i <;> fin_cases j <;> simp [bpt] at hij e0 e1 e2 <;> simp_all

end Quadric

section E11Quadric

variable {k : Type u} [Field k] {alg : BilinearAlgorithm k 3 2 11 54}
  {M : BilinearAlgorithm (RatFunc k) 3 2 11 54}
  {c : Fin 54 → Fin 3 → Fin 2 → k} {S : Matrix (Fin 3) (Fin 3) k}
  {T : Matrix (Fin 2) (Fin 2) k} {ν : Fin 54 → k}

local notation "F" => RatFunc k
local notation "ι" => algebraMap k (RatFunc k)
local notation "Hᴱ" => Hsp (aVec M) (Jspace M)
local notation "HP₁ᴱ" => mulP1 (aVec M) (Hsp (aVec M) (Jspace M))
local notation "HP₂ᴱ" => mulP1 (aVec M) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M)))
local notation "Dᴱ" => Dloc (aVec M) (Yset M) (Hsp (aVec M) (Jspace M))

theorem onSet_w2 {r : ℕ} {a : Fin 3 → Fin r → F} {X : Finset (Fin r)} {p : Fin 3 → F}
    (hc : ∀ t ∈ X, ∀ i, a i t = p i) (m : Fin 6) (g : Fin r → F) :
    onSet X (MovingFrame.w2 a m * g) = w2c p m • onSet X g := by
  funext t
  simp only [onSet_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul]
  split_ifs with ht
  · fin_cases m <;> simp [MovingFrame.w2, w2c, hc t ht]
  · simp

theorem onSet_onSet_of_subset {r : ℕ} {X Z : Finset (Fin r)} (h : X ⊆ Z) (v : Fin r → F) :
    onSet X (onSet Z v) = onSet X v := by
  funext t
  simp only [onSet_apply]
  split_ifs with h1 h2 <;> first | rfl | exact absurd (h h1) h2

theorem onSet_onSet_of_disj {r : ℕ} {X Z : Finset (Fin r)} (h : ∀ t ∈ X, t ∉ Z)
    (v : Fin r → F) : onSet X (onSet Z v) = 0 := by
  funext t
  simp only [onSet_apply, Pi.zero_apply]
  split_ifs with h1 h2 <;> first | rfl | exact absurd h2 (h t h1)

/-- **Step 1 (quadrics), in the form used:** in the case `(10, 18, 2)` the local kernels
`K_P = H ∩ ker(·)_{Y_P}` span `H`, i.e. `⋂_P D_P = 0` (Astra §3, second paragraph). From
`dim (HP₂)_Y = 16 = Σ_P dim D_P` and the quadric relation `Σ_P (Sᵀu)₀² Q(P) = 0`. -/
theorem sup_ker_eq (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 10) (hL : finrank F HP₂ᴱ = 18) (hu : Slope.Brent.uDim M = 2) :
    (⨆ i : Fin 7, Hᴱ ⊓ LinearMap.ker (onSet (Yc (aVec M) (Yset M) (framePt S (fano i))))) =
      Hᴱ := by
  classical
  obtain ⟨hex, hDsum, -⟩ := exhaust h2 hF hm hs hP hk hL hu
  have h2T := finrank_Tsp_aT hF hm hs hP hk
  set Yi : Fin 7 → Finset (Fin 54) := fun i => Yc (aVec M) (Yset M) (framePt S (fano i))
    with hYi
  have hsT (i : Fin 7) : sTu S i ≠ 0 := (hex i).1
  -- every frame point is hit
  have hD2 (i : Fin 7) : 2 ≤ Dᴱ (framePt S (fano i)) := by
    obtain ⟨-, h4, h5⟩ := hex i
    have : lamT (E11Rahmen.aT c S T) Hᴱ i ≤ 2 := by
      rw [← h2T]; exact Submodule.finrank_map_le _ _
    omega
  have hpts (i : Fin 7) : framePt S (fano i) ∈ pts (aVec M) (Yset M) := by
    by_contra hn
    have hY : Yi i = ∅ := by
      ext t
      simp only [Finset.notMem_empty, iff_false]
      intro ht
      obtain ⟨htY, hval⟩ := E11Sieben.mem_Yc.1 ht
      exact hn (hval ▸ E11Sieben.val_mem_pts htY)
    have := hD2 i
    unfold Dloc at this
    rw [show Yc (aVec M) (Yset M) (framePt S (fano i)) = Yi i from rfl, hY] at this
    have h0 : (Hᴱ).map (onSet (∅ : Finset (Fin 54))) = ⊥ := by
      rw [eq_bot_iff]
      rintro _ ⟨v, -, rfl⟩
      rw [Submodule.mem_bot]
      funext t
      simp [onSet_apply]
    rw [h0, finrank_bot] at this
    omega
  -- `(HP₂)_Y` is all of `⊕_P H_{Y_P}`
  set W' := ⨆ p ∈ pts (aVec M) (Yset M), (Hᴱ).map (onSet (Yc (aVec M) (Yset M) p)) with hW'
  have hsub : HP₂ᴱ.map (onSet (Yset M)) ≤ W' := by
    rintro _ ⟨v, hv, rfl⟩
    rw [E11Sieben.onSet_Y_sum (a := aVec M) (Yset M) v]
    refine Submodule.sum_mem _ fun p hp => ?_
    exact Submodule.mem_iSup_of_mem p (Submodule.mem_iSup_of_mem hp
      (E11Sieben.map_onSet_Yc_le (Yset M) p Hᴱ ⟨v, hv, rfl⟩))
  have hW'le : finrank F W' ≤ 16 := by
    refine (E11Sieben.finrank_biSup_le _ _).trans ?_
    rw [← hDsum]
    calc _ ≤ ∑ p ∈ Finset.univ.image (fun i => framePt S (fano i)), Dᴱ p :=
          Finset.sum_le_sum_of_subset (pts_subset_fano hF hm hs)
      _ ≤ _ := Finset.sum_image_le_of_nonneg fun _ _ => Nat.zero_le _
  have h16 := (E11Rahmen.e11_k10_sharp_frame h2 hF hm hs hP hk hL hu).2.2.2.2
  have heq : HP₂ᴱ.map (onSet (Yset M)) = W' :=
    Submodule.eq_of_le_of_finrank_le hsub (by omega)
  -- membership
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
  let v : Fin 7 → Fin 54 → F := fun i => ∑ m, w2c (framePt S (fano i)) m • g m
  have hvH (i : Fin 7) : v i ∈ Hᴱ := Submodule.sum_mem _ fun m _ => Submodule.smul_mem _ _ (hgH m)
  have hvY (i : Fin 7) :
      onSet (Yi i) (v i) = onSet (Yi i) (MovingFrame.eval2 F (aVec M) g) := by
    rw [MovingFrame.eval2_apply, map_sum, map_sum]
    refine Finset.sum_congr rfl fun m _ => ?_
    rw [onSet_w2 E11Sieben.val_eq_of_mem_Yc, map_smul]
  have hsubY (i : Fin 7) : Yi i ⊆ Yset M := fun t ht => (E11Sieben.mem_Yc.1 ht).1
  have hYY (i : Fin 7) : onSet (Yi i) (MovingFrame.eval2 F (aVec M) g) =
      if i = i₀ then onSet (Yi i₀) h else 0 := by
    rw [← onSet_onSet_of_subset (hsubY i), hzY]
    split_ifs with hi
    · rw [hi, onSet_onSet_of_subset (subset_refl _)]
    · refine onSet_onSet_of_disj (fun t ht ht' => hi ?_) h
      exact framePt_inj hF.2.1 (hsT i) (hsT i₀)
        ((E11Sieben.mem_Yc.1 ht).2.symm.trans (E11Sieben.mem_Yc.1 ht').2)
  have hK (i : Fin 7) : v i - (if i = i₀ then h else 0) ∈
      Hᴱ ⊓ LinearMap.ker (onSet (Yi i)) := by
    refine ⟨Submodule.sub_mem _ (hvH i) (by split_ifs; exacts [hh, Submodule.zero_mem _]), ?_⟩
    change onSet (Yi i) (v i - (if i = i₀ then h else 0)) = 0
    rw [map_sub, hvY, hYY]
    split_ifs with hi
    · rw [hi, sub_self]
    · rw [map_zero, sub_zero]
  have hrel : ∑ i, (ι (sTu S i)) ^ 2 • v i = 0 := by
    simp only [v, Finset.smul_sum, smul_smul]
    rw [Finset.sum_comm]
    refine Finset.sum_eq_zero fun m _ => ?_
    rw [← Finset.sum_smul, quad_rel_framePt h2 S hsT m, zero_smul]
  have hs0 : (ι (sTu S i₀)) ^ 2 ≠ 0 := pow_ne_zero _ ((map_ne_zero _).2 (hsT i₀))
  have key : (ι (sTu S i₀)) ^ 2 • h =
      -∑ i, (ι (sTu S i)) ^ 2 • (v i - (if i = i₀ then h else 0)) := by
    simp only [smul_sub, Finset.sum_sub_distrib, hrel, zero_sub, neg_neg]
    rw [Finset.sum_eq_single i₀ (fun j _ hj => by simp [hj]) (by simp)]
    simp
  have hmem : (ι (sTu S i₀)) ^ 2 • h ∈
      ⨆ i : Fin 7, Hᴱ ⊓ LinearMap.ker (onSet (Yc (aVec M) (Yset M) (framePt S (fano i)))) := by
    rw [key]
    exact Submodule.neg_mem _ (Submodule.sum_mem _ fun i _ =>
      Submodule.smul_mem _ _ (Submodule.mem_iSup_of_mem i (hK i)))
  have := Submodule.smul_mem _ ((ι (sTu S i₀)) ^ 2)⁻¹ hmem
  rwa [smul_smul, inv_mul_cancel₀ hs0, one_smul] at this

end E11Quadric

/-! ## Rank 13 on a plane (Astra §3, fourth paragraph) -/

section Plane

variable {K : Type*} [Field K]

/-- For a relation with binary zero `i0`: the index of the first basis vector of its plane. -/
def ia : Fin 7 → Fin 3 := ![1, 0, 0, 0, 0, 0, 0]

/-- For a relation with binary zero `i0`: the index of the second basis vector of its plane. -/
def ib : Fin 7 → Fin 3 := ![2, 2, 1, 2, 1, 1, 1]

variable (K) in
/-- First coordinates of `r₀, r₁, r₂` in the basis `r_{ia}, r_{ib}` (characteristic two). -/
def rho0 : Fin 7 → Fin 3 → K :=
  ![![0, 1, 0], ![1, 0, 0], ![1, 0, 0], ![1, 1, 0], ![1, 0, 1], ![1, 0, 0], ![1, 0, 1]]

variable (K) in
/-- Second coordinates of `r₀, r₁, r₂` in the basis `r_{ia}, r_{ib}` (characteristic two). -/
def rho1 : Fin 7 → Fin 3 → K :=
  ![![0, 0, 1], ![0, 0, 1], ![0, 1, 0], ![0, 0, 1], ![0, 1, 0], ![0, 1, 1], ![0, 1, 1]]

set_option linter.unusedSimpArgs false in
/-- **Rank 13, in coordinates** (Astra §3, fourth paragraph). The plane of a relation `R` with
binary zero `i0` has coordinates in which `R(x) = (Σ ρ₀ₖxₖ, Σ ρ₁ₖxₖ)`. A triple of linear maps
`x ↦ (Σₖ xₖ αₙₖ, Σₖ xₖ βₙₖ)ₙ` whose value at every binary point `P` is parallel to `P` modulo
`R(P)` lies in the five-dimensional space of the trivial solutions `x ↦ x f + μ R(x)`. The
24 linear conditions on the 18 unknowns have rank 13; each of the 18 identities below is a
combination of them over `𝔽₂`, found by elimination. -/
theorem coord (h2 : (2 : K) = 0) (i0 : Fin 7) (α β : Fin 3 → Fin 3 → K)
    (hA : ∀ i m, crs (bpt K i) (fun n => ∑ k, bpt K i k * α n k) m * (∑ k, bpt K i k * rho1 K i0 k) =
      crs (bpt K i) (fun n => ∑ k, bpt K i k * β n k) m * (∑ k, bpt K i k * rho0 K i0 k))
    (hB : ∀ m, crs (bpt K i0) (fun n => ∑ k, bpt K i0 k * α n k) m = 0 ∧
      crs (bpt K i0) (fun n => ∑ k, bpt K i0 k * β n k) m = 0) :
    ∃ f₀ f₁ : K, ∃ μ : Fin 3 → K, ∀ n k, α n k = (if n = k then f₀ else 0) + μ n * rho0 K i0 k ∧
      β n k = (if n = k then f₁ else 0) + μ n * rho1 K i0 k := by
  fin_cases i0
  · -- zero at binary point 0, basis indices 1, 2
    have z10 := (hB 1).1
    have z11 := (hB 1).2
    have z20 := (hB 2).1
    have z21 := (hB 2).2
    have e10 := hA 1 0
    have e12 := hA 1 2
    have e20 := hA 2 0
    have e21 := hA 2 1
    have e30 := hA 3 0
    have e31 := hA 3 1
    have e32 := hA 3 2
    have e40 := hA 4 0
    have e41 := hA 4 1
    have e42 := hA 4 2
    have e50 := hA 5 0
    have e51 := hA 5 1
    have e52 := hA 5 2
    have e60 := hA 6 0
    have e61 := hA 6 1
    have e62 := hA 6 2
    simp only [crs, bpt, rho0, rho1, Fin.sum_univ_three, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, one_mul, zero_mul, add_zero, zero_add, mul_one, mul_zero, sub_zero, zero_sub] at z10 z11 z20 z21 e10 e12 e20 e21 e30 e31 e32 e40 e41 e42 e50 e51 e52 e60 e61 e62
    refine ⟨α 2 2, β 1 1, ![α 0 1, α 1 1 - α 2 2, α 2 1], fun n k => ?_⟩
    fin_cases n <;> fin_cases k
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e21 + e41 + z10 + (-α 0 2 + α 2 0) * h2,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e12 + e32 + z21 + (-β 0 1) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e12⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e21,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e12 + e21 + e51 + (-α 0 1 - α 0 2 + β 0 2) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination z20,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination z21⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e20 + (α 1 2) * h2,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e12 + e20 + e21 + e32 + e41 + e50 + e51 + e61 + z11 + z21 + (-α 0 0 - α 0 1 - 2 * α 0 2 + α 1 2 + α 2 0 + α 2 2 + β 0 2) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination z10 + (α 2 0) * h2,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination z11 + (β 2 0) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e10 + (β 2 1) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e10 + e12 + e21 + e32 + e41 + e51 + e61 + z11 + z21 + (-α 0 0 - α 0 1 - 2 * α 0 2 + α 2 0 + α 2 2 + β 0 2) * h2⟩
  · -- zero at binary point 1, basis indices 0, 2
    have e01 := hA 0 1
    have e02 := hA 0 2
    have z00 := (hB 0).1
    have z01 := (hB 0).2
    have z20 := (hB 2).1
    have z21 := (hB 2).2
    have e20 := hA 2 0
    have e21 := hA 2 1
    have e30 := hA 3 0
    have e31 := hA 3 1
    have e32 := hA 3 2
    have e40 := hA 4 0
    have e41 := hA 4 1
    have e42 := hA 4 2
    have e50 := hA 5 0
    have e51 := hA 5 1
    have e52 := hA 5 2
    have e60 := hA 6 0
    have e61 := hA 6 1
    have e62 := hA 6 2
    simp only [crs, bpt, rho0, rho1, Fin.sum_univ_three, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, one_mul, zero_mul, add_zero, zero_add, mul_one, mul_zero, sub_zero, zero_sub] at e01 e02 z00 z01 z20 z21 e20 e21 e30 e31 e32 e40 e41 e42 e50 e51 e52 e60 e61 e62
    refine ⟨α 2 2, β 0 0, ![α 0 0 - α 2 2, α 1 0, α 2 0], fun n k => ?_⟩
    fin_cases n <;> fin_cases k
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination z20 + (α 0 1) * h2,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination z21 + (β 0 1) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e21,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e02 + e20 + e21 + e32 + e40 + e41 + e50 + e60 + z01 + z21 + (-α 0 0 - α 0 2 + α 1 0 + α 1 1 + 2 * α 1 2 - α 2 1 + β 0 2 - β 1 2) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e02 + (β 1 0) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e20 + e50 + z00 + (α 1 1 + α 1 2 - α 2 1 - α 2 2) * h2,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e02 + e32 + z21 + (-β 0 0 + β 1 0 + β 1 1) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e20 + (α 1 2) * h2,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e02 + e20 + e40 + (α 1 2) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e01⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination z00,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination z01⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e01 + e02 + e20 + e32 + e40 + e50 + e60 + z01 + z21 + (α 1 0 + α 1 1 + 2 * α 1 2 - α 2 0 - α 2 1 - α 2 2 - β 0 0 - β 1 2 + β 2 2) * h2⟩
  · -- zero at binary point 2, basis indices 0, 1
    have e01 := hA 0 1
    have e02 := hA 0 2
    have e10 := hA 1 0
    have e12 := hA 1 2
    have z00 := (hB 0).1
    have z01 := (hB 0).2
    have z10 := (hB 1).1
    have z11 := (hB 1).2
    have e30 := hA 3 0
    have e31 := hA 3 1
    have e32 := hA 3 2
    have e40 := hA 4 0
    have e41 := hA 4 1
    have e42 := hA 4 2
    have e50 := hA 5 0
    have e51 := hA 5 1
    have e52 := hA 5 2
    have e60 := hA 6 0
    have e61 := hA 6 1
    have e62 := hA 6 2
    simp only [crs, bpt, rho0, rho1, Fin.sum_univ_three, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, one_mul, zero_mul, add_zero, zero_add, mul_one, mul_zero, sub_zero, zero_sub] at e01 e02 e10 e12 z00 z01 z10 z11 e30 e31 e32 e40 e41 e42 e50 e51 e52 e60 e61 e62
    refine ⟨α 1 1, β 0 0, ![α 0 0 - α 1 1, α 1 0, α 2 0], fun n k => ?_⟩
    fin_cases n <;> fin_cases k
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e12 + (α 0 1) * h2,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e01 + e10 + e12 + e30 + e32 + e41 + e50 + e60 + z01 + z11 + (α 0 1 + α 1 1 + α 1 2 - α 2 0 - 2 * α 2 1 - α 2 2 + β 2 1) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination z10,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination z11⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e02 + (β 1 0) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e01 + e02 + e10 + e30 + e41 + e50 + e60 + z01 + z11 + (α 1 1 + α 1 2 - α 2 0 - 2 * α 2 1 - α 2 2 + β 2 1) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination z00 + (α 1 2) * h2,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination z01 + (β 1 2) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e01⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e10,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e01 + e10 + e30 + (-α 2 0 - α 2 1 + β 2 1) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e10 + e50 + z00 + (α 1 2 - α 2 1) * h2,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e01 + e41 + z11 + (-β 2 0) * h2⟩
  · -- zero at binary point 3, basis indices 0, 2
    have e01 := hA 0 1
    have e02 := hA 0 2
    have e10 := hA 1 0
    have e12 := hA 1 2
    have e20 := hA 2 0
    have e21 := hA 2 1
    have z00 := (hB 0).1
    have z01 := (hB 0).2
    have z10 := (hB 1).1
    have z11 := (hB 1).2
    have z20 := (hB 2).1
    have z21 := (hB 2).2
    have e40 := hA 4 0
    have e41 := hA 4 1
    have e42 := hA 4 2
    have e50 := hA 5 0
    have e51 := hA 5 1
    have e52 := hA 5 2
    have e60 := hA 6 0
    have e61 := hA 6 1
    have e62 := hA 6 2
    simp only [crs, bpt, rho0, rho1, Fin.sum_univ_three, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, one_mul, zero_mul, add_zero, zero_add, mul_one, mul_zero, sub_zero, zero_sub] at e01 e02 e10 e12 e20 e21 z00 z01 z10 z11 z20 z21 e40 e41 e42 e50 e51 e52 e60 e61 e62
    refine ⟨α 2 2, β 0 0, ![α 0 0 - α 2 2, α 1 0, α 2 0], fun n k => ?_⟩
    fin_cases n <;> fin_cases k
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e20 + e60 + z00 + z20 + (α 0 1 + α 1 2 - α 2 0 - α 2 1 - β 1 0 - β 1 1 - β 1 2 + β 2 0 + β 2 1 + β 2 2) * h2,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e12⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e21,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e01 + e10 + e12 + e20 + e21 + e40 + e41 + e50 + e60 + z21 + (-α 0 0 - α 0 2 + α 1 0 + α 1 1 + 2 * α 1 2 - α 2 1 + β 0 0 + β 0 2 - 2 * β 1 0 - 2 * β 1 1 - 2 * β 1 2 + 2 * β 2 1 + β 2 2) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e02 + (β 1 0) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e20 + e60 + z00 + (α 1 1 + α 1 2 - α 2 0 - α 2 1 - α 2 2 - β 1 0 - β 1 1 - β 1 2 + β 2 0 + β 2 1 + β 2 2) * h2,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e02 + e12 + z21⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e20 + (α 1 2) * h2,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e02 + e20 + e40 + (α 1 2) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e01⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination z00 + (-α 2 0) * h2,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e10 + (β 2 1) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e10 + e12 + e20 + e40 + e50 + e60 + z21 + (α 1 0 + α 1 1 + 2 * α 1 2 - α 2 0 - α 2 1 - α 2 2 - 2 * β 1 0 - 2 * β 1 1 - 2 * β 1 2 + β 2 0 + 2 * β 2 1 + 2 * β 2 2) * h2⟩
  · -- zero at binary point 4, basis indices 0, 1
    have e01 := hA 0 1
    have e02 := hA 0 2
    have e10 := hA 1 0
    have e12 := hA 1 2
    have e20 := hA 2 0
    have e21 := hA 2 1
    have e30 := hA 3 0
    have e31 := hA 3 1
    have e32 := hA 3 2
    have z00 := (hB 0).1
    have z01 := (hB 0).2
    have z10 := (hB 1).1
    have z11 := (hB 1).2
    have z20 := (hB 2).1
    have z21 := (hB 2).2
    have e50 := hA 5 0
    have e51 := hA 5 1
    have e52 := hA 5 2
    have e60 := hA 6 0
    have e61 := hA 6 1
    have e62 := hA 6 2
    simp only [crs, bpt, rho0, rho1, Fin.sum_univ_three, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, one_mul, zero_mul, add_zero, zero_add, mul_one, mul_zero, sub_zero, zero_sub] at e01 e02 e10 e12 e20 e21 e30 e31 e32 z00 z01 z10 z11 z20 z21 e50 e51 e52 e60 e61 e62
    refine ⟨α 1 1, β 0 0, ![α 0 0 - α 1 1, α 1 0, α 2 0], fun n k => ?_⟩
    fin_cases n <;> fin_cases k
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e12 + (α 0 1) * h2,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e02 + e10 + e12 + e20 + e21 + e30 + e32 + e50 + e60 + z11 + (α 0 1 + α 1 1 + α 1 2 - α 2 0 - 2 * α 2 1 - α 2 2 - β 0 0 - β 1 1 - 2 * β 1 2 + 2 * β 2 0 + 2 * β 2 1 + 2 * β 2 2) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e10 + e60 + z00 + z10 + (-α 0 0 + α 1 0 + α 1 1 + α 1 2 - α 2 1 - β 1 0 - β 1 1 - β 1 2 + β 2 0 + β 2 1 + β 2 2) * h2,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e21 + (β 0 2) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e02 + (β 1 0) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e10 + e20 + e21 + e30 + e50 + e60 + z11 + (α 1 1 + α 1 2 - α 2 0 - 2 * α 2 1 - α 2 2 - β 0 0 - β 1 0 - β 1 1 - 2 * β 1 2 + 2 * β 2 0 + 2 * β 2 1 + 2 * β 2 2) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination z00 + (α 1 2) * h2,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e20⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e01⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e10,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e01 + e10 + e30 + (-α 2 0 - α 2 1 + β 2 1) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e10 + e60 + z00 + (α 1 0 + α 1 2 - α 2 0 - α 2 1 - β 1 0 - β 1 1 - β 1 2 + β 2 0 + β 2 1 + β 2 2) * h2,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e01 + e21 + z11 + (-β 0 0 + β 2 2) * h2⟩
  · -- zero at binary point 5, basis indices 0, 1
    have e01 := hA 0 1
    have e02 := hA 0 2
    have e10 := hA 1 0
    have e12 := hA 1 2
    have e20 := hA 2 0
    have e21 := hA 2 1
    have e30 := hA 3 0
    have e31 := hA 3 1
    have e32 := hA 3 2
    have e40 := hA 4 0
    have e41 := hA 4 1
    have e42 := hA 4 2
    have z00 := (hB 0).1
    have z01 := (hB 0).2
    have z10 := (hB 1).1
    have z11 := (hB 1).2
    have z20 := (hB 2).1
    have z21 := (hB 2).2
    have e60 := hA 6 0
    have e61 := hA 6 1
    have e62 := hA 6 2
    simp only [crs, bpt, rho0, rho1, Fin.sum_univ_three, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, one_mul, zero_mul, add_zero, zero_add, mul_one, mul_zero, sub_zero, zero_sub] at e01 e02 e10 e12 e20 e21 e30 e31 e32 e40 e41 e42 z00 z01 z10 z11 z20 z21 e60 e61 e62
    refine ⟨α 1 1, β 0 0, ![α 0 0 - α 1 1, α 1 0, α 2 0], fun n k => ?_⟩
    fin_cases n <;> fin_cases k
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e12 + (α 0 1) * h2,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e01 + e20 + e21 + e30 + e41 + e61 + z00 + (-2 * α 0 0 - α 0 1 - 2 * α 0 2 + α 1 1 + α 1 2 + α 2 0 + α 2 2 + β 0 0 + β 0 1 + β 0 2 - β 2 0 - β 2 2) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e21,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e01 + e12 + e20 + e32 + e40 + e61 + z01 + (-α 0 0 - α 0 2 + α 1 2 + α 2 0 + α 2 1 + α 2 2 + β 0 2 + β 1 1 - β 2 0 - β 2 1 - β 2 2) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e02 + (β 1 0) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e01 + e02 + e12 + e20 + e21 + e30 + e32 + e41 + e61 + z00 + (-α 0 0 - 2 * α 0 2 - α 1 0 + α 1 2 + α 2 0 + α 2 2 + β 0 2 + β 1 0 + β 1 1 - β 2 0 - β 2 2) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e20 + (α 1 2) * h2,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e02 + e20 + e40 + (α 1 2) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e01⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e10,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e01 + e10 + e30 + (-α 2 0 - α 2 1 + β 2 1) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e10 + e20 + z00 + (α 1 2 - α 2 1) * h2,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e10 + e12 + e21 + e32 + e40 + e41 + e61 + z00 + z01 + (-α 0 0 - 2 * α 0 2 + α 1 2 + α 2 0 + α 2 2 + β 0 2 + β 1 1 - β 2 0 - β 2 1 - β 2 2) * h2⟩
  · -- zero at binary point 6, basis indices 0, 1
    have e01 := hA 0 1
    have e02 := hA 0 2
    have e10 := hA 1 0
    have e12 := hA 1 2
    have e20 := hA 2 0
    have e21 := hA 2 1
    have e30 := hA 3 0
    have e31 := hA 3 1
    have e32 := hA 3 2
    have e40 := hA 4 0
    have e41 := hA 4 1
    have e42 := hA 4 2
    have e50 := hA 5 0
    have e51 := hA 5 1
    have e52 := hA 5 2
    have z00 := (hB 0).1
    have z01 := (hB 0).2
    have z10 := (hB 1).1
    have z11 := (hB 1).2
    have z20 := (hB 2).1
    have z21 := (hB 2).2
    simp only [crs, bpt, rho0, rho1, Fin.sum_univ_three, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, one_mul, zero_mul, add_zero, zero_add, mul_one, mul_zero, sub_zero, zero_sub] at e01 e02 e10 e12 e20 e21 e30 e31 e32 e40 e41 e42 e50 e51 e52 z00 z01 z10 z11 z20 z21
    refine ⟨α 1 1, β 0 0, ![α 0 0 - α 1 1, α 1 0, α 2 0], fun n k => ?_⟩
    fin_cases n <;> fin_cases k
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e12 + (α 0 1) * h2,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e10 + e21 + e40 + e41 + e51 + z00 + (-α 0 0 - α 0 1 - 2 * α 0 2 + α 1 0 + α 1 1 + α 1 2 - α 2 1 + β 0 0 + β 0 1 + 2 * β 0 2 - β 1 0 - β 1 2 - β 2 0 - β 2 2) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e10 + e40 + e41 + z00 + (-α 0 0 + α 1 0 + α 1 1 + α 1 2 - α 2 1 + β 0 0 + β 0 2 - β 1 0 - β 1 2 - β 2 0 - β 2 2) * h2,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e10 + e21 + e40 + e41 + z00 + (-α 0 0 - α 0 2 + α 1 0 + α 1 1 + α 1 2 - α 2 1 + β 0 0 + 2 * β 0 2 - β 1 0 - β 1 2 - β 2 0 - β 2 2) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e02 + (β 1 0) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e02 + e10 + e12 + e21 + e32 + e40 + e41 + e51 + z00 + (-2 * α 0 2 + α 1 2 - α 2 1 + 2 * β 0 2 + β 1 1 - β 1 2 - β 2 0 - β 2 2) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e40 + (α 1 2 - β 1 0 - β 1 2) * h2,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e20 + e40 + (α 1 2 - β 1 0 - β 1 2) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; ring,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e01⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e10,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e01 + e10 + e30 + (-α 2 0 - α 2 1 + β 2 1) * h2⟩
    · exact ⟨by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e10 + e40 + z00 + (α 1 0 + α 1 2 - α 2 0 - α 2 1 - β 1 0 - β 1 2) * h2,
        by simp only [rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val, Fin.reduceEq, ↓reduceIte]; linear_combination e01 + e02 + e12 + e20 + e21 + e30 + e32 + e41 + e50 + e51 + z00 + (-2 * α 0 2 + α 1 1 + 2 * α 1 2 - α 2 0 - 2 * α 2 1 - α 2 2 + 2 * β 0 2 + β 1 0 - β 1 2 - β 2 0 + β 2 1) * h2⟩
variable {A : Type*} [AddCommGroup A] [Module K A]

/-- The cross product of a point with a triple in a module. -/
def crsE (u : Fin 3 → K) (v : Fin 3 → A) : Fin 3 → A :=
  ![u 1 • v 2 - u 2 • v 1, u 2 • v 0 - u 0 • v 2, u 0 • v 1 - u 1 • v 0]

theorem crsE_pair (u : Fin 3 → K) (α β : Fin 3 → Fin 3 → K) (x y : A) (m : Fin 3) :
    crsE u (fun n => ∑ k, u k • (α n k • x + β n k • y)) m =
      crs u (fun n => ∑ k, u k * α n k) m • x + crs u (fun n => ∑ k, u k * β n k) m • y := by
  fin_cases m <;> simp only [crsE, crs, Fin.sum_univ_three, Fin.isValue, Fin.zero_eta, Fin.mk_one,
    Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
    Matrix.head_cons, Matrix.tail_cons] <;> module

theorem sum_pair (u ρ₀ ρ₁ : Fin 3 → K) {r : Fin 3 → A} {x y : A}
    (hρ : ∀ k, r k = ρ₀ k • x + ρ₁ k • y) :
    ∑ k, u k • r k = (∑ k, u k * ρ₀ k) • x + (∑ k, u k * ρ₁ k) • y := by
  simp only [hρ, Fin.sum_univ_three]
  module

theorem rho_eq (h2 : (2 : K) = 0) {r : Fin 3 → A} {i0 : Fin 7}
    (hz : ∑ k, bpt K i0 k • r k = 0) (k : Fin 3) :
    r k = rho0 K i0 k • r (ia i0) + rho1 K i0 k • r (ib i0) := by
  have h2v (v : A) : (2 : K) • v = 0 := by rw [h2, zero_smul]
  have ha := h2v (r 0)
  have hb := h2v (r 1)
  have hc := h2v (r 2)
  fin_cases i0 <;> fin_cases k <;>
    simp only [Fin.sum_univ_three, bpt, rho0, rho1, ia, ib, Fin.isValue, Fin.zero_eta, Fin.mk_one,
      Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val] at hz ⊢ <;>
    first
    | module
    | linear_combination (norm := module) hz
    | linear_combination (norm := module) hz - ha
    | linear_combination (norm := module) hz - hb
    | linear_combination (norm := module) hz - hc
    | linear_combination (norm := module) hz - ha - hb

theorem rho_zero (h2 : (2 : K) = 0) (i0 : Fin 7) :
    (∑ k, bpt K i0 k * rho0 K i0 k) = 0 ∧ (∑ k, bpt K i0 k * rho1 K i0 k) = 0 := by
  fin_cases i0 <;>
    simp only [Fin.sum_univ_three, bpt, rho0, rho1, Fin.isValue, Fin.zero_eta, Fin.mk_one,
      Fin.reduceFinMk, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.head_cons, Matrix.tail_cons, Matrix.cons_val] <;>
    refine ⟨?_, ?_⟩ <;> first | ring1 | linear_combination h2

/-- **Rank 13 on one plane** (Astra §3, fourth paragraph). Let `r` span a plane with a binary zero
at `i0`. A triple of linear maps `g` whose values at every binary point `P` are parallel to `P`
modulo `R(P)` is `x ↦ x f + μ R(x)`. -/
theorem plane (h2 : (2 : K) = 0) {r : Fin 3 → A} {i0 : Fin 7}
    (hz : ∑ k, bpt K i0 k • r k = 0)
    (hli : LinearIndependent K ![r (ia i0), r (ib i0)])
    {g : Fin 3 → Fin 3 → A} (hg : ∀ n k, g n k ∈ Submodule.span K {r (ia i0), r (ib i0)})
    (hc : ∀ i m, crsE (bpt K i) (fun n => ∑ k, bpt K i k • g n k) m ∈
      K ∙ (∑ k, bpt K i k • r k)) :
    ∃ f : A, ∃ μ : Fin 3 → K, ∀ n k, g n k = (if n = k then f else 0) + μ n • r k := by
  have hρ := rho_eq h2 hz
  choose α β hαβ using fun n k => Submodule.mem_span_pair.1 (hg n k)
  have hpair := LinearIndependent.pair_iff.1 hli
  have hcoef (i : Fin 7) (m : Fin 3) : ∃ t : K,
      crs (bpt K i) (fun n => ∑ k, bpt K i k * α n k) m = t * ∑ k, bpt K i k * rho0 K i0 k ∧
      crs (bpt K i) (fun n => ∑ k, bpt K i k * β n k) m = t * ∑ k, bpt K i k * rho1 K i0 k := by
    obtain ⟨t, ht⟩ := Submodule.mem_span_singleton.1 (hc i m)
    rw [sum_pair _ _ _ hρ] at ht
    have hg' : (fun n => ∑ k, bpt K i k • g n k) =
        fun n => ∑ k, bpt K i k • (α n k • r (ia i0) + β n k • r (ib i0)) := by
      simp only [hαβ]
    rw [hg', crsE_pair] at ht
    obtain ⟨h1, h2'⟩ := hpair (t * (∑ k, bpt K i k * rho0 K i0 k) -
      crs (bpt K i) (fun n => ∑ k, bpt K i k * α n k) m)
      (t * (∑ k, bpt K i k * rho1 K i0 k) - crs (bpt K i) (fun n => ∑ k, bpt K i k * β n k) m)
      (by rw [← sub_eq_zero] at ht; rw [← ht]; module)
    exact ⟨t, by linear_combination -h1, by linear_combination -h2'⟩
  have hA (i : Fin 7) (m : Fin 3) :
      crs (bpt K i) (fun n => ∑ k, bpt K i k * α n k) m * (∑ k, bpt K i k * rho1 K i0 k) =
        crs (bpt K i) (fun n => ∑ k, bpt K i k * β n k) m * (∑ k, bpt K i k * rho0 K i0 k) := by
    obtain ⟨t, h1, h2'⟩ := hcoef i m
    rw [h1, h2']
    ring
  have hB (m : Fin 3) : crs (bpt K i0) (fun n => ∑ k, bpt K i0 k * α n k) m = 0 ∧
      crs (bpt K i0) (fun n => ∑ k, bpt K i0 k * β n k) m = 0 := by
    obtain ⟨t, h1, h2'⟩ := hcoef i0 m
    obtain ⟨z0, z1⟩ := rho_zero h2 i0
    rw [z0] at h1
    rw [z1] at h2'
    exact ⟨by rw [h1, mul_zero], by rw [h2', mul_zero]⟩
  obtain ⟨f₀, f₁, μ, hf⟩ := coord h2 i0 α β hA hB
  refine ⟨f₀ • r (ia i0) + f₁ • r (ib i0), μ, fun n k => ?_⟩
  rw [← hαβ n k, (hf n k).1, (hf n k).2, hρ k]
  split_ifs <;> module


/-- Parallel modulo `W` gives a cross product in `W`. -/
theorem crsE_mem {W : Submodule K A} {u : Fin 3 → K} {v : Fin 3 → A} {f : A}
    (hv : ∀ n, v n - u n • f ∈ W) (m : Fin 3) : crsE u v m ∈ W := by
  have e0 : crsE u v 0 = u 1 • (v 2 - u 2 • f) - u 2 • (v 1 - u 1 • f) := by
    simp only [crsE, Matrix.cons_val_zero]; module
  have e1 : crsE u v 1 = u 2 • (v 0 - u 0 • f) - u 0 • (v 2 - u 2 • f) := by
    simp only [crsE, Matrix.cons_val_one, Matrix.cons_val_zero]; module
  have e2 : crsE u v 2 = u 0 • (v 1 - u 1 • f) - u 1 • (v 0 - u 0 • f) := by
    simp only [crsE, Matrix.cons_val_two, Matrix.tail_cons, Matrix.head_cons]; module
  fin_cases m
  · show crsE u v 0 ∈ W
    rw [e0]; exact W.sub_mem (W.smul_mem _ (hv 2)) (W.smul_mem _ (hv 1))
  · show crsE u v 1 ∈ W
    rw [e1]; exact W.sub_mem (W.smul_mem _ (hv 0)) (W.smul_mem _ (hv 2))
  · show crsE u v 2 ∈ W
    rw [e2]; exact W.sub_mem (W.smul_mem _ (hv 1)) (W.smul_mem _ (hv 0))

/-- Two vectors, the second off the line of the first, are independent. -/
theorem li_pair {x y : A} (hx : x ≠ 0) (hy : y ∉ K ∙ x) : LinearIndependent K ![x, y] := by
  refine LinearIndependent.pair_iff.2 fun s t hst => ?_
  by_cases ht : t = 0
  · rw [ht, zero_smul, add_zero] at hst
    exact ⟨(smul_eq_zero.1 hst).resolve_right hx, ht⟩
  · refine absurd (Submodule.mem_span_singleton.2 ⟨-(t⁻¹ * s), ?_⟩) hy
    have e : t • y = -(s • x) := eq_neg_of_add_eq_zero_right hst
    calc (-(t⁻¹ * s)) • x = t⁻¹ • -(s • x) := by rw [neg_smul, mul_smul, smul_neg]
      _ = y := by rw [← e, smul_smul, inv_mul_cancel₀ ht, one_smul]

/-- Splitting along a direct sum. -/
theorem split_eq {E₁ E₂ : Submodule K A} (hinf : E₁ ⊓ E₂ = ⊥) {x₁ x₂ y₁ y₂ : A} (hx₁ : x₁ ∈ E₁)
    (hx₂ : x₂ ∈ E₂) (hy₁ : y₁ ∈ E₁) (hy₂ : y₂ ∈ E₂) (h : x₁ + x₂ = y₁ + y₂) : x₁ = y₁ := by
  have hm : x₁ - y₁ ∈ E₁ ⊓ E₂ := by
    refine ⟨E₁.sub_mem hx₁ hy₁, ?_⟩
    have e : x₁ - y₁ = y₂ - x₂ := by rw [sub_eq_sub_iff_add_eq_add, add_comm y₂, h, add_comm]
    rw [e]; exact E₂.sub_mem hy₂ hx₂
  rw [hinf, Submodule.mem_bot, sub_eq_zero] at hm
  exact hm

end Plane

/-- Seven natural numbers with sum `12`: one of them is zero, or two of them are at most one. -/
theorem deficit (f : Fin 7 → ℕ) (hs : ∑ i, f i = 12) :
    (∃ i, f i = 0) ∨ ∃ i j, i ≠ j ∧ f i ≤ 1 ∧ f j ≤ 1 := by
  by_cases hz : ∃ i, f i = 0
  · exact Or.inl hz
  right
  push Not at hz
  obtain ⟨i, hi⟩ : ∃ i, f i ≤ 1 := by
    by_contra hn
    push Not at hn
    rw [Fin.sum_univ_seven] at hs
    have := hn 0; have := hn 1; have := hn 2; have := hn 3; have := hn 4; have := hn 5
    have := hn 6
    omega
  by_contra hn
  push Not at hn
  have hge : (Finset.univ.erase i).card • 2 ≤ ∑ j ∈ Finset.univ.erase i, f j :=
    Finset.card_nsmul_le_sum _ _ _ fun j hj => hn i j (Finset.ne_of_mem_erase hj).symm hi
  rw [Finset.card_erase_of_mem (Finset.mem_univ _), Finset.card_univ, Fintype.card_fin,
    smul_eq_mul] at hge
  have := Finset.add_sum_erase Finset.univ f (Finset.mem_univ i)
  have := hz i
  omega

/-- A binary coordinate equal to one at each of the seven binary points. -/
def dd : Fin 7 → Fin 3 := ![0, 1, 2, 0, 0, 1, 0]

theorem bpt_dd {K : Type*} [Field K] (i : Fin 7) : bpt K i (dd i) = 1 := by
  fin_cases i <;> rfl

/-! ## The case `(10, 18, 2)`: `CrossY` -/

section E11Cross

variable {k : Type u} [Field k] {alg : BilinearAlgorithm k 3 2 11 54}
  {M : BilinearAlgorithm (RatFunc k) 3 2 11 54}
  {c : Fin 54 → Fin 3 → Fin 2 → k} {S : Matrix (Fin 3) (Fin 3) k}
  {T : Matrix (Fin 2) (Fin 2) k} {ν : Fin 54 → k}

local notation "F" => RatFunc k
local notation "ι" => algebraMap k (RatFunc k)
local notation "ã" => E11Rahmen.aT c S T
local notation "Hᴱ" => Hsp (aVec M) (Jspace M)
local notation "HP₁ᴱ" => mulP1 (aVec M) (Hsp (aVec M) (Jspace M))
local notation "HP₂ᴱ" => mulP1 (aVec M) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M)))

/-- **The local kernels in frame coordinates:** `H ∩ ker(·)_{Y_P} = (Tsp ã)(u)` at the frame
point `P` of the binary point `u`. -/
theorem ker_eq_lamT (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 10) (hL : finrank F HP₂ᴱ = 18) (hu : Slope.Brent.uDim M = 2)
    (i : Fin 7) :
    Hᴱ ⊓ LinearMap.ker (onSet (Yc (aVec M) (Yset M) (framePt S (fano i)))) =
      (Tsp ã Hᴱ).map (evalPt (bpt F i)) := by
  obtain ⟨hsi, -, hl⟩ := (exhaust h2 hF hm hs hP hk hL hu).1 i
  rw [ker_eq_lam h2 hF hm hs hP hk hL hu i]
  refine (Submodule.eq_of_le_of_finrank_eq (map_frame_le hF hm Hᴱ i hsi) ?_).symm
  unfold lam lamT at hl
  exact hl.symm

/-- **Two relations with binary zeros** (Astra §3, third paragraph, first sentence): from
`Σ_P λ̃_P = 12` and at most one projective zero per relation. -/
theorem two_relations (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 10) (hL : finrank F HP₂ᴱ = 18) (hu : Slope.Brent.uDim M = 2) :
    ∃ w₁ ∈ Tsp ã Hᴱ, ∃ w₂ ∈ Tsp ã Hᴱ, ∃ i₁ i₂ : Fin 7,
      evalPt (bpt F i₁) w₁ = 0 ∧ evalPt (bpt F i₂) w₂ = 0 ∧ LinearIndependent F ![w₁, w₂] := by
  obtain ⟨-, -, hl⟩ := exhaust h2 hF hm hs hP hk hL hu
  have h2T := finrank_Tsp_aT hF hm hs hP hk
  have hI := indep_frame hF hm hs
  -- the kernel of the evaluation at `i` inside `Tsp ã`
  have hker (i : Fin 7) : finrank F ((Tsp ã Hᴱ).map (evalPt (bpt F i))) +
      finrank F ↥(Tsp ã Hᴱ ⊓ LinearMap.ker (evalPt (bpt F i))) = 2 := by
    rw [← h2T]; exact MovingFrame.finrank_map_add_inf_ker _ _
  have hne (i : Fin 7) (hi : lamT ã Hᴱ i ≤ 1) :
      ∃ w ∈ Tsp ã Hᴱ ⊓ LinearMap.ker (evalPt (bpt F i)), w ≠ 0 := by
    refine Submodule.exists_mem_ne_zero_of_ne_bot fun hb => ?_
    have := hker i
    rw [hb, finrank_bot] at this
    unfold lamT at hi
    omega
  rcases deficit _ hl with ⟨i, hi⟩ | ⟨i, j, hij, hi, hj⟩
  · obtain ⟨w₁, hw₁, hw₁0⟩ := hne i (by omega)
    have h2K : finrank F ↥(Tsp ã Hᴱ ⊓ LinearMap.ker (evalPt (bpt F i))) = 2 := by
      have := hker i
      unfold lamT at hi
      omega
    obtain ⟨w₂, hw₂, hw₂n⟩ := IsConcreteLE.not_le_iff_exists.1 fun hle : Tsp ã Hᴱ ⊓
        LinearMap.ker (evalPt (bpt F i)) ≤ F ∙ w₁ => by
      have := Submodule.finrank_mono hle
      rw [finrank_span_singleton hw₁0] at this
      omega
    exact ⟨w₁, hw₁.1, w₂, hw₂.1, i, i, hw₁.2, hw₂.2, li_pair hw₁0 hw₂n⟩
  · obtain ⟨w₁, hw₁, hw₁0⟩ := hne i hi
    obtain ⟨w₂, hw₂, hw₂0⟩ := hne j hj
    refine ⟨w₁, hw₁.1, w₂, hw₂.1, i, j, hw₁.2, hw₂.2, li_pair hw₁0 fun hmem => hw₂0 ?_⟩
    obtain ⟨s, rfl⟩ := Submodule.mem_span_singleton.1 hmem
    refine eq_zero_of_two_zeros hI hw₂.1 hij ?_ hw₂.2
    rw [map_smul, (show evalPt (bpt F i) w₁ = 0 from hw₁.2), smul_zero]

/-- **The two image planes are complementary in `H`** (Astra §3, end of the third paragraph). -/
theorem planes (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 10) (hL : finrank F HP₂ᴱ = 18) (hu : Slope.Brent.uDim M = 2)
    {w₁ w₂ : Fin 3 → Fin 54 → F} (hw₁ : w₁ ∈ Tsp ã Hᴱ) (hw₂ : w₂ ∈ Tsp ã Hᴱ) {i₁ i₂ : Fin 7}
    (hz₁ : evalPt (bpt F i₁) w₁ = 0) (hz₂ : evalPt (bpt F i₂) w₂ = 0)
    (hli : LinearIndependent F ![w₁, w₂]) :
    Hᴱ ≤ Submodule.span F {w₁ (ia i₁), w₁ (ib i₁)} ⊔ Submodule.span F {w₂ (ia i₂), w₂ (ib i₂)} ∧
      Submodule.span F {w₁ (ia i₁), w₁ (ib i₁)} ⊓ Submodule.span F {w₂ (ia i₂), w₂ (ib i₂)} = ⊥ ∧
      LinearIndependent F ![w₁ (ia i₁), w₁ (ib i₁)] ∧
      LinearIndependent F ![w₂ (ia i₂), w₂ (ib i₂)] ∧
      ∀ w ∈ Tsp ã Hᴱ, ∃ s₁ s₂ : F, w = s₁ • w₁ + s₂ • w₂ := by
  obtain ⟨-, -, -, -, -, -, -, -, -, dH, -, -, -⟩ := E11Bridge.e11_data hm hs hP
  have h2F := E11Rahmen.two_eq_zero_F h2
  have h2T := finrank_Tsp_aT hF hm hs hP hk
  set E₁ := Submodule.span F {w₁ (ia i₁), w₁ (ib i₁)} with hE₁
  set E₂ := Submodule.span F {w₂ (ia i₂), w₂ (ib i₂)} with hE₂
  have hmemE {w : Fin 3 → Fin 54 → F} {i₀ : Fin 7} (hz : evalPt (bpt F i₀) w = 0) (n : Fin 3) :
      w n ∈ Submodule.span F {w (ia i₀), w (ib i₀)} := by
    rw [rho_eq h2F (r := w) (i0 := i₀) (by rw [← evalPt_apply]; exact hz) n]
    exact Submodule.add_mem _ (Submodule.smul_mem _ _ (Submodule.subset_span (by simp)))
      (Submodule.smul_mem _ _ (Submodule.subset_span (by simp)))
  have hev {w : Fin 3 → Fin 54 → F} {E : Submodule F (Fin 54 → F)} (hw : ∀ n, w n ∈ E)
      (p : Fin 3 → F) : evalPt p w ∈ E := by
    rw [evalPt_apply]
    exact Submodule.sum_mem _ fun n _ => Submodule.smul_mem _ _ (hw n)
  -- the relations are spanned by `w₁, w₂`
  have hT : ∀ w ∈ Tsp ã Hᴱ, ∃ s₁ s₂ : F, w = s₁ • w₁ + s₂ • w₂ := by
    have hle : Submodule.span F (Set.range ![w₁, w₂]) ≤ Tsp ã Hᴱ := by
      rw [Submodule.span_le, Matrix.range_cons_cons_empty]
      rintro _ (rfl | rfl)
      exacts [hw₁, hw₂]
    have hr := linearIndependent_iff_card_eq_finrank_span.1 hli
    rw [Fintype.card_fin] at hr
    have heq := Submodule.eq_of_le_of_finrank_eq hle (by rw [h2T]; exact hr.symm)
    intro w hw
    rw [← heq, Matrix.range_cons_cons_empty] at hw
    obtain ⟨s₁, s₂, e⟩ := Submodule.mem_span_pair.1 hw
    exact ⟨s₁, s₂, e.symm⟩
  -- `H ≤ E₁ ⊔ E₂`
  have hsup : Hᴱ ≤ E₁ ⊔ E₂ := by
    rw [← sup_ker_eq h2 hF hm hs hP hk hL hu]
    refine iSup_le fun i => ?_
    rw [ker_eq_lamT h2 hF hm hs hP hk hL hu i]
    rintro _ ⟨w, hw, rfl⟩
    obtain ⟨s₁, s₂, rfl⟩ := hT w hw
    rw [map_add, map_smul, map_smul]
    exact Submodule.add_mem _
      (Submodule.mem_sup_left (Submodule.smul_mem _ _ (hev (hmemE hz₁) _)))
      (Submodule.mem_sup_right (Submodule.smul_mem _ _ (hev (hmemE hz₂) _)))
  -- dimensions
  have hd (x y : Fin 54 → F) : finrank F (Submodule.span F {x, y}) ≤ 2 := by
    have := finrank_range_le_card (R := F) ![x, y]
    rwa [Matrix.range_cons_cons_empty, Fintype.card_fin] at this
  have h4 : 4 ≤ finrank F ↥(E₁ ⊔ E₂) := by rw [← dH]; exact Submodule.finrank_mono hsup
  have hs4 := Submodule.finrank_sup_add_finrank_inf_eq E₁ E₂
  have hd₁ : finrank F E₁ ≤ 2 := hd _ _
  have hd₂ : finrank F E₂ ≤ 2 := hd _ _
  have hli' (x y : Fin 54 → F) (h : finrank F (Submodule.span F {x, y}) = 2) :
      LinearIndependent F ![x, y] := by
    refine linearIndependent_iff_card_eq_finrank_span.2 ?_
    rw [Fintype.card_fin, Matrix.range_cons_cons_empty]
    exact h.symm
  have hE₁2 : finrank F E₁ = 2 := by omega
  have hE₂2 : finrank F E₂ = 2 := by omega
  refine ⟨hsup, ?_, hli' _ _ hE₁2, hli' _ _ hE₂2, hT⟩
  exact Submodule.finrank_eq_zero.1 (by omega)

/-- On the positions of a frame point, `ã` is a multiple of the binary point. -/
theorem aT_on_Yc (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M) {i : Fin 7}
    {t : Fin 54} (ht : t ∈ Yc (aVec M) (Yset M) (framePt S (fano i))) (n : Fin 3) :
    ã n t = (ι (sTu S i))⁻¹ * bpt F i n := by
  have hval := E11Sieben.val_eq_of_mem_Yc t ht
  have e1 := E11Rahmen.inv_formula_SF hF.2.1 (x := fun a => ã a t) (y := fun l => aVec M l t)
    (fun l => by simp only [E11Rahmen.SF_apply]; exact E11Rahmen.aVec_eq hF hm l t) n
  have e2 := E11Rahmen.inv_formula_SF hF.2.1 (x := fun a => (ι (sTu S i))⁻¹ * bpt F i a)
    (y := fun l => aVec M l t) (fun l => by
      rw [hval l]
      simp only [framePt, sTu, E11Rahmen.SF_apply, bpt_eq, map_sum, map_mul, map_natCast]
      rw [div_eq_mul_inv, Finset.sum_mul]
      exact Finset.sum_congr rfl fun a _ => by ring) n
  exact e1.trans e2.symm

/-- **`CrossY` in the case `(10, 18, 2)`** (Astra §3, fourth paragraph): a triple `j ∈ (HP₁)³`
with `(a × j)_Y = 0` has `a × j = 0`. In frame coordinates `j = Sᵀ j''` with
`j''ₙ = Σₖ ãₖ hₙₖ`, `hₙₖ ∈ H`. At the positions of each binary point `u` the values of
`Σₖ uₖ hₙₖ` are parallel to `u` modulo the relation values `(Tsp ã)(u)`. Split along the two
planes and apply the rank-13 lemma `plane` on each: `hₙₖ = δₙₖ f + μ₁ₙ w₁ₖ + μ₂ₙ w₂ₖ`, so
`j'' = ã f` and `j = a f`. -/
theorem crossY_frame (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 10) (hL : finrank F HP₂ᴱ = 18) (hu : Slope.Brent.uDim M = 2) :
    E11KZehn.CrossY M := by
  classical
  intro j hj hjY
  obtain ⟨h0, -, -, -, -, -, -, -, -, -, -, -, -⟩ := E11Bridge.e11_data hm hs hP
  obtain ⟨hex, -, -⟩ := exhaust h2 hF hm hs hP hk hL hu
  have h2F := E11Rahmen.two_eq_zero_F h2
  obtain ⟨w₁, hw₁, w₂, hw₂, i₁, i₂, hz₁, hz₂, hli⟩ := two_relations h2 hF hm hs hP hk hL hu
  obtain ⟨hsup, hinf, hli₁, hli₂, hT⟩ := planes h2 hF hm hs hP hk hL hu hw₁ hw₂ hz₁ hz₂ hli
  set E₁ := Submodule.span F {w₁ (ia i₁), w₁ (ib i₁)} with hE₁
  set E₂ := Submodule.span F {w₂ (ia i₂), w₂ (ib i₂)} with hE₂
  have hz₁' : ∑ k, bpt F i₁ k • w₁ k = 0 := by rw [← evalPt_apply]; exact hz₁
  have hz₂' : ∑ k, bpt F i₂ k • w₂ k = 0 := by rw [← evalPt_apply]; exact hz₂
  have hwE₁ (n : Fin 3) : w₁ n ∈ E₁ := by
    rw [rho_eq h2F hz₁' n]
    exact Submodule.add_mem _ (Submodule.smul_mem _ _ (Submodule.subset_span (by simp)))
      (Submodule.smul_mem _ _ (Submodule.subset_span (by simp)))
  have hwE₂ (n : Fin 3) : w₂ n ∈ E₂ := by
    rw [rho_eq h2F hz₂' n]
    exact Submodule.add_mem _ (Submodule.smul_mem _ _ (Submodule.subset_span (by simp)))
      (Submodule.smul_mem _ _ (Submodule.subset_span (by simp)))
  -- the triple in frame coordinates
  set B := (E11Rahmen.SF S)ᵀ⁻¹ with hB
  let j'' : Fin 3 → Fin 54 → F := fun n => ∑ l, B n l • j l
  have hj'' (n : Fin 3) : j'' n ∈ (piU 3 Hᴱ).map (MovingFrame.lin F ã) := by
    rw [MovingFrame.map_lin, mulP1_aT_eq hF hm]
    exact Submodule.sum_mem _ fun l _ => Submodule.smul_mem _ _ (mem_piU.1 hj l)
  choose h hh hjh using hj''
  have hhH (n k : Fin 3) : h n k ∈ Hᴱ := mem_piU.1 (hh n) k
  choose g₁ hg₁ g₂ hg₂ hg using fun n k => Submodule.mem_sup.1 (hsup (hhH n k))
  -- the local condition at the positions of each binary point
  have hloc (i : Fin 7) (n : Fin 3) : (∑ k, bpt F i k • h n k) -
      bpt F i n • (∑ k, bpt F i k • h (dd i) k) ∈ (Tsp ã Hᴱ).map (evalPt (bpt F i)) := by
    rw [← ker_eq_lamT h2 hF hm hs hP hk hL hu i]
    refine ⟨Submodule.sub_mem _ (Submodule.sum_mem _ fun k _ => Submodule.smul_mem _ _ (hhH n k))
      (Submodule.smul_mem _ _ (Submodule.sum_mem _ fun k _ => Submodule.smul_mem _ _
        (hhH _ k))), ?_⟩
    change onSet _ _ = 0
    funext t
    simp only [onSet_apply, Pi.zero_apply]
    split_ifs with ht
    swap
    · rfl
    have htY : t ∈ Yset M := (E11Sieben.mem_Yc.1 ht).1
    have hsF : (ι (sTu S i)) ≠ 0 := (map_ne_zero _).2 (hex i).1
    have ha0 : aVec M 0 t = 1 := by rw [h0]; rfl
    have hpar (l : Fin 3) : j l t = aVec M l t * j 0 t := by
      have e1 := congrFun (hjY 1) t
      have e2 := congrFun (hjY 2) t
      simp only [onSet_apply, htY, ite_true, MovingFrame.cross_apply, Pi.zero_apply,
        Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons,
        Matrix.tail_cons, Pi.sub_apply, Pi.mul_apply] at e1 e2
      have p1 : j 1 t = aVec M 1 t * j 0 t := by linear_combination e2 - j 1 t * ha0
      have p2 : j 2 t = aVec M 2 t * j 0 t := by linear_combination -e1 - j 2 t * ha0
      fin_cases l
      · simp [ha0]
      · exact p1
      · exact p2
    have hj''t (n : Fin 3) : j'' n t = ã n t * j 0 t := by
      have einv := E11Rahmen.inv_formula_SF hF.2.1 (x := fun a => ã a t)
        (y := fun l => aVec M l t)
        (fun l => by simp only [E11Rahmen.SF_apply]; exact E11Rahmen.aVec_eq hF hm l t) n
      show (∑ l, B n l • j l) t = _
      rw [Finset.sum_apply]
      simp only [Pi.smul_apply, smul_eq_mul]
      rw [einv, Finset.sum_mul]
      exact Finset.sum_congr rfl fun l _ => by rw [hpar l]; ring
    have hj''h (n : Fin 3) : j'' n t = (ι (sTu S i))⁻¹ * ∑ k, bpt F i k * h n k t := by
      rw [← hjh n, MovingFrame.lin_apply, Finset.sum_apply, Finset.mul_sum]
      exact Finset.sum_congr rfl fun k _ => by rw [Pi.mul_apply, aT_on_Yc hF hm ht k]; ring
    have hG (n : Fin 3) : ∑ k, bpt F i k * h n k t = bpt F i n * j 0 t := by
      have := (hj''h n).symm.trans (hj''t n)
      rw [aT_on_Yc hF hm ht n, mul_assoc] at this
      exact mul_left_cancel₀ (inv_ne_zero hsF) this
    simp only [Pi.sub_apply, Finset.sum_apply, Pi.smul_apply, smul_eq_mul]
    rw [hG n, hG (dd i), bpt_dd]
    ring
  -- the condition on each plane
  have hsplit (i : Fin 7) (n : Fin 3) :
      ((∑ k, bpt F i k • g₁ n k) - bpt F i n • ∑ k, bpt F i k • g₁ (dd i) k ∈
        F ∙ (∑ k, bpt F i k • w₁ k)) ∧
      ((∑ k, bpt F i k • g₂ n k) - bpt F i n • ∑ k, bpt F i k • g₂ (dd i) k ∈
        F ∙ (∑ k, bpt F i k • w₂ k)) := by
    obtain ⟨w, hw, hwe⟩ := hloc i n
    obtain ⟨s₁, s₂, rfl⟩ := hT w hw
    have hx₁ : (∑ k, bpt F i k • g₁ n k) - bpt F i n • ∑ k, bpt F i k • g₁ (dd i) k ∈ E₁ :=
      Submodule.sub_mem _ (Submodule.sum_mem _ fun k _ => Submodule.smul_mem _ _ (hg₁ n k))
        (Submodule.smul_mem _ _ (Submodule.sum_mem _ fun k _ =>
          Submodule.smul_mem _ _ (hg₁ _ k)))
    have hx₂ : (∑ k, bpt F i k • g₂ n k) - bpt F i n • ∑ k, bpt F i k • g₂ (dd i) k ∈ E₂ :=
      Submodule.sub_mem _ (Submodule.sum_mem _ fun k _ => Submodule.smul_mem _ _ (hg₂ n k))
        (Submodule.smul_mem _ _ (Submodule.sum_mem _ fun k _ =>
          Submodule.smul_mem _ _ (hg₂ _ k)))
    have hy₁ : s₁ • ∑ k, bpt F i k • w₁ k ∈ E₁ :=
      Submodule.smul_mem _ _ (Submodule.sum_mem _ fun k _ => Submodule.smul_mem _ _ (hwE₁ k))
    have hy₂ : s₂ • ∑ k, bpt F i k • w₂ k ∈ E₂ :=
      Submodule.smul_mem _ _ (Submodule.sum_mem _ fun k _ => Submodule.smul_mem _ _ (hwE₂ k))
    have heq : ((∑ k, bpt F i k • g₁ n k) - bpt F i n • ∑ k, bpt F i k • g₁ (dd i) k) +
        ((∑ k, bpt F i k • g₂ n k) - bpt F i n • ∑ k, bpt F i k • g₂ (dd i) k) =
        s₁ • (∑ k, bpt F i k • w₁ k) + s₂ • ∑ k, bpt F i k • w₂ k := by
      have hw' : evalPt (bpt F i) (s₁ • w₁ + s₂ • w₂) =
          s₁ • (∑ k, bpt F i k • w₁ k) + s₂ • ∑ k, bpt F i k • w₂ k := by
        rw [map_add, map_smul, map_smul, evalPt_apply, evalPt_apply]
      rw [← hw', hwe]
      simp only [← hg, smul_add, Finset.sum_add_distrib]
      abel
    refine ⟨?_, ?_⟩
    · rw [split_eq hinf hx₁ hx₂ hy₁ hy₂ heq]
      exact Submodule.smul_mem _ _ (Submodule.mem_span_singleton_self _)
    · rw [split_eq (inf_comm E₁ E₂ ▸ hinf) hx₂ hx₁ hy₂ hy₁ (by rw [add_comm, heq, add_comm])]
      exact Submodule.smul_mem _ _ (Submodule.mem_span_singleton_self _)
  obtain ⟨f₁, μ₁, hf₁⟩ := plane h2F hz₁' hli₁ hg₁ fun i m =>
    crsE_mem (fun n => (hsplit i n).1) m
  obtain ⟨f₂, μ₂, hf₂⟩ := plane h2F hz₂' hli₂ hg₂ fun i m =>
    crsE_mem (fun n => (hsplit i n).2) m
  -- `j'' = ã f`
  have hlin {w : Fin 3 → Fin 54 → F} (hw : w ∈ Tsp ã Hᴱ) : ∑ k, ã k * w k = 0 := by
    rw [Fin.sum_univ_three]; exact (MovingFrame.mem_Tsp.1 hw).2
  have hj''f (n : Fin 3) : j'' n = ã n * (f₁ + f₂) := by
    rw [← hjh n, MovingFrame.lin_apply]
    have e (k : Fin 3) : h n k = (if n = k then f₁ + f₂ else 0) + μ₁ n • w₁ k + μ₂ n • w₂ k := by
      rw [← hg, hf₁, hf₂]
      split_ifs <;> abel
    simp only [e, mul_add, Finset.sum_add_distrib, mul_smul_comm, ← Finset.smul_sum, hlin hw₁,
      hlin hw₂, smul_zero, add_zero, mul_ite, mul_zero, Finset.sum_ite_eq, Finset.mem_univ,
      ite_true]
  -- back to `j`
  have hu' : IsUnit (E11Rahmen.SF S)ᵀ.det := by
    rw [Matrix.det_transpose]; exact E11Rahmen.isUnit_det_SF hF.2.1
  have hSB : (E11Rahmen.SF S)ᵀ * B = 1 := Matrix.mul_nonsing_inv _ hu'
  have hja (l : Fin 3) : j l = aVec M l * (f₁ + f₂) := by
    have e (l' : Fin 3) : ∑ n, E11Rahmen.SF S n l * B n l' = if l = l' then 1 else 0 := by
      have := congrFun (congrFun hSB l) l'
      rw [Matrix.mul_apply] at this
      simpa [Matrix.transpose_apply, Matrix.one_apply] using this
    have hback : j l = ∑ n, E11Rahmen.SF S n l • j'' n := by
      simp only [j'', Finset.smul_sum, smul_smul]
      rw [Finset.sum_comm]
      simp only [← Finset.sum_smul, e, ite_smul, one_smul, zero_smul, Finset.sum_ite_eq,
        Finset.mem_univ, ite_true]
    rw [hback]
    funext t
    simp only [hj''f, Finset.sum_apply, Pi.smul_apply, Pi.mul_apply, smul_eq_mul,
      E11Rahmen.aVec_eq hF hm l t, Finset.sum_mul, E11Rahmen.SF_apply]
    exact Finset.sum_congr rfl fun n _ => by ring
  funext m
  fin_cases m <;> simp [MovingFrame.cross_apply, hja] <;> ring

/-- **Only `(11, 21)` remains** for `BinaryFrame` in characteristic two: `CrossY` holds in the
case `(10, 18, 2)` (`crossY_frame`), and `E11Rahmen.e11_k11_of_crossY_frame` does the rest. -/
theorem e11_k11_frame (h2 : (2 : k) = 0) (hb : Slope.Binary.BinaryFrame alg)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) :
    finrank F HP₁ᴱ = 11 ∧ finrank F HP₂ᴱ = 21 :=
  E11Rahmen.e11_k11_of_crossY_frame h2 hb hm hs hP fun hk hL hu => by
    obtain ⟨c, S, T, ν, hF⟩ := hb
    exact crossY_frame h2 hF hm hs hP hk hL hu

end E11Cross

/-- **Only `(11, 21)` remains for the data of `NoProfile11 (ZMod 2) profileE11`.** -/
theorem e11_k11_noProfile {alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 11 54}
    {M : BilinearAlgorithm (RatFunc (RatFunc (ZMod 2))) 3 2 11 54}
    (hb : Slope.Binary.BinaryFrame alg) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) :
    finrank (RatFunc (RatFunc (ZMod 2))) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M))) = 11 ∧
      finrank (RatFunc (RatFunc (ZMod 2)))
        (mulP1 (aVec M) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M)))) = 21 :=
  e11_k11_frame E11Rahmen.two_eq_zero_ratFunc_zmod_two hb hm hs hP

end YangBounds.E11Quadrik
