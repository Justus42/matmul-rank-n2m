module

public import YangBounds.K327Defs

@[expose] public section

/-!
# G-14: Koszul in degree 2, dehomogenised (K-3)

Task S6-04 (stage 6, round 2): skeleton, statement G-14 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-3. Proof: task S6-22 (stage 6, round 5). The statement is unchanged;
the helper lemmas below carry the prefix `koszul_`.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-! ## Helper lemmas for G-14 (prefix `koszul_`) -/

/-- Two exponent vectors in two variables agree if both coordinates agree. -/
theorem koszul_mono_ext {m n : Fin 2 →₀ ℕ} (h0 : m 0 = n 0) (h1 : m 1 = n 1) : m = n := by
  ext i; fin_cases i
  · exact h0
  · exact h1

/-- The degree of an exponent vector in two variables. -/
theorem koszul_sum_eq (m : Fin 2 →₀ ℕ) : (m.sum fun _ e => e) = m 0 + m 1 := by
  rw [Finsupp.sum_fintype _ _ (fun _ => rfl), Fin.sum_univ_two]

/-- Coefficients above the total degree vanish. -/
theorem koszul_coeff_eq_zero {p : MvPolynomial (Fin 2) K} {n : ℕ} (hp : p.totalDegree ≤ n)
    (d : Fin 2 →₀ ℕ) (hd : n < d 0 + d 1) : p.coeff d = 0 := by
  by_contra h
  have := (le_totalDegree (mem_support_iff.2 h)).trans hp
  rw [koszul_sum_eq] at this
  omega

/-- A polynomial of degree `≤ 2` in two variables whose three coefficients of degree `2`
vanish has degree `≤ 1`. -/
theorem koszul_totalDegree_le_one {p : MvPolynomial (Fin 2) K} (hp : p.totalDegree ≤ 2)
    (h20 : p.coeff (Finsupp.single 0 2) = 0)
    (h11 : p.coeff (Finsupp.single 0 1 + Finsupp.single 1 1) = 0)
    (h02 : p.coeff (Finsupp.single 1 2) = 0) : p.totalDegree ≤ 1 := by
  refine Finset.sup_le fun m hm => ?_
  have hle := (le_totalDegree hm).trans hp
  rw [mem_support_iff] at hm
  rw [koszul_sum_eq] at hle ⊢
  by_contra hlt
  rcases (show (m 0 = 2 ∧ m 1 = 0) ∨ (m 0 = 1 ∧ m 1 = 1) ∨ (m 0 = 0 ∧ m 1 = 2) by omega) with
    ⟨a, b⟩ | ⟨a, b⟩ | ⟨a, b⟩
  · exact hm (by rw [koszul_mono_ext (m := m) (n := Finsupp.single 0 2) (by simp [a]) (by simp [b])]; exact h20)
  · exact hm (by rw [koszul_mono_ext (m := m) (n := Finsupp.single 0 1 + Finsupp.single 1 1)
      (by simp [a]) (by simp [b])]; exact h11)
  · exact hm (by rw [koszul_mono_ext (m := m) (n := Finsupp.single 1 2) (by simp [a]) (by simp [b])]; exact h02)

/-- `X 0 ^ 2` etc. as monomials: the products used for `u * X 1` and `u * X 0`. -/
theorem koszul_uX1 (b c : K) :
    (C b * X (0 : Fin 2) + C c * X 1 : MvPolynomial (Fin 2) K) * X 1 =
      monomial (Finsupp.single (0 : Fin 2) 1 + Finsupp.single 1 1) b +
        monomial (Finsupp.single (1 : Fin 2) 2) c := by
  simp only [add_mul, X, C_mul_monomial, monomial_mul_monomial, mul_one]
  rw [← Finsupp.single_add]

theorem koszul_uX0 (b c : K) :
    (C b * X (0 : Fin 2) + C c * X 1 : MvPolynomial (Fin 2) K) * X 0 =
      monomial (Finsupp.single (0 : Fin 2) 2) b +
        monomial (Finsupp.single (0 : Fin 2) 1 + Finsupp.single 1 1) c := by
  simp only [add_mul, X, C_mul_monomial, monomial_mul_monomial, mul_one]
  rw [← Finsupp.single_add, add_comm (Finsupp.single (1 : Fin 2) 1)]

theorem koszul_totalDegree_u (b c : K) :
    (C b * X (0 : Fin 2) + C c * X 1 : MvPolynomial (Fin 2) K).totalDegree ≤ 1 := by
  refine (totalDegree_add _ _).trans (max_le ?_ ?_) <;>
  · refine (totalDegree_mul _ _).trans ?_
    rw [totalDegree_C, zero_add]
    exact (totalDegree_X _).le

/-- **G-14** (K-3, dehomogenised form). Over any field: if `φ_0, φ_1, φ_2` have degree `≤ 2` and
`φ_0 + a_1·φ_1 + a_2·φ_2 = 0` as a polynomial, then `φ_i = Σ_k ψ_{ik}·a_k` (`a_0 = 1`) with
`ψ_{ik}` of degree `≤ 1`, `ψ_{ii} = 0` and `ψ_{ki} = −ψ_{ik}`.

Proof (by coefficients, instead of homogenising as in the prose of K-3): the coefficients of
degree `3` of the relation give `φ_1 = a_2·u + (deg ≤ 1)` and `φ_2 = −a_1·u + (deg ≤ 1)` for the
linear form `u = b·a_1 + c·a_2` read off from `φ_1`. Then `ψ_{12} = u`,
`ψ_{01} = u·a_2 − φ_1`, `ψ_{02} = −u·a_1 − φ_2`, and the relation gives the row `i = 0`. -/
theorem koszul_deg2 (φ : Fin 3 → MvPolynomial (Fin 2) K) (hφ : ∀ i, (φ i).totalDegree ≤ 2)
    (h : φ 0 + X 0 * φ 1 + X 1 * φ 2 = 0) :
    ∃ ψ : Fin 3 → Fin 3 → MvPolynomial (Fin 2) K,
      (∀ i k, (ψ i k).totalDegree ≤ 1) ∧ (∀ i, ψ i i = 0) ∧ (∀ i k, ψ k i = -ψ i k) ∧
        ∀ i, φ i = ∑ k, ψ i k * Xa k := by
  classical
  -- coefficient equations in degree 3
  have hc : ∀ d, (φ 0).coeff d + (X 0 * φ 1).coeff d + (X 1 * φ 2).coeff d = 0 := fun d => by
    simpa using congrArg (fun p : MvPolynomial (Fin 2) K => p.coeff d) h
  have e30 := hc (Finsupp.single 0 3)
  have e21 := hc (Finsupp.single 0 2 + Finsupp.single 1 1)
  have e12 := hc (Finsupp.single 0 1 + Finsupp.single 1 2)
  have e03 := hc (Finsupp.single 1 3)
  rw [coeff_X_mul', coeff_X_mul', koszul_coeff_eq_zero (hφ 0) _ (by simp)] at e30 e21 e12 e03
  rw [ite_eq_left (by simp), ite_eq_right (by simp),
    show Finsupp.single (0 : Fin 2) 3 - Finsupp.single 0 1 = Finsupp.single 0 2 from
      koszul_mono_ext (by simp) (by simp)] at e30
  rw [ite_eq_left (by simp), ite_eq_left (by simp),
    show Finsupp.single (0 : Fin 2) 2 + Finsupp.single 1 1 - Finsupp.single 0 1 =
      Finsupp.single 0 1 + Finsupp.single 1 1 from koszul_mono_ext (by simp) (by simp),
    show Finsupp.single (0 : Fin 2) 2 + Finsupp.single 1 1 - Finsupp.single 1 1 =
      Finsupp.single 0 2 from koszul_mono_ext (by simp) (by simp)] at e21
  rw [ite_eq_left (by simp), ite_eq_left (by simp),
    show Finsupp.single (0 : Fin 2) 1 + Finsupp.single 1 2 - Finsupp.single 0 1 =
      Finsupp.single 1 2 from koszul_mono_ext (by simp) (by simp),
    show Finsupp.single (0 : Fin 2) 1 + Finsupp.single 1 2 - Finsupp.single 1 1 =
      Finsupp.single 0 1 + Finsupp.single 1 1 from koszul_mono_ext (by simp) (by simp)] at e12
  rw [ite_eq_right (by simp), ite_eq_left (by simp),
    show Finsupp.single (1 : Fin 2) 3 - Finsupp.single 1 1 = Finsupp.single 1 2 from
      koszul_mono_ext (by simp) (by simp)] at e03
  -- the linear form `u = ψ_{12}`
  obtain ⟨b, hb⟩ : ∃ b, b = (φ 1).coeff (Finsupp.single 0 1 + Finsupp.single 1 1) := ⟨_, rfl⟩
  obtain ⟨c, hc'⟩ : ∃ c, c = (φ 1).coeff (Finsupp.single 1 2) := ⟨_, rfl⟩
  obtain ⟨u, hu⟩ : ∃ u : MvPolynomial (Fin 2) K, u = C b * X 0 + C c * X 1 := ⟨_, rfl⟩
  have hne1 : (Finsupp.single 0 1 + Finsupp.single 1 1 : Fin 2 →₀ ℕ) ≠ Finsupp.single 0 2 :=
    fun e => by simpa using congrArg (· 0) e
  have hne2 : (Finsupp.single 1 2 : Fin 2 →₀ ℕ) ≠ Finsupp.single 0 2 :=
    fun e => by simpa using congrArg (· 0) e
  have hne3 : (Finsupp.single 1 2 : Fin 2 →₀ ℕ) ≠ Finsupp.single 0 1 + Finsupp.single 1 1 :=
    fun e => by simpa using congrArg (· 0) e
  have hdu : u.totalDegree ≤ 1 := hu ▸ koszul_totalDegree_u b c
  have hdu2 : ∀ s, (u * X s).totalDegree ≤ 2 := fun s =>
    (totalDegree_mul _ _).trans (add_le_add hdu (totalDegree_X s).le)
  have k1 := koszul_uX1 b c
  have k0 := koszul_uX0 b c
  rw [← hu] at k1 k0
  have hp : (u * X 1 - φ 1).totalDegree ≤ 1 := by
    refine koszul_totalDegree_le_one ((totalDegree_sub _ _).trans (max_le (hdu2 1) (hφ 1)))
      ?_ ?_ ?_
    all_goals rw [coeff_sub, k1, AddMonoidAlgebra.coeff_add, Finsupp.add_apply, coeff_monomial, coeff_monomial]
    · rw [ite_eq_right hne1, ite_eq_right hne2]; linear_combination -e30
    · rw [ite_eq_left rfl, ite_eq_right hne3, hb]; ring
    · rw [ite_eq_right hne3.symm, ite_eq_left rfl, hc']; ring
  have hq : (-(u * X 0) - φ 2).totalDegree ≤ 1 := by
    refine koszul_totalDegree_le_one ((totalDegree_sub _ _).trans
      (max_le ((totalDegree_neg _).le.trans (hdu2 0)) (hφ 2))) ?_ ?_ ?_
    all_goals rw [coeff_sub, coeff_neg, k0, AddMonoidAlgebra.coeff_add, Finsupp.add_apply, coeff_monomial, coeff_monomial]
    all_goals simp only [hne1, hne1.symm, hne2.symm, hne3.symm, ite_true, ite_false]
    · linear_combination -e21 - hb
    · linear_combination -e12 - hc'
    · linear_combination -e03
  refine ⟨![![0, u * X 1 - φ 1, -(u * X 0) - φ 2], ![-(u * X 1 - φ 1), 0, u],
    ![-(-(u * X 0) - φ 2), -u, 0]], ?_, ?_, ?_, ?_⟩
  · intro i k
    have hp' : (φ 1 - u * X 1).totalDegree ≤ 1 := by
      rw [← totalDegree_neg, neg_sub]; exact hp
    have hq' : (φ 2 + u * X 0).totalDegree ≤ 1 := by
      rw [← totalDegree_neg]; convert hq using 2; ring
    fin_cases i <;> fin_cases k <;> simp [totalDegree_neg, hp, hq, hdu, hp', hq']
  · intro i; fin_cases i <;> rfl
  · intro i k
    fin_cases i <;> fin_cases k <;> simp [sub_eq_add_neg, add_comm]
  · intro i
    fin_cases i <;> simp [Xa, Fin.sum_univ_three]
    linear_combination h

end K327
end YangBounds
