module

public import YangBounds.A10Dict

@[expose] public section

/-! # The counting identity over `F₂` in inequality form (Fable's K4)

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source: `erkundung/a10-a12/fable-beweisarchitektur.md`, §1 ((W0)–(W3)) and §2 (Satz 1,
Satz 1′ (T3)).

For an algorithm `alg` for `⟨3,2,m⟩` over `ZMod 2` with the dictionary of `A10Dict.lean`
(`leftVal`, `rightVal`, `OmegaT`) this file shows, for every `m` and `r`:

* `brent_colour` (W0): `Σ_t ℓ_c(t)_i ρ_{c'}(t)_j C_t = [c ≠ c'] e_{ij}`;
* `finrank_V_add_le` (W1, the inequality that needs no independence): `dim V + 3m ≤ r`;
* `card_Y_add_finrank_D_le` (W2): with independent products, `|Y_c| + dim D_c ≤ dim V`;
* `finrank_perp_le` (W3): `codim V₀ ≤ |Ω′|`, where `Ω′ ⊆ Ω` are the rank-two terms whose three
  right values are nonzero;
* **`count_le`** (Satz 1 in inequality form): `12m ≤ 2r + |Ω| + |Ω′|`;
* **`rightVal_ne_zero_of_card_le`** ((T3)): if `|Ω| + r ≤ 6m`, every right value of every
  rank-two term is nonzero.

Independent products (`IndepProducts`) follow from `r ≤ tensorRank` (`indepProducts_of_le`):
a dependent product can be dropped (`exists_shorter`). -/

namespace YangBounds.A10

open Finset Module

section Expand

variable {K : Type*} [Field K]

theorem matrix_eq_sum_unit {a b : ℕ} (X : Matrix (Fin a) (Fin b) K) :
    X = ∑ i, ∑ j, X i j • (unitMatrix i j : Matrix (Fin a) (Fin b) K) := by
  ext i' j'
  simp only [Matrix.sum_apply, Matrix.smul_apply, unitMatrix, Matrix.of_apply, smul_eq_mul,
    mul_ite, mul_one, mul_zero]
  rw [Finset.sum_eq_single i']
  · rw [Finset.sum_eq_single j']
    · simp
    · intro j _ hj
      simp [Ne.symm hj]
    · simp
  · intro i _ hi
    apply Finset.sum_eq_zero
    intro j _
    simp [Ne.symm hi]
  · simp

theorem form_expand' {a b : ℕ} (f : Matrix (Fin a) (Fin b) K →ₗ[K] K)
    (X : Matrix (Fin a) (Fin b) K) : f X = ∑ i, ∑ j, X i j * f (unitMatrix i j) := by
  conv_lhs => rw [matrix_eq_sum_unit X]
  simp only [map_sum, map_smul, smul_eq_mul]

end Expand

section Drop

variable {K : Type*} [Field K] {n l m r : ℕ}

/-- A dependent product can be dropped: an algorithm of length `r + 1` whose products satisfy a
relation with a nonzero coefficient gives one of length `r`. -/
theorem exists_shorter (alg : BilinearAlgorithm K n l m (r + 1)) (x : Fin (r + 1) → K)
    (t₀ : Fin (r + 1)) (hx : x t₀ ≠ 0)
    (hdep : ∀ A B, ∑ t, x t * (alg.alpha t A * alg.beta t B) = 0) :
    Nonempty (BilinearAlgorithm K n l m r) := by
  refine ⟨{ alpha := fun i => alg.alpha (t₀.succAbove i)
            beta := fun i => alg.beta (t₀.succAbove i)
            coeff := fun i => alg.coeff (t₀.succAbove i) -
              (x (t₀.succAbove i) / x t₀) • alg.coeff t₀
            correct := ?_ }⟩
  intro A B
  have h := hdep A B
  rw [Fin.sum_univ_succAbove _ t₀] at h
  set S := ∑ i, x (t₀.succAbove i) *
    (alg.alpha (t₀.succAbove i) A * alg.beta (t₀.succAbove i) B) with hS
  have h0 : alg.alpha t₀ A * alg.beta t₀ B = -(x t₀)⁻¹ * S := by
    apply mul_left_cancel₀ hx
    linear_combination h + S * (mul_inv_cancel₀ hx)
  rw [alg.correct A B, Fin.sum_univ_succAbove _ t₀, h0, hS]
  have key : ∀ i, (alg.alpha (t₀.succAbove i) A * alg.beta (t₀.succAbove i) B) •
      (alg.coeff (t₀.succAbove i) - (x (t₀.succAbove i) / x t₀) • alg.coeff t₀) =
      (alg.alpha (t₀.succAbove i) A * alg.beta (t₀.succAbove i) B) • alg.coeff (t₀.succAbove i) +
      (-(x t₀)⁻¹ * (x (t₀.succAbove i) *
        (alg.alpha (t₀.succAbove i) A * alg.beta (t₀.succAbove i) B))) • alg.coeff t₀ := by
    intro i
    rw [smul_sub, smul_smul, sub_eq_add_neg, ← neg_smul]
    congr 2
    ring
  simp only [key, Finset.sum_add_distrib, ← Finset.sum_smul, ← Finset.mul_sum]
  abel

end Drop

section Binary

variable {m r : ℕ} (alg : BilinearAlgorithm (ZMod 2) 3 2 m r)

/-- Independent products: the only relation `Σ_t x_t A_t ⊗ B_t = 0` is `x = 0`. -/
def IndepProducts : Prop :=
  ∀ x : Fin r → ZMod 2,
    (∀ i a b j, ∑ t, x t * (amat alg t i a * bmat alg t b j) = 0) → x = 0

theorem sum_swap2 {ι α β : Type*} [Fintype ι] [Fintype α] [Fintype β] (f : ι → ZMod 2)
    (A : α → β → ZMod 2) (g : ι → α → β → ZMod 2) :
    ∑ t, f t * ∑ i, ∑ a, A i a * g t i a = ∑ i, ∑ a, A i a * ∑ t, f t * g t i a := by
  simp only [Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun t _ => by ring

theorem dep_all {alg : BilinearAlgorithm (ZMod 2) 3 2 m r} {x : Fin r → ZMod 2}
    (hx : ∀ i a b j, ∑ t, x t * (amat alg t i a * bmat alg t b j) = 0)
    (A : Matrix (Fin 3) (Fin 2) (ZMod 2)) (B : Matrix (Fin 2) (Fin m) (ZMod 2)) :
    ∑ t, x t * (alg.alpha t A * alg.beta t B) = 0 := by
  calc ∑ t, x t * (alg.alpha t A * alg.beta t B)
      = ∑ t, (x t * alg.beta t B) * ∑ i, ∑ a, A i a * amat alg t i a := by
        refine Finset.sum_congr rfl fun t _ => ?_
        rw [form_expand' (alg.alpha t) A]
        simp only [amat]
        ring
    _ = ∑ i, ∑ a, A i a * ∑ t, (x t * alg.beta t B) * amat alg t i a := sum_swap2 _ _ _
    _ = 0 := by
        refine Finset.sum_eq_zero fun i _ => Finset.sum_eq_zero fun a _ => ?_
        have e : ∑ t, (x t * alg.beta t B) * amat alg t i a =
            ∑ t, (x t * amat alg t i a) * ∑ b, ∑ j, B b j * bmat alg t b j := by
          refine Finset.sum_congr rfl fun t _ => ?_
          rw [form_expand' (alg.beta t) B]
          simp only [bmat]
          ring
        have h3 : ∀ b j, ∑ t, (x t * amat alg t i a) * bmat alg t b j = 0 := by
          intro b j
          rw [← hx i a b j]
          exact Finset.sum_congr rfl fun t _ => by ring
        have e2 : ∑ t, (x t * amat alg t i a) * ∑ b, ∑ j, B b j * bmat alg t b j = 0 :=
          (sum_swap2 _ _ _).trans (by simp [h3])
        rw [e, e2, mul_zero]

/-- Minimal length gives independent products. -/
theorem indepProducts_of_le (h : r ≤ tensorRank (ZMod 2) 3 2 m) : IndepProducts alg := by
  intro x hx
  by_contra hne
  obtain ⟨t₀, ht₀⟩ : ∃ t, x t ≠ 0 := by
    by_contra hc
    push Not at hc
    exact hne (funext hc)
  cases r with
  | zero => exact Fin.elim0 t₀
  | succ r =>
    obtain ⟨alg'⟩ := exists_shorter alg x t₀ ht₀ (dep_all hx)
    have := tensorRank_le alg'
    omega

/-- Over `ZMod 2`, a term of an algorithm with independent products has a nonzero alpha form. -/
theorem alpha_ne_zero_of_indep (hI : IndepProducts alg) (t : Fin r) : alg.alpha t ≠ 0 := by
  intro h0
  have := congrFun (hI (Pi.single t 1) (fun i a b j => ?_)) t
  · simp at this
  · rw [Finset.sum_eq_single t]
    · simp [amat, h0]
    · intro s _ hs
      simp [Pi.single_apply, hs]
    · simp

/-! ## Brent in colours (W0) -/

/-- `e_i v_cᵀ`. -/
def Acol (c : Fin 3) (i : Fin 3) : Matrix (Fin 3) (Fin 2) (ZMod 2) :=
  ![unitMatrix i 0, unitMatrix i 1, unitMatrix i 0 + unitMatrix i 1] c

/-- `J v_c e_jᵀ`. -/
def Brow (c : Fin 3) (j : Fin m) : Matrix (Fin 2) (Fin m) (ZMod 2) :=
  ![unitMatrix 1 j, unitMatrix 0 j, unitMatrix 0 j + unitMatrix 1 j] c

theorem alpha_Acol (t : Fin r) (c i : Fin 3) : alg.alpha t (Acol c i) = leftVal alg t c i := by
  fin_cases c <;> simp [Acol, leftVal, amat, map_add]

theorem beta_Brow (t : Fin r) (c : Fin 3) (j : Fin m) :
    alg.beta t (Brow c j) = rightVal alg t c j := by
  fin_cases c <;> simp [Brow, rightVal, bmat, map_add]

theorem unit_eq_single {a b : ℕ} (i : Fin a) (j : Fin b) :
    (unitMatrix i j : Matrix (Fin a) (Fin b) (ZMod 2)) = Matrix.single i j 1 := by
  ext i' j'
  by_cases h1 : i' = i <;> by_cases h2 : j' = j <;>
    simp [unitMatrix, Matrix.single_apply, h1, h2, eq_comm]

theorem two_smul_zero {a b : ℕ} (X : Matrix (Fin a) (Fin b) (ZMod 2)) : X + X = 0 := by
  ext i j
  simp only [Matrix.add_apply, Matrix.zero_apply]
  generalize X i j = c
  revert c
  decide

theorem Acol_mul_Brow (c c' i : Fin 3) (j : Fin m) :
    Acol c i * Brow c' j = if c = c' then 0 else unitMatrix i j := by
  fin_cases c <;> fin_cases c' <;>
    simp [Acol, Brow, Matrix.add_mul, Matrix.mul_add, unit_eq_single,
      Matrix.single_mul_single_same, Matrix.single_mul_single_of_ne, two_smul_zero]

/-- **(W0)**, Brent in colours. -/
theorem brent_colour (c c' i : Fin 3) (j : Fin m) :
    ∑ t, (leftVal alg t c i * rightVal alg t c' j) • alg.coeff t =
      if c = c' then 0 else unitMatrix i j := by
  rw [← Acol_mul_Brow, alg.correct]
  simp only [alpha_Acol, beta_Brow]

theorem brent_entry (c c' i : Fin 3) (j : Fin m) (i' : Fin 3) (j' : Fin m) :
    ∑ t, leftVal alg t c i * rightVal alg t c' j * alg.coeff t i' j' =
      if c ≠ c' ∧ i' = i ∧ j' = j then 1 else 0 := by
  have h := congrArg (fun X : Matrix (Fin 3) (Fin m) (ZMod 2) => X i' j') (brent_colour alg c c' i j)
  simp only [Matrix.sum_apply, Matrix.smul_apply, smul_eq_mul] at h
  rw [h]
  by_cases hc : c = c' <;> simp [hc, unitMatrix]

/-! ## The path space `V`, the colour spaces `D_c` and `V₀` -/

/-- `E = F₂^{3×m}` in coordinates. -/
abbrev E (m : ℕ) := Fin 3 × Fin m → ZMod 2

/-- The path value `ℓ_c(t) ρ_c(t)ᵀ ∈ E`. -/
def pv (t : Fin r) (c : Fin 3) : E m := fun p => leftVal alg t c p.1 * rightVal alg t c p.2

/-- `x ↦ Σ_t x_t z(t)` with the path vector `z(t) = (pv t c)_c`. -/
noncomputable def Zlin : (Fin r → ZMod 2) →ₗ[ZMod 2] (Fin 3 → E m) :=
  Fintype.linearCombination (ZMod 2) (fun t c => pv alg t c)

theorem Zlin_apply (x : Fin r → ZMod 2) (c : Fin 3) (p : Fin 3 × Fin m) :
    Zlin alg x c p = ∑ t, x t * (leftVal alg t c p.1 * rightVal alg t c p.2) := by
  simp [Zlin, Fintype.linearCombination_apply, Finset.sum_apply, pv]

/-- The path space `V`. -/
noncomputable def Vsp : Submodule (ZMod 2) (Fin 3 → E m) := LinearMap.range (Zlin alg)

/-- The colour space `D_c`. -/
noncomputable def Dsp (c : Fin 3) : Submodule (ZMod 2) (E m) :=
  Submodule.span (ZMod 2) (Set.range fun t => pv alg t c)

/-- `V₀ = D₁ + D₂ + D₃`. -/
noncomputable def V0sp : Submodule (ZMod 2) (E m) :=
  Submodule.span (ZMod 2) (Set.range fun q : Fin r × Fin 3 => pv alg q.1 q.2)

theorem map_proj_Vsp (c : Fin 3) : (Vsp alg).map (LinearMap.proj c) = Dsp alg c := by
  rw [Vsp, ← LinearMap.range_comp]
  have : (LinearMap.proj c : (Fin 3 → E m) →ₗ[ZMod 2] E m).comp (Zlin alg) =
      Fintype.linearCombination (ZMod 2) (fun t => pv alg t c) := by
    ext x p
    simp [Zlin, Fintype.linearCombination_apply, Finset.sum_apply]
  rw [this, Fintype.range_linearCombination]
  rfl

/-! ## (W1) `dim V + 3m ≤ r` -/

/-- `N ↦ (⟨C_t, N⟩)_t`. -/
noncomputable def Wt : E m →ₗ[ZMod 2] (Fin r → ZMod 2) :=
  (Matrix.of fun (t : Fin r) (p : Fin 3 × Fin m) => alg.coeff t p.1 p.2).mulVecLin

theorem Wt_apply (N : E m) (t : Fin r) : Wt alg N t = ∑ p, alg.coeff t p.1 p.2 * N p := by
  simp [Wt, Matrix.mulVecLin_apply, Matrix.mulVec, dotProduct]

/-- Pairing with `N` through the coloured Brent equation. -/
theorem pair_brent (c c' : Fin 3) (hc : c ≠ c') (N : E m) (i : Fin 3) (j : Fin m) :
    ∑ t, leftVal alg t c i * rightVal alg t c' j * Wt alg N t = N (i, j) := by
  simp only [Wt_apply, Finset.mul_sum]
  rw [Finset.sum_comm]
  have e : ∀ p : Fin 3 × Fin m, ∑ t, leftVal alg t c i * rightVal alg t c' j *
      (alg.coeff t p.1 p.2 * N p) =
      (if c ≠ c' ∧ p.1 = i ∧ p.2 = j then 1 else 0) * N p := by
    intro p
    rw [← brent_entry alg c c' i j p.1 p.2, Finset.sum_mul]
    exact Finset.sum_congr rfl fun t _ => by ring
  simp only [e]
  rw [Finset.sum_eq_single (i, j)]
  · simp [hc]
  · intro p _ hp
    have : ¬(p.1 = i ∧ p.2 = j) := fun h => hp (Prod.ext h.1 h.2)
    simp [this]
  · simp

theorem Wt_injective : Function.Injective (Wt alg (m := m)) := by
  rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
  intro N hN
  funext p
  rw [← pair_brent alg 0 1 (by decide) N p.1 p.2, hN]
  simp

theorem Zlin_Wt (N : E m) : Zlin alg (Wt alg N) = 0 := by
  funext c p
  rw [Zlin_apply]
  simp only [Wt_apply, Finset.sum_mul, Pi.zero_apply]
  rw [Finset.sum_comm]
  refine Finset.sum_eq_zero fun p' _ => ?_
  have h := brent_entry alg c c p.1 p.2 p'.1 p'.2
  simp only [ne_eq, not_true_eq_false, false_and, ite_false] at h
  calc ∑ t, alg.coeff t p'.1 p'.2 * N p' * (leftVal alg t c p.1 * rightVal alg t c p.2)
      = N p' * ∑ t, leftVal alg t c p.1 * rightVal alg t c p.2 * alg.coeff t p'.1 p'.2 := by
        rw [Finset.mul_sum]
        exact Finset.sum_congr rfl fun t _ => by ring
    _ = 0 := by rw [h, mul_zero]

theorem finrank_E : finrank (ZMod 2) (E m) = 3 * m := by
  simp [E, Module.finrank_fintype_fun_eq_card]

/-- **(W1)**, inequality form: `dim V + 3m ≤ r`. -/
theorem finrank_V_add_le : finrank (ZMod 2) (Vsp alg) + 3 * m ≤ r := by
  have h1 := LinearMap.finrank_range_add_finrank_ker (Zlin alg)
  have h2 : LinearMap.range (Wt alg) ≤ LinearMap.ker (Zlin alg) := by
    rintro _ ⟨N, rfl⟩
    exact Zlin_Wt alg N
  have h3 := Submodule.finrank_mono h2
  rw [LinearMap.finrank_range_of_inj (Wt_injective alg), finrank_E] at h3
  simp only [Module.finrank_fintype_fun_eq_card, Fintype.card_fin] at h1
  unfold Vsp
  omega

/-! ## (W2) `|Y_c| + dim D_c ≤ dim V` -/

/-- `Y_c`: the terms with `ℓ_c(t) = 0`. -/
def Yc (c : Fin 3) : Finset (Fin r) := univ.filter fun t => leftVal alg t c = 0

theorem leftVal_two (t : Fin r) : leftVal alg t 2 = leftVal alg t 0 + leftVal alg t 1 := rfl

theorem rightVal_two (t : Fin r) : rightVal alg t 2 = rightVal alg t 1 + rightVal alg t 0 := rfl

theorem two_eq : (2 : ZMod 2) = 0 := by decide

/-- The core of (W2): a relation among the path vectors of `Y_c` is a relation among the
products. -/
theorem prod_zero_of_Y (c : Fin 3) (x : Fin r → ZMod 2) (hx : ∀ t, t ∉ Yc alg c → x t = 0)
    (hz : Zlin alg x = 0) (i : Fin 3) (a b : Fin 2) (j : Fin m) :
    ∑ t, x t * (amat alg t i a * bmat alg t b j) = 0 := by
  have hs : ∀ t i, x t * leftVal alg t c i = 0 := by
    intro t i
    by_cases ht : t ∈ Yc alg c
    · simp only [Yc, Finset.mem_filter] at ht
      rw [ht.2]
      simp
    · rw [hx t ht, zero_mul]
  have hZ : ∀ (c' : Fin 3) (i : Fin 3) (j : Fin m),
      ∑ t, x t * (leftVal alg t c' i * rightVal alg t c' j) = 0 := by
    intro c' i j
    have := Zlin_apply alg x c' (i, j)
    rw [hz] at this
    exact this.symm
  set T : Fin 2 → Fin 2 → ZMod 2 := fun a b => ∑ t, x t * (amat alg t i a * bmat alg t b j)
    with hTdef
  have h01 : T 0 1 = 0 := by
    have := hZ 0 i j
    simpa [leftVal, rightVal, T] using this
  have h10 : T 1 0 = 0 := by
    have := hZ 1 i j
    simpa [leftVal, rightVal, T] using this
  have h22 : T 0 0 + T 0 1 + T 1 0 + T 1 1 = 0 := by
    have := hZ 2 i j
    simp only [leftVal, rightVal, mul_add, add_mul, Finset.sum_add_distrib] at this
    simp only [T]
    linear_combination this
  have hsum : ∀ (f : Fin r → Fin 3 → ZMod 2), (∀ t i, x t * f t i = 0) → ∀ b,
      ∑ t, x t * (f t i * bmat alg t b j) = 0 := by
    intro f hf b
    refine Finset.sum_eq_zero fun t _ => ?_
    rw [← mul_assoc, hf t i, zero_mul]
  show T a b = 0
  fin_cases c
  · have h0 : ∀ b, T 0 b = 0 := hsum (fun t i => amat alg t i 0) (fun t i => hs t i)
    have h11 : T 1 1 = 0 := by
      linear_combination h22 - h0 0 - h01 - h10
    fin_cases a <;> fin_cases b
    exacts [h0 0, h01, h10, h11]
  · have h1 : ∀ b, T 1 b = 0 := hsum (fun t i => amat alg t i 1) (fun t i => hs t i)
    have h00 : T 0 0 = 0 := by
      linear_combination h22 - h01 - h10 - h1 1
    fin_cases a <;> fin_cases b
    exacts [h00, h01, h1 0, h1 1]
  · have hx01 : ∀ t i, x t * amat alg t i 0 = x t * amat alg t i 1 := by
      intro t i
      have h := hs t i
      simp only [leftVal] at h
      linear_combination h - x t * amat alg t i 1 * two_eq
    have heq : ∀ b, T 0 b = T 1 b := by
      intro b
      simp only [T]
      refine Finset.sum_congr rfl fun t _ => ?_
      rw [← mul_assoc, hx01, mul_assoc]
    have h11 : T 1 1 = 0 := by rw [← heq, h01]
    have h00 : T 0 0 = 0 := by rw [heq, h10]
    fin_cases a <;> fin_cases b
    exacts [h00, h01, h10, h11]

theorem finrank_inf_ker_add (φ : (Fin 3 → E m) →ₗ[ZMod 2] E m)
    (p : Submodule (ZMod 2) (Fin 3 → E m)) :
    finrank (ZMod 2) (p.map φ) + finrank (ZMod 2) (p ⊓ LinearMap.ker φ : Submodule _ _) =
      finrank (ZMod 2) p := by
  have h := LinearMap.finrank_range_add_finrank_ker (φ.domRestrict p)
  rw [LinearMap.range_domRestrict, LinearMap.ker_domRestrict] at h
  have e : finrank (ZMod 2) (p ⊓ LinearMap.ker φ : Submodule _ _) =
      finrank (ZMod 2) (Submodule.comap p.subtype (LinearMap.ker φ)) := by
    rw [← Submodule.map_comap_subtype, Submodule.finrank_map_subtype_eq]
  omega

/-- **(W2)**: with independent products, `|Y_c| + dim D_c ≤ dim V`. -/
theorem card_Y_add_finrank_D_le (hI : IndepProducts alg) (c : Fin 3) :
    (Yc alg c).card + finrank (ZMod 2) (Dsp alg c) ≤ finrank (ZMod 2) (Vsp alg) := by
  have hsplit := finrank_inf_ker_add (LinearMap.proj c) (Vsp alg)
  rw [map_proj_Vsp] at hsplit
  -- the path vectors of `Y_c`
  let b : (Yc alg c) → (Fin 3 → E m) := fun s => Zlin alg (Pi.single s.1 1)
  have hb : ∀ s, b s = fun c' => pv alg s.1 c' := by
    intro s
    simp [b, Zlin, Fintype.linearCombination_apply, Pi.single_apply]
  have hli : LinearIndependent (ZMod 2) b := by
    rw [Fintype.linearIndependent_iff]
    intro g hg
    let x : Fin r → ZMod 2 := fun t => if h : t ∈ Yc alg c then g ⟨t, h⟩ else 0
    have hxY : ∀ t, t ∉ Yc alg c → x t = 0 := fun t ht => by simp [x, ht]
    have hzx : Zlin alg x = ∑ s, g s • b s := by
      have : x = ∑ s : Yc alg c, g s • Pi.single s.1 (1 : ZMod 2) := by
        funext t
        simp only [Finset.sum_apply, Pi.smul_apply, Pi.single_apply, smul_eq_mul, mul_ite,
          mul_one, mul_zero, x]
        split_ifs with ht
        · rw [Finset.sum_eq_single ⟨t, ht⟩]
          · simp
          · intro s _ hs
            have : t ≠ s.1 := fun h => hs (Subtype.ext h.symm)
            simp [this]
          · simp
        · symm
          apply Finset.sum_eq_zero
          intro s _
          have : t ≠ s.1 := fun h => ht (h ▸ s.2)
          simp [this]
      rw [this, map_sum]
      simp only [map_smul, b]
    have hz : Zlin alg x = 0 := by rw [hzx, hg]
    have hx0 : x = 0 := hI x (prod_zero_of_Y alg c x hxY hz)
    intro s
    have := congrFun hx0 s.1
    simpa [x, s.2] using this
  have hcard := finrank_span_eq_card hli
  have hle : Submodule.span (ZMod 2) (Set.range b) ≤
      Vsp alg ⊓ LinearMap.ker (LinearMap.proj c) := by
    rw [Submodule.span_le]
    rintro _ ⟨s, rfl⟩
    refine ⟨⟨Pi.single s.1 1, rfl⟩, ?_⟩
    simp only [SetLike.mem_coe, LinearMap.mem_ker, LinearMap.proj_apply, hb]
    have hs := s.2
    simp only [Yc, Finset.mem_filter] at hs
    funext p
    simp [pv, hs.2]
  have := Submodule.finrank_mono hle
  rw [hcard, Fintype.card_coe] at this
  omega

theorem card_OmegaT :
    Fintype.card (OmegaT alg) = (univ.filter fun t : Fin r => ∀ c, leftVal alg t c ≠ 0).card := by
  convert Fintype.card_subtype (fun t : Fin r => ∀ c, leftVal alg t c ≠ 0)
  rfl

/-- `Y = Y₁ ∪ Y₂ ∪ Y₃` covers the complement of `Ω`. -/
theorem card_le_card_Omega_add :
    r ≤ Fintype.card (OmegaT alg) + (Yc alg 0).card + (Yc alg 1).card + (Yc alg 2).card := by
  classical
  have hΩ := card_OmegaT alg
  have hcover : (univ : Finset (Fin r)) ⊆
      (univ.filter fun t : Fin r => ∀ c, leftVal alg t c ≠ 0) ∪
        (Yc alg 0 ∪ Yc alg 1 ∪ Yc alg 2) := by
    intro t _
    by_cases h : ∀ c, leftVal alg t c ≠ 0
    · exact Finset.mem_union_left _ (by simp [h])
    · push Not at h
      obtain ⟨c, hc⟩ := h
      apply Finset.mem_union_right
      fin_cases c <;> simp_all [Yc]
  have h1 := Finset.card_le_card hcover
  have h2 := Finset.card_union_le (univ.filter fun t : Fin r => ∀ c, leftVal alg t c ≠ 0)
    (Yc alg 0 ∪ Yc alg 1 ∪ Yc alg 2)
  have h3 := Finset.card_union_le (Yc alg 0 ∪ Yc alg 1) (Yc alg 2)
  have h4 := Finset.card_union_le (Yc alg 0) (Yc alg 1)
  simp only [Finset.card_univ, Fintype.card_fin] at h1
  omega

/-- `dim V₀ ≤ Σ_c dim D_c`. -/
theorem finrank_V0_le :
    finrank (ZMod 2) (V0sp alg) ≤
      finrank (ZMod 2) (Dsp alg 0) + finrank (ZMod 2) (Dsp alg 1) +
        finrank (ZMod 2) (Dsp alg 2) := by
  have hle : V0sp alg ≤ Dsp alg 0 ⊔ Dsp alg 1 ⊔ Dsp alg 2 := by
    rw [V0sp, Submodule.span_le]
    rintro _ ⟨⟨t, c⟩, rfl⟩
    have hmem : pv alg t c ∈ Dsp alg c := Submodule.subset_span ⟨t, rfl⟩
    fin_cases c
    · exact Submodule.mem_sup_left (Submodule.mem_sup_left hmem)
    · exact Submodule.mem_sup_left (Submodule.mem_sup_right hmem)
    · exact Submodule.mem_sup_right hmem
  have h1 := Submodule.finrank_mono hle
  have h2 := Submodule.finrank_add_le_finrank_add_finrank (Dsp alg 0 ⊔ Dsp alg 1) (Dsp alg 2)
  have h3 := Submodule.finrank_add_le_finrank_add_finrank (Dsp alg 0) (Dsp alg 1)
  omega

/-! ## (W3) `codim V₀ ≤ |Ω′|` -/

/-- The rank-two terms with three nonzero right values. -/
def Omega' : Finset (Fin r) :=
  univ.filter fun t => (∀ c, leftVal alg t c ≠ 0) ∧ ∀ c, rightVal alg t c ≠ 0

/-- The matrix with rows `pv t c`; its kernel is `V₀^⊥`. -/
noncomputable def Gm : Matrix (Fin r × Fin 3) (Fin 3 × Fin m) (ZMod 2) :=
  Matrix.of fun q p => pv alg q.1 q.2 p

/-- `dim V₀^⊥ + dim V₀ = 3m`. -/
theorem finrank_perp_add :
    finrank (ZMod 2) (LinearMap.ker (Gm alg).mulVecLin) + finrank (ZMod 2) (V0sp alg) = 3 * m := by
  have h := LinearMap.finrank_range_add_finrank_ker (Gm alg).mulVecLin
  have hr : finrank (ZMod 2) (LinearMap.range (Gm alg).mulVecLin) = finrank (ZMod 2) (V0sp alg) := by
    have := Matrix.rank_eq_finrank_span_row (Gm alg)
    rw [Matrix.rank] at this
    rw [this]
    rfl
  rw [finrank_E] at h
  omega

/-- `ν(N)_t = ⟨ℓ₁(t) ρ₂(t)ᵀ, N⟩`. -/
noncomputable def nuMap : E m →ₗ[ZMod 2] (Fin r → ZMod 2) :=
  (Matrix.of fun (t : Fin r) (p : Fin 3 × Fin m) =>
    leftVal alg t 0 p.1 * rightVal alg t 1 p.2).mulVecLin

theorem nuMap_apply (N : E m) (t : Fin r) :
    nuMap alg N t = ∑ p, leftVal alg t 0 p.1 * rightVal alg t 1 p.2 * N p := by
  simp [nuMap, Matrix.mulVecLin_apply, Matrix.mulVec, dotProduct]

/-- `Σ_t ν(N)_t C_t = N`, so `ν` is injective. -/
theorem nuMap_injective : Function.Injective (nuMap alg (m := m)) := by
  rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
  intro N hN
  funext p
  have h : ∀ i' j', ∑ t, nuMap alg N t * alg.coeff t i' j' = N (i', j') := by
    intro i' j'
    simp only [nuMap_apply, Finset.sum_mul]
    rw [Finset.sum_comm]
    rw [Finset.sum_eq_single (i', j')]
    · have := brent_entry alg 0 1 i' j' i' j'
      simp only [ne_eq, Fin.reduceEq, not_false_eq_true, and_self, ite_true, true_and] at this
      dsimp only
      calc ∑ t, leftVal alg t 0 i' * rightVal alg t 1 j' * N (i', j') * alg.coeff t i' j'
          = N (i', j') * ∑ t, leftVal alg t 0 i' * rightVal alg t 1 j' * alg.coeff t i' j' := by
            rw [Finset.mul_sum]
            exact Finset.sum_congr rfl fun t _ => by ring
        _ = N (i', j') := by rw [this, mul_one]
    · intro q _ hq
      have := brent_entry alg 0 1 q.1 q.2 i' j'
      have hne : ¬(i' = q.1 ∧ j' = q.2) := fun h => hq (Prod.ext h.1.symm h.2.symm)
      simp only [hne, and_false, ite_false] at this
      calc ∑ t, leftVal alg t 0 q.1 * rightVal alg t 1 q.2 * N q * alg.coeff t i' j'
          = N q * ∑ t, leftVal alg t 0 q.1 * rightVal alg t 1 q.2 * alg.coeff t i' j' := by
            rw [Finset.mul_sum]
            exact Finset.sum_congr rfl fun t _ => by ring
        _ = 0 := by rw [this, mul_zero]
    · simp
  rw [← h p.1 p.2, hN]
  simp

/-- The bilinear form `(u, w) ↦ uᵀ N w`. -/
def Qf (N : E m) (u : Fin 3 → ZMod 2) (w : Fin m → ZMod 2) : ZMod 2 :=
  ∑ p, u p.1 * w p.2 * N p

theorem Qf_add_left (N : E m) (u u' w) : Qf N (u + u') w = Qf N u w + Qf N u' w := by
  simp only [Qf, Pi.add_apply, add_mul, Finset.sum_add_distrib]

theorem Qf_add_right (N : E m) (u w w') : Qf N u (w + w') = Qf N u w + Qf N u w' := by
  simp only [Qf, Pi.add_apply, mul_add, add_mul, Finset.sum_add_distrib]

theorem Qf_zero_left (N : E m) (w) : Qf N 0 w = 0 := by simp [Qf]

theorem Qf_zero_right (N : E m) (u) : Qf N u 0 = 0 := by simp [Qf]

theorem eq_of_add_eq_zero {u v : Fin 3 → ZMod 2} (h : u + v = 0) : v = u := by
  funext i
  have := congrFun h i
  simp only [Pi.add_apply, Pi.zero_apply] at this
  linear_combination this - u i * two_eq

theorem eq_of_add_eq_zero' {u v : Fin m → ZMod 2} (h : u + v = 0) : v = u := by
  funext i
  have := congrFun h i
  simp only [Pi.add_apply, Pi.zero_apply] at this
  linear_combination this - u i * two_eq

/-- **(W3)**: `ν(N)` vanishes outside `Ω′` for `N ⊥ V₀`. -/
theorem nuMap_eq_zero_off (N : E m) (hN : N ∈ LinearMap.ker (Gm alg).mulVecLin) (t : Fin r)
    (ht : t ∉ Omega' alg) : nuMap alg N t = 0 := by
  have hperp : ∀ c, Qf N (leftVal alg t c) (rightVal alg t c) = 0 := by
    intro c
    have := congrFun (LinearMap.mem_ker.mp hN) (t, c)
    simpa [Matrix.mulVecLin_apply, Matrix.mulVec, dotProduct, Gm, pv, Qf] using this
  have hnu : nuMap alg N t = Qf N (leftVal alg t 0) (rightVal alg t 1) := by
    rw [nuMap_apply]
    rfl
  rw [hnu]
  have h2 := hperp 2
  rw [leftVal_two, rightVal_two, Qf_add_left, Qf_add_right, Qf_add_right, hperp 0, hperp 1] at h2
  -- `h2 : q₀₁ + 0 + (0 + q₁₀) = 0`, so `q₁₀ = q₀₁`
  have hsym : Qf N (leftVal alg t 1) (rightVal alg t 0) =
      Qf N (leftVal alg t 0) (rightVal alg t 1) := by
    linear_combination h2 - Qf N (leftVal alg t 0) (rightVal alg t 1) * two_eq
  simp only [Omega', Finset.mem_filter, Finset.mem_univ, true_and, not_and_or, not_forall,
    not_not] at ht
  rcases ht with ⟨c, hc⟩ | ⟨c, hc⟩
  · fin_cases c
    · simp only [Fin.zero_eta] at hc
      rw [hc, Qf_zero_left]
    · simp only [Fin.mk_one] at hc
      rw [← hsym, hc, Qf_zero_left]
    · have hc' : leftVal alg t 0 + leftVal alg t 1 = 0 := by rw [← leftVal_two]; exact hc
      have := eq_of_add_eq_zero hc'
      rw [← this, hperp 1]
  · fin_cases c
    · simp only [Fin.zero_eta] at hc
      rw [← hsym, hc, Qf_zero_right]
    · simp only [Fin.mk_one] at hc
      rw [hc, Qf_zero_right]
    · have hc' : rightVal alg t 1 + rightVal alg t 0 = 0 := by rw [← rightVal_two]; exact hc
      have := eq_of_add_eq_zero' hc'
      rw [← this, hperp 0]

/-- **(W3)**: `codim V₀ ≤ |Ω′|`. -/
theorem finrank_perp_le :
    finrank (ZMod 2) (LinearMap.ker (Gm alg).mulVecLin) ≤ (Omega' alg).card := by
  let R : (Fin r → ZMod 2) →ₗ[ZMod 2] (Omega' alg → ZMod 2) :=
    LinearMap.funLeft (ZMod 2) (ZMod 2) Subtype.val
  let φ := (R.comp (nuMap alg)).domRestrict (LinearMap.ker (Gm alg).mulVecLin)
  have hinj : Function.Injective φ := by
    rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
    intro N hN
    have h0 : nuMap alg N.1 = 0 := by
      funext t
      by_cases ht : t ∈ Omega' alg
      · have := congrFun hN ⟨t, ht⟩
        simpa [φ, R, LinearMap.funLeft_apply] using this
      · exact nuMap_eq_zero_off alg N.1 N.2 t ht
    exact Subtype.ext (nuMap_injective alg (by simp [h0]))
  have := LinearMap.finrank_le_finrank_of_injective hinj
  simpa [Module.finrank_fintype_fun_eq_card] using this

/-! ## Satz 1 in inequality form and (T3) -/

/-- **Satz 1, inequality form**: `12m ≤ 2r + |Ω| + |Ω′|` for independent products. -/
theorem count_le (hI : IndepProducts alg) :
    12 * m ≤ 2 * r + Fintype.card (OmegaT alg) + (Omega' alg).card := by
  have hY := card_le_card_Omega_add alg
  have h0 := card_Y_add_finrank_D_le alg hI 0
  have h1 := card_Y_add_finrank_D_le alg hI 1
  have h2 := card_Y_add_finrank_D_le alg hI 2
  have hV := finrank_V_add_le alg
  have hV0 := finrank_V0_le alg
  have hp := finrank_perp_add alg
  have hν := finrank_perp_le alg
  omega

theorem omega'_subset :
    Omega' alg ⊆ univ.filter fun t : Fin r => ∀ c, leftVal alg t c ≠ 0 := by
  intro t ht
  simp only [Omega', Finset.mem_filter] at ht
  simp [ht.2.1]

/-- Satz 1, lower bound: `6m ≤ r + |Ω|` for independent products. -/
theorem six_mul_le (hI : IndepProducts alg) : 6 * m ≤ r + Fintype.card (OmegaT alg) := by
  have h := count_le alg hI
  have hs := Finset.card_le_card (omega'_subset alg)
  have hΩ := card_OmegaT alg
  omega

/-- **(T3)**: if `|Ω| + r ≤ 6m` (tight case), every rank-two term has three nonzero right
values. -/
theorem rightVal_ne_zero_of_card_le (hI : IndepProducts alg)
    (h : Fintype.card (OmegaT alg) + r ≤ 6 * m) (t : OmegaT alg) (c : Fin 3) :
    rval alg t c ≠ 0 := by
  have hc := count_le alg hI
  have hΩ := card_OmegaT alg
  have heq := Finset.eq_of_subset_of_card_le (omega'_subset alg) (by omega)
  have ht : t.1 ∈ Omega' alg := by
    rw [heq]
    simpa using t.2
  simp only [Omega', Finset.mem_filter] at ht
  exact ht.2.2 c

end Binary

end YangBounds.A10
