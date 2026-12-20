module

public import YangBounds.RigidOuterL

@[expose] public section

set_option linter.unusedSimpArgs false

/-! # Profile A for ⟨3,2,9⟩: the coordinate cubics (item 29, G8)

Notation as in packages A–L: `F = RatFunc k` (characteristic two), `E₁, E₂` the two
exceptions, `cc = crossCoeff n_{E₁} n_{E₂}` the mixed coefficient, `outerPts` the three outer
block points, `k₀` a nonzero element with `G0` (package H).

**Generic part** (any field `K`):
* `RootBasis m μ`: `m` is a basis of `K³` with dual family `μ` (`μ_i ⬝ m_j = δ_ij`); the
  coordinates of `v` are `rootCrd μ v = (μ_i ⬝ v)_i`.
* `CubicData m μ Lf nrm Om exc reg dfc`: the data of G8 for the points `nrm t` in the
  coordinates `x = rootCrd μ (nrm t)`: the linear forms `Lf_i` have `x_i`-coefficient zero and are
  pairwise nonproportional; the cubics `f_i(x) = x_i² Lf_i(x)` (`fCub`) take one common nonzero
  value at every point of `dfc`; every point of `reg` is projectively a coordinate point; `Om` is
  covered by `exc ∪ reg ∪ dfc`, `|exc| = 2`, `|reg| ≤ 3`, `5 ≤ |dfc|`.

**Frame part** (item 29, `outer_cubics`): over the algebraic closure `E` of `F`, with
`g_i = cc(k₀|_{P_i})` for an enumeration `P_i` (`outerPt`) of the outer points, choose
coordinatewise square roots `m_i` of the `g_i` (`rootM`), the dual family `μ` (`rootMu`) and
`Lf_i(x) = (∑ x_j m_j) ⬝ P_i` (`linF`). Then the normals of `Ω` satisfy `CubicData` with
`exc = excSet`, `reg = regSet`, `dfc = defSet`:
* `g` is a basis of `F³` (`mixed_projection`), so `m` is a basis of `E³` (`det m² = det g` in
  characteristic two);
* `g_i ⊥ P_i^[2]` gives `m_i ⬝ P_i = 0`;
* on a defective line, `cc z_L` computed through the blocks (`G0_block_off`) and through
  `crossCoeff_zRow` gives `φ(C_L) x_i² = φ(s_L) / φ(n_L ⬝ P_i)` with `C_L = λ_L n₁(a_L) n₂(a_L)`,
  so `f_i(x) = φ(s_L) / φ(C_L)` for every `i` (`fCub_defective`);
* a regular line is marked at some outer `P_i`, so `ν_L ∈ F g_i` and `x_j = 0` for `j ≠ i`. -/

noncomputable section

namespace YangBounds.Rigid

open S4BedingterAusschluss K327 Fam Fam3 Module
open Slope Slope.Brent
open Matrix

universe u v

local notation "H" => S8.f0N

/-! ## Generic part -/

section Generic

variable {K : Type u} [Field K]

/-- Coordinates `x_i = μ_i ⬝ v`. -/
def rootCrd (μ : Fin 3 → Fin 3 → K) (v : Fin 3 → K) : Fin 3 → K := fun i => μ i ⬝ᵥ v

/-- The coordinate cubic `f_i(x) = x_i² Lf_i(x)`. -/
def fCub (Lf : Fin 3 → Fin 3 → K) (i : Fin 3) (x : Fin 3 → K) : K := x i ^ 2 * (Lf i ⬝ᵥ x)

/-- `m` is a basis of `K³` and `μ` its dual family. -/
structure RootBasis (m μ : Fin 3 → Fin 3 → K) : Prop where
  dual : ∀ i j, μ i ⬝ᵥ m j = if i = j then 1 else 0
  expand : ∀ v : Fin 3 → K, ∑ j, (μ j ⬝ᵥ v) • m j = v

/-- **The data of G8.** `m, μ` a basis with its dual family, `x = rootCrd μ (nrm t)` the coordinates
of the point `nrm t`; the linear forms `Lf_i` have no `x_i`-term and are pairwise
nonproportional; on `dfc` the three cubics `f_i(x) = x_i² Lf_i(x)` take one common nonzero value;
every point of `reg` is a coordinate point; `Om ⊆ exc ∪ reg ∪ dfc` with the counts of item 28. -/
structure CubicData {ι : Type v} (m μ Lf : Fin 3 → Fin 3 → K) (nrm : ι → Fin 3 → K)
    (Om exc reg dfc : Finset ι) : Prop where
  basis : RootBasis m μ
  coeff_self : ∀ i, Lf i i = 0
  nonprop : ∀ i j, i ≠ j → ∀ c : K, Lf i ≠ c • Lf j
  def_val : ∀ t ∈ dfc, ∃ c : K, c ≠ 0 ∧ ∀ i, fCub Lf i (rootCrd μ (nrm t)) = c
  reg_coord : ∀ t ∈ reg, ∃ i, rootCrd μ (nrm t) i ≠ 0 ∧ ∀ j, j ≠ i → rootCrd μ (nrm t) j = 0
  cover : ∀ t ∈ Om, t ∈ exc ∨ t ∈ reg ∨ t ∈ dfc
  exc_sub : exc ⊆ Om
  reg_sub : reg ⊆ Om
  dfc_sub : dfc ⊆ Om
  card_exc : exc.card = 2
  card_reg : reg.card ≤ 3
  card_dfc : 5 ≤ dfc.card

/-- The rows of an invertible matrix `A` and the rows of `(Aᵀ)⁻¹` form a basis with its dual
family. -/
theorem rootBasis_of_det {A : Matrix (Fin 3) (Fin 3) K} (hA : A.det ≠ 0) :
    RootBasis (fun i => A i) (fun i => (Aᵀ)⁻¹ i) := by
  have hu : IsUnit Aᵀ.det := by rw [det_transpose]; exact isUnit_iff_ne_zero.mpr hA
  constructor
  · intro i j
    have h := congrFun (congrFun (nonsing_inv_mul Aᵀ hu) i) j
    rw [Matrix.mul_apply, Matrix.one_apply] at h
    rw [← h, dotProduct]
    simp [transpose_apply]
  · intro v
    funext l
    have h := congrFun (mulVec_mulVec v Aᵀ (Aᵀ)⁻¹) l
    rw [mul_nonsing_inv _ hu, one_mulVec] at h
    rw [← h]
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, mulVec, dotProduct, transpose_apply]
    exact Finset.sum_congr rfl fun j _ => mul_comm _ _

namespace RootBasis

variable {m μ : Fin 3 → Fin 3 → K}

/-- `v ⬝ p = ∑_j x_j (m_j ⬝ p)` with `x = rootCrd μ v`. -/
theorem dot_eq (hb : RootBasis m μ) (v p : Fin 3 → K) :
    v ⬝ᵥ p = ∑ j, (μ j ⬝ᵥ v) * (m j ⬝ᵥ p) := by
  conv_lhs => rw [← hb.expand v]
  simp only [Fin.sum_univ_three, add_dotProduct, smul_dotProduct, smul_eq_mul]

/-- The coordinates of a basis vector. -/
theorem rootCrd_m (hb : RootBasis m μ) (j : Fin 3) : rootCrd μ (m j) = Pi.single j 1 := by
  funext i
  rw [rootCrd, hb.dual, Pi.single_apply]

/-- `v = 0` if all its coordinates vanish. -/
theorem eq_zero_of_rootCrd (hb : RootBasis m μ) {v : Fin 3 → K} (h : rootCrd μ v = 0) : v = 0 := by
  rw [← hb.expand v]
  refine Finset.sum_eq_zero fun j _ => ?_
  rw [show μ j ⬝ᵥ v = rootCrd μ v j from rfl, h, Pi.zero_apply, zero_smul]

/-- In characteristic two, `v^[2] = ∑_j x_j² m_j^[2]`. -/
theorem sqVec_eq (hb : RootBasis m μ) (h2 : (2 : K) = 0) (v : Fin 3 → K) :
    sqVec v = ∑ j, (rootCrd μ v j) ^ 2 • sqVec (m j) := by
  funext l
  conv_lhs => rw [← hb.expand v]
  simp only [Fin.sum_univ_three, sqVec, rootCrd, Pi.mul_apply, Pi.add_apply, Pi.smul_apply,
    smul_eq_mul]
  linear_combination
    ((μ 0 ⬝ᵥ v) * m 0 l * ((μ 1 ⬝ᵥ v) * m 1 l) + (μ 0 ⬝ᵥ v) * m 0 l * ((μ 2 ⬝ᵥ v) * m 2 l) +
      (μ 1 ⬝ᵥ v) * m 1 l * ((μ 2 ⬝ᵥ v) * m 2 l)) * h2

end RootBasis

namespace CubicData

variable {ι : Type v} {m μ Lf : Fin 3 → Fin 3 → K} {nrm : ι → Fin 3 → K}
  {Om exc reg dfc : Finset ι}

theorem Lf_ne_zero (h : CubicData m μ Lf nrm Om exc reg dfc) (i : Fin 3) : Lf i ≠ 0 := by
  obtain ⟨j, hj⟩ : ∃ j : Fin 3, j ≠ i := ⟨i + 1, by fin_cases i <;> decide⟩
  intro h0
  exact h.nonprop i j hj.symm 0 (by rw [h0, zero_smul])

/-- The points of `dfc` lie in the torus `x₀ x₁ x₂ ≠ 0`. -/
theorem crd_ne_zero (h : CubicData m μ Lf nrm Om exc reg dfc) {t : ι} (ht : t ∈ dfc)
    (i : Fin 3) : rootCrd μ (nrm t) i ≠ 0 := by
  obtain ⟨c, hc, hv⟩ := h.def_val t ht
  intro h0
  apply hc
  rw [← hv i, fCub, h0]
  ring

end CubicData

end Generic

/-! ## The frame: item 29 -/

section Nine

variable {k : Type u} [Field k]
variable {alg : BilinearAlgorithm k 3 2 9 44} {M : BilinearAlgorithm (RatFunc k) 3 2 9 44}

local notation "F" => RatFunc k
local notation "E" => AlgebraicClosure (RatFunc k)

variable {f : Fin 3 → H M}

/-- A vector over `F`, read in the algebraic closure. -/
def liftV (v : Fin 3 → F) : Fin 3 → E := fun i => algebraMap F E (v i)

theorem liftV_dot (v w : Fin 3 → F) :
    liftV v ⬝ᵥ liftV w = algebraMap F E (v ⬝ᵥ w) := (map_dotProduct' _ v w).symm

theorem liftV_injective : Function.Injective (liftV (k := k)) := by
  intro v w h
  funext i
  exact (algebraMap F E).injective (congrFun h i)

theorem liftV_sqVec (v : Fin 3 → F) : liftV (sqVec v) = sqVec (liftV v) := by
  funext i
  simp [liftV, sqVec, map_mul]

theorem liftV_smul (a : F) (v : Fin 3 → F) :
    liftV (a • v) = algebraMap F E a • liftV v := by
  funext i
  simp [liftV, map_mul]

theorem liftV_sum (c : Fin 3 → F) (g : Fin 3 → Fin 3 → F) :
    liftV (∑ i, c i • g i) = ∑ i, algebraMap F E (c i) • liftV (g i) := by
  funext l
  simp [liftV, Finset.sum_apply, map_sum, map_mul, smul_eq_mul, Algebra.smul_def]

section CharTwo

variable [CharP k 2]

theorem two_eq_zero_closure : (2 : E) = 0 := by
  rw [← map_ofNat (algebraMap F E) 2, two_eq_zero_ratFunc, map_zero]

/-! ### Enumeration of the outer points -/

/-- There are three outer points. -/
theorem card_outerPts (hA : CaseA alg M) (hf : DiagWitness M f) : (outerPts hA hf).card = 3 := by
  obtain ⟨k₀, -, -, -, h, -⟩ := outer_blocks_exists hA hf
  exact h

open Classical in
/-- An enumeration `P₀, P₁, P₂` of the outer points. -/
def outerPt (hA : CaseA alg M) (hf : DiagWitness M f) (i : Fin 3) : Fin 3 → F :=
  if h : (outerPts hA hf).card = 3 then ((outerPts hA hf).equivFinOfCardEq h).symm i else 0

theorem outerPt_mem (hA : CaseA alg M) (hf : DiagWitness M f) (i : Fin 3) :
    outerPt hA hf i ∈ outerPts hA hf := by
  classical
  simp only [outerPt, card_outerPts hA hf, ↓reduceDIte]
  exact Subtype.mem _

theorem outerPt_injective (hA : CaseA alg M) (hf : DiagWitness M f) :
    Function.Injective (outerPt hA hf) := by
  classical
  intro i j h
  simp only [outerPt, card_outerPts hA hf, ↓reduceDIte] at h
  exact (Equiv.injective _) (Subtype.ext h)

theorem exists_outerPt_eq (hA : CaseA alg M) (hf : DiagWitness M f) {Q : Fin 3 → F}
    (hQ : Q ∈ outerPts hA hf) : ∃ i, outerPt hA hf i = Q := by
  classical
  refine ⟨(outerPts hA hf).equivFinOfCardEq (card_outerPts hA hf) ⟨Q, hQ⟩, ?_⟩
  simp only [outerPt, card_outerPts hA hf, ↓reduceDIte, Equiv.symm_apply_apply]

open Classical in
theorem outerPts_eq_image (hA : CaseA alg M) (hf : DiagWitness M f) :
    outerPts hA hf = Finset.univ.image (outerPt hA hf) := by
  classical
  ext Q
  simp only [Finset.mem_image, Finset.mem_univ, true_and]
  exact ⟨exists_outerPt_eq hA hf, fun ⟨i, hi⟩ => hi ▸ outerPt_mem hA hf i⟩

theorem outerPt_zero (hA : CaseA alg M) (hf : DiagWitness M f) (i : Fin 3) :
    outerPt hA hf i 0 = 1 :=
  Ypts_zero hA.scaled ((mem_outerPts hA hf).mp (outerPt_mem hA hf i)).1

/-! ### The basis `g_i = cc(k₀|_{P_i})` -/

/-- `g_i = cc(k₀|_{P_i})`. -/
def gVec (hA : CaseA alg M) (hf : DiagWitness M f) (E₁ E₂ : Fin 44) (k₀ : rowSpace F)
    (i : Fin 3) : Fin 3 → F :=
  crossCoeff (normal M E₁) (normal M E₂) (blkProj hA hf (outerPt hA hf i) k₀)

theorem gVec_mem (hA : CaseA alg M) (hf : DiagWitness M f) (E₁ E₂ : Fin 44) (k₀ : rowSpace F)
    (i : Fin 3) : gVec hA hf E₁ E₂ k₀ i ∈ Gsp M f (outerPt hA hf i) :=
  crossCoeff_mem_Gsp _ _ (blkProj_mem hA hf _ _)

theorem gVec_ne_zero (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) {k₀ : rowSpace F}
    (hG : G0 hA hf k₀) (i : Fin 3) : gVec hA hf E₁ E₂ k₀ i ≠ 0 := by
  have hQ := outerPt_mem hA hf i
  have hk := (outer_block hA hf hG hQ).2
  have hdisj := (mixed_projection hA hf h₁ h₂ h12).2.2.1
  intro h0
  apply hk
  have hle : Xblk M f (outerPt hA hf i) ≤ outerSp hA hf :=
    le_iSup₂ (f := fun Q (_ : Q ∈ outerPts hA hf) => Xblk M f Q) _ hQ
  have hmem : blkProj hA hf (outerPt hA hf i) k₀ ∈
      outerSp hA hf ⊓ LinearMap.ker (crossCoeff (normal M E₁) (normal M E₂)) :=
    ⟨hle (blkProj_mem hA hf _ _), LinearMap.mem_ker.mpr h0⟩
  rw [hdisj] at hmem
  exact (Submodule.mem_bot F).mp hmem

/-- `G P_i = F g_i`. -/
theorem Gsp_eq_span (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) {k₀ : rowSpace F}
    (hG : G0 hA hf k₀) (i : Fin 3) :
    Gsp M f (outerPt hA hf i) = F ∙ gVec hA hf E₁ E₂ k₀ i := by
  have hle : F ∙ gVec hA hf E₁ E₂ k₀ i ≤ Gsp M f (outerPt hA hf i) :=
    (Submodule.span_singleton_le_iff_mem _ _).mpr (gVec_mem hA hf E₁ E₂ k₀ i)
  refine (Submodule.eq_of_le_of_finrank_eq hle ?_).symm
  rw [finrank_span_singleton (gVec_ne_zero hA hf h₁ h₂ h12 hG i),
    (outer_block hA hf hG (outerPt_mem hA hf i)).1]

/-- `g_i ⊥ P_i^[2]`. -/
theorem sqVec_dot_gVec (hA : CaseA alg M) (hf : DiagWitness M f) (E₁ E₂ : Fin 44)
    (k₀ : rowSpace F) (i : Fin 3) : sqVec (outerPt hA hf i) ⬝ᵥ gVec hA hf E₁ E₂ k₀ i = 0 :=
  (Gsp_props hA hf ((mem_outerPts hA hf).mp (outerPt_mem hA hf i)).1).1 _
    (gVec_mem hA hf E₁ E₂ k₀ i)

theorem gVec_linearIndependent (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) {k₀ : rowSpace F}
    (hG : G0 hA hf k₀) : LinearIndependent F (gVec hA hf E₁ E₂ k₀) := by
  obtain ⟨-, -, -, -, -, -, htop⟩ := mixed_projection hA hf h₁ h₂ h12
  refine linearIndependent_of_top_le_span_of_card_eq_finrank ?_ (by simp)
  rw [← htop]
  refine iSup₂_le fun Q hQ => ?_
  obtain ⟨i, rfl⟩ := exists_outerPt_eq hA hf hQ
  rw [Gsp_eq_span hA hf h₁ h₂ h12 hG i]
  exact Submodule.span_mono (Set.singleton_subset_iff.mpr ⟨i, rfl⟩)

/-- The matrix with rows `g_i`. -/
def gMat (hA : CaseA alg M) (hf : DiagWitness M f) (E₁ E₂ : Fin 44) (k₀ : rowSpace F) :
    Matrix (Fin 3) (Fin 3) F :=
  Matrix.of fun i l => gVec hA hf E₁ E₂ k₀ i l

theorem det_gMat_ne_zero (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) {k₀ : rowSpace F}
    (hG : G0 hA hf k₀) : (gMat hA hf E₁ E₂ k₀).det ≠ 0 := by
  intro h0
  obtain ⟨c, hc0, hc⟩ := Matrix.exists_vecMul_eq_zero_iff.mpr h0
  apply hc0
  have hli := Fintype.linearIndependent_iff.mp (gVec_linearIndependent hA hf h₁ h₂ h12 hG)
  funext i
  refine hli c ?_ i
  funext l
  have := congrFun hc l
  simpa [vecMul, dotProduct, gMat, Finset.sum_apply] using this

/-- The `g_i`, read in `E`, are linearly independent. -/
theorem eq_zero_of_sum_liftV_gVec (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) {k₀ : rowSpace F}
    (hG : G0 hA hf k₀) {c : Fin 3 → E}
    (h : ∑ i, c i • liftV (gVec hA hf E₁ E₂ k₀ i) = 0) : c = 0 := by
  have hdet : ((algebraMap F E).mapMatrix (gMat hA hf E₁ E₂ k₀)).det ≠ 0 := by
    rw [← RingHom.map_det]
    exact (map_ne_zero _).mpr (det_gMat_ne_zero hA hf h₁ h₂ h12 hG)
  refine Matrix.eq_zero_of_vecMul_eq_zero hdet ?_
  funext l
  have := congrFun h l
  simpa [vecMul, dotProduct, gMat, liftV, Finset.sum_apply, RingHom.mapMatrix_apply] using this

/-! ### The root basis -/

/-- Coordinatewise square roots of the `g_i` in `E`, as rows of a matrix. -/
def rootMat (hA : CaseA alg M) (hf : DiagWitness M f) (E₁ E₂ : Fin 44) (k₀ : rowSpace F) :
    Matrix (Fin 3) (Fin 3) E :=
  Matrix.of fun i l => Classical.choose
    (IsAlgClosed.exists_pow_nat_eq (algebraMap F E (gVec hA hf E₁ E₂ k₀ i l)) two_pos)

theorem rootMat_sq (hA : CaseA alg M) (hf : DiagWitness M f) (E₁ E₂ : Fin 44) (k₀ : rowSpace F)
    (i l : Fin 3) : rootMat hA hf E₁ E₂ k₀ i l ^ 2 = algebraMap F E (gVec hA hf E₁ E₂ k₀ i l) :=
  Classical.choose_spec
    (IsAlgClosed.exists_pow_nat_eq (algebraMap F E (gVec hA hf E₁ E₂ k₀ i l)) two_pos)

theorem det_rootMat_ne_zero (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) {k₀ : rowSpace F}
    (hG : G0 hA hf k₀) : (rootMat hA hf E₁ E₂ k₀).det ≠ 0 := by
  have : CharP E 2 := charP_of_injective_algebraMap (algebraMap F E).injective 2
  have hsq : (rootMat hA hf E₁ E₂ k₀).det ^ 2 =
      algebraMap F E (gMat hA hf E₁ E₂ k₀).det := by
    rw [← frobenius_def, RingHom.map_det, RingHom.map_det]
    congr 1
    ext i l
    simp [RingHom.mapMatrix_apply, frobenius_def, rootMat_sq, gMat]
  intro h0
  rw [h0, zero_pow two_ne_zero] at hsq
  exact det_gMat_ne_zero hA hf h₁ h₂ h12 hG ((map_eq_zero _).mp hsq.symm)

/-- The root basis `m_i`, `m_i^[2] = g_i`. -/
def rootM (hA : CaseA alg M) (hf : DiagWitness M f) (E₁ E₂ : Fin 44) (k₀ : rowSpace F) :
    Fin 3 → Fin 3 → E :=
  fun i => rootMat hA hf E₁ E₂ k₀ i

/-- The dual family of the root basis. -/
def rootMu (hA : CaseA alg M) (hf : DiagWitness M f) (E₁ E₂ : Fin 44) (k₀ : rowSpace F) :
    Fin 3 → Fin 3 → E :=
  fun i => ((rootMat hA hf E₁ E₂ k₀)ᵀ)⁻¹ i

theorem rootBasis (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) {k₀ : rowSpace F}
    (hG : G0 hA hf k₀) : RootBasis (rootM hA hf E₁ E₂ k₀) (rootMu hA hf E₁ E₂ k₀) :=
  rootBasis_of_det (det_rootMat_ne_zero hA hf h₁ h₂ h12 hG)

theorem sqVec_rootM (hA : CaseA alg M) (hf : DiagWitness M f) (E₁ E₂ : Fin 44)
    (k₀ : rowSpace F) (i : Fin 3) :
    sqVec (rootM hA hf E₁ E₂ k₀ i) = liftV (gVec hA hf E₁ E₂ k₀ i) := by
  funext l
  simp only [sqVec, Pi.mul_apply, rootM, liftV, ← rootMat_sq hA hf E₁ E₂ k₀ i l, pow_two]

/-- The linear forms `Lf_i(x) = (∑ x_j m_j) ⬝ P_i`, as coefficient vectors. -/
def linF (hA : CaseA alg M) (hf : DiagWitness M f) (E₁ E₂ : Fin 44) (k₀ : rowSpace F) :
    Fin 3 → Fin 3 → E :=
  fun i j => rootM hA hf E₁ E₂ k₀ j ⬝ᵥ liftV (outerPt hA hf i)

/-- `Lf_i(x) = n(P_i)` for `x` the coordinates of `n`. -/
theorem linF_dot (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) {k₀ : rowSpace F}
    (hG : G0 hA hf k₀) (i : Fin 3) (v : Fin 3 → E) :
    linF hA hf E₁ E₂ k₀ i ⬝ᵥ rootCrd (rootMu hA hf E₁ E₂ k₀) v = v ⬝ᵥ liftV (outerPt hA hf i) := by
  rw [(rootBasis hA hf h₁ h₂ h12 hG).dot_eq v]
  simp only [dotProduct, linF, rootCrd]
  exact Finset.sum_congr rfl fun j _ => mul_comm _ _

/-- `m_i ⬝ P_i = 0`: the linear form `Lf_i` has no `x_i`-term. -/
theorem linF_self (hA : CaseA alg M) (hf : DiagWitness M f) (E₁ E₂ : Fin 44) (k₀ : rowSpace F)
    (i : Fin 3) : linF hA hf E₁ E₂ k₀ i i = 0 := by
  have h := sq_dotProduct_of_two two_eq_zero_closure (rootM hA hf E₁ E₂ k₀ i)
    (liftV (outerPt hA hf i))
  have e : (fun l => rootM hA hf E₁ E₂ k₀ i l * rootM hA hf E₁ E₂ k₀ i l) ⬝ᵥ
      (fun l => liftV (outerPt hA hf i) l * liftV (outerPt hA hf i) l) = 0 := by
    change sqVec (rootM hA hf E₁ E₂ k₀ i) ⬝ᵥ sqVec (liftV (outerPt hA hf i)) = 0
    rw [sqVec_rootM, ← liftV_sqVec, liftV_dot, dotProduct_comm, sqVec_dot_gVec, map_zero]
  rw [e] at h
  exact mul_self_eq_zero.mp h

/-- The linear forms are pairwise nonproportional. -/
theorem linF_nonprop (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) {k₀ : rowSpace F}
    (hG : G0 hA hf k₀) (i j : Fin 3) (hij : i ≠ j) (c : E) :
    linF hA hf E₁ E₂ k₀ i ≠ c • linF hA hf E₁ E₂ k₀ j := by
  intro h
  set w : Fin 3 → E := liftV (outerPt hA hf i) - c • liftV (outerPt hA hf j)
  have hw : rootMat hA hf E₁ E₂ k₀ *ᵥ w = 0 := by
    funext l
    have e := congrFun h l
    simp only [linF, Pi.smul_apply, smul_eq_mul] at e
    simp only [mulVec, Pi.zero_apply, w, dotProduct_sub, dotProduct_smul, smul_eq_mul]
    rw [show (fun x => rootMat hA hf E₁ E₂ k₀ l x) = rootM hA hf E₁ E₂ k₀ l from rfl, e,
      sub_self]
  have hw0 := Matrix.eq_zero_of_mulVec_eq_zero (det_rootMat_ne_zero hA hf h₁ h₂ h12 hG) hw
  have h0 := congrFun hw0 0
  simp only [w, Pi.sub_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply, liftV,
    outerPt_zero, map_one, mul_one, sub_eq_zero] at h0
  have e : liftV (outerPt hA hf i) - c • liftV (outerPt hA hf j) = 0 := hw0
  rw [← h0, one_smul, sub_eq_zero] at e
  exact hij (outerPt_injective hA hf (liftV_injective e))

/-! ### Defective and regular normals -/

/-- On a defective line, `cc z_L = ∑_i (s_L / n_L(P_i)) g_i` (blockwise through `G0`). -/
theorem crossCoeff_zRow_defective (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) {k₀ : rowSpace F}
    {t : Fin 44} {s : F} (hs : G0At hA hf k₀ t s)
    (hoff : ∀ i, ¬ OnL M t (outerPt hA hf i)) :
    crossCoeff (normal M E₁) (normal M E₂) (zRow hf t) =
      ∑ i, (s / (normal M t ⬝ᵥ outerPt hA hf i)) • gVec hA hf E₁ E₂ k₀ i := by
  classical
  set cc := crossCoeff (normal M E₁) (normal M E₂)
  have hker := (mixed_projection hA hf h₁ h₂ h12).2.1
  rw [← sum_blkProj hA hf (zRow hf t), map_sum,
    Finset.sum_coe_sort (Ypts M) (fun Q => cc (blkProj hA hf Q (zRow hf t)))]
  have hsub : outerPts hA hf ⊆ Ypts M := fun Q hQ => ((mem_outerPts hA hf).mp hQ).1
  rw [← Finset.sum_subset hsub fun Q hQ hQo => ?_]
  · rw [outerPts_eq_image hA hf, Finset.sum_image]
    · refine Finset.sum_congr rfl fun i _ => ?_
      rw [(G0_block_off hA hf hs (hoff i)).1, map_smul]
      rfl
    · intro i _ j _ h
      exact outerPt_injective hA hf h
  · have hon : OnL M E₁ Q ∨ OnL M E₂ Q := by
      by_contra hno
      push Not at hno
      exact hQo ((mem_outerPts_pair hA hf h₁ h₂ h12).mpr ⟨hQ, hno.1, hno.2⟩)
    have hx : blkProj hA hf Q (zRow hf t) ∈ XL M f E₁ ⊔ XL M f E₂ := by
      rcases hon with hon | hon
      · exact Submodule.mem_sup_left (Xblk_le_XL (mem_ptsL.mpr ⟨hQ, hon⟩) (blkProj_mem hA hf _ _))
      · exact Submodule.mem_sup_right
          (Xblk_le_XL (mem_ptsL.mpr ⟨hQ, hon⟩) (blkProj_mem hA hf _ _))
    rw [← hker] at hx
    exact LinearMap.mem_ker.mp hx

/-- `ν_L = ∑_j x_j² g_j` in `E`, with `x` the root coordinates of `n_L`. -/
theorem liftV_sqVec_normal (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) {k₀ : rowSpace F}
    (hG : G0 hA hf k₀) (v : Fin 3 → F) :
    liftV (sqVec v) =
      ∑ j, (rootCrd (rootMu hA hf E₁ E₂ k₀) (liftV v) j) ^ 2 • liftV (gVec hA hf E₁ E₂ k₀ j) := by
  rw [liftV_sqVec, (rootBasis hA hf h₁ h₂ h12 hG).sqVec_eq two_eq_zero_closure]
  simp only [sqVec_rootM]

/-- **The common value on a defective line.** With `s` the scalar of `G0` at `L` and
`C_L = λ_L n₁(a_L) n₂(a_L)`, `f_i(x) = s / C_L` for every `i` (read in `E`). -/
theorem fCub_defective (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) {k₀ : rowSpace F}
    (hk : k₀ ≠ 0) (hG : G0 hA hf k₀) {t : Fin 44} (ht : t ∈ defSet hA hf) {s : F}
    (hs : G0At hA hf k₀ t s) (i : Fin 3) :
    fCub (linF hA hf E₁ E₂ k₀) i (rootCrd (rootMu hA hf E₁ E₂ k₀) (liftV (normal M t))) =
      algebraMap F E s / algebraMap F E
        (lam hf t * ((normal M E₁ ⬝ᵥ aPt M t) * (normal M E₂ ⬝ᵥ aPt M t))) := by
  obtain ⟨htO, hdef⟩ := (mem_defSet hA hf).mp ht
  have hs0 : s ≠ 0 := fun h => hdef ((UL_le_XL_iff hA hf hk hs).mpr h)
  have hoff : ∀ j, ¬ OnL M t (outerPt hA hf j) := fun j hon =>
    (outer_block hA hf hG (outerPt_mem hA hf j)).2 (defective_avoids hA hf hs hs0 hon).1
  have hnot : t ∉ excSet hA hf := fun h => hdef ((mem_excSet hA hf).mp h).2.1
  set C := lam hf t * ((normal M E₁ ⬝ᵥ aPt M t) * (normal M E₂ ⬝ᵥ aPt M t)) with hC
  have hC0 : C ≠ 0 :=
    mul_ne_zero (lam_ne_zero hA hf htO)
      (mul_ne_zero (lead_outside hA hf htO hnot h₁) (lead_outside hA hf htO hnot h₂))
  set φ := algebraMap F E
  set x := rootCrd (rootMu hA hf E₁ E₂ k₀) (liftV (normal M t))
  -- compare the two expressions of `cc z_L`
  have heq := (crossCoeff_zRow hf htO (normal M E₁) (normal M E₂)).symm.trans
    (crossCoeff_zRow_defective hA hf h₁ h₂ h12 hs hoff)
  have hcomb : ∑ j, (φ C * x j ^ 2 - φ (s / (normal M t ⬝ᵥ outerPt hA hf j))) •
      liftV (gVec hA hf E₁ E₂ k₀ j) = 0 := by
    have e := congrArg liftV heq
    rw [liftV_smul, liftV_sqVec_normal hA hf h₁ h₂ h12 hG, liftV_sum, Finset.smul_sum] at e
    simp only [smul_smul] at e
    simp only [sub_smul, Finset.sum_sub_distrib]
    rw [e, sub_self]
  have hkey := congrFun (eq_zero_of_sum_liftV_gVec hA hf h₁ h₂ h12 hG hcomb) i
  simp only [Pi.zero_apply, sub_eq_zero] at hkey
  have hn : normal M t ⬝ᵥ outerPt hA hf i ≠ 0 := hoff i
  rw [fCub, linF_dot hA hf h₁ h₂ h12 hG, liftV_dot]
  have hφn : φ (normal M t ⬝ᵥ outerPt hA hf i) ≠ 0 := (map_ne_zero φ).mpr hn
  have hφC : φ C ≠ 0 := (map_ne_zero φ).mpr hC0
  rw [map_div₀] at hkey
  field_simp
  rw [eq_div_iff hφn] at hkey
  linear_combination hkey

/-- On a regular line the root coordinates of `n_L` are those of a coordinate point. -/
theorem crd_regular (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) {k₀ : rowSpace F}
    (hG : G0 hA hf k₀) {t : Fin 44} (ht : t ∈ regSet hA hf) :
    ∃ i, rootCrd (rootMu hA hf E₁ E₂ k₀) (liftV (normal M t)) i ≠ 0 ∧
      ∀ j, j ≠ i → rootCrd (rootMu hA hf E₁ E₂ k₀) (liftV (normal M t)) j = 0 := by
  classical
  have hreg := (mem_regSet hA hf).mp ht
  obtain ⟨Q, hQm, hQo⟩ := regular_outer_mark hA hf hreg
  obtain ⟨i, rfl⟩ := exists_outerPt_eq hA hf hQo
  have hν : sqVec (normal M t) ∈ F ∙ gVec hA hf E₁ E₂ k₀ i := by
    rw [← Gsp_eq_span hA hf h₁ h₂ h12 hG i]
    exact (mem_markPts.mp hQm).2
  obtain ⟨a, ha⟩ := Submodule.mem_span_singleton.mp hν
  set φ := algebraMap F E
  set x := rootCrd (rootMu hA hf E₁ E₂ k₀) (liftV (normal M t))
  have hcomb : ∑ j, (x j ^ 2 - if j = i then φ a else 0) • liftV (gVec hA hf E₁ E₂ k₀ j) = 0 := by
    simp only [sub_smul, Finset.sum_sub_distrib, ite_smul, zero_smul, Finset.sum_ite_eq',
      Finset.mem_univ, ite_true]
    rw [← liftV_sqVec_normal hA hf h₁ h₂ h12 hG, ← ha, liftV_smul, sub_self]
  have hx := eq_zero_of_sum_liftV_gVec hA hf h₁ h₂ h12 hG hcomb
  have hoth : ∀ j, j ≠ i → x j = 0 := by
    intro j hj
    have := congrFun hx j
    simp only [Pi.zero_apply, hj, ite_false, sub_zero] at this
    exact pow_eq_zero_iff two_ne_zero |>.mp this
  refine ⟨i, fun hxi => ?_, hoth⟩
  apply normal_ne_zero M hA.scaled hreg.1
  apply liftV_injective
  have h0 : x = 0 := by
    funext j
    by_cases hj : j = i
    · rw [hj, hxi, Pi.zero_apply]
    · rw [hoth j hj, Pi.zero_apply]
  rw [(rootBasis hA hf h₁ h₂ h12 hG).eq_zero_of_rootCrd h0]
  funext l
  simp [liftV]

/-- Distinct normals of `Ω` stay nonproportional in `E` (from `cross_normal_ne_zero`). -/
theorem liftV_normal_nonprop (hA : CaseA alg M) (hf : DiagWitness M f) {t t' : Fin 44}
    (ht : t ∈ Om M) (ht' : t' ∈ Om M) (hne : t ≠ t') (c : E) :
    liftV (normal M t') ≠ c • liftV (normal M t) := by
  intro h
  obtain ⟨l, hl⟩ : ∃ l, normal M t l ≠ 0 := by
    by_contra hno
    push Not at hno
    exact normal_ne_zero M hA.scaled ht (funext hno)
  set a := normal M t' l / normal M t l
  have hc : c = algebraMap F E a := by
    have e := congrFun h l
    simp only [liftV, Pi.smul_apply, smul_eq_mul] at e
    rw [map_div₀, e, mul_div_assoc, div_self ((map_ne_zero _).mpr hl), mul_one]
  have hn : normal M t' = a • normal M t := by
    apply liftV_injective
    rw [liftV_smul, ← hc, h]
  apply cross_normal_ne_zero hA hf ht ht' hne
  rw [hn, map_smul, cross_self, smul_zero]

/-- Distinct normals of `Ω` have nonproportional root coordinates. -/
theorem rootCrd_normal_nonprop (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) {k₀ : rowSpace F}
    (hG : G0 hA hf k₀) {t t' : Fin 44} (ht : t ∈ Om M) (ht' : t' ∈ Om M) (hne : t ≠ t')
    (c : E) :
    rootCrd (rootMu hA hf E₁ E₂ k₀) (liftV (normal M t')) ≠
      c • rootCrd (rootMu hA hf E₁ E₂ k₀) (liftV (normal M t)) := by
  intro h
  apply liftV_normal_nonprop hA hf ht ht' hne c
  have h0 : rootCrd (rootMu hA hf E₁ E₂ k₀)
      (liftV (normal M t') - c • liftV (normal M t)) = 0 := by
    funext i
    have e := congrFun h i
    simp only [rootCrd, Pi.smul_apply, smul_eq_mul] at e
    simp only [rootCrd, dotProduct_sub, dotProduct_smul, smul_eq_mul, e, sub_self,
      Pi.zero_apply]
  exact sub_eq_zero.mp ((rootBasis hA hf h₁ h₂ h12 hG).eq_zero_of_rootCrd h0)

/-! ### Item 29 -/

/-- **Item 29 (`outer_cubics`, G8).** In the root basis `m_i` (`m_i^[2] = g_i = cc(k₀|_{P_i})`)
over the algebraic closure, the linear forms `Lf_i(x) = n(P_i)` have no `x_i`-term and are
pairwise nonproportional; the cubics `f_i = x_i² Lf_i` take one common nonzero value at every
defective normal; every regular normal is a coordinate point; `Ω ⊆ excSet ∪ regSet ∪ defSet`
with `|excSet| = 2`, `|regSet| ≤ 3`, `5 ≤ |defSet|`. -/
theorem outer_cubics (hA : CaseA alg M) (hf : DiagWitness M f) {E₁ E₂ : Fin 44}
    (h₁ : E₁ ∈ excSet hA hf) (h₂ : E₂ ∈ excSet hA hf) (h12 : E₁ ≠ E₂) {k₀ : rowSpace F}
    (hk : k₀ ≠ 0) (hG : G0 hA hf k₀) :
    CubicData (rootM hA hf E₁ E₂ k₀) (rootMu hA hf E₁ E₂ k₀) (linF hA hf E₁ E₂ k₀)
      (fun t => liftV (normal M t)) (Om M) (excSet hA hf) (regSet hA hf) (defSet hA hf) := by
  classical
  obtain ⟨-, -, -, hreg3, hdef5⟩ := outer_blocks hA hf hG
  refine
    { basis := rootBasis hA hf h₁ h₂ h12 hG
      coeff_self := linF_self hA hf E₁ E₂ k₀
      nonprop := linF_nonprop hA hf h₁ h₂ h12 hG
      def_val := fun t ht => ?_
      reg_coord := fun t ht => crd_regular hA hf h₁ h₂ h12 hG ht
      cover := fun t ht => by
        have := Om_subset_union hA hf ht
        simp only [Finset.mem_union] at this
        tauto
      exc_sub := fun t ht => excSet_subset hA hf ht
      reg_sub := fun t ht => ((mem_regSet hA hf).mp ht).1
      dfc_sub := fun t ht => ((mem_defSet hA hf).mp ht).1
      card_exc := ?_
      card_reg := hreg3
      card_dfc := hdef5 }
  · obtain ⟨htO, hdef⟩ := (mem_defSet hA hf).mp ht
    obtain ⟨s, hs⟩ := hG t htO
    have hs0 : s ≠ 0 := fun h => hdef ((UL_le_XL_iff hA hf hk hs).mpr h)
    have hnot : t ∉ excSet hA hf := fun h => hdef ((mem_excSet hA hf).mp h).2.1
    refine ⟨_, ?_, fCub_defective hA hf h₁ h₂ h12 hk hG ht hs⟩
    refine div_ne_zero ((map_ne_zero _).mpr hs0) ((map_ne_zero _).mpr ?_)
    exact mul_ne_zero (lam_ne_zero hA hf htO)
      (mul_ne_zero (lead_outside hA hf htO hnot h₁) (lead_outside hA hf htO hnot h₂))
  · rw [excSet_eq_pair hA hf h12 ((mem_excSet hA hf).mp h₁) ((mem_excSet hA hf).mp h₂),
      Finset.card_pair h12]

/-- Item 29 in the form of the plan: some linear forms over the algebraic closure carry the
data of G8 for the normals of `Ω`. -/
theorem outer_cubics_exists (hA : CaseA alg M) (hf : DiagWitness M f) :
    ∃ m μ Lf : Fin 3 → Fin 3 → AlgebraicClosure (RatFunc k),
      CubicData m μ Lf (fun t => liftV (normal M t)) (Om M) (excSet hA hf) (regSet hA hf)
        (defSet hA hf) := by
  obtain ⟨-, -, k₀, hk, hD, hG⟩ := defect_line_G0 hA hf
  obtain ⟨P, hP⟩ := exists_singular hA hf
  obtain ⟨E₁, E₂, h12, hS, -⟩ := singular_intersection hA hf hP
  have h₁ : E₁ ∈ excSet hA hf := by rw [hS]; simp
  have h₂ : E₂ ∈ excSet hA hf := by rw [hS]; simp
  exact ⟨_, _, _, outer_cubics hA hf h₁ h₂ h12 hk hG⟩

end CharTwo

end Nine

end YangBounds.Rigid

#print axioms YangBounds.Rigid.rootBasis_of_det
#print axioms YangBounds.Rigid.RootBasis.dot_eq
#print axioms YangBounds.Rigid.RootBasis.rootCrd_m
#print axioms YangBounds.Rigid.RootBasis.eq_zero_of_rootCrd
#print axioms YangBounds.Rigid.RootBasis.sqVec_eq
#print axioms YangBounds.Rigid.CubicData.Lf_ne_zero
#print axioms YangBounds.Rigid.CubicData.crd_ne_zero
#print axioms YangBounds.Rigid.liftV_dot
#print axioms YangBounds.Rigid.liftV_injective
#print axioms YangBounds.Rigid.liftV_sqVec
#print axioms YangBounds.Rigid.liftV_smul
#print axioms YangBounds.Rigid.liftV_sum
#print axioms YangBounds.Rigid.two_eq_zero_closure
#print axioms YangBounds.Rigid.card_outerPts
#print axioms YangBounds.Rigid.outerPt_mem
#print axioms YangBounds.Rigid.outerPt_injective
#print axioms YangBounds.Rigid.exists_outerPt_eq
#print axioms YangBounds.Rigid.outerPts_eq_image
#print axioms YangBounds.Rigid.outerPt_zero
#print axioms YangBounds.Rigid.gVec_mem
#print axioms YangBounds.Rigid.gVec_ne_zero
#print axioms YangBounds.Rigid.Gsp_eq_span
#print axioms YangBounds.Rigid.sqVec_dot_gVec
#print axioms YangBounds.Rigid.gVec_linearIndependent
#print axioms YangBounds.Rigid.det_gMat_ne_zero
#print axioms YangBounds.Rigid.eq_zero_of_sum_liftV_gVec
#print axioms YangBounds.Rigid.rootMat_sq
#print axioms YangBounds.Rigid.det_rootMat_ne_zero
#print axioms YangBounds.Rigid.rootBasis
#print axioms YangBounds.Rigid.sqVec_rootM
#print axioms YangBounds.Rigid.linF_dot
#print axioms YangBounds.Rigid.linF_self
#print axioms YangBounds.Rigid.linF_nonprop
#print axioms YangBounds.Rigid.crossCoeff_zRow_defective
#print axioms YangBounds.Rigid.liftV_sqVec_normal
#print axioms YangBounds.Rigid.fCub_defective
#print axioms YangBounds.Rigid.crd_regular
#print axioms YangBounds.Rigid.liftV_normal_nonprop
#print axioms YangBounds.Rigid.rootCrd_normal_nonprop
#print axioms YangBounds.Rigid.outer_cubics
#print axioms YangBounds.Rigid.outer_cubics_exists
