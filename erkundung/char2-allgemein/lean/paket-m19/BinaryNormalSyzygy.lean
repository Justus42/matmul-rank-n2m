module

public import YangBounds.BinarySlopeFortyFour

@[expose] public section

/-! # (NS): the Frobenius relations have no linear syzygy

Prose sources: `erkundung/char2-allgemein/chatgpt-f2-kopplungspreis-44-9.md`, §3 (NS);
`erkundung/char2-allgemein/opus-gegenlesung-kopplungspreis.md`, Teil 1, 1.5.

Notation as in `BinaryRelationFrobenius.lean`: `ℓ_j = Σ_i C_{ji} a_i`, `ℛ = {h ∈ H³ : Σ ℓ_j h_j = 0}`,
`Q(h) = Σ_j ℓ_j² h_j`. The statement (NS) of the prose is that `F_ℛ ⊗ P₁ → HP₃` is injective,
for `F_ℛ = Q(ℛ)`. Here it is written for three relations at once, which is the same thing:
if `R₀, R₁, R₂ ∈ ℛ` and `Σ_i ℓ_i Q(R_i) = 0`, then all `R_i = 0` (`normal_syzygy`). The matrix
`X_{ij} = (R_i)_j` is the matrix `M` of the prose.

Proof (prose §3):
* The cubic `Σ_{ij} (ℓ_i ℓ_j² + ℓ_i² ℓ_j) X_{ij}` vanishes at every index (the first half is the
  relation, the second half is `Σ_i ℓ_i² (Σ_j ℓ_j X_{ij}) = 0`). In characteristic 2 it is
  `Σ_k κ_k N_k` with the Fano cubics `κ = ℓ × ℓ^{[2]}` and `N_k = X_{ij} + X_{ji}`.
* `KappaRel M C A`: at every index, `A·κ = ρ_t·(a × b)` with a constant invertible `A` and
  `ρ_t ≠ 0`. With `Θ(δ h) = −(c₁h₀ + c₂h₁ + ω₁₂h₂)`, the injectivity of `Θ` on `J³₀` and
  `V₀ = 0`, the map `N ↦ Σ_k κ_k N_k` is injective on `H³` (`kappa_injective`). So `X` is
  symmetric.
* `Σ_j ℓ_j² X_{jj} = Σ_{ij} ℓ_i ℓ_j X_{ij} = 0`; Lemma F (`frobRel_injective`) gives
  `X_{jj} = 0`.
* `X` is alternating, `Xℓ = 0` means `z × ℓ = 0` for `z = (X₁₂, X₀₂, X₀₁)`, so `z = f ℓ` with
  `f = Σ_j (C⁻¹)_{0j} z_j`. Then `f, a₁f, a₂f ∈ H`, so `f ∈ V₀ = 0`, and `X = 0`.

The frame part (`KappaRel` for a binary moving frame) is in `BinaryFrameKappa.lean`. -/

noncomputable section

namespace YangBounds.Slope.Binary

open S4BedingterAusschluss K327 Fam Module

universe u

section Generic

variable {K : Type u} [Field K] {m r : ℕ}
variable {M : BilinearAlgorithm K 3 2 m r}

/-- **Θ∘δ on `H³`.** For a scaled algorithm with `V₀ = 0`, the map
`x ↦ c₁x₀ + c₂x₁ + ω₁₂x₂` is injective on `H³`. -/
theorem omega_pair_injective (hs : Scaled M) (hV0 : V0 M = ⊥) (x : Fin 3 → S8.f0N M)
    (hx : cVec M 1 * (x 0 : Fin r → K) + cVec M 2 * (x 1 : Fin r → K) +
      omega12 M * (x 2 : Fin r → K) = 0) : x = 0 := by
  let h : Fin 3 → Fin r → K := fun i => (x i : Fin r → K)
  obtain ⟨hsyz, hth, hker, hcube⟩ := delta_props M h
  have hmem : delta M h ∈ J30 M :=
    (mem_J30 M).mpr ⟨mem_cube.mp (hcube (mem_cube.mpr fun i => (x i).2)),
      by rwa [syzMap_apply] at hsyz⟩
  have hz : delta M h = 0 := by
    apply (decomp_gen M hs).2.2.2.1 hmem (J30 M).zero_mem
    rw [map_zero, hth]
    change -(cVec M 1 * (x 0 : Fin r → K) + cVec M 2 * (x 1 : Fin r → K) +
      omega12 M * (x 2 : Fin r → K)) = 0
    rw [hx, neg_zero]
  obtain ⟨h0, h1⟩ := hker.mp hz
  have hx1 : aVec M 1 * (x 2 : Fin r → K) = -(x 1 : Fin r → K) := by
    have h1' : (x 1 : Fin r → K) = -(aVec M 1 * (x 2 : Fin r → K)) := h1
    rw [h1', neg_neg]
  have hx0 : aVec M 2 * (x 2 : Fin r → K) = (x 0 : Fin r → K) := h0.symm
  have hV : (x 2 : Fin r → K) ∈ V0 M := by
    refine ⟨⟨(x 2).2, ?_⟩, ?_⟩
    · change aVec M 1 * (x 2 : Fin r → K) ∈ S8.f0N M
      rw [hx1]
      exact Submodule.neg_mem _ (x 1).2
    · change aVec M 2 * (x 2 : Fin r → K) ∈ S8.f0N M
      rw [hx0]
      exact (x 0).2
  rw [hV0, Submodule.mem_bot] at hV
  have e0 : (x 0 : Fin r → K) = 0 := by rw [← hx0, hV, mul_zero]
  have e1 : (x 1 : Fin r → K) = 0 := by
    have := hx1
    rw [hV, mul_zero] at this
    exact neg_eq_zero.mp this.symm
  funext i
  apply Subtype.ext
  fin_cases i
  · exact e0
  · exact e1
  · exact hV

/-- The Fano cubics `κ = ℓ × ℓ^{[2]}` in characteristic 2: `κ_k = ℓ_i ℓ_j (ℓ_i + ℓ_j)` for
`{i, j, k} = {0, 1, 2}`. -/
def kappaCubic (ℓ : Fin 3 → K) : Fin 3 → K :=
  ![ℓ 1 * ℓ 2 * (ℓ 1 + ℓ 2), ℓ 0 * ℓ 2 * (ℓ 0 + ℓ 2), ℓ 0 * ℓ 1 * (ℓ 0 + ℓ 1)]

/-- The cross product `a × b = (ω₁₂, −c₂, c₁)` at the index `t` (with `a₀ = 1`). -/
def abCross (M : BilinearAlgorithm K 3 2 m r) (t : Fin r) : Fin 3 → K :=
  ![omega12 M t, -cVec M 2 t, cVec M 1 t]

/-- The changed values `ℓ(t)` at one index. -/
def ellAt (M : BilinearAlgorithm K 3 2 m r) (C : Matrix (Fin 3) (Fin 3) K) (t : Fin r) :
    Fin 3 → K :=
  fun j => ellV M C j t

/-- The frame condition for (NS): `A·κ(ℓ(t)) = ρ_t·(a × b)(t)` with `ρ_t ≠ 0`. -/
def KappaRel (M : BilinearAlgorithm K 3 2 m r) (C A : Matrix (Fin 3) (Fin 3) K) : Prop :=
  ∀ t, ∃ ρ : K, ρ ≠ 0 ∧ ∀ i, ∑ k, A i k * kappaCubic (ellAt M C t) k = ρ * abCross M t i

variable {C A : Matrix (Fin 3) (Fin 3) K}

/-- A constant combination of vectors of `H` lies in `H`. -/
theorem comb_mem_H (B : Fin 3 → K) (x : Fin 3 → S8.f0N M) :
    (∑ k, B k • (x k : Fin r → K)) ∈ S8.f0N M :=
  Submodule.sum_mem _ fun k _ => Submodule.smul_mem _ _ (x k).2

/-- **The Fano cubics are injective on `H³`.** -/
theorem kappa_injective (hs : Scaled M) (hV0 : V0 M = ⊥) (hA : A.det ≠ 0)
    (hK : KappaRel M C A) (N : Fin 3 → S8.f0N M)
    (hN : ∀ t, ∑ k, kappaCubic (ellAt M C t) k * (N k : Fin r → K) t = 0) : N = 0 := by
  classical
  let B : Matrix (Fin 3) (Fin 3) K := (A.transpose)⁻¹
  have hAt : IsUnit A.transpose.det := by
    rw [Matrix.det_transpose]
    exact isUnit_iff_ne_zero.mpr hA
  have hAB : A.transpose * B = 1 := Matrix.mul_nonsing_inv _ hAt
  let x : Fin 3 → S8.f0N M := fun i => ⟨∑ k, B i k • (N k : Fin r → K), comb_mem_H _ N⟩
  have hxv (i : Fin 3) (t : Fin r) : (x i : Fin r → K) t = ∑ k, B i k * (N k : Fin r → K) t := by
    simp [x, Finset.sum_apply]
  -- `Aᵀ x = N` pointwise.
  have hAx (k : Fin 3) (t : Fin r) : ∑ i, A i k * (x i : Fin r → K) t = (N k : Fin r → K) t := by
    simp only [hxv, Finset.mul_sum]
    rw [Finset.sum_comm]
    have he (k' : Fin 3) : ∑ i, A i k * (B i k' * (N k' : Fin r → K) t) =
        (A.transpose * B) k k' * (N k' : Fin r → K) t := by
      rw [Matrix.mul_apply, Finset.sum_mul]
      exact Finset.sum_congr rfl fun i _ => by simp [mul_assoc]
    simp only [he, hAB, Matrix.one_apply, ite_mul, one_mul, zero_mul, Finset.sum_ite_eq,
      Finset.mem_univ, ite_true]
  -- `(a × b)·x = 0` pointwise.
  have hcross (t : Fin r) : ∑ i, abCross M t i * (x i : Fin r → K) t = 0 := by
    obtain ⟨ρ, hρ, hrel⟩ := hK t
    have h1 : ρ * ∑ i, abCross M t i * (x i : Fin r → K) t =
        ∑ k, kappaCubic (ellAt M C t) k * (N k : Fin r → K) t := by
      rw [Finset.mul_sum]
      simp only [← mul_assoc, ← hrel, Finset.sum_mul]
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun k _ => ?_
      rw [← hAx k t, Finset.mul_sum]
      exact Finset.sum_congr rfl fun i _ => by ring
    rw [hN t] at h1
    exact (mul_eq_zero.mp h1).resolve_left hρ
  let y : Fin 3 → S8.f0N M := ![x 2, -x 1, x 0]
  have hy : y = 0 := by
    apply omega_pair_injective hs hV0 y
    funext t
    have := hcross t
    simp only [Fin.sum_univ_three, abCross, Matrix.cons_val_zero, Matrix.cons_val_one,
      Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons] at this
    simp only [y, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.head_cons, Matrix.tail_cons, Pi.add_apply, Pi.mul_apply, Pi.zero_apply,
      Submodule.coe_neg, Pi.neg_apply]
    linear_combination this
  have hx0 : x = 0 := by
    have e0 := congrFun hy 0
    have e1 := congrFun hy 1
    have e2 := congrFun hy 2
    simp only [y, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.head_cons, Matrix.tail_cons, Pi.zero_apply, neg_eq_zero] at e0 e1 e2
    funext i
    fin_cases i
    · exact e2
    · exact e1
    · exact e0
  funext k
  apply Subtype.ext
  funext t
  rw [← hAx k t]
  simp [hx0]

/-- `a_i = Σ_j (C⁻¹)_{ij} ℓ_j` for invertible `C`. -/
theorem aVec_eq_inv_ell (hC : C.det ≠ 0) (i : Fin 3) (t : Fin r) :
    aVec M i t = ∑ j, C⁻¹ i j * ellV M C j t := by
  have hCu : IsUnit C.det := isUnit_iff_ne_zero.mpr hC
  have hDC : C⁻¹ * C = 1 := Matrix.nonsing_inv_mul _ hCu
  simp only [ellV, Finset.mul_sum]
  rw [Finset.sum_comm]
  have he (i' : Fin 3) : ∑ j, C⁻¹ i j * (C j i' * aVec M i' t) = (C⁻¹ * C) i i' * aVec M i' t := by
    rw [Matrix.mul_apply, Finset.sum_mul]
    exact Finset.sum_congr rfl fun j _ => by ring
  simp only [he, hDC, Matrix.one_apply, ite_mul, one_mul, zero_mul, Finset.sum_ite_eq,
    Finset.mem_univ, ite_true]

/-- **(NS)** Three Frobenius relations `R_i ∈ ℛ` with `Σ_i ℓ_i Q(R_i) = 0` vanish. -/
theorem normal_syzygy (hTwo : (2 : K) = 0) (hs : Scaled M) (hw : FrobWitness M)
    (hV0 : V0 M = ⊥) (hC : C.det ≠ 0) (hA : A.det ≠ 0) (hK : KappaRel M C A)
    (X : Fin 3 → Fin 3 → S8.f0N M)
    (hrow : ∀ i, relSum M C (X i) = 0)
    (hrel : ∑ i, ellV M C i * frobRel M C (X i) = 0) : X = 0 := by
  classical
  have hrowt (i : Fin 3) (t : Fin r) : ∑ j, ellV M C j t * (X i j : Fin r → K) t = 0 := by
    have := congrFun (hrow i) t
    rw [relSum_apply] at this
    exact this
  have hrelt (t : Fin r) :
      ∑ i, ellV M C i t * ∑ j, ellV M C j t * ellV M C j t * (X i j : Fin r → K) t = 0 := by
    have := congrFun hrel t
    simp only [Finset.sum_apply, Pi.mul_apply, frobRel_apply, Pi.zero_apply] at this
    exact this
  -- Step 1: `X` is symmetric.
  let N : Fin 3 → S8.f0N M := ![X 1 2 + X 2 1, X 0 2 + X 2 0, X 0 1 + X 1 0]
  have hN : N = 0 := by
    apply kappa_injective hs hV0 hA hK N
    intro t
    have h1 := hrelt t
    have h2 := hrowt 0 t
    have h3 := hrowt 1 t
    have h4 := hrowt 2 t
    simp only [Fin.sum_univ_three] at h1 h2 h3 h4
    simp only [Fin.sum_univ_three, kappaCubic, ellAt, N, Matrix.cons_val_zero,
      Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons,
      Submodule.coe_add, Pi.add_apply]
    linear_combination h1 + ellV M C 0 t * ellV M C 0 t * h2 +
      ellV M C 1 t * ellV M C 1 t * h3 + ellV M C 2 t * ellV M C 2 t * h4 -
      (ellV M C 0 t ^ 3 * (X 0 0 : Fin r → K) t + ellV M C 1 t ^ 3 * (X 1 1 : Fin r → K) t +
        ellV M C 2 t ^ 3 * (X 2 2 : Fin r → K) t) * hTwo
  have hsym (i j : Fin 3) (t : Fin r) : (X i j : Fin r → K) t = (X j i : Fin r → K) t := by
    have e0 := congrArg (fun v : Fin 3 → S8.f0N M => ((v 0 : Fin r → K) t)) hN
    have e1 := congrArg (fun v : Fin 3 → S8.f0N M => ((v 1 : Fin r → K) t)) hN
    have e2 := congrArg (fun v : Fin 3 → S8.f0N M => ((v 2 : Fin r → K) t)) hN
    simp only [N, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.head_cons, Matrix.tail_cons, Submodule.coe_add, Pi.add_apply, Pi.zero_apply,
      ZeroMemClass.coe_zero] at e0 e1 e2
    fin_cases i <;> fin_cases j
    all_goals first
      | rfl
      | (simp only [Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk]
         first
          | linear_combination e0 - (X 2 1 : Fin r → K) t * hTwo
          | linear_combination e0 - (X 1 2 : Fin r → K) t * hTwo
          | linear_combination e1 - (X 2 0 : Fin r → K) t * hTwo
          | linear_combination e1 - (X 0 2 : Fin r → K) t * hTwo
          | linear_combination e2 - (X 1 0 : Fin r → K) t * hTwo
          | linear_combination e2 - (X 0 1 : Fin r → K) t * hTwo)
  -- Step 2: the diagonal vanishes (Lemma F).
  let D : Fin 3 → S8.f0N M := fun j => X j j
  have hD : D = 0 := by
    apply frobRel_injective (C := C) hTwo hs hw hC
    rw [map_zero]
    funext t
    rw [frobRel_apply, Pi.zero_apply]
    have h2 := hrowt 0 t
    have h3 := hrowt 1 t
    have h4 := hrowt 2 t
    simp only [Fin.sum_univ_three] at h2 h3 h4 ⊢
    simp only [D]
    rw [hsym 1 0 t, hsym 2 0 t, hsym 2 1 t] at *
    linear_combination ellV M C 0 t * h2 + ellV M C 1 t * h3 + ellV M C 2 t * h4 -
      (ellV M C 0 t * ellV M C 1 t * (X 0 1 : Fin r → K) t +
        ellV M C 0 t * ellV M C 2 t * (X 0 2 : Fin r → K) t +
        ellV M C 1 t * ellV M C 2 t * (X 1 2 : Fin r → K) t) * hTwo
  have hdiag (j : Fin 3) (t : Fin r) : (X j j : Fin r → K) t = 0 := by
    have := congrArg (fun v : Fin 3 → S8.f0N M => ((v j : Fin r → K) t)) hD
    simpa [D] using this
  -- Step 3: `z × ℓ = 0`, so `z = f ℓ` with `f ∈ V₀ = 0`.
  let z : Fin 3 → S8.f0N M := ![X 1 2, X 0 2, X 0 1]
  have hzz (t : Fin r) (j k : Fin 3) :
      (z j : Fin r → K) t * ellV M C k t = (z k : Fin r → K) t * ellV M C j t := by
    have h2 := hrowt 0 t
    have h3 := hrowt 1 t
    have h4 := hrowt 2 t
    simp only [Fin.sum_univ_three, hdiag, mul_zero, zero_add, add_zero] at h2 h3 h4
    rw [hsym 1 0 t] at h3
    rw [hsym 2 0 t, hsym 2 1 t] at h4
    fin_cases j <;> fin_cases k <;>
      simp only [z, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero,
        Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons]
    all_goals first
      | linear_combination h2 - ellV M C 1 t * (X 0 1 : Fin r → K) t * hTwo
      | linear_combination -h2 + ellV M C 1 t * (X 0 1 : Fin r → K) t * hTwo
      | linear_combination h3 - ellV M C 0 t * (X 0 1 : Fin r → K) t * hTwo
      | linear_combination -h3 + ellV M C 0 t * (X 0 1 : Fin r → K) t * hTwo
      | linear_combination h4 - ellV M C 0 t * (X 0 2 : Fin r → K) t * hTwo
      | linear_combination -h4 + ellV M C 0 t * (X 0 2 : Fin r → K) t * hTwo
  let Dm : Matrix (Fin 3) (Fin 3) K := C⁻¹
  let f : Fin r → K := ∑ j, Dm 0 j • (z j : Fin r → K)
  have hf (t : Fin r) (k : Fin 3) : f t * ellV M C k t = (z k : Fin r → K) t := by
    have ha0 : aVec M 0 t = 1 := hs t
    rw [aVec_eq_inv_ell hC 0 t] at ha0
    have : f t * ellV M C k t = (z k : Fin r → K) t * ∑ j, Dm 0 j * ellV M C j t := by
      simp only [f, Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Finset.sum_mul,
        Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [mul_assoc, hzz t j k]
      ring
    rw [this]
    simp only [Dm] at ha0 ⊢
    rw [ha0, mul_one]
  have haf (i : Fin 3) : aVec M i * f = ∑ j, Dm i j • (z j : Fin r → K) := by
    funext t
    simp only [Pi.mul_apply, aVec_eq_inv_ell hC i t, Finset.sum_mul, Finset.sum_apply,
      Pi.smul_apply, smul_eq_mul]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [mul_assoc, mul_comm (ellV M C j t), hf t j]
  have hfmem : f ∈ V0 M := by
    have hm (i : Fin 3) : aVec M i * f ∈ S8.f0N M := by
      rw [haf]
      exact comb_mem_H _ z
    have hf0 : f ∈ S8.f0N M := by
      have := hm 0
      rwa [decomp_aVec_zero M hs, one_mul] at this
    exact ⟨⟨hf0, hm 1⟩, hm 2⟩
  rw [hV0, Submodule.mem_bot] at hfmem
  have hz0 (k : Fin 3) (t : Fin r) : (z k : Fin r → K) t = 0 := by
    rw [← hf t k, hfmem, Pi.zero_apply, zero_mul]
  funext i j
  apply Subtype.ext
  funext t
  simp only [Pi.zero_apply, ZeroMemClass.coe_zero]
  fin_cases i <;> fin_cases j
  · exact hdiag 0 t
  · exact hz0 2 t
  · exact hz0 1 t
  · rw [hsym]; exact hz0 2 t
  · exact hdiag 1 t
  · exact hz0 0 t
  · rw [hsym]; exact hz0 1 t
  · rw [hsym]; exact hz0 0 t
  · exact hdiag 2 t

end Generic

end YangBounds.Slope.Binary

open YangBounds.Slope.Binary in
#print axioms omega_pair_injective
open YangBounds.Slope.Binary in
#print axioms kappa_injective
open YangBounds.Slope.Binary in
#print axioms normal_syzygy
