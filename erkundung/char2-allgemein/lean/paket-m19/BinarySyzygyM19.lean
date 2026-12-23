module

public import YangBounds.BinaryDescentM19

@[expose] public section

/-! # The binary syzygy space in the tight profile (block 3, τ-part, reformulated)

Prose sources: `erkundung/moonshots/3213-fanokern/chatgpt-3213-modulprofil-13-5-ausschluss.md`,
§2 (binary completion); `erkundung/char2-allgemein/opus-lean-m19-abstieg.md`, §4, step 1.

Instead of the τ-system (1) of the prose we show that the whole syzygy space `J³₀` is the
solution space of a binary system. Write a triple of `J` in `ℓ`-coordinates as
`z'_j = q(Y_j)` with `Y ∈ (F^m)³` and put, at every index `t`,
`M_t(Y)_{bb'} = Σ_j c_t(j,b) G_t(Y)_{j, swp b'}` (a binary `2 × 2` matrix in `Y`).
With `ℓ = λ c u`, `ℓᵇ = λ c w`, `q δ = ⟨R, u⟩`, `π δ = ⟨R, w⟩` (`FrameData`):
* `Σ_j ℓ_j q(Y_j) · δ = λ · uᵀ M u` (the syzygy),
* `Σ_j ℓ_j π(Y_j) − Σ_j ℓᵇ_j q(Y_j) = λ/δ · (uᵀ M w − wᵀ M u)` (first Brent error),
* `Σ_j ℓᵇ_j π(Y_j) = λ/δ · wᵀ M w` (second Brent error),
* `Θ = Σ_j ℓᵇ_j q(Y_j) = λ/δ · wᵀ M u`.
Both Brent errors vanish on `J³₀` at zero defect (`zero_d_brentU`, `zero_d_brentQ`, main
tree). Since `u, w` is a basis, the three conditions say that `M_t(Y)` is alternating
(`alt_of_syz`), and conversely an alternating `M_t(Y)` gives the syzygy (`syz_of_alt`).
So `J³₀ ≅ ker (syzMat D)` over `F` with a binary matrix `syzMat D`, and
`Θ(z(Y))(t) = λ_t · M_t(Y)_{01}` with the binary functional `M_t(·)_{01}` (`theta_zOf`).

Consequences proved here:
* `finrank_syz`: `dim_{F₂} ker (syzMat D) = dim_F J³₀`;
* `ltf_indep`: if `Θ(J³₀) = F^Ω`, the binary functionals `M_t(·)_{01}`, `t ∈ Ω`, are
  independent on the binary kernel;
* `kos_mem`, `rowB_indep`, `kos_indep`: for a binary basis `B_ν` of `H` (`binary_basis_H`)
  the Koszul vectors lie in the binary kernel and are independent (`3n` of them);
* `eta_bin`, `kos_row`: on `Ω`, `G_t(B_ν) = η · c_t σ` and the Koszul row is `η (a × b)`;
* `BinTight`, `binTight_m19`: at `m = 19` all of this is a statement about binary data only;
* `rank_m19_of_binary`: if no binary data satisfy `BinTight`, then
  `94 ≤ tensorRank (ZMod 2) 3 2 19`. Whether that hypothesis holds is not shown here. -/

noncomputable section

namespace YangBounds.Slope.Binary

open S4BedingterAusschluss K327 Fam Module

universe u

section Syz

variable {F : Type u} [Field F] [Algebra (ZMod 2) F] {m r : ℕ}
variable {M : BilinearAlgorithm F 3 2 m r} {C : Matrix (Fin 3) (Fin 3) F}

local notation "β" => algebraMap (ZMod 2) F

/-- `M_t(Y)_{bb'} = Σ_j c_t(j,b) G_t(Y)_{j, swp b'}`. -/
def Mt (D : FrameData M C) (t : Fin r) (Y : Fin 3 × Fin m → F) (b b' : Fin 2) : F :=
  ∑ j, β (D.c t j b) * Gt D t Y j (swp b')

/-- The bilinear form `xᵀ M_t(Y) y`. -/
def Sxy (D : FrameData M C) (t : Fin r) (Y : Fin 3 × Fin m → F) (x y : Fin 2 → F) : F :=
  ∑ b, ∑ b', x b * y b' * Mt D t Y b b'

/-- `M_t(Y)` is alternating. -/
def Alt (D : FrameData M C) (t : Fin r) (Y : Fin 3 × Fin m → F) : Prop :=
  Mt D t Y 0 0 = 0 ∧ Mt D t Y 1 1 = 0 ∧ Mt D t Y 0 1 = Mt D t Y 1 0

theorem Sxy_expand (D : FrameData M C) (t : Fin r) (Y : Fin 3 × Fin m → F) (x y : Fin 2 → F) :
    Sxy D t Y x y = x 0 * y 0 * Mt D t Y 0 0 + x 0 * y 1 * Mt D t Y 0 1 +
      x 1 * y 0 * Mt D t Y 1 0 + x 1 * y 1 * Mt D t Y 1 1 := by
  simp only [Sxy, Fin.sum_univ_two]
  ring

/-- `Σ_j (Σ_b c(j,b) x_b) ⟨G_j, y⟩ = xᵀ M y`, the common shape of the four identities. -/
theorem sum_pair (D : FrameData M C) (t : Fin r) (Y : Fin 3 × Fin m → F) (x y : Fin 2 → F) :
    ∑ j, (∑ b, β (D.c t j b) * x b) * (Gt D t Y j 0 * y 1 + Gt D t Y j 1 * y 0) =
      Sxy D t Y x y := by
  simp only [Sxy, Mt, Fin.sum_univ_two, swp, Fin.isValue, ite_true,
    show (1 : Fin 2) ≠ 0 from by decide, ite_false, Finset.mul_sum, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun j _ => ?_
  ring

/-- **The syzygy.** `Σ_j ℓ_j q(Y_j) · δ = λ · uᵀ M u`. -/
theorem sum_ell_jv (D : FrameData M C) (Y : Fin 3 × Fin m → F) (t : Fin r) :
    (∑ j, ellV M C j t * jv M (row Y j) t) * dlt D.u D.w = D.lam t * Sxy D t Y D.u D.u := by
  rw [Finset.sum_mul, ← sum_pair, Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [mul_assoc, jv_row_mul, D.hell]
  ring

/-- `Θ`: `Σ_j ℓᵇ_j q(Y_j) · δ = λ · wᵀ M u`. -/
theorem sum_ellb_jv (D : FrameData M C) (Y : Fin 3 × Fin m → F) (t : Fin r) :
    (∑ j, ellbV M C j t * jv M (row Y j) t) * dlt D.u D.w = D.lam t * Sxy D t Y D.w D.u := by
  rw [Finset.sum_mul, ← sum_pair, Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [mul_assoc, jv_row_mul, D.hellb]
  ring

/-- `Σ_j ℓ_j π(Y_j) · δ = λ · uᵀ M w`. -/
theorem sum_ell_piv (D : FrameData M C) (Y : Fin 3 × Fin m → F) (t : Fin r) :
    (∑ j, ellV M C j t * piv M (row Y j) t) * dlt D.u D.w = D.lam t * Sxy D t Y D.u D.w := by
  rw [Finset.sum_mul, ← sum_pair, Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [mul_assoc, piv_row_mul, D.hell]
  ring

/-- `Σ_j ℓᵇ_j π(Y_j) · δ = λ · wᵀ M w`. -/
theorem sum_ellb_piv (D : FrameData M C) (Y : Fin 3 × Fin m → F) (t : Fin r) :
    (∑ j, ellbV M C j t * piv M (row Y j) t) * dlt D.u D.w = D.lam t * Sxy D t Y D.w D.w := by
  rw [Finset.sum_mul, ← sum_pair, Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [mul_assoc, piv_row_mul, D.hellb]
  ring

/-- **Alternating from the three identities.** If `uᵀMu = 0`, `wᵀMw = 0` and `uᵀMw = wᵀMu`
for a basis `u, w` (characteristic 2), then `M` is alternating. -/
theorem alt_of_forms (hTwo : (2 : F) = 0) (D : FrameData M C) (t : Fin r)
    (Y : Fin 3 × Fin m → F) (huu : Sxy D t Y D.u D.u = 0) (hww : Sxy D t Y D.w D.w = 0)
    (huw : Sxy D t Y D.u D.w = Sxy D t Y D.w D.u) : Alt D t Y := by
  rw [Sxy_expand] at huu hww huw
  rw [Sxy_expand] at huw
  have hδ := D.hδ
  simp only [dlt] at hδ
  set A := Mt D t Y 0 0
  set B := Mt D t Y 0 1
  set B' := Mt D t Y 1 0
  set E := Mt D t Y 1 1
  set u0 := D.u 0
  set u1 := D.u 1
  set w0 := D.w 0
  set w1 := D.w 1
  have hB : (B - B') * (u0 * w1 + u1 * w0) = 0 := by
    linear_combination huw + ((B - B') * u1 * w0) * hTwo
  have hB' : B = B' := sub_eq_zero.mp ((mul_eq_zero.mp hB).resolve_right hδ)
  have hA : A * (u0 * w1 + u1 * w0) ^ 2 = 0 := by
    linear_combination w1 ^ 2 * huu - u1 ^ 2 * hww +
      (u1 ^ 2 * w0 * w1 - u0 * u1 * w1 ^ 2) * hB' +
      (A * (u0 * u1 * w0 * w1 + u1 ^ 2 * w0 ^ 2) + B' * (u1 ^ 2 * w0 * w1 - u0 * u1 * w1 ^ 2)) *
        hTwo
  have hE : E * (u0 * w1 + u1 * w0) ^ 2 = 0 := by
    linear_combination w0 ^ 2 * huu - u0 ^ 2 * hww +
      (u0 ^ 2 * w0 * w1 - u0 * u1 * w0 ^ 2) * hB' +
      (E * (u0 * u1 * w0 * w1 + u0 ^ 2 * w1 ^ 2) + B' * (u0 ^ 2 * w0 * w1 - u0 * u1 * w0 ^ 2)) *
        hTwo
  have hδ2 : (u0 * w1 + u1 * w0) ^ 2 ≠ 0 := pow_ne_zero 2 hδ
  exact ⟨(mul_eq_zero.mp hA).resolve_right hδ2, (mul_eq_zero.mp hE).resolve_right hδ2, hB'⟩

/-- An alternating `M` has `uᵀMu = 0`. -/
theorem uu_of_alt (hTwo : (2 : F) = 0) (D : FrameData M C) (t : Fin r) (Y : Fin 3 × Fin m → F)
    (h : Alt D t Y) (x : Fin 2 → F) : Sxy D t Y x x = 0 := by
  obtain ⟨h0, h1, h01⟩ := h
  rw [Sxy_expand, h0, h1, h01]
  linear_combination (x 0 * x 1 * Mt D t Y 1 0) * hTwo

/-- An alternating `M` has `wᵀMu = δ · M₀₁`. -/
theorem wu_of_alt (D : FrameData M C) (t : Fin r) (Y : Fin 3 × Fin m → F) (h : Alt D t Y) :
    Sxy D t Y D.w D.u = Mt D t Y 0 1 * dlt D.u D.w := by
  obtain ⟨h0, h1, h01⟩ := h
  rw [Sxy_expand, h0, h1, ← h01, dlt]
  ring

/-! ### The binary matrix -/

/-- The binary system of `J³₀`: rows `(t,0)`: `M₀₀`, `(t,1)`: `M₁₁`, `(t,2)`: `M₀₁ + M₁₀`. -/
def syzMat (D : FrameData M C) : Matrix (Fin r × Fin 3) (Fin 3 × Fin m) (ZMod 2) :=
  fun x y =>
    if x.2 = 0 then D.c x.1 y.1 0 * D.e x.1 1 y.2
    else if x.2 = 1 then D.c x.1 y.1 1 * D.e x.1 0 y.2
    else D.c x.1 y.1 0 * D.e x.1 0 y.2 + D.c x.1 y.1 1 * D.e x.1 1 y.2

/-- `Σ_y β(c(y₁) e(y₂)) Y(y) = Σ_j c(j) G_j`. -/
theorem sum_ce (D : FrameData M C) (t : Fin r) (b b' : Fin 2) (Y : Fin 3 × Fin m → F) :
    ∑ y : Fin 3 × Fin m, β (D.c t y.1 b * D.e t b' y.2) * Y y =
      ∑ j, β (D.c t j b) * Gt D t Y j b' := by
  rw [Fintype.sum_prod_type]
  refine Finset.sum_congr rfl fun j _ => ?_
  simp only [Gt, Finset.mul_sum, map_mul]
  exact Finset.sum_congr rfl fun k _ => by ring

theorem syzMat_mulVec (D : FrameData M C) (Y : Fin 3 × Fin m → F) (t : Fin r) :
    ((syzMat D).map β).mulVec Y (t, 0) = Mt D t Y 0 0 ∧
      ((syzMat D).map β).mulVec Y (t, 1) = Mt D t Y 1 1 ∧
      ((syzMat D).map β).mulVec Y (t, 2) = Mt D t Y 0 1 + Mt D t Y 1 0 := by
  simp only [Matrix.mulVec, dotProduct, Matrix.map_apply, syzMat]
  refine ⟨?_, ?_, ?_⟩
  · simp only [ite_true]
    rw [sum_ce]
    rfl
  · simp only [show (1 : Fin 3) ≠ 0 from by decide, ite_false, ite_true]
    rw [sum_ce]
    rfl
  · simp only [show (2 : Fin 3) ≠ 0 from by decide, show (2 : Fin 3) ≠ 1 from by decide,
      ite_false, map_add, add_mul, Finset.sum_add_distrib]
    rw [sum_ce, sum_ce]
    rfl

theorem syzMat_iff (hTwo : (2 : F) = 0) (D : FrameData M C) (Y : Fin 3 × Fin m → F) :
    ((syzMat D).map β).mulVec Y = 0 ↔ ∀ t, Alt D t Y := by
  have hneg (x : F) : -x = x := by
    have : x + x = 0 := by rw [← two_mul, hTwo, zero_mul]
    exact neg_eq_of_add_eq_zero_left this
  constructor
  · intro h t
    obtain ⟨e0, e1, e2⟩ := syzMat_mulVec D Y t
    rw [h, Pi.zero_apply] at e0 e1 e2
    refine ⟨e0.symm, e1.symm, ?_⟩
    have := eq_neg_of_add_eq_zero_left e2.symm
    rw [this, hneg]
  · intro h
    funext ⟨t, κ⟩
    obtain ⟨e0, e1, e2⟩ := syzMat_mulVec D Y t
    obtain ⟨h0, h1, h01⟩ := h t
    fin_cases κ
    · exact e0.trans h0
    · exact e1.trans h1
    · simp only [Fin.reduceFinMk, Pi.zero_apply]
      rw [e2, h01]
      linear_combination Mt D t Y 1 0 * hTwo

/-! ### The syzygy in `a`-coordinates -/

/-- `z(Y)_i = Σ_j C_{ji} q(Y_j)`: the triple in `a`-coordinates. -/
def zOf (M : BilinearAlgorithm F 3 2 m r) (C : Matrix (Fin 3) (Fin 3) F)
    (Y : Fin 3 × Fin m → F) : Fin 3 → Fin r → F :=
  fun i => ∑ j, C j i • jv M (row Y j)

omit [Algebra (ZMod 2) F] in
theorem zOf_mem_J (Y : Fin 3 × Fin m → F) (i : Fin 3) :
    zOf M C Y i ∈ S4BedingterAusschluss.Jspace M := by
  rw [zOf, ← jv_sum_smul (fun j => C j i) (row Y)]
  exact jv_mem_J _

omit [Algebra (ZMod 2) F] in
/-- `Σ_i aᵢ z(Y)_i = Σ_j ℓ_j q(Y_j)`. -/
theorem sum_a_zOf (Y : Fin 3 × Fin m → F) :
    ∑ i, aVec M i * zOf M C Y i = ∑ j, ellV M C j * jv M (row Y j) := by
  funext t
  simp only [zOf, Finset.sum_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul, ellV,
    Finset.mul_sum, Finset.sum_mul]
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => by ring

omit [Algebra (ZMod 2) F] in
/-- `Σ_i bᵢ z(Y)_i = Σ_j ℓᵇ_j q(Y_j)`. -/
theorem sum_b_zOf (Y : Fin 3 × Fin m → F) :
    ∑ i, bVec M i * zOf M C Y i = ∑ j, ellbV M C j * jv M (row Y j) := by
  funext t
  simp only [zOf, Finset.sum_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul, ellbV,
    Finset.mul_sum, Finset.sum_mul]
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => by ring

omit [Algebra (ZMod 2) F] in
theorem zOf_mem_J30 (hs : Scaled M) (Y : Fin 3 × Fin m → F)
    (hsyz : ∑ j, ellV M C j * jv M (row Y j) = 0) : zOf M C Y ∈ J30 M := by
  rw [mem_J30]
  refine ⟨zOf_mem_J Y, ?_⟩
  have h := sum_a_zOf (M := M) (C := C) Y
  rw [hsyz, Fin.sum_univ_three, decomp_aVec_zero M hs, one_mul] at h
  exact h

omit [Algebra (ZMod 2) F] in
theorem piSyzygy_zOf (Y : Fin 3 × Fin m → F) (hz : zOf M C Y ∈ J30 M) (i : Fin 3) :
    Brent.piSyzygy M i ⟨zOf M C Y, hz⟩ = ∑ j, C j i • piv M (row Y j) := by
  have hx : jv M (∑ j, C j i • row Y j) ∈ S4BedingterAusschluss.Jspace M := jv_mem_J _
  rw [piSyzygy_eq _ i hx (by rw [jv_sum_smul (fun j => C j i) (row Y)]; rfl),
    Fam3.piJ_eq M _ (∑ j, C j i • row Y j) rfl, piv_sum_smul]

omit [Algebra (ZMod 2) F] in
/-- The two Brent errors of `z(Y)` in `ℓ`-coordinates. -/
theorem brent_zOf (Y : Fin 3 × Fin m → F) (hz : zOf M C Y ∈ J30 M) :
    Brent.brentU M ⟨zOf M C Y, hz⟩ =
        ∑ j, ellV M C j * piv M (row Y j) - ∑ j, ellbV M C j * jv M (row Y j) ∧
      Brent.brentQ M ⟨zOf M C Y, hz⟩ = ∑ j, ellbV M C j * piv M (row Y j) := by
  have e1 : ∀ (v : Fin 3 → Fin r → F) (x : Fin 3 → Fin r → F),
      ∑ i, v i * ∑ j, C j i • x j = ∑ j, (∑ i, C j i • v i) * x j := by
    intro v x
    simp only [Finset.mul_sum, Finset.sum_mul]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => by
      funext t; simp only [Pi.mul_apply, Pi.smul_apply, smul_eq_mul]; ring
  have ha : ∀ j, ∑ i, C j i • aVec M i = ellV M C j := fun j => by
    funext t; simp [ellV, Finset.sum_apply]
  have hb : ∀ j, ∑ i, C j i • bVec M i = ellbV M C j := fun j => by
    funext t; simp [ellbV, Finset.sum_apply]
  refine ⟨?_, ?_⟩
  · rw [Brent.brentU_apply, Theta_apply]
    simp only [piSyzygy_zOf Y hz]
    rw [e1, show (fun i => bVec M i * zOf M C Y i) = fun i => bVec M i * zOf M C Y i from rfl,
      sum_b_zOf]
    simp only [ha]
  · rw [Brent.brentQ_apply]
    simp only [piSyzygy_zOf Y hz]
    rw [e1]
    simp only [hb]

/-- **Syzygy ⇒ alternating** (both Brent errors vanish on `J³₀`). -/
theorem alt_of_syz (hTwo : (2 : F) = 0) (hs : Scaled M) (D : FrameData M C)
    (hU : Brent.brentU M = 0) (hQ : Brent.brentQ M = 0) (Y : Fin 3 × Fin m → F)
    (hsyz : ∑ j, ellV M C j * jv M (row Y j) = 0) (t : Fin r) : Alt D t Y := by
  have hz := zOf_mem_J30 hs Y hsyz
  obtain ⟨eU, eQ⟩ := brent_zOf Y hz
  rw [hU, LinearMap.zero_apply] at eU
  rw [hQ, LinearMap.zero_apply] at eQ
  have hl := D.hlam t
  have h1 := sum_ell_jv D Y t
  have h2 := sum_ellb_jv D Y t
  have h3 := sum_ell_piv D Y t
  have h4 := sum_ellb_piv D Y t
  have s1 : ∑ j, ellV M C j t * jv M (row Y j) t = 0 := by
    have := congrFun hsyz t
    simpa [Finset.sum_apply] using this
  have s2 : ∑ j, ellV M C j t * piv M (row Y j) t = ∑ j, ellbV M C j t * jv M (row Y j) t := by
    have := congrFun eU t
    simp only [Pi.zero_apply, Pi.sub_apply, Finset.sum_apply, Pi.mul_apply] at this
    exact (sub_eq_zero.mp this.symm)
  have s4 : ∑ j, ellbV M C j t * piv M (row Y j) t = 0 := by
    have := congrFun eQ t
    simpa [Finset.sum_apply] using this.symm
  rw [s1, zero_mul] at h1
  rw [s4, zero_mul] at h4
  rw [s2, h2] at h3
  apply alt_of_forms hTwo D t Y
  · exact (mul_eq_zero.mp h1.symm).resolve_left hl
  · exact (mul_eq_zero.mp h4.symm).resolve_left hl
  · exact (mul_left_cancel₀ hl h3).symm

/-- **Alternating ⇒ syzygy.** -/
theorem syz_of_alt (hTwo : (2 : F) = 0) (D : FrameData M C) (Y : Fin 3 × Fin m → F)
    (h : ∀ t, Alt D t Y) : ∑ j, ellV M C j * jv M (row Y j) = 0 := by
  funext t
  have h1 := sum_ell_jv D Y t
  rw [uu_of_alt hTwo D t Y (h t), mul_zero] at h1
  simpa [Finset.sum_apply] using (mul_eq_zero.mp h1).resolve_right D.hδ

/-- **`Θ` at `t`.** For a syzygy, `Θ(z(Y))(t) = λ_t · M_t(Y)₀₁`. -/
theorem theta_zOf (D : FrameData M C) (Y : Fin 3 × Fin m → F) (t : Fin r) (h : Alt D t Y) :
    Theta M (zOf M C Y) t = D.lam t * Mt D t Y 0 1 := by
  have h2 := sum_ellb_jv D Y t
  rw [wu_of_alt D t Y h] at h2
  rw [Theta_apply, sum_b_zOf]
  simp only [Finset.sum_apply, Pi.mul_apply]
  apply mul_right_cancel₀ D.hδ
  rw [h2]
  ring

/-! ### `J³₀` as a binary kernel -/

/-- The binary functional `Y ↦ M_t(Y)₀₁`. -/
def ltf (D : FrameData M C) (t : Fin r) : Fin 3 × Fin m → ZMod 2 :=
  fun y => D.c t y.1 0 * D.e t 0 y.2

theorem Mt01_eq (D : FrameData M C) (t : Fin r) (Y : Fin 3 × Fin m → F) :
    Mt D t Y 0 1 = ∑ y, β (ltf D t y) * Y y := by
  show _ = ∑ y : Fin 3 × Fin m, β (D.c t y.1 0 * D.e t 0 y.2) * Y y
  rw [sum_ce]
  rfl

theorem Mt01_bc (D : FrameData M C) (t : Fin r) (Y : Fin 3 × Fin m → ZMod 2) :
    Mt D t (Descent.bc Y) 0 1 = β (ltf D t ⬝ᵥ Y) := by
  rw [Mt01_eq, dotProduct, map_sum]
  exact Finset.sum_congr rfl fun y _ => by rw [map_mul]; rfl

omit [Algebra (ZMod 2) F] in
theorem zOf_eq_zero (hC : C.det ≠ 0) (Y : Fin 3 × Fin m → F) (h : zOf M C Y = 0) : Y = 0 := by
  let X : Matrix (Fin 3) (Fin m) F := fun j k => Y (j, k)
  have hX : C.transpose * X = 0 := by
    have hrow (i : Fin 3) : ∑ j, C j i • row Y j = 0 := by
      apply Fam3.jL_injective M
      rw [map_zero, Fam3.jL_apply, jv_sum_smul (fun j => C j i) (row Y)]
      exact congrFun h i
    ext i k
    have := congrFun (hrow i) k
    show ∑ j, C.transpose i j * X j k = 0
    simpa [Matrix.transpose_apply, X, row, Finset.sum_apply] using this
  have hCt : IsUnit C.transpose.det := by
    rw [Matrix.det_transpose]
    exact isUnit_iff_ne_zero.mpr hC
  have hX0 : X = 0 := by
    have := congrArg (fun A => C.transpose⁻¹ * A) hX
    simpa [← Matrix.mul_assoc, Matrix.nonsing_inv_mul _ hCt] using this
  funext ⟨j, k⟩
  exact congrFun (congrFun hX0 j) k

omit [Algebra (ZMod 2) F] in
theorem exists_zOf (hs : Scaled M) (hC : C.det ≠ 0) {z : Fin 3 → Fin r → F} (hz : z ∈ J30 M) :
    ∃ Y : Fin 3 × Fin m → F, zOf M C Y = z ∧ ∑ j, ellV M C j * jv M (row Y j) = 0 := by
  rw [mem_J30] at hz
  obtain ⟨hJ, hsyz⟩ := hz
  have hy (i : Fin 3) : ∃ y : Fin m → F, jv M y = z i := by
    have := hJ i
    rw [← Fam3.range_jL] at this
    obtain ⟨y, hy⟩ := this
    exact ⟨y, by rw [← Fam3.jL_apply, hy]⟩
  choose y hy using hy
  let Y : Fin 3 × Fin m → F := fun x => ∑ i, C⁻¹ i x.1 * y i x.2
  have hCi : C⁻¹ * C = 1 := Matrix.nonsing_inv_mul C (isUnit_iff_ne_zero.mpr hC)
  have hz' : zOf M C Y = z := by
    funext i
    rw [zOf, ← jv_sum_smul (fun j => C j i) (row Y)]
    have : (∑ j, C j i • row Y j) = y i := by
      funext k
      simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, row, Y, Finset.mul_sum]
      rw [Finset.sum_comm]
      have e (i' : Fin 3) : ∑ j, C j i * (C⁻¹ i' j * y i' k) = (C⁻¹ * C) i' i * y i' k := by
        rw [Matrix.mul_apply, Finset.sum_mul]
        exact Finset.sum_congr rfl fun j _ => by ring
      simp only [e, hCi, Matrix.one_apply, ite_mul, one_mul, zero_mul, Finset.sum_ite_eq',
        Finset.mem_univ, ite_true]
    rw [this, hy]
  refine ⟨Y, hz', ?_⟩
  rw [← sum_a_zOf, hz', Fin.sum_univ_three, decomp_aVec_zero M hs, one_mul]
  exact hsyz

/-- `zOf` as a linear map. -/
def zOfL (M : BilinearAlgorithm F 3 2 m r) (C : Matrix (Fin 3) (Fin 3) F) :
    (Fin 3 × Fin m → F) →ₗ[F] (Fin 3 → Fin r → F) where
  toFun := zOf M C
  map_add' Y Y' := by
    funext i
    simp only [zOf, Pi.add_apply]
    rw [← jv_sum_smul (fun j => C j i) (row (Y + Y')), ← jv_sum_smul (fun j => C j i) (row Y),
      ← jv_sum_smul (fun j => C j i) (row Y'), ← Fam3.jL_apply, ← Fam3.jL_apply,
      ← Fam3.jL_apply, ← map_add]
    congr 1
    funext k
    simp [row, mul_add, Finset.sum_add_distrib]
  map_smul' a Y := by
    funext i
    simp only [zOf, Pi.smul_apply, RingHom.id_apply]
    rw [← jv_sum_smul (fun j => C j i) (row (a • Y)), ← jv_sum_smul (fun j => C j i) (row Y),
      ← Fam3.jL_apply, ← Fam3.jL_apply, ← map_smul]
    congr 1
    funext k
    simp [row, Finset.mul_sum]
    exact Finset.sum_congr rfl fun j _ => by ring

/-- The `F`-kernel of the binary system. -/
abbrev Vsyz (D : FrameData M C) : Submodule F (Fin 3 × Fin m → F) :=
  LinearMap.ker ((syzMat D).map β).mulVecLin

theorem mem_Vsyz (hTwo : (2 : F) = 0) (hs : Scaled M) (D : FrameData M C)
    (hU : Brent.brentU M = 0) (hQ : Brent.brentQ M = 0) (Y : Fin 3 × Fin m → F) :
    Y ∈ Vsyz D ↔ ∑ j, ellV M C j * jv M (row Y j) = 0 := by
  rw [LinearMap.mem_ker, Matrix.mulVecLin_apply, syzMat_iff hTwo]
  exact ⟨syz_of_alt hTwo D Y, alt_of_syz hTwo hs D hU hQ Y⟩

/-- **`J³₀ ≅ ker(syzMat)`**, and the binary kernel has the same dimension. -/
theorem finrank_syz (hTwo : (2 : F) = 0) (hs : Scaled M) (hC : C.det ≠ 0) (D : FrameData M C)
    (hU : Brent.brentU M = 0) (hQ : Brent.brentQ M = 0) :
    finrank (ZMod 2) (LinearMap.ker (syzMat D).mulVecLin) = finrank F (J30 M) := by
  rw [← Descent.finrank_ker_map (L := F)]
  change finrank F (Vsyz D) = _
  let f : Vsyz D →ₗ[F] (Fin 3 → Fin r → F) := (zOfL M C).comp (Vsyz D).subtype
  have hf : Function.Injective f := by
    intro Y Y' he
    have : ((Y : Fin 3 × Fin m → F) - Y') = 0 := by
      apply zOf_eq_zero hC
      have : f (Y - Y') = 0 := by rw [map_sub, he, sub_self]
      exact this
    exact Subtype.ext (sub_eq_zero.mp this)
  have hrange : LinearMap.range f = J30 M := by
    apply le_antisymm
    · rintro _ ⟨Y, rfl⟩
      exact zOf_mem_J30 hs Y ((mem_Vsyz hTwo hs D hU hQ Y).mp Y.2)
    · intro z hz
      obtain ⟨Y, hY, hsyz⟩ := exists_zOf hs hC hz
      exact ⟨⟨Y, (mem_Vsyz hTwo hs D hU hQ Y).mpr hsyz⟩, hY⟩
  rw [← hrange, LinearMap.finrank_range_of_inj hf]

/-- **The functionals `M_t(·)₀₁`, `t ∈ Ω`, are independent on the binary kernel.** This is
`Θ(J³₀) = F^Ω`, transported along `Θ(z(Y))(t) = λ_t M_t(Y)₀₁`. -/
theorem ltf_indep (hTwo : (2 : F) = 0) (hs : Scaled M) (hC : C.det ≠ 0) (D : FrameData M C)
    (hU : Brent.brentU M = 0) (hQ : Brent.brentQ M = 0)
    (hΘ : (J30 M).map (Theta M) = KOn (Om M)) (κ : Fin r → ZMod 2)
    (hκ : ∀ t, t ∉ Om M → κ t = 0)
    (h : ∀ Y ∈ LinearMap.ker (syzMat D).mulVecLin, ∑ t, κ t * (ltf D t ⬝ᵥ Y) = 0) : κ = 0 := by
  classical
  -- extend to the `F`-kernel
  have hF : ∀ Y ∈ Vsyz D, ∑ t, β (κ t) * Mt D t Y 0 1 = 0 := by
    intro Y hY
    rw [Vsyz, Descent.ker_map_eq_span] at hY
    induction hY using Submodule.span_induction with
    | mem x hx =>
      obtain ⟨Y₂, hY₂, rfl⟩ := hx
      simp only [Mt01_bc, ← map_mul, ← map_sum, h Y₂ hY₂, map_zero]
    | zero =>
      simp [Mt01_eq]
    | add x y _ _ hx hy =>
      simp only [Mt01_eq, Pi.add_apply, mul_add, Finset.sum_add_distrib] at hx hy ⊢
      rw [hx, hy, add_zero]
    | smul a x _ hx =>
      simp only [Mt01_eq, Pi.smul_apply, smul_eq_mul] at hx ⊢
      have : ∑ t, β (κ t) * ∑ y, β (ltf D t y) * (a * x y) =
          a * ∑ t, β (κ t) * ∑ y, β (ltf D t y) * x y := by
        simp only [Finset.mul_sum]
        exact Finset.sum_congr rfl fun t _ => Finset.sum_congr rfl fun y _ => by ring
      rw [this, hx, mul_zero]
  funext t0
  by_cases ht0 : t0 ∈ Om M
  · let v : Fin r → F := Pi.single t0 (D.lam t0)
    have hv : v ∈ KOn (Om M) := by
      rw [mem_KOn]
      intro t ht
      have : t ≠ t0 := fun e => ht (e ▸ ht0)
      simp [v, this]
    rw [← hΘ] at hv
    obtain ⟨z, hz, hzv⟩ := hv
    obtain ⟨Y, hY, hsyz⟩ := exists_zOf hs hC hz
    have hYV : Y ∈ Vsyz D := (mem_Vsyz hTwo hs D hU hQ Y).mpr hsyz
    have halt : ∀ t, Alt D t Y := alt_of_syz hTwo hs D hU hQ Y hsyz
    have hM : ∀ t, Mt D t Y 0 1 = if t = t0 then 1 else 0 := by
      intro t
      have e := theta_zOf D Y t (halt t)
      rw [hY, hzv] at e
      apply mul_left_cancel₀ (D.hlam t)
      rw [← e]
      by_cases htt : t = t0
      · subst htt; simp [v]
      · simp [v, htt]
    have := hF Y hYV
    simp only [hM, mul_ite, mul_one, mul_zero, Finset.sum_ite_eq', Finset.mem_univ,
      ite_true] at this
    have key : ∀ x : ZMod 2, β x = 0 → x = 0 := fun x hx =>
      (algebraMap (ZMod 2) F).injective (by rw [hx, map_zero])
    exact key _ this
  · exact hκ t0 ht0

end Syz

/-! ### Binary bookkeeping -/

section Bin

variable {F : Type u} [Field F] [Algebra (ZMod 2) F] {m r : ℕ}
variable {M : BilinearAlgorithm F 3 2 m r} {C : Matrix (Fin 3) (Fin 3) F}

local notation "β" => algebraMap (ZMod 2) F

/-- `G_t(Y)_{jb}` over `F₂`. -/
def G2 (D : FrameData M C) (t : Fin r) (Y : Fin 3 × Fin m → ZMod 2) (j : Fin 3) (b : Fin 2) :
    ZMod 2 :=
  ∑ k, D.e t b k * Y (j, k)

/-- `R_t(v)_b = Σ_k e_t(b,k) v_k` over `F₂`. -/
def R2 (D : FrameData M C) (t : Fin r) (v : Fin m → ZMod 2) (b : Fin 2) : ZMod 2 :=
  ∑ k, D.e t b k * v k

/-- `M_t(Y)_{bb'}` over `F₂`. -/
def Mt2 (D : FrameData M C) (t : Fin r) (Y : Fin 3 × Fin m → ZMod 2) (b b' : Fin 2) : ZMod 2 :=
  ∑ j, D.c t j b * G2 D t Y j (swp b')

theorem Gt_bc (D : FrameData M C) (t : Fin r) (Y : Fin 3 × Fin m → ZMod 2) (j : Fin 3)
    (b : Fin 2) : Gt D t (Descent.bc Y) j b = β (G2 D t Y j b) := by
  simp [Gt, G2, Descent.bc, map_sum]

theorem Mt_bc (D : FrameData M C) (t : Fin r) (Y : Fin 3 × Fin m → ZMod 2) (b b' : Fin 2) :
    Mt D t (Descent.bc Y) b b' = β (Mt2 D t Y b b') := by
  simp [Mt, Mt2, Gt_bc, map_sum]

theorem ltf_dot (D : FrameData M C) (t : Fin r) (Y : Fin 3 × Fin m → ZMod 2) :
    ltf D t ⬝ᵥ Y = Mt2 D t Y 0 1 := by
  apply (algebraMap (ZMod 2) F).injective
  rw [← Mt01_bc, Mt_bc]

theorem beta_inj {x y : ZMod 2} (h : β x = β y) : x = y := (algebraMap (ZMod 2) F).injective h

/-- The binary kernel: `M_t(Y)` alternating at every `t`. -/
theorem syzMat_bin_iff (hTwo : (2 : F) = 0) (D : FrameData M C) (Y : Fin 3 × Fin m → ZMod 2) :
    (syzMat D).mulVec Y = 0 ↔
      ∀ t, Mt2 D t Y 0 0 = 0 ∧ Mt2 D t Y 1 1 = 0 ∧ Mt2 D t Y 0 1 = Mt2 D t Y 1 0 := by
  have e : (syzMat D).mulVec Y = 0 ↔ ((syzMat D).map β).mulVec (Descent.bc Y) = 0 := by
    rw [Descent.mulVec_bc]
    constructor
    · intro h; rw [h, Descent.bc_zero]
    · intro h; exact Descent.bc_injective (h.trans Descent.bc_zero.symm)
  rw [e, syzMat_iff hTwo]
  refine forall_congr' fun t => ?_
  simp only [Alt, Mt_bc]
  constructor
  · rintro ⟨h0, h1, h2⟩
    exact ⟨beta_inj (F := F) (h0.trans (map_zero _).symm),
      beta_inj (F := F) (h1.trans (map_zero _).symm), beta_inj (F := F) h2⟩
  · rintro ⟨h0, h1, h2⟩
    exact ⟨by rw [h0, map_zero], by rw [h1, map_zero], by rw [h2]⟩

/-! ### Koszul generators -/

/-- The Koszul syzygy `ℓ × (e_j h)` in coordinates: row `j+1` is row `j+2` of `B`,
row `j+2` is row `j+1` of `B`, row `j` is zero (characteristic 2). -/
def kos (B : Fin 3 × Fin m → ZMod 2) (j : Fin 3) : Fin 3 × Fin m → ZMod 2 :=
  fun y => if y.1 = j + 1 then B (j + 2, y.2) else if y.1 = j + 2 then B (j + 1, y.2) else 0

theorem G2_kos (D : FrameData M C) (t : Fin r) (B : Fin 3 × Fin m → ZMod 2) (j l : Fin 3)
    (b : Fin 2) : G2 D t (kos B j) l b =
      if l = j + 1 then G2 D t B (j + 2) b else if l = j + 2 then G2 D t B (j + 1) b else 0 := by
  simp only [G2, kos]
  split_ifs <;> simp

omit [Algebra (ZMod 2) F] in
theorem jv_zero' : jv M (0 : Fin m → F) = 0 := by
  simp [jv]

theorem row_bc_kos (B : Fin 3 × Fin m → ZMod 2) (j l : Fin 3) :
    row (Descent.bc (kos B j) : Fin 3 × Fin m → F) l =
      if l = j + 1 then row (Descent.bc B) (j + 2)
      else if l = j + 2 then row (Descent.bc B) (j + 1) else 0 := by
  funext k
  simp only [row, Descent.bc, kos]
  split_ifs <;> first | rfl | simp

/-- **Koszul syzygies lie in the binary kernel.** -/
theorem kos_mem (hTwo : (2 : F) = 0) (hs : Scaled M) (hC : C.det ≠ 0) (D : FrameData M C)
    (hU : Brent.brentU M = 0) (hQ : Brent.brentQ M = 0) (B : Fin 3 × Fin m → ZMod 2)
    (hB : (sysMat D).mulVec B = 0) (j : Fin 3) : (syzMat D).mulVec (kos B j) = 0 := by
  have hBF : ((sysMat D).map β).mulVec (Descent.bc B) = 0 := by
    rw [Descent.mulVec_bc, hB, Descent.bc_zero]
  have he := jv_eq_of_sys hTwo hs hC D _ hBF
  have hTwo' : (2 : Fin r → F) = 0 := by
    funext t
    rw [Pi.ofNat_apply, hTwo, Pi.zero_apply]
  have hmem : (Descent.bc (kos B j) : Fin 3 × Fin m → F) ∈ Vsyz D := by
    rw [mem_Vsyz hTwo hs D hU hQ]
    simp only [row_bc_kos]
    fin_cases j <;>
    · simp only [Fin.sum_univ_three, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Fin.isValue,
        Fin.reduceAdd]
      simp only [Fin.isValue, show (0 : Fin 3) ≠ 1 from by decide,
        show (0 : Fin 3) ≠ 2 from by decide, show (1 : Fin 3) ≠ 2 from by decide,
        show (1 : Fin 3) ≠ 0 from by decide, show (2 : Fin 3) ≠ 0 from by decide,
        show (2 : Fin 3) ≠ 1 from by decide, ite_true, ite_false, jv_zero', mul_zero,
        zero_add, add_zero, he]
      first
      | linear_combination (ellV M C 1 * ellV M C 2 * hOf M C (Descent.bc B)) * hTwo'
      | linear_combination (ellV M C 0 * ellV M C 2 * hOf M C (Descent.bc B)) * hTwo'
      | linear_combination (ellV M C 0 * ellV M C 1 * hOf M C (Descent.bc B)) * hTwo'
  have := hmem
  rw [Vsyz, LinearMap.mem_ker, Matrix.mulVecLin_apply, Descent.mulVec_bc] at this
  exact Descent.bc_injective (this.trans Descent.bc_zero.symm)

theorem swp_zero : swp 0 = 1 := rfl
theorem swp_one : swp 1 = 0 := rfl

/-- **Binary `η` on `Ω`.** `G_t(B) = η · c_t σ`. -/
theorem eta_bin (hs : Scaled M) (hC : C.det ≠ 0) (D : FrameData M C)
    (B : Fin 3 × Fin m → ZMod 2) (hB : (sysMat D).mulVec B = 0) {t : Fin r} (ht : t ∈ Om M) :
    ∃ η : ZMod 2, ∀ l b, G2 D t B l b = η * D.c t l (swp b) := by
  obtain ⟨j0, hj0⟩ := ell_ne_zero hs hC t
  have hex : ∃ b, D.c t j0 b ≠ 0 := by
    by_contra hno
    push Not at hno
    apply hj0
    rw [D.hell]
    simp [hno]
  obtain ⟨b1, hb1⟩ := hex
  have hb1' : D.c t j0 (swp (swp b1)) = 1 := by
    rw [swp_swp]
    revert hb1
    generalize D.c t j0 b1 = x
    decide +revert
  refine ⟨G2 D t B j0 (swp b1), fun l b => ?_⟩
  have hBF : ((sysMat D).map β).mulVec (Descent.bc B) = 0 := by
    rw [Descent.mulVec_bc, hB, Descent.bc_zero]
  have := sys_om D (Descent.bc B) ht l j0 b (swp b1)
  rw [hBF, Pi.zero_apply, Gt_bc, Gt_bc, hb1', map_one, mul_one] at this
  apply beta_inj (F := F)
  rw [map_mul]
  linear_combination -this

/-- The cross product over `F₂`. -/
def crs (a b : Fin 3 → ZMod 2) (j : Fin 3) : ZMod 2 := a (j + 1) * b (j + 2) + a (j + 2) * b (j + 1)

/-- **The Koszul row** at `t ∈ Ω`: `M_t(kos(B,j))₀₁ = η · (a × b)_j`. -/
theorem kos_row (D : FrameData M C) (t : Fin r) (B : Fin 3 × Fin m → ZMod 2) (η : ZMod 2)
    (hG : ∀ l b, G2 D t B l b = η * D.c t l (swp b)) (j : Fin 3) :
    Mt2 D t (kos B j) 0 1 = η * crs (fun l => D.c t l 0) (fun l => D.c t l 1) j := by
  simp only [Mt2, G2_kos, swp_one, hG, swp_zero]
  fin_cases j <;> simp [Fin.sum_univ_three, crs] <;> ring

/-! ### The binary rows of the coordinates of `HP₁` -/

/-- The row `l` of `B` as a vector in `F₂^m`. -/
def rowB {n : ℕ} (B : Fin n → Fin 3 × Fin m → ZMod 2) (p : Fin n × Fin 3) : Fin m → ZMod 2 :=
  fun k => B p.1 (p.2, k)

/-- Injectivity of the linear evaluation `x ↦ x₀ + a₁x₁ + a₂x₂` on `H³`. -/
def LinInj (M : BilinearAlgorithm F 3 2 m r) : Prop :=
  ∀ x : Fin 3 → S8.f0N M,
    (x 0 : Fin r → F) + aVec M 1 * (x 1 : Fin r → F) + aVec M 2 * (x 2 : Fin r → F) = 0 → x = 0

omit [Algebra (ZMod 2) F] in
/-- The linear evaluation in `ℓ`-coordinates is injective. -/
theorem linEvalL_injective (hs : Scaled M) (hC : C.det ≠ 0)
    (hlin : LinInj M) (g : Fin 3 → S8.f0N M)
    (hg : ∑ l, ellV M C l * (g l : Fin r → F) = 0) : g = 0 := by
  let x : Fin 3 → S8.f0N M := fun a => ∑ l, C l a • g l
  have hx : (x 0 : Fin r → F) + aVec M 1 * (x 1 : Fin r → F) + aVec M 2 * (x 2 : Fin r → F) = 0 := by
    have e : ∑ a, aVec M a * (x a : Fin r → F) = ∑ l, ellV M C l * (g l : Fin r → F) := by
      funext t
      simp only [x, Finset.sum_apply, Pi.mul_apply, Submodule.coe_sum, Submodule.coe_smul,
        Pi.smul_apply, smul_eq_mul, ellV, Finset.mul_sum, Finset.sum_mul]
      rw [Finset.sum_comm]
      exact Finset.sum_congr rfl fun l _ => Finset.sum_congr rfl fun a _ => by ring
    rw [Fin.sum_univ_three, decomp_aVec_zero M hs, one_mul] at e
    rw [e, hg]
  have hx0 : x = 0 := hlin x hx
  have hCi : C * C⁻¹ = 1 := Matrix.mul_nonsing_inv C (isUnit_iff_ne_zero.mpr hC)
  funext l'
  have : g l' = ∑ a, C⁻¹ a l' • x a := by
    simp only [x, Finset.smul_sum, smul_smul]
    rw [Finset.sum_comm]
    have e (l : Fin 3) : ∑ a, (C⁻¹ a l' * C l a) • g l = (C * C⁻¹) l l' • g l := by
      rw [Matrix.mul_apply, Finset.sum_smul]
      exact Finset.sum_congr rfl fun a _ => by rw [mul_comm]
    simp only [e, hCi, Matrix.one_apply, ite_smul, one_smul, zero_smul, Finset.sum_ite_eq',
      Finset.mem_univ, ite_true]
  rw [this, hx0]
  simp

/-- **The rows of the `B_ν` are independent** (`dim HP₁ = 3n`). -/
theorem rowB_indep (hTwo : (2 : F) = 0) (hs : Scaled M) (hC : C.det ≠ 0) (D : FrameData M C)
    (hlin : LinInj M) {n : ℕ} (B : Fin n → Fin 3 × Fin m → ZMod 2)
    (hB : ∀ ν, (sysMat D).mulVec (B ν) = 0)
    (hli : LinearIndependent F (fun ν => hOf M C (Descent.bc (B ν)))) :
    LinearIndependent (ZMod 2) (rowB B) := by
  rw [Fintype.linearIndependent_iff]
  intro x hx p
  have hBF (ν : Fin n) : ((sysMat D).map β).mulVec (Descent.bc (B ν)) = 0 := by
    rw [Descent.mulVec_bc, hB, Descent.bc_zero]
  have hjv (ν : Fin n) (l : Fin 3) :=
    jv_eq_of_sys hTwo hs hC D (Descent.bc (B ν)) (hBF ν) l
  have hH (ν : Fin n) : hOf M C (Descent.bc (B ν)) ∈ S8.f0N M :=
    mem_H_of_ell hs hC _ fun i => by rw [← hjv ν i]; exact jv_mem_J _
  let g : Fin 3 → S8.f0N M := fun l => ∑ ν, β (x (ν, l)) • ⟨_, hH ν⟩
  have hvec : (∑ l, ∑ ν, β (x (ν, l)) • row (Descent.bc (B ν) : Fin 3 × Fin m → F) l) = 0 := by
    funext k
    have := congrFun hx k
    simp only [Finset.sum_apply, Pi.smul_apply, rowB, smul_eq_mul, Pi.zero_apply,
      Fintype.sum_prod_type] at this
    simp only [Finset.sum_apply, Pi.smul_apply, row, Descent.bc, smul_eq_mul, Pi.zero_apply]
    rw [Finset.sum_comm]
    simp only [← map_mul, ← map_sum, this, map_zero]
  have hg : ∑ l, ellV M C l * (g l : Fin r → F) = 0 := by
    have e1 : ∑ l, ellV M C l * (g l : Fin r → F) =
        Fam3.jL M (∑ l, ∑ ν, β (x (ν, l)) • row (Descent.bc (B ν) : Fin 3 × Fin m → F) l) := by
      simp only [map_sum, map_smul, Fam3.jL_apply, hjv, g, Submodule.coe_sum,
        Submodule.coe_smul, Finset.mul_sum]
      refine Finset.sum_congr rfl fun l _ => Finset.sum_congr rfl fun ν _ => ?_
      funext t
      simp only [Pi.mul_apply, Pi.smul_apply, smul_eq_mul]
      ring
    rw [e1, hvec, map_zero]
  have hg0 := linEvalL_injective hs hC hlin g hg
  have hl := congrArg (fun f => ((f p.2 : S8.f0N M) : Fin r → F)) hg0
  simp only [g, Submodule.coe_sum, Submodule.coe_smul, Pi.zero_apply, ZeroMemClass.coe_zero]
    at hl
  have := (Fintype.linearIndependent_iff.mp hli) (fun ν => β (x (ν, p.2))) hl p.1
  exact beta_inj (F := F) (this.trans (map_zero _).symm)

end Bin

/-! ## The purely binary form of the tight frame -/

section BinForm

variable {m r : ℕ}

/-- Binary data: left matrices `c_t`, right matrices `e_t` and the set `Ω`. -/
structure BinData (r m : ℕ) where
  c : Fin r → Fin 3 → Fin 2 → ZMod 2
  e : Fin r → Fin 2 → Fin m → ZMod 2
  om : Finset (Fin r)

namespace BinData

/-- The binary system `𝓜` of `H` (as `sysMat`). -/
def sys (X : BinData r m) :
    Matrix (Fin r × (Fin 3 × Fin 2) × (Fin 3 × Fin 2)) (Fin 3 × Fin m) (ZMod 2) :=
  fun x y =>
    if x.1 ∈ X.om then
      (if y.1 = x.2.1.1 then X.e x.1 x.2.1.2 y.2 * X.c x.1 x.2.2.1 (swp x.2.2.2) else 0) -
        (if y.1 = x.2.2.1 then X.e x.1 x.2.2.2 y.2 * X.c x.1 x.2.1.1 (swp x.2.1.2) else 0)
    else
      (if y.1 = x.2.1.1 then X.e x.1 x.2.1.2 y.2 * X.c x.1 x.2.2.1 x.2.2.2 else 0) -
        (if y.1 = x.2.2.1 then X.e x.1 x.2.1.2 y.2 * X.c x.1 x.2.1.1 x.2.2.2 else 0)

/-- The binary system of `J³₀` (as `syzMat`). -/
def syz (X : BinData r m) : Matrix (Fin r × Fin 3) (Fin 3 × Fin m) (ZMod 2) :=
  fun x y =>
    if x.2 = 0 then X.c x.1 y.1 0 * X.e x.1 1 y.2
    else if x.2 = 1 then X.c x.1 y.1 1 * X.e x.1 0 y.2
    else X.c x.1 y.1 0 * X.e x.1 0 y.2 + X.c x.1 y.1 1 * X.e x.1 1 y.2

/-- The functional `Θ_t` (as `ltf`). -/
def lt (X : BinData r m) (t : Fin r) : Fin 3 × Fin m → ZMod 2 :=
  fun y => X.c t y.1 0 * X.e t 0 y.2

/-- `G_t(Y)_{jb}` (as `G2`). -/
def G (X : BinData r m) (t : Fin r) (Y : Fin 3 × Fin m → ZMod 2) (j : Fin 3) (b : Fin 2) :
    ZMod 2 :=
  ∑ k, X.e t b k * Y (j, k)

end BinData

/-- Row `l` of a combination of Koszul vectors. -/
theorem kos_sum_row {n : ℕ} (B : Fin n → Fin 3 × Fin m → ZMod 2) (x : Fin n × Fin 3 → ZMod 2)
    (l : Fin 3) (k : Fin m) :
    (∑ p, x p • kos (B p.1) p.2) (l, k) =
      ∑ ν, (x (ν, l + 2) * B ν (l + 1, k) + x (ν, l + 1) * B ν (l + 2, k)) := by
  simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Fintype.sum_prod_type]
  refine Finset.sum_congr rfl fun ν _ => ?_
  fin_cases l <;> simp [Fin.sum_univ_three, kos] <;> ring

/-- The coefficients of row `l` of a Koszul combination, as a combination of rows of `B`. -/
def kosY {n : ℕ} (x : Fin n × Fin 3 → ZMod 2) (l : Fin 3) : Fin n × Fin 3 → ZMod 2 :=
  fun q => if q.2 = l + 1 then x (q.1, l + 2) else if q.2 = l + 2 then x (q.1, l + 1) else 0

theorem kos_indep_row {n : ℕ} (B : Fin n → Fin 3 × Fin m → ZMod 2)
    (h : LinearIndependent (ZMod 2) (rowB B)) (x : Fin n × Fin 3 → ZMod 2)
    (hx : ∑ p, x p • kos (B p.1) p.2 = 0) (l : Fin 3) (ν : Fin n) : x (ν, l + 1) = 0 := by
  have hy : ∑ q, kosY x l q • rowB B q = 0 := by
    funext k
    have := kos_sum_row B x l k
    rw [hx] at this
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Fintype.sum_prod_type, rowB,
      Pi.zero_apply] at this ⊢
    refine Eq.trans ?_ this.symm
    refine Finset.sum_congr rfl fun ν _ => ?_
    fin_cases l <;> simp [kosY, Fin.sum_univ_three] <;> ring
  have h12 : l + 2 ≠ l + 1 := by fin_cases l <;> decide
  have := Fintype.linearIndependent_iff.mp h (kosY x l) hy (ν, l + 2)
  simpa only [kosY, h12, ↓reduceIte] using this

/-- **The Koszul vectors are independent** when the rows of the `B_ν` are: the Koszul part of
`V₂` has dimension `3n`. -/
theorem kos_indep {n : ℕ} (B : Fin n → Fin 3 × Fin m → ZMod 2)
    (h : LinearIndependent (ZMod 2) (rowB B)) :
    LinearIndependent (ZMod 2) (fun p : Fin n × Fin 3 => kos (B p.1) p.2) := by
  rw [Fintype.linearIndependent_iff]
  intro x hx p
  have := kos_indep_row B h x hx (p.2 + 2) p.1
  rwa [show ∀ j : Fin 3, j + 2 + 1 = j by decide] at this

/-- **The binary form of a tight frame.** All of it is linear algebra over `F₂`:
`|Ω| = 21`; the binary kernel `V₂` of the `J³₀`-system has dimension 21; the 21 functionals
`Θ_t`, `t ∈ Ω`, are independent on `V₂`; and there are six binary solutions `B_ν` of `𝓜` with
independent rows, whose Koszul vectors lie in `V₂`, with `G_t(B_ν) = η · c_t σ` on `Ω`. -/
def BinTight (X : BinData r m) : Prop :=
  X.om.card = 21 ∧
  finrank (ZMod 2) (LinearMap.ker X.syz.mulVecLin) = 21 ∧
  (∀ κ : Fin r → ZMod 2, (∀ t, t ∉ X.om → κ t = 0) →
    (∀ Y ∈ LinearMap.ker X.syz.mulVecLin, ∑ t, κ t * (X.lt t ⬝ᵥ Y) = 0) → κ = 0) ∧
  ∃ B : Fin 6 → Fin 3 × Fin m → ZMod 2,
    (∀ ν, X.sys.mulVec (B ν) = 0) ∧ LinearIndependent (ZMod 2) (rowB B) ∧
    (∀ ν j, X.syz.mulVec (kos (B ν) j) = 0) ∧
    (∀ t ∈ X.om, ∀ ν, ∃ η : ZMod 2, ∀ l b, X.G t (B ν) l b = η * X.c t l (swp b))

variable {F : Type u} [Field F] [Algebra (ZMod 2) F]
variable {M : BilinearAlgorithm F 3 2 m r} {C : Matrix (Fin 3) (Fin 3) F}

/-- The binary data of a frame. -/
def FrameData.bin (D : FrameData M C) : BinData r m := ⟨D.c, D.e, Om M⟩

theorem sys_bin (D : FrameData M C) : sysMat D = D.bin.sys := by
  classical
  ext x y
  unfold sysMat BinData.sys
  by_cases h : x.1 ∈ Om M
  · have h' : x.1 ∈ D.bin.om := h
    simp only [h, h', ↓reduceIte]
    split_ifs <;> rfl
  · have h' : x.1 ∉ D.bin.om := h
    simp only [h, h', ↓reduceIte]
    split_ifs <;> rfl

theorem syz_bin (D : FrameData M C) : syzMat D = D.bin.syz := rfl

theorem lt_bin (D : FrameData M C) (t : Fin r) : ltf D t = D.bin.lt t := rfl

theorem G_bin (D : FrameData M C) : G2 D = D.bin.G := rfl

/-- **The binary form of the tight frame.** -/
theorem binTight_of (hTwo : (2 : F) = 0) (hs : Scaled M) (hC : C.det ≠ 0) (D : FrameData M C)
    (hpO : PiOmega M) (hpY : PiY M) (hU : Brent.brentU M = 0) (hQ : Brent.brentQ M = 0)
    (hlin : LinInj M) (hH : finrank F (S8.f0N M) = 6)
    (hOm : (Om M).card = 21) (hJ30 : finrank F (J30 M) = 21)
    (hΘ : (J30 M).map (Theta M) = KOn (Om M)) : BinTight D.bin := by
  obtain ⟨d', B, hd6, hB, hli, -⟩ := binary_basis_H hTwo hs hC D hpO hpY
  rw [hH] at hd6
  subst hd6
  refine ⟨hOm, ?_, ?_, B, ?_, rowB_indep hTwo hs hC D hlin B hB hli, ?_, ?_⟩
  · rw [← syz_bin, finrank_syz hTwo hs hC D hU hQ, hJ30]
  · intro κ hκ h
    exact ltf_indep hTwo hs hC D hU hQ hΘ κ hκ h
  · intro ν
    rw [← sys_bin]
    exact hB ν
  · intro ν j
    rw [← syz_bin]
    exact kos_mem hTwo hs hC D hU hQ (B ν) (hB ν) j
  · intro t ht ν
    rw [← G_bin]
    exact eta_bin hs hC D (B ν) (hB ν) ht

end BinForm

/-! ## The binary form at `m = 19` -/

section BinM19

local notation "F2" => RatFunc (RatFunc (ZMod 2))

/-- **Binary form of the tight frame at `m = 19`.** Every binary algorithm for `⟨3,2,19⟩` of
length `≤ 93` gives binary data `X` on 93 points with `BinTight X`. -/
theorem binTight_m19 {r : ℕ} (hr : r ≤ 93) (alg0 : BilinearAlgorithm (ZMod 2) 3 2 19 r) :
    ∃ X : BinData 93 19, BinTight X := by
  obtain ⟨alg, M, hbAB, hm, hs, hf, -, hg, hd, -, -, hn, -, -, -, hlin, -, -, -, hOm, hJ30, -,
    hΘ, -, -⟩ := tight_m19_AB hr alg0
  have hTwo : (2 : ZMod 2) = 0 := by decide
  have hTwo' : (2 : F2) = 0 := two_eq_zero_ratFunc (two_eq_zero_ratFunc hTwo)
  obtain ⟨C, hC, ⟨D⟩⟩ := frameData_of_moves hTwo' hbAB hm
  have hpO : PiOmega M := fun h t ht =>
    pi_omega_tight hTwo' hbAB.binaryFrame hm hs hg hd h ht
  have hpY : PiY M := fun h t ht i =>
    pi_Y_tight hTwo' hbAB.binaryFrame hm hs hg hd h ht i
  have h6 : finrank F2 (S8.f0N M) = 6 := by
    have := hn
    unfold n at this
    exact_mod_cast this
  have hlin' : LinInj M := fun x hx => hlin (by rw [linEval_apply, hx, map_zero])
  exact ⟨D.bin, binTight_of hTwo' hs hC D hpO hpY (Brent.zero_d_brentU hm hs hf hd)
    (Brent.zero_d_brentQ hm hs hf hd) hlin' h6 hOm hJ30 hΘ⟩

/-- **Conditional end theorem.** If no binary data on 93 points with 19 columns is
`BinTight`, then the rank of `⟨3,2,19⟩` over `F₂` is at least 94. -/
theorem rank_m19_of_binary (h : ∀ X : BinData 93 19, ¬ BinTight X) :
    94 ≤ YangBounds.tensorRank (ZMod 2) 3 2 19 := by
  by_contra hlt
  rw [not_le] at hlt
  obtain ⟨alg⟩ := tensorRank_attained (K := ZMod 2) (n := 3) (l := 2) (m := 19)
  obtain ⟨X, hX⟩ := binTight_m19 (by omega) alg
  exact h X hX

end BinM19

end YangBounds.Slope.Binary

open YangBounds.Slope.Binary in
#print axioms syzMat_iff
open YangBounds.Slope.Binary in
#print axioms ltf_indep
open YangBounds.Slope.Binary in
#print axioms kos_mem
open YangBounds.Slope.Binary in
#print axioms rowB_indep
open YangBounds.Slope.Binary in
#print axioms kos_indep
open YangBounds.Slope.Binary in
#print axioms binTight_of
open YangBounds.Slope.Binary in
#print axioms binTight_m19
open YangBounds.Slope.Binary in
#print axioms rank_m19_of_binary
