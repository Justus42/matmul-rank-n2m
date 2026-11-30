module

public import YangBounds.R328Buendel
public import YangBounds.R328HauptDaten

@[expose] public section

/-!
# L-26: the pencil `X·R − S` in the main case `|Y| = 28`

Task S12-10 (stage 12, round 3): skeleton, statement L-26 of `lean/prosa/s12_328_bauplan.md`
(Section 6.3, steps (5.13), (5.15); Section 11.2). Carries a `sorry`.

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
  sorry

end R328
end YangBounds
