module

public import YangBounds.K327Defs
public import YangBounds.K327Spaces
public import YangBounds.K327VectorW
public import YangBounds.K327Decomp

@[expose] public section

/-!
# G-09: the closing lemma (K-27)

Task S6-04 (stage 6, round 2): skeleton, statement G-09 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-27.

Task S6-17 (stage 6, round 4): proof. It follows `lean/prosa/s5_327_kette.md`, K-27, with the
corrected list of premises of the plan, Section 1.2: `dim K″ = 21`, (KS), `a_0 = 1` (from (SC)),
`dim K′ = 13` (G-03), `w·P_2 ⊆ J` (G-05), `Θ(J³_0) ∩ K′ = 0` and `dim Θ(J³_0) = 8` (G-07), and
`ω_{ik}·J ⊆ K″` (G-08). Helper lemmas carry the prefix `closing_`.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

section Helpers

variable {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)

/-- `a_0 = 1` for a scaled algorithm. -/
theorem closing_aVec_zero (hs : Scaled alg) : aVec alg 0 = 1 :=
  funext fun t => hs t

/-- `v·P_d ⊆ v·P_{d'}` for `d ≤ d'`. -/
theorem closing_wP_mono (v : Fin r → K) {d d' : ℕ} (h : d ≤ d') : wP alg v d ≤ wP alg v d' := by
  intro x hx
  obtain ⟨F, hF, hFx⟩ := (mem_mulP (a₁ := aVec alg 1) (a₂ := aVec alg 2)).1 hx
  exact (mem_mulP (a₁ := aVec alg 1) (a₂ := aVec alg 2)).2 ⟨F, hF.trans h, hFx⟩

/-- `v·f ∈ v·P_d` for `deg f ≤ d`. -/
theorem closing_mem_wP (v : Fin r → K) {d : ℕ} {F : MvPolynomial (Fin 2) K}
    (hF : F.totalDegree ≤ d) : v * ev (aVec alg 1) (aVec alg 2) F ∈ wP alg v d :=
  (mem_mulP (a₁ := aVec alg 1) (a₂ := aVec alg 2)).2 ⟨F, hF, rfl⟩

/-- `a_l·(v·f) ∈ v·P_2` for `deg f ≤ 1` and `l = 1, 2`. -/
theorem closing_aVec_mul_mem_wP (v : Fin r → K) {F : MvPolynomial (Fin 2) K}
    (hF : F.totalDegree ≤ 1) (l : Fin 2) :
    aVec alg l.succ * (v * ev (aVec alg 1) (aVec alg 2) F) ∈ wP alg v 2 := by
  have hdeg : (X l * F).totalDegree ≤ 2 :=
    (totalDegree_mul _ _).trans (by rw [totalDegree_X]; omega)
  have hmem := closing_mem_wP alg v hdeg
  have hev : ev (aVec alg 1) (aVec alg 2) (X l) = aVec alg l.succ := by
    fin_cases l <;> simp
  rw [map_mul, hev] at hmem
  convert hmem using 1
  ring

/-- `deg(Σ_k ψ_{ik}·a_k) ≤ 2` for `deg ψ_{ik} ≤ 1` (with `a_0 = 1`). -/
theorem closing_totalDegree_sum (ψ : Fin 3 → MvPolynomial (Fin 2) K)
    (hψ : ∀ k, (ψ k).totalDegree ≤ 1) : (∑ k, ψ k * Xa k).totalDegree ≤ 2 := by
  refine (totalDegree_finset_sum _ _).trans (Finset.sup_le fun k _ => ?_)
  refine (totalDegree_mul _ _).trans ?_
  have hX : (Xa k : MvPolynomial (Fin 2) K).totalDegree ≤ 1 := by
    fin_cases k <;> simp [Xa, totalDegree_X]
  have := hψ k
  omega

/-- K-27 (a), in the form used here: for `j_i = w·(Σ_k ψ_{ik}·a_k)` with `ψ_{ii} = 0` and
`ψ_{ki} = −ψ_{ik}`, and for every `x`,
`x·Θ(j) = −(ω_{01}·(x·w·ψ_{01}) + ω_{02}·(x·w·ψ_{02}) + ω_{12}·(x·w·ψ_{12}))`. -/
theorem closing_Theta_eq (hs : Scaled alg) (w : Fin r → K) (j : Fin 3 → Fin r → K)
    (ψ : Fin 3 → Fin 3 → MvPolynomial (Fin 2) K) (hdiag : ∀ i, ψ i i = 0)
    (hanti : ∀ i k, ψ k i = -ψ i k)
    (hj : ∀ i, j i = w * ev (aVec alg 1) (aVec alg 2) (∑ k, ψ i k * Xa k)) (x : Fin r → K) :
    x * Theta alg j =
      -((aVec alg 0 * bVec alg 1 - aVec alg 1 * bVec alg 0) *
            (x * (w * ev (aVec alg 1) (aVec alg 2) (ψ 0 1))) +
          (aVec alg 0 * bVec alg 2 - aVec alg 2 * bVec alg 0) *
            (x * (w * ev (aVec alg 1) (aVec alg 2) (ψ 0 2))) +
          (aVec alg 1 * bVec alg 2 - aVec alg 2 * bVec alg 1) *
            (x * (w * ev (aVec alg 1) (aVec alg 2) (ψ 1 2)))) := by
  have h10 := hanti 0 1
  have h20 := hanti 0 2
  have h21 := hanti 1 2
  rw [Theta_apply, Fin.sum_univ_three, hj 0, hj 1, hj 2]
  simp only [Fin.sum_univ_three, map_add, map_mul, Xa, Matrix.cons_val_zero,
    Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, map_one,
    ev_X0, ev_X1, hdiag, h10, h20, h21, map_neg, map_zero, closing_aVec_zero alg hs]
  ring

end Helpers

/-- **G-09** (K-27, closing lemma). If `dim K″ = 21` and (KS) holds for `w`, then
`K″ = K′ ⊕ Θ(J³_0)`, `K″` is an `𝒜`-module, and `J³_0 ⊆ (w·P_2)³`. -/
theorem closing_lemma (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) {w : Fin 34 → K} (hw : IsW alg w)
    (h21 : finrank K (Kpp alg) = 21) (hKS : KS alg w) :
    Kpp alg = Kprime alg ⊔ (J30 alg).map (Theta alg) ∧
      Disjoint (Kprime alg) ((J30 alg).map (Theta alg)) ∧
      IsAModule alg (Kpp alg) ∧
      ∀ j ∈ J30 alg, ∀ i, j i ∈ wP alg w 2 := by
  -- the premises used: G-03 (dim K′ = 13), G-05 (w·P_2 ⊆ J), G-07 (D′), G-08 (ω·J ⊆ K″)
  have hK13 : finrank K (Kprime alg) = 13 := (spaces alg hs h2).2.2.1
  have hwP2 : wP alg w 2 ≤ Jspace alg := ((vector_w alg hs h2).2.1 w hw).2.2.2.2.1
  have hD := condition_D' alg hs h2
  have hdisj : Disjoint (Kprime alg) ((J30 alg).map (Theta alg)) := hD.2.2.2.1.symm
  have h8 : finrank K ((J30 alg).map (Theta alg)) = 8 := hD.2.2.2.2
  have hom := omega_mul_J alg hs
  -- the three summands `ω_{ik}·x` with `x ∈ w·P_2` lie in `K″`
  have hsum : ∀ x₁ x₂ x₃ : Fin 34 → K, x₁ ∈ wP alg w 2 → x₂ ∈ wP alg w 2 → x₃ ∈ wP alg w 2 →
      -((aVec alg 0 * bVec alg 1 - aVec alg 1 * bVec alg 0) * x₁ +
          (aVec alg 0 * bVec alg 2 - aVec alg 2 * bVec alg 0) * x₂ +
          (aVec alg 1 * bVec alg 2 - aVec alg 2 * bVec alg 1) * x₃) ∈ Kpp alg := by
    intro x₁ x₂ x₃ h₁ h₂ h₃
    exact Submodule.neg_mem _ (Submodule.add_mem _ (Submodule.add_mem _
      (hom 0 1 x₁ (hwP2 h₁)) (hom 0 2 x₂ (hwP2 h₂))) (hom 1 2 x₃ (hwP2 h₃)))
  -- K-27 (a) to (c) for one `j ∈ J³_0`: `Θ(j) ∈ K″` and `a_l·Θ(j) ∈ K″`
  have hTheta : ∀ j ∈ J30 alg, Theta alg j ∈ Kpp alg ∧
      ∀ l : Fin 2, aVec alg l.succ * Theta alg j ∈ Kpp alg := by
    intro j hj
    obtain ⟨ψ, hdeg, hdiag, hanti, hjψ⟩ := hKS j hj
    have hg : ∀ i k, w * ev (aVec alg 1) (aVec alg 2) (ψ i k) ∈ wP alg w 2 := fun i k =>
      closing_wP_mono alg w (by norm_num) (closing_mem_wP alg w (hdeg i k))
    refine ⟨?_, fun l => ?_⟩
    · have h := closing_Theta_eq alg hs w j ψ hdiag hanti hjψ 1
      simp only [one_mul] at h
      rw [h]
      exact hsum _ _ _ (hg 0 1) (hg 0 2) (hg 1 2)
    · rw [closing_Theta_eq alg hs w j ψ hdiag hanti hjψ]
      exact hsum _ _ _ (closing_aVec_mul_mem_wP alg w (hdeg 0 1) l)
        (closing_aVec_mul_mem_wP alg w (hdeg 0 2) l) (closing_aVec_mul_mem_wP alg w (hdeg 1 2) l)
  -- K-27 (b)
  have hle : Kprime alg ⊔ (J30 alg).map (Theta alg) ≤ Kpp alg := by
    refine sup_le (le_sup_left.trans le_sup_left) ?_
    rintro _ ⟨j, hj, rfl⟩
    exact (hTheta j hj).1
  have hfin : finrank K ↥(Kprime alg ⊔ (J30 alg).map (Theta alg)) = 21 := by
    have h := Submodule.finrank_sup_add_finrank_inf_eq (Kprime alg) ((J30 alg).map (Theta alg))
    rw [disjoint_iff.1 hdisj, finrank_bot, hK13, h8] at h
    omega
  have hKpp : Kpp alg = Kprime alg ⊔ (J30 alg).map (Theta alg) :=
    (Submodule.eq_of_le_of_finrank_eq hle (by rw [hfin, h21])).symm
  refine ⟨hKpp, hdisj, ?_, ?_⟩
  -- K-27 (c)
  · have hK'1 : ∀ y ∈ Kprime alg, aVec alg 1 * y ∈ Kpp alg := fun y hy =>
      le_sup_left (a := Kprime alg ⊔ (Kprime alg).map (LinearMap.mulLeft K (aVec alg 1)))
        (le_sup_right (a := Kprime alg) (Submodule.mem_map_of_mem hy))
    have hK'2 : ∀ y ∈ Kprime alg, aVec alg 2 * y ∈ Kpp alg := fun y hy =>
      le_sup_right (a := Kprime alg ⊔ (Kprime alg).map (LinearMap.mulLeft K (aVec alg 1)))
        (Submodule.mem_map_of_mem (f := LinearMap.mulLeft K (aVec alg 2)) hy)
    intro x hx
    rw [hKpp] at hx
    obtain ⟨y, hy, _, ⟨j, hj, rfl⟩, rfl⟩ := Submodule.mem_sup.1 hx
    refine ⟨?_, ?_⟩
    · rw [mul_add]
      exact Submodule.add_mem _ (hK'1 y hy) ((hTheta j hj).2 0)
    · rw [mul_add]
      exact Submodule.add_mem _ (hK'2 y hy) ((hTheta j hj).2 1)
  -- K-27 (d)
  · intro j hj i
    obtain ⟨ψ, hdeg, -, -, hjψ⟩ := hKS j hj
    rw [hjψ i]
    exact closing_mem_wP alg w (closing_totalDegree_sum (ψ i) (hdeg i))

end K327
end YangBounds
