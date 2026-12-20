module

public import YangBounds.RigidLiftE

@[expose] public section

set_option linter.unusedSimpArgs false

/-! # Profile A for ⟨3,2,9⟩: the quotient basis (G2a) and `u ≥ 7` (Q2)

Notation as in packages A–E: `F = RatFunc k`, `V = rowSpace F ⊆ E = Ten3 F = A ⊗ W`,
`W = A ⊗ B₀ = Ten2 F`, `q_L = a_L ⊗ h_L`, `p_L`, `U′ = pairSp M f`, `u = dim U′`.

* `quotMap_bq_cub` (G2a, coordinates): in characteristic 2 the ten coordinates of
  `quotMap (b_L ⊗ q_L)` are `λ_L · n_{L,k} n_{L,l}²` (nine antisymmetric differences) and
  `λ_L · n₀n₁n₂` (trace). Paired with a cubic `κ` this gives `λ_L · κ(n_L)`.
* `quot_basis` (G2a): the ten classes `[b_L ⊗ q_L]`, `L ∈ Ω`, form a basis of `E / V`, and so do
  the classes `[a_L ⊗ p_L]`, which coincide with them (`T z_L = b ⊗ q + a ⊗ p ∈ V`). The proof
  uses only the cubic unisolvence (item 7), `λ ≠ 0` (item 7) and the row model (item 8).
* `AU U ⊆ E × E` is `A ⊗ U` for `U ⊆ W × W`, in coordinates of `A` (`AU_eq_span`);
  `dim (A ⊗ U) = 3 · dim U` (`finrank_AU`).
* `finrank_Ssl` (Q2): `S_sl = (A ⊗ U′) ∩ (V × V)` has `dim S_sl + 20 = 3u`, because
  `A ⊗ U′ → (E / V)²` is onto: `a_L ⊗ (q_L, p_L) ↦ (0, [a_L ⊗ p_L])` and
  `b_L ⊗ (q_L, p_L) ↦ ([b_L ⊗ q_L], 0)`.
* `pair_rank_ge_seven` (Q2): `u ≥ 7`. With item 12 (`u + dim D = 8`): `dim D ≤ 1`
  (`finrank_Dsp_le_one'`), and `D ≠ ⊥` gives `dim D = 1`, `u = 7` (`defect_eq_one`). -/

noncomputable section

namespace YangBounds.Rigid

open S4BedingterAusschluss K327 Fam Fam3 Module
open Slope Slope.Brent
open Matrix

universe u

local notation "J" => S4BedingterAusschluss.Jspace
local notation "H" => S8.f0N

/-! ### The ten coordinates of `E / V` and cubics -/

section Coordinates

variable {K : Type u} [Field K]

/-- The target of `quotMap`: the ten coordinates of `E / V`. -/
abbrev QCoord (K : Type u) := (Fin 3 → Fin 3 → K) × K

/-- Pairing of the ten coordinates of `E / V` with a cubic `κ`: coordinate `(k, l)` is paired
with the monomial `X_k X_l²` (`cubIdx k l`), the trace with `X₀X₁X₂`. -/
def cubPair (κ : Fin 10 → K) : QCoord K →ₗ[K] K where
  toFun x := (∑ k, ∑ l, κ (cubIdx k l) * x.1 k l) + κ 4 * x.2
  map_add' x y := by
    simp only [Prod.fst_add, Prod.snd_add, Pi.add_apply, mul_add, Finset.sum_add_distrib]
    ring
  map_smul' c x := by
    simp only [Prod.smul_fst, Prod.smul_snd, Pi.smul_apply, smul_eq_mul, RingHom.id_apply,
      mul_add, Finset.mul_sum]
    congr 1
    · exact Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => by ring
    · ring

theorem cubPair_apply (κ : Fin 10 → K) (x : QCoord K) :
    cubPair κ x = (∑ k, ∑ l, κ (cubIdx k l) * x.1 k l) + κ 4 * x.2 := rfl

/-- `finrank (E / V) = 10`. -/
theorem finrank_quot_rowSpace : finrank K (Ten3 K ⧸ rowSpace K) = 10 := by
  have h := Submodule.finrank_quotient_add_finrank (rowSpace K)
  rw [finrank_rowSpace] at h
  have h27 : finrank K (Ten3 K) = 27 := by
    simp [Module.finrank_pi_fintype]
  omega

theorem finrank_QCoord : finrank K (QCoord K) = 10 := by
  simp [Module.finrank_prod, Module.finrank_pi_fintype]

/-- `quotMap` factors through `E / V`. -/
def quotLift : (Ten3 K ⧸ rowSpace K) →ₗ[K] QCoord K := (rowSpace K).liftQ quotMap le_rfl

theorem quotLift_mkQ (x : Ten3 K) : (quotLift (K := K)) ((rowSpace K).mkQ x) = quotMap x := rfl

end Coordinates

/-! ### `A ⊗ U` in coordinates -/

section TensorA

variable {K : Type u} [Field K]

/-- `A ⊗ U ⊆ (A ⊗ W) × (A ⊗ W)` for `U ⊆ W × W`, in coordinates of `A = K³`: the pairs
`(u₁, u₂)` with `(u₁ i, u₂ i) ∈ U` for each `i`. -/
def AU (U : Submodule K (Ten2 K × Ten2 K)) : Submodule K (Ten3 K × Ten3 K) where
  carrier := {p | ∀ i, (p.1 i, p.2 i) ∈ U}
  add_mem' := by
    intro p q hp hq i
    exact U.add_mem (hp i) (hq i)
  zero_mem' := by
    intro i
    exact U.zero_mem
  smul_mem' := by
    intro c p hp i
    exact U.smul_mem c (hp i)

theorem mem_AU {U : Submodule K (Ten2 K × Ten2 K)} {p : Ten3 K × Ten3 K} :
    p ∈ AU U ↔ ∀ i, (p.1 i, p.2 i) ∈ U := Iff.rfl

theorem tens_eq_smul (x : Fin 3 → K) (w : Ten2 K) (i : Fin 3) : tens x w i = x i • w := by
  funext j l
  rfl

theorem tens_mem_AU {U : Submodule K (Ten2 K × Ten2 K)} (x : Fin 3 → K) {w : Ten2 K × Ten2 K}
    (hw : w ∈ U) : (tens x w.1, tens x w.2) ∈ AU U := by
  intro i
  show (tens x w.1 i, tens x w.2 i) ∈ U
  rw [tens_eq_smul, tens_eq_smul]
  exact U.smul_mem (x i) hw

/-- `A ⊗ U` is spanned by the pure tensors `x ⊗ w`, `x ∈ A`, `w ∈ U`. -/
theorem AU_eq_span (U : Submodule K (Ten2 K × Ten2 K)) :
    AU U = Submodule.span K
      {p | ∃ x : Fin 3 → K, ∃ w ∈ U, p = (tens x w.1, tens x w.2)} := by
  apply le_antisymm
  · intro p hp
    have e : p = ∑ i : Fin 3, (tens (Pi.single i 1) (p.1 i), tens (Pi.single i 1) (p.2 i)) := by
      refine Prod.ext ?_ ?_
      · funext i' j l
        simp only [Prod.fst_sum, Finset.sum_apply, tens_apply]
        simp [Pi.single_apply]
      · funext i' j l
        simp only [Prod.snd_sum, Finset.sum_apply, tens_apply]
        simp [Pi.single_apply]
    rw [e]
    exact Submodule.sum_mem _ fun i _ =>
      Submodule.subset_span ⟨Pi.single i 1, (p.1 i, p.2 i), hp i, rfl⟩
  · rw [Submodule.span_le]
    rintro p ⟨x, w, hw, rfl⟩
    exact tens_mem_AU x hw

/-- The coordinate isomorphism `A ⊗ U ≅ U³`, as an injective map `U³ → E × E`. -/
def AUmap (U : Submodule K (Ten2 K × Ten2 K)) : (Fin 3 → U) →ₗ[K] Ten3 K × Ten3 K where
  toFun w := (fun i => (w i : Ten2 K × Ten2 K).1, fun i => (w i : Ten2 K × Ten2 K).2)
  map_add' w w' := by
    refine Prod.ext ?_ ?_ <;> funext i <;> simp
  map_smul' c w := by
    refine Prod.ext ?_ ?_ <;> funext i <;> simp

theorem AUmap_injective (U : Submodule K (Ten2 K × Ten2 K)) : Function.Injective (AUmap U) := by
  intro w w' h
  funext i
  apply Subtype.ext
  have h1 := congrFun (congrArg Prod.fst h) i
  have h2 := congrFun (congrArg Prod.snd h) i
  exact Prod.ext h1 h2

theorem range_AUmap (U : Submodule K (Ten2 K × Ten2 K)) : LinearMap.range (AUmap U) = AU U := by
  ext p
  constructor
  · rintro ⟨w, rfl⟩ i
    exact (w i).2
  · intro hp
    exact ⟨fun i => ⟨(p.1 i, p.2 i), hp i⟩, rfl⟩

/-- `dim (A ⊗ U) = 3 · dim U`. -/
theorem finrank_AU (U : Submodule K (Ten2 K × Ten2 K)) :
    finrank K (AU U) = 3 * finrank K U := by
  rw [← range_AUmap, LinearMap.finrank_range_of_inj (AUmap_injective U)]
  simp [Module.finrank_pi_fintype]

end TensorA

/-! ### G2a and Q2 for the A₉ frame -/

section Nine

variable {k : Type u} [Field k]
variable {alg : BilinearAlgorithm k 3 2 9 44} {M : BilinearAlgorithm (RatFunc k) 3 2 9 44}

local notation "F" => RatFunc k
local notation "V" => (Fin 44 → RatFunc k)

variable {f : Fin 3 → H M}

/-- `b_L ⊗ q_L ∈ E`. -/
def bq (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) (f : Fin 3 → H M) (t : Fin 44) : Ten3 F :=
  tens (bPt M t) (rowQ M f t)

/-- `a_L ⊗ p_L ∈ E`. -/
def ap (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) (f : Fin 3 → H M) (t : Fin 44) : Ten3 F :=
  tens (aPt M t) (rowP M f t)

section CharTwo

variable [CharP k 2]

/-- `Σ aᵢ bᵢ nᵢ² = n₀ n₁ n₂` in characteristic 2. -/
theorem trace_normal_sq (a b : Fin 3 → F) :
    a 0 * b 0 * (crossProduct a b 0 * crossProduct a b 0) +
      a 1 * b 1 * (crossProduct a b 1 * crossProduct a b 1) +
      a 2 * b 2 * (crossProduct a b 2 * crossProduct a b 2) =
    crossProduct a b 0 * crossProduct a b 1 * crossProduct a b 2 := by
  simp only [cross_apply]
  simp
  linear_combination (a 0 ^ 2 * a 1 * b 1 * b 2 ^ 2 - 3 * a 0 * a 1 * a 2 * b 0 * b 1 * b 2 +
    a 0 * a 2 ^ 2 * b 0 * b 1 ^ 2 + a 1 ^ 2 * a 2 * b 0 ^ 2 * b 2) * two_eq_zero_ratFunc (k := k)


/-- **G2a, coordinates.** In characteristic 2, `quotMap (b_L ⊗ q_L)` has the coordinates
`λ n_k n_l²` and the trace `λ n₀n₁n₂`. -/
theorem quotMap_bq (hf : DiagWitness M f) {t : Fin 44} (ht : t ∈ Om M) :
    quotMap (bq M f t) =
      (fun k l => lam hf t * (normal M t k * (normal M t l * normal M t l)),
        lam hf t * (normal M t 0 * normal M t 1 * normal M t 2)) := by
  have hv : ∀ l, vals M f t l = lam hf t * (normal M t l * normal M t l) := fun l => by
    have := congrFun (vals_eq_lam hf ht) l
    simpa [sqVec] using this
  rw [quotMap_apply]
  refine Prod.ext ?_ ?_
  · funext kk l
    simp only [bq, rowQ, tens_apply, tens2_apply, hv]
    have e0 : normal M t 0 = aPt M t 1 * bPt M t 2 - aPt M t 2 * bPt M t 1 := by
      simp [normal, cross_apply]
    have e1 : normal M t 1 = aPt M t 2 * bPt M t 0 - aPt M t 0 * bPt M t 2 := by
      simp [normal, cross_apply]
    have e2 : normal M t 2 = aPt M t 0 * bPt M t 1 - aPt M t 1 * bPt M t 0 := by
      simp [normal, cross_apply]
    set c := lam hf t * (normal M t l * normal M t l)
    fin_cases kk
    · simp
      linear_combination c * e0 - c * normal M t 0 * two_eq_zero_ratFunc (k := k)
    · simp
      linear_combination c * e1 - c * normal M t 1 * two_eq_zero_ratFunc (k := k)
    · simp
      linear_combination c * e2 - c * normal M t 2 * two_eq_zero_ratFunc (k := k)
  · simp only [bq, rowQ, tens_apply, tens2_apply, hv]
    have h := trace_normal_sq (aPt M t) (bPt M t)
    simp only [normal] at *
    linear_combination (lam hf t) * h

/-- **G2a, cubic pairing.** `κ([b_L ⊗ q_L]) = λ_L · κ(n_L)`. -/
theorem cubPair_quotMap_bq (hf : DiagWitness M f) (κ : Fin 10 → F) {t : Fin 44}
    (ht : t ∈ Om M) :
    cubPair κ (quotMap (bq M f t)) = lam hf t * (cubMono (normal M t) ⬝ᵥ κ) := by
  rw [quotMap_bq hf ht, cubPair_apply]
  simp only [Fin.sum_univ_three, dotProduct, Fin.sum_univ_succ, Fin.sum_univ_zero, cubIdx,
    cubMono, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.cons_val,
    Matrix.vecHead, Matrix.vecTail, Function.comp_apply, Fin.succ_zero_eq_one, Fin.isValue]
  simp
  ring

/-- `[a_L ⊗ p_L] = [b_L ⊗ q_L]` in `E / V`: their sum `T z_L` lies in `V` (characteristic 2). -/
theorem mkQ_ap (hA : CaseA alg M) (hf : DiagWitness M f) (t : Fin 44) :
    (rowSpace F).mkQ (ap M f t) = (rowSpace F).mkQ (bq M f t) := by
  have h := rowTZ_mem hA hf t
  rw [rowTZ] at h
  have h' : (rowSpace F).mkQ (bq M f t) + (rowSpace F).mkQ (ap M f t) = 0 := by
    rw [← map_add, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero]
    exact h
  have e := eq_neg_of_add_eq_zero_right h'
  have h2 : (rowSpace F).mkQ (bq M f t) + (rowSpace F).mkQ (bq M f t) = 0 := by
    rw [← two_smul F, two_eq_zero_ratFunc, zero_smul]
  rw [e]
  exact neg_eq_of_add_eq_zero_left h2

/-- **G2a, independence.** The ten coordinate vectors `quotMap (b_L ⊗ q_L)`, `L ∈ Ω`, are
linearly independent. A relation `Σ c_L [b_L ⊗ q_L] = 0` paired with a cubic `κ` gives
`Σ c_L λ_L κ(n_L) = 0`; by unisolvence `κ` can be chosen as the Lagrange cubic of any `L`. -/
theorem quotMap_bq_linearIndependent (hA : CaseA alg M) (hf : DiagWitness M f) :
    LinearIndependent F (fun t : {t // t ∈ Om M} => quotMap (bq M f t.1)) := by
  rw [Fintype.linearIndependent_iff]
  intro c hc L
  -- the Lagrange cubic of `L`
  have hsingle : (Pi.single L.1 (1 : F) : V) ∈ KOn (K := F) (Om M) :=
    mem_KOn.mpr fun t ht => by
      rw [Pi.single_eq_of_ne]
      rintro rfl
      exact ht L.2
  obtain ⟨κ, hκ⟩ := (cubOm_bijective hA hf).2 ⟨_, hsingle⟩
  have hval (t : {t // t ∈ Om M}) :
      cubMono (normal M t.1) ⬝ᵥ κ = if t = L then 1 else 0 := by
    have := congrFun (congrArg Subtype.val hκ) t.1
    rw [cubOm_apply] at this
    simp only [t.2, ↓reduceIte] at this
    rw [this]
    show (Pi.single L.1 (1 : F) : V) t.1 = _
    by_cases h : t = L
    · subst h
      simp
    · rw [Pi.single_eq_of_ne (fun h' => h (Subtype.ext h'))]
      simp [h]
  have h := congrArg (cubPair κ) hc
  rw [map_sum, map_zero] at h
  simp only [map_smul, smul_eq_mul] at h
  have h2 : ∑ t : {t // t ∈ Om M}, c t * (lam hf t.1 * (if t = L then 1 else 0)) = 0 := by
    refine (Finset.sum_congr rfl fun t _ => ?_).trans h
    rw [cubPair_quotMap_bq hf κ t.2, hval t]
  simp only [mul_ite, mul_one, mul_zero, Finset.sum_ite_eq', Finset.mem_univ, ↓reduceIte] at h2
  exact (mul_eq_zero.mp h2).resolve_right (lam_ne_zero hA hf L.2)

omit [CharP k 2] in
theorem card_Om_subtype (hA : CaseA alg M) : Fintype.card {t // t ∈ Om M} = 10 := by
  rw [Fintype.card_coe, (frame_split hA).card_Om]

/-- The ten coordinate vectors `quotMap (b_L ⊗ q_L)` span the ten coordinates of `E / V`. -/
theorem span_quotMap_bq (hA : CaseA alg M) (hf : DiagWitness M f) :
    Submodule.span F (Set.range fun t : {t // t ∈ Om M} => quotMap (bq M f t.1)) = ⊤ :=
  (quotMap_bq_linearIndependent hA hf).span_eq_top_of_card_eq_finrank'
    (by rw [card_Om_subtype hA, finrank_QCoord])

/-- **G2a: the quotient basis.** The ten classes `[b_L ⊗ q_L]`, `L ∈ Ω`, form a basis of
`E / V`. -/
def quotBasis (hA : CaseA alg M) (hf : DiagWitness M f) :
    Basis {t // t ∈ Om M} F (Ten3 F ⧸ rowSpace F) :=
  basisOfLinearIndependentOfCardEqFinrank'
    (fun t : {t // t ∈ Om M} => (rowSpace F).mkQ (bq M f t.1))
    (LinearIndependent.of_comp (quotLift (K := F)) (quotMap_bq_linearIndependent hA hf))
    (by rw [card_Om_subtype hA, finrank_quot_rowSpace])

theorem quotBasis_apply (hA : CaseA alg M) (hf : DiagWitness M f) (t : {t // t ∈ Om M}) :
    quotBasis hA hf t = (rowSpace F).mkQ (bq M f t.1) := by
  simp [quotBasis]

/-- **G2a (`quot_basis`).** The classes `[b_L ⊗ q_L]` and the classes `[a_L ⊗ p_L]`, `L ∈ Ω`,
are each linearly independent and span `E / V`, and `[a_L ⊗ p_L] = [b_L ⊗ q_L]`. -/
theorem quot_basis (hA : CaseA alg M) (hf : DiagWitness M f) :
    (LinearIndependent F (fun t : {t // t ∈ Om M} => (rowSpace F).mkQ (bq M f t.1)) ∧
      Submodule.span F (Set.range fun t : {t // t ∈ Om M} => (rowSpace F).mkQ (bq M f t.1)) =
        ⊤) ∧
    (LinearIndependent F (fun t : {t // t ∈ Om M} => (rowSpace F).mkQ (ap M f t.1)) ∧
      Submodule.span F (Set.range fun t : {t // t ∈ Om M} => (rowSpace F).mkQ (ap M f t.1)) =
        ⊤) ∧
    ∀ t ∈ Om M, (rowSpace F).mkQ (ap M f t) = (rowSpace F).mkQ (bq M f t) := by
  have hli : LinearIndependent F (fun t : {t // t ∈ Om M} => (rowSpace F).mkQ (bq M f t.1)) :=
    LinearIndependent.of_comp (quotLift (K := F)) (quotMap_bq_linearIndependent hA hf)
  have hsp := hli.span_eq_top_of_card_eq_finrank'
    (by rw [card_Om_subtype hA, finrank_quot_rowSpace])
  have e : (fun t : {t // t ∈ Om M} => (rowSpace F).mkQ (ap M f t.1)) =
      fun t : {t // t ∈ Om M} => (rowSpace F).mkQ (bq M f t.1) :=
    funext fun t => mkQ_ap hA hf t.1
  exact ⟨⟨hli, hsp⟩, ⟨e ▸ hli, e ▸ hsp⟩, fun t _ => mkQ_ap hA hf t⟩

/-! #### Q2 -/

/-- `S_sl = (A ⊗ U′) ∩ (V × V)`. -/
def Ssl (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) (f : Fin 3 → H M) :
    Submodule F (Ten3 F × Ten3 F) :=
  AU (pairSp M f) ⊓ (rowSpace F).prod (rowSpace F)

/-- The map `E × E → (E / V)²` in the ten coordinates. -/
def quotMap2 : Ten3 F × Ten3 F →ₗ[F] QCoord F × QCoord F := quotMap.prodMap quotMap

omit [CharP k 2] in
theorem ker_quotMap2 : LinearMap.ker (quotMap2 (k := k)) = (rowSpace F).prod (rowSpace F) := by
  rw [quotMap2, LinearMap.ker_prodMap]
  rfl

omit [CharP k 2] in
theorem pair_mem_pairSp {t : Fin 44} (ht : t ∈ Om M) :
    (rowQ M f t, rowP M f t) ∈ pairSp M f :=
  Submodule.subset_span ⟨t, ht, rfl⟩

/-- `A ⊗ U′ → (E / V)²` is onto. -/
theorem map_AU_quotMap2 (hA : CaseA alg M) (hf : DiagWitness M f) :
    (AU (pairSp M f)).map (quotMap2 (k := k)) = ⊤ := by
  have hsp := span_quotMap_bq hA hf
  -- `b_L ⊗ (q_L, p_L) ↦ ([b_L ⊗ q_L], 0)`
  have h1 : ∀ y : QCoord F, (y, 0) ∈ (AU (pairSp M f)).map (quotMap2 (k := k)) := by
    intro y
    have hy : y ∈ Submodule.span F
        (Set.range fun t : {t // t ∈ Om M} => quotMap (bq M f t.1)) := by
      rw [hsp]; trivial
    have hle : Submodule.span F (Set.range fun t : {t // t ∈ Om M} => quotMap (bq M f t.1)) ≤
        ((AU (pairSp M f)).map (quotMap2 (k := k))).comap
          (LinearMap.inl F (QCoord F) (QCoord F)) := by
      rw [Submodule.span_le]
      rintro _ ⟨t, rfl⟩
      refine ⟨(tens (bPt M t.1) (rowQ M f t.1), tens (bPt M t.1) (rowP M f t.1)),
        tens_mem_AU (bPt M t.1) (pair_mem_pairSp t.2), ?_⟩
      have hN : quotMap (tens (bPt M t.1) (rowP M f t.1)) = 0 := rowNZ_mem hA hf t.1
      simp only [quotMap2, LinearMap.prodMap_apply, hN, LinearMap.inl_apply]
      rfl
    exact hle hy
  -- `a_L ⊗ (q_L, p_L) ↦ (0, [a_L ⊗ p_L]) = (0, [b_L ⊗ q_L])`
  have h2 : ∀ y : QCoord F, (0, y) ∈ (AU (pairSp M f)).map (quotMap2 (k := k)) := by
    intro y
    have hy : y ∈ Submodule.span F
        (Set.range fun t : {t // t ∈ Om M} => quotMap (bq M f t.1)) := by
      rw [hsp]; trivial
    have hle : Submodule.span F (Set.range fun t : {t // t ∈ Om M} => quotMap (bq M f t.1)) ≤
        ((AU (pairSp M f)).map (quotMap2 (k := k))).comap
          (LinearMap.inr F (QCoord F) (QCoord F)) := by
      rw [Submodule.span_le]
      rintro _ ⟨t, rfl⟩
      refine ⟨(tens (aPt M t.1) (rowQ M f t.1), tens (aPt M t.1) (rowP M f t.1)),
        tens_mem_AU (aPt M t.1) (pair_mem_pairSp t.2), ?_⟩
      have hZ : quotMap (tens (aPt M t.1) (rowQ M f t.1)) = 0 := rowZ_mem hf t.1
      have hP : quotMap (tens (aPt M t.1) (rowP M f t.1)) = quotMap (bq M f t.1) := by
        have := congrArg (quotLift (K := F)) (mkQ_ap hA hf t.1)
        rwa [quotLift_mkQ, quotLift_mkQ] at this
      simp only [quotMap2, LinearMap.prodMap_apply, hZ, hP, LinearMap.inr_apply]
    exact hle hy
  rw [eq_top_iff]
  rintro ⟨y1, y2⟩ -
  have e : ((y1, y2) : QCoord F × QCoord F) = (y1, 0) + (0, y2) := by simp
  rw [e]
  exact add_mem (h1 y1) (h2 y2)

/-- **Q2, dimension.** `dim S_sl + 20 = 3u`, i.e. `dim S_sl = 3u − 2s` with `s = |Ω| = 10`. -/
theorem finrank_Ssl (hA : CaseA alg M) (hf : DiagWitness M f) :
    finrank F (Ssl M f) + 20 = 3 * finrank F (pairSp M f) := by
  set g := (quotMap2 (k := k)).domRestrict (AU (pairSp M f))
  have hrn := LinearMap.finrank_range_add_finrank_ker g
  have hrange : LinearMap.range g = ⊤ := by
    rw [LinearMap.range_domRestrict, map_AU_quotMap2 hA hf]
  rw [hrange, finrank_top, Module.finrank_prod, finrank_QCoord, finrank_AU] at hrn
  have hker : finrank F (LinearMap.ker g) = finrank F (Ssl M f) := by
    have hinj : Function.Injective ((AU (pairSp M f)).subtype.comp (LinearMap.ker g).subtype) :=
      (AU (pairSp M f)).injective_subtype.comp (LinearMap.ker g).injective_subtype
    rw [← LinearMap.finrank_range_of_inj hinj]
    suffices hr : LinearMap.range ((AU (pairSp M f)).subtype.comp (LinearMap.ker g).subtype) =
        Ssl M f by rw [hr]
    ext p
    simp only [LinearMap.mem_range, LinearMap.coe_comp, Submodule.coe_subtype,
      Function.comp_apply, Ssl, Submodule.mem_inf, ← ker_quotMap2, LinearMap.mem_ker]
    constructor
    · rintro ⟨⟨⟨x, hx⟩, hxk⟩, rfl⟩
      exact ⟨hx, by simpa [g] using hxk⟩
    · rintro ⟨hx, hxk⟩
      exact ⟨⟨⟨p, hx⟩, by simpa [g] using hxk⟩, rfl⟩
  omega

theorem finrank_Ssl_eq (hA : CaseA alg M) (hf : DiagWitness M f) :
    finrank F (Ssl M f) = 3 * finrank F (pairSp M f) - 20 := by
  have h := finrank_Ssl hA hf
  omega

/-- **Q2: `u ≥ 7`.** -/
theorem pair_rank_ge_seven (hA : CaseA alg M) (hf : DiagWitness M f) :
    7 ≤ finrank F (pairSp M f) := by
  have h := finrank_Ssl hA hf
  omega

/-- **Consequence: `dim D ≤ 1`** (item 12 with Q2). -/
theorem finrank_Dsp_le_one' (hA : CaseA alg M) (hf : DiagWitness M f) :
    finrank F (Dsp (rowT hA hf) (rowN hA hf)) ≤ 1 :=
  finrank_Dsp_le_one hA hf (pair_rank_ge_seven hA hf)

/-- For H: with `D ≠ ⊥` (item 15), `dim D = 1` and `u = 7`. -/
theorem defect_eq_one (hA : CaseA alg M) (hf : DiagWitness M f)
    (hD : Dsp (rowT hA hf) (rowN hA hf) ≠ ⊥) :
    finrank F (Dsp (rowT hA hf) (rowN hA hf)) = 1 ∧ finrank F (pairSp M f) = 7 :=
  finrank_Dsp_eq_one hA hf (pair_rank_ge_seven hA hf) hD

/-- **Package F′.** G2a (`quot_basis`), Q2 (`dim S_sl + 20 = 3u`, `u ≥ 7`) and `dim D ≤ 1`. -/
theorem quot_pair_rank (hA : CaseA alg M) (hf : DiagWitness M f) :
    Submodule.span F (Set.range fun t : {t // t ∈ Om M} => (rowSpace F).mkQ (bq M f t.1)) = ⊤ ∧
    LinearIndependent F (fun t : {t // t ∈ Om M} => (rowSpace F).mkQ (bq M f t.1)) ∧
    finrank F (Ssl M f) + 20 = 3 * finrank F (pairSp M f) ∧
    7 ≤ finrank F (pairSp M f) ∧
    finrank F (Dsp (rowT hA hf) (rowN hA hf)) ≤ 1 :=
  ⟨(quot_basis hA hf).1.2, (quot_basis hA hf).1.1, finrank_Ssl hA hf,
    pair_rank_ge_seven hA hf, finrank_Dsp_le_one' hA hf⟩

end CharTwo

end Nine

#print axioms cubPair_apply
#print axioms finrank_quot_rowSpace
#print axioms finrank_QCoord
#print axioms quotLift_mkQ
#print axioms mem_AU
#print axioms tens_eq_smul
#print axioms tens_mem_AU
#print axioms AU_eq_span
#print axioms AUmap_injective
#print axioms range_AUmap
#print axioms finrank_AU
#print axioms trace_normal_sq
#print axioms quotMap_bq
#print axioms cubPair_quotMap_bq
#print axioms mkQ_ap
#print axioms quotMap_bq_linearIndependent
#print axioms card_Om_subtype
#print axioms span_quotMap_bq
#print axioms quotBasis_apply
#print axioms quot_basis
#print axioms ker_quotMap2
#print axioms pair_mem_pairSp
#print axioms map_AU_quotMap2
#print axioms finrank_Ssl
#print axioms finrank_Ssl_eq
#print axioms pair_rank_ge_seven
#print axioms finrank_Dsp_le_one'
#print axioms defect_eq_one
#print axioms quot_pair_rank

end YangBounds.Rigid
