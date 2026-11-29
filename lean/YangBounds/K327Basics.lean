module

public import YangBounds.K327Defs

@[expose] public section

/-!
# G-02: basic facts of a scaled algorithm (K-12 core part, K-33 (i))

Task S6-04 (stage 6, round 2): skeleton, statement G-02 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-12 (core part), K-33 (i). The proof is open (`sorry`); a later proof task changes only
this file.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-- **G-02** (K-12, core part; K-33 (i)). For a scaled algorithm (SC): (SN1) holds,
`f_i(x) = a_i·ℬ(x)`, `f_0(emb y) = j` for `j = Σ y_k q_k`, every `α_t` has rank 1 or 2, and
`α_t` has rank 1 exactly when `c_1(t) = c_2(t) = 0`. -/
theorem scaled_basics (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg) :
    YangN3Teil3.SN1 alg ∧
      (∀ (i : Fin 3) (x : Matrix (Fin 2) (Fin 7) K),
        YangN3Teil3.f alg i x = aVec alg i * YangN3Teil3.bvec alg x) ∧
      (∀ y : Fin 7 → K, YangN3Teil3.φ alg 0 y = jv alg y) ∧
      (∀ t, (coeffMat (alg.alpha t)).rank = 1 ∨ (coeffMat (alg.alpha t)).rank = 2) ∧
      (∀ t, (coeffMat (alg.alpha t)).rank = 1 ↔ cVec alg 1 t = 0 ∧ cVec alg 2 t = 0) := by
  sorry

end K327
end YangBounds
