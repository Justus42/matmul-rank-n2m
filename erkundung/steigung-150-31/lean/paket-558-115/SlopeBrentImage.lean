module

public import YangBounds.SlopePairSpacePlus

@[expose] public section

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open R328 (Gmap cLam lVec Usp)

universe u

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r} {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N

variable (M) in
/-- The full first error rank, before restriction to either support. -/
def firstRank : ℕ := finrank F (LinearMap.range (brentU M))

variable (M) in
/-- The discrepancy of an actual Brent pair. -/
def discrepancy : J30 M →ₗ[F] V := (Gmap M).comp ((brentU M).prod (brentQ M))

variable (M) in
/-- Only actual discrepancies and the supported part of S are needed. -/
def actualSpace : Submodule F V := USp M ⊔ LinearMap.range (discrepancy M)

theorem direction_errors (hs : Scaled M) (l : Fin 2 → F) (h : H M) :
    ∃ j : J30 M, brentU M j = uOnH M l h ∧ discrepancy M j = cLam M l * psi M h := by
  let z := Submodule.inclusion (f0N_le_HLambda M l) h
  refine ⟨-directionSyzygy M l z, ?_, ?_⟩
  · rw [map_neg]
    exact (congrArg Prod.fst (directional_factor M hs l z)).symm
  · rw [← Gmap_pair M hs, ← directionalOnH_apply]
    change Gmap M (brentU M _, brentQ M _) = Gmap M (directionalF M l z)
    rw [map_neg, map_neg, directional_factor M hs]
    rfl

theorem direction_ranks (hs : Scaled M) (l : Fin 2 → F) :
    finrank F (LinearMap.range (uOnH M l)) ≤ firstRank M ∧
    finrank F (LinearMap.range ((onSet (Yset M)).comp (uOnH M l))) ≤ qY M := by
  constructor
  · apply Submodule.finrank_mono
    rintro _ ⟨h, rfl⟩
    obtain ⟨j, hj, -⟩ := direction_errors hs l h
    exact ⟨j, hj⟩
  · apply Submodule.finrank_mono
    rintro _ ⟨h, rfl⟩
    obtain ⟨j, hj, -⟩ := direction_errors hs l h
    exact ⟨j, congrArg (onSet (Yset M)) hj⟩

/-- Row (5). Use the two projections of DS as in le_dS, now with all syzygies. -/
theorem first_budget (hm : Moves alg M) (hs : Scaled M) :
    firstRank M ≤ uS M + qY M ∧ (uS M : ℤ) + qY M ≤ g M + 2 * d M := by
  constructor
  · have hr := YangN3Teil3.finrank_map_add_finrank_inf_ker (onSet (K := F) (Yset M))
      (LinearMap.range (brentU M))
    rw [inf_ker_onSet_Y M hs] at hr
    have hle : LinearMap.range (brentU M) ⊓ KOn (Om M) ≤ USp M := by
      rintro _ ⟨⟨j, rfl⟩, hO⟩
      exact ⟨moving_brent_range hm ⟨j, rfl⟩, (brent_pair_facts M hs j).1, hO⟩
    have := Submodule.finrank_mono hle
    unfold firstRank uS qY
    rw [LinearMap.range_comp]
    omega
  · have e1 := YangN3Teil3.finrank_map_add_finrank_inf_ker (LinearMap.fst F V V) (DS M)
    have e2 := YangN3Teil3.finrank_map_add_finrank_inf_ker (onSet (Yset M))
      ((DS M).map (LinearMap.fst F V V))
    have h1 : (Usp M).map (LinearMap.inr F V V) ≤ DS M ⊓ LinearMap.ker (LinearMap.fst F V V) := by
      rintro _ ⟨w, hw, rfl⟩
      refine ⟨(mem_DS M).2 ⟨⟨⟨(Kprime M).zero_mem, hw.1⟩, ?_⟩, (subP1 M _).zero_mem⟩, rfl⟩
      change onSet (Yset M) (bVec M 0 * 0 - w) = 0
      rw [mul_zero, zero_sub, map_neg, onSet_Y_eq_zero_of_KOn M hw.2, neg_zero]
    have h2 : USp M ≤ (DS M).map (LinearMap.fst F V V) ⊓ LinearMap.ker (onSet (Yset M)) := by
      intro f hf
      refine ⟨⟨(f, 0), (mem_DS M).2 ⟨⟨⟨hf.2.1, (Kprime M).zero_mem⟩, ?_⟩, hf.1⟩, rfl⟩, ?_⟩
      · change onSet (Yset M) (bVec M 0 * f - 0) = 0
        rw [sub_zero]
        exact onSet_Y_eq_zero_of_KOn M (mul_mem_KOn M _ hf.2.2)
      · exact onSet_Y_eq_zero_of_KOn M hf.2.2
    have h3 : LinearMap.range ((onSet (Yset M)).comp (brentU M)) ≤
        ((DS M).map (LinearMap.fst F V V)).map (onSet (Yset M)) := by
      rintro _ ⟨j, rfl⟩
      exact ⟨brentU M j, ⟨(brentU M j, brentQ M j),
        (mem_DS M).2 ⟨brent_pair_mem M hs j, moving_brent_range hm ⟨j, rfl⟩⟩, rfl⟩, rfl⟩
    have hinr : finrank F ((Usp M).map (LinearMap.inr F V V)) = uU M :=
      (Submodule.equivMapOfInjective _ LinearMap.inr_injective _).finrank_eq.symm
    have k1 := Submodule.finrank_mono h1
    have k2 := Submodule.finrank_mono h2
    have k3 := Submodule.finrank_mono h3
    have hd := dS_le M hs
    have hq := qOm_le (M := M) hs
    unfold dS at hd
    unfold uS qY
    omega

/-- Count a new image modulo the space already present. -/
theorem image_growth {K X Y : Type*} [Field K] [AddCommGroup X] [Module K X]
    [AddCommGroup Y] [Module K Y] [FiniteDimensional K X] [FiniteDimensional K Y]
    (A : Submodule K Y) (B : Submodule K X) (f : X →ₗ[K] Y) :
    finrank K ↥(A ⊔ B.map f) + finrank K ↥(B ⊓ LinearMap.ker (A.mkQ.comp f)) =
      finrank K A + finrank K B := by
  have hr := YangN3Teil3.finrank_map_add_finrank_inf_ker A.mkQ (A ⊔ B.map f)
  rw [Submodule.ker_mkQ, inf_eq_right.mpr le_sup_left, Submodule.map_sup,
    Submodule.mkQ_map_self, bot_sup_eq, ← Submodule.map_comp] at hr
  have := YangN3Teil3.finrank_map_add_finrank_inf_ker (A.mkQ.comp f) B
  omega

/-- The discrepancy modulo USp factors through the full first error. -/
theorem discrepancy_kernel (hm : Moves alg M) (hs : Scaled M) :
    LinearMap.ker (brentU M) ≤ LinearMap.ker ((USp M).mkQ.comp (discrepancy M)) := by
  intro j hj
  change (USp M).mkQ (bVec M 0 * brentU M j - brentQ M j) = 0
  rw [Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero, LinearMap.mem_ker.mp hj,
    mul_zero, zero_sub]
  exact (USp M).neg_mem (moving_second_brent_range' hm hs ⟨j, hj, rfl⟩)

theorem discrepancy_zero (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F)
    (h : H M) (hu : uOnH M l h = 0) : cLam M l * psi M h ∈ USp M := by
  obtain ⟨j, hj, he⟩ := direction_errors hs l h
  rw [← he, ← Submodule.Quotient.mk_eq_zero]
  exact discrepancy_kernel hm hs (show j ∈ LinearMap.ker (brentU M) from hj.trans hu)

/-- Row (6), upper bound. Count the kernel of gamma upstairs on J30.
It contains ker brentU and its first errors cover both component images on E. -/
theorem actual_budget (hm : Moves alg M) (hs : Scaled M) :
    finrank F (actualSpace M) + finrank F (EE M) ≤ uS M + firstRank M := by
  let L := LinearMap.ker ((USp M).mkQ.comp (discrepancy M))
  have hi (l : Fin 2 → F) : LinearMap.range (uOnHE M l) ≤ L.map (brentU M) := by
    rintro _ ⟨h, rfl⟩
    obtain ⟨j, hj, he⟩ := direction_errors hs l h
    refine ⟨j, ?_, hj⟩
    change (USp M).mkQ (discrepancy M j) = 0
    rw [he, show psi M h = 0 from h.2, mul_zero, map_zero]
  have hT : EE M ≤ L.map (brentU M) := sup_le (hi _) (hi _)
  have ht := Submodule.finrank_mono hT
  have hr := YangN3Teil3.finrank_map_add_finrank_inf_ker (brentU M) L
  rw [inf_eq_right.mpr (discrepancy_kernel hm hs)] at hr
  have hg := image_growth (USp M) ⊤ (discrepancy M)
  rw [Submodule.map_top, top_inf_eq, finrank_top] at hg
  have := LinearMap.finrank_range_add_finrank_ker (brentU M)
  unfold L at hr ht
  unfold actualSpace uS firstRank
  omega

theorem actual_mem (hs : Scaled M) (l : Fin 2 → F) (h : H M) :
    cLam M l * psi M h ∈ actualSpace M := by
  obtain ⟨j, -, he⟩ := direction_errors hs l h
  exact Submodule.mem_sup_right ⟨j, he⟩

theorem cancel_psi (l : Fin 2 → F) (hgood : GoodDirection M l) (h : H M)
    (hz : cLam M l * psi M h = 0) : psi M h = 0 := by
  funext t
  by_cases ht : t ∈ Om M
  · exact (mul_eq_zero.mp (congrFun hz t)).resolve_left (hgood.1 t ht)
  · change onSet (Om M) _ t = 0
    simp [onSet_apply, ht]

/-- Row (7), in every characteristic. -/
theorem brent_row_seven (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F)
    (hgood : GoodDirection M l) :
    (bE M : ℤ) + finrank F (EE M) + qY M ≤ 2 * (g M + 2 * d M) := by
  let c := LinearMap.mulLeft F (cLam M l)
  have hr := YangN3Teil3.finrank_map_add_finrank_inf_ker c (LinearMap.range (psi M))
  have hbot : LinearMap.range (psi M) ⊓ LinearMap.ker c = ⊥ := by
    rw [eq_bot_iff]
    rintro _ ⟨⟨h, rfl⟩, hk⟩
    rw [Submodule.mem_bot]
    exact cancel_psi l hgood h hk
  rw [hbot, finrank_bot] at hr
  have hmap : (LinearMap.range (psi M)).map c ≤ actualSpace M := by
    rintro _ ⟨_, ⟨h, rfl⟩, rfl⟩
    exact actual_mem hs l h
  have hb := Submodule.finrank_mono hmap
  obtain ⟨hf, hy⟩ := first_budget hm hs
  have ha := actual_budget hm hs
  unfold bE
  omega

end YangBounds.Slope.Brent
