module

public import YangBounds.R328D
public import YangBounds.Fam3K1
public import YangBounds.Fam3K2

@[expose] public section

/-!
# L-11, L-12, L-13, L-15: fibres, the equality case of (K2), `D = U × U`, `K^Ω ⊆ K″`

Task S12-10 (stage 12, round 3): skeleton, statements L-11, L-12, L-13 and L-15 of
`lean/prosa/s12_328_bauplan.md` (Section 6.3, steps (5.1), (5.2), (5.3), (5.6); Section 11.2),
for arbitrary `m`, `r`. Proofs: task S12-12 (stage 12, round 4), statements unchanged; helpers
`fas_*` in this file. No `sorry`, no new axioms, no `native_decide`.

Models: the steps `hG0a`, `hG0b`, `hfibYO`, `hchi'`, `hcover`, `hle2`, `hOmF`, `hsumD`, `hsumT`,
`hYge` in the proof of `Fam3.k2` (`Fam3K2.lean`).

* L-11 (`fibers_YO`, (5.1)): every fibre lies in `Y` or in `Ω`; on `Ω` the form is constant
  on the fibre.
* L-12 (`k2_eq_fiber`, (5.2)): if `K″` is an `𝒜`-module and equality holds in (K2), then on
  every fibre `T ⊆ Y`, `x, b_0·x ∈ M_T = K″ ∩ K^T` forces `x = 0` ((5.2 e)). Step (5.2 b) uses
  both inclusions `K^T = M_T + b_0·M_T`; `M_T + b_0·M_T ⊆ K^T` holds because `M_T ⊆ K^T` and
  `K^T` is closed under multiplication by `b_0`.
* L-13 (`dsp_eq_prod`, (5.3)): under the same hypotheses `D = U × U`.
* L-15 (`KOn_Om_le_Kpp`, (5.6)): `K^Ω ⊆ K″` if `K″` is an `𝒜`-module.
-/

namespace YangBounds
namespace R328

open S4BedingterAusschluss K327 Fam Fam3 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-! ## Helpers (in this file) -/

section Helpers

variable {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)

/-- Under (SC), every index lies in `Y` or in `Ω`. -/
theorem fas_mem_Y_or_Om (hs : Scaled alg) (t : Fin r) : t ∈ Yset alg ∨ t ∈ Om alg := by
  obtain ⟨-, -, -, hrk12, -⟩ := scaled_basics_gen alg hs
  rcases hrk12 t with h | h
  · exact Or.inl (satzG_mem_Yset.2 h)
  · exact Or.inr (satzG_mem_Om.2 h)

/-- `Y` and `Ω` are disjoint. -/
theorem fas_not_mem_Y_of_Om {t : Fin r} (ht : t ∈ Om alg) : t ∉ Yset alg := fun hb => by
  rw [satzG_mem_Om] at ht
  rw [satzG_mem_Yset] at hb
  omega

/-- Under (FE), `t ∈ Y ↔ t' ∈ Y` for indices with the same `a`-point. -/
theorem fas_Y_iff (hf : FiberProp alg) {t t' : Fin r} (h : aPoint alg t = aPoint alg t') :
    t ∈ Yset alg ↔ t' ∈ Yset alg := by
  by_cases htt : t = t'
  · rw [htt]
  rcases hf t t' htt h with he | ⟨h1, h1'⟩
  · simp only [satzG_mem_Yset, he]
  · exact ⟨fun _ => satzG_mem_Yset.2 h1', fun _ => satzG_mem_Yset.2 h1⟩

/-- Step (5.2): `K^{T_ξ} ⊆ M_ξ + b_0·M_ξ` with `M_ξ = K″ ∩ K^{T_ξ}` (model: `hcover` in
`Fam3.k2`). -/
theorem fas_cover (hs : Scaled alg) (hmod : IsAModule alg (Kpp alg)) (ξ : Fin 2 → K) :
    KOn (fiber alg ξ) ≤ (Kpp alg ⊓ KOn (fiber alg ξ)) ⊔
      (Kpp alg ⊓ KOn (fiber alg ξ)).map (LinearMap.mulLeft K (bVec alg 0)) := by
  obtain ⟨htop, -, -, -, -, -, -⟩ := decomp_gen alg hs
  obtain ⟨-, -, hchi, -, -, -, -⟩ :=
    fiber_decomposition (aVec alg 1) (aVec alg 2) (Kpp alg) hmod
  have hchi' : ∀ ξ, (Kpp alg).map (LinearMap.mulLeft K (chi alg ξ)) =
      Kpp alg ⊓ KOn (fiber alg ξ) := fun ξ => hchi ξ
  have hKpM : Kprime alg ≤ Kpp alg := le_sup_left.trans le_sup_left
  intro v hv
  have hvtop : v ∈ Kpp alg ⊔ (Kprime alg).map (LinearMap.mulLeft K (bVec alg 0)) := by
    rw [htop]
    exact Submodule.mem_top
  obtain ⟨k, hk, y, hy, hky⟩ := Submodule.mem_sup.1 hvtop
  obtain ⟨k', hk', hy'⟩ := Submodule.mem_map.1 hy
  rw [LinearMap.mulLeft_apply] at hy'
  have hv' : v = chi alg ξ * k + bVec alg 0 * (chi alg ξ * k') := by
    have e : chi alg ξ * v = v := by
      funext t
      by_cases ht : aPoint alg t = ξ
      · rw [Pi.mul_apply, satzG_chi_of_mem ht, one_mul]
      · rw [Pi.mul_apply, satzG_chi_of_not_mem ht, zero_mul,
          mem_KOn.1 hv t (fun h => ht (satzG_mem_fiber.1 h))]
    rw [← e, ← hky, ← hy']
    ring
  rw [hv']
  refine Submodule.add_mem_sup ?_ ?_
  · rw [← hchi' ξ]
    exact Submodule.mem_map_of_mem hk
  · have hm : chi alg ξ * k' ∈ Kpp alg ⊓ KOn (fiber alg ξ) := by
      rw [← hchi' ξ]
      exact Submodule.mem_map_of_mem (hKpM hk')
    exact Submodule.mem_map_of_mem hm

end Helpers

/-- **L-11** ((5.1)). Under (SC) and (FE), every fibre lies in `Y` or in `Ω`, and for `t ∈ Ω`
every index `t′` with the same `a`-point has the same form `α_{t′} = α_t`. -/
theorem fibers_YO {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (hf : FiberProp alg) :
    (∀ ξ, fiber alg ξ ⊆ Yset alg ∨ fiber alg ξ ⊆ Om alg) ∧
      ∀ t ∈ Om alg, ∀ t', aPoint alg t = aPoint alg t' → alg.alpha t' = alg.alpha t := by
  refine ⟨fun ξ => ?_, fun t ht t' h => ?_⟩
  · by_cases hY : ∃ t0, aPoint alg t0 = ξ ∧ t0 ∈ Yset alg
    · obtain ⟨t0, ht0, hy⟩ := hY
      left
      intro t ht
      exact (fas_Y_iff alg hf (by rw [ht0, satzG_mem_fiber.1 ht])).1 hy
    · right
      intro t ht
      rcases fas_mem_Y_or_Om alg hs t with h | h
      · exact absurd ⟨t, satzG_mem_fiber.1 ht, h⟩ hY
      · exact h
  · by_cases htt : t = t'
    · rw [htt]
    rcases hf t t' htt h with he | ⟨h1, -⟩
    · exact he.symm
    · exact absurd (satzG_mem_Yset.2 h1) (fas_not_mem_Y_of_Om alg ht)

/-- Step (5.4): fibres in `Ω` satisfy `M_ξ = K^{T_ξ}` (model: `hOmF` in `Fam3.k2`). -/
theorem fas_Om_eq {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (hf : FiberProp alg) (hmod : IsAModule alg (Kpp alg)) (ξ : Fin 2 → K)
    (hsub : fiber alg ξ ⊆ Om alg) :
    Kpp alg ⊓ KOn (fiber alg ξ) = KOn (fiber alg ξ) := by
  refine le_antisymm inf_le_right ?_
  have hb : (Kpp alg ⊓ KOn (fiber alg ξ)).map (LinearMap.mulLeft K (bVec alg 0)) ≤
      Kpp alg ⊓ KOn (fiber alg ξ) := by
    rintro _ ⟨x, hx, rfl⟩
    have hxT := (Submodule.mem_inf.1 hx).2
    rcases (fiber alg ξ).eq_empty_or_nonempty with he | ⟨t0, ht0⟩
    · have hx0 : x = 0 := funext fun t => mem_KOn.1 hxT t (by simp [he])
      simp [hx0]
    · have hc : LinearMap.mulLeft K (bVec alg 0) x = bVec alg 0 t0 • x := by
        funext t
        rw [LinearMap.mulLeft_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul]
        by_cases ht : t ∈ fiber alg ξ
        · have hα := (fibers_YO alg hs hf).2 t0 (hsub ht0) t
            (by rw [satzG_mem_fiber.1 ht, satzG_mem_fiber.1 ht0])
          simp only [bVec, hα]
        · rw [mem_KOn.1 hxT t ht, mul_zero, mul_zero]
      rw [hc]
      exact Submodule.smul_mem _ _ hx
  exact (fas_cover alg hs hmod ξ).trans (sup_le le_rfl hb)

/-- In the equality case of (K2), every fibre `T ⊆ Y` has `|T| = 2·dim M_T` (from the local
inequalities of `Fam3.k2`, steps (5.3) to (5.5), summed with equality). -/
theorem fas_Y_card {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (hf : FiberProp alg) (hmod : IsAModule alg (Kpp alg))
    (heq : 2 * r = 2 * finrank K (Kpp alg) + (Yset alg).card) (ξ : Fin 2 → K)
    (hT : fiber alg ξ ⊆ Yset alg) :
    (fiber alg ξ).card = 2 * finrank K ↥(Kpp alg ⊓ KOn (fiber alg ξ)) := by
  classical
  obtain ⟨-, -, -, -, -, hX, -⟩ :=
    fiber_decomposition (aVec alg 1) (aVec alg 2) (Kpp alg) hmod
  have hdle : ∀ ξ, finrank K ↥(Kpp alg ⊓ KOn (fiber alg ξ)) ≤ (fiber alg ξ).card :=
    fun ξ => (Submodule.finrank_mono inf_le_right).trans (satzG_finrank_kOn _).le
  have hle2 : ∀ ξ, (fiber alg ξ).card ≤ 2 * finrank K ↥(Kpp alg ⊓ KOn (fiber alg ξ)) := by
    intro ξ
    have h1 := Submodule.finrank_mono (fas_cover alg hs hmod ξ)
    have h2 := Submodule.finrank_add_le_finrank_add_finrank (Kpp alg ⊓ KOn (fiber alg ξ))
      ((Kpp alg ⊓ KOn (fiber alg ξ)).map (LinearMap.mulLeft K (bVec alg 0)))
    have h3 := Submodule.finrank_map_le (LinearMap.mulLeft K (bVec alg 0))
      (Kpp alg ⊓ KOn (fiber alg ξ))
    rw [satzG_finrank_kOn] at h1
    omega
  obtain ⟨hXu, hXd, -⟩ := hX Finset.univ (fun _ _ _ => by simp)
  have hU : KOn (K := K) (Finset.univ : Finset (Fin r)) = ⊤ := by
    ext v
    simp [mem_KOn]
  rw [hXu, hU, inf_top_eq] at hXd
  set I := Finset.univ.image (pointOf (aVec alg 1) (aVec alg 2)) with hI
  have hIall : ∀ t, aPoint alg t ∈ I := fun t => Finset.mem_image_of_mem _ (Finset.mem_univ t)
  have hsumD : ∑ ξ ∈ I, finrank K ↥(Kpp alg ⊓ KOn (fiber alg ξ)) = finrank K (Kpp alg) :=
    hXd.symm
  have hfib_eq : ∀ (s : Finset (Fin r)) ξ, (∀ t, aPoint alg t = ξ → t ∈ s) →
      ({t ∈ s | aPoint alg t = ξ} : Finset (Fin r)) = fiber alg ξ := by
    intro s ξ hs'
    ext t
    rw [Finset.mem_filter, satzG_mem_fiber]
    exact ⟨fun h => h.2, fun h => ⟨hs' t h, h⟩⟩
  have hsumT : ∑ ξ ∈ I, (fiber alg ξ).card = r := by
    have := Finset.card_eq_sum_card_fiberwise (f := aPoint alg) (s := Finset.univ) (t := I)
      (fun t _ => hIall t)
    rw [Finset.card_univ, Fintype.card_fin] at this
    refine Eq.trans (Finset.sum_congr rfl fun ξ _ => ?_) this.symm
    rw [hfib_eq Finset.univ ξ (fun t _ => Finset.mem_univ t)]
  have hsumY : ∑ ξ ∈ I, ({t ∈ Yset alg | aPoint alg t = ξ} : Finset (Fin r)).card =
      (Yset alg).card :=
    (Finset.card_eq_sum_card_fiberwise (fun t _ => hIall t)).symm
  have hfibYO := (fibers_YO alg hs hf).1
  have hloc : ∀ ξ, 2 * ((fiber alg ξ).card - finrank K ↥(Kpp alg ⊓ KOn (fiber alg ξ))) ≤
      ({t ∈ Yset alg | aPoint alg t = ξ} : Finset (Fin r)).card := by
    intro ξ
    rcases hfibYO ξ with hsub | hsub
    · rw [hfib_eq _ ξ (fun t ht => hsub (satzG_mem_fiber.2 ht))]
      have := hle2 ξ
      omega
    · rw [fas_Om_eq alg hs hf hmod ξ hsub, satzG_finrank_kOn]
      omega
  have hsplit : ∑ ξ ∈ I, (fiber alg ξ).card =
      ∑ ξ ∈ I, finrank K ↥(Kpp alg ⊓ KOn (fiber alg ξ)) +
        ∑ ξ ∈ I, ((fiber alg ξ).card - finrank K ↥(Kpp alg ⊓ KOn (fiber alg ξ))) := by
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun ξ _ => ?_
    have := hdle ξ
    omega
  rw [hsumT, hsumD] at hsplit
  have hsumE : ∑ ξ ∈ I,
      2 * ((fiber alg ξ).card - finrank K ↥(Kpp alg ⊓ KOn (fiber alg ξ))) =
      ∑ ξ ∈ I, ({t ∈ Yset alg | aPoint alg t = ξ} : Finset (Fin r)).card := by
    rw [hsumY, ← Finset.mul_sum]
    omega
  have hall := (Finset.sum_eq_sum_iff_of_le fun ξ _ => hloc ξ).1 hsumE
  have hdξ := hdle ξ
  by_cases hξ : ξ ∈ I
  · have h1 := hall ξ hξ
    rw [hfib_eq _ ξ (fun t ht => hT (satzG_mem_fiber.2 ht))] at h1
    omega
  · have he : fiber alg ξ = ∅ := by
      refine Finset.eq_empty_of_forall_notMem fun t ht => hξ ?_
      rw [← satzG_mem_fiber.1 ht]
      exact hIall t
    rw [he] at hdξ ⊢
    simp only [Finset.card_empty] at hdξ ⊢
    omega

/-- **L-12** ((5.2), equality case of (K2)). Under (SC) and (FE), if `K″` is an `𝒜`-module and
`2r = 2·dim K″ + |Y|`, then for every fibre `T ⊆ Y` and `x, y ∈ K″ ∩ K^T` with `b_0·x = y`
we have `x = 0`. -/
theorem k2_eq_fiber {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (hf : FiberProp alg) (hmod : IsAModule alg (Kpp alg))
    (heq : 2 * r = 2 * finrank K (Kpp alg) + (Yset alg).card) (ξ : Fin 2 → K)
    (hT : fiber alg ξ ⊆ Yset alg) {x y : Fin r → K}
    (hx : x ∈ Kpp alg ⊓ KOn (fiber alg ξ)) (hy : y ∈ Kpp alg ⊓ KOn (fiber alg ξ))
    (hxy : bVec alg 0 * x = y) : x = 0 := by
  have hcard := fas_Y_card alg hs hf hmod heq ξ hT
  have h1 := Submodule.finrank_mono (fas_cover alg hs hmod ξ)
  rw [satzG_finrank_kOn] at h1
  set M := Kpp alg ⊓ KOn (fiber alg ξ) with hM
  set f := LinearMap.mulLeft K (bVec alg 0) with hfdef
  have h2 := Submodule.finrank_sup_add_finrank_inf_eq M (M.map f)
  have h3 := LinearMap.finrank_range_add_finrank_ker (f.domRestrict M)
  rw [LinearMap.range_domRestrict] at h3
  -- `M ∩ b_0·M = 0` and `b_0·` is injective on `M`
  have hi : finrank K ↥(M ⊓ M.map f) = 0 := by omega
  have hk : finrank K ↥(LinearMap.ker (f.domRestrict M)) = 0 := by omega
  have hb0 : bVec alg 0 * x = 0 := by
    have hmem : bVec alg 0 * x ∈ M ⊓ M.map f :=
      ⟨hxy ▸ hy, Submodule.mem_map_of_mem hx⟩
    rw [Submodule.finrank_eq_zero] at hi
    rw [hi] at hmem
    exact (Submodule.mem_bot K).1 hmem
  rw [Submodule.finrank_eq_zero] at hk
  have hker : (⟨x, hx⟩ : ↥M) ∈ LinearMap.ker (f.domRestrict M) := by
    rw [LinearMap.mem_ker, LinearMap.domRestrict_apply]
    exact hb0
  rw [hk] at hker
  have := (Submodule.mem_bot K).1 hker
  exact congrArg Subtype.val this

/-- **L-13** ((5.3)). Under the hypotheses of L-12, `D = U × U` with `U = K′ ∩ K^Ω`. -/
theorem dsp_eq_prod {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (hf : FiberProp alg) (hmod : IsAModule alg (Kpp alg))
    (heq : 2 * r = 2 * finrank K (Kpp alg) + (Yset alg).card) :
    Dsp alg = (Usp alg).prod (Usp alg) := by
  obtain ⟨-, -, hchi, -, -, -, -⟩ :=
    fiber_decomposition (aVec alg 1) (aVec alg 2) (Kpp alg) hmod
  have hchi' : ∀ ξ, (Kpp alg).map (LinearMap.mulLeft K (chi alg ξ)) =
      Kpp alg ⊓ KOn (fiber alg ξ) := fun ξ => hchi ξ
  have hKpM : Kprime alg ≤ Kpp alg := le_sup_left.trans le_sup_left
  ext ⟨u, s⟩
  simp only [Dsp, Usp, Submodule.mem_inf, Submodule.mem_prod, LinearMap.mem_ker,
    LinearMap.comp_apply]
  constructor
  · rintro ⟨⟨hu, hs'⟩, hG⟩
    have hGt : ∀ t ∈ Yset alg, bVec alg 0 t * u t = s t := by
      intro t ht
      have := congrFun hG t
      simp only [onSet_apply, ht, ↓reduceIte, Gmap_apply] at this
      simp only [Pi.sub_apply, Pi.mul_apply, Pi.zero_apply] at this
      exact sub_eq_zero.1 this
    -- on every `t ∈ Y`, `u t = 0` and `s t = 0`
    have hY0 : ∀ t ∈ Yset alg, u t = 0 ∧ s t = 0 := by
      intro t ht
      set ξ := aPoint alg t with hξ
      have htT : t ∈ fiber alg ξ := satzG_mem_fiber.2 rfl
      have hTY : fiber alg ξ ⊆ Yset alg := by
        rcases (fibers_YO alg hs hf).1 ξ with h | h
        · exact h
        · exact absurd ht (fas_not_mem_Y_of_Om alg (h htT))
      have hx : chi alg ξ * u ∈ Kpp alg ⊓ KOn (fiber alg ξ) := by
        rw [← hchi' ξ]
        exact Submodule.mem_map_of_mem (hKpM hu)
      have hy : chi alg ξ * s ∈ Kpp alg ⊓ KOn (fiber alg ξ) := by
        rw [← hchi' ξ]
        exact Submodule.mem_map_of_mem (hKpM hs')
      have hxy : bVec alg 0 * (chi alg ξ * u) = chi alg ξ * s := by
        funext t'
        simp only [Pi.mul_apply]
        by_cases ht' : aPoint alg t' = ξ
        · rw [satzG_chi_of_mem ht', one_mul, one_mul]
          exact hGt t' (hTY (satzG_mem_fiber.2 ht'))
        · rw [satzG_chi_of_not_mem ht', zero_mul, zero_mul, mul_zero]
      have hx0 := k2_eq_fiber alg hs hf hmod heq ξ hTY hx hy hxy
      have hut : u t = 0 := by
        have := congrFun hx0 t
        rwa [Pi.mul_apply, satzG_chi_of_mem rfl, one_mul] at this
      refine ⟨hut, ?_⟩
      rw [← hGt t ht, hut, mul_zero]
    have hOm : ∀ t, t ∉ Om alg → t ∈ Yset alg := fun t ht =>
      (fas_mem_Y_or_Om alg hs t).resolve_right ht
    exact ⟨⟨hu, mem_KOn.2 fun t ht => (hY0 t (hOm t ht)).1⟩,
      ⟨hs', mem_KOn.2 fun t ht => (hY0 t (hOm t ht)).2⟩⟩
  · rintro ⟨⟨hu, huO⟩, ⟨hs', hsO⟩⟩
    refine ⟨⟨hu, hs'⟩, ?_⟩
    funext t
    rw [onSet_apply, Pi.zero_apply]
    split_ifs with ht
    · have hn : t ∉ Om alg := fun h => fas_not_mem_Y_of_Om alg h ht
      rw [Gmap_apply]
      simp only [Pi.sub_apply, Pi.mul_apply, mem_KOn.1 huO t hn, mem_KOn.1 hsO t hn,
        mul_zero, sub_zero]
    · rfl

/-- **L-15** ((5.6)). Under (SC) and (FE), if `K″` is an `𝒜`-module, then `K^Ω ⊆ K″`. -/
theorem KOn_Om_le_Kpp {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (hf : FiberProp alg) (hmod : IsAModule alg (Kpp alg)) :
    KOn (Om alg) ≤ Kpp alg := by
  classical
  intro v hv
  rw [pi_eq_sum_univ v]
  refine Submodule.sum_mem _ fun t _ => ?_
  by_cases ht : t ∈ Om alg
  · refine Submodule.smul_mem _ _ ?_
    set ξ := aPoint alg t with hξ
    have htT : t ∈ fiber alg ξ := satzG_mem_fiber.2 rfl
    have hTO : fiber alg ξ ⊆ Om alg := by
      rcases (fibers_YO alg hs hf).1 ξ with h | h
      · exact absurd (h htT) (fas_not_mem_Y_of_Om alg ht)
      · exact h
    have hmem : (fun j => if t = j then (1 : K) else 0) ∈ KOn (fiber alg ξ) := by
      refine mem_KOn.2 fun j hj => ?_
      split_ifs with htj
      · subst htj
        exact absurd htT hj
      · rfl
    rw [← fas_Om_eq alg hs hf hmod ξ hTO] at hmem
    exact hmem.1
  · rw [mem_KOn.1 hv t ht, zero_smul]
    exact Submodule.zero_mem _

end R328
end YangBounds
