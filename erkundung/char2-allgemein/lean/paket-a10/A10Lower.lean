module

public import YangBounds.A10Tail

@[expose] public section

/-! # Fable's lower bound in Lemma R3 for `T' = T`, from S1 with point directness

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source: `erkundung/a10-a12/fable-beweisarchitektur.md`, §5, proof of Lemma R3, first two
bullets ("Untere Schranke" and "S1 mit Punktdirektheit"), for `T' = T`; the precision in
`antigravity-gegenlesung-beweisarchitektur.md`, Teil 1, item 4.

For a point `P` and a colour `c` let `G_{P,c}` be the span of the right values `R t c` of all
terms `t` with point `P` at colour `c` (Fable's `G_{P,c}`, here over all of `Ω`).

**Hypothesis `PointS1`.** For every subspace `U' ≠ 0` of `X` and every family of subspaces
`G'_{P,c} ≤ G_{P,c} ∩ U'`: `Σ_{P,c} dim G'_{P,c} ≤ 2 dim U' − 1`. In Fable's chain this is S1
(Lemma S with `R_{F₂}(⟨3,2,k⟩) ≥ 5k` for `k < m`) combined with the point directness of
`Σ_{P,c} P ⊗ G_{P,c}` (`e_c = 0`, Lemma P and P1): the sum `Σ_P P ⊗ G'_{P,c}` is direct and lies
in `D_c ∩ (F₂³ ⊗ U')`.

**Result.** `card_le_finrank_of_minRel`: under `PointS1`, every minimal relation `T` satisfies
`|T| ≤ dim span {R t c : t ∈ T}` (hypothesis (S) of `A10Tail.lean`). The proof is Fable's: the
vectors `φ(t)` (the three right values of `t` in their slots) lie in the kernel of the summation
`⊕ G'_{P,c} → U'` and span a space of dimension `|T| − 1`, because a minimal relation contains no
other relation. Hence `Σ dim G' − dim U' ≥ |T| − 1`.

`no_two_relations_of_pointS1` is `no_two_relations` with `PointS1` in place of (S). -/

namespace YangBounds.A10

open Finset Module

section Lower

variable {Ω X : Type*} [DecidableEq Ω] [AddCommGroup X] [Module (ZMod 2) X]
  (fr : Ω → Fin 3 → Fin 8) (R : Ω → Fin 3 → X)

/-- `G_{P,c}`: the span of the right values at point `P` and colour `c`. -/
def Gsp (P : Fin 8) (c : Fin 3) : Submodule (ZMod 2) X :=
  Submodule.span (ZMod 2) {x | ∃ t, fr t c = P ∧ R t c = x}

/-- S1 with point directness, in the form used by Lemma R3. -/
def PointS1 [FiniteDimensional (ZMod 2) X] : Prop :=
  ∀ U : Submodule (ZMod 2) X, U ≠ ⊥ → ∀ G' : Fin 8 × Fin 3 → Submodule (ZMod 2) X,
    (∀ g, G' g ≤ U ⊓ Gsp fr R g.1 g.2) → ∑ g, finrank (ZMod 2) (G' g) + 1 ≤
      2 * finrank (ZMod 2) U

variable {fr R}

section Fixed

variable (fr R) (T : Finset Ω)

/-- `G'_{P,c}`: the span of the right values of the terms of `T` at `(P, c)`. -/
def Gloc (g : Fin 8 × Fin 3) : Submodule (ZMod 2) X :=
  Submodule.span (ZMod 2) {x | ∃ t ∈ T, fr t g.2 = g.1 ∧ R t g.2 = x}

/-- The external direct sum `⊕ G'_{P,c}`. -/
abbrev Wsum := ∀ g : Fin 8 × Fin 3, ↥(Gloc fr R T g)

/-- The summation `⊕ G'_{P,c} → X`. -/
noncomputable def sigma : Wsum fr R T →ₗ[ZMod 2] X :=
  ∑ g, (Gloc fr R T g).subtype ∘ₗ LinearMap.proj g

theorem mem_Gloc {t : Ω} (ht : t ∈ T) (c : Fin 3) :
    R t c ∈ Gloc fr R T (fr t c, c) :=
  Submodule.subset_span ⟨t, ht, rfl, rfl⟩

/-- The three right values of `t` in their slots. -/
noncomputable def phi (t : ↥T) : Wsum fr R T := fun g =>
  if h : fr t.1 g.2 = g.1 then ⟨R t.1 g.2, Submodule.subset_span ⟨t.1, t.2, h, rfl⟩⟩ else 0

/-- `x ↦ Σ_t x_t φ(t)`. -/
noncomputable def psi : (↥T → ZMod 2) →ₗ[ZMod 2] Wsum fr R T :=
  ∑ t, (LinearMap.proj t : (↥T → ZMod 2) →ₗ[ZMod 2] ZMod 2).smulRight (phi fr R T t)

end Fixed

variable {T : Finset Ω}

theorem sigma_apply (w : Wsum fr R T) : sigma fr R T w = ∑ g, (w g : X) := by
  simp [sigma]

theorem psi_apply (x : ↥T → ZMod 2) (g : Fin 8 × Fin 3) :
    ((psi fr R T x) g : X) = ∑ t : ↥T, x t • ((phi fr R T t) g : X) := by
  simp [psi]

theorem phi_coe (t : ↥T) (g : Fin 8 × Fin 3) :
    ((phi fr R T t) g : X) = if fr t.1 g.2 = g.1 then R t.1 g.2 else 0 := by
  unfold phi
  split_ifs <;> rfl

theorem sigma_phi (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) (t : ↥T) :
    sigma fr R T (phi fr R T t) = 0 := by
  rw [sigma_apply, Fintype.sum_prod_type, sum_comm]
  simp_rw [phi_coe]
  have : ∀ c : Fin 3, ∑ P : Fin 8, (if fr t.1 c = P then R t.1 c else 0) = R t.1 c := by
    intro c
    rw [sum_ite_eq]
    simp
  simp_rw [this]
  rw [Fin.sum_univ_three]
  exact hRsum t.1

/-- The kernel of `ψ` consists of the constants. -/
theorem ker_psi_le (hmin : IsMinRel fr R T) :
    LinearMap.ker (psi fr R T) ≤ Submodule.span (ZMod 2) {fun _ => (1 : ZMod 2)} := by
  classical
  intro x hx
  rw [LinearMap.mem_ker] at hx
  let xe : Ω → ZMod 2 := fun t => if h : t ∈ T then x ⟨t, h⟩ else 0
  have hxe : ∀ t : ↥T, xe t.1 = x t := fun t => by simp [xe, t.2]
  have hcomp : ∀ (P : Fin 8) (c : Fin 3),
      ∑ t ∈ T.filter (fun t => fr t c = P), xe t • R t c = 0 := by
    intro P c
    have := congrArg (fun w : Wsum fr R T => (w (P, c) : X)) hx
    simp only [psi_apply, phi_coe, Pi.zero_apply, ZeroMemClass.coe_zero] at this
    have e : ∀ t : ↥T, (if fr t.1 c = P then xe t.1 • R t.1 c else 0) =
        x t • (if fr t.1 c = P then R t.1 c else 0) := by
      intro t
      rw [hxe]
      split_ifs <;> simp
    rw [sum_filter, ← sum_coe_sort T (fun t => if fr t c = P then xe t • R t c else 0)]
    simp_rw [e]
    exact this
  let T' := T.filter (fun t => xe t = 1)
  have hrel : IsRel fr R T' := by
    intro P c
    rw [← hcomp P c, filter_filter, sum_filter, sum_filter]
    refine sum_congr rfl fun t ht => ?_
    by_cases hP : fr t c = P
    · by_cases h1 : xe t = 1
      · simp [hP, h1]
      · have h0 := zmod_two_eq_zero_of_ne_one _ h1
        simp [hP, h0]
    · simp [hP]
  by_cases hne : T'.Nonempty
  · have hTT := hmin.2.2 T' (filter_subset _ _) hrel hne
    have hx1 : x = fun _ => 1 := by
      funext t
      have : t.1 ∈ T' := by rw [hTT]; exact t.2
      have := (mem_filter.mp this).2
      rwa [hxe] at this
    rw [hx1]
    exact Submodule.subset_span rfl
  · have hx0 : x = 0 := by
      funext t
      apply zmod_two_eq_zero_of_ne_one
      intro h1
      exact hne ⟨t.1, mem_filter.mpr ⟨t.2, by rw [hxe]; exact h1⟩⟩
    rw [hx0]
    exact zero_mem _

theorem finrank_Wsum [FiniteDimensional (ZMod 2) X] :
    finrank (ZMod 2) (Wsum fr R T) = ∑ g, finrank (ZMod 2) (Gloc fr R T g) :=
  Module.finrank_pi_fintype (ZMod 2)

/-- **Fable's lower bound:** `Σ dim G'_{P,c} ≥ dim U' + |T| − 1` for a minimal relation. -/
theorem lower_bound [FiniteDimensional (ZMod 2) X] (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0)
    (hmin : IsMinRel fr R T) :
    finrank (ZMod 2) (Submodule.span (ZMod 2) (values R T)) + T.card ≤
      ∑ g, finrank (ZMod 2) (Gloc fr R T g) + 1 := by
  classical
  -- the span of the values lies in the range of `σ`
  have hU : Submodule.span (ZMod 2) (values R T) ≤ LinearMap.range (sigma fr R T) := by
    rw [Submodule.span_le]
    rintro _ ⟨t, ht, c, rfl⟩
    refine ⟨Pi.single (fr t c, c) ⟨R t c, mem_Gloc fr R T ht c⟩, ?_⟩
    rw [sigma_apply]
    rw [sum_eq_single (fr t c, c)]
    · simp
    · intro g _ hg
      simp [hg]
    · simp
  -- `ψ` lands in the kernel of `σ`
  have hpsi : LinearMap.range (psi fr R T) ≤ LinearMap.ker (sigma fr R T) := by
    rintro _ ⟨x, rfl⟩
    rw [LinearMap.mem_ker]
    simp only [psi, LinearMap.sum_apply, LinearMap.smulRight_apply, map_sum, map_smul,
      sigma_phi hRsum, smul_zero, sum_const_zero]
  have h1 := Submodule.finrank_mono hU
  have h2 := Submodule.finrank_mono hpsi
  have h3 := LinearMap.finrank_range_add_finrank_ker (sigma fr R T)
  have h4 := LinearMap.finrank_range_add_finrank_ker (psi fr R T)
  have h5 := Submodule.finrank_mono (ker_psi_le hmin)
  have h6 : finrank (ZMod 2) (Submodule.span (ZMod 2) {fun _ : ↥T => (1 : ZMod 2)}) ≤ 1 :=
    (finrank_span_le_card ({fun _ => 1} : Set (↥T → ZMod 2))).trans (by simp)
  have h7 : finrank (ZMod 2) (↥T → ZMod 2) = T.card := by
    rw [Module.finrank_fintype_fun_eq_card, Fintype.card_coe]
  rw [finrank_Wsum] at h3
  omega

/-- **Fable's (S) for `T' = T`:** under `PointS1` a minimal relation has `|T| ≤ dim U'`. -/
theorem card_le_finrank_of_minRel [FiniteDimensional (ZMod 2) X]
    (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) (hRne : ∀ t c, R t c ≠ 0)
    (hPS : PointS1 fr R) (hmin : IsMinRel fr R T) :
    T.card ≤ finrank (ZMod 2) (Submodule.span (ZMod 2) (values R T)) := by
  obtain ⟨t0, ht0⟩ := hmin.2.1
  have hU : Submodule.span (ZMod 2) (values R T) ≠ ⊥ := by
    intro h
    have : R t0 0 ∈ Submodule.span (ZMod 2) (values R T) :=
      Submodule.subset_span ⟨t0, ht0, 0, rfl⟩
    rw [h, Submodule.mem_bot] at this
    exact hRne t0 0 this
  have hG : ∀ g, Gloc fr R T g ≤ Submodule.span (ZMod 2) (values R T) ⊓ Gsp fr R g.1 g.2 := by
    intro g
    apply le_inf
    · apply Submodule.span_mono
      rintro _ ⟨t, ht, -, rfl⟩
      exact ⟨t, ht, g.2, rfl⟩
    · apply Submodule.span_mono
      rintro _ ⟨t, -, hf, rfl⟩
      exact ⟨t, hf, rfl⟩
  have hup := hPS _ hU (Gloc fr R T) hG
  have hlow := lower_bound hRsum hmin
  omega

/-- `no_two_relations` with `PointS1` in place of (S). -/
theorem no_two_relations_of_pointS1 [Fintype Ω] [FiniteDimensional (ZMod 2) X]
    (hΩ : Fintype.card Ω ≤ 11) (hv : ∀ t, Valid (fr t))
    (hRsum : ∀ t, R t 0 + R t 1 + R t 2 = 0) (hRne : ∀ t c, R t c ≠ 0)
    (hL : ∀ T, IsMinRel fr R T → 6 ≤ (lines fr T).card) (hPS : PointS1 fr R)
    {T₁ T₂ : Finset Ω} (h₁ : IsRel fr R T₁) (h₂ : IsRel fr R T₂) (hn₁ : T₁.Nonempty)
    (hn₂ : T₂.Nonempty) (hne : T₁ ≠ T₂) : False :=
  no_two_relations hΩ hv hRsum hRne hL
    (fun _ hmin => card_le_finrank_of_minRel hRsum hRne hPS hmin) h₁ h₂ hn₁ hn₂ hne

end Lower

end YangBounds.A10
