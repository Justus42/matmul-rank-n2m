module

public import YangBounds.FamGM
public import YangBounds.FamBasics
public import YangBounds.FamBrent
public import YangBounds.FamRestfall
public import YangBounds.K327Fibers
public import YangBounds.K327SatzG

@[expose] public section

/-!
# F-16: Satz G (G0) to (G3) for the family

Task S8-07 (stage 8, round 3): skeleton, statement F-16 of `lean/prosa/s8_familie_bauplan.md`
(Section 3.3, Glied 7).

Task S8-09 (stage 8, round 4): proof. It follows the Lean proof of `K327.satzG_G0_G3`
(`K327SatzG.lean`, there for `m = 7`, `r = 34` and with the hypothesis `IsW`) line by line,
with the numbers of the family: `dim K″ = 15k + 6`, `Σ_ξ (|T_ξ| − dim M_ξ) = 9k + 4`,
`|Y| = 18k + 8`, `|Ω| = 6k + 2`, `|Y| + |Ω| = 24k + 10`. Inputs: F-03 (`scaled_basics_gen`),
F-06 (`decomp_gen`, only `Θ = c_1·j_1 + c_2·j_2` on `J³_0`), F-10 (`spaces_fam`, only
`dim Θ(J³_0) = 6k + 2`), F-15 (`satzG_GM_fam`) and the general `K327.fiber_decomposition`;
the helper lemmas `K327.satzG_*` of `K327SatzG.lean` are general in `m`, `r` and reused.
-/

namespace YangBounds
namespace Fam

open S4BedingterAusschluss K327 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- **F-16** (Glied 7, Satz G (G0) to (G3) with the numbers of the family). (G0) fibres lie in
`Y` or in `Ω`, and on `Ω` equal `a`-points give equal forms; (G1) `c_1 = c_2 = 0` on `Y`,
`(c_1(z), c_2(z)) ≠ 0` on `Ω`; (G2) `|Y| = 18k + 8`, `|Ω| = 6k + 2`,
`|T_ξ| = 2·dim(χ_ξ·K″)` for fibres in `Y`; (G3) `K′ ∩ K^Ω = 0`, `K″ = K′ + K^Ω`,
`Θ(J³_0) = K^Ω`. -/
theorem satzG_G0_G3_fam (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) :
    (∀ t t', aPoint alg t = aPoint alg t' → (t ∈ Yset alg ↔ t' ∈ Yset alg)) ∧
      (∀ t ∈ Om alg, ∀ t' ∈ Om alg, aPoint alg t = aPoint alg t' →
        alg.alpha t = alg.alpha t') ∧
      (∀ t ∈ Yset alg, cVec alg 1 t = 0 ∧ cVec alg 2 t = 0) ∧
      (∀ z ∈ Om alg, cVec alg 1 z ≠ 0 ∨ cVec alg 2 z ≠ 0) ∧
      (Yset alg).card = 18 * k + 8 ∧ (Om alg).card = 6 * k + 2 ∧
      (∀ ξ : Fin 2 → K, fiber alg ξ ⊆ Yset alg →
        (fiber alg ξ).card =
          2 * finrank K ((Kpp alg).map (LinearMap.mulLeft K (chi alg ξ)))) ∧
      Disjoint (Kprime alg) (KOn (Om alg)) ∧
      Kpp alg = Kprime alg ⊔ KOn (Om alg) ∧
      (J30 alg).map (Theta alg) = KOn (Om alg) := by
  classical
  obtain ⟨-, -, -, hrk12, hrkc⟩ := scaled_basics_gen alg hs
  obtain ⟨hdimKpp, hmod, hsum, hdisj, htop⟩ := satzG_GM_fam k hk alg hs h2
  obtain ⟨-, -, hTh, -, -, -, -⟩ := decomp_gen alg hs
  obtain ⟨-, -, -, -, -, hdimT⟩ := spaces_fam k hk alg hs h2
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
  -- (G0)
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
  -- (G1)
  have hG1a : ∀ t ∈ Yset alg, cVec alg 1 t = 0 ∧ cVec alg 2 t = 0 := fun t ht =>
    (hrkc t).1 (satzG_mem_Yset.1 ht)
  have hG1b : ∀ z ∈ Om alg, cVec alg 1 z ≠ 0 ∨ cVec alg 2 z ≠ 0 := by
    intro z hz
    by_contra hc
    push Not at hc
    exact hnYO z hz (satzG_mem_Yset.2 ((hrkc z).2 hc))
  -- the pieces `M_ξ = χ_ξ·K″ = K″ ∩ K^{T_ξ}`
  have hchi' : ∀ ξ, (Kpp alg).map (LinearMap.mulLeft K (chi alg ξ)) =
      Kpp alg ⊓ KOn (fiber alg ξ) := fun ξ => hchi ξ
  have hKpM : Kprime alg ≤ Kpp alg := le_sup_left.trans le_sup_left
  have hdle : ∀ ξ, finrank K ↥(Kpp alg ⊓ KOn (fiber alg ξ)) ≤ (fiber alg ξ).card :=
    fun ξ => (Submodule.finrank_mono inf_le_right).trans (satzG_finrank_kOn _).le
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
  -- the sums over all fibres
  obtain ⟨hXu, hXd, -⟩ := hX Finset.univ (fun _ _ _ => by simp)
  have hU : KOn (K := K) (Finset.univ : Finset (Fin (24 * k + 10))) = ⊤ := by
    ext v
    simp [mem_KOn]
  rw [hXu, hU, inf_top_eq, hdimKpp] at hXd
  set I := Finset.univ.image (pointOf (aVec alg 1) (aVec alg 2)) with hI
  have hIall : ∀ t, aPoint alg t ∈ I := fun t => Finset.mem_image_of_mem _ (Finset.mem_univ t)
  have hsumD : ∑ ξ ∈ I, finrank K ↥(Kpp alg ⊓ KOn (fiber alg ξ)) = 15 * k + 6 := hXd.symm
  have hfib_eq : ∀ (s : Finset (Fin (24 * k + 10))) ξ, (∀ t, aPoint alg t = ξ → t ∈ s) →
      ({t ∈ s | aPoint alg t = ξ} : Finset (Fin (24 * k + 10))) = fiber alg ξ := by
    intro s ξ hs'
    ext t
    rw [Finset.mem_filter, satzG_mem_fiber]
    exact ⟨fun h => h.2, fun h => ⟨hs' t h, h⟩⟩
  have hsumT : ∑ ξ ∈ I, (fiber alg ξ).card = 24 * k + 10 := by
    have := Finset.card_eq_sum_card_fiberwise (f := aPoint alg) (s := Finset.univ) (t := I)
      (fun t _ => hIall t)
    rw [Finset.card_univ, Fintype.card_fin] at this
    refine Eq.trans (Finset.sum_congr rfl fun ξ _ => ?_) this.symm
    rw [hfib_eq Finset.univ ξ (fun t _ => Finset.mem_univ t)]
  have hsumY : ∑ ξ ∈ I, ({t ∈ Yset alg | aPoint alg t = ξ} : Finset (Fin (24 * k + 10))).card =
      (Yset alg).card :=
    (Finset.card_eq_sum_card_fiberwise (fun t _ => hIall t)).symm
  -- every fibre lies in `Y` or in `Ω`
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
      ({t ∈ Yset alg | aPoint alg t = ξ} : Finset (Fin (24 * k + 10))).card := by
    intro ξ
    rcases hfibYO ξ with hsub | hsub
    · rw [hfib_eq _ ξ (fun t ht => hsub (satzG_mem_fiber.2 ht))]
      have := hle2 ξ
      omega
    · rw [hOmF ξ hsub, satzG_finrank_kOn]
      omega
  have hsumE : ∑ ξ ∈ I, ((fiber alg ξ).card - finrank K ↥(Kpp alg ⊓ KOn (fiber alg ξ))) = 9 * k + 4 := by
    have hsplit : ∑ ξ ∈ I, (fiber alg ξ).card = ∑ ξ ∈ I, finrank K ↥(Kpp alg ⊓ KOn (fiber alg ξ)) +
        ∑ ξ ∈ I, ((fiber alg ξ).card - finrank K ↥(Kpp alg ⊓ KOn (fiber alg ξ))) := by
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun ξ _ => ?_
      have := hdle ξ
      omega
    omega
  have hYge : 18 * k + 8 ≤ (Yset alg).card := by
    rw [← hsumY]
    calc 18 * k + 8 = ∑ ξ ∈ I, 2 * ((fiber alg ξ).card - finrank K ↥(Kpp alg ⊓ KOn (fiber alg ξ))) := by
          rw [← Finset.mul_sum, hsumE]; ring
      _ ≤ _ := Finset.sum_le_sum fun ξ _ => hloc ξ
  -- `|Y| + |Ω| = 24k + 10`
  have hYOcard : (Yset alg).card + (Om alg).card = 24 * k + 10 := by
    have h := Finset.card_filter_add_card_filter_not (s := (Finset.univ : Finset (Fin (24 * k + 10))))
      (fun t => (coeffMat (alg.alpha t)).rank = 1)
    have hOm' : ({t ∈ (Finset.univ : Finset (Fin (24 * k + 10))) | ¬(coeffMat (alg.alpha t)).rank = 1} :
        Finset (Fin (24 * k + 10))) = Om alg := by
      ext t
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, satzG_mem_Om]
      rcases hrk12 t with h' | h' <;> omega
    rw [hOm', Finset.card_univ, Fintype.card_fin] at h
    exact h
  -- (G3) part `Θ(J³_0) ⊆ K^Ω`
  have hThO : (J30 alg).map (Theta alg) ≤ KOn (Om alg) := by
    rintro _ ⟨j, hj, rfl⟩
    rw [mem_KOn]
    intro t ht
    have hjY : t ∈ Yset alg := (hYO t).resolve_right ht
    rw [hTh j hj, Pi.add_apply, Pi.mul_apply, Pi.mul_apply, (hG1a t hjY).1, (hG1a t hjY).2,
      zero_mul, zero_mul, add_zero]
  have hOmge : 6 * k + 2 ≤ (Om alg).card := by
    rw [← hdimT, ← satzG_finrank_kOn (K := K)]
    exact Submodule.finrank_mono hThO
  have hOmeq : (Om alg).card = 6 * k + 2 := by omega
  have hYeq : (Yset alg).card = 18 * k + 8 := by omega
  have hThEq : (J30 alg).map (Theta alg) = KOn (Om alg) :=
    Submodule.eq_of_le_of_finrank_eq hThO (by rw [hdimT, satzG_finrank_kOn, hOmeq])
  -- (G2) for the fibres in `Y`
  have hG2 : ∀ ξ : Fin 2 → K, fiber alg ξ ⊆ Yset alg →
      (fiber alg ξ).card =
        2 * finrank K ((Kpp alg).map (LinearMap.mulLeft K (chi alg ξ))) := by
    intro ξ hsub
    rw [hchi' ξ]
    by_cases hξ : ξ ∈ I
    · have hall := (Finset.sum_eq_sum_iff_of_le (fun ξ _ => hloc ξ)).1 (by
        rw [hsumY, ← Finset.mul_sum, hsumE, hYeq]; ring)
      have h1 := hall ξ hξ
      rw [hfib_eq _ ξ (fun t ht => hsub (satzG_mem_fiber.2 ht))] at h1
      have := hle2 ξ
      have := hdle ξ
      omega
    · have hT : fiber alg ξ = ∅ := by
        ext t
        simp only [Finset.notMem_empty, iff_false]
        intro ht
        exact hξ (satzG_mem_fiber.1 ht ▸ hIall t)
      have := hdle ξ
      rw [hT] at this ⊢
      simp only [Finset.card_empty] at this ⊢
      omega
  refine ⟨hG0a, hG0b, hG1a, hG1b, hYeq, hOmeq, hG2, ?_, ?_, hThEq⟩
  · rw [← hThEq]
    exact hdisj
  · rw [← hThEq]
    exact hsum


end Fam
end YangBounds
