module

public import YangBounds.K7Rel

@[expose] public section

/-! # The local defect bound `3 e_c + 2 w_c ≤ 2 r_c`

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source: `erkundung/a10-a12/fable-beweisarchitektur.md`, §4 (Lemma H, Lemma P, the exception
`m = 11`, `r = (9,6,6)`), and `erkundung/a10-a12/codex-astra-a11-a12-f2.md`, §3 (Astra's bound
`e_c ≤ 1` in the exception). The proof here is a different one.

For a family `G_P` (`P ∈ F₂³`, `G_0 = 0`) of subspaces of `X = F₂^m` let `D = ⊕_P G_P`,
`T : D → F₂³ ⊗ X`, `(w_P) ↦ Σ_P P ⊗ w_P` (`sumT`) and `Σ : D → X`, `(w_P) ↦ Σ_P w_P` (`sumW`).
Then `r = dim im T = dim S`, `w = dim im Σ = dim W` (`range_sumT`, `range_sumW`) and
`e = dim Z`, `Z = ker T` (the relations `Σ_P P ⊗ w_P = 0` with `w_P ∈ G_P`).

**Contraction.** For `ξ = (ξ_1, ξ_2, ξ_3) ∈ Z³` put `Φ(ξ)_P = Σ_i P_i ξ_{i,P}`. Contracting the
relation `ξ_i` with the `i`-th coordinate form shows `Σ_P ξ_{i,P} P_i = 0`, so `Φ` maps `Z³` into
`K = ker Σ` (`range_PhiC_le`), and `dim K = r + e − w`.

**The kernel of `Φ` is small.** Under S2 a relation that vanishes at two points vanishes
(Lemma Q, `lemQ` of `K6Direct.lean`). For `ξ ∈ ker Φ` the relation `Σ_i P_i ξ_i` vanishes at `P`;
from this, `ξ ↦ ξ_1` and `ξ ↦ ξ_2` are injective on `ker Φ` and their images meet only in `0`
(`ev_zero_injective`, `ev_one_injective`, `ev_disjoint`). Hence `2 dim ker Φ ≤ e`.

**Result** (`three_mul_add_le`): `3 e + 2 w ≤ 2 r`. It contains Lemma P (`e ≥ 1 ⇒ r − w ≥ 2`)
and gives `e ≤ 1` whenever `r − w ≤ 2`, which is the exception at `m = 11`. -/

namespace YangBounds.A10

open Finset Module

section Defect

attribute [-instance] AddSubgroupClass.instZModModule AddSubgroupClass.instZModSMul

variable {m : ℕ} (G : Fin 8 → Submodule (ZMod 2) (Fin m → ZMod 2))

/-- The external direct sum `⊕_P G_P` (a definition with its own instances, so that subspaces of
it carry one `AddCommGroup` structure). -/
def Dsum := ∀ P : Fin 8, ↥(G P)

instance : AddCommGroup (Dsum G) := Pi.addCommGroup

instance : Module (ZMod 2) (Dsum G) := Pi.module _ _ _

instance : FiniteDimensional (ZMod 2) (Dsum G) := Module.Finite.pi

/-- `(w_P) ↦ Σ_P P ⊗ w_P`. -/
noncomputable def sumT : Dsum G →ₗ[ZMod 2] E m :=
  ∑ P, (outerL (decode P)).comp ((G P).subtype.comp (LinearMap.proj P : Dsum G →ₗ[ZMod 2] _))

/-- `(w_P) ↦ Σ_P w_P`. -/
noncomputable def sumW : Dsum G →ₗ[ZMod 2] (Fin m → ZMod 2) :=
  ∑ P, (G P).subtype.comp (LinearMap.proj P : Dsum G →ₗ[ZMod 2] _)

variable {G}

theorem sumT_apply (v : Dsum G) :
    sumT G v = ∑ P, outerL (decode P) (v P : Fin m → ZMod 2) := by
  rw [sumT, LinearMap.sum_apply]; rfl

theorem sumW_apply (v : Dsum G) : sumW G v = ∑ P, (v P : Fin m → ZMod 2) := by
  rw [sumW, LinearMap.sum_apply]; rfl

/-- `g` in slot `P`. -/
def dsingle (P : Fin 8) (g : ↥(G P)) : Dsum G := Pi.single (M := fun Q => ↥(G Q)) P g

theorem dsingle_same (P : Fin 8) (g : ↥(G P)) : dsingle P g P = g :=
  Pi.single_eq_same (M := fun Q => ↥(G Q)) P g

theorem dsingle_ne {P Q : Fin 8} (h : Q ≠ P) (g : ↥(G P)) : dsingle P g Q = 0 :=
  Pi.single_eq_of_ne (M := fun Q => ↥(G Q)) h g

theorem range_sumT : LinearMap.range (sumT G) = Sof (Fall G) := by
  classical
  apply le_antisymm
  · rintro _ ⟨v, rfl⟩
    rw [sumT_apply]
    exact sum_mem fun P _ =>
      Submodule.subset_span ⟨(P, (v P : Fin m → ZMod 2)), mem_Fall.mpr (v P).2, rfl⟩
  · rw [Sof, Submodule.span_le]
    rintro _ ⟨x, hx, rfl⟩
    refine ⟨dsingle x.1 ⟨x.2, mem_Fall.mp hx⟩, ?_⟩
    rw [sumT_apply, sum_eq_single x.1]
    · rw [dsingle_same]
    · intro P _ hP
      rw [dsingle_ne hP]; simp
    · simp

theorem range_sumW : LinearMap.range (sumW G) = Wof (Fall G) := by
  classical
  apply le_antisymm
  · rintro _ ⟨v, rfl⟩
    rw [sumW_apply]
    exact sum_mem fun P _ =>
      Submodule.subset_span ⟨(P, (v P : Fin m → ZMod 2)), mem_Fall.mpr (v P).2, rfl⟩
  · rw [Wof, Submodule.span_le]
    rintro _ ⟨x, hx, rfl⟩
    refine ⟨dsingle x.1 ⟨x.2, mem_Fall.mp hx⟩, ?_⟩
    rw [sumW_apply, sum_eq_single x.1]
    · rw [dsingle_same]
    · intro P _ hP
      rw [dsingle_ne hP]; simp
    · simp

theorem finrank_Dsum : finrank (ZMod 2) (Dsum G) = ∑ P, finrank (ZMod 2) (G P) :=
  Module.finrank_pi_fintype (ZMod 2)

/-- `dim ⊕_P G_P = r + e`. -/
theorem finrank_Dsum_eq_S :
    finrank (ZMod 2) (Dsum G) =
      finrank (ZMod 2) (Sof (Fall G)) + finrank (ZMod 2) (LinearMap.ker (sumT G)) := by
  rw [← range_sumT]
  exact (LinearMap.finrank_range_add_finrank_ker _).symm

/-- `dim ⊕_P G_P = w + dim K`. -/
theorem finrank_Dsum_eq_W :
    finrank (ZMod 2) (Dsum G) =
      finrank (ZMod 2) (Wof (Fall G)) + finrank (ZMod 2) (LinearMap.ker (sumW G)) := by
  rw [← range_sumW]
  exact (LinearMap.finrank_range_add_finrank_ker _).symm

/-- The coordinate contractions of a relation. -/
theorem contr_rel {z : Dsum G} (hz : z ∈ LinearMap.ker (sumT G)) (i : Fin 3) :
    ∑ P, decode P i • (z P : Fin m → ZMod 2) = 0 := by
  rw [LinearMap.mem_ker, sumT_apply] at hz
  funext j
  have := congrFun hz (i, j)
  simpa [outerL_apply, Finset.sum_apply] using this

/-- **Lemma Q** for elements of `Z`. -/
theorem eq_zero_of_two (hS2 : S2 G) (hG0 : G 0 = ⊥) {z : Dsum G}
    (hz : z ∈ LinearMap.ker (sumT G)) {P Q : Fin 8} (hPQ : P ≠ Q) (hP : P ≠ 0) (hQ : Q ≠ 0)
    (h1 : z P = 0) (h2 : z Q = 0) : z = 0 := by
  have hG0' : ∀ x ∈ G 0, x = 0 := fun x hx => by
    rw [hG0] at hx; exact (Submodule.mem_bot _).mp hx
  have hw0 : ((z 0 : ↥(G 0)) : Fin m → ZMod 2) = 0 := hG0' _ (z 0).2
  have hrel : ∑ P, outerL (decode P) ((z P : Fin m → ZMod 2)) = 0 := by
    rw [← sumT_apply]; exact LinearMap.mem_ker.mp hz
  have := lemQ (w := fun P => (z P : Fin m → ZMod 2)) hS2 (fun P => (z P).2) hw0 hrel hPQ hP hQ
    (by simp [h1]) (by simp [h2])
  funext R
  exact Subtype.ext (this R)

variable (G) in
/-- The contraction map `Φ : Z³ → ⊕_P G_P`, `Φ(ξ)_P = Σ_i P_i ξ_{i,P}`. -/
noncomputable def PhiC : (Fin 3 → ↥(LinearMap.ker (sumT G))) →ₗ[ZMod 2] Dsum G where
  toFun ξ := fun P => ∑ i, decode P i • ((ξ i : Dsum G) P)
  map_add' ξ η := by
    funext P
    change ∑ i, decode P i • (((ξ + η) i : Dsum G) P) =
      (∑ i, decode P i • ((ξ i : Dsum G) P)) + ∑ i, decode P i • ((η i : Dsum G) P)
    rw [← sum_add_distrib]
    refine sum_congr rfl fun i _ => ?_
    rw [← smul_add]
    rfl
  map_smul' a ξ := by
    funext P
    change ∑ i, decode P i • (((a • ξ) i : Dsum G) P) =
      a • ∑ i, decode P i • ((ξ i : Dsum G) P)
    rw [smul_sum]
    refine sum_congr rfl fun i _ => ?_
    rw [smul_comm]
    rfl

theorem PhiC_apply (ξ : Fin 3 → ↥(LinearMap.ker (sumT G))) (P : Fin 8) :
    PhiC G ξ P = ∑ i, decode P i • ((ξ i : Dsum G) P) := rfl

theorem dsum_zero_apply (P : Fin 8) : (0 : Dsum G) P = 0 := rfl

theorem range_PhiC_le : LinearMap.range (PhiC G) ≤ LinearMap.ker (sumW G) := by
  rintro _ ⟨ξ, rfl⟩
  rw [LinearMap.mem_ker, sumW_apply]
  simp_rw [PhiC_apply, Submodule.coe_sum, Submodule.coe_smul]
  rw [sum_comm]
  exact sum_eq_zero fun i _ => contr_rel (ξ i).2 i

/-- The six equations `Φ(ξ)_P = 0`, `P = 1, …, 6`, written out. -/
theorem ker_PhiC_eqs {ξ : Fin 3 → ↥(LinearMap.ker (sumT G))}
    (hξ : ξ ∈ LinearMap.ker (PhiC G)) :
    (ξ 0 : Dsum G) 1 = 0 ∧ (ξ 1 : Dsum G) 2 = 0 ∧ (ξ 0 : Dsum G) 3 + (ξ 1 : Dsum G) 3 = 0 ∧
      (ξ 2 : Dsum G) 4 = 0 ∧ (ξ 0 : Dsum G) 5 + (ξ 2 : Dsum G) 5 = 0 ∧
        (ξ 1 : Dsum G) 6 + (ξ 2 : Dsum G) 6 = 0 := by
  rw [LinearMap.mem_ker] at hξ
  have h : ∀ P, ∑ i, decode P i • ((ξ i : Dsum G) P) = 0 := fun P => by
    rw [← PhiC_apply, hξ]; rfl
  have d1 : decode 1 = ![1, 0, 0] := by decide
  have d2 : decode 2 = ![0, 1, 0] := by decide
  have d3 : decode 3 = ![1, 1, 0] := by decide
  have d4 : decode 4 = ![0, 0, 1] := by decide
  have d5 : decode 5 = ![1, 0, 1] := by decide
  have d6 : decode 6 = ![0, 1, 1] := by decide
  have e1 := h 1
  have e2 := h 2
  have e3 := h 3
  have e4 := h 4
  have e5 := h 5
  have e6 := h 6
  simp only [Fin.sum_univ_three, d1, d2, d3, d4, d5, d6, Matrix.cons_val_zero,
    Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, one_smul,
    zero_smul, add_zero, zero_add] at e1 e2 e3 e4 e5 e6
  exact ⟨e1, e2, e3, e4, e5, e6⟩

/-- `ξ ↦ ξ_1` is injective on `ker Φ`. -/
theorem ev_zero_injective (hS2 : S2 G) (hG0 : G 0 = ⊥) {ξ : Fin 3 → ↥(LinearMap.ker (sumT G))}
    (hξ : ξ ∈ LinearMap.ker (PhiC G)) (h0 : ξ 0 = 0) : ξ = 0 := by
  obtain ⟨-, e2, e3, e4, e5, -⟩ := ker_PhiC_eqs hξ
  have z0 : (ξ 0 : Dsum G) = 0 := by rw [h0]; rfl
  rw [z0, dsum_zero_apply, zero_add] at e3 e5
  have h1 : (ξ 1 : Dsum G) = 0 :=
    eq_zero_of_two hS2 hG0 (ξ 1).2 (P := 2) (Q := 3) (by decide) (by decide) (by decide) e2 e3
  have h2 : (ξ 2 : Dsum G) = 0 :=
    eq_zero_of_two hS2 hG0 (ξ 2).2 (P := 4) (Q := 5) (by decide) (by decide) (by decide) e4 e5
  funext i
  fin_cases i
  · exact h0
  · exact Subtype.ext h1
  · exact Subtype.ext h2

/-- `ξ ↦ ξ_2` is injective on `ker Φ`. -/
theorem ev_one_injective (hS2 : S2 G) (hG0 : G 0 = ⊥) {ξ : Fin 3 → ↥(LinearMap.ker (sumT G))}
    (hξ : ξ ∈ LinearMap.ker (PhiC G)) (h1 : ξ 1 = 0) : ξ = 0 := by
  obtain ⟨e1, -, e3, e4, -, e6⟩ := ker_PhiC_eqs hξ
  have z1 : (ξ 1 : Dsum G) = 0 := by rw [h1]; rfl
  rw [z1, dsum_zero_apply] at e3 e6
  rw [add_zero] at e3
  rw [zero_add] at e6
  have h0 : (ξ 0 : Dsum G) = 0 :=
    eq_zero_of_two hS2 hG0 (ξ 0).2 (P := 1) (Q := 3) (by decide) (by decide) (by decide) e1 e3
  have h2 : (ξ 2 : Dsum G) = 0 :=
    eq_zero_of_two hS2 hG0 (ξ 2).2 (P := 4) (Q := 6) (by decide) (by decide) (by decide) e4 e6
  funext i
  fin_cases i
  · exact Subtype.ext h0
  · exact h1
  · exact Subtype.ext h2

/-- The images of `ξ ↦ ξ_1` and `η ↦ η_2` on `ker Φ` meet only in `0`. -/
theorem ev_disjoint (hS2 : S2 G) (hG0 : G 0 = ⊥) {ξ η : Fin 3 → ↥(LinearMap.ker (sumT G))}
    (hξ : ξ ∈ LinearMap.ker (PhiC G)) (hη : η ∈ LinearMap.ker (PhiC G)) (h : ξ 0 = η 1) :
    ξ 0 = 0 := by
  obtain ⟨e1, -⟩ := ker_PhiC_eqs hξ
  obtain ⟨-, e2, -⟩ := ker_PhiC_eqs hη
  rw [← h] at e2
  exact Subtype.ext (eq_zero_of_two hS2 hG0 (ξ 0).2 (P := 1) (Q := 2) (by decide) (by decide)
    (by decide) e1 e2)

/-- `2 dim ker Φ ≤ e`. -/
theorem two_mul_finrank_ker_PhiC_le (hS2 : S2 G) (hG0 : G 0 = ⊥) :
    2 * finrank (ZMod 2) (LinearMap.ker (PhiC G)) ≤
      finrank (ZMod 2) (LinearMap.ker (sumT G)) := by
  let ev : Fin 3 → (LinearMap.ker (PhiC G) →ₗ[ZMod 2] ↥(LinearMap.ker (sumT G))) := fun i =>
    (LinearMap.proj i : (Fin 3 → ↥(LinearMap.ker (sumT G))) →ₗ[ZMod 2] _).comp
      (LinearMap.ker (PhiC G)).subtype
  have hev : ∀ i (x : LinearMap.ker (PhiC G)), ev i x = (x : Fin 3 → _) i := fun _ _ => rfl
  have hinj0 : Function.Injective (ev 0) := by
    rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
    intro x hx
    rw [hev] at hx
    exact Subtype.ext (ev_zero_injective hS2 hG0 x.2 hx)
  have hinj1 : Function.Injective (ev 1) := by
    rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
    intro x hx
    rw [hev] at hx
    exact Subtype.ext (ev_one_injective hS2 hG0 x.2 hx)
  have hdis : LinearMap.range (ev 0) ⊓ LinearMap.range (ev 1) = ⊥ := by
    rw [eq_bot_iff]
    rintro z ⟨⟨x, rfl⟩, ⟨y, hy⟩⟩
    rw [Submodule.mem_bot]
    simp only [hev] at hy ⊢
    exact ev_disjoint hS2 hG0 x.2 y.2 hy.symm
  have h1 := Submodule.finrank_sup_add_finrank_inf_eq (LinearMap.range (ev 0))
    (LinearMap.range (ev 1))
  rw [hdis, finrank_bot, LinearMap.finrank_range_of_inj hinj0,
    LinearMap.finrank_range_of_inj hinj1] at h1
  have h2 := Submodule.finrank_le (LinearMap.range (ev 0) ⊔ LinearMap.range (ev 1))
  omega

/-- **The local defect bound** `3 e + 2 w ≤ 2 r` (under S2). -/
theorem three_mul_add_le (hS2 : S2 G) (hG0 : G 0 = ⊥) :
    3 * finrank (ZMod 2) (LinearMap.ker (sumT G)) + 2 * finrank (ZMod 2) (Wof (Fall G)) ≤
      2 * finrank (ZMod 2) (Sof (Fall G)) := by
  have hS := finrank_Dsum_eq_S (G := G)
  have hW := finrank_Dsum_eq_W (G := G)
  have hN := two_mul_finrank_ker_PhiC_le hS2 hG0
  have hR := LinearMap.finrank_range_add_finrank_ker (PhiC G)
  rw [Module.finrank_pi_fintype, Fin.sum_univ_three] at hR
  have hK := Submodule.finrank_mono (range_PhiC_le (G := G))
  omega

end Defect

end YangBounds.A10
