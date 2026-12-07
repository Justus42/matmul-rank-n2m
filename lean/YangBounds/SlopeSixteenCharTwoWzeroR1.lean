module

public import YangBounds.SlopeSixteenCharTwoWzero
public import Mathlib.Algebra.Module.Submodule.Union

@[expose] public section

/-! # `C16`, characteristic 2, `w = 0`, `R = 1`: the last branch

Prose source: `erkundung/char2-allgemein/chatgpt-c16-w0-r1.md`, §§1, 2 and 4. No normal form,
no gcd, no algebraic closure. Notation: `W = V₀`, `Syz(W)` the linear syzygies of `W`,
`⟨v, z⟩ = Σⱼ vⱼzⱼ` (`pairV`), and for an invertible `R` with rows `Rᵢ` the new linear forms
`bᵢ = Σⱼ (R⁻¹)ⱼᵢ aⱼ` (`bF`, with `b₀` arbitrary).

* `syz_pair_zero` (§1.1 (4)), `syz_two_false` (§1.1 (5)).
* `singular_pencil_false` (§1.2): in an identically singular pencil two different kernel lines
  give a nonzero `h ∈ I` (frame lever (8)–(10)), or put all six coefficients in a plane.
* `bad_lines`, `good_plane` (§1.3, (11)–(12)): finitely many bad kernel lines; a plane
  `span(p, q)` avoiding them with `W_p ≠ W_q`, over the infinite field `F = k(z)`.
* `diag_of_new`, `back_of_new`, `new_mem_E` (§2.2, (17)–(19)): in characteristic 2,
  `eⱼ = Σᵢ (R⁻¹)ⱼᵢ² hᵢ` is a diagonal relation and `hₖ = Σⱼ Rₖⱼ² eⱼ`.
* `c16_w0_no_small_DE` (§2.3, (20)–(22), preferred variant of §4): `5 ≤ dim E` for every
  `E ≤ H` containing all components of `D_H`.
* `c16_w0_R1_false`, `c16_B3_char_two_false`, `c16_B_ne_three_any`: the branch list for `B = 3`
  closes in characteristic 2, hence `B ≠ 3` over every field.
* `YangBounds.lower_bound_yang_plus_one_sixteen_any`: `24·16 + 7 ≤ 5 R_K(⟨3,2,16⟩)` for every
  field `K`. -/

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open R328 (cLam lVec)

universe v

section WzeroROne

variable {k : Type v} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "J" => S4BedingterAusschluss.Jspace
local notation "H" => S8.f0N

/-- `⟨v, z⟩ = Σⱼ vⱼ zⱼ`. -/
def pairV (v : Fin 3 → F) (z : Fin 3 → V) : V := ∑ j, v j • z j

theorem pairV_mem {X : Submodule F V} (v : Fin 3 → F) {z : Fin 3 → V} (hz : ∀ j, z j ∈ X) :
    pairV v z ∈ X :=
  Submodule.sum_mem _ fun j _ => X.smul_mem _ (hz j)

/-- `z ↦ ⟨v, z⟩` as a linear map. -/
def pairL (v : Fin 3 → F) : (Fin 3 → V) →ₗ[F] V where
  toFun z := pairV v z
  map_add' z z' := by simp [pairV, smul_add, Finset.sum_add_distrib]
  map_smul' c z := by simp [pairV, Finset.smul_sum, smul_comm c]

/-- `v ↦ ⟨v, z⟩` as a linear map. -/
def pairR (z : Fin 3 → V) : (Fin 3 → F) →ₗ[F] V where
  toFun v := pairV v z
  map_add' v v' := by simp [pairV, add_smul, Finset.sum_add_distrib]
  map_smul' c v := by simp [pairV, Finset.smul_sum, smul_smul]

theorem pairL_apply (v : Fin 3 → F) (z : Fin 3 → V) : pairL v z = pairV v z := rfl
theorem pairR_apply (v : Fin 3 → F) (z : Fin 3 → V) : pairR z v = pairV v z := rfl

variable (M) in
/-- The new linear forms `bᵢ = Σⱼ (R⁻¹)ⱼᵢ aⱼ` of a coordinate change with rows `Rᵢ`. -/
def bF (R : Matrix (Fin 3) (Fin 3) F) (i : Fin 3) : V := ∑ j, R⁻¹ j i • aVec M j

theorem inv_mul_entry {R : Matrix (Fin 3) (Fin 3) F} (hR : IsUnit R.det) (k j : Fin 3) :
    ∑ i, R⁻¹ k i * R i j = if k = j then 1 else 0 := by
  rw [← Matrix.mul_apply, Matrix.nonsing_inv_mul R hR, Matrix.one_apply]

theorem mul_inv_entry {R : Matrix (Fin 3) (Fin 3) F} (hR : IsUnit R.det) (k j : Fin 3) :
    ∑ i, R k i * R⁻¹ i j = if k = j then 1 else 0 := by
  rw [← Matrix.mul_apply, Matrix.mul_nonsing_inv R hR, Matrix.one_apply]

/-- `Σᵢ Rᵢⱼ bᵢ = aⱼ`. -/
theorem sum_R_bF {R : Matrix (Fin 3) (Fin 3) F} (hR : IsUnit R.det) (j : Fin 3) :
    ∑ i, R i j • bF M R i = aVec M j := by
  have h := inv_mul_entry hR
  simp only [bF, Finset.smul_sum, smul_smul]
  rw [Finset.sum_comm]
  simp only [← Finset.sum_smul]
  simp only [mul_comm (R _ j), h, ite_smul, one_smul, zero_smul, Finset.sum_ite_eq',
    Finset.mem_univ, ite_true]

/-- `Σⱼ aⱼ zⱼ = Σᵢ bᵢ ⟨Rᵢ, z⟩`. -/
theorem ev_eq_bF {R : Matrix (Fin 3) (Fin 3) F} (hR : IsUnit R.det) (z : Fin 3 → V) :
    ∑ j, aVec M j * z j = ∑ i, bF M R i * pairV (R i) z := by
  simp only [pairV, Finset.mul_sum, mul_smul_comm]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [← sum_R_bF (M := M) hR j, Finset.sum_mul]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [smul_mul_assoc]

/-- `zⱼ = Σᵢ (R⁻¹)ⱼᵢ ⟨Rᵢ, z⟩`. -/
theorem comp_eq_pair {R : Matrix (Fin 3) (Fin 3) F} (hR : IsUnit R.det) (z : Fin 3 → V)
    (j : Fin 3) : z j = ∑ i, R⁻¹ j i • pairV (R i) z := by
  have h := inv_mul_entry hR j
  simp only [pairV, Finset.smul_sum, smul_smul]
  rw [Finset.sum_comm]
  simp only [← Finset.sum_smul, h, ite_smul, one_smul, zero_smul, Finset.sum_ite_eq,
    Finset.mem_univ, ite_true]

theorem col_inv_ne_zero {R : Matrix (Fin 3) (Fin 3) F} (hR : IsUnit R.det) (i : Fin 3) :
    ∃ j, R⁻¹ j i ≠ 0 := by
  by_contra h
  push Not at h
  have hd : (R⁻¹).det = 0 := Matrix.det_eq_zero_of_column_eq_zero i h
  rw [Matrix.det_nonsing_inv, Ring.inverse_eq_inv'] at hd
  exact (inv_ne_zero hR.ne_zero) hd

/-- K35a for the new forms: `bᵢ w = 0`, `w ∈ J` force `w = 0`. -/
theorem bF_cancel (hm : Moves alg M) (hs : Scaled M) {R : Matrix (Fin 3) (Fin 3) F}
    (hR : IsUnit R.det) (i : Fin 3) {w : V} (hw : w ∈ J M) (h : bF M R i * w = 0) : w = 0 := by
  by_contra hw0
  have hli := degree_one_independent hm hw hw0
  have ha0 : aVec M 0 = 1 := basics_aVec_zero M hs
  obtain ⟨j, hj⟩ := col_inv_ne_zero hR i
  have hsum : ∑ l, R⁻¹ l i • (![w, aVec M 1 * w, aVec M 2 * w] : Fin 3 → V) l = 0 := by
    rw [← h]
    simp only [bF, Fin.sum_univ_three, ha0, add_mul, smul_mul_assoc, one_mul,
      Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons,
      Matrix.tail_cons]
  exact hj (Fintype.linearIndependent_iff.mp hli _ hsum j)

theorem bF_mul_mem (hs : Scaled M) {R : Matrix (Fin 3) (Fin 3) F} (i : Fin 3) {w : V}
    (hw : w ∈ V0 M) : bF M R i * w ∈ H M := by
  have ha0 : aVec M 0 = 1 := basics_aVec_zero M hs
  have hw' := mem_V0_iff.mp hw
  simp only [bF, Fin.sum_univ_three, ha0, add_mul, smul_mul_assoc, one_mul]
  exact add_mem (add_mem (Submodule.smul_mem _ _ hw'.1) (Submodule.smul_mem _ _ hw'.2.1))
    (Submodule.smul_mem _ _ hw'.2.2)

theorem syz_ev_zero (hs : Scaled M) {z : Fin 3 → V} (hz : z ∈ SyzW M) :
    ∑ j, aVec M j * z j = 0 := by
  have ha0 : aVec M 0 = 1 := basics_aVec_zero M hs
  rw [Fin.sum_univ_three, ha0, one_mul]
  exact syz_rel hz

/-- §1.1 (4): a syzygy killed by two rows of an invertible matrix is zero. -/
theorem syz_pair_zero (hm : Moves alg M) (hs : Scaled M) {R : Matrix (Fin 3) (Fin 3) F}
    (hR : IsUnit R.det) {z : Fin 3 → V} (hz : z ∈ SyzW M) (h0 : pairV (R 0) z = 0)
    (h1 : pairV (R 1) z = 0) : z = 0 := by
  have he := syz_ev_zero hs hz
  rw [ev_eq_bF (M := M) hR, Fin.sum_univ_three, h0, h1, mul_zero, mul_zero, zero_add,
    zero_add] at he
  have hw : pairV (R 2) z ∈ J M :=
    H_mem_J (mem_V0_iff.mp (pairV_mem (R 2) (syz_mem hz))).1
  have h2 := bF_cancel hm hs hR 2 hw he
  funext j
  rw [comp_eq_pair hR z j, Fin.sum_univ_three, h0, h1, h2]
  simp

/-- Completion of two independent vectors of `F³` to an invertible matrix. -/
theorem exists_det_ne {p q : Fin 3 → F} (hpq : LinearIndependent F ![p, q]) :
    ∃ s : Fin 3 → F, IsUnit (Matrix.det (![p, q, s] : Matrix (Fin 3) (Fin 3) F)) := by
  classical
  have hc := crossProduct_ne_zero_iff_linearIndependent.mpr hpq
  obtain ⟨i, hi⟩ : ∃ i, crossProduct p q i ≠ 0 := by
    by_contra h
    push Not at h
    exact hc (funext h)
  refine ⟨Pi.single i 1, isUnit_iff_ne_zero.mpr ?_⟩
  rw [← triple_product_eq_det, triple_product_permutation, triple_product_permutation,
    single_dotProduct, one_mul]
  exact hi

/-- §1.1 (5): two independent syzygies of `W` never live over a subspace of dimension `≤ 2`. -/
theorem syz_two_false (hm : Moves alg M) {X : Submodule F V} (hX : X ≤ V0 M)
    (hX2 : finrank F X ≤ 2) {z₁ z₂ : Fin 3 → V} (h₁ : ∀ j, z₁ j ∈ X) (h₂ : ∀ j, z₂ j ∈ X)
    (e₁ : z₁ ∈ SyzW M) (e₂ : z₂ ∈ SyzW M) (hind : LinearIndependent F ![z₁, z₂]) : False := by
  have hXH : X ≤ H M := hX.trans fun _ h => (mem_V0_iff.mp h).1
  have hmem (z : Fin 3 → V) (hz : ∀ j, z j ∈ X) (e : z ∈ SyzW M) :
      z ∈ cube X ⊓ LinearMap.ker (ev3 M) :=
    Submodule.mem_inf.mpr ⟨mem_cube.mpr hz, (Submodule.mem_inf.mp e).2⟩
  have hle : Submodule.span F (Set.range ![z₁, z₂]) ≤ cube X ⊓ LinearMap.ker (ev3 M) := by
    rw [Submodule.span_le]
    rintro _ ⟨i, rfl⟩
    fin_cases i
    · exact hmem z₁ h₁ e₁
    · exact hmem z₂ h₂ e₂
  have h2 := Submodule.finrank_mono hle
  rw [finrank_span_eq_card hind, Fintype.card_fin] at h2
  have hsb : finrank F ↥(cube X ⊓ LinearMap.ker (ev3 M)) + finrank F (subP1 M X) ≤
      3 * finrank F X := syz_bound X
  by_cases hb : X = ⊥
  · subst hb
    rw [finrank_bot] at hsb
    omega
  · have g1 := degree_one_growth hm X (fun _ h => H_mem_J (hXH h)) hb
    by_cases hX2' : finrank F X = 2
    · have g2 := degree_two_growth hm X hXH (by omega)
      omega
    · omega

/-- Coordinates on `V` that are injective on `W`. -/
theorem exists_coordW (hW : finrank F (V0 M) = 3) :
    ∃ κ : V →ₗ[F] (Fin 3 → F), ∀ w ∈ V0 M, κ w = 0 → w = 0 := by
  obtain ⟨g, hg⟩ := LinearMap.exists_leftInverse_of_injective (V0 M).subtype (V0 M).ker_subtype
  let b := Module.finBasisOfFinrankEq F (V0 M) hW
  refine ⟨b.equivFun.toLinearMap ∘ₗ g, fun w hw h0 => ?_⟩
  have h1 : g w = 0 := by
    simpa using h0
  have h2 : g w = ⟨w, hw⟩ := by
    have := congrArg (fun f => f ⟨w, hw⟩) hg
    simpa using this
  rw [h2] at h1
  exact congrArg Subtype.val h1

/-- The coordinate matrix of a triple: column `j` holds `κ(zⱼ)`. -/
def zMat (κ : V →ₗ[F] (Fin 3 → F)) (z : Fin 3 → V) : Matrix (Fin 3) (Fin 3) F :=
  Matrix.of fun k j => κ (z j) k

theorem kappa_pair (κ : V →ₗ[F] (Fin 3 → F)) (v : Fin 3 → F) (z : Fin 3 → V) (k : Fin 3) :
    κ (pairV v z) k = ∑ j, v j * κ (z j) k := by
  simp [pairV, map_sum, map_smul, Finset.sum_apply]

theorem zMat_mulVec (κ : V →ₗ[F] (Fin 3 → F)) (v : Fin 3 → F) (z : Fin 3 → V) :
    (zMat κ z).mulVec v = κ (pairV v z) := by
  funext k
  rw [kappa_pair]
  simp only [Matrix.mulVec, dotProduct, zMat, Matrix.of_apply]
  exact Finset.sum_congr rfl fun j _ => mul_comm _ _

theorem zMat_add_smul (κ : V →ₗ[F] (Fin 3 → F)) (x y : Fin 3 → V) (t : F) :
    zMat κ (x + t • y) = zMat κ x + t • zMat κ y := by
  ext k j
  simp [zMat]

theorem zMat_smul (κ : V →ₗ[F] (Fin 3 → F)) (x : Fin 3 → V) (t : F) :
    zMat κ (t • x) = t • zMat κ x := by
  ext k j
  simp [zMat]

/-- Three vectors with vanishing determinant, the first two independent. -/
theorem third_mem_of_det {a b c : Fin 3 → F} (hab : LinearIndependent F ![a, b])
    (hd : Matrix.det (Matrix.of ![b, a, c]) = 0) :
    ∃ s t : F, c = s • a + t • b := by
  obtain ⟨w, hw0, hw⟩ := Matrix.exists_vecMul_eq_zero_iff.mpr hd
  have hsum : w 1 • a + w 0 • b + w 2 • c = 0 := by
    funext j
    have := congrFun hw j
    simp only [Matrix.vecMul, dotProduct, Fin.sum_univ_three, Matrix.of_apply, Matrix.cons_val_zero,
      Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons,
      Pi.zero_apply] at this
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply]
    linear_combination this
  by_cases h2 : w 2 = 0
  · exfalso
    rw [h2, zero_smul, add_zero] at hsum
    obtain ⟨g1, g0⟩ := LinearIndependent.pair_iff.mp hab _ _ hsum
    apply hw0
    funext i
    fin_cases i
    · exact g0
    · exact g1
    · exact h2
  · refine ⟨-((w 2)⁻¹ * w 1), -((w 2)⁻¹ * w 0), ?_⟩
    funext j
    have hj := congrFun hsum j
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at hj ⊢
    calc c j = (w 2)⁻¹ * (w 2 * c j) := by rw [← mul_assoc, inv_mul_cancel₀ h2, one_mul]
      _ = _ := by linear_combination (w 2)⁻¹ * hj

/-- §1.2: in an identically singular pencil the two kernel lines of a basis coincide. Here
`z₁, z₂` are independent syzygies, `R₀ ⊥ z₁`, `R₁ ⊥ z₂` for an invertible `R`, and the pencil
`zMat z₁ + T·zMat z₂` is singular at two distinct nonzero `T`; with `w = 0` this is
impossible. -/
theorem singular_pencil_false (hm : Moves alg M) (hs : Scaled M) (hw : finrank F (Isp M) = 0)
    {κ : V →ₗ[F] (Fin 3 → F)} (hκ : ∀ w ∈ V0 M, κ w = 0 → w = 0)
    {z₁ z₂ : Fin 3 → V} (e₁ : z₁ ∈ SyzW M) (e₂ : z₂ ∈ SyzW M)
    (hind : LinearIndependent F ![z₁, z₂]) {R : Matrix (Fin 3) (Fin 3) F} (hR : IsUnit R.det)
    (hp : pairV (R 0) z₁ = 0) (hq : pairV (R 1) z₂ = 0) {T₁ T₂ : F} (hT₁ : T₁ ≠ 0)
    (hT₂ : T₂ ≠ 0) (hT : T₁ ≠ T₂) (hd₁ : (zMat κ z₁ + T₁ • zMat κ z₂).det = 0)
    (hd₂ : (zMat κ z₁ + T₂ • zMat κ z₂).det = 0) : False := by
  classical
  set u := pairV (R 1) z₁ with hu
  set f := pairV (R 2) z₁ with hf
  set v := pairV (R 0) z₂ with hv
  set g := pairV (R 2) z₂ with hg
  have huW : u ∈ V0 M := pairV_mem _ (syz_mem e₁)
  have hfW : f ∈ V0 M := pairV_mem _ (syz_mem e₁)
  have hvW : v ∈ V0 M := pairV_mem _ (syz_mem e₂)
  have hgW : g ∈ V0 M := pairV_mem _ (syz_mem e₂)
  -- the determinant along the new basis
  have hdet (T : F) (hT0 : (zMat κ z₁ + T • zMat κ z₂).det = 0) :
      T * Matrix.det (Matrix.of ![κ v, κ u, κ f]) +
        T ^ 2 * Matrix.det (Matrix.of ![κ v, κ u, κ g]) = 0 := by
    have hN : ((zMat κ z₁ + T • zMat κ z₂) * R.transpose).det = 0 := by
      rw [Matrix.det_mul, hT0, zero_mul]
    have hent (kk i : Fin 3) : ((zMat κ z₁ + T • zMat κ z₂) * R.transpose) kk i =
        κ (pairV (R i) z₁) kk + T * κ (pairV (R i) z₂) kk := by
      rw [kappa_pair, kappa_pair]
      simp only [Matrix.mul_apply, Matrix.add_apply, Matrix.smul_apply, zMat, Matrix.of_apply,
        Matrix.transpose_apply, smul_eq_mul, Fin.sum_univ_three]
      ring
    rw [Matrix.det_fin_three] at hN
    simp only [hent] at hN
    have k0 : κ (pairV (R 0) z₁) = 0 := by rw [hp, map_zero]
    have k1 : κ (pairV (R 1) z₂) = 0 := by rw [hq, map_zero]
    rw [k0, k1] at hN
    simp only [Matrix.det_fin_three, Matrix.of_apply]
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons,
      Matrix.tail_cons, Pi.zero_apply] at hN ⊢
    linear_combination hN
  have hA := hdet T₁ hd₁
  have hB := hdet T₂ hd₂
  set D₁ := Matrix.det (Matrix.of ![κ v, κ u, κ f])
  set D₂ := Matrix.det (Matrix.of ![κ v, κ u, κ g])
  have hA' : D₁ + T₁ * D₂ = 0 := by
    have : T₁ * (D₁ + T₁ * D₂) = 0 := by linear_combination hA
    exact (mul_eq_zero.mp this).resolve_left hT₁
  have hB' : D₁ + T₂ * D₂ = 0 := by
    have : T₂ * (D₁ + T₂ * D₂) = 0 := by linear_combination hB
    exact (mul_eq_zero.mp this).resolve_left hT₂
  have hD₂ : D₂ = 0 := by
    have : (T₁ - T₂) * D₂ = 0 := by linear_combination hA' - hB'
    exact (mul_eq_zero.mp this).resolve_left (sub_ne_zero.mpr hT)
  have hD₁ : D₁ = 0 := by linear_combination hA' - T₁ * hD₂
  -- `u, v ≠ 0`
  have hu0 : u ≠ 0 := fun h0 => hind.ne_zero 0 (by
    simpa using syz_pair_zero hm hs hR e₁ hp h0)
  have hv0 : v ≠ 0 := fun h0 => hind.ne_zero 1 (by
    simpa using syz_pair_zero hm hs hR e₂ h0 hq)
  have hκu : κ u ≠ 0 := fun h0 => hu0 (hκ u huW h0)
  -- transfer of linear relations from coordinates to `W`
  have htr {w w₁ w₂ : V} (hw' : w ∈ V0 M) (hw₁ : w₁ ∈ V0 M) (hw₂ : w₂ ∈ V0 M) {s t : F}
      (h : κ w = s • κ w₁ + t • κ w₂) : w = s • w₁ + t • w₂ := by
    have hmem : w - (s • w₁ + t • w₂) ∈ V0 M :=
      sub_mem hw' (add_mem ((V0 M).smul_mem _ hw₁) ((V0 M).smul_mem _ hw₂))
    have := hκ _ hmem (by rw [map_sub, map_add, map_smul, map_smul, h, sub_self])
    exact sub_eq_zero.mp this
  -- the relations of the two syzygies in the new forms
  have r₁ : bF M R 1 * u + bF M R 2 * f = 0 := by
    have := syz_ev_zero hs e₁
    rw [ev_eq_bF (M := M) hR, Fin.sum_univ_three, hp, mul_zero, zero_add] at this
    exact this
  have r₂ : bF M R 0 * v + bF M R 2 * g = 0 := by
    have := syz_ev_zero hs e₂
    rw [ev_eq_bF (M := M) hR, Fin.sum_univ_three, hq, mul_zero, add_zero] at this
    exact this
  by_cases hli : LinearIndependent F ![κ u, κ v]
  · -- all six components lie in `span(u, v)`
    obtain ⟨s₁, t₁, hf'⟩ := third_mem_of_det hli hD₁
    obtain ⟨s₂, t₂, hg'⟩ := third_mem_of_det hli hD₂
    have hfX := htr hfW huW hvW hf'
    have hgX := htr hgW huW hvW hg'
    let X := Submodule.span F (Set.range ![u, v])
    have huX : u ∈ X := Submodule.subset_span ⟨0, rfl⟩
    have hvX : v ∈ X := Submodule.subset_span ⟨1, rfl⟩
    have hXW : X ≤ V0 M := by
      rw [Submodule.span_le]
      rintro _ ⟨i, rfl⟩
      fin_cases i
      · exact huW
      · exact hvW
    have hX2 : finrank F X ≤ 2 := by
      have := finrank_range_le_card (R := F) ![u, v]
      rwa [Fintype.card_fin] at this
    have hfX' : f ∈ X := by rw [hfX]; exact add_mem (X.smul_mem _ huX) (X.smul_mem _ hvX)
    have hgX' : g ∈ X := by rw [hgX]; exact add_mem (X.smul_mem _ huX) (X.smul_mem _ hvX)
    refine syz_two_false hm hXW hX2 (fun j => ?_) (fun j => ?_) e₁ e₂ hind
    · rw [comp_eq_pair hR z₁ j, Fin.sum_univ_three, hp]
      exact add_mem (add_mem (X.smul_mem _ X.zero_mem) (X.smul_mem _ huX)) (X.smul_mem _ hfX')
    · rw [comp_eq_pair hR z₂ j, Fin.sum_univ_three, hq]
      exact add_mem (add_mem (X.smul_mem _ hvX) (X.smul_mem _ X.zero_mem)) (X.smul_mem _ hgX')
  · -- `v = λ u`: the frame lever (8)–(10) gives a nonzero inner vector
    obtain ⟨lam, hlam⟩ : ∃ lam : F, lam • κ u = κ v := by
      by_contra hne
      push Not at hne
      exact hli ((LinearIndependent.pair_iff' hκu).mpr hne)
    have hvu : v = lam • u := by
      have := htr hvW huW huW (s := lam) (t := 0) (by rw [← hlam, zero_smul, add_zero])
      rw [this, zero_smul, add_zero]
    have hlam0 : lam ≠ 0 := by
      rintro rfl
      exact hv0 (by rw [hvu, zero_smul])
    have e0 := sum_R_bF (M := M) hR 0
    rw [basics_aVec_zero M hs] at e0
    set b₀ := bF M R 0
    set b₁ := bF M R 1
    set b₂ := bF M R 2
    let h : V := R 2 0 • u - R 1 0 • f - (R 0 0 * lam⁻¹) • g
    have hhW : h ∈ V0 M :=
      sub_mem (sub_mem ((V0 M).smul_mem _ huW) ((V0 M).smul_mem _ hfW))
        ((V0 M).smul_mem _ hgW)
    have hil : lam⁻¹ * lam = 1 := inv_mul_cancel₀ hlam0
    have hb2h : b₂ * h = u := by
      funext t
      have x1 := congrFun r₁ t
      have x2 := congrFun r₂ t
      have x0 := congrFun e0 t
      rw [hvu] at x2
      simp only [Fin.sum_univ_three, Pi.add_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul,
        Pi.zero_apply, Pi.one_apply] at x1 x2 x0 ⊢
      simp only [h, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
      linear_combination (-(R 1 0)) * x1 - (R 0 0 * lam⁻¹) * x2 + u t * x0 +
        R 0 0 * b₀ t * u t * hil
    have hJ (w : V) (hw' : w ∈ V0 M) (i : Fin 3) (w' : V) (hw'' : w' ∈ V0 M) :
        bF M R i * w + w' ∈ J M :=
      H_mem_J (add_mem (bF_mul_mem hs i hw') (mem_V0_iff.mp hw'').1)
    have hb1h : b₁ * h = -f := by
      have hz : b₂ * (b₁ * h + f) = 0 := by
        funext t
        have x1 := congrFun r₁ t
        have y := congrFun hb2h t
        simp only [Pi.add_apply, Pi.mul_apply, Pi.zero_apply] at x1 y ⊢
        linear_combination b₁ t * y + x1
      have := bF_cancel hm hs hR 2 (hJ h hhW 1 f hfW) hz
      exact eq_neg_of_add_eq_zero_left this
    have hb0h : b₀ * h = -(lam⁻¹ • g) := by
      have hz : b₂ * (b₀ * h + lam⁻¹ • g) = 0 := by
        funext t
        have x2 := congrFun r₂ t
        have y := congrFun hb2h t
        rw [hvu] at x2
        simp only [Pi.add_apply, Pi.mul_apply, Pi.zero_apply, Pi.smul_apply,
          smul_eq_mul] at x2 y ⊢
        linear_combination b₀ t * y + lam⁻¹ * x2 - b₀ t * u t * hil
      have := bF_cancel hm hs hR 2 (hJ h hhW 0 _ ((V0 M).smul_mem _ hgW)) hz
      exact eq_neg_of_add_eq_zero_left this
    have hbW (i : Fin 3) : bF M R i * h ∈ V0 M := by
      fin_cases i
      · change b₀ * h ∈ V0 M
        rw [hb0h]; exact neg_mem ((V0 M).smul_mem _ hgW)
      · change b₁ * h ∈ V0 M
        rw [hb1h]; exact neg_mem hfW
      · change b₂ * h ∈ V0 M
        rw [hb2h]; exact huW
    have haW (j : Fin 3) : aVec M j * h ∈ V0 M := by
      rw [← sum_R_bF (M := M) hR j, Finset.sum_mul]
      exact Submodule.sum_mem _ fun i _ => by rw [smul_mul_assoc]; exact (V0 M).smul_mem _ (hbW i)
    have hI : h ∈ Isp M := mem_Isp_iff.mpr ⟨hhW, haW 1, haW 2⟩
    rw [Submodule.finrank_eq_zero.mp hw, Submodule.mem_bot] at hI
    apply hu0
    rw [← hb2h, hI, mul_zero]

/-- In a subspace of dimension `≤ 1` containing `p ≠ 0`, every vector is a multiple of `p`. -/
theorem smul_of_finrank_le_one {N : Type*} [AddCommGroup N] [Module F N] [FiniteDimensional F N]
    {P : Submodule F N} (hP : finrank F P ≤ 1) {p v : N} (hp : p ∈ P) (hp0 : p ≠ 0) (hv : v ∈ P) : ∃ a : F, a • p = v := by
  by_contra hne
  push Not at hne
  have hli := (LinearIndependent.pair_iff' hp0).mpr hne
  have hle : Submodule.span F (Set.range ![p, v]) ≤ P := by
    rw [Submodule.span_le]
    rintro _ ⟨i, rfl⟩
    fin_cases i
    · exact hp
    · exact hv
  have := Submodule.finrank_mono hle
  rw [finrank_span_eq_card hli, Fintype.card_fin] at this
  omega

/-- §1.1 (4): the kernel of `v ↦ ⟨v, z⟩` has dimension `≤ 1` for a nonzero syzygy. -/
theorem ker_pairR_le_one (hm : Moves alg M) (hs : Scaled M) {z : Fin 3 → V} (hz : z ∈ SyzW M)
    (hz0 : z ≠ 0) : finrank F (LinearMap.ker (pairR z)) ≤ 1 := by
  by_contra hlt
  push Not at hlt
  set P := LinearMap.ker (pairR z)
  have : Nontrivial P := Module.nontrivial_of_finrank_pos (R := F) (by omega)
  obtain ⟨p', hp'⟩ := exists_ne (0 : P)
  obtain ⟨q', hq'⟩ := exists_linearIndependent_pair_of_one_lt_finrank hlt hp'
  have hli : LinearIndependent F ![(p' : Fin 3 → F), (q' : Fin 3 → F)] := by
    rw [LinearIndependent.pair_iff] at hq' ⊢
    intro a b h
    exact hq' a b (Subtype.ext (by simpa using h))
  obtain ⟨s', hs'⟩ := exists_det_ne hli
  have e0 : pairV ((![(p' : Fin 3 → F), q', s'] : Matrix (Fin 3) (Fin 3) F) 0) z = 0 :=
    LinearMap.mem_ker.mp p'.2
  have e1 : pairV ((![(p' : Fin 3 → F), q', s'] : Matrix (Fin 3) (Fin 3) F) 1) z = 0 :=
    LinearMap.mem_ker.mp q'.2
  exact hz0 (syz_pair_zero hm hs hs' hz e0 e1)

/-- `dim Syz(W) = 2` under `w = 0`, `dim H = 7`, `dim W = 3`. -/
theorem finrank_syzW_two (hm : Moves alg M) (hn : finrank F (H M) = 7)
    (hW : finrank F (V0 M) = 3) (hw : finrank F (Isp M) = 0) : finrank F (SyzW M) = 2 := by
  have hWH := H_le_WP1_of_w0 hm hn hW hw
  have hmapH : (cube (V0 M)).map (ev3 M) ≤ H M := by
    rintro _ ⟨x, hx, rfl⟩
    have hx' := mem_cube.mp hx
    rw [ev3_apply]
    exact add_mem (add_mem (mem_V0_iff.mp (hx' 0)).1 (mem_V0_iff.mp (hx' 1)).2.1)
      (mem_V0_iff.mp (hx' 2)).2.2
  have h1 := Submodule.finrank_mono (hWH.trans (subP1_le_map_cube (M := M) (V0 M)))
  have h2 := Submodule.finrank_mono hmapH
  have h3 := finrank_inf_ker_add (cube (V0 M)) (ev3 M)
  rw [finrank_cube, hW] at h3
  change finrank F ↥(cube (V0 M) ⊓ LinearMap.ker (ev3 M)) = 2
  omega

/-- A basis `x, y` of `Syz(W)`. -/
theorem syzW_basis (h2 : finrank F (SyzW M) = 2) :
    ∃ x y : Fin 3 → V, x ∈ SyzW M ∧ y ∈ SyzW M ∧ LinearIndependent F ![x, y] ∧
      ∀ z ∈ SyzW M, ∃ α β : F, z = α • x + β • y := by
  let b := Module.finBasisOfFinrankEq F (SyzW M) h2
  refine ⟨b 0, b 1, (b 0).2, (b 1).2, ?_, fun z hz => ?_⟩
  · have hb := b.linearIndependent
    rw [LinearIndependent.pair_iff]
    intro s t h
    have := Fintype.linearIndependent_iff.mp hb ![s, t]
      (Subtype.ext (by simpa [Fin.sum_univ_two] using h))
    exact ⟨this 0, this 1⟩
  · refine ⟨b.repr ⟨z, hz⟩ 0, b.repr ⟨z, hz⟩ 1, ?_⟩
    have := congrArg Subtype.val (b.sum_repr ⟨z, hz⟩)
    rw [Fin.sum_univ_two] at this
    simpa using this.symm

/-- §1.2–§1.3: finitely many lines of `F³` contain every kernel vector of a nonzero syzygy. -/
theorem bad_lines (hm : Moves alg M) (hs : Scaled M) (hW : finrank F (V0 M) = 3)
    (hw : finrank F (Isp M) = 0) {x y : Fin 3 → V} (hx : x ∈ SyzW M) (hy : y ∈ SyzW M)
    (hxy : LinearIndependent F ![x, y]) (hspan : ∀ z ∈ SyzW M, ∃ α β : F, z = α • x + β • y) :
    ∃ L : Finset (Submodule F (Fin 3 → F)), (∀ P ∈ L, finrank F P ≤ 1) ∧
      ∀ v : Fin 3 → F, ∀ z ∈ SyzW M, z ≠ 0 → pairV v z = 0 → ∃ P ∈ L, v ∈ P := by
  classical
  let _ : Infinite F := infinite_ratFunc k
  obtain ⟨κ, hκ⟩ := exists_coordW hW
  have hx0 : x ≠ 0 := hxy.ne_zero 0
  have hy0 : y ≠ 0 := hxy.ne_zero 1
  have hxty (t : F) : x + t • y ≠ 0 := by
    intro h
    have := LinearIndependent.pair_iff.mp hxy 1 t (by rw [one_smul]; exact h)
    exact one_ne_zero this.1
  have hmemS (t : F) : x + t • y ∈ SyzW M := add_mem hx ((SyzW M).smul_mem t hy)
  -- zero test in coordinates
  have hzero {z : Fin 3 → V} (hz : z ∈ SyzW M) (v : Fin 3 → F) :
      pairV v z = 0 ↔ (zMat κ z).mulVec v = 0 := by
    rw [zMat_mulVec]
    constructor
    · intro h; rw [h, map_zero]
    · exact hκ _ (pairV_mem v (syz_mem hz))
  set A := zMat κ x
  set B := zMat κ y
  let P : Polynomial F :=
    (A.map Polynomial.C + (Polynomial.X : Polynomial F) • B.map Polynomial.C).det
  have hP (t : F) : P.eval t = (A + t • B).det := by
    simp only [P, Matrix.det_fin_three]
    simp [Matrix.add_apply, Matrix.smul_apply, Matrix.map_apply]
    ring
  by_cases hP0 : P ≠ 0
  · -- regular pencil: the kernel of `y` and the kernels at the roots
    refine ⟨insert (LinearMap.ker (pairR y))
      (P.roots.toFinset.image fun t => LinearMap.ker (pairR (x + t • y))), ?_, ?_⟩
    · intro Q hQ
      rcases Finset.mem_insert.mp hQ with rfl | hQ
      · exact ker_pairR_le_one hm hs hy hy0
      · obtain ⟨t, -, rfl⟩ := Finset.mem_image.mp hQ
        exact ker_pairR_le_one hm hs (hmemS t) (hxty t)
    · intro v z hz hz0 hv
      by_cases hv0 : v = 0
      · exact ⟨_, Finset.mem_insert_self _ _, by rw [hv0]; exact Submodule.zero_mem _⟩
      obtain ⟨α, β, rfl⟩ := hspan z hz
      by_cases hα : α = 0
      · refine ⟨_, Finset.mem_insert_self _ _, LinearMap.mem_ker.mpr ?_⟩
        rw [hα, zero_smul, zero_add] at hz0 hv
        have hβ : β ≠ 0 := by rintro rfl; exact hz0 (zero_smul _ _)
        rw [pairR_apply]
        have : β • pairV v y = 0 := by
          rw [← hv]; simp [pairV, Finset.smul_sum, smul_comm β]
        exact (smul_eq_zero.mp this).resolve_left hβ
      · set t := α⁻¹ * β
        have hv' : pairV v (x + t • y) = 0 := by
          have : α • pairV v (x + t • y) = 0 := by
            rw [← hv]
            simp only [pairV, Pi.add_apply, Pi.smul_apply, Finset.smul_sum, smul_add, t]
            refine Finset.sum_congr rfl fun j _ => ?_
            simp only [smul_smul]
            congr 2
            · ring
            · field_simp
          exact (smul_eq_zero.mp this).resolve_left hα
        refine ⟨_, Finset.mem_insert_of_mem (Finset.mem_image.mpr ⟨t, ?_, rfl⟩),
          LinearMap.mem_ker.mpr hv'⟩
        rw [Multiset.mem_toFinset, Polynomial.mem_roots hP0, Polynomial.IsRoot, hP]
        rw [hzero (hmemS t), zMat_add_smul] at hv'
        exact Matrix.exists_mulVec_eq_zero_iff.mp ⟨v, hv0, hv'⟩
  · -- identically singular pencil: a common kernel line
    push Not at hP0
    have hsing (t : F) : (A + t • B).det = 0 := by rw [← hP, hP0, Polynomial.eval_zero]
    by_cases hcom : ∃ p : Fin 3 → F, p ≠ 0 ∧ pairV p x = 0 ∧ pairV p y = 0
    · obtain ⟨p, hp0, hpx, hpy⟩ := hcom
      refine ⟨{LinearMap.ker (pairR x)}, ?_, ?_⟩
      · intro Q hQ
        rw [Finset.mem_singleton.mp hQ]
        exact ker_pairR_le_one hm hs hx hx0
      · intro v z hz hz0 hv
        refine ⟨_, Finset.mem_singleton_self _, LinearMap.mem_ker.mpr ?_⟩
        obtain ⟨α, β, rfl⟩ := hspan z hz
        have hpz : p ∈ LinearMap.ker (pairR (α • x + β • y)) := by
          rw [LinearMap.mem_ker, pairR_apply]
          have e : pairV p (α • x + β • y) = α • pairV p x + β • pairV p y := by
            simp only [pairV, Pi.add_apply, Pi.smul_apply, smul_add, Finset.sum_add_distrib,
              Finset.smul_sum, smul_comm α (p _), smul_comm β (p _)]
          rw [e, hpx, hpy, smul_zero, smul_zero, add_zero]
        obtain ⟨a, rfl⟩ := smul_of_finrank_le_one (ker_pairR_le_one hm hs hz hz0) hpz hp0
          (LinearMap.mem_ker.mpr hv)
        rw [pairR_apply]
        simp only [pairV, Pi.smul_apply, smul_eq_mul, mul_smul, ← Finset.smul_sum]
        change a • pairV p x = 0
        rw [hpx, smul_zero]
    · exfalso
      push Not at hcom
      obtain ⟨p, hp0, hpA⟩ := Matrix.exists_mulVec_eq_zero_iff.mpr (by simpa using hsing 0)
      obtain ⟨q, hq0, hqA⟩ := Matrix.exists_mulVec_eq_zero_iff.mpr (by simpa using hsing 1)
      have hpx : pairV p x = 0 := (hzero hx p).mpr hpA
      have hqz : pairV q (x + (1 : F) • y) = 0 := by
        rw [hzero (hmemS 1), zMat_add_smul, one_smul]; exact hqA
      have hpq : LinearIndependent F ![p, q] := by
        rw [LinearIndependent.pair_iff' hp0]
        intro a ha
        subst ha
        apply hcom p hp0 hpx
        have e : pairV (a • p) (x + (1 : F) • y) = a • (pairV p x + pairV p y) := by
          simp only [pairV, Pi.add_apply, Pi.smul_apply, one_smul, smul_add,
            Finset.sum_add_distrib, Finset.smul_sum, smul_smul, smul_eq_mul]
        rw [e, hpx, zero_add] at hqz
        have ha0 : a ≠ 0 := by rintro rfl; exact hq0 (zero_smul _ _)
        exact (smul_eq_zero.mp hqz).resolve_left ha0
      obtain ⟨s', hs'⟩ := exists_det_ne hpq
      have hind : LinearIndependent F ![x, x + (1 : F) • y] := by
        rw [LinearIndependent.pair_iff] at hxy ⊢
        intro a b h
        have := hxy (a + b) b (by
          rw [← h]; funext j t
          simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, one_mul]; ring)
        exact ⟨by linear_combination this.1 - this.2, this.2⟩
      have hT (T : F) (hT : 1 + T ≠ 0) :
          (zMat κ x + T • zMat κ (x + (1 : F) • y)).det = 0 := by
        have e : zMat κ x + T • zMat κ (x + (1 : F) • y) =
            (1 + T) • (A + (T / (1 + T)) • B) := by
          rw [zMat_add_smul]
          ext i j
          simp only [Matrix.add_apply, Matrix.smul_apply, smul_eq_mul, one_mul, A, B]
          field_simp
          ring
        rw [e, Matrix.det_smul, hsing, mul_zero]
      obtain ⟨T₁, hT₁⟩ := Infinite.exists_notMem_finset ({0, -1} : Finset F)
      obtain ⟨T₂, hT₂⟩ := Infinite.exists_notMem_finset ({0, -1, T₁} : Finset F)
      simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hT₁ hT₂
      have hne (T : F) (h : T ≠ -1) : 1 + T ≠ 0 := by
        intro h'; exact h (by linear_combination h')
      exact singular_pencil_false hm hs hw hκ hx (hmemS 1) hind hs' hpx hqz hT₁.1 hT₂.1
        (Ne.symm hT₂.2.2) (hT T₁ (hne _ hT₁.2)) (hT T₂ (hne _ hT₂.2.1))

theorem pairV_single (j : Fin 3) (z : Fin 3 → V) : pairV (Pi.single j 1) z = z j := by
  simp [pairV, Pi.single_apply]

theorem pairV_lin (α β : F) (p q : Fin 3 → F) (z : Fin 3 → V) :
    pairV (α • p + β • q) z = α • pairV p z + β • pairV q z := by
  simp only [pairV, Pi.add_apply, Pi.smul_apply, add_smul, Finset.sum_add_distrib,
    Finset.smul_sum, smul_smul, smul_eq_mul]

/-- §1.3, (12): a good plane. There is an invertible `R` with rows `p = R₀`, `q = R₁` such that
`⟨p, ·⟩` and `⟨q, ·⟩` are injective on `Syz(W)`, every nonzero syzygy has independent values at
`p` and `q`, and the two image planes `W_p`, `W_q` meet in dimension `≤ 1`. -/
theorem good_plane (hm : Moves alg M) (hs : Scaled M) (hn : finrank F (H M) = 7)
    (hW : finrank F (V0 M) = 3) (hw : finrank F (Isp M) = 0) :
    ∃ R : Matrix (Fin 3) (Fin 3) F, IsUnit R.det ∧
      (∀ z ∈ SyzW M, pairV (R 0) z = 0 → z = 0) ∧
      (∀ z ∈ SyzW M, pairV (R 1) z = 0 → z = 0) ∧
      (∀ z ∈ SyzW M, ∀ α β : F, α • pairV (R 0) z + β • pairV (R 1) z = 0 →
        z = 0 ∨ (α = 0 ∧ β = 0)) ∧
      finrank F ↥((SyzW M).map (pairL (R 0)) ⊓ (SyzW M).map (pairL (R 1))) ≤ 1 := by
  classical
  let _ : Infinite F := infinite_ratFunc k
  obtain ⟨x, y, hx, hy, hxy, hspan⟩ := syzW_basis (finrank_syzW_two hm hn hW hw)
  obtain ⟨L, hL1, hL⟩ := bad_lines hm hs hW hw hx hy hxy hspan
  have htop : finrank F (⊤ : Submodule F (Fin 3 → F)) = 3 := by
    rw [finrank_top, Module.finrank_fin_fun]
  have hne (P : Submodule F (Fin 3 → F)) (hP : finrank F P ≤ 2) : P ≠ ⊤ := by
    rintro rfl; rw [htop] at hP; omega
  -- the first direction
  obtain ⟨p, hp⟩ := Submodule.exists_forall_notMem_of_forall_ne_top
    (fun P : L => (P : Submodule F (Fin 3 → F))) (fun P => hne _ ((hL1 _ P.2).trans (by norm_num)))
  have hp' : ∀ P ∈ L, p ∉ P := fun P hP => hp ⟨P, hP⟩
  set Wp := (SyzW M).map (pairL p)
  have hWpW : Wp ≤ V0 M := by
    rintro _ ⟨z, hz, rfl⟩; exact pairV_mem _ (syz_mem hz)
  have hWp2 : finrank F Wp ≤ 2 := by
    have := Submodule.finrank_map_le (pairL p) (SyzW M)
    rwa [finrank_syzW_two hm hn hW hw] at this
  let Tp := Wp.comap (pairR x) ⊓ Wp.comap (pairR y)
  have hTp : Tp ≠ ⊤ := by
    intro htp
    have hmem (j : Fin 3) : Pi.single j (1 : F) ∈ Tp := htp ▸ Submodule.mem_top
    refine syz_two_false hm hWpW hWp2 (fun j => ?_) (fun j => ?_) hx hy hxy
    · have := (Submodule.mem_inf.mp (hmem j)).1
      rwa [Submodule.mem_comap, pairR_apply, pairV_single] at this
    · have := (Submodule.mem_inf.mp (hmem j)).2
      rwa [Submodule.mem_comap, pairR_apply, pairV_single] at this
  let lp := Submodule.span F (Set.range ![p])
  have hlp : finrank F lp ≤ 1 := by
    have := finrank_range_le_card (R := F) ![p]
    rwa [Fintype.card_fin] at this
  have hplp : p ∈ lp := Submodule.subset_span ⟨0, rfl⟩
  -- the second direction
  let fam : Option L → Submodule F (Fin 3 → F) := fun o =>
    match o with
    | none => Tp
    | some P => lp ⊔ (P : Submodule F (Fin 3 → F))
  obtain ⟨q, hq⟩ := Submodule.exists_forall_notMem_of_forall_ne_top fam (by
    intro o
    cases o with
    | none => exact hTp
    | some P =>
      refine hne _ ?_
      have h1 := Submodule.finrank_sup_add_finrank_inf_eq lp (P : Submodule F (Fin 3 → F))
      have h2 := hL1 _ P.2
      change finrank F ↥(lp ⊔ (P : Submodule F (Fin 3 → F))) ≤ 2
      omega)
  have hqT : q ∉ Tp := hq none
  have hq' : ∀ P ∈ L, q ∉ lp ⊔ P := fun P hP => hq (some ⟨P, hP⟩)
  have hG (z : Fin 3 → V) (hz : z ∈ SyzW M) (α β : F)
      (h : α • pairV p z + β • pairV q z = 0) : z = 0 ∨ (α = 0 ∧ β = 0) := by
    by_contra hc
    push Not at hc
    obtain ⟨hz0, hab⟩ := hc
    rw [← pairV_lin] at h
    obtain ⟨P, hP, hvP⟩ := hL _ z hz hz0 h
    by_cases hβ : β = 0
    · have hα : α ≠ 0 := fun hα0 => hab hα0 hβ
      rw [hβ, zero_smul, add_zero] at hvP
      apply hp' P hP
      have := P.smul_mem α⁻¹ hvP
      rwa [smul_smul, inv_mul_cancel₀ hα, one_smul] at this
    · apply hq' P hP
      have e : q = β⁻¹ • ((α • p + β • q) - α • p) := by
        rw [add_sub_cancel_left, smul_smul, inv_mul_cancel₀ hβ, one_smul]
      rw [e]
      exact Submodule.smul_mem _ _ (sub_mem (Submodule.mem_sup_right hvP)
        (Submodule.mem_sup_left (lp.smul_mem _ hplp)))
  have hx0 : x ≠ 0 := hxy.ne_zero 0
  have hpq : LinearIndependent F ![p, q] := by
    rw [LinearIndependent.pair_iff]
    intro α β h
    refine (hG x hx α β ?_).resolve_left hx0
    rw [← pairV_lin, h]
    simp [pairV]
  obtain ⟨s', hs'⟩ := exists_det_ne hpq
  refine ⟨![p, q, s'], hs', fun z hz h => ?_, fun z hz h => ?_, fun z hz α β h => hG z hz α β h,
    ?_⟩
  · by_contra hz0
    obtain ⟨P, hP, hvP⟩ := hL p z hz hz0 h
    exact hp' P hP hvP
  · by_contra hz0
    obtain ⟨P, hP, hvP⟩ := hL q z hz hz0 h
    exact hq' P hP (Submodule.mem_sup_right hvP)
  · change finrank F ↥(Wp ⊓ (SyzW M).map (pairL q)) ≤ 1
    have hWq2 : finrank F ((SyzW M).map (pairL q)) ≤ 2 := by
      have := Submodule.finrank_map_le (pairL q) (SyzW M)
      rwa [finrank_syzW_two hm hn hW hw] at this
    have hlt : Wp ⊓ (SyzW M).map (pairL q) < (SyzW M).map (pairL q) := by
      refine lt_of_le_of_ne inf_le_right fun he => hqT ?_
      have hle : (SyzW M).map (pairL q) ≤ Wp := he ▸ inf_le_left
      exact Submodule.mem_inf.mpr ⟨hle ⟨x, hx, rfl⟩, hle ⟨y, hy, rfl⟩⟩
    have := Submodule.finrank_lt_finrank_of_lt hlt
    omega

/-- Squaring is additive in characteristic 2: the entrywise square of `R⁻¹` inverts the entrywise
square of `R`. -/
theorem frob_inv (hTwo : (2 : F) = 0) {R : Matrix (Fin 3) (Fin 3) F} (hR : IsUnit R.det)
    (kk i : Fin 3) : ∑ j, R kk j ^ 2 * R⁻¹ j i ^ 2 = if kk = i then 1 else 0 := by
  have m := mul_inv_entry hR kk i
  rw [Fin.sum_univ_three] at m ⊢
  split_ifs at m ⊢
  · linear_combination (R kk 0 * R⁻¹ 0 i + R kk 1 * R⁻¹ 1 i + R kk 2 * R⁻¹ 2 i + 1) * m -
      (R kk 0 * R⁻¹ 0 i * (R kk 1 * R⁻¹ 1 i) + R kk 0 * R⁻¹ 0 i * (R kk 2 * R⁻¹ 2 i) +
        R kk 1 * R⁻¹ 1 i * (R kk 2 * R⁻¹ 2 i)) * hTwo
  · linear_combination (R kk 0 * R⁻¹ 0 i + R kk 1 * R⁻¹ 1 i + R kk 2 * R⁻¹ 2 i) * m -
      (R kk 0 * R⁻¹ 0 i * (R kk 1 * R⁻¹ 1 i) + R kk 0 * R⁻¹ 0 i * (R kk 2 * R⁻¹ 2 i) +
        R kk 1 * R⁻¹ 1 i * (R kk 2 * R⁻¹ 2 i)) * hTwo

/-- `h_k = Σⱼ R_kⱼ² eⱼ` with `eⱼ = Σᵢ (R⁻¹)ⱼᵢ² hᵢ`. -/
theorem back_of_new (hTwo : (2 : F) = 0) {R : Matrix (Fin 3) (Fin 3) F} (hR : IsUnit R.det)
    (h : Fin 3 → V) (kk : Fin 3) :
    h kk = ∑ j, R kk j ^ 2 • ∑ i, R⁻¹ j i ^ 2 • h i := by
  have hf := frob_inv hTwo hR kk
  simp only [Finset.smul_sum, smul_smul]
  rw [Finset.sum_comm]
  simp only [← Finset.sum_smul, hf, ite_smul, one_smul, zero_smul, Finset.sum_ite_eq,
    Finset.mem_univ, ite_true]

/-- (19): in characteristic 2, `Σᵢ bᵢ² hᵢ = 0` makes `eⱼ = Σᵢ (R⁻¹)ⱼᵢ² hᵢ` a diagonal relation. -/
theorem diag_of_new (hs : Scaled M) (hTwo : (2 : F) = 0) {R : Matrix (Fin 3) (Fin 3) F}
    (h : Fin 3 → V) (hsum : ∑ i, bF M R i * bF M R i * h i = 0) :
    (∑ i, R⁻¹ 0 i ^ 2 • h i) + aVec M 1 * aVec M 1 * (∑ i, R⁻¹ 1 i ^ 2 • h i) +
      aVec M 2 * aVec M 2 * (∑ i, R⁻¹ 2 i ^ 2 • h i) = 0 := by
  have ha0 : aVec M 0 = 1 := basics_aVec_zero M hs
  funext t
  have e := congrFun hsum t
  simp only [bF, Fin.sum_univ_three, ha0, Pi.add_apply, Pi.mul_apply, Pi.smul_apply,
    smul_eq_mul, Pi.one_apply, mul_one, Pi.zero_apply] at e ⊢
  set U := R⁻¹
  set a₁ := aVec M 1 t
  set a₂ := aVec M 2 t
  linear_combination e -
    ((U 0 0 * U 1 0 * a₁ + U 0 0 * U 2 0 * a₂ + U 1 0 * U 2 0 * a₁ * a₂) * h 0 t +
      (U 0 1 * U 1 1 * a₁ + U 0 1 * U 2 1 * a₂ + U 1 1 * U 2 1 * a₁ * a₂) * h 1 t +
      (U 0 2 * U 1 2 * a₁ + U 0 2 * U 2 2 * a₂ + U 1 2 * U 2 2 * a₁ * a₂) * h 2 t) * hTwo

/-- §2.2: if `h₀, h₁, h₂ ∈ H` satisfy `Σᵢ bᵢ² hᵢ = 0`, every `hᵢ` lies in a subspace `E` that
contains all components of `D_H`. -/
theorem new_mem_E (hs : Scaled M) (hTwo : (2 : F) = 0) {R : Matrix (Fin 3) (Fin 3) F}
    (hR : IsUnit R.det) (E : Submodule F (H M)) (hED : ∀ e ∈ DH M, ∀ i, e i ∈ E)
    (h : Fin 3 → V) (hH : ∀ i, h i ∈ H M) (hsum : ∑ i, bF M R i * bF M R i * h i = 0)
    (kk : Fin 3) : h kk ∈ E.map (H M).subtype := by
  let e : Fin 3 → H M := fun j => ∑ i, R⁻¹ j i ^ 2 • (⟨h i, hH i⟩ : H M)
  have he (j : Fin 3) : (e j : V) = ∑ i, R⁻¹ j i ^ 2 • h i := by
    simp [e]
  have hD : e ∈ DH M := by
    rw [DH, LinearMap.mem_ker, diagEval_apply, he, he, he]
    exact diag_of_new hs hTwo h hsum
  refine ⟨∑ j, R kk j ^ 2 • e j, Submodule.sum_mem _ fun j _ => E.smul_mem _ (hED e hD j), ?_⟩
  rw [back_of_new hTwo hR h kk]
  simp [he]

/-- The kernel of `ev_b` on `W³` consists of the transformed syzygies (14). -/
theorem evb_kernel (hs : Scaled M) {R : Matrix (Fin 3) (Fin 3) F} (hR : IsUnit R.det)
    {w : Fin 3 → V} (hw : ∀ i, w i ∈ V0 M) (h : ∑ i, bF M R i * w i = 0) :
    ∃ z ∈ SyzW M, ∀ i, pairV (R i) z = w i := by
  let z : Fin 3 → V := fun j => ∑ i, R⁻¹ j i • w i
  have hz (i : Fin 3) : pairV (R i) z = w i := by
    have hm := mul_inv_entry hR i
    simp only [pairV, z, Finset.smul_sum, smul_smul]
    rw [Finset.sum_comm]
    simp only [← Finset.sum_smul, hm, ite_smul, one_smul, zero_smul, Finset.sum_ite_eq,
      Finset.mem_univ, ite_true]
  refine ⟨z, Submodule.mem_inf.mpr ⟨mem_cube.mpr fun j => ?_, ?_⟩, hz⟩
  · exact Submodule.sum_mem _ fun i _ => (V0 M).smul_mem _ (hw i)
  · rw [LinearMap.mem_ker, ev3_apply]
    have e := ev_eq_bF (M := M) hR z
    simp only [hz] at e
    rw [h, Fin.sum_univ_three, basics_aVec_zero M hs, one_mul] at e
    exact e

theorem pairV_zero (v : Fin 3 → F) : pairV v (0 : Fin 3 → V) = 0 := by simp [pairV]

theorem pairV_neg (v : Fin 3 → F) (z : Fin 3 → V) : pairV v (-z) = -pairV v z := by
  simp [pairV, Finset.sum_neg_distrib]

/-- Two vectors of a subspace of dimension `≤ 1` are dependent. -/
theorem dep_of_finrank_le_one {N : Type*} [AddCommGroup N] [Module F N] [FiniteDimensional F N]
    {P : Submodule F N} (hP : finrank F P ≤ 1) {u₁ u₂ : N} (h₁ : u₁ ∈ P) (h₂ : u₂ ∈ P) :
    ∃ α β : F, ¬(α = 0 ∧ β = 0) ∧ α • u₁ + β • u₂ = 0 := by
  by_cases hu : u₁ = 0
  · exact ⟨1, 0, by simp, by simp [hu]⟩
  · obtain ⟨a, ha⟩ := smul_of_finrank_le_one hP h₁ hu h₂
    exact ⟨a, -1, by simp, by rw [← ha, neg_one_smul, add_neg_cancel]⟩

variable (M) in
/-- `Syz(W)³`, the parameter triples `ρ = (ρ₀, ρ₁, ρ₂)`. -/
def syzCube : Submodule F (Fin 3 → Fin 3 → V) := ⨅ i : Fin 3, (SyzW M).comap (LinearMap.proj i)

theorem mem_syzCube {ρ : Fin 3 → Fin 3 → V} : ρ ∈ syzCube M ↔ ∀ i, ρ i ∈ SyzW M := by
  simp only [syzCube, Submodule.mem_iInf, Submodule.mem_comap, LinearMap.proj_apply]

theorem finrank_syzCube : finrank F (syzCube M) = 3 * finrank F (SyzW M) := by
  let e : (Fin 3 → SyzW M) ≃ₗ[F] syzCube M :=
    { toFun := fun y => ⟨fun i => y i, mem_syzCube.mpr fun i => (y i).2⟩
      invFun := fun x i => ⟨(x : Fin 3 → Fin 3 → V) i, mem_syzCube.mp x.2 i⟩
      map_add' := fun _ _ => rfl
      map_smul' := fun _ _ => rfl
      left_inv := fun _ => rfl
      right_inv := fun _ => rfl }
  rw [← e.finrank_eq, Module.finrank_pi_fintype]
  simp

/-- `ρ ↦ Σᵢ ⟨Rᵢ, ρᵢ⟩`. -/
def sumD (R : Matrix (Fin 3) (Fin 3) F) : (Fin 3 → Fin 3 → V) →ₗ[F] V :=
  ∑ i, (pairL (R i)).comp (LinearMap.proj i)

theorem sumD_apply (R : Matrix (Fin 3) (Fin 3) F) (ρ : Fin 3 → Fin 3 → V) :
    sumD R ρ = ∑ i, pairV (R i) (ρ i) := by
  simp [sumD, LinearMap.sum_apply, pairL_apply]

variable (M) in
/-- `ρ ↦ b_j·⟨Rᵢ, ρₖ⟩`. -/
def hTerm (R : Matrix (Fin 3) (Fin 3) F) (i j kk : Fin 3) : (Fin 3 → Fin 3 → V) →ₗ[F] V :=
  (LinearMap.mulLeft F (bF M R j)).comp ((pairL (R i)).comp (LinearMap.proj kk))

theorem hTerm_apply (R : Matrix (Fin 3) (Fin 3) F) (i j kk : Fin 3) (ρ : Fin 3 → Fin 3 → V) :
    hTerm M R i j kk ρ = bF M R j * pairV (R i) (ρ kk) := rfl

variable (M) in
/-- The three components (16): `h₀ = b₁D₀(ρ₂) + b₂D₀(ρ₁)`, `h₁ = b₀D₁(ρ₂) + b₂D₁(ρ₀)`,
`h₂ = b₀D₂(ρ₁) + b₁D₂(ρ₀)`. -/
def hComp (R : Matrix (Fin 3) (Fin 3) F) : Fin 3 → (Fin 3 → Fin 3 → V) →ₗ[F] V :=
  ![hTerm M R 0 1 2 + hTerm M R 0 2 1, hTerm M R 1 0 2 + hTerm M R 1 2 0,
    hTerm M R 2 0 1 + hTerm M R 2 1 0]

/-- (17)/(18): `Σᵢ bᵢ² hᵢ(ρ) = 0` for every parameter triple, with `b₀` arbitrary. -/
theorem hComp_sum_sq (hs : Scaled M) {R : Matrix (Fin 3) (Fin 3) F} (hR : IsUnit R.det)
    {ρ : Fin 3 → Fin 3 → V} (hρ : ∀ i, ρ i ∈ SyzW M) (hsum : ∑ i, pairV (R i) (ρ i) = 0) :
    ∑ i, bF M R i * bF M R i * hComp M R i ρ = 0 := by
  have hrel (kk : Fin 3) : ∑ i, bF M R i * pairV (R i) (ρ kk) = 0 := by
    rw [← ev_eq_bF (M := M) hR]; exact syz_ev_zero hs (hρ kk)
  have r0 := hrel 0
  have r1 := hrel 1
  have r2 := hrel 2
  funext t
  have x0 := congrFun r0 t
  have x1 := congrFun r1 t
  have x2 := congrFun r2 t
  have xs := congrFun hsum t
  simp only [Fin.sum_univ_three, Pi.add_apply, Pi.mul_apply, Pi.zero_apply] at x0 x1 x2 xs ⊢
  simp only [hComp, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
    Matrix.head_cons, Matrix.tail_cons, LinearMap.add_apply, hTerm_apply, Pi.add_apply,
    Pi.mul_apply]
  set B₀ := bF M R 0 t
  set B₁ := bF M R 1 t
  set B₂ := bF M R 2 t
  linear_combination B₀ * B₁ * x2 + B₀ * B₂ * x1 + B₁ * B₂ * x0 - B₀ * B₁ * B₂ * xs

theorem hComp_mem (hs : Scaled M) (R : Matrix (Fin 3) (Fin 3) F) {ρ : Fin 3 → Fin 3 → V}
    (hρ : ∀ i, ρ i ∈ SyzW M) (i : Fin 3) : hComp M R i ρ ∈ H M := by
  have hD (a i c : Fin 3) := bF_mul_mem hs (R := R) a (pairV_mem (R i) (syz_mem (hρ c)))
  fin_cases i <;>
    simp only [hComp, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero,
      Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons,
      LinearMap.add_apply, hTerm_apply]
  · exact add_mem (hD 1 0 2) (hD 2 0 1)
  · exact add_mem (hD 0 1 2) (hD 2 1 0)
  · exact add_mem (hD 0 2 1) (hD 1 2 0)

set_option linter.unusedSimpArgs false in
/-- §4, preferred interface `c16_w0_no_small_DE`: under `w = 0`, `dim H = 7`, `dim W = 3` and
`2 = 0`, every subspace `E ≤ H` containing all components of `D_H` has dimension `≥ 5`. -/
theorem c16_w0_no_small_DE (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0)
    (hn : finrank F (H M) = 7) (hW : finrank F (V0 M) = 3) (hw : finrank F (Isp M) = 0)
    (E : Submodule F (H M)) (hED : ∀ e ∈ DH M, ∀ i, e i ∈ E) : 5 ≤ finrank F E := by
  classical
  obtain ⟨R, hR, hp0, hq0, hG, hint⟩ := good_plane hm hs hn hW hw
  have h2 := finrank_syzW_two hm hn hW hw
  let K := syzCube M ⊓ LinearMap.ker (sumD R)
  have memK {ρ : Fin 3 → Fin 3 → V} (hρ : ρ ∈ K) :
      (∀ i, ρ i ∈ SyzW M) ∧ ∑ i, pairV (R i) (ρ i) = 0 := by
    obtain ⟨h1, h2⟩ := Submodule.mem_inf.mp hρ
    exact ⟨mem_syzCube.mp h1, by rw [← sumD_apply]; exact LinearMap.mem_ker.mp h2⟩
  -- `dim K ≥ 3`
  have hK3 : 3 ≤ finrank F K := by
    have h1 := finrank_inf_ker_add (syzCube M) (sumD R)
    have hmapW : (syzCube M).map (sumD R) ≤ V0 M := by
      rintro _ ⟨ρ, hρ, rfl⟩
      rw [sumD_apply]
      exact Submodule.sum_mem _ fun i _ => pairV_mem _ (syz_mem ((mem_syzCube.mp hρ) i))
    have h3 := Submodule.finrank_mono hmapW
    rw [finrank_syzCube, h2] at h1
    change 3 ≤ finrank F ↥(syzCube M ⊓ LinearMap.ker (sumD R))
    omega
  let E' := E.map (H M).subtype
  have hE' : finrank F E' = finrank F E := Submodule.finrank_map_subtype_eq _ _
  have hCE (i : Fin 3) : K.map (hComp M R i) ≤ E' := by
    rintro _ ⟨ρ, hρ, rfl⟩
    obtain ⟨hS, hsum⟩ := memK hρ
    exact new_mem_E hs hTwo hR E hED (fun j => hComp M R j ρ) (hComp_mem hs R hS)
      (hComp_sum_sq hs hR hS hsum) i
  have hp0' {z : Fin 3 → V} (hz : z ∈ SyzW M) (h : pairV (R 0) z = 0) : z = 0 := hp0 z hz h
  have hq0' {z : Fin 3 → V} (hz : z ∈ SyzW M) (h : pairV (R 1) z = 0) : z = 0 := hq0 z hz h
  have hDmem {z : Fin 3 → V} (hz : z ∈ SyzW M) (i : Fin 3) : pairV (R i) z ∈ V0 M :=
    pairV_mem _ (syz_mem hz)
  have hρext {ρ : Fin 3 → Fin 3 → V} (h0 : ρ 0 = 0) (h1 : ρ 1 = 0) (h2 : ρ 2 = 0) : ρ = 0 := by
    funext i; fin_cases i
    · exact h0
    · exact h1
    · exact h2
  -- (20): both components are injective on `K`
  have hinj (i : Fin 3) (hi : i ≠ 2) : K ⊓ LinearMap.ker (hComp M R i) = ⊥ := by
    rw [eq_bot_iff]
    intro ρ hρ
    obtain ⟨hρK, hρ0⟩ := Submodule.mem_inf.mp hρ
    obtain ⟨hS, hsum⟩ := memK hρK
    rw [LinearMap.mem_ker] at hρ0
    rw [Submodule.mem_bot]
    simp only [Fin.sum_univ_three] at hsum
    fin_cases i
    · simp only [hComp, Fin.zero_eta, Fin.isValue, Matrix.cons_val_zero, LinearMap.add_apply,
        hTerm_apply] at hρ0
      obtain ⟨z, hz, hzw⟩ := evb_kernel (w := ![0, pairV (R 0) (ρ 2), pairV (R 0) (ρ 1)]) hs hR
        (fun i => by fin_cases i <;> simp [hDmem (hS _)])
        (by simp only [Fin.sum_univ_three, Matrix.cons_val_zero, Matrix.cons_val_one,
              Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, mul_zero, zero_add]
            exact hρ0)
      have z0 : z = 0 := hp0' hz (by simpa using hzw 0)
      have e2 : ρ 2 = 0 := hp0' (hS 2) (by have := hzw 1; simp [z0, pairV_zero] at this; exact this.symm)
      have e1 : ρ 1 = 0 := hp0' (hS 1) (by have := hzw 2; simp [z0, pairV_zero] at this; exact this.symm)
      have e0 : ρ 0 = 0 := hp0' (hS 0) (by rw [e1, e2, pairV_zero, pairV_zero] at hsum; simpa using hsum)
      exact hρext e0 e1 e2
    · simp only [hComp, Fin.mk_one, Fin.isValue, Matrix.cons_val_one, Matrix.head_cons,
        LinearMap.add_apply, hTerm_apply] at hρ0
      obtain ⟨z, hz, hzw⟩ := evb_kernel (w := ![pairV (R 1) (ρ 2), 0, pairV (R 1) (ρ 0)]) hs hR
        (fun i => by fin_cases i <;> simp [hDmem (hS _)])
        (by simp only [Fin.sum_univ_three, Matrix.cons_val_zero, Matrix.cons_val_one,
              Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, mul_zero, add_zero]
            exact hρ0)
      have z0 : z = 0 := hq0' hz (by simpa using hzw 1)
      have e2 : ρ 2 = 0 := hq0' (hS 2) (by have := hzw 0; simp [z0, pairV_zero] at this; exact this.symm)
      have e0 : ρ 0 = 0 := hq0' (hS 0) (by have := hzw 2; simp [z0, pairV_zero] at this; exact this.symm)
      have e1 : ρ 1 = 0 := hq0' (hS 1) (by rw [e0, e2, pairV_zero, pairV_zero] at hsum; simpa using hsum)
      exact hρext e0 e1 e2
    · exact absurd rfl hi
  have hdimC (i : Fin 3) (hi : i ≠ 2) : finrank F K = finrank F (K.map (hComp M R i)) := by
    have := finrank_inf_ker_add K (hComp M R i)
    rw [hinj i hi, finrank_bot] at this
    omega
  -- (21)/(22): the intersection lies in `b₂·(W_p ∩ W_q)`
  set Wp := (SyzW M).map (pairL (R 0))
  set Wq := (SyzW M).map (pairL (R 1))
  have hcap : K.map (hComp M R 0) ⊓ K.map (hComp M R 1) ≤
      (Wp ⊓ Wq).map (LinearMap.mulLeft F (bF M R 2)) := by
    rintro w hw'
    obtain ⟨⟨ρ, hρ, rfl⟩, ⟨σ, hσ, hσρ⟩⟩ := Submodule.mem_inf.mp hw'
    obtain ⟨hS, -⟩ := memK hρ
    obtain ⟨hT, -⟩ := memK hσ
    simp only [hComp, Fin.isValue, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons,
      LinearMap.add_apply, hTerm_apply] at hσρ ⊢
    obtain ⟨z, hz, hzw⟩ := evb_kernel
      (w := ![-pairV (R 1) (σ 2), pairV (R 0) (ρ 2), pairV (R 0) (ρ 1) - pairV (R 1) (σ 0)]) hs hR
      (fun i => by
        fin_cases i
        · exact neg_mem (hDmem (hT 2) 1)
        · exact hDmem (hS 2) 0
        · exact sub_mem (hDmem (hS 1) 0) (hDmem (hT 0) 1))
      (by
        simp only [Fin.sum_univ_three, Matrix.cons_val_zero, Matrix.cons_val_one,
          Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons]
        funext t
        have := congrFun hσρ t
        simp only [Pi.add_apply, Pi.mul_apply, Pi.neg_apply, Pi.sub_apply,
          Pi.zero_apply] at this ⊢
        linear_combination -this)
    have hz0 : pairV (R 0) z ∈ Wp ⊓ Wq := by
      refine Submodule.mem_inf.mpr ⟨⟨z, hz, rfl⟩, ⟨-(σ 2), neg_mem (hT 2), ?_⟩⟩
      rw [hzw 0]; simp [pairL_apply, pairV_neg]
    have hz1 : pairV (R 1) z ∈ Wp ⊓ Wq := by
      refine Submodule.mem_inf.mpr ⟨⟨ρ 2, hS 2, ?_⟩, ⟨z, hz, rfl⟩⟩
      rw [hzw 1]; simp [pairL_apply]
    obtain ⟨α, β, hαβ, hdep⟩ := dep_of_finrank_le_one hint hz0 hz1
    have z0 : z = 0 := (hG z hz α β hdep).resolve_right hαβ
    have e1 := hzw 1
    have e2 := hzw 2
    simp only [z0, pairV_zero, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.head_cons, Matrix.tail_cons] at e1 e2
    refine ⟨pairV (R 0) (ρ 1), Submodule.mem_inf.mpr ⟨⟨ρ 1, hS 1, rfl⟩, ⟨σ 0, hT 0, ?_⟩⟩, ?_⟩
    · rw [pairL_apply]; exact (sub_eq_zero.mp e2.symm).symm
    · rw [LinearMap.mulLeft_apply, ← e1, mul_zero, zero_add]
  have hcap1 : finrank F ↥(K.map (hComp M R 0) ⊓ K.map (hComp M R 1)) ≤ 1 :=
    (Submodule.finrank_mono hcap).trans ((Submodule.finrank_map_le _ _).trans hint)
  have hsup := Submodule.finrank_sup_add_finrank_inf_eq (K.map (hComp M R 0)) (K.map (hComp M R 1))
  have hle := Submodule.finrank_mono (sup_le (hCE 0) (hCE 1))
  have d0 := hdimC 0 (by decide)
  have d1 := hdimC 1 (by decide)
  omega

/-- §2.3: `w = 0`, `R = 1` in characteristic 2 is impossible (`5 ≤ dim E = 4`). Same hypotheses
as `c16_w0_R1_DE_eq_DH'`. -/
theorem c16_w0_R1_false (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0)
    (hg : g M = 0) (hd : d M = 1) (hn : n M = 7) (hsv : s M = 3) (hB : bE M = 3)
    (hw : finrank F (Isp M) = 0) (hu : uDim M = 2) (hq : qDim M = 1)
    (hEE : finrank F (EE M) = 1) : False := by
  have hn' : finrank F (H M) = 7 := by
    have : n M = (finrank F (H M) : ℤ) := rfl
    omega
  have hs' : finrank F (V0 M) = 3 := by
    have : s M = (finrank F (V0 M) : ℤ) := rfl
    omega
  have hDE := c16_w0_R1_DE_eq_DH' hm hs hTwo hg hd hn hsv hB hw hu hq hEE
  have hED : ∀ e ∈ DH M, ∀ i, e i ∈ HE M := by
    intro e he i
    rw [← hDE] at he
    exact LinearMap.mem_ker.mpr ((mem_DE.mp he).2 i)
  have h5 := c16_w0_no_small_DE hm hs hTwo hn' hs' hw (HE M) hED
  have hp := LinearMap.finrank_range_add_finrank_ker (psi M)
  change bE M + finrank F (HE M) = finrank F (H M) at hp
  omega

/-- Goal 2: `B = 3` falls in characteristic 2 with `FiberProp` (`w = 0` by
`c16_B3_char_two_w_zero`; `R = 0` by `c16_B3_char_two_R0_false`; `R = 1` by `c16_w0_R1_false`). -/
theorem c16_B3_char_two_false (hm : Moves alg M) (hs : Scaled M) (hF : FiberProp M)
    (hTwo : (2 : F) = 0) (hg : g M = 0) (hd : d M = 1) (hn : n M = 7) (hsv : s M = 3)
    (hB : bE M = 3) : False := by
  have hw := c16_B3_char_two_w_zero hm hs hF hTwo hg hd hn hsv hB
  obtain ⟨l, hgood, -, -, hR1, -, hbr⟩ := c16_B3_branch_any hm hs hg hd hn hsv hB
  rcases Nat.lt_or_ge (rE M l) 1 with hR | hR
  · exact c16_B3_char_two_R0_false hm hs hF hTwo hg hd hn hsv hB hgood (by omega)
  · rcases hbr with ⟨-, hR0, -⟩ | ⟨-, hu, hq, -, hR1'⟩
    · omega
    · obtain ⟨-, -, -, hEE⟩ := hR1' (by omega)
      exact c16_w0_R1_false hm hs hTwo hg hd hn hsv hB hw hu hq hEE

/-- `c16_B3_char_two_false` with the fibre property of the moving frame from that of `alg`. -/
theorem c16_B3_char_two_false_of_alg (hsa : Scaled alg) (hfa : FiberProp alg)
    (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0) (hg : g M = 0) (hd : d M = 1)
    (hn : n M = 7) (hsv : s M = 3) (hB : bE M = 3) : False :=
  c16_B3_char_two_false hm hs (moving_fiberProp hsa hfa hs hm) hTwo hg hd hn hsv hB

/-- `B ≠ 3` in profile `C16` over every field: `c16_B_ne_three` for `2 ≠ 0`,
`c16_B3_char_two_false_of_alg` for `2 = 0`. -/
theorem c16_B_ne_three_any (hsa : Scaled alg) (hfa : FiberProp alg) (hm : Moves alg M)
    (hs : Scaled M) (hg : g M = 0) (hd : d M = 1) (hn : n M = 7) (hsv : s M = 3) :
    bE M ≠ 3 := by
  by_cases hTwo : (2 : F) = 0
  · exact fun hB => c16_B3_char_two_false_of_alg hsa hfa hm hs hTwo hg hd hn hsv hB
  · exact c16_B_ne_three hm hs hTwo hg hd hn hsv

end WzeroROne

end YangBounds.Slope.Brent

namespace YangBounds

open YangBounds.Slope.Brent

/-- Goal 3: every algorithm for `⟨3,2,16⟩` over any field has `24·16 + 7 ≤ 5r`. Paket 15 reduces
a short algorithm to profile `C16` with `2 ≤ B ≤ 4`; `B = 2`, `B = 4` are excluded in every
characteristic, `B = 3` by `c16_B_ne_three_any`. -/
theorem yang_plus_one_sixteen_algorithm_length_any (K : Type*) [Field K] {r : ℕ}
    (alg : BilinearAlgorithm K 3 2 16 r) : 24 * 16 + 7 ≤ 5 * r := by
  by_contra! hShort
  obtain ⟨r', scaled, M, -, hs, hf, hm, hsM, -, -, hg, hd, -, hh, hn, hsv⟩ :=
    sixteen_short_profile K alg (by omega)
  obtain ⟨hB2, hB4, -⟩ := c16_restriction hm hsM hg hd hh hn hsv
  have h2 := c16_B_ne_two hm hsM hg hd hh hn hsv
  have h3 := c16_B_ne_three_any hs hf hm hsM hg hd hn hsv
  have h4 := c16_B_ne_four_of_alg hs hf hm hsM hg hd hsv
  omega

/-- `24·16 + 7 ≤ 5 R_K(⟨3,2,16⟩)`, so `R_K(⟨3,2,16⟩) ≥ 79`, for every field. -/
theorem lower_bound_yang_plus_one_sixteen_any (K : Type*) [Field K] :
    24 * 16 + 7 ≤ 5 * YangBounds.tensorRank K 3 2 16 := by
  obtain ⟨alg⟩ := tensorRank_attained (K := K) (n := 3) (l := 2) (m := 16)
  exact yang_plus_one_sixteen_algorithm_length_any K alg

end YangBounds
open YangBounds.Slope.Brent in
#print axioms pairV_mem
open YangBounds.Slope.Brent in
#print axioms bF_cancel
open YangBounds.Slope.Brent in
#print axioms bF_mul_mem
open YangBounds.Slope.Brent in
#print axioms syz_pair_zero
open YangBounds.Slope.Brent in
#print axioms exists_det_ne
open YangBounds.Slope.Brent in
#print axioms syz_two_false
open YangBounds.Slope.Brent in
#print axioms exists_coordW
open YangBounds.Slope.Brent in
#print axioms third_mem_of_det
open YangBounds.Slope.Brent in
#print axioms singular_pencil_false
open YangBounds.Slope.Brent in
#print axioms ker_pairR_le_one
open YangBounds.Slope.Brent in
#print axioms finrank_syzW_two
open YangBounds.Slope.Brent in
#print axioms bad_lines
open YangBounds.Slope.Brent in
#print axioms good_plane
open YangBounds.Slope.Brent in
#print axioms frob_inv
open YangBounds.Slope.Brent in
#print axioms back_of_new
open YangBounds.Slope.Brent in
#print axioms diag_of_new
open YangBounds.Slope.Brent in
#print axioms new_mem_E
open YangBounds.Slope.Brent in
#print axioms evb_kernel
open YangBounds.Slope.Brent in
#print axioms hComp_sum_sq
open YangBounds.Slope.Brent in
#print axioms c16_w0_no_small_DE
open YangBounds.Slope.Brent in
#print axioms c16_w0_R1_false
open YangBounds.Slope.Brent in
#print axioms c16_B3_char_two_false
open YangBounds.Slope.Brent in
#print axioms c16_B3_char_two_false_of_alg
open YangBounds.Slope.Brent in
#print axioms c16_B_ne_three_any
#print axioms YangBounds.yang_plus_one_sixteen_algorithm_length_any
#print axioms YangBounds.lower_bound_yang_plus_one_sixteen_any
