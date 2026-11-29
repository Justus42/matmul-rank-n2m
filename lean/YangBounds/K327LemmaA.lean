module

public import YangBounds.K327Defs

@[expose] public section

/-!
# G-25: Lemma A with an additional factor (K-11, K-1)

Task S6-04 (stage 6, round 2): skeleton, statement G-25 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3, frame), chain link K-11 and K-1. Proof: task S6-25 (stage 6, round 6). The proof of
`YangN3Teil2.lemmaA` carries over with one more factor `g` in the product of polynomial functions.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

open Matrix in
/-- **G-25** (K-11 with additional factor). Over an infinite field, let no `α_t` be zero and
let `g` be a polynomial function in the 13 entries of `(S, T)` that does not vanish
everywhere. Then there is a point `x` with `det S ≠ 0`, `det T ≠ 0` and `g(x) ≠ 0` at which
the change of basis is strongly normalized ((SN1) and (SN2)). -/
theorem lemmaA_with_factor [Infinite K] {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)
    (h : ∀ t, alg.alpha t ≠ 0) (g : (YangN3Teil2.Var → K) → K)
    (hg : YangN3Teil2.IsNonzeroPolyFun g) :
    ∃ (x : YangN3Teil2.Var → K) (hS : IsUnit (YangN3Teil2.matS x).det)
      (hT : IsUnit (YangN3Teil2.matT x).det),
      g x ≠ 0 ∧
        YangN3Teil2.StronglyNormalized
          (YangN3Teil2.changeBasis alg (YangN3Teil2.matS x) (YangN3Teil2.matT x) hS hT) := by
  classical
  -- The proof of `YangN3Teil2.lemmaA`, with the additional factor `g` in the product.
  choose φ hφ hφinj using fun sp : Finset (Fin r) => YangN3Teil2.exists_suppPoly alg sp
  have hall := YangN3Teil2.detS_isNonzeroPolyFun.mul (YangN3Teil2.detT_isNonzeroPolyFun.mul
    (hg.mul ((YangN3Teil2.IsNonzeroPolyFun.prod Finset.univ fun k _ =>
        YangN3Teil2.alpha_isNonzeroPolyFun alg k (h k)).mul
      (YangN3Teil2.IsNonzeroPolyFun.prod Finset.univ fun sp _ => hφ sp))))
  obtain ⟨x, hx⟩ := hall.2
  simp only [ne_eq, mul_eq_zero, not_or, Finset.prod_eq_zero_iff, Finset.mem_univ, true_and,
    not_exists] at hx
  obtain ⟨hxS, hxT, hxg, hxα, hxφ⟩ := hx
  have hS : IsUnit (YangN3Teil2.matS x).det := isUnit_iff_ne_zero.mpr hxS
  have hT : IsUnit (YangN3Teil2.matT x).det := isUnit_iff_ne_zero.mpr hxT
  refine ⟨x, hS, hT, hxg, ?_, ?_⟩
  · -- (SN1)
    intro k
    rw [YangN3Teil2.changeBasis_alpha_apply, YangN3Teil2.mul_unitMatrix_mul]
    exact hxα k
  · -- (SN2)
    intro v hv
    rw [Fintype.linearIndependent_iff]
    intro c hc
    have hw : (YangN3Teil2.matT x)⁻¹ * v ≠ 0 := by
      intro h0
      apply hv
      rw [← Matrix.one_mul v, ← Matrix.mul_nonsing_inv (YangN3Teil2.matT x) hT,
        Matrix.mul_assoc, h0, Matrix.mul_zero]
    have hinj := hφinj _ x (hxφ _) ((YangN3Teil2.matT x)⁻¹ * v) hw rfl
    have hL : YangN3Teil2.lmap alg (YangN3Teil2.rowT x) ((YangN3Teil2.matT x)⁻¹ * v)
        (YangN3Teil2.matS x *ᵥ c) = 0 := by
      funext k
      have hk := congrFun hc k
      simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply,
        YangN3Teil2.changeBasis_alpha_apply, YangN3Teil2.changeBasis_beta_apply,
        YangN3Teil2.mul_unitMatrix_mul] at hk
      rw [Pi.zero_apply, ← hk, YangN3Teil2.lmap_apply, ← YangN3Teil2.sum_smul_outer, map_sum,
        Finset.sum_mul]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [map_smul, smul_eq_mul, mul_assoc]
      rfl
    have hSc : YangN3Teil2.matS x *ᵥ c = 0 := hinj (hL.trans (map_zero _).symm)
    have hc0 : c = 0 := by
      have := congrArg (fun y => (YangN3Teil2.matS x)⁻¹ *ᵥ y) hSc
      simpa [Matrix.mulVec_mulVec, Matrix.nonsing_inv_mul _ hS] using this
    intro i
    simp [hc0]

end K327
end YangBounds
