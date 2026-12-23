module

public import YangBounds.BinaryZeroD

@[expose] public section

/-! # The Frobenius relation map: `3n ≤ m + u_S` for binary frames in characteristic 2

Prose sources: `erkundung/char2-allgemein/chatgpt-f2-kopplungspreis-44-9.md`, §2 (steps 1–3
and the estimate `3n − m ≤ ρ_H ≤ u_S`); `erkundung/char2-allgemein/opus-gegenlesung-kopplungspreis.md`,
Teil 1, 1.2 and Teil 2, Punkt 1 (building blocks (a)–(d)).

Fix a constant invertible matrix `C` and the changed left values `ℓ_j = Σ_i C_{ji} a_i`.

* (a) `relKer M C`: the relation space `ℛ = {h ∈ H³ : Σ_j ℓ_j h_j = 0}`. Since `ℓ_j H ⊆ J`
  and `dim J = m`, `3n ≤ m + dim ℛ` (`three_n_le_m_add_relKer`).
* (b) `frobRel M C`: `h ↦ Σ_j ℓ_j² h_j`. Its values on `H³` lie in `S = J·P₁`
  (`frobRel_mem_S`), hence in `K′`.
* (c) If on every index outside `Ω` the vector `ℓ(t)` satisfies `ℓ_j(t)² = μ_t ℓ_j(t)`
  (`FrobY M C`), then `frobRel` vanishes outside `Ω` on `ℛ` (`frobRel_mem_KOn`).
* (d) In characteristic 2 with a Frobenius witness (Lemma F), `frobRel` is injective on `H³`
  (`frobRel_injective`), because `Σ_j ℓ_j² h_j = Σ_i a_i² (Σ_j C_{ji}² h_j)`.

Together: `dim ℛ ≤ u_S` and `3n ≤ m + u_S` (`three_n_le_m_add_uS`).

The relation space here is written with the changed values `ℓ = C a` instead of `a`; for
invertible `C` the two spaces are isomorphic, and only `dim ℛ ≥ 3n − m` is used. -/

noncomputable section

namespace YangBounds.Slope.Binary

open S4BedingterAusschluss K327 Fam Module

universe u

section Generic

variable {K : Type u} [Field K] {m r : ℕ}

/-- The changed left values `ℓ_j = Σ_i C_{ji} a_i`. -/
def ellV (M : BilinearAlgorithm K 3 2 m r) (C : Matrix (Fin 3) (Fin 3) K) (j : Fin 3) :
    Fin r → K :=
  fun t => ∑ i, C j i * aVec M i t

/-- The `j`-th component of `H³` as a vector of `K^r`. -/
def compH (M : BilinearAlgorithm K 3 2 m r) (j : Fin 3) :
    (Fin 3 → S8.f0N M) →ₗ[K] (Fin r → K) :=
  (S8.f0N M).subtype.comp (LinearMap.proj j)

/-- `σ(h) = Σ_j ℓ_j h_j` on `H³`. -/
def relSum (M : BilinearAlgorithm K 3 2 m r) (C : Matrix (Fin 3) (Fin 3) K) :
    (Fin 3 → S8.f0N M) →ₗ[K] (Fin r → K) :=
  ∑ j, (LinearMap.mulLeft K (ellV M C j)).comp (compH M j)

/-- (a) The relation space `ℛ = ker σ ⊆ H³`. -/
def relKer (M : BilinearAlgorithm K 3 2 m r) (C : Matrix (Fin 3) (Fin 3) K) :
    Submodule K (Fin 3 → S8.f0N M) :=
  LinearMap.ker (relSum M C)

/-- (b) The Frobenius relation map `Q(h) = Σ_j ℓ_j² h_j`. -/
def frobRel (M : BilinearAlgorithm K 3 2 m r) (C : Matrix (Fin 3) (Fin 3) K) :
    (Fin 3 → S8.f0N M) →ₗ[K] (Fin r → K) :=
  ∑ j, (LinearMap.mulLeft K (ellV M C j * ellV M C j)).comp (compH M j)

/-- (c) The condition outside `Ω`: `ℓ_j(t)² = μ_t ℓ_j(t)` for one `μ_t` and all `j`. -/
def FrobY (M : BilinearAlgorithm K 3 2 m r) (C : Matrix (Fin 3) (Fin 3) K) : Prop :=
  ∀ t, t ∉ Om M → ∃ μ : K, ∀ j, ellV M C j t * ellV M C j t = μ * ellV M C j t

variable {M : BilinearAlgorithm K 3 2 m r} {C : Matrix (Fin 3) (Fin 3) K}

theorem relSum_apply (h : Fin 3 → S8.f0N M) (t : Fin r) :
    relSum M C h t = ∑ j, ellV M C j t * (h j : Fin r → K) t := by
  simp [relSum, compH, Finset.sum_apply]

theorem frobRel_apply (h : Fin 3 → S8.f0N M) (t : Fin r) :
    frobRel M C h t = ∑ j, ellV M C j t * ellV M C j t * (h j : Fin r → K) t := by
  simp [frobRel, compH, Finset.sum_apply, mul_assoc]

theorem relSum_eq (h : Fin 3 → S8.f0N M) :
    relSum M C h = ∑ j, ellV M C j * (h j : Fin r → K) := by
  funext t
  rw [relSum_apply, Finset.sum_apply]
  rfl

theorem frobRel_eq (h : Fin 3 → S8.f0N M) :
    frobRel M C h = ∑ j, ellV M C j * (ellV M C j * (h j : Fin r → K)) := by
  funext t
  rw [frobRel_apply, Finset.sum_apply]
  exact Finset.sum_congr rfl fun j _ => by simp [mul_assoc]

/-- `ℓ_j·v = Σ_i C_{ji}·(a_i v)`. -/
theorem ellV_mul (j : Fin 3) (v : Fin r → K) :
    ellV M C j * v = ∑ i, C j i • (aVec M i * v) := by
  funext t
  simp only [ellV, Pi.mul_apply, Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Finset.sum_mul]
  exact Finset.sum_congr rfl fun i _ => by ring

/-- `ℓ_j H ⊆ J`. -/
theorem ellV_mul_mem_J (hs : Scaled M) (j : Fin 3) (h : S8.f0N M) :
    ellV M C j * (h : Fin r → K) ∈ S4BedingterAusschluss.Jspace M := by
  rw [ellV_mul]
  exact Submodule.sum_mem _ fun i _ => Submodule.smul_mem _ _ (Brent.a_mul_H_mem_J M hs i h)

/-- `ℓ_j J ⊆ S = J·P₁`. -/
theorem ellV_mul_mem_S (hs : Scaled M) (j : Fin 3) {v : Fin r → K} (hv : v ∈ S4BedingterAusschluss.Jspace M) :
    ellV M C j * v ∈ subP1 M (S4BedingterAusschluss.Jspace M) := by
  rw [ellV_mul]
  refine Submodule.sum_mem _ fun i _ => Submodule.smul_mem _ _ ?_
  fin_cases i
  · change aVec M 0 * v ∈ _
    rw [decomp_aVec_zero M hs, one_mul]
    exact Submodule.mem_sup_left (Submodule.mem_sup_left hv)
  · exact Submodule.mem_sup_left (Submodule.mem_sup_right ⟨v, hv, rfl⟩)
  · exact Submodule.mem_sup_right ⟨v, hv, rfl⟩

/-- The range of `σ` lies in `J`. -/
theorem range_relSum_le (hs : Scaled M) : LinearMap.range (relSum M C) ≤ S4BedingterAusschluss.Jspace M := by
  rintro _ ⟨h, rfl⟩
  rw [relSum_eq]
  exact Submodule.sum_mem _ fun j _ => ellV_mul_mem_J hs j (h j)

/-- **(a)** `3n ≤ m + dim ℛ`. -/
theorem three_n_le_m_add_relKer (hs : Scaled M) :
    3 * finrank K (S8.f0N M) ≤ m + finrank K (relKer M C) := by
  have hrn := LinearMap.finrank_range_add_finrank_ker (relSum M C)
  have hJ := Submodule.finrank_mono (range_relSum_le (C := C) hs)
  rw [S8.finrank_Jspace] at hJ
  have hdim : finrank K (Fin 3 → S8.f0N M) = 3 * finrank K (S8.f0N M) := by
    rw [Module.finrank_pi_fintype]
    simp [Finset.sum_const, Finset.card_univ, Fintype.card_fin]
  rw [hdim] at hrn
  unfold relKer
  omega

/-- **(b)** `Q(H³) ⊆ S`. -/
theorem frobRel_mem_S (hs : Scaled M) (h : Fin 3 → S8.f0N M) :
    frobRel M C h ∈ subP1 M (S4BedingterAusschluss.Jspace M) := by
  rw [frobRel_eq]
  refine Submodule.sum_mem _ fun j _ => ?_
  exact ellV_mul_mem_S hs j (ellV_mul_mem_J hs j (h j))

/-- **(c)** Under `FrobY`, `Q` vanishes outside `Ω` on the relation space. -/
theorem frobRel_mem_KOn (hY : FrobY M C) {h : Fin 3 → S8.f0N M} (hh : h ∈ relKer M C) :
    frobRel M C h ∈ KOn (Om M) := by
  intro t ht
  obtain ⟨μ, hμ⟩ := hY t ht
  have h0 : relSum M C h t = 0 := by
    have := congrFun (LinearMap.mem_ker.mp hh) t
    simpa using this
  rw [relSum_apply] at h0
  rw [frobRel_apply]
  simp only [hμ, mul_assoc, ← Finset.mul_sum, h0, mul_zero]

/-- `J` is linear in the coordinates. -/
theorem jv_sum_smul (c : Fin 3 → K) (y : Fin 3 → Fin m → K) :
    jv M (∑ j, c j • y j) = ∑ j, c j • jv M (y j) := by
  funext t
  simp only [jv, Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Finset.mul_sum, Finset.sum_mul]
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun k _ => by ring

/-- **(d)** In characteristic 2, with a Frobenius witness and `det C ≠ 0`, `Q` is injective on
`H³` (Lemma F). -/
theorem frobRel_injective (hTwo : (2 : K) = 0) (hs : Scaled M) (hw : FrobWitness M)
    (hC : C.det ≠ 0) : Function.Injective (frobRel M C) := by
  have : CharP K 2 := CharTwo.of_one_ne_zero_of_two_eq_zero one_ne_zero hTwo
  rw [← LinearMap.ker_eq_bot, eq_bot_iff]
  intro h hh
  rw [Submodule.mem_bot]
  have hJ (j : Fin 3) : ((h j : S8.f0N M) : Fin r → K) ∈ S4BedingterAusschluss.Jspace M := (h j).2.1.1
  choose x hx using fun j => exists_jv (hJ j)
  -- `y_i = Σ_j C_{ji}² x_j`.
  let y : Fin 3 → Fin m → K := fun i => ∑ j, (C j i ^ 2) • x j
  have hQ : frobRel M C h = 0 := LinearMap.mem_ker.mp hh
  have hdiag : jv M (y 0) + aVec M 1 * aVec M 1 * jv M (y 1) +
      aVec M 2 * aVec M 2 * jv M (y 2) = 0 := by
    funext t
    have hq := congrFun hQ t
    rw [frobRel_apply] at hq
    simp only [Pi.zero_apply] at hq
    have ha0 : aVec M 0 t = 1 := hs t
    have hsq (j : Fin 3) : ellV M C j t * ellV M C j t =
        ∑ i, C j i ^ 2 * aVec M i t ^ 2 := by
      rw [← sq, ellV, CharTwo.sum_sq]
      exact Finset.sum_congr rfl fun i _ => by ring
    simp only [hsq, ← hx] at hq
    simp only [y, jv_sum_smul, Pi.add_apply, Pi.mul_apply, Finset.sum_apply, Pi.smul_apply,
      smul_eq_mul, Pi.zero_apply]
    simp only [Fin.sum_univ_three, ha0] at hq ⊢
    linear_combination hq
  have hy := diag_injective hs hw y hdiag
  -- `(C^{[2]})ᵀ` kills `(x_j(k))_j`, and its determinant is `det(C)² ≠ 0`.
  have hx0 : x = 0 := by
    funext j k
    let D : Matrix (Fin 3) (Fin 3) K := Matrix.of fun i j => C j i ^ 2
    have hD : D.det ≠ 0 := by
      have e : D = ((frobenius K 2).mapMatrix C).transpose := by
        ext i j
        simp [D, frobenius_def]
      rw [e, Matrix.det_transpose, ← RingHom.map_det, frobenius_def]
      exact pow_ne_zero _ hC
    have hv : D.mulVec (fun j => x j k) = 0 := by
      funext i
      have := congrFun (congrFun hy i) k
      simp only [y, Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at this
      simpa [Matrix.mulVec, dotProduct, D] using this
    exact congrFun (Matrix.eq_zero_of_mulVec_eq_zero hD hv) j
  funext j
  apply Subtype.ext
  rw [← hx j, hx0]
  simp [jv]

/-- **(a)–(d)** `3n ≤ m + u_S`: the relation space embeds into `U_S` by `Q`. -/
theorem three_n_le_m_add_uS (hTwo : (2 : K) = 0) (hs : Scaled M) (hw : FrobWitness M)
    (hC : C.det ≠ 0) (hY : FrobY M C) :
    3 * finrank K (S8.f0N M) ≤ m + Brent.uS M := by
  have h1 := three_n_le_m_add_relKer (C := C) hs
  have hmem : ∀ h : relKer M C, frobRel M C h ∈ Brent.USp M := by
    intro h
    have hS := frobRel_mem_S (C := C) hs h
    refine ⟨hS, (syzygy_dimension M hs).1 hS, frobRel_mem_KOn hY h.2⟩
  let f : relKer M C →ₗ[K] Brent.USp M :=
    ((frobRel M C).domRestrict (relKer M C)).codRestrict (Brent.USp M) hmem
  have hf : Function.Injective f := by
    intro a b hab
    apply Subtype.ext
    apply frobRel_injective hTwo hs hw hC
    exact congrArg Subtype.val hab
  have h2 := LinearMap.finrank_le_finrank_of_injective hf
  unfold Brent.uS
  omega

end Generic

end YangBounds.Slope.Binary

open YangBounds.Slope.Binary in
#print axioms three_n_le_m_add_relKer
open YangBounds.Slope.Binary in
#print axioms frobRel_mem_S
open YangBounds.Slope.Binary in
#print axioms frobRel_mem_KOn
open YangBounds.Slope.Binary in
#print axioms frobRel_injective
open YangBounds.Slope.Binary in
#print axioms three_n_le_m_add_uS
