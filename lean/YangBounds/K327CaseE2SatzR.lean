module

public import YangBounds.K327Defs
public import YangBounds.K327CaseE2Shape
public import YangBounds.K327Koszul

@[expose] public section

/-!
# G-13: Satz R for e = 2 (K-31)

Task S6-04 (stage 6, round 2): skeleton, statement G-13 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-31. Task S6-21 (stage 6, round 5): proof.

The proof follows K-31 of `lean/prosa/s5_327_kette.md`. It uses G-12 (`shape_e2`, K-30 (a),
(c), (d)) and G-14 (`koszul_deg2`, K-3 in dehomogenised form); K-30 (b) is not used. Helper
lemmas carry the prefix `satzRE2_`.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-! ## Helper lemmas (prefix `satzRE2_`) -/

/-- Evaluation of a constant polynomial is the constant vector. -/
theorem satzRE2_ev_C {T : Type*} (a₁ a₂ : T → K) (c : K) : ev a₁ a₂ (C c) = fun _ => c := by
  funext t
  simp [ev]

/-- `deg(c_0 + c_1·a_1 + c_2·a_2) ≤ 1`. -/
theorem satzRE2_totalDegree_lin (c₀ c₁ c₂ : K) :
    (C c₀ + C c₁ * X 0 + C c₂ * X 1 : MvPolynomial (Fin 2) K).totalDegree ≤ 1 := by
  refine (totalDegree_add _ _).trans (max_le ((totalDegree_add _ _).trans (max_le ?_ ?_)) ?_)
  · rw [totalDegree_C]
    omega
  · refine (totalDegree_mul _ _).trans ?_
    rw [totalDegree_C, totalDegree_X]
  · refine (totalDegree_mul _ _).trans ?_
    rw [totalDegree_C, totalDegree_X]

/-- If `c_0 + c_1·a_1 + c_2·a_2 = 0` as a polynomial, then `c_0 = c_1 = c_2 = 0`. -/
theorem satzRE2_lin_eq_zero {c₀ c₁ c₂ : K}
    (h : (C c₀ + C c₁ * X 0 + C c₂ * X 1 : MvPolynomial (Fin 2) K) = 0) :
    c₀ = 0 ∧ c₁ = 0 ∧ c₂ = 0 := by
  have e0 := congrArg (eval ![0, 0]) h
  have e1 := congrArg (eval ![1, 0]) h
  have e2 := congrArg (eval ![0, 1]) h
  simp only [map_add, map_mul, eval_C, eval_X, map_zero, Matrix.cons_val_zero,
    Matrix.cons_val_one] at e0 e1 e2
  refine ⟨by linear_combination e0, by linear_combination e1 - e0, by linear_combination e2 - e0⟩

/-- A polynomial of degree `≤ 1` in `a_1, a_2` is `c_0 + c_1·a_1 + c_2·a_2`. -/
theorem satzRE2_eq_lin {l : MvPolynomial (Fin 2) K} (hl : l.totalDegree ≤ 1) :
    ∃ c₀ c₁ c₂ : K, l = C c₀ + C c₁ * X 0 + C c₂ * X 1 := by
  refine ⟨l.coeff 0, l.coeff (Finsupp.single 0 1), l.coeff (Finsupp.single 1 1), ?_⟩
  have h01 : (Finsupp.single (0 : Fin 2) 1 : Fin 2 →₀ ℕ) ≠ Finsupp.single 1 1 := by
    intro h
    have := congrArg (fun f => f 0) h
    simp at this
  have h0 : ∀ i : Fin 2, (0 : Fin 2 →₀ ℕ) ≠ Finsupp.single i 1 := by
    intro i h
    have := congrArg (fun f => f i) h
    simp at this
  ext m
  simp only [AddMonoidAlgebra.coeff_add, Finsupp.coe_add, Pi.add_apply, coeff_C_mul, coeff_C, coeff_X]
  by_cases hm : l.coeff m = 0
  · rw [hm]
    split_ifs <;> subst_vars <;> simp_all
  · have hsupp : m ∈ l.support := mem_support_iff.2 hm
    have hdeg := (le_totalDegree hsupp).trans hl
    rw [Finsupp.sum_fintype _ _ (fun _ => rfl), Fin.sum_univ_two] at hdeg
    have hcases : m = 0 ∨ m = Finsupp.single 0 1 ∨ m = Finsupp.single 1 1 := by
      have hm' : m = Finsupp.single 0 (m 0) + Finsupp.single 1 (m 1) := by
        ext i
        fin_cases i <;> simp
      rcases Nat.le_one_iff_eq_zero_or_eq_one.1 (show m 0 ≤ 1 by omega) with ha | ha <;>
        rcases Nat.le_one_iff_eq_zero_or_eq_one.1 (show m 1 ≤ 1 by omega) with hb | hb
      · left
        rw [hm', ha, hb]
        simp
      · right; right
        rw [hm', ha, hb]
        simp
      · right; left
        rw [hm', ha, hb]
        simp
      · omega
    rcases hcases with rfl | rfl | rfl
    · simp [Ne.symm (h0 _)]
    · simp only [ite_eq_right (h0 0), ite_eq_right (Ne.symm h01), zero_add]
      simp
    · simp only [ite_eq_right (h0 1), ite_eq_right h01, zero_add]
      simp

/-- Degree bound for `φ_0 + a_1·φ_1 + a_2·φ_2`. -/
theorem satzRE2_totalDegree_syz (φ : Fin 3 → MvPolynomial (Fin 2) K)
    (hφ : ∀ i, (φ i).totalDegree ≤ 2) :
    (φ 0 + X 0 * φ 1 + X 1 * φ 2).totalDegree ≤ 3 := by
  refine (totalDegree_add _ _).trans (max_le ((totalDegree_add _ _).trans (max_le ?_ ?_)) ?_)
  · exact (hφ 0).trans (by norm_num)
  · refine (totalDegree_mul _ _).trans ?_
    rw [totalDegree_X]
    have := hφ 1
    omega
  · refine (totalDegree_mul _ _).trans ?_
    rw [totalDegree_X]
    have := hφ 2
    omega

/-! ## G-13 -/

/-- **G-13** (K-31). If `dim w·P_2 = 5` (`e = 2`), then (KS) holds for `w` and `dim K″ = 21`. -/
theorem satzR_e2 (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) {w : Fin 34 → K} (hw : IsW alg w)
    (he : finrank K (wP alg w 2) = 5) :
    KS alg w ∧ finrank K (Kpp alg) = 21 := by
  obtain ⟨⟨g₀, hg₀deg, hker, -, hinj⟩, ⟨u₁, hu₁, u₂, hu₂, hJ⟩, hK21, -⟩ :=
    shape_e2 alg hs h2 hw he
  refine ⟨?_, hK21⟩
  intro j hj
  obtain ⟨hjJ, hsyz⟩ := (mem_J30 alg).1 hj
  /- `j_i = w·φ_i + s_{i1}·u_1 + s_{i2}·u_2` with `deg φ_i ≤ 2` (K-30 (c)). -/
  have hdec : ∀ i, ∃ φ : MvPolynomial (Fin 2) K, ∃ s₁ s₂ : K, φ.totalDegree ≤ 2 ∧
      j i = w * ev (aVec alg 1) (aVec alg 2) φ + s₁ • u₁ + s₂ • u₂ := by
    intro i
    have hji := hjJ i
    rw [hJ] at hji
    obtain ⟨y, hy, z₂, hz₂, hyz⟩ := Submodule.mem_sup.1 hji
    obtain ⟨x, hx, z₁, hz₁, hxz⟩ := Submodule.mem_sup.1 hy
    obtain ⟨F, hF, hFx⟩ := (mem_mulP (a₁ := aVec alg 1) (a₂ := aVec alg 2)).1 hx
    obtain ⟨s₁, hs₁⟩ := Submodule.mem_span_singleton.1 hz₁
    obtain ⟨s₂, hs₂⟩ := Submodule.mem_span_singleton.1 hz₂
    exact ⟨F, s₁, s₂, hF, by rw [← hyz, ← hxz, ← hFx, ← hs₁, ← hs₂]⟩
  choose φ s₁ s₂ hφ hjφ using hdec
  /- The relation `0 = Σ_i a_i·j_i` gives `w·F + u_1·G_1 + u_2·G_2 = 0` with
  `F = φ_0 + a_1·φ_1 + a_2·φ_2 ∈ P_3` and `G_l = s_{0l} + s_{1l}·a_1 + s_{2l}·a_2 ∈ P_1`. -/
  obtain ⟨F, hFdef⟩ : ∃ F : MvPolynomial (Fin 2) K, F = φ 0 + X 0 * φ 1 + X 1 * φ 2 :=
    ⟨_, rfl⟩
  obtain ⟨G₁, hG₁def⟩ : ∃ G : MvPolynomial (Fin 2) K,
      G = C (s₁ 0) + C (s₁ 1) * X 0 + C (s₁ 2) * X 1 := ⟨_, rfl⟩
  obtain ⟨G₂, hG₂def⟩ : ∃ G : MvPolynomial (Fin 2) K,
      G = C (s₂ 0) + C (s₂ 1) * X 0 + C (s₂ 2) * X 1 := ⟨_, rfl⟩
  have hrel : w * ev (aVec alg 1) (aVec alg 2) F + u₁ * ev (aVec alg 1) (aVec alg 2) G₁ +
      u₂ * ev (aVec alg 1) (aVec alg 2) G₂ = 0 := by
    funext t
    have ht := congrFun hsyz t
    rw [hjφ 0, hjφ 1, hjφ 2] at ht
    rw [hFdef, hG₁def, hG₂def]
    simp only [map_add, map_mul, ev_X0, ev_X1, satzRE2_ev_C,
      Pi.add_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at ht ⊢
    linear_combination ht
  have hFdeg : F.totalDegree ≤ 3 := hFdef ▸ satzRE2_totalDegree_syz φ hφ
  obtain ⟨hG₁, hG₂, l, hl, hFl⟩ :=
    hinj u₁ hu₁ u₂ hu₂ hJ F G₁ G₂ hFdeg (hG₁def ▸ satzRE2_totalDegree_lin _ _ _)
      (hG₂def ▸ satzRE2_totalDegree_lin _ _ _) hrel
  /- All `s_{il} = 0`. -/
  obtain ⟨hs₁0, hs₁1, hs₁2⟩ := satzRE2_lin_eq_zero (hG₁def ▸ hG₁)
  obtain ⟨hs₂0, hs₂1, hs₂2⟩ := satzRE2_lin_eq_zero (hG₂def ▸ hG₂)
  have hs₁ : ∀ i, s₁ i = 0 := by
    intro i
    fin_cases i
    exacts [hs₁0, hs₁1, hs₁2]
  have hs₂ : ∀ i, s₂ i = 0 := by
    intro i
    fin_cases i
    exacts [hs₂0, hs₂1, hs₂2]
  /- `F = g_0·(λ_0 + λ_1·a_1 + λ_2·a_2)`; set `φ'_i := φ_i − λ_i·g_0`. -/
  obtain ⟨c₀, c₁, c₂, hlc⟩ := satzRE2_eq_lin hl
  obtain ⟨c, hcdef⟩ : ∃ c : Fin 3 → K, c = ![c₀, c₁, c₂] := ⟨_, rfl⟩
  obtain ⟨φ', hφ'def⟩ : ∃ φ' : Fin 3 → MvPolynomial (Fin 2) K,
      φ' = fun i => φ i - C (c i) * g₀ := ⟨_, rfl⟩
  have hwg₀ : w * ev (aVec alg 1) (aVec alg 2) g₀ = 0 :=
    (hker g₀ hg₀deg.le).2 ⟨1, by simp⟩
  have hφ'deg : ∀ i, (φ' i).totalDegree ≤ 2 := by
    intro i
    rw [hφ'def]
    refine (totalDegree_sub _ _).trans (max_le (hφ i) ?_)
    refine (totalDegree_mul _ _).trans ?_
    rw [totalDegree_C, hg₀deg]
  have hsum : φ' 0 + X 0 * φ' 1 + X 1 * φ' 2 = 0 := by
    have hF' : φ 0 + X 0 * φ 1 + X 1 * φ 2 = g₀ * (C c₀ + C c₁ * X 0 + C c₂ * X 1) := by
      rw [← hFdef, ← hlc, hFl]
    rw [hφ'def, hcdef]
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.head_cons, Matrix.tail_cons]
    linear_combination hF'
  /- Koszul (G-14) for `φ'`. -/
  obtain ⟨ψ, hψdeg, hψdiag, hψanti, hψ⟩ := koszul_deg2 φ' hφ'deg hsum
  refine ⟨ψ, hψdeg, hψdiag, hψanti, fun i => ?_⟩
  rw [← hψ i, hjφ i, hs₁ i, hs₂ i, zero_smul, zero_smul, add_zero, add_zero, hφ'def]
  funext t
  have ht := congrFun hwg₀ t
  simp only [map_sub, map_mul, satzRE2_ev_C, Pi.mul_apply, Pi.sub_apply, Pi.zero_apply] at ht ⊢
  linear_combination (c i) * ht

end K327
end YangBounds
