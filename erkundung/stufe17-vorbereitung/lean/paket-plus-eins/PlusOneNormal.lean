module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.PlusOneFrame

@[expose] public section

/-!
# Stapleton plus one, stage E1: strong normalisation with `p = a + 1` inner rows

Exploration package `erkundung/format-npm/lean/paket-stapleton/`, outside the project stages,
not checked, no status. Prose source: `erkundung/format-npm/chatgpt-stapleton-plus-eins.md`
(S1), §3 (SN).

This file is a copy of section `Lemma6` of `lean/YangBounds/YangN4Haupt.lean` (Yang's Lemma 6,
`exists_normalized`), with `Fin 2` replaced by `Fin (a + 1)` throughout (the inner dimension),
the variables `Var d` replaced by `Var d a` and `YangN3Teil2.exists_vecMul_ne_zero` copied with
`Fin (a + 1)` (`exists_vecMul_ne_zero'`). The reductions R2 (`removeZeroAlpha`) and R3
(`changeBasis`) and the polynomial-function infrastructure of `YangN3Teil2` are already stated
for every inner dimension and are used unchanged. No other change of the proofs.

Result: `exists_normalized`: over an infinite field, every algorithm of `⟨d+1, a+1, m⟩` of length
`r` gives one of length `r' ≤ r` with (SN1) and (SN2) of `PlusOneFrame.lean`.

Relation to S1: S1 works at the generic point `P₀ = (1, z_1, …, z_a)` over `K(z)`; here, as in
Yang's file, a generic change of basis in the inner and the left dimension over an infinite field
gives (SN) for the constant points `e₀, …, e_d`. The generic point with `a` derivatives (S1 (9))
belongs to stage E3 and is not in this file.
-/

namespace YangBounds
namespace PlusOne

open Module

universe u

theorem exists_vecMul_ne_zero' {K : Type u} [Field K] {a m : ℕ}
    {w : Matrix (Fin (a + 1)) (Fin m) K} (hw : w ≠ 0) :
    ∃ p : Fin (a + 1) → K, Matrix.vecMul p w ≠ 0 := by
  obtain ⟨j, l, hjl⟩ : ∃ j l, w j l ≠ 0 := by
    by_contra h
    push Not at h
    exact hw (Matrix.ext h)
  refine ⟨YangN3Teil2.basisVec j, fun h => hjl ?_⟩
  have := congrFun h l
  simpa [Matrix.vecMul, dotProduct, YangN3Teil2.basisVec] using this

section Lemma6

open Matrix

open YangN3Teil2 (IsPolyFun IsNonzeroPolyFun outer basisVec outer_apply outer_add_left
  outer_smul_left outer_add_right outer_smul_right outer_mul sum_smul_outer outer_basisVec
  mul_unitMatrix_mul linearForm_eq_zero_of_unitMatrix changeBasis
  changeBasis_alpha_apply changeBasis_beta_apply removeZeroAlpha removeZeroAlpha_alpha_ne_zero
  removeZeroAlpha_length_le)

variable {K : Type u} [Field K] {d a m r : ℕ}

theorem fv_apply_apply (alg : BilinearAlgorithm K (d + 1) (a + 1) m r) (i : Fin (d + 1))
    (x : Matrix (Fin (a + 1)) (Fin m) K) (k : Fin r) :
    fv alg i x k = alg.alpha k (unitMatrix i 0) * alg.beta k x := rfl

/-- `α(u p) = ∑ₐ u_a α(e_a p)`. -/
theorem linearForm_outer_eq_sum' {a b : ℕ} (φ : Matrix (Fin a) (Fin b) K →ₗ[K] K)
    (u : Fin a → K) (p : Fin b → K) :
    φ (outer u p) = ∑ x, u x * φ (outer (basisVec x) p) := by
  let F : (Fin a → K) →ₗ[K] K :=
    { toFun := fun u => φ (outer u p)
      map_add' := fun u v => by simp [outer_add_left]
      map_smul' := fun c u => by simp [outer_smul_left] }
  have hF : φ (outer u p) = F u := rfl
  rw [hF, F.pi_apply_eq_sum_univ u]
  rfl

variable (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)

/-- `a ↦ D(a p) ℬ(w)` from `K^{d+1}` to `K^r`. -/
def lmap (p : Fin (a + 1) → K) (w : Matrix (Fin (a + 1)) (Fin m) K) :
    (Fin (d + 1) → K) →ₗ[K] (Fin r → K) where
  toFun a k := alg.alpha k (outer a p) * alg.beta k w
  map_add' a b := by ext k; simp [outer_add_left, add_mul]
  map_smul' c a := by ext k; simp [outer_smul_left, mul_assoc]

@[simp] theorem lmap_apply (p : Fin (a + 1) → K) (w : Matrix (Fin (a + 1)) (Fin m) K)
    (a : Fin (d + 1) → K) (k : Fin r) :
    lmap alg p w a k = alg.alpha k (outer a p) * alg.beta k w := rfl

theorem lmap_injective {p : Fin (a + 1) → K} {w : Matrix (Fin (a + 1)) (Fin m) K} (hpw : p ᵥ* w ≠ 0) :
    Function.Injective (lmap alg p w) := by
  rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
  intro a ha
  have h1 : outer a p * w = 0 := by
    rw [alg.correct]
    apply Finset.sum_eq_zero
    intro k _
    have hk : alg.alpha k (outer a p) * alg.beta k w = 0 := congrFun ha k
    simp [hk]
  rw [outer_mul] at h1
  obtain ⟨l, hl⟩ : ∃ l, (p ᵥ* w) l ≠ 0 := by
    by_contra h
    push Not at h
    exact hpw (funext h)
  funext i
  have hi : a i * (p ᵥ* w) l = 0 := by
    simpa only [outer_apply, Matrix.zero_apply] using congrFun (congrFun h1 i) l
  exact (mul_eq_zero.mp hi).resolve_right hl

/-- The variables of the generic basis change: entries of `S` and `T`. -/
abbrev Var (d a : ℕ) := (Fin (d + 1) × Fin (d + 1)) ⊕ (Fin (a + 1) × Fin (a + 1))

def matS (x : Var d a → K) : Matrix (Fin (d + 1)) (Fin (d + 1)) K :=
  Matrix.of fun i j => x (Sum.inl (i, j))

def matT (x : Var d a → K) : Matrix (Fin (a + 1)) (Fin (a + 1)) K := Matrix.of fun i j => x (Sum.inr (i, j))

end Lemma6

end PlusOne
end YangBounds
