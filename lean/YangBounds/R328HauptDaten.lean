module

public import YangBounds.R328Defs
public import YangBounds.Fam3K1
public import YangBounds.Fam3K2
public import YangBounds.Fam3K3
public import YangBounds.Fam3Kpp
public import YangBounds.Fam3Spaces
public import YangBounds.R328Fasern
public import YangBounds.R328Raeume
public import YangBounds.R328Einschr

@[expose] public section

/-!
# L-24, L-25: the numbers and the support in the main case `|Y| = 28`

Task S12-10 (stage 12, round 3): skeleton, statements L-24 and L-25 of
`lean/prosa/s12_328_bauplan.md` (Section 6.3, steps (5.0), (5.4), (5.12); Section 11.2), for an
algorithm of length 39 for `⟨3,2,8⟩`. Proved in task S12-15 (stage 12, round 4); no `sorry` of
their own.

* L-24 (`haupt_data`, (5.0)): case 1 of (V1), equality in (V3), `K″ = K′ + Z`, `|Ω| = 11`.
  From `Fam3.spaces_fam3`, `Fam3.kpp_fam3` (`k = 1`), `Fam3.k1`, `Fam3.k2`, `Fam.decomp_gen`.
* L-25 (`haupt_support`, (5.4), (5.12)): `U = K·x`, `x` non-zero on all of `Ω`, every fibre in
  `Ω` has one element. From (D1) (`R328.d1`), L-13, L-14, L-15, L-16, L-17, L-18, L-19, L-20.
-/

namespace YangBounds
namespace R328

open S4BedingterAusschluss K327 Fam Fam3 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- **L-24** ((5.0)). For an algorithm of length 39 for `⟨3,2,8⟩` with (SC), (SN2), (FE) and
`|Y| = 28`: `dim K′ = 15`, `dim D_N = 4`, `dim V_0 = 2`, `dim J³_0 = 10`, `dim K″ = 25`, `K″` is
an `𝒜`-module, `K″ = K′ + Θ(J³_0)` and `|Ω| = 11`. -/
theorem haupt_data (alg : BilinearAlgorithm K 3 2 8 39) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) (hY : (Yset alg).card = 28) :
    finrank K (Kprime alg) = 15 ∧ finrank K (f0N alg) = 4 ∧ finrank K (V0 alg) = 2 ∧
      finrank K (J30 alg) = 10 ∧ finrank K (Kpp alg) = 25 ∧ IsAModule alg (Kpp alg) ∧
      Kpp alg = Kprime alg ⊔ (J30 alg).map (Theta alg) ∧ (Om alg).card = 11 := by
  classical
  -- (V1): `dim K′ = 15` and the two cases (stage 11, `k = 1`)
  obtain ⟨hKp, hcases⟩ := spaces_fam3 1 le_rfl alg hs h2
  have hKp' : finrank K (Kprime alg) = 15 := hKp
  have hkpp : finrank K (Kpp alg) = finrank K (Kprime alg) + finrank K (J30 alg) :=
    kpp_fam3 1 le_rfl alg hs h2
  -- (V2): `K″` is an `𝒜`-module, `Θ(J³_0) ∩ K′ = 0`
  obtain ⟨hZK, hdisj, -, hmodimp⟩ := k1 alg hs
  have hmod := hmodimp hkpp
  -- (V3)
  have hk2 : 2 * 39 ≤ 2 * finrank K (Kpp alg) + (Yset alg).card := k2 alg hs hf hmod
  -- case 2 is impossible, so case 1
  have hc1 : finrank K (f0N alg) = 4 ∧ finrank K (V0 alg) = 2 ∧ finrank K (J30 alg) = 10 := by
    rcases hcases with ⟨hN, hV, hJ⟩ | ⟨-, -, hJ⟩
    · exact ⟨hN, by simpa using hV, hJ⟩
    · exfalso
      have hJ' : finrank K (J30 alg) = 9 := hJ
      omega
  obtain ⟨hN, hV, hJ⟩ := hc1
  have hKpp : finrank K (Kpp alg) = 25 := by omega
  -- `K″ = K′ + Θ(J³_0)`
  obtain ⟨-, -, -, hinj, -, -, -⟩ := decomp_gen alg hs
  have ha0 : aVec alg 0 = 1 := basics_aVec_zero alg hs
  have hZle : (J30 alg).map (Theta alg) ≤ Kpp alg := by
    rintro _ ⟨j, hj, rfl⟩
    have := hZK j hj 0
    rwa [ha0, one_mul] at this
  have hKle : Kprime alg ≤ Kpp alg := le_sup_left.trans le_sup_left
  have hZrank : finrank K ((J30 alg).map (Theta alg)) = finrank K (J30 alg) := by
    have hinj' : Function.Injective ((Theta alg).comp (J30 alg).subtype) := by
      intro a b hab
      exact Subtype.ext (hinj a.2 b.2 hab)
    rw [← LinearMap.finrank_range_of_inj hinj', LinearMap.range_comp, Submodule.range_subtype]
  have hsupr : finrank K ↥(Kprime alg ⊔ (J30 alg).map (Theta alg)) = 25 := by
    have h := Submodule.finrank_sup_add_finrank_inf_eq (Kprime alg) ((J30 alg).map (Theta alg))
    rw [disjoint_iff.mp hdisj, finrank_bot, hZrank] at h
    omega
  have hKeq : Kpp alg = Kprime alg ⊔ (J30 alg).map (Theta alg) :=
    (Submodule.eq_of_le_of_finrank_eq (sup_le hKle hZle) (by rw [hsupr, hKpp])).symm
  -- `|Ω| = 39 − 28`
  have hcard : (Yset alg).card + (Om alg).card = 39 := by
    obtain ⟨-, -, -, hrk12, -⟩ := scaled_basics_gen alg hs
    have hOm : Om alg = Finset.univ.filter (fun t => ¬ (coeffMat (alg.alpha t)).rank = 1) := by
      unfold Om
      refine Finset.filter_congr fun t _ => ?_
      rcases hrk12 t with h | h <;> simp [h]
    rw [hOm, Yset, Finset.card_filter_add_card_filter_not, Finset.card_univ, Fintype.card_fin]
  exact ⟨hKp', hN, hV, hJ, hKpp, hmod, hKeq, by omega⟩

/-- **L-25** ((5.4), (5.12)). Under the hypotheses of L-24 there is `x` with `U = K·x`,
`x(z) ≠ 0` for every `z ∈ Ω`, and every fibre through a point of `Ω` is a single index. -/
theorem haupt_support (alg : BilinearAlgorithm K 3 2 8 39) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) (hY : (Yset alg).card = 28) :
    ∃ x : Fin 39 → K, Usp alg = K ∙ x ∧
      ∀ z ∈ Om alg, x z ≠ 0 ∧ fiber alg (aPoint alg z) = {z} := by
  classical
  obtain ⟨hKp, hN, hV, hJ, hKpp, hmod, hKeq, -⟩ := haupt_data alg hs h2 hf hY
  have heq : 2 * 39 = 2 * finrank K (Kpp alg) + (Yset alg).card := by rw [hKpp, hY]
  -- (5.3) `D = U × U`
  have hD : Dsp alg = (Usp alg).prod (Usp alg) := dsp_eq_prod alg hs hf hmod heq
  -- (5.4) `dim U = 1`
  have hU1 : finrank K (Usp alg) = 1 := by
    have h1 := d1 alg hs
    have hprod : finrank K ↥((Usp alg).prod (Usp alg)) = 2 * finrank K (Usp alg) := by
      have hinj : Function.Injective ((Usp alg).subtype.prodMap (Usp alg).subtype) := by
        rintro ⟨a, b⟩ ⟨a', b'⟩ hab
        simp only [LinearMap.prodMap_apply, Submodule.subtype_apply, Prod.mk.injEq] at hab
        exact Prod.ext (Subtype.ext hab.1) (Subtype.ext hab.2)
      rw [← Submodule.range_subtype (Usp alg), ← LinearMap.range_prodMap,
        LinearMap.finrank_range_of_inj hinj, Module.finrank_prod, Submodule.range_subtype]
      ring
    rw [hD, hY, hKp, hprod] at h1
    omega
  obtain ⟨v, hv0, hvspan⟩ := finrank_eq_one_iff'.mp hU1
  have hUx : Usp alg = K ∙ (v : Fin 39 → K) := by
    apply le_antisymm
    · intro w hw
      obtain ⟨c, hc⟩ := hvspan ⟨w, hw⟩
      rw [Submodule.mem_span_singleton]
      exact ⟨c, congrArg Subtype.val hc⟩
    · rw [Submodule.span_le, Set.singleton_subset_iff]
      exact v.2
  refine ⟨v, hUx, ?_⟩
  -- the spaces of (5.7) to (5.11)
  have hV0ne : V0 alg ≠ ⊥ := by
    intro h
    rw [h, finrank_bot] at hV
    omega
  have hJd : J30 alg = (cube (f0N alg)).map (delta alg) := J30_eq_delta alg hs (by omega)
  have hNd : f0N alg = subP1 alg (V0 alg) := f0N_eq_subP1 alg hs h2 hV0ne (by omega)
  have hOmU := KOn_Om_le_U_sup_Z alg hs hf hmod hKeq
  have hYO := (fibers_YO alg hs hf).1
  intro z hz
  set ξ := aPoint alg z with hξ
  have hmemf : ∀ t, t ∈ fiber alg ξ ↔ aPoint alg t = ξ := by
    intro t
    simp [fiber, fiberSet, aPoint_eq_pointOf]
  have hzT : z ∈ fiber alg ξ := (hmemf z).2 rfl
  have hT : fiber alg ξ ⊆ Om alg := by
    rcases hYO ξ with h | h
    · exfalso
      have hzY := h hzT
      simp only [Yset, Om, Finset.mem_filter, Finset.mem_univ, true_and] at hzY hz
      rw [hzY] at hz
      exact absurd hz (by norm_num)
    · exact h
  have hchi : ∀ t, chi alg ξ t = if t ∈ fiber alg ξ then 1 else 0 := by
    intro t
    simp only [chi, fiberInd, hmemf, aPoint_eq_pointOf]
  -- (5.12): every `w ∈ K^T` is a multiple of `χ_T·x`
  have hkey : ∀ w ∈ KOn (fiber alg ξ), ∃ c : K, w = c • (chi alg ξ * (v : Fin 39 → K)) := by
    intro w hw
    have hwOm : w ∈ KOn (Om alg) := fun t ht => hw t (fun h' => ht (hT h'))
    obtain ⟨u, hu, ζ, hζ, huζ⟩ := Submodule.mem_sup.mp (hOmU hwOm)
    have h1 : chi alg ξ * ζ ∈ (V0 alg).map (LinearMap.mulLeft K (chi alg ξ)) :=
      chi_Z_le alg hs hf ξ hT hJd hNd ⟨ζ, hζ, rfl⟩
    obtain ⟨u', hu', hu'eq⟩ :=
      chi_V0_le alg hs hf hD.le ξ hT h1
    simp only [LinearMap.mulLeft_apply] at hu'eq
    have hchiw : chi alg ξ * w = w := by
      funext t
      rw [Pi.mul_apply, hchi]
      split_ifs with ht
      · rw [one_mul]
      · rw [zero_mul, hw t ht]
    have huu : u + u' ∈ K ∙ (v : Fin 39 → K) := hUx ▸ Submodule.add_mem _ hu hu'
    obtain ⟨c, hc⟩ := Submodule.mem_span_singleton.mp huu
    refine ⟨c, ?_⟩
    rw [← hchiw, ← huζ, mul_add, ← hu'eq, ← mul_add, ← hc, mul_smul_comm]
  have hsingle : ∀ t ∈ fiber alg ξ, Pi.single t (1 : K) ∈ KOn (fiber alg ξ) := by
    intro t ht t' ht'
    have : t' ≠ t := fun h => ht' (h ▸ ht)
    simp [this]
  have hxz : (v : Fin 39 → K) z ≠ 0 := by
    intro h0
    obtain ⟨c, hc⟩ := hkey _ (hsingle z hzT)
    have := congrFun hc z
    simp [h0] at this
  refine ⟨hxz, ?_⟩
  ext t
  simp only [Finset.mem_singleton]
  constructor
  · intro ht
    by_contra htz
    obtain ⟨c, hc⟩ := hkey _ (hsingle t ht)
    have hcz := congrFun hc z
    have hct := congrFun hc t
    simp only [Pi.single_apply, Ne.symm htz, ite_false, Pi.smul_apply, Pi.mul_apply, hchi,
      hzT, ht, ite_true, one_mul, smul_eq_mul] at hcz hct
    rcases mul_eq_zero.mp hcz.symm with hc0 | hc0
    · rw [hc0, zero_mul] at hct
      exact one_ne_zero hct
    · exact hxz hc0
  · rintro rfl
    exact hzT

end R328
end YangBounds
