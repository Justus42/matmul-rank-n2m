module

public import YangBounds.SlopePairSpace
public import YangBounds.SlopeSixteen
public import YangBounds.SlopeQuadraticBound
import Mathlib.LinearAlgebra.Charpoly.Basic

@[expose] public section

/-! # The short certificate Z63 and the slope 63/13 for `2 ≠ 0`

Prose sources: `erkundung/char2-allgemein/opus-kette-63-13.md` (inventory table, §1, §4).

* `exists_good_direction'`: a good direction `(1, t)` with `t ≠ 0`.
* `weighted_Z63`: the certificate Z63 with a natural number `δ` in place of `δ_T`. Its two
  hypotheses are LPQ, in the form `6(n − B) ≤ dim HP₂ + q_Y + 3·dim EE + δ`, and RET-v,
  `δ ≤ (n − B) + 4v + q_Y + 4R − 2·dim EE + 2ν` (in `ℤ`). The conclusion is `63 m ≤ 13 r`.
* `slope_63_13_moving_ne_two`, `slope_63_13_algorithm_length_ne_two`: `δ = 0` for `2 ≠ 0`.

The rows used are the inventory rows of `opus-kette-63-13.md`; the three rows on `ℓ₀` and `d_Ω`
are replaced by `qY_le_ell` with `ell_eq`. -/

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open R328 (cLam lVec)
open scoped BigOperators

universe u

/-! ### A good direction with nonzero second coefficient -/

section GoodDirection

variable {K : Type u} [Field K] {m r : ℕ}

local notation "V" => (Fin r → K)

variable (M : BilinearAlgorithm K 3 2 m r)

/-- Copy of the private pencil formula of `SlopeQuadratic.lean`. -/
private theorem uOnH_pencil' (t : K) :
    uOnH M ![1, t] = uOnH M (direction 0) + t • uOnH M (direction 1) := by
  apply LinearMap.ext
  intro h
  have hp : R328.piNl M ![1, t] h =
      R328.piNl M (direction 0) h + t • R328.piNl M (direction 1) h := by
    rw [R328.piNl_apply, R328.piNl_apply, R328.piNl_apply, ← map_smul, ← map_add]
    apply congrArg (piJ M)
    apply Subtype.ext
    change lVec M ![1, t] * (h : V) =
      lVec M (direction 0) * (h : V) + t • (lVec M (direction 1) * (h : V))
    rw [lVec_direction', lVec_direction']
    simp [lVec, add_mul]
  simp only [LinearMap.add_apply, LinearMap.smul_apply, uOnH_formula', hp]
  funext i
  simp [direction, lVec, cLam, Pi.mul_apply, Pi.add_apply, Pi.sub_apply, Pi.smul_apply,
    smul_eq_mul]
  ring

private theorem uOnHE_pencil' (t : K) :
    uOnHE M ![1, t] = uOnHE M (direction 0) + t • uOnHE M (direction 1) := by
  apply LinearMap.ext
  intro h
  exact LinearMap.congr_fun (uOnH_pencil' M t) h.1

end GoodDirection

section Pencil'

variable {F A B : Type u} [Field F] [AddCommGroup A] [Module F A]
  [AddCommGroup B] [Module F B] [FiniteDimensional F B]

/-- Copy of the private `second_rank_polynomial` of `SlopeQuadratic.lean`. -/
private theorem second_rank_polynomial' (f g : A →ₗ[F] B) :
    ∃ p : Polynomial F, p ≠ 0 ∧ ∀ t, p.eval t ≠ 0 →
      finrank F (LinearMap.range g) ≤ finrank F (LinearMap.range (f + t • g)) := by
  let R := LinearMap.range g
  obtain ⟨j, hj⟩ := g.rangeRestrict.exists_rightInverse_of_surjective g.range_rangeRestrict
  obtain ⟨q, hq⟩ := R.subtype.exists_leftInverse_of_injective
    (LinearMap.ker_eq_bot.mpr Subtype.val_injective)
  let c : Module.End F R := (q.comp f).comp j
  have hgj : g.comp j = R.subtype := by
    apply LinearMap.ext
    intro x
    exact congrArg Subtype.val (LinearMap.congr_fun hj x)
  refine ⟨(-c).charpoly, (LinearMap.charpoly_monic (-c)).ne_zero, ?_⟩
  intro t ht
  let a := f + t • g
  let b := (q.comp a).comp j
  have hb : b = algebraMap F (Module.End F R) t - (-c) := by
    apply LinearMap.ext
    intro x
    have hgx : q (g (j x)) = x := LinearMap.congr_fun
      (show q.comp (g.comp j) = LinearMap.id by rw [hgj, hq]) x
    simp [b, a, c, Algebra.algebraMap_eq_smul_one, hgx, add_comm]
  rw [LinearMap.eval_charpoly, ← hb] at ht
  have hbi : Function.Injective b :=
    LinearMap.ker_eq_bot.mp
      (not_ne_iff.mp (fun h => ht (LinearMap.det_eq_zero_iff_ker_ne_bot.mpr h)))
  have hi : Function.Injective (a.comp j) := by
    intro x y he
    exact hbi (congrArg q he)
  rw [← LinearMap.finrank_range_of_inj hi]
  exact Submodule.finrank_mono (LinearMap.range_comp_le_range _ _)

variable {k : Type u} [Field k] [Algebra k F]

/-- Copy of the private `finite_bad_second` of `SlopeQuadratic.lean`. -/
private theorem finite_bad_second' (f g : A →ₗ[F] B) :
    { t : k | ¬finrank F (LinearMap.range g) ≤
      finrank F (LinearMap.range (f + (algebraMap k F t) • g)) }.Finite := by
  obtain ⟨p, hp, hgood⟩ := second_rank_polynomial' f g
  refine ((Polynomial.finite_setOfPred_isRoot hp).preimage
    (RingHom.injective (algebraMap k F)).injOn).subset ?_
  intro t ht
  by_contra ht'
  exact ht (hgood _ ht')

/-- Copy of the private `finite_bad_pencil` of `SlopeQuadratic.lean`. -/
private theorem finite_bad_pencil' (f g : A →ₗ[F] B) :
    { t : k | ¬ (finrank F (LinearMap.range f) ≤
      finrank F (LinearMap.range (f + (algebraMap k F t) • g)) ∧
      finrank F (LinearMap.range g) ≤
        finrank F (LinearMap.range (f + (algebraMap k F t) • g))) }.Finite := by
  let B₁ : Set k := { t | ¬finrank F (LinearMap.range f) ≤
      finrank F (LinearMap.range (g + (algebraMap k F t) • f)) }
  let B₂ : Set k := { t | ¬finrank F (LinearMap.range g) ≤
      finrank F (LinearMap.range (f + (algebraMap k F t) • g)) }
  have hb₁ : B₁.Finite := finite_bad_second' g f
  have hb₂ : B₂.Finite := finite_bad_second' f g
  refine (((Set.finite_singleton (0 : k)).union (hb₁.preimage inv_injective.injOn)).union
    hb₂).subset ?_
  intro t ht
  by_contra hbad
  have ht0 : t ≠ 0 := fun h => hbad (Or.inl (Or.inl h))
  have ha0 : algebraMap k F t ≠ 0 := (map_ne_zero (algebraMap k F)).mpr ht0
  have hf : finrank F (LinearMap.range f) ≤
      finrank F (LinearMap.range (g + (algebraMap k F t⁻¹) • f)) :=
    Decidable.not_not.mp (fun h => hbad (Or.inl (Or.inr h)))
  have hg : finrank F (LinearMap.range g) ≤
      finrank F (LinearMap.range (f + (algebraMap k F t) • g)) :=
    Decidable.not_not.mp (fun h => hbad (Or.inr h))
  have ha : (algebraMap k F t) • (g + (algebraMap k F t⁻¹) • f) =
      f + (algebraMap k F t) • g := by
    rw [smul_add, smul_smul, ← map_mul, mul_inv_cancel₀ ht0, map_one, one_smul, add_comm]
  have hr := LinearMap.range_smul (g + (algebraMap k F t⁻¹) • f) _ ha0
  rw [ha] at hr
  exact ht ⟨by rwa [← hr] at hf, hg⟩

end Pencil'

section JointPencils'

variable {F A B C : Type u} [Field F] [AddCommGroup A] [Module F A]
  [AddCommGroup B] [Module F B] [AddCommGroup C] [Module F C] [FiniteDimensional F C]

/-- Copy of the private `pencilRanks` of `SlopeQuadratic.lean`. -/
private def pencilRanks' (f g : A →ₗ[F] C) (t : F) : Prop :=
  finrank F (LinearMap.range f) ≤ finrank F (LinearMap.range (f + t • g)) ∧
  finrank F (LinearMap.range g) ≤ finrank F (LinearMap.range (f + t • g))

/-- Copy of the private `choose_pencils` of `SlopeQuadratic.lean`. -/
private theorem choose_pencils' {k : Type u} [Field k] [Infinite k] [Algebra k F]
    (f g : A →ₗ[F] C) (f' g' : B →ₗ[F] C)
    (Zbad : Set k) (hZ : Zbad.Finite) :
    ∃ t : k, t ∉ Zbad ∧ pencilRanks' f g (algebraMap k F t) ∧
      pencilRanks' f' g' (algebraMap k F t) := by
  classical
  let D : Set k := {t | ¬pencilRanks' f g (algebraMap k F t)}
  let E : Set k := {t | ¬pencilRanks' f' g' (algebraMap k F t)}
  let bad : Set k := Zbad ∪ D ∪ E
  have hD : D.Finite := finite_bad_pencil' f g
  have hE : E.Finite := finite_bad_pencil' f' g'
  have hb : bad.Finite := (hZ.union hD).union hE
  have hn : bad ≠ Set.univ := by
    intro he
    exact Set.infinite_univ.not_finite (he ▸ hb)
  obtain ⟨t, ht⟩ := Set.nonempty_compl.mpr hn
  change t ∉ bad at ht
  have h₀ : t ∉ Zbad := fun h => ht (Or.inl (Or.inl h))
  have h₁ : t ∉ D := fun h => ht (Or.inl (Or.inr h))
  have h₂ : t ∉ E := fun h => ht (Or.inr h)
  exact ⟨t, h₀, not_not.mp h₁, not_not.mp h₂⟩

end JointPencils'

section GoodDirection

variable {K : Type u} [Field K] {m r : ℕ}

local notation "V" => (Fin r → K)

variable (M : BilinearAlgorithm K 3 2 m r)

/-- Copy of the private `finite_bad_coset` of `SlopeQuadratic.lean`. -/
private theorem finite_bad_coset' {k : Type u} [Field k] [Algebra k K] (hs : Scaled M)
    (i : ↥(Om M)) : { t : k | cLam M ![1, algebraMap k K t] i = 0 }.Finite := by
  have he (t : k) : cLam M ![1, algebraMap k K t] i =
      cVec M 1 i + algebraMap k K t * cVec M 2 i := by
    change (1 : K) * cVec M 1 i + algebraMap k K t * cVec M 2 i = _
    rw [one_mul]
  by_cases h : cVec M 2 i = 0
  · have hn : cVec M 1 i ≠ 0 := by
      intro h1
      have hY := ((scaled_basics_gen M hs).2.2.2.2 i).mpr ⟨h1, h⟩
      have hO := satzG_mem_Om.mp i.2
      omega
    refine Set.finite_empty.subset ?_
    intro t ht
    change cLam M ![1, algebraMap k K t] i = 0 at ht
    exact (hn (by simpa only [he, h, mul_zero, add_zero] using ht)).elim
  · refine ((Set.finite_singleton (-cVec M 1 i / cVec M 2 i)).preimage
      (RingHom.injective (algebraMap k K)).injOn).subset ?_
    intro t ht
    change algebraMap k K t = _
    apply (eq_div_iff h).mpr
    change cLam M ![1, algebraMap k K t] i = 0 at ht
    rw [he] at ht
    linear_combination ht

/-- T-48 with `t ≠ 0`: one nonzero constant satisfies the nonvanishing and both generic rank
conditions. The proof of `exists_good_direction` with `0` added to the finite bad set. -/
theorem exists_good_direction' {k : Type u} [Field k] [Infinite k] [Algebra k K]
    (hs : Scaled M) : ∃ t : k, t ≠ 0 ∧ GoodDirection M ![1, algebraMap k K t] := by
  classical
  let f (i : Fin 2) : HE M →ₗ[K] V := uOnHE M (direction i)
  let y (i : Fin 2) : S8.f0N M →ₗ[K] V := (onSet (Yset M)).comp (uOnH M (direction i))
  let C (i : ↥(Om M)) : Set k := {t | cLam M ![1, algebraMap k K t] i = 0}
  have hC : (⋃ i, C i).Finite := Set.finite_iUnion (f := C) (finite_bad_coset' M hs)
  have hZ : ({0} ∪ ⋃ i, C i).Finite := (Set.finite_singleton 0).union hC
  obtain ⟨t, ht, hD', hE'⟩ := choose_pencils' (k := k) (F := K)
    (A := ↥(HE M)) (B := ↥(S8.f0N M)) (C := V) (f 0) (f 1) (y 0) (y 1) _ hZ
  have ht0 : t ≠ 0 := fun h => ht (Or.inl h)
  have htC : t ∉ ⋃ i, C i := fun h => ht (Or.inr h)
  have hy : (onSet (Yset M)).comp (uOnH M ![1, algebraMap k K t]) =
      y 0 + (algebraMap k K t) • y 1 := by
    rw [uOnH_pencil', LinearMap.comp_add, LinearMap.comp_smul]
  refine ⟨t, ht0, ?_, ?_, ?_⟩
  · intro i hi h
    exact htC (Set.mem_iUnion.mpr ⟨⟨i, hi⟩, h⟩)
  · intro i
    unfold rE
    rw [uOnHE_pencil']
    fin_cases i
    · exact hD'.1
    · exact hD'.2
  · intro i
    rw [hy]
    fin_cases i
    · exact hE'.1
    · exact hE'.2

end GoodDirection

/-! ### The certificate Z63 in the moving frame -/

section Moving

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r} {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k

/-- `2 ≠ 0` passes from `k` to `k(z)`. -/
theorem two_ne_zero_ratFunc (hTwo : (2 : k) ≠ 0) : (2 : F) ≠ 0 := by
  rw [← map_ofNat (algebraMap k F) 2]
  exact (map_ne_zero (algebraMap k F)).mpr hTwo

/-- `B ≤ n`: the rank of `ψ` on `H` is at most `dim H`. -/
theorem bE_le_n : (bE M : ℤ) ≤ n M := by
  unfold n bE
  exact_mod_cast LinearMap.finrank_range_le (psi M)

/-- The certificate Z63 (`opus-kette-63-13.md`, §4) with a natural number `δ` in place of `δ_T`.
Hypotheses: LPQ `6(n − B) ≤ dim HP₂ + q_Y + 3·dim EE + δ` and RET-v
`δ ≤ (n − B) + 4v + q_Y + 4R − 2·dim EE + 2ν`. Rows and weights (common factor `160`):
`DIM1` 160, `DIM2` 32, `v = n − s` −120, `ell_eq` −60, `qY_le_ell` 60, `rank_EE_le` 35,
`bE_add_rE_le_nu` 130, `qOm_le` 140, `uS_add_nu_le` 20, `dS_le` 60, `rE_le_aS` 40,
`N0_moving` 20, `quadratic_target_bound` 30, LPQ 30, RET-v 30, and the nonnegativity of
`dim EE` 5, `g` 20, `ν` 30, `v` 10, `e` 800, `h*` 320. -/
theorem weighted_Z63 (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) (hl : l 0 = 1)
    (hgood : GoodDirection M l) (δ : ℕ)
    (hLPQ : 6 * (n M - (bE M : ℤ)) ≤
      (finrank F (HP2 M) : ℤ) + (qY M : ℤ) + 3 * (finrank F (EE M) : ℤ) + (δ : ℤ))
    (hRET : (δ : ℤ) ≤ (n M - (bE M : ℤ)) + 4 * v M + (qY M : ℤ) + 4 * (rE M l : ℤ) -
      2 * (finrank F (EE M) : ℤ) + 2 * (nu M l : ℤ)) :
    63 * (m : ℤ) ≤ 13 * (r : ℤ) := by
  have hN0 := N0_moving hm hs l hl hgood
  have hN0' : 2 * s M + (bE M : ℤ) + (rE M l : ℤ) + 2 * (aS M : ℤ) ≤
      3 * (dS M : ℤ) + (uS M : ℤ) + 3 * (nu M l : ℤ) := by
    unfold s
    exact_mod_cast hN0
  have hEE : (finrank F (EE M) : ℤ) ≤ 2 * (rE M l : ℤ) := by
    exact_mod_cast rank_EE_le M l hgood
  have hQ19 := bE_add_rE_le_nu hm hs l hgood.1
  have hq := qOm_le (M := M) hs
  have huS := uS_add_nu_le hm hs l
  have hdS := dS_le (M := M) hs
  have hRa : (rE M l : ℤ) ≤ (aS M : ℤ) := by exact_mod_cast rE_le_aS hm hs l
  have hQ12 := quadratic_target_bound (M := M)
  have hqY : (qY M : ℤ) ≤ (ell M : ℤ) := by exact_mod_cast qY_le_ell (M := M) hs
  have hell := ell_eq (M := M) hs
  have hqq : (qDim M : ℤ) = (qOm M : ℤ) := rfl
  have huu : (uDim M : ℤ) = (uU M : ℤ) := rfl
  obtain ⟨hDIM1, hDIM2⟩ := slope_dimension_identities (M := M) hs
  obtain ⟨hv, hg, -, he, hh⟩ := koszul_defects_nonneg (M := M) hs
  have hx : x M = 5 * (r : ℤ) - 24 * (m : ℤ) := rfl
  have hvn : v M = n M - s M := rfl
  have h0EE : (0 : ℤ) ≤ finrank F (EE M) := Int.natCast_nonneg _
  have h0nu : (0 : ℤ) ≤ nu M l := Int.natCast_nonneg _
  rw [hqq, huu] at hell
  rw [hx] at hDIM1 hDIM2
  have key : 160 * (63 * (m : ℤ)) ≤ 160 * (13 * (r : ℤ)) := by
    linear_combination -160 * hDIM1 - 32 * hDIM2 + 120 * hvn + 60 * hell + 60 * hqY + 35 * hEE +
      130 * hQ19 + 140 * hq + 20 * huS + 60 * hdS + 40 * hRa + 20 * hN0' + 30 * hQ12 +
      30 * hLPQ + 30 * hRET + 5 * h0EE + 20 * hg + 30 * h0nu + 10 * hv + 800 * he + 320 * hh
  omega

/-- The slope 63/13 in the moving frame for `2 ≠ 0`: `δ = 0`, LPQ is
`quadratic_dimension_budget`, and RET-v holds because `B ≤ n`, `v ≥ 0` and `dim EE ≤ 2R`. -/
theorem slope_63_13_moving_ne_two (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : k) ≠ 0) :
    63 * (m : ℤ) ≤ 13 * (r : ℤ) := by
  let : Infinite F := infinite_ratFunc k
  have hTwo' : (2 : F) ≠ 0 := two_ne_zero_ratFunc hTwo
  obtain ⟨t, hgood⟩ := exists_good_direction M (k := F) hs
  set l : Fin 2 → F := ![1, algebraMap F F t] with hldef
  have hLPQ := quadratic_dimension_budget M hs hTwo'
  have hB := bE_le_n (M := M)
  have hEE : (finrank F (EE M) : ℤ) ≤ 2 * (rE M l : ℤ) := by
    exact_mod_cast rank_EE_le M l hgood
  obtain ⟨hv, -, -, -, -⟩ := koszul_defects_nonneg (M := M) hs
  have h1 : (0 : ℤ) ≤ qY M := Int.natCast_nonneg _
  have h2 : (0 : ℤ) ≤ nu M l := Int.natCast_nonneg _
  refine weighted_Z63 hm hs l (by simp [l]) hgood 0 (by push_cast; linarith) ?_
  push_cast
  linarith

end Moving

end YangBounds.Slope.Brent

namespace YangBounds

open Slope Slope.Brent K327 Module

universe u

/-- Every algorithm for `⟨3,2,m⟩` over a field with `2 ≠ 0` has length `r` with
`63 m ≤ 13 r`. -/
theorem slope_63_13_algorithm_length_ne_two (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0)
    {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) : 63 * m ≤ 13 * r := by
  classical
  let : Infinite (RatFunc K) := infinite_ratFunc K
  let base := alg.baseChange (RatFunc K)
  let r' := (Finset.univ.filter fun i => base.alpha i ≠ 0).card
  let trimmed : BilinearAlgorithm (RatFunc K) 3 2 m r' := YangN3Teil2.removeZeroAlpha base
  have htrimmed : ∀ i, trimmed.alpha i ≠ 0 := YangN3Teil2.removeZeroAlpha_alpha_ne_zero base
  have hUpper : r' ≤ r := YangN3Teil2.removeZeroAlpha_length_le base
  obtain ⟨scaled, hs, -, -⟩ := Fam.frame_gen trimmed htrimmed
  obtain ⟨M, hsM, hMoves⟩ := exists_moving_frame scaled hs
  have hTwo' : (2 : RatFunc K) ≠ 0 := Slope.Brent.two_ne_zero_ratFunc hTwo
  have h := slope_63_13_moving_ne_two hMoves hsM hTwo'
  omega

/-- `63 m ≤ 13 R_K(⟨3,2,m⟩)` over every field with `2 ≠ 0`. -/
theorem lower_bound_slope_63_13_ne_two (K : Type u) [Field K] (hTwo : (2 : K) ≠ 0) (m : ℕ) :
    63 * m ≤ 13 * YangBounds.tensorRank K 3 2 m := by
  obtain ⟨alg⟩ := tensorRank_attained (K := K) (n := 3) (l := 2) (m := m)
  exact slope_63_13_algorithm_length_ne_two K hTwo alg

end YangBounds

open YangBounds.Slope.Brent in
#print axioms exists_good_direction'
open YangBounds.Slope.Brent in
#print axioms weighted_Z63
open YangBounds.Slope.Brent in
#print axioms slope_63_13_moving_ne_two
#print axioms YangBounds.slope_63_13_algorithm_length_ne_two
#print axioms YangBounds.lower_bound_slope_63_13_ne_two
