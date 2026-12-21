module

public import YangBounds.K7Lines

@[expose] public section

/-! # Lemma S (Einsetzen) and Folgerung S1 over `F₂`

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source: `erkundung/a10-a12/fable-beweisarchitektur.md`, §3 (Lemma S, Folgerung S1), §2
(Satz 1′ (T1)), §9.1 (K5).

* `rank_add_finrank_relSp_le` (every field): an algorithm of length `r` whose products satisfy a
  space of relations of dimension `ρ` gives `R(⟨n,l,m⟩) + ρ ≤ r` (drop dependent products one
  by one).
* `restrictAlg`: for `L : F^{m'×m}` with a right inverse `S` (`L S = 1`) an algorithm for
  `⟨n,l,m⟩` gives one for `⟨n,l,m'⟩` of the same length: `β'_t(B') = β_t(B' L)`,
  `C'_t = C_t S`. The inputs `B = B' L` are the matrices whose rows lie in
  `(ker L)^⊥`; this is Fable's restriction to `U′^⊥` with `U′ = ker L`.
* **`lemmaS`** (over `ZMod 2`, every `m`, `r`): with `U′ = ker L`,
  `dim (V ∩ (F₂³ ⊗ U′)³) + 3 dim U′ + R(⟨3,2,m'⟩) ≤ r`. The relations of the restricted
  algorithm contain the `3 dim U′` elements `τ_N`, `N ∈ F₂³ ⊗ U′`, and every path vector in
  `(F₂³ ⊗ U′)³` comes from a relation (`sub_Wt_mem`, with the explicit correction
  `N = (Σ_t x_t A_t[i,0] B_t[0,j])_{ij}`).
* `exists_LS`: every subspace `U′` is `ker L` for such a pair with `m' = m − dim U′`.
* **(T1)** `mem_Vsp_of_tight`: in the tight case `V = D₁ × D₂ × D₃`.
* **S1** `s1_of_tight`: in the tight case `Σ_c dim (D_c ∩ F₂³ ⊗ U′) + 3 dim U′ +
  R(⟨3,2,m − dim U′⟩) ≤ r`; at `m = 10`, `r = 49` and `U′ ≠ 0` this is
  `Σ_c dim (D_c ∩ F₂³ ⊗ U′) + 1 ≤ 2 dim U′` (`ten_s1`), with `R(⟨3,2,k⟩) ≥ 5k` for `k ≤ 9`
  from `binary_length_ge_five_mul`. At `m = 11` the same holds for `dim U′ ≥ 2`, and for
  `dim U′ = 1` under `50 ≤ R(⟨3,2,10⟩)` (`eleven_s1`). -/

namespace YangBounds.A10

open Finset Module

/-! ## Dropping dependent products -/

section Drop

variable {K : Type*} [Field K] {n l m : ℕ}

/-- The relations among the products of an algorithm. -/
def relSp {r : ℕ} (alg : BilinearAlgorithm K n l m r) : Submodule K (Fin r → K) where
  carrier := {x | ∀ A B, ∑ t, x t * (alg.alpha t A * alg.beta t B) = 0}
  add_mem' := by
    intro x y hx hy A B
    simp only [Set.mem_setOf_eq] at hx hy
    simp only [Pi.add_apply, add_mul, Finset.sum_add_distrib, hx A B, hy A B, add_zero]
  zero_mem' := by
    intro A B
    simp
  smul_mem' := by
    intro c x hx A B
    simp only [Set.mem_setOf_eq] at hx
    simp only [Pi.smul_apply, smul_eq_mul, mul_assoc, ← Finset.mul_sum, hx A B, mul_zero]

/-- The algorithm with term `t₀` dropped along a relation `x` with `x t₀ ≠ 0` (as in
`exists_shorter`, with the data kept). -/
def dropAlg {r : ℕ} (alg : BilinearAlgorithm K n l m (r + 1)) (x : Fin (r + 1) → K)
    (t₀ : Fin (r + 1)) (hx : x t₀ ≠ 0)
    (hdep : ∀ A B, ∑ t, x t * (alg.alpha t A * alg.beta t B) = 0) :
    BilinearAlgorithm K n l m r where
  alpha i := alg.alpha (t₀.succAbove i)
  beta i := alg.beta (t₀.succAbove i)
  coeff i := alg.coeff (t₀.succAbove i) - (x (t₀.succAbove i) / x t₀) • alg.coeff t₀
  correct := by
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
        (alg.alpha (t₀.succAbove i) A * alg.beta (t₀.succAbove i) B) •
          alg.coeff (t₀.succAbove i) +
        (-(x t₀)⁻¹ * (x (t₀.succAbove i) *
          (alg.alpha (t₀.succAbove i) A * alg.beta (t₀.succAbove i) B))) • alg.coeff t₀ := by
      intro i
      rw [smul_sub, smul_smul, sub_eq_add_neg, ← neg_smul]
      congr 2
      ring
    simp only [key, Finset.sum_add_distrib, ← Finset.sum_smul, ← Finset.mul_sum]
    abel

/-- **Dropping relations**: `R(⟨n,l,m⟩) + dim (relations) ≤ r`. -/
theorem rank_add_finrank_relSp_le :
    ∀ {r : ℕ} (alg : BilinearAlgorithm K n l m r),
      tensorRank K n l m + finrank K (relSp alg) ≤ r := by
  intro r
  induction r with
  | zero =>
    intro alg
    have h1 : finrank K (relSp alg) ≤ finrank K (Fin 0 → K) := Submodule.finrank_le _
    simp only [Module.finrank_fintype_fun_eq_card, Fintype.card_fin] at h1
    have := tensorRank_le alg
    omega
  | succ r ih =>
    intro alg
    by_cases h0 : relSp alg = ⊥
    · rw [h0, finrank_bot]
      have := tensorRank_le alg
      omega
    obtain ⟨x, hx, hx0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot h0
    obtain ⟨t₀, ht₀⟩ : ∃ t, x t ≠ 0 := by
      by_contra hc
      push Not at hc
      exact hx0 (funext hc)
    let alg' := dropAlg alg x t₀ ht₀ hx
    -- `g y = (y - (y t₀ / x t₀) x) ∘ succAbove`
    let g : (Fin (r + 1) → K) →ₗ[K] (Fin r → K) :=
      (LinearMap.funLeft K K t₀.succAbove).comp
        (LinearMap.id - LinearMap.smulRight (LinearMap.proj t₀) ((x t₀)⁻¹ • x))
    have hg : ∀ y i, g y i = y (t₀.succAbove i) - y t₀ * ((x t₀)⁻¹ * x (t₀.succAbove i)) := by
      intro y i
      simp [g, LinearMap.funLeft_apply, mul_comm, mul_assoc]
    have hmap : (relSp alg).map g ≤ relSp alg' := by
      rintro _ ⟨y, hy, rfl⟩ A B
      have hy' := hy A B
      have hx' := hx A B
      rw [Fin.sum_univ_succAbove _ t₀] at hy' hx'
      show ∑ i, g y i * (alg.alpha (t₀.succAbove i) A * alg.beta (t₀.succAbove i) B) = 0
      simp only [hg, sub_mul, Finset.sum_sub_distrib]
      have e : ∑ i, y t₀ * ((x t₀)⁻¹ * x (t₀.succAbove i)) *
          (alg.alpha (t₀.succAbove i) A * alg.beta (t₀.succAbove i) B) =
          y t₀ * (x t₀)⁻¹ * ∑ i, x (t₀.succAbove i) *
            (alg.alpha (t₀.succAbove i) A * alg.beta (t₀.succAbove i) B) := by
        rw [Finset.mul_sum]
        exact Finset.sum_congr rfl fun i _ => by ring
      rw [e]
      have ex : ∑ i, x (t₀.succAbove i) *
          (alg.alpha (t₀.succAbove i) A * alg.beta (t₀.succAbove i) B) =
          -(x t₀ * (alg.alpha t₀ A * alg.beta t₀ B)) := by
        linear_combination hx'
      have ey : ∑ i, y (t₀.succAbove i) *
          (alg.alpha (t₀.succAbove i) A * alg.beta (t₀.succAbove i) B) =
          -(y t₀ * (alg.alpha t₀ A * alg.beta t₀ B)) := by
        linear_combination hy'
      rw [ex, ey]
      field_simp
      ring
    have hker : relSp alg ⊓ LinearMap.ker g ≤ K ∙ x := by
      rintro y ⟨-, hy⟩
      have hy : g y = 0 := hy
      rw [Submodule.mem_span_singleton]
      refine ⟨y t₀ * (x t₀)⁻¹, ?_⟩
      funext t
      rcases Fin.eq_self_or_eq_succAbove t₀ t with rfl | ⟨i, rfl⟩
      · simp [smul_eq_mul, mul_assoc, inv_mul_cancel₀ ht₀]
      · have := congrFun hy i
        rw [hg] at this
        simp only [Pi.zero_apply] at this
        simp only [Pi.smul_apply, smul_eq_mul]
        linear_combination -this
    have hsplit := YangN3Teil3.finrank_map_add_finrank_inf_ker g (relSp alg)
    have h1 := Submodule.finrank_mono hmap
    have h2 := Submodule.finrank_mono hker
    rw [finrank_span_singleton hx0] at h2
    have := ih alg'
    omega

end Drop

/-! ## The restricted algorithm -/

section Restrict

variable {K : Type*} [Field K] {n l m m' r : ℕ}

/-- `B' ↦ B' L`. -/
def mulRightLin (L : Matrix (Fin m') (Fin m) K) :
    Matrix (Fin l) (Fin m') K →ₗ[K] Matrix (Fin l) (Fin m) K where
  toFun B := B * L
  map_add' B B' := Matrix.add_mul B B' L
  map_smul' c B := Matrix.smul_mul c B L

/-- **Restriction**: `β'_t(B') = β_t(B' L)`, `C'_t = C_t S`, for `L S = 1`. -/
def restrictAlg (alg : BilinearAlgorithm K n l m r) (L : Matrix (Fin m') (Fin m) K)
    (S : Matrix (Fin m) (Fin m') K) (hLS : L * S = 1) : BilinearAlgorithm K n l m' r where
  alpha := alg.alpha
  beta t := (alg.beta t).comp (mulRightLin L)
  coeff t := alg.coeff t * S
  correct A B := by
    have h : A * (B * L) * S = (∑ k : Fin r, (alg.alpha k A * alg.beta k (B * L)) • alg.coeff k) * S :=
      congrArg (· * S) (alg.correct A (B * L))
    rw [Matrix.mul_assoc, Matrix.mul_assoc, hLS, Matrix.mul_one] at h
    rw [h, Matrix.sum_mul]
    refine Finset.sum_congr rfl fun t _ => ?_
    rw [Matrix.smul_mul]
    rfl

end Restrict

/-! ## Lemma S over `F₂` -/

section LemmaS

variable {m m' r : ℕ} (alg : BilinearAlgorithm (ZMod 2) 3 2 m r)

/-- `F₂³ ⊗ U′`: the matrices whose rows lie in `U′`. -/
def Wrow (U : Submodule (ZMod 2) (Fin m → ZMod 2)) : Submodule (ZMod 2) (E m) where
  carrier := {N | ∀ i, (fun j => N (i, j)) ∈ U}
  add_mem' := by
    intro N N' hN hN' i
    exact U.add_mem (hN i) (hN' i)
  zero_mem' := by
    intro i
    exact U.zero_mem
  smul_mem' := by
    intro c N hN i
    exact U.smul_mem c (hN i)

/-- `(F₂³ ⊗ U′)³`. -/
def W3 (U : Submodule (ZMod 2) (Fin m → ZMod 2)) : Submodule (ZMod 2) (Fin 3 → E m) where
  carrier := {v | ∀ c, v c ∈ Wrow U}
  add_mem' := by
    intro v v' hv hv' c
    exact (Wrow U).add_mem (hv c) (hv' c)
  zero_mem' := by
    intro c
    exact (Wrow U).zero_mem
  smul_mem' := by
    intro a v hv c
    exact (Wrow U).smul_mem a (hv c)

/-- Brent's equation on unit matrices. -/
theorem brent_unit (i : Fin 3) (a b : Fin 2) (k : Fin m) (p : Fin 3 × Fin m) :
    ∑ t, amat alg t i a * bmat alg t b k * alg.coeff t p.1 p.2 =
      if a = b ∧ p.1 = i ∧ p.2 = k then 1 else 0 := by
  have h := congrArg (fun X : Matrix (Fin 3) (Fin m) (ZMod 2) => X p.1 p.2)
    (alg.correct (unitMatrix i a) (unitMatrix b k))
  simp only [Matrix.sum_apply, Matrix.smul_apply, smul_eq_mul] at h
  simp only [amat, bmat]
  rw [← h]
  simp only [Matrix.mul_apply, unitMatrix, Matrix.of_apply]
  by_cases h1 : p.1 = i <;> by_cases h2 : p.2 = k <;> by_cases h3 : a = b <;>
    simp [h1, h2, h3, Finset.sum_ite_eq', eq_comm]

/-- The right forms of the restricted algorithm. -/
theorem bmat_restrict (L : Matrix (Fin m') (Fin m) (ZMod 2)) (S : Matrix (Fin m) (Fin m') (ZMod 2))
    (hLS : L * S = 1) (t : Fin r) (b : Fin 2) (j : Fin m') :
    bmat (restrictAlg alg L S hLS) t b j = ∑ k, L j k * bmat alg t b k := by
  simp only [bmat, restrictAlg, LinearMap.coe_comp, Function.comp_apply, mulRightLin,
    LinearMap.coe_mk, AddHom.coe_mk]
  rw [form_expand' (alg.beta t)]
  simp only [Matrix.mul_apply, unitMatrix, Matrix.of_apply, ite_mul, one_mul, zero_mul]
  rw [Fin.sum_univ_two]
  fin_cases b <;> simp [Finset.sum_ite_eq', Finset.sum_ite, Finset.filter_eq', Finset.sum_add_distrib]

theorem amat_restrict (L : Matrix (Fin m') (Fin m) (ZMod 2)) (S : Matrix (Fin m) (Fin m') (ZMod 2))
    (hLS : L * S = 1) (t : Fin r) (i : Fin 3) (a : Fin 2) :
    amat (restrictAlg alg L S hLS) t i a = amat alg t i a := rfl

/-- A coordinate criterion for a relation of the restricted algorithm: the vectors
`k ↦ Σ_t x_t A_t[i,a] B_t[b,k]` lie in `ker L`. -/
theorem mem_relSp_restrict (L : Matrix (Fin m') (Fin m) (ZMod 2))
    (S : Matrix (Fin m) (Fin m') (ZMod 2)) (hLS : L * S = 1) (x : Fin r → ZMod 2)
    (hx : ∀ i a b, (fun k => ∑ t, x t * (amat alg t i a * bmat alg t b k)) ∈
      LinearMap.ker L.mulVecLin) :
    x ∈ relSp (restrictAlg alg L S hLS) := by
  intro A B
  refine dep_all (alg := restrictAlg alg L S hLS) (fun i a b j => ?_) A B
  have h := congrFun (LinearMap.mem_ker.mp (hx i a b)) j
  simp only [Matrix.mulVecLin_apply, Matrix.mulVec, dotProduct, Pi.zero_apply] at h
  rw [← h]
  simp only [amat_restrict, bmat_restrict, Finset.mul_sum]
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun t _ => by ring

/-- `τ_N` is a relation of the restricted algorithm for `N ∈ F₂³ ⊗ ker L`. -/
theorem Wt_mem_relSp (L : Matrix (Fin m') (Fin m) (ZMod 2))
    (S : Matrix (Fin m) (Fin m') (ZMod 2)) (hLS : L * S = 1) (N : E m)
    (hN : N ∈ Wrow (LinearMap.ker L.mulVecLin)) :
    Wt alg N ∈ relSp (restrictAlg alg L S hLS) := by
  refine mem_relSp_restrict alg L S hLS _ fun i a b => ?_
  have e : (fun k => ∑ t, Wt alg N t * (amat alg t i a * bmat alg t b k)) =
      fun k => if a = b then N (i, k) else 0 := by
    funext k
    simp only [Wt_apply, Finset.sum_mul]
    rw [Finset.sum_comm]
    have e2 : ∀ p : Fin 3 × Fin m, ∑ t, alg.coeff t p.1 p.2 * N p *
        (amat alg t i a * bmat alg t b k) = (if a = b ∧ p.1 = i ∧ p.2 = k then 1 else 0) * N p := by
      intro p
      rw [← brent_unit alg i a b k p, Finset.sum_mul]
      exact Finset.sum_congr rfl fun t _ => by ring
    simp only [e2]
    rw [Finset.sum_eq_single (i, k)]
    · by_cases h : a = b <;> simp [h]
    · intro p _ hp
      have : ¬(p.1 = i ∧ p.2 = k) := fun h => hp (Prod.ext h.1 h.2)
      simp [this]
    · simp
  rw [e]
  by_cases h : a = b
  · simp only [h, if_true]
    exact hN i
  · simp only [h, if_false]
    exact Submodule.zero_mem _

/-- The correction `N(x) = (Σ_t x_t A_t[i,0] B_t[0,j])_{ij}`. -/
def corr (x : Fin r → ZMod 2) : E m := fun p => ∑ t, x t * (amat alg t p.1 0 * bmat alg t 0 p.2)

/-- **Path vectors in `(F₂³ ⊗ ker L)³` come from relations of the restricted algorithm.** -/
theorem sub_Wt_mem (L : Matrix (Fin m') (Fin m) (ZMod 2)) (S : Matrix (Fin m) (Fin m') (ZMod 2))
    (hLS : L * S = 1) (x : Fin r → ZMod 2) (hz : Zlin alg x ∈ W3 (LinearMap.ker L.mulVecLin)) :
    x - Wt alg (corr alg x) ∈ relSp (restrictAlg alg L S hLS) := by
  set U := LinearMap.ker L.mulVecLin with hU
  set f : Fin 3 → Fin 2 → Fin 2 → Fin m → ZMod 2 :=
    fun i a b k => ∑ t, x t * (amat alg t i a * bmat alg t b k) with hf
  -- the three colours of `Zlin x`
  have hz0 : ∀ i, f i 0 1 ∈ U := by
    intro i
    have := hz 0 i
    convert this using 1
    funext k
    simp only [Zlin_apply, leftVal, rightVal, f]
  have hz1 : ∀ i, f i 1 0 ∈ U := by
    intro i
    have := hz 1 i
    convert this using 1
    funext k
    simp only [Zlin_apply, leftVal, rightVal, f]
  have hz2 : ∀ i, f i 0 0 + f i 0 1 + f i 1 0 + f i 1 1 ∈ U := by
    intro i
    have := hz 2 i
    convert this using 1
    funext k
    simp only [Zlin_apply, leftVal, rightVal, f, Pi.add_apply, mul_add, add_mul,
      Finset.sum_add_distrib]
    ring
  have h11 : ∀ i, f i 1 1 - f i 0 0 ∈ U := by
    intro i
    have := U.sub_mem (U.sub_mem (hz2 i) (hz0 i)) (hz1 i)
    have e : f i 1 1 - f i 0 0 = f i 0 0 + f i 0 1 + f i 1 0 + f i 1 1 - f i 0 1 - f i 1 0 -
        (f i 0 0 + f i 0 0) := by abel
    rw [e]
    refine U.sub_mem this ?_
    have : f i 0 0 + f i 0 0 = 0 := by
      funext k
      simp only [Pi.add_apply, Pi.zero_apply]
      exact zmod_add_self _
    rw [this]
    exact U.zero_mem
  refine mem_relSp_restrict alg L S hLS _ fun i a b => ?_
  have e : (fun k => ∑ t, (x - Wt alg (corr alg x)) t * (amat alg t i a * bmat alg t b k)) =
      f i a b - fun k => if a = b then f i 0 0 k else 0 := by
    funext k
    simp only [Pi.sub_apply, sub_mul, Finset.sum_sub_distrib, f]
    congr 1
    simp only [Wt_apply, Finset.sum_mul]
    rw [Finset.sum_comm]
    have e2 : ∀ p : Fin 3 × Fin m, ∑ t, alg.coeff t p.1 p.2 * corr alg x p *
        (amat alg t i a * bmat alg t b k) =
        (if a = b ∧ p.1 = i ∧ p.2 = k then 1 else 0) * corr alg x p := by
      intro p
      rw [← brent_unit alg i a b k p, Finset.sum_mul]
      exact Finset.sum_congr rfl fun t _ => by ring
    simp only [e2]
    rw [Finset.sum_eq_single (i, k)]
    · by_cases h : a = b <;> simp [h, corr]
    · intro p _ hp
      have : ¬(p.1 = i ∧ p.2 = k) := fun h => hp (Prod.ext h.1 h.2)
      simp [this]
    · simp
  rw [e]
  have hab : ∀ a b : Fin 2, (a = 0 ∧ b = 0) ∨ (a = 0 ∧ b = 1) ∨ (a = 1 ∧ b = 0) ∨
      (a = 1 ∧ b = 1) := by decide
  have h01 : (0 : Fin 2) ≠ 1 := by decide
  have h10 : (1 : Fin 2) ≠ 0 := by decide
  rcases hab a b with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
  · have : (f i 0 0 - fun k => if (0 : Fin 2) = 0 then f i 0 0 k else 0) = 0 := by
      funext k; simp
    rw [this]
    exact U.zero_mem
  · have : (f i 0 1 - fun k => if (0 : Fin 2) = 1 then f i 0 0 k else 0) = f i 0 1 := by
      funext k; simp [h01]
    rw [this]
    exact hz0 i
  · have : (f i 1 0 - fun k => if (1 : Fin 2) = 0 then f i 0 0 k else 0) = f i 1 0 := by
      funext k; simp [h10]
    rw [this]
    exact hz1 i
  · have : (f i 1 1 - fun k => if (1 : Fin 2) = 1 then f i 0 0 k else 0) =
        f i 1 1 - f i 0 0 := by
      funext k; simp
    rw [this]
    exact h11 i

/-- `F₂³ ⊗ U → E`, `(u_i)_i ↦ (u_i(j))_{ij}`. -/
def rowEmb (U : Submodule (ZMod 2) (Fin m → ZMod 2)) : (Fin 3 → U) →ₗ[ZMod 2] E m where
  toFun u p := (u p.1 : Fin m → ZMod 2) p.2
  map_add' u u' := by funext p; simp
  map_smul' c u := by funext p; simp

theorem rowEmb_injective (U : Submodule (ZMod 2) (Fin m → ZMod 2)) :
    Function.Injective (rowEmb U) := by
  intro u u' h
  funext i
  apply Subtype.ext
  funext j
  exact congrFun h (i, j)

theorem rowEmb_mem (U : Submodule (ZMod 2) (Fin m → ZMod 2)) (u : Fin 3 → U) :
    rowEmb U u ∈ Wrow U := by
  intro i
  exact (u i).2

/-- **Lemma S**: `dim (V ∩ (F₂³ ⊗ U′)³) + 3 dim U′ + R(⟨3,2,m'⟩) ≤ r` for `U′ = ker L`,
`L S = 1`. -/
theorem lemmaS (L : Matrix (Fin m') (Fin m) (ZMod 2)) (S : Matrix (Fin m) (Fin m') (ZMod 2))
    (hLS : L * S = 1) :
    finrank (ZMod 2) (Vsp alg ⊓ W3 (LinearMap.ker L.mulVecLin) : Submodule _ _) +
      3 * finrank (ZMod 2) (LinearMap.ker L.mulVecLin) + tensorRank (ZMod 2) 3 2 m' ≤ r := by
  have hdrop := rank_add_finrank_relSp_le (restrictAlg alg L S hLS)
  set U := LinearMap.ker L.mulVecLin with hU
  set Q := relSp (restrictAlg alg L S hLS) with hQ
  have hsplit := YangN3Teil3.finrank_map_add_finrank_inf_ker (Zlin alg) Q
  -- the image contains `V ∩ W³`
  have himg : (Vsp alg ⊓ W3 U : Submodule _ _) ≤ Q.map (Zlin alg) := by
    rintro v ⟨⟨x, rfl⟩, hv⟩
    refine ⟨x - Wt alg (corr alg x), sub_Wt_mem alg L S hLS x hv, ?_⟩
    rw [map_sub, Zlin_Wt, sub_zero]
  -- the kernel contains `τ(F₂³ ⊗ U)`
  have hker : LinearMap.range ((Wt alg).comp (rowEmb U)) ≤ Q ⊓ LinearMap.ker (Zlin alg) := by
    rintro _ ⟨u, rfl⟩
    refine ⟨Wt_mem_relSp alg L S hLS _ (rowEmb_mem U u), ?_⟩
    exact Zlin_Wt alg _
  have hinj : Function.Injective ((Wt alg).comp (rowEmb U)) :=
    (Wt_injective alg).comp (rowEmb_injective U)
  have h1 := Submodule.finrank_mono himg
  have h2 := Submodule.finrank_mono hker
  rw [LinearMap.finrank_range_of_inj hinj, Module.finrank_pi_fintype] at h2
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, smul_eq_mul] at h2
  omega

/-- Every subspace is `ker L` for some `L` with a right inverse, `m' = m − dim U′`. -/
theorem exists_LS (U : Submodule (ZMod 2) (Fin m → ZMod 2)) :
    ∃ (L : Matrix (Fin (m - finrank (ZMod 2) U)) (Fin m) (ZMod 2))
      (S : Matrix (Fin m) (Fin (m - finrank (ZMod 2) U)) (ZMod 2)),
      L * S = 1 ∧ LinearMap.ker L.mulVecLin = U := by
  have hq := Submodule.finrank_quotient_add_finrank U
  simp only [Module.finrank_fintype_fun_eq_card, Fintype.card_fin] at hq
  let e : ((Fin m → ZMod 2) ⧸ U) ≃ₗ[ZMod 2] (Fin (m - finrank (ZMod 2) U) → ZMod 2) :=
    LinearEquiv.ofFinrankEq _ _ (by
      simp only [Module.finrank_fintype_fun_eq_card, Fintype.card_fin]
      omega)
  let Lm : (Fin m → ZMod 2) →ₗ[ZMod 2] (Fin (m - finrank (ZMod 2) U) → ZMod 2) :=
    e.toLinearMap ∘ₗ U.mkQ
  have hsurj : LinearMap.range Lm = ⊤ := by
    rw [LinearMap.range_comp, Submodule.range_mkQ, Submodule.map_top, LinearEquiv.range]
  obtain ⟨g, hg⟩ := Lm.exists_rightInverse_of_surjective hsurj
  refine ⟨LinearMap.toMatrix' Lm, LinearMap.toMatrix' g, ?_, ?_⟩
  · rw [← LinearMap.toMatrix'_comp, hg, LinearMap.toMatrix'_id]
  · ext v
    rw [LinearMap.mem_ker, Matrix.mulVecLin_apply, ← Matrix.toLin'_apply,
      Matrix.toLin'_toMatrix', ← LinearMap.mem_ker]
    simp only [Lm, LinearEquiv.ker_comp, Submodule.ker_mkQ]

/-- **(T1)**: in the tight case `V = D₁ × D₂ × D₃`. -/
theorem mem_Vsp_of_tight (hI : IndepProducts alg)
    (h : Fintype.card (OmegaT alg) + r ≤ 6 * m) (w : Fin 3 → E m)
    (hw : ∀ c, w c ∈ Dsp alg c) : w ∈ Vsp alg := by
  let φ : (∀ c : Fin 3, Dsp alg c) →ₗ[ZMod 2] (Fin 3 → E m) :=
    { toFun := fun v c => (v c : E m)
      map_add' := fun v v' => by funext c; simp
      map_smul' := fun a v => by funext c; simp }
  have hinj : Function.Injective φ := by
    intro v v' hvv
    funext c
    exact Subtype.ext (congrFun hvv c)
  have hle : Vsp alg ≤ LinearMap.range φ := by
    intro v hv
    refine ⟨fun c => ⟨v c, ?_⟩, rfl⟩
    rw [← map_proj_Vsp alg c]
    exact ⟨v, hv, rfl⟩
  have hY := card_le_card_Omega_add alg
  have h0 := card_Y_add_finrank_D_le alg hI 0
  have h1 := card_Y_add_finrank_D_le alg hI 1
  have h2 := card_Y_add_finrank_D_le alg hI 2
  have hV := finrank_V_add_le alg
  have hfr : finrank (ZMod 2) (LinearMap.range φ) ≤ finrank (ZMod 2) (Vsp alg) := by
    rw [LinearMap.finrank_range_of_inj hinj, Module.finrank_pi_fintype, Fin.sum_univ_three]
    omega
  have heq := Submodule.eq_of_le_of_finrank_le hle hfr
  rw [heq]
  exact ⟨fun c => ⟨w c, hw c⟩, rfl⟩

/-- **S1 in the tight case.** -/
theorem s1_of_tight (hI : IndepProducts alg) (h : Fintype.card (OmegaT alg) + r ≤ 6 * m)
    (L : Matrix (Fin m') (Fin m) (ZMod 2)) (S : Matrix (Fin m) (Fin m') (ZMod 2))
    (hLS : L * S = 1) :
    ∑ c, finrank (ZMod 2) (Dsp alg c ⊓ Wrow (LinearMap.ker L.mulVecLin) : Submodule _ _) +
      3 * finrank (ZMod 2) (LinearMap.ker L.mulVecLin) + tensorRank (ZMod 2) 3 2 m' ≤ r := by
  have hS := lemmaS alg L S hLS
  set U := LinearMap.ker L.mulVecLin
  let ψ : (∀ c : Fin 3, (Dsp alg c ⊓ Wrow U : Submodule _ _)) →ₗ[ZMod 2] (Fin 3 → E m) :=
    { toFun := fun v c => (v c : E m)
      map_add' := fun v v' => by funext c; simp
      map_smul' := fun a v => by funext c; simp }
  have hinj : Function.Injective ψ := by
    intro v v' hvv
    funext c
    exact Subtype.ext (congrFun hvv c)
  have hle : LinearMap.range ψ ≤ (Vsp alg ⊓ W3 U : Submodule _ _) := by
    rintro _ ⟨v, rfl⟩
    exact ⟨mem_Vsp_of_tight alg hI h _ fun c => (v c).2.1, fun c => (v c).2.2⟩
  have h1 := Submodule.finrank_mono hle
  rw [LinearMap.finrank_range_of_inj hinj, Module.finrank_pi_fintype] at h1
  omega

/-- S1 for a subspace, with `m' = m − dim U′`. -/
theorem s1_of_tight' (hI : IndepProducts alg) (h : Fintype.card (OmegaT alg) + r ≤ 6 * m)
    (U : Submodule (ZMod 2) (Fin m → ZMod 2)) :
    ∑ c, finrank (ZMod 2) (Dsp alg c ⊓ Wrow U : Submodule _ _) + 3 * finrank (ZMod 2) U +
      tensorRank (ZMod 2) 3 2 (m - finrank (ZMod 2) U) ≤ r := by
  obtain ⟨L, S, hLS, hU⟩ := exists_LS U
  have := s1_of_tight alg hI h L S hLS
  rw [hU] at this
  exact this

end LemmaS

/-- `R(⟨3,2,k⟩) ≥ 5k` over `ZMod 2` for `k ≤ 9` (from `paket-f2-rest`). -/
theorem five_mul_le_rank {k : ℕ} (hk : k ≤ 9) : 5 * k ≤ tensorRank (ZMod 2) 3 2 k := by
  obtain ⟨alg⟩ := tensorRank_attained (K := ZMod 2) (n := 3) (l := 2) (m := k)
  exact Slope.Binary.binary_length_ge_five_mul (by decide) hk alg
    (Slope.Binary.binaryCoeffs_zmod_two alg)

/-- **Folgerung S1 at `m = 10`**: for every algorithm of length 49 over `ZMod 2` and every
subspace `U′ ≠ 0`, `Σ_c dim (D_c ∩ F₂³ ⊗ U′) + 1 ≤ 2 dim U′`. -/
theorem ten_s1 (alg : BilinearAlgorithm (ZMod 2) 3 2 10 49)
    (U : Submodule (ZMod 2) (Fin 10 → ZMod 2)) (hU : U ≠ ⊥) :
    ∑ c, finrank (ZMod 2) (Dsp alg c ⊓ Wrow U : Submodule _ _) + 1 ≤
      2 * finrank (ZMod 2) U := by
  have hI := indepProducts_of_le alg ten_rank_ge_49
  have h11 := (ten_omega_rval alg).1
  have hs := s1_of_tight' alg hI (by omega) U
  have hpos : finrank (ZMod 2) U ≠ 0 := fun h0 => hU (Submodule.finrank_eq_zero.mp h0)
  have hle : finrank (ZMod 2) U ≤ 10 := by
    have := Submodule.finrank_le U
    simpa [Module.finrank_fintype_fun_eq_card] using this
  have h5 := five_mul_le_rank (k := 10 - finrank (ZMod 2) U) (by omega)
  omega

/-- **Folgerung S1 at `m = 11`** for the algorithms of length 54 with twelve rank-two terms;
for `dim U′ = 1` it needs `50 ≤ R(⟨3,2,10⟩)` (the induction over `m` in Fable §3). -/
theorem eleven_s1 (h50 : 50 ≤ tensorRank (ZMod 2) 3 2 10)
    (alg : BilinearAlgorithm (ZMod 2) 3 2 11 54) (h12 : Fintype.card (OmegaT alg) = 12)
    (U : Submodule (ZMod 2) (Fin 11 → ZMod 2)) (hU : U ≠ ⊥) :
    ∑ c, finrank (ZMod 2) (Dsp alg c ⊓ Wrow U : Submodule _ _) + 1 ≤
      2 * finrank (ZMod 2) U := by
  have hI := indepProducts_of_le alg Slope.Binary.binary_eleven_rank_ge_54
  have hs := s1_of_tight' alg hI (by omega) U
  have hpos : finrank (ZMod 2) U ≠ 0 := fun h0 => hU (Submodule.finrank_eq_zero.mp h0)
  have hle : finrank (ZMod 2) U ≤ 11 := by
    have := Submodule.finrank_le U
    simpa [Module.finrank_fintype_fun_eq_card] using this
  by_cases h1 : finrank (ZMod 2) U = 1
  · rw [h1] at hs ⊢
    simp only [show 11 - 1 = 10 from rfl] at hs
    omega
  · have h5 := five_mul_le_rank (k := 11 - finrank (ZMod 2) U) (by omega)
    omega

end YangBounds.A10
