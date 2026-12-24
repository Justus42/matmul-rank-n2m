module

public import YangBounds.MovingSpaces
public import YangBounds.BinaryRestProfiles

@[expose] public section

/-! # SK (Frobenius–Koszul): `2g ≤ d + e` for binary moving frames, and the short rest lists

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source: `erkundung/char2-allgemein/chatgpt-m15-frobenius-koszul.md`, §1 (the two bounds
for `dim S·P₁`) and §2 (the profiles that fall). Plan: `erkundung/lean-machbarkeit/
opus-f2-lean-plan-zwei.md` §6, L-E, i.e. L3 of `opus-f2-lean-plan.md` §5.

Let `M` be a scaled algorithm, `a = aVec M` (so `a₀ = 1`), `J = Jspace M`, `S = J·P₁` and
`S·P₁ = J·P₂`.

* **Upper bound** (any field, `sk_upper`): `dim S·P₁ ≤ 3m + d + e − 2g`. This is
  `MovingFrame.koszul_bound` (`paket-e11`), `dim J·P₂ + 3 dim J ≤ 3 dim J·P₁ + dim H`, with
  `H = Hsp a J = f₀(N)` (`f0N_eq_Hsp`), `J·P₁ = subP1 M J` (`subP1_eq_mulP1`), and the
  definitions of `g`, `d`, `e` together with `dim J³₀ + dim S = 3m` (`syzygy_dimension`) and
  `dim K′ + 3m = r` (`decomp_finrank_Kprime`). No DIM identity and no `s = 0` is used.
* **Lower bound** (characteristic 2, binary frame, `sk_lower_of_witness` with
  `frobWitness_of_moves`): `3m ≤ dim S·P₁`. Lemma F
  (`diag_injective`, `paket-lemma-f`) makes `(j₀, j₁, j₂) ↦ j₀ + a₁²j₁ + a₂²j₂`
  injective on `J³`, and its image lies in `J·P₂ = S·P₁`.
* `sk_sandwich`, `sk_bound`: hence `3m ≤ dim S·P₁ ≤ 3m + d + e − 2g` and `2g ≤ d + e`.
* `restProfilesSK m`: the entries of `restProfiles m` with `2g ≤ d + e`;
  `binary_rest_profile_sk`: the profile of the moving frame lies in `restProfilesSK m`;
  `binary_rest_profile_sk_thirteen`, `_fourteen`, `_fifteen`: the lists written out
  (13.5, 13.7, 14.5, 14.9, 15.6, 15.12 and 15.17 removed);
  `restProfilesSK_ten`, `restProfilesSK_eleven`, `restProfilesSK_twelve`: at
  `m = 10, 11, 12` SK removes nothing;
  `sk_removed_thirteen`, `_fourteen`, `_fifteen`: the removed rows, each with `2g > d + e`. -/

noncomputable section

namespace YangBounds.Slope.Binary

open S4BedingterAusschluss K327 Fam Module
open Brent (scaled_of_moves')
open MovingFrame (mulP1 Hsp mem_Hsp mul_mem_mulP1 mulP1_le_iff)

universe u

section Bridge

variable {F : Type u} [Field F] {m r : ℕ} (M : BilinearAlgorithm F 3 2 m r)

/-- `X·P₁` of the main tree is `X·P₁` of `MovingSpaces` (with `a₀ = 1`). -/
theorem subP1_eq_mulP1 (hs : Scaled M) (X : Submodule F (Fin r → F)) :
    subP1 M X = mulP1 (aVec M) X := by
  have h0 := decomp_aVec_zero M hs
  apply le_antisymm
  · refine sup_le (sup_le ?_ ?_) ?_
    · intro x hx
      simpa [h0] using mul_mem_mulP1 (a := aVec M) hx 0
    · rintro _ ⟨x, hx, rfl⟩; exact mul_mem_mulP1 hx 1
    · rintro _ ⟨x, hx, rfl⟩; exact mul_mem_mulP1 hx 2
  · refine mulP1_le_iff.2 fun i x hx => ?_
    fin_cases i
    · have e0 : aVec M 0 * x = x := by rw [h0, one_mul]
      simp only [Fin.zero_eta, e0]
      exact Submodule.mem_sup_left (Submodule.mem_sup_left hx)
    · exact Submodule.mem_sup_left (Submodule.mem_sup_right ⟨x, hx, rfl⟩)
    · exact Submodule.mem_sup_right ⟨x, hx, rfl⟩

/-- `H = f₀(N) = Hsp a J` (with `a₀ = 1`). -/
theorem f0N_eq_Hsp (hs : Scaled M) : S8.f0N M = Hsp (aVec M) (S4BedingterAusschluss.Jspace M) := by
  have h0 := decomp_aVec_zero M hs
  ext x
  rw [mem_Hsp]
  simp only [S8.f0N, Submodule.mem_inf, Submodule.mem_comap, LinearMap.mulLeft_apply]
  constructor
  · rintro ⟨⟨hx, h1⟩, h2⟩
    refine ⟨hx, fun i => ?_⟩
    fin_cases i
    · simpa [h0] using hx
    · exact h1
    · exact h2
  · rintro ⟨hx, h⟩
    exact ⟨⟨hx, h 1⟩, h 2⟩

end Bridge

section Upper

variable {F : Type u} [Field F] {m r : ℕ} (M : BilinearAlgorithm F 3 2 m r)

/-- **Upper bound** (any field): `dim S·P₁ ≤ 3m + d + e − 2g` for a scaled algorithm, where
`S = J·P₁` and `S·P₁ = subP1 M (subP1 M J)`. -/
theorem sk_upper (hs : Scaled M) :
    (finrank F (subP1 M (subP1 M (S4BedingterAusschluss.Jspace M))) : ℤ) ≤
      3 * (m : ℤ) + d M + e M - 2 * g M := by
  have h0 := decomp_aVec_zero M hs
  have hK := MovingFrame.koszul_bound (J := S4BedingterAusschluss.Jspace M) h0
  have hS : subP1 M (S4BedingterAusschluss.Jspace M) =
      mulP1 (aVec M) (S4BedingterAusschluss.Jspace M) := subP1_eq_mulP1 M hs _
  have hC : subP1 M (subP1 M (S4BedingterAusschluss.Jspace M)) =
      mulP1 (aVec M) (mulP1 (aVec M) (S4BedingterAusschluss.Jspace M)) := by
    rw [subP1_eq_mulP1 M hs, hS]
  have hH := f0N_eq_Hsp M hs
  have hJ := S8.finrank_Jspace M
  have hsyz := (syzygy_dimension M hs).2
  have hKp := decomp_finrank_Kprime M
  rw [hS] at hsyz
  rw [← hH, hJ] at hK
  rw [hC]
  simp only [d, e, g, «k′», ℓ, n]
  rw [hS]
  omega

end Upper

section Lower

variable {F : Type u} [Field F] {m r : ℕ} (M : BilinearAlgorithm F 3 2 m r)

local notation "V" => (Fin r → F)

/-- The diagonal evaluation `(j₀, j₁, j₂) ↦ j₀ + a₁²j₁ + a₂²j₂` on `J³`. -/
def jDiag : (Fin 3 → S4BedingterAusschluss.Jspace M) →ₗ[F] V where
  toFun w := (w 0 : V) + aVec M 1 * aVec M 1 * (w 1 : V) + aVec M 2 * aVec M 2 * (w 2 : V)
  map_add' w w' := by
    funext t
    simp only [Pi.add_apply, Submodule.coe_add, Pi.mul_apply]
    ring
  map_smul' c w := by
    funext t
    simp only [Pi.smul_apply, Submodule.coe_smul, Pi.add_apply, Pi.mul_apply, smul_eq_mul,
      RingHom.id_apply]
    ring

theorem jDiag_apply (w : Fin 3 → S4BedingterAusschluss.Jspace M) :
    jDiag M w = (w 0 : V) + aVec M 1 * aVec M 1 * (w 1 : V) + aVec M 2 * aVec M 2 * (w 2 : V) :=
  rfl

/-- With a Frobenius witness (Lemma F), `jDiag` is injective. -/
theorem jDiag_injective (hs : Scaled M) (hw : FrobWitness M) : Function.Injective (jDiag M) := by
  refine (injective_iff_map_eq_zero (jDiag M)).2 fun w hw0 => ?_
  have hJ (i : Fin 3) : (w i : V) ∈ S4BedingterAusschluss.Jspace M := (w i).2
  choose y hy using fun i => exists_jv (hJ i)
  have hz := diag_injective hs hw y (by
    rw [hy 0, hy 1, hy 2]
    exact hw0)
  funext i
  apply Subtype.ext
  rw [← hy i, hz]
  exact jv_zero

/-- The image of `jDiag` lies in `J·P₂ = S·P₁`. -/
theorem range_jDiag_le (hs : Scaled M) :
    LinearMap.range (jDiag M) ≤ subP1 M (subP1 M (S4BedingterAusschluss.Jspace M)) := by
  have h0 := decomp_aVec_zero M hs
  rw [subP1_eq_mulP1 M hs, subP1_eq_mulP1 M hs]
  rintro _ ⟨w, rfl⟩
  rw [jDiag_apply]
  have hsq (i : Fin 3) (x : V) (hx : x ∈ S4BedingterAusschluss.Jspace M) :
      aVec M i * aVec M i * x ∈
        mulP1 (aVec M) (mulP1 (aVec M) (S4BedingterAusschluss.Jspace M)) := by
    rw [mul_assoc]
    exact mul_mem_mulP1 (mul_mem_mulP1 hx i) i
  have hw0 : (w 0 : V) = aVec M 0 * aVec M 0 * (w 0 : V) := by rw [h0, one_mul, one_mul]
  refine Submodule.add_mem _ (Submodule.add_mem _ ?_ (hsq 1 _ (w 1).2)) (hsq 2 _ (w 2).2)
  rw [hw0]
  exact hsq 0 _ (w 0).2

/-- **Lower bound** (Lemma F): with a Frobenius witness, `3m ≤ dim S·P₁`. -/
theorem sk_lower_of_witness (hs : Scaled M) (hw : FrobWitness M) :
    3 * m ≤ finrank F (subP1 M (subP1 M (S4BedingterAusschluss.Jspace M))) := by
  have hr := LinearMap.finrank_range_of_inj (jDiag_injective M hs hw)
  rw [Module.finrank_pi_fintype] at hr
  simp only [S8.finrank_Jspace, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
    smul_eq_mul] at hr
  have hle := Submodule.finrank_mono (range_jDiag_le M hs)
  omega

end Lower

section Binary

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k

/-- **SK, sandwich form** (Frobenius against Koszul). In characteristic 2, for a binary frame
`alg` and its moving frame `M`: `3m ≤ dim S·P₁ ≤ 3m + d + e − 2g`. -/
theorem sk_sandwich (hTwo : (2 : F) = 0) (hb : BinaryFrame alg) (hm : Moves alg M) :
    3 * (m : ℤ) ≤ (finrank F (subP1 M (subP1 M (S4BedingterAusschluss.Jspace M))) : ℤ) ∧
      (finrank F (subP1 M (subP1 M (S4BedingterAusschluss.Jspace M))) : ℤ) ≤
        3 * (m : ℤ) + d M + e M - 2 * g M := by
  have hs := scaled_of_moves' hm
  have hl := sk_lower_of_witness M hs (frobWitness_of_moves hTwo hb hm)
  exact ⟨by exact_mod_cast hl, sk_upper M hs⟩

/-- **SK** (`2g ≤ d + e`). In characteristic 2, for a binary frame `alg` and its moving frame
`M`, the Koszul defects satisfy `2g ≤ d + e`. -/
theorem sk_bound (hTwo : (2 : F) = 0) (hb : BinaryFrame alg) (hm : Moves alg M) :
    2 * g M ≤ d M + e M := by
  obtain ⟨h1, h2⟩ := sk_sandwich hTwo hb hm
  omega

end Binary

section RestLists

/-- The rest lists with SK: the entries `(v, g, d, e, h*, n, s)` of `restProfiles m` with
`2g ≤ d + e`. -/
def restProfilesSK (m : ℕ) : List (ℤ × ℤ × ℤ × ℤ × ℤ × ℤ × ℤ) :=
  (restProfiles m).filter fun p => decide (2 * p.2.1 ≤ p.2.2.1 + p.2.2.2.1)

theorem restProfilesSK_ten : restProfilesSK 10 = restProfiles 10 := rfl

theorem restProfilesSK_eleven : restProfilesSK 11 = restProfiles 11 := rfl

theorem restProfilesSK_twelve : restProfilesSK 12 = restProfiles 12 := rfl

theorem restProfilesSK_thirteen :
    restProfilesSK 13 = [(3, 0, 0, 0, 5, 3, 0), (4, 0, 0, 1, 2, 4, 0), (4, 0, 1, 0, 2, 4, 0)] :=
  rfl

theorem restProfilesSK_fourteen :
    restProfilesSK 14 = [(3, 0, 0, 0, 6, 3, 0), (4, 0, 0, 1, 3, 4, 0), (4, 0, 1, 0, 3, 4, 0),
      (5, 0, 1, 1, 0, 5, 0), (5, 0, 2, 0, 0, 5, 0)] :=
  rfl

theorem restProfilesSK_fifteen :
    restProfilesSK 15 = [(3, 0, 0, 0, 7, 3, 0), (4, 0, 0, 1, 4, 4, 0), (4, 0, 1, 0, 4, 4, 0),
      (5, 0, 1, 1, 1, 5, 0), (5, 0, 2, 0, 1, 5, 0)] :=
  rfl

/-- The rows that SK removes at `m = 13` (13.5, 13.7): both are in `restProfiles 13` and have
`2g > d + e`. -/
theorem sk_removed_thirteen :
    ∀ p ∈ [((4 : ℤ), (1 : ℤ), (0 : ℤ), (0 : ℤ), (3 : ℤ), (4 : ℤ), (0 : ℤ)),
        (5, 1, 1, 0, 0, 5, 0)],
      p ∈ restProfiles 13 ∧ p.2.2.1 + p.2.2.2.1 < 2 * p.2.1 := by
  decide

/-- The rows that SK removes at `m = 14` (14.5, 14.9). -/
theorem sk_removed_fourteen :
    ∀ p ∈ [((4 : ℤ), (1 : ℤ), (0 : ℤ), (0 : ℤ), (4 : ℤ), (4 : ℤ), (0 : ℤ)),
        (5, 1, 1, 0, 1, 5, 0)],
      p ∈ restProfiles 14 ∧ p.2.2.1 + p.2.2.2.1 < 2 * p.2.1 := by
  decide

/-- The rows that SK removes at `m = 15` (15.6, 15.12, 15.17). -/
theorem sk_removed_fifteen :
    ∀ p ∈ [((4 : ℤ), (1 : ℤ), (0 : ℤ), (0 : ℤ), (5 : ℤ), (4 : ℤ), (0 : ℤ)),
        (5, 1, 1, 0, 2, 5, 0), (6, 2, 1, 0, 0, 6, 0)],
      p ∈ restProfiles 15 ∧ p.2.2.1 + p.2.2.2.1 < 2 * p.2.1 := by
  decide

/-- **Rest profiles with SK.** Over a field with `2 = 0`, let `alg0` be an algorithm for
`⟨3,2,m⟩`, `10 ≤ m ≤ 15`, of length `r = 5m − 1` with binary coefficients. Then there are
a binary frame `alg` and its moving frame `M`, both of length `r`, and the profile of `M` lies in
`restProfilesSK m`. -/
theorem binary_rest_profile_sk {K : Type u} [Field K] (hTwo : (2 : K) = 0) {m r : ℕ}
    (hm10 : 10 ≤ m) (hm15 : m ≤ 15) (hr : r + 1 = 5 * m)
    (alg0 : BilinearAlgorithm K 3 2 m r) (hbin : BinaryCoeffs alg0) :
    ∃ (alg : BilinearAlgorithm (RatFunc K) 3 2 m r)
      (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 m r),
      BinaryFrame alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧
        (v M, g M, d M, e M, hStar M, n M, s M) ∈ restProfilesSK m := by
  obtain ⟨alg, M, hb, hm, hsM, hfM, hP⟩ := binary_rest_profile hTwo hm10 hm15 hr alg0 hbin
  have hTwo' : (2 : RatFunc (RatFunc K)) = 0 := two_eq_zero_ratFunc (two_eq_zero_ratFunc hTwo)
  have hsk := sk_bound hTwo' hb hm
  exact ⟨alg, M, hb, hm, hsM, hfM, List.mem_filter.2 ⟨hP, by simpa using hsk⟩⟩

/-- `m = 13`, length 64, with SK: Dot's rows 13.1, 13.2, 13.3 (13.5 and 13.7 removed). -/
theorem binary_rest_profile_sk_thirteen {K : Type u} [Field K] (hTwo : (2 : K) = 0)
    (alg0 : BilinearAlgorithm K 3 2 13 64) (hbin : BinaryCoeffs alg0) :
    ∃ (alg : BilinearAlgorithm (RatFunc K) 3 2 13 64)
      (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 13 64),
      BinaryFrame alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧
        (v M, g M, d M, e M, hStar M, n M, s M) ∈
          [(3, 0, 0, 0, 5, 3, 0), (4, 0, 0, 1, 2, 4, 0), (4, 0, 1, 0, 2, 4, 0)] := by
  rw [← restProfilesSK_thirteen]
  exact binary_rest_profile_sk hTwo (by norm_num) (by norm_num) (by norm_num) alg0 hbin

/-- `m = 14`, length 69, with SK: Dot's rows 14.1, 14.2, 14.3, 14.7, 14.8 (14.5 and 14.9
removed). -/
theorem binary_rest_profile_sk_fourteen {K : Type u} [Field K] (hTwo : (2 : K) = 0)
    (alg0 : BilinearAlgorithm K 3 2 14 69) (hbin : BinaryCoeffs alg0) :
    ∃ (alg : BilinearAlgorithm (RatFunc K) 3 2 14 69)
      (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 14 69),
      BinaryFrame alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧
        (v M, g M, d M, e M, hStar M, n M, s M) ∈
          [(3, 0, 0, 0, 6, 3, 0), (4, 0, 0, 1, 3, 4, 0), (4, 0, 1, 0, 3, 4, 0),
            (5, 0, 1, 1, 0, 5, 0), (5, 0, 2, 0, 0, 5, 0)] := by
  rw [← restProfilesSK_fourteen]
  exact binary_rest_profile_sk hTwo (by norm_num) (by norm_num) (by norm_num) alg0 hbin

/-- `m = 15`, length 74, with SK: Dot's rows 15.1, 15.2, 15.3, 15.9, 15.10 (15.6, 15.12 and
15.17 removed). -/
theorem binary_rest_profile_sk_fifteen {K : Type u} [Field K] (hTwo : (2 : K) = 0)
    (alg0 : BilinearAlgorithm K 3 2 15 74) (hbin : BinaryCoeffs alg0) :
    ∃ (alg : BilinearAlgorithm (RatFunc K) 3 2 15 74)
      (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 15 74),
      BinaryFrame alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧
        (v M, g M, d M, e M, hStar M, n M, s M) ∈
          [(3, 0, 0, 0, 7, 3, 0), (4, 0, 0, 1, 4, 4, 0), (4, 0, 1, 0, 4, 4, 0),
            (5, 0, 1, 1, 1, 5, 0), (5, 0, 2, 0, 1, 5, 0)] := by
  rw [← restProfilesSK_fifteen]
  exact binary_rest_profile_sk hTwo (by norm_num) (by norm_num) (by norm_num) alg0 hbin

end RestLists

end YangBounds.Slope.Binary

open YangBounds.Slope.Binary in
#print axioms sk_upper
open YangBounds.Slope.Binary in
#print axioms sk_bound
open YangBounds.Slope.Binary in
#print axioms sk_sandwich
open YangBounds.Slope.Binary in
#print axioms binary_rest_profile_sk
open YangBounds.Slope.Binary in
#print axioms binary_rest_profile_sk_thirteen
open YangBounds.Slope.Binary in
#print axioms binary_rest_profile_sk_fourteen
open YangBounds.Slope.Binary in
#print axioms binary_rest_profile_sk_fifteen
open YangBounds.Slope.Binary in
#print axioms sk_removed_thirteen
open YangBounds.Slope.Binary in
#print axioms sk_removed_fourteen
open YangBounds.Slope.Binary in
#print axioms sk_removed_fifteen
open YangBounds.Slope.Binary in
#print axioms restProfilesSK_twelve
