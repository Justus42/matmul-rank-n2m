module

public import YangBounds.BinaryNormalSyzygy

@[expose] public section

/-! # The frame condition of (NS) for a binary moving frame

Prose sources: `erkundung/char2-allgemein/chatgpt-f2-kopplungspreis-44-9.md`, §3
(`a × a^{[2]} = v₀v₁(v₀ + v₁)λ⁻³(A_{·0} × A_{·1})`); `opus-gegenlesung-kopplungspreis.md`,
Teil 1, 1.5 (G1).

In the frame of `frobY_of_moves` (`BinarySlopeFortyFour.lean`), with `N = Sᵀ` and the binary
matrix `e = c_t`:
* `a = μ_t·N·L`, `b = μ_t·N·L′` with `L = e·g`, `L′ = e·T₁` (`g` row 0 of `G`, `T₁` row 1 of `T`);
* `ℓ = adj(N)·a = λ_t·L` with `λ_t = μ_t·det N`;
* `κ(L) = γ·u` with `u = E₀ × E₁` (the two binary columns), `γ = g₀g₁(g₀ + g₁)`;
* `L × L′ = δ·u` with `δ = g₀T₁₁ − g₁T₁₀ = det T ≠ 0`;
* `(N v) × (N w) = adj(N)ᵀ (v × w)`.

Hence `adj(N)ᵀ·κ(ℓ) = (λ³γ/(μ²δ))·(a × b)` at every index (`frame_kappa`), so
`KappaRel M (adj N) (adj(N)ᵀ)`. Together with `FrobY` this is everything (NS) needs from the
frame. -/

noncomputable section

namespace YangBounds.Slope.Binary

open S4BedingterAusschluss K327 Fam Module

universe u

section Algebra

variable {K : Type u} [Field K]

/-- The cross product of two vectors of `K³`. -/
def cr (v w : Fin 3 → K) : Fin 3 → K :=
  ![v 1 * w 2 - v 2 * w 1, v 2 * w 0 - v 0 * w 2, v 0 * w 1 - v 1 * w 0]

/-- `(N v) × (N w) = adj(N)ᵀ (v × w)`. -/
theorem cr_mulVec (N : Matrix (Fin 3) (Fin 3) K) (v w : Fin 3 → K) (i : Fin 3) :
    cr (N.mulVec v) (N.mulVec w) i = ∑ k, N.adjugate k i * cr v w k := by
  fin_cases i <;>
    simp [cr, Matrix.mulVec, dotProduct, Fin.sum_univ_three, Matrix.adjugate_fin_three] <;>
    ring

/-- `κ(L) = γ·(E₀ × E₁)` for `L = g₀E₀ + g₁E₁` with binary columns, in characteristic 2. -/
theorem kappa_binary (hTwo : (2 : K) = 0) (e : Fin 3 → Fin 2 → K)
    (he : ∀ a b, e a b * e a b = e a b) (g : Fin 2 → K) (k : Fin 3) :
    kappaCubic (fun a => e a 0 * g 0 + e a 1 * g 1) k =
      g 0 * g 1 * (g 0 + g 1) * cr (fun a => e a 0) (fun a => e a 1) k := by
  have hL2 (a : Fin 3) : (e a 0 * g 0 + e a 1 * g 1) * (e a 0 * g 0 + e a 1 * g 1) =
      e a 0 * g 0 ^ 2 + e a 1 * g 1 ^ 2 := by
    linear_combination g 0 ^ 2 * he a 0 + g 1 ^ 2 * he a 1 + e a 0 * e a 1 * g 0 * g 1 * hTwo
  fin_cases k <;> simp only [kappaCubic, cr, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk,
    Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons,
    Matrix.tail_cons]
  · linear_combination (e 1 0 * g 0 + e 1 1 * g 1) * hL2 2 + (e 2 0 * g 0 + e 2 1 * g 1) * hL2 1 +
      (e 1 0 * e 2 0 * g 0 ^ 3 + e 1 1 * e 2 0 * g 0 ^ 2 * g 1 + e 1 1 * e 2 0 * g 0 * g 1 ^ 2 +
        e 1 1 * e 2 1 * g 1 ^ 3) * hTwo
  · linear_combination (e 0 0 * g 0 + e 0 1 * g 1) * hL2 2 + (e 2 0 * g 0 + e 2 1 * g 1) * hL2 0 +
      (e 0 0 * e 2 0 * g 0 ^ 3 + e 0 0 * e 2 1 * g 0 ^ 2 * g 1 + e 0 0 * e 2 1 * g 0 * g 1 ^ 2 +
        e 0 1 * e 2 1 * g 1 ^ 3) * hTwo
  · linear_combination (e 0 0 * g 0 + e 0 1 * g 1) * hL2 1 + (e 1 0 * g 0 + e 1 1 * g 1) * hL2 0 +
      (e 0 0 * e 1 0 * g 0 ^ 3 + e 0 1 * e 1 0 * g 0 ^ 2 * g 1 + e 0 1 * e 1 0 * g 0 * g 1 ^ 2 +
        e 0 1 * e 1 1 * g 1 ^ 3) * hTwo

/-- `L × L′ = δ·(E₀ × E₁)` for `L = g₀E₀ + g₁E₁`, `L′ = s₀E₀ + s₁E₁`, `δ = g₀s₁ − g₁s₀`. -/
theorem cr_binary (e : Fin 3 → Fin 2 → K) (g s : Fin 2 → K) (k : Fin 3) :
    cr (fun a => e a 0 * g 0 + e a 1 * g 1) (fun a => e a 0 * s 0 + e a 1 * s 1) k =
      (g 0 * s 1 - g 1 * s 0) * cr (fun a => e a 0) (fun a => e a 1) k := by
  fin_cases k <;> simp [cr] <;> ring

/-- `κ` is homogeneous of degree 3. -/
theorem kappaCubic_smul (c : K) (v : Fin 3 → K) (k : Fin 3) :
    kappaCubic (fun a => c * v a) k = c ^ 3 * kappaCubic v k := by
  fin_cases k <;> simp [kappaCubic] <;> ring

end Algebra

section Frame

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "emb" => algebraMap k (RatFunc k)

/-- **The frame for (NS).** For a binary frame `alg` and `Moves alg M` with `M` scaled, in
characteristic 2 there are `C` and `A` with `det C ≠ 0`, `det A ≠ 0`, `FrobY M C` and
`KappaRel M C A`. -/
theorem frame_kappa (hTwo : (2 : F) = 0) (hb : BinaryFrame alg) (hm : Moves alg M)
    (hs : Scaled M) :
    ∃ C A : Matrix (Fin 3) (Fin 3) F, C.det ≠ 0 ∧ A.det ≠ 0 ∧ FrobY M C ∧ KappaRel M C A := by
  classical
  obtain ⟨c, S, T, ν, hc, hS, hT, hα⟩ := hb
  let SF : Matrix (Fin 3) (Fin 3) F := S.map emb
  let N : Matrix (Fin 3) (Fin 3) F := SF.transpose
  have hSdet : SF.det ≠ 0 := by
    have : SF.det = emb S.det := by
      rw [RingHom.map_det]
      rfl
    rw [this]
    exact (map_ne_zero_iff _ (algebraMap k F).injective).mpr hS
  have hNdet : N.det ≠ 0 := by rwa [Matrix.det_transpose]
  -- The constants `g`, `T₁`, `γ`, `δ`.
  let g : Fin 2 → F := gRow T
  let s : Fin 2 → F := fun b => emb (T 1 b)
  have hδ : g 0 * s 1 - g 1 * s 0 ≠ 0 := by
    have hdet : g 0 * s 1 - g 1 * s 0 = emb T.det := by
      simp only [g, s, gRow, Matrix.det_fin_two, map_sub, map_mul]
      ring
    rw [hdet]
    exact (map_ne_zero_iff _ (algebraMap k F).injective).mpr hT
  have hγ : g 0 * g 1 * (g 0 + g 1) ≠ 0 := by
    rw [Matrix.det_fin_two] at hT
    have h0 : gRow T 0 ≠ 0 := lin_ne_zero (by
      by_contra hc
      push Not at hc
      apply hT
      rw [hc.1, hc.2]
      ring)
    have h1 : gRow T 1 ≠ 0 := lin_ne_zero (by
      by_contra hc
      push Not at hc
      apply hT
      rw [hc.1, hc.2]
      ring)
    have h2 : gRow T 0 + gRow T 1 ≠ 0 := by
      have he : gRow T 0 + gRow T 1 = emb (T 0 0 + T 0 1) + z k * emb (T 1 0 + T 1 1) := by
        simp only [gRow, map_add]
        ring
      rw [he]
      refine lin_ne_zero ?_
      by_contra hc
      push Not at hc
      apply hT
      have e1 : T 0 1 = -T 0 0 := by linear_combination hc.1
      have e2 : T 1 1 = -T 1 0 := by linear_combination hc.2
      rw [e1, e2]
      ring
    exact mul_ne_zero (mul_ne_zero h0 h1) h2
  refine ⟨N.adjugate, N.adjugate.transpose, ?_, ?_, ?_, ?_⟩
  · rw [Matrix.det_adjugate]
    exact pow_ne_zero _ hNdet
  · rw [Matrix.det_transpose, Matrix.det_adjugate]
    exact pow_ne_zero _ hNdet
  · -- `FrobY`, as in `frobY_of_moves`.
    intro t ht
    have hA (i : Fin 3) :
        shearedA alg i t = emb (ν t) * ∑ a, SF a i * ∑ b, emb (c t a b) * gRow T b := by
      simp only [shearedA, Acoeff, Bcoeff, aVec, bVec, hα, mul_unit_mul, SF, gRow,
        Matrix.map_apply, map_mul, map_sum]
      simp only [Fin.sum_univ_three, Fin.sum_univ_two]
      ring
    have hB (i : Fin 3) :
        Bcoeff alg i t = emb (ν t) * ∑ a, SF a i * ∑ b, emb (c t a b) * emb (T 1 b) := by
      simp only [Bcoeff, bVec, hα, mul_unit_mul, SF, Matrix.map_apply, map_mul, map_sum]
      simp only [Fin.sum_univ_three, Fin.sum_univ_two]
      ring
    have h0 := hm.a0_ne_zero t
    have hν : emb (ν t) ≠ 0 := by
      intro hz
      apply h0
      rw [hA, hz, zero_mul]
    have hrk : (coeffMat (M.alpha t)).rank = 1 := by
      rcases (scaled_basics_gen M hs).2.2.2.1 t with h | h
      · exact h
      · exact absurd (satzG_mem_Om.mpr h) ht
    obtain ⟨hc1, hc2⟩ := ((scaled_basics_gen M hs).2.2.2.2 t).mp hrk
    let β : F := bVec M 0 t
    have hba (i : Fin 3) : bVec M i t = β * aVec M i t := by
      fin_cases i
      · change bVec M 0 t = β * aVec M 0 t
        rw [show aVec M 0 t = 1 from hs t, mul_one]
      · have := hc1
        simp only [cVec, Pi.sub_apply, Pi.mul_apply] at this
        change bVec M 1 t = β * aVec M 1 t
        linear_combination this
      · have := hc2
        simp only [cVec, Pi.sub_apply, Pi.mul_apply] at this
        change bVec M 2 t = β * aVec M 2 t
        linear_combination this
    have hBA (i : Fin 3) : Bcoeff alg i t = β * shearedA alg i t := by
      have := hba i
      rw [hm.a_eq, hm.b_eq] at this
      field_simp at this
      linear_combination this
    let e : Fin 3 → Fin 2 → F := fun a b => emb (c t a b)
    let w : Fin 2 → F := fun b => emb (T 1 b) - β * gRow T b
    have he (a : Fin 3) (b : Fin 2) : e a b * e a b = e a b := by
      simp only [e, ← map_mul, hc]
    have hker (a : Fin 3) : e a 0 * w 0 + e a 1 * w 1 = 0 := by
      have hv : N.mulVec (fun a => ∑ b, e a b * w b) = 0 := by
        funext i
        have h1 := hBA i
        rw [hA, hB] at h1
        simp only [N, Matrix.mulVec, dotProduct, Matrix.transpose_apply, Pi.zero_apply, w, e]
        have h2 : emb (ν t) * ∑ a, SF a i * ∑ b, emb (c t a b) * (emb (T 1 b) - β * gRow T b) =
            0 := by
          simp only [Fin.sum_univ_three, Fin.sum_univ_two] at h1 ⊢
          linear_combination h1
        have h3 := (mul_eq_zero.mp h2).resolve_left hν
        rw [← h3]
      have := congrFun (Matrix.eq_zero_of_mulVec_eq_zero hNdet hv) a
      simpa [Fin.sum_univ_two] using this
    have hw : w ≠ 0 := by
      intro hw0
      have e0 := congrFun hw0 0
      have e1 := congrFun hw0 1
      simp only [w, Pi.zero_apply, sub_eq_zero] at e0 e1
      apply hT
      apply (algebraMap k F).injective
      rw [Matrix.det_fin_two, map_zero, map_sub, map_mul, map_mul]
      have hdet : gRow T 0 * emb (T 1 1) - gRow T 1 * emb (T 1 0) =
          emb (T 0 0) * emb (T 1 1) - emb (T 0 1) * emb (T 1 0) := by
        simp only [gRow]
        ring
      rw [← hdet, e0, e1]
      ring
    obtain ⟨γ, hγ'⟩ := binary_rank_one_sq hTwo e he (gRow T) w hw hker
    let L : Fin 3 → F := fun a => e a 0 * gRow T 0 + e a 1 * gRow T 1
    let lam : F := emb (ν t) * N.det / shearedA alg 0 t
    have hell (j : Fin 3) : ellV M N.adjugate j t = lam * L j := by
      have haL (i : Fin 3) : aVec M i t = emb (ν t) / shearedA alg 0 t * ∑ a, N i a * L a := by
        rw [hm.a_eq, hA]
        simp only [N, Matrix.transpose_apply, L, e, Fin.sum_univ_two]
        field_simp
        exact Finset.sum_congr rfl fun x _ => by ring
      have hadj : N.adjugate * N = N.det • (1 : Matrix (Fin 3) (Fin 3) F) := Matrix.adjugate_mul N
      have hent (a : Fin 3) : ∑ i, N.adjugate j i * N i a = if j = a then N.det else 0 := by
        have := congrFun (congrFun hadj j) a
        simp only [Matrix.mul_apply, Matrix.smul_apply, Matrix.one_apply, smul_eq_mul,
          mul_ite, mul_one, mul_zero] at this
        exact this
      simp only [ellV, haL]
      calc ∑ i, N.adjugate j i * (emb (ν t) / shearedA alg 0 t * ∑ a, N i a * L a)
          = emb (ν t) / shearedA alg 0 t * ∑ a, (∑ i, N.adjugate j i * N i a) * L a := by
            simp only [Finset.mul_sum, Finset.sum_mul]
            rw [Finset.sum_comm]
            exact Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun i _ => by ring
        _ = lam * L j := by
            simp only [hent, ite_mul, zero_mul, Finset.sum_ite_eq, Finset.mem_univ, ite_true, lam]
            ring
    refine ⟨lam * γ, fun j => ?_⟩
    rw [hell j]
    have := hγ' j
    change L j * L j = γ * L j at this
    calc lam * L j * (lam * L j) = lam * lam * (L j * L j) := by ring
      _ = lam * γ * (lam * L j) := by rw [this]; ring
  · -- `KappaRel`.
    intro t
    have hA (i : Fin 3) :
        shearedA alg i t = emb (ν t) * ∑ a, SF a i * ∑ b, emb (c t a b) * gRow T b := by
      simp only [shearedA, Acoeff, Bcoeff, aVec, bVec, hα, mul_unit_mul, SF, gRow,
        Matrix.map_apply, map_mul, map_sum]
      simp only [Fin.sum_univ_three, Fin.sum_univ_two]
      ring
    have hB (i : Fin 3) :
        Bcoeff alg i t = emb (ν t) * ∑ a, SF a i * ∑ b, emb (c t a b) * emb (T 1 b) := by
      simp only [Bcoeff, bVec, hα, mul_unit_mul, SF, Matrix.map_apply, map_mul, map_sum]
      simp only [Fin.sum_univ_three, Fin.sum_univ_two]
      ring
    have h0 := hm.a0_ne_zero t
    have hν : emb (ν t) ≠ 0 := by
      intro hz
      apply h0
      rw [hA, hz, zero_mul]
    let e : Fin 3 → Fin 2 → F := fun a b => emb (c t a b)
    have he (a : Fin 3) (b : Fin 2) : e a b * e a b = e a b := by
      simp only [e, ← map_mul, hc]
    let L : Fin 3 → F := fun a => e a 0 * g 0 + e a 1 * g 1
    let L' : Fin 3 → F := fun a => e a 0 * s 0 + e a 1 * s 1
    let μ : F := emb (ν t) / shearedA alg 0 t
    have hμ : μ ≠ 0 := div_ne_zero hν h0
    let lam : F := μ * N.det
    have hlam : lam ≠ 0 := mul_ne_zero hμ hNdet
    have haL (i : Fin 3) : aVec M i t = μ * N.mulVec L i := by
      rw [hm.a_eq, hA]
      simp only [μ, N, Matrix.mulVec, dotProduct, Matrix.transpose_apply, L, e, g,
        Fin.sum_univ_two]
      field_simp
      exact Finset.sum_congr rfl fun x _ => by ring
    have hbL (i : Fin 3) : bVec M i t = μ * N.mulVec L' i := by
      rw [hm.b_eq, hB]
      simp only [μ, N, Matrix.mulVec, dotProduct, Matrix.transpose_apply, L', e, s,
        Fin.sum_univ_two]
      field_simp
      exact Finset.sum_congr rfl fun x _ => by ring
    have hell (j : Fin 3) : ellV M N.adjugate j t = lam * L j := by
      have hadj : N.adjugate * N = N.det • (1 : Matrix (Fin 3) (Fin 3) F) := Matrix.adjugate_mul N
      have hent (a : Fin 3) : ∑ i, N.adjugate j i * N i a = if j = a then N.det else 0 := by
        have := congrFun (congrFun hadj j) a
        simp only [Matrix.mul_apply, Matrix.smul_apply, Matrix.one_apply, smul_eq_mul,
          mul_ite, mul_one, mul_zero] at this
        exact this
      simp only [ellV, haL, Matrix.mulVec, dotProduct]
      calc ∑ i, N.adjugate j i * (μ * ∑ a, N i a * L a)
          = μ * ∑ a, (∑ i, N.adjugate j i * N i a) * L a := by
            simp only [Finset.mul_sum, Finset.sum_mul]
            rw [Finset.sum_comm]
            exact Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun i _ => by ring
        _ = lam * L j := by
            simp only [hent, ite_mul, zero_mul, Finset.sum_ite_eq, Finset.mem_univ, ite_true, lam]
            ring
    -- `a × b = μ² adj(N)ᵀ (L × L′)`.
    have hab (i : Fin 3) : abCross M t i = μ ^ 2 * cr (N.mulVec L) (N.mulVec L') i := by
      have ha0 : aVec M 0 t = 1 := hs t
      have hab' : abCross M t i = cr (fun j => aVec M j t) (fun j => bVec M j t) i := by
        fin_cases i <;>
          simp [abCross, cr, omega12, cVec, Pi.sub_apply, Pi.mul_apply, ha0]
      rw [hab']
      simp only [haL, hbL]
      fin_cases i <;> simp [cr] <;> ring
    have hκ (j : Fin 3) : kappaCubic (ellAt M N.adjugate t) j = lam ^ 3 * (g 0 * g 1 * (g 0 + g 1) *
        cr (fun a => e a 0) (fun a => e a 1) j) := by
      have : ellAt M N.adjugate t = fun a => lam * L a := funext hell
      rw [this, kappaCubic_smul, kappa_binary hTwo e he g j]
    refine ⟨lam ^ 3 * (g 0 * g 1 * (g 0 + g 1)) / (μ ^ 2 * (g 0 * s 1 - g 1 * s 0)),
      div_ne_zero (mul_ne_zero (pow_ne_zero _ hlam) hγ) (mul_ne_zero (pow_ne_zero _ hμ) hδ),
      fun i => ?_⟩
    have hLL (j : Fin 3) : cr L L' j =
        (g 0 * s 1 - g 1 * s 0) * cr (fun a => e a 0) (fun a => e a 1) j := cr_binary e g s j
    rw [hab i, cr_mulVec]
    simp only [Matrix.transpose_apply, hκ, hLL]
    field_simp
    simp only [Finset.mul_sum, Finset.sum_mul]
    exact Finset.sum_congr rfl fun j _ => by ring

end Frame

end YangBounds.Slope.Binary

open YangBounds.Slope.Binary in
#print axioms cr_mulVec
open YangBounds.Slope.Binary in
#print axioms kappa_binary
open YangBounds.Slope.Binary in
#print axioms frame_kappa
