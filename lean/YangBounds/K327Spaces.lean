module

public import YangBounds.K327Defs
public import YangBounds.K327Restfall
public import YangBounds.K327Basics

@[expose] public section

/-!
# G-03: the spaces J, K′, f_0(N), f_0(Ŝ) (K-21)

Task S6-04 (stage 6, round 2): skeleton, statement G-03 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-21. Proof: task S6-13 (stage 6, round 4, role: formaliser), after
`lean/prosa/s5_327_kette.md` (link K-21) with the corrections of the plan, Section 1.2. It uses
G-01 (`restfall`) and G-02 (`scaled_basics`). Auxiliary lemmas carry the prefix `spaces_`.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

section Aux

variable (alg : BilinearAlgorithm K 3 2 7 34)

/-- (SC) gives `a_0 = 1`. -/
theorem spaces_aVec_zero (hs : Scaled alg) : aVec alg 0 = 1 :=
  funext fun t => hs t

/-- `f_i(x) = a_i·j` for `x ∈ U` with row 1 equal to `y` and `j = Σ y_k q_k`. -/
theorem spaces_phi_eq (hs : Scaled alg) (i : Fin 3) (y : Fin 7 → K) :
    YangN3Teil3.φ alg i y = aVec alg i * jv alg y := by
  obtain ⟨_, hf, hj, -⟩ := scaled_basics alg hs
  have hb : YangN3Teil3.bvec alg (YangN3Teil3.emb y) = jv alg y := by
    rw [← hj y]
    change _ = YangN3Teil3.f alg 0 (YangN3Teil3.emb y)
    rw [hf, spaces_aVec_zero alg hs, one_mul]
  change YangN3Teil3.f alg i (YangN3Teil3.emb y) = _
  rw [hf, hb]

/-- `f_0(x) = j`. -/
theorem spaces_phi_zero (hs : Scaled alg) (y : Fin 7 → K) :
    YangN3Teil3.φ alg 0 y = jv alg y := by
  rw [spaces_phi_eq alg hs, spaces_aVec_zero alg hs, one_mul]

/-- `f_i(x) = a_i·f_0(x)`. -/
theorem spaces_phi_eq' (hs : Scaled alg) (i : Fin 3) (y : Fin 7 → K) :
    YangN3Teil3.φ alg i y = aVec alg i * YangN3Teil3.φ alg 0 y := by
  rw [spaces_phi_eq alg hs, spaces_phi_zero alg hs]

/-- (a), first part: `J = f_0(U) = span q_k`. -/
theorem spaces_J_eq (hs : Scaled alg) : YangN3Teil3.J alg = Jspace alg := by
  apply le_antisymm
  · rintro _ ⟨y, rfl⟩
    rw [spaces_phi_zero alg hs]
    exact Submodule.sum_mem _ fun k _ =>
      Submodule.smul_mem _ _ (Submodule.subset_span ⟨k, rfl⟩)
  · rw [Jspace, Submodule.span_le]
    rintro _ ⟨k, rfl⟩
    refine ⟨Pi.single k 1, ?_⟩
    rw [spaces_phi_zero alg hs, jv, Finset.sum_eq_single k]
    · simp
    · intro b _ hb
      simp [Pi.single_apply, hb]
    · intro hk
      exact absurd (Finset.mem_univ k) hk

/-- (a), second part: the `q_k` are linearly independent. -/
theorem spaces_linearIndependent (hs : Scaled alg) : LinearIndependent K (qVec alg) := by
  have h1 := (scaled_basics alg hs).1
  rw [Fintype.linearIndependent_iff]
  intro g hg
  have hg0 : g = 0 := by
    apply YangN3Teil3.φ0_injective alg h1
    rw [map_zero, spaces_phi_zero alg hs]
    exact hg
  intro i
  rw [hg0]
  rfl

/-- (b), first part: `dim K′ = 34 − 21 = 13`. -/
theorem spaces_finrank_Kprime : finrank K (Kprime alg) = 13 := by
  have h := YangN3Teil3.G3_finrank_ker_W alg
  change finrank K (LinearMap.ker (YangN3Teil3.W alg)) = 13
  omega

theorem spaces_phi_zero_mem (hs : Scaled alg) (y : Fin 7 → K) :
    YangN3Teil3.φ alg 0 y ∈ Jspace alg := by
  rw [← spaces_J_eq alg hs]
  exact LinearMap.mem_range_self _ y

theorem spaces_phi_mem_map (hs : Scaled alg) (i : Fin 3) (y : Fin 7 → K) :
    YangN3Teil3.φ alg i y ∈ (Jspace alg).map (LinearMap.mulLeft K (aVec alg i)) :=
  ⟨YangN3Teil3.φ alg 0 y, spaces_phi_zero_mem alg hs y, by
    rw [LinearMap.mulLeft_apply, spaces_phi_eq' alg hs i y]⟩

/-- `rk L = dim Q` gives `im L = Q`. -/
theorem spaces_range_L (hs : Scaled alg) (h2 : YangN3Teil3.SN2 alg) :
    LinearMap.range (YangN3Teil3.L alg) = YangN3Teil3.Kbar alg := by
  have h1 := (scaled_basics alg hs).1
  obtain ⟨hQ, hL, -⟩ := restfall alg h1 h2
  have hle : LinearMap.range (YangN3Teil3.L alg) ≤ YangN3Teil3.Kbar alg := by
    have hL' : YangN3Teil3.L alg =
        (YangN3Teil3.π alg).comp ((YangN3Teil3.φ alg 1).coprod (YangN3Teil3.φ alg 2)) := by
      ext y <;> simp [YangN3Teil3.L, YangN3Teil3.Fq]
    rw [hL']
    refine YangN3Teil3.range_le_Kbar alg _ fun v => ?_
    simp only [LinearMap.coprod_apply]
    exact (LinearMap.ker (YangN3Teil3.W alg)).add_mem (YangN3Teil3.lemma_C_f alg 1 _)
      (YangN3Teil3.lemma_C_f alg 2 _)
  exact Submodule.eq_of_le_of_finrank_eq hle (by rw [hL, hQ])

/-- (b), second part: `K′ = J + a_1·J + a_2·J`. -/
theorem spaces_Kprime_eq (hs : Scaled alg) (h2 : YangN3Teil3.SN2 alg) :
    Kprime alg = Jspace alg ⊔ (Jspace alg).map (LinearMap.mulLeft K (aVec alg 1)) ⊔
      (Jspace alg).map (LinearMap.mulLeft K (aVec alg 2)) := by
  apply le_antisymm
  · intro k hk
    have hk' : YangN3Teil3.π alg k ∈ YangN3Teil3.Kbar alg := Submodule.mem_map_of_mem hk
    rw [← spaces_range_L alg hs h2] at hk'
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
    rw [hk2]
    exact Submodule.add_mem _
      (Submodule.mem_sup_left (Submodule.mem_sup_left (spaces_phi_zero_mem alg hs y)))
      (Submodule.add_mem _
        (Submodule.mem_sup_left (Submodule.mem_sup_right (spaces_phi_mem_map alg hs 1 u.1)))
        (Submodule.mem_sup_right (spaces_phi_mem_map alg hs 2 u.2)))
  · have hJ : Jspace alg ≤ Kprime alg := by
      rw [← spaces_J_eq alg hs]
      exact YangN3Teil3.J_le_ker alg
    have hM : ∀ i : Fin 3, (Jspace alg).map (LinearMap.mulLeft K (aVec alg i)) ≤ Kprime alg := by
      intro i
      rintro _ ⟨j, hj, rfl⟩
      rw [← spaces_J_eq alg hs] at hj
      obtain ⟨y, rfl⟩ := hj
      rw [LinearMap.mulLeft_apply, ← spaces_phi_eq' alg hs i y]
      exact YangN3Teil3.lemma_C_f alg i y
    exact sup_le (sup_le hJ (hM 1)) (hM 2)

/-- (c), first part: `f_0(N) = {j ∈ J : a_1·j ∈ J, a_2·j ∈ J}`. -/
theorem spaces_f0N_eq (hs : Scaled alg) :
    (YangN3Teil3.N alg).map (YangN3Teil3.φ alg 0) =
      Jspace alg ⊓ (Jspace alg).comap (LinearMap.mulLeft K (aVec alg 1)) ⊓
        (Jspace alg).comap (LinearMap.mulLeft K (aVec alg 2)) := by
  rw [← spaces_J_eq alg hs]
  ext j
  simp only [Submodule.mem_map, Submodule.mem_inf, Submodule.mem_comap,
    LinearMap.mulLeft_apply, YangN3Teil3.J, LinearMap.mem_range, YangN3Teil3.mem_N_iff]
  constructor
  · rintro ⟨x, ⟨⟨y2, hy2⟩, ⟨y1, hy1⟩⟩, rfl⟩
    exact ⟨⟨⟨x, rfl⟩, y1, hy1.trans (spaces_phi_eq' alg hs 1 x)⟩, y2,
      hy2.trans (spaces_phi_eq' alg hs 2 x)⟩
  · rintro ⟨⟨⟨x, rfl⟩, y1, hy1⟩, y2, hy2⟩
    exact ⟨x, ⟨⟨y2, hy2.trans (spaces_phi_eq' alg hs 2 x).symm⟩, y1,
      hy1.trans (spaces_phi_eq' alg hs 1 x).symm⟩, rfl⟩

/-- (d), first part: `f_0(Ŝ) = {j ∈ f_0(N) : a_1·j ∈ f_0(N), a_2·j ∈ f_0(N)}`. -/
theorem spaces_f0S_eq (hs : Scaled alg) :
    (YangN3Teil3.Ssub alg).map (YangN3Teil3.φ alg 0) =
      (YangN3Teil3.N alg).map (YangN3Teil3.φ alg 0) ⊓
        ((YangN3Teil3.N alg).map (YangN3Teil3.φ alg 0)).comap
          (LinearMap.mulLeft K (aVec alg 1)) ⊓
        ((YangN3Teil3.N alg).map (YangN3Teil3.φ alg 0)).comap
          (LinearMap.mulLeft K (aVec alg 2)) := by
  ext j
  constructor
  · rintro ⟨x, hx, rfl⟩
    simp only [YangN3Teil3.Ssub, Submodule.mem_inf, Submodule.mem_comap] at hx
    obtain ⟨⟨hN, hx1⟩, hx2⟩ := hx
    simp only [Submodule.mem_inf, Submodule.mem_comap, LinearMap.mulLeft_apply]
    rw [← spaces_phi_eq' alg hs 1 x, ← spaces_phi_eq' alg hs 2 x]
    exact ⟨⟨Submodule.mem_map_of_mem hN, hx1⟩, hx2⟩
  · intro h
    simp only [Submodule.mem_inf, Submodule.mem_comap, LinearMap.mulLeft_apply] at h
    obtain ⟨⟨hj, hj1⟩, hj2⟩ := h
    obtain ⟨x, hx, rfl⟩ := hj
    rw [← spaces_phi_eq' alg hs 1 x] at hj1
    rw [← spaces_phi_eq' alg hs 2 x] at hj2
    refine ⟨x, ?_, rfl⟩
    simp only [YangN3Teil3.Ssub, Submodule.mem_inf, Submodule.mem_comap]
    exact ⟨⟨hx, hj1⟩, hj2⟩

/-- Dimensions are kept under the injective `f_0`. -/
theorem spaces_finrank_map (hs : Scaled alg) (p : Submodule K (Fin 7 → K)) :
    finrank K (p.map (YangN3Teil3.φ alg 0)) = finrank K p :=
  (Submodule.equivMapOfInjective _
    (YangN3Teil3.φ0_injective alg (scaled_basics alg hs).1) p).finrank_eq.symm

end Aux

/-- **G-03** (K-21). For a scaled algorithm with (SN2): `J = f_0(U)` is `span q_k`, the `q_k` are
linearly independent, `dim K′ = 13`, `K′ = J + a_1·J + a_2·J`,
`f_0(N) = {j ∈ J : a_1·j ∈ J, a_2·j ∈ J}` of dimension 3 and
`f_0(Ŝ) = {j ∈ f_0(N) : a_1·j ∈ f_0(N), a_2·j ∈ f_0(N)}` of dimension 1. -/
theorem spaces (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    YangN3Teil3.J alg = Jspace alg ∧
      LinearIndependent K (qVec alg) ∧
      finrank K (Kprime alg) = 13 ∧
      Kprime alg = Jspace alg ⊔ (Jspace alg).map (LinearMap.mulLeft K (aVec alg 1)) ⊔
        (Jspace alg).map (LinearMap.mulLeft K (aVec alg 2)) ∧
      (YangN3Teil3.N alg).map (YangN3Teil3.φ alg 0) =
        Jspace alg ⊓ (Jspace alg).comap (LinearMap.mulLeft K (aVec alg 1)) ⊓
          (Jspace alg).comap (LinearMap.mulLeft K (aVec alg 2)) ∧
      finrank K ((YangN3Teil3.N alg).map (YangN3Teil3.φ alg 0)) = 3 ∧
      (YangN3Teil3.Ssub alg).map (YangN3Teil3.φ alg 0) =
        (YangN3Teil3.N alg).map (YangN3Teil3.φ alg 0) ⊓
          ((YangN3Teil3.N alg).map (YangN3Teil3.φ alg 0)).comap
            (LinearMap.mulLeft K (aVec alg 1)) ⊓
          ((YangN3Teil3.N alg).map (YangN3Teil3.φ alg 0)).comap
            (LinearMap.mulLeft K (aVec alg 2)) ∧
      finrank K ((YangN3Teil3.Ssub alg).map (YangN3Teil3.φ alg 0)) = 1 := by
  have h1 := (scaled_basics alg hs).1
  obtain ⟨-, -, -, hN, hS⟩ := restfall alg h1 h2
  exact ⟨spaces_J_eq alg hs, spaces_linearIndependent alg hs, spaces_finrank_Kprime alg,
    spaces_Kprime_eq alg hs h2, spaces_f0N_eq alg hs, by rw [spaces_finrank_map alg hs, hN],
    spaces_f0S_eq alg hs, by rw [spaces_finrank_map alg hs, hS]⟩

end K327
end YangBounds
