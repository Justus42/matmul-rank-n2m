module

public import YangBounds.KernsatzAlgebra
public import Mathlib.LinearAlgebra.CrossProduct
public import Mathlib.LinearAlgebra.Matrix.Rank
public import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FieldSimp

@[expose] public section

/-!
# The kernel theorem (Fable's Satz B)

This file formalises §3 of `erkundung/steigung-fuenf/pappus/claude/fable-kernsatz.md`.

A kernel (`Kern`) consists of terms `t ∈ T` with frames `g t, h t ∈ K³` (with nonzero normal
`η t = g t × h t`), weights `a t ∈ Kⁿ`, and for each colour `k` a star labelling
`star k : T → S` such that in each star the corners `p_{t,k}` (`g`, `h`, `g + h`) are pairwise
proportional. The relation map `relMap` is the relation matrix `R`, `psiMap` is the slack matrix
`Ψ`, `rkR`, `rkPsi` their ranks, `starRank` the local weight ranks `k_c`, `bigD = ∑ k_c` and
`weightRank = e`. The space of pairs `(x, y) ∈ Kᵀ × Kᵀ` stands for the columns `(t, ρ)` and
`(t, s)`.

* `satzB_i`: `rk R + e ≤ D`.
* `satzB_ii`: `rk Ψ + D ≤ 3 rk R`, i.e. `x ≥ 0`.
* `satzB_iii`: if `rk Ψ + D = 3 rk R` (`x = 0`), then with `m = 2ℓ - rk R`,
  `R(⟨3,2,m⟩) ≤ 6 m - ℓ`.
* `satzB_general`: for every `m ≤ 2ℓ - rk R`, `R(⟨3,2,m⟩) + 2 D + 2 rk Ψ ≤ 11 ℓ`.
* `satzB_injective`: if `rk Ψ = 2ℓ`, then `R(⟨3,2,m⟩) ≤ 7ℓ - 2D` for every
  `m ≤ 2ℓ + e - D`.
* `folgerungB'`: Fable's Folgerung B′.
-/

set_option linter.unusedSectionVars false

namespace MatMulRank.Kernsatz

open Matrix Module Submodule

variable {K : Type*} [Field K]

/-! ## Linear algebra helpers -/

theorem finrank_iSup_le_sum {V : Type*} [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    {ι : Type*} [Fintype ι] (p : ι → Submodule K V) :
    finrank K ↥(⨆ i, p i) ≤ ∑ i, finrank K ↥(p i) := by
  classical
  rw [← Finset.sup_univ_eq_iSup]
  suffices h : ∀ s : Finset ι, finrank K ↥(s.sup p) ≤ ∑ i ∈ s, finrank K ↥(p i) from h _
  intro s
  induction s using Finset.induction_on with
  | empty => simp
  | insert i s hi ih =>
    rw [Finset.sup_insert, Finset.sum_insert hi]
    exact (finrank_add_le_finrank_add_finrank _ _).trans (Nat.add_le_add_left ih _)

/-- Row rank equals column rank, for a family of vectors. -/
theorem finrank_span_transpose {ι : Type*} [Fintype ι] {n : ℕ} (a : ι → Fin n → K) :
    finrank K (span K (Set.range fun i : Fin n => fun t => a t i)) =
      finrank K (span K (Set.range a)) := by
  calc finrank K (span K (Set.range fun i : Fin n => fun t => a t i))
      = (Matrix.of a)ᵀ.rank := by rw [Matrix.rank_eq_finrank_span_row]; rfl
    _ = (Matrix.of a).rank := Matrix.rank_transpose _
    _ = finrank K (span K (Set.range a)) := by rw [Matrix.rank_eq_finrank_span_row]; rfl

/-- A vector orthogonal to `g` and `h` is a multiple of `g × h`. -/
theorem eq_smul_cross {g h ξ : Fin 3 → K} (hg : g ⬝ᵥ ξ = 0) (hh : h ⬝ᵥ ξ = 0) (i : Fin 3)
    (hi : crossProduct g h i ≠ 0) :
    ξ = (ξ i / crossProduct g h i) • crossProduct g h := by
  have hc : crossProduct (crossProduct g h) ξ = 0 := by
    rw [cross_cross_eq_smul_sub_smul, hg, hh, zero_smul, zero_smul, sub_zero]
  generalize crossProduct g h = η at hc hi ⊢
  have c0 : η 1 * ξ 2 - η 2 * ξ 1 = 0 := by simpa [cross_apply] using congrFun hc 0
  have c1 : η 2 * ξ 0 - η 0 * ξ 2 = 0 := by simpa [cross_apply] using congrFun hc 1
  have c2 : η 0 * ξ 1 - η 1 * ξ 0 = 0 := by simpa [cross_apply] using congrFun hc 2
  have key : ∀ j, ξ j * η i = ξ i * η j := by
    intro j
    fin_cases i <;> fin_cases j
    all_goals simp only [Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Fin.isValue]
    all_goals first
      | linear_combination c0
      | linear_combination -c0
      | linear_combination c1
      | linear_combination -c1
      | linear_combination c2
      | linear_combination -c2
  ext j
  rw [Pi.smul_apply, smul_eq_mul, div_mul_eq_mul_div, eq_div_iff hi]
  exact key j

theorem pair_comm {a b : ℕ} (X Y : Matrix (Fin a) (Fin b) K) : pair X Y = pair Y X := by
  simp [pair, mul_comm]

theorem pair_add_right {a b : ℕ} (X Y Y' : Matrix (Fin a) (Fin b) K) :
    pair X (Y + Y') = pair X Y + pair X Y' := by
  rw [pair_comm, pair_add_left, pair_comm, pair_comm Y']

theorem pair_smul_right {a b : ℕ} (c : K) (X Y : Matrix (Fin a) (Fin b) K) :
    pair X (c • Y) = c * pair X Y := by
  rw [pair_comm, pair_smul_left, pair_comm]

/-- The pairing as a bilinear map. -/
def pairBil {a b : ℕ} : Matrix (Fin a) (Fin b) K →ₗ[K] Matrix (Fin a) (Fin b) K →ₗ[K] K :=
  LinearMap.mk₂ K pair pair_add_left pair_smul_left pair_add_right pair_smul_right

/-- `dim U ≤ ℓ + dim P₀ + dim P₁ + dim P₂`. -/
theorem finrank_termSpace_le {n m : ℕ} {T : Type*} [Fintype T] (τ : T → KernTerm K n m) :
    finrank K (termSpace τ) ≤ Fintype.card T + ∑ k, finrank K (cornerSpace τ k) :=
  (finrank_add_le_finrank_add_finrank _ _).trans
    (add_le_add (finrank_range_le_card _) (finrank_iSup_le_sum _))

/-! ## Kernels -/

/-- The coefficients of `x` in `λₖ(x, y) = ![y, -x, x - y] k`. -/
def lamX : Fin 3 → K := ![0, -1, 1]
/-- The coefficients of `y` in `λₖ(x, y) = ![y, -x, x - y] k`. -/
def lamY : Fin 3 → K := ![1, 0, -1]

theorem lam_sum (x y : K) : ∑ k, (lamX k * x + lamY k * y) = 0 := by
  simp [Fin.sum_univ_three, lamX, lamY]

/-- A kernel over `K` with terms `T`, star labels `S` and `n` atoms (weight coordinates). -/
structure Kern (K : Type*) [Field K] (T S : Type*) (n : ℕ) where
  /-- first frame vector -/
  g : T → Fin 3 → K
  /-- second frame vector -/
  h : T → Fin 3 → K
  /-- weights -/
  a : T → Fin n → K
  /-- the star of a term in colour `k` -/
  star : Fin 3 → T → S
  /-- `g t` and `h t` are linearly independent -/
  normal_ne : ∀ t, crossProduct (g t) (h t) ≠ 0
  /-- in each star the corners of its colour are proportional -/
  prop : ∀ k t t', star k t = star k t' →
    ∃ c : K, ![g t', h t', g t' + h t'] k = c • ![g t, h t, g t + h t] k

namespace Kern

variable {T S : Type*} [Fintype T] [Fintype S] [DecidableEq S] {n : ℕ}

/-- The corners `g`, `h`, `g + h`. -/
def corner (κ : Kern K T S n) (k : Fin 3) (t : T) : Fin 3 → K :=
  ![κ.g t, κ.h t, κ.g t + κ.h t] k

/-- The normal `η t = g t × h t`. -/
def normal (κ : Kern K T S n) (t : T) : Fin 3 → K := crossProduct (κ.g t) (κ.h t)

/-- The terms of the star `c` of colour `k`. -/
def starSet (κ : Kern K T S n) (k : Fin 3) (c : S) : Finset T :=
  Finset.univ.filter fun t => κ.star k t = c

/-- The relation matrix `R`, as a linear map: the row block of the star `(k, c)` sends
`(x, y)` to `∑_{t ∈ c} λₖ(x t, y t) a t`. -/
def relMap (κ : Kern K T S n) : ((T → K) × (T → K)) →ₗ[K] (Fin 3 × S → Fin n → K) where
  toFun z kc := ∑ t ∈ κ.starSet kc.1 kc.2, (lamX kc.1 * z.1 t + lamY kc.1 * z.2 t) • κ.a t
  map_add' z w := by
    funext kc
    simp only [Prod.fst_add, Prod.snd_add, Pi.add_apply, ← Finset.sum_add_distrib, ← add_smul]
    exact Finset.sum_congr rfl fun t _ => by ring_nf
  map_smul' c z := by
    funext kc
    simp only [Prod.smul_fst, Prod.smul_snd, Pi.smul_apply, smul_eq_mul, RingHom.id_apply,
      Finset.smul_sum, smul_smul]
    exact Finset.sum_congr rfl fun t _ => by ring_nf

/-- The slack matrix `Ψ`: every column of `R` tensored with the normal of its term. -/
def psiMap (κ : Kern K T S n) :
    ((T → K) × (T → K)) →ₗ[K] (Fin 3 × S → Matrix (Fin n) (Fin 3) K) where
  toFun z kc := ∑ t ∈ κ.starSet kc.1 kc.2,
    (lamX kc.1 * z.1 t + lamY kc.1 * z.2 t) • vecMulVec (κ.a t) (κ.normal t)
  map_add' z w := by
    funext kc
    simp only [Prod.fst_add, Prod.snd_add, Pi.add_apply, ← Finset.sum_add_distrib, ← add_smul]
    exact Finset.sum_congr rfl fun t _ => by ring_nf
  map_smul' c z := by
    funext kc
    simp only [Prod.smul_fst, Prod.smul_snd, Pi.smul_apply, smul_eq_mul, RingHom.id_apply,
      Finset.smul_sum, smul_smul]
    exact Finset.sum_congr rfl fun t _ => by ring_nf

/-- `rk R`. -/
noncomputable def rkR (κ : Kern K T S n) : ℕ := finrank K (LinearMap.range κ.relMap)

/-- `rk Ψ`. -/
noncomputable def rkPsi (κ : Kern K T S n) : ℕ := finrank K (LinearMap.range κ.psiMap)

/-- The local weight space of the star `(k, c)`. -/
def starSpan (κ : Kern K T S n) (k : Fin 3) (c : S) : Submodule K (Fin n → K) :=
  span K (Set.range fun t : {t // κ.star k t = c} => κ.a t)

/-- The local weight rank `k_c`. -/
noncomputable def starRank (κ : Kern K T S n) (k : Fin 3) (c : S) : ℕ :=
  finrank K (κ.starSpan k c)

/-- `D = ∑_c k_c`. -/
noncomputable def bigD (κ : Kern K T S n) : ℕ := ∑ kc : Fin 3 × S, κ.starRank kc.1 kc.2

/-- `e`, the rank of all weights. -/
noncomputable def weightRank (κ : Kern K T S n) : ℕ := finrank K (span K (Set.range κ.a))

/-- The kernel terms `(g t, h t, ρ t, s t)` built from `m` vectors `φ r = (x, y)`:
`ρ t = (φ r).1 t` and `s t = (φ r).2 t`. -/
def terms (κ : Kern K T S n) {m : ℕ} (φ : Fin m → (T → K) × (T → K)) : T → KernTerm K 3 m :=
  fun t => ⟨κ.g t, κ.h t, fun r => (φ r).1 t, fun r => (φ r).2 t⟩

theorem terms_corner (κ : Kern K T S n) {m : ℕ} (φ : Fin m → (T → K) × (T → K)) (k : Fin 3)
    (t : T) : (κ.terms φ t).corner k = κ.corner k t := rfl

/-! ### Satz B (i) -/

theorem relMap_mem (κ : Kern K T S n) (z : (T → K) × (T → K)) (kc : Fin 3 × S) :
    κ.relMap z kc ∈ κ.starSpan kc.1 kc.2 := by
  refine sum_mem fun t ht => smul_mem _ _ (subset_span ?_)
  exact ⟨⟨t, (Finset.mem_filter.1 ht).2⟩, rfl⟩

theorem sum_relMap (κ : Kern K T S n) (z : (T → K) × (T → K)) :
    ∑ kc : Fin 3 × S, κ.relMap z kc = 0 := by
  classical
  simp only [relMap, LinearMap.coe_mk, AddHom.coe_mk, starSet]
  rw [Fintype.sum_prod_type]
  simp only [Finset.sum_fiberwise]
  rw [Finset.sum_comm]
  simp only [← Finset.sum_smul, lam_sum, zero_smul, Finset.sum_const_zero]

/-- **Satz B (i).** `rk R + e ≤ D`. -/
theorem satzB_i (κ : Kern K T S n) : κ.rkR + κ.weightRank ≤ κ.bigD := by
  classical
  let L := fun kc : Fin 3 × S => κ.starSpan kc.1 kc.2
  -- `R` with its values in the local weight spaces
  let R' : ((T → K) × (T → K)) →ₗ[K] ((kc : Fin 3 × S) → ↥(L kc)) :=
    LinearMap.pi fun kc => LinearMap.codRestrict (L kc) ((LinearMap.proj kc).comp κ.relMap)
      fun z => κ.relMap_mem z kc
  -- the sum map
  let sumL : ((kc : Fin 3 × S) → ↥(L kc)) →ₗ[K] (Fin n → K) :=
    ∑ kc, (L kc).subtype.comp (LinearMap.proj kc)
  let inc : ((kc : Fin 3 × S) → ↥(L kc)) →ₗ[K] (Fin 3 × S → Fin n → K) :=
    LinearMap.pi fun kc => (L kc).subtype.comp (LinearMap.proj kc)
  have hR : κ.relMap = inc.comp R' := by
    refine LinearMap.ext fun z => ?_
    rfl
  have h1 : κ.rkR ≤ finrank K (LinearMap.range R') := by
    rw [rkR, hR, LinearMap.range_comp]
    exact finrank_map_le _ _
  have h2 : LinearMap.range R' ≤ LinearMap.ker sumL := by
    rintro _ ⟨z, rfl⟩
    rw [LinearMap.mem_ker]
    simp only [sumL, LinearMap.sum_apply, LinearMap.comp_apply,
      LinearMap.proj_apply, R', LinearMap.pi_apply, Submodule.subtype_apply]
    exact κ.sum_relMap z
  have h3 : span K (Set.range κ.a) ≤ LinearMap.range sumL := by
    refine span_le.2 ?_
    rintro _ ⟨t, rfl⟩
    refine ⟨Pi.single (0, κ.star 0 t) ⟨κ.a t, subset_span ⟨⟨t, rfl⟩, rfl⟩⟩, ?_⟩
    simp only [sumL, LinearMap.sum_apply, LinearMap.comp_apply,
      LinearMap.proj_apply, Submodule.subtype_apply]
    rw [Finset.sum_eq_single (0, κ.star 0 t)]
    · simp
    · intro b _ hb
      simp [hb]
    · simp
  have h4 : finrank K (LinearMap.range sumL) + finrank K (LinearMap.ker sumL) = κ.bigD := by
    rw [LinearMap.finrank_range_add_finrank_ker, Module.finrank_pi_fintype]
    rfl
  have h5 := Submodule.finrank_mono h2
  have h6 := Submodule.finrank_mono h3
  have h7 : κ.weightRank = finrank K (span K (Set.range κ.a)) := rfl
  omega

/-! ### Satz B, step 2: the corner spaces -/

/-- The signs relating the colour vectors `s`, `ρ`, `ρ - s` to `λₖ`. -/
def epsK : Fin 3 → K := ![1, -1, 1]

theorem terms_vec_apply (κ : Kern K T S n) {m : ℕ} (φ : Fin m → (T → K) × (T → K)) (k : Fin 3)
    (t : T) (r : Fin m) :
    (κ.terms φ t).vec k r = epsK k * (lamX k * (φ r).1 t + lamY k * (φ r).2 t) := by
  fin_cases k <;> simp [terms, KernTerm.vec, epsK, lamX, lamY]
  ring

theorem relMap_apply (κ : Kern K T S n) (z : (T → K) × (T → K)) (k : Fin 3) (c : S)
    (i : Fin n) :
    κ.relMap z (k, c) i =
      ∑ t : {t // κ.star k t = c}, (lamX k * z.1 t + lamY k * z.2 t) * κ.a t i := by
  simp only [relMap, LinearMap.coe_mk, AddHom.coe_mk, Finset.sum_apply, Pi.smul_apply,
    smul_eq_mul]
  exact Finset.sum_subtype _ (fun t => by simp [starSet]) _

/-- Local bound at a star: `dim span {W k t : t ∈ c} + k_c ≤ |c|`. -/
theorem star_bound (κ : Kern K T S n) {m : ℕ} (φ : Fin m → (T → K) × (T → K))
    (hZ : ∀ r, κ.relMap (φ r) = 0) (k : Fin 3) (c : S) :
    finrank K (span K (Set.range fun t : {t // κ.star k t = c} => (κ.terms φ t).W k)) +
      κ.starRank k c ≤ Fintype.card {t // κ.star k t = c} := by
  classical
  rcases isEmpty_or_nonempty {t // κ.star k t = c} with hι | hne
  · have e1 : span K (Set.range fun t : {t // κ.star k t = c} => κ.a t) = ⊥ :=
      span_eq_bot.2 (by rintro _ ⟨t, rfl⟩; exact (hι.false t).elim)
    have e2 : span K (Set.range fun t : {t // κ.star k t = c} => (κ.terms φ t).W k) = ⊥ :=
      span_eq_bot.2 (by rintro _ ⟨t, rfl⟩; exact (hι.false t).elim)
    rw [show κ.starRank k c = 0 by rw [starRank, starSpan, e1, finrank_bot], e2, finrank_bot]
    simp
  obtain ⟨t0⟩ := hne
  let v : {t // κ.star k t = c} → Fin m → K := fun t => (κ.terms φ t).vec k
  let E : ({t // κ.star k t = c} → K) →ₗ[K] (Fin m → K) :=
    { toFun := fun β => ∑ t, β t • v t
      map_add' := fun β γ => by simp [add_smul, Finset.sum_add_distrib]
      map_smul' := fun c β => by simp [Finset.smul_sum, smul_smul] }
  -- the local relations lie in the kernel of `E`
  have hker : span K (Set.range fun i : Fin n => fun t : {t // κ.star k t = c} => κ.a t i) ≤ LinearMap.ker E := by
    refine span_le.2 ?_
    rintro _ ⟨i, rfl⟩
    show E _ = 0
    funext r
    have h0 := congrFun (congrFun (hZ r) (k, c)) i
    rw [relMap_apply] at h0
    simp only [E, LinearMap.coe_mk, AddHom.coe_mk, Finset.sum_apply, Pi.smul_apply, smul_eq_mul,
      v, terms_vec_apply, Pi.zero_apply]
    calc ∑ t : {t // κ.star k t = c}, κ.a t i * (epsK k * (lamX k * (φ r).1 t + lamY k * (φ r).2 t))
        = epsK k * ∑ t : {t // κ.star k t = c}, (lamX k * (φ r).1 t + lamY k * (φ r).2 t) * κ.a t i := by
          rw [Finset.mul_sum]
          exact Finset.sum_congr rfl fun t _ => by ring
      _ = 0 := by simp only [Pi.zero_apply] at h0; rw [h0, mul_zero]
  -- the corner matrices of the star lie in `p ⊗ span {v t}`
  let p := κ.corner k t0.1
  let F : (Fin m → K) →ₗ[K] Matrix (Fin 3) (Fin m) K :=
    { toFun := fun w => vecMulVec p w
      map_add' := fun w w' => by ext i j; simp [vecMulVec_apply, mul_add]
      map_smul' := fun c w => by ext i j; simp [vecMulVec_apply, mul_left_comm] }
  have hW : span K (Set.range fun t : {t // κ.star k t = c} => (κ.terms φ t).W k) ≤
      map F (span K (Set.range v)) := by
    refine span_le.2 ?_
    rintro _ ⟨t, rfl⟩
    obtain ⟨c', hc'⟩ := κ.prop k t0.1 t.1 (t0.2.trans t.2.symm)
    refine ⟨c' • v t, smul_mem _ _ (subset_span ⟨t, rfl⟩), ?_⟩
    show vecMulVec p (c' • v t) = vecMulVec ((κ.terms φ t).corner k) ((κ.terms φ t).vec k)
    rw [terms_corner, corner, hc']
    ext i j
    simp [vecMulVec_apply, mul_left_comm, mul_assoc, p, corner, v]
  have hv : span K (Set.range v) ≤ LinearMap.range E := by
    refine span_le.2 ?_
    rintro _ ⟨t, rfl⟩
    refine ⟨Pi.single t 1, ?_⟩
    simp [E, Pi.single_apply]
  have h1 := LinearMap.finrank_range_add_finrank_ker E
  rw [Module.finrank_fintype_fun_eq_card] at h1
  have h2 := Submodule.finrank_mono hker
  rw [finrank_span_transpose (fun t : {t // κ.star k t = c} => κ.a t)] at h2
  have h3 := (Submodule.finrank_mono hW).trans (finrank_map_le F _)
  have h4 := Submodule.finrank_mono hv
  have h5 : κ.starRank k c = finrank K (span K (Set.range fun t : {t // κ.star k t = c} => κ.a t)) := rfl
  omega

/-- **Satz B, step 2.** `dim P₀ + dim P₁ + dim P₂ + D ≤ 3ℓ`. -/
theorem corner_sum_add_bigD_le (κ : Kern K T S n) {m : ℕ} (φ : Fin m → (T → K) × (T → K))
    (hZ : ∀ r, κ.relMap (φ r) = 0) :
    ∑ k, finrank K (cornerSpace (κ.terms φ) k) + κ.bigD ≤ 3 * Fintype.card T := by
  classical
  have hk : ∀ k : Fin 3, finrank K (cornerSpace (κ.terms φ) k) + ∑ c, κ.starRank k c ≤
      Fintype.card T := by
    intro k
    have hle : cornerSpace (κ.terms φ) k ≤
        ⨆ c, span K (Set.range fun t : {t // κ.star k t = c} => (κ.terms φ t).W k) := by
      refine span_le.2 ?_
      rintro _ ⟨t, rfl⟩
      exact mem_iSup_of_mem (κ.star k t) (subset_span ⟨⟨t, rfl⟩, rfl⟩)
    have h1 := (Submodule.finrank_mono hle).trans (finrank_iSup_le_sum _)
    have h2 : ∑ c, (finrank K (span K (Set.range fun t : {t // κ.star k t = c} =>
        (κ.terms φ t).W k)) + κ.starRank k c) ≤ ∑ c, Fintype.card {t // κ.star k t = c} :=
      Finset.sum_le_sum fun c _ => κ.star_bound φ hZ k c
    have h3 : ∑ c, Fintype.card {t // κ.star k t = c} = Fintype.card T := by
      rw [← Fintype.card_sigma]
      exact Fintype.card_congr (Equiv.sigmaFiberEquiv (κ.star k))
    rw [Finset.sum_add_distrib, h3] at h2
    omega
  have h := Finset.sum_le_sum fun k (_ : k ∈ Finset.univ) => hk k
  rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
    smul_eq_mul] at h
  have hD : κ.bigD = ∑ k, ∑ c, κ.starRank k c := Fintype.sum_prod_type _
  omega

/-! ### Satz B, step 1: the orthogonal complement of `U` -/

/-- **Satz B, step 1 (inequality).** For linearly independent `φ r` in the kernel of `R`,
`3 m + rk Ψ ≤ dim U + 2ℓ`. -/
theorem three_m_le (κ : Kern K T S n) {m : ℕ} (φ : Fin m → (T → K) × (T → K))
    (hφ : LinearIndependent K φ) (hZ : ∀ r, κ.relMap (φ r) = 0) :
    3 * m + κ.rkPsi ≤ finrank K (termSpace (κ.terms φ)) + 2 * Fintype.card T := by
  classical
  set τ := κ.terms φ
  set U := termSpace τ
  let Γ : Matrix (Fin 3) (Fin m) K →ₗ[K] (U →ₗ[K] K) := pairBil.compl₂ U.subtype
  have memΓ : ∀ Θ, Θ ∈ LinearMap.ker Γ → ∀ X ∈ U, pair Θ X = 0 := by
    intro Θ hΘ X hX
    have := LinearMap.congr_fun (LinearMap.mem_ker.1 hΘ) ⟨X, hX⟩
    exact this
  have hQ : ∀ t, (τ t).Q ∈ U := fun t => mem_sup_left (subset_span ⟨t, rfl⟩)
  have hWU : ∀ t k, (τ t).W k ∈ U := fun t k =>
    mem_sup_right (mem_iSup_of_mem k (subset_span ⟨t, rfl⟩))
  -- a coordinate where the normal does not vanish
  have hne : ∀ t, ∃ i, κ.normal t i ≠ 0 := by
    intro t
    by_contra hcon
    push Not at hcon
    exact κ.normal_ne t (funext hcon)
  choose idx hidx using hne
  let ρv : T → Fin m → K := fun t r => (φ r).1 t
  let sv : T → Fin m → K := fun t r => (φ r).2 t
  let Ω : Matrix (Fin 3) (Fin m) K →ₗ[K] (T → K) × (T → K) :=
    { toFun := fun Θ => (fun t => (Θ *ᵥ ρv t) (idx t) / κ.normal t (idx t),
        fun t => (Θ *ᵥ sv t) (idx t) / κ.normal t (idx t))
      map_add' := fun Θ Θ' => by
        ext t <;> simp [add_mulVec, add_div]
      map_smul' := fun c Θ => by
        ext t <;> simp [smul_mulVec, mul_div_assoc] }
  -- Claim A: on `U⊥` the columns are multiples of the normals
  have claimA : ∀ Θ ∈ LinearMap.ker Γ, ∀ t,
      Θ *ᵥ ρv t = (Ω Θ).1 t • κ.normal t ∧ Θ *ᵥ sv t = (Ω Θ).2 t • κ.normal t := by
    intro Θ hΘ t
    have o : ∀ X ∈ U, pair X Θ = 0 := fun X hX => by rw [pair_comm]; exact memΓ Θ hΘ X hX
    have e1 : κ.g t ⬝ᵥ Θ *ᵥ ρv t = 0 := by
      have := o _ (hQ t); rwa [KernTerm.Q, pair_vecMulVec] at this
    have e2 : κ.h t ⬝ᵥ Θ *ᵥ ρv t = 0 := by
      have := o _ (hWU t 1); rwa [KernTerm.W, pair_vecMulVec] at this
    have e3 : κ.g t ⬝ᵥ Θ *ᵥ sv t = 0 := by
      have := o _ (hWU t 0); rwa [KernTerm.W, pair_vecMulVec] at this
    have e4 : (κ.g t + κ.h t) ⬝ᵥ Θ *ᵥ (ρv t - sv t) = 0 := by
      have := o _ (hWU t 2); rwa [KernTerm.W, pair_vecMulVec] at this
    have e5 : κ.h t ⬝ᵥ Θ *ᵥ sv t = 0 := by
      rw [mulVec_sub, add_dotProduct, dotProduct_sub, dotProduct_sub, e1, e2, e3] at e4
      linear_combination -e4
    exact ⟨eq_smul_cross e1 e2 (idx t) (hidx t), eq_smul_cross e3 e5 (idx t) (hidx t)⟩
  -- the vectors `w j = ∑ r, Θ j r • φ r` lie in the kernel of `R`
  let w : Matrix (Fin 3) (Fin m) K → Fin 3 → (T → K) × (T → K) :=
    fun Θ j => ∑ r, Θ j r • φ r
  have hw : ∀ Θ j, κ.relMap (w Θ j) = 0 := by
    intro Θ j
    simp [w, map_sum, map_smul, hZ]
  have hw1 : ∀ Θ j t, (w Θ j).1 t = (Θ *ᵥ ρv t) j := by
    intro Θ j t
    simp [w, mulVec, dotProduct, ρv, Prod.fst_sum, Finset.sum_apply]
  have hw2 : ∀ Θ j t, (w Θ j).2 t = (Θ *ᵥ sv t) j := by
    intro Θ j t
    simp [w, mulVec, dotProduct, sv, Prod.snd_sum, Finset.sum_apply]
  -- Claim B: `Ω` maps `U⊥` into the kernel of `Ψ`
  have claimB : ∀ Θ ∈ LinearMap.ker Γ, Ω Θ ∈ LinearMap.ker κ.psiMap := by
    intro Θ hΘ
    rw [LinearMap.mem_ker]
    funext kc
    ext i j
    have h0 := congrFun (congrFun (hw Θ j) kc) i
    simp only [relMap, LinearMap.coe_mk, AddHom.coe_mk, Finset.sum_apply, Pi.smul_apply,
      smul_eq_mul, Pi.zero_apply] at h0
    simp only [psiMap, LinearMap.coe_mk, AddHom.coe_mk, Matrix.sum_apply, Matrix.smul_apply,
      vecMulVec_apply, smul_eq_mul, Pi.zero_apply, Matrix.zero_apply]
    rw [← h0]
    refine Finset.sum_congr rfl fun t _ => ?_
    rw [hw1, hw2, (claimA Θ hΘ t).1, (claimA Θ hΘ t).2]
    simp only [Pi.smul_apply, smul_eq_mul]
    ring
  -- Claim C: `Ω` is injective on `U⊥`
  have claimC : ∀ Θ ∈ LinearMap.ker Γ, Ω Θ = 0 → Θ = 0 := by
    intro Θ hΘ h0
    have hz : ∀ j, w Θ j = 0 := by
      intro j
      ext t
      · rw [hw1, (claimA Θ hΘ t).1, h0]; simp
      · rw [hw2, (claimA Θ hΘ t).2, h0]; simp
    ext j r
    exact Fintype.linearIndependent_iff.1 hφ (fun r => Θ j r) (hz j) r
  let Ω' : LinearMap.ker Γ →ₗ[K] LinearMap.ker κ.psiMap :=
    (Ω.domRestrict (LinearMap.ker Γ)).codRestrict (LinearMap.ker κ.psiMap)
      fun Θ => claimB Θ.1 Θ.2
  have hinj : Function.Injective Ω' := by
    rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
    intro Θ h0
    exact Subtype.ext (claimC Θ.1 Θ.2 (congrArg Subtype.val h0))
  have c1 := LinearMap.finrank_le_finrank_of_injective hinj
  have c2 := LinearMap.finrank_range_add_finrank_ker Γ
  rw [finrank_matrix, Fintype.card_fin, Fintype.card_fin, finrank_self, mul_one] at c2
  have c3 : finrank K (LinearMap.range Γ) ≤ finrank K U :=
    (Submodule.finrank_le _).trans (Subspace.dual_finrank_eq).le
  have c4 := LinearMap.finrank_range_add_finrank_ker κ.psiMap
  rw [Module.finrank_prod, Module.finrank_fintype_fun_eq_card] at c4
  have c5 : κ.rkPsi = finrank K (LinearMap.range κ.psiMap) := rfl
  omega

/-! ### Satz B -/

/-- `dim ker R = 2ℓ - rk R`. -/
theorem finrank_ker_relMap (κ : Kern K T S n) :
    finrank K (LinearMap.ker κ.relMap) + κ.rkR = 2 * Fintype.card T := by
  have h := LinearMap.finrank_range_add_finrank_ker κ.relMap
  rw [Module.finrank_prod, Module.finrank_fintype_fun_eq_card] at h
  rw [rkR]
  omega

/-- Linearly independent vectors in the kernel of `R`, as many as its dimension allows. -/
theorem exists_kernel_family (κ : Kern K T S n) {m : ℕ}
    (hm : m ≤ finrank K (LinearMap.ker κ.relMap)) :
    ∃ φ : Fin m → (T → K) × (T → K), LinearIndependent K φ ∧ ∀ r, κ.relMap (φ r) = 0 := by
  let b := Module.finBasis K (LinearMap.ker κ.relMap)
  refine ⟨fun r => (b (Fin.castLE hm r) : (T → K) × (T → K)), ?_, fun r => (b _).2⟩
  have := (b.linearIndependent.comp _ (Fin.castLE_injective hm)).map'
    (LinearMap.ker κ.relMap).subtype (Submodule.ker_subtype _)
  exact this

/-- **Satz B, general form.** For linearly independent `φ r` (`r < m`) in the kernel of `R`,
`R(⟨3,2,m⟩) + 2D + 2 rk Ψ ≤ 11ℓ`. -/
theorem satzB_general (κ : Kern K T S n) {m : ℕ} (φ : Fin m → (T → K) × (T → K))
    (hφ : LinearIndependent K φ) (hZ : ∀ r, κ.relMap (φ r) = 0) :
    tensorRank K 3 2 m + 2 * κ.bigD + 2 * κ.rkPsi ≤ 11 * Fintype.card T := by
  have h1 := satzA' (κ.terms φ)
  have h2 := κ.corner_sum_add_bigD_le φ hZ
  have h3 := κ.three_m_le φ hφ hZ
  have h4 := Submodule.finrank_le (termSpace (κ.terms φ))
  rw [finrank_matrix, Fintype.card_fin, Fintype.card_fin, finrank_self, mul_one] at h4
  omega

/-- **Satz B, general form, for every admissible `m`.** For every `m ≤ 2ℓ - rk R`,
`R(⟨3,2,m⟩) + 2D + 2 rk Ψ ≤ 11ℓ`. -/
theorem satzB_general' (κ : Kern K T S n) {m : ℕ} (hm : m + κ.rkR ≤ 2 * Fintype.card T) :
    tensorRank K 3 2 m + 2 * κ.bigD + 2 * κ.rkPsi ≤ 11 * Fintype.card T := by
  obtain ⟨φ, hφ, hZ⟩ := κ.exists_kernel_family (m := m) (by have := κ.finrank_ker_relMap; omega)
  exact κ.satzB_general φ hφ hZ

/-- **Satz B (ii).** `rk Ψ + D ≤ 3 rk R`, that is `x ≥ 0`. -/
theorem satzB_ii (κ : Kern K T S n) : κ.rkPsi + κ.bigD ≤ 3 * κ.rkR := by
  have hk := κ.finrank_ker_relMap
  obtain ⟨φ, hφ, hZ⟩ := κ.exists_kernel_family le_rfl
  have h1 := finrank_termSpace_le (κ.terms φ)
  have h2 := κ.corner_sum_add_bigD_le φ hZ
  have h3 := κ.three_m_le φ hφ hZ
  omega

/-- **Satz B (iii).** If `rk Ψ + D = 3 rk R` (`x = 0`), then with `m = 2ℓ - rk R`,
`R(⟨3,2,m⟩) ≤ 6m - ℓ`. -/
theorem satzB_iii (κ : Kern K T S n) (hx : κ.rkPsi + κ.bigD = 3 * κ.rkR) :
    tensorRank K 3 2 (2 * Fintype.card T - κ.rkR) ≤
      6 * (2 * Fintype.card T - κ.rkR) - Fintype.card T := by
  have hk := κ.finrank_ker_relMap
  have h := κ.satzB_general' (m := 2 * Fintype.card T - κ.rkR) (by omega)
  omega

/-- **Satz B for injective `Ψ`.** If `rk Ψ = 2ℓ`, then `R(⟨3,2,m⟩) ≤ 7ℓ - 2D` for every
`m ≤ 2ℓ + e - D`. -/
theorem satzB_injective (κ : Kern K T S n) (hΨ : κ.rkPsi = 2 * Fintype.card T) {m : ℕ}
    (hm : m + κ.bigD ≤ 2 * Fintype.card T + κ.weightRank) :
    tensorRank K 3 2 m ≤ 7 * Fintype.card T - 2 * κ.bigD := by
  have hi := κ.satzB_i
  have h := κ.satzB_general' (m := m) (by omega)
  omega

/-- **Folgerung B′.** If `rk Ψ = 2ℓ` and `2D ≤ 2ℓ + 3e`, then `rk R = D - e`, `2D = 2ℓ + 3e`,
and for `m` with `2m + e = 2ℓ` (`m = ℓ - e/2`), `R(⟨3,2,m⟩) ≤ 5ℓ - 3e`. -/
theorem folgerungB' (κ : Kern K T S n) (hΨ : κ.rkPsi = 2 * Fintype.card T)
    (hD : 2 * κ.bigD ≤ 2 * Fintype.card T + 3 * κ.weightRank) :
    κ.rkR + κ.weightRank = κ.bigD ∧ 2 * κ.bigD = 2 * Fintype.card T + 3 * κ.weightRank ∧
      ∀ m, 2 * m + κ.weightRank = 2 * Fintype.card T →
        tensorRank K 3 2 m ≤ 5 * Fintype.card T - 3 * κ.weightRank := by
  have hi := κ.satzB_i
  have hii := κ.satzB_ii
  refine ⟨by omega, by omega, fun m hm => ?_⟩
  have h := κ.satzB_injective hΨ (m := m) (by omega)
  omega

end Kern

end MatMulRank.Kernsatz

#print axioms MatMulRank.Kernsatz.Kern.satzB_i
#print axioms MatMulRank.Kernsatz.Kern.satzB_ii
#print axioms MatMulRank.Kernsatz.Kern.satzB_iii
#print axioms MatMulRank.Kernsatz.Kern.satzB_general
#print axioms MatMulRank.Kernsatz.Kern.satzB_general'
#print axioms MatMulRank.Kernsatz.Kern.satzB_injective
#print axioms MatMulRank.Kernsatz.Kern.folgerungB'
