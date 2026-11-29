module

public import YangBounds.K327Defs
public import YangBounds.K327Spaces
public import YangBounds.K327VectorW
public import YangBounds.K327Decomp

@[expose] public section

/-!
# G-12: the shape for e = 2 (K-30 (a), (c), (d))

Task S6-04 (stage 6, round 2): skeleton, statement G-12 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-30 (a), (c), (d). Part (b) of K-30 (irreducibility) is not part of
the short route. Task S6-20 (stage 6, round 5): proof, following `lean/prosa/s5_327_kette.md`,
K-30 (a), (c), (d). It uses G-03 (`spaces`), G-05 (`vector_w`) and G-06 (`decomposition`).

Helper lemmas (prefix `shapeE2_`):

* `shapeE2_finrank_P`: `dim P_d` is the number of pairs `(i, j)` with `i + j ≤ d`
  (3, 6, 10, 15 for `d = 1, 2, 3, 4`).
* `shapeE2_kernel`: (a) from `dim w·P_1 = 3` and `dim w·P_2 = 5` by rank–nullity.
* `shapeE2_Psi e`: the map `(F, G₁, G₂) ↦ w·F + u₁·G₁ + u₂·G₂` on `P_{e+2} × P_e × P_e`.
  Its range contains `J` for `e = 0` (by the choice of `u₁, u₂`), and multiplying by `a_1, a_2`
  goes from `e` to `e + 1`, so it contains `K′ = J + a_1·J + a_2·J` for `e = 1` and
  `K″ = K′ + a_1·K′ + a_2·K′` for `e = 2`. Its kernel contains `g₀·P_e × 0 × 0`
  (`shapeE2_Z`). For `e = 1` the dimensions `16 − 13 = 3 = dim P_1` force equality, which is (c);
  for `e = 2` they give `dim K″ ≤ 27 − 6 = 21`, which with G-06 is (d).
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-! ## Dimensions of `P_d` -/

/-- The exponent pairs `(i, j)` with `i + j ≤ d`. -/
def shapeE2_exps (d : ℕ) : Finset (ℕ × ℕ) :=
  (Finset.range (d + 1) ×ˢ Finset.range (d + 1)).filter fun p => p.1 + p.2 ≤ d

/-- Exponents of total degree `≤ d` in two variables are the pairs `(i, j)` with `i + j ≤ d`. -/
noncomputable def shapeE2_expEquiv (d : ℕ) :
    ({n | (n.sum fun _ e => e) ≤ d} : Set (Fin 2 →₀ ℕ)) ≃ {p : ℕ × ℕ // p ∈ shapeE2_exps d} where
  toFun n := ⟨(n.1 0, n.1 1), by
    have h : (n.1.sum fun _ e => e) ≤ d := n.2
    rw [vectorW_deg_fin2] at h
    simp only [shapeE2_exps, Finset.mem_filter, Finset.mem_product, Finset.mem_range]
    omega⟩
  invFun p := ⟨Finsupp.equivFunOnFinite.symm ![p.1.1, p.1.2], by
    have h := p.2
    simp only [shapeE2_exps, Finset.mem_filter, Finset.mem_product, Finset.mem_range] at h
    show ((Finsupp.equivFunOnFinite.symm ![p.1.1, p.1.2]).sum fun _ e => e) ≤ d
    rw [vectorW_deg_fin2]
    simpa using h.2⟩
  left_inv n := by
    apply Subtype.ext
    ext i
    fin_cases i <;> simp
  right_inv p := by
    apply Subtype.ext
    simp

instance shapeE2_finite_P (d : ℕ) : Module.Finite K (restrictTotalDegree (Fin 2) K d) :=
  haveI : Finite ({n | (n.sum fun _ e => e) ≤ d} : Set (Fin 2 →₀ ℕ)) :=
    Finite.of_equiv _ (shapeE2_expEquiv d).symm
  Module.Finite.of_basis (basisRestrictSupport K _)

/-- `dim P_d` is the number of pairs `(i, j)` with `i + j ≤ d`. -/
theorem shapeE2_finrank_P (d : ℕ) :
    finrank K (restrictTotalDegree (Fin 2) K d) = (shapeE2_exps d).card := by
  rw [restrictTotalDegree, Module.finrank_eq_nat_card_basis (basisRestrictSupport K _)]
  rw [Nat.card_congr (shapeE2_expEquiv d), Nat.card_eq_fintype_card, Fintype.card_coe]

theorem shapeE2_mem {d : ℕ} {p : MvPolynomial (Fin 2) K} :
    p ∈ restrictTotalDegree (Fin 2) K d ↔ p.totalDegree ≤ d :=
  mem_restrictTotalDegree _ _ _

/-! ## Evaluation at a point -/

theorem shapeE2_ev_apply {T : Type*} (a₁ a₂ : T → K) (p : MvPolynomial (Fin 2) K) (t : T) :
    ev a₁ a₂ p t = eval ![a₁ t, a₂ t] p := by
  induction p using MvPolynomial.induction_on with
  | C a => simp [ev]
  | add p q hp hq => rw [map_add, Pi.add_apply, hp, hq, eval_add]
  | mul_X p i hp =>
    rw [map_mul, Pi.mul_apply, hp, eval_mul, eval_X]
    fin_cases i <;> simp

/-! ## Two vectors completing a subspace of codimension 2 -/

theorem shapeE2_exists_one {V : Type*} [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    {p q : Submodule K V} (hle : p ≤ q) (hlt : finrank K p < finrank K q) :
    ∃ u ∈ q, p ⊔ K ∙ u ≤ q ∧ finrank K (p ⊔ K ∙ u : Submodule K V) = finrank K p + 1 := by
  have hpq : p < q := lt_of_le_of_ne hle (by rintro rfl; omega)
  obtain ⟨u, huq, hup⟩ := IsConcreteLE.exists_of_lt hpq
  have hu0 : u ≠ 0 := by
    rintro rfl
    exact hup p.zero_mem
  refine ⟨u, huq, sup_le hle ((Submodule.span_singleton_le_iff_mem _ _).2 huq), ?_⟩
  have hinf : p ⊓ K ∙ u = ⊥ := by
    rw [eq_bot_iff]
    rintro x ⟨hxp, hxu⟩
    obtain ⟨c, rfl⟩ := Submodule.mem_span_singleton.mp hxu
    by_cases hc : c = 0
    · simp [hc]
    · exact absurd ((Submodule.smul_mem_iff p hc).mp hxp) hup
  have h := Submodule.finrank_sup_add_finrank_inf_eq p (K ∙ u)
  rw [hinf, finrank_bot, finrank_span_singleton hu0] at h
  omega

theorem shapeE2_exists_two {V : Type*} [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    {p q : Submodule K V} (hle : p ≤ q) (h : finrank K q = finrank K p + 2) :
    ∃ u₁ ∈ q, ∃ u₂ ∈ q, q = p ⊔ K ∙ u₁ ⊔ K ∙ u₂ := by
  obtain ⟨u₁, hu₁, hle₁, hr₁⟩ := shapeE2_exists_one hle (by omega)
  obtain ⟨u₂, hu₂, hle₂, hr₂⟩ := shapeE2_exists_one hle₁ (by omega)
  exact ⟨u₁, hu₁, u₂, hu₂, (Submodule.eq_of_le_of_finrank_eq hle₂ (by omega)).symm⟩

/-! ## The map `(F, G₁, G₂) ↦ w·F + u₁·G₁ + u₂·G₂` on `P_{e+2} × P_e × P_e` -/

section Psi

variable {T : Type*} (a₁ a₂ w u₁ u₂ : T → K)

/-- `(F, G₁, G₂) ↦ w·F + u₁·G₁ + u₂·G₂` on `P_{e+2} × P_e × P_e`. -/
noncomputable def shapeE2_Psi (e : ℕ) :
    (restrictTotalDegree (Fin 2) K (e + 2) × restrictTotalDegree (Fin 2) K e ×
      restrictTotalDegree (Fin 2) K e) →ₗ[K] (T → K) :=
  ((LinearMap.mulLeft K w ∘ₗ (ev a₁ a₂).toLinearMap) ∘ₗ Submodule.subtype _) ∘ₗ
      LinearMap.fst K _ _ +
    ((LinearMap.mulLeft K u₁ ∘ₗ (ev a₁ a₂).toLinearMap) ∘ₗ Submodule.subtype _) ∘ₗ
      (LinearMap.fst K _ _ ∘ₗ LinearMap.snd K _ _) +
    ((LinearMap.mulLeft K u₂ ∘ₗ (ev a₁ a₂).toLinearMap) ∘ₗ Submodule.subtype _) ∘ₗ
      (LinearMap.snd K _ _ ∘ₗ LinearMap.snd K _ _)

theorem shapeE2_Psi_apply (e : ℕ)
    (x : restrictTotalDegree (Fin 2) K (e + 2) × restrictTotalDegree (Fin 2) K e ×
      restrictTotalDegree (Fin 2) K e) :
    shapeE2_Psi a₁ a₂ w u₁ u₂ e x =
      w * ev a₁ a₂ (x.1 : MvPolynomial (Fin 2) K) + u₁ * ev a₁ a₂ (x.2.1 : MvPolynomial (Fin 2) K) +
        u₂ * ev a₁ a₂ (x.2.2 : MvPolynomial (Fin 2) K) := rfl

/-- Multiplying by a polynomial of degree `≤ 1` raises `e` by one. -/
theorem shapeE2_mul_mem_range {e : ℕ} {p : MvPolynomial (Fin 2) K} (hp : p.totalDegree ≤ 1)
    {y : T → K} (hy : y ∈ LinearMap.range (shapeE2_Psi a₁ a₂ w u₁ u₂ e)) :
    ev a₁ a₂ p * y ∈ LinearMap.range (shapeE2_Psi a₁ a₂ w u₁ u₂ (e + 1)) := by
  obtain ⟨⟨⟨F, hF⟩, ⟨G₁, hG₁⟩, ⟨G₂, hG₂⟩⟩, rfl⟩ := hy
  have hdeg : ∀ (d : ℕ) (H : MvPolynomial (Fin 2) K), H ∈ restrictTotalDegree (Fin 2) K d →
      p * H ∈ restrictTotalDegree (Fin 2) K (d + 1) := by
    intro d H hH
    rw [mem_restrictTotalDegree] at hH ⊢
    exact (totalDegree_mul _ _).trans (by omega)
  have hF' : p * F ∈ restrictTotalDegree (Fin 2) K (e + 1 + 2) := by
    have := hdeg _ F hF
    rwa [show e + 2 + 1 = e + 1 + 2 by omega] at this
  refine ⟨⟨⟨p * F, hF'⟩, ⟨p * G₁, hdeg _ _ hG₁⟩, ⟨p * G₂, hdeg _ _ hG₂⟩⟩, ?_⟩
  simp only [shapeE2_Psi_apply, map_mul]
  ring

theorem shapeE2_range_mono (e : ℕ) :
    LinearMap.range (shapeE2_Psi a₁ a₂ w u₁ u₂ e) ≤
      LinearMap.range (shapeE2_Psi a₁ a₂ w u₁ u₂ (e + 1)) := by
  intro y hy
  have := shapeE2_mul_mem_range a₁ a₂ w u₁ u₂ (p := 1) (by simp) hy
  simpa using this

theorem shapeE2_le_range_zero :
    mulP a₁ a₂ w 2 ⊔ K ∙ u₁ ⊔ K ∙ u₂ ≤ LinearMap.range (shapeE2_Psi a₁ a₂ w u₁ u₂ 0) := by
  have h1 : (1 : MvPolynomial (Fin 2) K) ∈ restrictTotalDegree (Fin 2) K 0 := by
    rw [mem_restrictTotalDegree, totalDegree_one]
  refine sup_le (sup_le ?_ ?_) ?_
  · intro x hx
    obtain ⟨F, hF, rfl⟩ := mem_mulP.mp hx
    refine ⟨⟨⟨F, shapeE2_mem.2 hF⟩, 0, 0⟩, ?_⟩
    simp [shapeE2_Psi_apply]
  · rw [Submodule.span_singleton_le_iff_mem]
    refine ⟨⟨0, ⟨1, h1⟩, 0⟩, ?_⟩
    simp [shapeE2_Psi_apply]
  · rw [Submodule.span_singleton_le_iff_mem]
    refine ⟨⟨0, 0, ⟨1, h1⟩⟩, ?_⟩
    simp [shapeE2_Psi_apply]

variable {g₀ : MvPolynomial (Fin 2) K}

/-- `l ↦ (g₀·l, 0, 0)` from `P_e` to `P_{e+2} × P_e × P_e`. -/
noncomputable def shapeE2_Z (hg : g₀.totalDegree ≤ 2) (e : ℕ) :
    restrictTotalDegree (Fin 2) K e →ₗ[K]
      (restrictTotalDegree (Fin 2) K (e + 2) × restrictTotalDegree (Fin 2) K e ×
        restrictTotalDegree (Fin 2) K e) :=
  LinearMap.prod
    (LinearMap.codRestrict _ (LinearMap.mulLeft K g₀ ∘ₗ Submodule.subtype _) fun l => by
      have hl := shapeE2_mem.1 l.2
      show g₀ * (l : MvPolynomial (Fin 2) K) ∈ _
      rw [shapeE2_mem]
      exact (totalDegree_mul _ _).trans (by omega))
    0

theorem shapeE2_Z_injective (hg : g₀.totalDegree ≤ 2) (hg0 : g₀ ≠ 0) (e : ℕ) :
    Function.Injective (shapeE2_Z hg e) := by
  intro l l' h
  have h' : g₀ * (l : MvPolynomial (Fin 2) K) = g₀ * l' :=
    congrArg (fun x => (x.1 : MvPolynomial (Fin 2) K)) h
  exact Subtype.ext (mul_left_cancel₀ hg0 h')

theorem shapeE2_Psi_Z (hg : g₀.totalDegree ≤ 2) (hw : w * ev a₁ a₂ g₀ = 0) (e : ℕ)
    (l : restrictTotalDegree (Fin 2) K e) :
    shapeE2_Psi a₁ a₂ w u₁ u₂ e (shapeE2_Z hg e l) = 0 := by
  have h : shapeE2_Psi a₁ a₂ w u₁ u₂ e (shapeE2_Z hg e l) =
      (w * ev a₁ a₂ g₀) * ev a₁ a₂ (l : MvPolynomial (Fin 2) K) + u₁ * ev a₁ a₂ 0 +
        u₂ * ev a₁ a₂ 0 := by
    rw [shapeE2_Psi_apply, mul_assoc, ← map_mul]
    rfl
  rw [h, hw]
  simp

theorem shapeE2_finrank_ker (hg : g₀.totalDegree ≤ 2) (hg0 : g₀ ≠ 0)
    (hw : w * ev a₁ a₂ g₀ = 0) (e : ℕ) :
    finrank K (restrictTotalDegree (Fin 2) K e) ≤
      finrank K (LinearMap.ker (shapeE2_Psi a₁ a₂ w u₁ u₂ e)) := by
  rw [← LinearMap.finrank_range_of_inj (shapeE2_Z_injective hg hg0 e)]
  apply Submodule.finrank_mono
  rintro _ ⟨l, rfl⟩
  exact shapeE2_Psi_Z a₁ a₂ w u₁ u₂ hg hw e l

theorem shapeE2_range_Z (hg : g₀.totalDegree ≤ 2) (hg0 : g₀ ≠ 0)
    (hw : w * ev a₁ a₂ g₀ = 0) (e : ℕ)
    (hle : finrank K (LinearMap.ker (shapeE2_Psi a₁ a₂ w u₁ u₂ e)) ≤
      finrank K (restrictTotalDegree (Fin 2) K e)) :
    LinearMap.range (shapeE2_Z hg e) = LinearMap.ker (shapeE2_Psi a₁ a₂ w u₁ u₂ e) := by
  apply Submodule.eq_of_le_of_finrank_le
  · rintro _ ⟨l, rfl⟩
    exact shapeE2_Psi_Z a₁ a₂ w u₁ u₂ hg hw e l
  · rwa [LinearMap.finrank_range_of_inj (shapeE2_Z_injective hg hg0 e)]

end Psi

/-! ## The kernel of `P_2 → K^r`, `g ↦ w·g` (K-30 (a)) -/

/-- `g ↦ w·g` on `P_d`. -/
noncomputable def shapeE2_phi {T : Type*} (a₁ a₂ w : T → K) (d : ℕ) :
    restrictTotalDegree (Fin 2) K d →ₗ[K] (T → K) :=
  ((LinearMap.mulLeft K w) ∘ₗ (ev a₁ a₂).toLinearMap) ∘ₗ Submodule.subtype _

theorem shapeE2_kernel {T : Type*} (a₁ a₂ w : T → K) (h1 : finrank K (mulP a₁ a₂ w 1) = 3)
    (h2 : finrank K (mulP a₁ a₂ w 2) = 5) :
    ∃ g₀ : MvPolynomial (Fin 2) K, g₀.totalDegree = 2 ∧ w * ev a₁ a₂ g₀ = 0 ∧
      ∀ g : MvPolynomial (Fin 2) K, g.totalDegree ≤ 2 →
        (w * ev a₁ a₂ g = 0 ↔ ∃ c : K, g = c • g₀) := by
  let φ : ∀ d, restrictTotalDegree (Fin 2) K d →ₗ[K] (T → K) := shapeE2_phi a₁ a₂ w
  have hrange : ∀ d, LinearMap.range (φ d) = mulP a₁ a₂ w d := by
    intro d
    simp only [φ, shapeE2_phi, LinearMap.range_comp, Submodule.range_subtype]
    rfl
  have hr : ∀ d, finrank K (LinearMap.range (φ d)) + finrank K (LinearMap.ker (φ d)) =
      (shapeE2_exps d).card := by
    intro d
    rw [LinearMap.finrank_range_add_finrank_ker, shapeE2_finrank_P]
  have hk1 : LinearMap.ker (φ 1) = ⊥ := by
    have := hr 1
    rw [hrange, h1] at this
    have h3 : (shapeE2_exps 1).card = 3 := by decide
    exact Submodule.finrank_eq_zero.mp (by omega)
  have hk2 : finrank K (LinearMap.ker (φ 2)) = 1 := by
    have := hr 2
    rw [hrange, h2] at this
    have h6 : (shapeE2_exps 2).card = 6 := by decide
    omega
  let S : Submodule K (MvPolynomial (Fin 2) K) :=
    (LinearMap.ker (φ 2)).map (Submodule.subtype _)
  have hS : finrank K S = 1 := by
    rw [← hk2]
    exact (Submodule.equivMapOfInjective _ (Submodule.injective_subtype _) _).finrank_eq.symm
  have memS : ∀ g : MvPolynomial (Fin 2) K, g ∈ S ↔ g.totalDegree ≤ 2 ∧ w * ev a₁ a₂ g = 0 := by
    intro g
    constructor
    · rintro ⟨x, hx, rfl⟩
      exact ⟨shapeE2_mem.1 x.2, hx⟩
    · rintro ⟨h1, h2⟩
      exact ⟨⟨g, shapeE2_mem.2 h1⟩, h2, rfl⟩
  obtain ⟨v, hv0, hv⟩ := finrank_eq_one_iff'.mp hS
  obtain ⟨hle, hwv⟩ := (memS v).1 v.2
  refine ⟨(v : MvPolynomial (Fin 2) K), ?_, hwv, ?_⟩
  · have hnot : ¬ (v : MvPolynomial (Fin 2) K).totalDegree ≤ 1 := by
      intro h
      have hmem : (⟨_, shapeE2_mem.2 h⟩ : restrictTotalDegree (Fin 2) K 1) ∈
          LinearMap.ker (φ 1) := LinearMap.mem_ker.mpr hwv
      rw [hk1, Submodule.mem_bot] at hmem
      apply hv0
      have hg : (v : MvPolynomial (Fin 2) K) = 0 := congrArg Subtype.val hmem
      exact Subtype.ext hg
    omega
  · intro g hg
    constructor
    · intro hg0
      obtain ⟨c, hc⟩ := hv ⟨g, (memS g).2 ⟨hg, hg0⟩⟩
      exact ⟨c, (congrArg Subtype.val hc).symm⟩
    · rintro ⟨c, rfl⟩
      rw [map_smul, mul_smul_comm, hwv, smul_zero]

/-- **G-12** (K-30 (a), (c), (d)). Let `dim w·P_2 = 5` (`e = 2`).
(a) The kernel of `P_2 → K^34`, `g ↦ w·g`, is `K·g_0` with `deg g_0 = 2`, and `g_0` vanishes
at `ξ(t)` whenever `w_t ≠ 0`.
(c) There are `u_1, u_2 ∈ J` with `J = w·P_2 + K·u_1 + K·u_2`; for every such pair, from
`w·F + u_1·G_1 + u_2·G_2 = 0` with `F ∈ P_3`, `G_1, G_2 ∈ P_1` it follows that
`G_1 = G_2 = 0` and `F ∈ g_0·P_1` (as formal polynomials).
(d) `dim K″ = 21` and `K″ ∩ b_0·K′ = 0`. -/
theorem shape_e2 (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) {w : Fin 34 → K} (hw : IsW alg w)
    (he : finrank K (wP alg w 2) = 5) :
    (∃ g₀ : MvPolynomial (Fin 2) K, g₀.totalDegree = 2 ∧
      (∀ g : MvPolynomial (Fin 2) K, g.totalDegree ≤ 2 →
        (w * ev (aVec alg 1) (aVec alg 2) g = 0 ↔ ∃ c : K, g = c • g₀)) ∧
      (∀ t, w t ≠ 0 → eval (aPoint alg t) g₀ = 0) ∧
      ∀ u₁ ∈ Jspace alg, ∀ u₂ ∈ Jspace alg,
        Jspace alg = wP alg w 2 ⊔ K ∙ u₁ ⊔ K ∙ u₂ →
        ∀ F G₁ G₂ : MvPolynomial (Fin 2) K, F.totalDegree ≤ 3 → G₁.totalDegree ≤ 1 →
          G₂.totalDegree ≤ 1 →
          w * ev (aVec alg 1) (aVec alg 2) F + u₁ * ev (aVec alg 1) (aVec alg 2) G₁ +
              u₂ * ev (aVec alg 1) (aVec alg 2) G₂ = 0 →
            G₁ = 0 ∧ G₂ = 0 ∧ ∃ l : MvPolynomial (Fin 2) K, l.totalDegree ≤ 1 ∧ F = g₀ * l) ∧
      (∃ u₁ ∈ Jspace alg, ∃ u₂ ∈ Jspace alg, Jspace alg = wP alg w 2 ⊔ K ∙ u₁ ⊔ K ∙ u₂) ∧
      finrank K (Kpp alg) = 21 ∧
      Kpp alg ⊓ (Kprime alg).map (LinearMap.mulLeft K (bVec alg 0)) = ⊥ := by
  obtain ⟨-, hwall, -⟩ := vector_w alg hs h2
  obtain ⟨-, -, -, hw1, hw2J, -, -⟩ := hwall w hw
  obtain ⟨-, hli, hK13, hKp, -⟩ := spaces alg hs h2
  obtain ⟨htop, h21⟩ := decomposition alg hs h2
  have hJ7 : finrank K (Jspace alg) = 7 := by
    rw [Jspace, finrank_span_eq_card hli, Fintype.card_fin]
  obtain ⟨g₀, hg₀, hwg₀, hiff⟩ := shapeE2_kernel (aVec alg 1) (aVec alg 2) w hw1 he
  have hg₀le : g₀.totalDegree ≤ 2 := hg₀.le
  have hg₀ne : g₀ ≠ 0 := by
    rintro rfl
    simp at hg₀
  -- `K′ ≤ w·P_3 + u₁·P_1 + u₂·P_1` for every admissible pair `u₁, u₂`
  have hKle : ∀ u₁ u₂ : Fin 34 → K, Jspace alg = wP alg w 2 ⊔ K ∙ u₁ ⊔ K ∙ u₂ →
      Kprime alg ≤
        LinearMap.range (shapeE2_Psi (aVec alg 1) (aVec alg 2) w u₁ u₂ 1) := by
    intro u₁ u₂ hJ
    have hJle : Jspace alg ≤
        LinearMap.range (shapeE2_Psi (aVec alg 1) (aVec alg 2) w u₁ u₂ 0) := by
      rw [hJ]
      exact shapeE2_le_range_zero _ _ _ _ _
    rw [hKp]
    refine sup_le (sup_le (hJle.trans (shapeE2_range_mono _ _ _ _ _ 0)) ?_) ?_
    · rintro _ ⟨x, hx, rfl⟩
      have := shapeE2_mul_mem_range (aVec alg 1) (aVec alg 2) w u₁ u₂ (p := X 0)
        (by rw [totalDegree_X]) (hJle hx)
      simpa using this
    · rintro _ ⟨x, hx, rfl⟩
      have := shapeE2_mul_mem_range (aVec alg 1) (aVec alg 2) w u₁ u₂ (p := X 1)
        (by rw [totalDegree_X]) (hJle hx)
      simpa using this
  -- (c)
  have hc : ∀ u₁ ∈ Jspace alg, ∀ u₂ ∈ Jspace alg,
      Jspace alg = wP alg w 2 ⊔ K ∙ u₁ ⊔ K ∙ u₂ →
      ∀ F G₁ G₂ : MvPolynomial (Fin 2) K, F.totalDegree ≤ 3 → G₁.totalDegree ≤ 1 →
        G₂.totalDegree ≤ 1 →
        w * ev (aVec alg 1) (aVec alg 2) F + u₁ * ev (aVec alg 1) (aVec alg 2) G₁ +
            u₂ * ev (aVec alg 1) (aVec alg 2) G₂ = 0 →
          G₁ = 0 ∧ G₂ = 0 ∧ ∃ l : MvPolynomial (Fin 2) K, l.totalDegree ≤ 1 ∧ F = g₀ * l := by
    intro u₁ _ u₂ _ hJ F G₁ G₂ hF hG₁ hG₂ heq
    have hr := LinearMap.finrank_range_add_finrank_ker
      (shapeE2_Psi (aVec alg 1) (aVec alg 2) w u₁ u₂ 1)
    rw [Module.finrank_prod, Module.finrank_prod, shapeE2_finrank_P, shapeE2_finrank_P] at hr
    have hrange : 13 ≤ finrank K
        (LinearMap.range (shapeE2_Psi (aVec alg 1) (aVec alg 2) w u₁ u₂ 1)) := by
      rw [← hK13]
      exact Submodule.finrank_mono (hKle u₁ u₂ hJ)
    have hc1 : (shapeE2_exps (1 + 2)).card = 10 := by decide
    have hc2 : (shapeE2_exps 1).card = 3 := by decide
    have hkerZ := shapeE2_range_Z (aVec alg 1) (aVec alg 2) w u₁ u₂ hg₀le hg₀ne hwg₀ 1
      (by rw [shapeE2_finrank_P]; omega)
    have hmem : ((⟨⟨F, shapeE2_mem.2 hF⟩, ⟨G₁, shapeE2_mem.2 hG₁⟩,
        ⟨G₂, shapeE2_mem.2 hG₂⟩⟩ :
          restrictTotalDegree (Fin 2) K (1 + 2) × restrictTotalDegree (Fin 2) K 1 ×
            restrictTotalDegree (Fin 2) K 1)) ∈
        LinearMap.ker (shapeE2_Psi (aVec alg 1) (aVec alg 2) w u₁ u₂ 1) :=
      LinearMap.mem_ker.mpr heq
    rw [← hkerZ] at hmem
    obtain ⟨l, hl⟩ := hmem
    have hlF : g₀ * (l : MvPolynomial (Fin 2) K) = F :=
      congrArg (fun x => (x.1 : MvPolynomial (Fin 2) K)) hl
    have hlG₁ : (0 : MvPolynomial (Fin 2) K) = G₁ :=
      congrArg (fun x => (x.2.1 : MvPolynomial (Fin 2) K)) hl
    have hlG₂ : (0 : MvPolynomial (Fin 2) K) = G₂ :=
      congrArg (fun x => (x.2.2 : MvPolynomial (Fin 2) K)) hl
    exact ⟨hlG₁.symm, hlG₂.symm, l, shapeE2_mem.1 l.2, hlF.symm⟩
  -- existence of `u₁, u₂`
  obtain ⟨u₁, hu₁, u₂, hu₂, hJ⟩ :=
    shapeE2_exists_two (p := wP alg w 2) (q := Jspace alg) hw2J (by rw [hJ7, he])
  -- (d)
  have hKpp : Kpp alg ≤
      LinearMap.range (shapeE2_Psi (aVec alg 1) (aVec alg 2) w u₁ u₂ 2) := by
    have hK := hKle u₁ u₂ hJ
    refine sup_le (sup_le (hK.trans (shapeE2_range_mono _ _ _ _ _ 1)) ?_) ?_
    · rintro _ ⟨x, hx, rfl⟩
      have := shapeE2_mul_mem_range (aVec alg 1) (aVec alg 2) w u₁ u₂ (p := X 0)
        (by rw [totalDegree_X]) (hK hx)
      simpa using this
    · rintro _ ⟨x, hx, rfl⟩
      have := shapeE2_mul_mem_range (aVec alg 1) (aVec alg 2) w u₁ u₂ (p := X 1)
        (by rw [totalDegree_X]) (hK hx)
      simpa using this
  have hr2 := LinearMap.finrank_range_add_finrank_ker
    (shapeE2_Psi (aVec alg 1) (aVec alg 2) w u₁ u₂ 2)
  rw [Module.finrank_prod, Module.finrank_prod, shapeE2_finrank_P, shapeE2_finrank_P] at hr2
  have hker2 := shapeE2_finrank_ker (aVec alg 1) (aVec alg 2) w u₁ u₂ hg₀le hg₀ne hwg₀ 2
  rw [shapeE2_finrank_P] at hker2
  have hd1 : (shapeE2_exps (2 + 2)).card = 15 := by decide
  have hd2 : (shapeE2_exps 2).card = 6 := by decide
  have hle21 : finrank K (Kpp alg) ≤ 21 :=
    (Submodule.finrank_mono hKpp).trans (by omega)
  have h21' : finrank K (Kpp alg) = 21 := le_antisymm hle21 h21
  have hb : finrank K ((Kprime alg).map (LinearMap.mulLeft K (bVec alg 0))) ≤ 13 :=
    (Submodule.finrank_map_le _ _).trans hK13.le
  have hsum := Submodule.finrank_sup_add_finrank_inf_eq (Kpp alg)
    ((Kprime alg).map (LinearMap.mulLeft K (bVec alg 0)))
  rw [htop, finrank_top, Module.finrank_fin_fun] at hsum
  refine ⟨⟨g₀, hg₀, hiff, ?_, hc⟩, ⟨u₁, hu₁, u₂, hu₂, hJ⟩, h21',
    Submodule.finrank_eq_zero.mp (by omega)⟩
  intro t ht
  have := congrFun hwg₀ t
  rw [Pi.mul_apply, Pi.zero_apply, shapeE2_ev_apply] at this
  exact (mul_eq_zero.mp this).resolve_left ht

end K327
end YangBounds
