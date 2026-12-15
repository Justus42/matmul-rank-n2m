module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.B425Minors
public import YangBounds.B425Lines

@[expose] public section

/-!
# `⟨4,2,5⟩`, step B2: the Koszul matrix and a generic line

Exploration package `erkundung/n2n/lean/paket-425/`, stage 1 (outside the project stages,
not checked, no status).

Source: the reading `erkundung/opus-gegenlesung-425-b2-minoren.md`, §§1–2 and §7, items 1, 2,
4, 5 and 6; the statement B1 in `erkundung/chatgpt-425-geschlossene-beweisfassung.md`, §7.2.

## Setting

`Φ : X → Mat_{p × (n+2)}(k)` is a linear map, `X = k⁴`. In the application `p = 26`, `n + 2 = 31`
and `Φ(x) μ = 0 ⟺ μ ⊙ a(x) ∈ 𝓑`; here only linearity is used. The transporter of a subspace
`V ⊆ X` is `𝔐(V) = {μ : Φ(x) μ = 0 for all x ∈ V}` (`transp`).

The Koszul matrix `koszul Φ` has the rows `Φ(ξ_j e_i − ξ_i e_j)` for all pairs `(i, j)`, with
entries linear forms in `ξ`. The reading uses the six pairs `i < j`; the rows for `i = j` are zero
and the row for `(j, i)` is minus the row for `(i, j)`, so both versions have the same minors up to
sign and zero. `koszulAt Φ ξ` is its value at `ξ`.

A line is `s ↦ s • α + β`; its "plane" is `P₂ = ker α ∩ ker β` (`plane α β`). `B1Line Φ α β`
collects what B1 says about a generic line: `α, β` independent, `dim 𝔐(P₂) = 2`, and the products
`Φ(x) μ` for `μ ∈ 𝔐(P₂)` lie in one line `k θ` (profile value `δ = 1`).

## Main results

* `koszulAt_mulVec_eq_zero_iff`: for `ξ ≠ 0`, `ker N(ξ) = 𝔐(ker ξ)` (reading, item 1).
* `B1Data`: from `B1Line` and `𝔐(X) = k μ_D`, the vectors `x₃, x₄`, the second transporter `μ₁` and
  the products `w₃ = Φ(x₃) μ₁`, `w₄ = Φ(x₄) μ₁`; the transporter of `ker(s α + β)` contains `μ₁`
  exactly when `w₃ − s w₄ = 0` (reading §1.3, the column `λ θ`).
* `B1Data.exists_point_minors_eq_zero`: if some minor of size `n + 1` is nonzero at `α`, the line
  contains a point where all minors of size `n + 1` vanish (input of the lower bound).
* `B1Data.exists_minor_ne_zero`: at every point of the line some minor of size `n` is nonzero
  (reading R4: on the line the transporters are at most two-dimensional).

The linear minor `M(s)` on a B1 line (reading, items 3, 5 and Lemma 2.2(b)) is in
`B425LineMinor.lean`.
-/

namespace YangBounds
namespace B425

open Module Submodule Matrix Polynomial

variable {k : Type*} [Field k] {p n : ℕ}

section Defs

variable (Φ : (Fin 4 → k) →ₗ[k] Matrix (Fin p) (Fin (n + 2)) k)

/-- The Koszul matrix: row `(i, j, r)` is row `r` of `Φ(ξ_j e_i − ξ_i e_j)`, with entries linear
forms in `ξ`. -/
noncomputable def koszul : Matrix (Fin 4 × Fin 4 × Fin p) (Fin (n + 2)) (MvPolynomial (Fin 4) k) :=
  Matrix.of fun q c =>
    MvPolynomial.X q.2.1 * MvPolynomial.C (Φ (Pi.single q.1 1) q.2.2 c) -
      MvPolynomial.X q.1 * MvPolynomial.C (Φ (Pi.single q.2.1 1) q.2.2 c)

/-- The Koszul matrix at the point `ξ`. -/
def koszulAt (ξ : Fin 4 → k) : Matrix (Fin 4 × Fin 4 × Fin p) (Fin (n + 2)) k :=
  Matrix.of fun q => Φ (ξ q.2.1 • Pi.single q.1 1 - ξ q.1 • Pi.single q.2.1 1) q.2.2

/-- The transporter `𝔐(V)` of a subspace `V ⊆ k⁴`. -/
def transp (V : Submodule k (Fin 4 → k)) : Submodule k (Fin (n + 2) → k) where
  carrier := {μ | ∀ x ∈ V, Φ x *ᵥ μ = 0}
  add_mem' := by
    intro a b ha hb x hx
    rw [mulVec_add, ha x hx, hb x hx, add_zero]
  zero_mem' := by
    intro x _
    exact mulVec_zero _
  smul_mem' := by
    intro c a ha x hx
    rw [mulVec_smul, ha x hx, smul_zero]

theorem mem_transp {V : Submodule k (Fin 4 → k)} {μ : Fin (n + 2) → k} :
    μ ∈ transp Φ V ↔ ∀ x ∈ V, Φ x *ᵥ μ = 0 := Iff.rfl

end Defs

/-- The hyperplane `ker ξ`. -/
def hyper (ξ : Fin 4 → k) : Submodule k (Fin 4 → k) where
  carrier := {x | ξ ⬝ᵥ x = 0}
  add_mem' := by
    intro a b ha hb
    simp_all [dotProduct_add]
  zero_mem' := by simp
  smul_mem' := by
    intro c a ha
    simp_all [dotProduct_smul]

/-- The plane `P₂ = ker α ∩ ker β`. -/
def plane (α β : Fin 4 → k) : Submodule k (Fin 4 → k) := hyper α ⊓ hyper β

theorem mem_hyper {ξ x : Fin 4 → k} : x ∈ hyper ξ ↔ ξ ⬝ᵥ x = 0 := Iff.rfl

theorem mem_plane {α β x : Fin 4 → k} : x ∈ plane α β ↔ α ⬝ᵥ x = 0 ∧ β ⬝ᵥ x = 0 := Iff.rfl

section Koszul

variable (Φ : (Fin 4 → k) →ₗ[k] Matrix (Fin p) (Fin (n + 2)) k)

/-- Entry formula: `Φ(x)_{r c} = ∑ x_j Φ(e_j)_{r c}`. -/
theorem Φ_apply_eq_sum (x : Fin 4 → k) (r : Fin p) (c : Fin (n + 2)) :
    Φ x r c = ∑ j, x j * Φ (Pi.single j 1) r c := by
  have hx : x = ∑ j, x j • (Pi.single j 1 : Fin 4 → k) := by
    ext i
    simp [Finset.sum_apply, Pi.single_apply]
  conv_lhs => rw [hx]
  simp [map_sum, Finset.sum_apply, Matrix.sum_apply]

theorem koszul_map_eval (ξ : Fin 4 → k) :
    (koszul Φ).map (MvPolynomial.eval ξ) = koszulAt Φ ξ := by
  ext q c
  simp [koszul, koszulAt, map_sub, map_smul]

theorem eval_det_koszul {r : ℕ} (ξ : Fin 4 → k) (f : Fin r → Fin 4 × Fin 4 × Fin p)
    (g : Fin r → Fin (n + 2)) :
    MvPolynomial.eval ξ ((koszul Φ).submatrix f g).det = ((koszulAt Φ ξ).submatrix f g).det := by
  rw [RingHom.map_det, RingHom.mapMatrix_apply, ← submatrix_map, koszul_map_eval]

theorem koszulAt_mulVec_apply (ξ : Fin 4 → k) (μ : Fin (n + 2) → k) (q : Fin 4 × Fin 4 × Fin p) :
    (koszulAt Φ ξ *ᵥ μ) q =
      (Φ (ξ q.2.1 • Pi.single q.1 1 - ξ q.1 • Pi.single q.2.1 1) *ᵥ μ) q.2.2 := rfl

/-- Every row vector `ξ_j e_i − ξ_i e_j` lies in `ker ξ`. -/
theorem koszulVec_mem_hyper (ξ : Fin 4 → k) (i j : Fin 4) :
    ξ j • (Pi.single i 1 : Fin 4 → k) - ξ i • Pi.single j 1 ∈ hyper ξ := by
  rw [mem_hyper, dotProduct_sub, dotProduct_smul, dotProduct_smul, dotProduct_single,
    dotProduct_single]
  simp [mul_comm]

theorem koszulAt_mulVec_eq_zero_of_mem {ξ : Fin 4 → k} {μ : Fin (n + 2) → k}
    (hμ : μ ∈ transp Φ (hyper ξ)) : koszulAt Φ ξ *ᵥ μ = 0 := by
  ext q
  rw [koszulAt_mulVec_apply, hμ _ (koszulVec_mem_hyper ξ _ _)]
  rfl

/-- **Item 1 of the reading.** For `ξ ≠ 0` the kernel of the Koszul matrix at `ξ` is the
transporter of the hyperplane `ker ξ`. -/
theorem koszulAt_mulVec_eq_zero_iff {ξ : Fin 4 → k} (hξ : ξ ≠ 0) (μ : Fin (n + 2) → k) :
    koszulAt Φ ξ *ᵥ μ = 0 ↔ μ ∈ transp Φ (hyper ξ) := by
  refine ⟨fun h => ?_, koszulAt_mulVec_eq_zero_of_mem Φ⟩
  obtain ⟨i0, hi0⟩ : ∃ i, ξ i ≠ 0 := by
    by_contra hc
    push_neg at hc
    exact hξ (funext hc)
  have hrow : ∀ j, Φ (ξ i0 • Pi.single j 1 - ξ j • Pi.single i0 1) *ᵥ μ = 0 := by
    intro j
    ext r
    have := congr_fun h (j, i0, r)
    rwa [koszulAt_mulVec_apply] at this
  intro x hx
  rw [mem_hyper] at hx
  have hid : ξ i0 • x = ∑ j, x j • (ξ i0 • (Pi.single j 1 : Fin 4 → k) - ξ j • Pi.single i0 1) +
      (ξ ⬝ᵥ x) • Pi.single i0 1 := by
    ext c
    simp only [Pi.smul_apply, Finset.sum_apply, Pi.sub_apply, Pi.add_apply, smul_eq_mul,
      Pi.single_apply, dotProduct]
    by_cases hc : c = i0
    · subst hc
      simp only [if_true, mul_one, mul_sub, Finset.sum_sub_distrib]
      rw [Finset.sum_eq_single c (fun b _ hb => by simp [Ne.symm hb]) (by simp)]
      simp only [if_true, mul_one]
      rw [show ∑ j, x j * ξ j = ∑ j, ξ j * x j from Finset.sum_congr rfl fun _ _ => mul_comm _ _]
      ring
    · simp only [hc, if_false, mul_zero, sub_zero, add_zero]
      rw [Finset.sum_eq_single c (fun b _ hb => by simp [Ne.symm hb]) (by simp)]
      simp
      ring
  have : ξ i0 • (Φ x *ᵥ μ) = 0 := by
    rw [← smul_mulVec, ← map_smul, hid, hx, zero_smul, add_zero, map_sum, sum_mulVec]
    refine Finset.sum_eq_zero fun j _ => ?_
    rw [map_smul, smul_mulVec, hrow j, smul_zero]
  exact (smul_eq_zero.mp this).resolve_left hi0

/-- Scaling: `N(t ξ) = t N(ξ)`. -/
theorem koszulAt_smul (t : k) (ξ : Fin 4 → k) : koszulAt Φ (t • ξ) = t • koszulAt Φ ξ := by
  ext q c
  simp only [koszulAt, of_apply, Pi.smul_apply, smul_eq_mul, Matrix.smul_apply]
  rw [show (t * ξ q.2.1) • (Pi.single q.1 1 : Fin 4 → k) - (t * ξ q.1) • Pi.single q.2.1 1 =
    t • (ξ q.2.1 • Pi.single q.1 1 - ξ q.1 • Pi.single q.2.1 1) by
      rw [smul_sub, smul_smul, smul_smul], map_smul]
  rfl

end Koszul

section LinePair

/-- Two independent vectors have a nonzero `2 × 2` minor. -/
theorem exists_minor2_ne_zero {α β : Fin 4 → k} (hli : LinearIndependent k ![α, β]) :
    ∃ i i', α i * β i' - α i' * β i ≠ 0 := by
  by_contra hc
  push_neg at hc
  have hα : α ≠ 0 := by
    intro h0
    have := hli.ne_zero 0
    simp [h0] at this
  obtain ⟨i0, hi0⟩ : ∃ i, α i ≠ 0 := by
    by_contra h
    push_neg at h
    exact hα (funext h)
  have hβ : β = (β i0 / α i0) • α := by
    ext i
    have := hc i0 i
    simp only [Pi.smul_apply, smul_eq_mul]
    field_simp
    linear_combination this
  have := LinearIndependent.pair_iff.mp hli (β i0 / α i0) (-1) (by rw [← hβ]; simp)
  simp at this

/-- The dual vectors `x₃, x₄` with `α(x₃) = β(x₄) = 1`, `α(x₄) = β(x₃) = 0`. -/
theorem exists_dual {α β : Fin 4 → k} (hli : LinearIndependent k ![α, β]) :
    ∃ x3 x4 : Fin 4 → k, α ⬝ᵥ x3 = 1 ∧ β ⬝ᵥ x3 = 0 ∧ α ⬝ᵥ x4 = 0 ∧ β ⬝ᵥ x4 = 1 := by
  obtain ⟨i, i', hD⟩ := exists_minor2_ne_zero hli
  set D := α i * β i' - α i' * β i
  refine ⟨D⁻¹ • (β i' • Pi.single i 1 - β i • Pi.single i' 1),
    D⁻¹ • (α i • Pi.single i' 1 - α i' • Pi.single i 1), ?_, ?_, ?_, ?_⟩ <;>
  · simp only [dotProduct_smul, dotProduct_sub, dotProduct_single, smul_eq_mul, mul_one]
    field_simp
    ring

/-- A point of the line is nonzero. -/
theorem lineVec_ne_zero {α β : Fin 4 → k} (hli : LinearIndependent k ![α, β]) (s : k) :
    s • α + β ≠ 0 := by
  intro h
  have := LinearIndependent.pair_iff.mp hli s 1 (by rw [one_smul]; exact h)
  simp at this

end LinePair

/-- **B1 on one line** (prose §7.2, B1, with `δ = 1`): `α, β` independent, the transporter of
`P₂ = ker α ∩ ker β` is two-dimensional, and its products with `X` lie in one line `k θ`. -/
structure B1Line (Φ : (Fin 4 → k) →ₗ[k] Matrix (Fin p) (Fin (n + 2)) k) (α β : Fin 4 → k) :
    Prop where
  indep : LinearIndependent k ![α, β]
  finrank_eq : finrank k (transp Φ (plane α β)) = 2
  line : ∃ θ : Fin p → k, ∀ x : Fin 4 → k, ∀ μ ∈ transp Φ (plane α β), Φ x *ᵥ μ ∈ k ∙ θ

/-- The data of a B1 line, extracted from `B1Line` and `𝔐(X) = k μ_D`. -/
structure B1Data (Φ : (Fin 4 → k) →ₗ[k] Matrix (Fin p) (Fin (n + 2)) k) (μD : Fin (n + 2) → k)
    (α β : Fin 4 → k) where
  x3 : Fin 4 → k
  x4 : Fin 4 → k
  μ1 : Fin (n + 2) → k
  θ : Fin p → k
  c3 : k
  c4 : k
  hα3 : α ⬝ᵥ x3 = 1
  hβ3 : β ⬝ᵥ x3 = 0
  hα4 : α ⬝ᵥ x4 = 0
  hβ4 : β ⬝ᵥ x4 = 1
  hμ1 : μ1 ∈ transp Φ (plane α β)
  hli : LinearIndependent k ![μ1, μD]
  hspan : ∀ μ ∈ transp Φ (plane α β), ∃ a b : k, μ = a • μ1 + b • μD
  hw3 : Φ x3 *ᵥ μ1 = c3 • θ
  hw4 : Φ x4 *ᵥ μ1 = c4 • θ
  hne : Φ x3 *ᵥ μ1 ≠ 0 ∨ Φ x4 *ᵥ μ1 ≠ 0
  indep : LinearIndependent k ![α, β]
  finrank_eq : finrank k (transp Φ (plane α β)) = 2

section Data

variable (Φ : (Fin 4 → k) →ₗ[k] Matrix (Fin p) (Fin (n + 2)) k) {μD : Fin (n + 2) → k}

theorem mem_transp_of_global (hMX : ∀ μ, (∀ x, Φ x *ᵥ μ = 0) ↔ μ ∈ k ∙ μD)
    (V : Submodule k (Fin 4 → k)) : μD ∈ transp Φ V :=
  fun x _ => (hMX μD).mpr (mem_span_singleton_self μD) x

theorem mulVec_μD (hMX : ∀ μ, (∀ x, Φ x *ᵥ μ = 0) ↔ μ ∈ k ∙ μD) (x : Fin 4 → k) :
    Φ x *ᵥ μD = 0 :=
  (hMX μD).mpr (mem_span_singleton_self μD) x

/-- Extract `B1Data` from `B1Line`. -/
theorem nonempty_b1Data (hμD : μD ≠ 0) (hMX : ∀ μ, (∀ x, Φ x *ᵥ μ = 0) ↔ μ ∈ k ∙ μD)
    {α β : Fin 4 → k} (hL : B1Line Φ α β) : Nonempty (B1Data Φ μD α β) := by
  classical
  obtain ⟨x3, x4, h3, h3', h4, h4'⟩ := exists_dual hL.indep
  set T := transp Φ (plane α β)
  have hD : μD ∈ T := mem_transp_of_global Φ hMX _
  have hlt : k ∙ μD < T := by
    refine lt_of_le_of_ne ((span_singleton_le_iff_mem _ _).mpr hD) fun h => ?_
    have := hL.finrank_eq
    change finrank k T = 2 at this
    rw [← h, finrank_span_singleton hμD] at this
    exact absurd this (by norm_num)
  obtain ⟨μ1, hμ1T, hμ1D⟩ := SetLike.exists_of_lt hlt
  have hli : LinearIndependent k ![μ1, μD] := by
    rw [LinearIndependent.pair_iff]
    intro a b hab
    by_cases ha : a = 0
    · subst ha
      simp only [zero_smul, zero_add] at hab
      exact ⟨rfl, (smul_eq_zero.mp hab).resolve_right hμD⟩
    · exfalso
      apply hμ1D
      rw [mem_span_singleton]
      refine ⟨-b / a, ?_⟩
      have : a • μ1 = -(b • μD) := eq_neg_of_add_eq_zero_left hab
      rw [div_eq_mul_inv, mul_comm, ← smul_smul, neg_smul, ← this, smul_smul,
        inv_mul_cancel₀ ha, one_smul]
  have hspan : ∀ μ ∈ T, ∃ a b : k, μ = a • μ1 + b • μD := by
    have hle : span k (Set.range ![μ1, μD]) ≤ T := by
      rw [span_le]
      rintro _ ⟨i, rfl⟩
      fin_cases i
      · exact hμ1T
      · exact hD
    have heq : span k (Set.range ![μ1, μD]) = T :=
      eq_of_le_of_finrank_eq hle (by rw [finrank_span_eq_card hli, hL.finrank_eq]; simp)
    intro μ hμ
    rw [← heq, Matrix.range_cons, Matrix.range_cons, Matrix.range_empty, Set.union_empty,
      Set.union_singleton, Set.pair_comm] at hμ
    obtain ⟨a, b, hab⟩ := mem_span_pair.mp hμ
    exact ⟨a, b, hab.symm⟩
  obtain ⟨θ, hθ⟩ := hL.line
  obtain ⟨c3, hc3⟩ := mem_span_singleton.mp (hθ x3 μ1 hμ1T)
  obtain ⟨c4, hc4⟩ := mem_span_singleton.mp (hθ x4 μ1 hμ1T)
  have hne : Φ x3 *ᵥ μ1 ≠ 0 ∨ Φ x4 *ᵥ μ1 ≠ 0 := by
    by_contra hc
    push_neg at hc
    apply hμ1D
    rw [← hMX]
    intro x
    -- `x = π x + α(x) x₃ + β(x) x₄` with `π x ∈ P₂`
    have hπ : x - (α ⬝ᵥ x) • x3 - (β ⬝ᵥ x) • x4 ∈ plane α β := by
      rw [mem_plane]
      constructor <;> simp [dotProduct_sub, dotProduct_smul, h3, h3', h4, h4']
    have := hμ1T _ hπ
    rw [map_sub, map_sub, map_smul, map_smul, sub_mulVec, sub_mulVec, smul_mulVec,
      smul_mulVec, hc.1, hc.2, smul_zero, smul_zero, sub_zero, sub_zero] at this
    exact this
  exact ⟨⟨x3, x4, μ1, θ, c3, c4, h3, h3', h4, h4', hμ1T, hli, hspan, hc3.symm, hc4.symm, hne,
    hL.indep, hL.finrank_eq⟩⟩

variable {Φ} {α β : Fin 4 → k} (d : B1Data Φ μD α β)
include d

/-- `x − α(x) x₃ − β(x) x₄ ∈ P₂`. -/
theorem B1Data.proj_mem (x : Fin 4 → k) :
    x - (α ⬝ᵥ x) • d.x3 - (β ⬝ᵥ x) • d.x4 ∈ plane α β := by
  rw [mem_plane]
  constructor <;> simp [dotProduct_sub, dotProduct_smul, d.hα3, d.hβ3, d.hα4, d.hβ4]

/-- For `μ ∈ 𝔐(P₂)`: `Φ(x) μ = α(x) Φ(x₃) μ + β(x) Φ(x₄) μ`. -/
theorem B1Data.mulVec_eq {μ : Fin (n + 2) → k} (hμ : μ ∈ transp Φ (plane α β)) (x : Fin 4 → k) :
    Φ x *ᵥ μ = (α ⬝ᵥ x) • (Φ d.x3 *ᵥ μ) + (β ⬝ᵥ x) • (Φ d.x4 *ᵥ μ) := by
  have := hμ _ (d.proj_mem x)
  rw [map_sub, map_sub, map_smul, map_smul, sub_mulVec, sub_mulVec, smul_mulVec,
    smul_mulVec] at this
  rw [← sub_eq_zero, ← sub_sub]
  exact this

/-- If `w₃ − s w₄ = 0`, all minors of size `n + 1` vanish at `s α + β` (reading §1.3: the column
`λ θ` vanishes at the zero of `λ`). -/
theorem B1Data.minors_eq_zero_of (hMX : ∀ μ, (∀ x, Φ x *ᵥ μ = 0) ↔ μ ∈ k ∙ μD) {s : k}
    (hs : Φ d.x3 *ᵥ d.μ1 - s • (Φ d.x4 *ᵥ d.μ1) = 0)
    (f : Fin (n + 1) → Fin 4 × Fin 4 × Fin p) (g : Fin (n + 1) → Fin (n + 2)) :
    ((koszulAt Φ (s • α + β)).submatrix f g).det = 0 := by
  have h1 : d.μ1 ∈ transp Φ (hyper (s • α + β)) := by
    intro x hx
    rw [mem_hyper, add_dotProduct, smul_dotProduct, smul_eq_mul] at hx
    rw [d.mulVec_eq d.hμ1, show β ⬝ᵥ x = -(s * (α ⬝ᵥ x)) by linear_combination hx]
    rw [show (α ⬝ᵥ x) • (Φ d.x3 *ᵥ d.μ1) + (-(s * (α ⬝ᵥ x))) • (Φ d.x4 *ᵥ d.μ1) =
      (α ⬝ᵥ x) • (Φ d.x3 *ᵥ d.μ1 - s • (Φ d.x4 *ᵥ d.μ1)) by
        rw [smul_sub, smul_smul, neg_smul, sub_eq_add_neg, mul_comm]]
    rw [hs, smul_zero]
  have h2 : μD ∈ transp Φ (hyper (s • α + β)) := fun x _ => mulVec_μD Φ hMX x
  exact det_submatrix_eq_zero_of_two_ker _ d.hli (koszulAt_mulVec_eq_zero_of_mem Φ h1)
    (koszulAt_mulVec_eq_zero_of_mem Φ h2) f g

/-- If `w₄ = 0`, all minors of size `n + 1` vanish at `α` (the point at infinity of the chart). -/
theorem B1Data.minors_eq_zero_at_α (hMX : ∀ μ, (∀ x, Φ x *ᵥ μ = 0) ↔ μ ∈ k ∙ μD)
    (h4 : Φ d.x4 *ᵥ d.μ1 = 0)
    (f : Fin (n + 1) → Fin 4 × Fin 4 × Fin p) (g : Fin (n + 1) → Fin (n + 2)) :
    ((koszulAt Φ α).submatrix f g).det = 0 := by
  have h1 : d.μ1 ∈ transp Φ (hyper α) := by
    intro x hx
    rw [mem_hyper] at hx
    rw [d.mulVec_eq d.hμ1, hx, h4, zero_smul, smul_zero, add_zero]
  have h2 : μD ∈ transp Φ (hyper α) := fun x _ => mulVec_μD Φ hMX x
  exact det_submatrix_eq_zero_of_two_ker _ d.hli (koszulAt_mulVec_eq_zero_of_mem Φ h1)
    (koszulAt_mulVec_eq_zero_of_mem Φ h2) f g

/-- **Input of the lower bound.** If some minor of size `n + 1` is nonzero at `α`, the line
`s ↦ s α + β` contains a point where all minors of size `n + 1` vanish. -/
theorem B1Data.exists_point_minors_eq_zero (hMX : ∀ μ, (∀ x, Φ x *ᵥ μ = 0) ↔ μ ∈ k ∙ μD)
    (hα : ∃ (f : Fin (n + 1) → Fin 4 × Fin 4 × Fin p) (g : Fin (n + 1) → Fin (n + 2)),
      ((koszulAt Φ α).submatrix f g).det ≠ 0) :
    ∃ s : k, ∀ (f : Fin (n + 1) → Fin 4 × Fin 4 × Fin p) (g : Fin (n + 1) → Fin (n + 2)),
      ((koszulAt Φ (s • α + β)).submatrix f g).det = 0 := by
  obtain ⟨f, g, hfg⟩ := hα
  have h4 : Φ d.x4 *ᵥ d.μ1 ≠ 0 := fun h4 => hfg (d.minors_eq_zero_at_α hMX h4 f g)
  have hc4 : d.c4 ≠ 0 := by
    intro hc
    apply h4
    rw [d.hw4, hc, zero_smul]
  refine ⟨d.c3 / d.c4, d.minors_eq_zero_of hMX ?_⟩
  rw [d.hw3, d.hw4, smul_smul, div_mul_cancel₀ _ hc4, sub_self]

/-- **R4 on the line.** At every point of the line some minor of size `n` is nonzero. -/
theorem B1Data.exists_minor_ne_zero (s : k) :
    ∃ (f : Fin n → Fin 4 × Fin 4 × Fin p) (g : Fin n → Fin (n + 2)),
      ((koszulAt Φ (s • α + β)).submatrix f g).det ≠ 0 := by
  classical
  apply exists_det_submatrix_ne_zero_of_le_rank
  have hker : LinearMap.ker (koszulAt Φ (s • α + β)).mulVecLin ≤ transp Φ (plane α β) := by
    intro μ hμ x hx
    rw [LinearMap.mem_ker, mulVecLin_apply,
      koszulAt_mulVec_eq_zero_iff Φ (lineVec_ne_zero d.indep s)] at hμ
    apply hμ
    rw [mem_plane] at hx
    rw [mem_hyper, add_dotProduct, smul_dotProduct, hx.1, hx.2, smul_zero, add_zero]
  have h1 := finrank_mono hker
  have h2 := rank_add_finrank_ker (koszulAt Φ (s • α + β))
  rw [d.finrank_eq] at h1
  rw [Fintype.card_fin] at h2
  omega

end Data

end B425
end YangBounds
