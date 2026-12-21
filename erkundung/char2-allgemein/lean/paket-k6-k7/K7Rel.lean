module

public import YangBounds.K6Direct

@[expose] public section

/-! # K7 R1: two relations, `RestA10'` and `50 ≤ R_{F₂}(⟨3,2,10⟩)`

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source: `erkundung/a10-a12/fable-beweisarchitektur.md`, §5, Lemma R1 (`b ≥ 2`).

Let `φ : F₂^Ω → ⊕_{P,c} G_{P,c}` send a term to its three right values in their slots (`psi`
of `A10Lower.lean` for `T = Ω`), `Λ = ker φ`, `X′ = Σ_{P,c} G_{P,c}` (the range of the summation
`σ`). The image of `φ` lies in `ker σ`, so `dim Λ ≥ |Ω| − Σ dim G_{P,c} + dim X′`. `PointS1` for
`U′ = X′` and `G′ = G` gives `Σ dim G_{P,c} ≤ 2 dim X′ − 1`, hence
`dim Λ ≥ |Ω| + 1 − dim X′ ≥ 12 − 10 = 2` (`two_le_finrank_ker_psi`). This is Fable's bound
`b ≥ 2 + l` with the lower bound for `dim(V₀ ∩ F₂³ ⊗ X′)` replaced by S1. Two different nonzero
elements of `Λ` are two different nonempty relations (`ten_two_relations`).

With `ten_pointS1` (`K6Direct.lean`) this is `RestA10'` for every algorithm of length 49
(`ten_restA10'`), and `ten_rank_of_rest'` (`K7Lines.lean`) gives
**`50 ≤ tensorRank (ZMod 2) 3 2 10`** (`ten_rank_ge_50`). -/

namespace YangBounds.A10

open Finset Module

section Rel

variable {Ω X : Type*} [DecidableEq Ω] [AddCommGroup X] [Module (ZMod 2) X]
  {fr : Ω → Fin 3 → Fin 8} {R : Ω → Fin 3 → X} {T : Finset Ω}

/-- The terms of `T` on which `x` is one. -/
def relOf (T : Finset Ω) (x : ↥T → ZMod 2) : Finset Ω :=
  T.filter fun t => if h : t ∈ T then x ⟨t, h⟩ = 1 else False

theorem mem_relOf {x : ↥T → ZMod 2} {t : Ω} : t ∈ relOf T x ↔ ∃ h : t ∈ T, x ⟨t, h⟩ = 1 := by
  unfold relOf
  constructor
  · intro ht
    obtain ⟨h1, h2⟩ := mem_filter.mp ht
    rw [dite_cond_eq_true (eq_true h1)] at h2
    exact ⟨h1, h2⟩
  · rintro ⟨h1, h2⟩
    exact mem_filter.mpr ⟨h1, by rw [dite_cond_eq_true (eq_true h1)]; exact h2⟩

/-- An element of `ker φ` is a relation. -/
theorem isRel_relOf {x : ↥T → ZMod 2} (hx : x ∈ LinearMap.ker (psi fr R T)) :
    IsRel fr R (relOf T x) := by
  classical
  rw [LinearMap.mem_ker] at hx
  intro P c
  have := congrArg (fun w : Wsum fr R T => (w (P, c) : X)) hx
  simp only [psi_apply, phi_coe, Pi.zero_apply, ZeroMemClass.coe_zero] at this
  rw [← this]
  have d : ∀ a : ZMod 2, a = 0 ∨ a = 1 := by decide
  unfold relOf
  rw [sum_filter, sum_filter, ← sum_coe_sort T]
  refine sum_congr rfl fun t _ => ?_
  by_cases hP : fr t.1 c = P
  · rcases d (x t) with h | h <;> simp [hP, h, t.2]
  · simp [hP]

theorem relOf_nonempty {x : ↥T → ZMod 2} (hx : x ≠ 0) : (relOf T x).Nonempty := by
  obtain ⟨t, ht⟩ := Function.ne_iff.mp hx
  have h1 : x t = 1 := by
    have : ∀ a : ZMod 2, a ≠ 0 → a = 1 := by decide
    exact this _ ht
  exact ⟨t.1, mem_relOf.mpr ⟨t.2, h1⟩⟩

theorem relOf_injective {x y : ↥T → ZMod 2} (h : relOf T x = relOf T y) : x = y := by
  funext t
  have d : ∀ a : ZMod 2, a = 0 ∨ a = 1 := by decide
  have hx : x t = 1 ↔ y t = 1 := by
    have := congrArg (fun S => t.1 ∈ S) h
    simp only [mem_relOf, eq_iff_iff] at this
    exact ⟨fun h1 => (this.mp ⟨t.2, h1⟩).2, fun h1 => (this.mpr ⟨t.2, h1⟩).2⟩
  rcases d (x t) with h0 | h1
  · rcases d (y t) with h0' | h1'
    · rw [h0, h0']
    · exact absurd (hx.mpr h1') (by rw [h0]; decide)
  · rw [h1, hx.mp h1]

/-- A subspace of dimension at least two has two different nonzero vectors. -/
theorem exists_two_ne {V : Type*} [AddCommGroup V] [Module (ZMod 2) V]
    [FiniteDimensional (ZMod 2) V] (M : Submodule (ZMod 2) V) (h : 2 ≤ finrank (ZMod 2) M) :
    ∃ x ∈ M, ∃ y ∈ M, x ≠ 0 ∧ y ≠ 0 ∧ x ≠ y := by
  have hM : M ≠ ⊥ := by
    intro h0; rw [h0, finrank_bot] at h; omega
  obtain ⟨x, hx, hx0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hM
  have hlt : (ZMod 2) ∙ x < M := by
    refine lt_of_le_of_ne ((Submodule.span_singleton_le_iff_mem _ _).mpr hx) fun he => ?_
    have := finrank_span_singleton (K := ZMod 2) hx0
    rw [he] at this
    omega
  obtain ⟨y, hy, hyx⟩ := IsConcreteLE.exists_of_lt hlt
  refine ⟨x, hx, y, hy, hx0, fun h0 => hyx (h0 ▸ zero_mem _), fun he => hyx ?_⟩
  rw [← he]
  exact Submodule.mem_span_singleton_self x

/-- **Lemma R1** (`b ≥ 2`) from `PointS1`, for `|Ω| ≥ dim X + 1`. -/
theorem two_le_finrank_ker_psi [Fintype Ω] [FiniteDimensional (ZMod 2) X]
    (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) (hRne : ∀ t c, R t c ≠ 0) (t₀ : Ω)
    (hPS : PointS1 fr R) (hcard : finrank (ZMod 2) X + 1 ≤ Fintype.card Ω) :
    2 ≤ finrank (ZMod 2) (LinearMap.ker (psi fr R univ)) := by
  classical
  set σ := sigma fr R (univ : Finset Ω)
  have hG : ∀ g, Gloc fr R univ g ≤ LinearMap.range σ ⊓ Gsp fr R g.1 g.2 := by
    intro g
    apply le_inf
    · intro x hx
      refine ⟨Pi.single g ⟨x, hx⟩, ?_⟩
      rw [sigma_apply, sum_eq_single g]
      · simp
      · intro g' _ hg'
        simp [hg']
      · simp
    · apply Submodule.span_mono
      rintro _ ⟨t, -, hf, rfl⟩
      exact ⟨t, hf, rfl⟩
  have hU : LinearMap.range σ ≠ ⊥ := by
    intro h
    have hmem : R t₀ 0 ∈ LinearMap.range σ :=
      (hG (fr t₀ 0, 0) (mem_Gloc fr R (T := univ) (mem_univ t₀) 0)).1
    rw [h, Submodule.mem_bot] at hmem
    exact hRne t₀ 0 hmem
  have hb := hPS _ hU _ hG
  have hpsi : LinearMap.range (psi fr R univ) ≤ LinearMap.ker σ := by
    rintro _ ⟨x, rfl⟩
    rw [LinearMap.mem_ker]
    simp only [σ, psi, LinearMap.sum_apply, LinearMap.smulRight_apply, map_sum, map_smul,
      sigma_phi hRsum, smul_zero, sum_const_zero]
  have h2 := Submodule.finrank_mono hpsi
  have h3 := LinearMap.finrank_range_add_finrank_ker σ
  have h4 := LinearMap.finrank_range_add_finrank_ker (psi fr R univ)
  have h7 : finrank (ZMod 2) (↥(univ : Finset Ω) → ZMod 2) = Fintype.card Ω := by
    rw [Module.finrank_fintype_fun_eq_card, Fintype.card_coe, card_univ]
  have hX := Submodule.finrank_le (LinearMap.range σ)
  rw [finrank_Wsum] at h3
  omega

end Rel

/-- **K7 R1 at `m = 10`**: every algorithm of length 49 for `⟨3,2,10⟩` over `ZMod 2` has two
different nonempty relations among its rank-two terms. -/
theorem ten_two_relations (alg : BilinearAlgorithm (ZMod 2) 3 2 10 49) :
    ∃ T₁ T₂ : Finset (OmegaT alg), IsRel (frameOf alg) (rval alg) T₁ ∧
      IsRel (frameOf alg) (rval alg) T₂ ∧ T₁.Nonempty ∧ T₂.Nonempty ∧ T₁ ≠ T₂ := by
  obtain ⟨h11, hrne⟩ := ten_omega_rval alg
  have hpos : 0 < Fintype.card (OmegaT alg) := by omega
  obtain ⟨t₀⟩ := Fintype.card_pos_iff.mp hpos
  have hb := two_le_finrank_ker_psi (rightVal_sum alg) hrne t₀ (ten_pointS1 alg)
    (by rw [h11, Module.finrank_fintype_fun_eq_card, Fintype.card_fin])
  obtain ⟨x, hx, y, hy, hx0, hy0, hxy⟩ := exists_two_ne _ hb
  exact ⟨relOf univ x, relOf univ y, isRel_relOf hx, isRel_relOf hy, relOf_nonempty hx0,
    relOf_nonempty hy0, fun h => hxy (relOf_injective h)⟩

/-- **`RestA10'` for every algorithm of length 49** (Fable's K6 and K7 R1 at `m = 10`). -/
theorem ten_restA10' (alg : BilinearAlgorithm (ZMod 2) 3 2 10 49) : RestA10' alg :=
  ⟨ten_pointS1 alg, ten_two_relations alg⟩

/-- **`50 ≤ R_{F₂}(⟨3,2,10⟩)`**, without additional hypotheses. -/
theorem ten_rank_ge_50 : 50 ≤ tensorRank (ZMod 2) 3 2 10 :=
  ten_rank_of_rest' ten_restA10'

end YangBounds.A10
