module

public import YangBounds.R328Buendel
public import YangBounds.R328HauptDaten

@[expose] public section

/-!
# L-26: the pencil `X·R − S` in the main case `|Y| = 28`

Task S12-10 (stage 12, round 3): skeleton, statement L-26 of `lean/prosa/s12_328_bauplan.md`
(Section 6.3, steps (5.13), (5.15); Section 11.2). Proved in task S12-15 (stage 12, round 4);
no `sorry` of its own.

`R`, `S` are **linear maps** `D_N → K²` in the statement: the linearity of `h ↦ F_{e_i}(h)`,
which step (5.15) uses, is part of the type (`Fl alg l` is a linear map on `D_N`, and `x ≠ 0`
makes the coefficients unique). The three values `X_i` are three of the eleven distinct values
`b_0(z)`, `z ∈ Ω` ((5.13), with (FB) and L-25). From L-25, (D2) (`R328.d2`), L-13.
-/

namespace YangBounds
namespace R328

open S4BedingterAusschluss K327 Fam Fam3 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- **L-26** ((5.13), (5.15)). For an algorithm of length 39 for `⟨3,2,8⟩` with (SC), (SN2),
(FE), (FB) and `|Y| = 28` there are linear maps `R, S : D_N → K²` and `x ≠ 0` with
`F_{e_i}(h) = (R(h)_i·x, S(h)_i·x)` for `i = 1, 2` and all `h ∈ D_N`, and three distinct
scalars `X_1, X_2, X_3` such that for each of them all vectors `(X_i·R − S)(h)` lie on a line
through `0`. -/
theorem haupt_pencil (alg : BilinearAlgorithm K 3 2 8 39) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) (hb : B0Sep alg)
    (hY : (Yset alg).card = 28) :
    ∃ (R S : ↥(f0N alg) →ₗ[K] (Fin 2 → K)) (x : Fin 39 → K), x ≠ 0 ∧
      (∀ (i : Fin 2) h, Fl alg (Pi.single i 1) h = (R h i • x, S h i • x)) ∧
      ∃ X : Fin 3 → K, Function.Injective X ∧
        ∀ i v w, det2 (X i • R v - S v) (X i • R w - S w) = 0 := by
  classical
  obtain ⟨-, -, -, -, hKpp, hmod, -, hOm⟩ := haupt_data alg hs h2 hf hY
  obtain ⟨x, hUx, hx⟩ := haupt_support alg hs h2 hf hY
  have heq : 2 * 39 = 2 * finrank K (Kpp alg) + (Yset alg).card := by rw [hKpp, hY]
  have hD : Dsp alg = (Usp alg).prod (Usp alg) := dsp_eq_prod alg hs hf hmod heq
  -- a point `z_0 ∈ Ω`, where `x(z_0) ≠ 0`
  obtain ⟨z0, hz0⟩ : (Om alg).Nonempty := Finset.card_pos.mp (by omega)
  have hx0 : x z0 ≠ 0 := (hx z0 hz0).1
  have hxne : x ≠ 0 := fun h => hx0 (by simp [h])
  -- (D2) and (5.3): both components of `F_λ(h)` lie in `U = K·x`
  have hmemU : ∀ l h, (Fl alg l h).1 ∈ K ∙ x ∧ (Fl alg l h).2 ∈ K ∙ x := by
    intro l h
    have hmem := (d2 alg hs l h).1
    rw [hD] at hmem
    rw [← hUx]
    exact hmem
  have hcoef : ∀ y ∈ K ∙ x, y = (y z0 / x z0) • x := by
    intro y hy
    obtain ⟨c, rfl⟩ := Submodule.mem_span_singleton.mp hy
    simp only [Pi.smul_apply, smul_eq_mul, mul_div_assoc, div_self hx0, mul_one]
  -- the linear maps `R`, `S` (5.15)
  let ev : (Fin 39 → K) →ₗ[K] K := (x z0)⁻¹ • LinearMap.proj z0
  let R : ↥(f0N alg) →ₗ[K] (Fin 2 → K) :=
    LinearMap.pi fun i => ev ∘ₗ LinearMap.fst K _ _ ∘ₗ Fl alg (Pi.single i 1)
  let S : ↥(f0N alg) →ₗ[K] (Fin 2 → K) :=
    LinearMap.pi fun i => ev ∘ₗ LinearMap.snd K _ _ ∘ₗ Fl alg (Pi.single i 1)
  have hR : ∀ h i, R h i = (Fl alg (Pi.single i 1) h).1 z0 / x z0 := by
    intro h i
    simp [R, ev, div_eq_inv_mul]
  have hS : ∀ h i, S h i = (Fl alg (Pi.single i 1) h).2 z0 / x z0 := by
    intro h i
    simp [S, ev, div_eq_inv_mul]
  have hFl : ∀ (i : Fin 2) h, Fl alg (Pi.single i 1) h = (R h i • x, S h i • x) := by
    intro i h
    rw [hR, hS]
    exact Prod.ext (hcoef _ (hmemU _ _).1) (hcoef _ (hmemU _ _).2)
  refine ⟨R, S, x, hxne, hFl, ?_⟩
  -- on `Ω`: `b_0(z)·R(h) − S(h)` is a multiple of `(c_1(z), c_2(z))`
  have hline : ∀ z ∈ Om alg, ∀ h, bVec alg 0 z • R h - S h =
      ((piN alg h + bVec alg 0 * (h : Fin 39 → K)) z / x z) •
        ![cVec alg 1 z, cVec alg 2 z] := by
    intro z hz h
    have hxz : x z ≠ 0 := (hx z hz).1
    funext k
    have e := congrFun (d2 alg hs (Pi.single k 1) h).2 z
    rw [hFl, Gmap_apply] at e
    fin_cases k
    · simp [cLam] at e ⊢
      field_simp
      linear_combination e
    · simp [cLam] at e ⊢
      field_simp
      linear_combination e
  -- (5.13): three points of `Ω` with distinct values of `b_0`
  obtain ⟨s, hs3, hscard⟩ := Finset.exists_subset_card_eq (show 3 ≤ (Om alg).card by omega)
  let e := s.orderEmbOfFin hscard
  have heOm : ∀ i, e i ∈ Om alg := fun i => hs3 (s.orderEmbOfFin_mem hscard i)
  refine ⟨fun i => bVec alg 0 (e i), ?_, ?_⟩
  · intro i j hij
    by_contra hne
    have hne' : e i ≠ e j := fun h => hne (e.injective h)
    have hap : aPoint alg (e i) ≠ aPoint alg (e j) := by
      intro hap
      have hmem : e j ∈ fiber alg (aPoint alg (e i)) := by
        simp [fiber, fiberSet, ← aPoint_eq_pointOf, hap]
      rw [(hx _ (heOm i)).2] at hmem
      exact hne' (Finset.mem_singleton.mp hmem).symm
    exact hb _ (heOm i) _ (heOm j) hap hij
  · intro i v w
    simp only
    rw [hline _ (heOm i) v, hline _ (heOm i) w]
    simp only [det2, Pi.smul_apply, smul_eq_mul, Matrix.cons_val_zero, Matrix.cons_val_one]
    ring

end R328
end YangBounds
