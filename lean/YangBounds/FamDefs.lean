module

public import YangBounds.K327Defs
public import YangBounds.S8KppAnwendung

@[expose] public section

/-!
# Definitions of the skeleton for the family `⟨3,2,5k+2⟩`

Task S8-07 (stage 8, round 3, role: formaliser). Plan: `lean/prosa/s8_familie_bauplan.md`,
Section 3.2. This file contains only definitions and lemmas with complete proofs; no `sorry`.

Reused (not redefined here): everything from `K327Defs.lean` (`Scaled`, `aPoint`, `FiberProp`,
`Yset`, `Om`, `Kpp`, `J30`, `Theta`, `wP`, `IsAModule`, `pr`, `syzMap`, ...), the definitions of
`S4BedingterAusschluss` and `YangN3Teil3`, and `S8.f0N` (`f_0(N)` in the `J`-form,
`lean/YangBounds/S8KppAnwendung.lean`). The plan places `f0N` in this file; it already exists
without `sorry` in `S8KppAnwendung.lean` (statement F-02 is phrased with it), so it is not
defined a second time. The skeleton files write `f0N` after `open S8 (f0N)`; only this one
name of the namespace `S8` is opened (`S8.kappa` would clash with `K327.kappa`).

New (plan, Section 3.2), all for `alg : BilinearAlgorithm K 3 2 m r` with arbitrary `m`, `r`:
`V0` (`V_0 = f_0(Ŝ)` in the `J`-form), `subP1` (`X·P_1 = X + a_1·X + a_2·X`), `cube`
(`M³ ⊆ (K^r)³`), `delta` (`δ`), `omega12` (`ω_12 = a_1·b_2 − a_2·b_1`).
-/

namespace YangBounds
namespace Fam

open S4BedingterAusschluss K327 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

section Defs

variable {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)

/-- `V_0 = f_0(Ŝ)` in the `J`-form: `{g ∈ f_0(N) : a_1·g ∈ f_0(N), a_2·g ∈ f_0(N)}`. -/
def V0 : Submodule K (Fin r → K) :=
  f0N alg ⊓ (f0N alg).comap (LinearMap.mulLeft K (aVec alg 1)) ⊓
    (f0N alg).comap (LinearMap.mulLeft K (aVec alg 2))

/-- `X·P_1 = X + a_1·X + a_2·X` for a subspace `X ⊆ K^r`. -/
def subP1 (X : Submodule K (Fin r → K)) : Submodule K (Fin r → K) :=
  X ⊔ X.map (LinearMap.mulLeft K (aVec alg 1)) ⊔ X.map (LinearMap.mulLeft K (aVec alg 2))

/-- `ω_12 = a_1·b_2 − a_2·b_1`. -/
def omega12 : Fin r → K := aVec alg 1 * bVec alg 2 - aVec alg 2 * bVec alg 1

/-- `δ(h_0, h_1, h_2) = (a_1·h_0 + a_2·h_1, −h_0 + a_2·h_2, −h_1 − a_1·h_2)`. -/
def delta : (Fin 3 → Fin r → K) →ₗ[K] (Fin 3 → Fin r → K) :=
  LinearMap.pi ![(LinearMap.mulLeft K (aVec alg 1)).comp (pr 0) +
      (LinearMap.mulLeft K (aVec alg 2)).comp (pr 1),
    -(pr 0) + (LinearMap.mulLeft K (aVec alg 2)).comp (pr 2),
    -(pr 1) - (LinearMap.mulLeft K (aVec alg 1)).comp (pr 2)]

theorem delta_apply (h : Fin 3 → Fin r → K) :
    delta alg h = ![aVec alg 1 * h 0 + aVec alg 2 * h 1, -h 0 + aVec alg 2 * h 2,
      -h 1 - aVec alg 1 * h 2] := by
  funext i
  fin_cases i <;> rfl

end Defs

section Cube

variable {r : ℕ}

/-- `M³ ⊆ (K^r)³`: the triples whose three components lie in `M`. -/
def cube (M : Submodule K (Fin r → K)) : Submodule K (Fin 3 → Fin r → K) :=
  ⨅ i : Fin 3, M.comap (pr i)

theorem mem_cube {M : Submodule K (Fin r → K)} {h : Fin 3 → Fin r → K} :
    h ∈ cube M ↔ ∀ i, h i ∈ M := by
  simp only [cube, Submodule.mem_iInf, Submodule.mem_comap, pr, LinearMap.proj_apply]

end Cube

end Fam
end YangBounds
