module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.B425Koszul

@[expose] public section

/-!
# `⟨4,2,5⟩`, step B2: a linear minor on a B1 line

Exploration package `erkundung/n2n/lean/paket-425/`, stage 1 (outside the project stages,
not checked, no status).

Source: the reading `erkundung/opus-gegenlesung-425-b2-minoren.md`, §1.3 (block form on a B1
line), §2 (Lemma 2.2(b)) and §7, items 3 and 5.

## Content

On a B1 line `s ↦ s α + β` the restricted Koszul matrix `N_L` has the minor
`M(s) = det [Φ(x₃ − s x₄)_ρ ; C]`, where `C` consists of `n` constant rows `Φ(z)_r` with
`z ∈ P₂` that cut out `𝔐(P₂)` (reading §1.3: the rows of `Φ(P₂)` have rank `n`). The first row is
linear in `s`, the others are constant, so `deg M ≤ 1`; at a suitable point `s₀` the matrix has a
one-dimensional kernel (`μ_D`), so `M ≠ 0` for suitable columns.

Every row of this matrix is a polynomial combination of the rows of `N(ξ)` after multiplying with
any coordinate `ℓ_i(s) = s α_i + β_i` (reading, item 3, the identity
`ℓ_i Φ(y) = ∑_j y_j (ℓ_i Φ(e_j) − ℓ_j Φ(e_i))` for `∑_j y_j ℓ_j = 0`), so
`ℓ_i^{n+1} M ∈ I_{n+1}(N_L)` (Lemma 2.2(b) for the line).

## Main result

* `B1Data.exists_linear_mem_span`.
-/

namespace YangBounds
namespace B425

open Module Submodule Matrix Polynomial

variable {k : Type*} [Field k] {p n : ℕ}

section RowComb

variable (Φ : (Fin 4 → k) →ₗ[k] Matrix (Fin p) (Fin (n + 2)) k) (α β : Fin 4 → k)

/-- The polynomial row `c ↦ ∑_j y_j Φ(e_j)_{r c}`, i.e. row `r` of `Φ(y)` for `y ∈ k[s]⁴`. -/
noncomputable def polyRow (y : Fin 4 → k[X]) (r : Fin p) : Fin (n + 2) → k[X] :=
  fun c => ∑ j, y j * C (Φ (Pi.single j 1) r c)

theorem eval_polyRow (y : Fin 4 → k[X]) (r : Fin p) (c : Fin (n + 2)) (s : k) :
    (polyRow Φ y r c).eval s = Φ (fun j => (y j).eval s) r c := by
  rw [Φ_apply_eq_sum, polyRow, eval_finsetSum]
  simp [eval_mul, eval_C]

theorem polyRow_C (z : Fin 4 → k) (r : Fin p) (c : Fin (n + 2)) :
    polyRow Φ (fun j => C (z j)) r c = C (Φ z r c) := by
  rw [Φ_apply_eq_sum, polyRow, map_sum]
  simp [map_mul]

theorem koszul_map_lineSubst_apply (i j : Fin 4) (r : Fin p) (c : Fin (n + 2)) :
    ((koszul Φ).map (lineSubst α β)) (j, i, r) c =
      lineSubst α β (MvPolynomial.X i) * C (Φ (Pi.single j 1) r c) -
        lineSubst α β (MvPolynomial.X j) * C (Φ (Pi.single i 1) r c) := by
  simp [koszul, lineSubst_C]

/-- **Item 3 of the reading, row identity.** If `∑_j y_j ℓ_j = 0`, then `ℓ_i` times row `r` of
`Φ(y)` is a `k[s]`-combination of rows of the restricted Koszul matrix. -/
theorem smul_polyRow_mem_span (y : Fin 4 → k[X])
    (hy : ∑ j, y j * lineSubst α β (MvPolynomial.X j) = 0) (i : Fin 4) (r : Fin p) :
    lineSubst α β (MvPolynomial.X i) • polyRow Φ y r ∈
      span k[X] (Set.range ((koszul Φ).map (lineSubst α β))) := by
  have : lineSubst α β (MvPolynomial.X i) • polyRow Φ y r =
      ∑ j, y j • ((koszul Φ).map (lineSubst α β)) (j, i, r) := by
    funext c
    simp only [polyRow, Pi.smul_apply, smul_eq_mul, Finset.sum_apply,
      koszul_map_lineSubst_apply]
    rw [← sub_eq_zero, Finset.mul_sum, ← Finset.sum_sub_distrib]
    calc _ = ∑ j, y j * lineSubst α β (MvPolynomial.X j) * C (Φ (Pi.single i 1) r c) :=
          Finset.sum_congr rfl fun j _ => by ring
      _ = 0 := by rw [← Finset.sum_mul, hy, zero_mul]
  rw [this]
  exact Submodule.sum_mem _ fun j _ => Submodule.smul_mem _ _ (subset_span ⟨_, rfl⟩)

/-- `∑_j y_j ℓ_j(s) = β(y) + α(y) s` for constant `y`. -/
theorem sum_C_mul_lineSubst_X (y : Fin 4 → k) :
    ∑ j, C (y j) * lineSubst α β (MvPolynomial.X j) = C (β ⬝ᵥ y) + C (α ⬝ᵥ y) * X := by
  simp only [lineSubst_X, Algebra.algebraMap_self, RingHom.id_apply, dotProduct,
    Fin.sum_univ_four, map_add, map_mul]
  ring

/-- Restricted minors are minors of the restricted matrix. -/
theorem lineSubst_det_koszul {r : ℕ} (f : Fin r → Fin 4 × Fin 4 × Fin p)
    (g : Fin r → Fin (n + 2)) :
    lineSubst α β ((koszul Φ).submatrix f g).det =
      (((koszul Φ).map (lineSubst α β)).submatrix f g).det := by
  rw [AlgHom.map_det, AlgHom.mapMatrix_apply, submatrix_map]

end RowComb

section Main

variable {Φ : (Fin 4 → k) →ₗ[k] Matrix (Fin p) (Fin (n + 2)) k} {μD : Fin (n + 2) → k}
  {α β : Fin 4 → k}

/-- The projection `x ↦ x − α(x) x₃ − β(x) x₄` onto `P₂`. -/
def B1Data.projL (d : B1Data Φ μD α β) : (Fin 4 → k) →ₗ[k] (Fin 4 → k) where
  toFun x := x - (α ⬝ᵥ x) • d.x3 - (β ⬝ᵥ x) • d.x4
  map_add' x y := by
    simp only [dotProduct_add, add_smul]
    abel
  map_smul' c x := by
    simp only [dotProduct_smul, smul_eq_mul, mul_smul, RingHom.id_apply, smul_sub]

theorem B1Data.projL_apply (d : B1Data Φ μD α β) (x : Fin 4 → k) :
    d.projL x = x - (α ⬝ᵥ x) • d.x3 - (β ⬝ᵥ x) • d.x4 := rfl

/-- The constant rows `Φ(π e_c)_r`. -/
def B1Data.rowsP (d : B1Data Φ μD α β) : Matrix (Fin 4 × Fin p) (Fin (n + 2)) k :=
  Matrix.of fun q => Φ (d.projL (Pi.single q.1 1)) q.2

/-- The kernel of the constant rows is `𝔐(P₂)`. -/
theorem B1Data.rowsP_mulVec_eq_zero_iff (d : B1Data Φ μD α β) (μ : Fin (n + 2) → k) :
    d.rowsP *ᵥ μ = 0 ↔ μ ∈ transp Φ (plane α β) := by
  constructor
  · intro h z hz
    have hc : ∀ c, Φ (d.projL (Pi.single c 1)) *ᵥ μ = 0 := by
      intro c
      ext r
      exact congr_fun h (c, r)
    have hpz : d.projL z = z := by
      rw [mem_plane] at hz
      rw [d.projL_apply, hz.1, hz.2, zero_smul, zero_smul, sub_zero, sub_zero]
    have hzs : z = ∑ c, z c • (Pi.single c 1 : Fin 4 → k) := by
      ext i
      simp [Finset.sum_apply, Pi.single_apply]
    rw [← hpz, hzs, map_sum, map_sum, sum_mulVec]
    refine Finset.sum_eq_zero fun c _ => ?_
    rw [map_smul, map_smul, smul_mulVec, hc c, smul_zero]
  · intro h
    ext q
    exact congr_fun (h _ (d.proj_mem _)) q.2

/-- The rank of the constant rows is `n`. -/
theorem B1Data.rank_rowsP (d : B1Data Φ μD α β) : d.rowsP.rank = n := by
  classical
  have hker : LinearMap.ker d.rowsP.mulVecLin = transp Φ (plane α β) := by
    ext μ
    rw [LinearMap.mem_ker, mulVecLin_apply, d.rowsP_mulVec_eq_zero_iff]
  have := rank_add_finrank_ker d.rowsP
  rw [hker, d.finrank_eq, Fintype.card_fin] at this
  omega

/-- `n` of the constant rows already cut out `𝔐(P₂)`. -/
theorem B1Data.exists_rows (d : B1Data Φ μD α β) :
    ∃ f0 : Fin n → Fin 4 × Fin p, ∀ μ : Fin (n + 2) → k,
      (d.rowsP.submatrix f0 id) *ᵥ μ = 0 → μ ∈ transp Φ (plane α β) := by
  classical
  have hr : n ≤ finrank k (span k (Set.range d.rowsP.row)) := by
    rw [← rank_eq_finrank_span_row, d.rank_rowsP]
  obtain ⟨f0, hf0⟩ := exists_linearIndependent_comp_fin d.rowsP.row hr
  refine ⟨f0, fun μ hμ => ?_⟩
  set A := d.rowsP.submatrix f0 id
  have hli : LinearIndependent k A.row := by
    convert hf0 using 1
    funext i j
    rfl
  have hrankA : A.rank = n := by
    rw [rank_eq_finrank_span_row, finrank_span_eq_card hli, Fintype.card_fin]
  have hle : LinearMap.ker d.rowsP.mulVecLin ≤ LinearMap.ker A.mulVecLin := by
    intro ν hν
    rw [LinearMap.mem_ker, mulVecLin_apply] at hν ⊢
    ext i
    exact congr_fun hν (f0 i)
  have h1 := rank_add_finrank_ker d.rowsP
  have h2 := rank_add_finrank_ker A
  rw [d.rank_rowsP] at h1
  rw [hrankA] at h2
  have heq := Submodule.eq_of_le_of_finrank_eq hle (by omega)
  have : μ ∈ LinearMap.ker A.mulVecLin := by
    rw [LinearMap.mem_ker, mulVecLin_apply]
    exact hμ
  rw [← heq, LinearMap.mem_ker, mulVecLin_apply, d.rowsP_mulVec_eq_zero_iff] at this
  exact this

/-- **Lemma 2.2(b) on a B1 line, with a linear minor.** There is a nonzero polynomial `M(s)` of
degree at most one such that `ℓ_i(s)^{n+1} M(s)` lies in the ideal of the restricted minors of size
`n + 1`, for every coordinate `ℓ_i(s) = s α_i + β_i`. -/
theorem B1Data.exists_linear_mem_span (d : B1Data Φ μD α β)
    (hMX : ∀ μ, (∀ x, Φ x *ᵥ μ = 0) ↔ μ ∈ k ∙ μD) :
    ∃ M : k[X], M ≠ 0 ∧ M.natDegree ≤ 1 ∧ ∀ i : Fin 4,
      lineSubst α β (MvPolynomial.X i) ^ (n + 1) * M ∈
        Ideal.span (Set.range fun fg : (Fin (n + 1) → Fin 4 × Fin 4 × Fin p) ×
          (Fin (n + 1) → Fin (n + 2)) => lineSubst α β ((koszul Φ).submatrix fg.1 fg.2).det) := by
  classical
  obtain ⟨f0, hf0⟩ := d.exists_rows
  -- a point `s₀` with `w₃ − s₀ w₄ ≠ 0` and a coordinate `ρ` where it is nonzero
  obtain ⟨s0, hs0⟩ : ∃ s0 : k, Φ d.x3 *ᵥ d.μ1 - s0 • (Φ d.x4 *ᵥ d.μ1) ≠ 0 := by
    rcases d.hne with h3 | h4
    · exact ⟨0, by rwa [zero_smul, sub_zero]⟩
    · by_cases h3 : Φ d.x3 *ᵥ d.μ1 = 0
      · exact ⟨1, by rwa [h3, one_smul, zero_sub, neg_ne_zero]⟩
      · exact ⟨0, by rwa [zero_smul, sub_zero]⟩
  obtain ⟨ρ, hρ⟩ := Function.ne_iff.mp hs0
  -- the polynomial rows
  set Y0 : Fin 4 → k[X] := fun j => C (d.x3 j) - X * C (d.x4 j) with hY0
  set z : Fin n → Fin 4 → k := fun i => d.projL (Pi.single (f0 i).1 1) with hz
  set A : Matrix (Fin (n + 1)) (Fin (n + 2)) k[X] :=
    Matrix.of (Fin.cons (polyRow Φ Y0 ρ) fun i => polyRow Φ (fun j => C (z i j)) (f0 i).2)
    with hA
  -- the constant matrix at `s₀`
  set Bk : Matrix (Fin (n + 1)) (Fin (n + 2)) k :=
    Matrix.of (Fin.cons (Φ (d.x3 - s0 • d.x4) ρ) fun i => d.rowsP (f0 i)) with hBk
  have hAeval : A.map (Polynomial.eval s0) = Bk := by
    ext a c
    refine Fin.cases ?_ (fun i => ?_) a
    · simp only [hA, hBk, map_apply, of_apply, Fin.cons_zero]
      rw [eval_polyRow]
      rw [show (fun j => Polynomial.eval s0 (Y0 j)) = d.x3 - s0 • d.x4 from
        funext fun j => by
          simp only [hY0, Pi.sub_apply, Pi.smul_apply, smul_eq_mul, eval_sub, eval_mul, eval_C,
            eval_X]]
    · simp only [hA, hBk, map_apply, of_apply, Fin.cons_succ]
      rw [polyRow_C, eval_C]
      rfl
  -- the kernel of `Bk` is `k μ_D`
  have hBker : LinearMap.ker Bk.mulVecLin ≤ k ∙ μD := by
    intro μ hμ
    rw [LinearMap.mem_ker, mulVecLin_apply] at hμ
    have hμP : μ ∈ transp Φ (plane α β) := by
      apply hf0
      ext i
      have := congr_fun hμ i.succ
      simpa [hBk, mulVec, Fin.cons_succ] using this
    obtain ⟨a, b, rfl⟩ := d.hspan μ hμP
    have h0 := congr_fun hμ 0
    have hrow0 : (Bk *ᵥ (a • d.μ1 + b • μD)) 0 =
        (Φ (d.x3 - s0 • d.x4) *ᵥ (a • d.μ1 + b • μD)) ρ := by
      simp [hBk, mulVec, Fin.cons_zero]
    rw [hrow0, mulVec_add, mulVec_smul, mulVec_smul, mulVec_μD Φ hMX, smul_zero, add_zero,
      map_sub, map_smul, sub_mulVec, smul_mulVec] at h0
    have ha : a = 0 := by
      have : a * (Φ d.x3 *ᵥ d.μ1 - s0 • (Φ d.x4 *ᵥ d.μ1)) ρ = 0 := by
        simpa using h0
      exact (mul_eq_zero.mp this).resolve_right hρ
    rw [ha, zero_smul, zero_add]
    exact smul_mem _ _ (mem_span_singleton_self μD)
  have hrankBk : n + 1 ≤ Bk.rank := by
    have h1 := rank_add_finrank_ker Bk
    have h2 := finrank_mono hBker
    rw [Fintype.card_fin] at h1
    have : finrank k (k ∙ μD) ≤ 1 := by
      exact (finrank_span_le_card ({μD} : Set (Fin (n + 2) → k))).trans (by simp)
    omega
  obtain ⟨g, hg⟩ := exists_det_submatrix_id_ne_zero Bk hrankBk
  refine ⟨(A.submatrix id g).det, ?_, ?_, ?_⟩
  · -- nonzero: evaluate at `s₀`
    intro h0
    apply hg
    have := congr_arg (Polynomial.eval s0) h0
    rw [eval_zero, ← coe_evalRingHom, RingHom.map_det, RingHom.mapMatrix_apply,
      ← submatrix_map, coe_evalRingHom, hAeval] at this
    exact this
  · -- degree at most one: expand along the first row
    rw [det_succ_row_zero]
    refine natDegree_sum_le_of_forall_le _ _ fun j _ => ?_
    have hconst : (A.submatrix id g).submatrix Fin.succ j.succAbove =
        ((Bk.submatrix id g).submatrix Fin.succ j.succAbove).map C := by
      ext a c
      simp only [hA, hBk, submatrix_apply, map_apply, of_apply, id, Fin.cons_succ]
      rw [polyRow_C]
      rfl
    have hdet0 : ((A.submatrix id g).submatrix Fin.succ j.succAbove).det.natDegree = 0 := by
      rw [hconst, ← RingHom.mapMatrix_apply, ← RingHom.map_det]
      exact natDegree_C _
    have hrow0 : ((A.submatrix id g) 0 j).natDegree ≤ 1 := by
      simp only [hA, submatrix_apply, of_apply, id, Fin.cons_zero, polyRow, hY0]
      refine natDegree_sum_le_of_forall_le _ _ fun j' _ => ?_
      refine natDegree_mul_le.trans ?_
      rw [natDegree_C, add_zero, sub_eq_add_neg, mul_comm X, ← neg_mul, ← map_neg]
      exact natDegree_linear_le' _ _
    have hsign : ((-1 : k[X]) ^ (j : ℕ)).natDegree = 0 := by
      rw [← map_one C, ← map_neg C, ← map_pow, natDegree_C]
    refine natDegree_mul_le.trans ?_
    rw [hdet0, add_zero]
    refine natDegree_mul_le.trans ?_
    rw [hsign, zero_add]
    exact hrow0
  · -- the ideal membership
    intro i
    have hrow : ∀ a, lineSubst α β (MvPolynomial.X i) • A a ∈
        span k[X] (Set.range ((koszul Φ).map (lineSubst α β))) := by
      intro a
      refine Fin.cases ?_ (fun i' => ?_) a
      · simp only [hA, of_apply, Fin.cons_zero]
        refine smul_polyRow_mem_span Φ α β Y0 ?_ i ρ
        have e : ∑ j, Y0 j * lineSubst α β (MvPolynomial.X j) =
            ∑ j, C (d.x3 j) * lineSubst α β (MvPolynomial.X j) -
              X * ∑ j, C (d.x4 j) * lineSubst α β (MvPolynomial.X j) := by
          rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
          refine Finset.sum_congr rfl fun j _ => ?_
          simp only [hY0]
          ring
        rw [e, sum_C_mul_lineSubst_X, sum_C_mul_lineSubst_X, d.hα3, d.hβ3, d.hα4, d.hβ4]
        simp
      · simp only [hA, of_apply, Fin.cons_succ]
        refine smul_polyRow_mem_span Φ α β _ ?_ i (f0 i').2
        rw [sum_C_mul_lineSubst_X]
        have hzP := d.proj_mem (Pi.single (f0 i').1 1)
        rw [mem_plane] at hzP
        simp only [hz, d.projL_apply, hzP.1, hzP.2, map_zero, zero_mul, add_zero]
    have hmem := pow_mul_det_mem_span_minors A ((koszul Φ).map (lineSubst α β))
      (lineSubst α β (MvPolynomial.X i)) hrow g
    refine Ideal.span_mono ?_ hmem
    rintro _ ⟨κ, rfl⟩
    exact ⟨(κ, g), lineSubst_det_koszul Φ α β κ g⟩

end Main

end B425
end YangBounds
