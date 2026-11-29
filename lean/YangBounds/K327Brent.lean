module

public import YangBounds.K327Defs
public import YangBounds.K327Basics

@[expose] public section

/-!
# G-04: the Brent groups (A) to (D) and (C′) (K-22)

Task S6-04 (stage 6, round 2): skeleton, statement G-04 of `lean/prosa/s6_327_bauplan.md`
(Section 3.3), chain link K-22. The proof is open (`sorry`); a later proof task changes only
this file.
-/

namespace YangBounds
namespace K327

open S4BedingterAusschluss MvPolynomial Module

universe u

variable {K : Type u} [Field K]

/-- **G-04** (K-22). For a scaled algorithm: (A) `a_i·q_k ∈ K′`; (B) `b_i·p_k ∈ K′`;
(C) `a_i·p_k − b_i·q_k ∈ K′`; (D) the classes of the `b_i·q_k` in `K^34/K′` are linearly
independent and together with `K′` span `K^34`; `J ⊆ K′`; for `j = Σ y_k q_k`,
`π(j) = Σ y_k p_k`: `κ(j) ∈ K′`, `b_i·π(j) ∈ K′`, `a_i·π(j) − b_i·j ∈ K′` and
(C′) `c_i·j − a_i·κ(j) ∈ K′` for `i = 1, 2`. -/
theorem brent_groups (alg : BilinearAlgorithm K 3 2 7 34) (hs : Scaled alg) :
    (∀ (i : Fin 3) (k : Fin 7), aVec alg i * qVec alg k ∈ Kprime alg) ∧
      (∀ (i : Fin 3) (k : Fin 7), bVec alg i * pVec alg k ∈ Kprime alg) ∧
      (∀ (i : Fin 3) (k : Fin 7),
        aVec alg i * pVec alg k - bVec alg i * qVec alg k ∈ Kprime alg) ∧
      LinearIndependent K
        (fun ik : Fin 3 × Fin 7 => (Kprime alg).mkQ (bVec alg ik.1 * qVec alg ik.2)) ∧
      Kprime alg ⊔
          Submodule.span K (Set.range fun ik : Fin 3 × Fin 7 => bVec alg ik.1 * qVec alg ik.2) =
        ⊤ ∧
      Jspace alg ≤ Kprime alg ∧
      (∀ y : Fin 7 → K, kappa alg y ∈ Kprime alg) ∧
      (∀ (i : Fin 3) (y : Fin 7 → K), bVec alg i * piv alg y ∈ Kprime alg) ∧
      (∀ (i : Fin 3) (y : Fin 7 → K),
        aVec alg i * piv alg y - bVec alg i * jv alg y ∈ Kprime alg) ∧
      (∀ i : Fin 3, i ≠ 0 → ∀ y : Fin 7 → K,
        cVec alg i * jv alg y - aVec alg i * kappa alg y ∈ Kprime alg) := by
  sorry

end K327
end YangBounds
