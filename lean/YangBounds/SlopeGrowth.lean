module

public import YangBounds.SlopeBrentMoving
public import YangBounds.SlopeDimensions

@[expose] public section

/-! # Degree-one polynomial growth in the moving frame -/

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Module
open scoped BigOperators

universe u

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "J" => S4BedingterAusschluss.Jspace

private theorem sheared_derivative (D : Derivation k F F) (hz : D (z k) = 1)
    (i : Fin 3) (t : Fin r) : D (shearedA alg i t) = Bcoeff alg i t := by
  simp only [shearedA, Acoeff, Bcoeff, map_add, Derivation.leibniz, D.map_algebraMap, hz,
    smul_eq_mul, mul_zero, mul_one, zero_add]

/-- The derivative of a normalized alpha coordinate is its minor. -/
theorem alpha_derivative (hm : Moves alg M) (D : Derivation k F F) (hz : D (z k) = 1)
    (i : Fin 3) (t : Fin r) : D (aVec M i t) = cVec M i t := by
  have ha : shearedA alg 0 t * aVec M i t = shearedA alg i t := by
    rw [hm.a_eq, mul_comm, div_mul_cancel₀ _ (hm.a0_ne_zero t)]
  have hb (j : Fin 3) : shearedA alg 0 t * bVec M j t = Bcoeff alg j t := by
    rw [hm.b_eq, mul_comm, div_mul_cancel₀ _ (hm.a0_ne_zero t)]
  have hd := congrArg D ha
  simp only [Derivation.leibniz, smul_eq_mul, sheared_derivative D hz] at hd
  have hzero : shearedA alg 0 t * (D (aVec M i t) - cVec M i t) = 0 := by
    simp only [cVec, Pi.sub_apply, Pi.mul_apply]
    linear_combination hd - hb i + aVec M i t * hb 0
  exact sub_eq_zero.mp ((mul_eq_zero.mp hzero).resolve_left (hm.a0_ne_zero t))

private theorem scaled_of_moves (hm : Moves alg M) : Scaled M := by
  intro t
  change aVec M 0 t = 1
  rw [hm.a_eq, div_self (hm.a0_ne_zero t)]

/-- K35a. A nonzero vector in J has three independent degree-one multiples. -/
theorem degree_one_independent (hm : Moves alg M) {h : V}
    (hJ : h ∈ J M) (h0 : h ≠ 0) :
    LinearIndependent F ![h, aVec M 1 * h, aVec M 2 * h] := by
  have hs := scaled_of_moves hm
  have hf : ![h, aVec M 1 * h, aVec M 2 * h] = (fun i : Fin 3 => aVec M i * h) := by
    funext i
    fin_cases i
    · change h = aVec M 0 * h
      rw [decomp_aVec_zero M hs, one_mul]
    · rfl
    · rfl
  rw [hf, Fintype.linearIndependent_iff]
  intro coeff hcoeff i
  obtain ⟨D, hz⟩ := exists_parameter_derivation k
  let j : Fin 3 → V := fun a => coeff a • h
  have hsum : ∑ a, aVec M a * j a = 0 := by
    rw [← hcoeff]
    apply Finset.sum_congr rfl
    intro a _
    exact mul_smul_comm _ _ _
  have hj : j ∈ J30 M := by
    rw [Fin.sum_univ_three, decomp_aVec_zero M hs, one_mul] at hsum
    exact (mem_J30 M).2 ⟨fun a => (J M).smul_mem (coeff a) hJ, hsum⟩
  have htheta : Theta M j = -(∑ a, D (coeff a) • (aVec M a * h)) := by
    rw [Theta_apply]
    funext t
    simp only [j, Finset.sum_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul, Pi.neg_apply]
    by_cases ht : h t = 0
    · simp [ht]
    · -- Cancel the nonzero coordinate before differentiating the scalar relation.
      have hRel : (∑ a, coeff a * aVec M a t) = 0 := by
        have hAt := congrFun hcoeff t
        simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Pi.mul_apply,
          ← mul_assoc, ← Finset.sum_mul, Pi.zero_apply] at hAt
        exact (mul_eq_zero.mp hAt).resolve_right ht
      have hd := congrArg D hRel
      change D (∑ a, coeff a * aVec M a t) = D 0 at hd
      simp only [Fin.sum_univ_three, map_add, Derivation.leibniz, smul_eq_mul, alpha_derivative hm D hz,
        map_zero, cVec, Pi.sub_apply, Pi.mul_apply] at hd
      simp only [Fin.sum_univ_three] at hRel ⊢
      linear_combination h t * hd + bVec M 0 t * h t * hRel
  have hK : Theta M j ∈ Kprime M := by
    rw [htheta]
    apply (Kprime M).neg_mem
    exact (Kprime M).sum_mem fun a _ =>
      (Kprime M).smul_mem (D (coeff a)) (aVec_mul_mem_Kprime M a hJ)
  have hZ : Theta M j ∈ Z M := ⟨j, hj, rfl⟩
  have hzero := Submodule.disjoint_def.mp (decomp_gen M hs).2.2.2.2.1 (Theta M j) hZ hK
  have hj0 : j = 0 :=
    (decomp_gen M hs).2.2.2.1 hj ((J30 M).zero_mem) (by rwa [map_zero])
  have hi : coeff i • h = 0 := congrFun hj0 i
  exact (smul_eq_zero.mp hi).resolve_right h0

private theorem exists_first_nonzero {h : V} (h0 : h ≠ 0) :
    ∃ p : Fin r, h p ≠ 0 ∧ ∀ t < p, h t = 0 := by
  classical
  let I := Finset.univ.filter fun t => h t ≠ 0
  have hI : I.Nonempty := by
    by_contra he
    apply h0
    funext t
    by_contra ht
    exact he ⟨t, Finset.mem_filter.mpr ⟨Finset.mem_univ _, ht⟩⟩
  let p := I.min' hI
  refine ⟨p, (Finset.mem_filter.mp (I.min'_mem hI)).2, ?_⟩
  intro t ht
  by_contra ht0
  exact (not_le_of_gt ht) (I.min'_le t (Finset.mem_filter.mpr ⟨Finset.mem_univ _, ht0⟩))

private def prefixSpace (p : Fin r) : Submodule F V where
  carrier := {h | ∀ t < p, h t = 0}
  zero_mem' := fun _ _ => rfl
  add_mem' := fun hx hy t ht => by simp only [Pi.add_apply, hx t ht, hy t ht, add_zero]
  smul_mem' := fun c h hx t ht => by simp only [Pi.smul_apply, hx t ht, smul_zero]

private theorem maximal_prefix_line (W : Submodule F V) (hW : W ≠ ⊥) :
    ∃ (p : Fin r) (h : V), h ∈ W ∧ h p ≠ 0 ∧ h ∈ prefixSpace p ∧
      W ⊓ prefixSpace p = Submodule.span F {h} := by
  classical
  let I := Finset.univ.filter fun p => ∃ h ∈ W, h p ≠ 0 ∧ h ∈ prefixSpace p
  obtain ⟨w, hw, hw0⟩ := (W.ne_bot_iff).mp hW
  obtain ⟨q, hq0, hq⟩ := exists_first_nonzero hw0
  have hI : I.Nonempty :=
    ⟨q, Finset.mem_filter.mpr ⟨Finset.mem_univ _, w, hw, hq0, hq⟩⟩
  let p := I.max' hI
  obtain ⟨h, hh, hp, hprefix⟩ := (Finset.mem_filter.mp (I.max'_mem hI)).2
  refine ⟨p, h, hh, hp, hprefix, le_antisymm ?_ ?_⟩
  · intro y hy
    -- Eliminate the coordinate at p. A nonzero remainder would start after p.
    let c := y p / h p
    have hzW : y - c • h ∈ W := W.sub_mem hy.1 (W.smul_mem c hh)
    have hyPrefix : y ∈ prefixSpace (k := k) p := hy.2
    have hzPrefix : y - c • h ∈ prefixSpace (k := k) p :=
      (prefixSpace (k := k) p).sub_mem hyPrefix
        ((prefixSpace (k := k) p).smul_mem c hprefix)
    have hzp : (y - c • h) p = 0 := by
      change y p - (y p / h p) * h p = 0
      rw [div_mul_cancel₀ _ hp, sub_self]
    have hz : y - c • h = 0 := by
      by_contra hz
      obtain ⟨t, ht0, ht⟩ := exists_first_nonzero hz
      have htMem : t ∈ I := Finset.mem_filter.mpr ⟨Finset.mem_univ _, _, hzW, ht0, ht⟩
      rcases lt_or_eq_of_le (I.le_max' t htMem) with hlt | heq
      · exact ht0 (hzPrefix t hlt)
      · exact ht0 (heq.symm ▸ hzp)
    exact Submodule.mem_span_singleton.mpr ⟨c, (sub_eq_zero.mp hz).symm⟩
  · exact Submodule.span_singleton_le_iff_mem _ _ |>.mpr ⟨hh, hprefix⟩

/-- Wachstumslemma I. The degree-one multiples add at least two dimensions. -/
theorem degree_one_growth (hm : Moves alg M) (W : Submodule F V)
    (hW : W ≤ J M) (hW0 : W ≠ ⊥) :
    finrank F W + 2 ≤ finrank F (subP1 M W) := by
  obtain ⟨p, h, hh, hp, hprefix, hline⟩ := maximal_prefix_line W hW0
  have hh0 : h ≠ 0 := fun hzero => hp (congrFun hzero p)
  let family : Fin 3 → V := ![h, aVec M 1 * h, aVec M 2 * h]
  let T := Submodule.span F (Set.range family)
  have hTdim : finrank F T = 3 := by
    simpa only [Fintype.card_fin] using finrank_span_eq_card
      (degree_one_independent hm (hW hh) hh0)
  have hTprefix : T ≤ prefixSpace p := by
    apply Submodule.span_le.mpr
    rintro _ ⟨i, rfl⟩
    change ∀ t < p, family i t = 0
    intro t ht
    fin_cases i
    · exact hprefix t ht
    · change aVec M 1 t * h t = 0
      rw [hprefix t ht, mul_zero]
    · change aVec M 2 t * h t = 0
      rw [hprefix t ht, mul_zero]
  have hInf := Submodule.finrank_mono (inf_le_inf_left W hTprefix)
  rw [hline, finrank_span_singleton hh0] at hInf
  have hWle : W ≤ subP1 M W := le_trans le_sup_left le_sup_left
  have hTle : T ≤ subP1 M W := by
    apply Submodule.span_le.mpr
    rintro _ ⟨i, rfl⟩
    fin_cases i
    · exact hWle hh
    · exact (le_sup_right.trans le_sup_left : W.map (LinearMap.mulLeft F (aVec M 1)) ≤
          subP1 M W) ⟨h, hh, rfl⟩
    · exact (le_sup_right : W.map (LinearMap.mulLeft F (aVec M 2)) ≤ subP1 M W) ⟨h, hh, rfl⟩
  have hSup := Submodule.finrank_mono (sup_le hWle hTle)
  have hDim := Submodule.finrank_sup_add_finrank_inf_eq W T
  omega

/-- K39a. A positive s-defect forces at least two dimensions of growth. -/
theorem positive_s_defect (hm : Moves alg M) (hpos : 0 < s M) : 2 ≤ v M := by
  have hV0 : V0 M ≠ ⊥ := by
    intro hbot
    rw [s, hbot, finrank_bot] at hpos
    omega
  have hJ : V0 M ≤ J M := (famV0_V0_le_f0N M).trans (famV0_f0N_le_J M)
  have hgrowth := degree_one_growth hm (V0 M) hJ hV0
  have hH := Submodule.finrank_mono (famV0_subP1_le M)
  unfold v n s
  omega

#print axioms sheared_derivative
#print axioms alpha_derivative
#print axioms scaled_of_moves
#print axioms degree_one_independent
#print axioms exists_first_nonzero
#print axioms maximal_prefix_line
#print axioms degree_one_growth
#print axioms positive_s_defect

end YangBounds.Slope.Brent
