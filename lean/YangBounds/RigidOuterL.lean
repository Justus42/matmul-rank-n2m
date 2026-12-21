module

public import YangBounds.RigidPlanesL

@[expose] public section

set_option linter.unusedSimpArgs false

/-! # Profile A for ⟨3,2,9⟩: the outer blocks (item 28, §4.1 end)

Notation as in packages A–L. `E₁, E₂` are the two exceptions, `cc = crossCoeff n_{E₁} n_{E₂}`
the mixed coefficient of item 27, `outerPts` the block points off both exceptions, `k₀` a
generator of `D` with the property `G0` (package H).

* `crossCoeff_zRow`: `cc z_L = λ_L n₁(a_L) n₂(a_L) ν_L`.
* `crossCoeff_zRow_mem` (the linear step): for an outer point `Q` and a line `L ∉ excSet` with
  `n_L(Q) ≠ 0`, `cc z_L` lies in `F cc(k₀|_Q) + ∑_{Q' ≠ Q outer} G Q'`; the blocks on the
  exceptions are killed by `cc`, the block at `Q` is a multiple of `k₀|_Q` by `G0`.
* `outer_block` (the cubic step): if `G Q` had dimension `2` or `k₀|_Q = 0`, a nonzero `ℓ`
  would kill that subspace; then `ℓ(ν_L) = 0` for every `L ∉ excSet` with `n_L(Q) ≠ 0`
  (`lead_outside`), and over an algebraic closure with `ℓ₀ᵢ² = ℓᵢ` the cubic
  `n ↦ (n ⬝ (n₁ × n₂)) n(Q) ℓ₀(n)` vanishes at all ten normals, so `ℓ = 0`
  (`cub_unisolvent_map`). The case `n_L(Q) = 0` needs no `G0` and is covered by the factor
  `n(Q)`.
* `outer_blocks` (**item 28**): there are exactly three outer points, each with a block of
  dimension one carrying a nonzero component of `k₀`; every regular line is marked at an outer
  point; at most three lines are regular, at least five are defective. -/

noncomputable section

namespace YangBounds.Rigid

open S4BedingterAusschluss K327 Fam Fam3 Module
open Slope Slope.Brent
open Matrix

universe u

local notation "J" => S4BedingterAusschluss.Jspace
local notation "H" => S8.f0N

/-! ## Generic linear algebra -/

section Generic

variable {K : Type u} [Field K]

/-- A proper subspace of `K³` is killed by a nonzero linear form `x ↦ ℓ ⬝ x`. -/
theorem exists_dot_zero_of_ne_top {W : Submodule K (Fin 3 → K)} (hW : W ≠ ⊤) :
    ∃ ℓ : Fin 3 → K, ℓ ≠ 0 ∧ ∀ w ∈ W, ℓ ⬝ᵥ w = 0 := by
  obtain ⟨φ, hφ, hmap⟩ := Submodule.exists_dual_map_eq_bot_of_lt_top (lt_top_iff_ne_top.mpr hW)
    inferInstance
  have hφx : ∀ x : Fin 3 → K, φ x = (fun i => φ (Pi.single i 1)) ⬝ᵥ x := by
    intro x
    conv_lhs => rw [pi_eq_sum_univ x]
    simp only [map_sum, map_smul, smul_eq_mul, dotProduct]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [mul_comm]
    congr 2
    funext j
    simp [Pi.single_apply, eq_comm]
  refine ⟨fun i => φ (Pi.single i 1), ?_, ?_⟩
  · intro h0
    apply hφ
    refine LinearMap.ext fun x => ?_
    rw [hφx x, h0, zero_dotProduct, LinearMap.zero_apply]
  · intro w hw
    rw [← hφx w]
    have : φ w ∈ W.map φ := Submodule.mem_map_of_mem hw
    rw [hmap] at this
    exact (Submodule.mem_bot K).mp this

/-- In characteristic two, `(ℓ₀ ⬝ x)² = ℓ₀² ⬝ x²`. -/
theorem sq_dotProduct_of_two {E : Type*} [CommRing E] (h2 : (2 : E) = 0) (a x : Fin 3 → E) :
    (a ⬝ᵥ x) * (a ⬝ᵥ x) = (fun i => a i * a i) ⬝ᵥ (fun i => x i * x i) := by
  simp only [dotProduct, Fin.sum_univ_three]
  have e : ∀ p q r : E, (p + q + r) * (p + q + r) =
      p * p + q * q + r * r + 2 * (p * q + p * r + q * r) := fun p q r => by ring
  rw [e, h2, zero_mul, add_zero]
  ring

/-- Dot products commute with ring homomorphisms. -/
theorem map_dotProduct' {A B : Type*} [CommRing A] [CommRing B] (φ : A →+* B) (x y : Fin 3 → A) :
    φ (x ⬝ᵥ y) = (fun i => φ (x i)) ⬝ᵥ (fun i => φ (y i)) := by
  simp [dotProduct, map_sum, map_mul]

end Generic

/-! ## The outer blocks -/

section Nine

variable {k : Type u} [Field k]
variable {alg : BilinearAlgorithm k 3 2 9 44} {M : BilinearAlgorithm (RatFunc k) 3 2 9 44}

local notation "F" => RatFunc k

variable {f : Fin 3 → H M}

/-- `cc z_L = λ_L n₁(a_L) n₂(a_L) ν_L`. -/
theorem crossCoeff_zRow (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M)
    (n₁ n₂ : Fin 3 → F) :
    crossCoeff n₁ n₂ (zRow hf t) =
      (lam hf t * ((n₁ ⬝ᵥ aPt M t) * (n₂ ⬝ᵥ aPt M t))) • sqVec (normal M t) := by
  have h : (zRow hf t : Ten3 F) = pureSq (aPt M t) (lam hf t • sqVec (normal M t)) := by
    rw [zRow, Submodule.coe_mk, rowZ_omega hf ht]
    funext i j l
    simp only [pureSq, tens, tens2, Pi.smul_apply, smul_eq_mul]
    ring
  rw [crossCoeff_of_coe n₁ n₂ h, smul_smul, mul_comm (lam hf t)]

section CharTwo

variable [CharP k 2]

open Classical in
/-- The subspace `F cc(k₀|_Q) + ∑_{Q' ≠ Q outer} G Q'` of `B₀`. -/
def outerRest (hA : CaseA alg M) (hf : DiagWitness M f) (E₁ E₂ : Fin 44) (k₀ : rowSpace F)
    (Q : Fin 3 → F) : Submodule F (Fin 3 → F) :=
  Submodule.span F {crossCoeff (normal M E₁) (normal M E₂) (blkProj hA hf Q k₀)} ⊔
    ⨆ Q' ∈ (outerPts hA hf).erase Q, Gsp M f Q'

/-- **The linear step.** For an outer point `Q` and a line `L ∉ excSet` of `Ω` with
`n_L(Q) ≠ 0`, `cc z_L ∈ F cc(k₀|_Q) + ∑_{Q' ≠ Q} G Q'`. -/
theorem crossCoeff_zRow_mem (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) {k₀ : rowSpace F}
    (hG : G0 hA hf k₀) {Q : Fin 3 → F} {t : Fin 44} (ht : t ∈ Om M)
    (hQt : ¬ OnL M t Q) :
    crossCoeff (normal M E₁) (normal M E₂) (zRow hf t) ∈ outerRest hA hf E₁ E₂ k₀ Q := by
  classical
  obtain ⟨s, hs⟩ := hG t ht
  have hker := (mixed_projection hA hf h₁ h₂ h12).2.1
  rw [← sum_blkProj hA hf (zRow hf t), map_sum]
  refine Submodule.sum_mem _ fun P _ => ?_
  by_cases hP : OnL M E₁ P.1 ∨ OnL M E₂ P.1
  · have hx : blkProj hA hf P.1 (zRow hf t) ∈ XL M f E₁ ⊔ XL M f E₂ := by
      rcases hP with hP | hP
      · exact Submodule.mem_sup_left (Xblk_le_XL (mem_ptsL.mpr ⟨P.2, hP⟩) (blkProj_mem hA hf _ _))
      · exact Submodule.mem_sup_right
          (Xblk_le_XL (mem_ptsL.mpr ⟨P.2, hP⟩) (blkProj_mem hA hf _ _))
    rw [← hker] at hx
    rw [LinearMap.mem_ker.mp hx]
    exact Submodule.zero_mem _
  · push Not at hP
    have hout : P.1 ∈ outerPts hA hf :=
      (mem_outerPts_pair hA hf h₁ h₂ h12).mpr ⟨P.2, hP.1, hP.2⟩
    by_cases hPQ : P.1 = Q
    · rw [hPQ, (G0_block_off hA hf hs hQt).1, map_smul]
      exact Submodule.mem_sup_left (Submodule.smul_mem _ _ (Submodule.mem_span_singleton_self _))
    · refine Submodule.mem_sup_right ?_
      refine Submodule.mem_iSup_of_mem P.1 (Submodule.mem_iSup_of_mem
        (Finset.mem_erase.mpr ⟨hPQ, hout⟩) ?_)
      exact crossCoeff_mem_Gsp _ _ (blkProj_mem hA hf _ _)

/-- If the outer point `Q` has a block of dimension two or `k₀|_Q = 0`, then `outerRest ≠ ⊤`. -/
theorem outerRest_ne_top (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) (k₀ : rowSpace F)
    {Q : Fin 3 → F} (hQ : Q ∈ outerPts hA hf)
    (hbad : ¬ (finrank F (Gsp M f Q) = 1 ∧ blkProj hA hf Q k₀ ≠ 0)) :
    outerRest hA hf E₁ E₂ k₀ Q ≠ ⊤ := by
  classical
  obtain ⟨-, -, -, -, hmap, hind, htop⟩ := mixed_projection hA hf h₁ h₂ h12
  set cc := crossCoeff (normal M E₁) (normal M E₂) with hcc
  set R : Submodule F (Fin 3 → F) := ⨆ Q' ∈ (outerPts hA hf).erase Q, Gsp M f Q' with hR
  -- `G Q ⊓ R = ⊥` and `G Q ⊔ R = ⊤`
  have hdisj : Gsp M f Q ⊓ R = ⊥ := by
    have hd := hind ⟨Q, hQ⟩
    rw [disjoint_iff] at hd
    refine eq_bot_iff.mpr (le_trans (inf_le_inf_left _ ?_) hd.le)
    refine iSup₂_le fun Q' hQ' => ?_
    obtain ⟨hne, hQ'o⟩ := Finset.mem_erase.mp hQ'
    exact le_iSup₂_of_le (f := fun (j : outerPts hA hf) (_ : j ≠ ⟨Q, hQ⟩) => Gsp M f j.1)
      ⟨Q', hQ'o⟩ (fun h => hne (congrArg Subtype.val h)) le_rfl
  have hsup : Gsp M f Q ⊔ R = ⊤ := by
    refine eq_top_iff.mpr (htop ▸ iSup₂_le fun Q' hQ' => ?_)
    by_cases h : Q' = Q
    · exact h ▸ le_sup_left
    · exact le_sup_of_le_right (le_iSup₂_of_le (f := fun Q' (_ : Q' ∈ (outerPts hA hf).erase Q) =>
        Gsp M f Q') Q' (Finset.mem_erase.mpr ⟨h, hQ'⟩) le_rfl)
  have hdim := Submodule.finrank_sup_add_finrank_inf_eq (Gsp M f Q) R
  rw [hsup, hdisj, finrank_top, finrank_bot, Module.finrank_fin_fun] at hdim
  obtain ⟨-, hG1, hG2⟩ := Gsp_props hA hf ((mem_outerPts hA hf).mp hQ).1
  have hspan : finrank F (Submodule.span F {cc (blkProj hA hf Q k₀)}) ≤ 1 :=
    (finrank_span_le_card ({cc (blkProj hA hf Q k₀)} : Set (Fin 3 → F))).trans (by simp)
  intro htop'
  have hle := Submodule.finrank_add_le_finrank_add_finrank
    (Submodule.span F {cc (blkProj hA hf Q k₀)}) R
  rw [show Submodule.span F {cc (blkProj hA hf Q k₀)} ⊔ R = outerRest hA hf E₁ E₂ k₀ Q from rfl,
    htop',
    finrank_top, Module.finrank_fin_fun] at hle
  by_cases h1 : finrank F (Gsp M f Q) = 1
  · have hk : blkProj hA hf Q k₀ = 0 := by
      by_contra hk
      exact hbad ⟨h1, hk⟩
    rw [hk, map_zero, Submodule.span_singleton_eq_bot.mpr rfl, finrank_bot] at hle
    omega
  · omega

/-- **The cubic step.** Every outer point carries a block of dimension one with a nonzero
component of `k₀`. -/
theorem outer_block (hA : CaseA alg M) (hf : DiagWitness M f) {k₀ : rowSpace F}
    (hG : G0 hA hf k₀) {Q : Fin 3 → F} (hQ : Q ∈ outerPts hA hf) :
    finrank F (Gsp M f Q) = 1 ∧ blkProj hA hf Q k₀ ≠ 0 := by
  classical
  obtain ⟨P, hP⟩ := exists_singular hA hf
  obtain ⟨E₁, E₂, h12, hS, -, -, -, -, -⟩ := singular_intersection hA hf hP
  have h₁ : E₁ ∈ excSet hA hf := by rw [hS]; simp
  have h₂ : E₂ ∈ excSet hA hf := by rw [hS]; simp
  by_contra hbad
  obtain ⟨ℓ, hℓ0, hℓ⟩ :=
    exists_dot_zero_of_ne_top (outerRest_ne_top hA hf h₁ h₂ h12 k₀ hQ hbad)
  -- `ℓ(ν_L) = 0` for every line off the exceptions with `n_L(Q) ≠ 0`
  have hν : ∀ t ∈ Om M, t ∉ excSet hA hf → ¬ OnL M t Q → ℓ ⬝ᵥ sqVec (normal M t) = 0 := by
    intro t ht hnot hQt
    have hm := hℓ _ (crossCoeff_zRow_mem hA hf h₁ h₂ h12 hG ht hQt)
    rw [crossCoeff_zRow hf ht, dotProduct_smul, smul_eq_mul] at hm
    have hc : lam hf t * ((normal M E₁ ⬝ᵥ aPt M t) * (normal M E₂ ⬝ᵥ aPt M t)) ≠ 0 :=
      mul_ne_zero (lam_ne_zero hA hf ht)
        (mul_ne_zero (lead_outside hA hf ht hnot h₁) (lead_outside hA hf ht hnot h₂))
    exact (mul_eq_zero.mp hm).resolve_left hc
  -- pass to an algebraic closure and take square roots of the `ℓᵢ`
  set E := AlgebraicClosure F
  set φ := algebraMap F E
  have h2E : (2 : E) = 0 := by
    rw [← map_ofNat φ 2, two_eq_zero_ratFunc, map_zero]
  choose ℓ₀ hℓ₀ using fun i => IsAlgClosed.exists_pow_nat_eq (φ (ℓ i)) (n := 2) two_pos
  set c := crossProduct (normal M E₁) (normal M E₂)
  set cE : Fin 3 → E := fun i => φ (c i)
  set QE : Fin 3 → E := fun i => φ (Q i)
  set κ := mulLin cE (linLin QE ℓ₀)
  have hκ : κ = 0 := by
    refine cub_unisolvent_map hA hf E κ fun t ht => ?_
    set nE : Fin 3 → E := fun i => φ (normal M t i)
    rw [cubMono_mulLin, quadMono_linLin]
    by_cases hexc : t ∈ excSet hA hf
    · have hc0 : cE ⬝ᵥ nE = 0 := by
        rw [dotProduct_comm, show nE ⬝ᵥ cE = φ (normal M t ⬝ᵥ c) from
          (map_dotProduct' φ _ _).symm]
        rw [hS] at hexc
        rcases Finset.mem_insert.mp hexc with rfl | h
        · rw [dot_self_cross, map_zero]
        · rw [Finset.mem_singleton.mp h, dot_cross_self, map_zero]
      rw [hc0, zero_mul]
    · by_cases hQt : OnL M t Q
      · have hq0 : QE ⬝ᵥ nE = 0 := by
          rw [dotProduct_comm, show nE ⬝ᵥ QE = φ (normal M t ⬝ᵥ Q) from
            (map_dotProduct' φ _ _).symm, show normal M t ⬝ᵥ Q = 0 from hQt, map_zero]
        rw [hq0, zero_mul, mul_zero]
      · have hl := hν t ht hexc hQt
        have hsq : (ℓ₀ ⬝ᵥ nE) * (ℓ₀ ⬝ᵥ nE) = 0 := by
          rw [sq_dotProduct_of_two h2E]
          have e : (fun i => ℓ₀ i * ℓ₀ i) = fun i => φ (ℓ i) := by
            funext i
            rw [← hℓ₀ i, pow_two]
          rw [e, show (fun i => nE i * nE i) = fun i => φ (sqVec (normal M t) i) by
            funext i
            simp [nE, sqVec, map_mul], ← map_dotProduct', hl, map_zero]
        rw [mul_self_eq_zero.mp hsq, mul_zero, mul_zero]
  -- the cubic vanishes, so `ℓ₀ = 0` and `ℓ = 0`
  have hcE : cE ≠ 0 := by
    intro h
    apply cross_normal_ne_zero hA hf (excSet_subset hA hf h₁) (excSet_subset hA hf h₂) h12
    funext i
    have := congrFun h i
    simpa [cE] using this
  have hQE : QE ≠ 0 := by
    intro h
    have := congrFun h 0
    simp only [QE, Pi.zero_apply, Ypts_zero hA.scaled ((mem_outerPts hA hf).mp hQ).1, map_one]
      at this
    exact one_ne_zero this
  have hl0 : ℓ₀ = 0 := linLin_eq_zero hQE (mulLin_eq_zero hcE hκ)
  apply hℓ0
  funext i
  have := hℓ₀ i
  rw [hl0, Pi.zero_apply, zero_pow two_ne_zero] at this
  exact (map_eq_zero φ).mp this.symm

/-! ### Item 28 -/

open Classical in
/-- The regular lines. -/
def regSet (hA : CaseA alg M) (hf : DiagWitness M f) : Finset (Fin 44) :=
  (Om M).filter (Regular hA hf)

open Classical in
/-- The defective lines: `U_L ⊄ X_L`. -/
def defSet (hA : CaseA alg M) (hf : DiagWitness M f) : Finset (Fin 44) :=
  (Om M).filter fun t => ¬ UL hA hf t ≤ XL M f t

theorem mem_regSet (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44} :
    t ∈ regSet hA hf ↔ Regular hA hf t := by
  classical
  simp only [regSet, Finset.mem_filter, and_iff_right_iff_imp]
  exact fun h => h.1

theorem mem_defSet (hA : CaseA alg M) (hf : DiagWitness M f) {t : Fin 44} :
    t ∈ defSet hA hf ↔ t ∈ Om M ∧ ¬ UL hA hf t ≤ XL M f t := by
  classical
  simp [defSet]

/-- `Ω` is covered by the exceptions, the regular and the defective lines. -/
theorem Om_subset_union (hA : CaseA alg M) (hf : DiagWitness M f) :
    Om M ⊆ excSet hA hf ∪ regSet hA hf ∪ defSet hA hf := by
  classical
  obtain ⟨-, -, k₀, hk, hD, -⟩ := defect_line_G0 hA hf
  intro t ht
  simp only [Finset.mem_union]
  by_cases hle : UL hA hf t ≤ XL M f t
  · obtain ⟨h0, -⟩ := nondefective_line_of_span hA hf hk hD ht hle
    rcases regular_or_exceptional hA hf ht h0 with hreg | hexc
    · exact Or.inl (Or.inr ((mem_regSet hA hf).mpr hreg))
    · exact Or.inl (Or.inl ((mem_excSet hA hf).mpr ⟨ht, hle, hexc.2⟩))
  · exact Or.inr ((mem_defSet hA hf).mpr ⟨ht, hle⟩)

/-- The outer mark of a regular line determines the line, so at most three lines are regular. -/
theorem card_regSet_le (hA : CaseA alg M) (hf : DiagWitness M f) {k₀ : rowSpace F}
    (hG : G0 hA hf k₀) (hcard : (outerPts hA hf).card = 3) : (regSet hA hf).card ≤ 3 := by
  classical
  have hmark : ∀ t ∈ regSet hA hf, ∃ Q, Q ∈ markPts M f t ∧ Q ∈ outerPts hA hf :=
    fun t ht => by
      obtain ⟨Q, h1, h2⟩ := regular_outer_mark hA hf ((mem_regSet hA hf).mp ht)
      exact ⟨Q, h1, h2⟩
  choose! g hg using hmark
  have hinj : Set.InjOn g (regSet hA hf : Set (Fin 44)) := by
    intro t ht t' ht' he
    have hw := (outer_block hA hf hG (hg t ht).2).1
    exact marked_once hA hf hw ((mem_regSet hA hf).mp ht).1 ((mem_regSet hA hf).mp ht').1
      (hg t ht).1 (he ▸ (hg t' ht').1)
  have := Finset.card_le_card_of_injOn g (fun t ht => (hg t ht).2) hinj
  omega

/-- **Item 28 (`outer_blocks`).** There are exactly three outer points; each carries a block of
dimension one with a nonzero component of `k₀`; every regular line is marked at an outer point;
at most three lines are regular and at least five are defective. -/
theorem outer_blocks (hA : CaseA alg M) (hf : DiagWitness M f) {k₀ : rowSpace F}
    (hG : G0 hA hf k₀) :
    (outerPts hA hf).card = 3 ∧
      (∀ Q ∈ outerPts hA hf, finrank F (Xblk M f Q) = 1 ∧ blkProj hA hf Q k₀ ≠ 0) ∧
      (∀ t, Regular hA hf t → ∃ Q ∈ markPts M f t, Q ∈ outerPts hA hf) ∧
      (regSet hA hf).card ≤ 3 ∧ 5 ≤ (defSet hA hf).card := by
  classical
  obtain ⟨P, hP⟩ := exists_singular hA hf
  obtain ⟨E₁, E₂, h12, hS, -, -, -, -, -⟩ := singular_intersection hA hf hP
  have h₁ : E₁ ∈ excSet hA hf := by rw [hS]; simp
  have h₂ : E₂ ∈ excSet hA hf := by rw [hS]; simp
  have hblk : ∀ Q ∈ outerPts hA hf, finrank F (Xblk M f Q) = 1 ∧ blkProj hA hf Q k₀ ≠ 0 :=
    fun Q hQ => by
      obtain ⟨h1, h2⟩ := outer_block hA hf hG hQ
      exact ⟨(finrank_Xblk hf (Ypts_zero hA.scaled ((mem_outerPts hA hf).mp hQ).1)).trans h1, h2⟩
  -- three outer points
  have hcard : (outerPts hA hf).card = 3 := by
    have h3 := (exception_planes hA hf h₁ h₂ h12 hP).2.2
    rw [outerSp, finrank_biSup_eq_sum (iSupIndep_Xblk' hA hf)] at h3
    rw [Finset.sum_congr rfl fun Q hQ => (hblk Q hQ).1] at h3
    simpa using h3
  refine ⟨hcard, hblk, fun t ht => regular_outer_mark hA hf ht, ?_, ?_⟩
  · exact card_regSet_le hA hf hG hcard
  · have hsub := Finset.card_le_card (Om_subset_union hA hf)
    have hu1 := Finset.card_union_le (excSet hA hf ∪ regSet hA hf) (defSet hA hf)
    have hu2 := Finset.card_union_le (excSet hA hf) (regSet hA hf)
    have hO := (frame_split hA).card_Om
    have he : (excSet hA hf).card = 2 := by rw [hS, Finset.card_pair h12]
    have hr := card_regSet_le hA hf hG hcard
    omega

/-- Item 28 for the generator of package H. -/
theorem outer_blocks_exists (hA : CaseA alg M) (hf : DiagWitness M f) :
    ∃ k₀ : rowSpace F, k₀ ≠ 0 ∧ Dsp (rowT hA hf) (rowN hA hf) = F ∙ k₀ ∧ G0 hA hf k₀ ∧
      (outerPts hA hf).card = 3 ∧
      (∀ Q ∈ outerPts hA hf, finrank F (Xblk M f Q) = 1 ∧ blkProj hA hf Q k₀ ≠ 0) ∧
      (∀ t, Regular hA hf t → ∃ Q ∈ markPts M f t, Q ∈ outerPts hA hf) ∧
      (regSet hA hf).card ≤ 3 ∧ 5 ≤ (defSet hA hf).card := by
  obtain ⟨-, -, k₀, hk, hD, hG⟩ := defect_line_G0 hA hf
  exact ⟨k₀, hk, hD, hG, outer_blocks hA hf hG⟩

end CharTwo

end Nine

end YangBounds.Rigid

#print axioms YangBounds.Rigid.exists_dot_zero_of_ne_top
#print axioms YangBounds.Rigid.sq_dotProduct_of_two
#print axioms YangBounds.Rigid.map_dotProduct'
#print axioms YangBounds.Rigid.crossCoeff_zRow
#print axioms YangBounds.Rigid.crossCoeff_zRow_mem
#print axioms YangBounds.Rigid.outerRest_ne_top
#print axioms YangBounds.Rigid.outer_block
#print axioms YangBounds.Rigid.mem_regSet
#print axioms YangBounds.Rigid.mem_defSet
#print axioms YangBounds.Rigid.Om_subset_union
#print axioms YangBounds.Rigid.card_regSet_le
#print axioms YangBounds.Rigid.outer_blocks
#print axioms YangBounds.Rigid.outer_blocks_exists
