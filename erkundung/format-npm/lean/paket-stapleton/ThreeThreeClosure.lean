module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.ThreeThreeHalf
public import Mathlib.Algebra.MvPolynomial.PDeriv

@[expose] public section

/-!
# ⟨3,3,m⟩ plus one, stage 1: the higher closure (AS) in every degree and characteristic

Exploration package `erkundung/format-npm/lean/paket-stapleton/`, outside the project stages,
not checked, no status. Prose source: `erkundung/fable-333-plus-eins.md` (Fable), §4.3.

Fable works with homogeneous forms `Π` in three variables evaluated at `a(x₀), a(x₁), a(x₂)`.
Here the forms are dehomogenised at `x₀ = e₀`: a relation is a polynomial `Π` in two variables
of total degree `≤ k + 1` with `Π(q₁, q₂) ⊙ v = 0`, `v ∈ C_k`. The steps are Fable's:

* `relation_zero` (abstract part): if every relation of degree `≤ N` has relations as its two
  formal partial derivatives (the analytic step), then every relation of degree `≤ N` is zero.
  Strong induction on the degree; in characteristic `p > 0` a relation all of whose partial
  derivatives vanish has only exponents divisible by `p`, and Fable's descent over `F^p` is
  done with maximal minors: if the columns `v_t q_t^{ν/p}` were independent, a nonzero maximal
  minor would stay nonzero under Frobenius, so the relation would be zero.
* `deriv_eval` (chain rule): a derivation `D` of the field applied to `Π(q₁, q₂)` gives
  `(DΠ)(q₁, q₂) + ∑_c (∂_c Π)(q₁, q₂) · D q_c`, where `DΠ` applies `D` to the coefficients.
* `gen_step` (analytic step at the generic point): the derivations `∂_{p_i}` of the generic
  field (Fable §1, `∂_i a(e_c) = aⁱ(e_c)`) turn a relation into
  `Σ_c (aⁱ(e_c)⊙b(ε_c) − aⁱ(e₀)⊙b(ε'_c)) ∈ Asp·J` with `(∂_c Π)(q)⊙v = u⊙b(ε_c)`,
  `(q_c ∂_c Π)(q)⊙v = u⊙b(ε'_c)`; `W` kills `Asp·J`, and (E2) with the two rows `w_i` forces
  `ε_c = 0`, i.e. `(∂_c Π)(q₁, q₂) ⊙ v = 0`.
* `higherClosure_gen`: (AS) of `ThreeThreeHalf` holds at the generic point, in every degree and
  every characteristic; `gen_half_g_le_two'` is the half `g ≤ 2` without that hypothesis, and
  `gen_e_one_g_mem` the intermediate stage of Fable §9: `e = 1` and `g ∈ {3, 4}` for `m ≥ 6`.

No `sorry`, no own axiom, no `native_decide`.
-/

namespace YangBounds
namespace ThreeThree

open Module MvPolynomial
open scoped Matrix

universe u

/-! ## The abstract part: relations and their descent -/

section Relations

variable {F : Type u} [Field F] {r : ℕ} (q : Fin 2 → Fin r → F)

/-- `Π(q₁, q₂)` coordinatewise. -/
noncomputable def ev (P : MvPolynomial (Fin 2) F) : Fin r → F := fun t => eval (fun c => q c t) P

theorem ev_apply (P : MvPolynomial (Fin 2) F) (t : Fin r) :
    ev q P t = ∑ d ∈ P.support, P.coeff d * ∏ i, q i t ^ d i := by
  rw [ev, eval_eq']

/-- Formal partial derivatives lower the total degree. -/
theorem totalDegree_pderiv_le (P : MvPolynomial (Fin 2) F) (c : Fin 2) :
    (pderiv c P).totalDegree + 1 ≤ max P.totalDegree 1 := by
  classical
  by_cases h0 : pderiv c P = 0
  · rw [h0, totalDegree_zero]; omega
  have : (pderiv c P).totalDegree + 1 ≤ P.totalDegree := by
    rw [totalDegree]
    obtain ⟨m, hm, hmax⟩ := Finset.exists_max_image (pderiv c P).support
      (fun s => s.sum fun _ e => e) (support_nonempty.2 h0)
    have hsup : ((pderiv c P).support.sup fun s => s.sum fun _ e => e) =
        m.sum fun _ e => e :=
      le_antisymm (Finset.sup_le hmax) (Finset.le_sup (f := fun s => s.sum fun _ e => e) hm)
    rw [hsup]
    have hcoeff : P.coeff (m + Finsupp.single c 1) ≠ 0 := by
      intro h
      rw [mem_support_iff, coeff_pderiv, h, zero_mul] at hm
      exact hm rfl
    have := le_totalDegree (mem_support_iff.2 hcoeff)
    rw [Finsupp.sum_add_index' (fun _ => rfl) (fun _ _ _ => rfl), Finsupp.sum_single_index rfl]
      at this
    exact this
  omega

/-- If both partial derivatives vanish, every exponent is zero in `F`. -/
theorem cast_exp_eq_zero {P : MvPolynomial (Fin 2) F} (hP : ∀ c, pderiv c P = 0)
    {ν : Fin 2 →₀ ℕ} (hν : ν ∈ P.support) (c : Fin 2) : ((ν c : ℕ) : F) = 0 := by
  classical
  rcases Nat.eq_zero_or_pos (ν c) with h | h
  · rw [h, Nat.cast_zero]
  have hm : ν - Finsupp.single c 1 + Finsupp.single c 1 = ν := by
    ext i
    by_cases hi : i = c
    · subst hi; simp; omega
    · rw [Finsupp.add_apply, Finsupp.tsub_apply, Finsupp.single_apply, if_neg (Ne.symm hi)]
      simp
  have h1 := coeff_pderiv (i := c) P (ν - Finsupp.single c 1)
  rw [hP c, MvPolynomial.coeff_zero, hm] at h1
  have hc : ((((ν - Finsupp.single c 1 : Fin 2 →₀ ℕ)) c : ℕ) : F) + 1 = ((ν c : ℕ) : F) := by
    have : (ν - Finsupp.single c 1 : Fin 2 →₀ ℕ) c + 1 = ν c := by simp; omega
    rw [← this, Nat.cast_add, Nat.cast_one]
  rw [hc] at h1
  exact (mul_eq_zero.1 h1.symm).resolve_left (mem_support_iff.1 hν)


/-- `μ ↦ μ / p` exponentwise. -/
noncomputable def divp (p : ℕ) (μ : Fin 2 →₀ ℕ) : Fin 2 →₀ ℕ := Finsupp.equivFunOnFinite.symm fun c => μ c / p

theorem divp_apply (p : ℕ) (μ : Fin 2 →₀ ℕ) (c : Fin 2) : divp p μ c = μ c / p := rfl

theorem sum_id_fin2 (μ : Fin 2 →₀ ℕ) : (μ.sum fun _ => id) = μ 0 + μ 1 := by
  rw [Finsupp.sum_fintype _ _ (fun _ => rfl), Fin.sum_univ_two]; rfl

theorem sum_id_fin2_sum (μ : Fin 2 →₀ ℕ) : (μ.sum fun _ e => e) = μ 0 + μ 1 :=
  sum_id_fin2 μ

/-- **The descent in characteristic `p`** (Fable §4.3, last paragraph): a nonzero relation all
of whose exponents are divisible by `p` gives a nonzero relation of degree `≤ deg / p`. The
descent over `F^p` is done with a nonzero maximal minor, which Frobenius keeps nonzero. -/
theorem descent (v : Fin r → F) {p : ℕ} [CharP F p] (hp : p.Prime) (P : MvPolynomial (Fin 2) F)
    (hP0 : P ≠ 0) (hdiv : ∀ ν ∈ P.support, ∀ c, p ∣ ν c) (hrel : ev q P * v = 0) :
    ∃ P' : MvPolynomial (Fin 2) F, P' ≠ 0 ∧ P'.totalDegree ≤ P.totalDegree / p ∧
      ev q P' * v = 0 := by
  classical
  have : Fact p.Prime := ⟨hp⟩
  set I := P.support with hI
  let e := I.equivFin
  let ν : Fin I.card → (Fin 2 →₀ ℕ) := fun j => (e.symm j).1
  have hν : ∀ j, ν j ∈ I := fun j => (e.symm j).2
  let N : Matrix (Fin r) (Fin I.card) F := Matrix.of fun t j => v t * ∏ i, q i t ^ (divp p (ν j) i)
  let cv : Fin I.card → F := fun j => P.coeff (ν j)
  have hpow : ∀ t j, (∏ i, q i t ^ (divp p (ν j) i)) ^ p = ∏ i, q i t ^ (ν j i) := by
    intro t j
    rw [← Finset.prod_pow]
    refine Finset.prod_congr rfl fun i _ => ?_
    rw [← pow_mul, divp_apply, Nat.div_mul_cancel (hdiv _ (hν j) i)]
  have hcv : (N.map (frobenius F p)) *ᵥ cv = 0 := by
    funext t
    have hev := congrFun hrel t
    simp only [Pi.mul_apply, Pi.zero_apply, ev_apply] at hev
    have hentry : ∀ j, (N.map (frobenius F p)) t j * cv j =
        v t ^ p * (∏ i, q i t ^ (ν j i)) * P.coeff (ν j) := by
      intro j
      simp only [Matrix.map_apply, N, Matrix.of_apply, map_mul, frobenius_def, mul_pow, hpow, cv]
    show ∑ j, (N.map (frobenius F p)) t j * cv j = 0
    simp_rw [hentry]
    have hsum : ∑ j : Fin I.card, v t ^ p * (∏ i, q i t ^ (ν j i)) * P.coeff (ν j) =
        v t ^ p * ∑ d ∈ I, P.coeff d * ∏ i, q i t ^ d i := by
      rw [Finset.mul_sum, ← Finset.sum_coe_sort I]
      rw [← e.symm.sum_comp]
      refine Finset.sum_congr rfl fun j _ => ?_
      ring
    rw [hsum]
    obtain ⟨p', hp'⟩ : ∃ p', p = p' + 1 := ⟨p - 1, by have := hp.one_lt; omega⟩
    rw [hp', pow_succ, mul_assoc, mul_comm (v t), hev, mul_zero]
  have hcv0 : cv ≠ 0 := by
    obtain ⟨d, hd⟩ := support_nonempty.2 hP0
    intro h
    have := congrFun h (e ⟨d, hd⟩)
    simp only [cv, ν, Equiv.symm_apply_apply, Pi.zero_apply] at this
    exact (mem_support_iff.1 hd) this
  obtain ⟨d, hd0, hd⟩ : ∃ d : Fin I.card → F, d ≠ 0 ∧ N *ᵥ d = 0 := by
    by_contra hcon
    push_neg at hcon
    obtain ⟨f, hf⟩ := SatzC444.exists_submatrix_det_ne_zero N
      (fun a ha => by by_contra h; exact hcon a h ha)
    have hdet : ((N.map (frobenius F p)).submatrix f id).det ≠ 0 := by
      have : (N.map (frobenius F p)).submatrix f id =
          (frobenius F p).mapMatrix (N.submatrix f id) := rfl
      rw [this, ← RingHom.map_det]
      exact (map_ne_zero (frobenius F p)).2 hf
    have hsub : ((N.map (frobenius F p)).submatrix f id) *ᵥ cv = 0 := by
      funext j
      exact congrFun hcv (f j)
    exact hcv0 (Matrix.eq_zero_of_mulVec_eq_zero hdet hsub)
  refine ⟨∑ j, monomial (divp p (ν j)) (d j), ?_, ?_, ?_⟩
  · -- nonzero
    obtain ⟨j₀, hj₀⟩ := Function.ne_iff.1 hd0
    intro h0
    have hc := congrArg (fun Q : MvPolynomial (Fin 2) F => Q.coeff (divp p (ν j₀))) h0
    simp only [coeff_sum, MvPolynomial.coeff_zero] at hc
    have hinj : ∀ j, divp p (ν j) = divp p (ν j₀) → j = j₀ := by
      intro j hj
      have hνν : ν j = ν j₀ := by
        ext c
        have h1 := congrArg (fun μ => μ c) hj
        simp only [divp_apply] at h1
        rw [← Nat.div_mul_cancel (hdiv _ (hν j) c), ← Nat.div_mul_cancel (hdiv _ (hν j₀) c), h1]
      have : e.symm j = e.symm j₀ := Subtype.ext hνν
      exact e.symm.injective this
    rw [Finset.sum_eq_single j₀] at hc
    · rw [coeff_monomial, if_pos rfl] at hc
      exact hj₀ hc
    · intro j _ hj
      rw [coeff_monomial, if_neg (fun h => hj (hinj j h))]
    · simp
  · -- degree
    refine (totalDegree_finsetSum _ _).trans (Finset.sup_le fun j _ => ?_)
    refine (totalDegree_monomial_le _ _).trans ?_
    rw [sum_id_fin2, divp_apply, divp_apply, ← Nat.add_div_of_dvd_right (hdiv _ (hν j) 0)]
    refine Nat.div_le_div_right ?_
    have := le_totalDegree (hν j)
    rwa [sum_id_fin2_sum] at this
  · -- relation
    funext t
    have h := congrFun hd t
    simp only [Matrix.mulVec, dotProduct, Pi.zero_apply, N, Matrix.of_apply] at h
    simp only [Pi.mul_apply, Pi.zero_apply, ev, map_sum, eval_monomial]
    rw [Finset.sum_mul, ← h]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [Finsupp.prod_fintype _ _ (fun _ => pow_zero _)]
    ring

/-- **Relations vanish** (Fable (AS), abstract part): if the formal partial derivatives of every
relation of degree `≤ N` are relations (the analytic step), then every relation of degree `≤ N`
is zero, in every characteristic. -/
theorem relation_zero (v : Fin r → F) (hv : v ≠ 0) (N : ℕ)
    (hstep : ∀ P : MvPolynomial (Fin 2) F, P.totalDegree ≤ N → ev q P * v = 0 →
      ∀ c, ev q (pderiv c P) * v = 0) :
    ∀ P : MvPolynomial (Fin 2) F, P.totalDegree ≤ N → ev q P * v = 0 → P = 0 := by
  classical
  intro P
  induction hn : P.totalDegree using Nat.strong_induction_on generalizing P with
  | _ n ih =>
  intro hN hrel
  -- the constant case
  have hconst : ∀ P : MvPolynomial (Fin 2) F, P.totalDegree = 0 → ev q P * v = 0 → P = 0 := by
    intro P h0 hrel
    rw [totalDegree_eq_zero_iff_eq_C] at h0
    rw [h0] at hrel ⊢
    have : P.coeff 0 • v = 0 := by
      funext t
      have := congrFun hrel t
      simpa [ev] using this
    rcases smul_eq_zero.1 this with h | h
    · rw [h, map_zero]
    · exact absurd h hv
  rcases Nat.eq_zero_or_pos n with h0 | hpos
  · exact hconst P (hn.trans h0) hrel
  -- the partial derivatives vanish
  have hder : ∀ c, pderiv c P = 0 := by
    intro c
    have hd := totalDegree_pderiv_le P c
    exact ih _ (by omega) _ rfl (by omega) (hstep P (by omega) hrel c)
  by_contra hP0
  -- characteristic
  rcases CharP.char_is_prime_or_zero F (ringChar F) with hp | hp
  · haveI := ringChar.charP F
    obtain ⟨P', hP'0, hdeg, hrel'⟩ := descent q v hp P hP0 (fun ν hν c => by
      have := cast_exp_eq_zero hder hν c
      exact (CharP.cast_eq_zero_iff F (ringChar F) _).1 this) hrel
    have hlt : P.totalDegree / ringChar F < n := by
      rw [hn]; exact Nat.div_lt_self hpos hp.one_lt
    exact hP'0 (ih _ (lt_of_le_of_lt hdeg hlt) P' rfl (by omega) hrel')
  · -- characteristic zero: all exponents vanish, so `P` is constant
    haveI := ringChar.charP F
    rw [hp] at this
    haveI : CharZero F := CharP.charP_to_charZero F
    have hzero : P.totalDegree = 0 := by
      rw [totalDegree]
      refine Nat.eq_zero_of_le_zero (Finset.sup_le fun ν hν => ?_)
      rw [sum_id_fin2_sum]
      have h0 := cast_exp_eq_zero hder hν 0
      have h1 := cast_exp_eq_zero hder hν 1
      rw [Nat.cast_eq_zero] at h0 h1
      simp [h0, h1]
    exact hP0 (hconst P hzero hrel)

end Relations


/-! ## The chain rule for a derivation through `eval` -/

section ChainRule

variable {F : Type u} [Field F] {D : F → F}

open SatzC444 (IsDeriv)

theorem deriv_pow (hD : IsDeriv D) (x : F) (n : ℕ) : D (x ^ n) = n * x ^ (n - 1) * D x := by
  induction n with
  | zero => simp [hD.map_one]
  | succ n ih =>
    rw [pow_succ, hD.mul, ih]
    rcases n with _ | n
    · simp
    · simp only [Nat.cast_add, Nat.cast_one, Nat.add_sub_cancel, pow_succ]
      ring

/-- The coefficient derivative `∑_d D(c_d) X^d`. -/
noncomputable def dCoef (D : F → F) (P : MvPolynomial (Fin 2) F) : MvPolynomial (Fin 2) F :=
  ∑ d ∈ P.support, monomial d (D (P.coeff d))

theorem totalDegree_dCoef (P : MvPolynomial (Fin 2) F) :
    (dCoef D P).totalDegree ≤ P.totalDegree :=
  totalDegree_finsetSum_le fun d hd => (totalDegree_monomial_le _ _).trans (le_totalDegree hd)

theorem eval_monomial_fin2 (x : Fin 2 → F) (d : Fin 2 →₀ ℕ) (a : F) :
    eval x (monomial d a) = a * (x 0 ^ d 0 * x 1 ^ d 1) := by
  rw [eval_monomial, Finsupp.prod_fintype _ _ (fun _ => pow_zero _), Fin.prod_univ_two]

theorem deriv_eval_monomial (hD : IsDeriv D) (x : Fin 2 → F) (d : Fin 2 →₀ ℕ) (a : F) :
    D (eval x (monomial d a)) = eval x (monomial d (D a)) +
      ∑ c, eval x (pderiv c (monomial d a)) * D (x c) := by
  classical
  simp only [pderiv_monomial, eval_monomial_fin2, Fin.sum_univ_two]
  have h00 : (d - Finsupp.single (0 : Fin 2) 1 : Fin 2 →₀ ℕ) 0 = d 0 - 1 := by simp
  have h01 : (d - Finsupp.single (0 : Fin 2) 1 : Fin 2 →₀ ℕ) 1 = d 1 := by simp
  have h10 : (d - Finsupp.single (1 : Fin 2) 1 : Fin 2 →₀ ℕ) 0 = d 0 := by simp
  have h11 : (d - Finsupp.single (1 : Fin 2) 1 : Fin 2 →₀ ℕ) 1 = d 1 - 1 := by simp
  rw [h00, h01, h10, h11, hD.mul, hD.mul, deriv_pow hD, deriv_pow hD]
  ring

/-- **Chain rule**: `D(P(x)) = (D^coef P)(x) + ∑_c (∂_c P)(x)·D(x_c)`. -/
theorem deriv_eval (hD : IsDeriv D) (x : Fin 2 → F) (P : MvPolynomial (Fin 2) F) :
    D (eval x P) = eval x (dCoef D P) + ∑ c, eval x (pderiv c P) * D (x c) := by
  classical
  conv_lhs => rw [P.as_sum]
  rw [map_sum, hD.map_sum, dCoef, map_sum]
  simp_rw [deriv_eval_monomial hD]
  rw [Finset.sum_add_distrib]
  congr 1
  conv_rhs => rw [P.as_sum]
  simp only [map_sum, Finset.sum_mul]
  exact Finset.sum_comm

end ChainRule

/-! ## The analytic step at the generic point -/

section Generic

open PlusOne
open YangN3Teil2 (outer outer_apply outer_mul)
open SatzC444 (IsDeriv)

variable {K : Type u} [Field K] {m r : ℕ} (alg : BilinearAlgorithm K (2 + 1) (2 + 1) m r)

/-- `(q₁, q₂)` of the generic normal form. -/
noncomputable def qq : Fin 2 → Fin r → GField K 2 2 := fun c => qv (genAlg alg) c.succ

theorem Tq_pow_apply {F : Type u} [Field F] (alg' : BilinearAlgorithm F (2 + 1) (2 + 1) m r)
    (i : Fin (2 + 1)) (n : ℕ) (w : Fin r → F) : (Tq alg' i ^ n) w = qv alg' i ^ n * w := by
  induction n with
  | zero => simp
  | succ n ih => rw [pow_succ', Module.End.mul_apply, ih, Tq_apply, pow_succ']; ring

/-- A polynomial of degree `≤ n` maps `C`-level `j + n` into level `j`. -/
theorem ev_mul_mem_chain {F : Type u} [Field F] (alg' : BilinearAlgorithm F (2 + 1) (2 + 1) m r)
    (h1 : SN1 alg') (j n : ℕ) {v : Fin r → F} (hv : v ∈ chain33 alg' (j + n))
    (P : MvPolynomial (Fin 2) F) (hP : P.totalDegree ≤ n) :
    ev (fun c => qv alg' c.succ) P * v ∈ chain33 alg' j := by
  classical
  obtain ⟨hJP, hT1, hT2, _⟩ := chain33_hyps alg' h1
  have hmono : ∀ d ∈ P.support, (fun t => P.coeff d * ∏ i, qv alg' (Fin.succ i) t ^ d i) * v ∈
      chain33 alg' j := by
    intro d hd
    have hdeg := (le_totalDegree hd).trans hP
    rw [sum_id_fin2_sum] at hdeg
    have hv' : v ∈ chain33 alg' (j + d 0 + d 1) := chain_antitone hJP (by omega) hv
    have h2 := pow_mem_chain (Tq alg' 2) (fun k v hv => T₂_chain hT2 k hv) (d 1) (j + d 0) v hv'
    have h12 := pow_mem_chain (Tq alg' 1) (fun k v hv => T₁_chain hT1 k hv) (d 0) j _ h2
    rw [Tq_pow_apply, Tq_pow_apply] at h12
    have : (fun t => P.coeff d * ∏ i, qv alg' (Fin.succ i) t ^ d i) * v =
        P.coeff d • (qv alg' 1 ^ d 0 * (qv alg' 2 ^ d 1 * v)) := by
      funext t
      simp only [Pi.mul_apply, Pi.smul_apply, Pi.pow_apply, Fin.prod_univ_two, smul_eq_mul]
      rw [show (Fin.succ 0 : Fin (2 + 1)) = 1 from rfl, show (Fin.succ 1 : Fin (2 + 1)) = 2 from rfl]
      ring
    rw [this]
    exact Submodule.smul_mem _ _ h12
  have : ev (fun c => qv alg' c.succ) P * v =
      ∑ d ∈ P.support, (fun t => P.coeff d * ∏ i, qv alg' (Fin.succ i) t ^ d i) * v := by
    funext t
    simp only [Pi.mul_apply, ev_apply, Finset.sum_apply, Finset.sum_mul]
  rw [this]
  exact Submodule.sum_mem _ hmono

/-- The quotient rule. -/
theorem deriv_div {F : Type u} [Field F] {D : F → F} (hD : IsDeriv D) (x y : F) (hy : y ≠ 0) :
    D (x / y) * y ^ 2 = D x * y - x * D y := by
  have h1 : D (y * y⁻¹) = 0 := by rw [mul_inv_cancel₀ hy, hD.map_one]
  rw [hD.mul] at h1
  rw [div_eq_mul_inv, hD.mul]
  have hyy : y * y⁻¹ = 1 := mul_inv_cancel₀ hy
  linear_combination (x * y) * h1 + (D x * y - x * D y) * hyy

/-- `w_i = e_{i+1} T⁻¹`. -/
noncomputable def wrow (i : Fin 2) : Fin (2 + 1) → GField K 2 2 :=
  Pi.single i.succ 1 ᵥ* (Tg K 2 2)⁻¹

/-- `aⁱ(e_c)_t = α_t(e_c w_iᵀ)` of the generic normal form: the derivative of `a(e_c)` along
`D_i = ∂/∂T_{0,i+1}` (`deriv_avec`). -/
noncomputable def aD (i : Fin 2) (c : Fin (2 + 1)) (t : Fin r) : GField K 2 2 :=
  (genAlg alg).alpha t (outer (Pi.single c 1) (wrow i))

theorem mul_outer' {F : Type u} [Field F] {a b : ℕ} (S : Matrix (Fin a) (Fin a) F)
    (x : Fin a → F) (y : Fin b → F) : S * outer x y = outer (S *ᵥ x) y := by
  ext i j
  simp only [Matrix.mul_apply, outer_apply, Matrix.mulVec, dotProduct, Finset.sum_mul]
  refine Finset.sum_congr rfl fun l _ => ?_
  ring

/-- **`D_i a(e_c) = aⁱ(e_c)`** (Fable §1: `∂_i a(x) = a(∂_i x) + aⁱ(x)` with constant `x = e_c`). -/
theorem deriv_avec (i : Fin 2) (c : Fin (2 + 1)) (t : Fin r) :
    Dg K 2 2 (Sum.inr (0, i.succ)) (avec (genAlg alg) (eA c 0) t) = aD alg i c t := by
  classical
  set D := Dg K 2 2 (Sum.inr (0, i.succ)) with hDdef
  have hD : IsDeriv D := isDeriv_Dg K 2 2 (Sum.inr (0, i.succ))
  set algL := alg.baseChange (GField K 2 2)
  set S := Sg K 2 2
  set T := Tg K 2 2
  have e1 : avec (genAlg alg) (eA c 0) t = aform (genAlg alg) t (Pi.single c 1) := by
    rw [aform_apply, Finset.sum_eq_single c]
    · simp [avecs, avec]
    · intro b _ hb; simp [Pi.single_apply, hb]
    · simp
  have hα' : ∀ i j, D (algL.alpha t (unitMatrix i j)) = 0 := by
    intro i j
    rw [baseChange_alpha_unit]
    exact Dg_algebraMap K 2 2 _ _
  have hDS : (fun j => D ((S *ᵥ Pi.single c 1) j)) = 0 := by
    funext j
    rw [Matrix.mulVec_single_one]
    show D (xg K 2 2 (Sum.inl (j, c))) = 0
    rw [hDdef, Dg_xg]
    simp
  have hDp : (fun j => D (prow K 2 2 j)) = Pi.single i.succ 1 := by
    funext j
    simp only [hDdef, prow, Dg_xg, Sum.inr.injEq, Prod.mk.injEq, true_and, Pi.single_apply]
  rw [e1, genAlg_aform, hD.form_outer _ hα', hDS, hDp]
  have h0 : outer (0 : Fin (2 + 1) → GField K 2 2) (prow K 2 2) = 0 := by
    ext a b; simp [outer]
  rw [h0, map_zero, zero_add]
  show _ = algL.alpha t (S * outer (Pi.single c 1) (wrow i) * T)
  rw [mul_outer', outer_mul, wrow, Matrix.vecMul_vecMul,
    Matrix.nonsing_inv_mul _ (isUnit_det_Tg K 2 2), Matrix.vecMul_one]

/-- **(E2) for `aⁱ`**: `W(aⁱ(e_c) ⊙ b(ε)) = e_c ⊗ (w_i·emb ε)`. -/
theorem W_aD (i : Fin 2) (c : Fin (2 + 1)) (ε : Fin 2 → Fin m → GField K 2 2) :
    W (genAlg alg) (fun t => aD alg i c t * (genAlg alg).beta t (emb ε)) =
      outer (Pi.single c 1) (wrow i ᵥ* emb ε) := by
  have h := W_mul (genAlg alg) (outer (Pi.single c 1) (wrow i)) (emb ε)
  rw [outer_mul] at h
  exact h

/-- The two derivations see all of `U`: `w_i · emb ε = 0` for `i = 0, 1` forces `ε = 0`. -/
theorem eq_zero_of_wrow (ε : Fin 2 → Fin m → GField K 2 2)
    (h : ∀ i : Fin 2, wrow i ᵥ* emb ε = 0) : ε = 0 := by
  classical
  apply emb_injective
  rw [map_zero]
  apply eq_zero_of_rows (K := K) (d := 2) (a := 2) (emb ε) (fun l => emb_apply_zero ε l)
  intro i l
  have := congrFun (h i) l
  rw [wrow, Matrix.vecMul_vecMul] at this
  simpa [Matrix.vecMul, dotProduct, Pi.single_apply] using this

/-- **The analytic step** (Fable §4.3 at the generic point): for `v ∈ C_k` and a relation `P` of
degree `≤ k + 1`, both formal partial derivatives of `P` are relations. -/
theorem gen_step (hα : ∀ t, alg.alpha t ≠ 0) (k : ℕ) {v : Fin r → GField K 2 2}
    (hv : v ∈ chain33 (genAlg alg) (k + 2)) (P : MvPolynomial (Fin 2) (GField K 2 2))
    (hP : P.totalDegree ≤ k + 1) (hrel : ev (qq alg) P * v = 0) (c : Fin 2) :
    ev (qq alg) (pderiv c P) * v = 0 := by
  classical
  set G := genAlg alg with hG
  have h1 : SN1 G := genSN1 alg hα
  obtain ⟨hJP, -, -, -⟩ := chain33_hyps G h1
  have hvJ : v ∈ J G := chain_antitone hJP (by omega : 1 ≤ k + 2) hv
  obtain ⟨η, rfl⟩ := hvJ
  have hv1 : φ G 0 η ∈ chain33 G (1 + (k + 1)) := by
    rw [show 1 + (k + 1) = k + 2 by omega]; exact hv
  have hpdeg : ∀ c', (pderiv c' P).totalDegree + 1 ≤ k + 1 := fun c' => by
    have := totalDegree_pderiv_le P c'; omega
  have hεmem : ∀ c', ev (qq alg) (pderiv c' P) * φ G 0 η ∈ J G := fun c' =>
    ev_mul_mem_chain G h1 1 (k + 1) hv1 _ (by have := hpdeg c'; omega)
  choose ε hε using hεmem
  have hε'mem : ∀ c', ev (qq alg) (X c' * pderiv c' P) * φ G 0 η ∈ J G := fun c' =>
    ev_mul_mem_chain G h1 1 (k + 1) hv1 _ (by
      refine (totalDegree_mul _ _).trans ?_
      rw [totalDegree_X]
      have := hpdeg c'; omega)
  choose ε' hε' using hε'mem
  have hrel2 : ∀ c', φ G c'.succ (ε c') = φ G 0 (ε' c') := by
    intro c'
    rw [hε', ← qv_mul_φ0 G h1, hε]
    funext t
    simp only [ev, Pi.mul_apply, map_mul, eval_X, qq]
    ring
  have key : ∀ i : Fin 2, ∀ c', wrow i ᵥ* emb (ε c') = 0 := by
    intro i
    set D := Dg K 2 2 (Sum.inr (0, i.succ)) with hDdef
    have hD : IsDeriv D := isDeriv_Dg K 2 2 (Sum.inr (0, i.succ))
    have hpt : ∀ t, ev (qq alg) (dCoef D P) t * φ G 0 η t +
        ∑ c' : Fin 2, (aD alg i c'.succ t * G.beta t (emb (ε c')) -
          aD alg i 0 t * G.beta t (emb (ε' c'))) = 0 := by
      intro t
      set u := avec G (eA 0 0) t with hu
      have hu0 : u ≠ 0 := h1 t
      set B := G.beta t (emb η) with hB
      have hvt : φ G 0 η t = u * B := rfl
      have hq : ∀ c' : Fin 2, qq alg c' t = avec G (eA c'.succ 0) t / u := fun c' => rfl
      -- the derivative of the relation vanishes on the support of `v`
      have H0 : φ G 0 η t * D (ev (qq alg) P t) = 0 := by
        by_cases hvt0 : φ G 0 η t = 0
        · rw [hvt0, zero_mul]
        · have := congrFun hrel t
          simp only [Pi.mul_apply, Pi.zero_apply] at this
          rw [(mul_eq_zero.1 this).resolve_right hvt0, hD.map_zero, mul_zero]
      have hchain := deriv_eval hD (fun c' => qq alg c' t) P
      have hev : ∀ Q, ev (qq alg) Q t = eval (fun c' => qq alg c' t) Q := fun Q => rfl
      rw [← hev, Fin.sum_univ_two, ← hev, ← hev, ← hev] at hchain
      rw [hchain] at H0
      -- the quotient rule for `q_c = a_c / u`
      have hdq : ∀ c' : Fin 2, D (qq alg c' t) * u ^ 2 =
          aD alg i c'.succ t * u - avec G (eA c'.succ 0) t * aD alg i 0 t := by
        intro c'
        have hDa : ∀ c'' : Fin (2 + 1), D (avec G (eA c'' 0) t) = aD alg i c'' t :=
          fun c'' => deriv_avec alg i c'' t
        rw [hq, deriv_div hD _ _ hu0, hDa, hu, hDa]
      -- the relations defining `ε`, `ε'`
      have hr1 : ∀ c' : Fin 2, ev (qq alg) (pderiv c' P) t * B = G.beta t (emb (ε c')) := by
        intro c'
        have := congrFun (hε c') t
        simp only [Pi.mul_apply, hvt] at this
        have h' : u * (ev (qq alg) (pderiv c' P) t * B) = u * G.beta t (emb (ε c')) :=
          calc u * (ev (qq alg) (pderiv c' P) t * B)
              = ev (qq alg) (pderiv c' P) t * (u * B) := by ring
            _ = φ G 0 (ε c') t := this.symm
            _ = u * G.beta t (emb (ε c')) := rfl
        exact mul_left_cancel₀ hu0 h'
      have hr2 : ∀ c' : Fin 2, avec G (eA c'.succ 0) t * G.beta t (emb (ε c')) =
          u * G.beta t (emb (ε' c')) := fun c' => congrFun (hrel2 c') t
      rw [hvt] at H0
      rw [Fin.sum_univ_two, hvt]
      apply mul_left_cancel₀ hu0
      rw [mul_zero]
      linear_combination u * H0 + (-(B * ev (qq alg) (pderiv 0 P) t)) * hdq 0 +
        (-(B * ev (qq alg) (pderiv 1 P) t)) * hdq 1 +
        (avec G (eA (Fin.succ 0) 0) t * aD alg i 0 t - aD alg i (Fin.succ 0) t * u) * hr1 0 +
        (avec G (eA (Fin.succ 1) 0) t * aD alg i 0 t - aD alg i (Fin.succ 1) t * u) * hr1 1 +
        aD alg i 0 t * hr2 0 + aD alg i 0 t * hr2 1
    -- apply `W`
    have hvec : ev (qq alg) (dCoef D P) * φ G 0 η +
        ∑ c' : Fin 2, ((fun t => aD alg i c'.succ t * G.beta t (emb (ε c'))) -
          (fun t => aD alg i 0 t * G.beta t (emb (ε' c')))) = 0 := by
      funext t
      have := hpt t
      simp only [Pi.add_apply, Pi.mul_apply, Finset.sum_apply, Pi.sub_apply, Pi.zero_apply]
      exact this
    have hW := congrArg (W G) hvec
    rw [map_add, map_sum, map_zero] at hW
    have hW0 : W G (ev (qq alg) (dCoef D P) * φ G 0 η) = 0 := by
      have hv0 : φ G 0 η ∈ chain33 G (0 + (k + 2)) := by rw [zero_add]; exact hv
      have := ev_mul_mem_chain G h1 0 (k + 2) hv0 (dCoef D P)
        ((totalDegree_dCoef P).trans (by omega))
      exact AJ_le_ker G h1 this
    rw [hW0, zero_add] at hW
    simp only [hG, map_sub, W_aD] at hW
    intro c'
    funext l
    have := congrFun (congrFun hW c'.succ) l
    simp only [Fin.sum_univ_two, Matrix.add_apply, Matrix.sub_apply, outer_apply,
      Matrix.zero_apply, Pi.single_apply] at this
    fin_cases c' <;> simpa using this
  have hε0 : ε c = 0 := eq_zero_of_wrow (ε c) (fun i => key i c)
  rw [← hε c, hε0, map_zero]

/-- The exponent vector of the monomial `q₁^p₂ q₂^(p₁ - p₂)` indexed by `p`. -/
noncomputable def monExp {k : ℕ} (p : MonIdx k) : Fin 2 →₀ ℕ :=
  Finsupp.single 0 (p.2 : ℕ) + Finsupp.single 1 (p.1.val - p.2.val)

theorem monExp_injective (k : ℕ) : Function.Injective (monExp (k := k)) := by
  intro p p' h
  have h0 := DFunLike.congr_fun h 0
  have h1 := DFunLike.congr_fun h 1
  simp only [monExp, Finsupp.add_apply, Finsupp.single_apply] at h0 h1
  simp at h0 h1
  have hp := p.2.isLt
  have hp' := p'.2.isLt
  have e1 : p.1 = p'.1 := Fin.ext (by omega)
  exact Sigma.ext e1 ((Fin.heq_ext_iff (by rw [e1])).2 h0)

theorem mon2_eq {F : Type u} [Field F] (a : F) (i j : ℕ) :
    (C a * X 0 ^ i * X 1 ^ j : MvPolynomial (Fin 2) F) =
      monomial (Finsupp.single 0 i + Finsupp.single 1 j) a := by
  rw [X_pow_eq_monomial, X_pow_eq_monomial, C_mul_monomial, monomial_mul]
  simp

/-- **(AS) at the generic point** (Fable §4.3), in every characteristic. -/
theorem higherClosure_gen (hα : ∀ t, alg.alpha t ≠ 0) : HigherClosure (genAlg alg) := by
  classical
  intro k v hv hv0
  rw [Fintype.linearIndependent_iff]
  intro g hg
  set P : MvPolynomial (Fin 2) (GField K 2 2) :=
    ∑ p : MonIdx k, C (g p) * X 0 ^ (p.2 : ℕ) * X 1 ^ (p.1.val - p.2.val) with hPdef
  have hdeg : P.totalDegree ≤ k + 1 := by
    refine totalDegree_finsetSum_le fun p _ => ?_
    rw [mon2_eq]
    refine (totalDegree_monomial_le _ _).trans ?_
    rw [sum_id_fin2]
    simp only [Finsupp.add_apply, Finsupp.single_apply]
    simp
    have := p.2.isLt
    have := p.1.isLt
    omega
  have hrel : ev (qq alg) P * v = 0 := by
    funext t
    have := congrFun hg t
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, monVec, Tq_pow_apply,
      Pi.mul_apply, Pi.pow_apply, Pi.zero_apply] at this
    simp only [Pi.mul_apply, Pi.zero_apply, ev, hPdef, map_sum, eval_mul, eval_pow, eval_X,
      eval_C, Finset.sum_mul]
    rw [← this]
    refine Finset.sum_congr rfl fun p _ => ?_
    show g p * qv (genAlg alg) (Fin.succ 0) t ^ (p.2 : ℕ) *
      qv (genAlg alg) (Fin.succ 1) t ^ (p.1.val - p.2.val) * v t = _
    rw [show (Fin.succ 0 : Fin (2 + 1)) = 1 from rfl, show (Fin.succ 1 : Fin (2 + 1)) = 2 from rfl]
    ring
  have hP0 := relation_zero (qq alg) v hv0 (k + 1)
    (fun Q hQ hQrel c => gen_step alg hα k hv Q hQ hQrel c) P hdeg hrel
  intro p
  have hc := congrArg (fun Q : MvPolynomial (Fin 2) (GField K 2 2) => Q.coeff (monExp p)) hP0
  simp only [hPdef, mon2_eq, coeff_sum, coeff_monomial, MvPolynomial.coeff_zero] at hc
  rw [Finset.sum_eq_single p] at hc
  · simpa [monExp] using hc
  · intro b _ hb
    exact ite_eq_right_iff.2 fun h => absurd (monExp_injective k (by simpa [monExp] using h)) hb
  · simp

/-- **The half `g ≤ 2` at the generic point** (Fable §6.1), with (AS) proved:
for `e ≤ 1` and `m ≥ 6` the generic point satisfies `l + 3 ≤ 2h`. -/
theorem gen_half_g_le_two' (hα : ∀ t, alg.alpha t ≠ 0) (e : ℕ) (he : e ≤ 1)
    (hr : r = (2 + 1 + (2 + 1)) * m + e) (hm : 6 ≤ m) :
    finrank (GField K 2 2) (LinearMap.range (Lq (genAlg alg))) + 3 ≤
      2 * finrank (GField K 2 2) (LinearMap.range (Hq (genAlg alg))) :=
  gen_half_g_le_two alg hα (higherClosure_gen alg hα) e he hr hm

/-- **Fable §9, intermediate stage**: at the generic point, `r = 6m + e` with `e ≤ 1` and
`m ≥ 6` forces `e = 1` and `g = 2h − l ∈ {3, 4}`. -/
theorem gen_e_one_g_mem (hα : ∀ t, alg.alpha t ≠ 0) (e : ℕ) (he : e ≤ 1)
    (hr : r = (2 + 1 + (2 + 1)) * m + e) (hm : 6 ≤ m) :
    e = 1 ∧ finrank (GField K 2 2) (LinearMap.range (Lq (genAlg alg))) + 3 ≤
      2 * finrank (GField K 2 2) (LinearMap.range (Hq (genAlg alg))) ∧
      2 * finrank (GField K 2 2) (LinearMap.range (Hq (genAlg alg))) ≤
        finrank (GField K 2 2) (LinearMap.range (Lq (genAlg alg))) + 4 := by
  have h3 := gen_half_g_le_two' alg hα e he hr hm
  have h4 := g_le (genAlg alg) (genSN1 alg hα) e hr
  refine ⟨by omega, h3, by omega⟩

end Generic

end ThreeThree
end YangBounds
