module

public import YangBounds.K327Defs
public import YangBounds.K327Restfall
public import YangBounds.K327Basics
public import YangBounds.K327Spaces

@[expose] public section

/-!
# G-05: the vector w and the number e (K-23)

Task S6-04 (stage 6, round 2): skeleton, statement G-05 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-23. Task S6-15 (stage 6, round 4): proof, following
`lean/prosa/s5_327_kette.md`, K-23 (a) to (e). It uses G-01 (`restfall`), G-02
(`scaled_basics`), G-03 (`spaces`) and `YangN3Teil3.lemma_B`.

The helper lemmas (prefix `vectorW_`) describe `v·P_d` (`mulP`): `v·P_0 = K·v` and
`v·P_{d+1} = v·P_d + a_1·(v·P_d) + a_2·(v·P_d)`, from the splitting of a polynomial of degree
`≤ d + 1` in two variables as `G₀ + a_1·G₁ + a_2·G₂` with `deg G_i ≤ d`.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

theorem vectorW_deg_fin2 (s : Fin 2 →₀ ℕ) : (s.sum fun _ e => e) = s 0 + s 1 := by
  rw [Finsupp.sum_fintype _ _ (fun _ => rfl), Fin.sum_univ_two]

/-- A polynomial of degree `≤ d + 1` in two variables is `G₀ + a_1·G₁ + a_2·G₂` with
`deg G_i ≤ d`. -/
theorem vectorW_poly_split (d : ℕ) {F : MvPolynomial (Fin 2) K} (hF : F.totalDegree ≤ d + 1) :
    F ∈ restrictTotalDegree (Fin 2) K d ⊔
      (restrictTotalDegree (Fin 2) K d).map (LinearMap.mulLeft K (X 0)) ⊔
      (restrictTotalDegree (Fin 2) K d).map (LinearMap.mulLeft K (X 1)) := by
  rw [F.as_sum]
  refine Submodule.sum_mem _ fun s hs => ?_
  have hdeg : s 0 + s 1 ≤ d + 1 := by
    have := (le_totalDegree hs).trans hF
    rwa [vectorW_deg_fin2] at this
  have hmon : ∀ (s' : Fin 2 →₀ ℕ), s' 0 + s' 1 ≤ d → ∀ c : K,
      monomial s' c ∈ restrictTotalDegree (Fin 2) K d := by
    intro s' hs' c
    rw [mem_restrictTotalDegree]
    refine (totalDegree_monomial_le s' c).trans ?_
    have := vectorW_deg_fin2 s'
    change (s'.sum fun _ e => e) ≤ d
    omega
  by_cases hsd : s 0 + s 1 ≤ d
  · exact Submodule.mem_sup_left (Submodule.mem_sup_left (hmon s hsd _))
  · have hsplit : ∀ i : Fin 2, 1 ≤ s i → monomial s (F.coeff s) =
        X i * monomial (s - Finsupp.single i 1) (F.coeff s) := by
      intro i hi
      rw [X, monomial_mul_monomial, one_mul, add_tsub_cancel_of_le (Finsupp.single_le_iff.mpr hi)]
    by_cases h0 : 1 ≤ s 0
    · refine Submodule.mem_sup_left (Submodule.mem_sup_right ?_)
      rw [hsplit 0 h0]
      refine Submodule.mem_map_of_mem (hmon _ ?_ _)
      simp only [Finsupp.tsub_apply, Finsupp.single_apply]
      simp
      omega
    · have h1 : 1 ≤ s 1 := by omega
      refine Submodule.mem_sup_right ?_
      rw [hsplit 1 h1]
      refine Submodule.mem_map_of_mem (hmon _ ?_ _)
      simp only [Finsupp.tsub_apply, Finsupp.single_apply]
      simp
      omega

theorem vectorW_restrict_succ (d : ℕ) :
    restrictTotalDegree (Fin 2) K (d + 1) = restrictTotalDegree (Fin 2) K d ⊔
      (restrictTotalDegree (Fin 2) K d).map (LinearMap.mulLeft K (X 0)) ⊔
      (restrictTotalDegree (Fin 2) K d).map (LinearMap.mulLeft K (X 1)) := by
  apply le_antisymm
  · intro F hF
    exact vectorW_poly_split d ((mem_restrictTotalDegree _ _ _).mp hF)
  · have hX : ∀ i : Fin 2, (restrictTotalDegree (Fin 2) K d).map (LinearMap.mulLeft K (X i)) ≤
        restrictTotalDegree (Fin 2) K (d + 1) := by
      rintro i _ ⟨G, hG, rfl⟩
      rw [SetLike.mem_coe, mem_restrictTotalDegree] at hG
      rw [mem_restrictTotalDegree, LinearMap.mulLeft_apply]
      refine (totalDegree_mul _ _).trans ?_
      rw [totalDegree_X]
      omega
    refine sup_le (sup_le ?_ (hX 0)) (hX 1)
    intro G hG
    rw [mem_restrictTotalDegree] at hG ⊢
    omega

section MulP

variable {T : Type*} (a₁ a₂ v : T → K)

/-- `v·P_{d+1} = v·P_d + a_1·(v·P_d) + a_2·(v·P_d)`. -/
theorem vectorW_mulP_succ (d : ℕ) :
    mulP a₁ a₂ v (d + 1) = mulP a₁ a₂ v d ⊔ (mulP a₁ a₂ v d).map (LinearMap.mulLeft K a₁) ⊔
      (mulP a₁ a₂ v d).map (LinearMap.mulLeft K a₂) := by
  set φ := (LinearMap.mulLeft K v) ∘ₗ (ev a₁ a₂).toLinearMap with hφ
  have hcomm : ∀ i : Fin 2, (LinearMap.mulLeft K (![a₁, a₂] i)) ∘ₗ φ =
      φ ∘ₗ (LinearMap.mulLeft K (X i : MvPolynomial (Fin 2) K)) := by
    intro i
    refine LinearMap.ext fun G => ?_
    fin_cases i <;> simp [hφ, mul_left_comm]
  have hmap : ∀ i : Fin 2, (mulP a₁ a₂ v d).map (LinearMap.mulLeft K (![a₁, a₂] i)) =
      ((restrictTotalDegree (Fin 2) K d).map (LinearMap.mulLeft K (X i))).map φ := by
    intro i
    change ((restrictTotalDegree (Fin 2) K d).map φ).map _ = _
    rw [← Submodule.map_comp, hcomm i, Submodule.map_comp]
  have h0 := hmap 0
  have h1 := hmap 1
  simp only [Matrix.cons_val_zero, Matrix.cons_val_one] at h0 h1
  rw [h0, h1, mulP, mulP, vectorW_restrict_succ, Submodule.map_sup, Submodule.map_sup]

/-- `v·P_0 = K·v`. -/
theorem vectorW_mulP_zero : mulP a₁ a₂ v 0 = K ∙ v := by
  ext x
  rw [mem_mulP, Submodule.mem_span_singleton]
  constructor
  · rintro ⟨F, hF, rfl⟩
    have hC := totalDegree_eq_zero_iff_eq_C.mp (Nat.le_zero.mp hF)
    have hev : ev a₁ a₂ F = algebraMap K (T → K) (F.coeff 0) := by
      conv_lhs => rw [hC]
      rw [← algebraMap_eq, AlgHom.commutes]
    refine ⟨F.coeff 0, ?_⟩
    rw [hev, Algebra.algebraMap_eq_smul_one, mul_smul_comm, mul_one]
  · rintro ⟨c, rfl⟩
    refine ⟨C c, by simp, ?_⟩
    rw [← algebraMap_eq, AlgHom.commutes, Algebra.algebraMap_eq_smul_one, mul_smul_comm, mul_one]

end MulP

open YangN3Teil3 in
/-- **G-05** (K-23). For a scaled algorithm with (SN2) there is a `w` as in K-23 (`w = f_0(v)`,
`0 ≠ v ∈ Ŝ`). Every such `w` lies in `J`, is not zero, `f_0(N) = w·P_1` has dimension 3,
`w·P_2 ⊆ J`, `w·P_3 ⊆ K′`, and `dim w·P_2 ∈ {5, 6}` (that is `e = dim w·P_2 − 3 ∈ {2, 3}`).
Two such `w` differ by a nonzero factor (so `e` does not depend on the choice). -/
theorem vector_w (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    (∃ w, IsW alg w) ∧
      (∀ w, IsW alg w →
        w ∈ Jspace alg ∧ w ≠ 0 ∧
          (YangN3Teil3.N alg).map (YangN3Teil3.φ alg 0) = wP alg w 1 ∧
          finrank K (wP alg w 1) = 3 ∧
          wP alg w 2 ≤ Jspace alg ∧ wP alg w 3 ≤ Kprime alg ∧
          (finrank K (wP alg w 2) = 5 ∨ finrank K (wP alg w 2) = 6)) ∧
      ∀ w w', IsW alg w → IsW alg w' → ∃ c : K, c ≠ 0 ∧ w' = c • w := by
  obtain ⟨h1, hf, -, -, -⟩ := scaled_basics alg hs
  obtain ⟨-, -, -, hN3, hS1⟩ := restfall alg h1 h2
  obtain ⟨hJ, -, -, hKp, hf0N, hf0N3, -, -⟩ := spaces alg hs h2
  have ha0 : aVec alg 0 = 1 := funext hs
  have hφ : ∀ i y, φ alg i y = aVec alg i * φ alg 0 y := by
    intro i y
    simp only [φ, LinearMap.comp_apply, hf, ha0, one_mul]
  have hφmap : ∀ i, (N alg).map (φ alg i) =
      ((N alg).map (φ alg 0)).map (LinearMap.mulLeft K (aVec alg i)) := by
    intro i
    rw [← Submodule.map_comp]
    congr 1
    exact LinearMap.ext fun y => hφ i y
  set f0N := (N alg).map (φ alg 0) with hf0Ndef
  have hf0NJ : f0N ≤ Jspace alg := by
    rw [hf0N]; exact inf_le_left.trans inf_le_left
  have hf0NaJ : ∀ i : Fin 3, i ≠ 0 → f0N.map (LinearMap.mulLeft K (aVec alg i)) ≤ Jspace alg := by
    intro i hi
    rw [Submodule.map_le_iff_le_comap, hf0N]
    fin_cases i
    · exact absurd rfl hi
    · exact inf_le_left.trans inf_le_right
    · exact inf_le_right
  -- the facts for one `w`
  have key : ∀ w, IsW alg w →
      w ∈ Jspace alg ∧ w ≠ 0 ∧ f0N = wP alg w 1 ∧ finrank K (wP alg w 1) = 3 ∧
        wP alg w 2 ≤ Jspace alg ∧ wP alg w 3 ≤ Kprime alg ∧
        (finrank K (wP alg w 2) = 5 ∨ finrank K (wP alg w 2) = 6) := by
    rintro w ⟨v, hvS, hv0, rfl⟩
    have hvN : v ∈ N alg := hvS.1.1
    have hv1 : φ alg 1 v ∈ f0N := hvS.1.2
    have hv2 : φ alg 2 v ∈ f0N := hvS.2
    rw [hφ] at hv1 hv2
    set w := φ alg 0 v with hwdef
    have hwN : w ∈ f0N := Submodule.mem_map_of_mem hvN
    have hw0 : w ≠ 0 := fun h => hv0 (φ0_injective alg h1 (by rw [← hwdef, h, map_zero]))
    -- `w, a_1 w, a_2 w` are linearly independent (SN2)
    have hli : LinearIndependent K ![w, aVec alg 1 * w, aVec alg 2 * w] := by
      have hne : emb v ≠ 0 := fun h => hv0 (emb_injective (by rw [h, map_zero]))
      have := h2 _ hne
      change LinearIndependent K ![φ alg 0 v, φ alg 1 v, φ alg 2 v] at this
      rwa [hφ 1, hφ 2] at this
    set g3 := ![w, aVec alg 1 * w, aVec alg 2 * w] with hg3
    have hspan3 : Submodule.span K (Set.range g3) ≤ wP alg w 1 := by
      rw [Submodule.span_le, Set.range_subset_iff]
      intro i
      rw [SetLike.mem_coe, wP, mem_mulP]
      fin_cases i
      · exact ⟨1, by simp, by simp [hg3]⟩
      · exact ⟨X 0, by rw [totalDegree_X], by simp [hg3, mul_comm]⟩
      · exact ⟨X 1, by rw [totalDegree_X], by simp [hg3, mul_comm]⟩
    have hP1le : wP alg w 1 ≤ f0N := by
      rw [wP, vectorW_mulP_succ, vectorW_mulP_zero]
      refine sup_le (sup_le ?_ ?_) ?_
      · exact (Submodule.span_singleton_le_iff_mem _ _).mpr hwN
      · rw [Submodule.map_le_iff_le_comap, Submodule.span_singleton_le_iff_mem]
        exact hv1
      · rw [Submodule.map_le_iff_le_comap, Submodule.span_singleton_le_iff_mem]
        exact hv2
    have hspan_eq : Submodule.span K (Set.range g3) = f0N :=
      Submodule.eq_of_le_of_finrank_eq (hspan3.trans hP1le)
        (by rw [finrank_span_eq_card hli, Fintype.card_fin, hf0N3])
    have hP1 : f0N = wP alg w 1 := le_antisymm (hspan_eq ▸ hspan3) hP1le
    have hP2 : wP alg w 2 = f0N ⊔ f0N.map (LinearMap.mulLeft K (aVec alg 1)) ⊔
        f0N.map (LinearMap.mulLeft K (aVec alg 2)) := by
      rw [hP1, wP, wP, vectorW_mulP_succ]
    have hP2J : wP alg w 2 ≤ Jspace alg := by
      rw [hP2]
      exact sup_le (sup_le hf0NJ (hf0NaJ 1 (by decide))) (hf0NaJ 2 (by decide))
    have hP3 : wP alg w 3 ≤ Kprime alg := by
      rw [wP, vectorW_mulP_succ, ← wP, hKp]
      exact sup_le_sup (sup_le_sup hP2J (Submodule.map_mono hP2J)) (Submodule.map_mono hP2J)
    -- lower bound from Lemma B
    have hlow : 5 ≤ finrank K (wP alg w 2) := by
      set S := (N alg).map (emb (K := K) (m := 7)) with hSdef
      have hSN : finrank K S = 3 := by
        rw [← hN3]
        exact (LinearEquiv.finrank_eq (Submodule.equivMapOfInjective _ emb_injective _)).symm
      have hS : S ≠ ⊥ := by
        intro h
        rw [h, finrank_bot] at hSN
        exact absurd hSN (by decide)
      have hB := lemma_B alg h1 h2 S hS
      have hmapS : ∀ i, S.map (f alg i) = (N alg).map (φ alg i) := by
        intro i
        rw [hSdef, ← Submodule.map_comp]
        rfl
      rw [hmapS, hmapS, hmapS, hφmap 1, hφmap 2, ← hf0Ndef, ← hP2, hSN] at hB
      exact hB
    -- upper bound: `w·P_2` is spanned by six vectors
    have hupp : finrank K (wP alg w 2) ≤ 6 := by
      set g6 := ![w, aVec alg 1 * w, aVec alg 2 * w, aVec alg 1 * (aVec alg 1 * w),
        aVec alg 1 * (aVec alg 2 * w), aVec alg 2 * (aVec alg 2 * w)] with hg6
      set A := Submodule.span K (Set.range g6)
      have hmem : ∀ i, g6 i ∈ A := fun i => Submodule.subset_span ⟨i, rfl⟩
      have hA : ∀ x ∈ Submodule.span K (Set.range g3),
          x ∈ A ∧ aVec alg 1 * x ∈ A ∧ aVec alg 2 * x ∈ A := by
        intro x hx
        induction hx using Submodule.span_induction with
        | mem x hx =>
          obtain ⟨i, rfl⟩ := hx
          fin_cases i
          · exact ⟨hmem 0, hmem 1, hmem 2⟩
          · refine ⟨hmem 1, hmem 3, ?_⟩
            show aVec alg 2 * (aVec alg 1 * w) ∈ A
            rw [mul_left_comm]
            exact hmem 4
          · refine ⟨hmem 2, ?_, hmem 5⟩
            exact hmem 4
        | zero => simp
        | add x y _ _ hx hy =>
          exact ⟨A.add_mem hx.1 hy.1, by rw [mul_add]; exact A.add_mem hx.2.1 hy.2.1,
            by rw [mul_add]; exact A.add_mem hx.2.2 hy.2.2⟩
        | smul c x _ hx =>
          exact ⟨A.smul_mem c hx.1, by rw [mul_smul_comm]; exact A.smul_mem c hx.2.1,
            by rw [mul_smul_comm]; exact A.smul_mem c hx.2.2⟩
      have hle : wP alg w 2 ≤ A := by
        rw [hP2, ← hspan_eq]
        refine sup_le (sup_le (fun x hx => (hA x hx).1) ?_) ?_
        · rintro _ ⟨x, hx, rfl⟩; exact (hA x hx).2.1
        · rintro _ ⟨x, hx, rfl⟩; exact (hA x hx).2.2
      calc finrank K (wP alg w 2) ≤ finrank K A := Submodule.finrank_mono hle
        _ ≤ 6 := (finrank_range_le_card (R := K) g6).trans (by simp)
    refine ⟨?_, hw0, hP1, ?_, hP2J, hP3, ?_⟩
    · rw [← hJ]; exact ⟨v, rfl⟩
    · rw [← hP1, hf0N3]
    · omega
  refine ⟨?_, fun w hw => key w hw, ?_⟩
  · have hne : Ssub alg ≠ ⊥ := by
      intro h
      rw [h, finrank_bot] at hS1
      exact absurd hS1 (by decide)
    obtain ⟨v, hv, hv0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hne
    exact ⟨_, v, hv, hv0, rfl⟩
  · rintro _ _ ⟨v, hv, hv0, rfl⟩ ⟨v', hv', hv0', rfl⟩
    have hne : (⟨v, hv⟩ : Ssub alg) ≠ 0 := fun h => hv0 (congrArg Subtype.val h)
    obtain ⟨c, hc⟩ := (finrank_eq_one_iff_of_ne_zero' _ hne).mp hS1 ⟨v', hv'⟩
    have hc' : c • v = v' := congrArg Subtype.val hc
    refine ⟨c, ?_, ?_⟩
    · rintro rfl
      exact hv0' (by rw [← hc', zero_smul])
    · rw [← hc', map_smul]


end K327
end YangBounds
