module

public import YangBounds.SlopeFifteen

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

end Support

end YangBounds.Slope.Brent

open YangBounds.Slope.Brent in
#print axioms pencil_rank_one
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
