module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.ThreeThreeRowsOne
public import Mathlib.RingTheory.Polynomial.UniqueFactorization
public import Mathlib.RingTheory.UniqueFactorizationDomain.GCDMonoid
public import Mathlib.Algebra.GCDMonoid.Finset
public import Mathlib.Algebra.MvPolynomial.NoZeroDivisors

@[expose] public section

/-!
# ⟨3,3,m⟩ ≥ 6m + 2: the dichotomy of Astra §3.1–3.2

Package `paket-plus-eins` (`erkundung/stufe17-vorbereitung/lean/paket-plus-eins/`), outside the
project stages, not checked, no status.

Role in this package: the dichotomy of Astra §3.1–3.2 and the bound `6m + 2 ≤ R(⟨3,3,m⟩)` for `m ≥
5`, used in `PlusOneFamilySolution.lean` for `three_three_plus_one_ge_five`. Needed for the end
theorem `three_three_plus_one_ge_five` (`PlusOneFamilySolution.lean`).

Origin: `erkundung/format-npm/lean/paket-stapleton/ThreeThreeDichotomy.lean`. Declarations that no
end theorem needs were removed in the clean-up round; sources, plans, tasks and stage names below
refer to that origin.

Prose source: `erkundung/codex-astra-333-m5-m6.md` (Astra), §3.1–3.2. Task:
`erkundung/format-npm/auftrag-opus-lean-333-etappe4b.md`, goal 2.

The proof stays in the chart `p = (1, z₁, z₂)` over `R = K[z₁, z₂]` and does not homogenise.
Write `g_t = (D_t(p ⊗ τ₁), D_t(p ⊗ τ₂)) ∈ R^{2N}` for the row `t` (`D_t = π ∘ Φ_t`).

* `minors_of_rank_le_one`: rank `≤ 1` over `K(z₁, z₂)` gives the vanishing `2 × 2` minors
  `g_t(α) g_s(β) = g_t(β) g_s(α)` in `R`.
* `exists_common_factor` (Astra §3.1, `gcd`): in a factorial domain, from the minors with one
  nonzero row `g_{r'}` there is a vector `G` with `g_t = f_t G`, `f_t ∈ R`. The vector `G` is
  `g_{r'}` divided by the `gcd` of its entries.
* `rowPoly_zero`, `rowPoly_one`, `cross_rowPoly`, `cvec_r*`, `sl_mem_of_cvec`: the explicit
  polynomials. Their coefficients are the values of `D` on the eight trace-free tensors `e_a* ⊗ e_b` (`a ≠ b`),
  `e₁* ⊗ e₁ − e₀* ⊗ e₀`, `e₂* ⊗ e₂ − e₀* ⊗ e₀` (Astra §3.1, `Q₀` from the coefficients).
  The combination `z₁ g_t(τ₂) − z₂ g_t(τ₁) = D_t(p ⊗ (z₁ e₂ − z₂ e₁))` has degree `≤ 2`.
* `span_low_degree` (Astra §3.2): if `G` has degree `≤ 1` and `z₁ G₂ − z₂ G₁` has degree
  `≤ 1`, all coefficients of `G` lie in the span of three vectors.
* `rowsDichotomy`: **`RowsDichotomy K` for every field `K`.** If all `f_t` are constants,
  the factors are constant (Astra §3.3); otherwise some `f_t` has degree `≥ 1`, so `G` has
  degree `≤ 1` and `dim Q₀ ≤ 3`.
* `three_three_rank_ge_five`: `6m + 2 ≤ R_K(⟨3,3,m⟩)` for `m ≥ 5` (`YangBounds.tensorRank`),
  from `three_three_rank_ge_five_of_dichotomy`.

Deviation from Astra: no homogeneous degree `δ`. In the chart, "the factor `f_t` is not
constant" takes the place of `δ ≤ 1`, and the relation `p₁G₂₃ − p₂G₁₃ + p₃G₁₂ = 0` is replaced by
the degree bound for `z₁ G₂ − z₂ G₁`. The case "degree 0 impossible" is not needed.

No `sorry`, no own axiom, no `native_decide`.
-/

namespace YangBounds
namespace ThreeThree

open Module Matrix MvPolynomial ThreeThreeLemmaB

universe u

/-! ## 1. Minors from rank `≤ 1` -/

/-- Rank `≤ 1` over a field: all `2 × 2` minors vanish. -/
theorem minors_of_rank_le_one {F : Type*} [Field F] {κ ι : Type*} [Fintype κ] [Fintype ι]
    (A : Matrix κ ι F) (h : A.rank ≤ 1) (t s : κ) (α β : ι) :
    A t α * A s β = A t β * A s α := by
  rw [Matrix.rank_eq_finrank_span_row] at h
  obtain ⟨v, hv⟩ := finrank_le_one_iff.1 h
  obtain ⟨ct, hct⟩ := hv ⟨A.row t, Submodule.subset_span ⟨t, rfl⟩⟩
  obtain ⟨cs, hcs⟩ := hv ⟨A.row s, Submodule.subset_span ⟨s, rfl⟩⟩
  have ht : ∀ γ, A t γ = ct * (v : ι → F) γ := fun γ => by
    have h1 : ((ct • v : Submodule.span F (Set.range A.row)) : ι → F) γ = A t γ := by
      rw [hct]; rfl
    rw [← h1]; rfl
  have hs : ∀ γ, A s γ = cs * (v : ι → F) γ := fun γ => by
    have h1 : ((cs • v : Submodule.span F (Set.range A.row)) : ι → F) γ = A s γ := by
      rw [hcs]; rfl
    rw [← h1]; rfl
  rw [ht, ht, hs, hs]
  ring

/-! ## 2. The common factor in a factorial domain (Astra §3.1) -/

/-- **Astra §3.1, `gcd`.** In a factorial domain, let `g_x : ι → R` be vectors whose minors
with a nonzero vector `g_{r'}` vanish. Then there is a nonzero `G` with `g_x = f_x G`. -/
theorem exists_common_factor {R : Type*} [CommRing R] [IsDomain R] [UniqueFactorizationMonoid R]
    {ι κ : Type*} [Fintype ι] (g : κ → ι → R) (r' : κ) (hr : ∃ β, g r' β ≠ 0)
    (hmin : ∀ x α β, g x α * g r' β = g x β * g r' α) :
    ∃ G : ι → R, (∃ β, G β ≠ 0) ∧ ∀ x, ∃ f : R, ∀ α, g x α = f * G α := by
  classical
  let _ : NormalizationMonoid R :=
    (UniqueFactorizationMonoid.strongNormalizationMonoid (α := R)).toNormalizationMonoid
  let _ : NormalizedGCDMonoid R := UniqueFactorizationMonoid.toNormalizedGCDMonoid R
  obtain ⟨β₁, hβ₁⟩ := hr
  have hne : (Finset.univ : Finset ι).Nonempty := ⟨β₁, Finset.mem_univ _⟩
  obtain ⟨G, hG, hG1⟩ := Finset.extract_gcd (g r') hne
  set d := (Finset.univ : Finset ι).gcd (g r') with hd
  have hd0 : d ≠ 0 := by
    rw [hd, Ne, Finset.gcd_eq_zero_iff]
    exact fun h => hβ₁ (h β₁ (Finset.mem_univ _))
  have hG' : ∀ α, g r' α = d * G α := fun α => hG α (Finset.mem_univ _)
  have hβ₀ : G β₁ ≠ 0 := fun h => hβ₁ (by rw [hG', h, mul_zero])
  refine ⟨G, ⟨β₁, hβ₀⟩, fun x => ?_⟩
  have hmin' : ∀ α β, g x α * G β = g x β * G α := by
    intro α β
    have h := hmin x α β
    rw [hG' α, hG' β] at h
    apply mul_left_cancel₀ hd0
    linear_combination h
  have hdvd : G β₁ ∣ g x β₁ := by
    have h1 : G β₁ ∣ (Finset.univ : Finset ι).gcd (fun α => g x β₁ * G α) := by
      rw [Finset.dvd_gcd_iff]
      intro α _
      exact ⟨g x α, by linear_combination (hmin' α β₁).symm⟩
    have h2 := Finset.gcd_mul_left' (Finset.univ : Finset ι) G (g x β₁)
    rw [hG1, mul_one] at h2
    exact h1.trans h2.dvd
  obtain ⟨f, hf⟩ := hdvd
  refine ⟨f, fun α => ?_⟩
  apply mul_left_cancel₀ hβ₀
  have h := hmin' α β₁
  rw [hf] at h
  linear_combination h

/-- A trace-free tensor is a combination of the eight tensors `e_a* ⊗ e_b` (`a ≠ b`),
`e₁* ⊗ e₁ − e₀* ⊗ e₀` and `e₂* ⊗ e₂ − e₀* ⊗ e₀`. -/
theorem sl_mem {K : Type u} [Field K] {V : Type*} [AddCommGroup V] [Module K V]
    (D : Matrix (Fin 3) (Fin 3) K →ₗ[K] V) (T : Submodule K V)
    (h01 : D (single 0 1 1) ∈ T) (h02 : D (single 0 2 1) ∈ T) (h10 : D (single 1 0 1) ∈ T)
    (h12 : D (single 1 2 1) ∈ T) (h20 : D (single 2 0 1) ∈ T) (h21 : D (single 2 1 1) ∈ T)
    (h11 : D (single 1 1 1) - D (single 0 0 1) ∈ T)
    (h22 : D (single 2 2 1) - D (single 0 0 1) ∈ T)
    (ω : Matrix (Fin 3) (Fin 3) K) (hω : trace ω = 0) : D ω ∈ T := by
  rw [linearMap_eq_sum_single D ω]
  simp only [Fin.sum_univ_three]
  have h00 : ω 0 0 = -ω 1 1 - ω 2 2 := by
    simp only [Matrix.trace, Matrix.diag, Fin.sum_univ_three] at hω
    linear_combination hω
  rw [h00]
  have e : (-ω 1 1 - ω 2 2) • D (single 0 0 1) + ω 0 1 • D (single 0 1 1) +
      ω 0 2 • D (single 0 2 1) + (ω 1 0 • D (single 1 0 1) + ω 1 1 • D (single 1 1 1) +
      ω 1 2 • D (single 1 2 1)) + (ω 2 0 • D (single 2 0 1) + ω 2 1 • D (single 2 1 1) +
      ω 2 2 • D (single 2 2 1)) =
      ω 0 1 • D (single 0 1 1) + ω 0 2 • D (single 0 2 1) + ω 1 0 • D (single 1 0 1) +
      ω 1 2 • D (single 1 2 1) + ω 2 0 • D (single 2 0 1) + ω 2 1 • D (single 2 1 1) +
      ω 1 1 • (D (single 1 1 1) - D (single 0 0 1)) +
      ω 2 2 • (D (single 2 2 1) - D (single 0 0 1)) := by
    module
  rw [e]
  refine T.add_mem (T.add_mem (T.add_mem (T.add_mem (T.add_mem (T.add_mem (T.add_mem ?_ ?_) ?_)
    ?_) ?_) ?_) ?_) ?_ <;> exact T.smul_mem _ ‹_›

/-! ## 3. The rows as explicit polynomials -/

section Rows

variable {K : Type u} [Field K] {N : ℕ}

/-- The row of a linear map `D` on `V* ⊗ V` at `p = (1, z₁, z₂)`: component `(j, k)` is the
`k`-th coordinate of `D(p ⊗ τ_j)`, as in `genMat`. -/
noncomputable def rowPoly (D : Matrix (Fin 3) (Fin 3) K →ₗ[K] (Fin N → K)) (j : Fin 2)
    (k : Fin N) : MvPolynomial (Fin 2) K :=
  ∑ a, ∑ b, Pgen K a * tau (Pgen K) j b *
    algebraMap K (MvPolynomial (Fin 2) K) (D (single a b 1) k)

variable (D : Matrix (Fin 3) (Fin 3) K →ₗ[K] (Fin N → K))

/-- `D(p ⊗ τ₁) = D(e₀₁) + z₁ D(e₁₁ − e₀₀) + z₂ D(e₂₁) − z₁² D(e₁₀) − z₁z₂ D(e₂₀)`. -/
theorem rowPoly_zero (k : Fin N) :
    rowPoly D 0 k = C (D (single 0 1 1) k) + C (D (single 1 1 1) k - D (single 0 0 1) k) * X 0 +
      C (D (single 2 1 1) k) * X 1 - C (D (single 1 0 1) k) * X 0 ^ 2 -
      C (D (single 2 0 1) k) * (X 0 * X 1) := by
  simp only [rowPoly, Fin.sum_univ_three, Pgen, tau, algebraMap_eq, map_sub]
  simp
  ring

/-- `D(p ⊗ τ₂) = D(e₀₂) + z₂ D(e₂₂ − e₀₀) + z₁ D(e₁₂) − z₂² D(e₂₀) − z₁z₂ D(e₁₀)`. -/
theorem rowPoly_one (k : Fin N) :
    rowPoly D 1 k = C (D (single 0 2 1) k) + C (D (single 2 2 1) k - D (single 0 0 1) k) * X 1 +
      C (D (single 1 2 1) k) * X 0 - C (D (single 2 0 1) k) * X 1 ^ 2 -
      C (D (single 1 0 1) k) * (X 0 * X 1) := by
  simp only [rowPoly, Fin.sum_univ_three, Pgen, tau, algebraMap_eq, map_sub]
  simp
  ring

/-- `z₁ D(p ⊗ τ₂) − z₂ D(p ⊗ τ₁) = D(p ⊗ (z₁ e₂ − z₂ e₁))` has degree `≤ 2`. -/
theorem cross_rowPoly (k : Fin N) :
    X 0 * rowPoly D 1 k - X 1 * rowPoly D 0 k =
      C (D (single 0 2 1) k) * X 0 - C (D (single 0 1 1) k) * X 1 +
      C (D (single 2 2 1) k - D (single 1 1 1) k) * (X 0 * X 1) +
      C (D (single 1 2 1) k) * X 0 ^ 2 - C (D (single 2 1 1) k) * X 1 ^ 2 := by
  rw [rowPoly_zero, rowPoly_one]
  simp only [map_sub]
  ring

/-- Polynomials of total degree `≤ 2` used below. -/
theorem totalDegree_le_two_aux (c₀ c₁ c₂ c₃ c₄ c₅ : K) :
    (C c₀ + C c₁ * X 0 + C c₂ * X 1 + C c₃ * X 0 ^ 2 + C c₄ * (X 0 * X 1) +
      C c₅ * X 1 ^ 2 : MvPolynomial (Fin 2) K).totalDegree ≤ 2 := by
  have hX : ∀ i : Fin 2, (X i : MvPolynomial (Fin 2) K).totalDegree ≤ 2 := fun i => by
    rw [totalDegree_X]; norm_num
  have hX2 : ∀ i : Fin 2, (X i ^ 2 : MvPolynomial (Fin 2) K).totalDegree ≤ 2 := fun i => by
    rw [totalDegree_X_pow]
  have hXX : (X 0 * X 1 : MvPolynomial (Fin 2) K).totalDegree ≤ 2 :=
    (totalDegree_mul _ _).trans (by rw [totalDegree_X, totalDegree_X])
  have hCm : ∀ (c : K) (p : MvPolynomial (Fin 2) K), p.totalDegree ≤ 2 →
      (C c * p).totalDegree ≤ 2 := fun c p hp =>
    (totalDegree_mul _ _).trans (by rw [totalDegree_C, zero_add]; exact hp)
  refine (totalDegree_add _ _).trans (max_le ?_ (hCm _ _ (hX2 1)))
  refine (totalDegree_add _ _).trans (max_le ?_ (hCm _ _ hXX))
  refine (totalDegree_add _ _).trans (max_le ?_ (hCm _ _ (hX2 0)))
  refine (totalDegree_add _ _).trans (max_le ?_ (hCm _ _ (hX 1)))
  refine (totalDegree_add _ _).trans (max_le ?_ (hCm _ _ (hX 0)))
  rw [totalDegree_C]; norm_num

theorem totalDegree_rowPoly_zero (k : Fin N) : (rowPoly D 0 k).totalDegree ≤ 2 := by
  have e : rowPoly D 0 k = C (D (single 0 1 1) k) +
      C (D (single 1 1 1) k - D (single 0 0 1) k) * X 0 + C (D (single 2 1 1) k) * X 1 + C (-D (single 1 0 1) k) * X 0 ^ 2 +
      C (-D (single 2 0 1) k) * (X 0 * X 1) + C 0 * X 1 ^ 2 := by
    rw [rowPoly_zero]
    simp only [map_neg, map_zero]
    ring
  rw [e]
  exact totalDegree_le_two_aux _ _ _ _ _ _

theorem totalDegree_rowPoly_one (k : Fin N) : (rowPoly D 1 k).totalDegree ≤ 2 := by
  have e : rowPoly D 1 k = C (D (single 0 2 1) k) + C (D (single 1 2 1) k) * X 0 +
      C (D (single 2 2 1) k - D (single 0 0 1) k) * X 1 + C 0 * X 0 ^ 2 +
      C (-D (single 1 0 1) k) * (X 0 * X 1) + C (-D (single 2 0 1) k) * X 1 ^ 2 := by
    rw [rowPoly_one]
    simp only [map_neg, map_zero]
    ring
  rw [e]
  exact totalDegree_le_two_aux _ _ _ _ _ _

theorem totalDegree_rowPoly (j : Fin 2) (k : Fin N) : (rowPoly D j k).totalDegree ≤ 2 := by
  fin_cases j
  · exact totalDegree_rowPoly_zero D k
  · exact totalDegree_rowPoly_one D k

theorem totalDegree_cross (k : Fin N) :
    (X 0 * rowPoly D 1 k - X 1 * rowPoly D 0 k).totalDegree ≤ 2 := by
  have e : X 0 * rowPoly D 1 k - X 1 * rowPoly D 0 k = C 0 + C (D (single 0 2 1) k) * X 0 +
      C (-D (single 0 1 1) k) * X 1 + C (D (single 1 2 1) k) * X 0 ^ 2 +
      C (D (single 2 2 1) k - D (single 1 1 1) k) * (X 0 * X 1) +
      C (-D (single 2 1 1) k) * X 1 ^ 2 := by
    rw [cross_rowPoly]
    simp only [map_neg, map_zero]
    ring
  rw [e]
  exact totalDegree_le_two_aux _ _ _ _ _ _

/-- The coefficient vector `k ↦ coeff μ (H k)`. -/
noncomputable def cvec (H : Fin N → MvPolynomial (Fin 2) K) (μ : Fin 2 →₀ ℕ) : Fin N → K :=
  fun k => (H k).coeff μ

theorem cvec_r0_0 : cvec (rowPoly D 0) 0 = D (single 0 1 1) := by
  funext k
  simp [cvec, rowPoly_zero, sub_mul, coeff_C_mul, coeff_C, coeff_X, coeff_X_pow,
    coeff_X_mul', Finsupp.ext_iff, Finsupp.single_apply]

theorem cvec_r0_x : cvec (rowPoly D 0) (Finsupp.single 0 1) =
    D (single 1 1 1) - D (single 0 0 1) := by
  funext k
  simp [cvec, rowPoly_zero, sub_mul, coeff_C_mul, coeff_C, coeff_X, coeff_X_pow,
    coeff_X_mul', Finsupp.ext_iff, Fin.forall_fin_two, Finsupp.single_apply]

theorem cvec_r0_y : cvec (rowPoly D 0) (Finsupp.single 1 1) = D (single 2 1 1) := by
  funext k
  simp [cvec, rowPoly_zero, sub_mul, coeff_C_mul, coeff_C, coeff_X, coeff_X_pow,
    coeff_X_mul', Finsupp.ext_iff, Fin.forall_fin_two, Finsupp.single_apply]

theorem cvec_r0_xx : cvec (rowPoly D 0) (Finsupp.single 0 2) = -D (single 1 0 1) := by
  funext k
  simp [cvec, rowPoly_zero, sub_mul, coeff_C_mul, coeff_C, coeff_X, coeff_X_pow,
    coeff_X_mul', Finsupp.ext_iff, Fin.forall_fin_two, Finsupp.single_apply]

theorem cvec_r0_xy : cvec (rowPoly D 0) (Finsupp.single 0 1 + Finsupp.single 1 1) =
    -D (single 2 0 1) := by
  funext k
  simp [cvec, rowPoly_zero, sub_mul, coeff_C_mul, coeff_C, coeff_X, coeff_X_pow,
    Finsupp.ext_iff, Fin.forall_fin_two, Finsupp.single_apply]

theorem cvec_r1_0 : cvec (rowPoly D 1) 0 = D (single 0 2 1) := by
  funext k
  simp [cvec, rowPoly_one, sub_mul, coeff_C_mul, coeff_C, coeff_X, coeff_X_pow,
    coeff_X_mul', Finsupp.ext_iff, Finsupp.single_apply]

theorem cvec_r1_y : cvec (rowPoly D 1) (Finsupp.single 1 1) =
    D (single 2 2 1) - D (single 0 0 1) := by
  funext k
  simp [cvec, rowPoly_one, sub_mul, coeff_C_mul, coeff_C, coeff_X, coeff_X_pow,
    coeff_X_mul', Finsupp.ext_iff, Fin.forall_fin_two, Finsupp.single_apply]

theorem cvec_r1_x : cvec (rowPoly D 1) (Finsupp.single 0 1) = D (single 1 2 1) := by
  funext k
  simp [cvec, rowPoly_one, sub_mul, coeff_C_mul, coeff_C, coeff_X, coeff_X_pow,
    coeff_X_mul', Finsupp.ext_iff, Fin.forall_fin_two, Finsupp.single_apply]

/-- **Astra §3.1, `Q₀` from the coefficients.** If all coefficient vectors of the row of `D`
lie in `T`, then `D(ker tr) ⊆ T`. -/
theorem sl_mem_of_cvec (T : Submodule K (Fin N → K)) (h : ∀ j μ, cvec (rowPoly D j) μ ∈ T)
    (ω : Matrix (Fin 3) (Fin 3) K) (hω : trace ω = 0) : D ω ∈ T := by
  refine sl_mem D T ?_ ?_ ?_ ?_ ?_ ?_ ?_ ?_ ω hω
  · rw [← cvec_r0_0]; exact h 0 0
  · rw [← cvec_r1_0]; exact h 1 0
  · have := T.neg_mem (h 0 (Finsupp.single 0 2))
    rwa [cvec_r0_xx, neg_neg] at this
  · rw [← cvec_r1_x]; exact h 1 _
  · have := T.neg_mem (h 0 (Finsupp.single 0 1 + Finsupp.single 1 1))
    rwa [cvec_r0_xy, neg_neg] at this
  · rw [← cvec_r0_y]; exact h 0 _
  · rw [← cvec_r0_x]; exact h 0 _
  · rw [← cvec_r1_y]; exact h 1 _

theorem rowPoly_sub_smul (D' : Matrix (Fin 3) (Fin 3) K →ₗ[K] (Fin N → K)) (c : K) (j : Fin 2)
    (k : Fin N) : rowPoly (D - c • D') j k = rowPoly D j k - C c * rowPoly D' j k := by
  simp only [rowPoly, LinearMap.sub_apply, LinearMap.smul_apply, Pi.sub_apply, Pi.smul_apply,
    smul_eq_mul, map_sub, map_mul, Finset.mul_sum, ← Finset.sum_sub_distrib, algebraMap_eq]
  refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
  ring

/-- Proportional rows give proportional maps on `ker tr`. -/
theorem sl_eq_of_cvec (D' : Matrix (Fin 3) (Fin 3) K →ₗ[K] (Fin N → K)) (c : K)
    (h : ∀ j μ, cvec (rowPoly D j) μ = c • cvec (rowPoly D' j) μ)
    (ω : Matrix (Fin 3) (Fin 3) K) (hω : trace ω = 0) : D ω = c • D' ω := by
  have key := sl_mem_of_cvec (D - c • D') ⊥ (fun j μ => by
    rw [Submodule.mem_bot]
    funext k
    have := congrFun (h j μ) k
    simp only [cvec, Pi.smul_apply, smul_eq_mul] at this
    simp only [cvec, rowPoly_sub_smul, coeff_sub, coeff_C_mul, this, sub_self, Pi.zero_apply])
    ω hω
  rw [Submodule.mem_bot, LinearMap.sub_apply, LinearMap.smul_apply, sub_eq_zero] at key
  exact key

end Rows

/-! ## 4. Degree `≤ 1` (Astra §3.2) -/

section Low

variable {K : Type u} [Field K]

theorem sum_le_of_coeff_ne_zero {p : MvPolynomial (Fin 2) K} {μ : Fin 2 →₀ ℕ}
    (h : p.coeff μ ≠ 0) : μ 0 + μ 1 ≤ p.totalDegree := by
  have := le_totalDegree (mem_support_iff.2 h)
  rwa [Finsupp.sum_fintype _ _ (fun _ => rfl), Fin.sum_univ_two] at this

theorem coeff_eq_zero_of_le_one {p : MvPolynomial (Fin 2) K} (hp : p.totalDegree ≤ 1)
    {μ : Fin 2 →₀ ℕ} (hμ : 2 ≤ μ 0 + μ 1) : p.coeff μ = 0 := by
  by_contra h
  have := sum_le_of_coeff_ne_zero h
  omega

theorem mon_cases {p : MvPolynomial (Fin 2) K} (hp : p.totalDegree ≤ 1) (μ : Fin 2 →₀ ℕ)
    (h : p.coeff μ ≠ 0) :
    μ = 0 ∨ μ = Finsupp.single 0 1 ∨ μ = Finsupp.single 1 1 := by
  have := sum_le_of_coeff_ne_zero h
  rcases (show (μ 0 = 0 ∧ μ 1 = 0) ∨ (μ 0 = 1 ∧ μ 1 = 0) ∨ (μ 0 = 0 ∧ μ 1 = 1) by omega)
    with h' | h' | h'
  · exact Or.inl (Finsupp.ext (Fin.forall_fin_two.2 ⟨by simp [h'], by simp [h']⟩))
  · exact Or.inr (Or.inl (Finsupp.ext (Fin.forall_fin_two.2 ⟨by simp [h'], by simp [h']⟩)))
  · exact Or.inr (Or.inr (Finsupp.ext (Fin.forall_fin_two.2 ⟨by simp [h'], by simp [h']⟩)))

theorem coeff_cross_yy (G0 G1 : MvPolynomial (Fin 2) K) :
    (X 0 * G1 - X 1 * G0).coeff (Finsupp.single 1 2) = -G0.coeff (Finsupp.single 1 1) := by
  classical
  simp [coeff_X_mul', ← Finsupp.single_tsub]

theorem coeff_cross_xx (G0 G1 : MvPolynomial (Fin 2) K) :
    (X 0 * G1 - X 1 * G0).coeff (Finsupp.single 0 2) = G1.coeff (Finsupp.single 0 1) := by
  classical
  simp [coeff_X_mul', ← Finsupp.single_tsub]

theorem coeff_cross_xy (G0 G1 : MvPolynomial (Fin 2) K) :
    (X 0 * G1 - X 1 * G0).coeff (Finsupp.single 0 1 + Finsupp.single 1 1) =
      G1.coeff (Finsupp.single 1 1) - G0.coeff (Finsupp.single 0 1) := by
  classical
  simp [coeff_X_mul']

/-- **Astra §3.2, degree one.** If `G = (G₁, G₂)` has degree `≤ 1` and `z₁ G₂ − z₂ G₁` has
degree `≤ 1`, then `G = (a + b z₁, c + b z₂)`: all coefficients of `G` lie in a space of
dimension `≤ 3` (the skew matrix of Astra §3.2). -/
theorem span_low_degree {N : ℕ} (G0 G1 : Fin N → MvPolynomial (Fin 2) K)
    (h0 : ∀ k, (G0 k).totalDegree ≤ 1) (h1 : ∀ k, (G1 k).totalDegree ≤ 1)
    (hc : ∀ k, (X 0 * G1 k - X 1 * G0 k).totalDegree ≤ 1) :
    ∃ T : Submodule K (Fin N → K), finrank K T ≤ 3 ∧ (∀ μ, cvec G0 μ ∈ T) ∧
      ∀ μ, cvec G1 μ ∈ T := by
  classical
  set v : Fin 3 → (Fin N → K) := ![cvec G0 0, cvec G0 (Finsupp.single 0 1), cvec G1 0] with hv
  set T := Submodule.span K (Set.range v) with hT
  have hTd : finrank K T ≤ 3 := by
    have := finrank_range_le_card (R := K) v
    rwa [Set.finrank, Fintype.card_fin] at this
  have ha : cvec G0 0 ∈ T := Submodule.subset_span ⟨0, rfl⟩
  have hb : cvec G0 (Finsupp.single 0 1) ∈ T := Submodule.subset_span ⟨1, rfl⟩
  have hcc : cvec G1 0 ∈ T := Submodule.subset_span ⟨2, rfl⟩
  have hb2 : cvec G0 (Finsupp.single 1 1) = 0 := funext fun k => by
    have := coeff_eq_zero_of_le_one (hc k) (μ := Finsupp.single 1 2) (by simp)
    rw [coeff_cross_yy, neg_eq_zero] at this
    exact this
  have he1 : cvec G1 (Finsupp.single 0 1) = 0 := funext fun k => by
    have := coeff_eq_zero_of_le_one (hc k) (μ := Finsupp.single 0 2) (by simp)
    rw [coeff_cross_xx] at this
    exact this
  have he2 : cvec G1 (Finsupp.single 1 1) = cvec G0 (Finsupp.single 0 1) := funext fun k => by
    have := coeff_eq_zero_of_le_one (hc k) (μ := Finsupp.single 0 1 + Finsupp.single 1 1)
      (by simp)
    rw [coeff_cross_xy, sub_eq_zero] at this
    exact this
  have hzero : ∀ (G : Fin N → MvPolynomial (Fin 2) K), (∀ k, (G k).totalDegree ≤ 1) →
      ∀ μ, μ ≠ 0 → μ ≠ Finsupp.single 0 1 → μ ≠ Finsupp.single 1 1 → cvec G μ = 0 := by
    intro G hG μ e0 e1 e2
    funext k
    by_contra h
    rcases mon_cases (hG k) μ h with h' | h' | h' <;> contradiction
  refine ⟨T, hTd, fun μ => ?_, fun μ => ?_⟩
  · by_cases e0 : μ = 0
    · rw [e0]; exact ha
    by_cases e1 : μ = Finsupp.single 0 1
    · rw [e1]; exact hb
    by_cases e2 : μ = Finsupp.single 1 1
    · rw [e2, hb2]; exact T.zero_mem
    rw [hzero G0 h0 μ e0 e1 e2]; exact T.zero_mem
  · by_cases e0 : μ = 0
    · rw [e0]; exact hcc
    by_cases e1 : μ = Finsupp.single 0 1
    · rw [e1, he1]; exact T.zero_mem
    by_cases e2 : μ = Finsupp.single 1 1
    · rw [e2, he2]; exact hb
    rw [hzero G1 h1 μ e0 e1 e2]; exact T.zero_mem

/-- Coefficients of `f · H` lie in the span of the coefficients of `H`. -/
theorem cvec_mul_mem {N : ℕ} (T : Submodule K (Fin N → K)) (f : MvPolynomial (Fin 2) K)
    (H : Fin N → MvPolynomial (Fin 2) K) (hH : ∀ μ, cvec H μ ∈ T) (μ : Fin 2 →₀ ℕ) :
    cvec (fun k => f * H k) μ ∈ T := by
  classical
  have e : cvec (fun k => f * H k) μ =
      ∑ p ∈ Finset.antidiagonal μ, f.coeff p.1 • cvec H p.2 := by
    funext k
    simp [cvec, coeff_mul, Finset.sum_apply]
  rw [e]
  exact T.sum_mem fun p _ => T.smul_mem _ (hH p.2)

end Low

/-! ## 5. The dichotomy and the end theorem -/

/-- **Astra §3.1–3.2: `RowsDichotomy K` for every field `K`.** -/
theorem rowsDichotomy (K : Type u) [Field K] : RowsDichotomy K := by
  classical
  intro m r alg N π hrk
  let D : Fin r → (Matrix (Fin 3) (Fin 3) K →ₗ[K] (Fin N → K)) := fun t => π ∘ₗ phi alg t
  let g : Fin r → Fin 2 × Fin N → MvPolynomial (Fin 2) K :=
    fun t jk => rowPoly (D t) jk.1 jk.2
  have hmin : ∀ t s α β, g t α * g s β = g t β * g s α := by
    intro t s α β
    have h := minors_of_rank_le_one _ hrk t s α β
    simp only [Matrix.map_apply] at h
    rw [← map_mul, ← map_mul] at h
    exact IsFractionRing.injective _ (FractionRing (MvPolynomial (Fin 2) K)) h
  have hQ : ∀ T : Submodule K (Fin N → K), (∀ t ω, trace ω = 0 → D t ω ∈ T) →
      Q0sl alg π ≤ T := by
    intro T hT
    rw [Q0sl, Submodule.span_le]
    rintro q ⟨t, ω, hω, rfl⟩
    exact hT t ω hω
  by_cases hz : ∀ t α, g t α = 0
  · right
    have hle : Q0sl alg π ≤ ⊥ := hQ ⊥ fun t ω hω => sl_mem_of_cvec (D t) ⊥ (fun j μ => by
      rw [Submodule.mem_bot]
      funext k
      have : rowPoly (D t) j k = 0 := hz t (j, k)
      simp [cvec, this]) ω hω
    rw [le_bot_iff] at hle
    rw [hle, finrank_bot]
    norm_num
  push Not at hz
  obtain ⟨r', β, hβ⟩ := hz
  obtain ⟨G, -, hf⟩ := exists_common_factor g r' ⟨β, hβ⟩ (fun x α β => hmin x r' α β)
  choose f hf using hf
  by_cases hconst : ∀ x, (f x).totalDegree = 0
  · left
    have hC : ∀ x, f x = C ((f x).coeff 0) := fun x => totalDegree_eq_zero_iff_eq_C.1 (hconst x)
    let c : Fin r → K := fun x => (f x).coeff 0
    have hcr : c r' ≠ 0 := by
      intro h0
      apply hβ
      rw [hf r' β, hC r']
      change C (c r') * G β = 0
      rw [h0, map_zero, zero_mul]
    have hrel : ∀ x α, g x α = C (c x / c r') * g r' α := by
      intro x α
      rw [hf x α, hf r' α, hC x, hC r', ← mul_assoc, ← map_mul, div_mul_cancel₀ _ hcr]
    refine ⟨r', fun x => c x / c r', fun x => D x ω₀ - (c x / c r') • D r' ω₀, fun x ω => ?_⟩
    have hsl : ∀ ω', trace ω' = 0 → D x ω' = (c x / c r') • D r' ω' :=
      sl_eq_of_cvec (D x) (D r') _ fun j μ => by
        funext k
        have := hrel x (j, k)
        simp only [cvec, Pi.smul_apply, smul_eq_mul]
        change (g x (j, k)).coeff μ = c x / c r' * (g r' (j, k)).coeff μ
        rw [this, coeff_C_mul]
    have h := hsl (ω - trace ω • ω₀)
      (by rw [trace_sub, trace_smul, trace_ω₀, smul_eq_mul, mul_one, sub_self])
    rw [map_sub, map_sub, map_smul, map_smul] at h
    change D x ω = (c x / c r') • D r' ω + trace ω • (D x ω₀ - (c x / c r') • D r' ω₀)
    linear_combination (norm := module) h
  · right
    push Not at hconst
    obtain ⟨x, hx⟩ := hconst
    have hfx : f x ≠ 0 := by
      rintro h
      rw [h, totalDegree_zero] at hx
      exact hx rfl
    have hdeg : ∀ p : MvPolynomial (Fin 2) K, (f x * p).totalDegree ≤ 2 → p.totalDegree ≤ 1 := by
      intro p hp
      by_cases hp0 : p = 0
      · rw [hp0, totalDegree_zero]; norm_num
      rw [totalDegree_mul_of_isDomain hfx hp0] at hp
      omega
    have h0 : ∀ k, (G (0, k)).totalDegree ≤ 1 := fun k => hdeg _ (by
      rw [← hf x (0, k)]; exact totalDegree_rowPoly _ _ _)
    have h1 : ∀ k, (G (1, k)).totalDegree ≤ 1 := fun k => hdeg _ (by
      rw [← hf x (1, k)]; exact totalDegree_rowPoly _ _ _)
    have hc : ∀ k, (X 0 * G (1, k) - X 1 * G (0, k)).totalDegree ≤ 1 := fun k => hdeg _ (by
      have e : f x * (X 0 * G (1, k) - X 1 * G (0, k)) =
          X 0 * rowPoly (D x) 1 k - X 1 * rowPoly (D x) 0 k := by
        change _ = X 0 * g x (1, k) - X 1 * g x (0, k)
        rw [hf x (1, k), hf x (0, k)]
        ring
      rw [e]
      exact totalDegree_cross _ _)
    obtain ⟨T, hT, hT0, hT1⟩ :=
      span_low_degree (fun k => G (0, k)) (fun k => G (1, k)) h0 h1 hc
    have hle : Q0sl alg π ≤ T := hQ T fun t ω hω => sl_mem_of_cvec (D t) T (fun j μ => by
      have e : rowPoly (D t) j = fun k => f t * G (j, k) := funext fun k => hf t (j, k)
      rw [e]
      refine cvec_mul_mem T (f t) _ ?_ μ
      fin_cases j
      · exact hT0
      · exact hT1) ω hω
    exact (Submodule.finrank_mono hle).trans hT

/-- **`6m + 2 ≤ R_K(⟨3,3,m⟩)` for `m ≥ 5`**, without hypothesis. -/
theorem three_three_rank_ge_five (K : Type u) [Field K] (m : ℕ) (hm : 5 ≤ m) :
    6 * m + 2 ≤ tensorRank K 3 3 m :=
  three_three_rank_ge_five_of_dichotomy K (rowsDichotomy K) m hm


end ThreeThree
end YangBounds
