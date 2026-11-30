module

public import YangBounds.FamBasics
public import YangBounds.FamBrent
public import YangBounds.FamDefs
public import YangBounds.K327Fibers
public import YangBounds.K327SatzG

@[expose] public section

/-!
# D-02: statement (K2) for arbitrary `m`, `r`

Task S11-04 (stage 11, round 2, gate item 3). Plan: `lean/prosa/s11_familie3_bauplan.md`,
Section 4.3 (Glied 5) and Section 6.2 (wording): for a scaled algorithm with (FE) whose `K″`
is an `𝒜`-module, `2·(r − dim K″) ≤ |Y|`, written without subtraction as
`2r ≤ 2·dim K″ + |Y|`.

The proof follows the Lean proof of `Fam.satzG_G0_G3_fam` (`FamSatzG.lean`, parts `hG0a`,
`hG0b`, `hcover`, `hle2`, `hOmF`, `hfibYO`, `hloc`, `hsumE`, `hYge`), with `Fin r` in place of
`Fin (24 * k + 10)` and `r − dim K″` in place of `9k + 4`; the `𝒜`-module property is a
hypothesis instead of coming from `Fam.satzG_GM_fam`, and `K^r = K″ + b_0·K′` comes from
`Fam.decomp_gen` (part 1). Steps (5.1) to (5.5) of the plan. No `sorry`, no new axioms,
no `native_decide`.
-/

namespace YangBounds
namespace Fam3

open S4BedingterAusschluss K327 Fam Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- **D-02, (K2)** (Glied 5). For a scaled algorithm of length `r` for `⟨3,2,m⟩` with (FE)
whose `K″` is an `𝒜`-module: `2·(r − dim K″) ≤ |Y|`, i.e. `2r ≤ 2·dim K″ + |Y|`. -/
theorem k2 {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (hf : FiberProp alg) (hmod : IsAModule alg (Kpp alg)) :
    2 * r ≤ 2 * finrank K (Kpp alg) + (Yset alg).card := by
  classical
  obtain ⟨-, -, -, hrk12, -⟩ := scaled_basics_gen alg hs
  obtain ⟨htop, -, -, -, -, -, -⟩ := decomp_gen alg hs
  obtain ⟨-, -, hchi, -, -, hX, -⟩ :=
    fiber_decomposition (aVec alg 1) (aVec alg 2) (Kpp alg) hmod
  -- `Y` and `Ω` partition the indices
  have hYO : ∀ t, t ∈ Yset alg ∨ t ∈ Om alg := fun t => by
    rcases hrk12 t with h | h
    · exact Or.inl (satzG_mem_Yset.2 h)
    · exact Or.inr (satzG_mem_Om.2 h)
  have hnYO : ∀ t, t ∈ Om alg → t ∉ Yset alg := fun t ha hb => by
    rw [satzG_mem_Om] at ha
    rw [satzG_mem_Yset] at hb
    omega
  -- step (5.1): fibres lie in `Y` or in `Ω`; on `Ω` equal points give equal forms
  have hG0a : ∀ t t', aPoint alg t = aPoint alg t' → (t ∈ Yset alg ↔ t' ∈ Yset alg) := by
    intro t t' h
    by_cases htt : t = t'
    · rw [htt]
    rcases hf t t' htt h with he | ⟨h1, h1'⟩
    · simp only [satzG_mem_Yset, he]
    · exact ⟨fun _ => satzG_mem_Yset.2 h1', fun _ => satzG_mem_Yset.2 h1⟩
  have hG0b : ∀ t ∈ Om alg, ∀ t' ∈ Om alg, aPoint alg t = aPoint alg t' →
      alg.alpha t = alg.alpha t' := by
    intro t ht t' _ h
    by_cases htt : t = t'
    · rw [htt]
    rcases hf t t' htt h with he | ⟨h1, -⟩
    · exact he
    · exact absurd (satzG_mem_Yset.2 h1) (hnYO t ht)
  -- step (5.2): the pieces `M_ξ = χ_ξ·K″ = K″ ∩ K^{T_ξ}`
  have hchi' : ∀ ξ, (Kpp alg).map (LinearMap.mulLeft K (chi alg ξ)) =
      Kpp alg ⊓ KOn (fiber alg ξ) := fun ξ => hchi ξ
  have hKpM : Kprime alg ≤ Kpp alg := le_sup_left.trans le_sup_left
  have hdle : ∀ ξ, finrank K ↥(Kpp alg ⊓ KOn (fiber alg ξ)) ≤ (fiber alg ξ).card :=
    fun ξ => (Submodule.finrank_mono inf_le_right).trans (satzG_finrank_kOn _).le
  -- step (5.3): `K^{T_ξ} = M_ξ + b_0·M_ξ`
  have hcover : ∀ ξ, KOn (fiber alg ξ) ≤ (Kpp alg ⊓ KOn (fiber alg ξ)) ⊔
      (Kpp alg ⊓ KOn (fiber alg ξ)).map (LinearMap.mulLeft K (bVec alg 0)) := by
    intro ξ v hv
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
  have hle2 : ∀ ξ, (fiber alg ξ).card ≤ 2 * finrank K ↥(Kpp alg ⊓ KOn (fiber alg ξ)) := by
    intro ξ
    have h1 := Submodule.finrank_mono (hcover ξ)
    have h2 := Submodule.finrank_add_le_finrank_add_finrank (Kpp alg ⊓ KOn (fiber alg ξ))
      ((Kpp alg ⊓ KOn (fiber alg ξ)).map (LinearMap.mulLeft K (bVec alg 0)))
    have h3 := Submodule.finrank_map_le (LinearMap.mulLeft K (bVec alg 0))
      (Kpp alg ⊓ KOn (fiber alg ξ))
    rw [satzG_finrank_kOn] at h1
    omega
  -- step (5.4): fibres in `Ω` satisfy `M_ξ = K^{T_ξ}`
  have hOmF : ∀ ξ, fiber alg ξ ⊆ Om alg →
      Kpp alg ⊓ KOn (fiber alg ξ) = KOn (fiber alg ξ) := by
    intro ξ hsub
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
          · have hα := hG0b t (hsub ht) t0 (hsub ht0)
              (by rw [satzG_mem_fiber.1 ht, satzG_mem_fiber.1 ht0])
            simp only [bVec, hα]
          · rw [mem_KOn.1 hxT t ht, mul_zero, mul_zero]
        rw [hc]
        exact Submodule.smul_mem _ _ hx
    exact (hcover ξ).trans (sup_le le_rfl hb)
  -- step (5.5): the sums over all fibres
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
  have hfibYO : ∀ ξ, fiber alg ξ ⊆ Yset alg ∨ fiber alg ξ ⊆ Om alg := by
    intro ξ
    by_cases hY : ∃ t0, aPoint alg t0 = ξ ∧ t0 ∈ Yset alg
    · obtain ⟨t0, ht0, hy⟩ := hY
      left
      intro t ht
      exact (hG0a t0 t (by rw [ht0, satzG_mem_fiber.1 ht])).1 hy
    · right
      intro t ht
      rcases hYO t with h | h
      · exact absurd ⟨t, satzG_mem_fiber.1 ht, h⟩ hY
      · exact h
  -- the local inequality `2·(|T_ξ| − d_ξ) ≤ |T_ξ ∩ Y|`
  have hloc : ∀ ξ, 2 * ((fiber alg ξ).card - finrank K ↥(Kpp alg ⊓ KOn (fiber alg ξ))) ≤
      ({t ∈ Yset alg | aPoint alg t = ξ} : Finset (Fin r)).card := by
    intro ξ
    rcases hfibYO ξ with hsub | hsub
    · rw [hfib_eq _ ξ (fun t ht => hsub (satzG_mem_fiber.2 ht))]
      have := hle2 ξ
      omega
    · rw [hOmF ξ hsub, satzG_finrank_kOn]
      omega
  have hsplit : ∑ ξ ∈ I, (fiber alg ξ).card =
      ∑ ξ ∈ I, finrank K ↥(Kpp alg ⊓ KOn (fiber alg ξ)) +
        ∑ ξ ∈ I, ((fiber alg ξ).card - finrank K ↥(Kpp alg ⊓ KOn (fiber alg ξ))) := by
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun ξ _ => ?_
    have := hdle ξ
    omega
  have hYge : 2 * ∑ ξ ∈ I,
      ((fiber alg ξ).card - finrank K ↥(Kpp alg ⊓ KOn (fiber alg ξ))) ≤ (Yset alg).card := by
    rw [← hsumY, Finset.mul_sum]
    exact Finset.sum_le_sum fun ξ _ => hloc ξ
  rw [hsumT, hsumD] at hsplit
  omega

end Fam3
end YangBounds
