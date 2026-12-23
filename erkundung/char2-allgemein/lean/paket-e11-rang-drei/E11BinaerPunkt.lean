module

public import YangBounds.E11RangDrei

@[expose] public section

/-! # E₁₁, the case `(k, L) = (11, 21)` with `u = 2`: rank three with a binary common zero

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source: `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §4, eighth paragraph ("Ist d binär,
sind x,y fest wählbar. Auf einer Ω-Stelle mit Rohgerade nicht durch d …"), and the section
"Nächster Schritt (genau benannt)" of `erkundung/char2-allgemein/opus-lean-e11-rang-drei.md`.

* `cross_raw`: the local model at every place. `ã × b̃ = det T · ℓ⁻² · (p' × q')` where `p'`, `q'`
  are the two columns of the binary coefficient matrix `c_t` (the raw line at `t`).
* `aT_raw`: `ã = (g₀ p' + g₁ q') / ℓ` with `g_b = T_{0b} + z T_{1b}`.
* `cubic_coeffs`, `lin_sq_zero`, `deg_neg_one`: the divisibility step in `k[z]` ("Die drei
  quadratischen Produkte haben keinen gemeinsamen Teiler, also muss der rationale homogene
  Faktor c vom Grad −1 null sein").
* `perp_basis`, `mem_span_of_perp`: for a binary common zero the preimage contains two constant
  vectors ("Ist d binär, sind x,y fest wählbar").
* `IsConstMat`: `N` is a fixed matrix of linear forms on the original right rows, up to one
  common scalar (Astra: "feste symmetrische Matrix M von linearen Formen auf W").
* `rank_three_binary_false_of_const`, `rank_three_false_of_const`: rank three is impossible for a
  fixed `N`. Whether `N` can be chosen fixed is Astra's step 2(b) (fixed right spaces `W_P`); it
  is not proved here.
-/

noncomputable section

namespace YangBounds.E11BinaerPunkt

open Module S4BedingterAusschluss K327 Fam Fam3
open MovingFrame (mulP1 HP Hsp Tsp piU mem_Hsp mem_piU mul_mem_mulP1)
open E11Elf (crs3 Par)
open E11RangDrei (nFun)
open scoped Matrix

universe u

/-! ## The divisibility step in `k[z]` -/

section Divis

variable {k : Type u} [Field k]

local notation "F" => RatFunc k
local notation "ι" => algebraMap k (RatFunc k)

/-- `1, z, z², z³` are linearly independent over `k`. -/
theorem cubic_coeffs {c₀ c₁ c₂ c₃ : k}
    (h : ι c₀ + Slope.z k * ι c₁ + Slope.z k ^ 2 * ι c₂ + Slope.z k ^ 3 * ι c₃ = 0) :
    c₀ = 0 ∧ c₁ = 0 ∧ c₂ = 0 ∧ c₃ = 0 := by
  let P : Polynomial k := Polynomial.C c₀ + Polynomial.X * Polynomial.C c₁ +
    Polynomial.X ^ 2 * Polynomial.C c₂ + Polynomial.X ^ 3 * Polynomial.C c₃
  have hemb : algebraMap (Polynomial k) F P =
      ι c₀ + Slope.z k * ι c₁ + Slope.z k ^ 2 * ι c₂ + Slope.z k ^ 3 * ι c₃ := by
    simp only [P, map_add, map_mul, map_pow, RatFunc.algebraMap_C, RatFunc.algebraMap_X,
      Slope.z, RatFunc.algebraMap_eq_C]
  have hP : P = 0 := (RatFunc.algebraMap_injective k) (by rw [map_zero, hemb, h])
  have e0 := congrArg (fun f : Polynomial k => f.coeff 0) hP
  have e1 := congrArg (fun f : Polynomial k => f.coeff 1) hP
  have e2 := congrArg (fun f : Polynomial k => f.coeff 2) hP
  have e3 := congrArg (fun f : Polynomial k => f.coeff 3) hP
  simp [P, Polynomial.coeff_C, Polynomial.coeff_X_pow, Polynomial.coeff_X] at e0 e1 e2 e3
  exact ⟨e0, e1, e2, e3⟩

/-- **No common divisor** (characteristic two): if `A = a₀ + z a₁`, `B = b₀ + z b₁` are
independent and `L₁ B² = L₃ A²` with `L₁ = l₀ + z l₁`, `L₃ = m₀ + z m₁`, then `L₁ = 0`. -/
theorem lin_sq_zero (h2 : (2 : k) = 0) {a₀ a₁ b₀ b₁ l₀ l₁ m₀ m₁ : k}
    (hD : a₀ * b₁ - a₁ * b₀ ≠ 0)
    (h : (ι l₀ + Slope.z k * ι l₁) * (ι b₀ + Slope.z k * ι b₁) ^ 2 =
      (ι m₀ + Slope.z k * ι m₁) * (ι a₀ + Slope.z k * ι a₁) ^ 2) :
    l₀ = 0 ∧ l₁ = 0 := by
  obtain ⟨c0, c1, c2, c3⟩ := cubic_coeffs (k := k)
    (c₀ := l₀ * b₀ ^ 2 - m₀ * a₀ ^ 2)
    (c₁ := l₁ * b₀ ^ 2 + 2 * l₀ * b₀ * b₁ - m₁ * a₀ ^ 2 - 2 * m₀ * a₀ * a₁)
    (c₂ := l₀ * b₁ ^ 2 + 2 * l₁ * b₀ * b₁ - m₀ * a₁ ^ 2 - 2 * m₁ * a₀ * a₁)
    (c₃ := l₁ * b₁ ^ 2 - m₁ * a₁ ^ 2) (by
      simp only [map_sub, map_add, map_mul, map_pow, map_ofNat]
      linear_combination h)
  have hD2 : (a₀ * b₁ - a₁ * b₀) ^ 2 ≠ 0 := pow_ne_zero 2 hD
  constructor
  · have e : l₀ * (a₀ * b₁ - a₁ * b₀) ^ 2 = 0 := by
      linear_combination a₀ ^ 2 * c2 + a₁ ^ 2 * c0 +
        (m₀ * a₀ ^ 2 * a₁ ^ 2 - a₀ ^ 2 * l₁ * b₀ * b₁ + m₁ * a₀ ^ 3 * a₁ -
          l₀ * a₀ * a₁ * b₀ * b₁) * h2
    exact (mul_eq_zero.1 e).resolve_right hD2
  · have e : l₁ * (a₀ * b₁ - a₁ * b₀) ^ 2 = 0 := by
      linear_combination a₀ ^ 2 * c3 + a₁ ^ 2 * c1 +
        (m₁ * a₀ ^ 2 * a₁ ^ 2 - a₁ ^ 2 * l₀ * b₀ * b₁ + m₀ * a₀ * a₁ ^ 3 -
          l₁ * a₀ * a₁ * b₀ * b₁) * h2
    exact (mul_eq_zero.1 e).resolve_right hD2

/-- **The factor of degree `−1` vanishes** (Astra §4, eighth paragraph). Let `A`, `B` be
independent linear polynomials in `z`, `ℓ ≠ 0`, and `h, h' ∈ F` with `B h = A h'` (the matrix is
`c (A, B)ᵀ (A, B)` with `c = h/A`). If `A h / ℓ` and `B h' / ℓ` are a common multiple `μ` of
linear polynomials in `z` (the diagonal entries are linear in `(s, t)`), then `h = 0`. -/
theorem deg_neg_one (h2 : (2 : k) = 0) {a₀ a₁ b₀ b₁ l₀ l₁ m₀ m₁ : k}
    (hD : a₀ * b₁ - a₁ * b₀ ≠ 0) {ℓ μ h h' : F}
    (hA : (ι a₀ + Slope.z k * ι a₁) * h = ℓ * (μ * (ι l₀ + Slope.z k * ι l₁)))
    (hB : (ι b₀ + Slope.z k * ι b₁) * h' = ℓ * (μ * (ι m₀ + Slope.z k * ι m₁)))
    (hrel : (ι b₀ + Slope.z k * ι b₁) * h = (ι a₀ + Slope.z k * ι a₁) * h') : h = 0 := by
  set A := ι a₀ + Slope.z k * ι a₁ with hAdef
  set B := ι b₀ + Slope.z k * ι b₁ with hBdef
  have hA0 : A ≠ 0 := Slope.Binary.lin_ne_zero (by
    by_contra hc
    push Not at hc
    apply hD
    rw [hc.1, hc.2]
    ring)
  have key : ℓ * μ * ((ι l₀ + Slope.z k * ι l₁) * B ^ 2 - (ι m₀ + Slope.z k * ι m₁) * A ^ 2) =
      0 := by
    linear_combination -B ^ 2 * hA + A ^ 2 * hB + A * B * hrel
  by_cases hμ : ℓ * μ = 0
  · have e : A * h = 0 := by rw [hA, ← mul_assoc, hμ, zero_mul]
    exact (mul_eq_zero.1 e).resolve_left hA0
  · have e := (mul_eq_zero.1 key).resolve_left hμ
    obtain ⟨hl0, hl1⟩ := lin_sq_zero h2 hD (sub_eq_zero.1 e)
    have e2 : A * h = 0 := by rw [hA, hl0, hl1]; simp
    exact (mul_eq_zero.1 e2).resolve_left hA0

end Divis

/-! ## Vectors orthogonal to a point -/

section Perp

variable {K : Type*} [Field K]

/-- The dot product `u · v`. -/
theorem Lf_comm (u v : Fin 3 → K) : E11Quadrik.Lf u v = E11Quadrik.Lf v u := by
  simp only [E11Quadrik.Lf]; ring

/-- `(P × u) × (P × v) = (P · (u × v)) P`. -/
theorem crs3_crs3 (P u v : Fin 3 → K) :
    crs3 (crs3 P u) (crs3 P v) = E11Quadrik.Lf P (crs3 u v) • P := by
  funext i; fin_cases i <;> simp [crs3, E11Quadrik.Lf] <;> ring

theorem Lf_crs3_self (P u : Fin 3 → K) : E11Quadrik.Lf (crs3 P u) P = 0 := by
  simp [crs3, E11Quadrik.Lf]; ring

/-- **Two vectors orthogonal to a nonzero `P` with cross product a nonzero multiple of `P`.** -/
theorem perp_basis {P : Fin 3 → K} (hP : P ≠ 0) :
    ∃ u v : Fin 3 → K, E11Quadrik.Lf u P = 0 ∧ E11Quadrik.Lf v P = 0 ∧
      ∃ lam : K, lam ≠ 0 ∧ crs3 u v = lam • P := by
  obtain ⟨i, hi⟩ := Function.ne_iff.1 hP
  refine ⟨crs3 P (Pi.single (i + 1) 1), crs3 P (Pi.single (i + 2) 1), Lf_crs3_self _ _,
    Lf_crs3_self _ _, P i, hi, ?_⟩
  rw [crs3_crs3]
  congr 1
  fin_cases i <;> simp [crs3, E11Quadrik.Lf]

/-- **Cramer**: a vector orthogonal to `u × v ≠ 0` lies in the span of `u`, `v`. -/
theorem mem_span_of_perp {u v w : Fin 3 → K} {i : Fin 3} (hi : crs3 u v i ≠ 0)
    (hw : E11Quadrik.Lf (crs3 u v) w = 0) :
    w = ((crs3 u v i)⁻¹ * crs3 w v i) • u + ((crs3 u v i)⁻¹ * crs3 u w i) • v := by
  have key : ∀ j, crs3 u v i * w j = crs3 w v i * u j + crs3 u w i * v j := by
    intro j
    simp only [E11Quadrik.Lf, crs3, Matrix.cons_val, Fin.isValue] at hw
    fin_cases i <;> fin_cases j <;>
      simp only [crs3, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Fin.isValue,
        Matrix.cons_val] <;>
      first | linear_combination hw | linear_combination -hw | ring
  funext j
  simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
  rw [mul_assoc, mul_assoc, ← mul_add, ← key j, ← mul_assoc, inv_mul_cancel₀ hi, one_mul]

end Perp

/-! ## Linear polynomials in `z` -/

section LinZ

variable (k : Type u) [Field k]

/-- The `k`-span of `1` and `z` in `k(z)`: the values of linear forms on the path `(1, z)`. -/
def LinZ : Submodule k (RatFunc k) := Submodule.span k {1, Slope.z k}

variable {k}

theorem mem_LinZ {f : RatFunc k} :
    f ∈ LinZ k ↔ ∃ l₀ l₁ : k, f = algebraMap k (RatFunc k) l₀ + Slope.z k * algebraMap k (RatFunc k) l₁ := by
  rw [LinZ, Submodule.mem_span_pair]
  constructor
  · rintro ⟨a, b, rfl⟩
    exact ⟨a, b, by rw [Algebra.smul_def, Algebra.smul_def, mul_one, mul_comm]⟩
  · rintro ⟨a, b, rfl⟩
    exact ⟨a, b, by rw [Algebra.smul_def, Algebra.smul_def, mul_one, mul_comm]⟩

end LinZ

/-! ## The local model at the places, in frame coordinates -/

section Frame

variable {k : Type u} [Field k] {alg : BilinearAlgorithm k 3 2 11 54}
  {M : BilinearAlgorithm (RatFunc k) 3 2 11 54}
  {c : Fin 54 → Fin 3 → Fin 2 → k} {S : Matrix (Fin 3) (Fin 3) k}
  {T : Matrix (Fin 2) (Fin 2) k} {ν : Fin 54 → k}

local notation "F" => RatFunc k
local notation "V" => (Fin 54 → RatFunc k)
local notation "ι" => algebraMap k (RatFunc k)
local notation "ã" => E11Rahmen.aT c S T
local notation "Hᴱ" => Hsp (aVec M) (Jspace M)
local notation "HP₁ᴱ" => mulP1 (aVec M) (Hsp (aVec M) (Jspace M))

/-- The normal `p' × q'` of the raw line at `t`: `p'`, `q'` are the columns of `c_t`. -/
def nRaw (c : Fin 54 → Fin 3 → Fin 2 → k) (t : Fin 54) : Fin 3 → k :=
  crs3 (fun a => c t a 0) (fun a => c t a 1)

/-- `ã = (g₀ p' + g₁ q') / ℓ`: the left value lies on the raw line, linear in `(g₀, g₁)`. -/
theorem aT_raw (a : Fin 3) (t : Fin 54) :
    ã a t = (ι (c t a 0) * Slope.Binary.gRow T 0 + ι (c t a 1) * Slope.Binary.gRow T 1) *
      (E11Rahmen.ell c S T t)⁻¹ := by
  simp only [E11Rahmen.aT, E11Rahmen.wv, Fin.sum_univ_two, div_eq_mul_inv]

/-- **Local model** (Astra §2, "a×b proportional zur binären Normalen N_t mal λ⁻²"): at every
place `ã × b̃ = det T · ℓ⁻² · (p' × q')`. -/
theorem cross_raw (i : Fin 3) (t : Fin 54) :
    MovingFrame.cross F ã (E11Rahmen.bT c S T) i t =
      ι T.det * ((E11Rahmen.ell c S T t)⁻¹ ^ 2 * ι (nRaw c t i)) := by
  fin_cases i <;>
    simp only [Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, MovingFrame.cross_apply, Pi.sub_apply,
      Pi.mul_apply, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.head_cons, Matrix.tail_cons, E11Rahmen.aT, E11Rahmen.bT, E11Rahmen.wv,
      E11Rahmen.qv, Fin.sum_univ_two, nRaw, crs3, Matrix.det_fin_two, Slope.Binary.gRow,
      map_sub, map_mul, Fin.isValue] <;> ring

/-- A constant linear form at `ã(t)`: `u · ã = (α₀ + z α₁) / ℓ`, with `(α₀, α₁) = T (u·p', u·q')`. -/
theorem Lf_aT (u : Fin 3 → k) (t : Fin 54) :
    E11Quadrik.Lf (fun i => ι (u i)) (fun a => ã a t) =
      (ι (E11Quadrik.Lf u (fun a => c t a 0) * T 0 0 + E11Quadrik.Lf u (fun a => c t a 1) * T 0 1) +
        Slope.z k * ι (E11Quadrik.Lf u (fun a => c t a 0) * T 1 0 +
          E11Quadrik.Lf u (fun a => c t a 1) * T 1 1)) * (E11Rahmen.ell c S T t)⁻¹ := by
  simp only [E11Quadrik.Lf, aT_raw, Slope.Binary.gRow, map_add, map_mul]
  ring

/-- `(u·p')(v·q') − (u·q')(v·p') = (u × v) · (p' × q')`. -/
theorem binet (u v p q : Fin 3 → k) :
    E11Quadrik.Lf u p * E11Quadrik.Lf v q - E11Quadrik.Lf u q * E11Quadrik.Lf v p =
      E11Quadrik.Lf (crs3 u v) (crs3 p q) := by
  simp only [E11Quadrik.Lf, crs3, Matrix.cons_val, Fin.isValue]
  ring

theorem bpt_map (p : Fin 7) : E11Quadrik.bpt F p = fun a => ι (E11Quadrik.bpt k p a) := by
  funext a
  fin_cases p <;> fin_cases a <;> simp [E11Quadrik.bpt]

theorem SF_mulVec_map (w : Fin 3 → k) :
    E11Rahmen.SF S *ᵥ (fun i => ι (w i)) = fun i => ι ((S *ᵥ w) i) := by
  funext i
  simp [Matrix.mulVec, dotProduct, E11Rahmen.SF_apply, map_sum, map_mul]

variable (M) in
/-- **A fixed matrix of linear forms on the right rows** (Astra §4: "feste symmetrische Matrix M
von linearen Formen auf W"), up to one common scalar `μ`: every entry is `μ` times a constant
combination of the row-one beta vectors, so at the place `t` it is `μ · Λ(q_t − z p_t)` with
`Λ` over `k`. -/
def IsConstMat (N : Fin 3 → Fin 3 → V) : Prop :=
  ∃ μ : F, ∃ Λ : Fin 3 → Fin 3 → Fin 11 → k, ∀ a b, N a b = μ • ∑ j, ι (Λ a b j) • qVec M j

/-- The entries of a fixed matrix are `μ` times linear polynomials in `z`. -/
theorem entry_LinZ (hm : Slope.Moves alg M) {Λ : Fin 11 → k} (t : Fin 54) :
    (∑ j, ι (Λ j) • qVec M j) t ∈ LinZ k := by
  rw [Finset.sum_apply]
  refine Submodule.sum_mem _ fun j _ => ?_
  rw [Pi.smul_apply, smul_eq_mul, hm.q_eq, Slope.qCoeff, Slope.pCoeff, mem_LinZ]
  refine ⟨Λ j * qVec alg j t, -(Λ j * pVec alg j t), ?_⟩
  simp only [map_mul, map_neg]
  ring

theorem crs3_map (u v : Fin 3 → k) :
    crs3 (fun i => ι (u i)) (fun i => ι (v i)) = fun i => ι (crs3 u v i) := by
  funext i; fin_cases i <;> simp [crs3]

/-- `Σ_k w_k g_k = (w · a) g₀` for `g = a·g₀`. -/
theorem sum_Dker {g : Fin 3 → V} (h0 : aVec M 0 = 1) (hg : ∀ l, g l = aVec M l * g 0)
    (w : Fin 3 → F) (t : Fin 54) :
    ∑ l, w l * g l t = E11Quadrik.Lf w (fun i => aVec M i t) * g 0 t := by
  have e0 : aVec M 0 t = 1 := congrFun h0 t
  rw [Fin.sum_univ_three, hg 1, hg 2]
  simp only [E11Quadrik.Lf, Pi.mul_apply, e0]
  ring

/-- **Rank three with a binary common zero is impossible for a fixed `N`** (Astra §4, eighth
paragraph). Let `N` be symmetric, of rank three, a fixed matrix of linear forms on the right rows
(`IsConstMat`), and `x, y` independent with `N x, N y ∈ a·H`. By `rank_three_binary_point` the
frame zero `x̃ × ỹ` is a multiple of a binary point `P`. Choose constant `x', y'` with
`x̃', ỹ' ⊥ P` ("x,y fest wählbar"); they lie in the preimage. `exists_omega_place` gives a place
`t ∉ Y` whose raw line misses `P` and with `h_{x'}(t) ≠ 0`. There `x'ᵀ N x' = (x̃'·ã) h_{x'}` and
`y'ᵀ N y' = (ỹ'·ã) h_{y'}` are `μ` times linear polynomials in `z`, while `x̃'·ã`, `ỹ'·ã` are
independent linear polynomials divided by `ℓ`; `deg_neg_one` gives `h_{x'}(t) = 0`. -/
theorem rank_three_binary_false_of_const (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {N : Fin 3 → Fin 3 → V} (hsym : ∀ k l, N l k = N k l) (hc : IsConstMat M N)
    (h3 : finrank F (LinearMap.range (Fintype.linearCombination F N)) = 3)
    {x y : Fin 3 → F} (hxy : crs3 x y ≠ 0)
    (hx : Fintype.linearCombination F N x ∈ E11Elf.Dker M)
    (hy : Fintype.linearCombination F N y ∈ E11Elf.Dker M) : False := by
  obtain ⟨h0, -⟩ := E11Bridge.e11_data hm hs hP
  set φ := Fintype.linearCombination F N with hφ
  obtain ⟨p₀, μ₀, hμ₀, hd⟩ :=
    E11RangDrei.rank_three_binary_point h2 hF hm hs hP hk hu hsym h3 hxy hx hy
  set P := E11Quadrik.bpt k p₀ with hPdef
  have hP0 : P ≠ 0 := E11RangDrei.bpt_ne_zero p₀
  obtain ⟨u, v, hu0, hv0, lam, hlam, huv⟩ := perp_basis hP0
  -- frame transport
  set ST : Matrix (Fin 3) (Fin 3) F := (E11Rahmen.SF S)ᵀ with hST
  have haS (t : Fin 54) : (fun i => aVec M i t) = ST *ᵥ (fun i => ã i t) := by
    funext i
    rw [E11Rahmen.aVec_eq hF hm i t]
    simp only [hST, Matrix.mulVec, dotProduct, Matrix.transpose_apply, E11Rahmen.SF_apply]
  have hLf (w : Fin 3 → F) (t : Fin 54) : E11Quadrik.Lf w (fun i => aVec M i t) =
      E11Quadrik.Lf (E11Rahmen.SF S *ᵥ w) (fun i => ã i t) := by
    rw [haS, hST, E11RangDrei.Lf_mulVec]
  have hSu : IsUnit (E11Rahmen.SF S) :=
    (Matrix.isUnit_iff_isUnit_det _).2 (E11Rahmen.isUnit_det_SF hF.2.1)
  have hinj : Function.Injective (E11Rahmen.SF S).mulVec :=
    Matrix.mulVec_injective_iff_isUnit.2 hSu
  have hSS : S * S⁻¹ = 1 := Matrix.mul_nonsing_inv _ (isUnit_iff_ne_zero.2 hF.2.1)
  have hback (w : Fin 3 → k) :
      E11Rahmen.SF S *ᵥ (fun i => ι ((S⁻¹ *ᵥ w) i)) = fun i => ι (w i) := by
    rw [SF_mulVec_map, Matrix.mulVec_mulVec, hSS, Matrix.one_mulVec]
  -- the constant vectors lie in the preimage
  set n := crs3 (E11Rahmen.SF S *ᵥ x) (E11Rahmen.SF S *ᵥ y) with hn
  have hn0 : n ≠ 0 := by rw [hd]; exact smul_ne_zero hμ₀ (E11RangDrei.bpt_ne_zero p₀)
  obtain ⟨i₀, hi₀⟩ := Function.ne_iff.1 hn0
  have hperp (w : Fin 3 → k) (hw : E11Quadrik.Lf w P = 0) :
      E11Quadrik.Lf n (fun i => ι (w i)) = 0 := by
    have e : E11Quadrik.Lf n (fun i => ι (w i)) = μ₀ * ι (E11Quadrik.Lf w P) := by
      rw [hd, bpt_map]
      simp only [E11Quadrik.Lf, Pi.smul_apply, smul_eq_mul, map_add, map_mul, hPdef]
      ring
    rw [e, hw, map_zero, mul_zero]
  have hmem (w : Fin 3 → k) (hw : E11Quadrik.Lf w P = 0) :
      φ (fun i => ι ((S⁻¹ *ᵥ w) i)) ∈ E11Elf.Dker M := by
    have hcr := mem_span_of_perp (u := E11Rahmen.SF S *ᵥ x) (v := E11Rahmen.SF S *ᵥ y)
      (w := fun i => ι (w i)) hi₀ (hperp w hw)
    have e : (fun i => ι ((S⁻¹ *ᵥ w) i)) =
        ((n i₀)⁻¹ * crs3 (fun i => ι (w i)) (E11Rahmen.SF S *ᵥ y) i₀) • x +
          ((n i₀)⁻¹ * crs3 (E11Rahmen.SF S *ᵥ x) (fun i => ι (w i)) i₀) • y := by
      apply hinj
      rw [hback, Matrix.mulVec_add, Matrix.mulVec_smul, Matrix.mulVec_smul]
      exact hcr
    rw [e, map_add, map_smul, map_smul]
    exact add_mem (Submodule.smul_mem _ _ hx) (Submodule.smul_mem _ _ hy)
  set x0 := S⁻¹ *ᵥ u with hx0
  set y0 := S⁻¹ *ᵥ v with hy0
  set x' : Fin 3 → F := fun i => ι (x0 i) with hx'
  set y' : Fin 3 → F := fun i => ι (y0 i) with hy'
  have hx'D : φ x' ∈ E11Elf.Dker M := hmem u hu0
  have hy'D : φ y' ∈ E11Elf.Dker M := hmem v hv0
  have hx'y' : crs3 x' y' ≠ 0 := by
    intro h0'
    have e := E11RangDrei.crs3_mulVec (E11Rahmen.SF S) x' y'
    rw [hback u, hback v, h0', Matrix.mulVec_zero, crs3_map, huv] at e
    apply smul_ne_zero hlam hP0
    funext a
    have := congrFun e a
    simpa using this
  -- the place
  obtain ⟨t, -, hct, hht⟩ := E11RangDrei.exists_omega_place hF hm hs hP h3 hx'y' hx'D hy'D
    (E11RangDrei.bpt_ne_zero (K := F) p₀)
  set ℓ := E11Rahmen.ell c S T t with hℓdef
  have hℓ : ℓ ≠ 0 := E11Rahmen.ell_ne hF hm t
  have hℓ' : ℓ * ℓ⁻¹ = 1 := mul_inv_cancel₀ hℓ
  have hPn : E11Quadrik.Lf P (nRaw c t) ≠ 0 := by
    intro h0'
    apply hct
    have e : ∑ i, E11Quadrik.bpt F p₀ i * MovingFrame.cross F ã (E11Rahmen.bT c S T) i t =
        ι T.det * (ℓ⁻¹ ^ 2 * ι (E11Quadrik.Lf P (nRaw c t))) := by
      simp only [cross_raw, bpt_map, Fin.sum_univ_three, E11Quadrik.Lf, map_add, map_mul, hPdef,
        hℓdef]
      ring
    rw [e, h0', map_zero, mul_zero, mul_zero]
  -- `h_{x'}`, `h_{y'}`
  have hxk := (E11Elf.mem_Dker_iff hm hs hP hx'D).2
  have hyk := (E11Elf.mem_Dker_iff hm hs hP hy'D).2
  -- the relation `(ỹ'·ã) h_{x'} = (x̃'·ã) h_{y'}`
  have hsp := congrFun (E11Elf.sym_pair hsym x' y') t
  simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul] at hsp
  rw [sum_Dker h0 hyk, sum_Dker h0 hxk, hLf, hLf, hback u, hback v] at hsp
  -- the diagonal entries
  obtain ⟨μ, Λ, hΛ⟩ := hc
  have hq (w : Fin 3 → k) : ∃ l₀ l₁ : k,
      ∑ a, ι (w a) * φ (fun i => ι (w i)) a t = μ * (ι l₀ + Slope.z k * ι l₁) := by
    have hL : ∑ a, ∑ b, (w a * w b) • (∑ j, ι (Λ b a j) • qVec M j) t ∈ LinZ k :=
      Submodule.sum_mem _ fun a _ => Submodule.sum_mem _ fun b _ =>
        Submodule.smul_mem _ _ (entry_LinZ hm t)
    obtain ⟨l₀, l₁, e⟩ := mem_LinZ.1 hL
    refine ⟨l₀, l₁, ?_⟩
    rw [← e, Finset.mul_sum]
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [hφ, Fintype.linearCombination_apply, Finset.sum_apply, Finset.sum_apply, Finset.mul_sum,
      Finset.mul_sum]
    refine Finset.sum_congr rfl fun b _ => ?_
    rw [Pi.smul_apply, Pi.smul_apply, hΛ b a, Pi.smul_apply, smul_eq_mul, smul_eq_mul,
      Algebra.smul_def, map_mul]
    ring
  obtain ⟨l₀, l₁, hl⟩ := hq x0
  obtain ⟨m₀, m₁, hm'⟩ := hq y0
  change ∑ a, x' a * φ x' a t = _ at hl
  change ∑ a, y' a * φ y' a t = _ at hm'
  rw [sum_Dker h0 hxk, hLf, hback u, Lf_aT] at hl
  rw [sum_Dker h0 hyk, hLf, hback v, Lf_aT] at hm'
  rw [Lf_aT, Lf_aT] at hsp
  -- the determinant
  have hD : (E11Quadrik.Lf u (fun a => c t a 0) * T 0 0 + E11Quadrik.Lf u (fun a => c t a 1) * T 0 1) *
        (E11Quadrik.Lf v (fun a => c t a 0) * T 1 0 + E11Quadrik.Lf v (fun a => c t a 1) * T 1 1) -
      (E11Quadrik.Lf u (fun a => c t a 0) * T 1 0 + E11Quadrik.Lf u (fun a => c t a 1) * T 1 1) *
        (E11Quadrik.Lf v (fun a => c t a 0) * T 0 0 + E11Quadrik.Lf v (fun a => c t a 1) * T 0 1) ≠
      0 := by
    have e := binet u v (fun a => c t a 0) (fun a => c t a 1)
    rw [huv] at e
    have e' : (E11Quadrik.Lf u (fun a => c t a 0) * T 0 0 +
          E11Quadrik.Lf u (fun a => c t a 1) * T 0 1) *
          (E11Quadrik.Lf v (fun a => c t a 0) * T 1 0 +
            E11Quadrik.Lf v (fun a => c t a 1) * T 1 1) -
        (E11Quadrik.Lf u (fun a => c t a 0) * T 1 0 +
          E11Quadrik.Lf u (fun a => c t a 1) * T 1 1) *
          (E11Quadrik.Lf v (fun a => c t a 0) * T 0 0 +
            E11Quadrik.Lf v (fun a => c t a 1) * T 0 1) =
        lam * E11Quadrik.Lf P (nRaw c t) * T.det := by
      have e2 : E11Quadrik.Lf (lam • P) (nRaw c t) = lam * E11Quadrik.Lf P (nRaw c t) := by
        simp only [E11Quadrik.Lf, Pi.smul_apply, smul_eq_mul]
        ring
      rw [← e2, show nRaw c t = crs3 (fun a => c t a 0) (fun a => c t a 1) from rfl, ← e,
        Matrix.det_fin_two]
      ring
    rw [e']
    exact mul_ne_zero (mul_ne_zero hlam hPn) hF.2.2.1
  have hcancel : ∀ X Y : F, X * Y = ℓ * (X * ℓ⁻¹ * Y) := fun X Y => by
    linear_combination (-(X * Y)) * hℓ'
  refine hht (deg_neg_one h2 hD (l₀ := l₀) (l₁ := l₁) (m₀ := m₀) (m₁ := m₁) (ℓ := ℓ) (μ := μ)
    (h' := φ y' 0 t) ?_ ?_ ?_)
  · rw [← hl]; exact hcancel _ _
  · rw [← hm']; exact hcancel _ _
  · exact (hcancel _ _).trans ((congrArg (ℓ * ·) hsp.symm).trans (hcancel _ _).symm)

/-- **Rank three is impossible for a fixed `N`** (Astra §4, eighth and ninth paragraphs): a
symmetric `N` with columns in `D`, fixed in the sense of `IsConstMat`, does not have rank three.
The non-binary common zero is `E11RangDrei.rank_three_nonbinary_false`, the binary one
`rank_three_binary_false_of_const`. -/
theorem rank_three_false_of_const (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {N : Fin 3 → Fin 3 → V} (hN : ∀ l, N l ∈ E11Elf.Dtr M) (hsym : ∀ k l, N l k = N k l)
    (hc : IsConstMat M N)
    (h3 : finrank F (LinearMap.range (Fintype.linearCombination F N)) = 3) : False := by
  obtain ⟨⟨x, y, hxy, hx, hy⟩, -⟩ :=
    E11RangDrei.rank_three_binary h2 hF hm hs hP hk hu hN hsym h3
  exact rank_three_binary_false_of_const h2 hF hm hs hP hk hu hsym hc h3 hxy hx hy

end Frame

end YangBounds.E11BinaerPunkt
