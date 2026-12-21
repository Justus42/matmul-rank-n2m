module

public import YangBounds.SlopeSixteenCharTwoClose

@[expose] public section

/-! # Lemma F: the diagonal evaluation is injective on `J³`

Prose source: `erkundung/a10-a12/opus-binaerer-schritt-m10-12.md`, §1.1 (Lemma F) and
§§1.2–1.3 (F1, F2, F4).

The prose proof multiplies the relation `J(y₀) + a₁²J(y₁) + a₂²J(y₂) = 0` coordinatewise by
`λ_{0,t}²·C_t`, rewrites `λ_{i,t}²` as the value of `α_t` at a Frobenius twisted matrix and sums
the Brent identity. Here this is split into two parts.

* `FrobWitness M`: matrices `P₀, P₁, P₂` with `α_t(Pᵢ) = aᵢ(t)²·ρ(t)` for one common `ρ` and
  with linearly independent first columns (determinant of the column matrix `≠ 0`). This is the
  only place where binary coefficients and the frame enter (`BinaryFrameBridge.lean`).
* From a witness, by the Brent identity of `M` alone (any field):
  `(y₀, y₁, y₂) ↦ J(y₀) + a₁²J(y₁) + a₂²J(y₂)` is injective (`diag_injective`), hence
  `D_H = ⊥` (`DH_eq_bot`, F4) and `V₀ = ⊥` (`V0_eq_bot`, F2). -/

noncomputable section

namespace YangBounds.Slope.Binary

open S4BedingterAusschluss K327 Fam Module

universe u

section General

variable {K : Type u} [Field K] {m r : ℕ}

/-- The Frobenius witness of Lemma F for an algorithm `M` of `⟨3,2,m⟩`: three matrices `Pᵢ`
with `α_t(Pᵢ) = aᵢ(t)²·ρ(t)` and an invertible matrix of first columns `(Pᵢ)_{·,1}`. -/
def FrobWitness (M : BilinearAlgorithm K 3 2 m r) : Prop :=
  ∃ (P : Fin 3 → Matrix (Fin 3) (Fin 2) K) (ρ : Fin r → K),
    (∀ (i : Fin 3) (t : Fin r), M.alpha t (P i) = aVec M i t ^ 2 * ρ t) ∧
      (Matrix.of fun (a : Fin 3) (i : Fin 3) => P i a 1).det ≠ 0

variable {M : BilinearAlgorithm K 3 2 m r}

/-- The row-one matrix `e₁ yᵀ`. -/
private def rowOne (y : Fin m → K) : Matrix (Fin 2) (Fin m) K :=
  Matrix.of fun a j => if a = 1 then y j else 0

private theorem rowOne_eq (y : Fin m → K) :
    rowOne y = ∑ j, y j • (unitMatrix 1 j : Matrix (Fin 2) (Fin m) K) := by
  ext a j
  simp only [rowOne, Matrix.of_apply, Matrix.sum_apply, Matrix.smul_apply, unitMatrix,
    smul_eq_mul]
  by_cases ha : a = 1
  · subst ha
    simp
  · simp [ha]

private theorem beta_rowOne (y : Fin m → K) (t : Fin r) :
    M.beta t (rowOne y) = jv M y t := by
  rw [rowOne_eq, map_sum]
  simp only [map_smul, smul_eq_mul, jv, Finset.sum_apply, Pi.smul_apply, qVec]

theorem jv_neg (y : Fin m → K) : jv M (-y) = -jv M y := by
  simp only [jv, Pi.neg_apply, neg_smul, Finset.sum_neg_distrib]

theorem jv_zero : jv M (0 : Fin m → K) = 0 := by
  simp only [jv, Pi.zero_apply, zero_smul, Finset.sum_const_zero]

/-- **Lemma F** (witness form). If `M` is scaled and has a Frobenius witness, the diagonal
evaluation `(y₀, y₁, y₂) ↦ J(y₀) + a₁²J(y₁) + a₂²J(y₂)` is injective. -/
theorem diag_injective (hs : Scaled M) (hw : FrobWitness M) (y : Fin 3 → Fin m → K)
    (h : jv M (y 0) + aVec M 1 * aVec M 1 * jv M (y 1) + aVec M 2 * aVec M 2 * jv M (y 2) = 0) :
    y = 0 := by
  obtain ⟨P, ρ, hP, hdet⟩ := hw
  -- Coordinatewise: `Σᵢ α_t(Pᵢ) β_t(e₁ yᵢᵀ) = ρ_t·(J(y₀) + a₁²J(y₁) + a₂²J(y₂))_t = 0`.
  have ht (t : Fin r) : ∑ i, M.alpha t (P i) * M.beta t (rowOne (y i)) = 0 := by
    have h0 : aVec M 0 t = 1 := hs t
    have hc := congrFun h t
    simp only [Pi.add_apply, Pi.mul_apply, Pi.zero_apply] at hc
    simp only [Fin.sum_univ_three, hP, beta_rowOne, h0]
    linear_combination ρ t * hc
  -- Brent: `Σᵢ Pᵢ (e₁ yᵢᵀ) = 0`.
  have hsum : ∑ i, P i * rowOne (y i) = 0 := by
    simp only [M.correct, Finset.sum_comm (γ := Fin 3), ← Finset.sum_smul, ht, zero_smul,
      Finset.sum_const_zero]
  -- Entry `(a, j)`: `Σᵢ (Pᵢ)_{a1} yᵢ(j) = 0`, so the column matrix kills `(yᵢ(j))ᵢ`.
  funext i j
  have hv : Matrix.mulVec (Matrix.of fun (a : Fin 3) (i : Fin 3) => P i a 1)
      (fun i => y i j) = 0 := by
    funext a
    have he := congrFun (congrFun hsum a) j
    simp only [Matrix.sum_apply, Matrix.mul_apply, Fin.sum_univ_two, rowOne, Matrix.of_apply,
      Matrix.zero_apply] at he
    simp only [Matrix.mulVec, dotProduct, Matrix.of_apply, Pi.zero_apply]
    simpa using he
  exact congrFun (Matrix.eq_zero_of_mulVec_eq_zero hdet hv) i

/-- Every vector of `J` is `J(y)` for some `y`. -/
theorem exists_jv {v : Fin r → K} (hv : v ∈ S4BedingterAusschluss.Jspace M) :
    ∃ y : Fin m → K, jv M y = v := by
  obtain ⟨c, hc⟩ := (Submodule.mem_span_range_iff_exists_fun K).mp hv
  exact ⟨c, hc⟩

/-- **F2.** With a Frobenius witness, `V₀ = 0`. -/
theorem V0_eq_bot (hs : Scaled M) (hw : FrobWitness M) : V0 M = ⊥ := by
  rw [eq_bot_iff]
  intro g hg
  rw [Submodule.mem_bot]
  have hg0 : g ∈ S8.f0N M := hg.1.1
  have hg1 : aVec M 1 * g ∈ S8.f0N M := hg.1.2
  have hJ : g ∈ S4BedingterAusschluss.Jspace M := hg0.1.1
  have hJ' : aVec M 1 * (aVec M 1 * g) ∈ S4BedingterAusschluss.Jspace M := hg1.1.2
  obtain ⟨y, hy⟩ := exists_jv hJ
  obtain ⟨y', hy'⟩ := exists_jv hJ'
  have hz := diag_injective hs hw ![-y', y, 0] (by
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.head_cons, Matrix.tail_cons, jv_neg, jv_zero, mul_zero, add_zero]
    rw [hy, mul_assoc, ← hy']
    exact neg_add_cancel _)
  have hy0 : y = 0 := congrFun hz 1
  rw [← hy, hy0, jv_zero]

end General

section Moving

variable {k : Type u} [Field k] {m r : ℕ}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

/-- **F4.** With a Frobenius witness, the diagonal kernel `D_H` of `SlopeSixteenCharTwoClose`
vanishes. -/
theorem DH_eq_bot (hs : Scaled M) (hw : FrobWitness M) : Brent.DH M = ⊥ := by
  rw [eq_bot_iff]
  intro e he
  rw [Submodule.mem_bot]
  have hJ (i : Fin 3) : (e i : Fin r → RatFunc k) ∈ S4BedingterAusschluss.Jspace M := (e i).2.1.1
  choose y hy using fun i => exists_jv (hJ i)
  have hz := diag_injective hs hw y (by
    have he' : Brent.diagEval M e = 0 := he
    rw [Brent.diagEval_apply] at he'
    rw [hy 0, hy 1, hy 2]
    exact he')
  funext i
  apply Subtype.ext
  rw [← hy i, hz]
  exact jv_zero

end Moving

end YangBounds.Slope.Binary

open YangBounds.Slope.Binary in
#print axioms diag_injective
open YangBounds.Slope.Binary in
#print axioms V0_eq_bot
open YangBounds.Slope.Binary in
#print axioms DH_eq_bot
