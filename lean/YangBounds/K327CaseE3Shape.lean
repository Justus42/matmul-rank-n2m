module

public import YangBounds.K327Defs
public import YangBounds.K327Spaces
public import YangBounds.K327VectorW
public import YangBounds.K327Decomp

@[expose] public section

/-!
# G-10: the shape for e = 3 (K-28)

Task S6-04 (stage 6, round 2): skeleton, statement G-10 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-28. Task S6-18 (stage 6, round 5): proof.

Proof outline (prose K-28): `u` exists because `w·P_2 ⊆ J`, `dim J = 7`, `dim w·P_2 = 6`. From
`J = w·P_2 + K·u` and `K′ = J + a_1·J + a_2·J` follows `K′ ⊆ w·P_3 + u·P_1` and
`K″ ⊆ w·P_4 + u·P_2`. With `dim P_3 + dim P_1 ≤ 13 = dim K′` the map `(F, G) ↦ w·F + u·G` on
`P_3 × P_1` has trivial kernel, and `dim P_4 + dim P_2 ≤ 21 ≤ dim K″` (G-06) gives
`dim K″ = 21`. Only upper bounds for `dim P_d` are needed; they come from the spanning
monomials.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-! ## Dimension bounds for `P_d` (polynomials of degree `≤ d` in `a_1, a_2`) -/

/-- The exponent pairs `(i, j)` with `i + j ≤ d`. -/
def shapeE3_exps (d : ℕ) : Finset (ℕ × ℕ) :=
  ((Finset.range (d + 1)) ×ˢ (Finset.range (d + 1))).filter fun p => p.1 + p.2 ≤ d

open Classical in
/-- The monomials `a_1^i a_2^j` with `i + j ≤ d`. -/
noncomputable def shapeE3_mons (d : ℕ) : Finset (MvPolynomial (Fin 2) K) :=
  (shapeE3_exps d).image fun p => monomial (Finsupp.single 0 p.1 + Finsupp.single 1 p.2) (1 : K)

open Classical in
/-- `P_d` is spanned by the monomials `a_1^i a_2^j` with `i + j ≤ d`. -/
theorem shapeE3_le_span (d : ℕ) :
    restrictTotalDegree (Fin 2) K d ≤ Submodule.span K (shapeE3_mons (K := K) d : Set _) := by
  rw [restrictTotalDegree, restrictSupport_eq_span, Submodule.span_le]
  rintro _ ⟨n, hn, rfl⟩
  apply Submodule.subset_span
  have hn' : n 0 + n 1 ≤ d := by
    have h : (n.sum fun _ e => e) ≤ d := hn
    rwa [vectorW_deg_fin2] at h
  have hsplit : Finsupp.single 0 (n 0) + Finsupp.single 1 (n 1) = n := by
    ext i
    fin_cases i <;> simp
  rw [shapeE3_mons, Finset.coe_image]
  refine ⟨(n 0, n 1), ?_, ?_⟩
  · simp only [Finset.mem_coe, shapeE3_exps, Finset.mem_filter, Finset.mem_product,
      Finset.mem_range]
    omega
  · dsimp only
    rw [hsplit]

theorem shapeE3_finiteDimensional (d : ℕ) :
    FiniteDimensional K (restrictTotalDegree (Fin 2) K d) :=
  Submodule.finiteDimensional_of_le (shapeE3_le_span d)

open Classical in
/-- `dim P_d ≤ #{(i, j) : i + j ≤ d}`. -/
theorem shapeE3_finrank_le (d : ℕ) :
    finrank K (restrictTotalDegree (Fin 2) K d) ≤ (shapeE3_exps d).card :=
  (Submodule.finrank_mono (shapeE3_le_span d)).trans
    ((finrank_span_finset_le_card _).trans Finset.card_image_le)

theorem shapeE3_card_one : (shapeE3_exps 1).card = 3 := by decide

theorem shapeE3_card_two : (shapeE3_exps 2).card = 6 := by decide

theorem shapeE3_card_three : (shapeE3_exps 3).card = 10 := by decide

theorem shapeE3_card_four : (shapeE3_exps 4).card = 15 := by decide

/-! ## The map `ε(F, G) = w·F + u·G` -/

section Eps

variable (alg : BilinearAlgorithm K 3 2 7 34)

/-- `ε : P_m × P_n → K^34`, `(F, G) ↦ w·F + u·G`. -/
noncomputable def shapeE3_eps (w u : Fin 34 → K) (m n : ℕ) :
    (restrictTotalDegree (Fin 2) K m × restrictTotalDegree (Fin 2) K n) →ₗ[K] (Fin 34 → K) :=
  (((LinearMap.mulLeft K w) ∘ₗ (ev (aVec alg 1) (aVec alg 2)).toLinearMap) ∘ₗ
      (restrictTotalDegree (Fin 2) K m).subtype).coprod
    (((LinearMap.mulLeft K u) ∘ₗ (ev (aVec alg 1) (aVec alg 2)).toLinearMap) ∘ₗ
      (restrictTotalDegree (Fin 2) K n).subtype)

theorem shapeE3_eps_apply (w u : Fin 34 → K) (m n : ℕ)
    (x : restrictTotalDegree (Fin 2) K m × restrictTotalDegree (Fin 2) K n) :
    shapeE3_eps alg w u m n x =
      w * ev (aVec alg 1) (aVec alg 2) x.1 + u * ev (aVec alg 1) (aVec alg 2) x.2 :=
  rfl

/-- `w·P_m + u·P_n` lies in the range of `ε`. -/
theorem shapeE3_rep_le_range (w u : Fin 34 → K) (m n : ℕ) :
    rep (aVec alg 1) (aVec alg 2) w u m n ≤ LinearMap.range (shapeE3_eps alg w u m n) := by
  intro x hx
  obtain ⟨F, G, hF, hG, rfl⟩ := mem_rep.mp hx
  exact ⟨(⟨F, (mem_restrictTotalDegree _ _ _).mpr hF⟩,
    ⟨G, (mem_restrictTotalDegree _ _ _).mpr hG⟩), rfl⟩

/-- `dim (w·P_m + u·P_n) ≤ dim P_m + dim P_n`. -/
theorem shapeE3_finrank_rep_le (w u : Fin 34 → K) (m n : ℕ) {M : Submodule K (Fin 34 → K)}
    (hM : M ≤ rep (aVec alg 1) (aVec alg 2) w u m n) :
    finrank K M ≤ (shapeE3_exps m).card + (shapeE3_exps n).card := by
  have := shapeE3_finiteDimensional (K := K) m
  have := shapeE3_finiteDimensional (K := K) n
  have h1 := Submodule.finrank_mono (hM.trans (shapeE3_rep_le_range alg w u m n))
  have h2 := LinearMap.finrank_range_le (shapeE3_eps alg w u m n)
  rw [Module.finrank_prod] at h2
  have h3 := shapeE3_finrank_le (K := K) m
  have h4 := shapeE3_finrank_le (K := K) n
  omega

end Eps

/-- **G-10** (K-28). Let `dim w·P_2 = 6` (`e = 3`). There is `u ∈ J` with `J = w·P_2 + K·u`.
For every such `u`, `(F, G) ↦ w·F + u·G` is injective on `P_3 × P_1` (as formal polynomials),
and `dim K″ = 21`. -/
theorem shape_e3 (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) {w : Fin 34 → K} (hw : IsW alg w)
    (he : finrank K (wP alg w 2) = 6) :
    (∃ u ∈ Jspace alg, Jspace alg = wP alg w 2 ⊔ K ∙ u) ∧
      (∀ u ∈ Jspace alg, Jspace alg = wP alg w 2 ⊔ K ∙ u →
        ∀ F G : MvPolynomial (Fin 2) K, F.totalDegree ≤ 3 → G.totalDegree ≤ 1 →
          w * ev (aVec alg 1) (aVec alg 2) F + u * ev (aVec alg 1) (aVec alg 2) G = 0 →
            F = 0 ∧ G = 0) ∧
      finrank K (Kpp alg) = 21 := by
  obtain ⟨-, hli, hK13, hKeq, -⟩ := spaces alg hs h2
  obtain ⟨-, hwall, -⟩ := vector_w alg hs h2
  obtain ⟨-, -, -, -, hw2J, -, -⟩ := hwall w hw
  have hJ7 : finrank K (Jspace alg) = 7 := by
    rw [Jspace, finrank_span_eq_card hli, Fintype.card_fin]
  have hdec := (decomposition alg hs h2).2
  -- K-28, first sentence: `u` exists (`w·P_2 ⊆ J`, `dim J = 7`, `dim w·P_2 = 6`)
  have hex : ∃ u ∈ Jspace alg, Jspace alg = wP alg w 2 ⊔ K ∙ u := by
    have hlt : wP alg w 2 < Jspace alg := by
      refine lt_of_le_of_ne hw2J fun h => ?_
      rw [h, hJ7] at he
      norm_num at he
    obtain ⟨u, huJ, hu⟩ := IsConcreteLE.exists_of_lt hlt
    refine ⟨u, huJ, ?_⟩
    have hle : wP alg w 2 ⊔ K ∙ u ≤ Jspace alg :=
      sup_le hw2J ((Submodule.span_singleton_le_iff_mem _ _).mpr huJ)
    have hlt2 : wP alg w 2 < wP alg w 2 ⊔ K ∙ u := by
      refine lt_of_le_of_ne le_sup_left fun h => hu ?_
      rw [h]
      exact Submodule.mem_sup_right (Submodule.mem_span_singleton_self u)
    have h3 := Submodule.finrank_lt_finrank_of_lt hlt2
    have h4 := Submodule.finrank_mono hle
    exact (Submodule.eq_of_le_of_finrank_eq hle (by omega)).symm
  -- K-28 (a) to (c) for any such `u`
  have key : ∀ u, Jspace alg = wP alg w 2 ⊔ K ∙ u →
      (∀ F G : MvPolynomial (Fin 2) K, F.totalDegree ≤ 3 → G.totalDegree ≤ 1 →
          w * ev (aVec alg 1) (aVec alg 2) F + u * ev (aVec alg 1) (aVec alg 2) G = 0 →
            F = 0 ∧ G = 0) ∧
        finrank K (Kpp alg) = 21 := by
    intro u hJ
    have hJr : Jspace alg ≤ rep (aVec alg 1) (aVec alg 2) w u 2 0 := le_rep20 hJ
    -- (a): `K′ ⊆ w·P_3 + u·P_1`
    have hKr : Kprime alg ≤ rep (aVec alg 1) (aVec alg 2) w u 3 1 := Kprime_le_rep hJr hKeq.le
    -- (b): `K″ ⊆ w·P_4 + u·P_2`
    have hKpp : Kpp alg ≤ rep (aVec alg 1) (aVec alg 2) w u 4 2 := by
      refine sup_le (sup_le (hKr.trans (rep_mono (by norm_num) (by norm_num))) ?_) ?_
      · rintro _ ⟨k, hk, rfl⟩
        exact a₁_mul_mem_rep (hKr hk)
      · rintro _ ⟨k, hk, rfl⟩
        exact a₂_mul_mem_rep (hKr hk)
    have h21 : finrank K (Kpp alg) ≤ 21 := by
      have := shapeE3_finrank_rep_le alg w u 4 2 hKpp
      rw [shapeE3_card_four, shapeE3_card_two] at this
      exact this
    -- (c): `ε` is injective on `P_3 × P_1`, because its range contains `K′` (dimension 13)
    have := shapeE3_finiteDimensional (K := K) 3
    have := shapeE3_finiteDimensional (K := K) 1
    have hker : LinearMap.ker (shapeE3_eps alg w u 3 1) = ⊥ := by
      have h1 := LinearMap.finrank_range_add_finrank_ker (shapeE3_eps alg w u 3 1)
      rw [Module.finrank_prod] at h1
      have h5 := Submodule.finrank_mono (hKr.trans (shapeE3_rep_le_range alg w u 3 1))
      rw [hK13] at h5
      have h3 := shapeE3_finrank_le (K := K) 3
      have h4 := shapeE3_finrank_le (K := K) 1
      rw [shapeE3_card_three] at h3
      rw [shapeE3_card_one] at h4
      exact Submodule.finrank_eq_zero.mp (by omega)
    refine ⟨fun F G hF hG h => ?_, le_antisymm h21 hdec⟩
    have hmem : ((⟨F, (mem_restrictTotalDegree _ _ _).mpr hF⟩,
        ⟨G, (mem_restrictTotalDegree _ _ _).mpr hG⟩) :
          restrictTotalDegree (Fin 2) K 3 × restrictTotalDegree (Fin 2) K 1) ∈
        LinearMap.ker (shapeE3_eps alg w u 3 1) := h
    rw [hker, Submodule.mem_bot, Prod.ext_iff] at hmem
    exact ⟨congrArg Subtype.val hmem.1, congrArg Subtype.val hmem.2⟩
  refine ⟨hex, fun u _ hJ => (key u hJ).1, ?_⟩
  obtain ⟨u, -, hJ⟩ := hex
  exact (key u hJ).2

end K327
end YangBounds
