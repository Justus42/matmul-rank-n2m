module

public import YangBounds.SlopeFifteen
public import YangBounds.K327Operators
public import Mathlib.LinearAlgebra.Lagrange

@[expose] public section

/-! # The general kernel count (16), support lemmas and the triangle coupling for `C16`

Prose sources: `erkundung/char2-allgemein/chatgpt-restprofile-15-16.md`, §2.1, §3.3 and §4.1,
and `erkundung/char2-allgemein/chatgpt-c16.md`, §0 and §3.1.

* (16) Let `E = ker ψ ⊆ H`, `B = dim ψ(H)`, `K₂(E)` the kernel of the quadratic evaluation on
  `E⁶`, `Z_H = c₁H + c₂H` and `η = dim((EE|_Ω) ∩ Z_H)`. Then
  `dim K₂(E) ≤ h* + 3B + 3η − s` and `6(n − B) ≤ dim HP₂ + h* + 3B + 3η − s`,
  over every field (`kernel_count`, `kernel_count_K2`, `six_n_sub_B_le`).
* L1 For `0 ≠ h ∈ V₀`, an affine form `L` and a nonzero constant combination
  `c_β = β₁c₁ + β₂c₂` with `c_β · L(a) · h = 0` on `Ω`, the form `L` is zero
  (`support_line`, `support_line_ratio`); for `0 ≠ h ∈ I` the same with a product of two
  affine forms (`support_two_lines`).
* L2 In characteristic 2 the squares `c₁²h`, `c₂²h` of `0 ≠ h ∈ H` are independent
  (`sq_minors_independent`).
* L3 Under `FiberProp`, points of `Ω` with the same `a`-point carry the same `b_i`; a vector on
  `Ω` that is an eigenvector of a separating `a_λ` is one of every `b_i` (`fiber_b_const`,
  `fiber_b_mul`).
* (20) The triangle coupling `Σ a_i e_i = u_Brent(j) + Θ(j_∇)` on `Ω`, in every characteristic
  (`row_identity`, `triangle_coupling`, `brentU_eq_ext`).
* §2.2 The normal form of a pencil of rank at most one (`pencil_rank_one`).
* `C16` restrictions: `2 ≤ B ≤ 4`, `η ≤ 1`, `w ≤ 1`, and for `I ≠ 0` also `dim HP₂ ≤ 21` and
  `B ≠ 2` (`c16_restriction`, `inner_dim_le_one`, `HP2_le_of_inner`, `c16_inner_B_ne_two`).
* §4.1 The integer filter of `C16` as a finite case check over the cited inequalities, which are
  hypotheses there (`c16_integer_filter`). -/

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open R328 (cLam lVec)
open scoped BigOperators

universe u

/-- The elementary normal form of a pencil of rank at most one (`chatgpt-c16.md`, §2.2): if
`M₁`, `M₂` and `M₁ + M₂` on a plane `U` all have rank at most one, then `M₁`, `M₂` have a common
nonzero kernel vector or their images lie in a common line. -/
theorem pencil_rank_one {F U Q : Type*} [Field F] [AddCommGroup U] [Module F U]
    [AddCommGroup Q] [Module F Q] [FiniteDimensional F U] (hU : finrank F U = 2)
    (M₁ M₂ : U →ₗ[F] Q) (h₁ : finrank F (LinearMap.range M₁) ≤ 1)
    (h₂ : finrank F (LinearMap.range M₂) ≤ 1)
    (h₁₂ : finrank F (LinearMap.range (M₁ + M₂)) ≤ 1) :
    (∃ x : U, x ≠ 0 ∧ M₁ x = 0 ∧ M₂ x = 0) ∨
      finrank F ↥(LinearMap.range M₁ ⊔ LinearMap.range M₂) ≤ 1 := by
  by_contra hc
  push Not at hc
  obtain ⟨hker, hsum⟩ := hc
  have hk₁ := LinearMap.finrank_range_add_finrank_ker M₁
  have hk₂ := LinearMap.finrank_range_add_finrank_ker M₂
  -- both kernels are nonzero
  obtain ⟨x₂, hx₂k, hx₂0⟩ : ∃ x ∈ LinearMap.ker M₁, x ≠ 0 :=
    Submodule.exists_mem_ne_zero_of_ne_bot (by
      intro hb
      rw [hb, finrank_bot] at hk₁
      omega)
  obtain ⟨x₁, hx₁k, hx₁0⟩ : ∃ x ∈ LinearMap.ker M₂, x ≠ 0 :=
    Submodule.exists_mem_ne_zero_of_ne_bot (by
      intro hb
      rw [hb, finrank_bot] at hk₂
      omega)
  rw [LinearMap.mem_ker] at hx₁k hx₂k
  have hM₁x₁ : M₁ x₁ ≠ 0 := fun h => hker x₁ hx₁0 h hx₁k
  have hM₂x₂ : M₂ x₂ ≠ 0 := fun h => hker x₂ hx₂0 hx₂k h
  -- the ranges are the lines through `M₁ x₁` and `M₂ x₂`
  have hr₁ : LinearMap.range M₁ = Submodule.span F {M₁ x₁} := by
    symm
    refine Submodule.eq_of_le_of_finrank_le ?_ ?_
    · exact (Submodule.span_singleton_le_iff_mem _ _).mpr ⟨x₁, rfl⟩
    · rw [finrank_span_singleton hM₁x₁]
      exact h₁
  have hr₂ : LinearMap.range M₂ = Submodule.span F {M₂ x₂} := by
    symm
    refine Submodule.eq_of_le_of_finrank_le ?_ ?_
    · exact (Submodule.span_singleton_le_iff_mem _ _).mpr ⟨x₂, rfl⟩
    · rw [finrank_span_singleton hM₂x₂]
      exact h₂
  -- `M₁ x₁`, `M₂ x₂` are independent, and both lie in the range of `M₁ + M₂`
  have hli : LinearIndependent F ![M₁ x₁, M₂ x₂] := by
    have hle : LinearMap.range M₁ ⊔ LinearMap.range M₂ ≤
        Submodule.span F (Set.range ![M₁ x₁, M₂ x₂]) := by
      rw [hr₁, hr₂]
      refine sup_le ((Submodule.span_singleton_le_iff_mem _ _).mpr
        (Submodule.subset_span ⟨0, rfl⟩)) ((Submodule.span_singleton_le_iff_mem _ _).mpr
        (Submodule.subset_span ⟨1, rfl⟩))
    have : FiniteDimensional F (Submodule.span F (Set.range ![M₁ x₁, M₂ x₂])) :=
      FiniteDimensional.span_of_finite F (Set.finite_range _)
    have h2 := Submodule.finrank_mono hle
    have h3 : finrank F (Submodule.span F (Set.range ![M₁ x₁, M₂ x₂])) ≤ 2 := by
      simpa [Set.finrank] using finrank_range_le_card (R := F) ![M₁ x₁, M₂ x₂]
    rw [linearIndependent_iff_card_eq_finrank_span, Fintype.card_fin]
    change 2 = finrank F (Submodule.span F (Set.range ![M₁ x₁, M₂ x₂]))
    omega
  have hin : Submodule.span F (Set.range ![M₁ x₁, M₂ x₂]) ≤ LinearMap.range (M₁ + M₂) := by
    rw [Submodule.span_le]
    rintro _ ⟨i, rfl⟩
    fin_cases i
    · exact ⟨x₁, by simp [hx₁k]⟩
    · exact ⟨x₂, by simp [hx₂k]⟩
  have := Submodule.finrank_mono hin
  rw [finrank_span_eq_card hli, Fintype.card_fin] at this
  omega

section Fixed

variable {K : Type u} [Field K] {m r : ℕ} (M : BilinearAlgorithm K 3 2 m r)

local notation "V" => (Fin r → K)
local notation "J" => S4BedingterAusschluss.Jspace
local notation "H" => S8.f0N

/-- `Z_H = c₁H + c₂H`. -/
def ZH : Submodule K V :=
  (H M).map (LinearMap.mulLeft K (cVec M 1)) ⊔ (H M).map (LinearMap.mulLeft K (cVec M 2))

/-- `EE|_Ω`, the restriction of the first errors on `E` to `Ω`. -/
def EEOm : Submodule K V := (EE M).map (onSet (Om M))

/-- `η = dim((EE|_Ω) ∩ Z_H)`. -/
def eta : ℕ := finrank K ↥(EEOm M ⊓ ZH M)

/-- `E⁶`, as the six-tuples in `H⁶` whose entries lie in `E = ker ψ`. -/
def Epow : Submodule K (Fin 6 → H M) := ⨅ b : Fin 6, (HE M).comap (LinearMap.proj b)

/-- `K₂(E)`: the relations `Σ Q_b(a) x_b = 0` with `x ∈ E⁶`, inside `H⁶`. -/
def K2E : Submodule K (Fin 6 → H M) := Epow M ⊓ LinearMap.ker (quadraticEval M (H M).subtype)

theorem mem_Epow {x : Fin 6 → H M} : x ∈ Epow M ↔ ∀ b, psi M (x b) = 0 := by
  simp only [Epow, Submodule.mem_iInf, Submodule.mem_comap, LinearMap.proj_apply]
  rfl

theorem quadraticEval_H_apply (x : Fin 6 → H M) :
    quadraticEval M (H M).subtype x =
      (x 0 : V) + aVec M 1 * (x 1 : V) + aVec M 2 * (x 2 : V) +
        aVec M 1 * aVec M 1 * (x 3 : V) + aVec M 1 * aVec M 2 * (x 4 : V) +
        aVec M 2 * aVec M 2 * (x 5 : V) := by
  simp [quadraticEval, Fin.sum_univ_six, quadWeight]
  ring

theorem mem_K2E {x : Fin 6 → H M} :
    x ∈ K2E M ↔ (∀ b, psi M (x b) = 0) ∧
      (x 0 : V) + aVec M 1 * (x 1 : V) + aVec M 2 * (x 2 : V) +
        aVec M 1 * aVec M 1 * (x 3 : V) + aVec M 1 * aVec M 2 * (x 4 : V) +
        aVec M 2 * aVec M 2 * (x 5 : V) = 0 := by
  rw [K2E, Submodule.mem_inf, mem_Epow, LinearMap.mem_ker, quadraticEval_H_apply]

/-- The syzygy `j(x) = (x₀ + a₁x₁ + a₂x₂, a₁x₃ + a₂x₄, a₂x₅)` of (14). -/
def jSyz : (Fin 6 → H M) →ₗ[K] (Fin 3 → V) :=
  LinearMap.pi ![
    (H M).subtype.comp (LinearMap.proj 0) +
      (LinearMap.mulLeft K (aVec M 1)).comp ((H M).subtype.comp (LinearMap.proj 1)) +
      (LinearMap.mulLeft K (aVec M 2)).comp ((H M).subtype.comp (LinearMap.proj 2)),
    (LinearMap.mulLeft K (aVec M 1)).comp ((H M).subtype.comp (LinearMap.proj 3)) +
      (LinearMap.mulLeft K (aVec M 2)).comp ((H M).subtype.comp (LinearMap.proj 4)),
    (LinearMap.mulLeft K (aVec M 2)).comp ((H M).subtype.comp (LinearMap.proj 5))]

theorem jSyz_apply (x : Fin 6 → H M) :
    jSyz M x = ![(x 0 : V) + aVec M 1 * (x 1 : V) + aVec M 2 * (x 2 : V),
      aVec M 1 * (x 3 : V) + aVec M 2 * (x 4 : V), aVec M 2 * (x 5 : V)] := by
  funext i
  fin_cases i <;> rfl

/-- For `x ∈ K₂(E)` the syzygy `j(x)` lies in `J³₀`. -/
theorem jSyz_mem_J30 (hs : Scaled M) (x : Fin 6 → H M) (hx : x ∈ K2E M) :
    jSyz M x ∈ J30 M := by
  have hx' := ((mem_K2E M).mp hx).2
  have hxH (b : Fin 6) : (x b : V) ∈ H M := (x b).2
  have haJ (i : Fin 3) {y : V} (hy : y ∈ H M) : aVec M i * y ∈ J M :=
    a_mul_H_mem_J M hs i ⟨y, hy⟩
  rw [jSyz_apply]
  refine (mem_J30 M).2 ⟨fun i => ?_, ?_⟩
  · fin_cases i
    · exact (J M).add_mem ((J M).add_mem (famV0_f0N_le_J M (hxH 0)) (haJ 1 (hxH 1)))
        (haJ 2 (hxH 2))
    · exact (J M).add_mem (haJ 1 (hxH 3)) (haJ 2 (hxH 4))
    · exact haJ 2 (hxH 5)
  · simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.head_cons, Matrix.tail_cons]
    linear_combination hx'

/-- `Δ` on `H³`, written on functions `Fin 3 → H`. -/
def deltaH : (Fin 3 → H M) →ₗ[K] (Fin 3 → V) :=
  (delta M).comp (LinearMap.compLeft (H M).subtype (Fin 3))

theorem deltaH_apply (f : Fin 3 → H M) :
    deltaH M f = ![aVec M 1 * (f 0 : V) + aVec M 2 * (f 1 : V),
      -(f 0 : V) + aVec M 2 * (f 2 : V), -(f 1 : V) - aVec M 1 * (f 2 : V)] := by
  simp only [deltaH, LinearMap.comp_apply, delta_apply]
  rfl

theorem deltaH_mem_J30 (f : Fin 3 → H M) : deltaH M f ∈ J30 M := by
  obtain ⟨hSyz, -, -, hCube⟩ := delta_props M (fun i => (f i : V))
  have hc : (fun i => (f i : V)) ∈ cube (H M) := mem_cube.mpr fun i => (f i).2
  exact (mem_J30 M).mpr ⟨mem_cube.mp (hCube hc), by rwa [← syzMap_apply]⟩

/-- The ambient space `H⁶ × H³` of the pairs `(x, f)`. -/
abbrev Xpair := (Fin 6 → H M) × (Fin 3 → H M)

/-- The map `(x, f) ↦ Δ(f) − j(x)`. -/
def koszulDiff : Xpair M →ₗ[K] (Fin 3 → V) :=
  (deltaH M).comp (LinearMap.snd K (Fin 6 → H M) (Fin 3 → H M)) -
    (jSyz M).comp (LinearMap.fst K (Fin 6 → H M) (Fin 3 → H M))

/-- The pairs with `x ∈ K₂(E)`. -/
def Dsp : Submodule K (Xpair M) := (K2E M).comap (LinearMap.fst K (Fin 6 → H M) (Fin 3 → H M))

/-- The space `M = {(x, f) : x ∈ K₂(E), f ∈ H³, Δ(f) = j(x)}` of §2.1. -/
def Mspace : Submodule K (Xpair M) := Dsp M ⊓ LinearMap.ker (koszulDiff M)

theorem mem_Mspace {p : Xpair M} :
    p ∈ Mspace M ↔ p.1 ∈ K2E M ∧ deltaH M p.2 = jSyz M p.1 := by
  simp only [Mspace, Dsp, Submodule.mem_inf, Submodule.mem_comap, LinearMap.fst_apply,
    LinearMap.mem_ker, koszulDiff, LinearMap.sub_apply, LinearMap.comp_apply,
    LinearMap.snd_apply, sub_eq_zero]

/-- `Dsp ≅ K₂(E) × H³`. -/
def dspEquiv : Dsp M ≃ₗ[K] (K2E M × (Fin 3 → H M)) :=
  { toFun := fun p => (⟨(p : Xpair M).1, p.2⟩, (p : Xpair M).2)
    invFun := fun q : K2E M × (Fin 3 → H M) =>
      (⟨((q.1 : Fin 6 → H M), q.2), q.1.2⟩ : Dsp M)
    map_add' := fun _ _ => rfl
    map_smul' := fun _ _ => rfl
    left_inv := fun _ => rfl
    right_inv := fun _ => rfl }

/-- `dim (P ⊓ ker f) + dim f(P) = dim P`. -/
theorem finrank_inf_ker_add {X Y : Type*} [AddCommGroup X] [Module K X] [FiniteDimensional K X]
    [AddCommGroup Y] [Module K Y] (P : Submodule K X) (f : X →ₗ[K] Y) :
    finrank K ↥(P.map f) + finrank K ↥(P ⊓ LinearMap.ker f) = finrank K P := by
  have h := LinearMap.finrank_range_add_finrank_ker (f.domRestrict P)
  rw [LinearMap.range_domRestrict, LinearMap.ker_domRestrict, ← Submodule.finrank_map_subtype_eq,
    Submodule.map_comap_subtype] at h
  exact h

/-- `dim M ≥ dim K₂(E) − h* + s`. -/
theorem finrank_Mspace_ge (hs : Scaled M) :
    (finrank K (K2E M) : ℤ) - hStar M + s M ≤ finrank K (Mspace M) := by
  have hrange : (Dsp M).map (koszulDiff M) ≤ J30 M := by
    rintro _ ⟨p, hp, rfl⟩
    simp only [koszulDiff, LinearMap.sub_apply, LinearMap.comp_apply, LinearMap.snd_apply,
      LinearMap.fst_apply]
    exact (J30 M).sub_mem (deltaH_mem_J30 M _) (jSyz_mem_J30 M hs _ hp)
  have hr := Submodule.finrank_mono hrange
  have hrn := finrank_inf_ker_add (Dsp M) (koszulDiff M)
  have : Module.Free K (K2E M) := Module.Free.of_divisionRing K (K2E M)
  have hD : finrank K (Dsp M) = finrank K (K2E M) + 3 * finrank K (H M) := by
    rw [(dspEquiv M).finrank_eq, Module.finrank_prod, Module.finrank_pi_fintype]
    simp
  change _ + finrank K (Mspace M) = _ at hrn
  simp only [hStar, ρ, n, s] at *
  omega

/-- `(x, f) ↦ (ψ f₀, ψ f₁, ψ f₂)`, with values in `ψ(H)³`. -/
def psiCube : Xpair M →ₗ[K] (Fin 3 → LinearMap.range (psi M)) :=
  LinearMap.pi fun i => (psi M).rangeRestrict.comp
    ((LinearMap.proj i).comp (LinearMap.snd K (Fin 6 → H M) (Fin 3 → H M)))

/-- The part of `M` with `f ∈ E³`. -/
def Mzero : Submodule K (Xpair M) := Mspace M ⊓ LinearMap.ker (psiCube M)

theorem finrank_Mspace_le :
    finrank K (Mspace M) ≤ 3 * bE M + finrank K (Mzero M) := by
  have hrn := finrank_inf_ker_add (Mspace M) (psiCube M)
  have hr := Submodule.finrank_le ((Mspace M).map (psiCube M))
  rw [Module.finrank_pi_fintype] at hr
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, smul_eq_mul] at hr
  unfold bE Mzero
  omega

/-- The three left sides of (15). -/
def rowsLHS : Xpair M →ₗ[K] (Fin 3 → V) :=
  LinearMap.pi ![
    LinearMap.mulLeft K (cVec M 1) ∘ₗ
        ((H M).subtype ∘ₗ (LinearMap.proj 1) ∘ₗ LinearMap.fst K _ _ -
          (H M).subtype ∘ₗ (LinearMap.proj 0) ∘ₗ LinearMap.snd K _ _) +
      LinearMap.mulLeft K (cVec M 2) ∘ₗ
        ((H M).subtype ∘ₗ (LinearMap.proj 2) ∘ₗ LinearMap.fst K _ _ -
          (H M).subtype ∘ₗ (LinearMap.proj 1) ∘ₗ LinearMap.snd K _ _),
    LinearMap.mulLeft K (cVec M 1) ∘ₗ
        ((H M).subtype ∘ₗ (LinearMap.proj 3) ∘ₗ LinearMap.fst K _ _) +
      LinearMap.mulLeft K (cVec M 2) ∘ₗ
        ((H M).subtype ∘ₗ (LinearMap.proj 4) ∘ₗ LinearMap.fst K _ _ -
          (H M).subtype ∘ₗ (LinearMap.proj 2) ∘ₗ LinearMap.snd K _ _),
    LinearMap.mulLeft K (cVec M 1) ∘ₗ ((H M).subtype ∘ₗ (LinearMap.proj 2) ∘ₗ
        LinearMap.snd K _ _) +
      LinearMap.mulLeft K (cVec M 2) ∘ₗ
        ((H M).subtype ∘ₗ (LinearMap.proj 5) ∘ₗ LinearMap.fst K _ _)]

theorem rowsLHS_apply (p : Xpair M) :
    rowsLHS M p =
      ![cVec M 1 * (((p.1 : Fin 6 → H M) 1 : V) - (p.2 0 : V)) +
          cVec M 2 * (((p.1 : Fin 6 → H M) 2 : V) - (p.2 1 : V)),
        cVec M 1 * ((p.1 : Fin 6 → H M) 3 : V) +
          cVec M 2 * (((p.1 : Fin 6 → H M) 4 : V) - (p.2 2 : V)),
        cVec M 1 * (p.2 2 : V) + cVec M 2 * ((p.1 : Fin 6 → H M) 5 : V)] := by
  funext i
  fin_cases i <;> rfl

/-- The rows of `Δ(f) = j(x)`, coordinatewise. -/
theorem rows_of_mem (p : Xpair M) (hΔ : deltaH M p.2 = jSyz M p.1) :
    aVec M 1 * (p.2 0 : V) + aVec M 2 * (p.2 1 : V) =
        ((p.1 : Fin 6 → H M) 0 : V) + aVec M 1 * ((p.1 : Fin 6 → H M) 1 : V) +
          aVec M 2 * ((p.1 : Fin 6 → H M) 2 : V) ∧
      -(p.2 0 : V) + aVec M 2 * (p.2 2 : V) =
        aVec M 1 * ((p.1 : Fin 6 → H M) 3 : V) +
          aVec M 2 * ((p.1 : Fin 6 → H M) 4 : V) ∧
      -(p.2 1 : V) - aVec M 1 * (p.2 2 : V) =
        aVec M 2 * ((p.1 : Fin 6 → H M) 5 : V) := by
  rw [deltaH_apply, jSyz_apply] at hΔ
  refine ⟨?_, ?_, ?_⟩
  · simpa using congrFun hΔ 0
  · simpa using congrFun hΔ 1
  · simpa using congrFun hΔ 2

/-- (15): on the kernel of `psiCube` every left side lies in `(EE|_Ω) ∩ Z_H`. -/
theorem rows_mem (hs : Scaled M) (p : Xpair M) (hK : p.1 ∈ K2E M)
    (hΔ : deltaH M p.2 = jSyz M p.1) (hf : ∀ i, psi M (p.2 i) = 0) (i : Fin 3) :
    rowsLHS M p i ∈ EEOm M ⊓ ZH M := by
  obtain ⟨g, hg⟩ := exists_piExt M
  let ψ := psiAmb M g
  have hE1 (i : Fin 2) (y : H M) (hy : psi M y = 0) :
      ψ (aVec M i.succ * (y : V)) =
        onSet (Om M) (uOnH M (direction i) y) - cVec M i.succ * y := by
    have := psiAmb_lift M hs hg (direction i) y
    rw [lVec_direction', cLam_direction', hy, mul_zero, zero_add] at this
    exact this
  have h11 (y : H M) (hy : psi M y = 0) :
      ψ (aVec M 1 * (y : V)) = onSet (Om M) (uOnH M (direction 0) y) - cVec M 1 * y :=
    hE1 0 y hy
  have h12 (y : H M) (hy : psi M y = 0) :
      ψ (aVec M 2 * (y : V)) = onSet (Om M) (uOnH M (direction 1) y) - cVec M 2 * y :=
    hE1 1 y hy
  have h0 (y : H M) (hy : psi M y = 0) : ψ (y : V) = 0 := by
    change psiAmb M g ((⟨(y : V), y.2⟩ : H M) : V) = 0
    rw [psiAmb_H M hg]
    exact hy
  have huEE (i : Fin 2) (y : H M) (hy : psi M y = 0) :
      onSet (Om M) (uOnH M (direction i) y) ∈ EEOm M := by
    refine ⟨uOnH M (direction i) y, ?_, rfl⟩
    have hmem : uOnHE M (direction i) ⟨y, hy⟩ ∈ EE M := by
      fin_cases i
      · exact Submodule.mem_sup_left ⟨⟨y, hy⟩, rfl⟩
      · exact Submodule.mem_sup_right ⟨⟨y, hy⟩, rfl⟩
    exact hmem
  have hZ (y₁ y₂ : V) (h₁ : y₁ ∈ H M) (h₂ : y₂ ∈ H M) :
      cVec M 1 * y₁ + cVec M 2 * y₂ ∈ ZH M :=
    Submodule.add_mem_sup ⟨y₁, h₁, rfl⟩ ⟨y₂, h₂, rfl⟩
  set x : Fin 6 → H M := (p.1 : Fin 6 → H M) with hxdef
  set f := p.2 with hfdef
  have hx (b : Fin 6) : psi M (x b) = 0 := ((mem_K2E M).mp hK).1 b
  obtain ⟨E1, E2, E3⟩ := rows_of_mem M p hΔ
  rw [← hxdef, ← hfdef] at E1 E2 E3
  have P1 := congrArg ψ E1
  have P2 := congrArg ψ E2
  have P3 := congrArg ψ E3
  simp only [map_add, map_sub, map_neg] at P1 P2 P3
  rw [h11 _ (hf 0), h12 _ (hf 1), h0 _ (hx 0), h11 _ (hx 1), h12 _ (hx 2)] at P1
  rw [h0 _ (hf 0), h12 _ (hf 2), h11 _ (hx 3), h12 _ (hx 4)] at P2
  rw [h0 _ (hf 1), h11 _ (hf 2), h12 _ (hx 5)] at P3
  have hxH (b : Fin 6) : (x b : V) ∈ H M := (x b).2
  have hfH (b : Fin 3) : (f b : V) ∈ H M := (f b).2
  rw [rowsLHS_apply, ← hxdef, ← hfdef]
  fin_cases i
  · refine ⟨?_, hZ _ _ ((H M).sub_mem (hxH 1) (hfH 0)) ((H M).sub_mem (hxH 2) (hfH 1))⟩
    have e : cVec M 1 * ((x 1 : V) - (f 0 : V)) + cVec M 2 * ((x 2 : V) - (f 1 : V)) =
        onSet (Om M) (uOnH M (direction 0) (x 1)) +
          onSet (Om M) (uOnH M (direction 1) (x 2)) -
          onSet (Om M) (uOnH M (direction 0) (f 0)) -
          onSet (Om M) (uOnH M (direction 1) (f 1)) := by
      linear_combination P1
    rw [e]
    exact (EEOm M).sub_mem ((EEOm M).sub_mem ((EEOm M).add_mem (huEE 0 _ (hx 1))
      (huEE 1 _ (hx 2))) (huEE 0 _ (hf 0))) (huEE 1 _ (hf 1))
  · refine ⟨?_, hZ _ _ (hxH 3) ((H M).sub_mem (hxH 4) (hfH 2))⟩
    have e : cVec M 1 * (x 3 : V) + cVec M 2 * ((x 4 : V) - (f 2 : V)) =
        onSet (Om M) (uOnH M (direction 0) (x 3)) +
          onSet (Om M) (uOnH M (direction 1) (x 4)) -
          onSet (Om M) (uOnH M (direction 1) (f 2)) := by
      linear_combination P2
    rw [e]
    exact (EEOm M).sub_mem ((EEOm M).add_mem (huEE 0 _ (hx 3)) (huEE 1 _ (hx 4)))
      (huEE 1 _ (hf 2))
  · refine ⟨?_, hZ _ _ (hfH 2) (hxH 5)⟩
    have e : cVec M 1 * (f 2 : V) + cVec M 2 * (x 5 : V) =
        onSet (Om M) (uOnH M (direction 1) (x 5)) +
          onSet (Om M) (uOnH M (direction 0) (f 2)) := by
      linear_combination P3
    rw [e]
    exact (EEOm M).add_mem (huEE 1 _ (hx 5)) (huEE 0 _ (hf 2))

/-- (15): the three left sides determine `(x, f)`. -/
theorem rows_injective (hs : Scaled M) (p : Xpair M)
    (hΔ : deltaH M p.2 = jSyz M p.1) (h0 : rowsLHS M p = 0) : p = 0 := by
  set x : Fin 6 → H M := (p.1 : Fin 6 → H M) with hxdef
  set f := p.2 with hfdef
  obtain ⟨E1, E2, E3⟩ := rows_of_mem M p hΔ
  rw [← hxdef, ← hfdef] at E1 E2 E3
  rw [rowsLHS_apply, ← hxdef, ← hfdef] at h0
  have P1 := congrFun h0 0
  have P2 := congrFun h0 1
  have P3 := congrFun h0 2
  simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons,
    Matrix.tail_cons, Pi.zero_apply] at P1 P2 P3
  have hxH (b : Fin 6) : (x b : V) ∈ H M := (x b).2
  have hfH (b : Fin 3) : (f b : V) ∈ H M := (f b).2
  obtain ⟨hf2, hx5⟩ := c_comb_injective M hs (hfH 2) (hxH 5) P3
  obtain ⟨hx3, hx4f⟩ := c_comb_injective M hs (hxH 3) ((H M).sub_mem (hxH 4) (hfH 2)) P2
  obtain ⟨hx1f, hx2f⟩ := c_comb_injective M hs ((H M).sub_mem (hxH 1) (hfH 0))
    ((H M).sub_mem (hxH 2) (hfH 1)) P1
  have hx4 : (x 4 : V) = 0 := by linear_combination hx4f + hf2
  have hf0 : (f 0 : V) = 0 := by
    linear_combination -E2 + aVec M 2 * hf2 - aVec M 1 * hx3 - aVec M 2 * hx4
  have hf1 : (f 1 : V) = 0 := by linear_combination -E3 - aVec M 1 * hf2 - aVec M 2 * hx5
  have hx1 : (x 1 : V) = 0 := by linear_combination hx1f + hf0
  have hx2 : (x 2 : V) = 0 := by linear_combination hx2f + hf1
  have hx0 : (x 0 : V) = 0 := by
    linear_combination -E1 + aVec M 1 * hf0 + aVec M 2 * hf1 - aVec M 1 * hx1 - aVec M 2 * hx2
  have hxz : x = 0 := by
    funext b
    apply Subtype.ext
    fin_cases b
    · exact hx0
    · exact hx1
    · exact hx2
    · exact hx3
    · exact hx4
    · exact hx5
  have hfz : f = 0 := by
    funext b
    apply Subtype.ext
    fin_cases b
    · exact hf0
    · exact hf1
    · exact hf2
  exact Prod.ext hxz hfz

/-- `Mzero` embeds into `((EE|_Ω) ∩ Z_H)³`. -/
theorem finrank_Mzero_le (hs : Scaled M) : finrank K (Mzero M) ≤ 3 * eta M := by
  have hf (p : Mzero M) (i : Fin 3) : psi M ((p : Xpair M).2 i) = 0 := by
    have := congrFun (LinearMap.mem_ker.mp (Submodule.mem_inf.mp p.2).2) i
    simpa [psiCube, Subtype.ext_iff] using this
  have hM (p : Mzero M) := (mem_Mspace M).mp (Submodule.mem_inf.mp p.2).1
  let Λ : Mzero M →ₗ[K] (Fin 3 → ↥(EEOm M ⊓ ZH M)) :=
    LinearMap.pi fun i => LinearMap.codRestrict (EEOm M ⊓ ZH M)
      ((LinearMap.proj i).comp ((rowsLHS M).comp (Mzero M).subtype))
      (fun p => rows_mem M hs _ (hM p).1 (hM p).2 (hf p) i)
  have hinj : Function.Injective Λ := by
    intro p q hpq
    have hrow : rowsLHS M ((p - q : Mzero M) : Xpair M) = 0 := by
      rw [Submodule.coe_sub, map_sub]
      funext i
      have := congrArg Subtype.val (congrFun hpq i)
      change rowsLHS M (p : Xpair M) i = rowsLHS M (q : Xpair M) i at this
      simp [this]
    have := rows_injective M hs _ (hM (p - q)).2 hrow
    exact sub_eq_zero.mp (Subtype.ext this)
  have := LinearMap.finrank_le_finrank_of_injective hinj
  rw [Module.finrank_pi_fintype] at this
  simpa [eta] using this

/-- The kernel count (16): `dim K₂(E) ≤ h* + 3B + 3η − s`, over every field. -/
theorem kernel_count (hs : Scaled M) :
    (finrank K (K2E M) : ℤ) ≤ hStar M + 3 * bE M + 3 * eta M - s M := by
  have h1 := finrank_Mspace_ge M hs
  have h2 := finrank_Mspace_le M
  have h3 := finrank_Mzero_le M hs
  omega

/-- `dim E = n − B`. -/
theorem finrank_HE_add_bE : finrank K (HE M) + bE M = finrank K (H M) := by
  have := LinearMap.finrank_range_add_finrank_ker (psi M)
  unfold bE HE
  omega

/-- `E⁶ ≅ (Fin 6 → E)`. -/
def epowEquiv : Epow M ≃ₗ[K] (Fin 6 → HE M) where
  toFun x b := ⟨(x : Fin 6 → H M) b, (mem_Epow M).mp x.2 b⟩
  invFun y := ⟨fun b => (y b : H M), (mem_Epow M).mpr fun b => (y b).2⟩
  map_add' _ _ := rfl
  map_smul' _ _ := rfl
  left_inv _ := rfl
  right_inv _ := rfl

theorem finrank_Epow : finrank K (Epow M) = 6 * finrank K (HE M) := by
  have : Module.Free K (HE M) := Module.Free.of_divisionRing K (HE M)
  rw [(epowEquiv M).finrank_eq, Module.finrank_pi_fintype]
  simp

/-- The second form of (16): `6(n − B) ≤ dim HP₂ + h* + 3B + 3η − s`. -/
theorem six_n_sub_B_le (hs : Scaled M) :
    6 * (n M - bE M) ≤ (finrank K (HP2 M) : ℤ) + hStar M + 3 * bE M + 3 * eta M - s M := by
  have hk := kernel_count M hs
  have hrn := finrank_inf_ker_add (Epow M) (quadraticEval M (H M).subtype)
  have hrange : (Epow M).map (quadraticEval M (H M).subtype) ≤ HP2 M :=
    LinearMap.map_le_range
  have hr := Submodule.finrank_mono hrange
  change _ + finrank K (K2E M) = _ at hrn
  have hE := finrank_HE_add_bE M
  have hP := finrank_Epow M
  unfold n
  omega

/-- Support lemma L2, first part (`chatgpt-c16.md`, §0): in characteristic 2 the two
squares `c₁²h`, `c₂²h` of a nonzero `h ∈ H` are linearly independent. -/
theorem sq_minors_independent [CharP K 2] (hs : Scaled M) {h : V} (hH : h ∈ H M) (h0 : h ≠ 0) :
    LinearIndependent K ![cVec M 1 * cVec M 1 * h, cVec M 2 * cVec M 2 * h] := by
  have hf : LinearIndependent K ![cVec M 1 * h, cVec M 2 * h] := by
    refine LinearIndependent.pair_iff.mpr fun a b hab => ?_
    have hc : cVec M 1 * (a • h) + cVec M 2 * (b • h) = 0 := by
      rw [mul_smul_comm, mul_smul_comm]
      exact hab
    obtain ⟨h1, h2⟩ := c_comb_injective M hs ((H M).smul_mem _ hH) ((H M).smul_mem _ hH) hc
    exact ⟨(smul_eq_zero.mp h1).resolve_right h0, (smul_eq_zero.mp h2).resolve_right h0⟩
  refine LinearIndependent.pair_iff.mpr fun a b hab => ?_
  have hq := pow_columns_independent 2 ![cVec M 1 * h, cVec M 2 * h] hf ![a, b] fun t => by
    have := congrFun hab t
    simp only [Pi.add_apply, Pi.smul_apply, Pi.mul_apply, smul_eq_mul, Pi.zero_apply] at this
    simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one,
      Pi.mul_apply]
    linear_combination h t * this
  exact ⟨congrFun hq 0, congrFun hq 1⟩

/-- The row identity behind (20) (`chatgpt-c16.md`, §3.1): for a row `v ∈ E³` and `t ∈ Ω`,
`π(Σ a_k v_k) + Σ b_k v_k = u₁(v₁) + u₂(v₂)` at `t`, where `π` is extended by any linear `g`. -/
theorem row_identity (hs : Scaled M) {g : V →ₗ[K] V}
    (hg : ∀ (v : V) (hv : v ∈ J M), g v = piJ M ⟨v, hv⟩) (v : Fin 3 → H M)
    (hv : ∀ k, psi M (v k) = 0) {t : Fin r} (ht : t ∈ Om M) :
    g (∑ k, aVec M k * (v k : V)) t + ∑ k, bVec M k t * (v k : V) t =
      uOnH M (direction 0) (v 1) t + uOnH M (direction 1) (v 2) t := by
  let ψ := psiAmb M g
  have hE1 (i : Fin 2) (y : H M) (hy : psi M y = 0) :
      ψ (aVec M i.succ * (y : V)) =
        onSet (Om M) (uOnH M (direction i) y) - cVec M i.succ * y := by
    have := psiAmb_lift M hs hg (direction i) y
    rw [lVec_direction', cLam_direction', hy, mul_zero, zero_add] at this
    exact this
  have h0 : ψ (v 0 : V) = 0 := by
    change psiAmb M g ((⟨(v 0 : V), (v 0).2⟩ : H M) : V) = 0
    rw [psiAmb_H M hg]
    exact hv 0
  have hsum : ψ (∑ k, aVec M k * (v k : V)) =
      onSet (Om M) (uOnH M (direction 0) (v 1)) - cVec M 1 * (v 1 : V) +
        (onSet (Om M) (uOnH M (direction 1) (v 2)) - cVec M 2 * (v 2 : V)) := by
    rw [Fin.sum_univ_three, decomp_aVec_zero M hs, one_mul, map_add, map_add, h0, zero_add]
    have e1 : ψ (aVec M 1 * (v 1 : V)) = _ := hE1 0 (v 1) (hv 1)
    have e2 : ψ (aVec M 2 * (v 2 : V)) = _ := hE1 1 (v 2) (hv 2)
    rw [e1, e2]
    rfl
  have hl := congrFun hsum t
  simp only [ψ, psiAmb, LinearMap.comp_apply, LinearMap.add_apply, LinearMap.mulLeft_apply,
    onSet_apply, ht, ite_true, Pi.add_apply, Pi.mul_apply, Pi.sub_apply] at hl
  simp only [Fin.sum_univ_three, Finset.sum_apply, Pi.mul_apply, decomp_aVec_zero M hs,
    Pi.one_apply, one_mul] at hl ⊢
  simp only [cVec, Pi.sub_apply, Pi.mul_apply] at hl
  linear_combination hl

/-- The triangle coupling (20) of `chatgpt-c16.md`, on `Ω` and in every characteristic. Let
`T` be a `3 × 3` matrix with entries in `E`, `j = T a`, `j_∇ = (T + Tᵀ) a`, and
`e_i = u₁(T_{i1}) + u₂(T_{i2})`. Then at every `t ∈ Ω`
`Σ a_i e_i = (Σ a_i π(j_i) − Θ(j)) + Θ(j_∇)`, the bracket being the first Brent error of `j`.
The identity holds for every matrix with entries in `E`; the upper triangular form of the
prose is not needed. -/
theorem triangle_coupling (hs : Scaled M) {g : V →ₗ[K] V}
    (hg : ∀ (v : V) (hv : v ∈ J M), g v = piJ M ⟨v, hv⟩) (T : Fin 3 → Fin 3 → H M)
    (hT : ∀ i k, psi M (T i k) = 0) {t : Fin r} (ht : t ∈ Om M) :
    ∑ i, aVec M i t *
        (uOnH M (direction 0) (T i 1) t + uOnH M (direction 1) (T i 2) t) =
      (∑ i, aVec M i t * g (∑ k, aVec M k * (T i k : V)) t -
          Theta M (fun i => ∑ k, aVec M k * (T i k : V)) t) +
        Theta M (fun i => ∑ k, aVec M k * ((T i k : V) + (T k i : V))) t := by
  have hrow (i : Fin 3) := row_identity M hs hg (T i) (hT i) ht
  simp only [Theta_apply, Finset.sum_apply, Pi.mul_apply, Pi.add_apply]
  rw [Finset.sum_congr rfl fun i _ => by rw [← hrow i]]
  simp only [Fin.sum_univ_three]
  ring

/-- `K₂(E)` of Paket 3 (on `E⁶`) and `K2E` (inside `H⁶`) are the same space. -/
def k2Equiv : K2 M ≃ₗ[K] K2E M :=
  { toFun := fun x => ⟨fun b => ((x : Fin 6 → HE M) b : H M), (mem_K2E M).mpr
      ⟨fun b => ((x : Fin 6 → HE M) b).2, by
        have := x.2
        change quadraticEval M (heInAmbient M) (x : Fin 6 → HE M) = 0 at this
        simpa [quadraticEval, Fin.sum_univ_six, quadWeight, heInAmbient, mul_assoc] using this⟩⟩
    invFun := fun y => ⟨fun b => ⟨(y : Fin 6 → H M) b, ((mem_K2E M).mp y.2).1 b⟩, by
        have := ((mem_K2E M).mp y.2).2
        change quadraticEval M (heInAmbient M) _ = 0
        simpa [quadraticEval, Fin.sum_univ_six, quadWeight, heInAmbient, mul_assoc] using this⟩
    map_add' := fun _ _ => rfl
    map_smul' := fun _ _ => rfl
    left_inv := fun _ => rfl
    right_inv := fun _ => rfl }

theorem finrank_K2_eq : finrank K (K2 M) = finrank K (K2E M) := (k2Equiv M).finrank_eq

/-- The kernel count (16) for `K₂(E)` as defined in Paket 3. -/
theorem kernel_count_K2 (hs : Scaled M) :
    (finrank K (K2 M) : ℤ) ≤ hStar M + 3 * bE M + 3 * eta M - s M := by
  rw [finrank_K2_eq]
  exact kernel_count M hs

/-- For `j ∈ J³₀` the bracket of (20) is the first Brent error `u_Brent(j)`. -/
theorem brentU_eq_ext {g : V →ₗ[K] V} (hg : ∀ (v : V) (hv : v ∈ J M), g v = piJ M ⟨v, hv⟩)
    (j : J30 M) :
    brentU M j = ∑ i, aVec M i * g ((j : Fin 3 → V) i) - Theta M j := by
  simp only [brentU, LinearMap.sub_apply, LinearMap.sum_apply,
    LinearMap.comp_apply, LinearMap.mulLeft_apply, LinearMap.domRestrict_apply]
  congr 1
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [hg _ (((mem_J30 M).mp j.2).1 i)]
  rfl

/-- Support lemma L3, first part (`chatgpt-c16.md`, §0): under `FiberProp`, two points of `Ω`
with the same `a`-point carry the same `b_i`. -/
theorem fiber_b_const (hF : FiberProp M) {t t' : Fin r} (ht : t ∈ Om M)
    (h1 : aVec M 1 t = aVec M 1 t') (h2 : aVec M 2 t = aVec M 2 t') (i : Fin 3) :
    bVec M i t = bVec M i t' := by
  by_cases htt : t = t'
  · rw [htt]
  have hap : aPoint M t = aPoint M t' := by
    funext j
    fin_cases j
    · exact h1
    · exact h2
  rcases hF t t' htt hap with he | ⟨hr, -⟩
  · simp only [bVec, he]
  · have h2r := satzG_mem_Om.mp ht
    omega

/-- Support lemma L3, second part: if a direction `a_λ` separates the `a`-points of `Ω`, a
vector `f` supported on `Ω` with `a_λ f = c f` has `b_i f = d f` for a constant `d`. -/
theorem fiber_b_mul (hF : FiberProp M) {lam : Fin 2 → K}
    (hsep : ∀ t ∈ Om M, ∀ t' ∈ Om M, lVec M lam t = lVec M lam t' →
      aVec M 1 t = aVec M 1 t' ∧ aVec M 2 t = aVec M 2 t')
    {f : V} (hfΩ : ∀ t, t ∉ Om M → f t = 0) {c : K} (hf : lVec M lam * f = c • f) (i : Fin 3) :
    ∃ d : K, bVec M i * f = d • f := by
  by_cases h0 : f = 0
  · exact ⟨0, by rw [h0, mul_zero, smul_zero]⟩
  obtain ⟨t₀, ht₀⟩ : ∃ t, f t ≠ 0 := by
    by_contra hc
    push Not at hc
    exact h0 (funext hc)
  have hOm (t : Fin r) (ht : f t ≠ 0) : t ∈ Om M := by
    by_contra hc
    exact ht (hfΩ t hc)
  have hl (t : Fin r) (ht : f t ≠ 0) : lVec M lam t = c := by
    have := congrFun hf t
    simp only [Pi.mul_apply, Pi.smul_apply, smul_eq_mul] at this
    exact mul_right_cancel₀ ht this
  refine ⟨bVec M i t₀, funext fun t => ?_⟩
  simp only [Pi.mul_apply, Pi.smul_apply, smul_eq_mul]
  by_cases ht : f t = 0
  · rw [ht, mul_zero, mul_zero]
  · obtain ⟨e1, e2⟩ := hsep t (hOm t ht) t₀ (hOm t₀ ht₀) (by rw [hl t ht, hl t₀ ht₀])
    rw [fiber_b_const M hF (hOm t ht) e1 e2 i]

/-! ### The quantities of (20)–(22) -/

/-- `A = S ∩ L₀`. -/
def Asp : Submodule K V := subP1 M (J M) ⊓ L0 M

/-- `u = dim U`, `U = K′ ∩ K^Ω`. -/
def uDim : ℕ := finrank K (R328.Usp M)

/-- `a_U = dim (A ∩ U)`. -/
def aU : ℕ := finrank K ↥(Asp M ⊓ R328.Usp M)

/-- `{f ∈ U : b₀f ∈ U}`. -/
def bInv : Submodule K V :=
  R328.Usp M ⊓ (R328.Usp M).comap (LinearMap.mulLeft K (bVec M 0))

/-- `a_b = dim {f ∈ U : b₀f ∈ U}`. -/
def aB : ℕ := finrank K (bInv M)

/-- `q = dim P(K^Ω)`, `P : V → V/C`. -/
def qDim : ℕ := finrank K ((KOn (Om M)).map (Kpp M).mkQ)

/-- `K′_Y`, `C_Y`: the restrictions of `K′` and `C` to `Y`. -/
def KpY : Submodule K V := (Kprime M).map (onSet (Yset M))

def CY : Submodule K V := (Kpp M).map (onSet (Yset M))

/-- `M_Y = {f ∈ K′_Y : b₀f ∈ C_Y}` of (20), and `ℓ = dim M_Y`. -/
def MY : Submodule K V := KpY M ⊓ (CY M).comap (LinearMap.mulLeft K (bVec M 0))

def ell : ℕ := finrank K (MY M)

/-- `a_U ≤ u`. -/
theorem aU_le_uDim : aU M ≤ uDim M := Submodule.finrank_mono inf_le_right

/-- `a_U ≤ d`, directly from `A ∩ U ⊆ A`. -/
theorem aU_le_d (hs : Scaled M) : (aU M : ℤ) ≤ d M := by
  have h1 : aU M ≤ finrank K (Asp M) := Submodule.finrank_mono inf_le_left
  have h2 : (finrank K (Asp M) : ℤ) = d M := finrank_S_inf_L0 M hs
  omega

/-- `u ≤ dim (U ∩ L₀) + q`: the map `f ↦ P(b₀f)` on `U` lands in `P(K^Ω)`, and its kernel
on `U` is `U ∩ L₀`. -/
theorem uDim_le_inf_L0_add_q : uDim M ≤ finrank K ↥(R328.Usp M ⊓ L0 M) + qDim M := by
  let φ : V →ₗ[K] V ⧸ Kpp M := (Kpp M).mkQ ∘ₗ LinearMap.mulLeft K (bVec M 0)
  have hr := YangN3Teil3.finrank_map_add_finrank_inf_ker φ (R328.Usp M)
  have hmap : (R328.Usp M).map φ ≤ (KOn (Om M)).map (Kpp M).mkQ := by
    rintro _ ⟨x, hx, rfl⟩
    refine ⟨bVec M 0 * x, ?_, rfl⟩
    have hx' := (mem_KOn).mp (Submodule.mem_inf.mp hx).2
    exact (mem_KOn).mpr fun t ht => by simp [hx' t ht]
  have hker : R328.Usp M ⊓ LinearMap.ker φ ≤ R328.Usp M ⊓ L0 M := by
    rintro x ⟨hx, hk⟩
    refine ⟨hx, (Submodule.mem_inf.mp hx).1, ?_⟩
    have : (Kpp M).mkQ (bVec M 0 * x) = 0 := hk
    show bVec M 0 * x ∈ Kpp M
    exact (Submodule.Quotient.mk_eq_zero (Kpp M)).mp this
  have h1 := Submodule.finrank_mono hmap
  have h2 := Submodule.finrank_mono hker
  unfold uDim qDim
  omega

/-- With `g = 0` the space `S` is all of `K′`. -/
theorem S_eq_Kprime (hs : Scaled M) (hg : g M = 0) : subP1 M (J M) = Kprime M := by
  have hle : subP1 M (J M) ≤ Kprime M := (syzygy_dimension M hs).1
  have hdim : finrank K (subP1 M (J M)) = finrank K (Kprime M) := by
    have : g M = (finrank K (Kprime M) : ℤ) - finrank K (subP1 M (J M)) := rfl
    omega
  exact Submodule.eq_of_le_of_finrank_eq hle hdim

/-- With `g = 0`: `U ∩ L₀ = A ∩ U`. -/
theorem Usp_inf_L0_le (hs : Scaled M) (hg : g M = 0) :
    R328.Usp M ⊓ L0 M ≤ Asp M ⊓ R328.Usp M := by
  rintro x ⟨hx, hL⟩
  refine ⟨⟨?_, hL⟩, hx⟩
  rw [S_eq_Kprime M hs hg]
  exact (Submodule.mem_inf.mp hx).1

/-- (21) with `g = 0`: `u − a_U ≤ q`. -/
theorem uDim_le_aU_add_q (hs : Scaled M) (hg : g M = 0) : uDim M ≤ aU M + qDim M := by
  have h1 := uDim_le_inf_L0_add_q M
  have h2 := Submodule.finrank_mono (Usp_inf_L0_le M hs hg)
  unfold aU
  omega

/-- (21) with `g = 0`: `u ≤ d + q`. -/
theorem uDim_le_d_add_q (hs : Scaled M) (hg : g M = 0) : (uDim M : ℤ) ≤ d M + qDim M := by
  have h1 := uDim_le_aU_add_q M hs hg
  have h2 := aU_le_d M hs
  omega

/-- (21) with `g = 0`: `a_b ≤ a_U`. -/
theorem aB_le_aU (hs : Scaled M) (hg : g M = 0) : aB M ≤ aU M := by
  have hle : bInv M ≤ R328.Usp M ⊓ L0 M := by
    rintro x ⟨hx, hb⟩
    have hb' : bVec M 0 * x ∈ R328.Usp M := hb
    refine ⟨hx, (Submodule.mem_inf.mp hx).1, ?_⟩
    exact decomp_Kprime_le_Kpp M (Submodule.mem_inf.mp hb').1
  exact (Submodule.finrank_mono hle).trans (Submodule.finrank_mono (Usp_inf_L0_le M hs hg))

/-- (22): `dim (U + b₀U) + a_b = 2u`. -/
theorem finrank_U_sup_bU :
    finrank K ↥(R328.Usp M ⊔ (R328.Usp M).map (LinearMap.mulLeft K (bVec M 0))) + aB M =
      2 * uDim M := by
  set U := R328.Usp M with hU
  let φ : V →ₗ[K] V ⧸ U := U.mkQ ∘ₗ LinearMap.mulLeft K (bVec M 0)
  have hr := YangN3Teil3.finrank_map_add_finrank_inf_ker φ U
  have hk : U ⊓ LinearMap.ker φ = bInv M := by
    ext x
    simp only [Submodule.mem_inf, LinearMap.mem_ker, bInv, Submodule.mem_comap, φ,
      LinearMap.comp_apply, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero,
      LinearMap.mulLeft_apply, hU]
  have hp := YangN3Teil3.finrank_map_mkQ_add
    (U ⊔ U.map (LinearMap.mulLeft K (bVec M 0))) U le_sup_left
  rw [Submodule.map_sup] at hp
  have hzero : U.map U.mkQ = ⊥ := by simp
  rw [hzero, bot_sup_eq, ← Submodule.map_comp] at hp
  change finrank K (U.map φ) + _ = _ at hp
  rw [hk] at hr
  unfold aB uDim
  rw [← hU]
  omega

/-- The global Brent sum `V = C + b₀K′`. -/
theorem brent_sum_top (hs : Scaled M) :
    Kpp M ⊔ (Kprime M).map (LinearMap.mulLeft K (bVec M 0)) = ⊤ := by
  rw [eq_top_iff, ← decomp_Kprime_sup_span M]
  refine sup_le (decomp_Kprime_le_Kpp M |>.trans le_sup_left) ?_
  rw [Submodule.span_le]
  rintro _ ⟨⟨i, k⟩, rfl⟩
  have hb : bVec M 0 * (aVec M i * qVec M k) ∈
      (Kprime M).map (LinearMap.mulLeft K (bVec M 0)) :=
    ⟨_, aVec_mul_mem_Kprime M i (Submodule.subset_span ⟨k, rfl⟩), rfl⟩
  have h0 := decomp_mul_mem_Kpp M hs i (decomp_C M 0 k)
  have hi := decomp_Kprime_le_Kpp M (decomp_C M i k)
  have ha0 := decomp_aVec_zero M hs
  have heq : bVec M i * qVec M k =
      (aVec M i * (aVec M 0 * pVec M k - bVec M 0 * qVec M k) -
        (aVec M i * pVec M k - bVec M i * qVec M k)) +
        bVec M 0 * (aVec M i * qVec M k) := by
    rw [ha0]
    ring
  show bVec M i * qVec M k ∈ _
  rw [heq]
  exact Submodule.add_mem_sup (Submodule.sub_mem _ h0 hi) hb

/-- For `X` with `X ⊓ (Ω-supported) ` the kernel of the restriction to `Y` is the part
supported on `Ω`. -/
theorem inf_ker_onSet_Y (hs : Scaled M) (X : Submodule K V) :
    X ⊓ LinearMap.ker (onSet (Yset M)) = X ⊓ KOn (Om M) := by
  ext x
  simp only [Submodule.mem_inf, LinearMap.mem_ker, mem_KOn]
  refine and_congr_right fun _ => ⟨fun h t ht => ?_, fun h => funext fun t => ?_⟩
  · rcases R328.fas_mem_Y_or_Om M hs t with hY | hO
    · have := congrFun h t
      simpa [onSet_apply, hY] using this
    · exact absurd hO ht
  · rw [onSet_apply]
    split_ifs with hY
    · exact h t fun hO => R328.fas_not_mem_Y_of_Om M hO hY
    · rfl

theorem onSet_mul (X : Finset (Fin r)) (b v : V) :
    onSet X (b * v) = b * onSet X v := by
  funext t
  simp only [onSet_apply, Pi.mul_apply]
  split_ifs <;> simp

/-- (20): `ℓ = g + d + q − u`. -/
theorem ell_eq (hs : Scaled M) :
    (ell M : ℤ) = g M + d M + qDim M - uDim M := by
  classical
  set ρY := onSet (K := K) (Yset M) with hρ
  set Cy := CY M
  set Ky := KpY M
  set bK := Ky.map (LinearMap.mulLeft K (bVec M 0))
  -- the Brent sum restricted to `Y`
  have htop : Cy ⊔ bK = LinearMap.range ρY := by
    apply le_antisymm
    · refine sup_le ?_ ?_
      · rintro _ ⟨x, -, rfl⟩
        exact ⟨x, rfl⟩
      · rintro _ ⟨_, ⟨x, -, rfl⟩, rfl⟩
        exact ⟨bVec M 0 * x, by simp [hρ, onSet_mul]⟩
    · rintro _ ⟨v, rfl⟩
      have hv : v ∈ Kpp M ⊔ (Kprime M).map (LinearMap.mulLeft K (bVec M 0)) := by
        rw [brent_sum_top M hs]; trivial
      obtain ⟨c, hc, _, ⟨y, hy, rfl⟩, rfl⟩ := Submodule.mem_sup.mp hv
      rw [map_add]
      refine Submodule.add_mem_sup ⟨c, hc, rfl⟩ ⟨ρY y, ⟨y, hy, rfl⟩, ?_⟩
      simp [hρ, onSet_mul]
  -- rank–nullity for `f ↦ b₀f + C_Y` on `K′_Y`
  let φ : V →ₗ[K] V ⧸ Cy := Cy.mkQ ∘ₗ LinearMap.mulLeft K (bVec M 0)
  have hr := YangN3Teil3.finrank_map_add_finrank_inf_ker φ Ky
  have hk : Ky ⊓ LinearMap.ker φ = MY M := by
    ext x
    simp only [Submodule.mem_inf, LinearMap.mem_ker, MY, Submodule.mem_comap, φ,
      LinearMap.comp_apply, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero,
      LinearMap.mulLeft_apply]
    rfl
  have hp := YangN3Teil3.finrank_map_mkQ_add (Cy ⊔ bK) Cy le_sup_left
  rw [Submodule.map_sup] at hp
  have hzero : Cy.map Cy.mkQ = ⊥ := by simp
  rw [hzero, bot_sup_eq, ← Submodule.map_comp] at hp
  change finrank K (Ky.map φ) + _ = _ at hp
  rw [htop] at hp
  have hrange : finrank K (LinearMap.range ρY) = (Yset M).card := by
    have : LinearMap.range ρY = KOn (Yset M) := by
      apply le_antisymm
      · rintro _ ⟨v, rfl⟩
        exact mem_KOn.mpr fun t ht => by simp [hρ, onSet_apply, ht]
      · intro v hv
        refine ⟨v, funext fun t => ?_⟩
        simp only [hρ, onSet_apply]
        split_ifs with ht
        · rfl
        · exact (mem_KOn.mp hv t ht).symm
    rw [this, finrank_KOn]
  -- `dim K′_Y = dim K′ − u` and `dim C_Y = dim C − dim (C ∩ K^Ω)`
  have hK := YangN3Teil3.finrank_map_add_finrank_inf_ker ρY (Kprime M)
  have hC := YangN3Teil3.finrank_map_add_finrank_inf_ker ρY (Kpp M)
  rw [inf_ker_onSet_Y M hs] at hK hC
  have hq := YangN3Teil3.finrank_map_add_finrank_inf_ker (Kpp M).mkQ (KOn (K := K) (Om M))
  rw [Submodule.ker_mkQ, finrank_KOn] at hq
  have hqC : KOn (K := K) (Om M) ⊓ Kpp M = Kpp M ⊓ KOn (Om M) := inf_comm _ _
  rw [hqC] at hq
  -- the cardinalities of `Y` and `Ω`
  have hcard : (Yset M).card + (Om M).card = r := by
    have hdisj : Disjoint (Yset M) (Om M) := Finset.disjoint_left.mpr fun t hY hO =>
      R328.fas_not_mem_Y_of_Om M hO hY
    have hunion : Yset M ∪ Om M = Finset.univ := Finset.eq_univ_of_forall fun t =>
      Finset.mem_union.mpr (R328.fas_mem_Y_or_Om M hs t)
    rw [← Finset.card_union_of_disjoint hdisj, hunion, Finset.card_univ, Fintype.card_fin]
  -- global dimensions
  have hK3 := decomp_finrank_Kprime M
  have hsyz := (syzygy_dimension M hs).2
  have hgdef : g M = (finrank K (Kprime M) : ℤ) - finrank K (subP1 M (J M)) := rfl
  have hddef : d M = (finrank K (Kpp M) : ℤ) - finrank K (Kprime M) - finrank K (J30 M) := rfl
  have hKy : finrank K Ky = finrank K ((Kprime M).map ρY) := rfl
  have hCy : finrank K Cy = finrank K ((Kpp M).map ρY) := rfl
  have e1 : ell M = finrank K ↥(Ky ⊓ LinearMap.ker φ) := by rw [hk]; rfl
  have e2 : uDim M = finrank K ↥(Kprime M ⊓ KOn (Om M)) := rfl
  have e3 : qDim M = finrank K ↥((KOn (K := K) (Om M)).map (Kpp M).mkQ) := rfl
  rw [e1, e2, e3]
  omega

/-- The Brent pair of a syzygy: both errors lie in `K′`, and `b₀u − q` vanishes on `Y`. -/
theorem brent_pair_facts (hs : Scaled M) (j : J30 M) :
    brentU M j ∈ Kprime M ∧ brentQ M j ∈ Kprime M ∧
      onSet (Yset M) (bVec M 0 * brentU M j - brentQ M j) = 0 := by
  obtain ⟨h12, h3⟩ := Submodule.mem_inf.mp (brent_pair_mem M hs j)
  obtain ⟨h1, h2⟩ := Submodule.mem_prod.mp h12
  refine ⟨h1, h2, ?_⟩
  have h3' := LinearMap.mem_ker.mp h3
  rwa [LinearMap.comp_apply, R328.Gmap_apply] at h3'

/-- Every first Brent error, restricted to `Y`, lies in `M_Y`. -/
theorem brentU_Y_mem (hs : Scaled M) (j : J30 M) : onSet (Yset M) (brentU M j) ∈ MY M := by
  obtain ⟨h1, h2, h3⟩ := brent_pair_facts M hs j
  refine Submodule.mem_inf.mpr ⟨⟨brentU M j, h1, rfl⟩, ?_⟩
  refine ⟨brentQ M j, decomp_Kprime_le_Kpp M h2, ?_⟩
  rw [map_sub, onSet_mul, sub_eq_zero] at h3
  simpa [LinearMap.mulLeft_apply] using h3.symm

theorem dirU_eq (hs : Scaled M) (l : Fin 2 → K) (h : HLambda M l) :
    directionalU M l h = -brentU M (directionSyzygy M l h) ∧
      directionalW M l h = -brentQ M (directionSyzygy M l h) := by
  have hf := directional_factor M hs l h
  exact ⟨by simpa [directionalF] using congrArg Prod.fst hf,
    by simpa [directionalF] using congrArg Prod.snd hf⟩

/-- `ε = rk u_λ`, `ν = rk (u_λ|_Y)`, `W_λ = w_λ(ker u_λ)`, `σ = dim W_λ`. -/
def epsL (l : Fin 2 → K) : ℕ := finrank K (LinearMap.range (directionalU M l))

def nuL (l : Fin 2 → K) : ℕ :=
  finrank K ((LinearMap.range (directionalU M l)).map (onSet (Yset M)))

def WLam (l : Fin 2 → K) : Submodule K V :=
  (LinearMap.ker (directionalU M l)).map (directionalW M l)

def sigL (l : Fin 2 → K) : ℕ := finrank K (WLam M l)

/-- (21): `ν ≤ ℓ`. -/
theorem nu_le_ell (hs : Scaled M) (l : Fin 2 → K) : nuL M l ≤ ell M := by
  apply Submodule.finrank_mono
  rintro _ ⟨_, ⟨h, rfl⟩, rfl⟩
  rw [(dirU_eq M hs l h).1, map_neg]
  exact (MY M).neg_mem (brentU_Y_mem M hs _)

/-- (21): `d − a_U ≤ ℓ`; the restriction of `A` to `Y` lies in `M_Y`. -/
theorem d_sub_aU_le_ell (hs : Scaled M) : d M ≤ (aU M : ℤ) + ell M := by
  have hmap : (Asp M).map (onSet (Yset M)) ≤ MY M := by
    rintro _ ⟨f, ⟨-, hK, hb⟩, rfl⟩
    refine Submodule.mem_inf.mpr ⟨⟨f, hK, rfl⟩, ?_⟩
    refine ⟨bVec M 0 * f, hb, ?_⟩
    simp [onSet_mul]
  have hr := YangN3Teil3.finrank_map_add_finrank_inf_ker (onSet (K := K) (Yset M)) (Asp M)
  rw [inf_ker_onSet_Y M hs] at hr
  have hle : Asp M ⊓ KOn (Om M) ≤ Asp M ⊓ R328.Usp M := by
    rintro x ⟨hA, hO⟩
    exact ⟨hA, (Submodule.mem_inf.mp (Submodule.mem_inf.mp hA).2).1, hO⟩
  have h1 := Submodule.finrank_mono hmap
  have h2 := Submodule.finrank_mono hle
  have h3 : (finrank K (Asp M) : ℤ) = d M := finrank_S_inf_L0 M hs
  unfold aU ell
  omega

/-- (21): `ε − ν ≤ u`. -/
theorem eps_le_nu_add_u (hs : Scaled M) (l : Fin 2 → K) : epsL M l ≤ nuL M l + uDim M := by
  have hr := YangN3Teil3.finrank_map_add_finrank_inf_ker (onSet (K := K) (Yset M))
    (LinearMap.range (directionalU M l))
  rw [inf_ker_onSet_Y M hs] at hr
  have hle : LinearMap.range (directionalU M l) ⊓ KOn (Om M) ≤ R328.Usp M := by
    rintro _ ⟨⟨h, rfl⟩, hO⟩
    refine ⟨?_, hO⟩
    rw [(dirU_eq M hs l h).1]
    exact (Kprime M).neg_mem (brent_pair_facts M hs _).1
  have h1 := Submodule.finrank_mono hle
  unfold epsL nuL uDim
  omega

/-- (21): `σ ≤ u`; `W_λ ⊆ U`. -/
theorem sig_le_u (hs : Scaled M) (l : Fin 2 → K) : sigL M l ≤ uDim M := by
  apply Submodule.finrank_mono
  rintro _ ⟨h, hk, rfl⟩
  have hu0 : directionalU M l h = 0 := hk
  obtain ⟨eu, ew⟩ := dirU_eq M hs l h
  obtain ⟨-, h2, h3⟩ := brent_pair_facts M hs (directionSyzygy M l h)
  have hb : brentU M (directionSyzygy M l h) = 0 := by
    have := eu.symm.trans hu0
    simpa using this
  have hY : onSet (Yset M) (directionalW M l h) = 0 := by
    rw [hb, mul_zero, zero_sub, map_neg, neg_eq_zero] at h3
    rw [ew, map_neg, h3, neg_zero]
  have hK : directionalW M l h ∈ Kprime M := by rw [ew]; exact (Kprime M).neg_mem h2
  have := (Submodule.ext_iff.mp (inf_ker_onSet_Y M hs (Kprime M)) _).mp ⟨hK, hY⟩
  exact this

theorem onSet_of_mem_KOn {X : Finset (Fin r)} {x : V} (hx : x ∈ KOn X) : onSet X x = x := by
  funext t
  rw [onSet_apply]
  split_ifs with ht
  · rfl
  · exact (mem_KOn.mp hx t ht).symm

/-- For `ν = 0` (no first error on `Y`), both directional errors of `h ∈ H` lie in `U`, and
`b₀u_λ(h) − w_λ(h) = c_λ ψ(h)`. -/
theorem pair_in_U (hs : Scaled M) (l : Fin 2 → K)
    (hν : ∀ h : H M, onSet (Yset M) (uOnH M l h) = 0) (h : H M) :
    uOnH M l h ∈ R328.Usp M ∧
      directionalW M l (Submodule.inclusion (f0N_le_HLambda M l) h) ∈ R328.Usp M ∧
      bVec M 0 * uOnH M l h - directionalW M l (Submodule.inclusion (f0N_le_HLambda M l) h) =
        cLam M l * psi M h := by
  set h' := Submodule.inclusion (f0N_le_HLambda M l) h
  have hu' : uOnH M l h = directionalU M l h' := rfl
  obtain ⟨eu, ew⟩ := dirU_eq M hs l h'
  obtain ⟨h1, h2, h3⟩ := brent_pair_facts M hs (directionSyzygy M l h')
  have hY := hν h
  have hKu : uOnH M l h ∈ Kprime M := by rw [hu', eu]; exact (Kprime M).neg_mem h1
  have hKw : directionalW M l h' ∈ Kprime M := by rw [ew]; exact (Kprime M).neg_mem h2
  have hU : uOnH M l h ∈ R328.Usp M :=
    (Submodule.ext_iff.mp (inf_ker_onSet_Y M hs (Kprime M)) _).mp ⟨hKu, hY⟩
  have hYw : onSet (Yset M) (directionalW M l h') = 0 := by
    have e : bVec M 0 * directionalU M l h' - directionalW M l h' =
        -(bVec M 0 * brentU M (directionSyzygy M l h') - brentQ M (directionSyzygy M l h')) := by
      rw [eu, ew]; ring
    have h3' : onSet (Yset M) (bVec M 0 * directionalU M l h' - directionalW M l h') = 0 := by
      rw [e, map_neg, h3, neg_zero]
    rw [map_sub, onSet_mul, ← hu', hY, mul_zero, zero_sub, neg_eq_zero] at h3'
    exact h3'
  have hW : directionalW M l h' ∈ R328.Usp M :=
    (Submodule.ext_iff.mp (inf_ker_onSet_Y M hs (Kprime M)) _).mp ⟨hKw, hYw⟩
  refine ⟨hU, hW, ?_⟩
  have hG := (directional_d2 M hs l h').2
  rw [R328.Gmap_apply] at hG
  change bVec M 0 * uOnH M l h - directionalW M l h' =
    cLam M l * (R328.piN M h + bVec M 0 * (h : V)) at hG
  have hsupp : bVec M 0 * uOnH M l h - directionalW M l h' ∈ KOn (Om M) := by
    refine (KOn (K := K) (Om M)).sub_mem ?_ (Submodule.mem_inf.mp hW).2
    exact mem_KOn.mpr fun t ht => by simp [(mem_KOn.mp (Submodule.mem_inf.mp hU).2) t ht]
  calc _ = onSet (Om M) (bVec M 0 * uOnH M l h - directionalW M l h') :=
        (onSet_of_mem_KOn hsupp).symm
    _ = _ := by rw [hG, onSet_mul]; rfl

/-- (22), first part: for `ν = 0` and `c_λ ≠ 0` on `Ω`, `B ≤ dim (U + b₀U)`. -/
theorem bE_le_U_sup_bU (hs : Scaled M) (l : Fin 2 → K) (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0)
    (hν : ∀ h : H M, onSet (Yset M) (uOnH M l h) = 0) :
    bE M ≤ finrank K ↥(R328.Usp M ⊔ (R328.Usp M).map (LinearMap.mulLeft K (bVec M 0))) := by
  let c := LinearMap.mulLeft K (cLam M l)
  have hr := YangN3Teil3.finrank_map_add_finrank_inf_ker c (LinearMap.range (psi M))
  have hbot : LinearMap.range (psi M) ⊓ LinearMap.ker c = ⊥ := by
    rw [eq_bot_iff]
    rintro _ ⟨⟨h, rfl⟩, hk⟩
    have hk' : cLam M l * psi M h = 0 := hk
    rw [Submodule.mem_bot]
    funext t
    by_cases ht : t ∈ Om M
    · exact (mul_eq_zero.mp (congrFun hk' t)).resolve_left (hnz t ht)
    · change onSet (Om M) _ t = 0
      simp [onSet_apply, ht]
  rw [hbot, finrank_bot] at hr
  have hmap : (LinearMap.range (psi M)).map c ≤
      R328.Usp M ⊔ (R328.Usp M).map (LinearMap.mulLeft K (bVec M 0)) := by
    rintro _ ⟨_, ⟨h, rfl⟩, rfl⟩
    obtain ⟨hu, hw, he⟩ := pair_in_U M hs l hν h
    change cLam M l * psi M h ∈ _
    rw [← he, sub_eq_add_neg, add_comm]
    exact Submodule.add_mem_sup ((R328.Usp M).neg_mem hw) ⟨_, hu, rfl⟩
  have := Submodule.finrank_mono hmap
  unfold bE
  omega

/-- (22), second part: for `ν = 0`, `R ≤ a_b`. -/
theorem rE_le_aB (hs : Scaled M) (l : Fin 2 → K)
    (hν : ∀ h : H M, onSet (Yset M) (uOnH M l h) = 0) : rE M l ≤ aB M := by
  apply Submodule.finrank_mono
  rintro _ ⟨e, rfl⟩
  obtain ⟨hu, hw, he⟩ := pair_in_U M hs l hν e.1
  have hpsi : psi M e.1 = 0 := e.2
  rw [hpsi, mul_zero, sub_eq_zero] at he
  refine ⟨hu, ?_⟩
  change bVec M 0 * uOnH M l e.1 ∈ R328.Usp M
  rw [he]
  exact hw

theorem finrank_prod_self (U : Submodule K V) : finrank K ↥(U.prod U) = 2 * finrank K U := by
  let e : ↥(U.prod U) ≃ₗ[K] ↥U × ↥U :=
    { toFun := fun z => (⟨z.1.1, (Submodule.mem_prod.mp z.2).1⟩,
        ⟨z.1.2, (Submodule.mem_prod.mp z.2).2⟩)
      invFun := fun p => ⟨(p.1.1, p.2.1), Submodule.mem_prod.mpr ⟨p.1.2, p.2.2⟩⟩
      map_add' := fun _ _ => rfl
      map_smul' := fun _ _ => rfl
      left_inv := fun _ => rfl
      right_inv := fun _ => rfl }
  rw [e.finrank_eq, Module.finrank_prod]
  ring

/-- §1 of `chatgpt-c16.md`, saturation: for `ν = 0`, `u = 2` and `B + R = 4`, the pair image
of a good direction on `H` is all of `U²`; moreover `c_λ𝓑 = U + b₀U` (this is (10), with
`dim (U + b₀U) = B` and `a_b = R`). -/
theorem pair_saturation (hs : Scaled M) (l : Fin 2 → K) (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0)
    (hν : ∀ h : H M, onSet (Yset M) (uOnH M l h) = 0) (hu : uDim M = 2)
    (hBR : bE M + rE M l = 4) :
    LinearMap.range (directionalOnH M l) = (R328.Usp M).prod (R328.Usp M) ∧
      (LinearMap.range (psi M)).map (LinearMap.mulLeft K (cLam M l)) =
        R328.Usp M ⊔ (R328.Usp M).map (LinearMap.mulLeft K (bVec M 0)) ∧
      finrank K ↥(R328.Usp M ⊔ (R328.Usp M).map (LinearMap.mulLeft K (bVec M 0))) = bE M ∧
      aB M = rE M l := by
  have hrank := rank_directional_H_eq M hs l hnz
  have hle : LinearMap.range (directionalOnH M l) ≤ (R328.Usp M).prod (R328.Usp M) := by
    rintro _ ⟨h, rfl⟩
    obtain ⟨h1, h2, -⟩ := pair_in_U M hs l hν h
    exact Submodule.mem_prod.mpr ⟨h1, h2⟩
  have hp := finrank_prod_self (R328.Usp M)
  have hsat : LinearMap.range (directionalOnH M l) = (R328.Usp M).prod (R328.Usp M) := by
    apply Submodule.eq_of_le_of_finrank_eq hle
    unfold uDim at hu
    omega
  have hB := bE_le_U_sup_bU M hs l hnz hν
  have hR := rE_le_aB M hs l hν
  have hD := finrank_U_sup_bU M
  have hDeq : finrank K ↥(R328.Usp M ⊔ (R328.Usp M).map (LinearMap.mulLeft K (bVec M 0))) =
      bE M := by omega
  refine ⟨hsat, ?_, hDeq, by omega⟩
  -- `c_λ𝓑 ⊆ U + b₀U`, and both have dimension `B`
  let c := LinearMap.mulLeft K (cLam M l)
  have hmap : (LinearMap.range (psi M)).map c ≤
      R328.Usp M ⊔ (R328.Usp M).map (LinearMap.mulLeft K (bVec M 0)) := by
    rintro _ ⟨_, ⟨h, rfl⟩, rfl⟩
    obtain ⟨hu, hw, he⟩ := pair_in_U M hs l hν h
    change cLam M l * psi M h ∈ _
    rw [← he, sub_eq_add_neg, add_comm]
    exact Submodule.add_mem_sup ((R328.Usp M).neg_mem hw) ⟨_, hu, rfl⟩
  have hr := YangN3Teil3.finrank_map_add_finrank_inf_ker c (LinearMap.range (psi M))
  have hbot : LinearMap.range (psi M) ⊓ LinearMap.ker c = ⊥ := by
    rw [eq_bot_iff]
    rintro _ ⟨⟨h, rfl⟩, hk⟩
    have hk' : cLam M l * psi M h = 0 := hk
    rw [Submodule.mem_bot]
    funext t
    by_cases ht : t ∈ Om M
    · exact (mul_eq_zero.mp (congrFun hk' t)).resolve_left (hnz t ht)
    · change onSet (Om M) _ t = 0
      simp [onSet_apply, ht]
  rw [hbot, finrank_bot] at hr
  apply Submodule.eq_of_le_of_finrank_eq hmap
  unfold bE at hDeq
  omega

/-- §1 of `chatgpt-c16.md`: `U + b₀U` is invariant under the ratio `r_c = c_μ/c_λ` of a
second direction `μ` that also satisfies the hypotheses. -/
theorem ratio_invariant (hs : Scaled M) {l l' : Fin 2 → K}
    (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0) (hnz' : ∀ t ∈ Om M, cLam M l' t ≠ 0)
    (hν : ∀ h : H M, onSet (Yset M) (uOnH M l h) = 0)
    (hν' : ∀ h : H M, onSet (Yset M) (uOnH M l' h) = 0) (hu : uDim M = 2)
    (hBR : bE M + rE M l = 4) (hBR' : bE M + rE M l' = 4) {x : V}
    (hx : x ∈ R328.Usp M ⊔ (R328.Usp M).map (LinearMap.mulLeft K (bVec M 0))) :
    (fun t => cLam M l' t / cLam M l t) * x ∈
      R328.Usp M ⊔ (R328.Usp M).map (LinearMap.mulLeft K (bVec M 0)) := by
  obtain ⟨-, e, -⟩ := pair_saturation M hs l hnz hν hu hBR
  obtain ⟨-, e', -⟩ := pair_saturation M hs l' hnz' hν' hu hBR'
  rw [← e] at hx
  obtain ⟨_, ⟨h, rfl⟩, rfl⟩ := hx
  rw [← e']
  refine ⟨psi M h, ⟨h, rfl⟩, ?_⟩
  funext t
  simp only [LinearMap.mulLeft_apply, Pi.mul_apply]
  by_cases ht : t ∈ Om M
  · field_simp [hnz t ht]
  · have : psi M h t = 0 := by
      change onSet (Om M) _ t = 0
      simp [onSet_apply, ht]
    simp [this]

/-- (11) of `chatgpt-c16.md`: under the saturation hypotheses, every `h ∈ W = V₀` vanishes at
each point of `Ω` where all of `U` vanishes, i.e. `supp (h|_Ω) ⊆ supp U`. -/
theorem support_W (hs : Scaled M) (l : Fin 2 → K) (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0)
    (hν : ∀ h : H M, onSet (Yset M) (uOnH M l h) = 0) (hu : uDim M = 2)
    (hBR : bE M + rE M l = 4) {h : V} (hW : h ∈ V0 M) {t : Fin r} (ht : t ∈ Om M)
    (hU : ∀ x ∈ R328.Usp M, x t = 0) : h t = 0 := by
  obtain ⟨-, e, -⟩ := pair_saturation M hs l hnz hν hu hBR
  have hD : ∀ x ∈ R328.Usp M ⊔ (R328.Usp M).map (LinearMap.mulLeft K (bVec M 0)), x t = 0 := by
    intro x hx
    obtain ⟨y, hy, z, ⟨w, hw, rfl⟩, rfl⟩ := Submodule.mem_sup.mp hx
    simp [hU y hy, hU w hw]
  have hpsi (y : H M) : psi M y t = 0 := by
    have hm : cLam M l * psi M y ∈
        R328.Usp M ⊔ (R328.Usp M).map (LinearMap.mulLeft K (bVec M 0)) := by
      rw [← e]; exact ⟨psi M y, ⟨y, rfl⟩, rfl⟩
    exact (mul_eq_zero.mp (hD _ hm)).resolve_left (hnz t ht)
  simp only [V0, Submodule.mem_inf, Submodule.mem_comap, LinearMap.mulLeft_apply] at hW
  obtain ⟨⟨hH, h1⟩, h2⟩ := hW
  have hlH : R328.lVec M l * h ∈ H M := by
    have : R328.lVec M l * h = l 0 • (aVec M 1 * h) + l 1 • (aVec M 2 * h) := by
      funext t; simp [R328.lVec]; ring
    rw [this]
    exact (H M).add_mem ((H M).smul_mem _ h1) ((H M).smul_mem _ h2)
  let y : H M := ⟨h, hH⟩
  let y' : H M := ⟨R328.lVec M l * h, hlH⟩
  have E0 : uOnH M l y t = 0 := hU _ (pair_in_U M hs l hν y).1
  have E1 : uOnH M l y t =
      R328.piN M y' t - R328.lVec M l t * R328.piN M y t + cLam M l t * h t := rfl
  have E2 : psi M y t = R328.piN M y t + bVec M 0 t * h t := by
    change onSet (Om M) _ t = _
    simp [onSet_apply, ht, y]
  have E3 : psi M y' t = R328.piN M y' t + bVec M 0 t * (R328.lVec M l t * h t) := by
    change onSet (Om M) _ t = _
    simp [onSet_apply, ht, y']
  have Z2 := hpsi y
  have Z3 := hpsi y'
  have key : cLam M l t * h t = 0 := by
    linear_combination -E1 + E0 + E3 - Z3 - R328.lVec M l t * E2 + R328.lVec M l t * Z2
  exact (mul_eq_zero.mp key).resolve_left (hnz t ht)

/-- (5)/(7) of `chatgpt-c16.md`: `a_λu_μ(h) − a_μu_λ(h)` is the first Brent error of the
syzygy `(0, λ₁a_μh − μ₁a_λh, λ₂a_μh − μ₂a_λh)`; for `ν = 0` in both directions it lies in `U`. -/
theorem mix_mem_U (hs : Scaled M) (l l' : Fin 2 → K)
    (hν : ∀ h : H M, onSet (Yset M) (uOnH M l h) = 0)
    (hν' : ∀ h : H M, onSet (Yset M) (uOnH M l' h) = 0) (h : H M) :
    R328.lVec M l * uOnH M l' h - R328.lVec M l' * uOnH M l h ∈ R328.Usp M := by
  set x : V := (h : V)
  have hA : R328.lVec M l' * x ∈ J M := R328.lVec_mul_mem_J M l' h.2
  have hB : R328.lVec M l * x ∈ J M := R328.lVec_mul_mem_J M l h.2
  let j : Fin 3 → V := ![0, l 0 • (R328.lVec M l' * x) - l' 0 • (R328.lVec M l * x),
    l 1 • (R328.lVec M l' * x) - l' 1 • (R328.lVec M l * x)]
  have hj1 : j 1 ∈ J M := (J M).sub_mem ((J M).smul_mem _ hA) ((J M).smul_mem _ hB)
  have hj2 : j 2 ∈ J M := (J M).sub_mem ((J M).smul_mem _ hA) ((J M).smul_mem _ hB)
  have hj : j ∈ J30 M := by
    refine (mem_J30 M).mpr ⟨fun i => ?_, ?_⟩
    · fin_cases i
      · exact (J M).zero_mem
      · exact hj1
      · exact hj2
    · funext t
      simp [j, R328.lVec]
      ring
  have hpi0 : piSyzygy M 0 ⟨j, hj⟩ = 0 := by
    change piJ M ⟨j 0, _⟩ = 0
    have : (⟨j 0, ((mem_J30 M).mp hj).1 0⟩ : J M) = 0 := rfl
    rw [this, map_zero]
  have hpi (i : Fin 2) : piSyzygy M i.succ ⟨j, hj⟩ =
      l i • piJ M ⟨_, hA⟩ - l' i • piJ M ⟨_, hB⟩ := by
    rw [← map_smul, ← map_smul, ← map_sub]
    fin_cases i <;> rfl
  have hU : brentU M ⟨j, hj⟩ =
      R328.lVec M l * uOnH M l' h - R328.lVec M l' * uOnH M l h := by
    rw [brentU_apply, Fin.sum_univ_three, hpi0]
    have h1 := hpi 0
    have h2 := hpi 1
    simp only [Fin.succ_zero_eq_one, Fin.succ_one_eq_two] at h1 h2
    rw [h1, h2, Theta_apply, Fin.sum_univ_three]
    have eu (l'' : Fin 2 → K) (hC : R328.lVec M l'' * x ∈ J M) : uOnH M l'' h =
        piJ M ⟨_, hC⟩ - R328.lVec M l'' * R328.piN M h + cLam M l'' * x := rfl
    rw [eu l' hA, eu l hB]
    funext t
    simp [j, R328.lVec, cLam, cVec, decomp_aVec_zero M hs]
    ring
  have hK : brentU M ⟨j, hj⟩ ∈ Kprime M := (brent_pair_facts M hs _).1
  rw [hU] at hK
  refine (Submodule.ext_iff.mp (inf_ker_onSet_Y M hs (Kprime M)) _).mp ⟨hK, ?_⟩
  change onSet (Yset M) _ = 0
  rw [map_sub, onSet_mul, onSet_mul, hν, hν', mul_zero, mul_zero, sub_zero]

/-- (13) of `chatgpt-c16.md`: if `U` is invariant under `r_c = c_μ/c_λ` and `a_b = 0`, then
`u_μ = r_c u_λ` on `H`. -/
theorem uOnH_ratio (hs : Scaled M) {l l' : Fin 2 → K} (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0)
    (hν : ∀ h : H M, onSet (Yset M) (uOnH M l h) = 0)
    (hν' : ∀ h : H M, onSet (Yset M) (uOnH M l' h) = 0) (haB : aB M = 0)
    (hinv : ∀ x ∈ R328.Usp M, (fun t => cLam M l' t / cLam M l t) * x ∈ R328.Usp M)
    (h : H M) : uOnH M l' h = (fun t => cLam M l' t / cLam M l t) * uOnH M l h := by
  set rc : V := fun t => cLam M l' t / cLam M l t
  obtain ⟨hu, hw, he⟩ := pair_in_U M hs l hν h
  obtain ⟨hu', hw', he'⟩ := pair_in_U M hs l' hν' h
  set w := directionalW M l (Submodule.inclusion (f0N_le_HLambda M l) h)
  set w' := directionalW M l' (Submodule.inclusion (f0N_le_HLambda M l') h)
  have hratio : cLam M l' * psi M h = rc * (cLam M l * psi M h) := by
    funext t
    simp only [Pi.mul_apply, rc]
    by_cases ht : t ∈ Om M
    · field_simp [hnz t ht]
    · have : psi M h t = 0 := by
        change onSet (Om M) _ t = 0
        simp [onSet_apply, ht]
      simp [this]
  have hdiff : bVec M 0 * (uOnH M l' h - rc * uOnH M l h) = w' - rc * w := by
    have := he'.trans (hratio.trans (congrArg (rc * ·) he.symm))
    linear_combination this
  have hmem : uOnH M l' h - rc * uOnH M l h ∈ bInv M := by
    refine ⟨(R328.Usp M).sub_mem hu' (hinv _ hu), ?_⟩
    change bVec M 0 * _ ∈ R328.Usp M
    rw [hdiff]
    exact (R328.Usp M).sub_mem hw' (hinv _ hw)
  have hbot : bInv M = ⊥ := Submodule.finrank_eq_zero.mp haB
  rw [hbot, Submodule.mem_bot, sub_eq_zero] at hmem
  exact hmem

/-- §2.1 of `chatgpt-c16.md`: under the hypotheses of `uOnH_ratio` and the saturation
hypotheses for `λ`, `U` is invariant under `a_μ − r_c a_λ`. -/
theorem ell_invariant (hs : Scaled M) {l l' : Fin 2 → K} (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0)
    (hν : ∀ h : H M, onSet (Yset M) (uOnH M l h) = 0)
    (hν' : ∀ h : H M, onSet (Yset M) (uOnH M l' h) = 0) (hu : uDim M = 2)
    (hBR : bE M + rE M l = 4) (haB : aB M = 0)
    (hinv : ∀ x ∈ R328.Usp M, (fun t => cLam M l' t / cLam M l t) * x ∈ R328.Usp M)
    {x : V} (hx : x ∈ R328.Usp M) :
    (R328.lVec M l' - (fun t => cLam M l' t / cLam M l t) * R328.lVec M l) * x ∈
      R328.Usp M := by
  obtain ⟨hsat, -⟩ := pair_saturation M hs l hnz hν hu hBR
  have hx0 : (x, (0 : V)) ∈ LinearMap.range (directionalOnH M l) := by
    rw [hsat]; exact Submodule.mem_prod.mpr ⟨hx, (R328.Usp M).zero_mem⟩
  obtain ⟨h, hh⟩ := hx0
  have hxu : uOnH M l h = x := congrArg Prod.fst hh
  have hmix := mix_mem_U M hs l l' hν hν' h
  rw [uOnH_ratio M hs hnz hν hν' haB hinv h, hxu] at hmix
  have : (R328.lVec M l' - (fun t => cLam M l' t / cLam M l t) * R328.lVec M l) * x =
      -(R328.lVec M l * ((fun t => cLam M l' t / cLam M l t) * x) - R328.lVec M l' * x) := by
    ring
  rw [this]
  exact (R328.Usp M).neg_mem hmix

/-- §2.2 of `chatgpt-c16.md`, first step: if `U` is not invariant under `r_c = c_μ/c_λ`, then
multiplication by `a_λ`, as a map `U → V/U`, has a nonzero kernel vector. -/
theorem pencil_kernel (hs : Scaled M) {l l' : Fin 2 → K} (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0)
    (hν : ∀ h : H M, onSet (Yset M) (uOnH M l h) = 0)
    (hν' : ∀ h : H M, onSet (Yset M) (uOnH M l' h) = 0) (hu : uDim M = 2)
    (hBR : bE M + rE M l = 4) {x : V} (hx : x ∈ R328.Usp M)
    (hnot : (fun t => cLam M l' t / cLam M l t) * x ∉ R328.Usp M) :
    ∃ y ∈ R328.Usp M, y ≠ 0 ∧ R328.lVec M l * y ∈ R328.Usp M := by
  obtain ⟨hsat, -⟩ := pair_saturation M hs l hnz hν hu hBR
  have h0x : ((0 : V), x) ∈ LinearMap.range (directionalOnH M l) := by
    rw [hsat]; exact Submodule.mem_prod.mpr ⟨(R328.Usp M).zero_mem, hx⟩
  obtain ⟨h, hh⟩ := h0x
  have hu0 : uOnH M l h = 0 := congrArg Prod.fst hh
  have hw0 : directionalW M l (Submodule.inclusion (f0N_le_HLambda M l) h) = x :=
    congrArg Prod.snd hh
  obtain ⟨-, -, he⟩ := pair_in_U M hs l hν h
  obtain ⟨hy, hw', he'⟩ := pair_in_U M hs l' hν' h
  rw [hu0, hw0, mul_zero, zero_sub] at he
  refine ⟨uOnH M l' h, hy, fun hy0 => hnot ?_, ?_⟩
  · rw [hy0, mul_zero, zero_sub] at he'
    have : (fun t => cLam M l' t / cLam M l t) * x =
        directionalW M l' (Submodule.inclusion (f0N_le_HLambda M l') h) := by
      funext t
      have e1 := congrFun he t
      have e2 := congrFun he' t
      simp only [Pi.neg_apply, Pi.mul_apply] at e1 e2 ⊢
      by_cases ht : t ∈ Om M
      · field_simp [hnz t ht]
        rw [neg_eq_iff_eq_neg.mp e2, neg_eq_iff_eq_neg.mp e1]
        ring
      · have hp : psi M h t = 0 := by
          change onSet (Om M) _ t = 0
          simp [onSet_apply, ht]
        have hxt : x t = 0 := mem_KOn.mp (Submodule.mem_inf.mp hx).2 t ht
        rw [hp, mul_zero, neg_eq_zero] at e2
        simp [hxt, e2]
    rw [this]; exact hw'
  · have hmix := mix_mem_U M hs l l' hν hν' h
    rwa [hu0, mul_zero, sub_zero] at hmix

end Fixed

end YangBounds.Slope.Brent

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open R328 (cLam lVec)

universe v

section Support

variable {k : Type v} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N

/-- The affine form `L(a) = l₀ + l₁a₁ + l₂a₂`, evaluated coordinatewise. -/
def affEval (M : BilinearAlgorithm (RatFunc k) 3 2 m r) (l : Fin 3 → F) : V :=
  fun t => l 0 + l 1 * aVec M 1 t + l 2 * aVec M 2 t

/-- A constant combination `c_β = β₁c₁ + β₂c₂ ≠ 0` and `y ∈ H` with `c_β y = 0` on `Ω`
force `y = 0` (the injectivity (2) of `chatgpt-c16.md`, for one combination). -/
theorem cLam_mul_eq_zero (hs : Scaled M) {β : Fin 2 → F} (hβ : β ≠ 0) {y : V} (hy : y ∈ H M)
    (hz : ∀ t ∈ Om M, cLam M β t * y t = 0) : y = 0 := by
  have hc : cVec M 1 * (β 0 • y) + cVec M 2 * (β 1 • y) = 0 := by
    funext t
    by_cases ht : t ∈ Om M
    · have := hz t ht
      simp only [R328.cLam, Pi.add_apply, Pi.smul_apply, smul_eq_mul] at this
      simp only [Pi.add_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply]
      linear_combination this
    · simp [cVec_zero_off_Om M hs ht]
  obtain ⟨h1, h2⟩ := c_comb_injective M hs ((H M).smul_mem _ hy) ((H M).smul_mem _ hy) hc
  by_cases hb : β 0 = 0
  · have hb1 : β 1 ≠ 0 := by
      intro hb1
      apply hβ
      funext i
      fin_cases i
      · exact hb
      · exact hb1
    exact (smul_eq_zero.mp h2).resolve_left hb1
  · exact (smul_eq_zero.mp h1).resolve_left hb

/-- Support lemma L1 (`chatgpt-c16.md`, §0, (8)). Let `0 ≠ h ∈ V₀`, let `L` be an affine form
and `c_β = β₁c₁ + β₂c₂` a nonzero constant combination of the minors. If `c_β · L(a) · h`
vanishes on `Ω`, then `L = 0`. This covers "`L(a)` vanishes on part of the `Ω`-support of `h`,
and the ratio `c_μ / c_λ` is constant `r₀` on the rest", with `c_β = c_μ − r₀c_λ`. -/
theorem support_line (hm : Moves alg M) (hs : Scaled M) {h : V} (hW : h ∈ V0 M) (h0 : h ≠ 0)
    (l : Fin 3 → F) {β : Fin 2 → F} (hβ : β ≠ 0)
    (hz : ∀ t ∈ Om M, cLam M β t * (affEval M l t * h t) = 0) : l = 0 := by
  obtain ⟨hH, h1, h2⟩ := mem_V0_iff.mp hW
  let y : V := l 0 • h + l 1 • (aVec M 1 * h) + l 2 • (aVec M 2 * h)
  have hy : y ∈ H M :=
    (H M).add_mem ((H M).add_mem ((H M).smul_mem _ hH) ((H M).smul_mem _ h1))
      ((H M).smul_mem _ h2)
  have hyt (t : Fin r) : y t = affEval M l t * h t := by
    simp only [y, affEval, Pi.add_apply, Pi.smul_apply, Pi.mul_apply, smul_eq_mul]
    ring
  have hy0 : y = 0 := cLam_mul_eq_zero hs hβ hy fun t ht => by rw [hyt]; exact hz t ht
  have hli := degree_one_independent hm (famV0_f0N_le_J M hH) h0
  rw [Fintype.linearIndependent_iff] at hli
  have hsum : ∑ i, l i • ![h, aVec M 1 * h, aVec M 2 * h] i = 0 := by
    rw [Fin.sum_univ_three]
    exact hy0
  exact funext fun i => hli l hsum i

/-- L1 in the ratio form: two independent constant directions `λ, μ`, a constant `r₀`, and at
every point of `Ω` either `L(a)h` vanishes or `c_μ = r₀ c_λ`. Then `L = 0`. -/
theorem support_line_ratio (hm : Moves alg M) (hs : Scaled M) {h : V} (hW : h ∈ V0 M)
    (h0 : h ≠ 0) (l : Fin 3 → F) {lam mu : Fin 2 → F} (hind : LinearIndependent F ![lam, mu])
    (r₀ : F) (hz : ∀ t ∈ Om M, affEval M l t * h t = 0 ∨ cLam M mu t = r₀ * cLam M lam t) :
    l = 0 := by
  have hβ : mu - r₀ • lam ≠ 0 := by
    intro he
    have := (LinearIndependent.pair_iff.mp hind) (-r₀) 1 (by rw [one_smul, neg_smul, neg_add_eq_sub]; exact he)
    exact one_ne_zero this.2
  refine support_line hm hs hW h0 l hβ fun t ht => ?_
  have hc : cLam M (mu - r₀ • lam) t = cLam M mu t - r₀ * cLam M lam t := by
    simp only [R328.cLam, Pi.add_apply, Pi.smul_apply, Pi.sub_apply, smul_eq_mul]
    ring
  rw [hc]
  rcases hz t ht with h1 | h1
  · rw [h1, mul_zero]
  · rw [h1, sub_self, zero_mul]

/-- The six coefficients of `L · L'` in the monomials `1, a₁, a₂, a₁², a₁a₂, a₂²`. -/
def prodCoeff (l l' : Fin 3 → F) : Fin 6 → F :=
  ![l 0 * l' 0, l 0 * l' 1 + l 1 * l' 0, l 0 * l' 2 + l 2 * l' 0, l 1 * l' 1,
    l 1 * l' 2 + l 2 * l' 1, l 2 * l' 2]

/-- A product of two affine forms is zero only if one factor is zero. -/
theorem prodCoeff_eq_zero {l l' : Fin 3 → F} (hz : prodCoeff l l' = 0) : l = 0 ∨ l' = 0 := by
  have e0 := congrFun hz 0
  have e1 := congrFun hz 1
  have e2 := congrFun hz 2
  have e3 := congrFun hz 3
  have e4 := congrFun hz 4
  have e5 := congrFun hz 5
  simp only [prodCoeff, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
    Matrix.cons_val, Pi.zero_apply] at e0 e1 e2 e3 e4 e5
  have fin3 {v : Fin 3 → F} (h0 : v 0 = 0) (h1 : v 1 = 0) (h2 : v 2 = 0) : v = 0 := by
    funext i
    fin_cases i
    · exact h0
    · exact h1
    · exact h2
  by_cases a0 : l 0 = 0
  · by_cases a1 : l 1 = 0
    · by_cases a2 : l 2 = 0
      · exact Or.inl (fin3 a0 a1 a2)
      · right
        refine fin3 ?_ ?_ ?_
        · simpa [a0, a2] using e2
        · simpa [a1, a2] using e4
        · simpa [a2] using e5
    · right
      have b0 : l' 0 = 0 := by simpa [a0, a1] using e1
      have b1 : l' 1 = 0 := by simpa [a1] using e3
      have b2 : l' 2 = 0 := by simpa [a1, b1] using e4
      exact fin3 b0 b1 b2
  · right
    have b0 : l' 0 = 0 := by simpa [a0] using e0
    have b1 : l' 1 = 0 := by
      rw [b0, mul_zero, add_zero] at e1
      simpa [a0] using e1
    have b2 : l' 2 = 0 := by
      rw [b0, mul_zero, add_zero] at e2
      simpa [a0] using e2
    exact fin3 b0 b1 b2

/-- Support lemma L1, two-line form (`chatgpt-c16.md`, §0 and §5.4). Let `0 ≠ h ∈ I`, let
`L, L'` be affine forms and `c_β ≠ 0` a constant combination of the minors. If
`c_β · L(a) · L'(a) · h` vanishes on `Ω`, then `L = 0` or `L' = 0`. -/
theorem support_two_lines (hm : Moves alg M) (hs : Scaled M) {h : V} (hI : h ∈ Isp M)
    (h0 : h ≠ 0) (l l' : Fin 3 → F) {β : Fin 2 → F} (hβ : β ≠ 0)
    (hz : ∀ t ∈ Om M, cLam M β t * (affEval M l t * affEval M l' t * h t) = 0) :
    l = 0 ∨ l' = 0 := by
  let q := prodCoeff l l'
  let y : V := ∑ b, q b • (quadWeight M b * h)
  have hy : y ∈ H M :=
    Submodule.sum_mem _ fun b _ => (H M).smul_mem _ (quad_mul_mem_H hI b)
  have hyt (t : Fin r) : y t = affEval M l t * affEval M l' t * h t := by
    simp only [y, Fin.sum_univ_six]
    simp [q, prodCoeff, quadWeight, affEval]
    ring
  have hy0 : y = 0 := cLam_mul_eq_zero hs hβ hy fun t ht => by rw [hyt]; exact hz t ht
  have hHh : h ∈ H M := (mem_V0_iff.mp (Isp_le_V0 hI)).1
  have hli := degree_two_independent hm hHh h0
  rw [Fintype.linearIndependent_iff] at hli
  exact prodCoeff_eq_zero (funext fun b => hli q hy0 b)

/-- Restriction for `C16` from Paket 14 and the kernel count (16) (`chatgpt-restprofile-15-16.md`,
§4.1): with `g = 0`, `d = 1`, `h* = 0`, `n = 7`, `s = 3` one has `2 ≤ B ≤ 4`, `η ≤ 1`, and
`6(7 − B) ≤ dim HP₂ + 3B + 3η − 3`. In particular `B = 2` forces `dim HP₂ ≥ 24`. -/
theorem c16_restriction (hm : Moves alg M) (hs : Scaled M) (hg : g M = 0) (hd : d M = 1)
    (hh : hStar M = 0) (hn : n M = 7) (hsv : s M = 3) :
    2 ≤ bE M ∧ bE M ≤ 4 ∧ eta M ≤ 1 ∧
      6 * (7 - (bE M : ℤ)) ≤ (finrank F (HP2 M) : ℤ) + 3 * bE M + 3 * eta M - 3 ∧
      (bE M = 2 → 24 ≤ finrank F (HP2 M)) := by
  let : Infinite F := infinite_ratFunc k
  obtain ⟨t, hgood⟩ := exists_good_direction M (k := F) hs
  have hB := bE_add_rE_le hm hs _ hgood.1
  have hst := finrank_V0_le_T_add_bE M
  have htt := two_T_le_bE_add_EE M hs
  have hEE := finrank_EE_le_d hm hs
  have heta : eta M ≤ finrank F (EE M) :=
    (Submodule.finrank_mono inf_le_left).trans (Submodule.finrank_map_le _ _)
  have hk := six_n_sub_B_le M hs
  have hsdef : s M = (finrank F (V0 M) : ℤ) := rfl
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · omega
  · omega
  · omega
  · rw [hh, hn, hsv] at hk
    linarith
  · intro h2
    rw [hh, hn, hsv, h2] at hk
    have : eta M ≤ 1 := by omega
    have : (eta M : ℤ) ≤ 1 := by exact_mod_cast this
    push_cast at hk
    omega

/-- `I·P₁ ⊆ V₀`. -/
theorem Isp_P1_le_V0 : subP1 M (Isp M) ≤ V0 M := by
  refine sup_le (sup_le (Isp_le_V0) ?_) ?_
  · rintro _ ⟨h, hh, rfl⟩
    exact (mem_Isp_iff.mp hh).2.1
  · rintro _ ⟨h, hh, rfl⟩
    exact (mem_Isp_iff.mp hh).2.2

/-- The inner space at `s ≤ 4`: `w = dim I ≤ 1` (`chatgpt-restprofile-15-16.md`, §3: "In I ist
w = 0 oder 1 nach (2)"). By (2) a subspace `W ⊆ H` of dimension `≥ 2` has `dim WP₁ ≥ dim W + 3`;
here `IP₁ ⊆ V₀`. -/
theorem inner_dim_le_one (hm : Moves alg M) (hsv : s M ≤ 4) : finrank F (Isp M) ≤ 1 := by
  by_contra hc
  rw [not_le] at hc
  have hH : Isp M ≤ H M := fun _ hh => (mem_V0_iff.mp (Isp_le_V0 hh)).1
  have hg := degree_two_growth hm (Isp M) hH hc
  have hle := Submodule.finrank_mono (Isp_P1_le_V0 (M := M))
  have hsdef : s M = (finrank F (V0 M) : ℤ) := rfl
  omega

/-- Two quadratic monomials multiply to a quartic one. -/
theorem quad_mul_quad (b b' : Fin 6) :
    ∃ c : Fin 15, quadWeight M b * quadWeight M b' = quartWeight M c := by
  fin_cases b <;> fin_cases b'
  · exact ⟨0, by simp [quadWeight, quartWeight]⟩
  · exact ⟨1, by simp [quadWeight, quartWeight]⟩
  · exact ⟨2, by simp [quadWeight, quartWeight]⟩
  · exact ⟨3, by simp [quadWeight, quartWeight]⟩
  · exact ⟨4, by simp [quadWeight, quartWeight]⟩
  · exact ⟨5, by simp [quadWeight, quartWeight]⟩
  · exact ⟨1, by simp [quadWeight, quartWeight]⟩
  · exact ⟨3, by simp [quadWeight, quartWeight]⟩
  · exact ⟨4, by simp [quadWeight, quartWeight]⟩
  · exact ⟨6, by simp [quadWeight, quartWeight]; ring⟩
  · exact ⟨7, by simp [quadWeight, quartWeight]; ring⟩
  · exact ⟨8, by simp [quadWeight, quartWeight]; ring⟩
  · exact ⟨2, by simp [quadWeight, quartWeight]⟩
  · exact ⟨4, by simp [quadWeight, quartWeight]; ring⟩
  · exact ⟨5, by simp [quadWeight, quartWeight]⟩
  · exact ⟨7, by simp [quadWeight, quartWeight]; ring⟩
  · exact ⟨8, by simp [quadWeight, quartWeight]; ring⟩
  · exact ⟨9, by simp [quadWeight, quartWeight]; ring⟩
  · exact ⟨3, by simp [quadWeight, quartWeight]⟩
  · exact ⟨6, by simp [quadWeight, quartWeight]⟩
  · exact ⟨7, by simp [quadWeight, quartWeight]⟩
  · exact ⟨10, by simp [quadWeight, quartWeight]; ring⟩
  · exact ⟨11, by simp [quadWeight, quartWeight]; ring⟩
  · exact ⟨12, by simp [quadWeight, quartWeight]; ring⟩
  · exact ⟨4, by simp [quadWeight, quartWeight]⟩
  · exact ⟨7, by simp [quadWeight, quartWeight]; ring⟩
  · exact ⟨8, by simp [quadWeight, quartWeight]⟩
  · exact ⟨11, by simp [quadWeight, quartWeight]; ring⟩
  · exact ⟨12, by simp [quadWeight, quartWeight]; ring⟩
  · exact ⟨13, by simp [quadWeight, quartWeight]; ring⟩
  · exact ⟨5, by simp [quadWeight, quartWeight]⟩
  · exact ⟨8, by simp [quadWeight, quartWeight]; ring⟩
  · exact ⟨9, by simp [quadWeight, quartWeight]⟩
  · exact ⟨12, by simp [quadWeight, quartWeight]; ring⟩
  · exact ⟨13, by simp [quadWeight, quartWeight]; ring⟩
  · exact ⟨14, by simp [quadWeight, quartWeight]; ring⟩

/-- At `n = 7` and `I ≠ 0`, `dim HP₂ ≤ 21` (`chatgpt-restprofile-15-16.md`, §3.3, (27):
`H = h₀P₂ ⊕ Fh′`, so `HP₂ ⊆ h₀P₄ + h′P₂`). -/
theorem HP2_le_of_inner (hm : Moves alg M) (hn : finrank F (H M) = 7) {h₀ : V} (hI : h₀ ∈ Isp M)
    (h0 : h₀ ≠ 0) : finrank F (HP2 M) ≤ 21 := by
  have hH0 : h₀ ∈ H M := (mem_V0_iff.mp (Isp_le_V0 hI)).1
  have hQ := finrank_quadSpan hm hH0 h0
  have hQH := quadSpan_le_H hI
  have hlt : quadSpan M h₀ < H M := by
    refine lt_of_le_of_ne hQH fun he => ?_
    rw [he] at hQ
    omega
  obtain ⟨h', hh'H, hh'Q⟩ := IsConcreteLE.exists_of_lt hlt
  have hsupH : quadSpan M h₀ ⊔ Submodule.span F {h'} = H M := by
    have hle : quadSpan M h₀ ⊔ Submodule.span F {h'} ≤ H M :=
      sup_le hQH ((Submodule.span_singleton_le_iff_mem _ _).mpr hh'H)
    have hlt2 : quadSpan M h₀ < quadSpan M h₀ ⊔ Submodule.span F {h'} :=
      lt_of_le_of_ne le_sup_left fun he => hh'Q (he ▸ Submodule.mem_sup_right
        (Submodule.mem_span_singleton_self h'))
    have h1 := Submodule.finrank_lt_finrank_of_lt hlt2
    have h2 := Submodule.finrank_mono hle
    exact Submodule.eq_of_le_of_finrank_eq hle (by omega)
  let X : Submodule F V := Submodule.span F (Set.range fun c : Fin 15 => quartWeight M c * h₀) ⊔
    Submodule.span F (Set.range fun b : Fin 6 => quadWeight M b * h')
  have hmul (b : Fin 6) {y : V} (hy : y ∈ H M) : quadWeight M b * y ∈ X := by
    rw [← hsupH] at hy
    obtain ⟨q, hq, z, hz, rfl⟩ := Submodule.mem_sup.mp hy
    rw [mul_add]
    refine Submodule.add_mem_sup ?_ ?_
    · have : (quadSpan M h₀).map (LinearMap.mulLeft F (quadWeight M b)) ≤
          Submodule.span F (Set.range fun c : Fin 15 => quartWeight M c * h₀) := by
        rw [quadSpan, Submodule.map_span, Submodule.span_le]
        rintro _ ⟨_, ⟨b', rfl⟩, rfl⟩
        obtain ⟨c, hc⟩ := quad_mul_quad (M := M) b b'
        refine Submodule.subset_span ⟨c, ?_⟩
        simp only [LinearMap.mulLeft_apply, ← mul_assoc, hc]
      exact this ⟨q, hq, rfl⟩
    · obtain ⟨a, rfl⟩ := Submodule.mem_span_singleton.mp hz
      rw [mul_smul_comm]
      exact Submodule.smul_mem _ _ (Submodule.subset_span ⟨b, rfl⟩)
  have hle : HP2 M ≤ X := by
    rintro _ ⟨x, rfl⟩
    rw [quadraticEval_H_apply]
    have e (b : Fin 6) : quadWeight M b * (x b : V) ∈ X := hmul b (x b).2
    have e0 := e 0
    have e1 := e 1
    have e2 := e 2
    have e3 := e 3
    have e4 := e 4
    have e5 := e 5
    simp only [quadWeight, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.cons_val, one_mul] at e0 e1 e2 e3 e4 e5
    exact X.add_mem (X.add_mem (X.add_mem (X.add_mem (X.add_mem e0 e1) e2) e3) e4) e5
  have hX := Submodule.finrank_add_le_finrank_add_finrank
    (Submodule.span F (Set.range fun c : Fin 15 => quartWeight M c * h₀))
    (Submodule.span F (Set.range fun b : Fin 6 => quadWeight M b * h'))
  have h15 : finrank F (Submodule.span F (Set.range fun c : Fin 15 => quartWeight M c * h₀)) ≤
      15 := by
    simpa [Set.finrank] using finrank_range_le_card (R := F) fun c : Fin 15 => quartWeight M c * h₀
  have h6 : finrank F (Submodule.span F (Set.range fun b : Fin 6 => quadWeight M b * h')) ≤ 6 := by
    simpa [Set.finrank] using finrank_range_le_card (R := F) fun b : Fin 6 => quadWeight M b * h'
  have := Submodule.finrank_mono hle
  have hXdef : finrank F X = finrank F ↥(Submodule.span F
      (Set.range fun c : Fin 15 => quartWeight M c * h₀) ⊔
      Submodule.span F (Set.range fun b : Fin 6 => quadWeight M b * h')) := rfl
  omega

/-- In `C16` with `I ≠ 0` the defect `B = 2` is impossible: (16) needs `dim HP₂ ≥ 24`. -/
theorem c16_inner_B_ne_two (hm : Moves alg M) (hs : Scaled M) (hg : g M = 0) (hd : d M = 1)
    (hh : hStar M = 0) (hn : n M = 7) (hsv : s M = 3) {h₀ : V} (hI : h₀ ∈ Isp M)
    (h0 : h₀ ≠ 0) : bE M ≠ 2 := by
  intro h2
  have h24 := (c16_restriction hm hs hg hd hh hn hsv).2.2.2.2 h2
  have hn' : finrank F (H M) = 7 := by
    have : n M = (finrank F (H M) : ℤ) := rfl
    omega
  have h21 := HP2_le_of_inner hm hn' hI h0
  omega

/-- The Koszul bound behind (8): `dim HP₂ + 3n ≤ 3·dim HP₁ + s`. The sum map
`(HP₁)³ → V`, `(x₀,x₁,x₂) ↦ x₀ + a₁x₁ + a₂x₂`, covers `HP₂`, and its kernel contains `Δ(H³)`,
whose dimension is at least `3n − s`. -/
theorem finrank_HP2_add_le :
    finrank F (HP2 M) + 3 * finrank F (H M) ≤
      3 * finrank F (subP1 M (H M)) + finrank F (V0 M) := by
  classical
  let σ := syzMap M
  let A := cube (subP1 M (H M))
  have m0 {x : V} (hx : x ∈ H M) : x ∈ subP1 M (H M) :=
    Submodule.mem_sup_left (Submodule.mem_sup_left hx)
  have m1 {x : V} (hx : x ∈ H M) : aVec M 1 * x ∈ subP1 M (H M) :=
    Submodule.mem_sup_left (Submodule.mem_sup_right ⟨x, hx, rfl⟩)
  have m2 {x : V} (hx : x ∈ H M) : aVec M 2 * x ∈ subP1 M (H M) :=
    Submodule.mem_sup_right ⟨x, hx, rfl⟩
  have hsurj : HP2 M ≤ A.map σ := by
    rintro _ ⟨x, rfl⟩
    have hx (i : Fin 6) : (x i : V) ∈ H M := (x i).2
    refine ⟨![(x 0 : V) + aVec M 1 * (x 1 : V) + aVec M 2 * (x 2 : V),
      aVec M 1 * (x 3 : V) + aVec M 2 * (x 4 : V), aVec M 2 * (x 5 : V)], ?_, ?_⟩
    · refine mem_cube.mpr fun i => ?_
      fin_cases i
      · exact (subP1 M (H M)).add_mem ((subP1 M (H M)).add_mem (m0 (hx 0)) (m1 (hx 1)))
          (m2 (hx 2))
      · exact (subP1 M (H M)).add_mem (m1 (hx 3)) (m2 (hx 4))
      · exact m2 (hx 5)
    · rw [quadraticEval_H_apply]
      have e2 : (![(x 0 : V) + aVec M 1 * (x 1 : V) + aVec M 2 * (x 2 : V),
          aVec M 1 * (x 3 : V) + aVec M 2 * (x 4 : V), aVec M 2 * (x 5 : V)] : Fin 3 → V) 2 =
          aVec M 2 * (x 5 : V) := rfl
      simp only [σ, syzMap_apply, Matrix.cons_val_zero, Matrix.cons_val_one, e2]
      ring
  have hΔ : (cube (H M)).map (delta M) ≤ A ⊓ LinearMap.ker σ := by
    rintro _ ⟨f, hf, rfl⟩
    have hc := mem_cube.mp hf
    refine ⟨mem_cube.mpr fun i => ?_, (delta_props M f).1⟩
    rw [delta_apply]
    fin_cases i
    · exact (subP1 M (H M)).add_mem (m1 (hc 0)) (m2 (hc 1))
    · exact (subP1 M (H M)).add_mem (m0 ((H M).neg_mem (hc 0))) (m2 (hc 2))
    · exact (subP1 M (H M)).sub_mem (m0 ((H M).neg_mem (hc 1))) (m1 (hc 2))
  have hker : finrank F ↥(cube (H M) ⊓ LinearMap.ker (delta M)) ≤ finrank F (V0 M) := by
    set B := cube (H M) ⊓ LinearMap.ker (delta M) with hB
    let p2 : (Fin 3 → V) →ₗ[F] V := LinearMap.proj 2
    have hrk := YangN3Teil3.finrank_map_add_finrank_inf_ker p2 B
    have hmap : B.map p2 ≤ V0 M := by
      rintro _ ⟨f, ⟨hf, hk⟩, rfl⟩
      obtain ⟨e0, e1⟩ := (delta_props M f).2.2.1.mp hk
      have hc := mem_cube.mp hf
      refine mem_V0_iff.mpr ⟨hc 2, ?_, ?_⟩
      · have : aVec M 1 * f 2 = -(f 1) := by rw [e1, neg_neg]
        change aVec M 1 * f 2 ∈ H M
        rw [this]
        exact (H M).neg_mem (hc 1)
      · change aVec M 2 * f 2 ∈ H M
        rw [← e0]
        exact hc 0
    have hbot : B ⊓ LinearMap.ker p2 = ⊥ := by
      rw [eq_bot_iff]
      rintro f ⟨⟨-, hk⟩, h2⟩
      obtain ⟨e0, e1⟩ := (delta_props M f).2.2.1.mp hk
      have h2' : f 2 = 0 := h2
      rw [h2', mul_zero] at e0 e1
      rw [Submodule.mem_bot]
      funext i
      fin_cases i
      · exact e0
      · simpa using e1
      · exact h2'
    rw [hbot, finrank_bot] at hrk
    have := Submodule.finrank_mono hmap
    omega
  have hr1 := YangN3Teil3.finrank_map_add_finrank_inf_ker σ A
  have hr2 := YangN3Teil3.finrank_map_add_finrank_inf_ker (delta M) (cube (H M))
  rw [j30_finrank_cube] at hr1 hr2
  have h1 := Submodule.finrank_mono hsurj
  have h2 := Submodule.finrank_mono hΔ
  omega

/-- (25)/(27) for the profile of `C16`: `n = 7`, `s = 3` give `dim HP₂ ≤ 18 + 3w`, so
`dim HP₂ ≤ 18` for `w = 0` and `dim HP₂ ≤ 21` in general. -/
theorem c16_HP2_le (hm : Moves alg M) (hn : finrank F (H M) = 7) (hsv : finrank F (V0 M) = 3) :
    finrank F (HP2 M) ≤ 18 + 3 * finrank F (Isp M) ∧ finrank F (Isp M) ≤ 1 := by
  have h1 := finrank_HP1_le (M := M)
  have h2 := finrank_HP2_add_le (M := M)
  have hw : finrank F (Isp M) ≤ 1 := inner_dim_le_one hm (by
    have : s M = (finrank F (V0 M) : ℤ) := rfl
    omega)
  omega

/-- In `C16` the defect `B = 2` is impossible in both branches `w = 0` and `w = 1`. -/
theorem c16_B_ne_two (hm : Moves alg M) (hs : Scaled M) (hg : g M = 0) (hd : d M = 1)
    (hh : hStar M = 0) (hn : n M = 7) (hsv : s M = 3) : bE M ≠ 2 := by
  intro h2
  have h24 := (c16_restriction hm hs hg hd hh hn hsv).2.2.2.2 h2
  have hn' : finrank F (H M) = 7 := by
    have : n M = (finrank F (H M) : ℤ) := rfl
    omega
  have hs' : finrank F (V0 M) = 3 := by
    have : s M = (finrank F (V0 M) : ℤ) := rfl
    omega
  have := c16_HP2_le hm hn' hs'
  omega

/-- Branch hypotheses of §2 of `chatgpt-c16.md` from the budgets: for `g = 0`, `d = 1` and
`B = 4`, every direction `λ` with `c_λ ≠ 0` on `Ω` has `ν_λ = 0`, `R_λ = 0`, `u = 2` and
`a_b = 0`. Used: `B + R ≤ ε + σ`, `ε, σ ≤ g + 2d`, `σ ≤ u`, `q ≤ g + d`, `u ≤ d + q`,
`ν ≤ ℓ = g + d + q − u`, and (22). -/
theorem c16_B4_hypotheses (hm : Moves alg M) (hs : Scaled M) (hg : g M = 0) (hd : d M = 1)
    (l : Fin 2 → F) (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0) (hB : bE M = 4) :
    (∀ h : H M, onSet (Yset M) (uOnH M l h) = 0) ∧ uDim M = 2 ∧ bE M + rE M l = 4 ∧
      aB M = 0 := by
  have he := rank_directional_H_eq M hs l hnz
  have hle := Submodule.finrank_mono
    (LinearMap.range_comp_le_range (Submodule.inclusion (f0N_le_HLambda M l)) (directionalF M l))
  change finrank F (LinearMap.range (directionalOnH M l)) ≤ _ at hle
  have hpair := finrank_pair_eq' (directionalU M l) (directionalW M l)
  change finrank F (LinearMap.range (directionalF M l)) = _ at hpair
  have hε := moving_direction_bound hm hs l
  have hσ := sigma_bound hm hs l
  have hσu := sig_le_u M hs l
  have hq := omega_projection_bound_of_dir M hs l hnz
  have hq' : (qDim M : ℤ) = finrank F ((KOn (Om M)).map (P M)) := rfl
  have hud := uDim_le_d_add_q M hs hg
  have hℓ := ell_eq M hs
  have hν := nu_le_ell M hs l
  have heps : epsilon M l = epsL M l := rfl
  have heps' : finrank F (LinearMap.range (directionalU M l)) = epsL M l := rfl
  have hsig : finrank F ((LinearMap.ker (directionalU M l)).map (directionalW M l)) = sigL M l :=
    rfl
  have hR0 : rE M l = 0 := by omega
  have hu2 : uDim M = 2 := by omega
  have hν0 : nuL M l = 0 := by omega
  have hY : ∀ h : H M, onSet (Yset M) (uOnH M l h) = 0 := by
    have hbot := Submodule.finrank_eq_zero.mp hν0
    intro h
    have : onSet (Yset M) (uOnH M l h) ∈
        (LinearMap.range (directionalU M l)).map (onSet (Yset M)) :=
      ⟨_, ⟨_, rfl⟩, rfl⟩
    rw [hbot] at this
    exact (Submodule.mem_bot F).mp this
  have hB2 := bE_le_U_sup_bU M hs l hnz hY
  have hsup := finrank_U_sup_bU M
  refine ⟨hY, hu2, by omega, by omega⟩

/-- (21): `q_Y ≤ ℓ`; every first Brent error restricted to `Y` lies in `M_Y`. -/
theorem qY_le_ell (hs : Scaled M) : qY M ≤ ell M := by
  apply Submodule.finrank_mono
  rintro _ ⟨j, rfl⟩
  exact brentU_Y_mem M hs j

/-- The branch `B = 3` in characteristic `≠ 2` for `C16`: the old quadratic budget (5),
`dim HP₂ ≤ 18 + 3w`, `EE ≤ min(d, 2R)`, `q_Y ≤ ℓ` and the budgets of §3.1 leave only the
growth branch `(w, B, R, dim HP₂) = (1, 3, 1, 21)`, with `ν = 0`, `u = 2`, `a_b = 1`,
`dim EE = 1`, `q_Y = 0`. -/
theorem c16_B3_branch (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) ≠ 0) (hg : g M = 0)
    (hd : d M = 1) (hn : n M = 7) (hsv : s M = 3) (hB : bE M = 3) :
    ∃ l : Fin 2 → F, GoodDirection M l ∧ finrank F (Isp M) = 1 ∧ rE M l = 1 ∧
      finrank F (HP2 M) = 21 ∧ finrank F (EE M) = 1 ∧ qY M = 0 ∧
      (∀ h : H M, onSet (Yset M) (uOnH M l h) = 0) ∧ uDim M = 2 ∧ aB M = 1 := by
  let : Infinite F := infinite_ratFunc k
  obtain ⟨t, hgood⟩ := exists_good_direction M (k := F) hs
  set l : Fin 2 → F := ![1, algebraMap F F t]
  have hnz := hgood.1
  have hn' : finrank F (H M) = 7 := by
    have : n M = (finrank F (H M) : ℤ) := rfl
    omega
  have hs' : finrank F (V0 M) = 3 := by
    have : s M = (finrank F (V0 M) : ℤ) := rfl
    omega
  obtain ⟨hHP, hw⟩ := c16_HP2_le hm hn' hs'
  have hbud := quadratic_dimension_budget M hs hTwo
  have hEEd := finrank_EE_le_d hm hs
  have hEER := rank_EE_le M l hgood
  have hqY := qY_le_ell hs
  have he := rank_directional_H_eq M hs l hnz
  have hle := Submodule.finrank_mono
    (LinearMap.range_comp_le_range (Submodule.inclusion (f0N_le_HLambda M l)) (directionalF M l))
  change finrank F (LinearMap.range (directionalOnH M l)) ≤ _ at hle
  have hpair := finrank_pair_eq' (directionalU M l) (directionalW M l)
  change finrank F (LinearMap.range (directionalF M l)) = _ at hpair
  have hε := moving_direction_bound hm hs l
  have hσ := sigma_bound hm hs l
  have hσu := sig_le_u M hs l
  have hq := omega_projection_bound_of_dir M hs l hnz
  have hq' : (qDim M : ℤ) = finrank F ((KOn (Om M)).map (P M)) := rfl
  have hud := uDim_le_d_add_q M hs hg
  have hℓ := ell_eq M hs
  have hν := nu_le_ell M hs l
  have heps : epsilon M l = epsL M l := rfl
  have heps' : finrank F (LinearMap.range (directionalU M l)) = epsL M l := rfl
  have hsig : finrank F ((LinearMap.ker (directionalU M l)).map (directionalW M l)) = sigL M l :=
    rfl
  have hnE : n M = (finrank F (H M) : ℤ) := rfl
  have hR1 : rE M l = 1 := by omega
  have hw1 : finrank F (Isp M) = 1 := by omega
  have hu2 : uDim M = 2 := by omega
  have hν0 : nuL M l = 0 := by omega
  have hY : ∀ h : H M, onSet (Yset M) (uOnH M l h) = 0 := by
    have hbot := Submodule.finrank_eq_zero.mp hν0
    intro h
    have : onSet (Yset M) (uOnH M l h) ∈
        (LinearMap.range (directionalU M l)).map (onSet (Yset M)) :=
      ⟨_, ⟨_, rfl⟩, rfl⟩
    rw [hbot] at this
    exact (Submodule.mem_bot F).mp this
  have hB2 := bE_le_U_sup_bU M hs l hnz hY
  have hsup := finrank_U_sup_bU M
  have hRa := rE_le_aB M hs l hY
  exact ⟨l, hgood, hw1, hR1, by omega, by omega, by omega, hY, hu2, by omega⟩

/-- (18) of `chatgpt-c16.md` in elementary form: if both coordinate directions have `ν = 0`
and `dim EE = 1`, then for `0 ≠ f` spanning `EE` the classes `a₁f + U`, `a₂f + U` satisfy a
nontrivial linear relation. -/
theorem EE_relation (hs : Scaled M)
    (hν0 : ∀ i : Fin 2, ∀ h : H M, onSet (Yset M) (uOnH M (direction i) h) = 0)
    (hEE : finrank F (EE M) = 1) :
    ∃ f ∈ EE M, f ≠ 0 ∧ ∃ α β : F, (α ≠ 0 ∨ β ≠ 0) ∧
      β • (aVec M 1 * f) - α • (aVec M 2 * f) ∈ R328.Usp M := by
  classical
  set u₁ := uOnHE M (direction 0)
  set u₂ := uOnHE M (direction 1)
  have hd0 : (direction 0 : Fin 2 → F) = ![1, 0] := rfl
  have hd1 : (direction 1 : Fin 2 → F) = ![0, 1] := rfl
  -- some `e ∈ H_E` has a nonzero error
  obtain ⟨e, he⟩ : ∃ e : HE M, u₁ e ≠ 0 ∨ u₂ e ≠ 0 := by
    by_contra hcon
    push Not at hcon
    have : EE M = ⊥ := by
      rw [eq_bot_iff, EE, ← hd0, ← hd1]
      refine sup_le ?_ ?_
      · rintro _ ⟨e, rfl⟩; exact (Submodule.mem_bot F).mpr (hcon e).1
      · rintro _ ⟨e, rfl⟩; exact (Submodule.mem_bot F).mpr (hcon e).2
    rw [this, finrank_bot] at hEE
    exact zero_ne_one hEE
  have hx : u₁ e ∈ EE M := Submodule.mem_sup_left ⟨e, rfl⟩
  have hy : u₂ e ∈ EE M := Submodule.mem_sup_right ⟨e, rfl⟩
  have hmix := mix_mem_U M hs (direction 0) (direction 1) (hν0 0) (hν0 1) e.1
  have hl0 : R328.lVec M (direction 0) = aVec M 1 := by
    funext t; simp [R328.lVec, hd0]
  have hl1 : R328.lVec M (direction 1) = aVec M 2 := by
    funext t; simp [R328.lVec, hd1]
  rw [hl0, hl1] at hmix
  change aVec M 1 * u₂ e - aVec M 2 * u₁ e ∈ R328.Usp M at hmix
  -- write both errors as multiples of a nonzero one
  have key (f : V) (hf : f ∈ EE M) (hf0 : f ≠ 0) (w : V) (hw : w ∈ EE M) :
      ∃ c : F, w = c • f := by
    have hne : (⟨f, hf⟩ : EE M) ≠ 0 := fun h => hf0 (congrArg Subtype.val h)
    obtain ⟨c, hc⟩ := (finrank_eq_one_iff_of_ne_zero' _ hne).mp hEE ⟨w, hw⟩
    exact ⟨c, (congrArg Subtype.val hc).symm⟩
  rcases he with h1 | h2
  · obtain ⟨β, hβ⟩ := key _ hx h1 _ hy
    refine ⟨u₁ e, hx, h1, 1, β, Or.inl one_ne_zero, ?_⟩
    convert hmix using 1
    rw [hβ, one_smul]
    funext t
    simp only [Pi.sub_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul]
    ring
  · obtain ⟨α, hα⟩ := key _ hy h2 _ hx
    refine ⟨u₂ e, hy, h2, α, 1, Or.inr one_ne_zero, ?_⟩
    convert hmix using 1
    rw [hα, one_smul]
    funext t
    simp only [Pi.sub_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul]
    ring

/-- The gradient tuple `j_∇ = (T_x + T_xᵀ)(1, a₁, a₂)ᵀ` of (19), for six coefficients. -/
def gradV (M : BilinearAlgorithm F 3 2 m r) (x : Fin 6 → V) : Fin 3 → V :=
  ![(2 : F) • x 0 + aVec M 1 * x 1 + aVec M 2 * x 2,
    x 1 + (2 : F) • (aVec M 1 * x 3) + aVec M 2 * x 4,
    x 2 + aVec M 1 * x 4 + (2 : F) • (aVec M 2 * x 5)]

set_option linter.unusedSimpArgs false in
/-- (20) globally, with (7): for `x ∈ K₂(E)` the tuple `j_∇` is a syzygy and
`Θ(j_∇) − Σ aᵢ eᵢ ∈ U` with row errors `eᵢ ∈ EE ∩ U`, provided both coordinate directions have
`ν = 0` and `q_Y = 0`. -/
theorem theta_grad (hs : Scaled M)
    (hY0 : ∀ i : Fin 2, ∀ h : H M, onSet (Yset M) (uOnH M (direction i) h) = 0)
    (hqY : qY M = 0) (x : Fin 6 → HE M)
    (hx : ∑ b, quadWeight M b * ((x b : H M) : V) = 0) :
    gradV M (fun b => ((x b : H M) : V)) ∈ J30 M ∧
      ∃ e : Fin 3 → V, (∀ i, e i ∈ EE M) ∧ (∀ i, e i ∈ R328.Usp M) ∧
        Theta M (gradV M fun b => ((x b : H M) : V)) - ∑ i, aVec M i * e i ∈ R328.Usp M := by
  classical
  have ha0 : aVec M 0 = 1 := basics_aVec_zero M hs
  set X : Fin 6 → V := fun b => ((x b : H M) : V) with hXdef
  have hXH (b : Fin 6) : X b ∈ H M := (x b : H M).2
  have hxs : X 0 + aVec M 1 * X 1 + aVec M 2 * X 2 + aVec M 1 * aVec M 1 * X 3 +
      aVec M 1 * aVec M 2 * X 4 + aVec M 2 * aVec M 2 * X 5 = 0 := by
    rw [← hx]
    simp only [Fin.sum_univ_succ, Fin.sum_univ_zero, quadWeight, hXdef]
    simp [add_assoc]
  have hJ (h : V) (hh : h ∈ H M) (i : Fin 3) : aVec M i * h ∈ S4BedingterAusschluss.Jspace M :=
    a_mul_H_mem_J M hs i ⟨h, hh⟩
  have hJ0 (h : V) (hh : h ∈ H M) : h ∈ S4BedingterAusschluss.Jspace M := by
    simpa [ha0] using hJ h hh 0
  have hgradJ : gradV M X ∈ J30 M := by
    refine (mem_J30 M).mpr ⟨fun i => ?_, ?_⟩
    · fin_cases i <;> simp only [gradV, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk,
        Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.vecHead,
        Matrix.vecTail, Function.comp_apply, Fin.succ_zero_eq_one]
      · exact add_mem (add_mem (Submodule.smul_mem _ _ (hJ0 _ (hXH 0))) (hJ _ (hXH 1) 1))
          (hJ _ (hXH 2) 2)
      · exact add_mem (add_mem (hJ0 _ (hXH 1)) (Submodule.smul_mem _ _ (hJ _ (hXH 3) 1)))
          (hJ _ (hXH 4) 2)
      · exact add_mem (add_mem (hJ0 _ (hXH 2)) (hJ _ (hXH 4) 1))
          (Submodule.smul_mem _ _ (hJ _ (hXH 5) 2))
    · funext t
      have := congrFun hxs t
      simp only [gradV, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
        Matrix.vecHead, Matrix.vecTail, Function.comp_apply, Fin.succ_zero_eq_one,
        Pi.add_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at this ⊢
      linear_combination 2 * this
  refine ⟨hgradJ, ?_⟩
  -- the extension `g` of `π`
  obtain ⟨g, hg'⟩ := LinearMap.exists_extend (piJ M)
  have hg : ∀ (v : V) (hv : v ∈ S4BedingterAusschluss.Jspace M), g v = piJ M ⟨v, hv⟩ :=
    fun v hv => by rw [← hg']; rfl
  -- the triangle
  let TE : Fin 3 → Fin 3 → HE M := ![![x 0, x 1, x 2], ![0, x 3, x 4], ![0, 0, x 5]]
  let T : Fin 3 → Fin 3 → H M := fun i k => (TE i k : H M)
  have hT : ∀ i k, psi M (T i k) = 0 := fun i k => (TE i k).2
  let e : Fin 3 → V := fun i => uOnHE M (direction 0) (TE i 1) + uOnHE M (direction 1) (TE i 2)
  have hd0 : (direction 0 : Fin 2 → F) = ![1, 0] := rfl
  have hd1 : (direction 1 : Fin 2 → F) = ![0, 1] := rfl
  have heEE (i : Fin 3) : e i ∈ EE M := by
    refine add_mem (Submodule.mem_sup_left ⟨TE i 1, ?_⟩) (Submodule.mem_sup_right ⟨TE i 2, ?_⟩)
    · rw [hd0]
    · rw [hd1]
  have huU (l : Fin 2) (h : H M) : uOnH M (direction l) h ∈ R328.Usp M := by
    have h1 := uOnH_mem_Usp M hs (direction l) h (hY0 l h)
    rwa [(onSet_Om_of_Y_zero M hs (hY0 l h)).2] at h1
  have heU (i : Fin 3) : e i ∈ R328.Usp M := add_mem (huU 0 _) (huU 1 _)
  refine ⟨e, heEE, heU, ?_⟩
  -- the syzygy `j = T a`
  let j : Fin 3 → V := fun i => ∑ k, aVec M k * (T i k : V)
  have hjJ : j ∈ J30 M := by
    refine (mem_J30 M).mpr ⟨fun i => Submodule.sum_mem _ fun k _ => hJ _ (T i k).2 k, ?_⟩
    funext t
    have := congrFun hxs t
    simp only [j, T, TE, Fin.sum_univ_three, ha0, Matrix.cons_val_zero, Matrix.cons_val_one,
      Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, Function.comp_apply,
      Fin.succ_zero_eq_one, Pi.add_apply, Pi.mul_apply, Pi.one_apply, Pi.zero_apply,
      ZeroMemClass.coe_zero, hXdef] at this ⊢
    linear_combination this
  -- `brentU j ∈ U`
  have hbY : onSet (Yset M) (brentU M ⟨j, hjJ⟩) = 0 := by
    have hbot : LinearMap.range ((onSet (Yset M)).comp (brentU M)) = ⊥ :=
      Submodule.finrank_eq_zero.mp hqY
    have : onSet (Yset M) (brentU M ⟨j, hjJ⟩) ∈
        LinearMap.range ((onSet (Yset M)).comp (brentU M)) := ⟨_, rfl⟩
    rw [hbot] at this
    exact (Submodule.mem_bot F).mp this
  have hbU : brentU M ⟨j, hjJ⟩ ∈ R328.Usp M :=
    ⟨(brent_pair_facts M hs _).1, (onSet_Om_of_Y_zero M hs hbY).1⟩
  convert (R328.Usp M).neg_mem hbU using 1
  funext t
  by_cases ht : t ∈ Om M
  · have htri := triangle_coupling M hs hg T hT ht
    have hbr : brentU M ⟨j, hjJ⟩ t =
        ∑ i, aVec M i t * g (j i) t - Theta M j t := by
      have hpi (i : Fin 3) : piSyzygy M i ⟨j, hjJ⟩ = g (j i) := by
        rw [hg _ ((mem_J30 M).mp hjJ |>.1 i)]
        rfl
      simp only [brentU, LinearMap.sub_apply, LinearMap.sum_apply,
        LinearMap.comp_apply, LinearMap.mulLeft_apply, hpi, LinearMap.domRestrict_apply,
        Pi.sub_apply, Finset.sum_apply, Pi.mul_apply]
    have hgr : (fun i => ∑ k, aVec M k * ((T i k : V) + (T k i : V))) = gradV M X := by
      funext i
      fin_cases i <;>
      · simp only [T, TE, Fin.sum_univ_three, Matrix.cons_val_zero, Matrix.cons_val_one,
          Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, Function.comp_apply,
          Fin.succ_zero_eq_one, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, ZeroMemClass.coe_zero,
          ha0, gradV, hXdef, add_zero, mul_zero, one_mul]
        funext t'
        simp only [Pi.add_apply, Pi.mul_apply, Pi.smul_apply, Pi.one_apply, smul_eq_mul,
          Pi.zero_apply, zero_mul, zero_add, add_zero]
        ring
    rw [hgr] at htri
    simp only [Pi.sub_apply, Pi.neg_apply, Finset.sum_apply, Pi.mul_apply, e,
      Pi.add_apply]
    rw [hbr]
    change _ = -(∑ i, aVec M i t * g (j i) t - Theta M j t)
    have e0' : ∀ i, uOnHE M (direction 0) (TE i 1) = uOnH M (direction 0) (T i 1) :=
      fun _ => rfl
    have e1' : ∀ i, uOnHE M (direction 1) (TE i 2) = uOnH M (direction 1) (T i 2) :=
      fun _ => rfl
    simp only [e0', e1']
    linear_combination -htri
  · have hr1 : (coeffMat (M.alpha t)).rank = 1 := by
      have := (scaled_basics_gen M hs).2.2.2.1 t
      have hO : ¬ (coeffMat (M.alpha t)).rank = 2 := fun h => ht (satzG_mem_Om.mpr h)
      omega
    have hc := ((scaled_basics_gen M hs).2.2.2.2 t).mp hr1
    have hbi (i : Fin 3) : bVec M i t = aVec M i t * bVec M 0 t := by
      fin_cases i
      · simp [ha0]
      · have := hc.1; simp [cVec] at this; simpa using (sub_eq_zero.mp this)
      · have := hc.2; simp [cVec] at this; simpa using (sub_eq_zero.mp this)
    have heO (i : Fin 3) : e i t = 0 := mem_KOn.mp (heU i).2 t ht
    have hbO : brentU M ⟨j, hjJ⟩ t = 0 := mem_KOn.mp hbU.2 t ht
    simp only [Pi.sub_apply, Pi.neg_apply, Finset.sum_apply, Pi.mul_apply, heO, mul_zero,
      Finset.sum_const_zero, sub_zero, hbO, neg_zero, Theta_apply, Fin.sum_univ_three]
    simp only [Pi.add_apply, Pi.mul_apply, heO, mul_zero, add_zero, sub_zero]
    rw [hbi 1, hbi 2]
    have := congrFun hxs t
    simp only [gradV, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.vecHead, Matrix.vecTail, Function.comp_apply, Fin.succ_zero_eq_one,
      Pi.add_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply, ha0,
      Pi.one_apply] at this ⊢
    linear_combination 2 * bVec M 0 t * this

/-- (21) of `chatgpt-c16.md` in two-vector form: under the hypotheses of `theta_grad` and
`dim EE = 1`, any two gradient tuples `j_∇(x)`, `j_∇(y)` of `x, y ∈ K₂(E)` are linearly
dependent (`Z ∩ K′ = 0`, injectivity of `Θ` on `J³₀`, and (18)). -/
theorem grad_pair_dependent (hs : Scaled M)
    (hY0 : ∀ i : Fin 2, ∀ h : H M, onSet (Yset M) (uOnH M (direction i) h) = 0)
    (hqY : qY M = 0) (hEE : finrank F (EE M) = 1) (x y : Fin 6 → HE M)
    (hx : ∑ b, quadWeight M b * ((x b : H M) : V) = 0)
    (hy : ∑ b, quadWeight M b * ((y b : H M) : V) = 0) :
    ∃ l₁ l₂ : F, (l₁ ≠ 0 ∨ l₂ ≠ 0) ∧
      l₁ • gradV M (fun b => ((x b : H M) : V)) + l₂ • gradV M (fun b => ((y b : H M) : V)) =
        0 := by
  classical
  set U := R328.Usp M
  obtain ⟨f, hfE, hf0, α, β, hαβ, hw⟩ := EE_relation hs hY0 hEE
  have key (w : V) (hw : w ∈ EE M) : ∃ c : F, w = c • f := by
    have hne : (⟨f, hfE⟩ : EE M) ≠ 0 := fun h => hf0 (congrArg Subtype.val h)
    obtain ⟨c, hc⟩ := (finrank_eq_one_iff_of_ne_zero' _ hne).mp hEE ⟨w, hw⟩
    exact ⟨c, (congrArg Subtype.val hc).symm⟩
  have hfU : f ∈ U := by
    obtain ⟨e, -, heU, -⟩ := (theta_grad hs hY0 hqY x hx).2
    -- `EE ⊆ U`: every element of `EE` lies in `U`
    have hEEU : EE M ≤ U := by
      rw [EE]
      refine sup_le ?_ ?_
      · rintro _ ⟨z, rfl⟩
        have h1 := uOnH_mem_Usp M hs (direction 0) z.1 (hY0 0 z.1)
        rwa [(onSet_Om_of_Y_zero M hs (hY0 0 z.1)).2] at h1
      · rintro _ ⟨z, rfl⟩
        have h1 := uOnH_mem_Usp M hs (direction 1) z.1 (hY0 1 z.1)
        rwa [(onSet_Om_of_Y_zero M hs (hY0 1 z.1)).2] at h1
    exact hEEU hfE
  -- the class of `Θ(j_∇)` modulo `U`
  have cls (z : Fin 6 → HE M) (hz : ∑ b, quadWeight M b * ((z b : H M) : V) = 0) :
      ∃ c₁ c₂ : F, Theta M (gradV M fun b => ((z b : H M) : V)) -
        (c₁ • (aVec M 1 * f) + c₂ • (aVec M 2 * f)) ∈ U := by
    obtain ⟨-, e, heE, heU, hT⟩ := theta_grad hs hY0 hqY z hz
    obtain ⟨c₁, hc₁⟩ := key _ (heE 1)
    obtain ⟨c₂, hc₂⟩ := key _ (heE 2)
    refine ⟨c₁, c₂, ?_⟩
    have := U.add_mem hT (heU 0)
    convert this using 1
    rw [Fin.sum_univ_three, basics_aVec_zero M hs, hc₁, hc₂]
    funext t
    simp only [Pi.sub_apply, Pi.add_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul,
      Pi.one_apply]
    ring
  obtain ⟨c₁, c₂, hcx⟩ := cls x hx
  obtain ⟨d₁, d₂, hcy⟩ := cls y hy
  have hxJ := (theta_grad hs hY0 hqY x hx).1
  have hyJ := (theta_grad hs hY0 hqY y hy).1
  -- a nontrivial combination of the two classes vanishes modulo `U`
  set w := β • (aVec M 1 * f) - α • (aVec M 2 * f)
  obtain ⟨l₁, l₂, hne, hcomb⟩ : ∃ l₁ l₂ : F, (l₁ ≠ 0 ∨ l₂ ≠ 0) ∧
      l₁ • (c₁ • (aVec M 1 * f) + c₂ • (aVec M 2 * f)) +
        l₂ • (d₁ • (aVec M 1 * f) + d₂ • (aVec M 2 * f)) ∈ U := by
    rcases hαβ with hα | hβ
    · -- `α (a₂ f) ≡ β (a₁ f)`
      set sx := c₁ * α + c₂ * β
      set sy := d₁ * α + d₂ * β
      by_cases hs0 : sx = 0 ∧ sy = 0
      · refine ⟨α, 0, Or.inl hα, ?_⟩
        have : α • (c₁ • (aVec M 1 * f) + c₂ • (aVec M 2 * f)) +
            (0 : F) • (d₁ • (aVec M 1 * f) + d₂ • (aVec M 2 * f)) =
              sx • (aVec M 1 * f) - c₂ • w := by
          funext t; simp only [Pi.add_apply, Pi.sub_apply, Pi.smul_apply, Pi.mul_apply,
            smul_eq_mul, w, sx]; ring
        rw [this, hs0.1, zero_smul, zero_sub]
        exact U.neg_mem (U.smul_mem _ hw)
      · refine ⟨sy * α, -(sx * α), ?_, ?_⟩
        · by_contra hc
          push Not at hc
          apply hs0
          exact ⟨by
            have := hc.2; rw [neg_eq_zero] at this
            exact (mul_eq_zero.mp this).resolve_right hα,
            (mul_eq_zero.mp hc.1).resolve_right hα⟩
        · have : (sy * α) • (c₁ • (aVec M 1 * f) + c₂ • (aVec M 2 * f)) +
              (-(sx * α)) • (d₁ • (aVec M 1 * f) + d₂ • (aVec M 2 * f)) =
                (sx * d₂ - sy * c₂) • w := by
            funext t; simp only [Pi.add_apply, Pi.sub_apply, Pi.smul_apply, Pi.mul_apply,
              smul_eq_mul, w, sx, sy]; ring
          rw [this]
          exact U.smul_mem _ hw
    · -- `β (a₁ f) ≡ α (a₂ f)`
      set sx := c₁ * α + c₂ * β
      set sy := d₁ * α + d₂ * β
      by_cases hs0 : sx = 0 ∧ sy = 0
      · refine ⟨β, 0, Or.inl hβ, ?_⟩
        have : β • (c₁ • (aVec M 1 * f) + c₂ • (aVec M 2 * f)) +
            (0 : F) • (d₁ • (aVec M 1 * f) + d₂ • (aVec M 2 * f)) =
              sx • (aVec M 2 * f) + c₁ • w := by
          funext t; simp only [Pi.add_apply, Pi.sub_apply, Pi.smul_apply, Pi.mul_apply,
            smul_eq_mul, w, sx]; ring
        rw [this, hs0.1, zero_smul, zero_add]
        exact U.smul_mem _ hw
      · refine ⟨sy * β, -(sx * β), ?_, ?_⟩
        · by_contra hc
          push Not at hc
          apply hs0
          exact ⟨by
            have := hc.2; rw [neg_eq_zero] at this
            exact (mul_eq_zero.mp this).resolve_right hβ,
            (mul_eq_zero.mp hc.1).resolve_right hβ⟩
        · have : (sy * β) • (c₁ • (aVec M 1 * f) + c₂ • (aVec M 2 * f)) +
              (-(sx * β)) • (d₁ • (aVec M 1 * f) + d₂ • (aVec M 2 * f)) =
                (sy * c₁ - sx * d₁) • w := by
            funext t; simp only [Pi.add_apply, Pi.sub_apply, Pi.smul_apply, Pi.mul_apply,
              smul_eq_mul, w, sx, sy]; ring
          rw [this]
          exact U.smul_mem _ hw
  refine ⟨l₁, l₂, hne, ?_⟩
  have hJ : l₁ • gradV M (fun b => ((x b : H M) : V)) +
      l₂ • gradV M (fun b => ((y b : H M) : V)) ∈ J30 M :=
    add_mem (Submodule.smul_mem _ _ hxJ) (Submodule.smul_mem _ _ hyJ)
  apply syzygy_zero_of_Theta_mem hs hJ
  have hU : Theta M (l₁ • gradV M (fun b => ((x b : H M) : V)) +
      l₂ • gradV M (fun b => ((y b : H M) : V))) ∈ U := by
    have := U.add_mem (U.add_mem (U.smul_mem l₁ hcx) (U.smul_mem l₂ hcy)) hcomb
    convert this using 1
    rw [map_add, map_smul, map_smul]
    funext t
    simp only [Pi.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
    ring
  exact (Submodule.mem_inf.mp hU).1

end Support

end YangBounds.Slope.Brent


namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Module
open R328 (lVec cLam)

section Interp

variable {K : Type u} [Field K] {r : ℕ}

/-- Coordinatewise evaluation of a polynomial at a vector. -/
def polyAt (p : Polynomial K) (a : Fin r → K) : Fin r → K := fun t => p.eval (a t)

/-- Finite interpolation: if `b` is a function of `a` on `S`, then `b = p(a)` on `S` for a
polynomial `p`. -/
theorem exists_interp (S : Finset (Fin r)) (a b : Fin r → K)
    (hab : ∀ t ∈ S, ∀ t' ∈ S, a t = a t' → b t = b t') :
    ∃ p : Polynomial K, ∀ t ∈ S, p.eval (a t) = b t := by
  classical
  let T := S.image a
  let f : K → K := fun y => if h : ∃ t ∈ S, a t = y then b h.choose else 0
  refine ⟨Lagrange.interpolate T id f, fun t ht => ?_⟩
  have hT : a t ∈ T := Finset.mem_image_of_mem a ht
  have h1 := Lagrange.eval_interpolate_at_node (v := id) (r := f) (s := T)
    (Set.injOn_id _) hT
  simp only [id] at h1
  rw [h1]
  have hex : ∃ t' ∈ S, a t' = a t := ⟨t, ht, rfl⟩
  simp only [f, hex, ↓reduceDIte]
  exact hab _ hex.choose_spec.1 _ ht hex.choose_spec.2

/-- A subspace invariant under multiplication by `a` is invariant under every `p(a)`. -/
theorem polyAt_mul_mem {U : Submodule K (Fin r → K)} {a : Fin r → K}
    (ha : ∀ x ∈ U, a * x ∈ U) (p : Polynomial K) {x : Fin r → K} (hx : x ∈ U) :
    polyAt p a * x ∈ U := by
  induction p using Polynomial.induction_on' with
  | add p q hp hq =>
    have : polyAt (p + q) a * x = polyAt p a * x + polyAt q a * x := by
      funext t; simp [polyAt, add_mul]
    rw [this]
    exact U.add_mem hp hq
  | monomial n c =>
    have hpow : ∀ k : ℕ, a ^ k * x ∈ U := by
      intro k
      induction k with
      | zero => simpa using hx
      | succ k ih =>
        have : a ^ (k + 1) * x = a * (a ^ k * x) := by ring
        rw [this]
        exact ha _ ih
    have : polyAt (Polynomial.monomial n c) a * x = c • (a ^ n * x) := by
      funext t; simp [polyAt, Polynomial.eval_monomial, mul_assoc]
    rw [this]
    exact U.smul_mem c (hpow n)

/-- Interpolation transfer: if `U` is supported on `S`, invariant under `a`, and `b` is a
function of `a` on `S`, then `U` is invariant under `b`. -/
theorem mul_mem_of_interp {U : Submodule K (Fin r → K)} {S : Finset (Fin r)} {a b : Fin r → K}
    (hUS : U ≤ KOn S) (ha : ∀ x ∈ U, a * x ∈ U)
    (hab : ∀ t ∈ S, ∀ t' ∈ S, a t = a t' → b t = b t') {x : Fin r → K} (hx : x ∈ U) :
    b * x ∈ U := by
  obtain ⟨p, hp⟩ := exists_interp S a b hab
  have : b * x = polyAt p a * x := by
    funext t
    by_cases ht : t ∈ S
    · simp [polyAt, hp t ht]
    · simp [mem_KOn.mp (hUS hx) t ht]
  rw [this]
  exact polyAt_mul_mem ha p hx

/-- Eigenvalue classes: a subspace invariant under multiplication by `a` meets at most
`dim U` distinct values of `a` on its support. -/
theorem card_values_le [DecidableEq K] {U : Submodule K (Fin r → K)} {a : Fin r → K}
    (ha : ∀ x ∈ U, a * x ∈ U) (S : Finset (Fin r)) (hS : ∀ t ∈ S, ∃ x ∈ U, x t ≠ 0) :
    (S.image a).card ≤ finrank K U := by
  classical
  let T := S.image a
  have hpt (y : T) : ∃ t ∈ S, a t = y := Finset.mem_image.mp y.2
  let tt : T → Fin r := fun y => (hpt y).choose
  have htt (y : T) : tt y ∈ S ∧ a (tt y) = y := (hpt y).choose_spec
  let xx : T → Fin r → K := fun y => (hS _ (htt y).1).choose
  have hxx (y : T) : xx y ∈ U ∧ xx y (tt y) ≠ 0 := (hS _ (htt y).1).choose_spec
  have hind (y : T) : ∃ p : Polynomial K, ∀ t ∈ (Finset.univ : Finset (Fin r)),
      p.eval (a t) = if a t = (y : K) then 1 else 0 :=
    exists_interp Finset.univ a _ fun t _ t' _ h => by simp [h]
  let pp : T → Polynomial K := fun y => (hind y).choose
  have hpp (y : T) (t : Fin r) : (pp y).eval (a t) = if a t = (y : K) then 1 else 0 :=
    (hind y).choose_spec t (Finset.mem_univ t)
  let e : T → U := fun y => ⟨polyAt (pp y) a * xx y, polyAt_mul_mem ha _ (hxx y).1⟩
  have he (y z : T) : (e y : Fin r → K) (tt z) = if y = z then xx y (tt z) else 0 := by
    change (pp y).eval (a (tt z)) * xx y (tt z) = _
    rw [hpp, (htt z).2]
    by_cases hyz : y = z
    · subst hyz; simp
    · have : (z : K) ≠ (y : K) := fun h => hyz (Subtype.ext h.symm)
      simp [this, hyz]
  have hli : LinearIndependent K e := by
    rw [Fintype.linearIndependent_iff]
    intro c hc z
    have := congrArg (fun w : U => (w : Fin r → K) (tt z)) hc
    simp only [Submodule.coe_sum, Submodule.coe_smul, Finset.sum_apply, Pi.smul_apply,
      smul_eq_mul, he, mul_ite, mul_zero, Finset.sum_ite_eq', Finset.mem_univ, ite_true,
      ZeroMemClass.coe_zero, Pi.zero_apply] at this
    exact (mul_eq_zero.mp this).resolve_right (hxx z).2
  have := hli.fintype_card_le_finrank
  simpa [T] using this

/-- Joint eigenvalue classes: a subspace invariant under multiplication by `a` and by `b`
meets at most `dim U` distinct pairs `(a t, b t)` on its support. -/
theorem card_pairs_le [DecidableEq K] {U : Submodule K (Fin r → K)} {a b : Fin r → K}
    (ha : ∀ x ∈ U, a * x ∈ U) (hb : ∀ x ∈ U, b * x ∈ U) (S : Finset (Fin r))
    (hS : ∀ t ∈ S, ∃ x ∈ U, x t ≠ 0) :
    (S.image fun t => (a t, b t)).card ≤ finrank K U := by
  classical
  let T := S.image fun t => (a t, b t)
  have hpt (y : T) : ∃ t ∈ S, (a t, b t) = y := Finset.mem_image.mp y.2
  let tt : T → Fin r := fun y => (hpt y).choose
  have htt (y : T) : tt y ∈ S ∧ (a (tt y), b (tt y)) = y := (hpt y).choose_spec
  let xx : T → Fin r → K := fun y => (hS _ (htt y).1).choose
  have hxx (y : T) : xx y ∈ U ∧ xx y (tt y) ≠ 0 := (hS _ (htt y).1).choose_spec
  have hindA (y : T) : ∃ p : Polynomial K, ∀ t ∈ (Finset.univ : Finset (Fin r)),
      p.eval (a t) = if a t = (y : K × K).1 then 1 else 0 :=
    exists_interp Finset.univ a _ fun t _ t' _ h => by simp [h]
  have hindB (y : T) : ∃ p : Polynomial K, ∀ t ∈ (Finset.univ : Finset (Fin r)),
      p.eval (b t) = if b t = (y : K × K).2 then 1 else 0 :=
    exists_interp Finset.univ b _ fun t _ t' _ h => by simp [h]
  let pp : T → Polynomial K := fun y => (hindA y).choose
  let qq : T → Polynomial K := fun y => (hindB y).choose
  have hpp (y : T) (t : Fin r) : (pp y).eval (a t) = if a t = (y : K × K).1 then 1 else 0 :=
    (hindA y).choose_spec t (Finset.mem_univ t)
  have hqq (y : T) (t : Fin r) : (qq y).eval (b t) = if b t = (y : K × K).2 then 1 else 0 :=
    (hindB y).choose_spec t (Finset.mem_univ t)
  let e : T → U := fun y => ⟨polyAt (pp y) a * (polyAt (qq y) b * xx y),
    polyAt_mul_mem ha _ (polyAt_mul_mem hb _ (hxx y).1)⟩
  have he (y z : T) : (e y : Fin r → K) (tt z) = if y = z then xx y (tt z) else 0 := by
    change (pp y).eval (a (tt z)) * ((qq y).eval (b (tt z)) * xx y (tt z)) = _
    rw [hpp, hqq]
    have hz := (htt z).2
    by_cases hyz : y = z
    · subst hyz
      rw [← hz]
      simp
    · have hne : (a (tt z), b (tt z)) ≠ (y : K × K) := by
        rw [hz]; exact fun h => hyz (Subtype.ext h.symm)
      by_cases h1 : a (tt z) = (y : K × K).1
      · have h2 : b (tt z) ≠ (y : K × K).2 := fun h2 => hne (Prod.ext h1 h2)
        simp [h2, hyz]
      · simp [h1, hyz]
  have hli : LinearIndependent K e := by
    rw [Fintype.linearIndependent_iff]
    intro c hc z
    have := congrArg (fun w : U => (w : Fin r → K) (tt z)) hc
    simp only [Submodule.coe_sum, Submodule.coe_smul, Finset.sum_apply, Pi.smul_apply,
      smul_eq_mul, he, mul_ite, mul_zero, Finset.sum_ite_eq', Finset.mem_univ, ite_true,
      ZeroMemClass.coe_zero, Pi.zero_apply] at this
    exact (mul_eq_zero.mp this).resolve_right (hxx z).2
  have := hli.fintype_card_le_finrank
  simpa [T] using this

/-- Support lemma L2, second part (form (9) of `chatgpt-c16.md`, characteristic 2): for
`f = (α c² + β c'²) h ≠ 0`, the ratio `c'/c` takes one value on all points where `c`, `h` do
not vanish but `f` does (`α + βX²` has at most one root in characteristic 2). -/
theorem L2_ratio_const [CharP K 2] {α β : K} {c c' hv : Fin r → K}
    (hf0 : (α • (c * c) + β • (c' * c')) * hv ≠ 0) {t t' : Fin r}
    (hc : c t ≠ 0) (hc' : c t' ≠ 0) (hh : hv t ≠ 0) (hh' : hv t' ≠ 0)
    (ht : ((α • (c * c) + β • (c' * c')) * hv) t = 0)
    (ht' : ((α • (c * c) + β • (c' * c')) * hv) t' = 0) :
    c' t / c t = c' t' / c t' := by
  simp only [Pi.mul_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul] at ht ht'
  have e (s : Fin r) (hcs : c s ≠ 0) (hs : (α * (c s * c s) + β * (c' s * c' s)) * hv s = 0)
      (hhs : hv s ≠ 0) : α + β * (c' s / c s) ^ 2 = 0 := by
    have h1 := (mul_eq_zero.mp hs).resolve_right hhs
    field_simp
    linear_combination h1
  have e1 := e t hc ht hh
  have e2 := e t' hc' ht' hh'
  have hβ : β ≠ 0 := by
    rintro rfl
    simp only [zero_mul, add_zero] at e1
    subst e1
    apply hf0
    simp
  have hsq : (c' t / c t) ^ 2 = (c' t' / c t') ^ 2 := by
    have := e1.trans e2.symm
    have h3 : β * ((c' t / c t) ^ 2 - (c' t' / c t') ^ 2) = 0 := by linear_combination this
    exact sub_eq_zero.mp ((mul_eq_zero.mp h3).resolve_left hβ)
  have h2 : (2 : K) = 0 := CharTwo.two_eq_zero
  have hdiff : (c' t / c t - c' t' / c t') ^ 2 = 0 := by
    linear_combination hsq + ((c' t' / c t') ^ 2 - (c' t / c t) * (c' t' / c t')) * h2
  exact sub_eq_zero.mp (pow_eq_zero_iff (n := 2) (by norm_num) |>.mp hdiff)

/-- Finite interpolation with degree bound: `deg p < #a(S)`. -/
theorem exists_interp_deg [DecidableEq K] (S : Finset (Fin r)) (a b : Fin r → K)
    (hab : ∀ t ∈ S, ∀ t' ∈ S, a t = a t' → b t = b t') :
    ∃ p : Polynomial K, p.degree < ((S.image a).card : WithBot ℕ) ∧
      ∀ t ∈ S, p.eval (a t) = b t := by
  classical
  let T := S.image a
  let f : K → K := fun y => if h : ∃ t ∈ S, a t = y then b h.choose else 0
  refine ⟨Lagrange.interpolate T id f, ?_, fun t ht => ?_⟩
  · exact Lagrange.degree_interpolate_lt f (Set.injOn_id _)
  have hT : a t ∈ T := Finset.mem_image_of_mem a ht
  have h1 := Lagrange.eval_interpolate_at_node (v := id) (r := f) (s := T)
    (Set.injOn_id _) hT
  simp only [id] at h1
  rw [h1]
  have hex : ∃ t' ∈ S, a t' = a t := ⟨t, ht, rfl⟩
  simp only [f, hex, ↓reduceDIte]
  exact hab _ hex.choose_spec.1 _ ht hex.choose_spec.2

/-- Two dependent vectors have vanishing `2 × 2` minor under any two linear forms. -/
theorem minor_eq_zero_of_not_li {Q : Type*} [AddCommGroup Q] [Module K Q] {u₁ u₂ : Q}
    (hdep : ¬ LinearIndependent K ![u₁, u₂]) (φ₁ φ₂ : Q →ₗ[K] K) :
    φ₁ u₁ * φ₂ u₂ - φ₁ u₂ * φ₂ u₁ = 0 := by
  rw [LinearIndependent.pair_iff] at hdep
  push Not at hdep
  obtain ⟨s, t, hst, hne⟩ := hdep
  have e1 := congrArg φ₁ hst
  have e2 := congrArg φ₂ hst
  simp only [map_add, map_smul, smul_eq_mul, map_zero] at e1 e2
  by_cases hs : s = 0
  · have ht := hne hs
    have : t * (φ₁ u₁ * φ₂ u₂ - φ₁ u₂ * φ₂ u₁) = 0 := by
      rw [hs] at e1 e2
      linear_combination φ₁ u₁ * e2 - φ₂ u₁ * e1
    exact (mul_eq_zero.mp this).resolve_left ht
  · have : s * (φ₁ u₁ * φ₂ u₂ - φ₁ u₂ * φ₂ u₁) = 0 := by
      linear_combination φ₂ u₂ * e1 - φ₁ u₂ * e2
    exact (mul_eq_zero.mp this).resolve_left hs

/-- §2.2 of `chatgpt-c16.md`, second step (2 × 2 minors): if the pencil member `A + t B`
(evaluated on two vectors) is degenerate for three distinct values `t`, then every member
`x A + y B` is degenerate. The minors are quadratic in `t`; three zeros suffice. -/
theorem pencil_minor {Q : Type*} [AddCommGroup Q] [Module K Q] (a₁ a₂ b₁ b₂ : Q)
    {T : Finset K} (hT : 2 < T.card)
    (hdep : ∀ t ∈ T, ¬ LinearIndependent K ![a₁ + t • b₁, a₂ + t • b₂]) (x y : K) :
    ¬ LinearIndependent K ![x • a₁ + y • b₁, x • a₂ + y • b₂] := by
  intro hli
  obtain ⟨t₁, t₂, t₃, h₁, h₂, h₃, h12, h13, h23⟩ := Finset.two_lt_card_iff.mp hT
  set v : Fin 2 → Q := ![x • a₁ + y • b₁, x • a₂ + y • b₂] with hv
  let bs := Basis.span hli
  obtain ⟨φ₁, hφ₁⟩ := LinearMap.exists_extend (bs.coord 0)
  obtain ⟨φ₂, hφ₂⟩ := LinearMap.exists_extend (bs.coord 1)
  have hmem (j : Fin 2) : v j ∈ Submodule.span K (Set.range v) := Submodule.subset_span ⟨j, rfl⟩
  have q1 (j : Fin 2) : φ₁ (v j) = Finsupp.single j (1 : K) 0 := by
    have hb : bs j = ⟨v j, hmem j⟩ := Basis.span_apply hli j
    have : φ₁ (v j) = bs.coord 0 ⟨v j, hmem j⟩ := by rw [← hφ₁]; rfl
    rw [this, ← hb, Basis.coord_apply, Basis.repr_self]
  have q2 (j : Fin 2) : φ₂ (v j) = Finsupp.single j (1 : K) 1 := by
    have hb : bs j = ⟨v j, hmem j⟩ := Basis.span_apply hli j
    have : φ₂ (v j) = bs.coord 1 ⟨v j, hmem j⟩ := by rw [← hφ₂]; rfl
    rw [this, ← hb, Basis.coord_apply, Basis.repr_self]
  have d00 : φ₁ (v 0) = 1 := by rw [q1]; simp
  have d01 : φ₁ (v 1) = 0 := by rw [q1]; simp
  have d10 : φ₂ (v 0) = 0 := by rw [q2]; simp
  have d11 : φ₂ (v 1) = 1 := by rw [q2]; simp
  simp only [hv, Matrix.cons_val_zero, Matrix.cons_val_one, map_add, map_smul,
    smul_eq_mul] at d00 d01 d10 d11
  set A11 := φ₁ a₁; set A12 := φ₁ a₂; set A21 := φ₂ a₁; set A22 := φ₂ a₂
  set B11 := φ₁ b₁; set B12 := φ₁ b₂; set B21 := φ₂ b₁; set B22 := φ₂ b₂
  have ev (t : K) (ht : t ∈ T) :
      (A11 * A22 - A12 * A21) + (A11 * B22 + B11 * A22 - A12 * B21 - B12 * A21) * t +
        (B11 * B22 - B12 * B21) * t ^ 2 = 0 := by
    have := minor_eq_zero_of_not_li (hdep t ht) φ₁ φ₂
    simp only [map_add, map_smul, smul_eq_mul] at this
    linear_combination this
  set c0 := A11 * A22 - A12 * A21 with hc0d
  set c1 := A11 * B22 + B11 * A22 - A12 * B21 - B12 * A21 with hc1d
  set c2 := B11 * B22 - B12 * B21 with hc2d
  have e1 := ev t₁ h₁
  have e2 := ev t₂ h₂
  have e3 := ev t₃ h₃
  have k12 : c1 + c2 * (t₁ + t₂) = 0 := by
    have : (t₁ - t₂) * (c1 + c2 * (t₁ + t₂)) = 0 := by linear_combination e1 - e2
    exact (mul_eq_zero.mp this).resolve_left (sub_ne_zero.mpr h12)
  have k13 : c1 + c2 * (t₁ + t₃) = 0 := by
    have : (t₁ - t₃) * (c1 + c2 * (t₁ + t₃)) = 0 := by linear_combination e1 - e3
    exact (mul_eq_zero.mp this).resolve_left (sub_ne_zero.mpr h13)
  have hc2 : c2 = 0 := by
    have : (t₂ - t₃) * c2 = 0 := by linear_combination k12 - k13
    exact (mul_eq_zero.mp this).resolve_left (sub_ne_zero.mpr h23)
  have hc1 : c1 = 0 := by linear_combination k12 - (t₁ + t₂) * hc2
  have hc0 : c0 = 0 := by linear_combination e1 - t₁ * hc1 - t₁ ^ 2 * hc2
  have : (1 : K) = 0 := by
    linear_combination (-(x * A22 + y * B22)) * d00 - d11 + (x * A21 + y * B21) * d01 +
      x ^ 2 * hc0 + x * y * hc1 + y ^ 2 * hc2 - x ^ 2 * hc0d - x * y * hc1d - y ^ 2 * hc2d
  exact one_ne_zero this

/-- §2.2, second step, for multiplication operators: let `dim U = 2` and suppose that for three
distinct `t` the map `y ↦ (a₁ + t a₂) y + U` on `U` has a nonzero kernel vector. Then every
member `x a₁ + z a₂` of the pencil has a nonzero kernel vector, i.e. the pencil has rank
at most one. -/
theorem pencil_kernel_all {U : Submodule K (Fin r → K)} (hU : finrank K U = 2)
    (a₁ a₂ : Fin r → K) {T : Finset K} (hT : 2 < T.card)
    (hker : ∀ t ∈ T, ∃ y ∈ U, y ≠ 0 ∧ (a₁ + t • a₂) * y ∈ U) (x z : K) :
    ∃ y ∈ U, y ≠ 0 ∧ (x • a₁ + z • a₂) * y ∈ U := by
  let bs := Module.finBasisOfFinrankEq K U hU
  set y₁ : Fin r → K := (bs 0 : Fin r → K)
  set y₂ : Fin r → K := (bs 1 : Fin r → K)
  have hy₁ : y₁ ∈ U := (bs 0).2
  have hy₂ : y₂ ∈ U := (bs 1).2
  have hli (α β : K) (h : α • y₁ + β • y₂ = 0) : α = 0 ∧ β = 0 := by
    have h' : α • bs 0 + β • bs 1 = 0 := Subtype.ext (by simpa using h)
    have := Fintype.linearIndependent_iff.mp bs.linearIndependent ![α, β]
      (by rw [Fin.sum_univ_two]; simpa using h')
    exact ⟨by simpa using this 0, by simpa using this 1⟩
  let π := U.mkQ
  have hnd : ∀ t ∈ T, ¬ LinearIndependent K
      ![π (a₁ * y₁) + t • π (a₂ * y₁), π (a₁ * y₂) + t • π (a₂ * y₂)] := by
    intro t ht hind
    obtain ⟨y, hy, hy0, hya⟩ := hker t ht
    obtain ⟨c, hc⟩ : ∃ c, c = bs.repr ⟨y, hy⟩ := ⟨_, rfl⟩
    have hsum : y = c 0 • y₁ + c 1 • y₂ := by
      have := bs.sum_repr ⟨y, hy⟩
      rw [Fin.sum_univ_two] at this
      have := congrArg Subtype.val this
      simpa [hc, y₁, y₂] using this.symm
    have hzero : c 0 • (π (a₁ * y₁) + t • π (a₂ * y₁)) +
        c 1 • (π (a₁ * y₂) + t • π (a₂ * y₂)) = 0 := by
      have : π ((a₁ + t • a₂) * y) = 0 := (Submodule.Quotient.mk_eq_zero U).mpr hya
      rw [hsum] at this
      rw [← this]
      simp only [π, ← map_smul, ← map_add]
      congr 1
      funext i
      simp only [Pi.add_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul]
      ring
    obtain ⟨h0, h1⟩ := LinearIndependent.pair_iff.mp hind _ _ hzero
    exact hy0 (by rw [hsum, h0, h1, zero_smul, zero_smul, add_zero])
  have := pencil_minor (π (a₁ * y₁)) (π (a₁ * y₂)) (π (a₂ * y₁)) (π (a₂ * y₂)) hT hnd x z
  rw [LinearIndependent.pair_iff] at this
  push Not at this
  obtain ⟨α, β, hab, hne⟩ := this
  refine ⟨α • y₁ + β • y₂, U.add_mem (U.smul_mem _ hy₁) (U.smul_mem _ hy₂), ?_, ?_⟩
  · intro h0
    obtain ⟨h1, h2⟩ := hli α β h0
    exact hne h1 h2
  · apply (Submodule.Quotient.mk_eq_zero U).mp
    change π _ = 0
    rw [← hab]
    simp only [π, ← map_smul, ← map_add]
    congr 1
    funext i
    simp only [Pi.add_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul]
    ring

/-- `y ↦ a y + U` on `U`. -/
def mulQ (U : Submodule K (Fin r → K)) (a : Fin r → K) : ↥U →ₗ[K] (Fin r → K) ⧸ U :=
  U.mkQ ∘ₗ LinearMap.mulLeft K a ∘ₗ U.subtype

theorem mulQ_apply (U : Submodule K (Fin r → K)) (a : Fin r → K) (y : ↥U) :
    mulQ U a y = U.mkQ (a * y) := rfl

/-- A map on a plane with a nonzero kernel vector has rank at most one. -/
theorem rank_le_one_of_ker {U : Submodule K (Fin r → K)} {Q : Type*} [AddCommGroup Q]
    [Module K Q] (f : ↥U →ₗ[K] Q) (hU : finrank K U = 2) {y : ↥U} (hy : y ≠ 0)
    (hf : f y = 0) : finrank K (LinearMap.range f) ≤ 1 := by
  have h := LinearMap.finrank_range_add_finrank_ker f
  have hne : LinearMap.ker f ≠ ⊥ := fun hb => hy ((Submodule.eq_bot_iff _).mp hb y hf)
  have := Submodule.finrank_eq_zero.not.mpr hne
  omega

/-- Two directions `(1, t)`, `(1, t')` with `t ≠ t'` are independent. -/
theorem indep_dir {t t' : K} (h : t ≠ t') :
    LinearIndependent K ![(![1, t] : Fin 2 → K), ![1, t']] := by
  rw [LinearIndependent.pair_iff]
  intro a b hab
  have e0 := congrFun hab 0
  have e1 := congrFun hab 1
  simp at e0 e1
  have hb : b * (t' - t) = 0 := by linear_combination e1 - t * e0
  have hb0 := (mul_eq_zero.mp hb).resolve_right (sub_ne_zero.mpr (Ne.symm h))
  exact ⟨by linear_combination e0 - hb0, hb0⟩

/-- A ternary quadratic form with coefficients in the monomial order
`X₀², X₀X₁, X₀X₂, X₁², X₁X₂, X₂²`. -/
def quadForm (q : Fin 6 → K) (x : Fin 3 → K) : K :=
  q 0 * x 0 ^ 2 + q 1 * x 0 * x 1 + q 2 * x 0 * x 2 + q 3 * x 1 ^ 2 + q 4 * x 1 * x 2 +
    q 5 * x 2 ^ 2

/-- Its directional derivative `∑ vᵢ ∂ᵢQ(x)`. -/
def quadDir (q : Fin 6 → K) (x v : Fin 3 → K) : K :=
  2 * q 0 * x 0 * v 0 + q 1 * (x 0 * v 1 + v 0 * x 1) + q 2 * (x 0 * v 2 + v 0 * x 2) +
    2 * q 3 * x 1 * v 1 + q 4 * (x 1 * v 2 + v 1 * x 2) + 2 * q 5 * x 2 * v 2

theorem quadForm_line (q : Fin 6 → K) (p v : Fin 3 → K) (s : K) :
    quadForm q (p + s • v) = quadForm q p + s * quadDir q p v + s ^ 2 * quadForm q v := by
  simp only [quadForm, quadDir, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
  ring

theorem quadDir_line (q : Fin 6 → K) (p v : Fin 3 → K) (s : K) :
    quadDir q (p + s • v) v = quadDir q p v + 2 * s * quadForm q v := by
  simp only [quadForm, quadDir, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
  ring

/-- A quadratic form vanishing at every point has zero coefficients. -/
theorem quadForm_eq_zero {q : Fin 6 → K} (h : ∀ x, quadForm q x = 0) : q = 0 := by
  have e (a b c : K) := h ![a, b, c]
  simp only [quadForm, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two] at e
  have h0 := e 1 0 0
  have h3 := e 0 1 0
  have h5 := e 0 0 1
  have h1 := e 1 1 0
  have h2 := e 1 0 1
  have h4 := e 0 1 1
  norm_num at h0 h3 h5 h1 h2 h4
  funext i
  fin_cases i <;> simp
  · exact h0
  · linear_combination h1 - h0 - h3
  · linear_combination h2 - h0 - h5
  · exact h3
  · linear_combination h4 - h3 - h5
  · exact h5

/-- §3.1 of `chatgpt-c16.md`, gradient theorem for two quadrics (`2 ≠ 0`): if
`Q ∂ᵢQ′ = Q′ ∂ᵢQ` (here in directional form at every point) and `Q ≠ 0`, then `Q′` is a
multiple of `Q`. Proof by restriction to lines: for `R = Q′ − cQ` with `R(p) = 0 ≠ Q(p)`,
`Q(p + sv) R′(s) − R(p + sv) Q′(s) = Q(p)R_v(p) + 2Q(p)R(v)s + (…)s²` vanishes identically. -/
theorem quad_gradient (hTwo : (2 : K) ≠ 0) {q q' : Fin 6 → K}
    (h : ∀ x v, quadForm q x * quadDir q' x v = quadForm q' x * quadDir q x v) (hq : q ≠ 0) :
    ∃ c : K, q' = c • q := by
  obtain ⟨p, hp⟩ : ∃ p, quadForm q p ≠ 0 := by
    by_contra hc
    push Not at hc
    exact hq (quadForm_eq_zero hc)
  set c := quadForm q' p / quadForm q p
  refine ⟨c, ?_⟩
  set R := q' - c • q with hRdef
  have hRf (x : Fin 3 → K) : quadForm R x = quadForm q' x - c * quadForm q x := by
    simp only [hRdef, quadForm, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]; ring
  have hRd (x v : Fin 3 → K) : quadDir R x v = quadDir q' x v - c * quadDir q x v := by
    simp only [hRdef, quadDir, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]; ring
  have hR (x v : Fin 3 → K) : quadForm q x * quadDir R x v = quadForm R x * quadDir q x v := by
    rw [hRf, hRd]
    linear_combination h x v
  have hRp : quadForm R p = 0 := by
    rw [hRf, div_mul_cancel₀ _ hp, sub_self]
  have hzero (v : Fin 3 → K) : quadForm R v = 0 := by
    have e (s : K) := hR (p + s • v) v
    simp only [quadForm_line, quadDir_line, hRp] at e
    have e0 := e 0
    have e1 := e 1
    have e2 := e (-1)
    have g1 : quadDir R p v = 0 := by
      have : quadForm q p * quadDir R p v = 0 := by linear_combination e0
      exact (mul_eq_zero.mp this).resolve_left hp
    have : (2 * 2 * quadForm q p) * quadForm R v = 0 := by
      rw [g1] at e1 e2
      linear_combination e1 - e2
    have h4 : (2 * 2 * quadForm q p) ≠ 0 := mul_ne_zero (mul_ne_zero hTwo hTwo) hp
    exact (mul_eq_zero.mp this).resolve_left h4
  have := quadForm_eq_zero hzero
  rw [hRdef, sub_eq_zero] at this
  exact this

/-- The gradient commutator `κ(Q, Q′)(x, v) = Q(x)·D_vQ′(x) − Q′(x)·D_vQ(x)`. -/
def quadComm (q q' : Fin 6 → K) (x v : Fin 3 → K) : K :=
  quadForm q x * quadDir q' x v - quadForm q' x * quadDir q x v

/-- `κ` is bilinear and alternating: on combinations of three quadrics it is given by the
`2 × 2` minors of the coefficient vectors. -/
theorem quadComm_comb (Q : Fin 3 → Fin 6 → K) (a b : Fin 3 → K) (x v : Fin 3 → K) :
    quadComm (∑ i, a i • Q i) (∑ i, b i • Q i) x v =
      (a 0 * b 1 - a 1 * b 0) * quadComm (Q 0) (Q 1) x v +
        (a 0 * b 2 - a 2 * b 0) * quadComm (Q 0) (Q 2) x v +
          (a 1 * b 2 - a 2 * b 1) * quadComm (Q 1) (Q 2) x v := by
  simp only [quadComm, quadForm, quadDir, Fin.sum_univ_three, Pi.add_apply, Pi.smul_apply,
    smul_eq_mul]
  ring

/-- §3.1 of `chatgpt-c16.md`, last step (`2 ≠ 0`): for three independent quadrics, the
commutators `κ(Q₀,Q₁)`, `κ(Q₀,Q₂)`, `κ(Q₁,Q₂)` satisfy no nontrivial linear relation.
(A nonzero element of `∧²` of a three-dimensional space is decomposable, and the gradient
theorem forbids a vanishing commutator of two independent quadrics.) -/
theorem quad_triple_false (hTwo : (2 : K) ≠ 0) {Q : Fin 3 → Fin 6 → K}
    (hQ : LinearIndependent K Q) {α β γ : K} (hne : α ≠ 0 ∨ β ≠ 0 ∨ γ ≠ 0)
    (hrel : ∀ x v, α * quadComm (Q 0) (Q 1) x v + β * quadComm (Q 0) (Q 2) x v +
      γ * quadComm (Q 1) (Q 2) x v = 0) : False := by
  -- a decomposable representative `a ∧ b` of `(α, β, γ)`
  obtain ⟨a, b, ha, hb, hmin⟩ : ∃ a b : Fin 3 → K, a ≠ 0 ∧ (∀ c : K, b ≠ c • a) ∧
      ∀ x v, quadComm (∑ i, a i • Q i) (∑ i, b i • Q i) x v = 0 := by
    by_cases hα : α = 0
    · by_cases hβ : β = 0
      · have hγ : γ ≠ 0 := by tauto
        refine ⟨![0, 1, 0], ![0, 0, γ], fun h => by simpa using congrFun h 1,
          fun c h => hγ (by simpa using congrFun h 2), fun x v => ?_⟩
        rw [quadComm_comb]
        have := hrel x v
        simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
          Matrix.vecHead, Matrix.vecTail, hα, hβ] at this ⊢
        simp only [Function.comp_apply, Fin.succ_zero_eq_one,
          Matrix.cons_val_zero, Matrix.cons_val_one] at this ⊢
        linear_combination this
      · refine ⟨![1, γ / β, 0], ![0, 0, β], fun h => by simpa using congrFun h 0,
          fun c h => ?_, fun x v => ?_⟩
        · have h0 := congrFun h 0
          have h2 := congrFun h 2
          simp at h0 h2
          exact hβ h2
        · rw [quadComm_comb]
          have := hrel x v
          simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
            Matrix.vecHead, Matrix.vecTail, hα] at this ⊢
          simp only [Function.comp_apply, Fin.succ_zero_eq_one,
            Matrix.cons_val_zero, Matrix.cons_val_one] at this ⊢
          have e : γ / β * β = γ := div_mul_cancel₀ γ hβ
          linear_combination this + quadComm (Q 1) (Q 2) x v * e
    · refine ⟨![1, 0, -γ / α], ![0, α, β], fun h => by simpa using congrFun h 0,
        fun c h => ?_, fun x v => ?_⟩
      · have h0 := congrFun h 0
        have h1 := congrFun h 1
        simp at h0 h1
        exact hα h1
      · rw [quadComm_comb]
        have := hrel x v
        simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
          Matrix.vecHead, Matrix.vecTail] at this ⊢
        simp only [Function.comp_apply, Fin.succ_zero_eq_one,
          Matrix.cons_val_zero, Matrix.cons_val_one] at this ⊢
        have e : -γ / α * α = -γ := div_mul_cancel₀ (-γ) hα
        linear_combination this - quadComm (Q 1) (Q 2) x v * e
  -- the two combinations are independent; the gradient theorem gives a contradiction
  have hP0 : ∑ i, a i • Q i ≠ 0 := by
    intro h0
    exact ha (funext fun i => Fintype.linearIndependent_iff.mp hQ a h0 i)
  obtain ⟨c, hc⟩ := quad_gradient hTwo (q := ∑ i, a i • Q i) (q' := ∑ i, b i • Q i)
    (fun x v => by have := hmin x v; unfold quadComm at this; linear_combination this) hP0
  have hlin := Fintype.linearIndependent_iff.mp hQ (b - c • a) (by
    simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul, sub_smul, mul_smul,
      Finset.sum_sub_distrib, ← Finset.smul_sum]
    rw [hc, sub_self])
  exact hb c (funext fun i => by
    have := hlin i
    simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul] at this
    simpa [sub_eq_zero] using this)

end Interp

section L3

variable {K : Type u} [Field K] {m r : ℕ} (M : BilinearAlgorithm K 3 2 m r)

/-- Support lemma L3, interpolation part: under `FiberProp`, a space supported on `Ω` that is
invariant under a direction `a_λ` separating the `a`-points of `Ω` is invariant under every
`b_i`. -/
theorem L3_interp (hF : FiberProp M) {lam : Fin 2 → K}
    (hsep : ∀ t ∈ Om M, ∀ t' ∈ Om M, lVec M lam t = lVec M lam t' →
      aVec M 1 t = aVec M 1 t' ∧ aVec M 2 t = aVec M 2 t')
    {U : Submodule K (Fin r → K)} (hUS : U ≤ KOn (Om M))
    (ha : ∀ x ∈ U, lVec M lam * x ∈ U) (i : Fin 3) {x : Fin r → K} (hx : x ∈ U) :
    bVec M i * x ∈ U :=
  mul_mem_of_interp hUS ha (fun t ht t' ht' h => by
    obtain ⟨e1, e2⟩ := hsep t ht t' ht' h
    exact fiber_b_const M hF ht e1 e2 i) hx

end L3

section Ratio

variable {k : Type v} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N

/-- §2.1 of `chatgpt-c16.md` (every characteristic): the branch in which `U` is invariant under
the ratio `r_c = c_μ/c_λ` of two independent directions is impossible. Hypotheses: both
directions have `c ≠ 0` on `Ω` and `ν = 0`, `dim U = 2`, `B + R_λ = 4`, `a_b = 0`, and `W ≠ 0`. -/
theorem ratio_invariant_branch_false (hm : Moves alg M) (hs : Scaled M) {l l' : Fin 2 → F}
    (hind : LinearIndependent F ![l, l']) (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0)
    (hν : ∀ h : H M, onSet (Yset M) (uOnH M l h) = 0)
    (hν' : ∀ h : H M, onSet (Yset M) (uOnH M l' h) = 0) (hu : uDim M = 2)
    (hBR : bE M + rE M l = 4) (haB : aB M = 0)
    (hinv : ∀ x ∈ R328.Usp M, (fun t => cLam M l' t / cLam M l t) * x ∈ R328.Usp M)
    {h : V} (hW : h ∈ V0 M) (h0 : h ≠ 0) : False := by
  classical
  set rc : V := fun t => cLam M l' t / cLam M l t with hrc
  set lv : V := R328.lVec M l' - rc * R328.lVec M l with hlv
  have hc (t : Fin r) (ht : t ∈ Om M) : cLam M l' t = rc t * cLam M l t := by
    simp only [rc]; field_simp [hnz t ht]
  -- the support of `h` on `Ω`
  let S : Finset (Fin r) := Finset.univ.filter fun t => t ∈ Om M ∧ h t ≠ 0
  have hS : ∀ t ∈ S, ∃ x ∈ R328.Usp M, x t ≠ 0 := by
    intro t ht
    obtain ⟨htO, hht⟩ := (Finset.mem_filter.mp ht).2
    by_contra hcon
    push Not at hcon
    exact hht (support_W M hs l hnz hν hu hBR hW htO hcon)
  have hcard := card_pairs_le (fun x hx => hinv x hx)
    (fun x hx => ell_invariant M hs hnz hν hν' hu hBR haB hinv hx) S hS
  rw [show finrank F (R328.Usp M) = 2 from hu] at hcard
  have hmemS {t : Fin r} (ht : t ∈ Om M) (hh : h t ≠ 0) : t ∈ S :=
    Finset.mem_filter.mpr ⟨Finset.mem_univ t, ht, hh⟩
  by_cases hA : ∃ r₀ : F, ∀ t ∈ S, rc t = r₀
  · -- one ratio value: `c_μ h = r₀ c_λ h` on `Ω`
    obtain ⟨r₀, hr₀⟩ := hA
    have := support_line_ratio hm hs hW h0 ![1, 0, 0] hind r₀ (fun t ht => by
      by_cases hh : h t = 0
      · left; simp [hh]
      · right; rw [hc t ht, hr₀ t (hmemS ht hh)])
    exact one_ne_zero (congrFun this 0)
  · -- two ratio values: one class lies on the line `a_μ − r₁a_λ = ℓ₁`
    push Not at hA
    obtain ⟨t₁, ht₁, -⟩ := hA 0
    obtain ⟨t₂, ht₂, hne⟩ := hA (rc t₁)
    set p : Fin r → F × F := fun t => (rc t, lv t)
    have hthird : ∀ t ∈ S, p t = p t₁ ∨ p t = p t₂ := by
      intro t ht
      by_contra hcon
      push Not at hcon
      have h12 : p t₂ ≠ p t₁ := fun e => hne (congrArg Prod.fst e)
      have hsub : ({p t₁, p t₂, p t} : Finset (F × F)) ⊆ S.image p := by
        intro z hz
        simp only [Finset.mem_insert, Finset.mem_singleton] at hz
        rcases hz with rfl | rfl | rfl
        · exact Finset.mem_image_of_mem p ht₁
        · exact Finset.mem_image_of_mem p ht₂
        · exact Finset.mem_image_of_mem p ht
      have h3 : ({p t₁, p t₂, p t} : Finset (F × F)).card = 3 := by
        rw [Finset.card_insert_of_notMem, Finset.card_pair hcon.2.symm]
        simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
        exact ⟨h12.symm, hcon.1.symm⟩
      have := Finset.card_le_card hsub
      have hc2 : (S.image p).card ≤ 2 := hcard
      omega
    obtain ⟨r₁, hr₁⟩ : ∃ r₁, r₁ = rc t₁ := ⟨_, rfl⟩
    obtain ⟨ℓ₁, hℓ₁⟩ : ∃ ℓ₁, ℓ₁ = lv t₁ := ⟨_, rfl⟩
    let L : Fin 3 → F := ![-ℓ₁, l' 0 - r₁ * l 0, l' 1 - r₁ * l 1]
    have hL := support_line_ratio hm hs hW h0 L hind (rc t₂) (fun t ht => by
      by_cases hh : h t = 0
      · left; simp [hh]
      · rcases hthird t (hmemS ht hh) with e | e
        · left
          have e1 : rc t = r₁ := (congrArg Prod.fst e).trans hr₁.symm
          have e2 : lv t = ℓ₁ := (congrArg Prod.snd e).trans hℓ₁.symm
          have : affEval M L t = 0 := by
            simp only [affEval, L, Matrix.cons_val_zero, Matrix.cons_val_one,
              Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons]
            have e2' : R328.lVec M l' t - rc t * R328.lVec M l t = ℓ₁ := e2
            rw [e1] at e2'
            simp only [R328.lVec, Pi.add_apply, Pi.smul_apply, smul_eq_mul] at e2'
            linear_combination e2'
          rw [this, zero_mul]
        · right
          have e1 : rc t = rc t₂ := congrArg Prod.fst e
          rw [hc t ht, e1])
    have h1 : l' 0 = r₁ * l 0 := by
      have := congrFun hL 1
      simp [L] at this
      linear_combination this
    have h2 : l' 1 = r₁ * l 1 := by
      have := congrFun hL 2
      simp [L] at this
      linear_combination this
    have hdep : l' = r₁ • l := by
      funext i; fin_cases i
      · simpa using h1
      · simpa using h2
    have := LinearIndependent.pair_iff.mp hind r₁ (-1) (by
      rw [hdep]; simp)
    exact one_ne_zero (neg_eq_zero.mp this.2)

/-- §2.3 of `chatgpt-c16.md` (every characteristic): a common kernel vector of the pencil,
`0 ≠ f ∈ U` with `fP₁ ⊆ U`, is impossible. Hypotheses: `FiberProp`, a direction `λ` with
`c_λ ≠ 0` on `Ω` that separates the `a`-points of `Ω`, `ν = 0`, `dim U = 2`, `B + R_λ = 4`,
`a_b = 0`, and `W ≠ 0`. -/
theorem common_kernel_false (hm : Moves alg M) (hs : Scaled M) (hF : FiberProp M)
    {l : Fin 2 → F}
    (hsep : ∀ t ∈ Om M, ∀ t' ∈ Om M, lVec M l t = lVec M l t' →
      aVec M 1 t = aVec M 1 t' ∧ aVec M 2 t = aVec M 2 t')
    (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0)
    (hν : ∀ h : H M, onSet (Yset M) (uOnH M l h) = 0) (hu : uDim M = 2)
    (hBR : bE M + rE M l = 4) (haB : aB M = 0) {f : V} (hf : f ∈ R328.Usp M) (hf0 : f ≠ 0)
    (h1 : aVec M 1 * f ∈ R328.Usp M) (h2 : aVec M 2 * f ∈ R328.Usp M)
    {h : V} (hW : h ∈ V0 M) (h0 : h ≠ 0) : False := by
  classical
  have hfΩ : ∀ t, t ∉ Om M → f t = 0 := mem_KOn.mp (Submodule.mem_inf.mp hf).2
  have hbot : bInv M = ⊥ := Submodule.finrank_eq_zero.mp haB
  have hlf : lVec M l * f ∈ R328.Usp M := by
    have : lVec M l * f = l 0 • (aVec M 1 * f) + l 1 • (aVec M 2 * f) := by
      funext t; simp [R328.lVec]; ring
    rw [this]
    exact (R328.Usp M).add_mem ((R328.Usp M).smul_mem _ h1) ((R328.Usp M).smul_mem _ h2)
  -- `f` and `a_λ f` are independent: otherwise `b₀f ∈ U` by L3, against `a_b = 0`
  have hind : LinearIndependent F ![f, lVec M l * f] := by
    rw [LinearIndependent.pair_iff]
    intro c d hcd
    by_cases hd : d = 0
    · subst hd
      simp only [zero_smul, add_zero] at hcd
      exact ⟨(smul_eq_zero.mp hcd).resolve_right hf0, rfl⟩
    · exfalso
      have heig : lVec M l * f = (-c / d) • f := by
        have : d • (lVec M l * f) = -(c • f) := eq_neg_of_add_eq_zero_right hcd
        funext t
        have ht := congrFun this t
        simp only [Pi.smul_apply, smul_eq_mul, Pi.neg_apply, Pi.mul_apply] at ht ⊢
        field_simp
        linear_combination ht
      obtain ⟨e, he⟩ := fiber_b_mul M hF hsep hfΩ heig 0
      have hmem : f ∈ bInv M := ⟨hf, by
        change bVec M 0 * f ∈ R328.Usp M
        rw [he]; exact (R328.Usp M).smul_mem _ hf⟩
      rw [hbot, Submodule.mem_bot] at hmem
      exact hf0 hmem
  -- hence `U = span (f, a_λ f)`, and `U` vanishes wherever `f` does
  have hspan : Submodule.span F (Set.range ![f, lVec M l * f]) = R328.Usp M := by
    apply Submodule.eq_of_le_of_finrank_eq
    · rw [Submodule.span_le]
      rintro _ ⟨i, rfl⟩
      fin_cases i
      · exact hf
      · exact hlf
    · rw [finrank_span_eq_card hind]
      unfold uDim at hu
      simpa using hu.symm
  have hvan : ∀ t, f t = 0 → ∀ x ∈ R328.Usp M, x t = 0 := by
    intro t ht x hx
    rw [← hspan, Submodule.mem_span_range_iff_exists_fun] at hx
    obtain ⟨c, rfl⟩ := hx
    simp [Fin.sum_univ_two, ht]
  -- `f, a₁f, a₂f` are dependent in the plane `U`
  let v : Fin 3 → R328.Usp M := ![⟨f, hf⟩, ⟨_, h1⟩, ⟨_, h2⟩]
  have hdep : ¬ LinearIndependent F v := by
    intro hv
    have := hv.fintype_card_le_finrank
    simp only [Fintype.card_fin] at this
    unfold uDim at hu
    omega
  rw [Fintype.not_linearIndependent_iff] at hdep
  obtain ⟨L, hL, i₀, hi₀⟩ := hdep
  have hLf : ∀ t, affEval M L t * f t = 0 := by
    intro t
    have := congrArg (fun w : R328.Usp M => (w : V) t) hL
    simp only [affEval]
    simp [Fin.sum_univ_three, v] at this
    linear_combination this
  -- `l ≠ 0`, since `f ≠ 0` is supported on `Ω`
  have hl : l ≠ 0 := by
    intro hl0
    obtain ⟨t, ht⟩ := Function.ne_iff.mp hf0
    have htΩ : t ∈ Om M := by by_contra hc; exact ht (hfΩ t hc)
    apply hnz t htΩ
    simp [hl0, cLam]
  have hL0 := support_line hm hs hW h0 L hl (fun t ht => by
    by_cases hft : f t = 0
    · rw [support_W M hs l hnz hν hu hBR hW ht (hvan t hft), mul_zero, mul_zero]
    · rw [(mul_eq_zero.mp (hLf t)).resolve_right hft, zero_mul, mul_zero])
  exact hi₀ (congrFun hL0 i₀)

/-- §2.4 of `chatgpt-c16.md` (every characteristic): the common image line, `dim UP₁ ≤ 3`, is
impossible under the hypotheses of `common_kernel_false` and a second direction `μ`
independent of `λ`. -/
theorem image_line_false (hm : Moves alg M) (hs : Scaled M) (hF : FiberProp M)
    {l l' : Fin 2 → F} (hind : LinearIndependent F ![l, l'])
    (hsep : ∀ t ∈ Om M, ∀ t' ∈ Om M, lVec M l t = lVec M l t' →
      aVec M 1 t = aVec M 1 t' ∧ aVec M 2 t = aVec M 2 t')
    (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0)
    (hν : ∀ h : H M, onSet (Yset M) (uOnH M l h) = 0) (hu : uDim M = 2)
    (hBR : bE M + rE M l = 4) (haB : aB M = 0)
    (hP1 : finrank F (subP1 M (R328.Usp M)) ≤ 3)
    {h : V} (hW : h ∈ V0 M) (h0 : h ≠ 0) : False := by
  classical
  set U := R328.Usp M with hUdef
  set a := lVec M l with ha
  set a' := lVec M l' with ha'
  have hUΩ : U ≤ KOn (Om M) := inf_le_right
  have hbot : bInv M = ⊥ := Submodule.finrank_eq_zero.mp haB
  have hlv (l'' : Fin 2 → F) (x : V) :
      lVec M l'' * x = l'' 0 • (aVec M 1 * x) + l'' 1 • (aVec M 2 * x) := by
    funext t; simp [R328.lVec]; ring
  have m0 {x : V} (hx : x ∈ U) : x ∈ subP1 M U := Submodule.mem_sup_left (Submodule.mem_sup_left hx)
  have mL (l'' : Fin 2 → F) {x : V} (hx : x ∈ U) : lVec M l'' * x ∈ subP1 M U := by
    rw [hlv]
    exact (subP1 M U).add_mem ((subP1 M U).smul_mem _
      (Submodule.mem_sup_left (Submodule.mem_sup_right ⟨x, hx, rfl⟩)))
      ((subP1 M U).smul_mem _ (Submodule.mem_sup_right ⟨x, hx, rfl⟩))
  have hfΩ {f : V} (hf : f ∈ U) : ∀ t, t ∉ Om M → f t = 0 := mem_KOn.mp (hUΩ hf)
  -- (i) `U` is not invariant under `a_λ`: otherwise L3 gives `b₀U ⊆ U`
  have hnot : ¬ ∀ x ∈ U, a * x ∈ U := by
    intro hinv
    have hle : U ≤ bInv M := fun x hx => ⟨hx, L3_interp M hF hsep hUΩ hinv 0 hx⟩
    rw [hbot, le_bot_iff] at hle
    have : uDim M = 0 := by unfold uDim; rw [← hUdef, hle, finrank_bot]
    omega
  -- (ii) a kernel vector `f` of `x ↦ a_λx + U`
  let φ : V →ₗ[F] V ⧸ U := U.mkQ ∘ₗ LinearMap.mulLeft F a
  have hr := YangN3Teil3.finrank_map_add_finrank_inf_ker φ U
  have hmapφ : U.map φ ≤ (subP1 M U).map U.mkQ := by
    rintro _ ⟨x, hx, rfl⟩
    exact ⟨a * x, mL l hx, rfl⟩
  have hp := YangN3Teil3.finrank_map_mkQ_add (subP1 M U) U fun x hx => m0 hx
  have h1 := Submodule.finrank_mono hmapφ
  have hUdim : finrank F U = 2 := hu
  have hne : U ⊓ LinearMap.ker φ ≠ ⊥ := by
    intro hb
    rw [hb, finrank_bot] at hr
    omega
  obtain ⟨f, ⟨hf, hfk⟩, hf0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hne
  have haf : a * f ∈ U := by
    have : U.mkQ (a * f) = 0 := hfk
    exact (Submodule.Quotient.mk_eq_zero U).mp this
  -- (iii) `U = span (f, a f)`
  have hind2 : LinearIndependent F ![f, a * f] := by
    rw [LinearIndependent.pair_iff]
    intro c d hcd
    by_cases hd : d = 0
    · subst hd
      simp only [zero_smul, add_zero] at hcd
      exact ⟨(smul_eq_zero.mp hcd).resolve_right hf0, rfl⟩
    · exfalso
      have heig : lVec M l * f = (-c / d) • f := by
        have : d • (a * f) = -(c • f) := eq_neg_of_add_eq_zero_right hcd
        funext t
        have ht := congrFun this t
        simp only [Pi.smul_apply, smul_eq_mul, Pi.neg_apply, Pi.mul_apply] at ht ⊢
        field_simp
        linear_combination ht
      obtain ⟨e, he⟩ := fiber_b_mul M hF hsep (hfΩ hf) heig 0
      have hmem : f ∈ bInv M := ⟨hf, by
        change bVec M 0 * f ∈ R328.Usp M
        rw [he]; exact (R328.Usp M).smul_mem _ hf⟩
      rw [hbot, Submodule.mem_bot] at hmem
      exact hf0 hmem
  have hspan : Submodule.span F (Set.range ![f, a * f]) = U := by
    apply Submodule.eq_of_le_of_finrank_eq
    · rw [Submodule.span_le]
      rintro _ ⟨i, rfl⟩
      fin_cases i
      · exact hf
      · exact haf
    · rw [finrank_span_eq_card hind2]
      simpa using hUdim.symm
  have hUmem {x : V} (hx : x ∈ U) : ∃ c₀ c₁ : F, x = c₀ • f + c₁ • (a * f) := by
    rw [← hspan, Submodule.mem_span_range_iff_exists_fun] at hx
    obtain ⟨c, rfl⟩ := hx
    exact ⟨c 0, c 1, by simp [Fin.sum_univ_two]⟩
  have hvan : ∀ t, f t = 0 → ∀ x ∈ U, x t = 0 := by
    intro t ht x hx
    obtain ⟨c₀, c₁, rfl⟩ := hUmem hx
    simp [ht]
  -- (iv) `a² f ∉ U`
  have ha2 : a * (a * f) ∉ U := by
    intro h2
    apply hnot
    intro x hx
    obtain ⟨c₀, c₁, rfl⟩ := hUmem hx
    have : a * (c₀ • f + c₁ • (a * f)) = c₀ • (a * f) + c₁ • (a * (a * f)) := by
      funext t; simp; ring
    rw [this]
    exact U.add_mem (U.smul_mem _ haf) (U.smul_mem _ h2)
  -- (v) `UP₁ = span (f, a f, a² f)`
  set S3 := Submodule.span F (Set.range ![f, a * f, a * (a * f)]) with hS3
  have hfS3 : f ∈ S3 := Submodule.subset_span ⟨0, rfl⟩
  have hafS3 : a * f ∈ S3 := Submodule.subset_span ⟨1, rfl⟩
  have ha2S3 : a * (a * f) ∈ S3 := Submodule.subset_span ⟨2, rfl⟩
  have hUS3 : U ≤ S3 := by
    intro x hx
    obtain ⟨c₀, c₁, rfl⟩ := hUmem hx
    exact S3.add_mem (S3.smul_mem _ hfS3) (S3.smul_mem _ hafS3)
  have hS3P : S3 ≤ subP1 M U := by
    rw [hS3, Submodule.span_le]
    rintro _ ⟨i, rfl⟩
    fin_cases i
    · exact m0 hf
    · exact m0 haf
    · exact mL l haf
  have hlt : U < S3 := lt_of_le_of_ne hUS3 fun e => ha2 (e ▸ ha2S3)
  have h3 := Submodule.finrank_lt_finrank_of_lt hlt
  have hS3eq : S3 = subP1 M U := by
    apply Submodule.eq_of_le_of_finrank_le hS3P
    omega
  have hS3mem {x : V} (hx : x ∈ S3) :
      ∃ c : Fin 3 → F, x = c 0 • f + c 1 • (a * f) + c 2 • (a * (a * f)) := by
    rw [hS3, Submodule.mem_span_range_iff_exists_fun] at hx
    obtain ⟨c, rfl⟩ := hx
    exact ⟨c, by simp [Fin.sum_univ_three]⟩
  -- the support of `f`
  let S : Finset (Fin r) := Finset.univ.filter fun t => f t ≠ 0
  have hSΩ {t : Fin r} (ht : t ∈ S) : t ∈ Om M := by
    by_contra hc
    exact (Finset.mem_filter.mp ht).2 (hfΩ hf t hc)
  have hfS {t : Fin r} (ht : t ∈ S) : f t ≠ 0 := (Finset.mem_filter.mp ht).2
  by_cases hN : 4 ≤ (S.image a).card
  · -- (vi) many `a`-values: `a_μ = c₀ + c₁a_λ` on the support of `f`
    obtain ⟨c, hc⟩ := hS3mem (hS3eq ▸ mL l' hf : a' * f ∈ S3)
    obtain ⟨d, hd⟩ := hS3mem (hS3eq ▸ mL l' haf : a' * (a * f) ∈ S3)
    have pc (t : Fin r) (ht : t ∈ S) : a' t = c 0 + c 1 * a t + c 2 * a t ^ 2 := by
      have := congrFun hc t
      simp only [Pi.mul_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul] at this
      have hft := hfS ht
      have e : (a' t - (c 0 + c 1 * a t + c 2 * a t ^ 2)) * f t = 0 := by
        linear_combination this
      exact sub_eq_zero.mp ((mul_eq_zero.mp e).resolve_right hft)
    have pd (t : Fin r) (ht : t ∈ S) : a' t * a t = d 0 + d 1 * a t + d 2 * a t ^ 2 := by
      have := congrFun hd t
      simp only [Pi.mul_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul] at this
      have hft := hfS ht
      have e : (a' t * a t - (d 0 + d 1 * a t + d 2 * a t ^ 2)) * f t = 0 := by
        linear_combination this
      exact sub_eq_zero.mp ((mul_eq_zero.mp e).resolve_right hft)
    let Pc : Polynomial F := Polynomial.C (c 2) * Polynomial.X ^ 3 +
      Polynomial.C (c 1 - d 2) * Polynomial.X ^ 2 + Polynomial.C (c 0 - d 1) * Polynomial.X +
        Polynomial.C (-d 0)
    have hPc : Pc = 0 := by
      apply Polynomial.eq_zero_of_natDegree_lt_card_of_eval_eq_zero Pc
        (f := fun y : ↥(S.image a) => (y : F)) Subtype.val_injective
      · rintro ⟨y, hy⟩
        obtain ⟨t, ht, rfl⟩ := Finset.mem_image.mp hy
        simp only [Pc, Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_C,
          Polynomial.eval_pow, Polynomial.eval_X]
        linear_combination pd t ht - a t * pc t ht
      · have : Pc.natDegree ≤ 3 := Polynomial.natDegree_cubic_le
        simp only [Fintype.card_coe]
        omega
    have hc2 : c 2 = 0 := by
      have := congrArg (fun P : Polynomial F => P.coeff 3) hPc
      simp only [Pc, Polynomial.coeff_add, Polynomial.coeff_C_mul_X_pow,
        Polynomial.coeff_C_mul_X, Polynomial.coeff_C, Polynomial.coeff_zero] at this
      norm_num at this
      exact this
    let L : Fin 3 → F := ![-c 0, l' 0 - c 1 * l 0, l' 1 - c 1 * l 1]
    have hl : l ≠ 0 := by
      intro hl0
      obtain ⟨t, ht⟩ := Function.ne_iff.mp hf0
      have htΩ : t ∈ Om M := by by_contra hc'; exact ht (hfΩ hf t hc')
      apply hnz t htΩ
      simp [hl0, cLam]
    have hL0 := support_line hm hs hW h0 L hl (fun t ht => by
      by_cases hft : f t = 0
      · rw [support_W M hs l hnz hν hu hBR hW ht (hvan t hft), mul_zero, mul_zero]
      · have e := pc t (Finset.mem_filter.mpr ⟨Finset.mem_univ t, hft⟩)
        rw [hc2] at e
        have : affEval M L t = 0 := by
          simp only [affEval, L, Matrix.cons_val_zero, Matrix.cons_val_one,
            Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons]
          simp only [ha', ha, R328.lVec, Pi.add_apply, Pi.smul_apply, smul_eq_mul] at e
          linear_combination e
        rw [this, zero_mul, mul_zero])
    have e1 : l' 0 = c 1 * l 0 := by
      have := congrFun hL0 1
      simp [L] at this
      linear_combination this
    have e2 : l' 1 = c 1 * l 1 := by
      have := congrFun hL0 2
      simp [L] at this
      linear_combination this
    have hdep : l' = c 1 • l := by
      funext i; fin_cases i
      · simpa using e1
      · simpa using e2
    have := LinearIndependent.pair_iff.mp hind (c 1) (-1) (by rw [hdep]; simp)
    exact one_ne_zero (neg_eq_zero.mp this.2)
  · -- (vii) few `a`-values: `b₀f, b₀af ∈ span (f, af, a²f)`, so `dim (U + b₀U) ≤ 3`
    push Not at hN
    have hfun (g : V) (hg : ∀ t ∈ S, ∀ t' ∈ S, a t = a t' → g t = g t') : g * f ∈ S3 := by
      obtain ⟨p, hpdeg, hp⟩ := exists_interp_deg S a g hg
      have hnat : p.natDegree < 3 := by
        by_cases hp0 : p = 0
        · simp [hp0]
        · have : p.degree < 3 := lt_of_lt_of_le hpdeg (by exact_mod_cast (by omega : (S.image a).card ≤ 3))
          exact (Polynomial.natDegree_lt_iff_degree_lt hp0).mpr this
      have : g * f = p.coeff 0 • f + p.coeff 1 • (a * f) + p.coeff 2 • (a * (a * f)) := by
        funext t
        simp only [Pi.mul_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
        by_cases hft : f t = 0
        · simp [hft]
        · rw [← hp t (Finset.mem_filter.mpr ⟨Finset.mem_univ t, hft⟩),
            Polynomial.eval_eq_sum_range' hnat]
          simp [Finset.sum_range_succ]
          ring
      rw [this]
      exact S3.add_mem (S3.add_mem (S3.smul_mem _ hfS3) (S3.smul_mem _ hafS3))
        (S3.smul_mem _ ha2S3)
    have hb0const : ∀ t ∈ S, ∀ t' ∈ S, a t = a t' → bVec M 0 t = bVec M 0 t' := by
      intro t ht t' ht' e
      obtain ⟨e1, e2⟩ := hsep t (hSΩ ht) t' (hSΩ ht') e
      exact fiber_b_const M hF (hSΩ ht) e1 e2 0
    have hb1 : bVec M 0 * f ∈ S3 := hfun _ hb0const
    have hb2 : bVec M 0 * (a * f) ∈ S3 := by
      have : bVec M 0 * (a * f) = (bVec M 0 * a) * f := by ring
      rw [this]
      exact hfun _ fun t ht t' ht' e => by
        simp only [Pi.mul_apply]; rw [hb0const t ht t' ht' e, e]
    have hD : U ⊔ U.map (LinearMap.mulLeft F (bVec M 0)) ≤ S3 := by
      refine sup_le hUS3 ?_
      rintro _ ⟨x, hx, rfl⟩
      obtain ⟨c₀, c₁, rfl⟩ := hUmem hx
      have : bVec M 0 * (c₀ • f + c₁ • (a * f)) =
          c₀ • (bVec M 0 * f) + c₁ • (bVec M 0 * (a * f)) := by
        funext t; simp; ring
      change bVec M 0 * (c₀ • f + c₁ • (a * f)) ∈ S3
      rw [this]
      exact S3.add_mem (S3.smul_mem _ hb1) (S3.smul_mem _ hb2)
    obtain ⟨-, -, hDdim, hab⟩ := pair_saturation M hs l hnz hν hu hBR
    have h4 := Submodule.finrank_mono hD
    have h5 := Submodule.finrank_mono hS3P
    rw [← hUdef] at hDdim
    omega

/-- On `Ω`, `c_{(1,t)}` vanishes for at most finitely many `t`. -/
theorem exists_bad_c (hs : Scaled M) :
    ∃ Bad : Finset F, ∀ t ∉ Bad, ∀ p ∈ Om M, cLam M ![1, t] p ≠ 0 := by
  classical
  refine ⟨(Om M).image fun p => -cVec M 1 p / cVec M 2 p, fun t ht p hp h => ?_⟩
  have he : cLam M ![1, t] p = cVec M 1 p + t * cVec M 2 p := by simp [cLam]
  rw [he] at h
  by_cases h2 : cVec M 2 p = 0
  · have h1 : cVec M 1 p = 0 := by simpa [h2] using h
    have hY := ((scaled_basics_gen M hs).2.2.2.2 p).mpr ⟨h1, h2⟩
    have hO := satzG_mem_Om.mp hp
    omega
  · apply ht
    refine Finset.mem_image.mpr ⟨p, hp, ?_⟩
    rw [div_eq_iff h2]
    linear_combination -h

/-- All but finitely many directions `(1, t)` separate the `a`-points of `Ω`. -/
theorem exists_bad_sep :
    ∃ Bad : Finset F, ∀ t ∉ Bad, ∀ p ∈ Om M, ∀ p' ∈ Om M,
      lVec M ![1, t] p = lVec M ![1, t] p' →
        aVec M 1 p = aVec M 1 p' ∧ aVec M 2 p = aVec M 2 p' := by
  classical
  refine ⟨(Om M ×ˢ Om M).image fun q =>
      -(aVec M 1 q.1 - aVec M 1 q.2) / (aVec M 2 q.1 - aVec M 2 q.2),
    fun t ht p hp p' hp' h => ?_⟩
  have he (q : Fin r) : lVec M ![1, t] q = aVec M 1 q + t * aVec M 2 q := by simp [lVec]
  rw [he, he] at h
  by_cases h2 : aVec M 2 p = aVec M 2 p'
  · rw [h2] at h
    exact ⟨by linear_combination h, h2⟩
  · exfalso
    apply ht
    refine Finset.mem_image.mpr ⟨(p, p'), Finset.mem_product.mpr ⟨hp, hp'⟩, ?_⟩
    rw [div_eq_iff (sub_ne_zero.mpr h2)]
    linear_combination -h

/-- §2 of `chatgpt-c16.md`, assembled: in the profile `g = 0`, `d = 1`, `s = 3`, with the
fibre property, the defect `B = 4` is impossible (every characteristic). -/
theorem c16_B_ne_four (hm : Moves alg M) (hs : Scaled M) (hF : FiberProp M) (hg : g M = 0)
    (hd : d M = 1) (hsv : s M = 3) : bE M ≠ 4 := by
  classical
  intro hB
  let : Infinite F := infinite_ratFunc k
  set U := R328.Usp M with hUdef
  -- `W ≠ 0`
  obtain ⟨h, hW, h0⟩ : ∃ h ∈ V0 M, h ≠ 0 := by
    have hfr : finrank F (V0 M) ≠ 0 := by
      have : s M = (finrank F (V0 M) : ℤ) := rfl
      omega
    exact Submodule.exists_mem_ne_zero_of_ne_bot (fun hb => hfr (by rw [hb, finrank_bot]))
  -- three good, separating directions `(1, t)`
  obtain ⟨B1, hB1⟩ := exists_bad_c (M := M) hs
  obtain ⟨B2, hB2⟩ := exists_bad_sep (M := M)
  have hinf : (Set.univ \ (↑(B1 ∪ B2) : Set F)).Infinite :=
    Set.infinite_univ.sdiff (Finset.finite_toSet _)
  obtain ⟨T, hTsub, hTcard⟩ := hinf.exists_subset_card_eq 3
  have good (t : F) (ht : t ∈ T) :
      (∀ p ∈ Om M, cLam M ![1, t] p ≠ 0) ∧
        (∀ p ∈ Om M, ∀ p' ∈ Om M, lVec M ![1, t] p = lVec M ![1, t] p' →
          aVec M 1 p = aVec M 1 p' ∧ aVec M 2 p = aVec M 2 p') := by
    have hn : t ∉ B1 ∪ B2 := by
      have := (hTsub ht).2
      simpa using this
    exact ⟨hB1 t (fun h' => hn (Finset.mem_union_left _ h')),
      hB2 t (fun h' => hn (Finset.mem_union_right _ h'))⟩
  have hyp (t : F) (ht : t ∈ T) := c16_B4_hypotheses hm hs hg hd ![1, t] (good t ht).1 hB
  have hlv (t : F) : lVec M ![1, t] = aVec M 1 + t • aVec M 2 := by
    funext p; simp [lVec]
  obtain ⟨t₀, ht₀⟩ : ∃ t, t ∈ T := Finset.card_pos.mp (by omega)
  obtain ⟨t₁, ht₁, h01⟩ := Finset.exists_mem_ne (by omega : 1 < T.card) t₀
  obtain ⟨hν₀, hu, hBR₀, haB⟩ := hyp t₀ ht₀
  by_cases hA : ∃ t ∈ T, ∃ t' ∈ T, t ≠ t' ∧
      ∀ x ∈ U, (fun p => cLam M ![1, t'] p / cLam M ![1, t] p) * x ∈ U
  · -- §2.1
    obtain ⟨t, ht, t', ht', hne, hinv⟩ := hA
    obtain ⟨hν, -, hBR, -⟩ := hyp t ht
    obtain ⟨hν', -, -, -⟩ := hyp t' ht'
    exact ratio_invariant_branch_false hm hs (indep_dir hne) (good t ht).1 hν hν' hu hBR haB
      hinv hW h0
  · push Not at hA
    have hU2 : finrank F U = 2 := hu
    -- every good direction has a kernel vector (§2.2, first step)
    have hker : ∀ t ∈ T, ∃ y ∈ U, y ≠ 0 ∧ (aVec M 1 + t • aVec M 2) * y ∈ U := by
      intro t ht
      obtain ⟨t', ht', hne⟩ := Finset.exists_mem_ne (by omega : 1 < T.card) t
      obtain ⟨x, hx, hnot⟩ := hA t ht t' ht' (Ne.symm hne)
      obtain ⟨hν, -, hBR, -⟩ := hyp t ht
      obtain ⟨hν', -, -, -⟩ := hyp t' ht'
      obtain ⟨y, hy, hy0, hly⟩ := pencil_kernel M hs (good t ht).1 hν hν' hu hBR hx hnot
      exact ⟨y, hy, hy0, by rwa [hlv] at hly⟩
    have hall := pencil_kernel_all hU2 (aVec M 1) (aVec M 2) (by omega : 2 < T.card) hker
    -- rank ≤ 1 for `M₁`, `M₂`, `M₁ + M₂`
    have rk (x z : F) : finrank F (LinearMap.range (x • mulQ U (aVec M 1) + z • mulQ U (aVec M 2)))
        ≤ 1 := by
      obtain ⟨y, hy, hy0, hya⟩ := hall x z
      refine rank_le_one_of_ker _ hU2 (y := ⟨y, hy⟩) (fun e => hy0 (congrArg Subtype.val e)) ?_
      rw [LinearMap.add_apply, LinearMap.smul_apply, LinearMap.smul_apply, mulQ_apply,
        mulQ_apply, ← map_smul, ← map_smul, ← map_add, Submodule.mkQ_apply,
        Submodule.Quotient.mk_eq_zero]
      convert hya using 1
      funext p
      simp only [Pi.add_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul]
      ring
    have r1 : finrank F (LinearMap.range (mulQ U (aVec M 1))) ≤ 1 := by
      have := rk 1 0
      rwa [one_smul, zero_smul, add_zero] at this
    have r2 : finrank F (LinearMap.range (mulQ U (aVec M 2))) ≤ 1 := by
      have := rk 0 1
      rwa [one_smul, zero_smul, zero_add] at this
    have r12 : finrank F (LinearMap.range (mulQ U (aVec M 1) + mulQ U (aVec M 2))) ≤ 1 := by
      have := rk 1 1
      rwa [one_smul, one_smul] at this
    rcases pencil_rank_one hU2 _ _ r1 r2 r12 with ⟨x, hx0, h1, h2⟩ | hline
    · -- §2.3
      have m1 : aVec M 1 * (x : V) ∈ U := by
        rw [mulQ_apply, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero] at h1
        exact h1
      have m2 : aVec M 2 * (x : V) ∈ U := by
        rw [mulQ_apply, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero] at h2
        exact h2
      obtain ⟨hν, -, hBR, -⟩ := hyp t₀ ht₀
      exact common_kernel_false hm hs hF (good t₀ ht₀).2 (good t₀ ht₀).1 hν hu hBR haB x.2
        (fun e => hx0 (Subtype.ext e)) m1 m2 hW h0
    · -- §2.4
      have hmap : (subP1 M U).map U.mkQ ≤
          LinearMap.range (mulQ U (aVec M 1)) ⊔ LinearMap.range (mulQ U (aVec M 2)) := by
        rw [subP1, Submodule.map_sup, Submodule.map_sup]
        refine sup_le (sup_le ?_ ?_) ?_
        · rintro _ ⟨y, hy, rfl⟩
          rw [Submodule.mkQ_apply, (Submodule.Quotient.mk_eq_zero U).mpr hy]
          exact Submodule.zero_mem _
        · rintro _ ⟨_, ⟨y, hy, rfl⟩, rfl⟩
          exact Submodule.mem_sup_left ⟨⟨y, hy⟩, rfl⟩
        · rintro _ ⟨_, ⟨y, hy, rfl⟩, rfl⟩
          exact Submodule.mem_sup_right ⟨⟨y, hy⟩, rfl⟩
      have hle : U ≤ subP1 M U := le_sup_left.trans le_sup_left
      have hq := YangN3Teil3.finrank_map_mkQ_add (subP1 M U) U hle
      have hm' := Submodule.finrank_mono hmap
      have hP1 : finrank F (subP1 M U) ≤ 3 := by omega
      obtain ⟨hν, -, hBR, -⟩ := hyp t₀ ht₀
      exact image_line_false hm hs hF (indep_dir (Ne.symm h01)) (good t₀ ht₀).2
        (good t₀ ht₀).1 hν hu hBR haB hP1 hW h0

/-- `c16_B_ne_four` with the fibre property of the moving frame from that of `alg`
(`moving_fiberProp`, package 6/15). -/
theorem c16_B_ne_four_of_alg (hsa : Scaled alg) (hfa : FiberProp alg) (hm : Moves alg M)
    (hs : Scaled M) (hg : g M = 0) (hd : d M = 1) (hsv : s M = 3) : bE M ≠ 4 :=
  c16_B_ne_four hm hs (moving_fiberProp hsa hfa hs hm) hg hd hsv

end Ratio

section Koszul

variable {k : Type v} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N

/-- The linear form `l₀x₀ + l₁x₁ + l₂x₂`. -/
def linE (l : Fin 3 → F) (x : Fin 3 → F) : F := l 0 * x 0 + l 1 * x 1 + l 2 * x 2

/-- The rows of the gradient matrix: `∂ᵢQ(x) = linE (gradLin Q i) x`. -/
def gradLin (q : Fin 6 → F) : Fin 3 → Fin 3 → F :=
  ![![2 * q 0, q 1, q 2], ![q 1, 2 * q 3, q 4], ![q 2, q 4, 2 * q 5]]

/-- The cubic `x ↦ κ(Q,Q')(x, eᵢ)` as a coefficient vector in the order of `toP10`. -/
def commCoeff (q q' : Fin 6 → F) (i : Fin 3) : Fin 10 → F :=
  lqCoeff (gradLin q' i) q - lqCoeff (gradLin q i) q'

theorem eval_commCoeff (q q' : Fin 6 → F) (i : Fin 3) (x : Fin 3 → F) :
    MvPolynomial.eval x (toP10 (commCoeff q q' i)) =
      quadForm q x * linE (gradLin q' i) x - quadForm q' x * linE (gradLin q i) x := by
  rw [commCoeff, toP10_sub, toP10_lqCoeff, toP10_lqCoeff, map_sub, map_mul, map_mul,
    eval_toP3, eval_toP3, eval_toP6, eval_toP6]
  simp only [quadForm, linE]
  ring

theorem eval_toP10_comb (a b : F) (c c' : Fin 10 → F) (x : Fin 3 → F) :
    MvPolynomial.eval x (toP10 (a • c + b • c')) =
      a * MvPolynomial.eval x (toP10 c) + b * MvPolynomial.eval x (toP10 c') := by
  simp only [toP10, Pi.add_apply, Pi.smul_apply, smul_eq_mul, map_add, map_mul,
    MvPolynomial.eval_C, MvPolynomial.eval_X]
  ring

theorem eval_toP10_zero (x : Fin 3 → F) : MvPolynomial.eval x (toP10 (0 : Fin 10 → F)) = 0 := by
  simp [toP10]

/-- `κ(Q,Q')(x,v) = Σᵢ vᵢ κ(Q,Q')(x,eᵢ)`. -/
theorem quadComm_eq (q q' : Fin 6 → F) (x v : Fin 3 → F) :
    quadComm q q' x v = ∑ i, v i * (quadForm q x * linE (gradLin q' i) x -
      quadForm q' x * linE (gradLin q i) x) := by
  simp only [quadComm, quadDir, quadForm, linE, gradLin, Fin.sum_univ_three,
    Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons,
    Matrix.tail_cons]
  ring

/-- `q ↦ Σ_b q_b (P₂)_b h₀ ∈ H` for `h₀ ∈ I`: the quadrics times `h₀`. -/
def quadP {h₀ : V} (hI : h₀ ∈ Isp M) : (Fin 6 → F) →ₗ[F] H M :=
  Fintype.linearCombination F (fun b => (⟨quadWeight M b * h₀, quad_mul_mem_H hI b⟩ : H M))

theorem quadP_apply {h₀ : V} (hI : h₀ ∈ Isp M) (q : Fin 6 → F) (t : Fin r) :
    ((quadP hI q : H M) : V) t = h₀ t * quadForm q (ptv M t) := by
  rw [quadP, Fintype.linearCombination_apply, Submodule.coe_sum, Finset.sum_apply,
    Fin.sum_univ_six]
  simp only [Submodule.coe_smul, Pi.smul_apply, smul_eq_mul, Pi.mul_apply, quadWeight, ptv,
    quadForm, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
    Matrix.cons_val, Matrix.head_cons, Matrix.tail_cons, Pi.one_apply]
  ring

/-- §3.1 of `chatgpt-c16.md`, step 2 (`2 ≠ 0`): three independent quadrics `Q` with
`Q·h₀ ∈ H_e` for `0 ≠ h₀ ∈ I` are impossible in the branch `ν = 0`, `q_Y = 0`, `dim EE = 1`.
The Koszul tuples `Q_j Q_i h₀ − Q_i Q_j h₀` lie in `K₂(E)`; their gradient tuples are
`h₀ κ(Q_i,Q_j)(·, eₐ)`; `grad_pair_dependent` and (10) give a linear relation between
`κ(Q₀,Q₁)` and `κ(Q₀,Q₂)`, which `quad_triple_false` forbids. -/
theorem koszul_false (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) ≠ 0)
    (hY0 : ∀ i : Fin 2, ∀ h : H M, onSet (Yset M) (uOnH M (direction i) h) = 0)
    (hqY : qY M = 0) (hEE : finrank F (EE M) = 1) {h₀ : V} (hI : h₀ ∈ Isp M) (h0 : h₀ ≠ 0)
    {Q : Fin 3 → Fin 6 → F} (hQ : LinearIndependent F Q)
    (hE : ∀ i, psi M (quadP hI (Q i)) = 0) : False := by
  classical
  let Pe : Fin 3 → HE M := fun i => ⟨quadP hI (Q i), LinearMap.mem_ker.mpr (hE i)⟩
  let xs : Fin 3 → Fin 3 → Fin 6 → HE M := fun i j b => Q j b • Pe i - Q i b • Pe j
  have hval (i j : Fin 3) (b : Fin 6) (t : Fin r) :
      (((xs i j b : HE M) : H M) : V) t =
        h₀ t * (Q j b * quadForm (Q i) (ptv M t) - Q i b * quadForm (Q j) (ptv M t)) := by
    simp only [xs, Pe, Submodule.coe_sub, Submodule.coe_smul, Pi.sub_apply, Pi.smul_apply,
      smul_eq_mul, quadP_apply]
    ring
  have hx (i j : Fin 3) : ∑ b, quadWeight M b * (((xs i j b : HE M) : H M) : V) = 0 := by
    funext t
    rw [Finset.sum_apply, Fin.sum_univ_six]
    simp only [Pi.mul_apply, hval, quadWeight, quadForm, ptv, Matrix.cons_val_zero,
      Matrix.cons_val_one, Matrix.cons_val_two, Matrix.cons_val, Matrix.head_cons,
      Matrix.tail_cons, Pi.one_apply, Pi.zero_apply]
    ring
  have hgrad (i j : Fin 3) (a : Fin 3) (t : Fin r) :
      gradV M (fun b => (((xs i j b : HE M) : H M) : V)) a t =
        h₀ t * (quadForm (Q i) (ptv M t) * linE (gradLin (Q j) a) (ptv M t) -
          quadForm (Q j) (ptv M t) * linE (gradLin (Q i) a) (ptv M t)) := by
    fin_cases a <;>
    · simp only [gradV, linE, gradLin, ptv, Pi.add_apply, Pi.mul_apply, Pi.smul_apply,
        smul_eq_mul, hval, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
        Matrix.head_cons, Matrix.tail_cons, Fin.zero_eta, Fin.mk_one,
        Fin.reduceFinMk]
      ring
  obtain ⟨l₁, l₂, hl, hrel⟩ :=
    grad_pair_dependent hs hY0 hqY hEE (xs 0 1) (xs 0 2) (hx 0 1) (hx 0 2)
  have hcub (a : Fin 3) (x : Fin 3 → F) :
      l₁ * (quadForm (Q 0) x * linE (gradLin (Q 1) a) x -
          quadForm (Q 1) x * linE (gradLin (Q 0) a) x) +
        l₂ * (quadForm (Q 0) x * linE (gradLin (Q 2) a) x -
          quadForm (Q 2) x * linE (gradLin (Q 0) a) x) = 0 := by
    have hc0 := cubic_form_zero hm (Isp_le_V0 hI) h0
      (l₁ • commCoeff (Q 0) (Q 1) a + l₂ • commCoeff (Q 0) (Q 2) a) (fun t => by
        rw [eval_toP10_comb, eval_commCoeff, eval_commCoeff]
        have := congrFun (congrFun hrel a) t
        simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply, hgrad] at this
        linear_combination this)
    have := eval_toP10_comb l₁ l₂ (commCoeff (Q 0) (Q 1) a) (commCoeff (Q 0) (Q 2) a) x
    rw [hc0, eval_toP10_zero, eval_commCoeff, eval_commCoeff] at this
    linear_combination -this
  refine quad_triple_false hTwo hQ (α := l₁) (β := l₂) (γ := 0)
    (by rcases hl with h | h <;> tauto) (fun x v => ?_)
  rw [quadComm_eq, quadComm_eq, Fin.sum_univ_three, Fin.sum_univ_three]
  linear_combination v 0 * hcub 0 x + v 1 * hcub 1 x + v 2 * hcub 2 x

/-- §3.1 of `chatgpt-c16.md` (`2 ≠ 0`): in profile C16, `B = 3` is impossible. -/
theorem c16_B_ne_three (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) ≠ 0) (hg : g M = 0)
    (hd : d M = 1) (hn : n M = 7) (hsv : s M = 3) : bE M ≠ 3 := by
  classical
  intro hB
  obtain ⟨l, hgood, hI1, -, -, hEE, hqY, hYl, -, -⟩ := c16_B3_branch hm hs hTwo hg hd hn hsv hB
  have hY0 : ∀ i : Fin 2, ∀ h : H M, onSet (Yset M) (uOnH M (direction i) h) = 0 := by
    have hz : finrank F (LinearMap.range ((onSet (Yset M)).comp (uOnH M l))) = 0 := by
      have : LinearMap.range ((onSet (Yset M)).comp (uOnH M l)) = ⊥ := by
        rw [LinearMap.range_eq_bot]
        ext h
        exact congrFun (hYl h) _
      rw [this, finrank_bot]
    intro i h
    have hi := (hgood.2.2 i).trans hz.le
    have hbot := LinearMap.range_eq_bot.mp
      (Submodule.finrank_eq_zero.mp (Nat.le_zero.mp hi))
    exact LinearMap.congr_fun hbot h
  have : Nontrivial (Isp M) := Module.nontrivial_of_finrank_pos (R := F) (by rw [hI1]; norm_num)
  obtain ⟨⟨h₀, hI⟩, hne⟩ := exists_ne (0 : Isp M)
  have h0 : h₀ ≠ 0 := fun h => hne (Subtype.ext h)
  let φ : (Fin 6 → F) →ₗ[F] V := (psi M).comp (quadP hI)
  have hrange : finrank F (LinearMap.range φ) ≤ 3 := by
    rw [← hB]
    exact Submodule.finrank_mono (LinearMap.range_comp_le_range _ _)
  have hker : 3 ≤ finrank F (LinearMap.ker φ) := by
    have := LinearMap.finrank_range_add_finrank_ker φ
    rw [Module.finrank_fin_fun] at this
    omega
  let b := Module.finBasis F (LinearMap.ker φ)
  let Q : Fin 3 → Fin 6 → F := fun i => (b (Fin.castLE hker i) : Fin 6 → F)
  have hQ : LinearIndependent F Q := by
    have h1 := (b.linearIndependent.comp _ (Fin.castLE_injective hker)).map'
      (LinearMap.ker φ).subtype (Submodule.ker_subtype _)
    exact h1
  have hE : ∀ i, psi M (quadP hI (Q i)) = 0 := fun i => by
    have h2 := (b (Fin.castLE hker i)).2
    rw [LinearMap.mem_ker] at h2
    exact h2
  exact koszul_false hm hs hTwo hY0 hqY hEE hI h0 hQ hE

end Koszul

end YangBounds.Slope.Brent

open YangBounds.Slope.Brent in
#print axioms pencil_rank_one
open YangBounds.Slope.Brent in
#print axioms exists_interp
#print axioms YangBounds.Slope.Brent.exists_interp_deg
#print axioms YangBounds.Slope.Brent.c16_B4_hypotheses
#print axioms YangBounds.Slope.Brent.qY_le_ell
#print axioms YangBounds.Slope.Brent.c16_B3_branch
#print axioms YangBounds.Slope.Brent.EE_relation
#print axioms YangBounds.Slope.Brent.theta_grad
#print axioms YangBounds.Slope.Brent.grad_pair_dependent
#print axioms YangBounds.Slope.Brent.quad_gradient
#print axioms YangBounds.Slope.Brent.quad_triple_false
#print axioms YangBounds.Slope.Brent.koszul_false
#print axioms YangBounds.Slope.Brent.c16_B_ne_three
#print axioms YangBounds.Slope.Brent.pencil_minor
#print axioms YangBounds.Slope.Brent.pencil_kernel_all
#print axioms YangBounds.Slope.Brent.c16_B_ne_four
#print axioms YangBounds.Slope.Brent.c16_B_ne_four_of_alg
open YangBounds.Slope.Brent in
#print axioms polyAt_mul_mem
open YangBounds.Slope.Brent in
#print axioms mul_mem_of_interp
open YangBounds.Slope.Brent in
#print axioms card_values_le
open YangBounds.Slope.Brent in
#print axioms card_pairs_le
open YangBounds.Slope.Brent in
#print axioms L2_ratio_const
open YangBounds.Slope.Brent in
#print axioms L3_interp
open YangBounds.Slope.Brent in
#print axioms ratio_invariant_branch_false
open YangBounds.Slope.Brent in
#print axioms common_kernel_false
open YangBounds.Slope.Brent in
#print axioms image_line_false
open YangBounds.Slope.Brent in
#print axioms kernel_count
open YangBounds.Slope.Brent in
#print axioms kernel_count_K2
open YangBounds.Slope.Brent in
#print axioms six_n_sub_B_le
open YangBounds.Slope.Brent in
#print axioms finrank_K2_eq
open YangBounds.Slope.Brent in
#print axioms sq_minors_independent
open YangBounds.Slope.Brent in
#print axioms row_identity
open YangBounds.Slope.Brent in
#print axioms triangle_coupling
open YangBounds.Slope.Brent in
#print axioms brentU_eq_ext
open YangBounds.Slope.Brent in
#print axioms fiber_b_const
open YangBounds.Slope.Brent in
#print axioms fiber_b_mul
open YangBounds.Slope.Brent in
#print axioms cLam_mul_eq_zero
open YangBounds.Slope.Brent in
#print axioms support_line
open YangBounds.Slope.Brent in
#print axioms support_line_ratio
open YangBounds.Slope.Brent in
#print axioms prodCoeff_eq_zero
open YangBounds.Slope.Brent in
#print axioms support_two_lines
open YangBounds.Slope.Brent in
#print axioms c16_restriction
open YangBounds.Slope.Brent in
#print axioms inner_dim_le_one
open YangBounds.Slope.Brent in
#print axioms HP2_le_of_inner
open YangBounds.Slope.Brent in
#print axioms c16_inner_B_ne_two
open YangBounds.Slope.Brent in
#print axioms finrank_HP2_add_le
open YangBounds.Slope.Brent in
#print axioms c16_HP2_le
open YangBounds.Slope.Brent in
#print axioms c16_B_ne_two
open YangBounds.Slope.Brent in
#print axioms aU_le_d
open YangBounds.Slope.Brent in
#print axioms uDim_le_aU_add_q
open YangBounds.Slope.Brent in
#print axioms uDim_le_d_add_q
open YangBounds.Slope.Brent in
#print axioms aB_le_aU
open YangBounds.Slope.Brent in
#print axioms finrank_U_sup_bU
open YangBounds.Slope.Brent in
#print axioms brent_sum_top
open YangBounds.Slope.Brent in
#print axioms ell_eq
open YangBounds.Slope.Brent in
#print axioms brentU_Y_mem
open YangBounds.Slope.Brent in
#print axioms nu_le_ell
open YangBounds.Slope.Brent in
#print axioms d_sub_aU_le_ell
open YangBounds.Slope.Brent in
#print axioms eps_le_nu_add_u
open YangBounds.Slope.Brent in
#print axioms sig_le_u
open YangBounds.Slope.Brent in
#print axioms bE_le_U_sup_bU
open YangBounds.Slope.Brent in
#print axioms rE_le_aB
open YangBounds.Slope.Brent in
#print axioms pair_saturation
open YangBounds.Slope.Brent in
#print axioms ratio_invariant
open YangBounds.Slope.Brent in
#print axioms support_W
open YangBounds.Slope.Brent in
#print axioms mix_mem_U
open YangBounds.Slope.Brent in
#print axioms uOnH_ratio
open YangBounds.Slope.Brent in
#print axioms ell_invariant
open YangBounds.Slope.Brent in
#print axioms pencil_kernel

namespace YangBounds

/-- The integer filter of §4.1 of `chatgpt-restprofile-15-16.md` for `C16`
(`(v,g,d,e,h*,n,s) = (4,0,1,0,0,7,3)`), as a finite case check. The hypotheses are the
inequalities the prose cites; they are assumed here, not derived in Lean: (4) (Paket 14), (16) with `η ≤ 1`, `dim HP₂ ≤ 21` from (25)/(27),
the budget (21) with `ℓ = 1 + q − u` and `a_U ≤ d = 1`, (22) for `ν = 0`, the pair image `B + R ≤ 2u` for `ν = 0`,
and the Paket-14 lift `s ≤ t` for `R = ν = 0`, `B = 2t`. The conclusion is the branch list of
§4.1: `B ∈ {3, 4}`, `t ≤ 1`, the `ν = 1` branch `(u, q, σ, ε, B, R) = (1, 1, 1, 2, 3, 0)`, and for
`ν = 0`: `(u, q, a_U) = (2, 1, 1)`, `R = 1 ⇒ (B, ε, σ, a_b) = (3, 2, 2, 1)`,
`B = 4 ⇒ (R, ε, σ, a_b) = (0, 2, 2, 0)`. -/
theorem c16_integer_filter {B R ν t u q aU ab ε σ HP2 η : ℤ}
    (h0 : 0 ≤ B ∧ 0 ≤ R ∧ 0 ≤ ν ∧ 0 ≤ t ∧ 0 ≤ u ∧ 0 ≤ q ∧ 0 ≤ aU ∧ 0 ≤ ab ∧ 0 ≤ ε ∧
      0 ≤ σ ∧ 0 ≤ η)
    -- (4) with `g = 0`, `d = 1`, `s = 3`
    (hst : 3 ≤ t + B) (htt : 2 * t ≤ B + min 1 (min (2 * R) (2 * ν)))
    (hBR : B + R ≤ ε + σ) (hε : ε ≤ 2) (hq : q ≤ 1)
    (hνσ : ν + σ ≤ 2)
    -- (16) with `h* = 0`, `n = 7`, `s = 3`, and `η ≤ 1`; `dim HP₂ ≤ 21` from (25)/(27)
    (h16 : 6 * (7 - B) ≤ HP2 + 3 * B + 3 * η - 3) (hη : η ≤ 1) (hHP : HP2 ≤ 21)
    -- (21), with `ℓ = 1 + q − u`
    (hνℓ : ν ≤ 1 + q - u) (hdℓ : 1 - aU ≤ 1 + q - u) (hud : u ≤ 1 + q)
    (haU : aU ≤ 1)
    (hεν : ε - ν ≤ u) (hσu : σ ≤ u)
    -- (22) and the pair image for `ν = 0`
    (h22 : ν = 0 → B ≤ 2 * u - ab ∧ R ≤ ab) (hpair : ν = 0 → B + R ≤ 2 * u)
    -- `ν > 0`: the directional error on `Y` has rank `ν ≤ ℓ`, and `a_U = 0` forces `ν ≥ 1`
    (hνU : R = 1 → aU = 0 → 1 ≤ ν)
    -- Paket 14: `R = ν = 0` and `B = 2t` give `s ≤ t`
    (hlift : R = 0 → ν = 0 → B = 2 * t → 3 ≤ t) :
    (B = 3 ∨ B = 4) ∧ t ≤ 1 ∧
      (0 < ν → u = 1 ∧ q = 1 ∧ ν = 1 ∧ σ = 1 ∧ ε = 2 ∧ B = 3 ∧ R = 0) ∧
      (ν = 0 → u = 2 ∧ q = 1 ∧ aU = 1 ∧
        (R = 1 → B = 3 ∧ ε = 2 ∧ σ = 2 ∧ ab = 1) ∧
        (B = 4 → R = 0 ∧ ε = 2 ∧ σ = 2 ∧ ab = 0)) := by
  obtain ⟨hB0, hR0, hν0, ht0, hu0, hq0, haU0, hab0, hε0, hσ0, hη0⟩ := h0
  have hm1 : min 1 (min (2 * R) (2 * ν)) ≤ 1 := min_le_left _ _
  have hm2 : min 1 (min (2 * R) (2 * ν)) ≤ 2 * R := (min_le_right _ _).trans (min_le_left _ _)
  have hm3 : min 1 (min (2 * R) (2 * ν)) ≤ 2 * ν := (min_le_right _ _).trans (min_le_right _ _)
  by_cases hν : ν = 0
  · obtain ⟨h22a, h22b⟩ := h22 hν
    have hp2 := hpair hν
    have hlift' := hlift
    subst hν
    have hmin : min 1 (min (2 * R) (2 * (0 : ℤ))) ≤ 0 := by omega
    by_cases hR : R = 0
    · subst hR
      have := hlift rfl rfl
      omega
    · omega
  · have hνpos : 0 < ν := by omega
    omega
end YangBounds

#print axioms YangBounds.c16_integer_filter

namespace YangBounds

open YangBounds.Slope.Brent

/-- `2 ≠ 0` passes from `K` to `K(z)(w)`. -/
theorem two_ne_zero_ratFunc₂ (K : Type*) [Field K] (hTwo : (2 : K) ≠ 0) :
    (2 : RatFunc (RatFunc K)) ≠ 0 := by
  have h := ((algebraMap (RatFunc K) (RatFunc (RatFunc K))).comp
    (algebraMap K (RatFunc K))).injective.ne hTwo
  rwa [map_ofNat, map_zero] at h

/-- Goal of `auftrag-lean-c16.md` for fields with `2 ≠ 0`: every algorithm for `⟨3,2,16⟩`
has `24·16 + 7 ≤ 5r`. Paket 15 reduces a short algorithm to profile C16 with
`2 ≤ B ≤ 4`; `B = 2`, `B = 4` and (for `2 ≠ 0`) `B = 3` are excluded above. -/
theorem yang_plus_one_sixteen_algorithm_length (K : Type*) [Field K] (hTwo : (2 : K) ≠ 0)
    {r : ℕ} (alg : BilinearAlgorithm K 3 2 16 r) : 24 * 16 + 7 ≤ 5 * r := by
  by_contra! hShort
  obtain ⟨r', scaled, M, -, hs, hf, hm, hsM, -, -, hg, hd, -, hh, hn, hsv⟩ :=
    sixteen_short_profile K alg (by omega)
  have hTwo' := two_ne_zero_ratFunc₂ K hTwo
  obtain ⟨hB2, hB4, -⟩ := c16_restriction hm hsM hg hd hh hn hsv
  have h2 := c16_B_ne_two hm hsM hg hd hh hn hsv
  have h3 := c16_B_ne_three hm hsM hTwo' hg hd hn hsv
  have h4 := c16_B_ne_four_of_alg hs hf hm hsM hg hd hsv
  omega

/-- `24·16 + 7 ≤ 5 R_K(⟨3,2,16⟩)`, so `R_K(⟨3,2,16⟩) ≥ 79`, for every field with `2 ≠ 0`. -/
theorem lower_bound_yang_plus_one_sixteen (K : Type*) [Field K] (hTwo : (2 : K) ≠ 0) :
    24 * 16 + 7 ≤ 5 * YangBounds.tensorRank K 3 2 16 := by
  obtain ⟨alg⟩ := tensorRank_attained (K := K) (n := 3) (l := 2) (m := 16)
  exact yang_plus_one_sixteen_algorithm_length K hTwo alg

end YangBounds

#print axioms YangBounds.two_ne_zero_ratFunc₂
#print axioms YangBounds.yang_plus_one_sixteen_algorithm_length
#print axioms YangBounds.lower_bound_yang_plus_one_sixteen
