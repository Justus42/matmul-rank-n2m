module

public import YangBounds.BinaryPointKernels
public import YangBounds.BinaryDescentRank

@[expose] public section

/-! # The binary descent of `H` in the tight profile (block 3, first half)

Prose sources: `erkundung/moonshots/3213-fanokern/chatgpt-3213-modulprofil-13-5-ausschluss.md`,
§2 (binary `H`); `erkundung/char2-allgemein/chatgpt-m19-f2-kopplungspreis-abschluss.md`, §2.2;
`erkundung/char2-allgemein/opus-lean-m19-straff.md`, §4, block 3, points 1–3.

Part A (`tight_errors`, `pi_omega_tight`, `pi_Y_tight`): in a binary moving frame with
`g = d = 0` both error triples vanish, so for `h ∈ H`
* on `Ω`: `π(h) = b₀h`, `π(a₁h) = b₁h`, `π(a₂h) = b₂h` (characteristic 2);
* on `Y`: `π(aᵢh) = aᵢ π(h)`.

Part B (`FrameData`, `frameData_of_moves`): the binary data of the frame. With `C = adj(Sᵀ)`,
`ℓ = C a`, `ℓᵇ = C b`, the generic inner vectors `u = T₀ + zT₁`, `w = T₁` and
`δ = u₀w₁ + u₁w₀ = det T`, at every index `t`
* `ℓ(t) = λ_t c_t u`, `ℓᵇ(t) = λ_t c_t w` with a binary `3 × 2` matrix `c_t`, `λ_t ≠ 0`;
* `q_k(t) = (e_t(0,k) u₁ + e_t(1,k) u₀)/δ`, `p_k(t) = (e_t(0,k) w₁ + e_t(1,k) w₀)/δ` with a
  binary `2 × m` matrix `e_t`.

Part C (`descent_iff`, `binary_basis_H`): the binary linear system `𝓜` in the unknowns
`Y ∈ (F^m)³`, with `G_t(Y)_{ib} = Σ_k e_t(b,k) Y_{ik}`,
* on `Ω`: `G_t(Y) ∈ F · D_t`, `D_t(i,b) = c_t(i, 1 − b)` (the swap of the inner directions);
* on `Y`: every column of `G_t(Y)` is parallel to every column of `c_t`,
has over `F` exactly the solutions `Y` with `q(Yᵢ) = ℓᵢ h` for some `h` (then `h ∈ H`). By rank
invariance (`BinaryDescentRank`) `H` has a basis `h_ν = h(B_ν)` with binary `B_ν ∈ 𝓜`. -/

noncomputable section

namespace YangBounds.Slope.Binary

open S4BedingterAusschluss K327 Fam Module

universe u

/-! ## Part A: the error identities in the tight frame -/

section PartA

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k

/-- In the binary frame with `g = d = 0`: `ν = 0` in both directions and both error triples of
the Koszul syzygies vanish. -/
theorem tight_errors (hTwo : (2 : F) = 0) (hb : BinaryFrame alg) (hm : Moves alg M)
    (hs : Scaled M) (hg : g M = 0) (hd : d M = 0) :
    (∀ i : Fin 2, Brent.nu M (direction i) = 0) ∧
      ∀ (h : S8.f0N M) (j : Fin 3),
        Brent.brentU M (syzA hs j h) = 0 ∧ Brent.brentQ M (syzA hs j h) = 0 := by
  classical
  obtain ⟨C, A, hC, hA, hY, hK⟩ := frame_kappa hTwo hb hm hs
  have hw := frobWitness_of_moves hTwo hb hm
  have hV0 := binary_V0_eq_bot hTwo hb hm hs
  have hq := Brent.qOm_le hs
  have hq0 : Brent.qOm M = 0 := by omega
  have hU (i : Fin 2) := Brent.uS_add_nu_le hm hs (direction i)
  have hnu (i : Fin 2) : Brent.nu M (direction i) = 0 := by
    have := hU i
    omega
  have huS : Brent.uS M = 0 := by
    have := hU 0
    omega
  have hle := relKer_le_uS hTwo hs hw hC hY
  have hsat : finrank F (relKer M C) = Brent.uS M := by omega
  have hEU (h : S8.f0N M) : (fun j => Brent.brentU M (syzA hs j h)) = 0 :=
    ns_vec hTwo hs hw hV0 hC hA hY hK hg hsat _
      (fun j => (errors_mem_Usp hs (hnu 0) (hnu 1) h j).1) (a_dot_E hs h)
  have hEQ (h : S8.f0N M) : (fun j => Brent.brentQ M (syzA hs j h)) = 0 := by
    apply ns_vec hTwo hs hw hV0 hC hA hY hK hg hsat _
      (fun j => (errors_mem_Usp hs (hnu 0) (hnu 1) h j).2)
    have h1 := a_dot_E' hs h
    have h2 : ∀ j, Brent.brentU M (syzA hs j h) = 0 := fun j => congrFun (hEU h) j
    simp only [h2, mul_zero, Finset.sum_const_zero, add_zero] at h1
    exact h1
  exact ⟨hnu, fun h j => ⟨congrFun (hEU h) j, congrFun (hEQ h) j⟩⟩

/-- **`π` on `Ω`** (tight frame, characteristic 2). -/
theorem pi_omega_tight (hTwo : (2 : F) = 0) (hb : BinaryFrame alg) (hm : Moves alg M)
    (hs : Scaled M) (hg : g M = 0) (hd : d M = 0) (h : S8.f0N M) {t : Fin r} (ht : t ∈ Om M) :
    R328.piN M h t = bVec M 0 t * (h : Fin r → F) t ∧
      R328.piNl M (direction 0) h t = bVec M 1 t * (h : Fin r → F) t ∧
      R328.piNl M (direction 1) h t = bVec M 2 t * (h : Fin r → F) t := by
  obtain ⟨-, hE⟩ := tight_errors hTwo hb hm hs hg hd
  obtain ⟨e0, e1, e2⟩ := pi_on_omega hs h (fun j => (hE h j).1) (fun j => (hE h j).2) ht
  have hneg (x : F) : -x = x := by
    have : x + x = 0 := by rw [← two_mul, hTwo, zero_mul]
    exact neg_eq_of_add_eq_zero_left this
  exact ⟨by rw [e0, hneg], by rw [e1, hneg], by rw [e2, hneg]⟩

/-- **`π` on `Y`** (tight frame): `π(aᵢ h) = aᵢ π(h)`. -/
theorem pi_Y_tight (hTwo : (2 : F) = 0) (hb : BinaryFrame alg) (hm : Moves alg M)
    (hs : Scaled M) (hg : g M = 0) (hd : d M = 0) (h : S8.f0N M) {t : Fin r} (ht : t ∉ Om M)
    (i : Fin 2) :
    R328.piNl M (direction i) h t = aVec M i.succ t * R328.piN M h t := by
  obtain ⟨hnu, -⟩ := tight_errors hTwo hb hm hs hg hd
  have hY := not_om_mem_Y hs ht
  have hu := uOnH_Y_of_nu _ (hnu i) h hY
  rw [uOnH_eq, lVec_direction, cLam_direction] at hu
  obtain ⟨hc1, hc2⟩ := ((scaled_basics_gen M hs).2.2.2.2 t).mp (satzG_mem_Yset.mp hY)
  have hc : cVec M i.succ t = 0 := by
    fin_cases i
    · exact hc1
    · exact hc2
  simp only [Pi.add_apply, Pi.sub_apply, Pi.mul_apply, hc, zero_mul, add_zero] at hu
  exact sub_eq_zero.mp hu

end PartA

/-! ## Part C: the binary system and the descent -/

section PartC

variable {F : Type u} [Field F] [Algebra (ZMod 2) F] {m r : ℕ}

local notation "β" => algebraMap (ZMod 2) F

/-- `ℓᵇ = C b`. -/
def ellbV (M : BilinearAlgorithm F 3 2 m r) (C : Matrix (Fin 3) (Fin 3) F) (j : Fin 3) :
    Fin r → F :=
  fun t => ∑ i, C j i * bVec M i t

/-- `δ = u₀w₁ + u₁w₀` (the determinant of the inner frame in characteristic 2). -/
def dlt (u w : Fin 2 → F) : F := u 0 * w 1 + u 1 * w 0

/-- The binary data of a frame (block 3, point 1): binary left matrices `c_t`, binary right
matrices `e_t`, the generic inner vectors `u, w` and the scalars `λ_t`. -/
structure FrameData (M : BilinearAlgorithm F 3 2 m r) (C : Matrix (Fin 3) (Fin 3) F) where
  u : Fin 2 → F
  w : Fin 2 → F
  lam : Fin r → F
  c : Fin r → Fin 3 → Fin 2 → ZMod 2
  e : Fin r → Fin 2 → Fin m → ZMod 2
  hδ : dlt u w ≠ 0
  hlam : ∀ t, lam t ≠ 0
  hell : ∀ t j, ellV M C j t = lam t * ∑ b, β (c t j b) * u b
  hellb : ∀ t j, ellbV M C j t = lam t * ∑ b, β (c t j b) * w b
  hq : ∀ k t, qVec M k t * dlt u w = β (e t 0 k) * u 1 + β (e t 1 k) * u 0
  hp : ∀ k t, pVec M k t * dlt u w = β (e t 0 k) * w 1 + β (e t 1 k) * w 0

variable {M : BilinearAlgorithm F 3 2 m r} {C : Matrix (Fin 3) (Fin 3) F}

/-- The swap of the two inner directions. -/
def swp (b : Fin 2) : Fin 2 := if b = 0 then 1 else 0

/-- `G_t(Y)_{ib} = Σ_k e_t(b,k) Y_{ik}`. -/
def Gt (D : FrameData M C) (t : Fin r) (Y : Fin 3 × Fin m → F) (i : Fin 3) (b : Fin 2) : F :=
  ∑ k, β (D.e t b k) * Y (i, k)

/-- The `i`-th row of `Y`. -/
def row (Y : Fin 3 × Fin m → F) (i : Fin 3) : Fin m → F := fun k => Y (i, k)

open Classical in
/-- **The binary system `𝓜`.** Row `(t, (i,b), (i',b'))`:
on `Ω`: `G_{ib} D_{i'b'} − G_{i'b'} D_{ib}` with `D_{ib} = c_t(i, swp b)`;
on `Y`: `G_{ib} c_{i'b'} − G_{i'b} c_{ib'}`. -/
def sysMat (D : FrameData M C) :
    Matrix (Fin r × (Fin 3 × Fin 2) × (Fin 3 × Fin 2)) (Fin 3 × Fin m) (ZMod 2) :=
  fun x y =>
    if x.1 ∈ Om M then
      (if y.1 = x.2.1.1 then D.e x.1 x.2.1.2 y.2 * D.c x.1 x.2.2.1 (swp x.2.2.2) else 0) -
        (if y.1 = x.2.2.1 then D.e x.1 x.2.2.2 y.2 * D.c x.1 x.2.1.1 (swp x.2.1.2) else 0)
    else
      (if y.1 = x.2.1.1 then D.e x.1 x.2.1.2 y.2 * D.c x.1 x.2.2.1 x.2.2.2 else 0) -
        (if y.1 = x.2.2.1 then D.e x.1 x.2.1.2 y.2 * D.c x.1 x.2.1.1 x.2.2.2 else 0)

theorem sum_ite_row (D : FrameData M C) (t : Fin r) (b : Fin 2) (i : Fin 3) (x : ZMod 2)
    (Y : Fin 3 × Fin m → F) :
    ∑ y : Fin 3 × Fin m, β (if y.1 = i then D.e t b y.2 * x else 0) * Y y =
      Gt D t Y i b * β x := by
  rw [Fintype.sum_prod_type]
  simp only [Gt, apply_ite β, map_zero, map_mul, ite_mul, zero_mul]
  rw [Finset.sum_comm]
  simp only [Finset.sum_ite_eq', Finset.mem_univ, ite_true, Finset.sum_mul]
  exact Finset.sum_congr rfl fun k _ => by ring

theorem sys_om (D : FrameData M C) (Y : Fin 3 × Fin m → F) {t : Fin r} (ht : t ∈ Om M)
    (i i' : Fin 3) (b b' : Fin 2) :
    ((sysMat D).map β).mulVec Y (t, (i, b), (i', b')) =
      Gt D t Y i b * β (D.c t i' (swp b')) - Gt D t Y i' b' * β (D.c t i (swp b)) := by
  classical
  simp only [Matrix.mulVec, dotProduct, Matrix.map_apply, sysMat, ht, ite_true, map_sub,
    sub_mul, Finset.sum_sub_distrib]
  rw [sum_ite_row, sum_ite_row]

theorem sys_Y (D : FrameData M C) (Y : Fin 3 × Fin m → F) {t : Fin r} (ht : t ∉ Om M)
    (i i' : Fin 3) (b b' : Fin 2) :
    ((sysMat D).map β).mulVec Y (t, (i, b), (i', b')) =
      Gt D t Y i b * β (D.c t i' b') - Gt D t Y i' b * β (D.c t i b') := by
  classical
  simp only [Matrix.mulVec, dotProduct, Matrix.map_apply, sysMat, ht, ite_false, map_sub,
    sub_mul, Finset.sum_sub_distrib]
  rw [sum_ite_row, sum_ite_row]

omit [Algebra (ZMod 2) F] in
theorem jv_apply' (y : Fin m → F) (t : Fin r) : jv M y t = ∑ k, y k * qVec M k t := by
  simp [jv, Finset.sum_apply]

omit [Algebra (ZMod 2) F] in
theorem piv_apply' (y : Fin m → F) (t : Fin r) : piv M y t = ∑ k, y k * pVec M k t := by
  simp [piv, Finset.sum_apply]

/-- `q(Yᵢ)(t)·δ = G_{i0} u₁ + G_{i1} u₀`. -/
theorem jv_row_mul (D : FrameData M C) (Y : Fin 3 × Fin m → F) (i : Fin 3) (t : Fin r) :
    jv M (row Y i) t * dlt D.u D.w = Gt D t Y i 0 * D.u 1 + Gt D t Y i 1 * D.u 0 := by
  rw [jv_apply', Finset.sum_mul]
  simp only [Gt, Finset.sum_mul, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [mul_assoc, D.hq k t, row]
  ring

/-- `p(Yᵢ)(t)·δ = G_{i0} w₁ + G_{i1} w₀`. -/
theorem piv_row_mul (D : FrameData M C) (Y : Fin 3 × Fin m → F) (i : Fin 3) (t : Fin r) :
    piv M (row Y i) t * dlt D.u D.w = Gt D t Y i 0 * D.w 1 + Gt D t Y i 1 * D.w 0 := by
  rw [piv_apply', Finset.sum_mul]
  simp only [Gt, Finset.sum_mul, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [mul_assoc, D.hp k t, row]
  ring

/-- **Inversion.** `G_{ib} δ = (p_i δ) u_b + (q_i δ) w_b` (characteristic 2). -/
theorem G_eq (hTwo : (2 : F) = 0) (D : FrameData M C) (Y : Fin 3 × Fin m → F) (i : Fin 3)
    (t : Fin r) (b : Fin 2) :
    Gt D t Y i b * dlt D.u D.w =
      piv M (row Y i) t * dlt D.u D.w * D.u b + jv M (row Y i) t * dlt D.u D.w * D.w b := by
  rw [piv_row_mul, jv_row_mul]
  fin_cases b
  · simp only [dlt, Fin.zero_eta]
    linear_combination (-(Gt D t Y i 1 * D.u 0 * D.w 0)) * hTwo
  · simp only [dlt, Fin.mk_one]
    linear_combination (-(Gt D t Y i 0 * D.u 1 * D.w 1)) * hTwo

theorem beta_eq_one_of_ne_zero {x : ZMod 2} (hx : x ≠ 0) : β x = 1 := by
  have key : ∀ y : ZMod 2, y ≠ 0 → y = 1 := by decide
  have : x = 1 := key x hx
  rw [this, map_one]

omit [Algebra (ZMod 2) F] in
/-- `ℓ(t) ≠ 0`. -/
theorem ell_ne_zero (hs : Scaled M) (hC : C.det ≠ 0) (t : Fin r) : ∃ j, ellV M C j t ≠ 0 := by
  by_contra hall
  push Not at hall
  have hv : C.mulVec (fun i => aVec M i t) = 0 := by
    funext j
    have := hall j
    simpa [ellV, Matrix.mulVec, dotProduct] using this
  have h0 := congrFun (Matrix.eq_zero_of_mulVec_eq_zero hC hv) 0
  simp only [Pi.zero_apply] at h0
  rw [show aVec M 0 t = 1 from hs t] at h0
  exact one_ne_zero h0

omit [Algebra (ZMod 2) F] in
/-- `Σ_j (C⁻¹)₀ⱼ ℓⱼ = a₀ = 1`. -/
theorem sum_inv_ell (hs : Scaled M) (hC : C.det ≠ 0) (t : Fin r) :
    ∑ j, C⁻¹ 0 j * ellV M C j t = 1 := by
  have h := congrFun (aVec_eq_inv M C hC 0) t
  rw [show aVec M 0 t = 1 from hs t] at h
  rw [h]
  simp [Finset.sum_apply]

/-- On `Y` the left matrix `c_t` has rank at most one. -/
theorem c_minor_Y (hTwo : (2 : F) = 0) (hs : Scaled M) (D : FrameData M C) {t : Fin r}
    (ht : t ∉ Om M) (i i' : Fin 3) :
    β (D.c t i 0) * β (D.c t i' 1) = β (D.c t i' 0) * β (D.c t i 1) := by
  have hY := not_om_mem_Y hs ht
  obtain ⟨hc1, hc2⟩ := ((scaled_basics_gen M hs).2.2.2.2 t).mp (satzG_mem_Yset.mp hY)
  have hba (a : Fin 3) : bVec M a t = bVec M 0 t * aVec M a t := by
    fin_cases a
    · simp [show aVec M 0 t = 1 from hs t]
    · have := hc1
      simp only [cVec, Pi.sub_apply, Pi.mul_apply] at this
      change bVec M 1 t = bVec M 0 t * aVec M 1 t
      linear_combination this
    · have := hc2
      simp only [cVec, Pi.sub_apply, Pi.mul_apply] at this
      change bVec M 2 t = bVec M 0 t * aVec M 2 t
      linear_combination this
  set b0 := bVec M 0 t
  let x : Fin 2 → F := fun b => D.w b - b0 * D.u b
  have hker (j : Fin 3) : β (D.c t j 0) * x 0 + β (D.c t j 1) * x 1 = 0 := by
    have e1 := D.hellb t j
    have e2 := D.hell t j
    have e3 : ellbV M C j t = b0 * ellV M C j t := by
      simp only [ellbV, ellV, hba, Finset.mul_sum]
      exact Finset.sum_congr rfl fun i _ => by ring
    rw [e1, e2] at e3
    have : D.lam t * (β (D.c t j 0) * x 0 + β (D.c t j 1) * x 1) = 0 := by
      simp only [Fin.sum_univ_two, x] at e3 ⊢
      linear_combination e3
    exact (mul_eq_zero.mp this).resolve_left (D.hlam t)
  have hx : x ≠ 0 := by
    intro hx0
    apply D.hδ
    have e0 : D.w 0 = b0 * D.u 0 := sub_eq_zero.mp (congrFun hx0 0)
    have e1 : D.w 1 = b0 * D.u 1 := sub_eq_zero.mp (congrFun hx0 1)
    simp only [dlt, e0, e1]
    linear_combination (b0 * D.u 0 * D.u 1) * hTwo
  have h0 : (β (D.c t i 0) * β (D.c t i' 1) - β (D.c t i' 0) * β (D.c t i 1)) * x 0 = 0 := by
    linear_combination β (D.c t i' 1) * hker i - β (D.c t i 1) * hker i'
  have h1 : (β (D.c t i 0) * β (D.c t i' 1) - β (D.c t i' 0) * β (D.c t i 1)) * x 1 = 0 := by
    linear_combination (-β (D.c t i' 0)) * hker i + β (D.c t i 0) * hker i'
  by_cases hx0 : x 0 = 0
  · have hx1 : x 1 ≠ 0 := by
      intro hx1
      apply hx
      funext b
      fin_cases b
      · exact hx0
      · exact hx1
    exact sub_eq_zero.mp ((mul_eq_zero.mp h1).resolve_right hx1)
  · exact sub_eq_zero.mp ((mul_eq_zero.mp h0).resolve_right hx0)

/-- `G_{ib} = p_i u_b + q_i w_b`. -/
theorem G_formula (hTwo : (2 : F) = 0) (D : FrameData M C) (Y : Fin 3 × Fin m → F) (i : Fin 3)
    (t : Fin r) (b : Fin 2) :
    Gt D t Y i b = piv M (row Y i) t * D.u b + jv M (row Y i) t * D.w b := by
  have h := G_eq hTwo D Y i t b
  apply mul_right_cancel₀ D.hδ
  linear_combination h

theorem swp_swp (b : Fin 2) : swp (swp b) = b := by fin_cases b <;> rfl

/-- **The system gives `q(Yᵢ)(t) = κ ℓᵢ(t)`.** -/
theorem prop_of_sys (_hTwo : (2 : F) = 0) (hs : Scaled M) (hC : C.det ≠ 0) (D : FrameData M C)
    (Y : Fin 3 × Fin m → F) (hY : ((sysMat D).map β).mulVec Y = 0) (t : Fin r) :
    ∃ κ : F, ∀ i, jv M (row Y i) t = κ * ellV M C i t := by
  obtain ⟨j0, hj0⟩ := ell_ne_zero hs hC t
  by_cases ht : t ∈ Om M
  · have hex : ∃ b, D.c t j0 b ≠ 0 := by
      by_contra hno
      push Not at hno
      apply hj0
      rw [D.hell]
      simp [hno]
    obtain ⟨b1, hb1⟩ := hex
    have hD : β (D.c t j0 (swp (swp b1))) = 1 := by
      rw [swp_swp]
      exact beta_eq_one_of_ne_zero hb1
    have hG (i : Fin 3) (b : Fin 2) :
        Gt D t Y i b = Gt D t Y j0 (swp b1) * β (D.c t i (swp b)) := by
      have := sys_om D Y ht i j0 b (swp b1)
      rw [hY, hD, Pi.zero_apply] at this
      linear_combination -this
    refine ⟨Gt D t Y j0 (swp b1) / (D.lam t * dlt D.u D.w), fun i => ?_⟩
    have hq := jv_row_mul D Y i t
    rw [hG i 0, hG i 1] at hq
    have hl := D.hell t i
    have hd := D.hδ
    have hla := D.hlam t
    rw [hl]
    field_simp
    simp only [Fin.sum_univ_two, swp] at hq ⊢
    simp only [Fin.isValue, ite_true, show (1 : Fin 2) ≠ 0 from by decide, ite_false] at hq
    linear_combination hq
  · have key (i : Fin 3) :
        jv M (row Y i) t * ellV M C j0 t = jv M (row Y j0) t * ellV M C i t := by
      have r00 := sys_Y D Y ht i j0 0 0
      have r01 := sys_Y D Y ht i j0 0 1
      have r10 := sys_Y D Y ht i j0 1 0
      have r11 := sys_Y D Y ht i j0 1 1
      rw [hY, Pi.zero_apply] at r00 r01 r10 r11
      have qi := jv_row_mul D Y i t
      have qj := jv_row_mul D Y j0 t
      apply mul_right_cancel₀ D.hδ
      rw [D.hell t i, D.hell t j0]
      simp only [Fin.sum_univ_two]
      linear_combination
        D.lam t * (β (D.c t j0 0) * D.u 0 + β (D.c t j0 1) * D.u 1) * qi -
        D.lam t * (β (D.c t i 0) * D.u 0 + β (D.c t i 1) * D.u 1) * qj -
        D.lam t * (D.u 1 * D.u 0 * r00 + D.u 1 * D.u 1 * r01 + D.u 0 * D.u 0 * r10 +
          D.u 0 * D.u 1 * r11)
    refine ⟨jv M (row Y j0) t / ellV M C j0 t, fun i => ?_⟩
    field_simp
    exact key i

omit [Algebra (ZMod 2) F] in
theorem piv_sum_smul (c : Fin 3 → F) (y : Fin 3 → Fin m → F) :
    piv M (∑ a, c a • y a) = ∑ a, c a • piv M (y a) := by
  have e : ∀ x : Fin m → F, piv M x = Fintype.linearCombination F (pVec M) x := by
    intro x
    rw [Fintype.linearCombination_apply]
    rfl
  simp only [e, map_sum, map_smul]

/-- The `π`-identities of the tight frame, on `Ω`. -/
def PiOmega (M : BilinearAlgorithm F 3 2 m r) : Prop :=
  ∀ (h : S8.f0N M) (t : Fin r), t ∈ Om M →
    R328.piN M h t = bVec M 0 t * (h : Fin r → F) t ∧
      R328.piNl M (direction 0) h t = bVec M 1 t * (h : Fin r → F) t ∧
      R328.piNl M (direction 1) h t = bVec M 2 t * (h : Fin r → F) t

/-- The `π`-identities of the tight frame, on `Y`. -/
def PiY (M : BilinearAlgorithm F 3 2 m r) : Prop :=
  ∀ (h : S8.f0N M) (t : Fin r), t ∉ Om M → ∀ i : Fin 2,
    R328.piNl M (direction i) h t = aVec M i.succ t * R328.piN M h t

/-- **`q(Yᵢ) = ℓᵢ h` with `h ∈ H` gives the system** (uses the `π`-identities). -/
theorem sys_of_prop (hTwo : (2 : F) = 0) (hs : Scaled M) (D : FrameData M C)
    (hpO : PiOmega M) (hpY : PiY M) (Y : Fin 3 × Fin m → F) (h : S8.f0N M)
    (hYh : ∀ i, jv M (row Y i) = ellV M C i * (h : Fin r → F)) :
    ((sysMat D).map β).mulVec Y = 0 := by
  classical
  have hmem (a : Fin 3) : aVec M a * (h : Fin r → F) ∈ LinearMap.range (Fam3.jL M) := by
    rw [Fam3.range_jL]
    exact Brent.a_mul_H_mem_J M hs a h
  choose y hy using hmem
  have hrow (i : Fin 3) : row Y i = ∑ a, C i a • y a := by
    apply Fam3.jL_injective M
    rw [Fam3.jL_apply, hYh i, map_sum]
    simp only [map_smul, hy]
    funext t
    simp [ellV, Finset.sum_apply, Finset.sum_mul, mul_assoc]
  have h0 : aVec M 0 = 1 := decomp_aVec_zero M hs
  have hp0 : piv M (y 0) = R328.piN M h := by
    rw [R328.piN_apply, Fam3.piJ_eq M _ (y 0)]
    rw [← Fam3.jL_apply, hy 0, h0, one_mul]
  have hp1 : piv M (y 1) = R328.piNl M (direction 0) h := by
    rw [R328.piNl_apply, Fam3.piJ_eq M _ (y 1)]
    rw [← Fam3.jL_apply, hy 1]
    show _ = R328.lVec M (direction 0) * (h : Fin r → F)
    rw [lVec_direction]
    rfl
  have hp2 : piv M (y 2) = R328.piNl M (direction 1) h := by
    rw [R328.piNl_apply, Fam3.piJ_eq M _ (y 2)]
    rw [← Fam3.jL_apply, hy 2]
    show _ = R328.lVec M (direction 1) * (h : Fin r → F)
    rw [lVec_direction]
    rfl
  have hpiv (i : Fin 3) (t : Fin r) : piv M (row Y i) t = ∑ a, C i a * piv M (y a) t := by
    rw [hrow, piv_sum_smul]
    simp [Finset.sum_apply]
  funext x
  obtain ⟨t, ⟨i, b⟩, ⟨i', b'⟩⟩ := x
  have hq (j : Fin 3) : jv M (row Y j) t = ellV M C j t * (h : Fin r → F) t := by
    rw [hYh]
    rfl
  by_cases ht : t ∈ Om M
  · rw [sys_om D Y ht, Pi.zero_apply]
    obtain ⟨e0, e1, e2⟩ := hpO h t ht
    have hpb (j : Fin 3) : piv M (row Y j) t = ellbV M C j t * (h : Fin r → F) t := by
      rw [hpiv, Fin.sum_univ_three, hp0, hp1, hp2, e0, e1, e2, ellbV, Fin.sum_univ_three]
      ring
    have hGo (j : Fin 3) (bb : Fin 2) :
        Gt D t Y j bb = D.lam t * (h : Fin r → F) t * dlt D.u D.w * β (D.c t j (swp bb)) := by
      rw [G_formula hTwo, hpb, hq, D.hell, D.hellb]
      fin_cases bb
      · simp only [Fin.sum_univ_two, swp, dlt, Fin.zero_eta, ite_true, Fin.isValue]
        linear_combination (D.lam t * (h : Fin r → F) t * β (D.c t j 0) * D.u 0 * D.w 0) * hTwo
      · simp only [Fin.sum_univ_two, swp, dlt, Fin.mk_one, Fin.isValue,
          show (1 : Fin 2) ≠ 0 from by decide, ite_false]
        linear_combination (D.lam t * (h : Fin r → F) t * β (D.c t j 1) * D.u 1 * D.w 1) * hTwo
    rw [hGo, hGo]
    ring
  · rw [sys_Y D Y ht, Pi.zero_apply]
    obtain ⟨y1, y2⟩ : R328.piNl M (direction 0) h t = aVec M 1 t * R328.piN M h t ∧
        R328.piNl M (direction 1) h t = aVec M 2 t * R328.piN M h t :=
      ⟨hpY h t ht 0, hpY h t ht 1⟩
    have hpa (j : Fin 3) : piv M (row Y j) t = ellV M C j t * R328.piN M h t := by
      rw [hpiv, Fin.sum_univ_three, hp0, hp1, hp2, y1, y2, ellV, Fin.sum_univ_three]
      rw [show aVec M 0 t = 1 from hs t]
      ring
    have hGy (j : Fin 3) (bb : Fin 2) :
        Gt D t Y j bb = ellV M C j t * (R328.piN M h t * D.u bb + (h : Fin r → F) t * D.w bb) := by
      rw [G_formula hTwo, hpa, hq]
      ring
    rw [hGy, hGy, D.hell, D.hell]
    have hm := c_minor_Y hTwo hs D ht i i'
    simp only [Fin.sum_univ_two]
    set X := R328.piN M h t * D.u b + (h : Fin r → F) t * D.w b
    fin_cases b'
    · simp only [Fin.zero_eta, Fin.isValue]
      linear_combination (-(D.lam t * X * D.u 1)) * hm
    · simp only [Fin.mk_one, Fin.isValue]
      linear_combination (D.lam t * X * D.u 0) * hm

/-- On `Ω` the system gives `q(Yᵢ)(t)·λ_t δ = G_{j₀b₀} ℓᵢ(t)` for one fixed entry `(j₀, b₀)`. -/
theorem om_factor (hs : Scaled M) (hC : C.det ≠ 0) (D : FrameData M C)
    (Y : Fin 3 × Fin m → F) (hY : ((sysMat D).map β).mulVec Y = 0) {t : Fin r}
    (ht : t ∈ Om M) :
    ∃ j0 b0, ∀ i, jv M (row Y i) t * (D.lam t * dlt D.u D.w) = Gt D t Y j0 b0 * ellV M C i t := by
  obtain ⟨j0, hj0⟩ := ell_ne_zero hs hC t
  have hex : ∃ b, D.c t j0 b ≠ 0 := by
    by_contra hno
    push Not at hno
    apply hj0
    rw [D.hell]
    simp [hno]
  obtain ⟨b1, hb1⟩ := hex
  have hD : β (D.c t j0 (swp (swp b1))) = 1 := by
    rw [swp_swp]
    exact beta_eq_one_of_ne_zero hb1
  have hG (i : Fin 3) (b : Fin 2) :
      Gt D t Y i b = Gt D t Y j0 (swp b1) * β (D.c t i (swp b)) := by
    have := sys_om D Y ht i j0 b (swp b1)
    rw [hY, hD, Pi.zero_apply] at this
    linear_combination -this
  refine ⟨j0, swp b1, fun i => ?_⟩
  have hq := jv_row_mul D Y i t
  rw [hG i 0, hG i 1] at hq
  rw [D.hell t i]
  simp only [Fin.sum_univ_two, swp] at hq ⊢
  simp only [Fin.isValue, ite_true, show (1 : Fin 2) ≠ 0 from by decide, ite_false] at hq
  linear_combination D.lam t * hq

/-- `h(Y) = Σ_j (C⁻¹)₀ⱼ q(Yⱼ)`; on solutions of the system this is the `H`-vector of `Y`. -/
def hOf (M : BilinearAlgorithm F 3 2 m r) (C : Matrix (Fin 3) (Fin 3) F)
    (Y : Fin 3 × Fin m → F) : Fin r → F :=
  ∑ j, C⁻¹ 0 j • jv M (row Y j)

omit [Algebra (ZMod 2) F] in
theorem hOf_apply (Y : Fin 3 × Fin m → F) (t : Fin r) :
    hOf M C Y t = ∑ j, C⁻¹ 0 j * jv M (row Y j) t := by
  simp [hOf, Finset.sum_apply]

/-- The linear map `Y ↦ h(Y)`. -/
def hOfL (M : BilinearAlgorithm F 3 2 m r) (C : Matrix (Fin 3) (Fin 3) F) :
    (Fin 3 × Fin m → F) →ₗ[F] (Fin r → F) where
  toFun := hOf M C
  map_add' Y Y' := by
    funext t
    simp only [hOf_apply, Pi.add_apply, ← Finset.sum_add_distrib, ← mul_add]
    refine Finset.sum_congr rfl fun j _ => ?_
    congr 1
    rw [← Pi.add_apply (jv M (row Y j)), ← Fam3.jL_apply, ← Fam3.jL_apply, ← Fam3.jL_apply,
      ← map_add]
    rfl
  map_smul' a Y := by
    funext t
    simp only [hOf_apply, Pi.smul_apply, smul_eq_mul, RingHom.id_apply, Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [← Fam3.jL_apply, ← Fam3.jL_apply, show row (a • Y) j = a • row Y j from rfl, map_smul]
    simp only [Pi.smul_apply, smul_eq_mul]
    ring

/-- The system forces `q(Yᵢ) = ℓᵢ h(Y)`. -/
theorem jv_eq_of_sys (hTwo : (2 : F) = 0) (hs : Scaled M) (hC : C.det ≠ 0) (D : FrameData M C)
    (Y : Fin 3 × Fin m → F) (hY : ((sysMat D).map β).mulVec Y = 0) (i : Fin 3) :
    jv M (row Y i) = ellV M C i * hOf M C Y := by
  funext t
  obtain ⟨κ, hκ⟩ := prop_of_sys hTwo hs hC D Y hY t
  have hh : hOf M C Y t = κ := by
    rw [hOf_apply]
    simp only [hκ]
    have := sum_inv_ell hs hC t
    calc ∑ j, C⁻¹ 0 j * (κ * ellV M C j t) = κ * ∑ j, C⁻¹ 0 j * ellV M C j t := by
          rw [Finset.mul_sum]
          exact Finset.sum_congr rfl fun j _ => by ring
      _ = κ := by rw [this, mul_one]
  rw [Pi.mul_apply, hh, hκ, mul_comm]

omit [Algebra (ZMod 2) F] in
/-- A vector `h` with `ℓᵢ h ∈ J` for all `i` lies in `H`. -/
theorem mem_H_of_ell (hs : Scaled M) (hC : C.det ≠ 0) (h : Fin r → F)
    (hJ : ∀ i, ellV M C i * h ∈ S4BedingterAusschluss.Jspace M) : h ∈ S8.f0N M := by
  have ha (a : Fin 3) : aVec M a * h ∈ S4BedingterAusschluss.Jspace M := by
    rw [aVec_eq_inv M C hC a, Finset.sum_mul]
    refine Submodule.sum_mem _ fun i _ => ?_
    rw [smul_mul_assoc]
    exact Submodule.smul_mem _ _ (hJ i)
  have h0 : aVec M 0 = 1 := decomp_aVec_zero M hs
  have hJ0 : h ∈ S4BedingterAusschluss.Jspace M := by
    have := ha 0
    rwa [h0, one_mul] at this
  simp only [S8.f0N, Submodule.mem_inf, Submodule.mem_comap, LinearMap.mulLeft_apply]
  exact ⟨⟨hJ0, ha 1⟩, ha 2⟩

omit [Algebra (ZMod 2) F] in
theorem jv_mem_J (y : Fin m → F) : jv M y ∈ S4BedingterAusschluss.Jspace M := by
  rw [← Fam3.jL_apply, ← Fam3.range_jL]
  exact LinearMap.mem_range_self _ _

/-- **Descent.** `Y` solves the binary system over `F` iff `h(Y) ∈ H` and `q(Yᵢ) = ℓᵢ h(Y)`. -/
theorem descent_iff (hTwo : (2 : F) = 0) (hs : Scaled M) (hC : C.det ≠ 0) (D : FrameData M C)
    (hpO : PiOmega M) (hpY : PiY M) (Y : Fin 3 × Fin m → F) :
    ((sysMat D).map β).mulVec Y = 0 ↔
      hOf M C Y ∈ S8.f0N M ∧ ∀ i, jv M (row Y i) = ellV M C i * hOf M C Y := by
  constructor
  · intro hY
    have he := jv_eq_of_sys hTwo hs hC D Y hY
    refine ⟨mem_H_of_ell hs hC _ fun i => ?_, he⟩
    rw [← he i]
    exact jv_mem_J _
  · rintro ⟨hmem, he⟩
    exact sys_of_prop hTwo hs D hpO hpY Y ⟨_, hmem⟩ he

/-- `h(Y)` is injective on the solutions. -/
theorem hOf_injective (hTwo : (2 : F) = 0) (hs : Scaled M) (hC : C.det ≠ 0)
    (D : FrameData M C) (Y : Fin 3 × Fin m → F) (hY : ((sysMat D).map β).mulVec Y = 0)
    (h0 : hOf M C Y = 0) : Y = 0 := by
  have hrow (i : Fin 3) : row Y i = 0 := by
    apply Fam3.jL_injective M
    rw [Fam3.jL_apply, jv_eq_of_sys hTwo hs hC D Y hY i, h0, mul_zero, map_zero]
  funext x
  exact congrFun (hrow x.1) x.2

/-- Every `h ∈ H` is `h(Y)` for a solution `Y`. -/
theorem hOf_surjective (hTwo : (2 : F) = 0) (hs : Scaled M) (hC : C.det ≠ 0)
    (D : FrameData M C) (hpO : PiOmega M) (hpY : PiY M) (h : S8.f0N M) :
    ∃ Y, ((sysMat D).map β).mulVec Y = 0 ∧ hOf M C Y = h := by
  have hmem (i : Fin 3) : ellV M C i * (h : Fin r → F) ∈ LinearMap.range (Fam3.jL M) := by
    rw [Fam3.range_jL, ellV_eq, Finset.sum_mul]
    refine Submodule.sum_mem _ fun a _ => ?_
    rw [smul_mul_assoc]
    exact Submodule.smul_mem _ _ (Brent.a_mul_H_mem_J M hs a h)
  choose y hy using hmem
  let Y : Fin 3 × Fin m → F := fun x => y x.1 x.2
  have hrow (i : Fin 3) : jv M (row Y i) = ellV M C i * (h : Fin r → F) := by
    rw [← Fam3.jL_apply]
    exact hy i
  have hYs := sys_of_prop hTwo hs D hpO hpY Y h hrow
  refine ⟨Y, hYs, ?_⟩
  funext t
  rw [hOf_apply]
  simp only [hrow, Pi.mul_apply]
  have := sum_inv_ell hs hC t
  calc ∑ j, C⁻¹ 0 j * (ellV M C j t * (h : Fin r → F) t)
      = (∑ j, C⁻¹ 0 j * ellV M C j t) * (h : Fin r → F) t := by
        rw [Finset.sum_mul]
        exact Finset.sum_congr rfl fun j _ => by ring
    _ = (h : Fin r → F) t := by rw [this, one_mul]

/-- **Binary basis of `H`.** `H` has a basis `h(B_ν)` with binary solutions `B_ν` of `𝓜`;
their number is `dim H`. -/
theorem binary_basis_H (hTwo : (2 : F) = 0) (hs : Scaled M) (hC : C.det ≠ 0)
    (D : FrameData M C) (hpO : PiOmega M) (hpY : PiY M) :
    ∃ (d : ℕ) (B : Fin d → Fin 3 × Fin m → ZMod 2), d = finrank F (S8.f0N M) ∧
      (∀ ν, (sysMat D).mulVec (B ν) = 0) ∧
      LinearIndependent F (fun ν => hOf M C (Descent.bc (B ν))) ∧
      Submodule.span F (Set.range fun ν => hOf M C (Descent.bc (B ν))) = S8.f0N M := by
  classical
  obtain ⟨v, hv0, -, hvL, hspan⟩ := Descent.exists_basis_ker_map (L := F) (sysMat D)
  set K := LinearMap.ker ((sysMat D).map β).mulVecLin with hK
  have hmemK (Y : Fin 3 × Fin m → F) : Y ∈ K ↔ ((sysMat D).map β).mulVec Y = 0 := by
    rw [hK, LinearMap.mem_ker, Matrix.mulVecLin_apply]
  -- `hOf` maps `K` onto `H`.
  have hmap : K.map (hOfL M C) = S8.f0N M := by
    apply le_antisymm
    · rintro _ ⟨Y, hY, rfl⟩
      exact ((descent_iff hTwo hs hC D hpO hpY Y).mp ((hmemK Y).mp hY)).1
    · intro h hh
      obtain ⟨Y, hY, hYh⟩ := hOf_surjective hTwo hs hC D hpO hpY ⟨h, hh⟩
      exact ⟨Y, (hmemK Y).mpr hY, hYh⟩
  let f : K →ₗ[F] (Fin r → F) := (hOfL M C).comp K.subtype
  have hf : Function.Injective f := by
    intro Y Y' he
    have hd : (Y - Y' : K) = 0 := by
      apply Subtype.ext
      apply hOf_injective hTwo hs hC D _ ((hmemK _).mp (Y - Y').2)
      change f (Y - Y') = 0
      rw [map_sub]
      exact sub_eq_zero.mpr he
    exact sub_eq_zero.mp hd
  have hrange : LinearMap.range f = S8.f0N M := by
    rw [LinearMap.range_comp, Submodule.range_subtype, hmap]
  have hfin : finrank F K = finrank F (S8.f0N M) := by
    rw [← hrange, LinearMap.finrank_range_of_inj hf]
  have hvK (ν) : (Descent.bc (v ν) : Fin 3 × Fin m → F) ∈ K := by
    show _ ∈ K
    rw [← hspan]
    exact Submodule.subset_span ⟨ν, rfl⟩
  let g : Fin (finrank (ZMod 2) (LinearMap.ker (sysMat D).mulVecLin)) → K :=
    fun ν => ⟨Descent.bc (v ν), hvK ν⟩
  have hg : LinearIndependent F g := LinearIndependent.of_comp K.subtype hvL
  refine ⟨_, v, by rw [← hfin, hK, Descent.finrank_ker_map], hv0, ?_, ?_⟩
  · exact hg.map' f (LinearMap.ker_eq_bot.mpr hf)
  · rw [← hmap, ← hspan, Submodule.map_span, ← Set.range_comp]
    rfl

/-- **Binary `η` on `Ω`.** For a binary solution `B` and `t ∈ Ω`,
`h(B)(t) · λ_t δ` is the image of a binary scalar. -/
theorem eta_omega (_hTwo : (2 : F) = 0) (hs : Scaled M) (hC : C.det ≠ 0) (D : FrameData M C)
    (B : Fin 3 × Fin m → ZMod 2) (hB : (sysMat D).mulVec B = 0) {t : Fin r} (ht : t ∈ Om M) :
    ∃ η : ZMod 2, hOf M C (Descent.bc B) t * (D.lam t * dlt D.u D.w) = β η := by
  have hY : ((sysMat D).map β).mulVec (Descent.bc B) = 0 := by
    rw [Descent.mulVec_bc, hB, Descent.bc_zero]
  obtain ⟨j0, b0, hf⟩ := om_factor hs hC D _ hY ht
  refine ⟨∑ k, D.e t b0 k * B (j0, k), ?_⟩
  rw [hOf_apply, Finset.sum_mul]
  simp only [mul_assoc, hf]
  have := sum_inv_ell hs hC t
  calc ∑ j, C⁻¹ 0 j * (Gt D t (Descent.bc B) j0 b0 * ellV M C j t)
      = Gt D t (Descent.bc B) j0 b0 * ∑ j, C⁻¹ 0 j * ellV M C j t := by
        rw [Finset.mul_sum]
        exact Finset.sum_congr rfl fun j _ => by ring
    _ = β (∑ k, D.e t b0 k * B (j0, k)) := by
        rw [this, mul_one, Gt, map_sum]
        simp [Descent.bc]

end PartC

/-! ## Part B: the binary data of the frame -/

section PartB

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}
variable [Algebra (ZMod 2) (RatFunc k)]

local notation "F" => RatFunc k
local notation "emb" => algebraMap k (RatFunc k)

open Classical in
/-- The bit of an idempotent element. -/
def toBit (x : k) : ZMod 2 := if x = 0 then 0 else 1

theorem toBit_spec {x : k} (hx : x * x = x) :
    algebraMap (ZMod 2) F (toBit x) = emb x := by
  classical
  rcases eq_zero_or_one_of_mul_self hx with h | h
  · simp [toBit, h]
  · simp [toBit, h]

omit [Algebra (ZMod 2) F] in
theorem adj_mul_sum (N : Matrix (Fin 3) (Fin 3) F) (V : Fin 3 → F) (j : Fin 3) :
    ∑ i, N.adjugate j i * ∑ a, N i a * V a = N.det * V j := by
  have hadj : N.adjugate * N = N.det • (1 : Matrix (Fin 3) (Fin 3) F) := Matrix.adjugate_mul N
  have hent (a : Fin 3) : ∑ i, N.adjugate j i * N i a = if j = a then N.det else 0 := by
    have := congrFun (congrFun hadj j) a
    simp only [Matrix.mul_apply, Matrix.smul_apply, Matrix.one_apply, smul_eq_mul,
      mul_ite, mul_one, mul_zero] at this
    exact this
  calc ∑ i, N.adjugate j i * ∑ a, N i a * V a
      = ∑ a, (∑ i, N.adjugate j i * N i a) * V a := by
        simp only [Finset.mul_sum, Finset.sum_mul]
        rw [Finset.sum_comm]
        exact Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun i _ => by ring
    _ = N.det * V j := by
        simp only [hent, ite_mul, zero_mul, Finset.sum_ite_eq, Finset.mem_univ, ite_true]

omit [Algebra (ZMod 2) F] in
theorem adj_mul_sum' (N : Matrix (Fin 3) (Fin 3) F) (κ : F) (V : Fin 3 → F) (j : Fin 3) :
    ∑ i, N.adjugate j i * (κ * ∑ a, N i a * V a) = κ * (N.det * V j) := by
  rw [← adj_mul_sum N V j, Finset.mul_sum]
  exact Finset.sum_congr rfl fun i _ => by ring

omit [Algebra (ZMod 2) F] in
theorem inv_mul_unit (T : Matrix (Fin 2) (Fin 2) k) (i : Fin 2) (j : Fin m) (b : Fin 2)
    (j' : Fin m) :
    (T⁻¹ * (unitMatrix i j : Matrix (Fin 2) (Fin m) k)) b j' = T⁻¹ b i * if j' = j then 1 else 0 := by
  simp only [Matrix.mul_apply, unitMatrix, Matrix.of_apply]
  fin_cases i <;> by_cases hj : j' = j <;> simp [hj]

/-- **The binary data of the frame.** For `BinaryFrameAB alg` and `Moves alg M` (characteristic
2) there is an invertible `C` (namely `adj(Sᵀ)`) with `FrameData M C`. -/
theorem frameData_of_moves (hTwo : (2 : F) = 0) (hb : BinaryFrameAB alg) (hm : Moves alg M) :
    ∃ C : Matrix (Fin 3) (Fin 3) F, C.det ≠ 0 ∧ Nonempty (FrameData M C) := by
  classical
  obtain ⟨c, S, T, ν, e, hc, hS, hT, hα, he, hβ⟩ := hb
  let SF : Matrix (Fin 3) (Fin 3) F := S.map emb
  let N : Matrix (Fin 3) (Fin 3) F := SF.transpose
  have hSdet : SF.det ≠ 0 := by
    have : SF.det = emb S.det := by
      rw [RingHom.map_det]
      rfl
    rw [this]
    exact (map_ne_zero_iff _ (algebraMap k F).injective).mpr hS
  have hNdet : N.det ≠ 0 := by rwa [Matrix.det_transpose]
  have hA (i : Fin 3) (t : Fin r) :
      shearedA alg i t = emb (ν t) * ∑ a, SF a i * ∑ b, emb (c t a b) * gRow T b := by
    simp only [shearedA, Acoeff, Bcoeff, aVec, bVec, hα, mul_unit_mul, SF, gRow,
      Matrix.map_apply, map_mul, map_sum]
    simp only [Fin.sum_univ_three, Fin.sum_univ_two]
    ring
  have hB (i : Fin 3) (t : Fin r) :
      Bcoeff alg i t = emb (ν t) * ∑ a, SF a i * ∑ b, emb (c t a b) * emb (T 1 b) := by
    simp only [Bcoeff, bVec, hα, mul_unit_mul, SF, Matrix.map_apply, map_mul, map_sum]
    simp only [Fin.sum_univ_three, Fin.sum_univ_two]
    ring
  have hν (t : Fin r) : emb (ν t) ≠ 0 := by
    intro hz
    apply hm.a0_ne_zero t
    rw [hA, hz, zero_mul]
  -- the inverse of `T`
  let d : F := emb (T 0 0) * emb (T 1 1) - emb (T 0 1) * emb (T 1 0)
  have hd : d ≠ 0 := by
    have : d = emb T.det := by
      simp only [d, Matrix.det_fin_two, map_sub, map_mul]
    rw [this]
    exact (map_ne_zero_iff _ (algebraMap k F).injective).mpr hT
  have hTinv (b i : Fin 2) : emb (T⁻¹ b i) * d = emb (T.adjugate b i) := by
    have hdet : T.det ≠ 0 := hT
    have : T⁻¹ b i * T.det = T.adjugate b i := by
      rw [Matrix.inv_def, Matrix.smul_apply, smul_eq_mul, Ring.inverse_eq_inv']
      field_simp
    have hd' : d = emb T.det := by
      simp only [d, Matrix.det_fin_two, map_sub, map_mul]
    rw [hd', ← map_mul, this]
  have h00 := hTinv 0 0
  have h01 := hTinv 0 1
  have h10 := hTinv 1 0
  have h11 := hTinv 1 1
  simp only [Matrix.adjugate_fin_two, Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero,
    Matrix.cons_val_one, Matrix.empty_val', Matrix.cons_val_fin_one,
    map_neg] at h00 h01 h10 h11
  have hbeta (t : Fin r) (i : Fin 2) (j : Fin m) :
      emb (alg.beta t (unitMatrix i j)) = emb (e t 0 j) * emb (T⁻¹ 0 i) +
        emb (e t 1 j) * emb (T⁻¹ 1 i) := by
    rw [hβ]
    simp only [inv_mul_unit, mul_ite, mul_one, mul_zero, Finset.sum_ite_eq', Finset.mem_univ,
      ite_true, Fin.sum_univ_two, map_add, map_mul]
  have hdl : dlt (gRow T) (fun b => emb (T 1 b)) = d := by
    simp only [dlt, gRow, d]
    linear_combination (emb (T 0 1) * emb (T 1 0) + z k * emb (T 1 0) * emb (T 1 1)) * hTwo
  refine ⟨N.adjugate, ?_, ⟨{
    u := gRow T
    w := fun b => emb (T 1 b)
    lam := fun t => emb (ν t) * N.det / shearedA alg 0 t
    c := fun t a b => toBit (c t a b)
    e := fun t b j => toBit (e t b j)
    hδ := ?_
    hlam := ?_
    hell := ?_
    hellb := ?_
    hq := ?_
    hp := ?_ }⟩⟩
  · rw [Matrix.det_adjugate]
    exact pow_ne_zero _ hNdet
  · rw [hdl]
    exact hd
  · intro t
    exact div_ne_zero (mul_ne_zero (hν t) hNdet) (hm.a0_ne_zero t)
  · intro t j
    have haL (i : Fin 3) : aVec M i t = emb (ν t) / shearedA alg 0 t *
        ∑ a, N i a * ∑ b, emb (c t a b) * gRow T b := by
      rw [hm.a_eq, hA]
      simp only [N, Matrix.transpose_apply]
      field_simp
    simp only [ellV, haL, toBit_spec (hc _ _ _)]
    rw [adj_mul_sum']
    ring
  · intro t j
    have hbL (i : Fin 3) : bVec M i t = emb (ν t) / shearedA alg 0 t *
        ∑ a, N i a * ∑ b, emb (c t a b) * emb (T 1 b) := by
      rw [hm.b_eq, hB]
      simp only [N, Matrix.transpose_apply]
      field_simp
    simp only [ellbV, hbL, toBit_spec (hc _ _ _)]
    rw [adj_mul_sum']
    ring
  · intro j t
    rw [hdl, hm.q_eq]
    simp only [qCoeff, pCoeff, qVec, pVec, hbeta, toBit_spec (he _ _ _), gRow]
    linear_combination emb (e t 0 j) * h01 + emb (e t 1 j) * h11 -
      z k * emb (e t 0 j) * h00 - z k * emb (e t 1 j) * h10 -
      (emb (e t 0 j) * emb (T 0 1) + z k * emb (e t 0 j) * emb (T 1 1)) * hTwo
  · intro j t
    rw [hdl, hm.p_eq]
    simp only [pCoeff, pVec, hbeta, toBit_spec (he _ _ _)]
    linear_combination emb (e t 0 j) * h00 + emb (e t 1 j) * h10 -
      emb (e t 1 j) * emb (T 1 0) * hTwo

end PartB

/-! ## The descent at `m = 19` -/

section M19

local notation "F2" => RatFunc (RatFunc (ZMod 2))

/-- **Binary descent of `H` at `m = 19`.** Every binary algorithm for `⟨3,2,19⟩` of length
`≤ 93` gives the tight frame of `tight_m19_AB` with binary frame data `D`, the `π`-identities
on `Ω` and `Y`, and a basis `h(B_ν)`, `ν < 6`, of `H` with binary solutions `B_ν` of the
system `𝓜`. -/
theorem binary_descent_m19 {r : ℕ} (hr : r ≤ 93) (alg0 : BilinearAlgorithm (ZMod 2) 3 2 19 r) :
    ∃ (alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 19 93)
      (M : BilinearAlgorithm F2 3 2 19 93) (C : Matrix (Fin 3) (Fin 3) F2) (D : FrameData M C),
      BinaryFrameAB alg ∧ Moves alg M ∧ Scaled M ∧ g M = 0 ∧ d M = 0 ∧ C.det ≠ 0 ∧
      PiOmega M ∧ PiY M ∧ finrank F2 (S8.f0N M) = 6 ∧
      ∃ B : Fin 6 → Fin 3 × Fin 19 → ZMod 2, (∀ ν, (sysMat D).mulVec (B ν) = 0) ∧
        LinearIndependent F2 (fun ν => hOf M C (Descent.bc (B ν))) ∧
        Submodule.span F2 (Set.range fun ν => hOf M C (Descent.bc (B ν))) = S8.f0N M := by
  obtain ⟨alg, M, hbAB, hm, hs, -, -, hg, hd, -, -, hn, -⟩ := tight_m19_AB hr alg0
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
  obtain ⟨d', B, hd6, hB, hli, hsp⟩ := binary_basis_H hTwo' hs hC D hpO hpY
  rw [h6] at hd6
  subst hd6
  exact ⟨alg, M, C, D, hbAB, hm, hs, hg, hd, hC, hpO, hpY, h6, B, hB, hli, hsp⟩

end M19

end YangBounds.Slope.Binary

#print axioms YangBounds.Descent.finrank_ker_map
#print axioms YangBounds.Descent.exists_basis_ker_map
#print axioms YangBounds.Slope.Binary.descent_iff
#print axioms YangBounds.Slope.Binary.binary_basis_H
#print axioms YangBounds.Slope.Binary.eta_omega
#print axioms YangBounds.Slope.Binary.binary_descent_m19
