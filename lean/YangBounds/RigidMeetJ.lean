module

public import YangBounds.RigidCountJ

@[expose] public section

/-! # Profile A for ⟨3,2,9⟩: exactly two exceptions and one singular block (item 22, G6)

Let `P` be singular (`Singular`, package I). By G3 and G4 (package I) and `G0` (package H),
every line of `Ω` through `P` is a nondefective exception (`exceptional_of_on_singular`):
a defective line avoids the support of `k₀`, which contains `P`, and a regular line does not
pass through `P`.

Choose a functional `φ` on the block `X P` with `φ(k_P) = 0` and `φ ≠ 0` (`dim X P = 2`), and
extend it by zero: `d = φ ∘ pr_P`. Its row evaluation `(d z_s)_s` lies in `S`. It vanishes
at `Y`-sites off `P`, and at lines of `Ω` off `P`, because there `pr_P z_L` is a multiple of
`k_P` (`G0_block_off`). If at most one exception `E` passes through `P`, all remaining sites
have their `a`-point on one projective line (through `P` and `a_E`), so the evaluation is zero
by G5 (item 21, `eq_zero_of_line_support`), and `d = 0`, a contradiction
(`two_exceptional_through`).

With `e_N ≤ 2` (`eN_le_two`) and `ker T ≠ ⊥` (item 18):

* `two_exceptions`: `e_N = 2` and there is exactly one singular point;
* `singular_intersection`: the singular point is the meet of the two exceptions,
  `ker T ≤ X P` and `dim ker T = 1`. -/

noncomputable section

namespace YangBounds.Rigid

open S4BedingterAusschluss K327 Fam Fam3 Module
open Slope Slope.Brent
open Matrix

universe u

local notation "J" => S4BedingterAusschluss.Jspace
local notation "H" => S8.f0N

/-! ## A common orthogonal vector -/

section Generic

variable {K : Type u} [Field K]

/-- Two vectors of `K³` have a common nonzero orthogonal vector. -/
theorem exists_ne_zero_orth (P Q : Fin 3 → K) :
    ∃ ℓ : Fin 3 → K, ℓ ≠ 0 ∧ ℓ ⬝ᵥ P = 0 ∧ ℓ ⬝ᵥ Q = 0 := by
  let A : Matrix (Fin 2) (Fin 3) K := Matrix.of ![P, Q]
  have hk : LinearMap.ker A.mulVecLin ≠ ⊥ :=
    LinearMap.ker_ne_bot_of_finrank_lt (by simp)
  obtain ⟨ℓ, hℓ, hℓ0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hk
  have e := LinearMap.mem_ker.mp hℓ
  rw [Matrix.mulVecLin_apply] at e
  refine ⟨ℓ, hℓ0, ?_, ?_⟩
  · have h := congrFun e 0
    rw [dotProduct_comm]
    simpa [A, Matrix.mulVec] using h
  · have h := congrFun e 1
    rw [dotProduct_comm]
    simpa [A, Matrix.mulVec] using h

end Generic

/-! ## Item 22 -/

section Nine

variable {k : Type u} [Field k]
variable {alg : BilinearAlgorithm k 3 2 9 44} {M : BilinearAlgorithm (RatFunc k) 3 2 9 44}

local notation "F" => RatFunc k
local notation "V" => (Fin 44 → RatFunc k)

variable {f : Fin 3 → H M}

variable [CharP k 2]

/-- **The local functional.** At a singular point there is `φ` with `φ (pr_P y₀) = 0` and
`φ ∘ pr_P ≠ 0`, since `dim X P = 2`. -/
theorem exists_local_functional (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F}
    (hP : Singular hA hf P) (y₀ : rowSpace F) :
    ∃ φ : Module.Dual F (rowSpace F), φ (blkProj hA hf P y₀) = 0 ∧
      φ ∘ₗ blkProj hA hf P ≠ 0 := by
  have hY := mem_Ypts_of_singular hA hf hP
  have h2 := (singular_dims hA hf hP).1
  have hnle : ¬ Xblk M f P ≤ F ∙ blkProj hA hf P y₀ := by
    intro hle
    have h1 := Submodule.finrank_mono hle
    have h1' : finrank F (F ∙ blkProj hA hf P y₀) ≤ 1 := by
      by_cases h0 : blkProj hA hf P y₀ = 0
      · rw [h0, Submodule.span_singleton_eq_bot.mpr rfl, finrank_bot]
        omega
      · rw [finrank_span_singleton h0]
    omega
  obtain ⟨y, hyX, hy⟩ := IsConcreteLE.not_le_iff_exists.mp hnle
  obtain ⟨φ, hφy, hφ⟩ := Submodule.exists_dual_map_eq_bot_of_notMem hy inferInstance
  refine ⟨φ, ?_, ?_⟩
  · have h := Submodule.mem_map_of_mem (f := φ)
      (Submodule.mem_span_singleton_self (R := F) (blkProj hA hf P y₀))
    rw [hφ] at h
    exact (Submodule.mem_bot F).mp h
  · intro h0
    apply hφy
    have e := LinearMap.congr_fun h0 y
    rwa [LinearMap.comp_apply, blkProj_self hA hf hY hyX, LinearMap.zero_apply] at e

/-- **Lines through a singular point** are nondefective exceptions: a defective line avoids
`supp k₀ ∋ P` (G4), a regular line avoids `P` (G3). -/
theorem exceptional_of_on_singular (hA : CaseA alg M) (hf : DiagWitness M f)
    {k₀ : rowSpace F} (hG : G0 hA hf k₀) {P : Fin 3 → F} (hP : Singular hA hf P) {t : Fin 44}
    (ht : t ∈ Om M) (hon : OnL M t P) : Exceptional hA hf t := by
  obtain ⟨σ, hσ⟩ := hG t ht
  by_cases hσ0 : σ = 0
  · subst hσ0
    exact exceptional_of_G0At hA hf ht hσ fun hreg => singular_not_on_regular hA hf hP hreg hon
  · exact absurd hon (defective_disjoint_supp hA hf hσ hσ0 (singular_mem_support' hA hf hG hP))

/-- **G6, first part.** A singular point lies on two distinct nondefective exceptions. -/
theorem two_exceptional_through (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F}
    (hP : Singular hA hf P) :
    ∃ E₁ E₂ : Fin 44, E₁ ≠ E₂ ∧ Exceptional hA hf E₁ ∧ Exceptional hA hf E₂ ∧
      OnL M E₁ P ∧ OnL M E₂ P := by
  obtain ⟨-, -, k₀, -, -, hG⟩ := defect_line_G0 hA hf
  by_contra hno
  have hone : ∀ E E', Exceptional hA hf E → Exceptional hA hf E' → OnL M E P → OnL M E' P →
      E = E' := by
    intro E E' hE hE' hEP hE'P
    by_contra hne
    exact hno ⟨E, E', hne, hE, hE', hEP, hE'P⟩
  -- all exceptions through `P` have the same `a`-point `Q₀`
  obtain ⟨Q₀, hQ₀⟩ : ∃ Q₀ : Fin 3 → F, ∀ t, Exceptional hA hf t → OnL M t P → aPt M t = Q₀ := by
    by_cases hex : ∃ E, Exceptional hA hf E ∧ OnL M E P
    · obtain ⟨E, hE, hEP⟩ := hex
      exact ⟨aPt M E, fun t ht htP => by rw [hone t E ht hE htP hEP]⟩
    · exact ⟨P, fun t ht htP => absurd ⟨t, ht, htP⟩ hex⟩
  -- the line through `P` and `Q₀`
  obtain ⟨ℓ, hℓ0, hℓP, hℓQ⟩ := exists_ne_zero_orth P Q₀
  obtain ⟨φ, hφk, hφ0⟩ := exists_local_functional hA hf hP k₀
  have hv := rowEval_mem hA hf (φ ∘ₗ blkProj hA hf P)
  have hzero : (rowEval hA hf (φ ∘ₗ blkProj hA hf P) : V) = 0 := by
    refine eq_zero_of_line_support hA hf hℓ0 hv fun t ht => ?_
    rw [rowEval_apply]
    change φ (blkProj hA hf P (zRow hf t)) = 0
    rcases R328.fas_mem_Y_or_Om M hA.scaled t with htY | htO
    · have hne : aPt M t ≠ P := fun h => ht (h ▸ hℓP)
      have hmem : zRow hf t ∈ Xblk M f (aPt M t) :=
        rowZ_mem_Xblk hf ((mem_fiberY M).mpr ⟨htY, rfl⟩)
      rw [blkProj_other hA hf ((mem_Ypts M).mpr ⟨t, htY, rfl⟩) hne hmem, map_zero]
    · by_cases hon : OnL M t P
      · refine absurd ?_ ht
        rw [hQ₀ t (exceptional_of_on_singular hA hf hG hP htO hon) hon]
        exact hℓQ
      · obtain ⟨σ, hσ⟩ := hG t htO
        rw [(G0_block_off hA hf hσ hon).1, map_smul, hφk, smul_zero]
  apply hφ0
  have h0 : rowEval hA hf (φ ∘ₗ blkProj hA hf P) = 0 := Subtype.ext hzero
  exact (LinearEquiv.map_eq_zero_iff (rowEval hA hf)).mp h0

/-- Some block is singular (`ker T ≠ ⊥`, item 18; `T` preserves the blocks). -/
theorem exists_singular (hA : CaseA alg M) (hf : DiagWitness M f) :
    ∃ P : Fin 3 → F, Singular hA hf P := by
  obtain ⟨x, hx, hx0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot (ker_rowT_ne_bot hA hf)
  by_contra hno
  apply hx0
  rw [← sum_blkProj hA hf x]
  refine Finset.sum_eq_zero fun Q _ => ?_
  by_contra hQ
  refine hno ⟨Q.1, (singular_iff_exists hA hf Q.1).mpr ⟨_, blkProj_mem hA hf Q.1 x, hQ, ?_⟩⟩
  rw [← blkProj_rowT, LinearMap.mem_ker.mp hx, map_zero]

/-- With two distinct exceptions, these are all of them (`e_N ≤ 2`). -/
theorem excSet_eq_pair (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h12 : E₁ ≠ E₂) (h₁ : Exceptional hA hf E₁) (h₂ : Exceptional hA hf E₂) :
    excSet hA hf = {E₁, E₂} := by
  classical
  symm
  refine Finset.eq_of_subset_of_card_le ?_ ?_
  · intro t ht
    rw [Finset.mem_insert, Finset.mem_singleton] at ht
    rcases ht with rfl | rfl
    · exact (mem_excSet hA hf).mpr h₁
    · exact (mem_excSet hA hf).mpr h₂
  · rw [Finset.card_pair h12]
    exact eN_le_two hA hf

/-- **Uniqueness of the singular point.** -/
theorem singular_unique (hA : CaseA alg M) (hf : DiagWitness M f) {P P' : Fin 3 → F}
    (hP : Singular hA hf P) (hP' : Singular hA hf P') : P = P' := by
  classical
  obtain ⟨E₁, E₂, h12, h₁, h₂, o₁, o₂⟩ := two_exceptional_through hA hf hP
  obtain ⟨E₁', E₂', h12', h₁', h₂', o₁', o₂'⟩ := two_exceptional_through hA hf hP'
  have hS := excSet_eq_pair hA hf h12 h₁ h₂
  have m₁ : E₁' ∈ ({E₁, E₂} : Finset (Fin 44)) := hS ▸ (mem_excSet hA hf).mpr h₁'
  have m₂ : E₂' ∈ ({E₁, E₂} : Finset (Fin 44)) := hS ▸ (mem_excSet hA hf).mpr h₂'
  have on' : OnL M E₁ P' ∧ OnL M E₂ P' := by
    rw [Finset.mem_insert, Finset.mem_singleton] at m₁ m₂
    rcases m₁ with e₁ | e₁ <;> rcases m₂ with e₂ | e₂
    · exact absurd (e₁.trans e₂.symm) h12'
    · exact ⟨e₁ ▸ o₁', e₂ ▸ o₂'⟩
    · exact ⟨e₂ ▸ o₂', e₁ ▸ o₁'⟩
    · exact absurd (e₁.trans e₂.symm) h12'
  by_contra hne
  exact two_lines_two_points hA hf h₁.1 h₂.1 h12 (mem_Ypts_of_singular hA hf hP)
    (mem_Ypts_of_singular hA hf hP') hne o₁ on'.1 o₂ on'.2

/-- Every block other than the singular one has `T` injective. -/
theorem Xblk_inf_ker_eq_bot (hA : CaseA alg M) (hf : DiagWitness M f) {P Q : Fin 3 → F}
    (hP : Singular hA hf P) (hQ : Q ≠ P) :
    Xblk M f Q ⊓ LinearMap.ker (rowT hA hf) = ⊥ := by
  by_contra h
  exact hQ (singular_unique hA hf h hP)

/-- `ker T ≤ X P` for the singular point `P`. -/
theorem ker_rowT_le_Xblk (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F}
    (hP : Singular hA hf P) : LinearMap.ker (rowT hA hf) ≤ Xblk M f P := by
  classical
  intro x hx
  have hY := mem_Ypts_of_singular hA hf hP
  have hoff : ∀ Q : Ypts M, Q.1 ≠ P → blkProj hA hf Q.1 x = 0 := by
    intro Q hQ
    by_contra h
    refine hQ (singular_unique hA hf
      ((singular_iff_exists hA hf Q.1).mpr ⟨_, blkProj_mem hA hf Q.1 x, h, ?_⟩) hP)
    rw [← blkProj_rowT, LinearMap.mem_ker.mp hx, map_zero]
  have e : x = blkProj hA hf P x := by
    conv_lhs => rw [← sum_blkProj hA hf x]
    rw [Finset.sum_eq_single (⟨P, hY⟩ : Ypts M)]
    · intro Q _ hQ
      exact hoff Q fun h => hQ (Subtype.ext h)
    · intro h
      exact absurd (Finset.mem_univ _) h
  rw [e]
  exact blkProj_mem hA hf P x

/-- `dim ker T = 1`. -/
theorem finrank_ker_rowT (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F}
    (hP : Singular hA hf P) : finrank F (LinearMap.ker (rowT hA hf)) = 1 := by
  have h := finrank_inf_ker_add_map (Xblk M f P) (rowT hA hf)
  rw [inf_eq_right.mpr (ker_rowT_le_Xblk hA hf hP), (singular_dims hA hf hP).1,
    (singular_dims hA hf hP).2] at h
  omega

/-- A line of `Ω` passes through the singular point iff it is a nondefective exception. -/
theorem onL_singular_iff (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F}
    (hP : Singular hA hf P) {t : Fin 44} (ht : t ∈ Om M) :
    OnL M t P ↔ t ∈ excSet hA hf := by
  constructor
  · intro hon
    obtain ⟨-, -, k₀, -, -, hG⟩ := defect_line_G0 hA hf
    exact (mem_excSet hA hf).mpr (exceptional_of_on_singular hA hf hG hP ht hon)
  · intro hmem
    obtain ⟨E₁, E₂, h12, h₁, h₂, o₁, o₂⟩ := two_exceptional_through hA hf hP
    rw [excSet_eq_pair hA hf h12 h₁ h₂, Finset.mem_insert, Finset.mem_singleton] at hmem
    rcases hmem with rfl | rfl
    · exact o₁
    · exact o₂

/-- **Item 22 (`two_exceptions`), G6.** There are exactly two nondefective exceptions, and
exactly one singular point. -/
theorem two_exceptions (hA : CaseA alg M) (hf : DiagWitness M f) :
    eN hA hf = 2 ∧ ∃! P : Fin 3 → F, Singular hA hf P := by
  classical
  obtain ⟨P, hP⟩ := exists_singular hA hf
  obtain ⟨E₁, E₂, h12, h₁, h₂, -, -⟩ := two_exceptional_through hA hf hP
  refine ⟨?_, ⟨P, hP, fun P' hP' => singular_unique hA hf hP' hP⟩⟩
  rw [eN, excSet_eq_pair hA hf h12 h₁ h₂, Finset.card_pair h12]

/-- **Item 22 (`singular_intersection`), G6.** The singular point `P` is the meet of the two
exceptions `E₁`, `E₂`, `ker T ≤ X P` and `dim ker T = 1`. -/
theorem singular_intersection (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F}
    (hP : Singular hA hf P) :
    ∃ E₁ E₂ : Fin 44, E₁ ≠ E₂ ∧ excSet hA hf = {E₁, E₂} ∧ OnL M E₁ P ∧ OnL M E₂ P ∧
      (∀ Q ∈ Ypts M, OnL M E₁ Q → OnL M E₂ Q → Q = P) ∧
      LinearMap.ker (rowT hA hf) ≤ Xblk M f P ∧
      finrank F (LinearMap.ker (rowT hA hf)) = 1 := by
  obtain ⟨E₁, E₂, h12, h₁, h₂, o₁, o₂⟩ := two_exceptional_through hA hf hP
  refine ⟨E₁, E₂, h12, excSet_eq_pair hA hf h12 h₁ h₂, o₁, o₂, ?_,
    ker_rowT_le_Xblk hA hf hP, finrank_ker_rowT hA hf hP⟩
  intro Q hQ q₁ q₂
  by_contra hne
  exact two_lines_two_points hA hf h₁.1 h₂.1 h12 hQ (mem_Ypts_of_singular hA hf hP) hne
    q₁ o₁ q₂ o₂

end Nine

#print axioms exists_ne_zero_orth
#print axioms exists_local_functional
#print axioms exceptional_of_on_singular
#print axioms two_exceptional_through
#print axioms exists_singular
#print axioms excSet_eq_pair
#print axioms singular_unique
#print axioms Xblk_inf_ker_eq_bot
#print axioms ker_rowT_le_Xblk
#print axioms finrank_ker_rowT
#print axioms onL_singular_iff
#print axioms two_exceptions
#print axioms singular_intersection

end YangBounds.Rigid
