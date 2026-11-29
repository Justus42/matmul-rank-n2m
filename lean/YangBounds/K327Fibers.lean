module

public import YangBounds.K327Defs

@[expose] public section

/-!
# G-15, G-16: interpolation and the fibre decomposition (K-2, K-6)

Task S6-04 (stage 6, round 2): skeleton, statement G-15 and G-16 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-2 and K-6. Task S6-10 (stage 6, round 3): proofs of G-15 and G-16.
G-15 uses Lagrange factors built from a separating coordinate; G-16 uses G-15 for the fibre
indicators and the decomposition `onSet X v = Σ_{ξ} χ_ξ·v` for a union `X` of fibres.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-! ## Helpers for G-15: Lagrange factors on a finite set of points of `K²` -/

open Classical in
/-- A coordinate in which two points of `K²` differ (when they differ). -/
noncomputable def sepCoord (p q : Fin 2 → K) : Fin 2 := if p 0 ≠ q 0 then 0 else 1

theorem sepCoord_ne {p q : Fin 2 → K} (h : p ≠ q) : p (sepCoord p q) ≠ q (sepCoord p q) := by
  unfold sepCoord
  split_ifs with h0
  · exact h0
  · intro h1
    apply h
    funext i
    fin_cases i
    · exact not_not.mp h0
    · exact h1

open Classical in
/-- The Lagrange polynomial of `p` with respect to the finite set `Q` of points: value `1` at `p`,
value `0` at every other point of `Q` (prose K-2, written as a product `∏`). -/
noncomputable def lagr (Q : Finset (Fin 2 → K)) (p : Fin 2 → K) : MvPolynomial (Fin 2) K :=
  ∏ q ∈ Q.erase p,
    (C (p (sepCoord p q) - q (sepCoord p q))⁻¹ * (X (sepCoord p q) - C (q (sepCoord p q))))

theorem eval_lagr_self (Q : Finset (Fin 2 → K)) (p : Fin 2 → K) : eval p (lagr Q p) = 1 := by
  classical
  unfold lagr
  rw [map_prod]
  apply Finset.prod_eq_one
  intro q hq
  have hne : q ≠ p := Finset.ne_of_mem_erase hq
  have hs := sepCoord_ne (Ne.symm hne)
  simp only [eval_mul, eval_C, eval_sub, eval_X]
  exact inv_mul_cancel₀ (sub_ne_zero.mpr hs)

theorem eval_lagr_other (Q : Finset (Fin 2 → K)) {p q : Fin 2 → K} (hq : q ∈ Q) (hne : q ≠ p) :
    eval q (lagr Q p) = 0 := by
  classical
  unfold lagr
  rw [map_prod]
  apply Finset.prod_eq_zero (Finset.mem_erase.mpr ⟨hne, hq⟩)
  simp

/-- **G-15** (K-2, interpolation). Over any field, a function on finitely many points that is
constant on equal points is the evaluation of a polynomial. -/
theorem interpolation {r : ℕ} (ξ : Fin r → Fin 2 → K) (c : Fin r → K)
    (hc : ∀ t t', ξ t = ξ t' → c t = c t') :
    ∃ P : MvPolynomial (Fin 2) K, ∀ t, eval (ξ t) P = c t := by
  classical
  let Q : Finset (Fin 2 → K) := Finset.univ.image ξ
  let g : (Fin 2 → K) → K := fun p => if h : ∃ t, ξ t = p then c h.choose else 0
  refine ⟨∑ p ∈ Q, C (g p) * lagr Q p, fun t => ?_⟩
  rw [map_sum]
  have hmem : ξ t ∈ Q := Finset.mem_image_of_mem ξ (Finset.mem_univ t)
  rw [Finset.sum_eq_single (ξ t)]
  · rw [eval_mul, eval_C, eval_lagr_self, mul_one]
    have h : ∃ t', ξ t' = ξ t := ⟨t, rfl⟩
    simp only [g, dif_pos h]
    exact hc _ _ h.choose_spec
  · intro b _ hb
    rw [eval_mul, eval_lagr_other Q hmem (Ne.symm hb), mul_zero]
  · intro h
    exact absurd hmem h

/-! ## Helpers for G-16 -/

section FiberHelpers

variable {r : ℕ}

theorem ev_apply (a₁ a₂ : Fin r → K) (P : MvPolynomial (Fin 2) K) (t : Fin r) :
    ev a₁ a₂ P t = eval (pointOf a₁ a₂ t) P := by
  induction P using MvPolynomial.induction_on with
  | C a => simp [ev]
  | add p q hp hq => simp only [map_add, Pi.add_apply, hp, hq]
  | mul_X p n hp =>
    simp only [map_mul, Pi.mul_apply, hp, eval_X]
    congr 1
    fin_cases n <;> simp [ev, pointOf]

theorem ev_mul_mem (a₁ a₂ : Fin r → K) (M : Submodule K (Fin r → K))
    (hM : ∀ x ∈ M, a₁ * x ∈ M ∧ a₂ * x ∈ M) (P : MvPolynomial (Fin 2) K) :
    ∀ v ∈ M, ev a₁ a₂ P * v ∈ M := by
  induction P using MvPolynomial.induction_on with
  | C a =>
    intro v hv
    have : ev a₁ a₂ (C a) * v = a • v := by
      funext t
      simp [ev]
    rw [this]
    exact M.smul_mem a hv
  | add p q hp hq =>
    intro v hv
    rw [map_add, add_mul]
    exact M.add_mem (hp v hv) (hq v hv)
  | mul_X p n hp =>
    intro v hv
    rw [map_mul, mul_assoc]
    apply hp
    fin_cases n
    · simpa using (hM v hv).1
    · simpa using (hM v hv).2

theorem fiberInd_eq_ev (a₁ a₂ : Fin r → K) (ξ : Fin 2 → K) :
    ∃ P : MvPolynomial (Fin 2) K, fiberInd a₁ a₂ ξ = ev a₁ a₂ P := by
  classical
  obtain ⟨P, hP⟩ := interpolation (pointOf a₁ a₂) (fun t => if pointOf a₁ a₂ t = ξ then 1 else 0)
    (fun t t' h => by simp only [h])
  refine ⟨P, ?_⟩
  funext t
  rw [ev_apply, hP t]
  simp only [fiberInd]
  congr

theorem fiberInd_mul_mem (a₁ a₂ : Fin r → K) (M : Submodule K (Fin r → K))
    (hM : ∀ x ∈ M, a₁ * x ∈ M ∧ a₂ * x ∈ M) (ξ : Fin 2 → K) {v : Fin r → K} (hv : v ∈ M) :
    fiberInd a₁ a₂ ξ * v ∈ M := by
  obtain ⟨P, hP⟩ := fiberInd_eq_ev a₁ a₂ ξ
  rw [hP]
  exact ev_mul_mem a₁ a₂ M hM P v hv

theorem fiberInd_mul_mem_KOn (a₁ a₂ : Fin r → K) (ξ : Fin 2 → K) (v : Fin r → K) :
    fiberInd a₁ a₂ ξ * v ∈ KOn (fiberSet a₁ a₂ ξ) := by
  classical
  rw [mem_KOn]
  intro t ht
  have : pointOf a₁ a₂ t ≠ ξ := by simpa [fiberSet] using ht
  simp [fiberInd, this]

theorem fiberInd_mul_of_mem_KOn (a₁ a₂ : Fin r → K) (ξ : Fin 2 → K) {v : Fin r → K}
    (hv : v ∈ KOn (fiberSet a₁ a₂ ξ)) : fiberInd a₁ a₂ ξ * v = v := by
  classical
  funext t
  by_cases h : pointOf a₁ a₂ t = ξ
  · simp [fiberInd, h]
  · have ht : t ∉ fiberSet a₁ a₂ ξ := by simpa [fiberSet] using h
    simp [fiberInd, h, (mem_KOn.mp hv) t ht]

theorem KOn_mono {X Y : Finset (Fin r)} (h : X ⊆ Y) : (KOn X : Submodule K (Fin r → K)) ≤ KOn Y :=
  fun _ hv t ht => (mem_KOn.mp hv) t (fun hX => ht (h hX))

open Classical in
/-- For a union `X` of fibres, the restriction to `X` is the sum of the fibre parts. -/
theorem onSet_eq_sum (a₁ a₂ : Fin r → K) (X : Finset (Fin r))
    (hX : ∀ t t', pointOf a₁ a₂ t = pointOf a₁ a₂ t' → (t ∈ X ↔ t' ∈ X)) (v : Fin r → K) :
    onSet X v = ∑ ξ ∈ X.image (pointOf a₁ a₂), fiberInd a₁ a₂ ξ * v := by
  funext t
  rw [onSet_apply, Finset.sum_apply]
  simp only [Pi.mul_apply, fiberInd, ite_mul, one_mul, zero_mul]
  rw [Finset.sum_ite_eq]
  have : pointOf a₁ a₂ t ∈ X.image (pointOf a₁ a₂) ↔ t ∈ X := by
    constructor
    · intro h
      obtain ⟨s, hs, hst⟩ := Finset.mem_image.mp h
      exact (hX s t hst).mp hs
    · intro h
      exact Finset.mem_image_of_mem _ h
  by_cases h : t ∈ X
  · rw [if_pos h, if_pos (this.mpr h)]
  · rw [if_neg h, if_neg (fun h' => h (this.mp h'))]

theorem iSupIndep_KOn_fiberSet (a₁ a₂ : Fin r → K) :
    iSupIndep (fun ξ : Fin 2 → K => (KOn (fiberSet a₁ a₂ ξ) : Submodule K (Fin r → K))) := by
  classical
  rw [iSupIndep_def]
  intro ξ
  have hle : (⨆ (j : Fin 2 → K) (_ : j ≠ ξ), (KOn (fiberSet a₁ a₂ j) : Submodule K (Fin r → K)))
      ≤ KOn (Finset.univ.filter fun t => pointOf a₁ a₂ t ≠ ξ) := by
    refine iSup₂_le fun j hj => KOn_mono ?_
    intro t ht
    have : pointOf a₁ a₂ t = j := by simpa [fiberSet] using ht
    simp [this, hj]
  refine Disjoint.mono_right hle ?_
  rw [Submodule.disjoint_def]
  intro v hv hw
  funext t
  by_cases h : pointOf a₁ a₂ t = ξ
  · exact (mem_KOn.mp hw) t (by simp [h])
  · exact (mem_KOn.mp hv) t (by simpa [fiberSet] using h)

theorem finrank_biSup_eq_sum {ι : Type*} [DecidableEq ι] {W : ι → Submodule K (Fin r → K)}
    (h : iSupIndep W) (s : Finset ι) :
    finrank K ↥(⨆ i ∈ s, W i) = ∑ i ∈ s, finrank K ↥(W i) := by
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih =>
    rw [Finset.iSup_insert, Finset.sum_insert ha, ← ih]
    have hdis : Disjoint (W a) (⨆ i ∈ s, W i) := by
      refine (iSupIndep_def.mp h a).mono_right ?_
      exact iSup₂_le fun i hi => le_iSup₂_of_le (f := fun j (_ : j ≠ a) => W j) i
        (fun hia => ha (hia ▸ hi)) le_rfl
    have := Submodule.finrank_sup_add_finrank_inf_eq (W a) (⨆ i ∈ s, W i)
    rw [disjoint_iff.mp hdis, finrank_bot, add_zero] at this
    exact this

end FiberHelpers

open Classical in
/-- **G-16** (K-6, decomposition of an `𝒜`-module into fibres). Let `M ⊆ K^r` with
`a_1·M ⊆ M` and `a_2·M ⊆ M`; the fibres `T_ξ` and indicators `χ_ξ` are taken for the points
`(a_1(t), a_2(t))`.
(i) `χ_ξ·M ⊆ M`, `f·M ⊆ M` for every polynomial `f`, and `χ_ξ·M = M ∩ K^{T_ξ}`.
(ii) `M` is the direct sum of the `M ∩ K^{T_ξ}`.
(iii) For a union `X` of fibres: `M|_X = M ∩ K^X`, `dim M|_X = Σ_{T_ξ ⊆ X} dim (M ∩ K^{T_ξ})`
and `M ∩ K^X = ⨆_{T_ξ ⊆ X} (M ∩ K^{T_ξ})`.
(iv) `χ_ξ·(𝒜·v) = K·(χ_ξ·v)` for every `v ∈ K^r`. -/
theorem fiber_decomposition {r : ℕ} (a₁ a₂ : Fin r → K) (M : Submodule K (Fin r → K))
    (hM : ∀ x ∈ M, a₁ * x ∈ M ∧ a₂ * x ∈ M) :
    (∀ (ξ : Fin 2 → K), ∀ v ∈ M, fiberInd a₁ a₂ ξ * v ∈ M) ∧
      (∀ P : MvPolynomial (Fin 2) K, ∀ v ∈ M, ev a₁ a₂ P * v ∈ M) ∧
      (∀ ξ : Fin 2 → K,
        M.map (LinearMap.mulLeft K (fiberInd a₁ a₂ ξ)) = M ⊓ KOn (fiberSet a₁ a₂ ξ)) ∧
      M = (⨆ ξ : Fin 2 → K, M ⊓ KOn (fiberSet a₁ a₂ ξ)) ∧
      iSupIndep (fun ξ : Fin 2 → K => M ⊓ KOn (fiberSet a₁ a₂ ξ)) ∧
      (∀ X : Finset (Fin r),
        (∀ t t', pointOf a₁ a₂ t = pointOf a₁ a₂ t' → (t ∈ X ↔ t' ∈ X)) →
          M.map (onSet X) = M ⊓ KOn X ∧
          finrank K (M.map (onSet X)) =
            ∑ ξ ∈ X.image (pointOf a₁ a₂), finrank K ↥(M ⊓ KOn (fiberSet a₁ a₂ ξ)) ∧
          M ⊓ KOn X = ⨆ ξ ∈ X.image (pointOf a₁ a₂), M ⊓ KOn (fiberSet a₁ a₂ ξ)) ∧
      ∀ (ξ : Fin 2 → K) (v : Fin r → K),
        (Submodule.span K (Set.range fun P : MvPolynomial (Fin 2) K => ev a₁ a₂ P * v)).map
            (LinearMap.mulLeft K (fiberInd a₁ a₂ ξ)) =
          K ∙ (fiberInd a₁ a₂ ξ * v) := by
  -- (i)
  have hi1 : ∀ (ξ : Fin 2 → K), ∀ v ∈ M, fiberInd a₁ a₂ ξ * v ∈ M :=
    fun ξ v hv => fiberInd_mul_mem a₁ a₂ M hM ξ hv
  have hi3 : ∀ ξ : Fin 2 → K,
      M.map (LinearMap.mulLeft K (fiberInd a₁ a₂ ξ)) = M ⊓ KOn (fiberSet a₁ a₂ ξ) := by
    intro ξ
    apply le_antisymm
    · rintro _ ⟨v, hv, rfl⟩
      exact ⟨hi1 ξ v hv, fiberInd_mul_mem_KOn a₁ a₂ ξ v⟩
    · intro v hv
      exact ⟨v, hv.1, fiberInd_mul_of_mem_KOn a₁ a₂ ξ hv.2⟩
  -- (iii), first for an arbitrary union of fibres
  have hiii : ∀ X : Finset (Fin r),
      (∀ t t', pointOf a₁ a₂ t = pointOf a₁ a₂ t' → (t ∈ X ↔ t' ∈ X)) →
        M.map (onSet X) = M ⊓ KOn X ∧
        finrank K (M.map (onSet X)) =
          ∑ ξ ∈ X.image (pointOf a₁ a₂), finrank K ↥(M ⊓ KOn (fiberSet a₁ a₂ ξ)) ∧
        M ⊓ KOn X = ⨆ ξ ∈ X.image (pointOf a₁ a₂), M ⊓ KOn (fiberSet a₁ a₂ ξ) := by
    intro X hX
    have hA : M.map (onSet X) = M ⊓ KOn X := by
      apply le_antisymm
      · rintro _ ⟨v, hv, rfl⟩
        refine ⟨?_, ?_⟩
        · rw [onSet_eq_sum a₁ a₂ X hX v]
          exact M.sum_mem fun ξ _ => hi1 ξ v hv
        · rw [mem_KOn]
          intro t ht
          simp [onSet_apply, ht]
      · intro v hv
        refine ⟨v, hv.1, ?_⟩
        funext t
        rw [onSet_apply]
        by_cases ht : t ∈ X
        · rw [if_pos ht]
        · rw [if_neg ht, (mem_KOn.mp hv.2) t ht]
    have hC : M ⊓ KOn X = ⨆ ξ ∈ X.image (pointOf a₁ a₂), M ⊓ KOn (fiberSet a₁ a₂ ξ) := by
      apply le_antisymm
      · intro v hv
        have hv' : v = onSet X v := by
          rw [← hA] at hv
          obtain ⟨w, hw, rfl⟩ := hv
          funext t
          simp only [onSet_apply]
          split_ifs <;> rfl
        rw [hv', onSet_eq_sum a₁ a₂ X hX v]
        refine Submodule.sum_mem _ fun ξ hξ => ?_
        refine (le_biSup (fun ξ => M ⊓ KOn (fiberSet a₁ a₂ ξ)) hξ) ?_
        rw [← hi3 ξ]
        exact ⟨v, hv.1, rfl⟩
      · refine iSup₂_le fun ξ hξ => le_inf inf_le_left (inf_le_right.trans (KOn_mono ?_))
        obtain ⟨s, hs, rfl⟩ := Finset.mem_image.mp hξ
        intro t ht
        have : pointOf a₁ a₂ t = pointOf a₁ a₂ s := by simpa [fiberSet] using ht
        exact (hX t s this).mpr hs
    refine ⟨hA, ?_, hC⟩
    rw [hA, hC]
    exact finrank_biSup_eq_sum
      ((iSupIndep_KOn_fiberSet a₁ a₂).mono fun ξ => inf_le_right) _
  -- (ii)
  have hii : M = ⨆ ξ : Fin 2 → K, M ⊓ KOn (fiberSet a₁ a₂ ξ) := by
    apply le_antisymm
    · intro v hv
      have hU : ∀ t t', pointOf a₁ a₂ t = pointOf a₁ a₂ t' →
          (t ∈ (Finset.univ : Finset (Fin r)) ↔ t' ∈ Finset.univ) := by simp
      have hv' : v ∈ M ⊓ KOn Finset.univ := ⟨hv, fun t ht => absurd (Finset.mem_univ t) ht⟩
      rw [(hiii Finset.univ hU).2.2] at hv'
      exact (iSup₂_le fun ξ _ => le_iSup (fun ξ => M ⊓ KOn (fiberSet a₁ a₂ ξ)) ξ) hv'
    · exact iSup_le fun ξ => inf_le_left
  refine ⟨hi1, fun P v hv => ev_mul_mem a₁ a₂ M hM P v hv, hi3, hii,
    (iSupIndep_KOn_fiberSet a₁ a₂).mono fun ξ => inf_le_right, hiii, ?_⟩
  -- (iv)
  intro ξ v
  apply le_antisymm
  · rw [Submodule.map_le_iff_le_comap, Submodule.span_le]
    rintro _ ⟨P, rfl⟩
    show fiberInd a₁ a₂ ξ * (ev a₁ a₂ P * v) ∈ K ∙ (fiberInd a₁ a₂ ξ * v)
    rw [Submodule.mem_span_singleton]
    refine ⟨eval ξ P, ?_⟩
    funext t
    simp only [Pi.smul_apply, Pi.mul_apply, smul_eq_mul, ev_apply, fiberInd]
    by_cases h : pointOf a₁ a₂ t = ξ
    · rw [if_pos h, h]
      ring
    · rw [if_neg h]
      ring
  · rw [Submodule.span_singleton_le_iff_mem]
    refine ⟨ev a₁ a₂ 1 * v, Submodule.subset_span ⟨1, rfl⟩, ?_⟩
    simp

end K327
end YangBounds
