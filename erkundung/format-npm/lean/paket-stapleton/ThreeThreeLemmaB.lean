module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.Basic
public import Mathlib.LinearAlgebra.Matrix.Rank
public import Mathlib.LinearAlgebra.Matrix.Trace
public import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
public import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
public import Mathlib.RingTheory.Localization.FractionRing
public import Mathlib.RingTheory.MvPolynomial.Basic
public import Mathlib.Tactic.LinearCombination
public import Mathlib.Tactic.FinCases

@[expose] public section

/-!
# `⟨3,3,m⟩ ≥ 6m + 2`, stage 2B: Lemma B (the four-point section), abstract form

Exploration package `erkundung/format-npm/lean/paket-stapleton/`, outside the project stages,
not checked, no status. Prose source: `erkundung/fable-333-plus-eins.md` §5.2 (Lemma B), with
the precisions of `erkundung/antigravity-gegenlesung-333.md`, check points 1 and 2.
Task: `erkundung/format-npm/auftrag-opus-lean-333-etappe2.md`, part B.

The file only depends on Mathlib and `YangBounds.Basic` (`BilinearAlgorithm`). It does not use
the generic field of the package; the link to the row space `R` and to `t₀` at the generic point
stays an explicit hypothesis (`hgen` below), as the task allows.

## Conventions

* `V = K³` (columns), `V* = K³` (rows), the pairing `p' ⬝ᵥ v`.
* `V* ⊗ V` is `Matrix (Fin 3) (Fin 3) K`, with `p' ⊗ v = vecMulVec p' v`, so that the trace is
  the pairing (`Matrix.trace_vecMulVec`) and `sl = ker trace`.
* `(X_K ⊗ Y_K)*` is `Matrix (Fin 3) (Fin m) K`; `φ` acts on `E` by `∑ φ i y * E i y`, so
  `φ(C_t)` for `φ = single i y 1` is `C_t i y`.
* For a decomposition `alg` of `⟨3,3,m⟩`:
  `L_t(p') = (α_t(e_i p'))_i ∈ X_K* = K³`, `B_t(v) = (β_t(v e_yᵀ))_y ∈ Y_K* = K^m`, and
  `Φ_t(p' ⊗ v) = L_t(p') ⊗ B_t(v)` (`phi_vecMulVec`).

## Contents

1. **Specialisation** (`rank_map_le_of_injective`): a matrix over a commutative ring `R` whose
   image in a field `F` along an injective ring map has rank `≤ t` has rank `≤ t` after every
   ring map `R → K` into a field. Proof through a nonzero `(t+1)`-minor
   (`exists_det_submatrix_ne_zero`).
2. **Trace-free tensors** (`mem_span_gens_of_trace_eq_zero`): the tensors `p' ⊗ v` with
   `p' v = 0` for the four points `(1,0,0), (1,1,0), (1,0,1), (1,1,1)` of one chart span
   `sl ⊂ V* ⊗ V`, over every field.
3. **Trace factorisation and direct sum** (`finrank_range_le`): for a decomposition of
   `⟨3,3,m⟩` and a linear map `π` on `(X_K ⊗ Y_K)*` (kernel `S₀`), if for each of the four
   points the classes `π(L_t(p') ⊗ B_t(v))`, `p' v = 0`, span a space of dimension `≤ 2 t₀`,
   then `dim im π ≤ 8 t₀ + ⌊m/3⌋`, i.e. `3m ≤ dim S₀ + 8 t₀ + ⌊m/3⌋` (`lemmaB_points`).
4. **Lemma B** (`lemmaB`, `lemmaB_mvPolynomial`): with the rows
   `([L_t(p) ⊗ B_t(τ₁)], [L_t(p) ⊗ B_t(τ₂)])` at a point `p = (p₀, p₁, p₂)` over a
   `K`-algebra `R`, `τ_j = e_{j+1} − p_{j+1} e₀`, of rank `≤ t₀` over a field containing `R`,
   and `K`-points of `R` sending `p` to the four points: (B) `3m − dim S₀ ≤ 8 t₀ + ⌊m/3⌋`.
-/

namespace YangBounds
namespace ThreeThreeLemmaB

open Module Matrix

universe u v w

/-! ## 1. Specialisation of the rank -/

section Specialisation

variable {K : Type u} [Field K] {ι : Type v} {κ : Type w} [Fintype ι] [Fintype κ]

/-- A matrix over a field of rank `> t` has `t + 1` linearly independent rows. -/
theorem exists_linearIndependent_rows (A : Matrix ι κ K) {t : ℕ} (h : t < A.rank) :
    ∃ s : Fin (t + 1) → ι, LinearIndependent K (fun i => A (s i)) := by
  classical
  obtain ⟨κ', a, ha, hsp, hli⟩ := exists_linearIndependent' K A.row
  have : Finite κ' := Finite.of_injective a ha
  have := Fintype.ofFinite κ'
  have hcard : Fintype.card κ' = A.rank := by
    rw [rank_eq_finrank_span_row, ← hsp, finrank_span_eq_card hli]
  have hle : Fintype.card (Fin (t + 1)) ≤ Fintype.card κ' := by
    rw [Fintype.card_fin]; omega
  obtain ⟨e⟩ := Function.Embedding.nonempty_of_card_le hle
  exact ⟨a ∘ e, hli.comp e e.injective⟩

/-- A matrix over a field of rank `> t` has a nonzero `(t+1)`-minor. -/
theorem exists_det_submatrix_ne_zero (A : Matrix ι κ K) {t : ℕ} (h : t < A.rank) :
    ∃ (s : Fin (t + 1) → ι) (c : Fin (t + 1) → κ), (A.submatrix s c).det ≠ 0 := by
  classical
  obtain ⟨s, hs⟩ := exists_linearIndependent_rows A h
  set B : Matrix (Fin (t + 1)) κ K := A.submatrix s id with hBdef
  have hB : B.rank = t + 1 := by
    rw [rank_eq_finrank_span_row]
    exact (finrank_span_eq_card hs).trans (Fintype.card_fin _)
  obtain ⟨c, hc⟩ := exists_linearIndependent_rows (t := t) Bᵀ (by rw [rank_transpose, hB]; omega)
  refine ⟨s, c, ?_⟩
  have hcol : LinearIndependent K (A.submatrix s c).col := by
    convert hc using 1
    funext j i
    simp [hBdef]
  have hu : IsUnit (A.submatrix s c) := linearIndependent_col_iff_isUnit.mp hcol
  exact ((isUnit_iff_isUnit_det _).mp hu).ne_zero

/-- **Specialisation (building block 1).** Let `ι : R → F` be an injective ring map into a
field and `φ : R → K` any ring map into a field. If `M` has rank `≤ t` over `F`, then it has
rank `≤ t` after `φ`. (All `(t+1)`-minors vanish in `F`, hence in `R`, hence after `φ`.) -/
theorem rank_map_le_of_injective {R : Type*} [CommRing R] {F : Type*} [Field F]
    (ιF : R →+* F) (hι : Function.Injective ιF) (φ : R →+* K) (M : Matrix ι κ R) {t : ℕ}
    (h : (M.map ιF).rank ≤ t) : (M.map φ).rank ≤ t := by
  classical
  by_contra hlt
  push Not at hlt
  obtain ⟨s, c, hdet⟩ := exists_det_submatrix_ne_zero (M.map φ) hlt
  have h1 : (M.submatrix s c).det ≠ 0 := by
    intro h0
    apply hdet
    rw [← RingHom.map_det_submatrix, h0, map_zero]
  have h2 : ((M.map ιF).submatrix s c).det ≠ 0 := by
    rw [← RingHom.map_det_submatrix]
    exact fun h0 => h1 (hι (by rw [h0, map_zero]))
  have h3 := rank_of_det_ne_zero h2
  have h4 := rank_submatrix_le (M.map ιF) s c
  rw [h3, Fintype.card_fin] at h4
  omega

/-- Building block 1 for the fraction field. -/
theorem rank_map_le_of_fractionRing {R : Type*} [CommRing R] [IsDomain R] (φ : R →+* K)
    (M : Matrix ι κ R) {t : ℕ} (h : (M.map (algebraMap R (FractionRing R))).rank ≤ t) :
    (M.map φ).rank ≤ t :=
  rank_map_le_of_injective _ (IsFractionRing.injective R (FractionRing R)) φ M h

end Specialisation

/-! ## 2. The trace-free tensors and the four points of one chart -/

section TraceFree

variable (K : Type u) [Field K]

/-- The four points `(1,0,0), (1,1,0), (1,0,1), (1,1,1)` of the chart `p₀ ≠ 0`. -/
def pts : Fin 4 → Fin 3 → K := ![![1, 0, 0], ![1, 1, 0], ![1, 0, 1], ![1, 1, 1]]

/-- The tensors `p' ⊗ v` with `p' v = 0` for the four points. -/
def gens : Set (Matrix (Fin 3) (Fin 3) K) :=
  {x | ∃ (k : Fin 4) (v : Fin 3 → K), pts K k ⬝ᵥ v = 0 ∧ x = vecMulVec (pts K k) v}

variable {K}

theorem vecMulVec_mem_span_gens (k : Fin 4) (v : Fin 3 → K) (hv : pts K k ⬝ᵥ v = 0) :
    vecMulVec (pts K k) v ∈ Submodule.span K (gens K) :=
  Submodule.subset_span ⟨k, v, hv, rfl⟩

/-- **Trace-free tensors (building block 2).** Every `ω ∈ V* ⊗ V` with trace `0` lies in the
span of the tensors `p' ⊗ v`, `p' v = 0`, for the four points of `pts`. Over every field. -/
theorem mem_span_gens_of_trace_eq_zero (ω : Matrix (Fin 3) (Fin 3) K) (h : trace ω = 0) :
    ω ∈ Submodule.span K (gens K) := by
  have h0 : ω 0 0 + ω 1 1 + ω 2 2 = 0 := by
    simpa [trace, Fin.sum_univ_three] using h
  have g1 := vecMulVec_mem_span_gens (K := K) 0 (![0, 1, 0] : Fin 3 → K) (by simp [pts, dotProduct, Fin.sum_univ_three])
  have g2 := vecMulVec_mem_span_gens (K := K) 0 (![0, 0, 1] : Fin 3 → K) (by simp [pts, dotProduct, Fin.sum_univ_three])
  have g3 := vecMulVec_mem_span_gens (K := K) 1 (![0, 0, 1] : Fin 3 → K) (by simp [pts, dotProduct, Fin.sum_univ_three])
  have g4 := vecMulVec_mem_span_gens (K := K) 1 (![1, -1, 0] : Fin 3 → K) (by simp [pts, dotProduct, Fin.sum_univ_three])
  have g5 := vecMulVec_mem_span_gens (K := K) 2 (![0, 1, 0] : Fin 3 → K) (by simp [pts, dotProduct, Fin.sum_univ_three])
  have g6 := vecMulVec_mem_span_gens (K := K) 2 (![1, 0, -1] : Fin 3 → K) (by simp [pts, dotProduct, Fin.sum_univ_three])
  have g7 := vecMulVec_mem_span_gens (K := K) 3 (![1, -1, 0] : Fin 3 → K) (by simp [pts, dotProduct, Fin.sum_univ_three])
  have g8 := vecMulVec_mem_span_gens (K := K) 3 (![1, 0, -1] : Fin 3 → K) (by simp [pts, dotProduct, Fin.sum_univ_three])
  set c8 := ω 1 0 + ω 1 1
  set c7 := ω 2 0 + ω 2 2
  set c4 := -ω 1 1 - c7
  set c6 := -ω 2 2 - c8
  set c3 := ω 1 2 + c8
  set c5 := ω 2 1 + c7
  set c1 := ω 0 1 + c4 - c5 + c7
  set c2 := ω 0 2 - c3 + c6 + c8
  have key : ω = c1 • vecMulVec (pts K 0) ![0, 1, 0] + c2 • vecMulVec (pts K 0) ![0, 0, 1] +
      c3 • vecMulVec (pts K 1) ![0, 0, 1] + c4 • vecMulVec (pts K 1) ![1, -1, 0] +
      c5 • vecMulVec (pts K 2) ![0, 1, 0] + c6 • vecMulVec (pts K 2) ![1, 0, -1] +
      c7 • vecMulVec (pts K 3) ![1, -1, 0] + c8 • vecMulVec (pts K 3) ![1, 0, -1] := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [pts, c1, c2, c3, c4, c5, c6, c7, c8] <;>
      first | ring1 | linear_combination h0
  rw [key]
  refine Submodule.add_mem _ (Submodule.add_mem _ (Submodule.add_mem _ (Submodule.add_mem _
    (Submodule.add_mem _ (Submodule.add_mem _ (Submodule.add_mem _ ?_ ?_) ?_) ?_) ?_) ?_) ?_) ?_
  all_goals exact Submodule.smul_mem _ _ ‹_›

end TraceFree

/-! ## 3. Trace factorisation and the direct sum of the `Y_t` -/

section Decomposition

variable {K : Type u} [Field K] {m r : ℕ} (alg : BilinearAlgorithm K 3 3 m r)

/-- `(α_t(e_i e_aᵀ))_{i,a}`: the matrix of `L_t : V* → X_K*`. -/
def Lmat (t : Fin r) : Matrix (Fin 3) (Fin 3) K := Matrix.of fun i a => alg.alpha t (single i a 1)

/-- `(β_t(e_b e_yᵀ))_{b,y}`: the matrix of `B_t : V → Y_K*`. -/
def Bmat (t : Fin r) : Matrix (Fin 3) (Fin m) K := Matrix.of fun b y => alg.beta t (single b y 1)

/-- `L_t(p') = (α_t(e_i p'))_i ∈ X_K* = K³`. -/
def Lmap (t : Fin r) : (Fin 3 → K) →ₗ[K] (Fin 3 → K) := (Lmat alg t).mulVecLin

/-- `B_t(v) = (β_t(v e_yᵀ))_y ∈ Y_K* = K^m`. -/
def Bmap (t : Fin r) : (Fin 3 → K) →ₗ[K] (Fin m → K) := (Bmat alg t).vecMulLinear

/-- `Φ_t : V* ⊗ V → (X_K ⊗ Y_K)*`, `p' ⊗ v ↦ L_t(p') ⊗ B_t(v)` (Fable §5.2, step 2). -/
def phi (t : Fin r) : Matrix (Fin 3) (Fin 3) K →ₗ[K] Matrix (Fin 3) (Fin m) K where
  toFun ω := Lmat alg t * ω * Bmat alg t
  map_add' x y := by rw [Matrix.mul_add, Matrix.add_mul]
  map_smul' c x := by rw [Matrix.mul_smul, Matrix.smul_mul]; rfl

theorem phi_apply (t : Fin r) (ω : Matrix (Fin 3) (Fin 3) K) :
    phi alg t ω = Lmat alg t * ω * Bmat alg t := rfl

/-- `Φ_t(p' ⊗ v) = L_t(p') ⊗ B_t(v)`. -/
theorem phi_vecMulVec (t : Fin r) (p v : Fin 3 → K) :
    phi alg t (vecMulVec p v) = vecMulVec (Lmap alg t p) (Bmap alg t v) := by
  ext i y
  simp only [phi_apply, Matrix.mul_apply, vecMulVec_apply, Lmap, Bmap, mulVecLin_apply,
    vecMulLinear_apply, mulVec, vecMul, dotProduct, Finset.sum_mul, Finset.mul_sum]
  refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
  ring

/-- The Brent equations in dual form (BR): `∑_t C_t(i', y') Φ_t(ω) = tr(ω) · e_{i'y'}`. -/
theorem brent (ω : Matrix (Fin 3) (Fin 3) K) (i' : Fin 3) (y' : Fin m) :
    ∑ t, alg.coeff t i' y' • phi alg t ω = trace ω • single i' y' (1 : K) := by
  ext i y
  have hc : ∀ a b, ∑ t, alg.coeff t i' y' * (alg.alpha t (single i a 1) *
      alg.beta t (single b y 1)) =
      ((single i a (1 : K) : Matrix (Fin 3) (Fin 3) K) *
        (single b y (1 : K) : Matrix (Fin 3) (Fin m) K) : Matrix (Fin 3) (Fin m) K) i' y' := by
    intro a b
    rw [alg.correct, Matrix.sum_apply]
    refine Finset.sum_congr rfl fun t _ => ?_
    simp [mul_comm]
  have hs : ∀ a b, ((single i a (1 : K) : Matrix (Fin 3) (Fin 3) K) *
      (single b y (1 : K) : Matrix (Fin 3) (Fin m) K) : Matrix (Fin 3) (Fin m) K) i' y' =
      if a = b then single i' y' (1 : K) i y else 0 := by
    intro a b
    by_cases hab : a = b
    · subst hab
      rw [single_mul_single_same, ite_eq_left_iff.mpr (fun h => absurd rfl h)]
      simp [single_apply, and_comm, eq_comm]
    · rw [Matrix.single_mul_single_of_ne (h := hab)]
      simp [hab]
  simp only [Matrix.sum_apply, Matrix.smul_apply, smul_eq_mul, phi_apply, Matrix.mul_apply,
    Lmat, Bmat, Matrix.of_apply, trace, Matrix.diag]
  calc ∑ t, alg.coeff t i' y' * ∑ b, (∑ a, alg.alpha t (single i a 1) * ω a b) *
        alg.beta t (single b y 1)
      = ∑ t, ∑ a, ∑ b, ω a b * (alg.coeff t i' y' * (alg.alpha t (single i a 1) *
          alg.beta t (single b y 1))) := by
        refine Finset.sum_congr rfl fun t _ => ?_
        simp only [Finset.sum_mul, Finset.mul_sum]
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
        ring
    _ = ∑ a, ∑ b, ω a b * ∑ t, alg.coeff t i' y' * (alg.alpha t (single i a 1) *
          alg.beta t (single b y 1)) := by
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun a _ => ?_
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun b _ => ?_
        rw [Finset.mul_sum]
    _ = ∑ a, ω a a * single i' y' (1 : K) i y := by
        refine Finset.sum_congr rfl fun a _ => ?_
        simp only [hc, hs, mul_ite, mul_zero, Finset.sum_ite_eq, Finset.mem_univ, ite_true]
    _ = (∑ a, ω a a) * single i' y' (1 : K) i y := by rw [Finset.sum_mul]

/-- `e₀* ⊗ e₀`, a tensor of trace `1`. -/
def ω₀ : Matrix (Fin 3) (Fin 3) K := single 0 0 1

theorem trace_ω₀ : trace (ω₀ : Matrix (Fin 3) (Fin 3) K) = 1 := trace_single_eq_same _ _

variable {Q : Type*} [AddCommGroup Q] [Module K Q]

/-- The classes `π(L_t(p') ⊗ B_t(v))`, `t` arbitrary, `p' v = 0`, at a point `p'`. -/
def pointSet (π : Matrix (Fin 3) (Fin m) K →ₗ[K] Q) (p : Fin 3 → K) : Set Q :=
  {q | ∃ (t : Fin r) (v : Fin 3 → K), p ⬝ᵥ v = 0 ∧ q = π (phi alg t (vecMulVec p v))}

theorem vecMulVec_sum {ι : Type*} (s : Finset ι) (ξ : Fin 3 → K) (x : ι → Fin m → K) :
    vecMulVec ξ (∑ i ∈ s, x i) = ∑ i ∈ s, vecMulVec ξ (x i) := by
  ext a b
  simp [vecMulVec_apply, Matrix.sum_apply, Finset.sum_apply, Finset.mul_sum]

/-- **Direct sum (Fable §5.2, step 4).** Let `Q₀` be a subspace on whose quotient every `π ∘ Φ_t`
factors through the trace. If the classes `z_{a s}` (`s : κ'`) are linearly independent, then
the `Y_{a s} = im B_{a s}` form a direct sum of `card κ'` spaces of dimension `3` in `K^m`, so
`3 · card κ' ≤ m`. -/
theorem three_mul_card_le (π : Matrix (Fin 3) (Fin m) K →ₗ[K] Q) (Q₀ : Submodule K Q)
    (htr : ∀ t ω, Q₀.mkQ (π (phi alg t ω)) = trace ω • Q₀.mkQ (π (phi alg t ω₀)))
    {κ' : Type*} [Fintype κ'] (a : κ' → Fin r)
    (hli : LinearIndependent K (fun s => Q₀.mkQ (π (phi alg (a s) ω₀)))) :
    3 * Fintype.card κ' ≤ m := by
  classical
  set z : κ' → Q ⧸ Q₀ := fun s => Q₀.mkQ (π (phi alg (a s) ω₀)) with hz
  have hrank1 : ∀ s (p v : Fin 3 → K),
      Q₀.mkQ (π (vecMulVec (Lmap alg (a s) p) (Bmap alg (a s) v))) = (p ⬝ᵥ v) • z s := by
    intro s p v
    rw [← phi_vecMulVec, htr, trace_vecMulVec]
  -- `L_{a s}` is injective, hence bijective.
  have hinj : ∀ s, Function.Injective (Lmap alg (a s)) := by
    intro s
    rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
    intro p hp
    by_contra hne
    obtain ⟨i, hi⟩ : ∃ i, p i ≠ 0 := by
      by_contra hall
      push Not at hall
      exact hne (funext hall)
    have h1 := hrank1 s p (Pi.single i (p i)⁻¹)
    rw [hp, dotProduct_single, mul_inv_cancel₀ hi, one_smul] at h1
    have h2 : vecMulVec (0 : Fin 3 → K) (Bmap alg (a s) (Pi.single i (p i)⁻¹)) = 0 := by
      ext; simp [vecMulVec_apply]
    rw [h2, map_zero, map_zero] at h1
    exact hli.ne_zero s h1.symm
  have hsurj : ∀ s, Function.Surjective (Lmap alg (a s)) :=
    fun s => LinearMap.injective_iff_surjective.mp (hinj s)
  -- The map `(v_s)_s ↦ ∑_s B_{a s}(v_s)` is injective.
  let f : (κ' → Fin 3 → K) →ₗ[K] (Fin m → K) :=
    ∑ s, (Bmap alg (a s)).comp (LinearMap.proj s)
  have hf : ∀ v, f v = ∑ s, Bmap alg (a s) (v s) := by
    intro v
    simp [f, LinearMap.sum_apply]
  have hfinj : Function.Injective f := by
    rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
    intro v hv
    funext s₀ i
    rw [hf] at hv
    set p : Fin 3 → K := Pi.single i 1
    set ξ := Lmap alg (a s₀) p
    choose q hq using fun s => hsurj s ξ
    have hq0 : q s₀ = p := hinj s₀ (hq s₀)
    have hsum : ∑ s, (q s ⬝ᵥ v s) • z s = 0 := by
      have : Q₀.mkQ (π (vecMulVec ξ (∑ s, Bmap alg (a s) (v s)))) = 0 := by
        rw [hv]
        have h2 : vecMulVec ξ (0 : Fin m → K) = 0 := by ext; simp [vecMulVec_apply]
        rw [h2, map_zero, map_zero]
      rw [vecMulVec_sum, map_sum, map_sum] at this
      rw [← this]
      refine Finset.sum_congr rfl fun s _ => ?_
      rw [← hrank1, hq s]
    have hcoef := (Fintype.linearIndependent_iff.mp hli) _ hsum s₀
    rw [hq0] at hcoef
    simpa [p, single_dotProduct] using hcoef
  have hle := LinearMap.finrank_le_finrank_of_injective hfinj
  rw [Module.finrank_pi_fintype, Module.finrank_fin_fun] at hle
  simpa [Finset.sum_const, mul_comm] using hle

/-- The span of the classes at the four points (Fable §5.2, step 2: `Q₀` is contained in it). -/
def Q0 (π : Matrix (Fin 3) (Fin m) K →ₗ[K] Q) : Submodule K Q :=
  Submodule.span K (pointSet alg π (pts K 0)) ⊔ Submodule.span K (pointSet alg π (pts K 1)) ⊔
    Submodule.span K (pointSet alg π (pts K 2)) ⊔ Submodule.span K (pointSet alg π (pts K 3))

/-- `π(Φ_t(sl)) ⊆ Q₀` (Fable §5.2, step 2, with building block 2). -/
theorem map_phi_mem_Q0 (π : Matrix (Fin 3) (Fin m) K →ₗ[K] Q) (t : Fin r)
    (ω : Matrix (Fin 3) (Fin 3) K) (h : trace ω = 0) : π (phi alg t ω) ∈ Q0 alg π := by
  have hle : Submodule.span K (gens K) ≤ (Q0 alg π).comap (π ∘ₗ phi alg t) := by
    rw [Submodule.span_le]
    rintro x ⟨k, v, hv, rfl⟩
    have hmem : π (phi alg t (vecMulVec (pts K k) v)) ∈
        Submodule.span K (pointSet alg π (pts K k)) :=
      Submodule.subset_span ⟨t, v, hv, rfl⟩
    show π (phi alg t (vecMulVec (pts K k) v)) ∈ Q0 alg π
    fin_cases k
    · exact Submodule.mem_sup_left (Submodule.mem_sup_left (Submodule.mem_sup_left hmem))
    · exact Submodule.mem_sup_left (Submodule.mem_sup_left (Submodule.mem_sup_right hmem))
    · exact Submodule.mem_sup_left (Submodule.mem_sup_right hmem)
    · exact Submodule.mem_sup_right hmem
  exact hle (mem_span_gens_of_trace_eq_zero ω h)

/-- **Trace factorisation (Fable §5.2, step 3).** Modulo `Q₀`, `π ∘ Φ_t` factors through the
trace: `[π Φ_t(ω)] = tr(ω) · z_t` with `z_t = [π Φ_t(e₀* ⊗ e₀)]`. -/
theorem mkQ_phi (π : Matrix (Fin 3) (Fin m) K →ₗ[K] Q) (t : Fin r)
    (ω : Matrix (Fin 3) (Fin 3) K) :
    (Q0 alg π).mkQ (π (phi alg t ω)) = trace ω • (Q0 alg π).mkQ (π (phi alg t ω₀)) := by
  have h := map_phi_mem_Q0 alg π t (ω - trace ω • ω₀) (by
    rw [trace_sub, trace_smul, trace_ω₀, smul_eq_mul, mul_one, sub_self])
  rw [← map_smul, ← map_smul, ← map_smul]
  rw [← sub_eq_zero, ← map_sub, ← map_sub, ← map_sub, Submodule.mkQ_apply,
    Submodule.Quotient.mk_eq_zero]
  exact h

/-- **Building block 3.** For a decomposition of `⟨3,3,m⟩` over `K` and a linear map `π` on
`(X_K ⊗ Y_K)*`: if for each of the four points `p'` of `pts` the classes `π(L_t(p') ⊗ B_t(v))`,
`p' v = 0`, span a space of dimension `≤ 2 t₀`, then `dim im π ≤ 8 t₀ + ⌊m/3⌋`
(Fable §5.2, steps 2 to 4). -/
theorem finrank_range_le [FiniteDimensional K Q] (π : Matrix (Fin 3) (Fin m) K →ₗ[K] Q)
    (t₀ : ℕ)
    (h : ∀ k : Fin 4, finrank K (Submodule.span K (pointSet alg π (pts K k))) ≤ 2 * t₀) :
    finrank K (LinearMap.range π) ≤ 8 * t₀ + m / 3 := by
  classical
  set Q₀ := Q0 alg π with hQ₀
  -- `dim Q₀ ≤ 8 t₀`
  have hQ₀le : finrank K Q₀ ≤ 8 * t₀ := by
    have h1 := Submodule.finrank_add_le_finrank_add_finrank
      (Submodule.span K (pointSet alg π (pts K 0)) ⊔ Submodule.span K (pointSet alg π (pts K 1)) ⊔
        Submodule.span K (pointSet alg π (pts K 2))) (Submodule.span K (pointSet alg π (pts K 3)))
    have h2 := Submodule.finrank_add_le_finrank_add_finrank
      (Submodule.span K (pointSet alg π (pts K 0)) ⊔ Submodule.span K (pointSet alg π (pts K 1)))
      (Submodule.span K (pointSet alg π (pts K 2)))
    have h3 := Submodule.finrank_add_le_finrank_add_finrank
      (Submodule.span K (pointSet alg π (pts K 0))) (Submodule.span K (pointSet alg π (pts K 1)))
    have := h 0; have := h 1; have := h 2; have := h 3
    rw [hQ₀, Q0]
    omega
  -- a basis of `span {z_t}` among the `z_t`
  set w : Fin r → Q := fun t => π (phi alg t ω₀) with hw
  set z : Fin r → Q ⧸ Q₀ := fun t => Q₀.mkQ (w t) with hz
  obtain ⟨κ', a, ha, hsp, hli⟩ := exists_linearIndependent' K z
  have : Finite κ' := Finite.of_injective a ha
  have := Fintype.ofFinite κ'
  have hcard : 3 * Fintype.card κ' ≤ m :=
    three_mul_card_le alg π Q₀ (fun t ω => mkQ_phi alg π t ω) a hli
  -- every `w_t` lies in `Q₀ ⊔ span {w_{a s}}`
  set M := Q₀ ⊔ Submodule.span K (Set.range (w ∘ a)) with hM
  have hwM : ∀ t, w t ∈ M := by
    intro t
    have hzt : z t ∈ Submodule.span K (Set.range (z ∘ a)) := by
      rw [hsp]; exact Submodule.subset_span ⟨t, rfl⟩
    have hmap : Submodule.span K (Set.range (z ∘ a)) =
        (Submodule.span K (Set.range (w ∘ a))).map Q₀.mkQ := by
      rw [Submodule.map_span, ← Set.range_comp]
      rfl
    rw [hmap] at hzt
    obtain ⟨x, hx, hxz⟩ := hzt
    have hdiff : w t - x ∈ Q₀ := by
      rw [← Submodule.Quotient.mk_eq_zero, Submodule.Quotient.mk_sub]
      have : (Submodule.Quotient.mk x : Q ⧸ Q₀) = Submodule.Quotient.mk (w t) := hxz
      rw [this, sub_self]
    have : w t = (w t - x) + x := by abel
    rw [this]
    exact Submodule.add_mem_sup hdiff hx
  -- `im π ⊆ M`, by the Brent equations
  have hrange : LinearMap.range π ≤ M := by
    rintro q ⟨E, rfl⟩
    rw [matrix_eq_sum_single E, map_sum]
    refine Submodule.sum_mem _ fun i _ => ?_
    rw [map_sum]
    refine Submodule.sum_mem _ fun y _ => ?_
    have hb := brent alg ω₀ i y
    rw [trace_ω₀, one_smul] at hb
    have hsingle : single i y (E i y) = E i y • single i y (1 : K) := by
      rw [smul_single, smul_eq_mul, mul_one]
    rw [hsingle, ← hb, Finset.smul_sum, map_sum]
    refine Submodule.sum_mem _ fun t _ => ?_
    rw [smul_smul, map_smul]
    exact Submodule.smul_mem _ _ (hwM t)
  have hMle : finrank K M ≤ finrank K Q₀ + Fintype.card κ' := by
    refine (Submodule.finrank_add_le_finrank_add_finrank _ _).trans ?_
    have := finrank_range_le_card (R := K) (w ∘ a)
    rw [Set.finrank] at this
    omega
  have hdiv : Fintype.card κ' ≤ m / 3 := by
    rw [Nat.le_div_iff_mul_le (by norm_num)]; omega
  have := Submodule.finrank_mono hrange
  omega

/-- **(B) with the four points as hypothesis.** `3m ≤ dim S₀ + 8 t₀ + ⌊m/3⌋` for `S₀ = ker π`,
i.e. `3m − dim S₀ ≤ 8 t₀ + ⌊m/3⌋`. -/
theorem lemmaB_points [FiniteDimensional K Q] (π : Matrix (Fin 3) (Fin m) K →ₗ[K] Q) (t₀ : ℕ)
    (h : ∀ k : Fin 4, finrank K (Submodule.span K (pointSet alg π (pts K k))) ≤ 2 * t₀) :
    3 * m ≤ finrank K (LinearMap.ker π) + 8 * t₀ + m / 3 := by
  have h1 := LinearMap.finrank_range_add_finrank_ker π
  have h2 := finrank_range_le alg π t₀ h
  rw [Module.finrank_matrix, Fintype.card_fin, Fintype.card_fin, Module.finrank_self, mul_one] at h1
  omega

end Decomposition

/-! ## 4. Lemma B: the rows at a point and the specialisation -/

section Generic

variable {K : Type u} [Field K] {m r : ℕ} (alg : BilinearAlgorithm K 3 3 m r)

/-- `τ_j = e_{j+1} − p_{j+1} e₀` (`j = 0, 1`), a basis of `p^⊥` when `p₀ = 1`. -/
def tau {R : Type*} [CommRing R] (P : Fin 3 → R) (j : Fin 2) : Fin 3 → R :=
  fun b => (if b = j.succ then 1 else 0) - (if b = 0 then P j.succ else 0)

/-- The rows at a `K`-point `p`: row `t` is `([π(L_t(p) ⊗ B_t(τ₁))], [π(L_t(p) ⊗ B_t(τ₂))])`,
an element of `(K^N)²`, written as a function on `Fin 2 × Fin N`. -/
def evMat {N : ℕ} (π : Matrix (Fin 3) (Fin m) K →ₗ[K] (Fin N → K)) (p : Fin 3 → K) :
    Matrix (Fin r) (Fin 2 × Fin N) K :=
  Matrix.of fun t jk => π (phi alg t (vecMulVec p (tau p jk.1))) jk.2

/-- The same rows at a point `P` with coordinates in a `K`-algebra `R` (Fable §5.2, step 1:
for `R = K[z₁, z₂]` and `P = (1, z₁, z₂)` the matrix with entries in `K[z₁, z₂]`). -/
def genMat {R : Type*} [CommRing R] [Algebra K R] {N : ℕ}
    (π : Matrix (Fin 3) (Fin m) K →ₗ[K] (Fin N → K)) (P : Fin 3 → R) :
    Matrix (Fin r) (Fin 2 × Fin N) R :=
  Matrix.of fun t jk => ∑ a, ∑ b, P a * tau P jk.1 b *
    algebraMap K R (π (phi alg t (single a b 1)) jk.2)

theorem linearMap_eq_sum_single {V : Type*} [AddCommGroup V] [Module K V]
    (f : Matrix (Fin 3) (Fin 3) K →ₗ[K] V) (ω : Matrix (Fin 3) (Fin 3) K) :
    f ω = ∑ a, ∑ b, ω a b • f (single a b 1) := by
  conv_lhs => rw [matrix_eq_sum_single ω]
  simp only [map_sum]
  refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
  rw [← map_smul, smul_single, smul_eq_mul, mul_one]

/-- Evaluating the rows over `R` at a `K`-point of `R` gives the rows at the image point. -/
theorem genMat_map {R : Type*} [CommRing R] [Algebra K R] {N : ℕ}
    (π : Matrix (Fin 3) (Fin m) K →ₗ[K] (Fin N → K)) (P : Fin 3 → R) (φ : R →ₐ[K] K) :
    (genMat alg π P).map φ = evMat alg π (fun i => φ (P i)) := by
  ext t ⟨j, k⟩
  have hτ : ∀ b, φ (tau P j b) = tau (fun i => φ (P i)) j b := by
    intro b
    simp only [tau, map_sub]
    split_ifs <;> simp
  simp only [genMat, evMat, Matrix.map_apply, Matrix.of_apply, map_sum, map_mul,
    AlgHom.commutes, hτ]
  have := linearMap_eq_sum_single (π ∘ₗ phi alg t)
    (vecMulVec (fun i => φ (P i)) (tau (fun i => φ (P i)) j))
  simp only [LinearMap.comp_apply] at this
  rw [this]
  simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, vecMulVec_apply,
    Algebra.algebraMap_self, RingHom.id_apply]

/-- **Fable §5.2, step 1, second half (Neon, check point 1, last item).** At a point `p` with
`p₀ = 1`, the classes `π(L_t(p) ⊗ B_t(v))`, `p v = 0`, span a space of dimension at most twice
the rank of the rows at `p`. -/
theorem finrank_span_pointSet_le {N : ℕ} (π : Matrix (Fin 3) (Fin m) K →ₗ[K] (Fin N → K))
    (p : Fin 3 → K) (hp : p 0 = 1) :
    finrank K (Submodule.span K (pointSet alg π p)) ≤ 2 * (evMat alg π p).rank := by
  set W := Submodule.span K (Set.range (evMat alg π p).row) with hW
  let pr : Fin 2 → (Fin 2 × Fin N → K) →ₗ[K] (Fin N → K) :=
    fun j => LinearMap.funLeft K K (fun k => (j, k))
  have hpr : ∀ t j, pr j ((evMat alg π p).row t) = π (phi alg t (vecMulVec p (tau p j))) := by
    intro t j
    rfl
  have hle : Submodule.span K (pointSet alg π p) ≤ W.map (pr 0) ⊔ W.map (pr 1) := by
    rw [Submodule.span_le]
    rintro q ⟨t, v, hv, rfl⟩
    have hdec : vecMulVec p v = v 1 • vecMulVec p (tau p 0) + v 2 • vecMulVec p (tau p 1) := by
      have hv' : v 0 = -(p 1 * v 1) - p 2 * v 2 := by
        have : p 0 * v 0 + p 1 * v 1 + p 2 * v 2 = 0 := by
          simpa [dotProduct, Fin.sum_univ_three] using hv
        rw [hp, one_mul] at this
        linear_combination this
      ext a b
      fin_cases b <;> simp [vecMulVec_apply, tau, hv'] <;> ring
    rw [SetLike.mem_coe, hdec, map_add, map_smul, map_smul, map_add, map_smul, map_smul,
      ← hpr, ← hpr]
    refine Submodule.add_mem _ (Submodule.mem_sup_left ?_) (Submodule.mem_sup_right ?_)
    · exact Submodule.smul_mem _ _ (Submodule.mem_map_of_mem (Submodule.subset_span ⟨t, rfl⟩))
    · exact Submodule.smul_mem _ _ (Submodule.mem_map_of_mem (Submodule.subset_span ⟨t, rfl⟩))
  have h1 := Submodule.finrank_mono hle
  have h2 := Submodule.finrank_add_le_finrank_add_finrank (W.map (pr 0)) (W.map (pr 1))
  have h3 := Submodule.finrank_map_le (pr 0) W
  have h4 := Submodule.finrank_map_le (pr 1) W
  have h5 : finrank K W = (evMat alg π p).rank := (rank_eq_finrank_span_row _).symm
  omega

/-- **Lemma B (Fable §5.2), abstract form.** Let `alg` be a decomposition of `⟨3,3,m⟩` over
`K`, `π : (X_K ⊗ Y_K)* → K^N` linear with kernel `S₀`, `R` a commutative `K`-algebra with an
injective ring map into a field `F`, and `P ∈ R³` a point such that each of the four points
`(1,0,0), (1,1,0), (1,0,1), (1,1,1)` is the image of `P` under a `K`-algebra map `R → K`.
If the rows `([π(L_t(P) ⊗ B_t(τ₁))], [π(L_t(P) ⊗ B_t(τ₂))])` have rank `≤ t₀` over `F`, then
`3m ≤ dim S₀ + 8 t₀ + ⌊m/3⌋`, i.e. (B) `3m − dim S₀ ≤ 8 t₀ + ⌊m/3⌋`. -/
theorem lemmaB {R : Type*} [CommRing R] [Algebra K R] {F : Type*} [Field F] (ιF : R →+* F)
    (hι : Function.Injective ιF) {N : ℕ} (π : Matrix (Fin 3) (Fin m) K →ₗ[K] (Fin N → K))
    (P : Fin 3 → R) (t₀ : ℕ) (hpts : ∀ k : Fin 4, ∃ φ : R →ₐ[K] K, ∀ i, φ (P i) = pts K k i)
    (hgen : ((genMat alg π P).map ιF).rank ≤ t₀) :
    3 * m ≤ finrank K (LinearMap.ker π) + 8 * t₀ + m / 3 := by
  refine lemmaB_points alg π t₀ fun k => ?_
  obtain ⟨φ, hφ⟩ := hpts k
  have hP : (fun i => φ (P i)) = pts K k := funext hφ
  have hrank : (evMat alg π (pts K k)).rank ≤ t₀ := by
    rw [← hP, ← genMat_map]
    exact rank_map_le_of_injective ιF hι φ.toRingHom (genMat alg π P) hgen
  have h0 : pts K k 0 = 1 := by fin_cases k <;> rfl
  have := finrank_span_pointSet_le alg π (pts K k) h0
  omega

/-- The generic point `(1, z₁, z₂)` of the chart `p₀ ≠ 0` in `K[z₁, z₂]`. -/
noncomputable def Pgen (K : Type u) [Field K] : Fin 3 → MvPolynomial (Fin 2) K :=
  ![1, MvPolynomial.X 0, MvPolynomial.X 1]

/-- **Lemma B over `K[z₁, z₂]`.** If the rows at `(1, z₁, z₂)` have rank `≤ t₀` over
`K(z₁, z₂)`, then (B) `3m − dim S₀ ≤ 8 t₀ + ⌊m/3⌋` with `S₀ = ker π`. -/
theorem lemmaB_mvPolynomial {N : ℕ} (π : Matrix (Fin 3) (Fin m) K →ₗ[K] (Fin N → K)) (t₀ : ℕ)
    (hgen : ((genMat alg π (Pgen K)).map
      (algebraMap (MvPolynomial (Fin 2) K) (FractionRing (MvPolynomial (Fin 2) K)))).rank ≤ t₀) :
    3 * m ≤ finrank K (LinearMap.ker π) + 8 * t₀ + m / 3 := by
  refine lemmaB alg _ (IsFractionRing.injective _ _) π (Pgen K) t₀ (fun k => ?_) hgen
  refine ⟨MvPolynomial.aeval ![pts K k 1, pts K k 2], fun i => ?_⟩
  fin_cases k <;> fin_cases i <;> simp [Pgen, pts]

end Generic

end ThreeThreeLemmaB
end YangBounds
