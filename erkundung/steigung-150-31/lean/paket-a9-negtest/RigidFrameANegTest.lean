module

public import YangBounds.NineShortAnyChar
public import YangBounds.SlopeSixteen
public import YangBounds.R328Raeume
public import YangBounds.R328Fasern
public import YangBounds.Fam3K2
public import YangBounds.Fam3K3

@[expose] public section

/-! # Profile A for ⟨3,2,9⟩: the frame of the rigidity argument (items 1–4)

Item 1 wires the existing reduction: `CaseA alg M` bundles the hypotheses in the body of
`NoCaseA`, and `nine_short_scaled_caseA` produces such data from a scaled length-44 algorithm
with the fibre property. Item 2 computes the frame dimensions, item 3 the splitting of
`K″ = K′ ⊕ K^Ω` with the bijection `Θ : J³₀ → K^Ω`, item 4 the vanishing of the defect map on
`H` and the values of `π` on `Ω` and `Y`. -/

noncomputable section

namespace YangBounds.RigidNegTest

open S4BedingterAusschluss K327 Fam Fam3 Module
open Slope Slope.Brent
open R328 (Usp cLam lVec piN)

universe u

/-! ## Item 1: the bundled hypotheses -/

section Bundle

variable {k : Type u} [Field k]

/-- The seven profile equations of profile A, `(v, g, d, e, h*, n, s) = (3, 0, 0, 0, 1, 3, 0)`. -/
def ProfileA {F : Type u} [Field F] {m r : ℕ} (M : BilinearAlgorithm F 3 2 m r) : Prop :=
  v M = 3 ∧ g M = 0 ∧ d M = 0 ∧ e M = 0 ∧ hStar M = 1 ∧ n M = 3 ∧ s M = 0

/-- The hypotheses in the body of `NoCaseA k`, for a fixed pair `alg`, `M`. -/
structure CaseA (alg : BilinearAlgorithm k 3 2 9 44)
    (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) : Prop where
  scaled_alg : Scaled alg
  fiber_alg : FiberProp alg
  scaled : Scaled M
  moves : Moves alg M
  fiber : FiberProp M
  profile : ProfileA M

/-- `NoCaseA k` says exactly that `CaseA` data never exist. -/
theorem noCaseA_iff :
    NoCaseA k ↔ ∀ (alg : BilinearAlgorithm k 3 2 9 44)
      (M : BilinearAlgorithm (RatFunc k) 3 2 9 44), CaseA alg M → False := by
  constructor
  · intro h alg M hA
    exact h alg M hA.scaled_alg hA.fiber_alg hA.scaled hA.moves hA.fiber hA.profile
  · intro h alg M hsa hfa hs hm hf hp
    exact h alg M ⟨hsa, hfa, hs, hm, hf, hp⟩

/-- Item 1. A scaled length-44 algorithm with the fibre property has a moving frame `M`
carrying `CaseA` data. -/
theorem exists_caseA (alg : BilinearAlgorithm k 3 2 9 44) (hs : Scaled alg)
    (hf : FiberProp alg) : ∃ M : BilinearAlgorithm (RatFunc k) 3 2 9 44, CaseA alg M := by
  obtain ⟨M, hsM, hm, hfM, hp⟩ := nine_short_scaled_caseA alg hs hf
  exact ⟨M, ⟨hs, hf, hsM, hm, hfM, hp⟩⟩

/-- Item 1, the rank form: excluding `CaseA` data over `RatFunc K` gives rank at least 45. -/
theorem rank_3_2_9_of_noCaseA' (K : Type u) [Field K]
    (h : ∀ (alg : BilinearAlgorithm (RatFunc K) 3 2 9 44)
      (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 9 44), CaseA alg M → False) :
    45 ≤ YangBounds.tensorRank K 3 2 9 :=
  rank_3_2_9_of_noCaseA K (noCaseA_iff.mpr h)

/-- Item 1, the algorithm form. -/
theorem nine_algorithm_length_bound_of_noCaseA' (K : Type u) [Field K]
    (h : ∀ (alg : BilinearAlgorithm (RatFunc K) 3 2 9 44)
      (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 9 44), CaseA alg M → False)
    {r : ℕ} (alg : BilinearAlgorithm K 3 2 9 r) : 45 ≤ r :=
  nine_algorithm_length_bound_of_noCaseA K (noCaseA_iff.mpr h) alg

variable {alg : BilinearAlgorithm k 3 2 9 44} {M : BilinearAlgorithm (RatFunc k) 3 2 9 44}

namespace CaseA

variable (hA : CaseA alg M)
include hA

theorem v_eq : v M = 3 := hA.profile.1
theorem g_eq : g M = 0 := hA.profile.2.1
theorem d_eq : d M = 0 := hA.profile.2.2.1
theorem e_eq : e M = 0 := hA.profile.2.2.2.1
theorem hStar_eq : hStar M = 1 := hA.profile.2.2.2.2.1
theorem n_eq : n M = 3 := hA.profile.2.2.2.2.2.1
theorem s_eq : s M = 0 := hA.profile.2.2.2.2.2.2

/-- Both Brent errors vanish. -/
theorem brentU_eq_zero : brentU M = 0 :=
  zero_d_brentU hA.moves hA.scaled hA.fiber hA.d_eq

theorem brentQ_eq_zero : brentQ M = 0 :=
  zero_d_brentQ hA.moves hA.scaled hA.fiber hA.d_eq

end CaseA

end Bundle

/-! ## Item 2: the frame dimensions -/

section Frame

variable {k : Type u} [Field k]
variable {alg : BilinearAlgorithm k 3 2 9 44} {M : BilinearAlgorithm (RatFunc k) 3 2 9 44}

/-- Item 2. `S = K′`, and `(dim S, dim J, dim H, dim J³₀, dim V₀, dim K″) = (17, 9, 3, 10, 0, 27)`. -/
theorem frame_dims (hA : CaseA alg M) :
    subP1 M (S4BedingterAusschluss.Jspace M) = Kprime M ∧
      (finrank (RatFunc k) (subP1 M (S4BedingterAusschluss.Jspace M)), finrank (RatFunc k) (S4BedingterAusschluss.Jspace M),
        finrank (RatFunc k) (S8.f0N M), finrank (RatFunc k) (J30 M),
        finrank (RatFunc k) (V0 M), finrank (RatFunc k) (Kpp M)) = (17, 9, 3, 10, 0, 27) := by
  have hS := S_eq_Kprime M hA.scaled hA.g_eq
  have hK := decomp_finrank_Kprime M
  have hJ := basics_finrank_Jspace M hA.scaled
  have hg := hA.g_eq
  have hd := hA.d_eq
  have he := hA.e_eq
  have hn := hA.n_eq
  have hs := hA.s_eq
  simp only [g, d, e, n, s, «k′», ℓ] at hg hd he hn hs
  refine ⟨hS, ?_⟩
  simp only [Prod.mk.injEq]
  omega

/-- The dimension of `K′`. -/
theorem finrank_Kprime (hA : CaseA alg M) : finrank (RatFunc k) (Kprime M) = 17 := by
  have h := frame_dims hA
  rw [h.1] at h
  exact (Prod.mk.inj h.2).1

end Frame

/-! ## Item 3: the splitting -/

section Split

variable {F : Type u} [Field F] {m r : ℕ}

/-- `Θ` restricted to `J³₀`, with values in `K^Ω` (needs (SC)). -/
def thetaOm (M : BilinearAlgorithm F 3 2 m r) (hs : Scaled M) :
    J30 M →ₗ[F] KOn (K := F) (Om M) :=
  LinearMap.codRestrict (KOn (K := F) (Om M)) ((Theta M).domRestrict (J30 M))
    (fun j => R328.Z_le_KOn_Om M hs ⟨j, j.2, rfl⟩)

@[simp] theorem thetaOm_apply (M : BilinearAlgorithm F 3 2 m r) (hs : Scaled M) (j : J30 M) :
    (thetaOm M hs j : Fin r → F) = Theta M j := rfl

/-- The data of item 3. -/
structure SplitData (M : BilinearAlgorithm F 3 2 m r) : Prop where
  card_Y : (Yset M).card = 34
  card_Om : (Om M).card = 10
  usp_eq_bot : Usp M = ⊥
  kpp_eq : Kprime M ⊔ KOn (K := F) (Om M) = Kpp M
  disjoint : Disjoint (Kprime M) (KOn (K := F) (Om M))
  isCompl_in_Kpp :
    IsCompl ((Kprime M).comap (Kpp M).subtype) ((KOn (K := F) (Om M)).comap (Kpp M).subtype)
  theta_bijective : ∃ hs : Scaled M, Function.Bijective (thetaOm M hs)
  kpp_sup_b0 : Kpp M ⊔ (Kprime M).map (LinearMap.mulLeft F (bVec M 0)) = ⊤

/-- `p ⊔ q = t` and `p ⊓ q = ⊥` give complements inside `t`. -/
theorem isCompl_comap_of_sup_eq {E : Type u} [AddCommGroup E] [Module F E]
    {p q t : Submodule F E} (hsup : p ⊔ q = t) (hdis : Disjoint p q) :
    IsCompl (p.comap t.subtype) (q.comap t.subtype) := by
  constructor
  · rw [Submodule.disjoint_def] at hdis ⊢
    intro x hp hq
    exact Subtype.ext (hdis x hp hq)
  · rw [codisjoint_iff, eq_top_iff]
    rintro ⟨x, hx⟩ -
    rw [← hsup, Submodule.mem_sup] at hx
    obtain ⟨y, hy, z, hz, rfl⟩ := hx
    have hyt : y ∈ t := hsup ▸ Submodule.mem_sup_left hy
    have hzt : z ∈ t := hsup ▸ Submodule.mem_sup_right hz
    have : (⟨y + z, Submodule.add_mem _ hyt hzt⟩ : t) = ⟨y, hyt⟩ + ⟨z, hzt⟩ := rfl
    rw [this]
    exact Submodule.add_mem_sup hy hz

end Split

section SplitNine

variable {k : Type u} [Field k]
variable {alg : BilinearAlgorithm k 3 2 9 44} {M : BilinearAlgorithm (RatFunc k) 3 2 9 44}

/-- Item 3. `|Y| = 34`, `|Ω| = 10`, `U = 0`, `K″ = K′ ⊕ K^Ω`, `Θ : J³₀ → K^Ω` bijective and
`K″ + b₀·K′ = K^r`. -/
theorem frame_split (hA : CaseA alg M) : SplitData M := by
  classical
  obtain ⟨-, hdims⟩ := frame_dims hA
  simp only [Prod.mk.injEq] at hdims
  obtain ⟨-, -, -, hJ30, hV0, hKpp⟩ := hdims
  have hK := finrank_Kprime hA
  have hs := hA.scaled
  have hf := hA.fiber
  have hd := hA.d_eq
  -- |Y| = 34
  have hk2 := k2 M hs hf (zero_d_isAModule M hs hd)
  have hk3 := k3 M hs
  rw [hKpp] at hk2
  rw [hV0, hK] at hk3
  have hY : (Yset M).card = 34 := by omega
  -- |Ω| = 10
  have hpart : (Yset M).card + (Om M).card = 44 := by
    have hdisj : Disjoint (Yset M) (Om M) :=
      Finset.disjoint_left.mpr fun t hY hO => R328.fas_not_mem_Y_of_Om M hO hY
    have hunion : Yset M ∪ Om M = Finset.univ := by
      ext t
      simp only [Finset.mem_union, Finset.mem_univ, iff_true]
      exact R328.fas_mem_Y_or_Om M hs t
    rw [← Finset.card_union_of_disjoint hdisj, hunion, Finset.card_univ, Fintype.card_fin]
  have hOm : (Om M).card = 10 := by omega
  -- U = 0
  have hU : Usp M = ⊥ := by
    have h := usp_le_g M hs hf hd
    rw [hA.g_eq] at h
    exact Submodule.finrank_eq_zero.mp (by omega)
  have hdis : Disjoint (Kprime M) (KOn (K := RatFunc k) (Om M)) := by
    rw [disjoint_iff]
    exact hU
  -- K″ = K′ ⊕ K^Ω
  have hle : Kprime M ⊔ KOn (K := RatFunc k) (Om M) ≤ Kpp M :=
    sup_le (decomp_Kprime_le_Kpp M) (zero_d_omega_le_Kpp M hs hf hd)
  have hsum := Submodule.finrank_sup_add_finrank_inf_eq (Kprime M) (KOn (K := RatFunc k) (Om M))
  have hinf : Kprime M ⊓ KOn (K := RatFunc k) (Om M) = ⊥ := hU
  rw [hinf, finrank_bot, satzG_finrank_kOn, hK, hOm] at hsum
  have hsup : Kprime M ⊔ KOn (K := RatFunc k) (Om M) = Kpp M :=
    Submodule.eq_of_le_of_finrank_eq hle (by omega)
  -- Θ bijective
  obtain ⟨htop, -, -, hinj, -⟩ := decomp_gen M hs
  have hthinj : Function.Injective (thetaOm M hs) := by
    intro x y hxy
    have h' : Theta M x = Theta M y := by
      have := congrArg Subtype.val hxy
      simpa using this
    exact Subtype.ext (hinj x.2 y.2 h')
  have hthbij : Function.Bijective (thetaOm M hs) := by
    refine ⟨hthinj, ?_⟩
    rw [← LinearMap.range_eq_top]
    apply Submodule.eq_top_of_finrank_eq
    rw [LinearMap.finrank_range_of_inj hthinj, hJ30, satzG_finrank_kOn, hOm]
  exact ⟨hY, hOm, hU, hsup, hdis, isCompl_comap_of_sup_eq hsup hdis, ⟨hs, hthbij⟩, htop⟩

end SplitNine

/-! ## Item 4: the defect map on `H` and the values of `π` -/

section Pi

variable {F : Type u} [Field F] {m r : ℕ}

/-- The values of `π` on `Ω` and `Y`: `π h = −b₀h` on `Ω`, and for `h ∈ H`,
`π(aᵢh) = −bᵢh` on `Ω` and `π(aᵢh) = aᵢ·π h` on `Y`. -/
def PiValues (M : BilinearAlgorithm F 3 2 m r) : Prop :=
  ∀ h : S8.f0N M,
    (∀ t ∈ Om M, piN M h t = -(bVec M 0 t * (h : Fin r → F) t)) ∧
    ∀ (i : Fin 3) (hmem : aVec M i * (h : Fin r → F) ∈ S4BedingterAusschluss.Jspace M),
      (∀ t ∈ Om M, piJ M ⟨_, hmem⟩ t = -(bVec M i t * (h : Fin r → F) t)) ∧
      (∀ t ∈ Yset M, piJ M ⟨_, hmem⟩ t = aVec M i t * piN M h t)

private theorem lVec_direction (M : BilinearAlgorithm F 3 2 m r) (i : Fin 2) :
    lVec M (direction i) = aVec M i.succ := by
  funext t
  fin_cases i <;> simp [lVec, direction]

private theorem cLam_direction (M : BilinearAlgorithm F 3 2 m r) (i : Fin 2) :
    cLam M (direction i) = cVec M i.succ := by
  funext t
  fin_cases i <;> simp [cLam, direction]

/-- From the vanishing first directional error: `π(aᵢh) = aᵢ π h − cᵢ h` for `i = 1, 2`. -/
private theorem pi_succ (M : BilinearAlgorithm F 3 2 m r)
    (hdir : ∀ l, directionalU M l = 0) (h : S8.f0N M) (i : Fin 2)
    (hmem : aVec M i.succ * (h : Fin r → F) ∈ S4BedingterAusschluss.Jspace M) :
    piJ M ⟨_, hmem⟩ = aVec M i.succ * piN M h - cVec M i.succ * (h : Fin r → F) := by
  have hz := congrArg (fun φ => φ (Submodule.inclusion (f0N_le_HLambda M (direction i)) h))
    (hdir (direction i))
  simp only [LinearMap.zero_apply] at hz
  change piAlong M (direction i) _ - lVec M (direction i) * piBase M (direction i) _ +
    cLam M (direction i) * (h : Fin r → F) = 0 at hz
  have hA : piAlong M (direction i) (Submodule.inclusion (f0N_le_HLambda M (direction i)) h) =
      piJ M ⟨_, hmem⟩ := by
    change piJ M _ = piJ M _
    congr 1
    exact Subtype.ext (by simp [lVec_direction])
  have hB : piBase M (direction i) (Submodule.inclusion (f0N_le_HLambda M (direction i)) h) =
      piN M h := rfl
  rw [hA, hB, lVec_direction, cLam_direction] at hz
  rw [← sub_eq_zero, ← hz]
  abel

theorem piValues_of (M : BilinearAlgorithm F 3 2 m r) (hs : Scaled M)
    (hdir : ∀ l, directionalU M l = 0) (hHE : HE M = ⊤) : PiValues M := by
  obtain ⟨-, -, -, -, hrkc⟩ := scaled_basics_gen M hs
  have ha0 := decomp_aVec_zero M hs
  have hpi : ∀ h : S8.f0N M, ∀ t ∈ Om M, piN M h t = -(bVec M 0 t * (h : Fin r → F) t) := by
    intro h t ht
    have hker : h ∈ HE M := hHE ▸ Submodule.mem_top
    have h0 := congrFun (LinearMap.mem_ker.mp hker) t
    simp only [psi, LinearMap.comp_apply, onSet_apply, ht, ite_true, LinearMap.add_apply,
      LinearMap.mulLeft_apply, Submodule.subtype_apply, Pi.add_apply, Pi.mul_apply,
      Pi.zero_apply] at h0
    linear_combination h0
  intro h
  refine ⟨hpi h, ?_⟩
  intro i hmem
  -- reduce `i = 0` to `π h`
  rcases Fin.eq_zero_or_eq_succ i with rfl | ⟨i, rfl⟩
  · have e : piJ M ⟨_, hmem⟩ = piN M h := by
      change piJ M _ = piJ M _
      congr 1
      exact Subtype.ext (by simp [ha0])
    rw [e]
    refine ⟨hpi h, fun t _ => ?_⟩
    simp [ha0]
  · rw [pi_succ M hdir h i hmem]
    refine ⟨fun t ht => ?_, fun t ht => ?_⟩
    · simp only [Pi.sub_apply, Pi.mul_apply, hpi h t ht, cVec]
      ring
    · have hY := (hrkc t).mp (satzG_mem_Yset.mp ht)
      have hc : cVec M i.succ t = 0 := by
        fin_cases i
        · exact hY.1
        · exact hY.2
      simp [hc]

end Pi

section PiNine

variable {k : Type u} [Field k]
variable {alg : BilinearAlgorithm k 3 2 9 44} {M : BilinearAlgorithm (RatFunc k) 3 2 9 44}

/-- The quadratic budgets of item 4: `bE = 0`, `EE = ⊥`, `qY = 0`. -/
theorem quadratic_budgets (hA : CaseA alg M) : bE M = 0 ∧ EE M = ⊥ ∧ qY M = 0 := by
  let : Infinite (RatFunc k) := infinite_ratFunc k
  obtain ⟨t, hgood⟩ := exists_good_direction (k := RatFunc k) M hA.scaled
  exact zero_brent_quadratic_budgets M hA.scaled hA.brentU_eq_zero hA.brentQ_eq_zero _ hgood.1

/-- Item 4. `H_E = H`, and `π` takes the values of `PiValues` on `Ω` and `Y`. -/
theorem pi_on_parts (hA : CaseA alg M) : HE M = ⊤ ∧ PiValues M := by
  obtain ⟨hbE, -, -⟩ := quadratic_budgets hA
  have hHE : HE M = ⊤ := by
    apply Submodule.eq_top_of_finrank_eq
    have := finrank_HE_add_bE M
    rw [hbE] at this
    simpa using this
  have hdir : ∀ l, directionalU M l = 0 := fun l =>
    (zero_brent_directional M hA.scaled hA.brentU_eq_zero hA.brentQ_eq_zero l).1
  exact ⟨hHE, piValues_of M hA.scaled hdir hHE⟩

end PiNine

#print axioms noCaseA_iff
#print axioms exists_caseA
#print axioms rank_3_2_9_of_noCaseA'
#print axioms nine_algorithm_length_bound_of_noCaseA'
#print axioms CaseA.v_eq
#print axioms CaseA.g_eq
#print axioms CaseA.d_eq
#print axioms CaseA.e_eq
#print axioms CaseA.hStar_eq
#print axioms CaseA.n_eq
#print axioms CaseA.s_eq
#print axioms thetaOm_apply
#print axioms lVec_direction
#print axioms cLam_direction
#print axioms pi_succ
#print axioms CaseA.brentU_eq_zero
#print axioms CaseA.brentQ_eq_zero
#print axioms frame_dims
#print axioms finrank_Kprime
#print axioms isCompl_comap_of_sup_eq
#print axioms frame_split
#print axioms piValues_of
#print axioms quadratic_budgets
#print axioms pi_on_parts

/-- Negative test of the workflow only. -/
theorem negtest_sorry : (1 : Nat) = 1 := by sorry

end YangBounds.RigidNegTest
