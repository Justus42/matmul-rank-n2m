module

public import YangBounds.BinarySyzygyM19
public import YangBounds.BinaryFanoCount

/-!
# The binary tight frame at `m = 19`: the rank on `Ω` is at most 20

We extend the binary form `BinTight` of the tight frame by four fields (`BinTightY`):
rank two of `c_t` on `Ω`, injectivity of the quadratic evaluation on the binary kernel (`KQ`),
and local generation and the mixed rank for the quadric tables of the coordinates.
Under these fields the 21 functionals `Θ_t`, `t ∈ Ω`, lie in a space of dimension at most 20
(by the basis-free Fano count `sum_finrank_E_le`), contradicting their independence.

The argument, all over `F₂`:
* every `Y` is `crd A s = ∑_ν A_ν B_ν + s ⊗ y`;
* on `W = {(A, s) | crd A s ∈ V}` the quadratic forms of the `A_ν` are `U ↦ Q_ν(U) · s`;
* at `t ∈ Ω`, `Θ_t = Φ_N(η_t, λ_t)` with `(η_t, λ_t) ∈ A_N`, `N = a × b`;
* on the gauges `G`, `Φ_N = ∑_k N_k α_k`, and `Φ_N(0, N) = 0`;
* hence the span of the `Θ_t` has dimension `≤ ∑_N dim E_N − 4 dim G ≤ 20`.
-/

@[expose] public section

noncomputable section

namespace YangBounds.Slope.Binary

open Module Fano

/-! ## Finite facts over `F₂³` -/

set_option synthInstance.maxSize 2048 in
set_option synthInstance.maxHeartbeats 400000 in
theorem line_cases : ∀ a b U : V3, cross a b ≠ 0 → Fano.dot (cross a b) U = 0 →
    U = 0 ∨ U = a ∨ U = b ∨ U = a + b := by
  simp only [forall_V3]; decide

set_option synthInstance.maxSize 2048 in
set_option synthInstance.maxHeartbeats 400000 in
theorem exists_lam : ∀ a b : V3, cross a b ≠ 0 → ∀ x y : ZMod 2,
    ∃ i : Fin 8, Fano.dot (pt8 i) a = x ∧ Fano.dot (pt8 i) b = y := by
  simp only [forall_V3]; decide

set_option synthInstance.maxSize 2048 in
set_option synthInstance.maxHeartbeats 400000 in
theorem exists_pair : ∀ N : V3, N ≠ 0 → ∃ p : Fin 8 × Fin 8, cross (pt8 p.1) (pt8 p.2) = N := by
  simp only [forall_V3]; decide

set_option synthInstance.maxSize 2048 in
set_option synthInstance.maxHeartbeats 400000 in
theorem exists_dot_one : ∀ N : V3, N ≠ 0 → ∃ i : Fin 8, Fano.dot N (pt8 i) = 1 := by
  simp only [forall_V3]; decide

set_option synthInstance.maxSize 2048 in
set_option synthInstance.maxHeartbeats 400000 in
theorem lam_zero : ∀ N lam w : V3, N ≠ 0 → Fano.dot N w = 1 →
    (∀ i : Fin 8, Fano.dot N (pt8 i) = 0 → Fano.dot lam (pt8 i) = 0) → Fano.dot lam w = 0 → lam = 0 := by
  simp only [forall_V3]; decide

theorem dot_cross_left' : ∀ a b : V3, Fano.dot (cross a b) a = 0 := by
  simp only [forall_V3]; decide

theorem cross_self' : ∀ a : V3, cross a a = 0 := by
  simp only [forall_V3]; decide

theorem cross_zero_right' : ∀ a : V3, cross a 0 = 0 := by
  simp only [forall_V3]; decide

theorem cross_swap' : ∀ a b : V3, cross b a = cross a b := by
  simp only [forall_V3]; decide

theorem cross_add_same : ∀ a b : V3, cross (a + b) (a + b) = 0 := by
  simp only [forall_V3]; decide

theorem dot_comm' : ∀ a b : V3, Fano.dot b a = Fano.dot a b := by
  simp only [forall_V3]; decide

theorem zmod2_add_self (x : ZMod 2) : x + x = 0 := by
  revert x; decide

theorem zmod2_eq_of_add {x y : ZMod 2} (h : x + y = 0) : x = y := by
  revert x y; decide

/-! ## Bilinear and quadratic forms of `3 × 3` matrices -/

/-- `M ↦ uᵀ M w`. -/
def bilL (u w : V3) : (Fin 3 → Fin 3 → ZMod 2) →ₗ[ZMod 2] ZMod 2 where
  toFun M := ∑ j, ∑ l, u j * M j l * w l
  map_add' M M' := by
    simp only [Pi.add_apply, mul_add, add_mul, Finset.sum_add_distrib]
  map_smul' c M := by
    simp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply, Finset.mul_sum]
    exact Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => by ring

/-- The bilinear form `uᵀ M w`. -/
def bil (M : Fin 3 → Fin 3 → ZMod 2) (u w : V3) : ZMod 2 := bilL u w M

/-- The quadratic form `uᵀ M u`. -/
def quad (M : Fin 3 → Fin 3 → ZMod 2) (u : V3) : ZMod 2 := bil M u u

/-- The outer product `s ℓᵀ`. -/
def outer (s l : V3) : Fin 3 → Fin 3 → ZMod 2 := fun j k => s j * l k

theorem bil_apply (M : Fin 3 → Fin 3 → ZMod 2) (u w : V3) :
    bil M u w = ∑ j, ∑ l, u j * M j l * w l := rfl

theorem bil_add_left (M : Fin 3 → Fin 3 → ZMod 2) (u u' w : V3) :
    bil M (u + u') w = bil M u w + bil M u' w := by
  simp only [bil_apply, Pi.add_apply, add_mul, Finset.sum_add_distrib]

theorem bil_add_right (M : Fin 3 → Fin 3 → ZMod 2) (u w w' : V3) :
    bil M u (w + w') = bil M u w + bil M u w' := by
  simp only [bil_apply, Pi.add_apply, mul_add, Finset.sum_add_distrib]

theorem bil_addM (M M' : Fin 3 → Fin 3 → ZMod 2) (u w : V3) :
    bil (M + M') u w = bil M u w + bil M' u w := map_add (bilL u w) M M'

theorem bil_outer (s l u w : V3) : bil (outer s l) u w = Fano.dot u s * Fano.dot l w := by
  simp only [bil_apply, outer, Fano.dot, Fin.sum_univ_three]
  ring

theorem quad_zero (M : Fin 3 → Fin 3 → ZMod 2) : quad M 0 = 0 := by
  simp [quad, bil_apply]

theorem quad_parity (M : Fin 3 → Fin 3 → ZMod 2) : ∑ U, quad M U = 0 := by
  rw [sum_V3]
  simp only [quad, bil_apply, Fin.sum_univ_three, Fin.sum_univ_eight, pt8]
  simp
  ring_nf
  reduce_mod_char

/-- An alternating matrix: `uᵀ M w = ∑_k (u × w)_k M_{k+1,k+2}`. -/
theorem alt_bil (M : Fin 3 → Fin 3 → ZMod 2) (h : ∀ U, quad M U = 0) (a b : V3) :
    bil M a b = cross a b 0 * M 1 2 + cross a b 1 * M 2 0 + cross a b 2 * M 0 1 := by
  have d0 := h ![1, 0, 0]
  have d1 := h ![0, 1, 0]
  have d2 := h ![0, 0, 1]
  have s01 := h ![1, 1, 0]
  have s02 := h ![1, 0, 1]
  have s12 := h ![0, 1, 1]
  simp only [quad, bil_apply, Fin.sum_univ_three] at d0 d1 d2 s01 s02 s12
  simp at d0 d1 d2 s01 s02 s12
  simp only [bil_apply, Fin.sum_univ_three, cross]
  simp
  linear_combination (norm := (ring_nf; try reduce_mod_char)) a 0 * b 0 * d0 + a 1 * b 1 * d1 +
    a 2 * b 2 * d2 + a 0 * b 2 * (s02 - d0 - d2) + a 1 * b 0 * (s01 - d0 - d1) +
    a 2 * b 1 * (s12 - d1 - d2)

/-- An alternating matrix with zero entries above the diagonal is zero. -/
theorem mat_zero (M : Fin 3 → Fin 3 → ZMod 2) (h : ∀ U, quad M U = 0)
    (ho : ∀ k : Fin 3, M (k + 1) (k + 2) = 0) : M = 0 := by
  have d0 := h ![1, 0, 0]
  have d1 := h ![0, 1, 0]
  have d2 := h ![0, 0, 1]
  have s01 := h ![1, 1, 0]
  have s02 := h ![1, 0, 1]
  have s12 := h ![0, 1, 1]
  simp only [quad, bil_apply, Fin.sum_univ_three] at d0 d1 d2 s01 s02 s12
  simp at d0 d1 d2 s01 s02 s12
  have o12 : M 1 2 = 0 := ho 0
  have o20 : M 2 0 = 0 := ho 1
  have o01 : M 0 1 = 0 := ho 2
  funext j l
  fin_cases j <;> fin_cases l <;> simp
  all_goals first
    | assumption
    | linear_combination s01 - d0 - d1 - o01
    | linear_combination s02 - d0 - d2 - o20
    | linear_combination s12 - d1 - d2 - o12

/-- **Change of basis in a plane.** If the form is alternating on the plane spanned by `a, b`,
then `bil M a' b' = bil M a b` for every basis `a', b'` of the plane. -/
theorem basis_change (M : Fin 3 → Fin 3 → ZMod 2) {a b a' b' : V3}
    (ha : quad M a = 0) (hb : quad M b = 0) (hab : quad M (a + b) = 0)
    (ha' : a' = 0 ∨ a' = a ∨ a' = b ∨ a' = a + b) (hb' : b' = 0 ∨ b' = a ∨ b' = b ∨ b' = a + b)
    (hc : cross a' b' ≠ 0) : bil M a' b' = bil M a b := by
  unfold quad at ha hb hab
  rw [bil_add_left, bil_add_right, bil_add_right, ha, hb] at hab
  have hba : bil M b a = bil M a b := (zmod2_eq_of_add (by linear_combination hab)).symm
  rcases ha' with rfl | rfl | rfl | rfl <;> rcases hb' with rfl | rfl | rfl | rfl
  all_goals try (exfalso; apply hc; simp only [cross_zero_left, cross_zero_right', cross_self',
    cross_add_same]; done)
  all_goals simp only [bil_add_left, bil_add_right, ha, hb, hba, zero_add, add_zero]

/-! ## Coordinates on the binary kernel -/

section Coord

variable {r m : ℕ}

/-- The kernel `V` of the binary `J³₀`-system. -/
abbrev Vk (X : BinData r m) : Submodule (ZMod 2) (Fin 3 × Fin m → ZMod 2) :=
  LinearMap.ker X.syz.mulVecLin

/-- `Y = ∑_ν A_ν B_ν + s ⊗ y`, row by row. -/
def crd (B : Fin 6 → Fin 3 × Fin m → ZMod 2) (y : Fin m → ZMod 2)
    (A : Fin 6 → Fin 3 → Fin 3 → ZMod 2) (s : V3) : Fin 3 × Fin m → ZMod 2 :=
  fun p => ∑ ν, ∑ l, A ν p.1 l * B ν (l, p.2) + s p.1 * y p.2

/-- The coordinate space `(A, s)`. -/
abbrev Amb := (Fin 6 → Fin 3 → Fin 3 → ZMod 2) × V3

/-- `crd` as a linear map. -/
def crdL (B : Fin 6 → Fin 3 × Fin m → ZMod 2) (y : Fin m → ZMod 2) :
    Amb →ₗ[ZMod 2] (Fin 3 × Fin m → ZMod 2) where
  toFun w := crd B y w.1 w.2
  map_add' w w' := by
    funext p
    simp only [crd, Prod.fst_add, Prod.snd_add, Pi.add_apply, add_mul, Finset.sum_add_distrib]
    ring
  map_smul' c w := by
    funext p
    simp only [crd, Prod.smul_fst, Prod.smul_snd, Pi.smul_apply, smul_eq_mul, RingHom.id_apply,
      mul_add, Finset.mul_sum, mul_assoc]

theorem crdL_apply (B : Fin 6 → Fin 3 × Fin m → ZMod 2) (y : Fin m → ZMod 2) (w : Amb) :
    crdL B y w = crd B y w.1 w.2 := rfl

theorem crd_s_zero (B : Fin 6 → Fin 3 × Fin m → ZMod 2) (y : Fin m → ZMod 2)
    (A : Fin 6 → Fin 3 → Fin 3 → ZMod 2) : crd B y A 0 = crd B 0 A 0 := by
  funext p
  simp [crd]

/-- `M_t(Y)_{bb'}` for binary data. -/
def MtB (X : BinData r m) (t : Fin r) (Y : Fin 3 × Fin m → ZMod 2) (b b' : Fin 2) : ZMod 2 :=
  ∑ j, X.c t j b * X.G t Y j (swp b')

theorem syz_eqs (X : BinData r m) {Y : Fin 3 × Fin m → ZMod 2} (hY : Y ∈ Vk X) (t : Fin r) :
    MtB X t Y 0 0 = 0 ∧ MtB X t Y 1 1 = 0 ∧ MtB X t Y 0 1 = MtB X t Y 1 0 := by
  rw [LinearMap.mem_ker, Matrix.mulVecLin_apply] at hY
  have e0 : MtB X t Y 0 0 = X.syz.mulVec Y (t, 0) := by
    simp [MtB, BinData.G, Matrix.mulVec, dotProduct, BinData.syz, Fintype.sum_prod_type,
      Finset.mul_sum, swp_zero, mul_assoc]
  have e1 : MtB X t Y 1 1 = X.syz.mulVec Y (t, 1) := by
    simp [MtB, BinData.G, Matrix.mulVec, dotProduct, BinData.syz, Fintype.sum_prod_type,
      Finset.mul_sum, swp_one, mul_assoc]
  have e2 : MtB X t Y 0 1 + MtB X t Y 1 0 = X.syz.mulVec Y (t, 2) := by
    simp [MtB, BinData.G, Matrix.mulVec, dotProduct, BinData.syz, Fintype.sum_prod_type,
      Finset.mul_sum, swp_one, swp_zero, mul_assoc, add_mul, Finset.sum_add_distrib]
  rw [hY] at e0 e1 e2
  exact ⟨e0, e1, zmod2_eq_of_add e2⟩

theorem lt_dot (X : BinData r m) (t : Fin r) (Y : Fin 3 × Fin m → ZMod 2) :
    X.lt t ⬝ᵥ Y = MtB X t Y 0 1 := by
  simp [dotProduct, BinData.lt, MtB, BinData.G, Fintype.sum_prod_type, Finset.mul_sum, swp_one,
    mul_assoc]

theorem G_crd (X : BinData r m) (t : Fin r) (B : Fin 6 → Fin 3 × Fin m → ZMod 2)
    (y : Fin m → ZMod 2) (A : Fin 6 → Fin 3 → Fin 3 → ZMod 2) (s : V3) (j : Fin 3) (b : Fin 2) :
    X.G t (crd B y A s) j b =
      ∑ ν, ∑ l, A ν j l * X.G t (B ν) l b + s j * ∑ k, X.e t b k * y k := by
  simp only [BinData.G, crd, mul_add, Finset.sum_add_distrib, Finset.mul_sum]
  congr 1
  · refine Finset.sum_comm.trans ?_
    refine Finset.sum_congr rfl fun ν _ => ?_
    refine Finset.sum_comm.trans ?_
    exact Finset.sum_congr rfl fun l _ => Finset.sum_congr rfl fun k _ => by ring
  · exact Finset.sum_congr rfl fun k _ => by ring

/-- `A^η = ∑_ν η_ν A_ν`. -/
def Am (η : Fin 6 → ZMod 2) (A : Fin 6 → Fin 3 → Fin 3 → ZMod 2) : Fin 3 → Fin 3 → ZMod 2 :=
  ∑ ν, η ν • A ν

theorem bil_Am (η : Fin 6 → ZMod 2) (A : Fin 6 → Fin 3 → Fin 3 → ZMod 2) (u w : V3) :
    bil (Am η A) u w = ∑ ν, η ν * bil (A ν) u w := by
  simp only [bil, Am, map_sum, map_smul, smul_eq_mul]

theorem quad_Am (η : Fin 6 → ZMod 2) (A : Fin 6 → Fin 3 → Fin 3 → ZMod 2) (u : V3) :
    quad (Am η A) u = ∑ ν, η ν * quad (A ν) u := bil_Am η A u u

/-- Column `b` of `c_t`. -/
def col (X : BinData r m) (t : Fin r) (b : Fin 2) : V3 := fun j => X.c t j b

/-- `r_t(b) = e_t(b) · y`. -/
def rr (X : BinData r m) (t : Fin r) (y : Fin m → ZMod 2) (b : Fin 2) : ZMod 2 :=
  ∑ k, X.e t b k * y k

/-- **`M_t` at a point of `Ω`** in coordinates. -/
theorem Mt_Om (X : BinData r m) (t : Fin r) (B : Fin 6 → Fin 3 × Fin m → ZMod 2)
    (y : Fin m → ZMod 2) (η : Fin 6 → ZMod 2)
    (hG : ∀ ν l b, X.G t (B ν) l b = η ν * X.c t l (swp b))
    (A : Fin 6 → Fin 3 → Fin 3 → ZMod 2) (s : V3) (b b' : Fin 2) :
    MtB X t (crd B y A s) b b' =
      bil (Am η A) (col X t b) (col X t b') + Fano.dot (col X t b) s * rr X t y (swp b') := by
  rw [bil_Am]
  simp only [MtB, G_crd, hG, swp_swp, mul_add, Finset.sum_add_distrib, bil_apply, col,
    Finset.mul_sum, rr]
  congr 1
  · refine Finset.sum_comm.trans ?_
    refine Finset.sum_congr rfl fun ν _ => ?_
    exact Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun l _ => by ring
  · simp only [Fano.dot, col, Fin.sum_univ_three, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun k _ => by ring

/-- The coordinate space `W = {(A, s) | crd A s ∈ V}`. -/
def Wsp (X : BinData r m) (B : Fin 6 → Fin 3 × Fin m → ZMod 2) (y : Fin m → ZMod 2) :
    Submodule (ZMod 2) Amb :=
  (Vk X).comap (crdL B y)

end Coord

section M19

variable {r : ℕ}

/-- At `m = 19`, the 18 rows of the `B_ν` and `y ∉ span` give coordinates for every `Y`. -/
theorem crd_surj (B : Fin 6 → Fin 3 × Fin 19 → ZMod 2) (y : Fin 19 → ZMod 2)
    (hB : LinearIndependent (ZMod 2) (rowB B))
    (hy : y ∉ Submodule.span (ZMod 2) (Set.range (rowB B))) (Y : Fin 3 × Fin 19 → ZMod 2) :
    ∃ w : Amb, crdL B y w = Y := by
  have hli : LinearIndependent (ZMod 2)
      (fun o : Option (Fin 6 × Fin 3) => Option.casesOn' o y (rowB B)) := hB.option hy
  have hsp := hli.span_eq_top_of_card_eq_finrank' (by simp)
  have hrow : ∀ j : Fin 3, ∃ c : Option (Fin 6 × Fin 3) → ZMod 2,
      ∑ o, c o • Option.casesOn' o y (rowB B) = fun k => Y (j, k) := fun j =>
    (Submodule.mem_span_range_iff_exists_fun _).mp (by rw [hsp]; trivial)
  choose c hc using hrow
  refine ⟨(fun ν j l => c j (some (ν, l)), fun j => c j none), ?_⟩
  funext ⟨j, k⟩
  have := congrFun (hc j) k
  rw [← this]
  simp only [crdL_apply, crd, Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Fintype.sum_option,
    Option.casesOn'_none, Option.casesOn'_some, rowB, Fintype.sum_prod_type]
  ring

theorem exists_y (B : Fin 6 → Fin 3 × Fin 19 → ZMod 2) :
    ∃ y : Fin 19 → ZMod 2, y ∉ Submodule.span (ZMod 2) (Set.range (rowB B)) := by
  by_contra h
  push_neg at h
  have htop : Submodule.span (ZMod 2) (Set.range (rowB B)) = ⊤ :=
    eq_top_iff.mpr fun y _ => h y
  have h1 := finrank_range_le_card (R := ZMod 2) (rowB B)
  unfold Set.finrank at h1
  rw [htop, finrank_top] at h1
  simp at h1

theorem finrank_W (X : BinData r 19) (B : Fin 6 → Fin 3 × Fin 19 → ZMod 2) (y : Fin 19 → ZMod 2)
    (hV : finrank (ZMod 2) (Vk X) = 21) (hsurj : ∀ Y, ∃ w, crdL B y w = Y) :
    21 ≤ finrank (ZMod 2) (Wsp X B y) := by
  let g : Wsp X B y →ₗ[ZMod 2] Vk X :=
    ((crdL B y).comp (Wsp X B y).subtype).codRestrict _ (fun w => w.2)
  have hg : Function.Surjective g := by
    rintro ⟨Y, hY⟩
    obtain ⟨w, hw⟩ := hsurj Y
    refine ⟨⟨w, ?_⟩, Subtype.ext hw⟩
    show crdL B y w ∈ Vk X
    rw [hw]
    exact hY
  have := LinearMap.finrank_range_le g
  rwa [LinearMap.range_eq_top.mpr hg, finrank_top, hV] at this

/-- The off-diagonal entries `A_ν(k+1, k+2)`. -/
def offd : Amb →ₗ[ZMod 2] (Fin 6 × Fin 3 → ZMod 2) where
  toFun w p := w.1 p.1 (p.2 + 1) (p.2 + 2)
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

/-- **The `s`-projection of `W` is onto** (from `KQ` and `dim V = 21`). -/
theorem s_surj (X : BinData r 19) (B : Fin 6 → Fin 3 × Fin 19 → ZMod 2) (y : Fin 19 → ZMod 2)
    (hKQ : ∀ A, crd B 0 A 0 ∈ Vk X → ∀ ν U, quad (A ν) U = 0)
    (h21 : 21 ≤ finrank (ZMod 2) (Wsp X B y)) (s : V3) : ∃ w ∈ Wsp X B y, w.2 = s := by
  let sp : Wsp X B y →ₗ[ZMod 2] V3 := (LinearMap.snd (ZMod 2) _ V3).comp (Wsp X B y).subtype
  have hf : ∀ x : LinearMap.ker sp, offd (x : Wsp X B y) = 0 → x = 0 := by
    rintro ⟨⟨w, hwW⟩, hwk⟩ h
    have hs : w.2 = 0 := hwk
    have hcrd : crd B 0 w.1 0 ∈ Vk X := by
      have : crdL B y w ∈ Vk X := hwW
      rwa [crdL_apply, hs, crd_s_zero] at this
    have hq := hKQ w.1 hcrd
    have h1 : w.1 = 0 := funext fun ν => mat_zero _ (hq ν) (fun k => congrFun h (ν, k))
    exact Subtype.ext (Subtype.ext (Prod.ext h1 hs))
  have hfi : Function.Injective ((offd.comp (Wsp X B y).subtype).comp (LinearMap.ker sp).subtype) := by
    intro a b hab
    have h' := map_sub ((offd.comp (Wsp X B y).subtype).comp (LinearMap.ker sp).subtype) a b
    rw [hab, sub_self] at h'
    exact sub_eq_zero.mp (hf (a - b) h')
  have hk : finrank (ZMod 2) (LinearMap.ker sp) ≤ 18 := by
    have := LinearMap.finrank_le_finrank_of_injective hfi
    simpa using this
  have hrn := LinearMap.finrank_range_add_finrank_ker sp
  have hr : LinearMap.range sp = ⊤ := by
    apply Submodule.eq_top_of_finrank_eq
    have : finrank (ZMod 2) (LinearMap.range sp) ≤ 3 :=
      (Submodule.finrank_le _).trans (by simp)
    simp only [Module.finrank_fin_fun]
    omega
  obtain ⟨w, hw⟩ := LinearMap.range_eq_top.mp hr s
  exact ⟨w.1, w.2, hw⟩

/-- **The quadric tables.** There are `τ_i ∈ W` with `s(τ_i) = e_i`, and on `W` the quadratic
forms of the `A_ν` are `U ↦ Q_ν(U) · s` with `Q_ν(U)_i = quad (A_ν(τ_i)) U`. -/
theorem exists_tau (X : BinData r 19) (B : Fin 6 → Fin 3 × Fin 19 → ZMod 2) (y : Fin 19 → ZMod 2)
    (hKQ : ∀ A, crd B 0 A 0 ∈ Vk X → ∀ ν U, quad (A ν) U = 0)
    (hs : ∀ s : V3, ∃ w ∈ Wsp X B y, w.2 = s) :
    ∃ τ : Fin 3 → Amb, (∀ i, τ i ∈ Wsp X B y) ∧ (∀ i, (τ i).2 = Pi.single i 1) ∧
      ∀ w ∈ Wsp X B y, ∀ ν U, quad (w.1 ν) U = Fano.dot (fun i => quad ((τ i).1 ν) U) w.2 := by
  choose τ hτW hτs using fun i : Fin 3 => hs (Pi.single i 1)
  refine ⟨τ, hτW, hτs, ?_⟩
  intro w hw ν U
  set w' := w - ∑ i, w.2 i • τ i with hw'def
  have hw' : w' ∈ Wsp X B y := sub_mem hw (sum_mem fun i _ => Submodule.smul_mem _ _ (hτW i))
  have hs' : w'.2 = 0 := by
    funext k
    simp [w', Prod.snd_sum, hτs, Finset.sum_apply, Pi.single_apply]
  have hcrd : crd B 0 w'.1 0 ∈ Vk X := by
    have : crdL B y w' ∈ Vk X := hw'
    rwa [crdL_apply, hs', crd_s_zero] at this
  have h0 := hKQ w'.1 hcrd ν U
  have e : quad (w'.1 ν) U = quad (w.1 ν) U - ∑ i, w.2 i * quad ((τ i).1 ν) U := by
    simp only [w', quad, bil, Prod.fst_sub, Prod.fst_sum, Prod.smul_fst, Pi.sub_apply,
      Finset.sum_apply, Pi.smul_apply, map_sub, map_sum, map_smul, smul_eq_mul]
  rw [e, sub_eq_zero] at h0
  rw [h0]
  simp only [Fano.dot, Fin.sum_univ_three]
  ring

end M19

/-! ## The functionals `Φ_N` and `α_k` -/

section Phi

theorem dot_cross_right' : ∀ a b : V3, Fano.dot (cross a b) b = 0 := by
  simp only [forall_V3]; decide

theorem dot_single (U : V3) (j : Fin 3) : Fano.dot U (Pi.single j 1) = U j := by
  fin_cases j <;> simp [Fano.dot]

theorem bil_smulM (c : ZMod 2) (M : Fin 3 → Fin 3 → ZMod 2) (u w : V3) :
    bil (c • M) u w = c * bil M u w := map_smul (bilL u w) c M

/-- `Φ_{a,b}(η, λ)(A, s) = bil (A^η + s λᵀ) a b`. -/
def Phi (a b : V3) : ((Fin 6 → ZMod 2) × V3) →ₗ[ZMod 2] Amb →ₗ[ZMod 2] ZMod 2 :=
  LinearMap.mk₂ (ZMod 2)
    (fun p w => ∑ ν, p.1 ν * bil (w.1 ν) a b + Fano.dot a w.2 * Fano.dot p.2 b)
    (fun p p' w => by
      simp only [Prod.fst_add, Prod.snd_add, Pi.add_apply, add_mul, Finset.sum_add_distrib,
        dot_add_left]
      ring)
    (fun c p w => by
      simp only [Prod.smul_fst, Prod.smul_snd, Pi.smul_apply, smul_eq_mul, dot_smul_left,
        mul_assoc, ← Finset.mul_sum]
      ring)
    (fun p w w' => by
      simp only [Prod.fst_add, Prod.snd_add, Pi.add_apply, bil_addM, mul_add,
        Finset.sum_add_distrib, dot_add]
      ring)
    (fun c p w => by
      simp only [Prod.smul_fst, Prod.smul_snd, Pi.smul_apply, bil_smulM, dot_smul, smul_eq_mul,
        mul_left_comm _ c, ← Finset.mul_sum]
      ring)

theorem Phi_apply (a b : V3) (p : (Fin 6 → ZMod 2) × V3) (w : Amb) :
    Phi a b p w = bil (Am p.1 w.1 + outer w.2 p.2) a b := by
  rw [bil_addM, bil_Am, bil_outer]
  rfl

/-- The index pairs `(k+1, k+2)`. -/
def ij : Fin 3 → Fin 3 × Fin 3 := ![(1, 2), (2, 0), (0, 1)]

/-- `α_k(η, ℓ)(A, s) = (A^η + s ℓᵀ)_{k+1,k+2}`. -/
def alpha (k : Fin 3) : ((Fin 6 → ZMod 2) × V3) →ₗ[ZMod 2] Amb →ₗ[ZMod 2] ZMod 2 :=
  LinearMap.mk₂ (ZMod 2)
    (fun p w => ∑ ν, p.1 ν * w.1 ν (ij k).1 (ij k).2 + w.2 (ij k).1 * p.2 (ij k).2)
    (fun p p' w => by
      simp only [Prod.fst_add, Prod.snd_add, Pi.add_apply, add_mul, Finset.sum_add_distrib]
      ring)
    (fun c p w => by
      simp only [Prod.smul_fst, Prod.smul_snd, Pi.smul_apply, smul_eq_mul, mul_assoc,
        ← Finset.mul_sum]
      ring)
    (fun p w w' => by
      simp only [Prod.fst_add, Prod.snd_add, Pi.add_apply, mul_add, Finset.sum_add_distrib]
      ring)
    (fun c p w => by
      simp only [Prod.smul_fst, Prod.smul_snd, Pi.smul_apply, smul_eq_mul, mul_left_comm _ c,
        ← Finset.mul_sum]
      ring)

theorem alpha_apply (k : Fin 3) (p : (Fin 6 → ZMod 2) × V3) (w : Amb) :
    alpha k p w = (Am p.1 w.1 + outer w.2 p.2) (ij k).1 (ij k).2 := by
  simp [alpha, Am, outer, Finset.sum_apply]

/-- The quadric tables `Q_ν(U)_i = quad (A_ν(τ_i)) U`. -/
def Qt (τ : Fin 3 → Amb) : Fin 6 → V3 → V3 := fun ν U i => quad ((τ i).1 ν) U

theorem Qt_zero (τ : Fin 3 → Amb) (ν : Fin 6) : Qt τ ν 0 = 0 := by
  funext i
  exact quad_zero _

theorem Qt_parity (τ : Fin 3 → Amb) (ν : Fin 6) : ∑ U, Qt τ ν U = 0 := by
  funext i
  simp only [Finset.sum_apply, Pi.zero_apply]
  exact quad_parity _

/-- `A_N = {(η, λ) | Q^η(U) = (λ·U) U on N^⊥}`. -/
def Asp (Q : Fin 6 → V3 → V3) (N : V3) : Submodule (ZMod 2) ((Fin 6 → ZMod 2) × V3) where
  carrier := {p | ∀ U, Fano.dot N U = 0 → ∑ i, p.1 i • Q i U = Fano.dot p.2 U • U}
  zero_mem' := by
    intro U _
    simp [dot_zero_left]
  add_mem' := by
    intro a b ha hb U hU
    simp only [Prod.fst_add, Prod.snd_add, Pi.add_apply, add_smul, Finset.sum_add_distrib, ha U hU,
      hb U hU, dot_add_left]
  smul_mem' := by
    intro c a ha U hU
    simp only [Prod.smul_fst, Prod.smul_snd, Pi.smul_apply, smul_eq_mul, mul_smul,
      ← Finset.smul_sum, ha U hU, dot_smul_left]

theorem gauge_le (Q : Fin 6 → V3 → V3) (N : V3) : gaugeSp Q ≤ Asp Q N :=
  fun _ hp U _ => hp U

theorem zeroN_mem (Q : Fin 6 → V3 → V3) (N : V3) :
    ((0 : Fin 6 → ZMod 2), N) ∈ Asp Q N := by
  intro U hU
  simp [hU]

/-- On `W` and on the gauges, `Φ_{a,b} = ∑_k (a × b)_k α_k`. -/
theorem Phi_gauge (Q : Fin 6 → V3 → V3) {w : Amb}
    (hw : ∀ ν U, quad (w.1 ν) U = Fano.dot (Q ν U) w.2) {g : (Fin 6 → ZMod 2) × V3}
    (hg : g ∈ gaugeSp Q) (a b : V3) :
    Phi a b g w = ∑ k, cross a b k * alpha k g w := by
  have hq : ∀ U, quad (Am g.1 w.1 + outer w.2 g.2) U = 0 := by
    intro U
    have e : ∑ ν, g.1 ν * Fano.dot (Q ν U) w.2 = Fano.dot w.2 (Fano.dot g.2 U • U) := by
      rw [← hg U, dot_sum]
      simp only [dot_smul, dot_comm' w.2]
    rw [quad, bil_addM, ← quad, quad_Am, bil_outer]
    simp only [hw, e, dot_smul, dot_comm' w.2 U]
    rw [mul_comm (Fano.dot g.2 U)]
    exact zmod2_add_self _
  rw [Phi_apply, alt_bil _ hq, Fin.sum_univ_three, alpha_apply, alpha_apply, alpha_apply]
  simp [ij]

theorem Phi_zeroN {a b : V3} (w : Amb) : Phi a b ((0 : Fin 6 → ZMod 2), cross a b) w = 0 := by
  rw [Phi_apply]
  simp [Am, bil_outer, dot_cross_right']

end Phi

/-! ## The canonical basis of a line -/

section Pair

/-- A pair of points `a, b` with `a × b = N`. -/
def bp (N : V3) : Fin 8 × Fin 8 :=
  if h : N ≠ 0 then Classical.choose (exists_pair N h) else (0, 0)

/-- First basis vector of `N^⊥`. -/
def ba (N : V3) : V3 := pt8 (bp N).1

/-- Second basis vector of `N^⊥`. -/
def bb (N : V3) : V3 := pt8 (bp N).2

theorem cross_bp {N : V3} (h : N ≠ 0) : cross (ba N) (bb N) = N := by
  unfold ba bb bp
  rw [dite_cond_eq_true (eq_true h)]
  exact Classical.choose_spec (exists_pair N h)

end Pair

/-! ## The row at a point of `Ω` -/

section Row

variable {r : ℕ}

theorem row_Om (X : BinData r 19) (B : Fin 6 → Fin 3 × Fin 19 → ZMod 2) (y : Fin 19 → ZMod 2)
    (τ : Fin 3 → Amb) (hτW : ∀ i, τ i ∈ Wsp X B y) (hτs : ∀ i, (τ i).2 = Pi.single i 1)
    (t : Fin r) (hc : cross (col X t 0) (col X t 1) ≠ 0) (η : Fin 6 → ZMod 2)
    (hG : ∀ ν l b, X.G t (B ν) l b = η ν * X.c t l (swp b)) :
    ∃ p ∈ Asp (Qt τ) (cross (col X t 0) (col X t 1)), ∀ w ∈ Wsp X B y,
      X.lt t ⬝ᵥ crdL B y w =
        Phi (ba (cross (col X t 0) (col X t 1))) (bb (cross (col X t 0) (col X t 1))) p w := by
  set a := col X t 0 with ha
  set b := col X t 1 with hb
  set N := cross a b with hN
  obtain ⟨i, hi1, hi0⟩ := exists_lam a b hc (rr X t y 1) (rr X t y 0)
  set lam := pt8 i with hlam
  have hq : ∀ w ∈ Wsp X B y, ∀ U, (U = a ∨ U = b ∨ U = a + b) →
      quad (Am η w.1 + outer w.2 lam) U = 0 := by
    intro w hw U hU
    obtain ⟨h00, h11, h01⟩ := syz_eqs X (Y := crdL B y w) hw t
    rw [crdL_apply, Mt_Om X t B y η hG] at h00 h11 h01
    rw [Mt_Om X t B y η hG] at h01
    simp only [swp_zero, swp_one] at h00 h11 h01
    simp only [← ha, ← hb] at h00 h11 h01
    unfold quad
    rw [bil_addM, bil_outer]
    rcases hU with rfl | rfl | rfl
    · rw [hi1]; exact h00
    · rw [hi0]; exact h11
    · rw [bil_add_left, bil_add_right, bil_add_right, dot_add_left, dot_add, hi1, hi0]
      linear_combination (norm := (ring_nf; try reduce_mod_char)) h00 + h11 + h01
  have hmem : (η, lam) ∈ Asp (Qt τ) N := by
    intro U hU
    rcases line_cases a b U hc hU with rfl | hU'
    · simp [Qt_zero]
    · funext j
      have := hq (τ j) (hτW j) U hU'
      rw [quad, bil_addM, ← quad, quad_Am, bil_outer, hτs j, dot_single] at this
      simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Qt]
      rw [zmod2_eq_of_add this, mul_comm]
  refine ⟨(η, lam), hmem, fun w hw => ?_⟩
  have hN0 : N ≠ 0 := hc
  have hcr := cross_bp hN0
  rw [lt_dot, crdL_apply, Mt_Om X t B y η hG, swp_one, Phi_apply]
  have e1 : bil (Am η w.1) a b + Fano.dot a w.2 * rr X t y 0 =
      bil (Am η w.1 + outer w.2 lam) a b := by
    rw [bil_addM, bil_outer, hi0]
  rw [e1]
  symm
  apply basis_change _ (hq w hw a (Or.inl rfl)) (hq w hw b (Or.inr (Or.inl rfl)))
    (hq w hw (a + b) (Or.inr (Or.inr rfl)))
  · apply line_cases a b _ hc
    have := dot_cross_left' (ba N) (bb N)
    rw [hcr] at this
    exact this
  · apply line_cases a b _ hc
    have := dot_cross_right' (ba N) (bb N)
    rw [hcr] at this
    exact this
  · rw [hcr]
    exact hN0

end Row

/-! ## The count -/

section Count

variable (Q : Fin 6 → V3 → V3) (W : Submodule (ZMod 2) Amb)

/-- The nonzero normals. -/
abbrev NZ := {N : V3 // N ≠ 0}

/-- The domain of the count: three gauges and one element of each `A_N`. -/
abbrev Dom := (Fin 3 → gaugeSp Q) × ((N : NZ) → Asp Q N.1)

/-- `T(g, x) = ∑_k α_k(g_k) + ∑_N Φ_N(x_N)`, as functionals on `W`. -/
def Tm : Dom Q →ₗ[ZMod 2] (W →ₗ[ZMod 2] ZMod 2) :=
  (∑ k : Fin 3, (((alpha k).compl₂ W.subtype).comp (gaugeSp Q).subtype).comp
      ((LinearMap.proj (φ := fun _ : Fin 3 => gaugeSp Q) k).comp
        (LinearMap.fst (ZMod 2) _ _))) +
  ∑ N : NZ, (((Phi (ba N.1) (bb N.1)).compl₂ W.subtype).comp (Asp Q N.1).subtype).comp
      ((LinearMap.proj (φ := fun N : NZ => Asp Q N.1) N).comp (LinearMap.snd (ZMod 2) _ _))

theorem Tm_apply (x : Dom Q) (w : W) :
    Tm Q W x w = ∑ k, alpha k (x.1 k) (w : Amb) +
      ∑ N : NZ, Phi (ba N.1) (bb N.1) (x.2 N) (w : Amb) := by
  simp [Tm, LinearMap.sum_apply]

/-- The kernel part: `(g_N, c_N)_N ↦ ((∑_N N_k g_N)_k, (g_N + c_N (0, N))_N)`. -/
def iota : (NZ → gaugeSp Q × ZMod 2) →ₗ[ZMod 2] Dom Q :=
  LinearMap.prod
    (LinearMap.pi fun k => ∑ N : NZ, (N.1 k) •
      ((LinearMap.fst (ZMod 2) (gaugeSp Q) (ZMod 2)).comp
        (LinearMap.proj (φ := fun _ : NZ => gaugeSp Q × ZMod 2) N)))
    (LinearMap.pi fun N => ((Submodule.inclusion (gauge_le Q N.1)).comp
        (LinearMap.fst (ZMod 2) (gaugeSp Q) (ZMod 2)) +
      (LinearMap.snd (ZMod 2) (gaugeSp Q) (ZMod 2)).smulRight
        (⟨((0 : Fin 6 → ZMod 2), N.1), zeroN_mem Q N.1⟩ : Asp Q N.1)).comp
      (LinearMap.proj (φ := fun _ : NZ => gaugeSp Q × ZMod 2) N))

theorem iota_fst (x : NZ → gaugeSp Q × ZMod 2) (k : Fin 3) :
    (((iota Q x).1 k : gaugeSp Q) : (Fin 6 → ZMod 2) × V3) =
      ∑ N : NZ, N.1 k • (((x N).1 : gaugeSp Q) : (Fin 6 → ZMod 2) × V3) := by
  simp [iota]

theorem iota_snd (x : NZ → gaugeSp Q × ZMod 2) (N : NZ) :
    (((iota Q x).2 N : Asp Q N.1) : (Fin 6 → ZMod 2) × V3) =
      (((x N).1 : gaugeSp Q) : (Fin 6 → ZMod 2) × V3) + (x N).2 • ((0 : Fin 6 → ZMod 2), N.1) := by
  simp [iota]

/-- `T ∘ ι = 0` on `W`. -/
theorem Tm_iota (hrel : ∀ w ∈ W, ∀ ν U, quad (w.1 ν) U = Fano.dot (Q ν U) w.2)
    (x : NZ → gaugeSp Q × ZMod 2) : Tm Q W (iota Q x) = 0 := by
  ext w
  rw [Tm_apply, LinearMap.zero_apply]
  have h1 : ∀ k, alpha k ((iota Q x).1 k) (w : Amb) =
      ∑ N : NZ, N.1 k * alpha k ((x N).1) (w : Amb) := by
    intro k
    rw [iota_fst, map_sum, LinearMap.sum_apply]
    simp only [map_smul, LinearMap.smul_apply, smul_eq_mul]
  have h2 : ∀ N : NZ, Phi (ba N.1) (bb N.1) ((iota Q x).2 N) (w : Amb) =
      ∑ k, N.1 k * alpha k ((x N).1) (w : Amb) := by
    intro N
    have hz : Phi (ba N.1) (bb N.1) ((0 : Fin 6 → ZMod 2), N.1) (w : Amb) = 0 := by
      have := Phi_zeroN (a := ba N.1) (b := bb N.1) (w : Amb)
      rwa [cross_bp N.2] at this
    rw [iota_snd, map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply, hz, smul_zero,
      add_zero, Phi_gauge Q (hrel w.1 w.2) (x N).1.2, cross_bp N.2]
  simp only [h1, h2]
  rw [Finset.sum_comm]
  exact zmod2_add_self _

theorem single_zero (g : gaugeSp Q) (c : ZMod 2) {N : V3} (hN : N ≠ 0)
    (h : (g : (Fin 6 → ZMod 2) × V3) + c • ((0 : Fin 6 → ZMod 2), N) = 0) : g = 0 ∧ c = 0 := by
  obtain ⟨⟨η, l⟩, hg⟩ := g
  have h1 : η = 0 := by
    have := congrArg Prod.fst h
    simpa using this
  have h2 : l = c • N := by
    funext j
    have := congrFun (congrArg Prod.snd h) j
    simp only [Prod.snd_add, Prod.smul_snd, Pi.add_apply, Pi.smul_apply, smul_eq_mul,
      Prod.snd_zero, Pi.zero_apply] at this
    simpa using zmod2_eq_of_add this
  subst h1 h2
  obtain ⟨i, hi⟩ := exists_dot_one N hN
  have hgi := hg (pt8 i)
  have hi' : Fano.dot (pt8 i) N = 1 := by rw [dot_comm']; exact hi
  simp only [Pi.zero_apply, zero_smul, Finset.sum_const_zero, dot_smul_left, hi, mul_one] at hgi
  have hc : c = 0 := by
    rcases smul_eq_zero.mp hgi.symm with hc | hp
    · exact hc
    · rw [hp, dot_zero] at hi
      exact absurd hi zero_ne_one
  subst hc
  refine ⟨?_, rfl⟩
  apply Subtype.ext
  simp

theorem iota_injective : Function.Injective (iota Q) := by
  have h0 : ∀ x, iota Q x = 0 → x = 0 := by
    intro x h
    funext N
    have h2 := congrArg (fun z : Dom Q => (((z.2 N) : Asp Q N.1) : (Fin 6 → ZMod 2) × V3)) h
    simp only [iota_snd] at h2
    obtain ⟨hg, hc⟩ := single_zero Q (x N).1 (x N).2 N.2 (by simpa using h2)
    exact Prod.ext hg hc
  intro a b hab
  have := map_sub (iota Q) a b
  rw [hab, sub_self] at this
  exact sub_eq_zero.mp (h0 _ this)

/-- `dim A_N ≤ dim E_N + 1`. -/
theorem finrank_Asp_le {N : V3} (hN : N ≠ 0) :
    finrank (ZMod 2) (Asp Q N) ≤ finrank (ZMod 2) (Fano.E Q N) + 1 := by
  let f : Asp Q N →ₗ[ZMod 2] (Fin 6 → ZMod 2) := (LinearMap.fst (ZMod 2) _ _).comp (Asp Q N).subtype
  have hr : LinearMap.range f ≤ Fano.E Q N := by
    rintro _ ⟨p, rfl⟩
    exact ⟨p.1.2, p.2⟩
  obtain ⟨i, hi⟩ := exists_dot_one N hN
  let g : LinearMap.ker f →ₗ[ZMod 2] ZMod 2 :=
    ((dotL (pt8 i)).comp ((LinearMap.snd (ZMod 2) _ _).comp (Asp Q N).subtype)).comp
      (LinearMap.ker f).subtype
  have hg0 : ∀ x : LinearMap.ker f, g x = 0 → x = 0 := by
    rintro ⟨⟨⟨η, l⟩, hA⟩, hk⟩ h
    have hη : η = 0 := hk
    subst hη
    have hl : l = 0 := by
      apply lam_zero N l (pt8 i) hN hi
      · intro j hj
        have := hA (pt8 j) hj
        simp only [Pi.zero_apply, zero_smul, Finset.sum_const_zero] at this
        by_cases hp : pt8 j = 0
        · rw [hp, dot_zero]
        · exact (smul_eq_zero.mp this.symm).resolve_right hp
      · rw [dot_comm']
        exact h
    subst hl
    rfl
  have hgi : Function.Injective g := by
    intro a b hab
    have := map_sub g a b
    rw [hab, sub_self] at this
    exact sub_eq_zero.mp (hg0 _ this)
  have h1 := LinearMap.finrank_le_finrank_of_injective hgi
  have h2 := LinearMap.finrank_range_add_finrank_ker f
  have h3 := Submodule.finrank_mono hr
  rw [Module.finrank_self] at h1
  omega

/-- **The rank bound.** The functionals `T(x)` span a space of dimension at most 20. -/
theorem finrank_range_Tm (hrel : ∀ w ∈ W, ∀ ν U, quad (w.1 ν) U = Fano.dot (Q ν U) w.2)
    (hF : ∑ N ∈ nz, finrank (ZMod 2) (Fano.E Q N) + 4 ≤
      4 * 6 + 3 * finrank (ZMod 2) (gaugeSp Q)) :
    finrank (ZMod 2) (LinearMap.range (Tm Q W)) ≤ 20 := by
  have hrn := LinearMap.finrank_range_add_finrank_ker (Tm Q W)
  have hinj : Function.Injective
      ((iota Q).codRestrict (LinearMap.ker (Tm Q W)) (fun x => Tm_iota Q W hrel x)) := by
    intro a b hab
    exact iota_injective Q (congrArg Subtype.val hab)
  have hk := LinearMap.finrank_le_finrank_of_injective hinj
  have hcard : Fintype.card NZ = 7 := by
    rw [Fintype.card_subtype]
    exact card_nonzero
  have hdom1 : finrank (ZMod 2) (NZ → gaugeSp Q × ZMod 2) =
      7 * (finrank (ZMod 2) (gaugeSp Q) + 1) := by
    rw [Module.finrank_pi_fintype, Finset.sum_const, Finset.card_univ, hcard, Module.finrank_prod,
      Module.finrank_self, smul_eq_mul]
  have hdom2 : finrank (ZMod 2) (Dom Q) =
      3 * finrank (ZMod 2) (gaugeSp Q) + ∑ N : NZ, finrank (ZMod 2) (Asp Q N.1) := by
    rw [Module.finrank_prod, Module.finrank_pi_fintype, Module.finrank_pi_fintype,
      Finset.sum_const, Finset.card_univ, Fintype.card_fin, smul_eq_mul]
  have hA : ∑ N : NZ, finrank (ZMod 2) (Asp Q N.1) ≤
      ∑ N : NZ, (finrank (ZMod 2) (Fano.E Q N.1) + 1) :=
    Finset.sum_le_sum fun N _ => finrank_Asp_le Q N.2
  have hE : ∑ N : NZ, (finrank (ZMod 2) (Fano.E Q N.1) + 1) =
      ∑ N ∈ nz, finrank (ZMod 2) (Fano.E Q N) + 7 := by
    rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, hcard, smul_eq_mul, mul_one]
    congr 1
  rw [hdom1] at hk
  omega

end Count

/-! ## The extended binary form and its contradiction -/

section Final

variable {r : ℕ}

/-- **The extended binary form of the tight frame.** The fields of `BinTight`, and in addition:
`c_t` has rank two on `Ω`; the quadratic evaluation is injective on the binary kernel (`KQ`);
and for every `y ∉ span` and every quadric table `Q` of the coordinates `crd B y`, local
generation and the mixed rank hold. -/
def BinTightY (X : BinData r 19) : Prop :=
  X.om.card = 21 ∧
  finrank (ZMod 2) (LinearMap.ker X.syz.mulVecLin) = 21 ∧
  (∀ κ : Fin r → ZMod 2, (∀ t, t ∉ X.om → κ t = 0) →
    (∀ Y ∈ LinearMap.ker X.syz.mulVecLin, ∑ t, κ t * (X.lt t ⬝ᵥ Y) = 0) → κ = 0) ∧
  (∀ t ∈ X.om, cross (fun j => X.c t j 0) (fun j => X.c t j 1) ≠ 0) ∧
  ∃ B : Fin 6 → Fin 3 × Fin 19 → ZMod 2,
    (∀ ν, X.sys.mulVec (B ν) = 0) ∧ LinearIndependent (ZMod 2) (rowB B) ∧
    (∀ ν j, X.syz.mulVec (kos (B ν) j) = 0) ∧
    (∀ t ∈ X.om, ∀ ν, ∃ η : ZMod 2, ∀ l b, X.G t (B ν) l b = η * X.c t l (swp b)) ∧
    (∀ A : Fin 6 → Fin 3 → Fin 3 → ZMod 2, crd B 0 A 0 ∈ LinearMap.ker X.syz.mulVecLin →
      ∀ ν U, quad (A ν) U = 0) ∧
    (∀ y : Fin 19 → ZMod 2, y ∉ Submodule.span (ZMod 2) (Set.range (rowB B)) →
      ∀ Q : Fin 6 → V3 → V3,
        (∀ A s, crd B y A s ∈ LinearMap.ker X.syz.mulVecLin →
          ∀ ν U, quad (A ν) U = Fano.dot (Q ν U) s) →
        LocGen Q ∧ ∀ w : V3, w ≠ 0 → ∃ η, Fano.dot w (mixL Q η) ≠ 0)

theorem BinTightY.binTight {X : BinData r 19} (h : BinTightY X) : BinTight X := by
  obtain ⟨h1, h2, h3, -, B, h4, h5, h6, h7, -, -⟩ := h
  exact ⟨h1, h2, h3, B, h4, h5, h6, h7⟩

/-- `Y ↦ Θ_t · Y` as a linear map. -/
def ltL (X : BinData r 19) (t : Fin r) : (Fin 3 × Fin 19 → ZMod 2) →ₗ[ZMod 2] ZMod 2 where
  toFun Y := X.lt t ⬝ᵥ Y
  map_add' := dotProduct_add _
  map_smul' c Y := by simp [dotProduct_smul]

/-- The functional `Θ_t` on `W`. -/
def ltW (X : BinData r 19) (B : Fin 6 → Fin 3 × Fin 19 → ZMod 2) (y : Fin 19 → ZMod 2)
    (t : Fin r) : Wsp X B y →ₗ[ZMod 2] ZMod 2 :=
  ((ltL X t).comp (crdL B y)).comp (Wsp X B y).subtype

theorem ltW_apply (X : BinData r 19) (B : Fin 6 → Fin 3 × Fin 19 → ZMod 2) (y : Fin 19 → ZMod 2)
    (t : Fin r) (w : Wsp X B y) : ltW X B y t w = X.lt t ⬝ᵥ crdL B y w := by
  unfold ltW
  simp only [LinearMap.coe_comp, Function.comp_apply, Submodule.coe_subtype]
  simp [ltL]

/-- **No binary data is `BinTightY`.** -/
theorem not_binTightY (X : BinData r 19) : ¬ BinTightY X := by
  rintro ⟨hcard, hV, hind, hrk, B, -, hB, -, hG, hKQ, hTab⟩
  obtain ⟨y, hy⟩ := exists_y B
  have hsurj := crd_surj B y hB hy
  have h21 := finrank_W X B y hV hsurj
  obtain ⟨τ, hτW, hτs, hrel⟩ := exists_tau X B y hKQ (s_surj X B y hKQ h21)
  obtain ⟨hL, hmix⟩ := hTab y hy (Qt τ) (fun A s hAs ν U => hrel (A, s) hAs ν U)
  have hF := sum_finrank_E_le (v := Qt τ) (Qt_zero τ) (Qt_parity τ) hL hmix
  have hR := finrank_range_Tm (Qt τ) (Wsp X B y) hrel hF
  have hmem : ∀ t : X.om, ltW X B y t ∈ LinearMap.range (Tm (Qt τ) (Wsp X B y)) := by
    rintro ⟨t, ht⟩
    choose η hη using hG t ht
    have hc := hrk t ht
    obtain ⟨p, hp, hrow⟩ := row_Om X B y τ hτW hτs t hc η hη
    refine ⟨(0, Pi.single ⟨_, hc⟩ ⟨p, hp⟩), ?_⟩
    ext w
    rw [Tm_apply]
    simp only [Prod.fst_zero, Pi.zero_apply, ZeroMemClass.coe_zero, map_zero,
      LinearMap.zero_apply, Finset.sum_const_zero, zero_add]
    rw [Finset.sum_eq_single ⟨_, hc⟩]
    · simp only [Pi.single_eq_same]
      rw [ltW_apply]
      exact (hrow w w.2).symm
    · intro N _ hN
      simp only [Pi.single_eq_of_ne hN, ZeroMemClass.coe_zero, map_zero, LinearMap.zero_apply]
    · simp
  let fam : X.om → (Wsp X B y →ₗ[ZMod 2] ZMod 2) := fun t => ltW X B y t
  have hli : LinearIndependent (ZMod 2) fam := by
    refine Fintype.linearIndependent_iff.mpr fun g hg t => ?_
    let κ : Fin r → ZMod 2 := fun t => if h : t ∈ X.om then g ⟨t, h⟩ else 0
    have hκ0 : ∀ t, t ∉ X.om → κ t = 0 := fun t h => dif_neg h
    have hκ : ∀ Y ∈ LinearMap.ker X.syz.mulVecLin, ∑ t, κ t * (X.lt t ⬝ᵥ Y) = 0 := by
      intro Y hY
      obtain ⟨w, hw⟩ := hsurj Y
      have hwW : w ∈ Wsp X B y := by
        show crdL B y w ∈ Vk X
        rw [hw]
        exact hY
      have h0 := LinearMap.congr_fun hg ⟨w, hwW⟩
      simp only [LinearMap.sum_apply, LinearMap.smul_apply, smul_eq_mul, fam,
        ltW_apply, LinearMap.zero_apply] at h0
      rw [← hw]
      rw [← Finset.sum_subset (Finset.subset_univ X.om) (fun t _ ht => by simp [κ, ht])]
      rw [← Finset.sum_coe_sort X.om]
      simpa [κ] using h0
    have := congrFun (hind κ hκ0 hκ) t
    simpa [κ] using this
  have hspan : Submodule.span (ZMod 2) (Set.range fam) ≤ LinearMap.range (Tm (Qt τ) (Wsp X B y)) :=
    Submodule.span_le.mpr (by rintro _ ⟨t, rfl⟩; exact hmem t)
  have h1 := finrank_span_eq_card hli
  have h2 := Submodule.finrank_mono hspan
  rw [Fintype.card_coe, hcard] at h1
  omega

/-- **Conditional end theorem.** If every binary algorithm of length `≤ 93` for `⟨3,2,19⟩`
gives binary data on 93 points with `BinTightY`, then the rank over `F₂` is at least 94. -/
theorem rank_m19_of_tightY
    (h : ∀ r : ℕ, r ≤ 93 → ∀ _alg : BilinearAlgorithm (ZMod 2) 3 2 19 r,
      ∃ X : BinData 93 19, BinTightY X) :
    94 ≤ YangBounds.tensorRank (ZMod 2) 3 2 19 := by
  by_contra hlt
  rw [not_le] at hlt
  obtain ⟨alg⟩ := tensorRank_attained (K := ZMod 2) (n := 3) (l := 2) (m := 19)
  obtain ⟨X, hX⟩ := h _ (by omega) alg
  exact not_binTightY X hX

end Final

end YangBounds.Slope.Binary

open YangBounds.Slope.Binary in
#print axioms finrank_range_Tm
open YangBounds.Slope.Binary in
#print axioms row_Om
open YangBounds.Slope.Binary in
#print axioms not_binTightY
open YangBounds.Slope.Binary in
#print axioms rank_m19_of_tightY
