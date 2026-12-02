module

public import YangBounds.SlopePolynomial
public import YangBounds.SlopeFrame
public import YangBounds.SlopeErrorSpace
public import YangBounds.SlopeMovingRelations1

@[expose] public section

/-! # Differentiated error maps and the dimension bound in the moving frame -/

noncomputable section

namespace YangBounds.Slope

open Polynomial K327 Module
open Fam (V0)
open S4BedingterAusschluss (aVec)
open S8 (f0N)

universe u

variable {k : Type u} [Field k] {m r : ℕ}

local notation "F" => RatFunc k
local notation "Coefficients" => (Fin m → F)

variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

private theorem dot_add (D : Derivation k F F) (X Y : Coefficients) :
    dot D (X + Y) = dot D X + dot D Y := by
  funext j
  exact map_add D (X j) (Y j)

private theorem dot_smul (D : Derivation k F F) (a : F) (X : Coefficients) :
    dot D (a • X) = a • dot D X + D a • X := by
  funext j
  change D (a * X j) = a * D (X j) + D a * X j
  rw [D.leibniz, smul_eq_mul, smul_eq_mul, mul_comm (X j)]

private def dottedErrorOf (D : Derivation k F F)
    (coords : W alg M →ₗ[F] Coefficients) (start : W alg M → f0N M)
    (hStart : ∀ H, (start H : Fin r → F) = Q alg (coords H))
    (hZero : ∀ H, errorInE M 0 (start H) = 0)
    (hD : ∀ H, Q alg (dot D (coords H)) ∈ f0N M) :
    W alg M →ₗ[F] E M := by
  let differentiated (H : W alg M) : f0N M := ⟨Q alg (dot D (coords H)), hD H⟩
  refine
    { toFun := fun H => errorInE M 0 (differentiated H)
      map_add' := ?_
      map_smul' := ?_ }
  · intro H H'
    have hAdd : differentiated (H + H') = differentiated H + differentiated H' := by
      apply Subtype.ext
      change Q alg (dot D (coords (H + H'))) = Q alg (dot D (coords H)) +
        Q alg (dot D (coords H'))
      rw [coords.map_add, dot_add, (Q alg).map_add]
    change errorInE M 0 (differentiated (H + H')) =
      errorInE M 0 (differentiated H) + errorInE M 0 (differentiated H')
    rw [hAdd, map_add]
  · intro a H
    have hScale : differentiated (a • H) = a • differentiated H + D a • start H := by
      apply Subtype.ext
      change Q alg (dot D (coords (a • H))) = a • Q alg (dot D (coords H)) +
        D a • (start H : Fin r → F)
      rw [coords.map_smul, dot_smul, (Q alg).map_add, (Q alg).map_smul, (Q alg).map_smul, hStart]
    change errorInE M 0 (differentiated (a • H)) = a • errorInE M 0 (differentiated H)
    rw [hScale, map_add, map_smul, map_smul, hZero, smul_zero, add_zero]

/-- S-18. The first-direction errors of the two differentiated vectors are linear over `F`. -/
theorem dotted_error_maps (hm : Moves alg M) (D : Derivation k F F) (hz : D (z k) = 1) :
    ∃ f g : W alg M →ₗ[F] E M, ∀ H : W alg M,
      (f H : Fin r → F) =
        u₁ M ⟨Q alg (dot D (H.1 : Coefficients)), (dotted_relations hm D hz H).2.1⟩ ∧
      (g H : Fin r → F) =
        u₁ M ⟨Q alg (dot D (K hm 0 H.1)), (dotted_relations hm D hz H).2.2⟩ := by
  have hInitial (H : W alg M) : errorInE M 0 (initialDN alg M H.1) = 0 := by
    have h : firstErrorMap alg M H.1 = 0 := H.2
    exact congrArg (fun y : (Fin 2 → E M) × (Fin 2 → E M) => y.1 0) h
  have hShifted (H : W alg M) : errorInE M 0 (shiftedDN alg M H.1) = 0 := by
    have h : firstErrorMap alg M H.1 = 0 := H.2
    exact congrArg (fun y : (Fin 2 → E M) × (Fin 2 → E M) => y.2 0) h
  let f := dottedErrorOf D ((V alg M).subtype.comp (W alg M).subtype)
    (fun H => initialDN alg M H.1) (fun _ => rfl) hInitial
    (fun H => (dotted_relations hm D hz H).2.1)
  let g := dottedErrorOf D ((K hm 0).comp (W alg M).subtype)
    (fun H => shiftedDN alg M H.1) (fun H => (Q_K hm 0 H.1).symm) hShifted
    (fun H => (dotted_relations hm D hz H).2.2)
  exact ⟨f, g, fun _ => ⟨rfl, rfl⟩⟩

private theorem jet_sub (n : ℕ) (p q : Polynomial F) :
    jet (z k) n (p - q) = jet (z k) n p - jet (z k) n q := by
  induction n generalizing p q with
  | zero => exact eval_sub p q (z k)
  | succ n ih => simp only [jet, derivative_sub, ih]

private theorem differentiate_relation_product (D : Derivation k F F) (hz : D (z k) = 1)
    (a : Polynomial k) (coeffs : Fin m → Polynomial k) (H : Coefficients) :
    D (jet (z k) 1 (a.map (algebraMap k F) * relationPolynomial coeffs H)) =
      jet (z k) 2 (a.map (algebraMap k F) * relationPolynomial coeffs H) +
      jet (z k) 1 (a.map (algebraMap k F) * relationPolynomial coeffs (dot D H)) := by
  have hProduct (Y : Coefficients) : a.map (algebraMap k F) * relationPolynomial coeffs Y =
      relationPolynomial (fun j => a * coeffs j) Y := by
    simp only [relationPolynomial, Polynomial.map_mul, Finset.mul_sum, mul_assoc]
  rw [hProduct H, hProduct (dot D H)]
  exact differentiate_evaluated_relation D hz (fun j => a * coeffs j) H (1 : Fin 2)

private theorem relation_second_jet_rule (D : Derivation k F F) (hz : D (z k) = 1)
    (i : Fin 2) (X Y : Coefficients) (t : Fin r) :
    D (relationJet alg i 1 X Y t) =
      relationJet alg i 2 X Y t + relationJet alg i 1 (dot D X) (dot D Y) t := by
  simp only [relationJet, R, jet_sub, map_sub, relationAlpha, relationBeta]
  rw [differentiate_relation_product D hz (alphaPolynomial alg 0 t) _ Y,
    differentiate_relation_product D hz (alphaPolynomial alg i.succ t) _ X]
  abel

private theorem relation_eq_zero_of_dotted_error
    (hm : Moves alg M) (D : Derivation k F F) (hz : D (z k) = 1) (hTwo : (2 : F) ≠ 0)
    {X Y : Coefficients} (h : ZeroFirstJets alg 0 X Y)
    (hRel : Q alg (dot D Y) = aVec M (0 : Fin 2).succ * Q alg (dot D X))
    (hD : Q alg (dot D X) ∈ f0N M) (he : u₁ M ⟨Q alg (dot D X), hD⟩ = 0) :
    R alg 0 X Y = 0 := by
  obtain ⟨-, hValue, hFirst⟩ := relation_jets hm 0 (dot D X) (dot D Y)
  have hFirstDot : relationJet alg 0 1 (dot D X) (dot D Y) = 0 := by
    rw [hFirst hD (hValue.mpr hRel)]
    change -shearedA alg 0 * u₁ M ⟨Q alg (dot D X), hD⟩ = 0
    rw [he, mul_zero]
  funext t
  have hDerivative := relation_second_jet_rule (alg := alg) D hz 0 X Y t
  rw [congrFun h.2 t, congrFun hFirstDot t] at hDerivative
  have hSecond : relationJet alg 0 2 X Y t = 0 := by
    simpa only [Pi.zero_apply, map_zero, add_zero] using hDerivative.symm
  exact eq_zero_of_quadratic_jet hTwo (R alg 0 X Y t) (z k)
    ((relation_jets hm 0 X Y).1 t) (congrFun h.1 t) (congrFun h.2 t) hSecond

/-- S-19. The product of the two differentiated error maps has zero kernel. -/
theorem second_error_kernel_bot (hm : Moves alg M) (D : Derivation k F F) (hz : D (z k) = 1)
    (hTwo : (2 : F) ≠ 0) {f g : W alg M →ₗ[F] E M}
    (hfg : ∀ H : W alg M,
      (f H : Fin r → F) =
        u₁ M ⟨Q alg (dot D (H.1 : Coefficients)), (dotted_relations hm D hz H).2.1⟩ ∧
      (g H : Fin r → F) =
        u₁ M ⟨Q alg (dot D (K hm 0 H.1)), (dotted_relations hm D hz H).2.2⟩) :
    LinearMap.ker (f.prod g) = ⊥ := by
  refine le_antisymm ?_ bot_le
  intro H hH
  have hPair : (f.prod g) H = 0 := hH
  have hf : (f H : Fin r → F) = 0 :=
    congrArg (fun y : E M × E M => (y.1 : Fin r → F)) hPair
  have hg : (g H : Fin r → F) = 0 :=
    congrArg (fun y : E M × E M => (y.2 : Fin r → F)) hPair
  obtain ⟨hJets₀, hJets₁⟩ := (first_error_kernel hm).2.2 H 0
  obtain ⟨hRel, hD₀, hD₁⟩ := dotted_relations hm D hz H
  have hR₀ := relation_eq_zero_of_dotted_error hm D hz hTwo hJets₀ (hRel 0).1 hD₀
    ((hfg H).1.symm.trans hf)
  have hR₁ := relation_eq_zero_of_dotted_error hm D hz hTwo hJets₁ (hRel 0).2 hD₁
    ((hfg H).2.symm.trans hg)
  have hCoeffs := identical_chain_zero hm _ _ _ (initialDN alg M H.1).2 hR₀ hR₁
  exact (Submodule.mem_bot F).mpr (Subtype.ext (Subtype.ext hCoeffs))

/-- S-20. The six errors bound the dimension of `V₀` by six times the common error dimension. -/
theorem moving_frame_dimension_bound (hm : Moves alg M) (hsM : Scaled M) (hTwo : (2 : F) ≠ 0) :
    finrank F (V0 M) ≤ 6 * finrank F (E M) := by
  obtain ⟨D, hz⟩ := exists_parameter_derivation k
  obtain ⟨f, g, hfg⟩ := dotted_error_maps hm D hz
  let combined : W alg M →ₗ[F] (E M × E M) := f.prod g
  have hKer : LinearMap.ker combined = ⊥ := second_error_kernel_bot hm D hz hTwo hfg
  have hRank := LinearMap.finrank_range_add_finrank_ker
    (K := F) (V := ↥(W alg M)) (V₂ := ↥(E M) × ↥(E M)) combined
  rw [hKer, finrank_bot, add_zero] at hRank
  have hW : finrank F (W alg M) ≤ finrank F (E M × E M) := by
    rw [← hRank]
    exact Submodule.finrank_le _
  rw [Module.finrank_prod] at hW
  have hV := (first_error_kernel hm).2.1
  omega

#print axioms dotted_error_maps
#print axioms second_error_kernel_bot
#print axioms moving_frame_dimension_bound

end YangBounds.Slope
