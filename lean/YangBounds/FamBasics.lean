module

public import YangBounds.FamDefs
public import YangBounds.K327Basics
public import YangBounds.K327Spaces

@[expose] public section

/-!
# F-03, F-04: basics and spaces of a scaled algorithm, arbitrary `m`, `r`

Task S8-07 (stage 8, round 3): skeleton, statements F-03 and F-04 of
`lean/prosa/s8_familie_bauplan.md` (Section 3.3, Glied 0-a and 0-b). Both proofs are `sorry`
in the skeleton. Proofs: task S8-16 (stage 8, round 5, role: formaliser), copied from
`K327.scaled_basics` in `K327Basics.lean` and the lemmas of `K327Spaces.lean` (there for
`m = 7`, `r = 34`) with `Fin m` in place of `Fin 7`. The last part of F-04 uses the hypothesis
`rk L = dim Q` directly in place of `K327.restfall`. Auxiliary lemmas carry the prefix `basics_`.
-/

namespace YangBounds
namespace Fam

open S4BedingterAusschluss K327 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- **F-03** (Glied 0-a; `K327.scaled_basics` for arbitrary `m`, `r`). For a scaled algorithm:
(SN1); `f_i(x) = a_i·ℬ(x)`; `φ_0(y) = Σ_k y_k q_k`; every coefficient matrix of `α_t` has
rank 1 or 2, and rank 1 iff `c_1(t) = c_2(t) = 0`. -/
theorem scaled_basics_gen {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg) :
    YangN3Teil3.SN1 alg ∧
      (∀ (i : Fin 3) (x : Matrix (Fin 2) (Fin m) K),
        YangN3Teil3.f alg i x = aVec alg i * YangN3Teil3.bvec alg x) ∧
      (∀ y : Fin m → K, YangN3Teil3.φ alg 0 y = jv alg y) ∧
      (∀ t, (coeffMat (alg.alpha t)).rank = 1 ∨ (coeffMat (alg.alpha t)).rank = 2) ∧
      (∀ t, (coeffMat (alg.alpha t)).rank = 1 ↔ cVec alg 1 t = 0 ∧ cVec alg 2 t = 0) := by
  have h00 : ∀ t, coeffMat (alg.alpha t) 0 0 = 1 := hs
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro t
    change alg.alpha t (unitMatrix 0 0) ≠ 0
    rw [hs t]
    exact one_ne_zero
  · intro i x
    rw [YangN3Teil3.f_apply]
    rfl
  · intro y
    funext t
    change YangN3Teil3.f alg 0 (YangN3Teil3.emb y) t = _
    rw [YangN3Teil3.f_apply, Pi.mul_apply]
    have ha : YangN3Teil3.avec alg (YangN3Teil3.e32 0 0) t = 1 := hs t
    have hb : YangN3Teil3.bvec alg (YangN3Teil3.emb y) t =
        alg.beta t (YangN3Teil3.emb y) := rfl
    rw [ha, hb, one_mul, emb_eq_sum, map_sum]
    simp [jv, qVec, Finset.sum_apply]
  · intro t
    by_cases hc : cVec alg 1 t = 0 ∧ cVec alg 2 t = 0
    · left
      exact rank_eq_one_of_col _ (h00 t) hc
    · right
      exact rank_eq_two_of_col _ (h00 t) hc
  · intro t
    constructor
    · intro h1
      by_contra hc
      have h2 := rank_eq_two_of_col _ (h00 t) hc
      omega
    · intro hc
      exact rank_eq_one_of_col _ (h00 t) hc

section Aux

variable {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)

/-- (SC) gives `a_0 = 1`. -/
theorem basics_aVec_zero (hs : Scaled alg) : aVec alg 0 = 1 :=
  funext fun t => hs t

/-- `φ_i(y) = a_i·j` with `j = Σ y_k q_k`. -/
theorem basics_phi_eq (hs : Scaled alg) (i : Fin 3) (y : Fin m → K) :
    YangN3Teil3.φ alg i y = aVec alg i * jv alg y := by
  obtain ⟨_, hf, hj, -⟩ := scaled_basics_gen alg hs
  have hb : YangN3Teil3.bvec alg (YangN3Teil3.emb y) = jv alg y := by
    rw [← hj y]
    change _ = YangN3Teil3.f alg 0 (YangN3Teil3.emb y)
    rw [hf, basics_aVec_zero alg hs, one_mul]
  change YangN3Teil3.f alg i (YangN3Teil3.emb y) = _
  rw [hf, hb]

/-- `φ_0(y) = j`. -/
theorem basics_phi_zero (hs : Scaled alg) (y : Fin m → K) :
    YangN3Teil3.φ alg 0 y = jv alg y := by
  rw [basics_phi_eq alg hs, basics_aVec_zero alg hs, one_mul]

/-- `φ_i(y) = a_i·φ_0(y)`. -/
theorem basics_phi_eq' (hs : Scaled alg) (i : Fin 3) (y : Fin m → K) :
    YangN3Teil3.φ alg i y = aVec alg i * YangN3Teil3.φ alg 0 y := by
  rw [basics_phi_eq alg hs, basics_phi_zero alg hs]

/-- `J = φ_0(K^m) = span q_k`. -/
theorem basics_J_eq (hs : Scaled alg) : YangN3Teil3.J alg = Jspace alg := by
  apply le_antisymm
  · rintro _ ⟨y, rfl⟩
    rw [basics_phi_zero alg hs]
    exact Submodule.sum_mem _ fun k _ =>
      Submodule.smul_mem _ _ (Submodule.subset_span ⟨k, rfl⟩)
  · rw [Jspace, Submodule.span_le]
    rintro _ ⟨k, rfl⟩
    refine ⟨Pi.single k 1, ?_⟩
    rw [basics_phi_zero alg hs, jv, Finset.sum_eq_single k]
    · simp
    · intro b _ hb
      simp [hb]
    · intro hk
      exact absurd (Finset.mem_univ k) hk

/-- The `q_k` are linearly independent. -/
theorem basics_linearIndependent (hs : Scaled alg) : LinearIndependent K (qVec alg) := by
  have h1 := (scaled_basics_gen alg hs).1
  rw [Fintype.linearIndependent_iff]
  intro g hg
  have hg0 : g = 0 := by
    apply YangN3Teil3.φ0_injective alg h1
    rw [map_zero, basics_phi_zero alg hs]
    exact hg
  intro i
  rw [hg0]
  rfl

/-- `dim J = m`. -/
theorem basics_finrank_Jspace (hs : Scaled alg) : finrank K (Jspace alg) = m := by
  rw [Jspace, finrank_span_eq_card (basics_linearIndependent alg hs), Fintype.card_fin]

theorem basics_phi_zero_mem (hs : Scaled alg) (y : Fin m → K) :
    YangN3Teil3.φ alg 0 y ∈ Jspace alg := by
  rw [← basics_J_eq alg hs]
  exact LinearMap.mem_range_self _ y

theorem basics_phi_mem_map (hs : Scaled alg) (i : Fin 3) (y : Fin m → K) :
    YangN3Teil3.φ alg i y ∈ (Jspace alg).map (LinearMap.mulLeft K (aVec alg i)) :=
  ⟨YangN3Teil3.φ alg 0 y, basics_phi_zero_mem alg hs y, by
    rw [LinearMap.mulLeft_apply, basics_phi_eq' alg hs i y]⟩

/-- `rk L = dim Q` gives `im L = Q` (the inclusion `im L ≤ Q` always holds). -/
theorem basics_range_L
    (hL : finrank K (LinearMap.range (YangN3Teil3.L alg)) = finrank K (YangN3Teil3.Kbar alg)) :
    LinearMap.range (YangN3Teil3.L alg) = YangN3Teil3.Kbar alg := by
  have hle : LinearMap.range (YangN3Teil3.L alg) ≤ YangN3Teil3.Kbar alg := by
    have hL' : YangN3Teil3.L alg =
        (YangN3Teil3.π alg).comp ((YangN3Teil3.φ alg 1).coprod (YangN3Teil3.φ alg 2)) := by
      ext y <;> simp [YangN3Teil3.L, YangN3Teil3.Fq]
    rw [hL']
    refine YangN3Teil3.range_le_Kbar alg _ fun v => ?_
    simp only [LinearMap.coprod_apply]
    exact (LinearMap.ker (YangN3Teil3.W alg)).add_mem (YangN3Teil3.lemma_C_f alg 1 _)
      (YangN3Teil3.lemma_C_f alg 2 _)
  exact Submodule.eq_of_le_of_finrank_eq hle hL

/-- `rk L = dim Q` gives `K′ = J + a_1·J + a_2·J`. -/
theorem basics_Kprime_eq (hs : Scaled alg)
    (hL : finrank K (LinearMap.range (YangN3Teil3.L alg)) = finrank K (YangN3Teil3.Kbar alg)) :
    Kprime alg = subP1 alg (Jspace alg) := by
  apply le_antisymm
  · intro k hk
    have hk' : YangN3Teil3.π alg k ∈ YangN3Teil3.Kbar alg := Submodule.mem_map_of_mem hk
    rw [← basics_range_L alg hL] at hk'
    obtain ⟨u, hu⟩ := hk'
    have e : YangN3Teil3.L alg u =
        YangN3Teil3.π alg (YangN3Teil3.φ alg 1 u.1 + YangN3Teil3.φ alg 2 u.2) := by
      simp [YangN3Teil3.L, YangN3Teil3.Fq]
    have hz : YangN3Teil3.π alg
        (k - (YangN3Teil3.φ alg 1 u.1 + YangN3Teil3.φ alg 2 u.2)) = 0 := by
      rw [map_sub, ← e, hu, sub_self]
    obtain ⟨y, hy⟩ := (YangN3Teil3.π_eq_zero_iff alg _).1 hz
    have hk2 : k = YangN3Teil3.φ alg 0 y +
        (YangN3Teil3.φ alg 1 u.1 + YangN3Teil3.φ alg 2 u.2) := sub_eq_iff_eq_add.mp hy.symm
    rw [hk2, subP1]
    exact Submodule.add_mem _
      (Submodule.mem_sup_left (Submodule.mem_sup_left (basics_phi_zero_mem alg hs y)))
      (Submodule.add_mem _
        (Submodule.mem_sup_left (Submodule.mem_sup_right (basics_phi_mem_map alg hs 1 u.1)))
        (Submodule.mem_sup_right (basics_phi_mem_map alg hs 2 u.2)))
  · have hJ : Jspace alg ≤ Kprime alg := by
      rw [← basics_J_eq alg hs]
      exact YangN3Teil3.J_le_ker alg
    have hM : ∀ i : Fin 3, (Jspace alg).map (LinearMap.mulLeft K (aVec alg i)) ≤ Kprime alg := by
      intro i
      rintro _ ⟨j, hj, rfl⟩
      rw [← basics_J_eq alg hs] at hj
      obtain ⟨y, rfl⟩ := hj
      rw [LinearMap.mulLeft_apply, ← basics_phi_eq' alg hs i y]
      exact YangN3Teil3.lemma_C_f alg i y
    exact sup_le (sup_le hJ (hM 1)) (hM 2)

/-- `φ_0(N) = f_0(N)` (`J`-form). -/
theorem basics_f0N_eq (hs : Scaled alg) :
    (YangN3Teil3.N alg).map (YangN3Teil3.φ alg 0) = f0N alg := by
  rw [f0N, ← basics_J_eq alg hs]
  ext j
  simp only [Submodule.mem_map, Submodule.mem_inf, Submodule.mem_comap,
    LinearMap.mulLeft_apply, YangN3Teil3.J, LinearMap.mem_range, YangN3Teil3.mem_N_iff]
  constructor
  · rintro ⟨x, ⟨⟨y2, hy2⟩, ⟨y1, hy1⟩⟩, rfl⟩
    exact ⟨⟨⟨x, rfl⟩, y1, hy1.trans (basics_phi_eq' alg hs 1 x)⟩, y2,
      hy2.trans (basics_phi_eq' alg hs 2 x)⟩
  · rintro ⟨⟨⟨x, rfl⟩, y1, hy1⟩, y2, hy2⟩
    exact ⟨x, ⟨⟨y2, hy2.trans (basics_phi_eq' alg hs 2 x).symm⟩, y1,
      hy1.trans (basics_phi_eq' alg hs 1 x).symm⟩, rfl⟩

/-- `φ_0(Ŝ) = V_0`. -/
theorem basics_f0S_eq (hs : Scaled alg) :
    (YangN3Teil3.Ssub alg).map (YangN3Teil3.φ alg 0) = V0 alg := by
  rw [V0, ← basics_f0N_eq alg hs]
  ext j
  constructor
  · rintro ⟨x, hx, rfl⟩
    simp only [YangN3Teil3.Ssub, Submodule.mem_inf, Submodule.mem_comap] at hx
    obtain ⟨⟨hN, hx1⟩, hx2⟩ := hx
    simp only [Submodule.mem_inf, Submodule.mem_comap, LinearMap.mulLeft_apply]
    rw [← basics_phi_eq' alg hs 1 x, ← basics_phi_eq' alg hs 2 x]
    exact ⟨⟨Submodule.mem_map_of_mem hN, hx1⟩, hx2⟩
  · intro h
    simp only [Submodule.mem_inf, Submodule.mem_comap, LinearMap.mulLeft_apply] at h
    obtain ⟨⟨hj, hj1⟩, hj2⟩ := h
    obtain ⟨x, hx, rfl⟩ := hj
    rw [← basics_phi_eq' alg hs 1 x] at hj1
    rw [← basics_phi_eq' alg hs 2 x] at hj2
    refine ⟨x, ?_, rfl⟩
    simp only [YangN3Teil3.Ssub, Submodule.mem_inf, Submodule.mem_comap]
    exact ⟨⟨hx, hj1⟩, hj2⟩

/-- Dimensions are kept under the injective `φ_0`. -/
theorem basics_finrank_map (hs : Scaled alg) (p : Submodule K (Fin m → K)) :
    finrank K (p.map (YangN3Teil3.φ alg 0)) = finrank K p :=
  (Submodule.equivMapOfInjective _
    (YangN3Teil3.φ0_injective alg (scaled_basics_gen alg hs).1) p).finrank_eq.symm

end Aux

/-- **F-04** (Glied 0-b; `K327.spaces` for arbitrary `m`, `r`). For a scaled algorithm:
`J = span q_k`, the `q_k` are linearly independent, `dim J = m`, `φ_0(N) = f_0(N)`,
`φ_0(Ŝ) = V_0`, `φ_0` preserves dimensions, and `rk L = dim Q` implies
`K′ = J + a_1·J + a_2·J`. -/
theorem spaces_gen {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg) :
    YangN3Teil3.J alg = Jspace alg ∧
      LinearIndependent K (qVec alg) ∧
      finrank K (Jspace alg) = m ∧
      (YangN3Teil3.N alg).map (YangN3Teil3.φ alg 0) = f0N alg ∧
      (YangN3Teil3.Ssub alg).map (YangN3Teil3.φ alg 0) = V0 alg ∧
      (∀ p : Submodule K (Fin m → K),
        finrank K (p.map (YangN3Teil3.φ alg 0)) = finrank K p) ∧
      (finrank K (LinearMap.range (YangN3Teil3.L alg)) = finrank K (YangN3Teil3.Kbar alg) →
        Kprime alg = subP1 alg (Jspace alg)) :=
  ⟨basics_J_eq alg hs, basics_linearIndependent alg hs, basics_finrank_Jspace alg hs,
    basics_f0N_eq alg hs, basics_f0S_eq alg hs, basics_finrank_map alg hs,
    basics_Kprime_eq alg hs⟩

end Fam
end YangBounds
