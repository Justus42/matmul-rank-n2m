module

public import YangBounds.E11Anschluss

@[expose] public section

/-! # E₁₁: the case `u = 2` closed

Außerhalb der Stufen, ungeprüft, kein Status.

Order: `erkundung/char2-allgemein/auftrag-opus-lean-e11-schluss.md`.
Report: `erkundung/char2-allgemein/opus-lean-e11-schluss.md`.
-/

noncomputable section

namespace YangBounds.E11Schluss

open Module S4BedingterAusschluss K327 E11EndtestZwei
open scoped Matrix

/-! ## Part A: Dot §2.1 over the base field

The original algorithm in its frame coordinates satisfies the Brent equations
`Σ_t ν_t c_t(a,b) e_t(b',j) (S C_t) = δ_{bb'} E_{aj}` (`frame_brent`). Contracting the left
factor with an outer form `n` and the right factor with a functional `λ` gives Dot's projection
(1); contracting the output with `ε ⊗ ω` gives the targets (2). -/

section Brent

variable {k : Type*} [Field k] {m r : ℕ} {alg : BilinearAlgorithm k 3 2 m r}
  {c : Fin r → Fin 3 → Fin 2 → k} {S : Matrix (Fin 3) (Fin 3) k}
  {T : Matrix (Fin 2) (Fin 2) k} {ν : Fin r → k} {e : Fin r → Fin 2 → Fin m → k}

theorem sum_unit32 (f : Fin 3 → Fin 2 → k) (a : Fin 3) (b : Fin 2) :
    ∑ a', ∑ b', f a' b' * (unitMatrix a b : Matrix (Fin 3) (Fin 2) k) a' b' = f a b := by
  fin_cases a <;> fin_cases b <;> simp [unitMatrix, Fin.sum_univ_two]

theorem sum_unit2m (f : Fin 2 → Fin m → k) (b : Fin 2) (j : Fin m) :
    ∑ b', ∑ j', f b' j' * (unitMatrix b j : Matrix (Fin 2) (Fin m) k) b' j' = f b j := by
  simp only [unitMatrix, Matrix.of_apply, mul_ite, mul_one, mul_zero]
  rw [Finset.sum_eq_single b]
  · rw [Finset.sum_eq_single j]
    · simp
    · intro j' _ hj; simp [hj]
    · simp
  · intro b' _ hb; simp [hb]
  · simp

/-- **Brent in frame coordinates.** -/
theorem frame_brent
    (hα : ∀ (t : Fin r) (X : Matrix (Fin 3) (Fin 2) k),
      alg.alpha t X = ν t * ∑ a, ∑ b, c t a b * (S * X * T) a b)
    (hβ : ∀ (t : Fin r) (Y : Matrix (Fin 2) (Fin m) k),
      alg.beta t Y = ∑ b, ∑ j, e t b j * (T⁻¹ * Y) b j)
    (hS : S.det ≠ 0) (hT : T.det ≠ 0) (a : Fin 3) (b b' : Fin 2) (j : Fin m) :
    ∑ t, (ν t * c t a b * e t b' j) • (S * alg.coeff t) =
      if b = b' then unitMatrix a j else 0 := by
  have hSu : IsUnit S.det := isUnit_iff_ne_zero.mpr hS
  have hTu : IsUnit T.det := isUnit_iff_ne_zero.mpr hT
  set U : Matrix (Fin 3) (Fin 2) k := unitMatrix a b with hU
  set V : Matrix (Fin 2) (Fin m) k := unitMatrix b' j with hV
  set X : Matrix (Fin 3) (Fin 2) k := S⁻¹ * U * T⁻¹ with hX
  set Y : Matrix (Fin 2) (Fin m) k := T * V with hY
  have hSXT : S * X * T = U := by
    rw [hX, ← Matrix.mul_assoc, ← Matrix.mul_assoc, Matrix.mul_nonsing_inv _ hSu,
      Matrix.one_mul, Matrix.mul_assoc, Matrix.nonsing_inv_mul _ hTu, Matrix.mul_one]
  have hTY : T⁻¹ * Y = V := by
    rw [hY, ← Matrix.mul_assoc, Matrix.nonsing_inv_mul _ hTu, Matrix.one_mul]
  have hαX : ∀ t, alg.alpha t X = ν t * c t a b := by
    intro t; rw [hα, hSXT, hU, sum_unit32 (c t)]
  have hβY : ∀ t, alg.beta t Y = e t b' j := by
    intro t; rw [hβ, hTY, hV, sum_unit2m (e t)]
  have hc := alg.correct X Y
  have hXY : S * (X * Y) = if b = b' then unitMatrix a j else 0 := by
    have : X * Y = S⁻¹ * (U * V) := by
      rw [hX, hY]
      simp only [Matrix.mul_assoc]
      rw [← Matrix.mul_assoc T⁻¹ T, Matrix.nonsing_inv_mul _ hTu, Matrix.one_mul]
    rw [this, ← Matrix.mul_assoc, Matrix.mul_nonsing_inv _ hSu, Matrix.one_mul, hU, hV,
      unitMatrix_mul_unitMatrix]
  rw [← hXY, hc, Matrix.mul_sum]
  refine Finset.sum_congr rfl fun t _ => ?_
  rw [Matrix.mul_smul, hαX, hβY]

/-- The output weight of a term for the output functional `M ↦ εᵀ (S M) ω`. -/
def wt (alg : BilinearAlgorithm k 3 2 m r) (S : Matrix (Fin 3) (Fin 3) k) (ν : Fin r → k)
    (ε : Fin 3 → k) (ω : Fin m → k) (t : Fin r) : k :=
  ν t * ∑ a', ∑ j', ε a' * (S * alg.coeff t) a' j' * ω j'

/-- The left value `Σ_a n_a c_t(a,b)` of an outer form `n`. -/
def Lv (c : Fin r → Fin 3 → Fin 2 → k) (n : Fin 3 → k) (t : Fin r) (b : Fin 2) : k :=
  ∑ a, n a * c t a b

/-- The right value `Σ_j λ_j e_t(b,j)` of a right functional `λ`. -/
def Rv (e : Fin r → Fin 2 → Fin m → k) (l : Fin m → k) (t : Fin r) (b : Fin 2) : k :=
  ∑ j, l j * e t b j

/-- The scalar Brent equations, contracted with an output functional. -/
theorem brent_scalar
    (hα : ∀ (t : Fin r) (X : Matrix (Fin 3) (Fin 2) k),
      alg.alpha t X = ν t * ∑ a, ∑ b, c t a b * (S * X * T) a b)
    (hβ : ∀ (t : Fin r) (Y : Matrix (Fin 2) (Fin m) k),
      alg.beta t Y = ∑ b, ∑ j, e t b j * (T⁻¹ * Y) b j)
    (hS : S.det ≠ 0) (hT : T.det ≠ 0) (ε : Fin 3 → k) (ω : Fin m → k)
    (a : Fin 3) (b b' : Fin 2) (j : Fin m) :
    ∑ t, wt alg S ν ε ω t * c t a b * e t b' j = if b = b' then ε a * ω j else 0 := by
  have h := frame_brent hα hβ hS hT a b b' j
  have h' := congrArg (fun A : Matrix (Fin 3) (Fin m) k =>
    ∑ a', ∑ j', ε a' * A a' j' * ω j') h
  simp only [Matrix.sum_apply, Matrix.smul_apply, smul_eq_mul] at h'
  have lhs : ∑ t, wt alg S ν ε ω t * c t a b * e t b' j =
      ∑ a', ∑ j', ε a' * (∑ t, ν t * c t a b * e t b' j * (S * alg.coeff t) a' j') * ω j' := by
    simp only [wt, Finset.mul_sum, Finset.sum_mul]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun a' _ => ?_
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun j' _ => ?_
    refine Finset.sum_congr rfl fun t _ => ?_
    ring
  rw [lhs, h']
  split_ifs with hb
  · simp only [unitMatrix, Matrix.of_apply, mul_ite, mul_one, mul_zero, ite_mul, zero_mul]
    rw [Finset.sum_eq_single a]
    · rw [Finset.sum_eq_single j]
      · simp
      · intro j' _ hj; simp [hj]
      · simp
    · intro a' _ ha; simp [ha]
    · simp
  · simp

/-- **Projection of the Brent equations** (Dot (1), (2)): contracting the left factors with `n`,
the right factors with `λ` and the outputs with `ε ⊗ ω`. -/
theorem brent_proj
    (hα : ∀ (t : Fin r) (X : Matrix (Fin 3) (Fin 2) k),
      alg.alpha t X = ν t * ∑ a, ∑ b, c t a b * (S * X * T) a b)
    (hβ : ∀ (t : Fin r) (Y : Matrix (Fin 2) (Fin m) k),
      alg.beta t Y = ∑ b, ∑ j, e t b j * (T⁻¹ * Y) b j)
    (hS : S.det ≠ 0) (hT : T.det ≠ 0) (ε : Fin 3 → k) (ω : Fin m → k)
    (n : Fin 3 → k) (l : Fin m → k) (b b' : Fin 2) :
    ∑ t, wt alg S ν ε ω t * (Lv c n t b * Rv e l t b') =
      if b = b' then (∑ a, n a * ε a) * (∑ j, l j * ω j) else 0 := by
  have e0 : ∀ t, wt alg S ν ε ω t * (Lv c n t b * Rv e l t b') =
      ∑ a, ∑ j, n a * l j * (wt alg S ν ε ω t * c t a b * e t b' j) := by
    intro t
    rw [Lv, Rv, Finset.sum_mul_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    ring
  have e1 : ∑ t, wt alg S ν ε ω t * (Lv c n t b * Rv e l t b') =
      ∑ a, ∑ j, n a * l j * ∑ t, wt alg S ν ε ω t * c t a b * e t b' j := by
    rw [Finset.sum_congr rfl fun t _ => e0 t, Finset.sum_comm]
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [Finset.mul_sum]
  rw [e1]
  simp only [brent_scalar hα hβ hS hT ε ω]
  split_ifs
  · rw [Finset.sum_mul_sum]
    refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun j _ => ?_
    ring
  · simp

end Brent


/-! ### Labels and rows -/

section Rows

variable {k : Type*} [Field k]

/-- The bit `i` of `l` as an element of `k`. -/
def bv (l i : ℕ) : k := if bit l i = 1 then 1 else 0

theorem vecK_apply (n : ℕ) (i : Fin 12) : (vecK n : Fin 12 → k) i = bv n i := rfl

theorem bv_mul_bits {a b : ℕ} (ha : a < 2) (hb : b < 2) :
    (if a * b = 1 then (1 : k) else 0) = (if a = 1 then 1 else 0) * (if b = 1 then 1 else 0) := by
  interval_cases a <;> interval_cases b <;> simp

theorem bv_row {x y J B C : ℕ} (hx : x < 4) (hy : y < 4) (hJ : J < 4) (hB : B < 4)
    (hC : C < 4) (i j : ℕ) (hi : i ∈ [0, 1]) (hj : j ∈ [0, 1]) :
    (bv (row x y J B C) (2 * i + j) : k) = bv (x ^^^ y) i * bv J j ∧
    (bv (row x y J B C) (4 + 2 * i + j) : k) = bv x i * bv B j ∧
    (bv (row x y J B C) (8 + 2 * i + j) : k) = bv y i * bv C j := by
  obtain ⟨h1, h2, h3⟩ := row_bit x (mem_labs0 x hx) y (mem_labs0 y hy) J (mem_labs0 J hJ) B
    (mem_labs0 B hB) C (mem_labs0 C hC) i hi j hj
  simp only [bv, h1, h2, h3]
  exact ⟨bv_mul_bits (bit_lt_two _ _) (bit_lt_two _ _),
    bv_mul_bits (bit_lt_two _ _) (bit_lt_two _ _), bv_mul_bits (bit_lt_two _ _) (bit_lt_two _ _)⟩

/-- `vecK` of a row, entrywise. -/
theorem vecK_row {x y J B C : ℕ} (hx : x < 4) (hy : y < 4) (hJ : J < 4) (hB : B < 4)
    (hC : C < 4) :
    (vecK (row x y J B C) : Fin 12 → k) =
      ![bv (x ^^^ y) 0 * bv J 0, bv (x ^^^ y) 0 * bv J 1, bv (x ^^^ y) 1 * bv J 0,
        bv (x ^^^ y) 1 * bv J 1, bv x 0 * bv B 0, bv x 0 * bv B 1, bv x 1 * bv B 0,
        bv x 1 * bv B 1, bv y 0 * bv C 0, bv y 0 * bv C 1, bv y 1 * bv C 0, bv y 1 * bv C 1] := by
  have r00 := bv_row (k := k) hx hy hJ hB hC 0 0 (by simp) (by simp)
  have r01 := bv_row (k := k) hx hy hJ hB hC 0 1 (by simp) (by simp)
  have r10 := bv_row (k := k) hx hy hJ hB hC 1 0 (by simp) (by simp)
  have r11 := bv_row (k := k) hx hy hJ hB hC 1 1 (by simp) (by simp)
  norm_num at r00 r01 r10 r11
  funext n
  rw [vecK_apply]
  fin_cases n
  · exact r00.1
  · exact r01.1
  · exact r10.1
  · exact r11.1
  · exact r00.2.1
  · exact r01.2.1
  · exact r10.2.1
  · exact r11.2.1
  · exact r00.2.2
  · exact r01.2.2
  · exact r10.2.2
  · exact r11.2.2

theorem bv_lab {u₀ u₁ : k} (h0 : u₀ * u₀ = u₀) (h1 : u₁ * u₁ = u₁) :
    bv (E11Anschluss.lab u₀ u₁) 0 = u₀ ∧ bv (E11Anschluss.lab u₀ u₁) 1 = u₁ := by
  rcases E11Anschluss.bin_cases h0 with rfl | rfl <;>
    rcases E11Anschluss.bin_cases h1 with rfl | rfl <;>
    simp [bv, E11Anschluss.lab, bit]

theorem bv_xor (h2 : (2 : k) = 0) (x y i : ℕ) : (bv (x ^^^ y) i : k) = bv x i + bv y i := by
  simp only [bv, bit_xor]
  have hx := bit_lt_two x i
  have hy := bit_lt_two y i
  interval_cases (bit x i) <;> interval_cases (bit y i) <;> simp
  linear_combination -h2

end Rows


/-! ### The three targets lie in the span of the projected rows -/

section Targets

variable {k : Type*} [Field k] {m r : ℕ} {alg : BilinearAlgorithm k 3 2 m r}
  {c : Fin r → Fin 3 → Fin 2 → k} {S : Matrix (Fin 3) (Fin 3) k}
  {T : Matrix (Fin 2) (Fin 2) k} {ν : Fin r → k} {e : Fin r → Fin 2 → Fin m → k}

/-- Three independent functionals have a dual vector. -/
theorem exists_dual {v : Fin 3 → Fin m → k} (hv : LinearIndependent k v) (i : Fin 3) :
    ∃ ω : Fin m → k, ∀ l, ∑ j, v l j * ω j = if l = i then 1 else 0 := by
  classical
  set A : Matrix (Fin 3) (Fin m) k := Matrix.of v with hA
  have hrk : A.rank = 3 := by
    rw [Matrix.rank_eq_finrank_span_row]
    change finrank k (Submodule.span k (Set.range v)) = 3
    rw [finrank_span_eq_card hv, Fintype.card_fin]
  have htop : LinearMap.range A.mulVecLin = ⊤ := by
    apply Submodule.eq_top_of_finrank_eq
    rw [← Matrix.rank, hrk, Module.finrank_fin_fun]
  have hmem : (Pi.single i 1 : Fin 3 → k) ∈ LinearMap.range A.mulVecLin := by
    rw [htop]; exact Submodule.mem_top
  obtain ⟨ω, hω⟩ := LinearMap.mem_range.1 hmem
  refine ⟨ω, fun l => ?_⟩
  have := congrFun hω l
  simp only [Matrix.mulVecLin_apply, Matrix.mulVec, dotProduct, hA, Matrix.of_apply] at this
  rw [this]
  by_cases h : l = i
  · subst h; simp
  · simp [h]

theorem exists_dual_form {n : Fin 3 → k} (hn : n ≠ 0) : ∃ ε : Fin 3 → k, ∑ a, n a * ε a = 1 := by
  classical
  obtain ⟨a, ha⟩ := Function.ne_iff.1 hn
  refine ⟨Pi.single a (n a)⁻¹, ?_⟩
  rw [Finset.sum_eq_single a]
  · simp [mul_inv_cancel₀ ha]
  · intro b _ hb; simp [hb]
  · simp

theorem Lv_add (n₁ n₂ : Fin 3 → k) (t : Fin r) (b : Fin 2) :
    Lv c (n₁ + n₂) t b = Lv c n₁ t b + Lv c n₂ t b := by
  simp only [Lv, Pi.add_apply, add_mul, Finset.sum_add_distrib]

theorem Lv_bin (h2 : (2 : k) = 0) (hc : ∀ t a b, c t a b * c t a b = c t a b) {n : Fin 3 → k}
    (hn : ∀ a, n a * n a = n a) (t : Fin r) (b : Fin 2) : Lv c n t b * Lv c n t b = Lv c n t b :=
  E11Anschluss.sum_bin h2 _ fun a => by
    calc n a * c t a b * (n a * c t a b) = (n a * n a) * (c t a b * c t a b) := by ring
      _ = _ := by rw [hn, hc]

theorem Rv_bin (h2 : (2 : k) = 0) (he : ∀ t b j, e t b j * e t b j = e t b j) {l : Fin m → k}
    (hl : ∀ j, l j * l j = l j) (t : Fin r) (b : Fin 2) : Rv e l t b * Rv e l t b = Rv e l t b :=
  E11Anschluss.sum_bin h2 _ fun j => by
    calc l j * e t b j * (l j * e t b j) = (l j * l j) * (e t b j * e t b j) := by ring
      _ = _ := by rw [hl, he]

open E11Anschluss (lab lab_lt) in
/-- **Dot §2.1 at the algorithm.** For binary outer forms `n₁, n₂` with `n₁, n₂, n₁ + n₂ ≠ 0`
and independent binary right functionals `λ_J, λ_B, λ_C`, the three targets lie in the span of
the projected rows of all terms, with the labels `x = n₁`, `y = n₂` (left) and `J, B, C`
(right, swapped order). -/
theorem dot_targets (h2 : (2 : k) = 0)
    (hα : ∀ (t : Fin r) (X : Matrix (Fin 3) (Fin 2) k),
      alg.alpha t X = ν t * ∑ a, ∑ b, c t a b * (S * X * T) a b)
    (hβ : ∀ (t : Fin r) (Y : Matrix (Fin 2) (Fin m) k),
      alg.beta t Y = ∑ b, ∑ j, e t b j * (T⁻¹ * Y) b j)
    (hS : S.det ≠ 0) (hT : T.det ≠ 0) (hc : ∀ t a b, c t a b * c t a b = c t a b)
    (he : ∀ t b j, e t b j * e t b j = e t b j)
    {n₁ n₂ : Fin 3 → k} (hn₁ : ∀ a, n₁ a * n₁ a = n₁ a) (hn₂ : ∀ a, n₂ a * n₂ a = n₂ a)
    (h1 : n₁ ≠ 0) (h2' : n₂ ≠ 0) (h12 : n₁ + n₂ ≠ 0)
    {lJ lB lC : Fin m → k} (hJ : ∀ j, lJ j * lJ j = lJ j) (hB : ∀ j, lB j * lB j = lB j)
    (hC : ∀ j, lC j * lC j = lC j) (hli : LinearIndependent k ![lJ, lB, lC]) :
    ∀ d ∈ [0x006, 0x060, 0x600], (vecK d : Fin 12 → k) ∈ Submodule.span k (Set.range fun t =>
      (vecK (row (lab (Lv c n₁ t 0) (Lv c n₁ t 1)) (lab (Lv c n₂ t 0) (Lv c n₂ t 1))
        (lab (Rv e lJ t 1) (Rv e lJ t 0)) (lab (Rv e lB t 1) (Rv e lB t 0))
        (lab (Rv e lC t 1) (Rv e lC t 0))) : Fin 12 → k)) := by
  -- the projected row of a term
  have hrow : ∀ t, (vecK (row (lab (Lv c n₁ t 0) (Lv c n₁ t 1)) (lab (Lv c n₂ t 0) (Lv c n₂ t 1))
        (lab (Rv e lJ t 1) (Rv e lJ t 0)) (lab (Rv e lB t 1) (Rv e lB t 0))
        (lab (Rv e lC t 1) (Rv e lC t 0))) : Fin 12 → k) =
      ![Lv c (n₁ + n₂) t 0 * Rv e lJ t 1, Lv c (n₁ + n₂) t 0 * Rv e lJ t 0,
        Lv c (n₁ + n₂) t 1 * Rv e lJ t 1, Lv c (n₁ + n₂) t 1 * Rv e lJ t 0,
        Lv c n₁ t 0 * Rv e lB t 1, Lv c n₁ t 0 * Rv e lB t 0,
        Lv c n₁ t 1 * Rv e lB t 1, Lv c n₁ t 1 * Rv e lB t 0,
        Lv c n₂ t 0 * Rv e lC t 1, Lv c n₂ t 0 * Rv e lC t 0,
        Lv c n₂ t 1 * Rv e lC t 1, Lv c n₂ t 1 * Rv e lC t 0] := by
    intro t
    rw [vecK_row (lab_lt _ _) (lab_lt _ _) (lab_lt _ _) (lab_lt _ _) (lab_lt _ _)]
    obtain ⟨x0, x1⟩ := bv_lab (Lv_bin h2 hc hn₁ t 0) (Lv_bin h2 hc hn₁ t 1)
    obtain ⟨y0, y1⟩ := bv_lab (Lv_bin h2 hc hn₂ t 0) (Lv_bin h2 hc hn₂ t 1)
    obtain ⟨J0, J1⟩ := bv_lab (Rv_bin h2 he hJ t 1) (Rv_bin h2 he hJ t 0)
    obtain ⟨B0, B1⟩ := bv_lab (Rv_bin h2 he hB t 1) (Rv_bin h2 he hB t 0)
    obtain ⟨C0, C1⟩ := bv_lab (Rv_bin h2 he hC t 1) (Rv_bin h2 he hC t 0)
    simp only [bv_xor h2, x0, x1, y0, y1, J0, J1, B0, B1, C0, C1, Lv_add]
  -- the weighted sum of all rows
  have hsum : ∀ ε ω, ∑ t, wt alg S ν ε ω t • (vecK (row (lab (Lv c n₁ t 0) (Lv c n₁ t 1))
        (lab (Lv c n₂ t 0) (Lv c n₂ t 1))
        (lab (Rv e lJ t 1) (Rv e lJ t 0)) (lab (Rv e lB t 1) (Rv e lB t 0))
        (lab (Rv e lC t 1) (Rv e lC t 0))) : Fin 12 → k) =
      ![0, (∑ a, (n₁ + n₂) a * ε a) * (∑ j, lJ j * ω j),
        (∑ a, (n₁ + n₂) a * ε a) * (∑ j, lJ j * ω j), 0,
        0, (∑ a, n₁ a * ε a) * (∑ j, lB j * ω j), (∑ a, n₁ a * ε a) * (∑ j, lB j * ω j), 0,
        0, (∑ a, n₂ a * ε a) * (∑ j, lC j * ω j), (∑ a, n₂ a * ε a) * (∑ j, lC j * ω j), 0] := by
    intro ε ω
    simp only [hrow]
    funext i
    fin_cases i <;>
      simp [Finset.sum_apply, brent_proj hα hβ hS hT]
  have mem : ∀ ε ω, ∑ t, wt alg S ν ε ω t • (vecK (row (lab (Lv c n₁ t 0) (Lv c n₁ t 1))
        (lab (Lv c n₂ t 0) (Lv c n₂ t 1))
        (lab (Rv e lJ t 1) (Rv e lJ t 0)) (lab (Rv e lB t 1) (Rv e lB t 0))
        (lab (Rv e lC t 1) (Rv e lC t 0))) : Fin 12 → k) ∈ Submodule.span k (Set.range fun t =>
      (vecK (row (lab (Lv c n₁ t 0) (Lv c n₁ t 1)) (lab (Lv c n₂ t 0) (Lv c n₂ t 1))
        (lab (Rv e lJ t 1) (Rv e lJ t 0)) (lab (Rv e lB t 1) (Rv e lB t 0))
        (lab (Rv e lC t 1) (Rv e lC t 0))) : Fin 12 → k)) := fun ε ω =>
    Submodule.sum_mem _ fun t _ => Submodule.smul_mem _ _ (Submodule.subset_span ⟨t, rfl⟩)
  have hv : ∀ l, ![lJ, lB, lC] l = ![lJ, lB, lC] l := fun _ => rfl
  intro d hd
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hd
  rcases hd with rfl | rfl | rfl
  · obtain ⟨ε, hε⟩ := exists_dual_form h12
    obtain ⟨ω, hω⟩ := exists_dual hli 0
    have w0 := hω 0; have w1 := hω 1; have w2 := hω 2
    simp at w0 w1 w2
    have := mem ε ω
    rw [hsum, hε, w0, w1, w2] at this
    convert this using 1
    funext i; fin_cases i <;> simp [vecK, bit]
  · obtain ⟨ε, hε⟩ := exists_dual_form h1
    obtain ⟨ω, hω⟩ := exists_dual hli 1
    have w0 := hω 0; have w1 := hω 1; have w2 := hω 2
    simp at w0 w1 w2
    have := mem ε ω
    rw [hsum, hε, w0, w1, w2] at this
    convert this using 1
    funext i; fin_cases i <;> simp [vecK, bit]
  · obtain ⟨ε, hε⟩ := exists_dual_form h2'
    obtain ⟨ω, hω⟩ := exists_dual hli 2
    have w0 := hω 0; have w1 := hω 1; have w2 := hω 2
    simp at w0 w1 w2
    have := mem ε ω
    rw [hsum, hε, w0, w1, w2] at this
    convert this using 1
    funext i; fin_cases i <;> simp [vecK, bit]

end Targets


/-! ## Part B: one coordinate of `B` is fixed and binary (Astra §5.1, "Er ist konstant")

The map `B = a·h − X(p)⁻¹ ζ_p j` of `second_par` is written in frame coordinates
`B̃ = ã·h − u_p j` (`B = Sᵀ B̃`). Its components lie in `J`, and the conditions "vanishes on
`Y_q` off the line" and "`B̃(t) ∥ u_q` on `Y_q` on the line" become, by `pi_zero_of_zero` and
`pair_zero`, a linear system with binary coefficients in the coefficient vectors. A nonzero
solution over `F₂` gives an element of `D` with the same vanishing; by the uniqueness part of
`second_par` it is a nonzero multiple of `B`. -/

section System

variable {K : Type*} [Field K]

/-- The matrix of `v ↦ u × v`. -/
def crsM (u : Fin 3 → K) : Matrix (Fin 3) (Fin 3) K :=
  Matrix.of ![![0, -u 2, u 1], ![u 2, 0, -u 0], ![-u 1, u 0, 0]]

theorem crs3_eq_sum (u v : Fin 3 → K) (i : Fin 3) :
    E11Elf.crs3 u v i = ∑ a, crsM u i a * v a := by
  fin_cases i <;> simp [E11Elf.crs3, crsM, Fin.sum_univ_three] <;> ring

theorem crsM_map {L : Type*} [Field L] (φ : K →+* L) (u : Fin 3 → K) (i a : Fin 3) :
    φ (crsM u i a) = crsM (fun b => φ (u b)) i a := by
  fin_cases i <;> fin_cases a <;> simp [crsM]

/-- The fixing system: unknowns `x (a, j)` (the coefficients of `B̃_a = Σ_j x_{aj} q_j`),
equations for each point class `q`, place `t`, component `i` and row `s`: off the line
(`off q`) the vanishing of `Σ_j x_{ij} E_t(s,j)`, on the line `u_q × (Σ_j x_{·j} E_t(s,j)) = 0`. -/
def fixMat (Ys : Fin 7 → Finset (Fin 54)) (off : Fin 7 → Bool) (u : Fin 7 → Fin 3 → K)
    (E : Fin 54 → Fin 2 → Fin 11 → K) :
    Matrix (Fin 7 × Fin 54 × Fin 3 × Fin 2) (Fin 3 × Fin 11) K :=
  Matrix.of fun qtis aj =>
    if qtis.2.1 ∈ Ys qtis.1 then
      (if off qtis.1 then (if aj.1 = qtis.2.2.1 then E qtis.2.1 qtis.2.2.2 aj.2 else 0)
        else crsM (u qtis.1) qtis.2.2.1 aj.1 * E qtis.2.1 qtis.2.2.2 aj.2)
    else 0

theorem fixMat_map {L : Type*} [Field L] (φ : K →+* L) (Ys : Fin 7 → Finset (Fin 54))
    (off : Fin 7 → Bool) (u : Fin 7 → Fin 3 → K) (E : Fin 54 → Fin 2 → Fin 11 → K) :
    (fixMat Ys off u E).map φ =
      fixMat Ys off (fun q b => φ (u q b)) (fun t s j => φ (E t s j)) := by
  ext ⟨q, t, i, s⟩ ⟨a, j⟩
  simp only [fixMat, Matrix.map_apply, Matrix.of_apply]
  split_ifs <;> simp [crsM_map]

theorem fixMat_mulVec (Ys : Fin 7 → Finset (Fin 54)) (off : Fin 7 → Bool)
    (u : Fin 7 → Fin 3 → K) (E : Fin 54 → Fin 2 → Fin 11 → K) (x : Fin 3 × Fin 11 → K)
    (q : Fin 7) (t : Fin 54) (i : Fin 3) (s : Fin 2) (ht : t ∈ Ys q) :
    (fixMat Ys off u E *ᵥ x) (q, t, i, s) =
      if off q then ∑ j, x (i, j) * E t s j
      else E11Elf.crs3 (u q) (fun a => ∑ j, x (a, j) * E t s j) i := by
  simp only [Matrix.mulVec, dotProduct, fixMat, Matrix.of_apply, ht, ite_true,
    Fintype.sum_prod_type]
  split_ifs
  · rw [Finset.sum_eq_single i]
    · refine Finset.sum_congr rfl fun j _ => ?_
      simp [mul_comm]
    · intro a _ ha; simp [ha]
    · simp
  · rw [crs3_eq_sum, Finset.sum_congr rfl fun a _ => ?_]
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    ring

end System

section Fix

universe u

open MovingFrame (Hsp piU mem_Hsp mem_piU)

variable {k : Type u} [Field k] {alg : BilinearAlgorithm k 3 2 11 54}
  {M : BilinearAlgorithm (RatFunc k) 3 2 11 54}
  {c : Fin 54 → Fin 3 → Fin 2 → k} {S : Matrix (Fin 3) (Fin 3) k}
  {T : Matrix (Fin 2) (Fin 2) k} {ν : Fin 54 → k} {e : Fin 54 → Fin 2 → Fin 11 → k}

local notation "F" => RatFunc k
local notation "V" => (Fin 54 → RatFunc k)
local notation "ι" => algebraMap k (RatFunc k)
local notation "ã" => E11Rahmen.aT c S T
local notation "Hᴱ" => Hsp (aVec M) (Jspace M)
local notation "HP₁ᴱ" => MovingFrame.mulP1 (aVec M) (Hsp (aVec M) (Jspace M))
local notation "pt" => E11Quadrik.bpt (RatFunc k)

/-- `ζ_p = Sᵀ u_p`. -/
theorem zeta_eq (p : Fin 7) (i : Fin 3) :
    E11Festigkeit.zeta S p i = ∑ a, ι (S a i) * pt p a := by
  simp only [E11Festigkeit.zeta, E11Quadrik.sTuL, map_sum, map_mul, E11Quadrik.bpt_eq]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [mul_comm]
  congr 1
  simp

/-- A combination of the `q_j` at a place, through the two binary rows. -/
theorem sum_q_rows (h2 : (2 : k) = 0) (hT : T.det ≠ 0)
    (hβ : ∀ (t : Fin 54) (Y : Matrix (Fin 2) (Fin 11) k),
      alg.beta t Y = ∑ b, ∑ j, e t b j * (T⁻¹ * Y) b j)
    (he : ∀ t b j, e t b j * e t b j = e t b j) (hm : Slope.Moves alg M) (v : Fin 11 → F)
    (t : Fin 54) :
    ∑ j, v j * qVec M j t = (ι T.det)⁻¹ *
      ((∑ j, v j * ι (e t 1 j)) * (ι (T 0 0) + RatFunc.X * ι (T 1 0)) +
        (∑ j, v j * ι (e t 0 j)) * (ι (T 0 1) + RatFunc.X * ι (T 1 1))) := by
  simp only [E11Anschluss.q_path' h2 hT hβ he hm, Finset.sum_mul, Finset.mul_sum,
    ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun j _ => ?_
  ring

theorem qVec_indep (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) : LinearIndependent F (qVec M) := by
  obtain ⟨-, -, -, -, -, -, dJ, -⟩ := E11Bridge.e11_data hm hs hP
  rw [linearIndependent_iff_card_eq_finrank_span, Set.finrank]
  change Fintype.card (Fin 11) = finrank F (Jspace M)
  rw [dJ]; simp

theorem bin_one : ∀ x : ZMod 2, x ≠ 0 → x = 1 := by decide

theorem crs3_rows (u E1 E0 : Fin 3 → F) (α s' t' : F) (i : Fin 3) :
    E11Elf.crs3 u (fun a => α * (E1 a * s' + E0 a * t')) i =
      α * (E11Elf.crs3 u E1 i * s' + E11Elf.crs3 u E0 i * t') := by
  fin_cases i <;> simp [E11Elf.crs3] <;> ring

theorem crs3_smul_left (u v : Fin 3 → F) (α : F) (i : Fin 3) :
    E11Elf.crs3 (fun l => α * u l) v i = α * E11Elf.crs3 u v i := by
  fin_cases i <;> simp [E11Elf.crs3] <;> ring

theorem Lf_map (h2 : (2 : k) = 0) (N v : Fin 3 → ZMod 2) :
    E11Quadrik.Lf (fun i => E11RangEins.phi (E11Rahmen.two_eq_zero_F h2) (N i))
      (fun i => E11RangEins.phi (E11Rahmen.two_eq_zero_F h2) (v i)) =
      E11RangEins.phi (E11Rahmen.two_eq_zero_F h2) (E11Quadrik.Lf N v) := by
  simp [E11Quadrik.Lf]

theorem Lf_pt (h2 : (2 : k) = 0) (N : Fin 3 → ZMod 2) (q : Fin 7) :
    E11Quadrik.Lf (fun i => E11RangEins.phi (E11Rahmen.two_eq_zero_F h2) (N i)) (pt q) =
      E11RangEins.phi (E11Rahmen.two_eq_zero_F h2)
        (E11Quadrik.Lf N (E11Quadrik.bpt (ZMod 2) q)) := by
  rw [E11RangEins.bpt_map (E11Rahmen.two_eq_zero_F h2) q, Lf_map h2]

/-- **One coordinate of Astra's `B₁` is fixed and binary** (Astra §5.1: "Er ist konstant"). For
a carrier `f` at `Y_p` with `f = N(ã)·h` for a binary line `N` with `N(p) ≠ 0`, there are binary
`Γ` and `μ ≠ 0` with `Σ_j Γ_{aj} q_j = μ·(ã_a h − u_{p,a} f)` for all `a`. -/
theorem fix_coord (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hβ : ∀ (t : Fin 54) (Y : Matrix (Fin 2) (Fin 11) k),
      alg.beta t Y = ∑ b, ∑ j, e t b j * (T⁻¹ * Y) b j)
    (he : ∀ t b j, e t b j * e t b j = e t b j)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {p : Fin 7} {f : V} (hfJ : f ∈ Jspace M) (hf0 : f ≠ 0)
    (hcar : E11Festigkeit.CarriedAt M S p f) {N : Fin 3 → ZMod 2}
    (hNp : E11Quadrik.Lf N (E11Quadrik.bpt (ZMod 2) p) ≠ 0) {h : V} (hh : h ∈ Hᴱ)
    (hf : ∀ t, f t = E11Quadrik.Lf (fun i => E11RangEins.phi (E11Rahmen.two_eq_zero_F h2) (N i))
      (fun i => ã i t) * h t) :
    ∃ Γ : Fin 3 → Fin 11 → ZMod 2, ∃ μ : F, μ ≠ 0 ∧ ∀ a t,
      ∑ j, E11RangEins.phi (E11Rahmen.two_eq_zero_F h2) (Γ a j) * qVec M j t =
        μ * (ã a t * h t - pt p a * f t) := by
  classical
  set φ := E11RangEins.phi (E11Rahmen.two_eq_zero_F h2) with hφ
  have hT : T.det ≠ 0 := hF.2.2.1
  have hS : S.det ≠ 0 := hF.2.1
  set NF : Fin 3 → F := fun i => φ (N i) with hNF
  have hNp1 : E11Quadrik.Lf NF (pt p) = 1 := by
    rw [hNF, Lf_pt h2, bin_one _ hNp, map_one]
  have hNpF : E11Quadrik.Lf NF (pt p) ≠ 0 := by rw [hNp1]; exact one_ne_zero
  obtain ⟨-, hB0, hvan, huniq⟩ :=
    E11Anschluss.second_par hF hm hs hP hk hu hfJ hf0 hcar hNpF hh hf
  set Bt : Fin 3 → V := fun a t => ã a t * h t - pt p a * f t with hBt
  have hBeq : ∀ i t, E11Anschluss.bMap M S p NF h f i t = ∑ a, ι (S a i) * Bt a t := by
    intro i t
    simp only [E11Anschluss.bMap, hNp1, inv_one, one_mul, Pi.sub_apply, Pi.mul_apply,
      Pi.smul_apply, smul_eq_mul, zeta_eq, E11Rahmen.aVec_eq hF hm, hBt, Finset.sum_mul,
      ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun a _ => ?_
    ring
  -- the components of `B̃` lie in `J`
  have hJeq := E11Elf.J_eq_HP1 hm hs hP hk
  have hBtJ : ∀ a, Bt a ∈ Jspace M := by
    intro a
    have h1 : ã a * h ∈ Jspace M := by rw [← hJeq]; exact E11Rahmen.aT_mul_mem hF hm hh a
    have e1 : Bt a = ã a * h - pt p a • f := by funext t; simp [hBt]
    rw [e1]
    exact sub_mem h1 (Submodule.smul_mem _ _ hfJ)
  choose Γs hΓs using fun a => (mem_Jspace M).1 (hBtJ a)
  have hΓt : ∀ a t, ∑ j, Γs a j * qVec M j t = Bt a t := by
    intro a t
    rw [← hΓs a, Finset.sum_apply]
    rfl
  -- the system
  set off : Fin 7 → Bool := fun q => decide (E11Quadrik.Lf N (E11Quadrik.bpt (ZMod 2) q) ≠ 0)
    with hoff
  set eb : Fin 54 → Fin 2 → Fin 11 → ZMod 2 := fun t s j => if e t s j = 0 then 0 else 1
    with heb_def
  have heb : ∀ t s j, φ (eb t s j) = ι (e t s j) := by
    intro t s j
    rcases E11Anschluss.bin_cases (he t s j) with h0 | h0 <;> simp [heb_def, h0]
  set AZ := fixMat (fun q => E11Festigkeit.Ys M S q) off (fun q => E11Quadrik.bpt (ZMod 2) q) eb
    with hAZ
  set AF := fixMat (fun q => E11Festigkeit.Ys M S q) off (fun q b => pt q b)
    (fun t s j => ι (e t s j)) with hAF
  have hmap : AZ.map φ = AF := by
    rw [hAZ, fixMat_map]
    congr 1
    · funext q b
      rw [E11RangEins.bpt_map (E11Rahmen.two_eq_zero_F h2) q]
    · funext t s j
      exact heb t s j
  have hcompat : ∀ x : Fin 3 × Fin 11 → ZMod 2,
      AF.mulVecLin (fun i => φ (x i)) = fun j => φ (AZ.mulVecLin x j) := by
    intro x
    funext j
    simp only [Matrix.mulVecLin_apply]
    rw [RingHom.map_mulVec, hmap]
    rfl
  have hoffF : ∀ q, off q = true ↔ E11Quadrik.Lf NF (pt q) ≠ 0 := by
    intro q
    rw [hNF, Lf_pt h2]
    simp only [hoff, decide_eq_true_eq]
    constructor
    · intro h0 h1
      exact h0 ((map_eq_zero_iff _ (RingHom.injective _)).1 h1)
    · intro h0 h1
      exact h0 (by rw [h1, map_zero])
  -- on the line: `B̃(t) ∥ u_q`
  have hpar : ∀ q, off q = false → ∀ t ∈ E11Festigkeit.Ys M S q,
      E11Elf.crs3 (pt q) (fun a => Bt a t) = 0 := by
    intro q hq t ht
    have hqp : q ≠ p := by
      intro e1; subst e1
      have := (hoffF q).2 hNpF
      rw [this] at hq; exact Bool.noConfusion hq
    have hft : f t = 0 := hcar t (E11Festigkeit.Ys_sub q ht) fun htp =>
      E11Festigkeit.Ys_disj hF hs hqp ht htp
    have e1 : (fun a => Bt a t) = ((ι (E11Quadrik.sTu S q))⁻¹ * h t) • pt q := by
      funext a
      simp only [hBt, hft, mul_zero, sub_zero, Pi.smul_apply, smul_eq_mul,
        E11Quadrik.aT_on_Yc hF hm ht a]
      ring
    rw [e1]
    exact E11Elf.crs3_smul_self _ _
  -- `Γs` solves the system over `F`
  have hsolF : AF.mulVecLin (fun aj => Γs aj.1 aj.2) = 0 := by
    funext ⟨q, t, i, s⟩
    simp only [Matrix.mulVecLin_apply, Pi.zero_apply]
    by_cases ht : t ∈ E11Festigkeit.Ys M S q
    · rw [hAF, fixMat_mulVec _ _ _ _ _ q t i s ht]
      by_cases hq : off q = true
      · rw [ite_eq_left hq]
        have hz : ∀ t' ∈ E11Festigkeit.Ys M S q, (∑ j, Γs i j • qVec M j) t' = 0 := by
          intro t' ht'
          rw [hΓs i]
          have hb := hvan q ((hoffF q).1 hq) t' ht'
          have := E11Rahmen.inv_formula_SF hS (x := fun a => Bt a t') (y := fun _ => 0)
            (fun i' => by rw [← hb i', hBeq]; rfl) i
          simpa using this
        have hp := E11Festigkeit.pi_zero_of_zero h2 hF hm hs hP hu (Γs i) q hz t ht
        have hq' := hz t ht
        simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul] at hq' hp
        obtain ⟨e1, e0⟩ := E11Anschluss.pair_zero h2 hT hβ he hm (Γs i) t hq' hp
        fin_cases s
        · exact e0
        · exact e1
      · rw [ite_eq_right hq]
        have hq2 : off q = false := by simpa using hq
        -- `v_j = (u_q × Γ_{·j})_i`
        set v : Fin 11 → F := fun j => E11Elf.crs3 (pt q) (fun a => Γs a j) i with hv
        have hz : ∀ t' ∈ E11Festigkeit.Ys M S q, (∑ j, v j • qVec M j) t' = 0 := by
          intro t' ht'
          have e1 := congrFun (hpar q hq2 t' ht') i
          rw [← funext fun a => hΓt a t', E11Festigkeit.crs3_sum] at e1
          simpa [Finset.sum_apply, hv] using e1
        have hp := E11Festigkeit.pi_zero_of_zero h2 hF hm hs hP hu v q hz t ht
        have hq' := hz t ht
        simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul] at hq' hp
        obtain ⟨e1, e0⟩ := E11Anschluss.pair_zero h2 hT hβ he hm v t hq' hp
        have key : ∀ s : Fin 2, E11Elf.crs3 (fun b => pt q b)
            (fun a => ∑ j, Γs a j * ι (e t s j)) i = ∑ j, v j * ι (e t s j) := by
          intro s
          rw [E11Festigkeit.crs3_sum]
        rw [key]
        fin_cases s
        · exact e0
        · exact e1
    · simp [hAF, fixMat, Matrix.mulVec, dotProduct, ht]
  have hΓ0 : (fun aj : Fin 3 × Fin 11 => Γs aj.1 aj.2) ≠ 0 := by
    intro h0
    apply hB0
    funext i t
    rw [hBeq]
    have : ∀ a, Bt a t = 0 := by
      intro a
      rw [← hΓt a t]
      simp [fun j => congrFun h0 (a, j)]
    simp [this]
  obtain ⟨x, hx0, hx⟩ := E11Festigkeit.exists_ne_zero_of_map φ AZ.mulVecLin AF.mulVecLin
    hcompat hΓ0 hsolF
  -- the solution over `F`
  have hsolx : AF.mulVecLin (fun aj => φ (x aj)) = 0 := by
    rw [hcompat, hx]; funext j; simp
  set G : Fin 3 → V := fun a t => ∑ j, φ (x (a, j)) * qVec M j t with hG
  have hGrows : ∀ a t, G a t = (ι T.det)⁻¹ *
      ((∑ j, φ (x (a, j)) * ι (e t 1 j)) * (ι (T 0 0) + RatFunc.X * ι (T 1 0)) +
        (∑ j, φ (x (a, j)) * ι (e t 0 j)) * (ι (T 0 1) + RatFunc.X * ι (T 1 1))) :=
    fun a t => sum_q_rows h2 hT hβ he hm _ t
  have heq : ∀ q, ∀ t ∈ E11Festigkeit.Ys M S q, ∀ i s,
      (if off q then ∑ j, φ (x (i, j)) * ι (e t s j)
        else E11Elf.crs3 (fun b => pt q b) (fun a => ∑ j, φ (x (a, j)) * ι (e t s j)) i) = 0 := by
    intro q t ht i s
    have := congrFun hsolx (q, t, i, s)
    simp only [Matrix.mulVecLin_apply, Pi.zero_apply] at this
    rwa [hAF, fixMat_mulVec _ _ _ _ _ q t i s ht] at this
  have hoffz : ∀ q, E11Quadrik.Lf NF (pt q) ≠ 0 → ∀ t ∈ E11Festigkeit.Ys M S q, ∀ a,
      G a t = 0 := by
    intro q hq t ht a
    have hq' := (hoffF q).2 hq
    have e0 := heq q t ht a 0
    have e1 := heq q t ht a 1
    rw [ite_eq_left hq'] at e0 e1
    rw [hGrows, e0, e1]
    ring
  have hcr : ∀ q, ∀ t ∈ E11Festigkeit.Ys M S q, E11Elf.crs3 (pt q) (fun a => G a t) = 0 := by
    intro q t ht
    by_cases hq : off q = true
    · have : (fun a => G a t) = 0 := funext fun a => hoffz q ((hoffF q).1 hq) t ht a
      rw [this]
      funext i; fin_cases i <;> simp [E11Elf.crs3]
    · funext i
      have e0 := heq q t ht i 0
      have e1 := heq q t ht i 1
      rw [ite_eq_right hq] at e0 e1
      simp only [hGrows]
      rw [crs3_rows]
      rw [show (pt q) = fun b => pt q b from rfl, e0, e1]
      simp
  -- the element `d = Sᵀ G` of `D`
  set d : Fin 3 → V := fun i t => ∑ a, ι (S a i) * G a t with hd
  have hGJ : ∀ a, G a ∈ Jspace M := by
    intro a
    have : G a = ∑ j, φ (x (a, j)) • qVec M j := by
      funext t; simp [hG, Finset.sum_apply]
    rw [this]
    exact Submodule.sum_mem _ fun j _ => Submodule.smul_mem _ _ (Submodule.subset_span ⟨j, rfl⟩)
  have hdJ : d ∈ piU 3 (Jspace M) := by
    refine mem_piU.2 fun i => ?_
    have : d i = ∑ a, ι (S a i) • G a := by
      funext t; simp [hd, Finset.sum_apply]
    rw [this]
    exact Submodule.sum_mem _ fun a _ => Submodule.smul_mem _ _ (hGJ a)
  have hdD : d ∈ E11Elf.Dtr M := by
    refine (E11Elf.mem_Dtr_iff hm hs hP hdJ).2 fun i => ?_
    funext t
    rw [onSet_apply]
    split_ifs with htY
    · obtain ⟨q, hq⟩ := E11Festigkeit.Ys_cover hF hm hs htY
      rw [E11RangDrei.cross_eval, Pi.zero_apply]
      have ha : (fun l => aVec M l t) =
          fun l => (ι (E11Quadrik.sTu S q))⁻¹ * ((E11Rahmen.SF S)ᵀ *ᵥ pt q) l := by
        funext l
        rw [E11Festigkeit.a_on_Ys hq l]
        congr 1
        rw [← E11Festigkeit.zeta, zeta_eq]
        simp [Matrix.mulVec, dotProduct, Matrix.transpose_apply, E11Rahmen.SF_apply]
      have hdt : (fun l => d l t) = (E11Rahmen.SF S)ᵀ *ᵥ (fun a => G a t) := by
        funext l
        simp [hd, Matrix.mulVec, dotProduct, Matrix.transpose_apply, E11Rahmen.SF_apply]
      rw [ha, hdt, crs3_smul_left, E11RangDrei.crs3_mulVec, hcr q t hq]
      simp
    · rfl
  have hdvan : ∀ q, E11Quadrik.Lf NF (pt q) ≠ 0 → ∀ t ∈ E11Festigkeit.Ys M S q, ∀ i,
      d i t = 0 := by
    intro q hq t ht i
    simp [hd, hoffz q hq t ht]
  obtain ⟨μ, hμ⟩ := huniq d hdD hdvan
  -- `G = Sᵀ⁻¹ d`
  have hGinv : ∀ a t, G a t = ∑ i, (E11Rahmen.SF S)ᵀ⁻¹ a i * d i t := fun a t =>
    E11Rahmen.inv_formula_SF hS (x := fun a => G a t) (y := fun i => d i t)
      (fun i => by simp [hd, E11Rahmen.SF_apply]) a
  have hBinv : ∀ a t, μ * Bt a t = ∑ i, (E11Rahmen.SF S)ᵀ⁻¹ a i * (μ * E11Anschluss.bMap M S p NF h f i t) :=
    fun a t => E11Rahmen.inv_formula_SF hS (x := fun a => μ * Bt a t)
      (y := fun i => μ * E11Anschluss.bMap M S p NF h f i t)
      (fun i => by rw [hBeq, Finset.mul_sum]; simp [E11Rahmen.SF_apply]; ring_nf) a
  have hGB : ∀ a t, G a t = μ * Bt a t := by
    intro a t
    rw [hGinv, hBinv]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [hμ]
    rfl
  have hμ0 : μ ≠ 0 := by
    intro h0
    apply hx0
    have hG0 : ∀ a, G a = 0 := fun a => funext fun t => by rw [hGB, h0, zero_mul, Pi.zero_apply]
    have hli : LinearIndependent F (qVec M) := qVec_indep hm hs hP
    funext aj
    obtain ⟨a, j⟩ := aj
    have h1 : ∑ j, φ (x (a, j)) • qVec M j = 0 := by
      rw [← hG0 a]; funext t; simp [hG, Finset.sum_apply]
    have h2' : φ (x (a, j)) = 0 :=
      Fintype.linearIndependent_iff.1 hli (fun j => φ (x (a, j))) h1 j
    rw [Pi.zero_apply]
    exact (map_eq_zero_iff _ φ.injective).1 h2'
  exact ⟨fun a j => x (a, j), μ, hμ0, fun a t => hGB a t⟩

end Fix

/-! ## Part C: three independent right functionals (2d) and Part D: the close for `u = 2`

From the binary carrier `f = Σ Λ_j q_j` at `p` and its normal form `f = N₁(ã)h₁ = N₂(ã)h₂`,
`fix_coord` gives binary `Γ¹, Γ²` with `Σ_j Γ^i_{aj} q_j = μ_i(ã_a h_i − u_{p,a} f)`. Contracting
`Γ¹` with `N₂` and `Γ²` with `N₁` gives binary right functionals `λ_B, λ_C` with
`Σ λ_B q = μ₁ N₃(ã) h₁` and `Σ λ_C q = μ₂ N₃(ã) h₂`, `N₃ = N₁ + N₂` (`comb_rel`). The three
functions `f, N₃(ã)h₁, N₃(ã)h₂` have pairwise disjoint supports on `Y`, so `Λ, λ_B, λ_C` are
independent (`indep_three`). At every term, Dot's equations (3) hold with `f = μ₁⁻¹`, `g = μ₂⁻¹`,
and Part A gives the targets: `sec2_core` closes the case. -/

section Close

universe u

open MovingFrame (Hsp piU mem_Hsp mem_piU)

variable {k : Type u} [Field k] {alg : BilinearAlgorithm k 3 2 11 54}
  {M : BilinearAlgorithm (RatFunc k) 3 2 11 54}
  {c : Fin 54 → Fin 3 → Fin 2 → k} {S : Matrix (Fin 3) (Fin 3) k}
  {T : Matrix (Fin 2) (Fin 2) k} {ν : Fin 54 → k} {e : Fin 54 → Fin 2 → Fin 11 → k}

local notation "F" => RatFunc k
local notation "V" => (Fin 54 → RatFunc k)
local notation "ι" => algebraMap k (RatFunc k)
local notation "ã" => E11Rahmen.aT c S T
local notation "Hᴱ" => Hsp (aVec M) (Jspace M)
local notation "HP₁ᴱ" => MovingFrame.mulP1 (aVec M) (Hsp (aVec M) (Jspace M))
local notation "pt" => E11Quadrik.bpt (RatFunc k)

theorem phi_comm (h2 : (2 : k) = 0) (z : ZMod 2) :
    ι (E11RangEins.phi h2 z) = E11RangEins.phi (E11Rahmen.two_eq_zero_F h2) z :=
  RingHom.congr_fun (RingHom.ext_zmod ((algebraMap k (RatFunc k)).comp (E11RangEins.phi h2))
    (E11RangEins.phi (E11Rahmen.two_eq_zero_F h2))) z

theorem phi_bin (h2 : (2 : k) = 0) (z : ZMod 2) :
    E11RangEins.phi h2 z * E11RangEins.phi h2 z = E11RangEins.phi h2 z := by
  rw [← map_mul]
  congr 1
  revert z; decide

/-- The frame value of a binary outer form is a binary form over `ℓ`: Dot's left labels. -/
theorem lab_form (h2 : (2 : k) = 0) (hc : ∀ t a b, c t a b * c t a b = c t a b)
    {n : Fin 3 → k} (hn : ∀ a, n a * n a = n a) (t : Fin 54) :
    E11Quadrik.Lf (fun i => ι (n i)) (fun i => ã i t) =
      E11EndtestZwei.lfK (T 0 0) (T 1 0) (T 0 1) (T 1 1)
        (E11Anschluss.lab (Lv c n t 0) (Lv c n t 1)) / E11Rahmen.ell c S T t := by
  rw [← E11Anschluss.lfK_lab _ _ _ _ (Lv_bin h2 hc hn t 0) (Lv_bin h2 hc hn t 1)]
  simp only [E11Quadrik.Lf, E11Rahmen.aT, E11Rahmen.wv, Slope.Binary.gRow, Lv,
    Fin.sum_univ_two, Fin.sum_univ_three, Slope.z, map_add, map_mul]
  ring

/-- Three values with pairwise vanishing products: each term of a vanishing combination
vanishes. -/
theorem split_three {x y z a b d : F} (hxy : x * y = 0) (hxz : x * z = 0) (hyz : y * z = 0)
    (h : a * x + b * y + d * z = 0) : a * x = 0 ∧ b * y = 0 ∧ d * z = 0 := by
  have e1 : (a * x) * x = 0 := by linear_combination x * h - b * hxy - d * hxz
  have e2 : (b * y) * y = 0 := by linear_combination y * h - a * hxy - d * hyz
  have e3 : (d * z) * z = 0 := by linear_combination z * h - a * hxz - b * hyz
  refine ⟨?_, ?_, ?_⟩
  · rcases mul_eq_zero.1 e1 with h' | h'
    · exact h'
    · rw [h', mul_zero]
  · rcases mul_eq_zero.1 e2 with h' | h'
    · exact h'
    · rw [h', mul_zero]
  · rcases mul_eq_zero.1 e3 with h' | h'
    · exact h'
    · rw [h', mul_zero]

theorem crs3_of_sum (u v : Fin 3 → F) (h : ∀ i, u i + v i = 0) : E11Elf.crs3 u v = 0 := by
  have hv : ∀ i, v i = -u i := fun i => by linear_combination h i
  funext i; fin_cases i <;> simp [E11Elf.crs3, hv] <;> ring

/-- **The contracted relation**: contracting `Γ` from `fix_coord` with a second line `N'`
through `p`. -/
theorem comb_rel (h2 : (2 : k) = 0) {p : Fin 7} {Γ : Fin 3 → Fin 11 → ZMod 2} {μ : F} {h f : V}
    {N N' : Fin 3 → ZMod 2}
    (hΓ : ∀ a t, ∑ j, E11RangEins.phi (E11Rahmen.two_eq_zero_F h2) (Γ a j) * qVec M j t =
      μ * (ã a t * h t - pt p a * f t))
    (hp' : E11Quadrik.Lf (fun i => E11RangEins.phi (E11Rahmen.two_eq_zero_F h2) (N' i)) (pt p) = 1)
    (hf : ∀ t, f t = E11Quadrik.Lf (fun i => E11RangEins.phi (E11Rahmen.two_eq_zero_F h2) (N i))
      (fun i => ã i t) * h t) (t : Fin 54) :
    ∑ j, ι (E11RangEins.phi h2 (∑ a, N' a * Γ a j)) * qVec M j t =
      μ * ((E11Quadrik.Lf (fun i => E11RangEins.phi (E11Rahmen.two_eq_zero_F h2) (N i))
          (fun i => ã i t) +
        E11Quadrik.Lf (fun i => E11RangEins.phi (E11Rahmen.two_eq_zero_F h2) (N' i))
          (fun i => ã i t)) * h t) := by
  set φ := E11RangEins.phi (E11Rahmen.two_eq_zero_F h2) with hφ
  have h2F : (2 : F) = 0 := E11Rahmen.two_eq_zero_F h2
  have e : ∑ j, ι (E11RangEins.phi h2 (∑ a, N' a * Γ a j)) * qVec M j t =
      ∑ a, φ (N' a) * (∑ j, φ (Γ a j) * qVec M j t) := by
    simp only [phi_comm h2, map_sum, map_mul, Finset.sum_mul, Finset.mul_sum]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun j _ => by ring
  rw [e]
  simp only [hΓ]
  have hf' := hf t
  simp only [E11Quadrik.Lf] at hp' hf' ⊢
  simp only [Fin.sum_univ_three]
  linear_combination (-μ * f t) * hp' + μ * hf' - μ * f t * h2F

/-- **2d: independence.** `f`, `N₃(ã)h₁` and `N₃(ã)h₂` have pairwise disjoint supports on `Y`;
each of them that vanishes on `Y` vanishes. -/
theorem indep_three (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    {p : Fin 7} {f : V} (hfJ : f ∈ Jspace M) (hf0 : f ≠ 0)
    (hcar : E11Festigkeit.CarriedAt M S p f) {N₁ N₂ : Fin 3 → F}
    (h12 : E11Elf.crs3 N₁ N₂ ≠ 0) (hp₁ : E11Quadrik.Lf N₁ (pt p) = 1)
    (hp₂ : E11Quadrik.Lf N₂ (pt p) = 1) {h₁ h₂ : V} (hh₁ : h₁ ∈ Hᴱ) (hh₂ : h₂ ∈ Hᴱ)
    (hf₁ : ∀ t, f t = E11Quadrik.Lf N₁ (fun i => ã i t) * h₁ t)
    (hf₂ : ∀ t, f t = E11Quadrik.Lf N₂ (fun i => ã i t) * h₂ t)
    {P Q : V} (hPJ : P ∈ Jspace M) (hQJ : Q ∈ Jspace M)
    (hP' : ∀ t, P t = (E11Quadrik.Lf N₁ (fun i => ã i t) + E11Quadrik.Lf N₂ (fun i => ã i t)) *
      h₁ t)
    (hQ' : ∀ t, Q t = (E11Quadrik.Lf N₁ (fun i => ã i t) + E11Quadrik.Lf N₂ (fun i => ã i t)) *
      h₂ t)
    {a b d : F} (hsum : ∀ t, a * f t + b * P t + d * Q t = 0) : a = 0 ∧ b = 0 ∧ d = 0 := by
  classical
  have h2F : (2 : F) = 0 := E11Rahmen.two_eq_zero_F h2
  -- pointwise on `Y`
  have hpt : ∀ t ∈ Yset M, a * f t = 0 ∧ b * P t = 0 ∧ d * Q t = 0 := by
    intro t htY
    obtain ⟨q, hq⟩ := E11Festigkeit.Ys_cover hF hm hs htY
    have hL : ∀ N : Fin 3 → F, E11Quadrik.Lf N (fun i => ã i t) =
        (ι (E11Quadrik.sTu S q))⁻¹ * E11Quadrik.Lf N (pt q) := by
      intro N
      simp only [E11Quadrik.Lf, E11Quadrik.aT_on_Yc hF hm hq]
      ring
    refine split_three ?_ ?_ ?_ (hsum t)
    · by_cases hqp : q = p
      · subst hqp; rw [hP', hL, hL, hp₁, hp₂]
        linear_combination (f t * (ι (E11Quadrik.sTu S q))⁻¹ * h₁ t) * h2F
      · rw [hcar t htY fun h' => E11Festigkeit.Ys_disj hF hs hqp hq h', zero_mul]
    · by_cases hqp : q = p
      · subst hqp; rw [hQ', hL, hL, hp₁, hp₂]
        linear_combination (f t * (ι (E11Quadrik.sTu S q))⁻¹ * h₂ t) * h2F
      · rw [hcar t htY fun h' => E11Festigkeit.Ys_disj hF hs hqp hq h', zero_mul]
    · by_cases hqp : q = p
      · subst hqp; rw [hP', hQ', hL, hL, hp₁, hp₂]
        linear_combination ((ι (E11Quadrik.sTu S q))⁻¹ * h₁ t *
          (((ι (E11Quadrik.sTu S q))⁻¹ * 1 + (ι (E11Quadrik.sTu S q))⁻¹ * 1) * h₂ t)) * h2F
      · have hft := hcar t htY fun h' => E11Festigkeit.Ys_disj hF hs hqp hq h'
        have e1 := (hf₁ t).symm.trans hft
        have e2 := (hf₂ t).symm.trans hft
        rw [hP', hQ']
        set L₁ := E11Quadrik.Lf N₁ (fun i => ã i t)
        set L₂ := E11Quadrik.Lf N₂ (fun i => ã i t)
        linear_combination (L₁ * h₂ t) * e1 + (L₂ * h₁ t) * e2 + (L₁ * L₂ * h₁ t * h₂ t) * h2F
  have hvan : ∀ {g : V}, g ∈ Jspace M → ∀ {cst : F}, (∀ t ∈ Yset M, cst * g t = 0) →
      cst ≠ 0 → g = 0 := by
    intro g hg cst hc hc0
    refine E11Elf.eq_zero_of_onY hm hs hP hg ?_
    funext t
    rw [onSet_apply]
    split_ifs with htY
    · exact (mul_eq_zero.1 (hc t htY)).resolve_left hc0
    · rfl
  -- `h_i ≠ 0` and `N₁ + N₂ ≠ 0`
  have hne : ∀ {h : V} {N : Fin 3 → F}, (∀ t, f t = E11Quadrik.Lf N (fun i => ã i t) * h t) →
      h ≠ 0 := by
    intro h N hf' h0
    apply hf0; funext t; rw [hf', h0]; simp
  have hN3 : ∀ {h : V}, h ∈ Hᴱ → h ≠ 0 →
      (∀ t, (E11Quadrik.Lf N₁ (fun i => ã i t) + E11Quadrik.Lf N₂ (fun i => ã i t)) * h t = 0) →
      False := by
    intro h hh h0 hz
    have hβ := E11Quadrik.indep_frame hF hm hs h hh h0 (fun i => N₁ i + N₂ i) (by
      funext t
      rw [Pi.zero_apply, ← hz t]
      simp only [E11Quadrik.Lf, Finset.sum_apply, Fin.sum_univ_three, Pi.smul_apply,
        Pi.mul_apply, smul_eq_mul]
      ring)
    exact h12 (crs3_of_sum _ _ fun i => congrFun hβ i)
  refine ⟨?_, ?_, ?_⟩
  · by_contra ha
    exact hf0 (hvan hfJ (fun t ht => (hpt t ht).1) ha)
  · by_contra hb
    have := hvan hPJ (fun t ht => (hpt t ht).2.1) hb
    exact hN3 hh₁ (hne hf₁) fun t => by rw [← hP' t, this, Pi.zero_apply]
  · by_contra hd
    have := hvan hQJ (fun t ht => (hpt t ht).2.2) hd
    exact hN3 hh₂ (hne hf₂) fun t => by rw [← hQ' t, this, Pi.zero_apply]

set_option hygiene false in
local notation "φF" => E11RangEins.phi (E11Rahmen.two_eq_zero_F h2)
set_option hygiene false in
local notation "φk" => E11RangEins.phi h2

open E11Anschluss (lab lab_lt) in
/-- **The case `u = 2` is impossible** (Astra §5 with Dot §2.1): in the profile `E₁₁` with
`k_H = 11`, a frame with binary right factors does not have `u = 2`. -/
theorem u_two_false (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hβ : ∀ (t : Fin 54) (Y : Matrix (Fin 2) (Fin 11) k),
      alg.beta t Y = ∑ b, ∑ j, e t b j * (T⁻¹ * Y) b j)
    (he : ∀ t b j, e t b j * e t b j = e t b j)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2) :
    False := by
  classical
  have h2F : (2 : F) = 0 := E11Rahmen.two_eq_zero_F h2
  have hT : T.det ≠ 0 := hF.2.2.1
  have hS : S.det ≠ 0 := hF.2.1
  have hc := hF.1
  have hD : ι T.det ≠ 0 := (map_ne_zero _).2 hT
  -- the binary carrier and its normal form
  obtain ⟨p, Λ, hΛ, hf0, hcar⟩ := E11Anschluss.exists_binary_carrier h2 hF hβ he hm hs hP hk hu
  set f : V := ∑ j, ι (Λ j) • qVec M j with hfdef
  have hfJ : f ∈ Jspace M := (mem_Jspace M).2 ⟨_, rfl⟩
  obtain ⟨C, q₂, q₃, -, -, -, hXY, hX, hY, h₁, hh₁, h₂, hh₂, hform⟩ :=
    E11RangEins.normal_form h2 hF hm hs hP hk hu hfJ hf0 hcar
  -- the two lines are binary
  set N₁ : Fin 3 → ZMod 2 :=
    E11Elf.crs3 (E11Quadrik.bpt (ZMod 2) C) (E11Quadrik.bpt (ZMod 2) q₂) with hN₁def
  set N₂ : Fin 3 → ZMod 2 :=
    E11Elf.crs3 (E11Quadrik.bpt (ZMod 2) C) (E11Quadrik.bpt (ZMod 2) q₃) with hN₂def
  have hN₁ : E11Elf.crs3 (pt C) (pt q₂) = fun i => φF (N₁ i) := by
    rw [E11RangEins.bpt_map h2F C, E11RangEins.bpt_map h2F q₂, E11RangEins.crs3_map']
  have hN₂ : E11Elf.crs3 (pt C) (pt q₃) = fun i => φF (N₂ i) := by
    rw [E11RangEins.bpt_map h2F C, E11RangEins.bpt_map h2F q₃, E11RangEins.crs3_map']
  rw [hN₁, hN₂] at hXY
  rw [hN₁, Lf_pt h2] at hX
  rw [hN₂, Lf_pt h2] at hY
  have hNp₁ : E11Quadrik.Lf N₁ (E11Quadrik.bpt (ZMod 2) p) ≠ 0 :=
    fun h0 => hX (by rw [h0, map_zero])
  have hNp₂ : E11Quadrik.Lf N₂ (E11Quadrik.bpt (ZMod 2) p) ≠ 0 :=
    fun h0 => hY (by rw [h0, map_zero])
  have hp₁ : E11Quadrik.Lf (fun i => φF (N₁ i)) (pt p) = 1 := by
    rw [Lf_pt h2, bin_one _ hNp₁, map_one]
  have hp₂ : E11Quadrik.Lf (fun i => φF (N₂ i)) (pt p) = 1 := by
    rw [Lf_pt h2, bin_one _ hNp₂, map_one]
  have hf₁ : ∀ t, f t = E11Quadrik.Lf (fun i => φF (N₁ i)) (fun i => ã i t) * h₁ t :=
    fun t => by rw [← hN₁]; exact (hform t).1
  have hf₂ : ∀ t, f t = E11Quadrik.Lf (fun i => φF (N₂ i)) (fun i => ã i t) * h₂ t :=
    fun t => by rw [← hN₂]; exact (hform t).2
  -- 2c twice
  obtain ⟨Γ₁, μ₁, hμ₁, hΓ₁⟩ := fix_coord h2 hF hβ he hm hs hP hk hu hfJ hf0 hcar hNp₁ hh₁ hf₁
  obtain ⟨Γ₂, μ₂, hμ₂, hΓ₂⟩ := fix_coord h2 hF hβ he hm hs hP hk hu hfJ hf0 hcar hNp₂ hh₂ hf₂
  set lB : Fin 11 → k := fun j => φk (∑ a, N₂ a * Γ₁ a j) with hlB
  set lC : Fin 11 → k := fun j => φk (∑ a, N₁ a * Γ₂ a j) with hlC
  obtain ⟨L₁, hL₁⟩ : ∃ L : V, ∀ t, L t = E11Quadrik.Lf (fun i => φF (N₁ i)) (fun i => ã i t) :=
    ⟨_, fun _ => rfl⟩
  obtain ⟨L₂, hL₂⟩ : ∃ L : V, ∀ t, L t = E11Quadrik.Lf (fun i => φF (N₂ i)) (fun i => ã i t) :=
    ⟨_, fun _ => rfl⟩
  have hf₁' : ∀ t, f t = L₁ t * h₁ t := fun t => by rw [hL₁]; exact hf₁ t
  have hf₂' : ∀ t, f t = L₂ t * h₂ t := fun t => by rw [hL₂]; exact hf₂ t
  have R0 : ∀ t, ∑ j, ι (Λ j) * qVec M j t = f t := fun t => by
    rw [hfdef, Finset.sum_apply]; rfl
  have R1 : ∀ t, ∑ j, ι (lB j) * qVec M j t = μ₁ * ((L₁ t + L₂ t) * h₁ t) := fun t => by
    rw [hL₁, hL₂]; exact comb_rel h2 hΓ₁ hp₂ hf₁ t
  have R2 : ∀ t, ∑ j, ι (lC j) * qVec M j t = μ₂ * ((L₁ t + L₂ t) * h₂ t) := fun t => by
    rw [hL₁, hL₂, comb_rel h2 hΓ₂ hp₁ hf₂ t]; ring
  have hlBb : ∀ j, lB j * lB j = lB j := fun j => phi_bin h2 _
  have hlCb : ∀ j, lC j * lC j = lC j := fun j => phi_bin h2 _
  -- 2d
  have hmemJ : ∀ (l : Fin 11 → k) (μ : F) (h : V), μ ≠ 0 →
      (∀ t, ∑ j, ι (l j) * qVec M j t = μ * ((L₁ t + L₂ t) * h t)) →
      (fun t => (L₁ t + L₂ t) * h t) ∈ Jspace M := by
    intro l μ h hμ hR
    have : (fun t => (L₁ t + L₂ t) * h t) = μ⁻¹ • ∑ j, ι (l j) • qVec M j := by
      funext t
      simp only [Pi.smul_apply, Finset.sum_apply, smul_eq_mul]
      rw [hR t, ← mul_assoc, inv_mul_cancel₀ hμ, one_mul]
    rw [this]
    exact Submodule.smul_mem _ _ ((mem_Jspace M).2 ⟨_, rfl⟩)
  have hli : LinearIndependent k ![Λ, lB, lC] := by
    rw [Fintype.linearIndependent_iff]
    intro g hg
    have hj : ∀ j, g 0 * Λ j + g 1 * lB j + g 2 * lC j = 0 := by
      intro j
      have := congrFun hg j
      simpa [Fin.sum_univ_three] using this
    have hsum : ∀ t, ι (g 0) * f t + ι (g 1) * μ₁ * ((L₁ t + L₂ t) * h₁ t) +
        ι (g 2) * μ₂ * ((L₁ t + L₂ t) * h₂ t) = 0 := by
      intro t
      have key : ∑ j, ι (g 0 * Λ j + g 1 * lB j + g 2 * lC j) * qVec M j t =
          ι (g 0) * (∑ j, ι (Λ j) * qVec M j t) + ι (g 1) * (∑ j, ι (lB j) * qVec M j t) +
            ι (g 2) * (∑ j, ι (lC j) * qVec M j t) := by
        simp only [map_add, map_mul, add_mul, Finset.sum_add_distrib, Finset.mul_sum, mul_assoc]
      rw [R0, R1, R2] at key
      simp only [hj, map_zero, zero_mul, Finset.sum_const_zero] at key
      linear_combination -key
    obtain ⟨a0, b0, d0⟩ := indep_three h2 hF hm hs hP hfJ hf0 hcar hXY hp₁ hp₂ hh₁ hh₂ hf₁ hf₂
      (hmemJ lB μ₁ h₁ hμ₁ R1) (hmemJ lC μ₂ h₂ hμ₂ R2)
      (P := fun t => (L₁ t + L₂ t) * h₁ t) (Q := fun t => (L₁ t + L₂ t) * h₂ t)
      (fun t => by rw [hL₁, hL₂]) (fun t => by rw [hL₁, hL₂]) hsum
    have hι : ∀ x : k, ι x = 0 → x = 0 := fun x hx =>
      (map_eq_zero_iff _ (algebraMap k F).injective).1 hx
    intro i
    fin_cases i
    · exact hι _ a0
    · exact hι _ ((mul_eq_zero.1 b0).resolve_right hμ₁)
    · exact hι _ ((mul_eq_zero.1 d0).resolve_right hμ₂)
  -- the outer forms over `k`
  have hnk : ∀ N : Fin 3 → ZMod 2, (fun i => φF (N i)) = fun i => ι (φk (N i)) :=
    fun N => funext fun i => (phi_comm h2 _).symm
  have hn₁0 : (fun i => φk (N₁ i)) ≠ 0 := by
    intro h0
    rw [hnk] at hp₁
    simp [E11Quadrik.Lf, fun i => congrFun h0 i] at hp₁
  have hn₂0 : (fun i => φk (N₂ i)) ≠ 0 := by
    intro h0
    rw [hnk] at hp₂
    simp [E11Quadrik.Lf, fun i => congrFun h0 i] at hp₂
  have hn12 : (fun i => φk (N₁ i)) + (fun i => φk (N₂ i)) ≠ 0 := by
    intro h0
    apply hXY
    refine crs3_of_sum _ _ fun i => ?_
    have := congrFun h0 i
    simp only [Pi.add_apply, Pi.zero_apply] at this
    rw [← phi_comm h2, ← phi_comm h2, ← map_add, this, map_zero]
  have ht := dot_targets h2 hF.2.2.2 hβ hS hT hc he (fun a => phi_bin h2 (N₁ a))
    (fun a => phi_bin h2 (N₂ a)) hn₁0 hn₂0 hn12 hΛ hlBb hlCb hli
  -- the labels
  set nk₁ : Fin 3 → k := fun i => φk (N₁ i) with hnk₁
  set nk₂ : Fin 3 → k := fun i => φk (N₂ i) with hnk₂
  have eX : ∀ t, L₁ t = E11EndtestZwei.lfK (T 0 0) (T 1 0) (T 0 1) (T 1 1)
      (lab (Lv c nk₁ t 0) (Lv c nk₁ t 1)) / E11Rahmen.ell c S T t := fun t => by
    rw [hL₁, hnk]; exact lab_form h2 hc (fun a => phi_bin h2 (N₁ a)) t
  have eY : ∀ t, L₂ t = E11EndtestZwei.lfK (T 0 0) (T 1 0) (T 0 1) (T 1 1)
      (lab (Lv c nk₂ t 0) (Lv c nk₂ t 1)) / E11Rahmen.ell c S T t := fun t => by
    rw [hL₂, hnk]; exact lab_form h2 hc (fun a => phi_bin h2 (N₂ a)) t
  have eJ : ∀ t, f t = (ι T.det)⁻¹ * E11EndtestZwei.lfK (T 0 0) (T 1 0) (T 0 1) (T 1 1)
      (lab (Rv e Λ t 1) (Rv e Λ t 0)) := fun t => by
    rw [← R0 t]; exact E11Anschluss.carrier_label h2 hT hβ he hm hΛ t
  have eB : ∀ t, (ι T.det)⁻¹ * E11EndtestZwei.lfK (T 0 0) (T 1 0) (T 0 1) (T 1 1)
      (lab (Rv e lB t 1) (Rv e lB t 0)) = μ₁ * ((L₁ t + L₂ t) * h₁ t) := fun t => by
    rw [← R1 t]; exact (E11Anschluss.carrier_label h2 hT hβ he hm hlBb t).symm
  have eC : ∀ t, (ι T.det)⁻¹ * E11EndtestZwei.lfK (T 0 0) (T 1 0) (T 0 1) (T 1 1)
      (lab (Rv e lC t 1) (Rv e lC t 0)) = μ₂ * ((L₁ t + L₂ t) * h₂ t) := fun t => by
    rw [← R2 t]; exact (E11Anschluss.carrier_label h2 hT hβ he hm hlCb t).symm
  have exor : ∀ x y : ℕ, x < 4 → y < 4 →
      E11EndtestZwei.lfK (T 0 0) (T 1 0) (T 0 1) (T 1 1) (x ^^^ y) =
        E11EndtestZwei.lfK (T 0 0) (T 1 0) (T 0 1) (T 1 1) x +
          E11EndtestZwei.lfK (T 0 0) (T 1 0) (T 0 1) (T 1 1) y := by
    intro x y hx hy
    simp only [E11EndtestZwei.lfK]
    rw [E11EndtestZwei.lf_xor h2 _ _ _ _ hx hy, map_add]
  have hdet : T 0 0 * T 1 1 - T 1 0 * T 0 1 ≠ 0 := by
    rw [Matrix.det_fin_two] at hT
    intro h0; apply hT; linear_combination h0
  refine E11EndtestZwei.sec2_core h2 (T 0 0) (T 1 0) (T 0 1) (T 1 1) hdet
    (fun t => lab (Lv c nk₁ t 0) (Lv c nk₁ t 1)) (fun t => lab (Lv c nk₂ t 0) (Lv c nk₂ t 1))
    (fun t => lab (Rv e Λ t 1) (Rv e Λ t 0)) (fun t => lab (Rv e lB t 1) (Rv e lB t 0))
    (fun t => lab (Rv e lC t 1) (Rv e lC t 0))
    (fun _ => lab_lt _ _) (fun _ => lab_lt _ _) (fun _ => lab_lt _ _) (fun _ => lab_lt _ _)
    (fun _ => lab_lt _ _) (inv_ne_zero hμ₁) (inv_ne_zero hμ₂) ?_ ?_ ht
  · intro t
    have hℓ := E11Rahmen.ell_ne hF hm t
    have hBv : E11EndtestZwei.lfK (T 0 0) (T 1 0) (T 0 1) (T 1 1)
        (lab (Rv e lB t 1) (Rv e lB t 0)) = ι T.det * (μ₁ * ((L₁ t + L₂ t) * h₁ t)) := by
      rw [← eB t, ← mul_assoc, mul_inv_cancel₀ hD, one_mul]
    have hJv : E11EndtestZwei.lfK (T 0 0) (T 1 0) (T 0 1) (T 1 1)
        (lab (Rv e Λ t 1) (Rv e Λ t 0)) = ι T.det * (L₁ t * h₁ t) := by
      rw [← hf₁' t, eJ t, ← mul_assoc, mul_inv_cancel₀ hD, one_mul]
    rw [exor _ _ (lab_lt _ _) (lab_lt _ _), hBv, hJv, eX t, eY t]
    field_simp
  · intro t
    have hℓ := E11Rahmen.ell_ne hF hm t
    have hCv : E11EndtestZwei.lfK (T 0 0) (T 1 0) (T 0 1) (T 1 1)
        (lab (Rv e lC t 1) (Rv e lC t 0)) = ι T.det * (μ₂ * ((L₁ t + L₂ t) * h₂ t)) := by
      rw [← eC t, ← mul_assoc, mul_inv_cancel₀ hD, one_mul]
    have hJv : E11EndtestZwei.lfK (T 0 0) (T 1 0) (T 0 1) (T 1 1)
        (lab (Rv e Λ t 1) (Rv e Λ t 0)) = ι T.det * (L₂ t * h₂ t) := by
      rw [← hf₂' t, eJ t, ← mul_assoc, mul_inv_cancel₀ hD, one_mul]
    rw [exor _ _ (lab_lt _ _) (lab_lt _ _), hCv, hJv, eX t, eY t]
    field_simp

end Close

/-! ## The case `u = 2` at the level of `NoProfile11AB` -/

section Statement

universe u

/-- **No `u = 2` in `E₁₁` with `k_H = 11`** for a frame with binary left and right factors
(`BinaryFrameAB`), over any field of characteristic two. -/
theorem u_ne_two_AB {k : Type u} [Field k] (h2 : (2 : k) = 0)
    {alg : BilinearAlgorithm k 3 2 11 54} {M : BilinearAlgorithm (RatFunc k) 3 2 11 54}
    (hb : Slope.Binary.BinaryFrameAB alg) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank (RatFunc k)
      (MovingFrame.mulP1 (aVec M) (MovingFrame.Hsp (aVec M) (Jspace M))) = 11) :
    Slope.Brent.uDim M ≠ 2 := by
  obtain ⟨c, S, T, ν, e, hc, hS, hT, hα, he, hβ⟩ := hb
  exact fun hu => u_two_false h2 ⟨hc, hS, hT, hα⟩ hβ he hm hs hP hk hu

/-- **The case `u = 2` of `NoProfile11AB (ZMod 2) profileE11`**: in the setting of
`NoProfile11AB` over `F₂`, the profile `E₁₁` with `k_H = 11` forces `u ≠ 2`. -/
theorem noE11AB_u_two (alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 11 54)
    (M : BilinearAlgorithm (RatFunc (RatFunc (ZMod 2))) 3 2 11 54)
    (hb : Slope.Binary.BinaryFrameAB alg) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank (RatFunc (RatFunc (ZMod 2)))
      (MovingFrame.mulP1 (aVec M) (MovingFrame.Hsp (aVec M) (Jspace M))) = 11) :
    Slope.Brent.uDim M ≠ 2 := by
  have h2 : (2 : RatFunc (ZMod 2)) = 0 := by
    rw [show (2 : RatFunc (ZMod 2)) = algebraMap (ZMod 2) (RatFunc (ZMod 2)) 2 from
      (map_ofNat _ 2).symm]
    rw [show (2 : ZMod 2) = 0 from rfl, map_zero]
  exact u_ne_two_AB h2 hb hm hs hP hk

end Statement

end YangBounds.E11Schluss
