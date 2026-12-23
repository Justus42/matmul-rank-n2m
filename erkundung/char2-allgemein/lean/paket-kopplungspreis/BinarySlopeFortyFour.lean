module

public import YangBounds.BinaryRelationFrobenius

@[expose] public section

/-! # The slope 44/9 over `F₂`

Prose sources: `erkundung/char2-allgemein/chatgpt-f2-kopplungspreis-44-9.md`, §1 (identity (1)),
§2 (steps 1–3, (K)) and §5 (the `+1`); `erkundung/char2-allgemein/opus-gegenlesung-kopplungspreis.md`,
Teil 1, 1.2–1.5 and Teil 2, Punkt 1.

* `frobY_of_moves`: for a binary frame `alg` and its moving frame `M`, the matrix
  `C = adj(Sᵀ)` (with `S` from `BinaryFrame`) turns `a` into the original binary outer basis up
  to one scalar per index, `ℓ(t) = λ_t·L(t)` with `L_a(t) = Σ_b c_t(a,b) g_b`. Outside `Ω` the
  binary matrix `c_t` has a kernel vector `w ≠ 0` (`b = b₀ a` there), so `c_t` has a zero
  column or two equal columns, and `L_a(t)² = γ_t L_a(t)` for one `γ_t` (step 2 of §2).
* `binary_slope_length`: every algorithm with binary coefficients over a field with `2 = 0`
  satisfies `44 m ≤ 9 r`; with the zero-defect theorem `six_n_le_S` also `44 m + 1 ≤ 9 r` for
  `m ≥ 1` (`binary_slope_length_add_one`).
* Over `ZMod 2`: `slope_44_9_zmod_two` (every algorithm) and
  `lower_bound_slope_44_9_zmod_two` (the rank). -/

noncomputable section

namespace YangBounds.Slope.Binary

open S4BedingterAusschluss K327 Fam Module

universe u

section Frame

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "emb" => algebraMap k (RatFunc k)

/-- `e² = e` in a field gives `e = 0 ∨ e = 1`. -/
theorem eq_zero_or_one_of_mul_self {K : Type u} [Field K] {e : K} (h : e * e = e) :
    e = 0 ∨ e = 1 := by
  have : e * (e - 1) = 0 := by rw [mul_sub, h, mul_one, sub_self]
  rcases mul_eq_zero.mp this with h0 | h1
  · exact Or.inl h0
  · exact Or.inr (sub_eq_zero.mp h1)

/-- Binary columns with a common nonzero kernel vector: `L_a² = γ L_a` for
`L_a = e_{a0} g₀ + e_{a1} g₁`. -/
theorem binary_rank_one_sq {K : Type u} [Field K] (hTwo : (2 : K) = 0)
    (e : Fin 3 → Fin 2 → K) (he : ∀ a b, e a b * e a b = e a b) (g w : Fin 2 → K)
    (hw : w ≠ 0) (hker : ∀ a, e a 0 * w 0 + e a 1 * w 1 = 0) :
    ∃ γ : K, ∀ a, (e a 0 * g 0 + e a 1 * g 1) * (e a 0 * g 0 + e a 1 * g 1) =
      γ * (e a 0 * g 0 + e a 1 * g 1) := by
  have hsq (a : Fin 3) : (e a 0 * g 0 + e a 1 * g 1) * (e a 0 * g 0 + e a 1 * g 1) =
      e a 0 * g 0 * g 0 + e a 1 * g 1 * g 1 := by
    have h2 : (e a 0 * g 0 + e a 1 * g 1) * (e a 0 * g 0 + e a 1 * g 1) =
        (e a 0 * e a 0) * g 0 * g 0 + (e a 1 * e a 1) * g 1 * g 1 +
          2 * (e a 0 * g 0 * e a 1 * g 1) := by ring
    rw [h2, hTwo, he, he]
    ring
  by_cases hw0 : w 0 = 0
  · have hw1 : w 1 ≠ 0 := by
      intro hw1
      apply hw
      funext b
      fin_cases b
      · exact hw0
      · exact hw1
    have he1 (a : Fin 3) : e a 1 = 0 := by
      have := hker a
      rw [hw0, mul_zero, zero_add] at this
      exact (mul_eq_zero.mp this).resolve_right hw1
    refine ⟨g 0, fun a => ?_⟩
    rw [hsq, he1 a]
    ring
  · by_cases hw1 : w 1 = 0
    · have he0 (a : Fin 3) : e a 0 = 0 := by
        have := hker a
        rw [hw1, mul_zero, add_zero] at this
        exact (mul_eq_zero.mp this).resolve_right hw0
      refine ⟨g 1, fun a => ?_⟩
      rw [hsq, he0 a]
      ring
    · have heq (a : Fin 3) : e a 0 = e a 1 := by
        have hk := hker a
        rcases eq_zero_or_one_of_mul_self (he a 0) with h0 | h0 <;>
          rcases eq_zero_or_one_of_mul_self (he a 1) with h1 | h1
        · rw [h0, h1]
        · rw [h0, h1] at hk
          simp at hk
          exact absurd hk hw1
        · rw [h0, h1] at hk
          simp at hk
          exact absurd hk hw0
        · rw [h0, h1]
      refine ⟨g 0 + g 1, fun a => ?_⟩
      rw [hsq, heq a]
      linear_combination (-(e a 1 * g 0 * g 1)) * hTwo

/-- **(c) in the moving frame.** For a binary frame `alg` and `Moves alg M` with `M` scaled,
`C = adj(Sᵀ)` satisfies `FrobY M C` and `det C ≠ 0`. -/
theorem frobY_of_moves (hTwo : (2 : F) = 0) (hb : BinaryFrame alg) (hm : Moves alg M)
    (hs : Scaled M) : ∃ C : Matrix (Fin 3) (Fin 3) F, C.det ≠ 0 ∧ FrobY M C := by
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
  refine ⟨N.adjugate, ?_, ?_⟩
  · rw [Matrix.det_adjugate]
    exact pow_ne_zero _ hNdet
  intro t ht
  -- The two alpha columns of the frame in the binary coordinates.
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
  -- Outside `Ω`: `b = b₀ a`.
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
  -- The binary columns and the kernel vector `w = T₁ − β g`.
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
  obtain ⟨γ, hγ⟩ := binary_rank_one_sq hTwo e he (gRow T) w hw hker
  -- `ℓ(t) = λ L(t)` with `λ = ν det N / A₀`.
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
  have := hγ j
  change L j * L j = γ * L j at this
  calc lam * L j * (lam * L j) = lam * lam * (L j * L j) := by ring
    _ = lam * γ * (lam * L j) := by rw [this]; ring

/-- **`3n − m ≤ ρ_H ≤ u_S` in the moving frame** (§2, steps 1–3). -/
theorem three_n_le_m_add_uS_of_moves (hTwo : (2 : F) = 0) (hb : BinaryFrame alg)
    (hm : Moves alg M) (hs : Scaled M) :
    3 * n M ≤ (m : ℤ) + Brent.uS M := by
  obtain ⟨C, hC, hY⟩ := frobY_of_moves hTwo hb hm hs
  have h := three_n_le_m_add_uS hTwo hs (frobWitness_of_moves hTwo hb hm) hC hY
  unfold n
  exact_mod_cast h

end Frame

section Slope

/-- The profile arithmetic of (K): `3n ≤ m + u_S`, `u_S + ν ≤ d + q`, `q ≤ g + d`, DIM1, DIM2
and the nonnegativity of the defects give `44 m ≤ 9 r`. -/
private theorem slope_arith {m r x v g d e hStar n s uS nu q : ℤ}
    (hx : x = 5 * r - 24 * m) (hvDim : v = n - s)
    (hDIM1 : x = v + g + 2 * d + 2 * e + hStar)
    (hDIM2 : 5 * s = 3 * m - 8 * x + 10 * g + 15 * d + 15 * e + 5 * hStar)
    (hK : 3 * n ≤ m + uS) (hU : uS + nu ≤ d + q) (hq : q ≤ g + d) (hnu : 0 ≤ nu)
    (hg : 0 ≤ g) (hd : 0 ≤ d) (he : 0 ≤ e) : 44 * m ≤ 9 * r ∧ (1 ≤ d → 44 * m + 1 ≤ 9 * r) := by
  constructor <;> omega

/-- The `+1` at `d = 0`: `6n ≤ dim S = r − 3m − g` gives `19k ≤ 2m`. -/
private theorem slope_arith_zero {m r x v g d e hStar n s kp dimS : ℤ}
    (hm : 1 ≤ m) (hx : x = 5 * r - 24 * m) (hvDim : v = n - s)
    (hDIM1 : x = v + g + 2 * d + 2 * e + hStar)
    (hDIM2 : 5 * s = 3 * m - 8 * x + 10 * g + 15 * d + 15 * e + 5 * hStar)
    (hd : d = 0) (hKp : kp + 3 * m = r) (hgDef : g = kp - dimS) (hSix : 6 * n ≤ dimS)
    (hg : 0 ≤ g) (he : 0 ≤ e) : 44 * m + 1 ≤ 9 * r := by
  omega

variable {K : Type u} [Field K]

/-- **Steigung 44/9.** Over a field with `2 = 0`, every algorithm for `⟨3,2,m⟩` with binary
coefficients has length `r` with `44 m ≤ 9 r`. -/
theorem binary_slope_length (hTwo : (2 : K) = 0) {m r : ℕ}
    (alg0 : BilinearAlgorithm K 3 2 m r) (hbin : BinaryCoeffs alg0) : 44 * m ≤ 9 * r := by
  classical
  obtain ⟨r', hr', alg, M, hs, hf, hb, hm, hsM, hfM, hDH, hV0⟩ :=
    binary_moving_frame hTwo alg0 hbin
  have hTwo' : (2 : RatFunc (RatFunc K)) = 0 := two_eq_zero_ratFunc (two_eq_zero_ratFunc hTwo)
  have hK := three_n_le_m_add_uS_of_moves hTwo' hb hm hsM
  have hU := Brent.uS_add_nu_le hm hsM ![1, 0]
  have hq := Brent.qOm_le hsM
  obtain ⟨hDIM1, hDIM2⟩ := slope_dimension_identities M hsM
  obtain ⟨-, hg, hd, he, -⟩ := koszul_defects_nonneg M hsM
  have hx : x M = 5 * (r' : ℤ) - 24 * (m : ℤ) := rfl
  have hvDim : v M = n M - s M := rfl
  have hnu : (0 : ℤ) ≤ (Brent.nu M ![1, 0] : ℤ) := Int.natCast_nonneg _
  have := (slope_arith hx hvDim hDIM1 hDIM2 hK hU hq hnu hg hd he).1
  omega

/-- **Steigung 44/9 with `+1`.** With the zero-defect theorem `six_n_le_S`:
`44 m + 1 ≤ 9 r` for `m ≥ 1`. -/
theorem binary_slope_length_add_one (hTwo : (2 : K) = 0) {m r : ℕ} (hm1 : 1 ≤ m)
    (alg0 : BilinearAlgorithm K 3 2 m r) (hbin : BinaryCoeffs alg0) : 44 * m + 1 ≤ 9 * r := by
  classical
  obtain ⟨r', hr', alg, M, hs, hf, hb, hm, hsM, hfM, hDH, hV0⟩ :=
    binary_moving_frame hTwo alg0 hbin
  have hTwo' : (2 : RatFunc (RatFunc K)) = 0 := two_eq_zero_ratFunc (two_eq_zero_ratFunc hTwo)
  have hK := three_n_le_m_add_uS_of_moves hTwo' hb hm hsM
  have hU := Brent.uS_add_nu_le hm hsM ![1, 0]
  have hq := Brent.qOm_le hsM
  obtain ⟨hDIM1, hDIM2⟩ := slope_dimension_identities M hsM
  obtain ⟨-, hg, hd, he, -⟩ := koszul_defects_nonneg M hsM
  have hx : x M = 5 * (r' : ℤ) - 24 * (m : ℤ) := rfl
  have hvDim : v M = n M - s M := rfl
  have hnu : (0 : ℤ) ≤ (Brent.nu M ![1, 0] : ℤ) := Int.natCast_nonneg _
  have hpos := (slope_arith hx hvDim hDIM1 hDIM2 hK hU hq hnu hg hd he).2
  suffices h : 44 * (m : ℤ) + 1 ≤ 9 * (r' : ℤ) by omega
  rcases (show d M = 0 ∨ 1 ≤ d M by omega) with hd0 | hd1
  · have hSix := six_n_le_S hm hsM hfM hd0 hTwo' (frobWitness_of_moves hTwo' hb hm)
    have hKp := decomp_finrank_Kprime M
    have hKpZ : (finrank (RatFunc (RatFunc K)) (Kprime M) : ℤ) + 3 * (m : ℤ) = r' := by
      exact_mod_cast hKp
    have hgDef : g M = (finrank (RatFunc (RatFunc K)) (Kprime M) : ℤ) -
        (finrank (RatFunc (RatFunc K)) (subP1 M (Jspace M)) : ℤ) := rfl
    exact slope_arith_zero (by exact_mod_cast hm1) hx hvDim hDIM1 hDIM2 hd0 hKpZ hgDef hSix
      hg he
  · exact hpos hd1

/-- **Steigung 44/9 over `F₂`.** Every algorithm of length `r` for `⟨3,2,m⟩` over `ZMod 2`
satisfies `44 m ≤ 9 r`. -/
theorem slope_44_9_zmod_two {m r : ℕ} (alg : BilinearAlgorithm (ZMod 2) 3 2 m r) :
    44 * m ≤ 9 * r :=
  binary_slope_length (by decide) alg (binaryCoeffs_zmod_two alg)

/-- Over `ZMod 2`, for `m ≥ 1`: `44 m + 1 ≤ 9 r`. -/
theorem slope_44_9_add_one_zmod_two {m r : ℕ} (hm : 1 ≤ m)
    (alg : BilinearAlgorithm (ZMod 2) 3 2 m r) : 44 * m + 1 ≤ 9 * r :=
  binary_slope_length_add_one (by decide) hm alg (binaryCoeffs_zmod_two alg)

/-- **Main theorem.** `44 m ≤ 9 R_{F₂}(⟨3,2,m⟩)` for every `m`. -/
theorem lower_bound_slope_44_9_zmod_two (m : ℕ) :
    44 * m ≤ 9 * YangBounds.tensorRank (ZMod 2) 3 2 m := by
  obtain ⟨alg⟩ := tensorRank_attained (K := ZMod 2) (n := 3) (l := 2) (m := m)
  exact slope_44_9_zmod_two alg

/-- `44 m + 1 ≤ 9 R_{F₂}(⟨3,2,m⟩)` for every `m ≥ 1`. -/
theorem lower_bound_slope_44_9_add_one_zmod_two {m : ℕ} (hm : 1 ≤ m) :
    44 * m + 1 ≤ 9 * YangBounds.tensorRank (ZMod 2) 3 2 m := by
  obtain ⟨alg⟩ := tensorRank_attained (K := ZMod 2) (n := 3) (l := 2) (m := m)
  exact slope_44_9_add_one_zmod_two hm alg

end Slope

end YangBounds.Slope.Binary

open YangBounds.Slope.Binary in
#print axioms frobY_of_moves
open YangBounds.Slope.Binary in
#print axioms three_n_le_m_add_uS_of_moves
open YangBounds.Slope.Binary in
#print axioms binary_slope_length
open YangBounds.Slope.Binary in
#print axioms binary_slope_length_add_one
open YangBounds.Slope.Binary in
#print axioms slope_44_9_zmod_two
open YangBounds.Slope.Binary in
#print axioms slope_44_9_add_one_zmod_two
open YangBounds.Slope.Binary in
#print axioms lower_bound_slope_44_9_zmod_two
open YangBounds.Slope.Binary in
#print axioms lower_bound_slope_44_9_add_one_zmod_two
