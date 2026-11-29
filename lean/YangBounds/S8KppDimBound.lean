module

public import Mathlib.LinearAlgebra.Dimension.RankNullity
public import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
public import Mathlib.LinearAlgebra.Pi
public import Mathlib.Algebra.Algebra.Bilinear
public import Mathlib.Tactic.LinearCombination

@[expose] public section

/-!
# S8-01: the dimension bound (★) for `K″`

Task S8-01 (stage 8, round 1, role: formaliser). Statement in the wording of
`erkundung/s7-einschaetzung.md`, Section 6. Proof after `erkundung/s7-02-restfall-m12.md`,
Section 4.3, and `erkundung/s7-06-zaehlung-k2.md`, Section 2.

For `J ≤ K′ ≤ K^r` with `a₁ J ≤ K′` and `a₂ J ≤ K′` (products taken coordinatewise) and
`K″ = K′ + a₁ K′ + a₂ K′`:

  `dim K″ + 3 dim J ≤ 3 dim K′ + dim (J ∩ a₁⁻¹ J ∩ a₂⁻¹ J)`.

Proof. `σ : K′³ → K^r, (x₀, x₁, x₂) ↦ x₀ + a₁ x₁ + a₂ x₂` has image `K″`.
`κ : J³ → K′³, (h₀₁, h₀₂, h₁₂) ↦ (a₁ h₀₁ + a₂ h₀₂, −h₀₁ + a₂ h₁₂, −h₀₂ − a₁ h₁₂)` satisfies
`σ ∘ κ = 0`, so `range κ ≤ ker σ`. Its kernel consists of the triples `(a₂ g, −a₁ g, g)` with
`g ∈ J ∩ a₁⁻¹ J ∩ a₂⁻¹ J`; the third coordinate embeds it into that space. Rank–nullity for
`σ` and for `κ` gives the bound.
-/

namespace YangBounds
namespace S8

open Module

variable {K : Type*} [Field K] {r : ℕ}

/-- The map `σ : K′³ → K^r, (x₀, x₁, x₂) ↦ x₀ + a₁ x₁ + a₂ x₂`. -/
noncomputable def sigma (a₁ a₂ : Fin r → K) (Kp : Submodule K (Fin r → K)) :
    (Kp × Kp × Kp) →ₗ[K] (Fin r → K) :=
  Kp.subtype.comp (LinearMap.fst K Kp (Kp × Kp))
    + (LinearMap.mulLeft K a₁).comp
        (Kp.subtype.comp ((LinearMap.fst K Kp Kp).comp (LinearMap.snd K Kp (Kp × Kp))))
    + (LinearMap.mulLeft K a₂).comp
        (Kp.subtype.comp ((LinearMap.snd K Kp Kp).comp (LinearMap.snd K Kp (Kp × Kp))))

theorem sigma_apply (a₁ a₂ : Fin r → K) (Kp : Submodule K (Fin r → K)) (x : Kp × Kp × Kp) :
    sigma a₁ a₂ Kp x = (x.1 : Fin r → K) + a₁ * (x.2.1 : Fin r → K) + a₂ * (x.2.2 : Fin r → K) :=
  rfl

/-- The underlying map `J³ → K^r × K^r × K^r` of `κ`. -/
noncomputable def kappaRaw (a₁ a₂ : Fin r → K) (J : Submodule K (Fin r → K)) :
    (J × J × J) →ₗ[K] (Fin r → K) × (Fin r → K) × (Fin r → K) :=
  let p₁ : (J × J × J) →ₗ[K] (Fin r → K) := J.subtype.comp (LinearMap.fst K J (J × J))
  let p₂ : (J × J × J) →ₗ[K] (Fin r → K) :=
    J.subtype.comp ((LinearMap.fst K J J).comp (LinearMap.snd K J (J × J)))
  let p₃ : (J × J × J) →ₗ[K] (Fin r → K) :=
    J.subtype.comp ((LinearMap.snd K J J).comp (LinearMap.snd K J (J × J)))
  LinearMap.prod ((LinearMap.mulLeft K a₁).comp p₁ + (LinearMap.mulLeft K a₂).comp p₂)
    (LinearMap.prod ((LinearMap.mulLeft K a₂).comp p₃ - p₁)
      (-p₂ - (LinearMap.mulLeft K a₁).comp p₃))

theorem kappaRaw_apply (a₁ a₂ : Fin r → K) (J : Submodule K (Fin r → K)) (h : J × J × J) :
    kappaRaw a₁ a₂ J h =
      (a₁ * (h.1 : Fin r → K) + a₂ * (h.2.1 : Fin r → K),
        a₂ * (h.2.2 : Fin r → K) - (h.1 : Fin r → K),
        -(h.2.1 : Fin r → K) - a₁ * (h.2.2 : Fin r → K)) :=
  rfl

/-- `κ : J³ → K′³`, `(h₀₁, h₀₂, h₁₂) ↦ (a₁ h₀₁ + a₂ h₀₂, −h₀₁ + a₂ h₁₂, −h₀₂ − a₁ h₁₂)`. -/
noncomputable def kappa (a₁ a₂ : Fin r → K) (J Kp : Submodule K (Fin r → K)) (hJ : J ≤ Kp)
    (h₁ : J.map (LinearMap.mulLeft K a₁) ≤ Kp) (h₂ : J.map (LinearMap.mulLeft K a₂) ≤ Kp) :
    (J × J × J) →ₗ[K] (Kp × Kp × Kp) :=
  let m₁ : ∀ x ∈ J, a₁ * x ∈ Kp := fun x hx => h₁ ⟨x, hx, rfl⟩
  let m₂ : ∀ x ∈ J, a₂ * x ∈ Kp := fun x hx => h₂ ⟨x, hx, rfl⟩
  LinearMap.prod
    (((LinearMap.fst K _ _).comp (kappaRaw a₁ a₂ J)).codRestrict Kp fun h =>
      Kp.add_mem (m₁ _ h.1.2) (m₂ _ h.2.1.2))
    (LinearMap.prod
      (((LinearMap.fst K _ _).comp ((LinearMap.snd K _ _).comp (kappaRaw a₁ a₂ J))).codRestrict
        Kp fun h => Kp.sub_mem (m₂ _ h.2.2.2) (hJ h.1.2))
      (((LinearMap.snd K _ _).comp ((LinearMap.snd K _ _).comp (kappaRaw a₁ a₂ J))).codRestrict
        Kp fun h => Kp.sub_mem (Kp.neg_mem (hJ h.2.1.2)) (m₁ _ h.2.2.2)))

theorem kappa_fst (a₁ a₂ : Fin r → K) (J Kp : Submodule K (Fin r → K)) (hJ : J ≤ Kp)
    (h₁ : J.map (LinearMap.mulLeft K a₁) ≤ Kp) (h₂ : J.map (LinearMap.mulLeft K a₂) ≤ Kp)
    (h : J × J × J) :
    ((kappa a₁ a₂ J Kp hJ h₁ h₂ h).1 : Fin r → K) =
      a₁ * (h.1 : Fin r → K) + a₂ * (h.2.1 : Fin r → K) :=
  rfl

theorem kappa_snd_fst (a₁ a₂ : Fin r → K) (J Kp : Submodule K (Fin r → K)) (hJ : J ≤ Kp)
    (h₁ : J.map (LinearMap.mulLeft K a₁) ≤ Kp) (h₂ : J.map (LinearMap.mulLeft K a₂) ≤ Kp)
    (h : J × J × J) :
    ((kappa a₁ a₂ J Kp hJ h₁ h₂ h).2.1 : Fin r → K) =
      a₂ * (h.2.2 : Fin r → K) - (h.1 : Fin r → K) :=
  rfl

theorem kappa_snd_snd (a₁ a₂ : Fin r → K) (J Kp : Submodule K (Fin r → K)) (hJ : J ≤ Kp)
    (h₁ : J.map (LinearMap.mulLeft K a₁) ≤ Kp) (h₂ : J.map (LinearMap.mulLeft K a₂) ≤ Kp)
    (h : J × J × J) :
    ((kappa a₁ a₂ J Kp hJ h₁ h₂ h).2.2 : Fin r → K) =
      -(h.2.1 : Fin r → K) - a₁ * (h.2.2 : Fin r → K) :=
  rfl

theorem sigma_comp_kappa (a₁ a₂ : Fin r → K) (J Kp : Submodule K (Fin r → K)) (hJ : J ≤ Kp)
    (h₁ : J.map (LinearMap.mulLeft K a₁) ≤ Kp) (h₂ : J.map (LinearMap.mulLeft K a₂) ≤ Kp)
    (h : J × J × J) : sigma a₁ a₂ Kp (kappa a₁ a₂ J Kp hJ h₁ h₂ h) = 0 := by
  rw [sigma_apply, kappa_fst, kappa_snd_fst, kappa_snd_snd]
  ring

theorem range_kappa_le_ker_sigma (a₁ a₂ : Fin r → K) (J Kp : Submodule K (Fin r → K))
    (hJ : J ≤ Kp) (h₁ : J.map (LinearMap.mulLeft K a₁) ≤ Kp)
    (h₂ : J.map (LinearMap.mulLeft K a₂) ≤ Kp) :
    LinearMap.range (kappa a₁ a₂ J Kp hJ h₁ h₂) ≤ LinearMap.ker (sigma a₁ a₂ Kp) := by
  rintro _ ⟨h, rfl⟩
  exact sigma_comp_kappa a₁ a₂ J Kp hJ h₁ h₂ h

theorem sup_le_range_sigma (a₁ a₂ : Fin r → K) (Kp : Submodule K (Fin r → K)) :
    Kp ⊔ Kp.map (LinearMap.mulLeft K a₁) ⊔ Kp.map (LinearMap.mulLeft K a₂) ≤
      LinearMap.range (sigma a₁ a₂ Kp) := by
  refine sup_le (sup_le ?_ ?_) ?_
  · intro x hx
    refine ⟨(⟨x, hx⟩, 0, 0), ?_⟩
    simp [sigma_apply]
  · rintro _ ⟨x, hx, rfl⟩
    refine ⟨(0, ⟨x, hx⟩, 0), ?_⟩
    simp [sigma_apply]
  · rintro _ ⟨x, hx, rfl⟩
    refine ⟨(0, 0, ⟨x, hx⟩), ?_⟩
    simp [sigma_apply]

/-- The third coordinate maps `ker κ` injectively into `J ∩ a₁⁻¹ J ∩ a₂⁻¹ J`. -/
theorem finrank_ker_kappa_le (a₁ a₂ : Fin r → K) (J Kp : Submodule K (Fin r → K))
    (hJ : J ≤ Kp) (h₁ : J.map (LinearMap.mulLeft K a₁) ≤ Kp)
    (h₂ : J.map (LinearMap.mulLeft K a₂) ≤ Kp) :
    finrank K (LinearMap.ker (kappa a₁ a₂ J Kp hJ h₁ h₂)) ≤
      finrank K ↥(J ⊓ J.comap (LinearMap.mulLeft K a₁) ⊓ J.comap (LinearMap.mulLeft K a₂)) := by
  -- in the kernel: h₀₁ = a₂ h₁₂ and h₀₂ = -a₁ h₁₂
  have key : ∀ h : J × J × J, kappa a₁ a₂ J Kp hJ h₁ h₂ h = 0 →
      (h.1 : Fin r → K) = a₂ * (h.2.2 : Fin r → K) ∧
        (h.2.1 : Fin r → K) = -(a₁ * (h.2.2 : Fin r → K)) := by
    intro h hk
    have e2 : ((kappa a₁ a₂ J Kp hJ h₁ h₂ h).2.1 : Fin r → K) = 0 := by rw [hk]; rfl
    have e3 : ((kappa a₁ a₂ J Kp hJ h₁ h₂ h).2.2 : Fin r → K) = 0 := by rw [hk]; rfl
    rw [kappa_snd_fst] at e2
    rw [kappa_snd_snd] at e3
    exact ⟨by linear_combination -e2, by linear_combination -e3⟩
  let N := J ⊓ J.comap (LinearMap.mulLeft K a₁) ⊓ J.comap (LinearMap.mulLeft K a₂)
  let κ := kappa a₁ a₂ J Kp hJ h₁ h₂
  let π : LinearMap.ker κ →ₗ[K] (Fin r → K) :=
    J.subtype.comp ((LinearMap.snd K J J).comp
      ((LinearMap.snd K J (J × J)).comp (LinearMap.ker κ).subtype))
  have hπ : ∀ x : LinearMap.ker κ, π x = ((x : J × J × J).2.2 : Fin r → K) := fun _ => rfl
  have hπN : ∀ x, π x ∈ N := by
    rintro ⟨h, hk⟩
    obtain ⟨e1, e2⟩ := key h hk
    rw [hπ]
    refine ⟨⟨h.2.2.2, ?_⟩, ?_⟩
    · show a₁ * (h.2.2 : Fin r → K) ∈ J
      have : a₁ * (h.2.2 : Fin r → K) = -(h.2.1 : Fin r → K) := by rw [e2, neg_neg]
      rw [this]
      exact J.neg_mem h.2.1.2
    · show a₂ * (h.2.2 : Fin r → K) ∈ J
      rw [← e1]
      exact h.1.2
  let π' : LinearMap.ker κ →ₗ[K] N := π.codRestrict N hπN
  apply LinearMap.finrank_le_finrank_of_injective (f := π')
  intro x y hxy
  obtain ⟨h, hk⟩ := x
  obtain ⟨h', hk'⟩ := y
  have heq' : (h.2.2 : Fin r → K) = (h'.2.2 : Fin r → K) := by
    have := congrArg (fun z : N => (z : Fin r → K)) hxy
    exact this
  obtain ⟨e1, e2⟩ := key h hk
  obtain ⟨e1', e2'⟩ := key h' hk'
  apply Subtype.ext
  refine Prod.ext (Subtype.ext ?_) (Prod.ext (Subtype.ext ?_) (Subtype.ext heq'))
  · rw [e1, e1', heq']
  · rw [e2, e2', heq']

/-- The dimension bound (★) of `erkundung/s7-einschaetzung.md`, Section 6. -/
theorem kpp_dim_bound {K : Type*} [Field K] {r : ℕ} (a₁ a₂ : Fin r → K)
    (J Kp : Submodule K (Fin r → K)) (hJ : J ≤ Kp)
    (h₁ : J.map (LinearMap.mulLeft K a₁) ≤ Kp) (h₂ : J.map (LinearMap.mulLeft K a₂) ≤ Kp) :
    finrank K ↥(Kp ⊔ Kp.map (LinearMap.mulLeft K a₁) ⊔ Kp.map (LinearMap.mulLeft K a₂))
        + 3 * finrank K J
      ≤ 3 * finrank K Kp
        + finrank K ↥(J ⊓ J.comap (LinearMap.mulLeft K a₁) ⊓ J.comap (LinearMap.mulLeft K a₂)) := by
  have hσ := LinearMap.finrank_range_add_finrank_ker (sigma a₁ a₂ Kp)
  have hκ := LinearMap.finrank_range_add_finrank_ker (kappa a₁ a₂ J Kp hJ h₁ h₂)
  have h3Kp : finrank K (Kp × Kp × Kp) = 3 * finrank K Kp := by
    simp only [Module.finrank_prod]; ring
  have h3J : finrank K (J × J × J) = 3 * finrank K J := by
    simp only [Module.finrank_prod]; ring
  have hle1 := Submodule.finrank_mono (sup_le_range_sigma a₁ a₂ Kp)
  have hle2 := Submodule.finrank_mono (range_kappa_le_ker_sigma a₁ a₂ J Kp hJ h₁ h₂)
  have hle3 := finrank_ker_kappa_le a₁ a₂ J Kp hJ h₁ h₂
  omega

end S8
end YangBounds
