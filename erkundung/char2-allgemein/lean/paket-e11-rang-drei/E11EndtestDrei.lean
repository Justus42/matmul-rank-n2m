module

public import YangBounds.E11EndtestZwei

@[expose] public section

/-! # E₁₁, the case `u ≤ 1`: Dot's lemma on primitive line normals (abstract core)

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source: `erkundung/char2-allgemein/chatgpt-e11-endtests-kurz.md` §3 (Dot), replacing the
two flat lists (651 and 1834 flats) of `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §6.

Setting of Dot §3.2. A raw binary frame is an ordered pair `(p, q)` of independent binary vectors
in `F₂³` (`42` of them), with raw generic left value `X = p + τ q` (`τ` transcendental over `F₂`),
augmented column `(1, X)` and binary normal `N = p × q`. The moment column is `N ⊗ (1, X)`.

Encoding. A binary vector in `F₂³` is a `3`-bit code `1, …, 7`; a frame is a pair of different
codes. A polynomial over `F₂` is the bit code of its coefficients; `bpE τ n` evaluates it at `τ`.
Sums are `xor`, products are carry-less products `clmul` (`bpE_xor`, `bpE_clmul`), and a
determinant of a matrix of bit codes (`detF`, row expansion) evaluates to the determinant of the
evaluated matrix (`detF_correct`, characteristic two). The only hypothesis on `τ` is
`∀ n ≠ 0, bpE τ n ≠ 0` (no nonzero binary polynomial vanishes at `τ`); it holds for
`τ = X` in `RatFunc k` (`bpE_X_ne_zero`).

Main results:

* `check3_ok` (finite, `decide`): for every two different frames `f₁, f₂` the binary cross product
  of `X(f₁)`, `X(f₂)` is nonzero, and the flat `{f : det(X(f₁), X(f₂), X(f)) = 0}` either has one
  common normal for all its frames (it is one of the seven Fano lines) or has linearly independent
  moment columns (certificate: a nonzero maximal minor, found by search). On the Fano lines every
  two and every three different frames have independent augmented columns.
* `sec3_core` (Dot's lemma, §3.2): for a finite set `T` of frames whose `X` span at most a plane
  and whose moment columns are dependent, all frames of `T` have the same normal, `T` has at least
  four frames, and any three of them have independent augmented columns.
* `sec3_aug` (Dot §3.3, case `u = 0`): if moreover the augmented columns have rank at most two,
  the moment columns are independent.

Not covered here: Astra §6 up to the moment dependence on the algorithm (the annihilator `F`,
`K = Z^⊥`, the pairing with `Z`), the multiplicity count (at most seven `Ω` places on the line) and
the final computation of `chatgpt-e11-f2-letzter-datensatz.md`.
-/

noncomputable section

namespace YangBounds.E11EndtestDrei

open Module

/-! ## Binary polynomials as bit codes -/

section BitPoly

variable {K : Type*} [Field K]

/-- The value at `τ` of the binary polynomial with bit code `n` (bit `i` is the coefficient of
`τ^i`). -/
def bpE (τ : K) (n : ℕ) : K :=
  if n = 0 then 0 else (if n % 2 = 1 then 1 else 0) + τ * bpE τ (n / 2)
termination_by n
decreasing_by omega

theorem bpE_zero (τ : K) : bpE τ 0 = 0 := by rw [bpE]; simp

theorem bpE_eq (τ : K) (n : ℕ) :
    bpE τ n = (if n % 2 = 1 then 1 else 0) + τ * bpE τ (n / 2) := by
  rcases Nat.eq_zero_or_pos n with rfl | h
  · simp [bpE_zero]
  · rw [bpE, ite_eq_right (by omega)]

theorem bpE_one (τ : K) : bpE τ 1 = 1 := by
  rw [bpE_eq]; simp [bpE_zero]

theorem xor_div_two (a b : ℕ) : (a ^^^ b) / 2 = a / 2 ^^^ b / 2 := by
  have e (n : ℕ) : n / 2 = n >>> 1 := by rw [Nat.shiftRight_eq_div_pow]
  rw [e, e, e, Nat.shiftRight_xor_distrib]

theorem bpE_xor (h2 : (2 : K) = 0) (τ : K) (a b : ℕ) :
    bpE τ (a ^^^ b) = bpE τ a + bpE τ b := by
  induction a using Nat.strong_induction_on generalizing b with
  | _ a ih =>
    rcases Nat.eq_zero_or_pos a with rfl | ha
    · simp [bpE_zero]
    rw [bpE_eq τ (a ^^^ b), bpE_eq τ a, bpE_eq τ b, xor_div_two, ih _ (by omega),
      Nat.xor_mod_two_eq]
    rcases Nat.mod_two_eq_zero_or_one a with h | h <;>
      rcases Nat.mod_two_eq_zero_or_one b with h' | h' <;>
      simp [h, h', Nat.add_mod] <;> first | ring1 | linear_combination -h2

theorem bpE_double (τ : K) (b : ℕ) : bpE τ (2 * b) = τ * bpE τ b := by
  rw [bpE_eq]; simp

/-- Carry-less product with fuel (structural recursion, so that the kernel can evaluate it). -/
def clmulF : ℕ → ℕ → ℕ → ℕ
  | 0, _, _ => 0
  | n + 1, a, b => if a = 0 then 0 else (if a % 2 = 1 then b else 0) ^^^ clmulF n (a / 2) (2 * b)

/-- Carry-less product of bit codes (product of binary polynomials). -/
def clmul (a b : ℕ) : ℕ := clmulF a a b

theorem bpE_clmulF (h2 : (2 : K) = 0) (τ : K) :
    ∀ (n a b : ℕ), a ≤ n → bpE τ (clmulF n a b) = bpE τ a * bpE τ b
  | 0, a, b, h => by
    obtain rfl : a = 0 := by omega
    simp [clmulF, bpE_zero]
  | n + 1, a, b, h => by
    rcases Nat.eq_zero_or_pos a with rfl | ha
    · simp [clmulF, bpE_zero]
    rw [clmulF, ite_eq_right (by omega), bpE_xor h2, bpE_clmulF h2 τ n _ _ (by omega), bpE_double,
      bpE_eq τ a]
    rcases Nat.mod_two_eq_zero_or_one a with h | h <;> simp [h, bpE_zero] <;> ring

theorem bpE_clmul (h2 : (2 : K) = 0) (τ : K) (a b : ℕ) :
    bpE τ (clmul a b) = bpE τ a * bpE τ b :=
  bpE_clmulF h2 τ a a b le_rfl

theorem bpE_foldr_xor (h2 : (2 : K) = 0) (τ : K) (l : List ℕ) :
    bpE τ (l.foldr (· ^^^ ·) 0) = (l.map (bpE τ)).sum := by
  induction l with
  | nil => simp [bpE_zero]
  | cons a l ih => simp [bpE_xor h2, ih]

/-- The binary polynomial with bit code `n`, as a polynomial over `k`. -/
def polyOf {k : Type*} [Field k] (n : ℕ) : Polynomial k :=
  if n = 0 then 0 else Polynomial.C (if n % 2 = 1 then 1 else 0) + Polynomial.X * polyOf (n / 2)
termination_by n
decreasing_by omega

theorem polyOf_eq {k : Type*} [Field k] (n : ℕ) (hn : n ≠ 0) :
    polyOf (k := k) n =
      Polynomial.C (if n % 2 = 1 then 1 else 0) + Polynomial.X * polyOf (n / 2) := by
  rw [polyOf, ite_eq_right hn]

theorem polyOf_ne_zero {k : Type*} [Field k] (n : ℕ) (hn : n ≠ 0) : polyOf (k := k) n ≠ 0 := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    rw [polyOf_eq n hn]
    intro h0
    have hc : Polynomial.eval 0 (Polynomial.C (if n % 2 = 1 then (1 : k) else 0) +
        Polynomial.X * polyOf (n / 2)) = 0 := by rw [h0]; simp
    simp only [Polynomial.eval_add, Polynomial.eval_C, Polynomial.eval_mul, Polynomial.eval_X,
      zero_mul, add_zero] at hc
    have hodd : n % 2 = 0 := by
      by_contra h; simp [show n % 2 = 1 by omega] at hc
    have hn2 : n / 2 ≠ 0 := by omega
    rw [hodd] at h0
    simp only [zero_ne_one, ite_false, map_zero, zero_add, mul_eq_zero, Polynomial.X_ne_zero,
      false_or] at h0
    exact ih _ (by omega) hn2 h0

/-- At `τ = X` in `RatFunc k` the value `bpE τ n` is the image of `polyOf n`. -/
theorem bpE_X {k : Type*} [Field k] (n : ℕ) :
    bpE (RatFunc.X : RatFunc k) n = algebraMap (Polynomial k) (RatFunc k) (polyOf n) := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    rcases Nat.eq_zero_or_pos n with rfl | hn
    · rw [bpE_zero, polyOf]; simp
    rw [bpE_eq, polyOf_eq n (by omega), ih _ (by omega), map_add, map_mul, RatFunc.algebraMap_X,
      RatFunc.algebraMap_C]
    split_ifs <;> simp

/-- **The hypothesis on `τ` holds for `τ = X`:** no nonzero binary polynomial vanishes at the
variable of `RatFunc k`. -/
theorem bpE_X_ne_zero {k : Type*} [Field k] (n : ℕ) (hn : n ≠ 0) :
    bpE (RatFunc.X : RatFunc k) n ≠ 0 := by
  rw [bpE_X]
  intro h
  exact polyOf_ne_zero n hn ((map_eq_zero_iff _ (IsFractionRing.injective _ _)).1 h)

end BitPoly

/-! ## Determinants of bit-code matrices -/

section Det

variable {K : Type*} [Field K]

/-- Determinant of a matrix of bit codes, by expansion along the first row (characteristic two). -/
def detF : (n : ℕ) → (Fin n → Fin n → ℕ) → ℕ
  | 0, _ => 1
  | n + 1, M => (List.ofFn fun j : Fin (n + 1) =>
      clmul (M 0 j) (detF n fun i j' => M i.succ (j.succAbove j'))).foldr (· ^^^ ·) 0

theorem detF_correct (h2 : (2 : K) = 0) (τ : K) :
    ∀ (n : ℕ) (M : Fin n → Fin n → ℕ),
      bpE τ (detF n M) = (Matrix.of fun i j => bpE τ (M i j)).det
  | 0, M => by simp [detF, bpE_one]
  | n + 1, M => by
    have hm : (-1 : K) = 1 := by linear_combination -h2
    rw [Matrix.det_succ_row_zero, detF, bpE_foldr_xor h2, List.map_ofFn, List.sum_ofFn]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [Function.comp_apply, bpE_clmul h2, detF_correct h2 τ n, hm, one_pow, one_mul]
    rfl

/-- **Independence certificate**: some maximal minor of the bit-code vectors `vf (l.get i)`
(coordinates below `m`) is a nonzero polynomial. -/
def indepCert (m : ℕ) (vf : ℕ × ℕ → ℕ → ℕ) (l : List (ℕ × ℕ)) : Bool :=
  ((List.range m).sublistsLen l.length).any fun σ =>
    detF l.length (fun i j => vf (l.get i) (σ.getD j 0)) != 0

/-- A choice `σ` of coordinates with a nonzero minor gives linear independence over `K` of the
evaluated vectors. -/
theorem indep_of_sig (h2 : (2 : K) = 0) {τ : K} (hτ : ∀ n, n ≠ 0 → bpE τ n ≠ 0) {m : ℕ}
    {vf : ℕ × ℕ → ℕ → ℕ} {l : List (ℕ × ℕ)} (σ : List ℕ) (hlen : σ.length = l.length)
    (hlt : ∀ j ∈ σ, j < m)
    (hdet : detF l.length (fun i j => vf (l.get i) (σ.getD j 0)) ≠ 0) :
    LinearIndependent K (fun i : Fin l.length => fun c : Fin m => bpE τ (vf (l.get i) c)) := by
  have hlt' (j : Fin l.length) : σ.getD j 0 < m := by
    have hj : (j : ℕ) < σ.length := by rw [hlen]; exact j.2
    rw [List.getD_eq_getElem _ _ hj]
    exact hlt _ (List.getElem_mem hj)
  let sg : Fin l.length → Fin m := fun j => ⟨σ.getD j 0, hlt' j⟩
  let A : Matrix (Fin l.length) (Fin l.length) K :=
    Matrix.of fun i j => bpE τ (vf (l.get i) (σ.getD j 0))
  have hA : A.det ≠ 0 := by
    rw [← detF_correct h2 τ]
    exact hτ _ hdet
  have hrows := Matrix.linearIndependent_rows_of_det_ne_zero hA
  apply LinearIndependent.of_comp (LinearMap.funLeft K K sg)
  convert hrows using 1
  funext i c
  rfl

/-- A certificate found by search gives linear independence over `K` of the evaluated vectors. -/
theorem indep_of_cert (h2 : (2 : K) = 0) {τ : K} (hτ : ∀ n, n ≠ 0 → bpE τ n ≠ 0) {m : ℕ}
    {vf : ℕ × ℕ → ℕ → ℕ} {l : List (ℕ × ℕ)} (h : indepCert m vf l = true) :
    LinearIndependent K (fun i : Fin l.length => fun c : Fin m => bpE τ (vf (l.get i) c)) := by
  obtain ⟨σ, hσ, hdet⟩ := List.any_eq_true.1 h
  rw [List.mem_sublistsLen] at hσ
  exact indep_of_sig h2 hτ σ hσ.2 (fun j hj => List.mem_range.1 (hσ.1.subset hj))
    (by simpa using hdet)

/-- Independence of `v ∘ l.get` for a list without repetitions gives independence on its set. -/
theorem linearIndepOn_of_list {V : Type*} [AddCommGroup V] [Module K V] {v : ℕ × ℕ → V}
    {l : List (ℕ × ℕ)} (hl : l.Nodup) (h : LinearIndependent K (v ∘ l.get)) :
    LinearIndepOn K v {x | x ∈ l} := by
  rw [← Set.range_list_get]
  exact (linearIndepOn_range_iff (List.nodup_iff_injective_get.1 hl) v).2 h

end Det

/-! ## Frames, moments and the finite test -/

section Finite

open E11EndtestZwei (bit)

/-- The `42` raw binary frames `(p, q)` (codes of independent vectors of `F₂³`). -/
def frames : List (ℕ × ℕ) :=
  [1, 2, 3, 4, 5, 6, 7].flatMap fun p => ([1, 2, 3, 4, 5, 6, 7].filter (· ≠ p)).map fun q => (p, q)

/-- Coordinate `a` of `X = p + τ q`, as a bit code (`p_a + q_a τ`). -/
def xP (f : ℕ × ℕ) (a : ℕ) : ℕ := bit f.1 a + 2 * bit f.2 a

/-- The augmented column `(1, X)`. -/
def augP (f : ℕ × ℕ) (b : ℕ) : ℕ := if b = 0 then 1 else xP f (b - 1)

/-- The binary normal `N = p × q`. -/
def nrmP (f : ℕ × ℕ) (a : ℕ) : ℕ :=
  if a = 0 then (bit f.1 1 * bit f.2 2 + bit f.1 2 * bit f.2 1) % 2
  else if a = 1 then (bit f.1 2 * bit f.2 0 + bit f.1 0 * bit f.2 2) % 2
  else (bit f.1 0 * bit f.2 1 + bit f.1 1 * bit f.2 0) % 2

/-- The normal as a key. -/
def nkey (f : ℕ × ℕ) : ℕ × ℕ × ℕ := (nrmP f 0, nrmP f 1, nrmP f 2)

/-- The moment column `N ⊗ (1, X)`, coordinate `4a + b`. -/
def momP (f : ℕ × ℕ) (c : ℕ) : ℕ := clmul (nrmP f (c / 4)) (augP f (c % 4))

/-- The cross product (characteristic two) of bit-code vectors. -/
def crsP (u v : ℕ → ℕ) (a : ℕ) : ℕ :=
  if a = 0 then clmul (u 1) (v 2) ^^^ clmul (u 2) (v 1)
  else if a = 1 then clmul (u 2) (v 0) ^^^ clmul (u 0) (v 2)
  else clmul (u 0) (v 1) ^^^ clmul (u 1) (v 0)

/-- The triple product `X(f) · (X(f₁) × X(f₂))`. -/
def tpP (f₁ f₂ f : ℕ × ℕ) : ℕ :=
  clmul (xP f 0) (crsP (xP f₁) (xP f₂) 0) ^^^ clmul (xP f 1) (crsP (xP f₁) (xP f₂) 1) ^^^
    clmul (xP f 2) (crsP (xP f₁) (xP f₂) 2)

/-- The flat through `f₁, f₂`: all frames with `X` in the plane of `X(f₁)`, `X(f₂)`. -/
def flatOf (f₁ f₂ : ℕ × ℕ) : List (ℕ × ℕ) := frames.filter fun f => tpP f₁ f₂ f == 0

/-- The ordered pairs of different frames. -/
def pairs : List ((ℕ × ℕ) × (ℕ × ℕ)) :=
  frames.flatMap fun f₁ => (frames.filter (· ≠ f₁)).map fun f₂ => (f₁, f₂)

/-- The flats with their certificates: the frames of the flat (in the order of `frames`) and,
for a flat that is not one of the Fano lines, a choice of moment coordinates with a nonzero
minor. Generated by a script; the test `check3` recomputes every flat. -/
def flatTab : List (List (ℕ × ℕ) × List ℕ) := [
  ([(1, 2), (1, 3), (2, 1), (2, 3), (3, 1), (3, 2)], []),
  ([(1, 2), (1, 4), (7, 2), (7, 4)], [0, 2, 4, 8]),
  ([(1, 2), (1, 5), (6, 2), (6, 5)], [0, 1, 4, 8]),
  ([(1, 2), (1, 6), (5, 2), (5, 6)], [0, 3, 4, 8]),
  ([(1, 2), (1, 7), (4, 2), (4, 7)], [0, 1, 4, 8]),
  ([(1, 2), (2, 4), (3, 6)], [0, 1, 8]),
  ([(1, 2), (2, 5), (3, 7)], [0, 1, 8]),
  ([(1, 2), (2, 6), (3, 4)], [0, 1, 8]),
  ([(1, 2), (2, 7), (3, 5)], [0, 1, 8]),
  ([(1, 2), (4, 1), (5, 3)], [0, 4, 8]),
  ([(1, 2), (4, 3), (5, 1)], [0, 4, 8]),
  ([(1, 2), (4, 5), (5, 7)], [0, 4, 8]),
  ([(1, 2), (4, 6), (5, 4)], [0, 4, 8]),
  ([(1, 2), (6, 1), (7, 3)], [0, 4, 8]),
  ([(1, 2), (6, 3), (7, 1)], [0, 4, 8]),
  ([(1, 2), (6, 4), (7, 6)], [0, 4, 8]),
  ([(1, 2), (6, 7), (7, 5)], [0, 4, 8]),
  ([(1, 3), (1, 4), (6, 3), (6, 4)], [0, 1, 4, 8]),
  ([(1, 3), (1, 5), (7, 3), (7, 5)], [0, 2, 4, 8]),
  ([(1, 3), (1, 6), (4, 3), (4, 6)], [0, 1, 4, 8]),
  ([(1, 3), (1, 7), (5, 3), (5, 7)], [0, 3, 4, 8]),
  ([(1, 3), (2, 4), (3, 7)], [0, 1, 8]),
  ([(1, 3), (2, 5), (3, 6)], [0, 1, 8]),
  ([(1, 3), (2, 6), (3, 5)], [0, 1, 8]),
  ([(1, 3), (2, 7), (3, 4)], [0, 1, 8]),
  ([(1, 3), (4, 1), (5, 2)], [0, 4, 8]),
  ([(1, 3), (4, 2), (5, 1)], [0, 4, 8]),
  ([(1, 3), (4, 5), (5, 6)], [0, 4, 8]),
  ([(1, 3), (4, 7), (5, 4)], [0, 4, 8]),
  ([(1, 3), (6, 1), (7, 2)], [0, 4, 8]),
  ([(1, 3), (6, 2), (7, 1)], [0, 4, 8]),
  ([(1, 3), (6, 5), (7, 6)], [0, 4, 8]),
  ([(1, 3), (6, 7), (7, 4)], [0, 4, 8]),
  ([(1, 4), (1, 5), (4, 1), (4, 5), (5, 1), (5, 4)], []),
  ([(1, 4), (1, 6), (3, 4), (3, 6)], [0, 2, 4, 6]),
  ([(1, 4), (1, 7), (2, 4), (2, 7)], [0, 1, 4, 5]),
  ([(1, 4), (2, 1), (3, 5)], [0, 4, 8]),
  ([(1, 4), (2, 3), (3, 7)], [0, 4, 8]),
  ([(1, 4), (2, 5), (3, 1)], [0, 4, 8]),
  ([(1, 4), (2, 6), (3, 2)], [0, 4, 8]),
  ([(1, 4), (4, 2), (5, 6)], [0, 1, 4]),
  ([(1, 4), (4, 3), (5, 7)], [0, 1, 4]),
  ([(1, 4), (4, 6), (5, 2)], [0, 1, 4]),
  ([(1, 4), (4, 7), (5, 3)], [0, 1, 4]),
  ([(1, 4), (6, 1), (7, 5)], [0, 4, 5]),
  ([(1, 4), (6, 2), (7, 6)], [0, 4, 6]),
  ([(1, 4), (6, 5), (7, 1)], [0, 4, 5]),
  ([(1, 4), (6, 7), (7, 3)], [0, 4, 5]),
  ([(1, 5), (1, 6), (2, 5), (2, 6)], [0, 1, 4, 5]),
  ([(1, 5), (1, 7), (3, 5), (3, 7)], [0, 2, 4, 6]),
  ([(1, 5), (2, 1), (3, 4)], [0, 4, 8]),
  ([(1, 5), (2, 3), (3, 6)], [0, 4, 8]),
  ([(1, 5), (2, 4), (3, 1)], [0, 4, 8]),
  ([(1, 5), (2, 7), (3, 2)], [0, 4, 8]),
  ([(1, 5), (4, 2), (5, 7)], [0, 1, 4]),
  ([(1, 5), (4, 3), (5, 6)], [0, 1, 4]),
  ([(1, 5), (4, 6), (5, 3)], [0, 1, 4]),
  ([(1, 5), (4, 7), (5, 2)], [0, 1, 4]),
  ([(1, 5), (6, 1), (7, 4)], [0, 4, 5]),
  ([(1, 5), (6, 3), (7, 6)], [0, 4, 5]),
  ([(1, 5), (6, 4), (7, 1)], [0, 4, 6]),
  ([(1, 5), (6, 7), (7, 2)], [0, 4, 5]),
  ([(1, 6), (1, 7), (6, 1), (6, 7), (7, 1), (7, 6)], []),
  ([(1, 6), (2, 1), (3, 7)], [0, 4, 8]),
  ([(1, 6), (2, 3), (3, 5)], [0, 4, 8]),
  ([(1, 6), (2, 4), (3, 2)], [0, 4, 8]),
  ([(1, 6), (2, 7), (3, 1)], [0, 4, 8]),
  ([(1, 6), (4, 1), (5, 7)], [0, 4, 5]),
  ([(1, 6), (4, 2), (5, 4)], [0, 4, 6]),
  ([(1, 6), (4, 5), (5, 3)], [0, 4, 5]),
  ([(1, 6), (4, 7), (5, 1)], [0, 4, 5]),
  ([(1, 6), (6, 2), (7, 4)], [0, 1, 4]),
  ([(1, 6), (6, 3), (7, 5)], [0, 1, 4]),
  ([(1, 6), (6, 4), (7, 2)], [0, 1, 4]),
  ([(1, 6), (6, 5), (7, 3)], [0, 1, 4]),
  ([(1, 7), (2, 1), (3, 6)], [0, 4, 8]),
  ([(1, 7), (2, 3), (3, 4)], [0, 4, 8]),
  ([(1, 7), (2, 5), (3, 2)], [0, 4, 8]),
  ([(1, 7), (2, 6), (3, 1)], [0, 4, 8]),
  ([(1, 7), (4, 1), (5, 6)], [0, 4, 5]),
  ([(1, 7), (4, 3), (5, 4)], [0, 4, 5]),
  ([(1, 7), (4, 5), (5, 2)], [0, 4, 5]),
  ([(1, 7), (4, 6), (5, 1)], [0, 4, 6]),
  ([(1, 7), (6, 2), (7, 5)], [0, 1, 4]),
  ([(1, 7), (6, 3), (7, 4)], [0, 1, 4]),
  ([(1, 7), (6, 4), (7, 3)], [0, 1, 4]),
  ([(1, 7), (6, 5), (7, 2)], [0, 1, 4]),
  ([(2, 1), (2, 4), (7, 1), (7, 4)], [0, 1, 4, 8]),
  ([(2, 1), (2, 5), (6, 1), (6, 5)], [0, 3, 4, 8]),
  ([(2, 1), (2, 6), (5, 1), (5, 6)], [0, 1, 4, 8]),
  ([(2, 1), (2, 7), (4, 1), (4, 7)], [0, 2, 4, 8]),
  ([(2, 1), (4, 2), (6, 3)], [0, 1, 8]),
  ([(2, 1), (4, 3), (6, 2)], [0, 1, 8]),
  ([(2, 1), (4, 5), (6, 4)], [0, 4, 8]),
  ([(2, 1), (4, 6), (6, 7)], [0, 4, 8]),
  ([(2, 1), (5, 2), (7, 3)], [0, 1, 8]),
  ([(2, 1), (5, 3), (7, 2)], [0, 1, 8]),
  ([(2, 1), (5, 4), (7, 5)], [0, 4, 8]),
  ([(2, 1), (5, 7), (7, 6)], [0, 4, 8]),
  ([(2, 3), (2, 4), (5, 3), (5, 4)], [0, 1, 4, 8]),
  ([(2, 3), (2, 5), (4, 3), (4, 5)], [0, 2, 4, 8]),
  ([(2, 3), (2, 6), (7, 3), (7, 6)], [0, 1, 4, 8]),
  ([(2, 3), (2, 7), (6, 3), (6, 7)], [0, 3, 4, 8]),
  ([(2, 3), (4, 1), (6, 2)], [0, 4, 8]),
  ([(2, 3), (4, 2), (6, 1)], [0, 4, 8]),
  ([(2, 3), (4, 6), (6, 5)], [0, 1, 8]),
  ([(2, 3), (4, 7), (6, 4)], [0, 1, 8]),
  ([(2, 3), (5, 1), (7, 2)], [0, 4, 8]),
  ([(2, 3), (5, 2), (7, 1)], [0, 4, 8]),
  ([(2, 3), (5, 6), (7, 5)], [0, 1, 8]),
  ([(2, 3), (5, 7), (7, 4)], [0, 1, 8]),
  ([(2, 4), (2, 5), (3, 4), (3, 5)], [0, 1, 4, 5]),
  ([(2, 4), (2, 6), (4, 2), (4, 6), (6, 2), (6, 4)], []),
  ([(2, 4), (4, 1), (6, 5)], [0, 1, 4]),
  ([(2, 4), (4, 3), (6, 7)], [0, 1, 4]),
  ([(2, 4), (4, 5), (6, 1)], [0, 4, 6]),
  ([(2, 4), (4, 7), (6, 3)], [0, 1, 2]),
  ([(2, 4), (5, 1), (7, 5)], [0, 1, 4]),
  ([(2, 4), (5, 2), (7, 6)], [0, 1, 4]),
  ([(2, 4), (5, 6), (7, 2)], [0, 1, 2]),
  ([(2, 4), (5, 7), (7, 3)], [0, 1, 2]),
  ([(2, 5), (2, 7), (5, 2), (5, 7), (7, 2), (7, 5)], []),
  ([(2, 5), (4, 1), (6, 4)], [0, 1, 4]),
  ([(2, 5), (4, 2), (6, 7)], [0, 1, 4]),
  ([(2, 5), (4, 6), (6, 3)], [0, 1, 2]),
  ([(2, 5), (4, 7), (6, 2)], [0, 1, 2]),
  ([(2, 5), (5, 1), (7, 4)], [0, 1, 4]),
  ([(2, 5), (5, 3), (7, 6)], [0, 1, 4]),
  ([(2, 5), (5, 4), (7, 1)], [0, 4, 5]),
  ([(2, 5), (5, 6), (7, 3)], [0, 1, 2]),
  ([(2, 6), (2, 7), (3, 6), (3, 7)], [0, 1, 4, 5]),
  ([(2, 6), (4, 1), (6, 7)], [0, 4, 6]),
  ([(2, 6), (4, 3), (6, 5)], [0, 1, 2]),
  ([(2, 6), (4, 5), (6, 3)], [0, 1, 4]),
  ([(2, 6), (4, 7), (6, 1)], [0, 1, 4]),
  ([(2, 6), (5, 2), (7, 4)], [0, 1, 2]),
  ([(2, 6), (5, 3), (7, 5)], [0, 1, 2]),
  ([(2, 6), (5, 4), (7, 2)], [0, 1, 4]),
  ([(2, 6), (5, 7), (7, 1)], [0, 1, 4]),
  ([(2, 7), (4, 2), (6, 5)], [0, 1, 2]),
  ([(2, 7), (4, 3), (6, 4)], [0, 1, 2]),
  ([(2, 7), (4, 5), (6, 2)], [0, 1, 4]),
  ([(2, 7), (4, 6), (6, 1)], [0, 1, 4]),
  ([(2, 7), (5, 1), (7, 6)], [0, 4, 5]),
  ([(2, 7), (5, 3), (7, 4)], [0, 1, 2]),
  ([(2, 7), (5, 4), (7, 3)], [0, 1, 4]),
  ([(2, 7), (5, 6), (7, 1)], [0, 1, 4]),
  ([(3, 1), (3, 4), (6, 1), (6, 4)], [0, 1, 4, 8]),
  ([(3, 1), (3, 5), (7, 1), (7, 5)], [0, 3, 4, 8]),
  ([(3, 1), (3, 6), (4, 1), (4, 6)], [0, 1, 4, 8]),
  ([(3, 1), (3, 7), (5, 1), (5, 7)], [0, 2, 4, 8]),
  ([(3, 1), (4, 2), (7, 3)], [0, 1, 8]),
  ([(3, 1), (4, 3), (7, 2)], [0, 1, 8]),
  ([(3, 1), (4, 5), (7, 4)], [0, 4, 8]),
  ([(3, 1), (4, 7), (7, 6)], [0, 4, 8]),
  ([(3, 1), (5, 2), (6, 3)], [0, 1, 8]),
  ([(3, 1), (5, 3), (6, 2)], [0, 1, 8]),
  ([(3, 1), (5, 4), (6, 5)], [0, 4, 8]),
  ([(3, 1), (5, 6), (6, 7)], [0, 4, 8]),
  ([(3, 2), (3, 4), (5, 2), (5, 4)], [0, 2, 4, 8]),
  ([(3, 2), (3, 5), (4, 2), (4, 5)], [0, 1, 4, 8]),
  ([(3, 2), (3, 6), (7, 2), (7, 6)], [0, 3, 4, 8]),
  ([(3, 2), (3, 7), (6, 2), (6, 7)], [0, 1, 4, 8]),
  ([(3, 2), (4, 1), (7, 3)], [0, 4, 8]),
  ([(3, 2), (4, 3), (7, 1)], [0, 4, 8]),
  ([(3, 2), (4, 6), (7, 4)], [0, 1, 8]),
  ([(3, 2), (4, 7), (7, 5)], [0, 1, 8]),
  ([(3, 2), (5, 1), (6, 3)], [0, 4, 8]),
  ([(3, 2), (5, 3), (6, 1)], [0, 4, 8]),
  ([(3, 2), (5, 6), (6, 4)], [0, 1, 8]),
  ([(3, 2), (5, 7), (6, 5)], [0, 1, 8]),
  ([(3, 4), (3, 7), (4, 3), (4, 7), (7, 3), (7, 4)], []),
  ([(3, 4), (4, 1), (7, 5)], [0, 1, 4]),
  ([(3, 4), (4, 2), (7, 6)], [0, 1, 4]),
  ([(3, 4), (4, 5), (7, 1)], [0, 4, 5]),
  ([(3, 4), (4, 6), (7, 2)], [0, 1, 2]),
  ([(3, 4), (5, 1), (6, 5)], [0, 1, 4]),
  ([(3, 4), (5, 3), (6, 7)], [0, 1, 4]),
  ([(3, 4), (5, 6), (6, 2)], [0, 1, 2]),
  ([(3, 4), (5, 7), (6, 3)], [0, 1, 2]),
  ([(3, 5), (3, 6), (5, 3), (5, 6), (6, 3), (6, 5)], []),
  ([(3, 5), (4, 1), (7, 4)], [0, 1, 4]),
  ([(3, 5), (4, 3), (7, 6)], [0, 1, 4]),
  ([(3, 5), (4, 6), (7, 3)], [0, 1, 2]),
  ([(3, 5), (4, 7), (7, 2)], [0, 1, 2]),
  ([(3, 5), (5, 1), (6, 4)], [0, 1, 4]),
  ([(3, 5), (5, 2), (6, 7)], [0, 1, 4]),
  ([(3, 5), (5, 4), (6, 1)], [0, 4, 5]),
  ([(3, 5), (5, 7), (6, 2)], [0, 1, 2]),
  ([(3, 6), (4, 2), (7, 4)], [0, 1, 2]),
  ([(3, 6), (4, 3), (7, 5)], [0, 1, 2]),
  ([(3, 6), (4, 5), (7, 3)], [0, 1, 4]),
  ([(3, 6), (4, 7), (7, 1)], [0, 1, 4]),
  ([(3, 6), (5, 1), (6, 7)], [0, 4, 5]),
  ([(3, 6), (5, 2), (6, 4)], [0, 1, 2]),
  ([(3, 6), (5, 4), (6, 2)], [0, 1, 4]),
  ([(3, 6), (5, 7), (6, 1)], [0, 1, 4]),
  ([(3, 7), (4, 1), (7, 6)], [0, 4, 5]),
  ([(3, 7), (4, 2), (7, 5)], [0, 1, 2]),
  ([(3, 7), (4, 5), (7, 2)], [0, 1, 4]),
  ([(3, 7), (4, 6), (7, 1)], [0, 1, 4]),
  ([(3, 7), (5, 2), (6, 5)], [0, 1, 2]),
  ([(3, 7), (5, 3), (6, 4)], [0, 1, 2]),
  ([(3, 7), (5, 4), (6, 3)], [0, 1, 4]),
  ([(3, 7), (5, 6), (6, 1)], [0, 1, 4]),
  ([(4, 1), (4, 2), (7, 1), (7, 2)], [0, 1, 4, 5]),
  ([(4, 1), (4, 3), (6, 1), (6, 3)], [0, 2, 4, 6]),
  ([(4, 2), (4, 3), (5, 2), (5, 3)], [0, 1, 4, 5]),
  ([(4, 5), (4, 6), (7, 5), (7, 6)], [0, 1, 4, 5]),
  ([(4, 5), (4, 7), (6, 5), (6, 7)], [0, 2, 4, 6]),
  ([(4, 6), (4, 7), (5, 6), (5, 7)], [0, 1, 4, 5]),
  ([(5, 1), (5, 2), (6, 1), (6, 2)], [0, 1, 4, 5]),
  ([(5, 1), (5, 3), (7, 1), (7, 3)], [0, 2, 4, 6]),
  ([(5, 4), (5, 6), (7, 4), (7, 6)], [0, 2, 4, 6]),
  ([(5, 4), (5, 7), (6, 4), (6, 7)], [0, 1, 4, 5]),
  ([(6, 2), (6, 3), (7, 2), (7, 3)], [0, 1, 4, 5]),
  ([(6, 4), (6, 5), (7, 4), (7, 5)], [0, 1, 4, 5])]

/-- For every ordered pair of different frames (in the order of `pairs`), the index of its
flat in `flatTab`. -/
def pairIdx : List ℕ := [
  0, 1, 2, 3, 4, 0, 0, 5, 6, 7, 8, 0, 0, 7, 8, 5, 6, 9, 4, 10,
  11, 12, 4, 10, 3, 9, 12, 3, 11, 13, 2, 14, 15, 2, 16, 14, 1, 13, 1, 16,
  15, 0, 17, 18, 19, 20, 0, 0, 21, 22, 23, 24, 0, 0, 24, 23, 22, 21, 25, 26,
  19, 27, 19, 28, 26, 25, 20, 28, 27, 20, 29, 30, 17, 17, 31, 32, 30, 29, 18, 32,
  18, 31, 1, 17, 33, 34, 35, 36, 37, 35, 38, 39, 35, 38, 39, 34, 36, 34, 37, 33,
  40, 41, 33, 42, 43, 33, 42, 43, 33, 40, 41, 44, 45, 17, 17, 46, 47, 46, 1, 47,
  1, 44, 45, 2, 18, 33, 48, 49, 50, 51, 52, 48, 48, 53, 52, 53, 50, 49, 51, 49,
  33, 54, 55, 33, 56, 57, 33, 57, 56, 33, 55, 54, 58, 2, 59, 60, 2, 61, 60, 61,
  18, 58, 18, 59, 3, 19, 34, 48, 62, 63, 64, 65, 48, 48, 66, 66, 65, 34, 64, 34,
  63, 67, 68, 19, 69, 19, 70, 70, 3, 69, 68, 3, 67, 62, 71, 72, 73, 74, 62, 62,
  73, 74, 71, 72, 62, 4, 20, 35, 49, 62, 75, 76, 35, 77, 78, 35, 78, 77, 76, 49,
  75, 49, 79, 4, 80, 81, 82, 4, 82, 81, 20, 80, 79, 20, 62, 83, 84, 85, 86, 62,
  62, 86, 85, 84, 83, 62, 0, 0, 36, 50, 63, 75, 0, 87, 88, 89, 90, 0, 0, 50,
  36, 75, 63, 90, 91, 92, 93, 94, 90, 89, 95, 96, 97, 89, 98, 88, 92, 91, 93, 88,
  94, 87, 96, 95, 87, 97, 98, 0, 0, 37, 51, 64, 76, 0, 99, 100, 101, 102, 0, 0,
  76, 64, 51, 37, 103, 104, 100, 100, 105, 106, 107, 108, 99, 99, 109, 110, 104, 103, 102, 106,
  105, 102, 108, 107, 101, 110, 109, 101, 5, 21, 35, 52, 65, 35, 87, 99, 111, 112, 35, 52,
  65, 111, 111, 5, 21, 113, 112, 114, 115, 112, 116, 117, 118, 99, 99, 119, 120, 115, 112, 116,
  112, 113, 114, 87, 119, 120, 87, 117, 118, 6, 22, 38, 48, 48, 77, 88, 100, 111, 48, 121,
  38, 77, 111, 111, 22, 6, 122, 123, 100, 100, 124, 125, 126, 121, 127, 128, 129, 121, 88, 125,
  124, 122, 88, 123, 128, 121, 129, 126, 121, 127, 7, 23, 39, 48, 48, 78, 89, 101, 112, 48,
  130, 78, 39, 7, 23, 130, 130, 131, 112, 132, 133, 112, 134, 89, 135, 136, 137, 89, 138, 134,
  112, 133, 112, 132, 131, 138, 137, 101, 135, 136, 101, 8, 24, 35, 53, 66, 35, 90, 102, 35,
  121, 130, 66, 53, 24, 8, 130, 130, 90, 139, 140, 141, 142, 90, 143, 121, 144, 145, 146, 121,
  142, 141, 102, 140, 139, 102, 146, 121, 145, 144, 121, 143, 0, 0, 38, 52, 66, 78, 0, 0,
  52, 38, 78, 66, 0, 147, 148, 149, 150, 149, 151, 152, 153, 149, 154, 150, 155, 156, 157, 158,
  150, 147, 156, 155, 147, 157, 158, 148, 152, 151, 153, 148, 154, 0, 0, 39, 53, 65, 77, 0,
  0, 65, 77, 39, 53, 0, 159, 160, 161, 162, 163, 160, 164, 160, 165, 166, 167, 159, 168, 159,
  169, 170, 168, 162, 167, 169, 170, 162, 164, 161, 163, 165, 166, 161, 7, 24, 34, 50, 34, 76,
  50, 76, 111, 111, 7, 24, 147, 159, 111, 34, 171, 172, 173, 171, 174, 175, 171, 176, 159, 177,
  159, 178, 179, 147, 178, 179, 147, 176, 177, 174, 175, 171, 171, 172, 173, 8, 23, 36, 49, 64,
  49, 36, 64, 111, 111, 23, 8, 148, 160, 111, 180, 49, 181, 160, 182, 160, 183, 184, 185, 186,
  180, 187, 180, 188, 187, 188, 180, 185, 180, 186, 148, 184, 183, 181, 148, 182, 5, 22, 34, 51,
  34, 75, 75, 51, 5, 22, 130, 130, 149, 161, 34, 180, 130, 149, 189, 190, 191, 149, 192, 193,
  194, 180, 195, 180, 196, 196, 195, 180, 194, 180, 193, 192, 161, 191, 189, 190, 161, 6, 21, 37,
  49, 63, 49, 63, 37, 21, 6, 130, 130, 150, 162, 171, 49, 130, 197, 198, 171, 199, 200, 171,
  150, 201, 202, 203, 204, 150, 204, 162, 203, 202, 201, 162, 200, 199, 171, 171, 198, 197, 9, 25,
  33, 33, 67, 79, 90, 103, 113, 122, 131, 90, 149, 163, 172, 181, 149, 197, 205, 206, 33, 149,
  90, 33, 25, 9, 33, 79, 67, 206, 103, 206, 122, 113, 131, 205, 205, 163, 181, 172, 197, 4,
  26, 40, 54, 68, 4, 91, 104, 112, 123, 112, 139, 151, 160, 173, 160, 189, 198, 205, 207, 160,
  112, 4, 26, 207, 207, 68, 40, 54, 104, 112, 91, 112, 139, 123, 205, 205, 151, 189, 198, 173,
  10, 19, 41, 55, 19, 80, 92, 100, 114, 100, 132, 140, 152, 164, 171, 182, 190, 171, 206, 207,
  100, 19, 171, 10, 207, 207, 80, 55, 41, 206, 92, 206, 140, 132, 114, 164, 152, 171, 171, 190,
  182, 11, 27, 33, 33, 69, 81, 93, 100, 115, 100, 133, 141, 153, 160, 174, 160, 191, 199, 33,
  160, 100, 208, 209, 33, 81, 69, 33, 27, 11, 115, 141, 133, 93, 209, 209, 174, 199, 191, 153,
  208, 208, 12, 19, 42, 56, 19, 82, 94, 105, 112, 124, 112, 142, 149, 165, 175, 183, 149, 200,
  149, 112, 19, 208, 210, 82, 42, 56, 12, 210, 210, 142, 112, 124, 112, 105, 94, 200, 175, 183,
  165, 208, 208, 4, 28, 43, 57, 70, 4, 90, 106, 116, 125, 134, 90, 154, 166, 171, 184, 192,
  171, 90, 4, 171, 209, 210, 70, 57, 43, 28, 210, 210, 134, 125, 116, 106, 209, 209, 192, 184,
  171, 171, 166, 154, 10, 26, 33, 33, 70, 82, 89, 107, 117, 126, 89, 143, 150, 167, 176, 185,
  193, 150, 33, 26, 10, 33, 82, 70, 211, 212, 33, 89, 150, 211, 211, 167, 185, 176, 193, 212,
  107, 212, 126, 117, 143, 3, 25, 42, 57, 3, 81, 95, 108, 118, 121, 135, 121, 155, 159, 159,
  186, 194, 201, 25, 207, 207, 81, 42, 57, 211, 207, 159, 3, 121, 211, 211, 155, 194, 201, 186,
  108, 121, 95, 135, 121, 118, 9, 20, 43, 56, 69, 20, 96, 99, 99, 127, 136, 144, 156, 168,
  177, 180, 180, 202, 9, 207, 207, 69, 56, 43, 212, 207, 99, 180, 20, 168, 156, 180, 202, 180,
  177, 212, 96, 212, 144, 136, 127, 12, 28, 33, 33, 68, 80, 97, 99, 99, 128, 137, 145, 157,
  159, 159, 187, 195, 203, 33, 68, 80, 33, 12, 28, 33, 159, 99, 213, 214, 187, 195, 203, 214,
  157, 214, 128, 137, 145, 213, 97, 213, 3, 27, 40, 55, 3, 79, 89, 109, 119, 129, 89, 146,
  158, 169, 178, 180, 180, 204, 79, 40, 55, 27, 210, 210, 89, 3, 180, 213, 210, 204, 178, 180,
  169, 180, 158, 146, 119, 129, 213, 109, 213, 11, 20, 41, 54, 67, 20, 98, 110, 120, 121, 138,
  121, 150, 170, 179, 188, 196, 150, 67, 54, 41, 11, 210, 210, 150, 121, 20, 214, 210, 196, 188,
  179, 214, 170, 214, 138, 121, 120, 110, 121, 98, 13, 29, 44, 58, 62, 62, 88, 104, 115, 88,
  134, 142, 147, 168, 147, 187, 196, 204, 206, 104, 206, 115, 142, 134, 211, 211, 168, 187, 204, 196,
  211, 206, 147, 88, 62, 62, 29, 13, 58, 44, 62, 2, 30, 45, 2, 71, 83, 92, 103, 112,
  125, 112, 141, 156, 162, 178, 188, 195, 162, 103, 112, 92, 141, 112, 125, 211, 211, 156, 195, 178,
  188, 211, 215, 112, 2, 162, 30, 215, 215, 71, 83, 45, 14, 17, 17, 59, 72, 84, 91, 102,
  116, 124, 133, 102, 155, 167, 179, 180, 180, 203, 206, 91, 206, 133, 124, 116, 167, 155, 180, 203,
  180, 179, 206, 215, 17, 180, 102, 14, 215, 215, 84, 72, 59, 15, 17, 17, 60, 73, 85, 93,
  106, 112, 122, 112, 140, 147, 169, 147, 185, 194, 202, 122, 112, 140, 93, 112, 106, 185, 194, 202,
  214, 169, 214, 147, 112, 17, 216, 214, 60, 73, 85, 216, 216, 15, 2, 31, 46, 2, 74, 86,
  88, 105, 113, 88, 132, 139, 157, 170, 176, 180, 180, 201, 113, 139, 132, 209, 105, 209, 176, 201,
  180, 157, 180, 170, 88, 2, 180, 216, 209, 46, 86, 74, 216, 216, 31, 16, 32, 47, 61, 62,
  62, 94, 102, 114, 123, 131, 102, 158, 162, 177, 186, 193, 162, 131, 123, 114, 209, 94, 209, 193,
  186, 177, 214, 158, 214, 62, 162, 102, 214, 209, 62, 61, 47, 32, 16, 62, 14, 30, 46, 60,
  62, 62, 87, 108, 87, 128, 138, 146, 148, 164, 174, 148, 192, 200, 205, 205, 164, 174, 200, 192,
  212, 108, 212, 128, 146, 138, 62, 30, 14, 60, 46, 62, 205, 212, 87, 148, 62, 1, 29, 1,
  61, 73, 86, 96, 107, 119, 121, 137, 121, 152, 161, 175, 184, 161, 199, 205, 205, 152, 199, 175,
  184, 107, 121, 96, 137, 119, 121, 29, 215, 215, 73, 86, 61, 205, 215, 1, 121, 161, 13, 18,
  47, 18, 74, 85, 95, 101, 120, 129, 101, 145, 151, 163, 171, 183, 191, 171, 163, 151, 171, 191,
  183, 171, 212, 95, 212, 145, 129, 120, 13, 215, 215, 85, 74, 47, 212, 215, 171, 18, 101, 1,
  32, 1, 58, 71, 84, 87, 110, 87, 126, 135, 144, 153, 165, 171, 181, 189, 171, 181, 189, 171,
  153, 165, 171, 126, 135, 144, 213, 213, 110, 58, 71, 84, 216, 216, 32, 87, 1, 171, 216, 213,
  16, 18, 44, 18, 72, 83, 97, 109, 117, 121, 136, 121, 148, 166, 172, 148, 190, 198, 172, 198,
  190, 208, 208, 166, 117, 121, 136, 97, 109, 121, 44, 83, 72, 216, 216, 16, 148, 121, 18, 216,
  208, 15, 31, 45, 59, 62, 62, 98, 101, 118, 127, 101, 143, 154, 161, 173, 182, 161, 197, 197,
  173, 182, 208, 208, 154, 143, 118, 127, 213, 213, 98, 62, 45, 59, 15, 31, 62, 62, 161, 101,
  213, 208]

/-- The cross product of `X(f₁)` and `X(f₂)` is nonzero. -/
def crsNZ (f₁ f₂ : ℕ × ℕ) : Bool :=
  crsP (xP f₁) (xP f₂) 0 != 0 || crsP (xP f₁) (xP f₂) 1 != 0 || crsP (xP f₁) (xP f₂) 2 != 0

/-- The moment columns of the frames of `F` have a nonzero minor in the coordinates `σ`. -/
def sigCert (F : List (ℕ × ℕ)) (σ : List ℕ) : Bool :=
  σ.length == F.length && σ.all (· < 12) &&
    detF F.length (fun i j => momP (F.get i) (σ.getD j 0)) != 0

/-- All frames of `F` have the normal of the first frame. -/
def fanoFlat (F : List (ℕ × ℕ)) : Bool := F.all fun f => nkey f == nkey (F.headD (0, 0))

/-- The test for one pair, against its table entry. -/
def pairOk (f₁ f₂ : ℕ × ℕ) (e : List (ℕ × ℕ) × List ℕ) : Bool :=
  crsNZ f₁ f₂ && flatOf f₁ f₂ == e.1 && (fanoFlat e.1 || sigCert e.1 e.2)

/-- The normal is a nonzero binary vector. -/
def normOk (f : ℕ × ℕ) : Bool :=
  nkey f != (0, 0, 0) && nrmP f 0 ≤ 1 && nrmP f 1 ≤ 1 && nrmP f 2 ≤ 1

/-- The frames with the normal of `f`. -/
def classOf (f : ℕ × ℕ) : List (ℕ × ℕ) := frames.filter fun g => nkey g == nkey f

/-- Three different frames with one normal have independent augmented columns. -/
def triOk : Bool :=
  frames.all fun f => (classOf f).all fun g => (classOf f).all fun h =>
    f == g || f == h || g == h || indepCert 4 augP [f, g, h]

/-- Two different frames with one normal have independent augmented columns. -/
def duoOk : Bool :=
  frames.all fun f => (classOf f).all fun g => f == g || indepCert 4 augP [f, g]

/-- The finite test of Dot §3. -/
def check3 : Bool :=
  decide frames.Nodup && frames.all normOk && pairs.length == pairIdx.length &&
    (pairs.zip pairIdx).all (fun x => pairOk x.1.1 x.1.2 (flatTab.getD x.2 ([], []))) &&
    triOk && duoOk

set_option maxRecDepth 100000 in
/-- **The finite test holds** (kernel evaluation, no `native_decide`). -/
theorem check3_ok : check3 = true := by decide +kernel

theorem check3_parts : frames.Nodup ∧ frames.all normOk = true ∧
    pairs.length = pairIdx.length ∧
    (pairs.zip pairIdx).all (fun x => pairOk x.1.1 x.1.2 (flatTab.getD x.2 ([], []))) = true ∧
    triOk = true ∧ duoOk = true := by
  have h := check3_ok
  simp only [check3, Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq] at h
  obtain ⟨⟨⟨⟨⟨h1, h2⟩, h3⟩, h4⟩, h5⟩, h6⟩ := h
  exact ⟨h1, h2, h3, h4, h5, h6⟩

theorem norm_bits {f : ℕ × ℕ} (hf : f ∈ frames) :
    nkey f ≠ (0, 0, 0) ∧ ∀ a : Fin 3, nrmP f a = 0 ∨ nrmP f a = 1 := by
  have h := List.all_eq_true.1 check3_parts.2.1 f hf
  simp only [normOk, Bool.and_eq_true, bne_iff_ne, ne_eq, decide_eq_true_eq] at h
  obtain ⟨⟨⟨h0, ha⟩, hb⟩, hc⟩ := h
  refine ⟨h0, fun a => ?_⟩
  fin_cases a
  · show nrmP f 0 = 0 ∨ nrmP f 0 = 1; omega
  · show nrmP f 1 = 0 ∨ nrmP f 1 = 1; omega
  · show nrmP f 2 = 0 ∨ nrmP f 2 = 1; omega

theorem exists_one {f : ℕ × ℕ} (hf : f ∈ frames) : ∃ a : Fin 3, nrmP f a = 1 := by
  obtain ⟨h0, hb⟩ := norm_bits hf
  by_contra hne
  push Not at hne
  apply h0
  have z (a : Fin 3) : nrmP f a = 0 := (hb a).resolve_right (hne a)
  have z0 := z 0; have z1 := z 1; have z2 := z 2
  simp only [Fin.isValue, Fin.val_zero, Fin.val_one, Fin.val_two] at z0 z1 z2
  simp [nkey, z0, z1, z2]

theorem exists_zip {α β : Type*} {l₁ : List α} {l₂ : List β} (h : l₁.length = l₂.length) {x : α}
    (hx : x ∈ l₁) : ∃ y, (x, y) ∈ l₁.zip l₂ := by
  obtain ⟨i, hi, rfl⟩ := List.getElem_of_mem hx
  have hi' : i < (l₁.zip l₂).length := by rw [List.length_zip]; omega
  have := List.getElem_mem hi'
  rw [List.getElem_zip] at this
  exact ⟨_, this⟩

theorem pair_data {f₁ f₂ : ℕ × ℕ} (h₁ : f₁ ∈ frames) (h₂ : f₂ ∈ frames) (h : f₁ ≠ f₂) :
    ∃ e : List (ℕ × ℕ) × List ℕ, pairOk f₁ f₂ e = true := by
  obtain ⟨-, -, hlen, hall, -⟩ := check3_parts
  have hp : (f₁, f₂) ∈ pairs := by
    unfold pairs
    exact List.mem_flatMap.2 ⟨f₁, h₁, List.mem_map.2 ⟨f₂, List.mem_filter.2
      ⟨h₂, decide_eq_true (Ne.symm h)⟩, rfl⟩⟩
  obtain ⟨y, hy⟩ := exists_zip hlen hp
  have hok := List.all_eq_true.1 hall _ hy
  exact ⟨flatTab.getD y ([], []), hok⟩

end Finite

/-! ## Dot's lemma -/

section Core

variable {K : Type*} [Field K]

/-- `X = p + τ q`. -/
def Xv (τ : K) (f : ℕ × ℕ) : Fin 3 → K := fun a => bpE τ (xP f a)

/-- `(1, X)`. -/
def augv (τ : K) (f : ℕ × ℕ) : Fin 4 → K := fun b => bpE τ (augP f b)

/-- `N ⊗ (1, X)`. -/
def momv (τ : K) (f : ℕ × ℕ) : Fin 12 → K := fun c => bpE τ (momP f c)

/-- The cross product in characteristic two. -/
def crsK (u v : Fin 3 → K) : Fin 3 → K :=
  ![u 1 * v 2 + u 2 * v 1, u 2 * v 0 + u 0 * v 2, u 0 * v 1 + u 1 * v 0]

theorem crsK_eval (h2 : (2 : K) = 0) (τ : K) (f₁ f₂ : ℕ × ℕ) (a : Fin 3) :
    bpE τ (crsP (xP f₁) (xP f₂) a) = crsK (Xv τ f₁) (Xv τ f₂) a := by
  fin_cases a <;> simp [crsP, crsK, Xv, bpE_xor h2, bpE_clmul h2]

theorem tp_eval (h2 : (2 : K) = 0) (τ : K) (f₁ f₂ f : ℕ × ℕ) :
    bpE τ (tpP f₁ f₂ f) = ∑ a, Xv τ f a * crsK (Xv τ f₁) (Xv τ f₂) a := by
  simp only [tpP, bpE_xor h2, bpE_clmul h2, Fin.sum_univ_three]
  rw [← crsK_eval h2 τ f₁ f₂ 0, ← crsK_eval h2 τ f₁ f₂ 1, ← crsK_eval h2 τ f₁ f₂ 2]
  rfl

theorem dot_crsK_left (h2 : (2 : K) = 0) (u v : Fin 3 → K) : ∑ a, u a * crsK u v a = 0 := by
  simp only [Fin.sum_univ_three, crsK]
  simp
  linear_combination (u 0 * u 1 * v 2 + u 0 * u 2 * v 1 + u 1 * u 2 * v 0) * h2

theorem dot_crsK_right (h2 : (2 : K) = 0) (u v : Fin 3 → K) : ∑ a, v a * crsK u v a = 0 := by
  simp only [Fin.sum_univ_three, crsK]
  simp
  linear_combination (v 0 * u 1 * v 2 + v 1 * u 2 * v 0 + v 2 * u 0 * v 1) * h2

/-- A nonzero cross product forces independence. -/
theorem indep_of_crsK (h2 : (2 : K) = 0) {u v : Fin 3 → K} (h : crsK u v ≠ 0) :
    LinearIndependent K ![u, v] := by
  rw [LinearIndependent.pair_iff]
  intro s t hst
  have e (i : Fin 3) : s * u i + t * v i = 0 := by
    have := congrFun hst i
    simpa using this
  obtain ⟨a, ha⟩ := Function.ne_iff.1 h
  have hs : s * crsK u v a = 0 := by
    fin_cases a
    · show s * (u 1 * v 2 + u 2 * v 1) = 0
      linear_combination v 2 * e 1 + v 1 * e 2 - t * v 1 * v 2 * h2
    · show s * (u 2 * v 0 + u 0 * v 2) = 0
      linear_combination v 0 * e 2 + v 2 * e 0 - t * v 2 * v 0 * h2
    · show s * (u 0 * v 1 + u 1 * v 0) = 0
      linear_combination v 1 * e 0 + v 0 * e 1 - t * v 0 * v 1 * h2
  have ht : t * crsK u v a = 0 := by
    fin_cases a
    · show t * (u 1 * v 2 + u 2 * v 1) = 0
      linear_combination u 1 * e 2 + u 2 * e 1 - s * u 1 * u 2 * h2
    · show t * (u 2 * v 0 + u 0 * v 2) = 0
      linear_combination u 2 * e 0 + u 0 * e 2 - s * u 2 * u 0 * h2
    · show t * (u 0 * v 1 + u 1 * v 0) = 0
      linear_combination u 0 * e 1 + u 1 * e 0 - s * u 0 * u 1 * h2
  simp only [Pi.zero_apply] at ha
  exact ⟨(mul_eq_zero.1 hs).resolve_right ha, (mul_eq_zero.1 ht).resolve_right ha⟩

theorem mem_span_pair_dot (h2 : (2 : K) = 0) {u v w : Fin 3 → K}
    (hw : w ∈ Submodule.span K (Set.range ![u, v])) : ∑ a, w a * crsK u v a = 0 := by
  rw [Matrix.range_cons, Matrix.range_cons, Matrix.range_empty, Set.union_empty,
    Set.union_singleton, Set.pair_comm, Submodule.mem_span_pair] at hw
  obtain ⟨s, t, rfl⟩ := hw
  have e1 := dot_crsK_left h2 u v
  have e2 := dot_crsK_right h2 u v
  simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, add_mul, Finset.sum_add_distrib,
    mul_assoc, ← Finset.mul_sum] at e1 e2 ⊢
  rw [e1, e2]; ring

theorem bpE_bit01 (τ : K) {n : ℕ} (h : n = 0 ∨ n = 1) : bpE τ n = if n = 1 then 1 else 0 := by
  rcases h with rfl | rfl
  · simp [bpE_zero]
  · simp [bpE_one]

/-- On a common normal with coordinate `a` equal to one, block `a` of the moment column is the
augmented column. -/
theorem momv_block (h2 : (2 : K) = 0) (τ : K) (f : ℕ × ℕ) (a : Fin 3) (ha : nrmP f a = 1)
    (b : Fin 4) : momv τ f ⟨4 * a + b, by omega⟩ = augv τ f b := by
  simp only [momv, momP, augv]
  have e1 : (4 * (a : ℕ) + b) / 4 = a := by omega
  have e2 : (4 * (a : ℕ) + b) % 4 = b := by omega
  rw [e1, e2, bpE_clmul h2, ha, bpE_one, one_mul]

/-- With a common normal, independence of the augmented columns gives independence of the
moment columns. -/
theorem mom_indep_of_aug (h2 : (2 : K) = 0) (τ : K) {ι : Type*} (fr : ι → ℕ × ℕ) (a : Fin 3)
    (ha : ∀ i, nrmP (fr i) a = 1) (h : LinearIndependent K (fun i => augv τ (fr i))) :
    LinearIndependent K (fun i => momv τ (fr i)) := by
  let L : (Fin 12 → K) →ₗ[K] (Fin 4 → K) :=
    LinearMap.funLeft K K (fun b : Fin 4 => (⟨4 * a + b, by omega⟩ : Fin 12))
  apply LinearIndependent.of_comp L
  convert h using 1
  funext i
  funext b
  exact momv_block h2 τ (fr i) a (ha i) b

/-- **Dot's lemma** (§3.2). Let `T` be a finite set of raw binary frames whose values `X` span at
most a plane and whose moment columns `N ⊗ (1, X)` are linearly dependent. Then all frames of `T`
have the same normal, `T` has at least four frames, and any three different frames of `T` have
independent augmented columns `(1, X)`. -/
theorem sec3_core (h2 : (2 : K) = 0) {τ : K} (hτ : ∀ n, n ≠ 0 → bpE τ n ≠ 0)
    (T : Finset (ℕ × ℕ)) (hT : ∀ f ∈ T, f ∈ frames)
    (hX : finrank K (Submodule.span K (Xv τ '' (T : Set (ℕ × ℕ)))) ≤ 2)
    (hdep : ¬ LinearIndepOn K (momv τ) (T : Set (ℕ × ℕ))) :
    4 ≤ T.card ∧ (∃ f₀ ∈ T, ∀ f ∈ T, nkey f = nkey f₀) ∧
      ∀ f ∈ T, ∀ g ∈ T, ∀ h ∈ T, f ≠ g → f ≠ h → g ≠ h →
        LinearIndependent K ![augv τ f, augv τ g, augv τ h] := by
  obtain ⟨hnd, -, -, -, htri, hduo⟩ := check3_parts
  -- a single moment column is nonzero
  have single (f : ℕ × ℕ) (hf : f ∈ frames) : momv τ f ≠ 0 := by
    obtain ⟨a, ha⟩ := exists_one hf
    intro hz
    have e := momv_block h2 τ f a ha 0
    rw [hz] at e
    simp [augv, augP, bpE_one] at e
  by_cases hc1 : T.card ≤ 1
  · exfalso
    apply hdep
    rcases Finset.card_le_one_iff_subset_singleton.1 hc1 with ⟨f, hf⟩
    rcases Finset.subset_singleton_iff.1 hf with h0 | h0
    · simp [h0, linearIndepOn_empty]
    · subst h0
      simp only [Finset.coe_singleton]
      exact (linearIndepOn_singleton_iff K).2 (single f (hT f (by simp)))
  obtain ⟨f₁, hf₁, f₂, hf₂, h12⟩ := Finset.one_lt_card.1 (show 1 < T.card by omega)
  obtain ⟨e, he⟩ := pair_data (hT f₁ hf₁) (hT f₂ hf₂) h12
  simp only [pairOk, Bool.and_eq_true, Bool.or_eq_true, beq_iff_eq] at he
  obtain ⟨⟨hcr, hfl⟩, hcase⟩ := he
  -- `X(f₁)`, `X(f₂)` are independent
  have hcrK : crsK (Xv τ f₁) (Xv τ f₂) ≠ 0 := by
    intro h0
    have z (a : Fin 3) : crsP (xP f₁) (xP f₂) a = 0 := by
      by_contra hne
      apply hτ _ hne
      rw [crsK_eval h2, h0]; rfl
    simp only [crsNZ, Bool.or_eq_true, bne_iff_ne, ne_eq] at hcr
    rcases hcr with (h | h) | h
    · exact h (z 0)
    · exact h (z 1)
    · exact h (z 2)
  have hind := indep_of_crsK h2 hcrK
  -- every `X(f)`, `f ∈ T`, lies in the plane of `X(f₁)`, `X(f₂)`
  set S := Submodule.span K (Xv τ '' (T : Set (ℕ × ℕ)))
  set W := Submodule.span K (Set.range ![Xv τ f₁, Xv τ f₂])
  have hWS : W ≤ S := by
    rw [Submodule.span_le]
    rintro _ ⟨i, rfl⟩
    fin_cases i
    · exact Submodule.subset_span ⟨f₁, hf₁, rfl⟩
    · exact Submodule.subset_span ⟨f₂, hf₂, rfl⟩
  have hW2 : finrank K W = 2 := by
    rw [finrank_span_eq_card hind]; simp
  have hWeq : W = S := Submodule.eq_of_le_of_finrank_le hWS (by omega)
  have hflat (f : ℕ × ℕ) (hf : f ∈ T) : f ∈ e.1 := by
    have hmem : Xv τ f ∈ W := by rw [hWeq]; exact Submodule.subset_span ⟨f, hf, rfl⟩
    have hd := mem_span_pair_dot h2 hmem
    rw [← tp_eval h2] at hd
    have hz : tpP f₁ f₂ f = 0 := by
      by_contra hne; exact hτ _ hne hd
    rw [← hfl]
    simp [flatOf, List.mem_filter, hT f hf, hz]
  have hnde : e.1.Nodup := by rw [← hfl]; exact hnd.filter _
  rcases hcase with hline | hcert
  · -- a Fano line: common normal
    have hn0 (f : ℕ × ℕ) (hf : f ∈ T) : nkey f = nkey (e.1.headD (0, 0)) := by
      have := List.all_eq_true.1 hline f (hflat f hf)
      simpa using this
    have hn (f : ℕ × ℕ) (hf : f ∈ T) : nkey f = nkey f₁ := by
      rw [hn0 f hf, hn0 f₁ hf₁]
    obtain ⟨a, ha⟩ := exists_one (hT f₁ hf₁)
    have hna (f : ℕ × ℕ) (hf : f ∈ T) : nrmP f a = 1 := by
      have e := hn f hf
      simp only [nkey, Prod.mk.injEq] at e
      fin_cases a
      · rw [← ha]; exact e.1
      · rw [← ha]; exact e.2.1
      · rw [← ha]; exact e.2.2
    have hcls (f g : ℕ × ℕ) (hf : f ∈ T) (hg : g ∈ T) : g ∈ classOf f := by
      simp [classOf, List.mem_filter, hT g hg, hn f hf, hn g hg]
    have aug3 : ∀ f ∈ T, ∀ g ∈ T, ∀ h ∈ T, f ≠ g → f ≠ h → g ≠ h →
        LinearIndependent K ![augv τ f, augv τ g, augv τ h] := by
      intro f hf g hg h hh hfg hfh hgh
      have hc := List.all_eq_true.1 (List.all_eq_true.1 (List.all_eq_true.1 htri f (hT f hf))
        g (hcls f g hf hg)) h (hcls f h hf hh)
      simp only [Bool.or_eq_true, beq_iff_eq, hfg, hfh, hgh, false_or] at hc
      have li := indep_of_cert h2 hτ hc
      convert li using 1
      funext i
      fin_cases i <;> rfl
    refine ⟨?_, ⟨f₁, hf₁, hn⟩, aug3⟩
    by_contra hlt
    apply hdep
    have hcard : T.card = 2 ∨ T.card = 3 := by omega
    rcases hcard with hc | hc
    · obtain ⟨f, g, hfg, rfl⟩ := Finset.card_eq_two.1 hc
      have hf : f ∈ ({f, g} : Finset (ℕ × ℕ)) := by simp
      have hg : g ∈ ({f, g} : Finset (ℕ × ℕ)) := by simp
      have hcert := List.all_eq_true.1 (List.all_eq_true.1 hduo f (hT f hf)) g (hcls f g hf hg)
      simp only [Bool.or_eq_true, beq_iff_eq, hfg, false_or] at hcert
      have li := indep_of_cert h2 hτ hcert
      have lm := mom_indep_of_aug h2 τ ([f, g].get) a (fun i => by
        fin_cases i
        · exact hna f hf
        · exact hna g hg) li
      have := linearIndepOn_of_list (v := momv τ) (by simp [hfg]) lm
      convert this using 2
      ext x; simp
    · obtain ⟨f, g, h, hfg, hfh, hgh, rfl⟩ := Finset.card_eq_three.1 hc
      have hf : f ∈ ({f, g, h} : Finset (ℕ × ℕ)) := by simp
      have hg : g ∈ ({f, g, h} : Finset (ℕ × ℕ)) := by simp
      have hh : h ∈ ({f, g, h} : Finset (ℕ × ℕ)) := by simp
      have hcert := List.all_eq_true.1 (List.all_eq_true.1 (List.all_eq_true.1 htri f (hT f hf))
        g (hcls f g hf hg)) h (hcls f h hf hh)
      simp only [Bool.or_eq_true, beq_iff_eq, hfg, hfh, hgh, false_or] at hcert
      have li := indep_of_cert h2 hτ hcert
      have lm := mom_indep_of_aug h2 τ ([f, g, h].get) a (fun i => by
        fin_cases i
        · exact hna f hf
        · exact hna g hg
        · exact hna h hh) li
      have := linearIndepOn_of_list (v := momv τ) (by simp [hfg, hfh, hgh]) lm
      convert this using 2
      ext x; simp
  · -- an independent flat
    exfalso
    apply hdep
    simp only [sigCert, Bool.and_eq_true, beq_iff_eq, List.all_eq_true, decide_eq_true_eq,
      bne_iff_ne, ne_eq] at hcert
    obtain ⟨⟨hlen, hlt⟩, hdet⟩ := hcert
    have li := indep_of_sig h2 hτ (m := 12) (vf := momP) e.2 hlen hlt hdet
    have hl := linearIndepOn_of_list (v := momv τ) hnde (by convert li using 1; funext i c; rfl)
    exact hl.mono fun f hf => hflat f hf

/-- **Dot §3.3, case `u = 0`.** If the `X` of `T` span at most a plane and the augmented columns
`(1, X)` have rank at most two, the moment columns are independent. -/
theorem sec3_aug (h2 : (2 : K) = 0) {τ : K} (hτ : ∀ n, n ≠ 0 → bpE τ n ≠ 0)
    (T : Finset (ℕ × ℕ)) (hT : ∀ f ∈ T, f ∈ frames)
    (hX : finrank K (Submodule.span K (Xv τ '' (T : Set (ℕ × ℕ)))) ≤ 2)
    (haug : finrank K (Submodule.span K (augv τ '' (T : Set (ℕ × ℕ)))) ≤ 2) :
    LinearIndepOn K (momv τ) (T : Set (ℕ × ℕ)) := by
  by_contra hdep
  obtain ⟨h4, -, h3⟩ := sec3_core h2 hτ T hT hX hdep
  obtain ⟨U, hU, hU3⟩ := Finset.exists_subset_card_eq (show 3 ≤ T.card by omega)
  obtain ⟨f, g, h, hfg, hfh, hgh, rfl⟩ := Finset.card_eq_three.1 hU3
  have li := h3 f (hU (by simp)) g (hU (by simp)) h (hU (by simp)) hfg hfh hgh
  have hle : Submodule.span K (Set.range ![augv τ f, augv τ g, augv τ h]) ≤
      Submodule.span K (augv τ '' (T : Set (ℕ × ℕ))) := by
    rw [Submodule.span_le]
    rintro _ ⟨i, rfl⟩
    fin_cases i
    · exact Submodule.subset_span ⟨f, hU (by simp), rfl⟩
    · exact Submodule.subset_span ⟨g, hU (by simp), rfl⟩
    · exact Submodule.subset_span ⟨h, hU (by simp), rfl⟩
  have := Submodule.finrank_mono hle
  rw [finrank_span_eq_card li] at this
  simp at this
  omega

end Core

end YangBounds.E11EndtestDrei
