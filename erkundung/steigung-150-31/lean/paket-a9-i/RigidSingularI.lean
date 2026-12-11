module

public import YangBounds.RigidRanksI

@[expose] public section

set_option linter.unusedSimpArgs false

/-! # Profile A for ⟨3,2,9⟩: singular blocks (G3, item 19)

Notation as in packages A–H. `TP P`, `NP P` are the restrictions of `T`, `N` to the block
`X P` (`Xblk M f P`). A block is singular if `ker (TP P) ≠ ⊥`.

The proofs use only the companion eigenbasis of `V × V` (package D): the vectors
`ε_s = (z_s, β_s z_s)`, `s ∈ Y`, form a basis with `C ε_s = β_s ε_s` for the companion
`C (u, v) = (v, N u + T v)`, and `β T z_s − N z_s = β_s² z_s`. In characteristic two,
`β² = γ²` forces `β = γ`.

* `line_lemma`: no `x ≠ 0` has `T x = 0` and `N x = μ x`. Expand `(0, x)` in the eigenbasis;
  `C² (0, x) = μ (0, x)` puts all coefficients on the single eigenvalue `γ` with `γ² = μ`,
  and then `(x, 0) = C (0, x) = γ (0, x)` gives `x = 0`.
* `coline_lemma`: no functional `d ≠ 0` has `d ∘ T = 0` and `d ∘ N = ν d`. Then `d z_s = 0`
  unless `β_s² = ν`, so `(u, v) ↦ d v + γ d u` kills the eigenbasis.
* These are the line and the quotient case of the restriction argument of the prose: a common
  invariant line `F w` of `T_P`, `N_P` in a singular two-block has `T w = τ w` with `τ ≠ 0` by
  the line lemma; the functional on `X P` with kernel `F w`, extended by zero through the
  block projection, then contradicts the coline lemma.
* `singular_block` (G3): a singular block has `dim X P = 2`, `rk T_P = 1`, no common invariant
  line of `T_P`, `N_P`, and lies on no nondefective regular line: there the block projection of
  `U_L = markSpan` is the line through the marked vector `P² ⊗ ν_L`, and it is invariant. -/

noncomputable section

namespace YangBounds.Rigid

open S4BedingterAusschluss K327 Fam Fam3 Module
open Slope Slope.Brent
open Matrix

universe u

local notation "J" => S4BedingterAusschluss.Jspace
local notation "H" => S8.f0N

/-- Two endomorphisms without a common invariant line. -/
def NoCommonLine {K : Type u} [Field K] {W : Type*} [AddCommMonoid W] [Module K W]
    (T N : Module.End K W) : Prop :=
  ∀ w : W, w ≠ 0 → T w ∈ K ∙ w → N w ∈ K ∙ w → False

section Nine

variable {k : Type u} [Field k]
variable {alg : BilinearAlgorithm k 3 2 9 44} {M : BilinearAlgorithm (RatFunc k) 3 2 9 44}

local notation "F" => RatFunc k

variable {f : Fin 3 → H M}

section CharTwo

variable [CharP k 2]

/-- In characteristic two, equal squares have equal roots. -/
theorem eq_of_sq_eq_sq_two {a b : F} (h : a ^ 2 = b ^ 2) : a = b := by
  have e : (a - b) ^ 2 = 0 := by
    linear_combination h + (b ^ 2 - a * b) * two_eq_zero_ratFunc (k := k)
  exact sub_eq_zero.mp ((pow_eq_zero_iff two_ne_zero).mp e)

/-- `N z_s = −β_s² z_s + β_s T z_s` for `s ∈ Y`, applied to a functional. -/
theorem dual_rowN_zY (hA : CaseA alg M) (hf : DiagWitness M f) (d : Module.Dual F (rowSpace F))
    {s : Fin 44} (hs : s ∈ Yset M) :
    bVec M 0 s * d (rowT hA hf (zRow hf s)) - d (rowN hA hf (zRow hf s)) =
      bVec M 0 s ^ 2 * d (zRow hf s) := by
  have := congrArg d (rowY_identity_V hA hf hs)
  simp only [map_sub, map_smul, smul_eq_mul] at this
  exact this

/-- **Line lemma.** No nonzero `x` has `T x = 0` and `N x = μ x`. -/
theorem line_lemma (hA : CaseA alg M) (hf : DiagWitness M f) {x : rowSpace F} {μ : F}
    (hT : rowT hA hf x = 0) (hN : rowN hA hf x = μ • x) : x = 0 := by
  classical
  set C := companion (rowT hA hf) (rowN hA hf) with hCdef
  set B := eigenBasis hA hf
  set c := B.repr (0, x) with hcdef
  set β : Yset M → F := fun s => bVec M 0 s.1 with hβ
  have hsum : ∑ s, c s • eigVec hf s = (0, x) := by
    have := B.sum_repr (0, x)
    simpa [B, coe_eigenBasis] using this
  have hCsum : ∀ v : Yset M → F, C (∑ s, v s • eigVec hf s) = ∑ s, (v s * β s) • eigVec hf s := by
    intro v
    rw [map_sum]
    refine Finset.sum_congr rfl fun s _ => ?_
    rw [map_smul, hCdef, companion_eigVec hA hf s, smul_smul]
  have hC1 : C (0, x) = (x, 0) := by
    simp [hCdef, companion_apply, hT]
  have hC2 : C (x, 0) = μ • (0, x) := by
    simp [hCdef, companion_apply, hN]
  -- `C² (0, x) = μ (0, x)` in the eigenbasis
  have key : ∑ s, (c s * β s * β s) • eigVec hf s = ∑ s, (μ * c s) • eigVec hf s := by
    have e1 := hCsum c
    rw [hsum, hC1] at e1
    have e2 := hCsum (fun s => c s * β s)
    rw [← e1, hC2, ← hsum, Finset.smul_sum] at e2
    simpa [smul_smul] using e2.symm
  have hcoef : ∀ s, c s * β s * β s = μ * c s := by
    have hli := (eigVec_linearIndependent hA hf)
    rw [Fintype.linearIndependent_iff] at hli
    intro s
    have := hli (fun s => c s * β s * β s - μ * c s) (by
      simp only [sub_smul, Finset.sum_sub_distrib, key, sub_self])
    exact sub_eq_zero.mp (this s)
  by_cases hall : ∀ s, c s = 0
  · have := hsum
    simp only [hall, zero_smul, Finset.sum_const_zero] at this
    exact (congrArg Prod.snd this).symm
  · push Not at hall
    obtain ⟨s0, hs0⟩ := hall
    set γ := β s0
    have hγ : γ ^ 2 = μ := by
      have := hcoef s0
      have h' : c s0 * (γ ^ 2 - μ) = 0 := by linear_combination this
      exact sub_eq_zero.mp ((mul_eq_zero.mp h').resolve_left hs0)
    have hcb : ∀ s, c s * β s = c s * γ := by
      intro s
      by_cases hs : c s = 0
      · rw [hs, zero_mul, zero_mul]
      · have h' : c s * (β s ^ 2 - μ) = 0 := by linear_combination hcoef s
        have hb : β s ^ 2 = γ ^ 2 := by
          rw [hγ]
          exact sub_eq_zero.mp ((mul_eq_zero.mp h').resolve_left hs)
        rw [eq_of_sq_eq_sq_two hb]
    have e := hCsum c
    rw [hsum, hC1] at e
    simp only [hcb, mul_comm (c _) γ, ← smul_smul, ← Finset.smul_sum, hsum] at e
    exact (congrArg Prod.fst e).trans (by simp)

/-- **Coline lemma.** No nonzero functional `d` has `d ∘ T = 0` and `d ∘ N = ν d`. -/
theorem coline_lemma (hA : CaseA alg M) (hf : DiagWitness M f) (d : Module.Dual F (rowSpace F))
    (hT : d ∘ₗ rowT hA hf = 0) {ν : F} (hN : d ∘ₗ rowN hA hf = ν • d) : d = 0 := by
  classical
  have hTz : ∀ x, d (rowT hA hf x) = 0 := fun x => LinearMap.congr_fun hT x
  have hNz : ∀ x, d (rowN hA hf x) = ν * d x := fun x => by
    simpa using LinearMap.congr_fun hN x
  -- `d z_s ≠ 0` forces `β_s² = ν`
  have hsq : ∀ s : Yset M, d (zRow hf s.1) ≠ 0 → bVec M 0 s.1 ^ 2 = ν := by
    intro s hs
    have e := dual_rowN_zY hA hf d s.2
    rw [hTz, hNz, mul_zero, zero_sub] at e
    have e' : d (zRow hf s.1) * (bVec M 0 s.1 ^ 2 - ν) = 0 := by
      linear_combination -e - (ν * d (zRow hf s.1)) * two_eq_zero_ratFunc (k := k)
    exact sub_eq_zero.mp ((mul_eq_zero.mp e').resolve_left hs)
  obtain ⟨γ, hγs⟩ : ∃ γ : F, ∀ s : Yset M, d (zRow hf s.1) ≠ 0 → bVec M 0 s.1 = γ := by
    by_cases hex : ∃ s : Yset M, d (zRow hf s.1) ≠ 0
    · obtain ⟨s0, hs0⟩ := hex
      exact ⟨bVec M 0 s0.1, fun s hs => eq_of_sq_eq_sq_two ((hsq s hs).trans (hsq s0 hs0).symm)⟩
    · push Not at hex
      exact ⟨0, fun s hs => absurd (hex s) hs⟩
  set Φ : (rowSpace F × rowSpace F) →ₗ[F] F :=
    d ∘ₗ LinearMap.snd F _ _ + γ • (d ∘ₗ LinearMap.fst F _ _) with hΦ
  have hΦ0 : Φ = 0 := by
    refine (eigenBasis hA hf).ext fun s => ?_
    rw [coe_eigenBasis]
    simp only [hΦ, eigVec, LinearMap.add_apply, LinearMap.comp_apply, LinearMap.snd_apply,
      LinearMap.smul_apply, LinearMap.fst_apply, map_smul, smul_eq_mul, LinearMap.zero_apply]
    by_cases hs : d (zRow hf s.1) = 0
    · have : d ⟨rowZ M f s, rowZ_mem hf s⟩ = 0 := hs
      rw [this, mul_zero, mul_zero, add_zero]
    · have hb := hγs s hs
      have : d ⟨rowZ M f s, rowZ_mem hf s⟩ = d (zRow hf s.1) := rfl
      rw [this, hb]
      linear_combination (γ * d (zRow hf s.1)) * two_eq_zero_ratFunc (k := k)
  ext v
  have := LinearMap.congr_fun hΦ0 (0, v)
  simpa [hΦ] using this

/-! ### Block restrictions -/

/-- `T` and `N` preserve every block, also off the block points (where `X P = ⊥`). -/
theorem rowTN_mem_Xblk' (hA : CaseA alg M) (hf : DiagWitness M f) (P : Fin 3 → F)
    {x : rowSpace F} (hx : x ∈ Xblk M f P) :
    rowT hA hf x ∈ Xblk M f P ∧ rowN hA hf x ∈ Xblk M f P := by
  by_cases hP : P ∈ Ypts M
  · exact rowTN_mem_Xblk hA hf (Ypts_zero hA.scaled hP) hx
  · rw [Xblk_eq_bot hP, Submodule.mem_bot] at hx ⊢
    subst hx
    simp

/-- `T_P`: the restriction of `T` to the block `X P`. -/
def TP (hA : CaseA alg M) (hf : DiagWitness M f) (P : Fin 3 → F) : Module.End F (Xblk M f P) :=
  (rowT hA hf).restrict fun _ hx => (rowTN_mem_Xblk' hA hf P hx).1

/-- `N_P`: the restriction of `N` to the block `X P`. -/
def NP (hA : CaseA alg M) (hf : DiagWitness M f) (P : Fin 3 → F) : Module.End F (Xblk M f P) :=
  (rowN hA hf).restrict fun _ hx => (rowTN_mem_Xblk' hA hf P hx).2

@[simp] theorem TP_coe (hA : CaseA alg M) (hf : DiagWitness M f) (P : Fin 3 → F)
    (x : Xblk M f P) : ((TP hA hf P x : Xblk M f P) : rowSpace F) = rowT hA hf x := rfl

@[simp] theorem NP_coe (hA : CaseA alg M) (hf : DiagWitness M f) (P : Fin 3 → F)
    (x : Xblk M f P) : ((NP hA hf P x : Xblk M f P) : rowSpace F) = rowN hA hf x := rfl

/-- `P` is singular: `T` has a nonzero kernel vector in the block `X P`. -/
def Singular (hA : CaseA alg M) (hf : DiagWitness M f) (P : Fin 3 → F) : Prop :=
  Xblk M f P ⊓ LinearMap.ker (rowT hA hf) ≠ ⊥

theorem singular_iff_exists (hA : CaseA alg M) (hf : DiagWitness M f) (P : Fin 3 → F) :
    Singular hA hf P ↔ ∃ x ∈ Xblk M f P, x ≠ 0 ∧ rowT hA hf x = 0 := by
  rw [Singular, Submodule.ne_bot_iff]
  constructor
  · rintro ⟨x, ⟨hx, hk⟩, hx0⟩
    exact ⟨x, hx, hx0, hk⟩
  · rintro ⟨x, hx, hx0, hk⟩
    exact ⟨x, ⟨hx, hk⟩, hx0⟩

/-- `ker T_P ≠ ⊥` is singularity of `P`. -/
theorem singular_of_ker_TP (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F}
    (hP : LinearMap.ker (TP hA hf P) ≠ ⊥) : Singular hA hf P := by
  obtain ⟨x, hxk, hx0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hP
  refine (singular_iff_exists hA hf P).mpr ⟨x, x.2, fun h => hx0 (Subtype.ext h), ?_⟩
  have := congrArg Subtype.val (LinearMap.mem_ker.mp hxk)
  simpa using this

theorem ker_TP_of_singular (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F}
    (hP : Singular hA hf P) : LinearMap.ker (TP hA hf P) ≠ ⊥ := by
  obtain ⟨x, hx, hx0, hk⟩ := (singular_iff_exists hA hf P).mp hP
  intro h
  have hmem : (⟨x, hx⟩ : Xblk M f P) ∈ LinearMap.ker (TP hA hf P) := by
    rw [LinearMap.mem_ker]
    exact Subtype.ext (by simpa using hk)
  rw [h, Submodule.mem_bot] at hmem
  exact hx0 (congrArg Subtype.val hmem)

/-- A singular block sits over a block point. -/
theorem mem_Ypts_of_singular (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F}
    (hP : Singular hA hf P) : P ∈ Ypts M := by
  by_contra hY
  obtain ⟨x, hx, hx0, -⟩ := (singular_iff_exists hA hf P).mp hP
  exact hx0 ((Submodule.eq_bot_iff _).mp (Xblk_eq_bot hY) x hx)

/-- `z_s ≠ 0` for `s ∈ Y`. -/
theorem zRow_ne_zero_Y (hA : CaseA alg M) (hf : DiagWitness M f) {s : Fin 44}
    (hs : s ∈ Yset M) : zRow hf s ≠ 0 := by
  intro h0
  apply vals_ne_zero_Y hA hf hs
  funext l
  have := congrFun (congrFun (congrFun (congrArg Subtype.val h0) 0) 0) l
  simpa [zRow, rowZ_eq_pureSq, pureSq_apply, aPt_zero hA.scaled s] using this

/-- `T_P ≠ 0` on a block over a block point: `T (X P) ≠ 0`. -/
theorem map_rowT_Xblk_ne_bot (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F}
    (hP : P ∈ Ypts M) : (Xblk M f P).map (rowT hA hf) ≠ ⊥ := by
  intro h0
  obtain ⟨s, hsY, rfl⟩ := (mem_Ypts M).mp hP
  have hz : zRow hf s ∈ Xblk M f (aPt M s) := rowZ_mem_Xblk hf ((mem_fiberY M).mpr ⟨hsY, rfl⟩)
  have hT : rowT hA hf (zRow hf s) = 0 := by
    have := Submodule.mem_map_of_mem (f := rowT hA hf) hz
    rw [h0, Submodule.mem_bot] at this
    exact this
  have hN : rowN hA hf (zRow hf s) = (-(bVec M 0 s ^ 2)) • zRow hf s := by
    have e := rowY_identity_V hA hf hsY
    change bVec M 0 s • rowT hA hf (zRow hf s) - rowN hA hf (zRow hf s) =
      bVec M 0 s ^ 2 • zRow hf s at e
    rw [hT, smul_zero, zero_sub] at e
    calc rowN hA hf (zRow hf s) = -(-rowN hA hf (zRow hf s)) := (neg_neg _).symm
      _ = -(bVec M 0 s ^ 2 • zRow hf s) := by rw [e]
      _ = (-(bVec M 0 s ^ 2)) • zRow hf s := (neg_smul _ _).symm
  exact zRow_ne_zero_Y hA hf hsY (line_lemma hA hf hT hN)

/-- Rank–nullity on a block of dimension at most two: `dim X P = 2` and `rk T_P = 1`, the rank
read as `dim T (X P)`. -/
theorem singular_dims (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F}
    (hP : Singular hA hf P) :
    finrank F (Xblk M f P) = 2 ∧ finrank F ((Xblk M f P).map (rowT hA hf)) = 1 := by
  have hY := mem_Ypts_of_singular hA hf hP
  have hle : finrank F (Xblk M f P) ≤ 2 := by
    rw [finrank_Xblk hf (Ypts_zero hA.scaled hY)]
    exact (Gsp_props hA hf hY).2.2
  have hrn := finrank_inf_ker_add_map (Xblk M f P) (rowT hA hf)
  have hk : 1 ≤ finrank F ↥(Xblk M f P ⊓ LinearMap.ker (rowT hA hf)) := by
    rw [Nat.one_le_iff_ne_zero]
    intro h
    exact hP (Submodule.finrank_eq_zero.mp h)
  have hr : 1 ≤ finrank F ((Xblk M f P).map (rowT hA hf)) := by
    rw [Nat.one_le_iff_ne_zero]
    intro h
    exact map_rowT_Xblk_ne_bot hA hf hY (Submodule.finrank_eq_zero.mp h)
  omega

/-- A singular block: `T_P`, `N_P` have no common invariant line. -/
theorem singular_noCommonLine (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F}
    (hP : Singular hA hf P) : NoCommonLine (TP hA hf P) (NP hA hf P) := by
  intro w hw hTw hNw
  obtain ⟨τ, hτ⟩ := Submodule.mem_span_singleton.mp hTw
  obtain ⟨μ, hμ⟩ := Submodule.mem_span_singleton.mp hNw
  have hwV : (w : rowSpace F) ≠ 0 := fun h => hw (Subtype.ext h)
  have hTV : rowT hA hf w = τ • (w : rowSpace F) := by
    have := congrArg Subtype.val hτ
    simpa using this.symm
  have hNV : rowN hA hf w = μ • (w : rowSpace F) := by
    have := congrArg Subtype.val hμ
    simpa using this.symm
  by_cases hτ0 : τ = 0
  · rw [hτ0, zero_smul] at hTV
    exact hwV (line_lemma hA hf hTV hNV)
  · -- a kernel vector `x` of `T_P`, independent of `w`
    obtain ⟨x, hxX, hxV, hTx⟩ := (singular_iff_exists hA hf P).mp hP
    have hxw : (x : rowSpace F) ∉ F ∙ (w : rowSpace F) := by
      intro h
      obtain ⟨a, ha⟩ := Submodule.mem_span_singleton.mp h
      have e := congrArg (rowT hA hf) ha
      rw [map_smul, hTV, hTx, smul_smul] at e
      have ha0 : a = 0 := by
        have := (smul_eq_zero.mp e).resolve_right hwV
        exact (mul_eq_zero.mp this).resolve_right hτ0
      rw [ha0, zero_smul] at ha
      exact hxV ha.symm
    -- `X P = span {x, w}`
    have hspan : Xblk M f P = Submodule.span F {(x : rowSpace F), (w : rowSpace F)} := by
      symm
      refine Submodule.eq_of_le_of_finrank_eq ?_ ?_
      · rw [Submodule.span_le]
        rintro _ (rfl | rfl)
        · exact hxX
        · exact w.2
      · have hsub : Submodule.span F {(x : rowSpace F), (w : rowSpace F)} ≤ Xblk M f P := by
          rw [Submodule.span_le]
          rintro _ (rfl | rfl)
          · exact hxX
          · exact w.2
        have h1 : finrank F (F ∙ (w : rowSpace F)) = 1 := finrank_span_singleton hwV
        have hlt : F ∙ (w : rowSpace F) <
            Submodule.span F {(x : rowSpace F), (w : rowSpace F)} := by
          refine lt_of_le_of_ne (Submodule.span_mono (by simp)) ?_
          intro h
          apply hxw
          rw [h]
          exact Submodule.subset_span (by simp)
        have h2 := Submodule.finrank_lt_finrank_of_lt hlt
        have h3 := Submodule.finrank_mono hsub
        have h4 := (singular_dims hA hf hP).1
        omega
    obtain ⟨ν, ρ, hNx⟩ : ∃ ν ρ : F, rowN hA hf x = ν • (x : rowSpace F) + ρ • (w : rowSpace F) := by
      have h := (rowTN_mem_Xblk' hA hf P hxX).2
      rw [hspan, Submodule.mem_span_pair] at h
      obtain ⟨ν, ρ, e⟩ := h
      exact ⟨ν, ρ, e.symm⟩
    -- the functional with kernel `F w` on `X P`, extended by zero
    obtain ⟨φ, hφx, hφw⟩ := Submodule.exists_dual_map_eq_bot_of_notMem hxw inferInstance
    have hφw' : φ w = 0 := by
      have : φ (w : rowSpace F) ∈ (F ∙ (w : rowSpace F)).map φ :=
        Submodule.mem_map_of_mem (Submodule.mem_span_singleton_self _)
      rw [hφw, Submodule.mem_bot] at this
      exact this
    set d : Module.Dual F (rowSpace F) := φ ∘ₗ blkProj hA hf P with hd
    have hcoord : ∀ v, ∃ a b : F, blkProj hA hf P v = a • (x : rowSpace F) + b • (w : rowSpace F) := by
      intro v
      have h := blkProj_mem hA hf P v
      rw [hspan, Submodule.mem_span_pair] at h
      obtain ⟨a, b, e⟩ := h
      exact ⟨a, b, e.symm⟩
    have hdT : d ∘ₗ rowT hA hf = 0 := by
      ext v
      obtain ⟨a, b, e⟩ := hcoord v
      simp only [hd, LinearMap.comp_apply, LinearMap.zero_apply, blkProj_rowT, e, map_add,
        map_smul, hTx, hTV, smul_zero, zero_add, smul_smul, hφw', smul_eq_mul, mul_zero]
    have hdN : d ∘ₗ rowN hA hf = ν • d := by
      ext v
      obtain ⟨a, b, e⟩ := hcoord v
      simp only [hd, LinearMap.comp_apply, LinearMap.smul_apply, blkProj_rowN, e, map_add,
        map_smul, hNx, hNV, smul_eq_mul, hφw', mul_zero, add_zero]
      ring
    have hd0 := coline_lemma hA hf d hdT hdN
    apply hφx
    have := LinearMap.congr_fun hd0 x
    rwa [hd, LinearMap.comp_apply, blkProj_self hA hf (mem_Ypts_of_singular hA hf hP) hxX] at this

/-- A nondefective regular line: `U_L ≤ X_L`, three marks spanning `U_L`, `j_L ≤ 5`. -/
def Regular (hA : CaseA alg M) (hf : DiagWitness M f) (t : Fin 44) : Prop :=
  t ∈ Om M ∧ UL hA hf t ≤ XL M f t ∧ marks M f t = 3 ∧ UL hA hf t = markSpan M f t ∧
    jL M f t ≤ 5

/-- Every nondefective line (`s = 0` in `G0`) is regular or exceptional. -/
theorem regular_or_exceptional (hA : CaseA alg M) (hf : DiagWitness M f) {k₀ : rowSpace F}
    {t : Fin 44} (ht : t ∈ Om M) (h : G0At hA hf k₀ t 0) :
    Regular hA hf t ∨ (finrank F (XL M f t) = 8 ∧ 5 < jL M f t) := by
  obtain ⟨hle, -, hd⟩ := nondefective_line hA hf ht h
  rcases hd with ⟨h1, h2, h3⟩ | h'
  · exact Or.inl ⟨ht, hle, h1, h2, h3⟩
  · exact Or.inr h'

/-- A singular block lies on no regular line. -/
theorem singular_not_on_regular (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F}
    (hP : Singular hA hf P) {t : Fin 44} (hreg : Regular hA hf t) :
    ¬ OnL M t P := by
  intro hon
  obtain ⟨ht, -, -, hUL, -⟩ := hreg
  have hY := mem_Ypts_of_singular hA hf hP
  have hP0 := Ypts_zero hA.scaled hY
  set ν := sqVec (normal M t)
  -- the two-dimensional block contains `ν`, so `P` is marked
  have hG : Gsp M f P = LinearMap.ker (dotL (sqVec P)) := by
    refine Submodule.eq_of_le_of_finrank_eq (Gsp_le_ker M f P hf.diagZeros.1) ?_
    rw [← finrank_Xblk hf hP0, (singular_dims hA hf hP).1, finrank_ker_dotL]
    simp [sqVec, hP0]
  have hνG : ν ∈ Gsp M f P := by
    rw [hG, LinearMap.mem_ker]
    exact sqVec_P_dot_nu hon
  have hmark : P ∈ markPts M f t := mem_markPts.mpr ⟨mem_ptsL.mpr ⟨hY, hon⟩, hνG⟩
  set m : rowSpace F := ⟨pureSq P ν, pureSq_nu_mem hf hmark⟩ with hm
  have hmX : m ∈ Xblk M f P := Submodule.mem_map.mpr ⟨ν, hνG, rfl⟩
  have hm0 : m ≠ 0 := by
    intro h
    have e := congrArg Subtype.val h
    have : sqTens P ν = sqTens P 0 := by
      rw [map_zero]
      exact e
    exact sqVec_ne_zero (normal_ne_zero M hA.scaled ht) (sqTens_injective hP0 this)
  have hmU : m ∈ UL hA hf t := by
    rw [hUL]
    exact Submodule.subset_span ⟨P, hmark, rfl⟩
  -- the block projection maps `U_L = markSpan` into `F m`
  have hproj : ∀ u ∈ UL hA hf t, blkProj hA hf P u ∈ F ∙ m := by
    intro u hu
    rw [hUL] at hu
    refine Submodule.span_induction (p := fun u _ => blkProj hA hf P u ∈ F ∙ m) ?_ ?_ ?_ ?_ hu
    · rintro x ⟨Q, hQ, hxQ⟩
      have hQν : ν ∈ Gsp M f Q := (mem_markPts.mp hQ).2
      have hQY : Q ∈ Ypts M := (mem_ptsL.mp (mem_markPts.mp hQ).1).1
      have hxX : x ∈ Xblk M f Q := by
        show (x : Ten3 F) ∈ Xsp M f Q
        rw [hxQ]
        exact Submodule.mem_map.mpr ⟨ν, hQν, rfl⟩
      by_cases hQP : Q = P
      · subst hQP
        rw [blkProj_self hA hf hQY hxX]
        have : x = m := Subtype.ext hxQ
        rw [this]
        exact Submodule.mem_span_singleton_self m
      · rw [blkProj_other hA hf hQY hQP hxX]
        exact zero_mem _
    · simp
    · intro x y _ _ hx hy
      rw [map_add]
      exact add_mem hx hy
    · intro a x _ hx
      rw [map_smul]
      exact Submodule.smul_mem _ a hx
  set z := zRow hf t
  set w := blkProj hA hf P z with hwdef
  have hzU : z ∈ UL hA hf t := Submodule.subset_span (by simp [z])
  have hTzU : rowT hA hf z ∈ UL hA hf t := Submodule.subset_span (by simp [z])
  have hNzU : rowN hA hf z ∈ UL hA hf t := Submodule.subset_span (by simp [z])
  have hw : w ∈ F ∙ m := hproj z hzU
  have hTw : rowT hA hf w ∈ F ∙ m := by
    rw [hwdef, ← blkProj_rowT]
    exact hproj _ hTzU
  have hNw : rowN hA hf w ∈ F ∙ m := by
    rw [hwdef, ← blkProj_rowN]
    exact hproj _ hNzU
  -- `m` lies in the span of `w, T w, N w`
  have hmspan : m ∈ Submodule.span F {w, rowT hA hf w, rowN hA hf w} := by
    have h1 : m = blkProj hA hf P m := (blkProj_self hA hf hY hmX).symm
    have h2 : (UL hA hf t).map (blkProj hA hf P) =
        Submodule.span F {w, rowT hA hf w, rowN hA hf w} := by
      rw [UL, Submodule.map_span]
      congr 1
      simp only [Set.image_insert_eq, Set.image_singleton, hwdef, blkProj_rowT, blkProj_rowN, z]
    rw [h1, ← h2]
    exact Submodule.mem_map_of_mem hmU
  by_cases hw0 : w = 0
  · rw [hw0, map_zero, map_zero] at hmspan
    simp at hmspan
    exact hm0 hmspan
  · -- `F w = F m` is a common invariant line of `T_P`, `N_P`
    obtain ⟨a, ha⟩ := Submodule.mem_span_singleton.mp hw
    have ha0 : a ≠ 0 := by
      rintro rfl
      rw [zero_smul] at ha
      exact hw0 ha.symm
    have hle : F ∙ m ≤ F ∙ w := by
      rw [Submodule.span_le, Set.singleton_subset_iff, SetLike.mem_coe,
        Submodule.mem_span_singleton]
      exact ⟨a⁻¹, by rw [← ha, smul_smul, inv_mul_cancel₀ ha0, one_smul]⟩
    have hwX : w ∈ Xblk M f P := blkProj_mem hA hf P z
    refine singular_noCommonLine hA hf hP ⟨w, hwX⟩ (fun h => hw0 (congrArg Subtype.val h)) ?_ ?_
    · obtain ⟨b, hb⟩ := Submodule.mem_span_singleton.mp (hle hTw)
      exact Submodule.mem_span_singleton.mpr ⟨b, Subtype.ext (by simpa using hb)⟩
    · obtain ⟨b, hb⟩ := Submodule.mem_span_singleton.mp (hle hNw)
      exact Submodule.mem_span_singleton.mpr ⟨b, Subtype.ext (by simpa using hb)⟩

/-- **Item 19 (`singular_block`), G3.** If `ker T_P ≠ ⊥`, then `dim X P = 2`, `rk T_P = 1`,
`T_P` and `N_P` have no common invariant line, and no nondefective regular line passes
through `P`. -/
theorem singular_block (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F}
    (hP : LinearMap.ker (TP hA hf P) ≠ ⊥) :
    finrank F (Xblk M f P) = 2 ∧ finrank F ((Xblk M f P).map (rowT hA hf)) = 1 ∧
      NoCommonLine (TP hA hf P) (NP hA hf P) ∧ ∀ t, Regular hA hf t → ¬ OnL M t P := by
  have hS := singular_of_ker_TP hA hf hP
  exact ⟨(singular_dims hA hf hS).1, (singular_dims hA hf hS).2, singular_noCommonLine hA hf hS,
    fun _ ht => singular_not_on_regular hA hf hS ht⟩

/-- For a singular block, a kernel vector `x` of `T_P` and `N x` are independent. -/
theorem singular_kernel_indep (hA : CaseA alg M) (hf : DiagWitness M f) {P : Fin 3 → F}
    (hP : Singular hA hf P) {x : rowSpace F} (hxP : x ∈ Xblk M f P) (hx0 : x ≠ 0)
    (hTx : rowT hA hf x = 0) : rowN hA hf x ∉ F ∙ x := by
  intro h
  refine singular_noCommonLine hA hf hP ⟨x, hxP⟩ (fun e => hx0 (congrArg Subtype.val e)) ?_ ?_
  · refine Submodule.mem_span_singleton.mpr ⟨0, Subtype.ext ?_⟩
    simp [hTx]
  · obtain ⟨b, hb⟩ := Submodule.mem_span_singleton.mp h
    exact Submodule.mem_span_singleton.mpr ⟨b, Subtype.ext (by simpa using hb)⟩

end CharTwo

end Nine

#print axioms eq_of_sq_eq_sq_two
#print axioms dual_rowN_zY
#print axioms line_lemma
#print axioms coline_lemma
#print axioms rowTN_mem_Xblk'
#print axioms TP_coe
#print axioms NP_coe
#print axioms singular_iff_exists
#print axioms singular_of_ker_TP
#print axioms ker_TP_of_singular
#print axioms mem_Ypts_of_singular
#print axioms zRow_ne_zero_Y
#print axioms map_rowT_Xblk_ne_bot
#print axioms singular_dims
#print axioms singular_noCommonLine
#print axioms regular_or_exceptional
#print axioms singular_not_on_regular
#print axioms singular_block
#print axioms singular_kernel_indep

end YangBounds.Rigid
