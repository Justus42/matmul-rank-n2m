module

public import YangBounds.Fam3K3
public import YangBounds.FamV0

@[expose] public section

/-!
# Definitions for `⟨3,2,8⟩` (stage 12)

Task S12-05 (stage 12, round 2, gate item 3, task A). Plan: `lean/prosa/s12_328_bauplan.md`,
Section 1.3 (notation) and Section 9.2 (wording): for an algorithm of length `r` for
`⟨3,2,m⟩` and `λ ∈ K²`,

* `ℓ_λ = λ_1·a_1 + λ_2·a_2` (`lVec`), `c_λ = λ_1·c_1 + λ_2·c_2` (`cLam`),
* `G(u, s) = b_0·u − s` (`Gmap`),
* `D = {(u, s) ∈ K′ × K′ : G(u, s)|_Y = 0}` (`Dsp`), `U = K′ ∩ K^Ω` (`Usp`),
* `π` on `D_N` (`piN`) and `h ↦ π(ℓ_λ·h)` on `D_N` (`piNl`),
* `F_λ(h) = (π(ℓh) − ℓ·π(h) + c·h, b_0·π(ℓh) − (ℓ·b_0 + c)·π(h))` on `D_N` (`Fl`),
* (FB): on `Ω`, different `a`-points have different values of `b_0` (`B0Sep`).

`π` on `J` is `Fam3.piJ` (`Fam3K3.lean`). No `sorry`, no new axioms, no `native_decide`.
-/

namespace YangBounds
namespace R328

open S4BedingterAusschluss K327 Fam Fam3 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

section Defs

variable {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)

/-- `ℓ_λ = λ_1·a_1 + λ_2·a_2`. -/
def lVec (l : Fin 2 → K) : Fin r → K := l 0 • aVec alg 1 + l 1 • aVec alg 2

/-- `c_λ = λ_1·c_1 + λ_2·c_2`. -/
def cLam (l : Fin 2 → K) : Fin r → K := l 0 • cVec alg 1 + l 1 • cVec alg 2

/-- `G(u, s) = b_0·u − s`. -/
def Gmap : ((Fin r → K) × (Fin r → K)) →ₗ[K] (Fin r → K) :=
  (LinearMap.mulLeft K (bVec alg 0)).comp (LinearMap.fst K _ _) - LinearMap.snd K _ _

/-- `D = {(u, s) ∈ K′ × K′ : G(u, s)|_Y = 0}`. -/
noncomputable def Dsp : Submodule K ((Fin r → K) × (Fin r → K)) :=
  (Kprime alg).prod (Kprime alg) ⊓ LinearMap.ker ((onSet (Yset alg)).comp (Gmap alg))

/-- `U = K′ ∩ K^Ω`. -/
noncomputable def Usp : Submodule K (Fin r → K) := Kprime alg ⊓ KOn (Om alg)

/-- `ℓ_λ·h ∈ J` for `h ∈ D_N`. -/
theorem lVec_mul_mem_J (l : Fin 2 → K) {h : Fin r → K} (hh : h ∈ f0N alg) :
    lVec alg l * h ∈ Jspace alg := by
  simp only [f0N, Submodule.mem_inf, Submodule.mem_comap, LinearMap.mulLeft_apply] at hh
  obtain ⟨⟨-, h1⟩, h2⟩ := hh
  have e : lVec alg l * h = l 0 • (aVec alg 1 * h) + l 1 • (aVec alg 2 * h) := by
    simp only [lVec]
    funext t
    simp only [Pi.mul_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
    ring
  rw [e]
  exact Submodule.add_mem _ (Submodule.smul_mem _ _ h1) (Submodule.smul_mem _ _ h2)

/-- `π` on `D_N`. -/
noncomputable def piN : ↥(f0N alg) →ₗ[K] (Fin r → K) :=
  (piJ alg).comp (Submodule.inclusion (famV0_f0N_le_J alg))

/-- `h ↦ π(ℓ_λ·h)` on `D_N`. -/
noncomputable def piNl (l : Fin 2 → K) : ↥(f0N alg) →ₗ[K] (Fin r → K) :=
  (piJ alg).comp (LinearMap.codRestrict (Jspace alg)
    ((LinearMap.mulLeft K (lVec alg l)).comp (f0N alg).subtype)
    (fun h => lVec_mul_mem_J alg l h.2))

/-- `F_λ(h) = (π(ℓh) − ℓ·π(h) + c·h, b_0·π(ℓh) − (ℓ·b_0 + c)·π(h))`. -/
noncomputable def Fl (l : Fin 2 → K) : ↥(f0N alg) →ₗ[K] (Fin r → K) × (Fin r → K) :=
  LinearMap.prod
    (piNl alg l - (LinearMap.mulLeft K (lVec alg l)).comp (piN alg) +
      (LinearMap.mulLeft K (cLam alg l)).comp (f0N alg).subtype)
    ((LinearMap.mulLeft K (bVec alg 0)).comp (piNl alg l) -
      (LinearMap.mulLeft K (lVec alg l * bVec alg 0 + cLam alg l)).comp (piN alg))

/-- (FB): on `Ω`, different `a`-points have different values of `b_0`. -/
def B0Sep : Prop :=
  ∀ t ∈ Om alg, ∀ t' ∈ Om alg, aPoint alg t ≠ aPoint alg t' → bVec alg 0 t ≠ bVec alg 0 t'

end Defs

end R328
end YangBounds
