module

public import YangBounds.BinaryLemmaF
public import Mathlib.Algebra.Field.ZMod

@[expose] public section

/-! # Lemma F in the moving frame: the Frobenius witness from binary coefficients

Prose source: `erkundung/a10-a12/opus-binaerer-schritt-m10-12.md`, §1.1 (proof of Lemma F),
§2.2 (`κ ≠ 0` in the moving frame), Appendix B1–B3.

`BinaryFrame alg` says that the alpha forms of the frame algorithm `alg` (the input of
`exists_moving_frame`) are `α_t(X) = ν_t · ℓ_t(S X T)` with forms `ℓ_t` whose coefficients `c`
satisfy `c² = c` (binary coefficients), and invertible `S`, `T`. This is the shape that
`Fam.frame_gen` produces (`scaleAlg (changeBasis base S T)`) from a base algorithm with
binary coefficients (`binaryFrame_scaleAlg_changeBasis`).

In characteristic 2 (`(2 : F) = 0`) and for `Moves alg M`, `frobWitness_of_moves` builds the
witness of `BinaryLemmaF.lean`:

* `Pᵢ = adj(S)·Qᵢ·adj(G)` with `Qᵢ = xᵢ^{[2]} g^{[2]ᵀ}`, `G = [[1, z], [0, 1]]·T`, `g` its row 0;
* `α^M_t(Pᵢ) = aᵢ(t)²·ρ_t` (Frobenius on binary coefficients, `ℓ_t(Y)² = ℓ_t(Y^{[2]})`);
* the first columns of the `Pᵢ` are `κ·adj(S)·S^{[2]}` with
  `κ = g₀ g₁ (g₁ − g₀) ≠ 0` in `k(z)` (because `det T ≠ 0`) and
  `det(S^{[2]}) = det(S)²` (Frobenius is a ring homomorphism).

Consequences: `DH M = ⊥` and `V0 M = ⊥` (`binary_DH_eq_bot`, `binary_V0_eq_bot`). -/

noncomputable section

namespace YangBounds.Slope.Binary

open S4BedingterAusschluss K327 Module

universe u

section Expand

variable {K : Type u} [Field K] {m r : ℕ}

theorem matrix_eq_sum_units (X : Matrix (Fin 3) (Fin 2) K) :
    X = ∑ a, ∑ b, X a b • (unitMatrix a b : Matrix (Fin 3) (Fin 2) K) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [unitMatrix, Fin.sum_univ_two, Matrix.sum_apply]

/-- A linear form on `3 × 2` matrices is determined by its values on the matrix units. -/
theorem form_expand (f : Matrix (Fin 3) (Fin 2) K →ₗ[K] K) (X : Matrix (Fin 3) (Fin 2) K) :
    f X = ∑ a, ∑ b, X a b * f (unitMatrix a b) := by
  conv_lhs => rw [matrix_eq_sum_units X]
  simp only [map_sum, map_smul, smul_eq_mul]

/-- `α_t(X) = Σ_a (X_{a0}·aₐ(t) + X_{a1}·bₐ(t))`. -/
theorem alpha_expand (A : BilinearAlgorithm K 3 2 m r) (t : Fin r)
    (X : Matrix (Fin 3) (Fin 2) K) :
    A.alpha t X = ∑ a, (X a 0 * aVec A a t + X a 1 * bVec A a t) := by
  rw [form_expand]
  simp only [Fin.sum_univ_two, aVec, bVec]

theorem mul_unit_mul (S : Matrix (Fin 3) (Fin 3) K) (T : Matrix (Fin 2) (Fin 2) K)
    (i : Fin 3) (j : Fin 2) (a : Fin 3) (b : Fin 2) :
    (S * (unitMatrix i j : Matrix (Fin 3) (Fin 2) K) * T) a b = S a i * T j b := by
  simp only [Matrix.mul_apply, unitMatrix, Matrix.of_apply]
  fin_cases i <;> fin_cases j <;> simp [Fin.sum_univ_three]

end Expand

section Frame

variable {k : Type u} [Field k] {m r : ℕ}

/-- Binary coefficients: every `α_t(e_{ab})` satisfies `c² = c`. Over `F₂` this holds for
every algorithm. -/
def BinaryCoeffs (A : BilinearAlgorithm k 3 2 m r) : Prop :=
  ∀ (t : Fin r) (a : Fin 3) (b : Fin 2),
    A.alpha t (unitMatrix a b) * A.alpha t (unitMatrix a b) = A.alpha t (unitMatrix a b)

/-- Over `ZMod 2` every algorithm has binary coefficients. -/
theorem binaryCoeffs_zmod_two (A : BilinearAlgorithm (ZMod 2) 3 2 m r) : BinaryCoeffs A := by
  intro t a b
  exact (by decide : ∀ c : ZMod 2, c * c = c) _

/-- Binary coefficients survive base change. -/
theorem binaryCoeffs_baseChange {L : Type u} [Field L] [Algebra k L]
    {A : BilinearAlgorithm k 3 2 m r} (h : BinaryCoeffs A) : BinaryCoeffs (A.baseChange L) := by
  intro t a b
  have hu : (unitMatrix a b : Matrix (Fin 3) (Fin 2) L) =
      (unitMatrix a b : Matrix (Fin 3) (Fin 2) k).map (algebraMap k L) := by
    ext i j
    simp only [Matrix.map_apply, unitMatrix, Matrix.of_apply]
    split <;> simp
  rw [hu, A.baseChange_alpha_map, ← map_mul, h]

/-- Binary coefficients survive dropping the zero forms. -/
theorem binaryCoeffs_removeZeroAlpha {A : BilinearAlgorithm k 3 2 m r} (h : BinaryCoeffs A) :
    BinaryCoeffs (YangN3Teil2.removeZeroAlpha A) := by
  intro t a b
  exact h _ a b

/-- The frame of Lemma F: `α_t(X) = ν_t · Σ_{a,b} c_t(a,b)·(S X T)_{ab}` with binary `c`,
`det S ≠ 0`, `det T ≠ 0`. -/
def BinaryFrame (alg : BilinearAlgorithm k 3 2 m r) : Prop :=
  ∃ (c : Fin r → Fin 3 → Fin 2 → k) (S : Matrix (Fin 3) (Fin 3) k)
    (T : Matrix (Fin 2) (Fin 2) k) (ν : Fin r → k),
    (∀ t a b, c t a b * c t a b = c t a b) ∧ S.det ≠ 0 ∧ T.det ≠ 0 ∧
      ∀ (t : Fin r) (X : Matrix (Fin 3) (Fin 2) k),
        alg.alpha t X = ν t * ∑ a, ∑ b, c t a b * (S * X * T) a b

/-- The frame built by `Fam.frame_gen` from an algorithm with binary coefficients is a
binary frame. -/
theorem binaryFrame_scaleAlg_changeBasis {A : BilinearAlgorithm k 3 2 m r} (h : BinaryCoeffs A)
    (S : Matrix (Fin 3) (Fin 3) k) (T : Matrix (Fin 2) (Fin 2) k) (hS : IsUnit S.det)
    (hT : IsUnit T.det) (h1 : YangN3Teil3.SN1 (YangN3Teil2.changeBasis A S T hS hT)) :
    BinaryFrame (scaleAlg (YangN3Teil2.changeBasis A S T hS hT) h1) := by
  refine ⟨fun t a b => A.alpha t (unitMatrix a b), S, T,
    fun t => ((YangN3Teil2.changeBasis A S T hS hT).alpha t (unitMatrix 0 0))⁻¹,
    fun t a b => h t a b, hS.ne_zero, hT.ne_zero, ?_⟩
  intro t X
  change ((YangN3Teil2.changeBasis A S T hS hT).alpha t (unitMatrix 0 0))⁻¹ *
      A.alpha t (S * X * T) = _
  rw [form_expand (A.alpha t) (S * X * T)]
  congr 1
  exact Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => mul_comm _ _

end Frame

section Bridge

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "emb" => algebraMap k (RatFunc k)

/-- Squares of sums are sums of squares when `2 = 0`. -/
theorem sq_sum_of_two {ι : Type*} (hTwo : (2 : F) = 0) (s : Finset ι) (f : ι → F) :
    (∑ i ∈ s, f i) ^ 2 = ∑ i ∈ s, f i ^ 2 := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih =>
    rw [Finset.sum_insert ha, Finset.sum_insert ha, add_sq, ih]
    have : 2 * f a * ∑ i ∈ s, f i = 0 := by rw [hTwo]; ring
    rw [this, add_zero]

/-- `p + z q` with constants `p, q ∈ k` vanishes in `k(z)` only for `p = q = 0`. -/
theorem lin_ne_zero {p q : k} (h : p ≠ 0 ∨ q ≠ 0) : emb p + z k * emb q ≠ 0 := by
  intro h0
  let P : Polynomial k := Polynomial.C p + Polynomial.X * Polynomial.C q
  have hemb : algebraMap (Polynomial k) F P = emb p + z k * emb q := by
    simp only [P, map_add, map_mul, RatFunc.algebraMap_C, RatFunc.algebraMap_X, z,
      RatFunc.algebraMap_eq_C]
  have hP : P = 0 := (RatFunc.algebraMap_injective k) (by rw [map_zero, hemb, h0])
  have h0' := congrArg (fun f : Polynomial k => f.coeff 0) hP
  have h1' := congrArg (fun f : Polynomial k => f.coeff 1) hP
  simp [P, Polynomial.coeff_C] at h0' h1'
  rcases h with h | h
  · exact h h0'
  · exact h h1'

/-- The first row of the moved frame matrix `G = [[1, z], [0, 1]]·T`. -/
def gRow (T : Matrix (Fin 2) (Fin 2) k) (b : Fin 2) : F := emb (T 0 b) + z k * emb (T 1 b)

/-- The moved frame matrix `G = [[1, z], [0, 1]]·T`. -/
def gMat (T : Matrix (Fin 2) (Fin 2) k) : Matrix (Fin 2) (Fin 2) F :=
  !![gRow T 0, gRow T 1; emb (T 1 0), emb (T 1 1)]

/-- `κ = Σ_b g_b²·adj(G)_{b1} = g₀ g₁ (g₁ − g₀) ≠ 0` (prose §2.2, Appendix B2). -/
theorem kappa_ne_zero {T : Matrix (Fin 2) (Fin 2) k} (hT : T.det ≠ 0) :
    ∑ b, gRow T b ^ 2 * (gMat T).adjugate b 1 ≠ 0 := by
  rw [Matrix.det_fin_two] at hT
  have hk : ∑ b, gRow T b ^ 2 * (gMat T).adjugate b 1 =
      gRow T 0 * gRow T 1 * (gRow T 1 - gRow T 0) := by
    simp only [Fin.sum_univ_two, Matrix.adjugate_fin_two, gMat]
    simp
    ring
  rw [hk]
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
  have h2 : gRow T 1 - gRow T 0 ≠ 0 := by
    have he : gRow T 1 - gRow T 0 = emb (T 0 1 - T 0 0) + z k * emb (T 1 1 - T 1 0) := by
      simp only [gRow, map_sub]
      ring
    rw [he]
    refine lin_ne_zero ?_
    by_contra hc
    push Not at hc
    apply hT
    have e1 : T 0 1 = T 0 0 := sub_eq_zero.mp hc.1
    have e2 : T 1 1 = T 1 0 := sub_eq_zero.mp hc.2
    rw [e1, e2]
    ring
  exact mul_ne_zero (mul_ne_zero h0 h1) h2

/-- **Lemma F, frame part.** In characteristic 2, a binary frame `alg` and its moving frame
`M` (`Moves alg M`) give a Frobenius witness for `M`. -/
theorem frobWitness_of_moves (hTwo : (2 : F) = 0) (hb : BinaryFrame alg) (hm : Moves alg M) :
    FrobWitness M := by
  classical
  obtain ⟨c, S, T, ν, hc, hS, hT, hα⟩ := hb
  have : CharP F 2 := CharTwo.of_one_ne_zero_of_two_eq_zero one_ne_zero hTwo
  let SF : Matrix (Fin 3) (Fin 3) F := S.map emb
  let G : Matrix (Fin 2) (Fin 2) F := gMat T
  let Q : Fin 3 → Matrix (Fin 3) (Fin 2) F := fun i => Matrix.of fun a b => SF a i ^ 2 * gRow T b ^ 2
  let P : Fin 3 → Matrix (Fin 3) (Fin 2) F := fun i => SF.adjugate * Q i * G.adjugate
  -- The sheared first alpha column in the frame coordinates.
  have hA (t : Fin r) (i : Fin 3) :
      shearedA alg i t = emb (ν t) * ∑ a, ∑ b, emb (c t a b) * (SF a i * gRow T b) := by
    simp only [shearedA, Acoeff, Bcoeff, aVec, bVec, hα, mul_unit_mul, SF, gRow,
      Matrix.map_apply, map_mul, map_sum]
    simp only [Fin.sum_univ_three, Fin.sum_univ_two]
    ring
  have hB (t : Fin r) (i : Fin 3) :
      Bcoeff alg i t = emb (ν t) * ∑ a, ∑ b, emb (c t a b) * (SF a i * emb (T 1 b)) := by
    simp only [Bcoeff, bVec, hα, mul_unit_mul, SF, Matrix.map_apply, map_mul, map_sum]
  have hν (t : Fin r) : emb (ν t) ≠ 0 := by
    intro h0
    apply hm.a0_ne_zero t
    rw [hA, h0, zero_mul]
  -- The value of `α^M_t` at any matrix, multiplied by `A₀(z)`.
  have hkey (t : Fin r) (X : Matrix (Fin 3) (Fin 2) F) :
      M.alpha t X * shearedA alg 0 t =
        emb (ν t) * ∑ a, ∑ b, emb (c t a b) * (SF * X * G) a b := by
    have h0 := hm.a0_ne_zero t
    have e : M.alpha t X * shearedA alg 0 t =
        ∑ a, (X a 0 * shearedA alg a t + X a 1 * Bcoeff alg a t) := by
      rw [alpha_expand, Finset.sum_mul]
      refine Finset.sum_congr rfl fun a _ => ?_
      rw [hm.a_eq, hm.b_eq]
      field_simp
    rw [e]
    simp only [hA, hB]
    simp only [G, gMat, Matrix.mul_apply, Fin.sum_univ_three, Fin.sum_univ_two,
      Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one,
      Matrix.empty_val', Matrix.cons_val_fin_one]
    ring
  -- `S Pᵢ G = det(S) det(G) Qᵢ`.
  have hSPG (i : Fin 3) : SF * P i * G = (SF.det * G.det) • Q i := by
    calc SF * P i * G = (SF * SF.adjugate) * Q i * (G.adjugate * G) := by
          simp only [P, Matrix.mul_assoc]
      _ = (SF.det * G.det) • Q i := by
          rw [Matrix.mul_adjugate, Matrix.adjugate_mul]
          simp only [Matrix.smul_mul, Matrix.mul_smul, Matrix.one_mul, Matrix.mul_one, smul_smul]
          rw [mul_comm]
  -- Frobenius: `A_i(z)² = ν² Σ c (Qᵢ)_{ab}`.
  have hsq (t : Fin r) (i : Fin 3) :
      shearedA alg i t ^ 2 = emb (ν t) ^ 2 * ∑ a, ∑ b, emb (c t a b) * Q i a b := by
    rw [hA, mul_pow, sq_sum_of_two hTwo]
    congr 1
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [sq_sum_of_two hTwo]
    refine Finset.sum_congr rfl fun b _ => ?_
    have hcc : emb (c t a b) ^ 2 = emb (c t a b) := by rw [sq, ← map_mul, hc]
    simp only [Q, Matrix.of_apply, mul_pow, hcc]
  refine ⟨P, fun t => SF.det * G.det * shearedA alg 0 t / emb (ν t), ?_, ?_⟩
  · intro i t
    have h0 := hm.a0_ne_zero t
    have hP : M.alpha t (P i) =
        emb (ν t) * (SF.det * G.det) * (∑ a, ∑ b, emb (c t a b) * Q i a b) / shearedA alg 0 t := by
      rw [eq_div_iff h0, hkey, hSPG]
      simp only [Matrix.smul_apply, smul_eq_mul, Finset.mul_sum]
      refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
      ring
    rw [hP, hm.a_eq, div_pow, hsq]
    field_simp [hν t]
  · -- The first columns: `κ · adj(S) · S^{[2]}`.
    let κ : F := ∑ b, gRow T b ^ 2 * G.adjugate b 1
    have hW : (Matrix.of fun (a : Fin 3) (i : Fin 3) => P i a 1) =
        κ • (SF.adjugate * (frobenius F 2).mapMatrix SF) := by
      ext a i
      simp only [P, Q, κ, Matrix.of_apply, Matrix.smul_apply, smul_eq_mul, Matrix.mul_apply,
        RingHom.mapMatrix_apply, Matrix.map_apply, frobenius_def, Fin.sum_univ_three,
        Fin.sum_univ_two]
      ring
    have hSdet : SF.det ≠ 0 := by
      have : SF.det = emb S.det := by
        rw [RingHom.map_det]
        rfl
      rw [this]
      exact (map_ne_zero_iff _ (algebraMap k F).injective).mpr hS
    rw [hW, Matrix.det_smul, Matrix.det_mul, Matrix.det_adjugate, ← RingHom.map_det,
      frobenius_def]
    have hκ : κ ≠ 0 := kappa_ne_zero hT
    simp only [Fintype.card_fin]
    exact mul_ne_zero (pow_ne_zero _ hκ) (mul_ne_zero (pow_ne_zero _ hSdet) (pow_ne_zero _ hSdet))

/-- **Lemma F (F4)** in the moving frame: `D_H = ⊥` for a binary frame in characteristic 2. -/
theorem binary_DH_eq_bot (hTwo : (2 : F) = 0) (hb : BinaryFrame alg) (hm : Moves alg M)
    (hs : Scaled M) : Brent.DH M = ⊥ :=
  DH_eq_bot hs (frobWitness_of_moves hTwo hb hm)

/-- **Lemma F (F2)** in the moving frame: `V₀ = ⊥` for a binary frame in characteristic 2. -/
theorem binary_V0_eq_bot (hTwo : (2 : F) = 0) (hb : BinaryFrame alg) (hm : Moves alg M)
    (hs : Scaled M) : Fam.V0 M = ⊥ :=
  V0_eq_bot hs (frobWitness_of_moves hTwo hb hm)

end Bridge

end YangBounds.Slope.Binary

open YangBounds.Slope.Binary in
#print axioms binaryFrame_scaleAlg_changeBasis
open YangBounds.Slope.Binary in
#print axioms frobWitness_of_moves
open YangBounds.Slope.Binary in
#print axioms binary_DH_eq_bot
open YangBounds.Slope.Binary in
#print axioms binary_V0_eq_bot
