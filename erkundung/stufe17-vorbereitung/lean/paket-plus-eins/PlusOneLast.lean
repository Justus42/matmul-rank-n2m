module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.PlusOneExclusion
public import YangBounds.N4Relation

@[expose] public section

/-!
# Stapleton plus one: the last case `⟨4,3,m⟩` (`d = 3`, `a = 2`)

Package `paket-plus-eins` (`erkundung/stufe17-vorbereitung/lean/paket-plus-eins/`), outside the
project stages, not checked, no status.

Role in this package: the last case `⟨4,3,m⟩`, used by `PlusOneEnd.lean` and
`ThreeThreeBalance.lean`. Needed for the end theorems `stapleton_plus_one_all`, `plus_one_bundle`,
`three_three_plus_one_ge_five` (`PlusOneFamilySolution.lean`).

Origin: `erkundung/format-npm/lean/paket-stapleton/PlusOneLast.lean`. Declarations that no end
theorem needs were removed in the clean-up round; sources, plans, tasks and stage names below refer
to that origin.

Prose source: `erkundung/format-npm/chatgpt-stapleton-plus-eins.md` (S1), §7. Abstract lemmas:
`erkundung/n2n/lean/paket-n4/` (stages 2–4 there), unchanged by import.

## Route

S1 §7 works on `U' = U / D_R` with the three maps `f₁, f₂, f₃` of a basis in which `f₁` has
maximal rank: the reinforced star budget `h ≥ 2ρ + δ + t`, (14) (`ρ = 3`, `δ = 1`, `k = 5`,
`𝒜B(D_R) = B`), the pencil normal form (`D_f = 0`, `C_f B_f = 0`, `C_f A_f B_f = 0`), the
case split `q ∈ {2,3,4}` and the cases `q = 4`, `q = 3` through (11).

This file takes the abstract theorem `N4.delta_one_false` (paket-n4, `N4Relation.lean`,
Moonshot §4) unchanged. It is stated for three maps `f : Fin 3 → U → Q` and maps
`G : Fin 3 → D → U` with the coupling `f_i G_j = f_j G_i`, over an infinite field, and it
contains exactly the pieces of S1 §7.1–§7.4:
* the reinforced star budget (`N4.star_bound`, `h ≥ 2ρ + δ + t`) and `q ≤ 2t`
  (`N4.qRank_le_two_mul_tRank`), through `N4.coupling_bound_star`;
* the pencil normal form with all Schur coefficients (`N4.mp_Z`, `N4.mp_CB`, `N4.mp_CAB`,
  `N4.mp_mix`, from `N4.pencil_chain`);
* the line `T` (`N4.comap_le_mSpace_of_sCore_eq_one`, `M = f₁⁻¹(T)`), the combination of
  maximal rank modulo `I` (`N4.exists_smul_rank_ge`, the "Glied vom Rang 2") and
  `A_f(T) ⊆ T` (`N4.map_mSpace_le`);
* the conclusion `∑_j G_j(D) ⊆ M`, `dim M = 3`.

Its numerical hypotheses are `δ = 1`, `h ≤ l + 3` and `dim ∑_j G_j(D) ≥ 5`. Here:
* `h ≤ l + 3` is `seven_eight` (E4: (7w) + (8)) for `d = 3`, `a = 2`, `e ≤ 2`:
  `3 + h ≤ l + 3e`. The case split on `q` of S1 §7.2–§7.4 is therefore not needed.
* `δ = 1` and `k = 5` are (14): from (2) on `U'` (`N4.star_bound_doubled`,
  `3ρ + 2δ + l ≤ 2h`), (6) (`master_inequality`, `2h ≤ l + 12`), `ρ ≥ 3` (`lemma14`),
  S1 (1) on `U'` (`N4.finrank_ker_le`, `dim N_{U'} ≤ 2δ`) and (10) (`kernel_bound`, `k ≥ 5`).
* `dim ∑_j G_j(D) ≥ 5` is the equality case of (10) (`returns_span`, E4): the `G_j` span `U'`.

## Copied parts

From the `N4` files (`N4Quotient.lean`, `N4Coupling.lean`, `N4Defect.lean`; origin `paket-n4`),
with `BilinearAlgorithm K (d + 1) 2 m r` replaced by
`BilinearAlgorithm K (d + 1) (a + 1) m r` and `Y = K^m` by `U = Y^a` (no other change of the
proofs):
* `N4Quotient` (section `Objects`, `n4_quotient_ranks`): `fX`, `fX_mk`,
  `quotient_ranks` (for every `d`);
* `N4Coupling` (section `Return`): `psiLin`, `retMap`, `bmap_retMap`, `retMap_eq_iff`,
  `retMap_eq_of_isFamily`, `retMap_single_zero`, `retMap_add`, `retMap_smul`, `Gmap`,
  `Gmap_single_zero`, `Gmap_add`, `Gmap_smul`, `coupling`;
* `N4Defect` (sections `Star`, `Exists`): `starMap_sum`, `fX_sum`, `range_fX`,
  `rkComb_fXFamily_le`, `exists_maxRank_completion`.

## Results

* `fourteen` (S1 (14)): for `⟨4,3,m⟩`, `m ≥ 4`, `e ≤ 2`, with (SN1), (SN2), `QuadPolar` and a
  completion with maximal first star rank: `e = 2`, `ρ = 3`, `δ = 1`, `k = 5`, `𝒜B(D_R) = B`,
  `h ≤ l + 3`, and the `G_{w_j}` span `U'`.
* `last_exclusion` (S1 §7): over an infinite field there is no such algorithm.
* `gen_last_exclusion`: the same at the generic point of any decomposition of `⟨4,3,m⟩` with
  nonzero left forms, over every field: the length is not `7m + e` with `e ≤ 2`.
* `gen_exclusion`: together with `gen_general_exclusion` (E4), for all `d ≥ 3`, `a ≥ 2`,
  `m ≥ d + 1`: the length of a decomposition with nonzero left forms is not `(n+p)m + e` with
  `e ≤ d − 1`.

No `sorry`, no own axiom, no `native_decide`.
-/

namespace YangBounds
namespace PlusOne

open Module YangN4Haupt
open Lemma13Prime (sCore)

universe u

/-! ## The quotient `U' = U / D_R` (copy of `N4Quotient`, section `Objects`) -/

section Objects

variable {K : Type u} [Field K] {d a m r : ℕ} (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)

theorem commonKer_le_ker_starMap (x : Fin (d + 1) → K) :
    commonKer alg ≤ LinearMap.ker (starMap alg x) := by
  rw [commonKer_eq_iInf_starMap]
  exact iInf_le _ x

/-- **`f_x : U' = U/D_R → Q`**, induced by `F_x`, for every `x ∈ X`. -/
noncomputable def fX (x : Fin (d + 1) → K) :
    (Fin a → Fin m → K) ⧸ commonKer alg →ₗ[K] (Fin r → K) ⧸ J alg :=
  (commonKer alg).liftQ (starMap alg x) (commonKer_le_ker_starMap alg x)

@[simp] theorem fX_mk (x : Fin (d + 1) → K) (y : Fin a → Fin m → K) :
    fX alg x (Submodule.Quotient.mk y) = starMap alg x y := rfl

theorem commonKer_le_kerD_starFamily (w : Fin d → Fin (d + 1) → K) :
    commonKer alg ≤ N4.kerD (fun j => starMap alg (w j)) := fun _ hy =>
  N4.mem_kerD.mpr fun j => commonKer_le_ker_starMap alg (w j) hy

end Objects

section Ranks

variable {K : Type u} [Field K] {e a m r : ℕ} (alg : BilinearAlgorithm K (e + 3) (a + 1) m r)

/-- **Invariance on passing to `U'`** (copy of `N4.n4_quotient_ranks`, for every `d`): for a
completion `(x₀, w_1, …, w_d)`, with `f_j = f_{w_j}`: `im L` and `rk H` on `U'` are those of
`Lq`, `Hq`; `im f_1 = im F_{w_1}`; `δ` is kept; the `f_j` have common kernel `0`;
`dim U' + s = a·m`. -/
theorem quotient_ranks {w : Fin (e + 2) → Fin (e + 3) → K}
    (hw : LinearIndependent K (Fin.cons (Pi.single 0 1) w : Fin (e + 3) → Fin (e + 3) → K)) :
    let F := fun j => starMap alg (w j)
    let f := fun j => fX alg (w j)
    LinearMap.range (sumMap f) = LinearMap.range (Lq alg) ∧
      finrank K (LinearMap.range (skewExt (sumMap f))) =
        finrank K (LinearMap.range (Hq alg)) ∧
      LinearMap.range (f 0) = LinearMap.range (F 0) ∧
      sCore f = sCore F ∧
      N4.kerD f = ⊥ ∧
      finrank K ((Fin a → Fin m → K) ⧸ commonKer alg) + finrank K (commonKer alg) = a * m := by
  intro F f
  have hD := commonKer_le_kerD_starFamily alg w
  have hf : f = N4.qF F (commonKer alg) hD := rfl
  have hD' : N4.kerD F ≤ commonKer alg := by
    have h := iInf_ker_starFamily alg hw
    exact h.le
  rw [hf]
  refine ⟨?_, ?_, N4.range_qF hD 0, N4.sCore_qF hD, N4.kerD_qF hD hD', ?_⟩
  · rw [N4.range_sumMap_qF]
    exact range_sumMap_starFamily alg hw
  · rw [N4.range_skewExt_qF]
    exact finrank_skewExt_starFamily alg hw
  · have h := N4.finrank_quot_add (commonKer alg)
    rw [finrank_U] at h
    exact h

end Ranks

/-! ## Star maps along combinations (copy of `N4Defect`, section `Star`) -/

section Star

variable {K : Type u} [Field K] {d a m r : ℕ} (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)

/-- `F_{∑ γ_j w_j} = ∑ γ_j F_{w_j}`. -/
theorem starMap_sum {ι : Type*} [Fintype ι] (γ : ι → K) (w : ι → Fin (d + 1) → K) :
    starMap alg (∑ j, γ j • w j) = ∑ j, γ j • starMap alg (w j) := by
  simp only [starMap_eq_sum, Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Finset.smul_sum,
    smul_smul, Finset.sum_smul]
  exact Finset.sum_comm

/-- `f_x` is linear in `x`: `f_{∑ γ_j w_j} = ∑ γ_j f_{w_j}`. -/
theorem fX_sum {ι : Type*} [Fintype ι] (γ : ι → K) (w : ι → Fin (d + 1) → K) :
    fX alg (∑ j, γ j • w j) = ∑ j, γ j • fX alg (w j) := by
  refine Submodule.linearMap_qext _ (LinearMap.ext fun y => ?_)
  simp only [LinearMap.comp_apply, Submodule.mkQ_apply, fX_mk, starMap_sum, LinearMap.sum_apply,
    LinearMap.smul_apply]

/-- `im f_x = im F_x`. -/
theorem range_fX (x : Fin (d + 1) → K) :
    LinearMap.range (fX alg x) = LinearMap.range (starMap alg x) :=
  Submodule.range_liftQ _ _ _

variable {alg}

/-- If `w_1` has maximal star rank, no combination of the `f_{w_j}` on `U'` has larger rank. -/
theorem rkComb_fXFamily_le {w : Fin d → Fin (d + 1) → K} {j₀ : Fin d}
    (hmax : ∀ x, finrank K (LinearMap.range (starMap alg x)) ≤
      finrank K (LinearMap.range (starMap alg (w j₀)))) (γ : Fin d → K) :
    rkComb (fun j => fX alg (w j)) γ ≤ finrank K (LinearMap.range (fX alg (w j₀))) := by
  unfold rkComb
  rw [← fX_sum, range_fX, range_fX]
  exact hmax _

end Star

/-! ## A completion with maximal first star rank (copy of `N4.exists_maxRank_completion`) -/

section Exists

variable {K : Type u} [Field K] {e a m r : ℕ} (alg : BilinearAlgorithm K (e + 2) (a + 1) m r)

/-- **A completion `(x₀, w_1, …)` with `rk F_{w_1} = max_x rk F_x` exists** (S1 §3: "Wähle
`x₁` maximalrangig und ergänze `x₀, x₁` zu einer Basis"). -/
theorem exists_maxRank_completion :
    ∃ w : Fin (e + 1) → Fin (e + 2) → K,
      LinearIndependent K (Fin.cons (Pi.single 0 1) w : Fin (e + 2) → Fin (e + 2) → K) ∧
        ∀ x, finrank K (LinearMap.range (starMap alg x)) ≤
          finrank K (LinearMap.range (starMap alg (w 0))) := by
  classical
  set s : Set ℕ := Set.range fun x => finrank K (LinearMap.range (starMap alg x)) with hs
  have hne : s.Nonempty := ⟨_, 0, rfl⟩
  have hbdd : BddAbove s := ⟨a * m, by
    rintro _ ⟨x, rfl⟩
    have := LinearMap.finrank_range_le (starMap alg x)
    rwa [finrank_U] at this⟩
  obtain ⟨x₁, hx₁⟩ := Nat.sSup_mem hne hbdd
  have hle : ∀ x, finrank K (LinearMap.range (starMap alg x)) ≤
      finrank K (LinearMap.range (starMap alg x₁)) := fun x => by
    have h := le_csSup hbdd ⟨x, rfl⟩
    rw [← hx₁] at h
    exact h
  by_cases ht : Fin.tail x₁ = 0
  · -- every `F_x` has rank `0`; take any direction outside `K x₀`
    have h0 : starMap alg x₁ = 0 := by
      rw [starMap_eq_sum]
      refine Finset.sum_eq_zero fun i _ => ?_
      have : x₁ i.succ = 0 := congrFun ht i
      rw [this, zero_smul]
    set x : Fin (e + 2) → K := Pi.single 1 1
    have hx : Fin.tail x ≠ 0 := by
      intro h
      have := congrFun h 0
      simp [x, Fin.tail] at this
    obtain ⟨w, hw0, hw⟩ := N4.exists_completion x hx
    refine ⟨w, hw, fun x' => ?_⟩
    have := hle x'
    rw [h0, LinearMap.range_zero, finrank_bot] at this
    omega
  · obtain ⟨w, hw0, hw⟩ := N4.exists_completion x₁ ht
    exact ⟨w, hw, fun x => hw0 ▸ hle x⟩

end Exists

/-! ## The return maps as linear maps and the coupling (copy of `N4Coupling`, `Return`) -/

section Return

variable {K : Type u} [Field K] {d a m r : ℕ} (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)

/-- `y ↦ a(x) ⊘ u ⊙ b(y)` as a linear map. -/
def psiLin (x : Fin (d + 1) → K) : (Fin a → Fin m → K) →ₗ[K] (Fin r → K) where
  toFun y := psiU alg x y
  map_add' y y' := by
    funext t
    simp only [psiU, map_add, Pi.add_apply]
    ring
  map_smul' c y := by
    funext t
    simp only [psiU, map_smul, Pi.smul_apply, smul_eq_mul, RingHom.id_apply]
    ring

theorem psiU_add_left (x x' : Fin (d + 1) → K) (y : Fin a → Fin m → K) :
    psiU alg (x + x') y = psiU alg x y + psiU alg x' y := by
  funext t
  simp only [psiU, map_add, Pi.add_apply]
  ring

theorem psiU_smul_left (c : K) (x : Fin (d + 1) → K) (y : Fin a → Fin m → K) :
    psiU alg (c • x) y = c • psiU alg x y := by
  funext t
  simp only [psiU, map_smul, Pi.smul_apply, smul_eq_mul]
  ring

/-- `a(x₀) ⊘ u = 1`: `a(x₀) ⊘ u ⊙ b(y) = b(y)`. -/
theorem psiU_single_zero (h1 : SN1 alg) (y : Fin a → Fin m → K) :
    psiU alg (Pi.single 0 1) y = bmap alg y := by
  funext t
  have ha : avecs alg t 0 ≠ 0 := h1 t
  rw [psiU, aform_single, bmap_apply]
  field_simp

theorem psiU_mem_range_bmap (h1 : SN1 alg) (x : Fin (d + 1) → K) {y : Fin a → Fin m → K}
    (hy : y ∈ commonKer alg) : psiU alg x y ∈ LinearMap.range (bmap alg) :=
  prodSpan_le_range_bmap alg h1 le_rfl (psiU_mem_prodSpan alg x hy)

/-- **The return maps** `η ↦ E_η x` on `D_R`, as a linear map, defined through
`b(E_η x) = a(x) ⊘ u ⊙ b(η)` and the injectivity of `b`. -/
noncomputable def retMap (h1 : SN1 alg) (x : Fin (d + 1) → K) :
    commonKer alg →ₗ[K] (Fin a → Fin m → K) :=
  (LinearEquiv.ofInjective (bmap alg) (bmap_injective alg)).symm.toLinearMap ∘ₗ
    ((psiLin alg x) ∘ₗ (commonKer alg).subtype).codRestrict (LinearMap.range (bmap alg))
      (fun y => psiU_mem_range_bmap alg h1 x y.2)

variable (h1 : SN1 alg)

theorem bmap_retMap (x : Fin (d + 1) → K) (y : commonKer alg) :
    bmap alg (retMap alg h1 x y) = psiU alg x y := by
  rw [retMap, LinearMap.comp_apply, LinearEquiv.coe_toLinearMap,
    ← LinearEquiv.ofInjective_apply (h := bmap_injective alg), LinearEquiv.apply_symm_apply]
  rfl

theorem retMap_eq_iff (x : Fin (d + 1) → K) (y : commonKer alg) (z : Fin a → Fin m → K) :
    retMap alg h1 x y = z ↔ bmap alg z = psiU alg x y := by
  constructor
  · rintro rfl
    exact bmap_retMap alg h1 x y
  · intro h
    exact bmap_injective alg ((bmap_retMap alg h1 x y).trans h.symm)

/-- `retMap` is the return map `E_η` of E3 (`IsFamily`). -/
theorem retMap_eq_of_isFamily {y : commonKer alg}
    {E : (Fin (d + 1) → K) →ₗ[K] (Fin a → Fin m → K)}
    (hE : IsFamily alg y E) (x : Fin (d + 1) → K) : retMap alg h1 x y = E x :=
  (retMap_eq_iff alg h1 x y (E x)).mpr (bmap_family alg h1 hE x)

/-- `E_η x₀ = η`. -/
theorem retMap_single_zero (y : commonKer alg) : retMap alg h1 (Pi.single 0 1) y = y :=
  (retMap_eq_iff alg h1 _ y y).mpr (psiU_single_zero alg h1 y).symm

theorem retMap_add (x x' : Fin (d + 1) → K) :
    retMap alg h1 (x + x') = retMap alg h1 x + retMap alg h1 x' := by
  refine LinearMap.ext fun y => (retMap_eq_iff alg h1 _ y _).mpr ?_
  rw [LinearMap.add_apply, map_add, bmap_retMap, bmap_retMap, psiU_add_left]

theorem retMap_smul (c : K) (x : Fin (d + 1) → K) :
    retMap alg h1 (c • x) = c • retMap alg h1 x := by
  refine LinearMap.ext fun y => (retMap_eq_iff alg h1 _ y _).mpr ?_
  rw [LinearMap.smul_apply, map_smul, bmap_retMap, psiU_smul_left]

/-- **`G_x : D_R → U'`**, `G_x(η) = E_η x mod D_R` (S1 §5.2). -/
noncomputable def Gmap (x : Fin (d + 1) → K) :
    commonKer alg →ₗ[K] (Fin a → Fin m → K) ⧸ commonKer alg :=
  (commonKer alg).mkQ ∘ₗ retMap alg h1 x

theorem Gmap_apply (x : Fin (d + 1) → K) (y : commonKer alg) :
    Gmap alg h1 x y = Submodule.Quotient.mk (retMap alg h1 x y) := rfl

/-- `G_{x₀} = 0`. -/
theorem Gmap_single_zero : Gmap alg h1 (Pi.single 0 1) = 0 := by
  refine LinearMap.ext fun y => ?_
  rw [Gmap_apply, retMap_single_zero, LinearMap.zero_apply, Submodule.Quotient.mk_eq_zero]
  exact y.2

theorem Gmap_add (x x' : Fin (d + 1) → K) :
    Gmap alg h1 (x + x') = Gmap alg h1 x + Gmap alg h1 x' := by
  rw [Gmap, retMap_add, LinearMap.comp_add]
  rfl

theorem Gmap_smul (c : K) (x : Fin (d + 1) → K) :
    Gmap alg h1 (c • x) = c • Gmap alg h1 x := by
  rw [Gmap, retMap_smul, LinearMap.comp_smul]
  rfl

/-- **(11) on `U'`** (S1 (11)): `f_x G_{x'} = f_{x'} G_x` for all `x, x' ∈ X`. -/
theorem coupling (x x' : Fin (d + 1) → K) (y : commonKer alg) :
    fX alg x (Gmap alg h1 x' y) = fX alg x' (Gmap alg h1 x y) := by
  obtain ⟨E, hE⟩ := exists_isFamily alg y.2
  rw [Gmap_apply, Gmap_apply, retMap_eq_of_isFamily alg h1 hE, retMap_eq_of_isFamily alg h1 hE,
    fX_mk, fX_mk]
  exact family_comm_star alg h1 hE x x'

/-- **The `G_{w_j}` of a completion span `U'`** in the equality case of (10)
(`returns_span`, E4): `∑_j G_{w_j}(D_R) = U'`. -/
theorem iSup_range_Gmap_eq_top (h2 : SN2 alg) (hQ : QuadPolar alg)
    (hs : 2 ≤ finrank K (commonKer alg)) (hk : finrank K (commonKer alg) + 2 * d = a * m + 1)
    {w : Fin d → Fin (d + 1) → K}
    (hw : LinearIndependent K (Fin.cons (Pi.single 0 1) w : Fin (d + 1) → Fin (d + 1) → K)) :
    (⨆ j, LinearMap.range (Gmap alg h1 (w j))) = ⊤ := by
  set S : Submodule K ((Fin a → Fin m → K) ⧸ commonKer alg) :=
    ⨆ j, LinearMap.range (Gmap alg h1 (w j)) with hSdef
  -- every `G_x` lands in `S` (copy of `N4.iSup_range_Gmap_completion`)
  have hspan := hw.span_eq_top_of_card_eq_finrank (by simp)
  have hall : ∀ x : Fin (d + 1) → K, ∀ y, Gmap alg h1 x y ∈ S := by
    intro x
    have hx : x ∈ Submodule.span K (Set.range
        (Fin.cons (Pi.single 0 1) w : Fin (d + 1) → Fin (d + 1) → K)) := by
      rw [hspan]
      exact Submodule.mem_top
    refine Submodule.span_induction (p := fun x _ => ∀ y, Gmap alg h1 x y ∈ S) ?_ ?_ ?_ ?_ hx
    · rintro _ ⟨k, rfl⟩ y
      refine Fin.cases ?_ (fun j => ?_) k
      · simp [Gmap_single_zero]
      · simp only [Fin.cons_succ]
        exact (le_iSup (fun j => LinearMap.range (Gmap alg h1 (w j))) j) ⟨y, rfl⟩
    · intro y
      have h0 : Gmap alg h1 0 = 0 := by
        have := Gmap_smul alg h1 0 0
        simpa using this
      simp [h0]
    · intro x x' _ _ hx hx' y
      rw [Gmap_add, LinearMap.add_apply]
      exact S.add_mem (hx y) (hx' y)
    · intro c x _ hx y
      rw [Gmap_smul, LinearMap.smul_apply]
      exact S.smul_mem c (hx y)
  -- `returns_span`
  have hR := returns_span alg h1 h2 hQ hs hk
  have hle : Submodule.span K (returnSet alg) ⊔ commonKer alg ≤ S.comap (commonKer alg).mkQ := by
    refine sup_le ?_ ?_
    · rw [Submodule.span_le]
      rintro _ ⟨y, hy, E, hE, i, rfl⟩
      show Submodule.Quotient.mk (E (Pi.single i.succ 1)) ∈ S
      have := hall (Pi.single i.succ 1) ⟨y, hy⟩
      rwa [Gmap_apply, retMap_eq_of_isFamily alg h1 (y := ⟨y, hy⟩) hE] at this
    · intro y hy
      have h0 : (Submodule.Quotient.mk y : (Fin a → Fin m → K) ⧸ commonKer alg) = 0 :=
        (Submodule.Quotient.mk_eq_zero (commonKer alg)).mpr hy
      show Submodule.Quotient.mk y ∈ S
      rw [h0]
      exact S.zero_mem
  rw [hR] at hle
  rw [eq_top_iff]
  intro z _
  obtain ⟨y, rfl⟩ := Submodule.mkQ_surjective _ z
  exact hle Submodule.mem_top

end Return

/-! ## The case `⟨4,3,m⟩` -/

section Last

variable {K : Type u} [Field K] {m r : ℕ} (alg : BilinearAlgorithm K 4 3 m r)

/-- **(14)** (S1 §7) for `⟨4,3,m⟩`, `m ≥ 4`, `r = 7m + e` with `e ≤ 2`, (SN1), (SN2),
`QuadPolar` and a completion `(x₀, w_1, w_2, w_3)` with maximal `rk F_{w_1}`, with
`f_j = f_{w_j}` on `U' = U/D_R`: `e = 2`, `ρ = 3`, `δ = 1`, `k = dim U' = 5`, `s ≥ 2`,
`s + 6 = 2m + 1` (so `𝒜B(D_R) = B`, `kernel_equality`), the common kernel of the `f_j` is `0`,
`h ≤ l + 3` on `U'`, and the `G_{w_j}` span `U'`. -/
theorem fourteen (h1 : SN1 alg) (h2 : SN2 alg) (hQ : QuadPolar alg) (hm : 4 ≤ m) (e : ℕ)
    (hr : r = (3 + 1 + (2 + 1)) * m + e) (he : e + 1 ≤ 3) {w : Fin 3 → Fin 4 → K}
    (hw : LinearIndependent K (Fin.cons (Pi.single 0 1) w : Fin 4 → Fin 4 → K))
    (hmax : ∀ x, finrank K (LinearMap.range (starMap alg x)) ≤
      finrank K (LinearMap.range (starMap alg (w 0)))) :
    e = 2 ∧ finrank K (LinearMap.range (fX alg (w 0))) = 3 ∧
      sCore (fun j => fX alg (w j)) = 1 ∧
      finrank K ((Fin 2 → Fin m → K) ⧸ commonKer alg) = 5 ∧
      2 ≤ finrank K (commonKer alg) ∧ finrank K (commonKer alg) + 2 * 3 = 2 * m + 1 ∧
      N4.kerD (fun j => fX alg (w j)) = ⊥ ∧
      finrank K (LinearMap.range (skewExt (sumMap fun j => fX alg (w j)))) ≤
        finrank K (LinearMap.range (sumMap fun j => fX alg (w j))) + 3 ∧
      (⨆ j, LinearMap.range (Gmap alg h1 (w j))) = ⊤ := by
  obtain ⟨hL, hH, -, -, hker, hdimU⟩ := quotient_ranks alg hw
  set f : Fin 3 → (Fin 2 → Fin m → K) ⧸ commonKer alg →ₗ[K] (Fin r → K) ⧸ J alg :=
    fun j => fX alg (w j) with hf
  -- the numbers, all for `d = 3`, `a = 2`
  set ρ := finrank K (LinearMap.range (starMap alg (w 0))) with hρdef
  set H := finrank K (LinearMap.range (Hq (d := 3) (a := 2) alg)) with hHdef
  set L := finrank K (LinearMap.range (Lq (d := 3) (a := 2) alg)) with hLdef
  set s := finrank K (commonKer (d := 3) (a := 2) alg) with hsdef
  set k := finrank K ((Fin 2 → Fin m → K) ⧸ commonKer (d := 3) (a := 2) alg) with hkdef
  set δ := sCore f with hδdef
  set Nf := finrank K (LinearMap.ker (f 0)) with hNfdef
  have eH : finrank K (LinearMap.range (skewExt (sumMap f))) = H := hH
  have eL : finrank K (LinearMap.range (sumMap f)) = L := by
    rw [hLdef]
    exact congrArg (fun S : Submodule K _ => finrank K S) hL
  have eρ : finrank K (LinearMap.range (f 0)) = ρ := by
    rw [hf, range_fX]
  have eU : k + s = 2 * m := hdimU
  -- `ρ = rk f_1` is the maximum of all combinations; `ρ ≥ 3` (Lemma 14)
  have hρ : IsGreatest (Set.range (rkComb (Fq (d := 3) (a := 2) alg))) ρ := by
    rw [← isGreatest_starRank_iff]
    exact ⟨⟨w 0, rfl⟩, by rintro _ ⟨x, rfl⟩; exact hmax x⟩
  have h14 : 3 ≤ ρ := lemma14 (d := 3) (a := 2) alg h1 h2 (by omega) hρ
  -- (7w) + (8): `3 + h ≤ l + 3e`
  have h78 : 3 + (2 - 1) * H ≤ L + (2 - 1) * (3 * e) :=
    seven_eight (d := 3) (a := 2) alg h1 h2 (by norm_num) (by omega) e hr
  -- (6): `2h + 2m ≤ dim P + 6e`, `dim P = 2m + l`
  have h6 : 2 * H + 2 * m ≤ finrank K (Asp (d := 3) (a := 2) alg * J alg) + 2 * (3 * e) :=
    master_inequality (d := 3) (a := 2) alg h1 e hr
  have hP : finrank K (Asp (d := 3) (a := 2) alg * J alg) = 2 * m + L :=
    finrank_P (d := 3) (a := 2) alg h1
  -- (2) on `U'`: `3ρ + 2δ + l ≤ 2h`
  have hS : 3 * finrank K (LinearMap.range (f 0)) + 2 * δ +
      finrank K (LinearMap.range (sumMap f)) ≤
      2 * finrank K (LinearMap.range (skewExt (sumMap f))) := N4.star_bound_doubled f
  rw [eρ, eL, eH] at hS
  -- S1 (1) on `U'`: `dim N_{U'} ≤ 2δ`
  have hN : Nf ≤ finrank K (N4.kerD f) + (1 + 1) * δ := N4.finrank_ker_le (e := 1) f
  rw [hker, finrank_bot] at hN
  have hrn : finrank K (LinearMap.range (f 0)) + Nf = k := LinearMap.finrank_range_add_finrank_ker (f 0)
  rw [eρ] at hrn
  -- `k ≤ 5`, so `s ≥ 2`
  have hk5 : k ≤ 5 := by omega
  have hs2 : 2 ≤ finrank K (commonKer (d := 3) (a := 2) alg) := by
    show 2 ≤ s
    omega
  -- (10): `k ≥ 5`
  have h10 : s + 2 * 3 ≤ 2 * m + 1 := kernel_bound (d := 3) (a := 2) alg h1 h2 hQ hs2
  have hk : k = 5 := by omega
  have hseq : finrank K (commonKer (d := 3) (a := 2) alg) + 2 * 3 = 2 * m + 1 := by
    show s + 2 * 3 = 2 * m + 1
    omega
  refine ⟨by omega, ?_, ?_, hk, hs2, hseq, hker, ?_,
    iSup_range_Gmap_eq_top (d := 3) (a := 2) alg h1 h2 hQ hs2 hseq hw⟩
  · show finrank K (LinearMap.range (f 0)) = 3
    omega
  · show δ = 1
    omega
  · show finrank K (LinearMap.range (skewExt (sumMap f))) ≤
      finrank K (LinearMap.range (sumMap f)) + 3
    omega

/-- **The last case** (S1 §7): over an infinite field, no algorithm for `⟨4,3,m⟩`, `m ≥ 4`,
with (SN1), (SN2) and `QuadPolar` has length `r = 7m + e` with `e ≤ 2`. The pencil argument of
S1 §7.1–§7.4 is `N4.delta_one_false`. -/
theorem last_exclusion [Infinite K] (h1 : SN1 alg) (h2 : SN2 alg) (hQ : QuadPolar alg)
    (hm : 4 ≤ m) (e : ℕ) (hr : r = (3 + 1 + (2 + 1)) * m + e) (he : e + 1 ≤ 3) : False := by
  obtain ⟨w, hw, hmax⟩ := exists_maxRank_completion alg
  obtain ⟨-, -, hδ, hk, -, -, hker, hh, hG⟩ := fourteen alg h1 h2 hQ hm e hr he hw hmax
  refine N4.delta_one_false (f := fun j => fX alg (w j)) (rkComb_fXFamily_le hmax)
    (fun j => Gmap alg h1 (w j)) (fun i j y => coupling alg h1 (w i) (w j) y) hker hδ hh ?_
  rw [hG, finrank_top, hk]

end Last

/-! ## At the generic point -/

section Generic

variable {K : Type u} [Field K]

instance infinite_GField (d a : ℕ) : Infinite (GField K d a) :=
  Infinite.of_injective (algebraMap (GPoly K d a) (GField K d a))
    (IsFractionRing.injective (GPoly K d a) (GField K d a))

/-- **The last case at the generic point** (S1 §7): for every decomposition of `⟨4,3,m⟩`,
`m ≥ 4`, with nonzero left forms, over every field `K`, the length is not `7m + e` with
`e ≤ 2`. -/
theorem gen_last_exclusion {m r : ℕ} (alg : BilinearAlgorithm K 4 3 m r)
    (hα : ∀ t, alg.alpha t ≠ 0) (hm : 4 ≤ m) (e : ℕ) (hr : r = (3 + 1 + (2 + 1)) * m + e)
    (he : e + 1 ≤ 3) : False :=
  last_exclusion (genAlg alg) (genSN1 alg hα) (genSN2 alg) (quadPolar_genAlg alg) hm e hr he

/-- **The exclusion for all formats** (S1 §§6–7), at the generic point: for `d ≥ 3`, `a ≥ 2`,
`m ≥ d + 1` (i.e. `4 ≤ n ≤ m`, `p ≥ 3`), every decomposition of `⟨n, p, m⟩` with nonzero left
forms, over every field `K`, has length different from `(n + p)·m + e` with `e ≤ n − 2`. -/
theorem gen_exclusion {d a m r : ℕ} (alg : BilinearAlgorithm K (d + 1) (a + 1) m r)
    (hα : ∀ t, alg.alpha t ≠ 0) (ha : 2 ≤ a) (hd : 3 ≤ d) (hm : d + 1 ≤ m) (e : ℕ)
    (hr : r = (d + 1 + (a + 1)) * m + e) (he : e + 1 ≤ d) : False := by
  by_cases hda : (d, a) = (3, 2)
  · obtain ⟨rfl, rfl⟩ := Prod.mk.inj hda
    exact gen_last_exclusion alg hα hm e hr he
  · exact gen_general_exclusion alg hα ha hd hda hm e hr he

end Generic

end PlusOne
end YangBounds

/-! ## Axiom check (output appears in the build log)

Expected for each: `[propext, Classical.choice, Quot.sound]`. -/

#print axioms YangBounds.PlusOne.quotient_ranks
#print axioms YangBounds.PlusOne.rkComb_fXFamily_le
#print axioms YangBounds.PlusOne.exists_maxRank_completion
#print axioms YangBounds.PlusOne.coupling
#print axioms YangBounds.PlusOne.iSup_range_Gmap_eq_top
#print axioms YangBounds.PlusOne.fourteen
#print axioms YangBounds.PlusOne.last_exclusion
#print axioms YangBounds.PlusOne.gen_last_exclusion
#print axioms YangBounds.PlusOne.gen_exclusion
