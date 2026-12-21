module

public import YangBounds.E11Crossy

@[expose] public section

/-! # E₁₁: the frame question, and the chain in the frame `BinaryFrame`

Außerhalb der Stufen, ungeprüft, kein Status.

`Slope.Binary.NoProfile11 (ZMod 2) profileE11` (`paket-m11`) quantifies over frame algorithms
`alg` with coefficients in `RatFunc (ZMod 2)` and `BinaryFrame alg`
(`α_t(X) = ν_t · Σ c_t(a,b) (S X T)_{ab}` with binary `c` and invertible `S`, `T`). The E₁₁ chain
of `paket-e11-kubik`, `paket-e11-k-zehn`, `paket-e11-crossy` works with `alg` over a field `k`
with `∀ x : k, x * x = x`.

* `not_idem_ratFunc`: that hypothesis fails for every `RatFunc k`, so no theorem of the chain
  that takes it applies to the data of `NoProfile11`.
* `reduces_iff`: a reduction of the `NoProfile11` data to the binary frame (an F₂ algorithm
  with `Moves`, `Scaled` and the same profile) exists iff `NoProfile11 (ZMod 2) profileE11`
  holds. The target frame is empty (`E11Crossy.e11_false_F2`), so such a reduction is not a
  weaker route: it is the statement itself.

The chain in the frame `BinaryFrame` (with `(2 : k) = 0`):

* `aT`, `bT`: the frame coordinates `ã = S^{-T} a`, `b̃ = S^{-T} b`, explicitly `ã = w/ℓ`,
  `b̃ = q/ℓ` with `w_a = Σ_b c_{ab} g_b`, `q_a = Σ_b c_{ab} T_{1b}`, `ℓ = Σ_a S_{a0} w_a`.
* `aT_mul_mem`: `ã_a · X ⊆ X·P₁` (`S` is constant), so `ã` and `a` give the same spaces `X·P_i`.
* `frame_normal_identity`: `κ · ℓ⁻¹ (ã × b̃) = det T · (ã × ã^[2])` with
  `κ = g₀ g₁ (g₁ − g₀) ≠ 0`. This replaces the binary normal identity
  `z(1+z) λ⁻¹ (a × b) = a × a^[2]` of `E11Kubik`.
* `nMap`, `Z4F`: `h ↦ Σ ℓ⁻¹ (ã × b̃)ᵢ hᵢ` and its image of `H³`: in `HP₃`, zero on `Y`, of
  dimension `3 dim H` (via the triple product and `E11Kubik.normalMap_injOn`).
* `part_c_frame`, `e11_cases_frame`, `e11_k10_sharp_frame`: part (c) of the cubic budget and its
  consequences, for `BinaryFrame`.
* `crossU_of_crossY_frame`, `e11_k11_of_syzU_frame`, `e11_k11_of_crossU_frame`,
  `e11_k11_of_crossY_frame`: the `k = 10` reduction of `paket-e11-k-zehn`, for `BinaryFrame`.
* `a_on_Y_frame`: on `Y`, `a(t) = Sᵀu / (Sᵀu)₀` for a binary `u` (binary up to the common basis
  change `S`). Up to seven points instead of four.
* `e11_cases_noProfile`, `e11_k11_of_crossY_noProfile`: the same for the data of `NoProfile11`.
-/

noncomputable section

namespace YangBounds.E11Rahmen

open Module S4BedingterAusschluss K327 Fam
open MovingFrame (mulP1 HP Hsp Tsp piU mem_Hsp mem_piU mul_mem_mulP1 cross)
open scoped Matrix

universe u

/-! ## The frame question -/

section Question

theorem not_idem_ratFunc (k : Type u) [Field k] : ¬ ∀ x : RatFunc k, x * x = x := by
  intro h
  have hX := h RatFunc.X
  have hX0 : (RatFunc.X : RatFunc k) ≠ 0 := RatFunc.X_ne_zero
  have h1 : (RatFunc.X : RatFunc k) = 1 := by
    have e : (RatFunc.X : RatFunc k) * (RatFunc.X - 1) = 0 := by linear_combination hX
    exact sub_eq_zero.mp ((mul_eq_zero.mp e).resolve_left hX0)
  have hp : (Polynomial.X : Polynomial k) = 1 := by
    apply RatFunc.algebraMap_injective k
    rw [RatFunc.algebraMap_X, map_one, h1]
  have := congrArg Polynomial.natDegree hp
  simp at this

/-- A reduction of the data of `NoProfile11 (ZMod 2) profileE11` to the binary frame: every
`BinaryFrame` datum with profile E₁₁ yields an F₂ algorithm with `Moves`, `Scaled` and the same
profile. -/
def ReducesToBinary : Prop :=
  ∀ (alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 11 54)
    (M : BilinearAlgorithm (RatFunc (RatFunc (ZMod 2))) 3 2 11 54),
    Slope.Binary.BinaryFrame alg → Slope.Moves alg M → Scaled M → FiberProp M →
    (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11 →
    ∃ (alg₀ : BilinearAlgorithm (ZMod 2) 3 2 11 54)
      (M₀ : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 11 54),
      Slope.Moves alg₀ M₀ ∧ Scaled M₀ ∧
        (Slope.v M₀, Slope.g M₀, Slope.d M₀, Slope.e M₀, Slope.hStar M₀, Slope.n M₀,
          Slope.s M₀) = Slope.Binary.profileE11

/-- **The frame question.** A reduction to the binary frame exists iff E₁₁ is excluded: the
binary frame carries no E₁₁ at all (`e11_false_F2`). -/
theorem reduces_iff :
    ReducesToBinary ↔ Slope.Binary.NoProfile11 (ZMod 2) Slope.Binary.profileE11 := by
  constructor
  · intro hR alg M hb hm hs hf hP
    obtain ⟨alg₀, M₀, hm₀, hs₀, hP₀⟩ := hR alg M hb hm hs hf hP
    exact E11Crossy.e11_false_F2 hm₀ hs₀ hP₀
  · intro hN alg M hb hm hs hf hP
    exact (hN alg M hb hm hs hf hP).elim

end Question

/-! ## Linear algebra helpers -/

section Helpers

variable {L : Type*} [Field L]

/-- If `y = Pᵀ x` with `det P` a unit, then `x = (Pᵀ)⁻¹ y`. -/
theorem inv_formula {P : Matrix (Fin 3) (Fin 3) L} (hP : IsUnit P.det) {x y : Fin 3 → L}
    (h : ∀ i, y i = ∑ a, P a i * x a) (a : Fin 3) : x a = ∑ i, Pᵀ⁻¹ a i * y i := by
  have hy : y = Pᵀ *ᵥ x := by
    funext i
    simp [Matrix.mulVec, dotProduct, h i, Matrix.transpose_apply]
  have hu : IsUnit Pᵀ.det := by rwa [Matrix.det_transpose]
  have e : Pᵀ⁻¹ *ᵥ y = x := by
    rw [hy, Matrix.mulVec_mulVec, Matrix.nonsing_inv_mul _ hu, Matrix.one_mulVec]
  rw [← e]
  simp [Matrix.mulVec, dotProduct]

/-- The triple product is multiplied by `det P` under `x ↦ Pᵀ x`. -/
theorem triple_transform {R : Type*} [CommRing R] (P : Matrix (Fin 3) (Fin 3) R)
    (x y h : Fin 3 → R) :
    let X : Fin 3 → R := fun i => ∑ a, P a i * x a
    let Y : Fin 3 → R := fun i => ∑ a, P a i * y a
    let H : Fin 3 → R := fun i => ∑ a, P a i * h a
    (X 1 * Y 2 - X 2 * Y 1) * H 0 + (X 2 * Y 0 - X 0 * Y 2) * H 1 +
        (X 0 * Y 1 - X 1 * Y 0) * H 2 =
      P.det * ((x 1 * y 2 - x 2 * y 1) * h 0 + (x 2 * y 0 - x 0 * y 2) * h 1 +
        (x 0 * y 1 - x 1 * y 0) * h 2) := by
  intro X Y H
  simp only [X, Y, H, Fin.sum_univ_three, Matrix.det_fin_three]
  ring

theorem idem01 {x : L} (h : x * x = x) : x = 0 ∨ x = 1 := by
  have : x * (x - 1) = 0 := by linear_combination h
  rcases mul_eq_zero.mp this with h0 | h1
  · exact Or.inl h0
  · exact Or.inr (sub_eq_zero.mp h1)

/-- The scalar core of the frame normal identity: with `w = c₀ g₀ + c₁ g₁` (binary `c`),
`q = c₀ t₁₀ + c₁ t₁₁`, `gⱼ = t₀ⱼ + z t₁ⱼ`, `d = det t` and `2 = 0`:
`d (w₁ w₂² − w₂ w₁²) = g₀ g₁ (g₁ − g₀) (w₁ q₂ − w₂ q₁)`. -/
theorem frame_pair {R : Type*} [CommRing R] (h2 : (2 : R) = 0)
    {c10 c11 c20 c21 t00 t01 t10 t11 z g0 g1 w1 w2 q1 q2 d : R}
    (h10 : c10 * c10 = c10) (h11 : c11 * c11 = c11) (h20 : c20 * c20 = c20)
    (h21 : c21 * c21 = c21)
    (hg0 : g0 = t00 + z * t10) (hg1 : g1 = t01 + z * t11)
    (hw1 : w1 = c10 * g0 + c11 * g1) (hw2 : w2 = c20 * g0 + c21 * g1)
    (hq1 : q1 = c10 * t10 + c11 * t11) (hq2 : q2 = c20 * t10 + c21 * t11)
    (hd : d = t00 * t11 - t01 * t10) :
    d * (w1 * (w2 * w2) - w2 * (w1 * w1)) = g0 * g1 * (g1 - g0) * (w1 * q2 - w2 * q1) := by
  have e1 : w1 * w1 = c10 * g0 ^ 2 + c11 * g1 ^ 2 := by
    rw [hw1]
    linear_combination g0 ^ 2 * h10 + g1 ^ 2 * h11 + c10 * c11 * g0 * g1 * h2
  have e2 : w2 * w2 = c20 * g0 ^ 2 + c21 * g1 ^ 2 := by
    rw [hw2]
    linear_combination g0 ^ 2 * h20 + g1 ^ 2 * h21 + c20 * c21 * g0 * g1 * h2
  rw [e1, e2]
  subst hw1 hw2 hq1 hq2 hd hg0 hg1
  ring

/-- The pair identity without binary coefficients: `w₁ q₂ − w₂ q₁ = det t · (c₁₀ c₂₁ − c₁₁ c₂₀)`. -/
theorem frame_minor {R : Type*} [CommRing R]
    {c10 c11 c20 c21 t00 t01 t10 t11 z g0 g1 w1 w2 q1 q2 : R}
    (hg0 : g0 = t00 + z * t10) (hg1 : g1 = t01 + z * t11)
    (hw1 : w1 = c10 * g0 + c11 * g1) (hw2 : w2 = c20 * g0 + c21 * g1)
    (hq1 : q1 = c10 * t10 + c11 * t11) (hq2 : q2 = c20 * t10 + c21 * t11) :
    w1 * q2 - w2 * q1 = (t00 * t11 - t01 * t10) * (c10 * c21 - c11 * c20) := by
  subst hw1 hw2 hq1 hq2 hg0 hg1
  ring

end Helpers

/-! ## The frame coordinates -/

section Frame

variable {k : Type u} [Field k] {m r : ℕ} {alg : BilinearAlgorithm k 3 2 m r}
  {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "ι" => algebraMap k (RatFunc k)

/-- Explicit data of a binary frame. -/
def IsFrame (alg : BilinearAlgorithm k 3 2 m r) (c : Fin r → Fin 3 → Fin 2 → k)
    (S : Matrix (Fin 3) (Fin 3) k) (T : Matrix (Fin 2) (Fin 2) k) (ν : Fin r → k) : Prop :=
  (∀ t a b, c t a b * c t a b = c t a b) ∧ S.det ≠ 0 ∧ T.det ≠ 0 ∧
    ∀ (t : Fin r) (X : Matrix (Fin 3) (Fin 2) k),
      alg.alpha t X = ν t * ∑ a, ∑ b, c t a b * (S * X * T) a b

theorem binaryFrame_iff :
    Slope.Binary.BinaryFrame alg ↔ ∃ c S T ν, IsFrame alg c S T ν := Iff.rfl

/-- `w_a = Σ_b c_{ab} g_b`. -/
def wv (c : Fin r → Fin 3 → Fin 2 → k) (T : Matrix (Fin 2) (Fin 2) k) (a : Fin 3) :
    Fin r → RatFunc k :=
  fun t => ∑ b, algebraMap k (RatFunc k) (c t a b) * Slope.Binary.gRow T b

/-- `q_a = Σ_b c_{ab} T_{1b}`. -/
def qv (c : Fin r → Fin 3 → Fin 2 → k) (T : Matrix (Fin 2) (Fin 2) k) (a : Fin 3) :
    Fin r → RatFunc k :=
  fun t => ∑ b, algebraMap k (RatFunc k) (c t a b) * algebraMap k (RatFunc k) (T 1 b)

/-- `ℓ = Σ_a S_{a0} w_a`. -/
def ell (c : Fin r → Fin 3 → Fin 2 → k) (S : Matrix (Fin 3) (Fin 3) k)
    (T : Matrix (Fin 2) (Fin 2) k) : Fin r → RatFunc k :=
  fun t => ∑ a, algebraMap k (RatFunc k) (S a 0) * wv c T a t

/-- `ℓ⁻¹`, pointwise. -/
def ellInv (c : Fin r → Fin 3 → Fin 2 → k) (S : Matrix (Fin 3) (Fin 3) k)
    (T : Matrix (Fin 2) (Fin 2) k) : Fin r → RatFunc k :=
  fun t => (ell c S T t)⁻¹

/-- The frame coordinates `ã = w/ℓ`. -/
def aT (c : Fin r → Fin 3 → Fin 2 → k) (S : Matrix (Fin 3) (Fin 3) k)
    (T : Matrix (Fin 2) (Fin 2) k) : Fin 3 → Fin r → RatFunc k :=
  fun a t => wv c T a t / ell c S T t

/-- The frame coordinates `b̃ = q/ℓ`. -/
def bT (c : Fin r → Fin 3 → Fin 2 → k) (S : Matrix (Fin 3) (Fin 3) k)
    (T : Matrix (Fin 2) (Fin 2) k) : Fin 3 → Fin r → RatFunc k :=
  fun a t => qv c T a t / ell c S T t

/-- `S` over `F`. -/
def SF (S : Matrix (Fin 3) (Fin 3) k) : Matrix (Fin 3) (Fin 3) (RatFunc k) :=
  S.map (algebraMap k (RatFunc k))

/-- `κ = g₀ g₁ (g₁ − g₀)`. -/
def kap (T : Matrix (Fin 2) (Fin 2) k) : RatFunc k :=
  Slope.Binary.gRow T 0 * Slope.Binary.gRow T 1 * (Slope.Binary.gRow T 1 - Slope.Binary.gRow T 0)

variable {c : Fin r → Fin 3 → Fin 2 → k} {S : Matrix (Fin 3) (Fin 3) k}
  {T : Matrix (Fin 2) (Fin 2) k} {ν : Fin r → k}

theorem two_eq_zero_F (h2 : (2 : k) = 0) : (2 : F) = 0 := by
  rw [← map_ofNat (algebraMap k F) 2, h2, map_zero]

theorem det_SF (S : Matrix (Fin 3) (Fin 3) k) : (SF S).det = ι S.det := by
  rw [RingHom.map_det]
  rfl

theorem isUnit_det_SF (hS : S.det ≠ 0) : IsUnit (SF S).det := by
  rw [det_SF]
  exact isUnit_iff_ne_zero.mpr ((map_ne_zero _).mpr hS)

theorem kap_ne_zero (hT : T.det ≠ 0) : kap T ≠ 0 := by
  rw [Matrix.det_fin_two] at hT
  open Slope.Binary in
  have h0 : gRow T 0 ≠ 0 := lin_ne_zero (by
    by_contra hc
    push Not at hc
    apply hT
    rw [hc.1, hc.2]
    ring)
  open Slope.Binary in
  have h1 : gRow T 1 ≠ 0 := lin_ne_zero (by
    by_contra hc
    push Not at hc
    apply hT
    rw [hc.1, hc.2]
    ring)
  open Slope.Binary in
  have h2 : gRow T 1 - gRow T 0 ≠ 0 := by
    have he : gRow T 1 - gRow T 0 =
        algebraMap k F (T 0 1 - T 0 0) + Slope.z k * algebraMap k F (T 1 1 - T 1 0) := by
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

theorem shearedA_eq (hF : IsFrame alg c S T ν) (i : Fin 3) (t : Fin r) :
    Slope.shearedA alg i t = ι (ν t) * ∑ a, ι (S a i) * wv c T a t := by
  obtain ⟨-, -, -, hα⟩ := hF
  simp only [Slope.shearedA, Slope.Acoeff, Slope.Bcoeff, aVec, bVec, hα,
    Slope.Binary.mul_unit_mul, wv, Slope.Binary.gRow, map_mul, map_sum]
  simp only [Fin.sum_univ_three, Fin.sum_univ_two]
  ring

theorem Bcoeff_eq (hF : IsFrame alg c S T ν) (i : Fin 3) (t : Fin r) :
    Slope.Bcoeff alg i t = ι (ν t) * ∑ a, ι (S a i) * qv c T a t := by
  obtain ⟨-, -, -, hα⟩ := hF
  simp only [Slope.Bcoeff, bVec, hα, Slope.Binary.mul_unit_mul, qv, map_mul, map_sum]
  simp only [Fin.sum_univ_three, Fin.sum_univ_two]
  ring

theorem shearedA_zero_eq (hF : IsFrame alg c S T ν) (t : Fin r) :
    Slope.shearedA alg 0 t = ι (ν t) * ell c S T t := by
  rw [shearedA_eq hF]
  rfl

theorem nu_ne (hF : IsFrame alg c S T ν) (hm : Slope.Moves alg M) (t : Fin r) : ι (ν t) ≠ 0 :=
  fun h => hm.a0_ne_zero t (by rw [shearedA_zero_eq hF, h, zero_mul])

theorem ell_ne (hF : IsFrame alg c S T ν) (hm : Slope.Moves alg M) (t : Fin r) :
    ell c S T t ≠ 0 :=
  fun h => hm.a0_ne_zero t (by rw [shearedA_zero_eq hF, h, mul_zero])

/-- `a = Sᵀ ã`. -/
theorem aVec_eq (hF : IsFrame alg c S T ν) (hm : Slope.Moves alg M) (i : Fin 3) (t : Fin r) :
    aVec M i t = ∑ a, ι (S a i) * aT c S T a t := by
  rw [hm.a_eq, shearedA_eq hF, shearedA_zero_eq hF, mul_div_mul_left _ _ (nu_ne hF hm t),
    Finset.sum_div]
  refine Finset.sum_congr rfl fun a _ => ?_
  simp only [aT]
  ring

/-- `b = Sᵀ b̃`. -/
theorem bVec_eq (hF : IsFrame alg c S T ν) (hm : Slope.Moves alg M) (i : Fin 3) (t : Fin r) :
    bVec M i t = ∑ a, ι (S a i) * bT c S T a t := by
  rw [hm.b_eq, Bcoeff_eq hF, shearedA_zero_eq hF, mul_div_mul_left _ _ (nu_ne hF hm t),
    Finset.sum_div]
  refine Finset.sum_congr rfl fun a _ => ?_
  simp only [bT]
  ring

theorem SF_apply (a i : Fin 3) : SF S a i = ι (S a i) := rfl

/-- `inv_formula` for `SF S`, elaborated over `F` itself. -/
theorem inv_formula_SF (hS : S.det ≠ 0) {x y : Fin 3 → F}
    (h : ∀ i, y i = ∑ a, SF S a i * x a) (a : Fin 3) : x a = ∑ i, (SF S)ᵀ⁻¹ a i * y i := by
  have hy : y = (SF S)ᵀ *ᵥ x := by
    funext i
    simp [Matrix.mulVec, dotProduct, h i, Matrix.transpose_apply]
  have hu : IsUnit (SF S)ᵀ.det := by rw [Matrix.det_transpose]; exact isUnit_det_SF hS
  have e : (SF S)ᵀ⁻¹ *ᵥ y = x := by
    rw [hy, Matrix.mulVec_mulVec, Matrix.nonsing_inv_mul _ hu, Matrix.one_mulVec]
  rw [← e]
  simp [Matrix.mulVec, dotProduct]

/-- `ã = R a` and `b̃ = R b` for one constant matrix `R` (namely `(Sᵀ)⁻¹`). -/
theorem exists_R (hF : IsFrame alg c S T ν) (hm : Slope.Moves alg M) :
    ∃ R : Matrix (Fin 3) (Fin 3) F,
      (∀ a t, aT c S T a t = ∑ i, R a i * aVec M i t) ∧
        ∀ a t, bT c S T a t = ∑ i, R a i * bVec M i t := by
  have ha (t : Fin r) : ∀ i, aVec M i t = ∑ a, SF S a i * aT c S T a t := fun i => by
    simp only [SF_apply]
    exact aVec_eq hF hm i t
  have hb (t : Fin r) : ∀ i, bVec M i t = ∑ a, SF S a i * bT c S T a t := fun i => by
    simp only [SF_apply]
    exact bVec_eq hF hm i t
  exact ⟨_, fun a t => inv_formula_SF hF.2.1 (ha t) a,
    fun a t => inv_formula_SF hF.2.1 (hb t) a⟩

/-- Multiplication by a frame coordinate stays in `X·P₁`. -/
theorem aT_mul_mem (hF : IsFrame alg c S T ν) (hm : Slope.Moves alg M)
    {X : Submodule F (Fin r → F)} {v : Fin r → F} (hv : v ∈ X) (a : Fin 3) :
    aT c S T a * v ∈ mulP1 (aVec M) X := by
  obtain ⟨R, hR, -⟩ := exists_R hF hm
  have e : aT c S T a * v = ∑ i, (R a i) • (aVec M i * v) := by
    funext t
    simp only [Pi.mul_apply, Finset.sum_apply, Pi.smul_apply, smul_eq_mul, hR a t,
      Finset.sum_mul]
    exact Finset.sum_congr rfl fun i _ => by ring
  rw [e]
  exact Submodule.sum_mem _ fun i _ => Submodule.smul_mem _ _ (mul_mem_mulP1 hv i)

/-- One component of the frame normal identity. -/
theorem frame_component (h2 : (2 : k) = 0) (hF : IsFrame alg c S T ν) (t : Fin r)
    (j l : Fin 3) :
    ι T.det * (aT c S T j t * (aT c S T l t * aT c S T l t) -
        aT c S T l t * (aT c S T j t * aT c S T j t)) =
      kap T * ((ell c S T t)⁻¹ * (aT c S T j t * bT c S T l t - aT c S T l t * bT c S T j t)) := by
  have hc := hF.1
  have hi (a : Fin 3) (b : Fin 2) : ι (c t a b) * ι (c t a b) = ι (c t a b) := by
    rw [← map_mul, hc]
  have K := frame_pair (two_eq_zero_F h2) (hi j 0) (hi j 1) (hi l 0) (hi l 1)
    (t00 := ι (T 0 0)) (t01 := ι (T 0 1)) (t10 := ι (T 1 0)) (t11 := ι (T 1 1))
    (z := Slope.z k) (g0 := Slope.Binary.gRow T 0) (g1 := Slope.Binary.gRow T 1)
    (w1 := wv c T j t) (w2 := wv c T l t) (q1 := qv c T j t) (q2 := qv c T l t)
    (d := ι T.det) rfl rfl (by simp [wv, Fin.sum_univ_two]) (by simp [wv, Fin.sum_univ_two])
    (by simp [qv, Fin.sum_univ_two]) (by simp [qv, Fin.sum_univ_two])
    (by simp [Matrix.det_fin_two])
  simp only [aT, bT]
  calc _ = ι T.det * (wv c T j t * (wv c T l t * wv c T l t) -
        wv c T l t * (wv c T j t * wv c T j t)) * (ell c S T t)⁻¹ ^ 3 := by ring
    _ = kap T * (wv c T j t * qv c T l t - wv c T l t * qv c T j t) * (ell c S T t)⁻¹ ^ 3 := by
        rw [K]; rfl
    _ = _ := by ring

/-- **Frame normal identity**: `κ · ℓ⁻¹ (ã × b̃) = det T · (ã × ã^[2])`. -/
theorem frame_normal_identity (h2 : (2 : k) = 0) (hF : IsFrame alg c S T ν) (i : Fin 3) :
    kap T • (ellInv c S T * cross F (aT c S T) (bT c S T) i) =
      ι T.det • cross F (aT c S T) (E11Kubik.sq (aT c S T)) i := by
  funext t
  have K := frame_component h2 hF t
  fin_cases i <;>
    simp only [Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, MovingFrame.cross_apply,
      E11Kubik.sq, ellInv, Pi.smul_apply, smul_eq_mul, Pi.sub_apply, Pi.mul_apply,
      Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons,
      Matrix.tail_cons]
  · linear_combination -(K 1 2)
  · linear_combination -(K 2 0)
  · linear_combination -(K 0 1)

/-- On `Y`, `b = b₀ a`. -/
theorem b_eq_on_Y (hs : Scaled M) {t : Fin r} (ht : t ∈ Yset M) (i : Fin 3) :
    bVec M i t = aVec M i t * bVec M 0 t := by
  obtain ⟨h₁, h₂⟩ := ((Fam.scaled_basics_gen M hs).2.2.2.2 t).mp (K327.satzG_mem_Yset.mp ht)
  have h0 : aVec M 0 t = 1 := congrFun (decomp_aVec_zero M hs) t
  simp only [cVec, Pi.sub_apply, Pi.mul_apply] at h₁ h₂
  fin_cases i
  · simp [h0]
  · simp only [Fin.mk_one]; linear_combination h₁
  · simp only [Fin.reduceFinMk]; linear_combination h₂

/-- On `Y`, `b̃ = b₀ ã`. -/
theorem bT_on_Y (hF : IsFrame alg c S T ν) (hm : Slope.Moves alg M) (hs : Scaled M)
    {t : Fin r} (ht : t ∈ Yset M) (a : Fin 3) :
    bT c S T a t = bVec M 0 t * aT c S T a t := by
  obtain ⟨R, hRa, hRb⟩ := exists_R hF hm
  rw [hRb, hRa, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [b_eq_on_Y hs ht]
  ring

theorem crossT_on_Y (hF : IsFrame alg c S T ν) (hm : Slope.Moves alg M) (hs : Scaled M)
    {t : Fin r} (ht : t ∈ Yset M) (i : Fin 3) :
    cross F (aT c S T) (bT c S T) i t = 0 := by
  have e := bT_on_Y hF hm hs ht
  fin_cases i <;>
    simp only [Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, MovingFrame.cross_apply, Pi.sub_apply,
      Pi.mul_apply, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.head_cons, Matrix.tail_cons, e] <;> ring

/-- The normal map of the frame: `h ↦ Σᵢ ℓ⁻¹ (ã × b̃)ᵢ hᵢ`. -/
def nMap (c : Fin r → Fin 3 → Fin 2 → k) (S : Matrix (Fin 3) (Fin 3) k)
    (T : Matrix (Fin 2) (Fin 2) k) : (Fin 3 → Fin r → RatFunc k) →ₗ[RatFunc k] (Fin r → RatFunc k) :=
  ∑ i : Fin 3, (LinearMap.mulLeft (RatFunc k)
    (ellInv c S T * cross (RatFunc k) (aT c S T) (bT c S T) i)).comp (LinearMap.proj i)

theorem nMap_apply (h : Fin 3 → Fin r → F) :
    nMap c S T h = ∑ i, ellInv c S T * cross F (aT c S T) (bT c S T) i * h i := by
  simp [nMap, mul_assoc]

variable (M) in
/-- `Z₄` of the frame: the image of `H³` under `nMap`. -/
def Z4F (c : Fin r → Fin 3 → Fin 2 → k) (S : Matrix (Fin 3) (Fin 3) k)
    (T : Matrix (Fin 2) (Fin 2) k) : Submodule (RatFunc k) (Fin r → RatFunc k) :=
  (piU 3 (Hsp (aVec M) (Jspace M))).map (nMap c S T)

theorem Z4F_le_HP3 (h2 : (2 : k) = 0) (hF : IsFrame alg c S T ν) (hm : Slope.Moves alg M) :
    Z4F M c S T ≤ HP (aVec M) (Hsp (aVec M) (Jspace M)) 3 := by
  rintro _ ⟨h, hh, rfl⟩
  have hm' := mem_piU.1 hh
  have hk := kap_ne_zero hF.2.2.1
  set H := Hsp (aVec M) (Jspace M)
  have key (i : Fin 3) :
      ellInv c S T * cross F (aT c S T) (bT c S T) i * h i ∈ HP (aVec M) H 3 := by
    have e1 : ellInv c S T * cross F (aT c S T) (bT c S T) i =
        ((kap T)⁻¹ * ι T.det) • cross F (aT c S T) (E11Kubik.sq (aT c S T)) i := by
      rw [mul_smul, ← frame_normal_identity h2 hF i, smul_smul, inv_mul_cancel₀ hk, one_smul]
    have e : ellInv c S T * cross F (aT c S T) (bT c S T) i * h i =
        ((kap T)⁻¹ * ι T.det) • (cross F (aT c S T) (E11Kubik.sq (aT c S T)) i * h i) := by
      rw [e1, smul_mul_assoc]
    rw [e]
    refine Submodule.smul_mem _ _ ?_
    have hx := hm' i
    have m3 (j l : Fin 3) :
        aT c S T j * (aT c S T l * aT c S T l) * h i ∈ HP (aVec M) H 3 := by
      have : aT c S T j * (aT c S T l * aT c S T l) * h i =
          aT c S T j * (aT c S T l * (aT c S T l * h i)) := by ring
      rw [this]
      exact aT_mul_mem hF hm (aT_mul_mem hF hm (aT_mul_mem hF hm hx _) _) _
    fin_cases i <;>
      simp only [Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, MovingFrame.cross_apply,
        E11Kubik.sq, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
        Matrix.head_cons, Matrix.tail_cons, sub_mul] <;>
      exact Submodule.sub_mem _ (m3 _ _) (m3 _ _)
  rw [nMap_apply]
  exact Submodule.sum_mem _ fun i _ => key i

theorem Z4F_le_ker (hF : IsFrame alg c S T ν) (hm : Slope.Moves alg M) (hs : Scaled M) :
    Z4F M c S T ≤ LinearMap.ker (onSet (Yset M)) := by
  rintro _ ⟨h, -, rfl⟩
  rw [LinearMap.mem_ker]
  funext t
  rw [onSet_apply]
  split_ifs with ht
  · rw [nMap_apply]
    simp [Finset.sum_apply, crossT_on_Y hF hm hs ht]
  · rfl

/-- `nMap` is injective on `H³`: by the triple product it is `E11Kubik.normalMap` after the
constant change `h ↦ Sᵀ h`. -/
theorem nMap_injOn (hF : IsFrame alg c S T ν) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hV : Hsp (aVec M) (Hsp (aVec M) (Jspace M)) = ⊥) {h : Fin 3 → Fin r → F}
    (hh : h ∈ piU 3 (Hsp (aVec M) (Jspace M))) (h0 : nMap c S T h = 0) : h = 0 := by
  set h' : Fin 3 → Fin r → F := fun i => ∑ a, (SF S a i) • h a with hh'def
  have hh' : h' ∈ piU 3 (Hsp (aVec M) (Jspace M)) := by
    refine mem_piU.2 fun i => Submodule.sum_mem _ fun a _ => Submodule.smul_mem _ _ ?_
    exact mem_piU.1 hh a
  have hsumT (t : Fin r) : ∑ i, cross F (aT c S T) (bT c S T) i t * h i t = 0 := by
    have e := congrFun h0 t
    rw [nMap_apply] at e
    simp only [Finset.sum_apply, Pi.mul_apply, ellInv, Pi.zero_apply, mul_assoc,
      ← Finset.mul_sum] at e
    exact (mul_eq_zero.mp e).resolve_left (inv_ne_zero (ell_ne hF hm t))
  have hsum (t : Fin r) : ∑ i, cross F (aVec M) (bVec M) i t * h' i t = 0 := by
    have tr := triple_transform (SF S) (fun a => aT c S T a t) (fun a => bT c S T a t)
      (fun a => h a t)
    have ea (i : Fin 3) : aVec M i t = ∑ a, SF S a i * aT c S T a t := by
      simp only [SF_apply]; exact aVec_eq hF hm i t
    have eb (i : Fin 3) : bVec M i t = ∑ a, SF S a i * bT c S T a t := by
      simp only [SF_apply]; exact bVec_eq hF hm i t
    have eh (i : Fin 3) : h' i t = ∑ a, SF S a i * h a t := by
      simp [hh'def, Finset.sum_apply, Pi.smul_apply, smul_eq_mul]
    have hT := hsumT t
    simp only [Fin.sum_univ_three, MovingFrame.cross_apply, Pi.sub_apply, Pi.mul_apply,
      Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons,
      Matrix.tail_cons] at hT ⊢
    simp only at tr
    rw [ea 0, ea 1, ea 2, eb 0, eb 1, eb 2, eh 0, eh 1, eh 2, tr, hT, mul_zero]
  have hN : E11Kubik.normalMap alg M h' = 0 := by
    funext t
    rw [E11Kubik.normalMap_apply]
    simp only [Finset.sum_apply, Pi.mul_apply, Pi.zero_apply, mul_assoc, ← Finset.mul_sum]
    rw [hsum t, mul_zero]
  have hz := E11Kubik.normalMap_injOn hm hs hV hh' hN
  funext a t
  have := inv_formula_SF hF.2.1 (x := fun a => h a t)
    (y := fun i => h' i t) (fun i => by simp [hh'def, Finset.sum_apply, smul_eq_mul]) a
  simp only [hz, Pi.zero_apply, mul_zero, Finset.sum_const_zero] at this
  simpa using this

theorem finrank_Z4F (hF : IsFrame alg c S T ν) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hV : Hsp (aVec M) (Hsp (aVec M) (Jspace M)) = ⊥)
    [FiniteDimensional F (Hsp (aVec M) (Jspace M))] :
    finrank F (Z4F M c S T) = 3 * finrank F (Hsp (aVec M) (Jspace M)) := by
  have hker : piU 3 (Hsp (aVec M) (Jspace M)) ⊓ LinearMap.ker (nMap c S T) = ⊥ := by
    rw [eq_bot_iff]
    rintro h ⟨hh, hc⟩
    exact (Submodule.mem_bot F).2 (nMap_injOn hF hm hs hV hh hc)
  have hr := MovingFrame.finrank_map_add_inf_ker (nMap c S T)
    (piU 3 (Hsp (aVec M) (Jspace M)))
  rw [hker, finrank_bot, MovingFrame.finrank_piU] at hr
  unfold Z4F
  omega

/-- **`a` on `Y`, binary up to the common basis change**: at a rank-one position,
`a(t) = Sᵀu / (Sᵀu)₀` with a binary vector `u` and `(Sᵀu)₀ ≠ 0`. -/
theorem a_on_Y_frame (hF : IsFrame alg c S T ν) (hm : Slope.Moves alg M) (hs : Scaled M)
    {t : Fin r} (ht : t ∈ Yset M) :
    ∃ u : Fin 3 → k, (∀ a, u a * u a = u a) ∧ (∑ a, u a * S a 0) ≠ 0 ∧
      ∀ i, aVec M i t = ι (∑ a, u a * S a i) / ι (∑ a, u a * S a 0) := by
  classical
  have hc := hF.1
  have hT := hF.2.2.1
  have hℓ := ell_ne hF hm t
  -- the minors of `c t` vanish
  have hpair (j l : Fin 3) : wv c T j t * qv c T l t - wv c T l t * qv c T j t = 0 := by
    have hx := crossT_on_Y hF hm hs ht
    have e : aT c S T j t * bT c S T l t - aT c S T l t * bT c S T j t =
        (wv c T j t * qv c T l t - wv c T l t * qv c T j t) / (ell c S T t) ^ 2 := by
      simp only [aT, bT]; field_simp
    have h0 : aT c S T j t * bT c S T l t - aT c S T l t * bT c S T j t = 0 := by
      have c0 := hx 0; have c1 := hx 1; have c2 := hx 2
      simp only [MovingFrame.cross_apply, Pi.sub_apply, Pi.mul_apply, Matrix.cons_val_zero,
        Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons] at c0 c1 c2
      fin_cases j <;> fin_cases l <;>
        simp only [Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk] <;>
        first | ring1 | linear_combination c0 | linear_combination -c0 | linear_combination c1 | linear_combination -c1 | linear_combination c2 | linear_combination -c2
    rw [e] at h0
    exact (div_eq_zero_iff.mp h0).resolve_right (pow_ne_zero 2 hℓ)
  have hmin (j l : Fin 3) : c t j 0 * c t l 1 = c t j 1 * c t l 0 := by
    have e := frame_minor (c10 := ι (c t j 0)) (c11 := ι (c t j 1)) (c20 := ι (c t l 0))
      (c21 := ι (c t l 1)) (t00 := ι (T 0 0)) (t01 := ι (T 0 1)) (t10 := ι (T 1 0))
      (t11 := ι (T 1 1)) (z := Slope.z k) (g0 := Slope.Binary.gRow T 0)
      (g1 := Slope.Binary.gRow T 1) (w1 := wv c T j t) (w2 := wv c T l t) (q1 := qv c T j t)
      (q2 := qv c T l t) rfl rfl (by simp [wv, Fin.sum_univ_two])
      (by simp [wv, Fin.sum_univ_two]) (by simp [qv, Fin.sum_univ_two])
      (by simp [qv, Fin.sum_univ_two])
    rw [hpair j l] at e
    have hd : ι (T 0 0) * ι (T 1 1) - ι (T 0 1) * ι (T 1 0) ≠ 0 := by
      rw [← map_mul, ← map_mul, ← map_sub, ← Matrix.det_fin_two]
      exact (map_ne_zero _).mpr hT
    have e2 := (mul_eq_zero.mp e.symm).resolve_left hd
    rw [← map_mul, ← map_mul, ← map_sub] at e2
    exact sub_eq_zero.mp ((map_eq_zero _).mp e2)
  -- a position `a₀` with `w_{a₀} ≠ 0`
  obtain ⟨a₀, -, ha₀⟩ := Finset.exists_ne_zero_of_sum_ne_zero hℓ
  have hw₀ : wv c T a₀ t ≠ 0 := fun h => ha₀ (by rw [h, mul_zero])
  have key (a : Fin 3) : wv c T a t = 0 ∨ wv c T a t = wv c T a₀ t := by
    have hmn := hmin a a₀
    have hw := hw₀
    simp only [wv, Fin.sum_univ_two] at hw ⊢
    rcases idem01 (hc t a 0) with e1 | e1 <;> rcases idem01 (hc t a 1) with e2 | e2 <;>
      rcases idem01 (hc t a₀ 0) with e3 | e3 <;> rcases idem01 (hc t a₀ 1) with e4 | e4 <;>
      simp [e1, e2, e3, e4] at hmn hw ⊢
  set G := wv c T a₀ t
  let u : Fin 3 → k := fun a => if wv c T a t = 0 then 0 else 1
  have hwu (a : Fin 3) : wv c T a t = ι (u a) * G := by
    simp only [u]
    split_ifs with h
    · rw [h, map_zero, zero_mul]
    · rw [map_one, one_mul]; exact (key a).resolve_left h
  have hell : ell c S T t = ι (∑ a, u a * S a 0) * G := by
    simp only [ell, hwu, map_sum, map_mul, Finset.sum_mul]
    exact Finset.sum_congr rfl fun a _ => by ring
  have hD : (∑ a, u a * S a 0) ≠ 0 := by
    intro h0
    apply hℓ
    rw [hell, h0, map_zero, zero_mul]
  have hD' : ι (∑ a, u a * S a 0) ≠ 0 := (map_ne_zero _).mpr hD
  refine ⟨u, fun a => by simp only [u]; split_ifs <;> simp, hD, fun i => ?_⟩
  calc aVec M i t = ∑ a, ι (S a i) * (ι (u a) * G / (ι (∑ a, u a * S a 0) * G)) := by
        rw [aVec_eq hF hm]
        simp only [aT, hwu, hell]
    _ = ∑ a, ι (u a * S a i) / ι (∑ a, u a * S a 0) :=
        Finset.sum_congr rfl fun a _ => by rw [map_mul, mul_div_mul_right _ _ hw₀]; ring
    _ = _ := by rw [← Finset.sum_div]; congr 1; rw [map_sum]

end Frame

/-! ## The E₁₁ chain in the frame `BinaryFrame` -/

section E11

variable {k : Type u} [Field k] {alg : BilinearAlgorithm k 3 2 11 54}
  {M : BilinearAlgorithm (RatFunc k) 3 2 11 54}

local notation "HP₁ᴱ" => mulP1 (aVec M) (Hsp (aVec M) (Jspace M))
local notation "HP₂ᴱ" => mulP1 (aVec M) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M)))
local notation "HP₃ᴱ" =>
  mulP1 (aVec M) (mulP1 (aVec M) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M))))

/-- **Astra §2 (c) for `BinaryFrame`**: `dim HP₂ + 12 ≤ dim HP₃ + u`. -/
theorem part_c_frame (h2 : (2 : k) = 0) (hb : Slope.Binary.BinaryFrame alg)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) :
    finrank (RatFunc k) HP₂ᴱ + 12 ≤ finrank (RatFunc k) HP₃ᴱ + Slope.Brent.uDim M := by
  obtain ⟨c, S, T, ν, hF⟩ := hb
  obtain ⟨h0, hK, -, -, -, -, -, -, -, dH, -, hV, -⟩ := E11Bridge.e11_data hm hs hP
  have hZ := finrank_Z4F hF hm hs hV
  rw [dH] at hZ
  have hXX : HP₂ᴱ ≤ HP₃ᴱ := MovingFrame.HP_le_succ h0 _ 2
  have hZle : Z4F M c S T ≤ HP₃ᴱ ⊓ LinearMap.ker (onSet (Yset M)) :=
    le_inf (Z4F_le_HP3 h2 hF hm) (Z4F_le_ker hF hm hs)
  have hS : HP₂ᴱ ≤ Kprime M := by
    rw [hK]
    exact MovingFrame.mulP1_mono (MovingFrame.mulP1_Hsp_le _)
  have hU : HP₂ᴱ ⊓ LinearMap.ker (onSet (Yset M)) ≤ R328.Usp M :=
    fun x hx => ⟨hS hx.1, E11Kubik.ker_onSet_Y_le hs hx.2⟩
  have key := E11Kubik.dim_add_le_of_restrict (K := RatFunc k) (V := Fin 54 → RatFunc k)
    (W := Fin 54 → RatFunc k) (onSet (Yset M)) hXX hZle hU
  have eu : Slope.Brent.uDim M = finrank (RatFunc k) (R328.Usp M) := rfl
  rw [eu]
  rw [hZ] at key
  exact key

/-- **The two cases for `BinaryFrame`**: `(k, L) = (11, 21)` or `(k, L, u) = (10, 18, 2)`. -/
theorem e11_cases_frame (h2 : (2 : k) = 0) (hb : Slope.Binary.BinaryFrame alg)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) :
    (finrank (RatFunc k) HP₁ᴱ = 11 ∧ finrank (RatFunc k) HP₂ᴱ = 21) ∨
      (finrank (RatFunc k) HP₁ᴱ = 10 ∧ finrank (RatFunc k) HP₂ᴱ = 18 ∧
        Slope.Brent.uDim M = 2) :=
  (E11Bridge.e11_cubic hm hs hP).2.2.2.2.2.2 _ (E11Kubik.u_le_two hs hP)
    (part_c_frame h2 hb hm hs hP)

/-- **The equality case `k = 10` for `BinaryFrame`** (Astra §3, first paragraph), with the
frame's `Z₄` in place of `λ⁻¹ Z₄`. -/
theorem e11_k10_sharp_frame (h2 : (2 : k) = 0) {c : Fin 54 → Fin 3 → Fin 2 → k}
    {S : Matrix (Fin 3) (Fin 3) k} {T : Matrix (Fin 2) (Fin 2) k} {ν : Fin 54 → k}
    (hF : IsFrame alg c S T ν) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank (RatFunc k) HP₁ᴱ = 10) (hL : finrank (RatFunc k) HP₂ᴱ = 18)
    (hu : Slope.Brent.uDim M = 2) :
    finrank (RatFunc k) HP₃ᴱ = 28 ∧
      HP₂ᴱ ⊓ LinearMap.ker (onSet (Yset M)) = R328.Usp M ∧
      Z4F M c S T = HP₃ᴱ ⊓ LinearMap.ker (onSet (Yset M)) ∧
      HP₂ᴱ.map (onSet (Yset M)) = HP₃ᴱ.map (onSet (Yset M)) ∧
      finrank (RatFunc k) (HP₂ᴱ.map (onSet (Yset M))) = 16 := by
  obtain ⟨h0, hK, -, -, -, -, -, -, -, dH, -, hV, -⟩ := E11Bridge.e11_data hm hs hP
  have hd := (E11Bridge.e11_cubic hm hs hP).2.2.2.2.2.1
  have hc := part_c_frame h2 ⟨c, S, T, ν, hF⟩ hm hs hP
  rw [hk, hL] at hd
  rw [hL, hu] at hc
  have h28 : finrank (RatFunc k) HP₃ᴱ = 28 := by omega
  have hZ := finrank_Z4F hF hm hs hV
  rw [dH] at hZ
  have hXX : HP₂ᴱ ≤ HP₃ᴱ := MovingFrame.HP_le_succ h0 _ 2
  have hZle : Z4F M c S T ≤ HP₃ᴱ ⊓ LinearMap.ker (onSet (Yset M)) :=
    le_inf (Z4F_le_HP3 h2 hF hm) (Z4F_le_ker hF hm hs)
  have hS : HP₂ᴱ ≤ Kprime M := by
    rw [hK]
    exact MovingFrame.mulP1_mono (MovingFrame.mulP1_Hsp_le _)
  have hU : HP₂ᴱ ⊓ LinearMap.ker (onSet (Yset M)) ≤ R328.Usp M :=
    fun x hx => ⟨hS hx.1, E11Kubik.ker_onSet_Y_le hs hx.2⟩
  have eu : Slope.Brent.uDim M = finrank (RatFunc k) (R328.Usp M) := rfl
  have heq : finrank (RatFunc k) HP₂ᴱ + finrank (RatFunc k) (Z4F M c S T) =
      finrank (RatFunc k) HP₃ᴱ + finrank (RatFunc k) (R328.Usp M) := by omega
  obtain ⟨e1, e2, e3⟩ := E11Kubik.restrict_eq_of_dim_eq (K := RatFunc k)
    (V := Fin 54 → RatFunc k) (W := Fin 54 → RatFunc k) (onSet (Yset M)) hXX hZle hU heq
  have hr := MovingFrame.finrank_map_add_inf_ker (onSet (Yset M)) HP₂ᴱ
  rw [e1, ← eu, hu, hL] at hr
  exact ⟨h28, e1, e2, e3, by omega⟩

/-- In the case `(10, 18, 2)`, `CrossY` gives `CrossU`, for `BinaryFrame`. -/
theorem crossU_of_crossY_frame (h2 : (2 : k) = 0) (hb : Slope.Binary.BinaryFrame alg)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank (RatFunc k) HP₁ᴱ = 10) (hL : finrank (RatFunc k) HP₂ᴱ = 18)
    (hu : Slope.Brent.uDim M = 2) (hY : E11KZehn.CrossY M) : E11KZehn.CrossU M := by
  obtain ⟨c, S, T, ν, hF⟩ := hb
  obtain ⟨-, eU, -⟩ := e11_k10_sharp_frame h2 hF hm hs hP hk hL hu
  have hUle : R328.Usp M ≤ HP₂ᴱ := by rw [← eU]; exact inf_le_left
  intro j hj hjU
  have hj1 := E11KZehn.mem_HP1_of_cross hm hs hP hj (hUle (hjU 1)) (hUle (hjU 2))
  exact hY j hj1 fun i => Slope.Brent.onSet_Y_eq_zero_of_KOn M (hjU i).2

theorem e11_k11_of_syzU_frame (h2 : (2 : k) = 0) (hb : Slope.Binary.BinaryFrame alg)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hU : finrank (RatFunc k) HP₁ᴱ = 10 → finrank (RatFunc k) HP₂ᴱ = 18 →
      Slope.Brent.uDim M = 2 → E11KZehn.SyzU M) :
    finrank (RatFunc k) HP₁ᴱ = 11 ∧ finrank (RatFunc k) HP₂ᴱ = 21 := by
  rcases e11_cases_frame h2 hb hm hs hP with h | ⟨hk, hL, hu⟩
  · exact h
  · exact (E11KZehn.k10_excluded hm hs hP hk hu (hU hk hL hu)).elim

theorem e11_k11_of_crossU_frame (h2 : (2 : k) = 0) (hb : Slope.Binary.BinaryFrame alg)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hC : finrank (RatFunc k) HP₁ᴱ = 10 → finrank (RatFunc k) HP₂ᴱ = 18 →
      Slope.Brent.uDim M = 2 → E11KZehn.CrossU M) :
    finrank (RatFunc k) HP₁ᴱ = 11 ∧ finrank (RatFunc k) HP₂ᴱ = 21 :=
  e11_k11_of_syzU_frame h2 hb hm hs hP fun hk hL hu =>
    E11KZehn.syzU_of_crossU hm hs hP (hC hk hL hu)

/-- **Only `(11, 21)` remains, given `CrossY` in the case `k = 10`**, for `BinaryFrame`. -/
theorem e11_k11_of_crossY_frame (h2 : (2 : k) = 0) (hb : Slope.Binary.BinaryFrame alg)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hY : finrank (RatFunc k) HP₁ᴱ = 10 → finrank (RatFunc k) HP₂ᴱ = 18 →
      Slope.Brent.uDim M = 2 → E11KZehn.CrossY M) :
    finrank (RatFunc k) HP₁ᴱ = 11 ∧ finrank (RatFunc k) HP₂ᴱ = 21 :=
  e11_k11_of_crossU_frame h2 hb hm hs hP fun hk hL hu =>
    crossU_of_crossY_frame h2 hb hm hs hP hk hL hu (hY hk hL hu)

end E11

/-! ## The data of `NoProfile11 (ZMod 2) profileE11` -/

section NoProfile

theorem two_eq_zero_ratFunc_zmod_two : (2 : RatFunc (ZMod 2)) = 0 := by
  rw [← map_ofNat (algebraMap (ZMod 2) (RatFunc (ZMod 2))) 2]
  have : (2 : ZMod 2) = 0 := rfl
  rw [this, map_zero]

variable {alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 11 54}
  {M : BilinearAlgorithm (RatFunc (RatFunc (ZMod 2))) 3 2 11 54}

local notation "F₂" => RatFunc (RatFunc (ZMod 2))

/-- The two cases for the data of `NoProfile11 (ZMod 2) profileE11`. -/
theorem e11_cases_noProfile (hb : Slope.Binary.BinaryFrame alg) (hm : Slope.Moves alg M)
    (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) :
    (finrank F₂ (mulP1 (aVec M) (Hsp (aVec M) (Jspace M))) = 11 ∧
        finrank F₂ (mulP1 (aVec M) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M)))) = 21) ∨
      (finrank F₂ (mulP1 (aVec M) (Hsp (aVec M) (Jspace M))) = 10 ∧
        finrank F₂ (mulP1 (aVec M) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M)))) = 18 ∧
        Slope.Brent.uDim M = 2) :=
  e11_cases_frame two_eq_zero_ratFunc_zmod_two hb hm hs hP

/-- Given `CrossY` in the case `k = 10`, only `(11, 21)` remains for the data of
`NoProfile11 (ZMod 2) profileE11`. -/
theorem e11_k11_of_crossY_noProfile (hb : Slope.Binary.BinaryFrame alg)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hY : finrank F₂ (mulP1 (aVec M) (Hsp (aVec M) (Jspace M))) = 10 →
      finrank F₂ (mulP1 (aVec M) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M)))) = 18 →
      Slope.Brent.uDim M = 2 → E11KZehn.CrossY M) :
    finrank F₂ (mulP1 (aVec M) (Hsp (aVec M) (Jspace M))) = 11 ∧
      finrank F₂ (mulP1 (aVec M) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M)))) = 21 :=
  e11_k11_of_crossY_frame two_eq_zero_ratFunc_zmod_two hb hm hs hP hY

end NoProfile

end YangBounds.E11Rahmen
