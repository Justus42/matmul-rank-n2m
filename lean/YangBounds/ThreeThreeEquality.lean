module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.ThreeThreeClosure
public import Mathlib.RingTheory.MvPolynomial.EulerIdentity
public import Mathlib.Algebra.MvPolynomial.NoZeroDivisors

@[expose] public section

/-!
# ⟨3,3,m⟩ plus one: equality in the higher closure (Astra §2)

Package `paket-plus-eins` (`erkundung/stufe17-vorbereitung/lean/paket-plus-eins/`), outside the
project stages, not checked, no status.

Role in this package: equality in the higher closure (Astra §2), used by `ThreeThreeSmall.lean`.
Needed for the end theorem `three_three_plus_one_ge_five` (`PlusOneFamilySolution.lean`).

Origin: `erkundung/format-npm/lean/paket-stapleton/ThreeThreeEquality.lean`. Declarations that no
end theorem needs were removed in the clean-up round; sources, plans, tasks and stage names below
refer to that origin.

Prose source: `erkundung/codex-astra-333-m5-m6.md` (Astra), §2, with Fable §4.3
(`erkundung/fable-333-plus-eins.md`).

## Main results

* `euler_low`: for `deg P ≤ N + 1`, `Σ_c X_c ∂_c P − (N + 1)·P` has degree `≤ N` (Euler's
  identity on the homogeneous components). This is the dehomogenisation of Fable's `Π_0`.
* `gen_step_top`: the analytic step of `ThreeThreeClosure.gen_step` for relations of degree
  `≤ k + 2` (instead of `≤ k + 1`) on `v ∈ C_k`. Fable §4.3 allows forms of degree `j ≤ k + 2`.
  The only change: the `k + 2` vectors `(q_c ∂_c Π)(q) ⊙ v` need not lie in `J`, but their sum
  does, by `euler_low` and the relation itself; only the sum enters the `e₀`-component, which
  is not used.
* `relation_zero_top`: for `0 ≠ v ∈ C_k` every relation of degree `≤ k + 2` is zero
  (Astra §2, first paragraph: injectivity up to degree `k + 2`).
* `finrank_chain_le_one`: if `(k + 2)(k + 3) = 2·dim J`, i.e. `dim J = C(k+3, 2)`, then
  `dim C_k ≤ 1` (Astra §2, second paragraph).
* `gen_half_g_le_two_five`: the half `g ≤ 2` for `m ≥ 5` (for `m = 5` the chain `(6, 4, 2, 0)`
  would have `dim C₂ = 2`); `gen_e_one_g_mem_five`: `e = 1` and `g ∈ {3, 4}` for `m ≥ 5`.

## Deviation from the prose

Astra takes `w = f(q) v` with `deg f = a ≥ 1` and multiplies by `q₁^b`, `b = k + 2 − a`. Here
the degree of `f` is lowered step by step: if `deg f ≤ k + 1 − j`, then `q₁^{j+1} w = f'(q) v`
with `deg f' ≤ k + 1`, and `X₀^{j+1} f − f'` is a relation of degree `≤ k + 2`, hence zero; so
`deg f ≤ k − j`. After `k + 1` steps `f` is constant. This avoids "degree exactly".

No `sorry`, no own axiom, no `native_decide`.
-/

namespace YangBounds
namespace ThreeThree

open Module MvPolynomial
open scoped Matrix

universe u

/-! ## Euler's identity below the top degree -/

section Euler

variable {F : Type u} [Field F]

theorem euler_low (P : MvPolynomial (Fin 2) F) (N : ℕ) (hP : P.totalDegree ≤ N + 1) :
    (∑ c : Fin 2, X c * pderiv c P - (N + 1 : ℕ) • P).totalDegree ≤ N := by
  classical
  have hsum : P = ∑ i ∈ Finset.range (N + 2), homogeneousComponent i P := by
    conv_lhs => rw [← sum_homogeneousComponent P]
    refine Finset.sum_subset (fun i hi => ?_) (fun i _ hi => ?_)
    · simp only [Finset.mem_range] at hi ⊢; omega
    · simp only [Finset.mem_range, not_lt] at hi
      exact homogeneousComponent_eq_zero _ _ (by omega)
  have hE : ∑ c : Fin 2, X c * pderiv c P - (N + 1 : ℕ) • P =
      ∑ i ∈ Finset.range (N + 1),
        (i • homogeneousComponent i P - (N + 1 : ℕ) • homogeneousComponent i P) := by
    conv_lhs => rw [hsum]
    simp only [map_sum, Finset.mul_sum]
    rw [Finset.sum_comm]
    simp_rw [(homogeneousComponent_isHomogeneous _ P).sum_X_mul_pderiv]
    rw [Finset.smul_sum, ← Finset.sum_sub_distrib, Finset.sum_range_succ, sub_self, add_zero]
  rw [hE]
  refine totalDegree_finsetSum_le fun i hi => ?_
  simp only [Finset.mem_range] at hi
  have hc : (homogeneousComponent i P).totalDegree ≤ i := by
    by_cases h0 : homogeneousComponent i P = 0
    · rw [h0, totalDegree_zero]; exact Nat.zero_le _
    · rw [(homogeneousComponent_isHomogeneous i P).totalDegree h0]
  refine (totalDegree_sub _ _).trans (max_le ?_ ?_)
  · refine (totalDegree_smul_le _ _).trans ?_
    omega
  · refine (totalDegree_smul_le _ _).trans ?_
    omega

end Euler

/-! ## The analytic step up to degree `k + 2` -/

section Generic

open PlusOne
open YangN3Teil2 (outer outer_apply outer_mul)
open SatzC444 (IsDeriv)

variable {K : Type u} [Field K] {m r : ℕ} (alg : BilinearAlgorithm K (2 + 1) (2 + 1) m r)

/-- **The analytic step up to degree `k + 2`** (Fable §4.3 with `j ≤ k + 2`): for `v ∈ C_k` and a
relation `P` of degree `≤ k + 2`, both formal partial derivatives of `P` are relations. -/
theorem gen_step_top (hα : ∀ t, alg.alpha t ≠ 0) (k : ℕ) {v : Fin r → GField K 2 2}
    (hv : v ∈ chain33 (genAlg alg) (k + 2)) (P : MvPolynomial (Fin 2) (GField K 2 2))
    (hP : P.totalDegree ≤ k + 2) (hrel : ev (qq alg) P * v = 0) (c : Fin 2) :
    ev (qq alg) (pderiv c P) * v = 0 := by
  classical
  set G := genAlg alg with hG
  have h1 : SN1 G := genSN1 alg hα
  obtain ⟨hJP, -, -, -⟩ := chain33_hyps G h1
  have hvJ : v ∈ J G := chain_antitone hJP (by omega : 1 ≤ k + 2) hv
  obtain ⟨η, rfl⟩ := hvJ
  have hv1 : φ G 0 η ∈ chain33 G (1 + (k + 1)) := by
    rw [show 1 + (k + 1) = k + 2 by omega]; exact hv
  have hpdeg : ∀ c', (pderiv c' P).totalDegree ≤ k + 1 := fun c' => by
    have := totalDegree_pderiv_le P c'; omega
  have hεmem : ∀ c', ev (qq alg) (pderiv c' P) * φ G 0 η ∈ J G := fun c' =>
    ev_mul_mem_chain G h1 1 (k + 1) hv1 _ (by have := hpdeg c'; omega)
  choose ε hε using hεmem
  have hε'mem : ev (qq alg) (∑ c' : Fin 2, X c' * pderiv c' P) * φ G 0 η ∈ J G := by
    have hm := ev_mul_mem_chain G h1 1 (k + 1) hv1 _ (euler_low P (k + 1) hP)
    have hsplit : ev (qq alg) (∑ c' : Fin 2, X c' * pderiv c' P) * φ G 0 η =
        ev (qq alg) (∑ c' : Fin 2, X c' * pderiv c' P - (k + 1 + 1 : ℕ) • P) * φ G 0 η := by
      funext t
      have hev : ∀ Q, ev (qq alg) Q t = eval (fun c' => qq alg c' t) Q := fun Q => rfl
      have := congrFun hrel t
      simp only [Pi.mul_apply, Pi.zero_apply, hev] at this ⊢
      rw [map_sub, nsmul_eq_mul, map_mul, map_natCast, sub_mul, mul_assoc, this, mul_zero, sub_zero]
    rw [hsplit]
    exact hm
  obtain ⟨ε', hε'⟩ := hε'mem
  have hrel2 : ∑ c' : Fin 2, φ G c'.succ (ε c') = φ G 0 ε' := by
    rw [hε', Fin.sum_univ_two, ← qv_mul_φ0 G h1 (Fin.succ 0), ← qv_mul_φ0 G h1 (Fin.succ 1), hε,
      hε]
    funext t
    simp only [ev, Pi.mul_apply, Pi.add_apply, map_mul, eval_X, qq, Fin.sum_univ_two, map_add, hG]
    ring
  have key : ∀ i : Fin 2, ∀ c', wrow i ᵥ* emb (ε c') = 0 := by
    intro i
    set D := Dg K 2 2 (Sum.inr (0, i.succ)) with hDdef
    have hD : IsDeriv D := isDeriv_Dg K 2 2 (Sum.inr (0, i.succ))
    have hpt : ∀ t, ev (qq alg) (dCoef D P) t * φ G 0 η t +
        ((∑ c' : Fin 2, aD alg i c'.succ t * G.beta t (emb (ε c'))) -
          aD alg i 0 t * G.beta t (emb ε')) = 0 := by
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
      have hr2 : avec G (eA (Fin.succ 0) 0) t * G.beta t (emb (ε 0)) +
          avec G (eA (Fin.succ 1) 0) t * G.beta t (emb (ε 1)) = u * G.beta t (emb ε') := by
        have := congrFun hrel2 t
        simp only [Finset.sum_apply, Fin.sum_univ_two] at this
        exact this
      rw [hvt] at H0
      rw [Fin.sum_univ_two, hvt]
      apply mul_left_cancel₀ hu0
      rw [mul_zero]
      linear_combination u * H0 + (-(B * ev (qq alg) (pderiv 0 P) t)) * hdq 0 +
        (-(B * ev (qq alg) (pderiv 1 P) t)) * hdq 1 +
        (avec G (eA (Fin.succ 0) 0) t * aD alg i 0 t - aD alg i (Fin.succ 0) t * u) * hr1 0 +
        (avec G (eA (Fin.succ 1) 0) t * aD alg i 0 t - aD alg i (Fin.succ 1) t * u) * hr1 1 +
        aD alg i 0 t * hr2
    -- apply `W`
    have hvec : ev (qq alg) (dCoef D P) * φ G 0 η +
        ((∑ c' : Fin 2, (fun t => aD alg i c'.succ t * G.beta t (emb (ε c')))) -
          (fun t => aD alg i 0 t * G.beta t (emb ε'))) = 0 := by
      funext t
      have := hpt t
      simp only [Pi.add_apply, Pi.mul_apply, Finset.sum_apply, Pi.sub_apply, Pi.zero_apply]
      exact this
    have hW := congrArg (W G) hvec
    rw [map_add, map_sub, map_sum, map_zero] at hW
    have hW0 : W G (ev (qq alg) (dCoef D P) * φ G 0 η) = 0 := by
      have hv0 : φ G 0 η ∈ chain33 G (0 + (k + 2)) := by rw [zero_add]; exact hv
      have := ev_mul_mem_chain G h1 0 (k + 2) hv0 (dCoef D P)
        ((totalDegree_dCoef P).trans (by omega))
      exact AJ_le_ker G h1 this
    rw [hW0, zero_add] at hW
    simp only [hG, W_aD] at hW
    intro c'
    funext l
    have := congrFun (congrFun hW c'.succ) l
    simp only [Fin.sum_univ_two, Matrix.add_apply, Matrix.sub_apply, outer_apply,
      Matrix.zero_apply, Pi.single_apply] at this
    fin_cases c' <;> simpa using this
  have hε0 : ε c = 0 := eq_zero_of_wrow (ε c) (fun i => key i c)
  rw [← hε c, hε0, map_zero]


/-- **Relations up to degree `k + 2` vanish** (Astra §2, first paragraph; Fable §4.3 with
`j ≤ k + 2`): for `0 ≠ v ∈ C_k` at the generic point. -/
theorem relation_zero_top (hα : ∀ t, alg.alpha t ≠ 0) (k : ℕ) {v : Fin r → GField K 2 2}
    (hv : v ∈ chain33 (genAlg alg) (k + 2)) (hv0 : v ≠ 0) :
    ∀ P : MvPolynomial (Fin 2) (GField K 2 2), P.totalDegree ≤ k + 2 → ev (qq alg) P * v = 0 →
      P = 0 :=
  relation_zero (qq alg) v hv0 (k + 2) fun Q hQ hQrel c => gen_step_top alg hα k hv Q hQ hQrel c

/-- The polynomial `Σ_p g_p X₀^α X₁^β` of the monomial vectors `monVec k`. -/
noncomputable def monPoly (k : ℕ) (g : MonIdx k → GField K 2 2) :
    MvPolynomial (Fin 2) (GField K 2 2) :=
  ∑ p : MonIdx k, C (g p) * X 0 ^ (p.2 : ℕ) * X 1 ^ (p.1.val - p.2.val)

theorem totalDegree_monPoly (k : ℕ) (g : MonIdx k → GField K 2 2) :
    (monPoly k g).totalDegree ≤ k + 1 := by
  refine totalDegree_finsetSum_le fun p _ => ?_
  rw [mon2_eq]
  refine (totalDegree_monomial_le _ _).trans ?_
  rw [sum_id_fin2]
  simp only [Finsupp.add_apply, Finsupp.single_apply]
  simp
  have := p.2.isLt
  have := p.1.isLt
  omega

theorem ev_monPoly (k : ℕ) (g : MonIdx k → GField K 2 2) (v : Fin r → GField K 2 2) :
    ev (qq alg) (monPoly k g) * v = ∑ p, g p • monVec (genAlg alg) k v p := by
  funext t
  simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, monVec, Tq_pow_apply,
    Pi.mul_apply, Pi.pow_apply]
  simp only [ev, monPoly, map_sum, eval_mul, eval_pow, eval_X, eval_C, Finset.sum_mul]
  refine Finset.sum_congr rfl fun p _ => ?_
  show g p * qv (genAlg alg) (Fin.succ 0) t ^ (p.2 : ℕ) *
    qv (genAlg alg) (Fin.succ 1) t ^ (p.1.val - p.2.val) * v t = _
  rw [show (Fin.succ 0 : Fin (2 + 1)) = 1 from rfl, show (Fin.succ 1 : Fin (2 + 1)) = 2 from rfl]
  ring

/-- **Equality in the higher closure** (Astra §2): if `dim J = C(k+3, 2)`, i.e.
`(k + 2)(k + 3) = 2·dim J = 4m`, then `dim C_k ≤ 1` at the generic point. -/
theorem finrank_chain_le_one (hα : ∀ t, alg.alpha t ≠ 0) (k : ℕ)
    (hk : (k + 2) * (k + 3) = 2 * (2 * m)) :
    finrank (GField K 2 2) (chain33 (genAlg alg) (k + 2)) ≤ 1 := by
  classical
  set G := genAlg alg with hG
  have h1 : SN1 G := genSN1 alg hα
  obtain ⟨hJP, hT1, hT2, _⟩ := chain33_hyps G h1
  by_cases hbot : chain33 G (k + 2) = ⊥
  · rw [hbot, finrank_bot]; exact Nat.zero_le _
  obtain ⟨v, hv, hv0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hbot
  have hli := higherClosure_gen alg hα k v hv hv0
  -- the monomial vectors span `J`
  have hspan : Submodule.span (GField K 2 2) (Set.range (monVec G k v)) ≤ J G := by
    rw [Submodule.span_le]
    rintro _ ⟨p, rfl⟩
    exact pow_mem_chain_one hJP hT1 hT2 (p.2 : ℕ) (p.1.val - p.2.val) (k + 1) v
      (by have := p.2.2; have := p.1.2; omega) hv
  have hJ : Submodule.span (GField K 2 2) (Set.range (monVec G k v)) = J G := by
    refine Submodule.eq_of_le_of_finrank_eq hspan ?_
    rw [finrank_span_eq_card hli, finrank_J G h1]
    have := card_monIdx k
    omega
  -- every `w ∈ C_k` is `f(q) v` with `deg f ≤ k + 1`
  have hrep : ∀ x ∈ J G, ∃ g : MonIdx k → GField K 2 2, ev (qq alg) (monPoly k g) * v = x := by
    intro x hx
    rw [← hJ, Submodule.mem_span_range_iff_exists_fun] at hx
    obtain ⟨g, hg⟩ := hx
    exact ⟨g, by rw [ev_monPoly]; exact hg⟩
  have hle : chain33 G (k + 2) ≤ Submodule.span (GField K 2 2) {v} := by
    intro w hw
    have hwJ : w ∈ J G := chain_antitone hJP (by omega : 1 ≤ k + 2) hw
    obtain ⟨g, hg⟩ := hrep w hwJ
    set f := monPoly k g
    -- `deg f ≤ k + 1 − j` for every `j ≤ k + 1`
    have hdeg : ∀ j, j ≤ k + 1 → f.totalDegree ≤ k + 1 - j := by
      intro j
      induction j with
      | zero => intro _; exact totalDegree_monPoly k g
      | succ j ih =>
        intro hj
        have hf := ih (by omega)
        have hqw : (Tq G 1 ^ (j + 1)) ((Tq G 2 ^ 0) w) ∈ J G :=
          pow_mem_chain_one hJP hT1 hT2 (j + 1) 0 (k + 1) w (by omega) hw
        obtain ⟨g', hg'⟩ := hrep _ hqw
        have hrel : ev (qq alg) (X 0 ^ (j + 1) * f - monPoly k g') * v = 0 := by
          rw [pow_zero, one_apply_eq_self, Tq_pow_apply] at hg'
          funext t
          have h2 := congrFun hg t
          have h3 := congrFun hg' t
          simp only [Pi.mul_apply, Pi.pow_apply] at h2 h3
          simp only [ev, Pi.mul_apply, Pi.zero_apply, map_sub, map_mul, map_pow, eval_X] at h2 h3 ⊢
          rw [sub_mul, h3, mul_assoc, h2]
          simp only [qq, hG]
          rw [show (Fin.succ 0 : Fin (2 + 1)) = 1 from rfl, sub_self]
        have hdeg' : (X 0 ^ (j + 1) * f - monPoly k g').totalDegree ≤ k + 2 := by
          refine (totalDegree_sub _ _).trans (max_le ?_ ?_)
          · refine (totalDegree_mul _ _).trans ?_
            rw [totalDegree_X_pow]
            omega
          · exact (totalDegree_monPoly k g').trans (by omega)
        have hz := relation_zero_top alg hα k hv hv0 _ hdeg' hrel
        rw [sub_eq_zero] at hz
        by_cases hf0 : f = 0
        · rw [hf0, totalDegree_zero]; exact Nat.zero_le _
        have hmul := totalDegree_mul_of_isDomain (pow_ne_zero (j + 1) (X_ne_zero (0 : Fin 2))) hf0
        rw [hz, totalDegree_X_pow] at hmul
        have := totalDegree_monPoly k g'
        omega
    have h0 := hdeg (k + 1) le_rfl
    rw [Nat.sub_self, Nat.le_zero, totalDegree_eq_zero_iff_eq_C] at h0
    rw [Submodule.mem_span_singleton]
    refine ⟨f.coeff 0, ?_⟩
    rw [← hg, h0]
    funext t
    simp [ev]
  calc finrank (GField K 2 2) (chain33 G (k + 2))
      ≤ finrank (GField K 2 2) (Submodule.span (GField K 2 2) {v}) := Submodule.finrank_mono hle
    _ ≤ 1 := by rw [finrank_span_singleton hv0]

end Generic

/-! ## The half `g ≤ 2` for `m ≥ 5` -/

section Half

open PlusOne

variable {K : Type u} [Field K] {m r : ℕ} (alg : BilinearAlgorithm K (2 + 1) (2 + 1) m r)

/-- **The half `g ≤ 2` for `m ≥ 5`** (Astra §1 and §2): for `m ≥ 6` this is
`gen_half_g_le_two'`. For `m = 5` the bounds give `s = 6`, `g = 2`, `C₃ = 0` (from (AS),
`20 < 30`) and `dim C₂ ≥ s − 2g = 2` by (K); but `dim J = 10 = C(5, 2)`, so `dim C₂ ≤ 1`. -/
theorem gen_half_g_le_two_five (hα : ∀ t, alg.alpha t ≠ 0) (e : ℕ) (he : e ≤ 1)
    (hr : r = (2 + 1 + (2 + 1)) * m + e) (hm : 5 ≤ m) :
    finrank (GField K 2 2) (LinearMap.range (Lq (genAlg alg))) + 3 ≤
      2 * finrank (GField K 2 2) (LinearMap.range (Hq (genAlg alg))) := by
  rcases Nat.lt_or_ge m 6 with h5 | h6
  · have hm5 : m = 5 := by omega
    subst hm5
    by_contra hcon
    set G := genAlg alg with hG
    have h1 : SN1 G := genSN1 alg hα
    obtain ⟨hJP, hT1, hT2, hc⟩ := chain33_hyps G h1
    set h := finrank (GField K 2 2) (LinearMap.range (Hq G))
    set l := finrank (GField K 2 2) (LinearMap.range (Lq G))
    set s := finrank (GField K 2 2) (commonKer G)
    have hl := l_le G h1 e hr
    have hhs : h + s = 2 * 5 := finrank_range_Hq_two G
    have hs2 : finrank (GField K 2 2) (chain33 G 2) = s := finrank_chain33_two G h1
    have hL12 := layer_two_le33 G h1
    set g := 2 * h - l with hgdef
    have hg2 : g ≤ 2 := by omega
    have hV2 : finrank (GField K 2 2) (chain33 G 2) - finrank (GField K 2 2) (chain33 G 3) ≤ g := by
      omega
    have hK := chain_lower hJP hT1 hT2 hc hg2 hV2
    -- `C₃ = 0`
    have hC3 : chain33 G (3 + 2) = ⊥ := by
      by_contra hne
      have := closure_bound G h1 (higherClosure_gen alg hα) 3 hne
      omega
    have hK3 := hK 3
    rw [← chain33, hC3, finrank_bot, hs2] at hK3
    -- `dim C₂ ≤ 1`
    have hC2 := finrank_chain_le_one alg hα 2 (by norm_num)
    rw [← hG] at hC2
    have hK2 := hK 2
    rw [← chain33, hs2] at hK2
    omega
  · exact gen_half_g_le_two' alg hα e he hr h6

/-- **`e = 1` and `g ∈ {3, 4}` for `m ≥ 5`** (Astra §1, with §2). -/
theorem gen_e_one_g_mem_five (hα : ∀ t, alg.alpha t ≠ 0) (e : ℕ) (he : e ≤ 1)
    (hr : r = (2 + 1 + (2 + 1)) * m + e) (hm : 5 ≤ m) :
    e = 1 ∧ finrank (GField K 2 2) (LinearMap.range (Lq (genAlg alg))) + 3 ≤
      2 * finrank (GField K 2 2) (LinearMap.range (Hq (genAlg alg))) ∧
      2 * finrank (GField K 2 2) (LinearMap.range (Hq (genAlg alg))) ≤
        finrank (GField K 2 2) (LinearMap.range (Lq (genAlg alg))) + 4 := by
  have h3 := gen_half_g_le_two_five alg hα e he hr hm
  have h4 := g_le (genAlg alg) (genSN1 alg hα) e hr
  refine ⟨by omega, h3, by omega⟩

end Half

end ThreeThree
end YangBounds
