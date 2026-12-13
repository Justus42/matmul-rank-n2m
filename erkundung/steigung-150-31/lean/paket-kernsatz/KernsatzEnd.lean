module

public import YangBounds.KernsatzF
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FinCases

@[expose] public section

/-!
# Realisations and the three net kernels (Fable §5.3, §5.4)

`famReal b t` is the two-parameter realisation of Fable §5.3 (points from
`chatgpt-f27-char3.md` §2), faithful for `b ∉ {0, 1}`, `t ∉ {0, -1}`. Every field with an element
`a ∉ {0, 1}` has one: `(b, t) = (a, a)`, or `(a, 1)` if `a = -1`.

`F27`, `F40`, `F108` are the paired systems of Fable §5.4 (all side conditions by `decide`).
With `satzF` they give, over every such field,
`R(⟨3,2,25⟩) ≤ 123`, `R(⟨3,2,37⟩) ≤ 182`, `R(⟨3,2,99⟩) ≤ 486`.
-/

set_option maxRecDepth 100000

namespace MatMulRank.Kernsatz

open Matrix Net

variable {K : Type*} [Field K]

/-- The points of the two-parameter family. Index `(c, i)`: colour `c` (`A, B, C`), point
`i + 1`. -/
def famPt (b t : K) (x : Pt) : Fin 3 → K :=
  ![![![1, 0, 0], ![0, 0, 1], ![b, b + t * (b - 1), t]],
    ![![0, 1, 0], ![b, 1, -1], ![1, 1, t]],
    ![![1, 1, 0], ![0, 1, -1], ![b, 1, t]]] x.1 x.2

/-- The normals of the two-parameter family. Index `(i, k)`: the line `ℓ_{i+1,k+1}`. -/
def famNrm (b t : K) (τ : Ln) : Fin 3 → K :=
  ![![![0, 0, 1], ![0, 1, 1], ![0, t, -1]],
    ![![1, -1, 0], ![1, 0, 0], ![1, -b, 0]],
    ![![1, -1, b - 1], ![-1 - t, 1, 1], ![t, 0, -b]]] τ.1 τ.2

theorem iff_of_on {E : K} {P : Prop} (h1 : P → E = 0) (h2 : ¬ P → E ≠ 0) : E = 0 ↔ P :=
  ⟨fun h => by_contra fun hP => h2 hP h, h1⟩

/-- Fable's lemma (two-parameter family): faithful for `b ∉ {0, 1}`, `t ∉ {0, -1}`. -/
theorem famReal_faithful {b t : K} (hb0 : b ≠ 0) (hb1 : b ≠ 1) (ht0 : t ≠ 0) (ht1 : t ≠ -1)
    (x : Pt) (τ : Ln) : famNrm b t τ ⬝ᵥ famPt b t x = 0 ↔ On x τ := by
  have n1 : (1 : K) ≠ 0 := one_ne_zero
  have nb1 : b - 1 ≠ 0 := sub_ne_zero.2 hb1
  have nt1 : t + 1 ≠ 0 := fun h => ht1 (eq_neg_of_add_eq_zero_left h)
  have nbt1 : b * (t + 1) ≠ 0 := mul_ne_zero hb0 nt1
  have ntb1 : t * (b - 1) ≠ 0 := mul_ne_zero ht0 nb1
  have nb1t1 : (b - 1) * (t + 1) ≠ 0 := mul_ne_zero nb1 nt1
  have ntb1t1 : t * (b - 1) * (t + 1) ≠ 0 := mul_ne_zero ntb1 nt1
  have nbb1t1 : b * (b - 1) * (t + 1) ≠ 0 := mul_ne_zero (mul_ne_zero hb0 nb1) nt1
  obtain ⟨c, i⟩ := x
  obtain ⟨i', k⟩ := τ
  fin_cases c <;> fin_cases i <;> fin_cases i' <;> fin_cases k <;>
  · refine iff_of_on (fun hOn => ?_) (fun hOn => ?_)
    · first
        | exact absurd hOn (by decide)
        | simp only [famPt, famNrm, dotProduct, Fin.sum_univ_three, Fin.isValue,
            Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val]
          ring
    · first
        | exact absurd hOn (by decide)
        | simp only [famPt, famNrm, dotProduct, Fin.sum_univ_three, Fin.isValue,
            Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val]
          intro h
          first
            | exact n1 (by linear_combination h) | exact n1 (by linear_combination -h)
            | exact hb0 (by linear_combination h) | exact hb0 (by linear_combination -h)
            | exact ht0 (by linear_combination h) | exact ht0 (by linear_combination -h)
            | exact nb1 (by linear_combination h) | exact nb1 (by linear_combination -h)
            | exact nt1 (by linear_combination h) | exact nt1 (by linear_combination -h)
            | exact nbt1 (by linear_combination h) | exact nbt1 (by linear_combination -h)
            | exact ntb1 (by linear_combination h) | exact ntb1 (by linear_combination -h)
            | exact nb1t1 (by linear_combination h) | exact nb1t1 (by linear_combination -h)
            | exact ntb1t1 (by linear_combination h) | exact nbb1t1 (by linear_combination -h)

/-- The two-parameter realisation. -/
def famReal {b t : K} (hb0 : b ≠ 0) (hb1 : b ≠ 1) (ht0 : t ≠ 0) (ht1 : t ≠ -1) :
    Realization K :=
  ⟨famPt b t, famNrm b t, famReal_faithful hb0 hb1 ht0 ht1⟩

/-- Every field with an element `a ∉ {0, 1}` has a faithful realisation of the net:
`(b, t) = (a, a)`, or `(a, 1)` if `a = -1`. -/
theorem exists_realization (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) : Nonempty (Realization K) := by
  obtain ⟨a, ha0, ha1⟩ := h
  by_cases hm : a = -1
  · refine ⟨famReal (b := a) (t := 1) ha0 ha1 one_ne_zero fun h1 => ha1 ?_⟩
    rw [hm, ← h1]
  · exact ⟨famReal ha0 ha1 ha0 hm⟩

/-! ## The three kernels -/

namespace PairedSystem

/-- The kernel F27 (Fable §5.4): `e₀ = (A2,B1,C3)`, `e_A`, `e_B`, `e_C`. -/
def F27 : PairedSystem 4 3 where
  atom := ![.inl (1, 0, 2), .inr ((0, 0), (0, 1)), .inr ((1, 2), (2, 1)), .inr ((2, 0), (2, 0))]
  valid := by decide
  col := ![0, 1, 2]
  red := ![![0, 1], ![0, 2], ![0, 3]]
  line := ![![(1, 0), (0, 1)], ![(0, 0), (2, 1)], ![(0, 2), (2, 0)]]
  redir_eq := by decide
  disjoint := by decide
  partner_pure := by decide
  inj := by decide
  surj := by decide

/-- The kernel F40 (Fable §5.4). -/
def F40 : PairedSystem 6 5 where
  atom := ![
    .inl (1, 0, 2), .inl (0, 0, 2), .inr ((1, 2), (2, 1)), .inr ((1, 1), (2, 0)),
    .inr ((2, 0), (2, 0)), .inr ((2, 1), (2, 1))]
  valid := by decide
  col := ![0, 1, 2, 1, 2]
  red := ![![0, 1], ![0, 2], ![0, 4], ![1, 3], ![1, 5]]
  line := ![
    ![(1, 0), (0, 1)], ![(0, 0), (2, 1)], ![(0, 2), (2, 0)], ![(1, 1), (2, 0)], ![(1, 2), (2, 1)]]
  redir_eq := by decide
  disjoint := by decide
  partner_pure := by decide
  inj := by decide
  surj := by decide

/-- The kernel F108 (Fable §5.4): all eighteen triangles, paired by the flips. -/
def F108 : PairedSystem 18 27 where
  atom := ![
    .inl (0, 0, 1), .inl (0, 0, 2), .inl (0, 1, 0), .inl (0, 1, 2), .inl (0, 2, 0), .inl (0, 2, 1),
    .inl (1, 0, 0), .inl (1, 0, 2), .inl (1, 1, 0), .inl (1, 1, 1), .inl (1, 2, 1), .inl (1, 2, 2),
    .inl (2, 0, 0), .inl (2, 0, 1), .inl (2, 1, 1), .inl (2, 1, 2), .inl (2, 2, 0), .inl (2, 2, 2)]
  valid := by decide
  col := ![0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2]
  red := ![
    ![0, 13], ![1, 7], ![2, 8], ![3, 15], ![4, 16], ![5, 10], ![6, 12], ![9, 14], ![11, 17],
    ![0, 5], ![1, 3], ![2, 4], ![6, 8], ![7, 11], ![9, 10], ![12, 16], ![13, 14], ![15, 17],
    ![0, 1], ![2, 3], ![4, 5], ![6, 7], ![8, 9], ![10, 11], ![12, 13], ![14, 15], ![16, 17]]
  line := ![
    ![(0, 2), (2, 0)], ![(0, 1), (1, 0)], ![(0, 2), (1, 1)], ![(0, 0), (2, 1)], ![(0, 1), (2, 2)],
    ![(0, 0), (1, 2)], ![(1, 2), (2, 1)], ![(1, 0), (2, 2)], ![(1, 1), (2, 0)], ![(2, 2), (1, 0)],
    ![(1, 1), (2, 0)], ![(1, 2), (2, 1)], ![(2, 2), (0, 1)], ![(0, 0), (2, 1)], ![(2, 0), (0, 2)],
    ![(1, 1), (0, 2)], ![(0, 0), (1, 2)], ![(0, 1), (1, 0)], ![(2, 1), (1, 2)], ![(1, 0), (2, 2)],
    ![(2, 0), (1, 1)], ![(2, 0), (0, 2)], ![(0, 0), (2, 1)], ![(0, 1), (2, 2)], ![(1, 0), (0, 1)],
    ![(1, 1), (0, 2)], ![(0, 0), (1, 2)]]
  redir_eq := by decide
  disjoint := by decide
  partner_pure := by decide
  inj := by decide
  surj := by decide

theorem F27_nT : F27.nT = 1 := by decide
theorem F27_nS : F27.nS = 3 := by decide
theorem F40_nT : F40.nT = 2 := by decide
theorem F40_nS : F40.nS = 4 := by decide
theorem F108_nT : F108.nT = 18 := by decide
theorem F108_nS : F108.nS = 0 := by decide

end PairedSystem

open PairedSystem

/-- **F27.** Over every field with an element `a ∉ {0, 1}`: `R(⟨3,2,25⟩) ≤ 123`. -/
theorem tensorRank_3_2_25_le (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) : tensorRank K 3 2 25 ≤ 123 := by
  obtain ⟨ρ⟩ := exists_realization h
  have := (F27.satzF ρ).2.2.2.2 25 (by rw [F27_nT, F27_nS])
  rwa [F27_nT, F27_nS] at this

/-- **F40.** Over every field with an element `a ∉ {0, 1}`: `R(⟨3,2,37⟩) ≤ 182`. -/
theorem tensorRank_3_2_37_le (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) : tensorRank K 3 2 37 ≤ 182 := by
  obtain ⟨ρ⟩ := exists_realization h
  have := (F40.satzF ρ).2.2.2.2 37 (by rw [F40_nT, F40_nS])
  rwa [F40_nT, F40_nS] at this

/-- **F108.** Over every field with an element `a ∉ {0, 1}`: `R(⟨3,2,99⟩) ≤ 486`. -/
theorem tensorRank_3_2_99_le (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) : tensorRank K 3 2 99 ≤ 486 := by
  obtain ⟨ρ⟩ := exists_realization h
  have := (F108.satzF ρ).2.2.2.2 99 (by rw [F108_nT, F108_nS])
  rwa [F108_nT, F108_nS] at this

end MatMulRank.Kernsatz

#print axioms MatMulRank.Kernsatz.PairedSystem.satzF
#print axioms MatMulRank.Kernsatz.PairedSystem.rkPsi_eq
#print axioms MatMulRank.Kernsatz.famReal_faithful
#print axioms MatMulRank.Kernsatz.exists_realization
#print axioms MatMulRank.Kernsatz.tensorRank_3_2_25_le
#print axioms MatMulRank.Kernsatz.tensorRank_3_2_37_le
#print axioms MatMulRank.Kernsatz.tensorRank_3_2_99_le
