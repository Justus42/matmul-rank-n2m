module

public import MatMulRank.Definitions
public import Mathlib.Data.Matrix.Basis
public import Mathlib.LinearAlgebra.Finsupp.LinearCombination
public import Mathlib.LinearAlgebra.Dimension.Constructions
public import Mathlib.LinearAlgebra.Dimension.RankNullity
public import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
public import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Kernel terms and the completion theorem (Fable's Satz A)

This file formalises §1 and §2 of `erkundung/steigung-fuenf/pappus/claude/fable-kernsatz.md`.

* `pair X Y = ∑ i j, X i j * Y i j` is the entry-wise pairing.
* `nonempty_of_span`: if the bilinear functions `(A, B) ↦ pair Y (A * B)` lie in the span of
  `r` products of a linear form in `A` and a linear form in `B`, for `Y` running through a
  spanning family of the matrix space, then there is a bilinear algorithm of length `r`.
* `KernTerm`: a kernel term `(g, h, ρ, s)`, with `Q = g ρᵀ` and the three corner matrices
  `W 0 = g sᵀ`, `W 1 = h ρᵀ`, `W 2 = (g + h) (ρ - s)ᵀ`.
* `satzA`: Fable's Satz A (completion). The basis condition (A1) is only needed in the weaker
  form "the `Q t` and the `X j` span the matrix space".
* `satzA_basis`: Satz A with the basis condition (A1) as in the source: length `2 n m - ℓ`.
* `satzA'`: for arbitrary kernel terms, `R(⟨n,2,m⟩) ≤ ℓ + 2 (∑ₖ dim Pₖ + n m - dim U)`.
* `satzA'_direct`: Folgerung A′ in dimension form: if `dim U = ℓ + ∑ₖ dim Pₖ` (this is
  (Z1) together with (Z2)), then `R(⟨n,2,m⟩) ≤ 2 n m - ℓ`; for `n = 3` this is `6 m - ℓ`.

Colours are `0, 1, 2` here (`1, 2, 3` in the source).
-/

namespace MatMulRank.Kernsatz

open Matrix Module Submodule

variable {K : Type*} [Field K]

/-! ## Bilinear algorithms from families -/

/-- A bilinear algorithm indexed by an arbitrary finite type gives one indexed by `Fin r`. -/
theorem nonempty_of_family {n l m : ℕ} {ι : Type*} [Fintype ι]
    (α : ι → Matrix (Fin n) (Fin l) K →ₗ[K] K) (β : ι → Matrix (Fin l) (Fin m) K →ₗ[K] K)
    (W : ι → Matrix (Fin n) (Fin m) K)
    (h : ∀ A B, A * B = ∑ i, (α i A * β i B) • W i) :
    Nonempty (BilinearAlgorithm K n l m (Fintype.card ι)) := by
  let e := Fintype.equivFin ι
  exact ⟨{ alpha := fun k => α (e.symm k)
           beta := fun k => β (e.symm k)
           coeff := fun k => W (e.symm k)
           correct := fun A B => by
             rw [h A B]
             exact (Equiv.sum_comp e.symm (fun i => (α i A * β i B) • W i)).symm }⟩

theorem tensorRank_le_of_nonempty {n l m r : ℕ} (h : Nonempty (BilinearAlgorithm K n l m r)) :
    tensorRank K n l m ≤ r :=
  Nat.sInf_le h

/-! ## The pairing -/

/-- The entry-wise pairing `⟨X, Y⟩ = ∑ i j, X i j * Y i j`. -/
def pair {a b : ℕ} (X Y : Matrix (Fin a) (Fin b) K) : K := ∑ i, ∑ j, X i j * Y i j

/-- `Y ↦ ⟨U, Y⟩` as a linear form. -/
def pairL {a b : ℕ} (U : Matrix (Fin a) (Fin b) K) : Matrix (Fin a) (Fin b) K →ₗ[K] K where
  toFun Y := pair U Y
  map_add' X Y := by simp [pair, mul_add, Finset.sum_add_distrib]
  map_smul' c X := by simp [pair, Finset.mul_sum, mul_left_comm]

@[simp] theorem pairL_apply {a b : ℕ} (U Y : Matrix (Fin a) (Fin b) K) : pairL U Y = pair U Y :=
  rfl

theorem pair_add_left {a b : ℕ} (X X' Y : Matrix (Fin a) (Fin b) K) :
    pair (X + X') Y = pair X Y + pair X' Y := by
  simp [pair, add_mul, Finset.sum_add_distrib]

theorem pair_smul_left {a b : ℕ} (c : K) (X Y : Matrix (Fin a) (Fin b) K) :
    pair (c • X) Y = c * pair X Y := by
  simp [pair, Finset.mul_sum, mul_assoc]

theorem pair_single {a b : ℕ} (i : Fin a) (j : Fin b) (C : Matrix (Fin a) (Fin b) K) :
    pair (single i j 1) C = C i j := by
  simp [pair, single_apply, ite_and]

/-- `⟨a bᵀ, C⟩ = a ⬝ᵥ C b`. -/
theorem pair_vecMulVec {a b : ℕ} (u : Fin a → K) (v : Fin b → K) (C : Matrix (Fin a) (Fin b) K) :
    pair (vecMulVec u v) C = u ⬝ᵥ C *ᵥ v := by
  simp only [pair, vecMulVec_apply, dotProduct, mulVec, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  ring

/-- A left factor: `⟨a uᵀ, A⟩ = (a A) ⬝ᵥ u`. -/
theorem pairA {n l : ℕ} (a : Fin n → K) (u : Fin l → K) (A : Matrix (Fin n) (Fin l) K) :
    pair (vecMulVec a u) A = vecMul a A ⬝ᵥ u := by
  rw [pair_vecMulVec, dotProduct_mulVec a A u]

/-- `⟨a bᵀ, A M B⟩` for a rank-one middle matrix `M = u vᵀ` is a product of two forms. -/
theorem pair_vecMulVec_mid {n l m : ℕ} (a : Fin n → K) (b : Fin m → K) (u v : Fin l → K)
    (A : Matrix (Fin n) (Fin l) K) (B : Matrix (Fin l) (Fin m) K) :
    pair (vecMulVec a b) (A * vecMulVec u v * B) = (vecMul a A ⬝ᵥ u) * (v ⬝ᵥ B *ᵥ b) := by
  rw [pair_vecMulVec, ← mulVec_mulVec, ← mulVec_mulVec, vecMulVec_mulVec, op_smul_eq_smul,
    mulVec_smul, dotProduct_smul, dotProduct_mulVec a A u, smul_eq_mul, mul_comm]

theorem pair_vecMulVec_mul {n l m : ℕ} (a : Fin n → K) (b : Fin m → K)
    (A : Matrix (Fin n) (Fin l) K) (B : Matrix (Fin l) (Fin m) K) :
    pair (vecMulVec a b) (A * B) = vecMul a A ⬝ᵥ B *ᵥ b := by
  rw [pair_vecMulVec, ← mulVec_mulVec, dotProduct_mulVec a A]

/-! ## The span criterion -/

/-- The bilinear function `(A, B) ↦ ⟨Y, A M B⟩`, linear in `Y`. For `M = 1` this is
`(A, B) ↦ ⟨Y, A B⟩`. -/
def midForm {n l m : ℕ} (M : Matrix (Fin l) (Fin l) K) :
    Matrix (Fin n) (Fin m) K →ₗ[K] (Matrix (Fin n) (Fin l) K × Matrix (Fin l) (Fin m) K → K) where
  toFun Y AB := pair Y (AB.1 * M * AB.2)
  map_add' X Y := by funext AB; simp [pair_add_left]
  map_smul' c X := by funext AB; simp [pair_smul_left]

@[simp] theorem midForm_apply {n l m : ℕ} (M : Matrix (Fin l) (Fin l) K)
    (Y : Matrix (Fin n) (Fin m) K) (AB : Matrix (Fin n) (Fin l) K × Matrix (Fin l) (Fin m) K) :
    midForm M Y AB = pair Y (AB.1 * M * AB.2) := rfl

/-- The product function of a pair of linear forms. -/
def prodFun {n l m : ℕ} (α : Matrix (Fin n) (Fin l) K →ₗ[K] K)
    (β : Matrix (Fin l) (Fin m) K →ₗ[K] K) :
    Matrix (Fin n) (Fin l) K × Matrix (Fin l) (Fin m) K → K :=
  fun AB => α AB.1 * β AB.2

/-- **Span criterion.** If the matrices `Y κ` span the space of `n × m` matrices and every
`(A, B) ↦ ⟨Y κ, A B⟩` lies in the span of the products `α i A * β i B`, then there is a
bilinear algorithm with these products. -/
theorem nonempty_of_span {n l m : ℕ} {ι κ : Type*} [Fintype ι]
    (α : ι → Matrix (Fin n) (Fin l) K →ₗ[K] K) (β : ι → Matrix (Fin l) (Fin m) K →ₗ[K] K)
    (Y : κ → Matrix (Fin n) (Fin m) K) (hY : span K (Set.range Y) = ⊤)
    (h : ∀ k, midForm 1 (Y k) ∈ span K (Set.range fun i => prodFun (α i) (β i))) :
    Nonempty (BilinearAlgorithm K n l m (Fintype.card ι)) := by
  have hle : span K (Set.range Y) ≤ (span K (Set.range fun i => prodFun (α i) (β i))).comap
      (midForm 1) := span_le.2 (by rintro _ ⟨k, rfl⟩; exact h k)
  have hall : ∀ Z, midForm 1 Z ∈ span K (Set.range fun i => prodFun (α i) (β i)) := by
    intro Z
    exact hle (hY ▸ mem_top)
  choose c hc using fun rc : Fin n × Fin m =>
    (mem_span_range_iff_exists_fun K).1 (hall (single rc.1 rc.2 1))
  refine nonempty_of_family α β (fun i => Matrix.of fun r q => c (r, q) i) ?_
  intro A B
  ext r q
  have e := congrFun (hc (r, q)) (A, B)
  simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, prodFun, midForm_apply,
    Matrix.mul_one, pair_single] at e
  rw [← e, Matrix.sum_apply]
  refine Finset.sum_congr rfl fun i _ => ?_
  simp [mul_comm]

/-! ## Kernel terms -/

/-- A kernel term `(g, h, ρ, s)` with `g, h ∈ Kⁿ` and `ρ, s ∈ Kᵐ`. -/
structure KernTerm (K : Type*) [Field K] (n m : ℕ) where
  g : Fin n → K
  h : Fin n → K
  ρ : Fin m → K
  s : Fin m → K

namespace KernTerm

variable {n m : ℕ}

/-- The corners `p₀ = g`, `p₁ = h`, `p₂ = g + h`. -/
def corner (τ : KernTerm K n m) : Fin 3 → Fin n → K := ![τ.g, τ.h, τ.g + τ.h]

/-- The vectors belonging to the corners: `s`, `ρ`, `ρ - s`. -/
def vec (τ : KernTerm K n m) : Fin 3 → Fin m → K := ![τ.s, τ.ρ, τ.ρ - τ.s]

/-- `Q = g ρᵀ`. -/
def Q (τ : KernTerm K n m) : Matrix (Fin n) (Fin m) K := vecMulVec τ.g τ.ρ

/-- The corner matrices `W 0 = g sᵀ`, `W 1 = h ρᵀ`, `W 2 = (g + h) (ρ - s)ᵀ`. -/
def W (τ : KernTerm K n m) (k : Fin 3) : Matrix (Fin n) (Fin m) K :=
  vecMulVec (τ.corner k) (τ.vec k)

/-- The left factor of the kernel product: `A ↦ g ⬝ (column 0 of A) + h ⬝ (column 1 of A)`. -/
def prodU (τ : KernTerm K n m) : Matrix (Fin n) (Fin 2) K :=
  vecMulVec τ.g ![1, 0] + vecMulVec τ.h ![0, 1]

/-- The right factor of the kernel product: `B ↦ (row 0 of B) ⬝ ρ + (row 1 of B) ⬝ s`. -/
def prodV (τ : KernTerm K n m) : Matrix (Fin 2) (Fin m) K :=
  vecMulVec ![1, 0] τ.ρ + vecMulVec ![0, 1] τ.s

end KernTerm

/-! ## The colour table of §1 -/

/-- Left vectors `u` of `σᵏ`. -/
def sigU : Fin 3 → Fin 2 → K := ![![1, 0], ![1, -1], ![1, 0]]
/-- Right vectors `v` of `σᵏ`. -/
def sigV : Fin 3 → Fin 2 → K := ![![1, 1], ![1, 0], ![1, 0]]
/-- Left vectors `u` of `τᵏ`. -/
def tauU : Fin 3 → Fin 2 → K := ![![-1, 1], ![0, 1], ![0, 1]]
/-- Right vectors `v` of `τᵏ`. -/
def tauV : Fin 3 → Fin 2 → K := ![![0, 1], ![1, 1], ![0, 1]]

/-- The linear form `τᵏ` on `n × m` matrices (for fixed `A`, `B`): `X ↦ ⟨X, A (u vᵀ) B⟩`. -/
def tauForm {n m : ℕ} (k : Fin 3) : Matrix (Fin n) (Fin m) K →ₗ[K]
    (Matrix (Fin n) (Fin 2) K × Matrix (Fin 2) (Fin m) K → K) :=
  midForm (vecMulVec (tauU k) (tauV k))

/-- Equation (1)–(2) with the table: `⟨a bᵀ, A B⟩ = σᵏ + τᵏ`, both products. -/
theorem pair_mul_eq_sig_add_tau {n m : ℕ} (k : Fin 3) (a : Fin n → K) (b : Fin m → K)
    (A : Matrix (Fin n) (Fin 2) K) (B : Matrix (Fin 2) (Fin m) K) :
    pair (vecMulVec a b) (A * B) =
      pair (vecMulVec a (sigU k)) A * pair (vecMulVec (sigV k) b) B +
      pair (vecMulVec a (tauU k)) A * pair (vecMulVec (tauV k) b) B := by
  rw [pair_vecMulVec_mul, pairA a (sigU k), pairA a (tauU k), pair_vecMulVec (sigV k),
    pair_vecMulVec (tauV k)]
  generalize vecMul a A = x
  generalize B *ᵥ b = y
  fin_cases k <;>
    simp [sigU, sigV, tauU, tauV, dotProduct, Fin.sum_univ_two] <;> ring

/-- The value of `τᵏ` at a rank-one matrix is the product of the table. -/
theorem tauForm_vecMulVec {n m : ℕ} (k : Fin 3) (a : Fin n → K) (b : Fin m → K)
    (AB : Matrix (Fin n) (Fin 2) K × Matrix (Fin 2) (Fin m) K) :
    tauForm k (vecMulVec a b) AB =
      pair (vecMulVec a (tauU k)) AB.1 * pair (vecMulVec (tauV k) b) AB.2 := by
  rw [tauForm, midForm_apply, pair_vecMulVec_mid, pairA, pair_vecMulVec (tauV k)]

theorem tauForm_vecMulVec' {n m : ℕ} (k : Fin 3) (a : Fin n → K) (b : Fin m → K)
    (AB : Matrix (Fin n) (Fin 2) K × Matrix (Fin 2) (Fin m) K) :
    tauForm k (vecMulVec a b) AB = (vecMul a AB.1 ⬝ᵥ tauU k) * (tauV k ⬝ᵥ AB.2 *ᵥ b) := by
  rw [tauForm, midForm_apply, pair_vecMulVec_mid]

/-- Equation (3): `π = ⟨Q, AB⟩ - τ⁰(W⁰) + τ¹(W¹) - τ²(W²)`. -/
theorem kern_prod {n m : ℕ} (τ : KernTerm K n m)
    (AB : Matrix (Fin n) (Fin 2) K × Matrix (Fin 2) (Fin m) K) :
    pair τ.prodU AB.1 * pair τ.prodV AB.2 =
      midForm 1 τ.Q AB - tauForm 0 (τ.W 0) AB + tauForm 1 (τ.W 1) AB -
        tauForm 2 (τ.W 2) AB := by
  obtain ⟨A, B⟩ := AB
  simp only [KernTerm.W, tauForm_vecMulVec', midForm_apply, Matrix.mul_one, KernTerm.Q,
    pair_vecMulVec_mul, KernTerm.prodU, KernTerm.prodV, pair_add_left]
  rw [pairA τ.g, pairA τ.h, pair_vecMulVec _ τ.ρ, pair_vecMulVec _ τ.s]
  simp only [KernTerm.corner, KernTerm.vec, Fin.isValue, Matrix.cons_val_zero,
    Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons]
  rw [add_vecMul, mulVec_sub]
  generalize vecMul τ.g A = x
  generalize vecMul τ.h A = x'
  generalize B *ᵥ τ.ρ = y
  generalize B *ᵥ τ.s = y'
  simp [tauU, tauV, dotProduct, Fin.sum_univ_two]
  ring

/-! ## Satz A -/

section SatzA

variable {n m : ℕ} {T J : Type*} [Fintype T] [Fintype J]

/-- The left linear forms of the algorithm of Satz A: `π t`, `σ j`, `τ j`. -/
def algAlpha (τ : T → KernTerm K n m) (a : J → Fin n → K) (col : J → Fin 3) :
    T ⊕ (J ⊕ J) → Matrix (Fin n) (Fin 2) K →ₗ[K] K
  | .inl t => pairL (τ t).prodU
  | .inr (.inl j) => pairL (vecMulVec (a j) (sigU (col j)))
  | .inr (.inr j) => pairL (vecMulVec (a j) (tauU (col j)))

/-- The right linear forms of the algorithm of Satz A. -/
def algBeta (τ : T → KernTerm K n m) (b : J → Fin m → K) (col : J → Fin 3) :
    T ⊕ (J ⊕ J) → Matrix (Fin 2) (Fin m) K →ₗ[K] K
  | .inl t => pairL (τ t).prodV
  | .inr (.inl j) => pairL (vecMulVec (sigV (col j)) (b j))
  | .inr (.inr j) => pairL (vecMulVec (tauV (col j)) (b j))

/-- **Satz A (completion).** Let `τ t` (`t ∈ T`) be kernel terms and `X j = a j (b j)ᵀ`
(`j ∈ J`) rank-one matrices with colours `col j`. Assume

* (A1) the matrices `Q t` and `X j` together span the space of `n × m` matrices, and
* (A2) every corner matrix `W k t` lies in the span of the `X j` of colour `k`.

Then `⟨n, 2, m⟩` has a bilinear algorithm with `ℓ + 2 |J|` products, `ℓ = |T|`. -/
theorem satzA (τ : T → KernTerm K n m) (a : J → Fin n → K) (b : J → Fin m → K)
    (col : J → Fin 3)
    (hA1 : span K (Set.range (Sum.elim (fun t => (τ t).Q) fun j => vecMulVec (a j) (b j))) = ⊤)
    (hA2 : ∀ t k, (τ t).W k ∈
      span K (Set.range fun j : {j // col j = k} => vecMulVec (a j) (b j))) :
    Nonempty (BilinearAlgorithm K n 2 m (Fintype.card T + 2 * Fintype.card J)) := by
  have hcard : Fintype.card (T ⊕ (J ⊕ J)) = Fintype.card T + 2 * Fintype.card J := by
    simp [Fintype.card_sum, two_mul]
  rw [← hcard]
  set S := span K (Set.range fun i => prodFun (algAlpha τ a col i) (algBeta τ b col i))
  have mem : ∀ i, prodFun (algAlpha τ a col i) (algBeta τ b col i) ∈ S :=
    fun i => subset_span ⟨i, rfl⟩
  -- the forms `τᵏ` of the corner matrices lie in the span of the products
  have hW : ∀ t k, tauForm k ((τ t).W k) ∈ S := by
    intro t k
    have hle : span K (Set.range fun j : {j // col j = k} => vecMulVec (a j) (b j)) ≤
        S.comap (tauForm k) := by
      refine span_le.2 ?_
      rintro _ ⟨⟨j, hj⟩, rfl⟩
      have e : tauForm k (vecMulVec (a j) (b j)) =
          prodFun (algAlpha τ a col (.inr (.inr j))) (algBeta τ b col (.inr (.inr j))) := by
        funext AB
        simp [tauForm_vecMulVec, prodFun, algAlpha, algBeta, hj]
      rw [SetLike.mem_coe, mem_comap, e]
      exact mem _
    exact hle (hA2 t k)
  refine nonempty_of_span (algAlpha τ a col) (algBeta τ b col) _ hA1 ?_
  rintro (t | j)
  · -- `⟨Q t, AB⟩ = π t + τ⁰(W⁰) - τ¹(W¹) + τ²(W²)`
    have e : midForm 1 (τ t).Q =
        prodFun (algAlpha τ a col (.inl t)) (algBeta τ b col (.inl t)) +
          tauForm 0 ((τ t).W 0) - tauForm 1 ((τ t).W 1) + tauForm 2 ((τ t).W 2) := by
      funext AB
      simp only [Pi.add_apply, Pi.sub_apply, prodFun, algAlpha, algBeta, pairL_apply]
      rw [kern_prod]
      ring
    simp only [Sum.elim_inl]
    rw [e]
    exact add_mem (sub_mem (add_mem (mem _) (hW t 0)) (hW t 1)) (hW t 2)
  · -- `⟨X j, AB⟩ = σ j + τ j`
    have e : midForm 1 (vecMulVec (a j) (b j)) =
        prodFun (algAlpha τ a col (.inr (.inl j))) (algBeta τ b col (.inr (.inl j))) +
          prodFun (algAlpha τ a col (.inr (.inr j))) (algBeta τ b col (.inr (.inr j))) := by
      funext AB
      simp only [midForm_apply, Matrix.mul_one, Pi.add_apply, prodFun, algAlpha, algBeta,
        pairL_apply]
      exact pair_mul_eq_sig_add_tau (col j) (a j) (b j) AB.1 AB.2
    simp only [Sum.elim_inr]
    rw [e]
    exact add_mem (mem _) (mem _)

/-- **Satz A with the basis condition (A1) of the source.** If the `Q t` and `X j` form a
basis (linearly independent and spanning), the algorithm has `2 n m - ℓ` products; for `n = 3`
this is `6 m - ℓ`. -/
theorem satzA_basis (τ : T → KernTerm K n m) (a : J → Fin n → K) (b : J → Fin m → K)
    (col : J → Fin 3)
    (hli : LinearIndependent K (Sum.elim (fun t => (τ t).Q) fun j => vecMulVec (a j) (b j)))
    (hA1 : span K (Set.range (Sum.elim (fun t => (τ t).Q) fun j => vecMulVec (a j) (b j))) = ⊤)
    (hA2 : ∀ t k, (τ t).W k ∈
      span K (Set.range fun j : {j // col j = k} => vecMulVec (a j) (b j))) :
    Nonempty (BilinearAlgorithm K n 2 m (2 * n * m - Fintype.card T)) := by
  have hc := finrank_span_eq_card hli
  rw [hA1, finrank_top, finrank_matrix, Fintype.card_fin, Fintype.card_fin, finrank_self,
    mul_one, Fintype.card_sum] at hc
  have e : 2 * n * m - Fintype.card T = Fintype.card T + 2 * Fintype.card J := by
    rw [mul_assoc, hc]
    omega
  rw [e]
  exact satzA τ a b col hA1 hA2

/-! ## Folgerung A′ -/

/-- The images of the matrix units span every quotient of the matrix space. -/
theorem span_mkQ_single_eq_top (U : Submodule K (Matrix (Fin n) (Fin m) K)) :
    span K (Set.range fun rc : Fin n × Fin m => U.mkQ (single rc.1 rc.2 1)) = ⊤ := by
  rw [eq_top_iff]
  rintro x -
  obtain ⟨y, rfl⟩ := U.mkQ_surjective x
  rw [Matrix.matrix_eq_sum_single y, map_sum]
  refine sum_mem fun r _ => ?_
  rw [map_sum]
  refine sum_mem fun q _ => ?_
  have e : single r q (y r q) = y r q • single r q (1 : K) := by
    rw [smul_single, smul_eq_mul, mul_one]
  rw [e, map_smul]
  exact smul_mem _ _ (subset_span ⟨(r, q), rfl⟩)

/-- The corner space `Pₖ = span {W k t : t ∈ T}`. -/
def cornerSpace (τ : T → KernTerm K n m) (k : Fin 3) : Submodule K (Matrix (Fin n) (Fin m) K) :=
  span K (Set.range fun t => (τ t).W k)

/-- The space `U` spanned by all `Q t` and all `W k t`. -/
def termSpace (τ : T → KernTerm K n m) : Submodule K (Matrix (Fin n) (Fin m) K) :=
  span K (Set.range fun t => (τ t).Q) ⊔ ⨆ k, cornerSpace τ k

/-- **Folgerung A′, general count.** For arbitrary kernel terms,
`R(⟨n,2,m⟩) ≤ ℓ + 2 (dim P₀ + dim P₁ + dim P₂ + (n m - dim U))`. -/
theorem satzA' (τ : T → KernTerm K n m) :
    tensorRank K n 2 m ≤ Fintype.card T +
      2 * (∑ k, finrank K (cornerSpace τ k) + (n * m - finrank K (termSpace τ))) := by
  classical
  -- a basis of each corner space chosen among the `W k t`
  have hP : ∀ k : Fin 3, ∃ (κ : Type _) (f : κ → T), Function.Injective f ∧
      span K (Set.range ((fun t => (τ t).W k) ∘ f)) = cornerSpace τ k ∧
      LinearIndependent K ((fun t => (τ t).W k) ∘ f) :=
    fun k => exists_linearIndependent' K (fun t => (τ t).W k)
  choose κ f hfi hfs hfl using hP
  -- matrix units spanning the quotient by `U`
  set U := termSpace τ
  obtain ⟨μ, e, hei, hes, hel⟩ := exists_linearIndependent' K
    (fun rc : Fin n × Fin m => U.mkQ (single rc.1 rc.2 (1 : K)))
  have : ∀ k, Fintype (κ k) := fun k => Fintype.ofInjective _ (hfi k)
  have : Fintype μ := Fintype.ofInjective _ hei
  -- the family `X`
  let J' := (Σ k : Fin 3, κ k) ⊕ μ
  let a : J' → Fin n → K
    | .inl ⟨k, i⟩ => (τ (f k i)).corner k
    | .inr i => Pi.single (e i).1 1
  let b : J' → Fin m → K
    | .inl ⟨k, i⟩ => (τ (f k i)).vec k
    | .inr i => Pi.single (e i).2 1
  let col : J' → Fin 3
    | .inl ⟨k, _⟩ => k
    | .inr _ => 0
  have hXW : ∀ k i, vecMulVec (a (.inl ⟨k, i⟩)) (b (.inl ⟨k, i⟩)) = (τ (f k i)).W k :=
    fun k i => rfl
  have hXE : ∀ i, vecMulVec (a (.inr i)) (b (.inr i)) = single (e i).1 (e i).2 1 := by
    intro i
    ext r q
    simp only [a, b, vecMulVec_apply, single_apply, Pi.single_apply]
    by_cases h1 : r = (e i).1 <;> by_cases h2 : q = (e i).2 <;> simp [h1, h2, eq_comm]
  set Sp := span K (Set.range (Sum.elim (fun t => (τ t).Q)
    fun j => vecMulVec (a j) (b j)))
  -- (A2)
  have hA2 : ∀ t k, (τ t).W k ∈
      span K (Set.range fun j : {j // col j = k} => vecMulVec (a j) (b j)) := by
    intro t k
    have h1 : (τ t).W k ∈ cornerSpace τ k := subset_span ⟨t, rfl⟩
    rw [← hfs k] at h1
    refine span_mono ?_ h1
    rintro _ ⟨i, rfl⟩
    exact ⟨⟨.inl ⟨k, i⟩, rfl⟩, hXW k i⟩
  -- the corner spaces lie in `Sp`
  have hPle : ∀ k, cornerSpace τ k ≤ Sp := by
    intro k
    rw [← hfs k]
    refine span_mono ?_
    rintro _ ⟨i, rfl⟩
    exact ⟨.inr (.inl ⟨k, i⟩), hXW k i⟩
  have hUle : U ≤ Sp := by
    refine sup_le (span_mono ?_) (iSup_le hPle)
    rintro _ ⟨t, rfl⟩
    exact ⟨.inl t, rfl⟩
  -- (A1)
  have hA1 : Sp = ⊤ := by
    have hE : span K (Set.range fun i => single (e i).1 (e i).2 (1 : K)) ≤ Sp := by
      refine span_le.2 ?_
      rintro _ ⟨i, rfl⟩
      exact subset_span ⟨.inr (.inr i), hXE i⟩
    have htop : map U.mkQ (span K (Set.range fun i => single (e i).1 (e i).2 (1 : K))) = ⊤ := by
      rw [map_span, ← Set.range_comp]
      exact hes.trans (span_mkQ_single_eq_top U)
    rw [map_mkQ_eq_top] at htop
    exact eq_top_iff.2 (htop ▸ sup_le hUle hE)
  -- counting
  have hcκ : ∀ k, Fintype.card (κ k) = finrank K (cornerSpace τ k) := by
    intro k
    rw [← hfs k, finrank_span_eq_card (hfl k)]
  have hcμ : Fintype.card μ = n * m - finrank K U := by
    have h1 := finrank_span_eq_card hel
    have h2 := U.finrank_quotient_add_finrank
    rw [finrank_matrix, Fintype.card_fin, Fintype.card_fin, finrank_self, mul_one] at h2
    rw [hes, span_mkQ_single_eq_top, finrank_top] at h1
    omega
  have hJ : Fintype.card J' = ∑ k, finrank K (cornerSpace τ k) + (n * m - finrank K U) := by
    simp only [J', Fintype.card_sum, Fintype.card_sigma, hcκ, hcμ]
  rw [← hJ]
  exact tensorRank_le_of_nonempty (satzA τ a b col hA1 hA2)

/-- **Folgerung A′ in dimension form.** If `dim U = ℓ + dim P₀ + dim P₁ + dim P₂`, which is
(Z1) and (Z2) together, then `R(⟨n,2,m⟩) ≤ 2 n m - ℓ`. -/
theorem satzA'_direct (τ : T → KernTerm K n m)
    (hdim : finrank K (termSpace τ) = Fintype.card T + ∑ k, finrank K (cornerSpace τ k)) :
    tensorRank K n 2 m ≤ 2 * n * m - Fintype.card T := by
  have h1 := satzA' τ
  have h2 : finrank K (termSpace τ) ≤ n * m := by
    have := Submodule.finrank_le (termSpace τ)
    rwa [finrank_matrix, Fintype.card_fin, Fintype.card_fin, finrank_self, mul_one] at this
  have e : Fintype.card T +
      2 * (∑ k, finrank K (cornerSpace τ k) + (n * m - finrank K (termSpace τ))) =
      2 * n * m - Fintype.card T := by
    rw [mul_assoc]
    omega
  omega

/-- Folgerung A′ for `⟨3, 2, m⟩`: `R(⟨3,2,m⟩) ≤ 6 m - ℓ`. -/
theorem satzA'_direct_three {m : ℕ} (τ : T → KernTerm K 3 m)
    (hdim : finrank K (termSpace τ) = Fintype.card T + ∑ k, finrank K (cornerSpace τ k)) :
    tensorRank K 3 2 m ≤ 6 * m - Fintype.card T :=
  satzA'_direct τ hdim

end SatzA

end MatMulRank.Kernsatz

#print axioms MatMulRank.Kernsatz.nonempty_of_span
#print axioms MatMulRank.Kernsatz.kern_prod
#print axioms MatMulRank.Kernsatz.satzA
#print axioms MatMulRank.Kernsatz.satzA_basis
#print axioms MatMulRank.Kernsatz.satzA'
#print axioms MatMulRank.Kernsatz.satzA'_direct
#print axioms MatMulRank.Kernsatz.satzA'_direct_three
