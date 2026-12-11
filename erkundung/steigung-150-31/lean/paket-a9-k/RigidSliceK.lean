module

public import YangBounds.RigidMeetJ

@[expose] public section

set_option linter.unusedSimpArgs false

/-! # Profile A for ⟨3,2,9⟩: the exception slices and the deformed relations (item 23, G7)

Notation as in packages A–J: `F = RatFunc k`, `V = rowSpace F`, `Ω` the ten sites `Om M`,
`z_L`, `l_L = T z_L`, `q_L`, `p_L`, `zSum`, `lSum`, `qSum` on `F^Ω`, `R = relSp` the relations of
the pairs `(q_L, p_L)`, and `excSet = {E₁, E₂}` the two nondefective exceptions (package J).

* `planeSpace E = ker π_{n_E} ⊆ V`, the row tensors whose first two factors lie in `ker n_E`.
  It has dimension `8` (`π_n` is onto for `n ≠ 0`), so `X_E = planeSpace E` for an exception.
* The mixed tensors `(a_E b_E + b_E a_E) ⊗ g` lie in `𝒜 ∩ X_E`; hence `dim (𝒜 ∩ X_E) ≥ 3`.
* `Cex E = lSum⁻¹ (X_E)` (the space `C_E` of the prose) has `dim = 1 + dim (𝒜 ∩ X_E)`, contains
  the coordinate vector of `E`, and `zSum (Cex E) ⊆ X_E`: `T` is injective off the singular
  point, which lies on `E`.
* **Deformation.** The prose works over `F(t)`. Here `t` is a *generic element of `F`* instead
  (`F = RatFunc k` is infinite): `t β_s ≠ 1` for all `s ∈ Y`, and `n_E (a_L + t b_L) ≠ 0` for
  all `E ≠ L` in `Ω`. Then `M(t) = I + t T + t² N` is injective (companion eigenbasis, item 9),
  `q′_L = q_L + t p_L` has rank `7`, so `ker qSum′ = R`, and `D_E (Cex E) = R` for the diagonal
  `D_E(L) = n_E (a_L + t b_L)`.
* **Return to `F`** (`exception_coords`): every relation and every vector of `ker lSum` has zero
  coordinates at both exceptions. -/

noncomputable section

namespace YangBounds.Rigid

open S4BedingterAusschluss K327 Fam Fam3 Module
open Slope Slope.Brent
open Matrix

universe u

local notation "J" => S4BedingterAusschluss.Jspace
local notation "H" => S8.f0N

/-! ## Generic linear algebra -/

section Generic

variable {K : Type u} [Field K]

/-- `π_n : V → A ⊗ B₀` is onto for every `n ≠ 0` (any characteristic). -/
theorem piRow_surjective {n : Fin 3 → K} (hn : n ≠ 0) : Function.Surjective (piRow n) := by
  intro w
  obtain ⟨m, hm⟩ := dotL_surjective hn 1
  obtain ⟨x, hx0, hxn, -⟩ := exists_ne_zero_orth n n
  obtain ⟨g, hg⟩ := dotL_surjective (sqVec_ne_zero hx0) 1
  have hm' : n 0 * m 0 + n 1 * m 1 + n 2 * m 2 = 1 := by
    simpa [dotL, dotProduct, Fin.sum_univ_three] using hm
  have hxn' : x 0 * n 0 + x 1 * n 1 + x 2 * n 2 = 0 := by
    simpa [dotProduct, Fin.sum_univ_three] using hxn
  have hg' : x 0 * x 0 * g 0 + x 1 * x 1 * g 1 + x 2 * x 2 * g 2 = 1 := by
    simpa [dotL, dotProduct, sqVec, Fin.sum_univ_three, mul_assoc] using hg
  -- `u₀ = m ⊗ w + (m ⊗ w)ᵀ − m ⊗ m ⊗ c` with `c = π_n`-contraction of `w`
  let c : Fin 3 → K := fun l => n 0 * w 0 l + n 1 * w 1 l + n 2 * w 2 l
  let u0 : Ten3 K := fun i j l => m i * w j l + m j * w i l - m i * m j * c l
  let τ : K := u0 0 0 0 + u0 1 1 1 + u0 2 2 2
  let u : Ten3 K := fun i j l => u0 i j l - τ * (x i * x j * g l)
  have hu : u ∈ rowSpace K := by
    rw [mem_rowSpace]
    refine ⟨fun i j l => ?_, ?_⟩
    · simp only [u, u0]
      ring
    · have e : u 0 0 0 + u 1 1 1 + u 2 2 2 =
          τ - τ * (x 0 * x 0 * g 0 + x 1 * x 1 * g 1 + x 2 * x 2 * g 2) := by
        simp only [u, τ]
        ring
      rw [e, hg', mul_one, sub_self]
  refine ⟨⟨u, hu⟩, ?_⟩
  funext j l
  rw [piRow_apply, contr_apply, Fin.sum_univ_three]
  simp only [u, u0, τ, c]
  linear_combination (w j l - m j * (n 0 * w 0 l + n 1 * w 1 l + n 2 * w 2 l)) * hm' -
    ((m 0 * w 0 0 + m 0 * w 0 0 - m 0 * m 0 * (n 0 * w 0 0 + n 1 * w 1 0 + n 2 * w 2 0) +
      (m 1 * w 1 1 + m 1 * w 1 1 - m 1 * m 1 * (n 0 * w 0 1 + n 1 * w 1 1 + n 2 * w 2 1)) +
      (m 2 * w 2 2 + m 2 * w 2 2 - m 2 * m 2 * (n 0 * w 0 2 + n 1 * w 1 2 + n 2 * w 2 2))) *
      x j * g l) * hxn'

/-- `dim ker π_n = 8` for `n ≠ 0`. -/
theorem finrank_ker_piRow {n : Fin 3 → K} (hn : n ≠ 0) :
    finrank K (LinearMap.ker (piRow n)) = 8 := by
  have h := LinearMap.finrank_range_add_finrank_ker (piRow n)
  rw [LinearMap.range_eq_top.mpr (piRow_surjective hn), finrank_top, finrank_rowSpace] at h
  have h9 : finrank K (Ten2 K) = 9 := by simp [Module.finrank_pi_fintype]
  omega

/-- `g ↦ S ⊗ g`. -/
def sym3L (S : Ten2 K) : (Fin 3 → K) →ₗ[K] Ten3 K where
  toFun g := sym3 S g
  map_add' g g' := by
    funext i j l
    simp only [sym3_apply, Pi.add_apply]
    ring
  map_smul' c g := by
    funext i j l
    simp only [sym3_apply, Pi.smul_apply, smul_eq_mul, RingHom.id_apply]
    ring

@[simp] theorem sym3L_apply (S : Ten2 K) (g : Fin 3 → K) : sym3L S g = sym3 S g := rfl

/-- In characteristic two the mixed tensors `(a b + b a) ⊗ g` are row tensors. -/
theorem sym3_symT_mem (hTwo : (2 : K) = 0) (a b g : Fin 3 → K) :
    sym3 (symT a b) g ∈ rowSpace K := by
  rw [mem_rowSpace]
  refine ⟨fun i j l => ?_, ?_⟩
  · simp only [sym3_apply, symT, Pi.add_apply, tens2_apply]
    ring
  · simp only [sym3_apply, symT, Pi.add_apply, tens2_apply]
    linear_combination (a 0 * b 0 * g 0 + a 1 * b 1 * g 1 + a 2 * b 2 * g 2) * hTwo

/-- In characteristic two `a b + b a ≠ 0` when `a × b ≠ 0`. -/
theorem symT_ne_zero (hTwo : (2 : K) = 0) {a b : Fin 3 → K} (hn : crossProduct a b ≠ 0) :
    ∃ i j, symT a b i j ≠ 0 := by
  by_contra hall
  push Not at hall
  apply hn
  have h12 := hall 1 2
  have h20 := hall 2 0
  have h01 := hall 0 1
  simp only [symT, Pi.add_apply, tens2_apply] at h12 h20 h01
  funext i
  fin_cases i
  · simp only [cross_apply, Fin.zero_eta, Fin.isValue, Matrix.cons_val_zero, Pi.zero_apply]
    linear_combination h12 - a 2 * b 1 * hTwo
  · simp only [cross_apply, Fin.mk_one, Fin.isValue, Matrix.cons_val_one, Matrix.cons_val_zero,
      Pi.zero_apply]
    linear_combination h20 - a 0 * b 2 * hTwo
  · simp only [cross_apply, Fin.reduceFinMk, Fin.isValue, Matrix.cons_val, Pi.zero_apply]
    linear_combination h01 - a 1 * b 0 * hTwo

/-- `g ↦ (a b + b a) ⊗ g` is injective when `a × b ≠ 0`. -/
theorem sym3L_symT_injective (hTwo : (2 : K) = 0) {a b : Fin 3 → K}
    (hn : crossProduct a b ≠ 0) : Function.Injective (sym3L (symT a b)) := by
  rw [← LinearMap.ker_eq_bot, Submodule.eq_bot_iff]
  intro g hg
  rw [LinearMap.mem_ker, sym3L_apply] at hg
  obtain ⟨i, j, hij⟩ := symT_ne_zero hTwo hn
  funext l
  have e := congrFun (congrFun (congrFun hg i) j) l
  rw [sym3_apply, Pi.zero_apply, Pi.zero_apply, Pi.zero_apply, mul_eq_zero] at e
  exact e.resolve_left hij

/-- `π_n` kills `(a b + b a) ⊗ g` when `n ⬝ a = n ⬝ b = 0`. -/
theorem contr_sym3_symT {n a b : Fin 3 → K} (ha : n ⬝ᵥ a = 0) (hb : n ⬝ᵥ b = 0)
    (g : Fin 3 → K) : contr n (sym3 (symT a b) g) = 0 := by
  have ha' : n 0 * a 0 + n 1 * a 1 + n 2 * a 2 = 0 := by
    simpa [dotProduct, Fin.sum_univ_three] using ha
  have hb' : n 0 * b 0 + n 1 * b 1 + n 2 * b 2 = 0 := by
    simpa [dotProduct, Fin.sum_univ_three] using hb
  funext j l
  rw [contr_apply, Fin.sum_univ_three]
  simp only [sym3_apply, symT, Pi.add_apply, tens2_apply, Pi.zero_apply]
  linear_combination (b j * g l) * ha' + (a j * g l) * hb'

/-- In characteristic two the mixed tensors have zero diagonal. -/
theorem sym3_symT_diag (hTwo : (2 : K) = 0) (a b g : Fin 3 → K) (i l : Fin 3) :
    sym3 (symT a b) g i i l = 0 := by
  simp only [sym3_apply, symT, Pi.add_apply, tens2_apply]
  linear_combination (a i * b i * g l) * hTwo

/-- An eigenvector of an operator with an eigenbasis has an eigenvalue of the basis. -/
theorem eq_zero_of_eigenbasis {W : Type*} [AddCommGroup W] [Module K W]
    {ι : Type*} [Fintype ι] (C : Module.End K W) (B : Basis ι K W) (β : ι → K)
    (hB : ∀ s, C (B s) = β s • B s) {μ : K} (hμ : ∀ s, β s ≠ μ) {v : W} (hv : C v = μ • v) :
    v = 0 := by
  have hexp : C v = ∑ s, (B.repr v s * β s) • B s := by
    conv_lhs => rw [← B.sum_repr v]
    rw [map_sum]
    refine Finset.sum_congr rfl fun s _ => ?_
    rw [map_smul, hB, smul_smul]
  have hexp' : μ • v = ∑ s, (μ * B.repr v s) • B s := by
    conv_lhs => rw [← B.sum_repr v]
    rw [Finset.smul_sum]
    refine Finset.sum_congr rfl fun s _ => ?_
    rw [smul_smul]
  have hcoef : (fun s => B.repr v s * β s) = fun s => μ * B.repr v s := by
    funext s
    have := congrArg (fun w => B.repr w s) (hexp.symm.trans (hv.trans hexp'))
    simpa only [B.repr_sum_self] using this
  have hrepr : B.repr v = 0 := by
    ext s
    have es := congrFun hcoef s
    by_contra hs
    apply hμ s
    apply mul_left_cancel₀ hs
    rw [es, mul_comm]
  exact B.repr.injective (by rw [hrepr, map_zero])

end Generic

/-! ## The A₉ frame -/

section Nine

variable {k : Type u} [Field k]
variable {alg : BilinearAlgorithm k 3 2 9 44} {M : BilinearAlgorithm (RatFunc k) 3 2 9 44}

local notation "F" => RatFunc k

variable {f : Fin 3 → H M}

/-- `V_E = ker π_{n_E}`: the row tensors with first two factors in `ker n_E`. -/
def planeSpace (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) (E : Fin 44) :
    Submodule F (rowSpace F) :=
  LinearMap.ker (piRow (normal M E))

/-- `q′_L = q_L + t p_L`. -/
def rowQT (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) (f : Fin 3 → H M) (t : F) (L : Fin 44) :
    Ten2 F :=
  rowQ M f L + t • rowP M f L

/-- `c ↦ ∑_{L ∈ Ω} c_L q′_L`. -/
def qSumT (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) (f : Fin 3 → H M) (t : F) :
    ({L // L ∈ Om M} → F) →ₗ[F] Ten2 F :=
  Fintype.linearCombination F fun L : {L // L ∈ Om M} => rowQT M f t L.1

theorem qSumT_apply (t : F) (c : {L // L ∈ Om M} → F) :
    qSumT M f t c = ∑ L, c L • rowQT M f t L.1 := by
  rw [qSumT, Fintype.linearCombination_apply]

/-- `D_E(L) = n_E (a_L + t b_L)`. -/
def coefD (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) (E : Fin 44) (t : F) (L : Fin 44) : F :=
  normal M E ⬝ᵥ (aPt M L + t • bPt M L)

theorem coefD_eq (E : Fin 44) (t : F) (L : Fin 44) :
    coefD M E t L = normal M E ⬝ᵥ aPt M L + t * (normal M E ⬝ᵥ bPt M L) := by
  rw [coefD, dotProduct_add, dotProduct_smul, smul_eq_mul]

/-- `D_E` vanishes at `E` itself. -/
theorem coefD_self (E : Fin 44) (t : F) : coefD M E t E = 0 := by
  have ha : normal M E ⬝ᵥ aPt M E = 0 := by
    rw [dotProduct_comm, normal]
    exact dot_self_cross _ _
  have hb : normal M E ⬝ᵥ bPt M E = 0 := by
    rw [dotProduct_comm, normal]
    exact dot_cross_self _ _
  rw [coefD_eq, ha, hb, mul_zero, add_zero]

/-- The diagonal operator `D_E = diag_L (n_E (a_L + t b_L))` on `F^Ω`. -/
def diagD (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) (E : Fin 44) (t : F) :
    ({L // L ∈ Om M} → F) →ₗ[F] ({L // L ∈ Om M} → F) where
  toFun c := fun L => coefD M E t L.1 * c L
  map_add' c c' := by
    funext L
    simp only [Pi.add_apply]
    ring
  map_smul' a c := by
    funext L
    simp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply]
    ring

@[simp] theorem diagD_apply (E : Fin 44) (t : F) (c : {L // L ∈ Om M} → F)
    (L : {L // L ∈ Om M}) : diagD M E t c L = coefD M E t L.1 * c L := rfl

/-- A *generic* parameter: `t β_s ≠ 1` on `Y`, and `n_E (a_L + t b_L) ≠ 0` for `E ≠ L` in `Ω`. -/
def Generic (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) (t : F) : Prop :=
  (∀ s ∈ Yset M, t * bVec M 0 s ≠ 1) ∧
    ∀ E ∈ Om M, ∀ L ∈ Om M, E ≠ L → coefD M E t L ≠ 0

/-- `RatFunc k` is infinite. -/
theorem infinite_ratFunc : Infinite (RatFunc k) :=
  Infinite.of_injective (algebraMap (Polynomial k) (RatFunc k))
    (IsFractionRing.injective (Polynomial k) (RatFunc k))

section CharTwo

variable [CharP k 2]

/-! ### The plane space of an exception -/

/-- `X_L ≤ V_L` for every site. -/
theorem XL_le_planeSpace (hA : CaseA alg M) (hf : DiagWitness M f) (E : Fin 44) :
    XL M f E ≤ planeSpace M E := by
  intro x hx
  rw [planeSpace, LinearMap.mem_ker, piRow_eq_pi0_comp hA hf, LinearMap.comp_apply,
    LinearMap.mem_ker.mp (XL_le_ker_blockOp hA hf E hx), map_zero]

omit [CharP k 2] in
/-- `dim V_E = 8` for `E ∈ Ω`. -/
theorem finrank_planeSpace (hA : CaseA alg M) {E : Fin 44} (hE : E ∈ Om M) :
    finrank F (planeSpace M E) = 8 :=
  finrank_ker_piRow (normal_ne_zero M hA.scaled hE)

/-- `X_E = V_E` for a nondefective exception. -/
theorem XL_eq_planeSpace (hA : CaseA alg M) (hf : DiagWitness M f) {E : Fin 44}
    (hE : E ∈ excSet hA hf) : XL M f E = planeSpace M E := by
  have hex := (mem_excSet hA hf).mp hE
  refine Submodule.eq_of_le_of_finrank_eq (XL_le_planeSpace hA hf E) ?_
  rw [finrank_XL_of_exceptional hA hf hex, finrank_planeSpace hA hex.1]

/-- `X_L` is `T`- and `N`-invariant (it is `ker A (n_L)`). -/
theorem rowTN_mem_XL (hA : CaseA alg M) (hf : DiagWitness M f) (E : Fin 44) {x : rowSpace F}
    (hx : x ∈ XL M f E) : rowT hA hf x ∈ XL M f E ∧ rowN hA hf x ∈ XL M f E := by
  rw [← ker_blockOp_normal hA hf E] at hx ⊢
  rw [LinearMap.mem_ker] at hx
  exact ⟨by rw [LinearMap.mem_ker, blockOp_rowT, hx, map_zero],
    by rw [LinearMap.mem_ker, blockOp_rowN, hx, map_zero]⟩

/-- The mixed tensors `(a_E b_E + b_E a_E) ⊗ g` as row tensors. -/
def mixMap (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) (E : Fin 44) :
    (Fin 3 → F) →ₗ[F] rowSpace F :=
  LinearMap.codRestrict (rowSpace F) (sym3L (symT (aPt M E) (bPt M E)))
    (fun g => sym3_symT_mem two_eq_zero_ratFunc _ _ g)

theorem mixMap_injective (hA : CaseA alg M) {E : Fin 44} (hE : E ∈ Om M) :
    Function.Injective (mixMap M E) := by
  intro g g' h
  apply sym3L_symT_injective two_eq_zero_ratFunc (normal_ne_zero' hA hE)
  exact congrArg Subtype.val h

/-- The mixed tensors lie in `𝒜 ∩ V_E`. -/
theorem mixMap_mem (E : Fin 44) (g : Fin 3 → F) :
    mixMap M E g ∈ Alt F ⊓ planeSpace M E := by
  refine Submodule.mem_inf.mpr ⟨?_, ?_⟩
  · rw [mem_Alt]
    intro i l
    exact sym3_symT_diag two_eq_zero_ratFunc _ _ g i l
  · have ha : normal M E ⬝ᵥ aPt M E = 0 := by
      rw [dotProduct_comm, normal]
      exact dot_self_cross _ _
    have hb : normal M E ⬝ᵥ bPt M E = 0 := by
      rw [dotProduct_comm, normal]
      exact dot_cross_self _ _
    rw [planeSpace, LinearMap.mem_ker, piRow_apply]
    exact contr_sym3_symT ha hb g

/-- `dim (𝒜 ∩ X_E) ≥ 3` for a nondefective exception. -/
theorem three_le_finrank_Alt_inf_XL (hA : CaseA alg M) (hf : DiagWitness M f) {E : Fin 44}
    (hE : E ∈ excSet hA hf) : 3 ≤ finrank F ↥(Alt F ⊓ XL M f E) := by
  have hOm := ((mem_excSet hA hf).mp hE).1
  have hle : LinearMap.range (mixMap M E) ≤ Alt F ⊓ XL M f E := by
    rintro _ ⟨g, rfl⟩
    rw [XL_eq_planeSpace hA hf hE]
    exact mixMap_mem E g
  have h := Submodule.finrank_mono hle
  rw [LinearMap.finrank_range_of_inj (mixMap_injective hA hOm), Module.finrank_fin_fun] at h
  exact h

/-! ### The space `C_E` -/

/-- `C_E = lSum⁻¹ (X_E)`: coefficient vectors `c` with `∑ c_L l_L ∈ X_E`. -/
def Cex (hA : CaseA alg M) (hf : DiagWitness M f) (E : Fin 44) :
    Submodule F ({L // L ∈ Om M} → F) :=
  (XL M f E).comap (lSum hA hf)

/-- `ker lSum ≤ C_E`. -/
theorem ker_lSum_le_Cex (hA : CaseA alg M) (hf : DiagWitness M f) (E : Fin 44) :
    LinearMap.ker (lSum hA hf) ≤ Cex hA hf E := by
  intro c hc
  rw [Cex, Submodule.mem_comap, LinearMap.mem_ker.mp hc]
  exact zero_mem _

/-- `dim C_E = 1 + dim (𝒜 ∩ X_E)`. -/
theorem finrank_Cex (hA : CaseA alg M) (hf : DiagWitness M f) (E : Fin 44) :
    finrank F (Cex hA hf E) = 1 + finrank F ↥(Alt F ⊓ XL M f E) := by
  change finrank F ((XL M f E).comap (lSum hA hf)) = _
  have h := finrank_inf_ker_add_map (Cex hA hf E) (lSum hA hf)
  rw [inf_eq_right.mpr (ker_lSum_le_Cex hA hf E), finrank_ker_lSum hA hf, Cex,
    Submodule.map_comap_eq, (range_lSum hA hf).1] at h
  omega

/-- The coordinate vector of an exception lies in `C_E`: `l_E ∈ U_E ≤ X_E`. -/
theorem single_mem_Cex (hA : CaseA alg M) (hf : DiagWitness M f) {E : Fin 44}
    (hE : E ∈ excSet hA hf) :
    (Pi.single (⟨E, ((mem_excSet hA hf).mp hE).1⟩ : {L // L ∈ Om M}) (1 : F)) ∈
      Cex hA hf E := by
  have hex := (mem_excSet hA hf).mp hE
  rw [Cex, Submodule.mem_comap, lSum, Fintype.linearCombination_apply_single, one_smul]
  exact hex.2.1 (Submodule.subset_span (by simp))

/-- `zSum (C_E) ⊆ X_E`: `T` is injective off the singular point, which lies on `E`. -/
theorem zSum_mem_XL_of_mem_Cex (hA : CaseA alg M) (hf : DiagWitness M f) {E : Fin 44}
    (hE : E ∈ excSet hA hf) {c : {L // L ∈ Om M} → F} (hc : c ∈ Cex hA hf E) :
    zSum hf c ∈ XL M f E := by
  obtain ⟨P, hP⟩ := exists_singular hA hf
  have hOm := ((mem_excSet hA hf).mp hE).1
  have hon : OnL M E P := (onL_singular_iff hA hf hP hOm).mpr hE
  rw [Cex, Submodule.mem_comap, lSum_eq, LinearMap.comp_apply] at hc
  rw [← ker_blockOp_normal hA hf E] at hc ⊢
  rw [LinearMap.mem_ker] at hc ⊢
  set y := blockOp hA hf (normal M E) (zSum hf c)
  have hyT : rowT hA hf y = 0 := by rw [← blockOp_rowT, hc]
  have hyP : y ∈ Xblk M f P := ker_rowT_le_Xblk hA hf hP (LinearMap.mem_ker.mpr hyT)
  have e1 : blkProj hA hf P y = y := blkProj_self hA hf (mem_Ypts_of_singular hA hf hP) hyP
  have e2 : blkProj hA hf P y = 0 := by
    rw [blkProj_blockOp]
    unfold OnL at hon
    rw [hon, zero_smul]
  rw [← e1, e2]

/-- `C_E.map zSum ≤ X_E`. -/
theorem map_Cex_zSum_le (hA : CaseA alg M) (hf : DiagWitness M f) {E : Fin 44}
    (hE : E ∈ excSet hA hf) : (Cex hA hf E).map (zSum hf) ≤ XL M f E := by
  rintro _ ⟨c, hc, rfl⟩
  exact zSum_mem_XL_of_mem_Cex hA hf hE hc

/-! ### The pencil `M(t) = I + t T + t² N` -/

/-- `C (x, μ x) = (μ x, N x + μ T x)`. -/
theorem companion_pair_apply (hA : CaseA alg M) (hf : DiagWitness M f) (x : rowSpace F)
    (μ : F) :
    companion (rowT hA hf) (rowN hA hf) (x, μ • x) =
      (μ • x, rowN hA hf x + μ • rowT hA hf x) := by
  rw [companion_apply, map_smul]

/-- `(x, μ x)` is a companion eigenvector for `μ` when `N x + μ T x = μ² x`. -/
theorem companion_pair (hA : CaseA alg M) (hf : DiagWitness M f) {x : rowSpace F} {μ : F}
    (h : rowN hA hf x + μ • rowT hA hf x = μ • μ • x) :
    companion (rowT hA hf) (rowN hA hf) (x, μ • x) =
      μ • ((x, μ • x) : rowSpace F × rowSpace F) := by
  rw [companion_pair_apply, Prod.smul_mk, h]

/-- `M(t)` is injective when `t β_s ≠ 1` for every `s ∈ Y`. -/
theorem pencil_one_injective (hA : CaseA alg M) (hf : DiagWitness M f) {t : F}
    (ht : ∀ s ∈ Yset M, t * bVec M 0 s ≠ 1) :
    Function.Injective (pencil (rowT hA hf) (rowN hA hf) 1 t) := by
  classical
  obtain ⟨B, hB⟩ : ∃ B : Basis (Yset M) F (rowSpace F × rowSpace F),
      ∀ s : Yset M, companion (rowT hA hf) (rowN hA hf) (B s) = bVec M 0 s • B s :=
    ⟨eigenBasis hA hf, fun s => by rw [coe_eigenBasis]; exact companion_eigVec hA hf s⟩
  rw [← LinearMap.ker_eq_bot, Submodule.eq_bot_iff]
  intro x hx
  rw [LinearMap.mem_ker, pencil_apply, one_pow, one_smul, one_mul] at hx
  by_cases h0 : t = 0
  · rw [h0, zero_smul, add_zero, zero_pow two_ne_zero, zero_smul, add_zero] at hx
    exact hx
  have hμt : t⁻¹ * t = 1 := inv_mul_cancel₀ h0
  -- `μ² x + μ T x + N x = 0` with `μ = t⁻¹`
  have e : (t⁻¹ ^ 2) • x + t⁻¹ • rowT hA hf x + rowN hA hf x = 0 := by
    have := congrArg (fun y => (t⁻¹ ^ 2) • y) hx
    simp only [smul_add, smul_smul, smul_zero] at this
    have h1 : t⁻¹ ^ 2 * t = t⁻¹ := by rw [pow_two, mul_assoc, hμt, mul_one]
    have h2 : t⁻¹ ^ 2 * t ^ 2 = 1 := by rw [← mul_pow, hμt, one_pow]
    rwa [h1, h2, one_smul] at this
  -- `(x, μ x)` is a companion eigenvector with eigenvalue `μ`
  have hNT : rowN hA hf x + t⁻¹ • rowT hA hf x = t⁻¹ • t⁻¹ • x := by
    have h2 : (2 : F) • (t⁻¹ • t⁻¹ • x) = 0 := by rw [two_eq_zero_ratFunc, zero_smul]
    have key : rowN hA hf x + t⁻¹ • rowT hA hf x - t⁻¹ • t⁻¹ • x =
        ((t⁻¹ ^ 2) • x + t⁻¹ • rowT hA hf x + rowN hA hf x) - (2 : F) • (t⁻¹ • t⁻¹ • x) := by
      rw [two_smul, pow_two, mul_smul]
      abel
    rw [e, h2, sub_zero] at key
    exact sub_eq_zero.mp key
  have hcomp := companion_pair hA hf hNT
  have hv0 := eq_zero_of_eigenbasis _ B (fun s => bVec M 0 s) hB (μ := t⁻¹)
    (fun s hs => ht s s.2 (by rw [hs, mul_inv_cancel₀ h0])) hcomp
  exact (Prod.mk_eq_zero.mp hv0).1

/-- `M(t) z_L = (a_L + t b_L) ⊗ (q_L + t p_L)`. -/
theorem pencil_zRow_coe (hA : CaseA alg M) (hf : DiagWitness M f) (t : F) (L : Fin 44) :
    ((pencil (rowT hA hf) (rowN hA hf) 1 t (zRow hf L) : rowSpace F) : Ten3 F) =
      tens (aPt M L + t • bPt M L) (rowQT M f t L) := by
  rw [pencil_apply, Submodule.coe_add, Submodule.coe_add, Submodule.coe_smul,
    Submodule.coe_smul, Submodule.coe_smul, zRow, rowT_rowZ, rowN_rowZ]
  funext i j l
  simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, rowZ, rowTZ, rowNZ, rowQT, tens_apply]
  ring

/-- `π_{n_E} (M(t) z_L) = D_E(L) q′_L`. -/
theorem piRow_pencil_zRow (hA : CaseA alg M) (hf : DiagWitness M f) (E : Fin 44) (t : F)
    (L : Fin 44) :
    piRow (normal M E) (pencil (rowT hA hf) (rowN hA hf) 1 t (zRow hf L)) =
      coefD M E t L • rowQT M f t L := by
  rw [piRow_apply, pencil_zRow_coe, contr_tens]
  rfl

/-! ### The deformed relations -/

omit [CharP k 2] in
/-- `R ≤ ker qSum′`. -/
theorem relSp_le_ker_qSumT (t : F) : relSp M f ≤ LinearMap.ker (qSumT M f t) := by
  intro c hc
  rw [relSp, LinearMap.mem_ker, pairMap_apply] at hc
  have h1 : ∑ L : {L // L ∈ Om M}, c L • rowQ M f L.1 = 0 := by
    have := congrArg Prod.fst hc
    simpa [Prod.fst_sum] using this
  have h2 : ∑ L : {L // L ∈ Om M}, c L • rowP M f L.1 = 0 := by
    have := congrArg Prod.snd hc
    simpa [Prod.snd_sum] using this
  rw [LinearMap.mem_ker, qSumT_apply]
  simp only [rowQT, smul_add, Finset.sum_add_distrib, smul_comm (c _) t, ← Finset.smul_sum, h1,
    h2, smul_zero, add_zero]

omit [CharP k 2] in
/-- `tens x (w + w') = tens x w + tens x w'`. -/
theorem tens_add_right (x : Fin 3 → F) (w w' : Ten2 F) :
    tens x (w + w') = tens x w + tens x w' := by
  funext i j l
  simp only [tens_apply, Pi.add_apply]
  ring

omit [CharP k 2] in
/-- `tens x (a • w) = a • tens x w`. -/
theorem tens_smul_right (x : Fin 3 → F) (a : F) (w : Ten2 F) :
    tens x (a • w) = a • tens x w := by
  funext i j l
  simp only [tens_apply, Pi.smul_apply, smul_eq_mul]
  ring

/-- `A ⊗ Q′ → E / V` is onto: `[b_L ⊗ q′_L] = [b_L ⊗ q_L]` since `b_L ⊗ p_L = N z_L ∈ V`. -/
theorem map_AQ_quotMap_T (hA : CaseA alg M) (hf : DiagWitness M f) (t : F) :
    (AQ (LinearMap.range (qSumT M f t))).map (quotMap (K := F)) = ⊤ := by
  rw [eq_top_iff, ← span_quotMap_bq hA hf, Submodule.span_le]
  rintro _ ⟨L, rfl⟩
  refine ⟨tens (bPt M L.1) (rowQT M f t L.1), tens_mem_AQ _ ?_, ?_⟩
  · rw [qSumT, Fintype.range_linearCombination]
    exact Submodule.subset_span ⟨L, rfl⟩
  · have hN : quotMap (rowNZ M f L.1) = 0 := LinearMap.mem_ker.mp (rowNZ_mem hA hf L.1)
    rw [rowQT, tens_add_right, tens_smul_right, map_add, map_smul]
    change quotMap (bq M f L.1) + t • quotMap (rowNZ M f L.1) = quotMap (bq M f L.1)
    rw [hN, smul_zero, add_zero]

/-- `dim ((A ⊗ Q′) ∩ V) + 10 = 3 dim Q′`. -/
theorem finrank_AQ_inf_T (hA : CaseA alg M) (hf : DiagWitness M f) (t : F) :
    finrank F ↥(AQ (LinearMap.range (qSumT M f t)) ⊓ rowSpace F) + 10 =
      3 * finrank F (LinearMap.range (qSumT M f t)) := by
  have h := finrank_inf_ker_add_map (AQ (LinearMap.range (qSumT M f t))) (quotMap (K := F))
  rw [map_AQ_quotMap_T hA hf t, finrank_top, finrank_QCoord, finrank_AQ] at h
  exact h

/-- The `M(t) z_L` lie in `(A ⊗ Q′) ∩ V`. -/
theorem map_range_pencil_zSum_le (hA : CaseA alg M) (hf : DiagWitness M f) (t : F) :
    (LinearMap.range (pencil (rowT hA hf) (rowN hA hf) 1 t ∘ₗ zSum hf)).map
        (rowSpace F).subtype ≤ AQ (LinearMap.range (qSumT M f t)) ⊓ rowSpace F := by
  rintro _ ⟨x, ⟨c, rfl⟩, rfl⟩
  refine ⟨?_, (_ : rowSpace F).2⟩
  intro i
  rw [Submodule.subtype_apply, LinearMap.comp_apply, zSum_apply, map_sum, Submodule.coe_sum,
    Finset.sum_apply]
  refine Submodule.sum_mem _ fun L _ => ?_
  rw [map_smul, Submodule.coe_smul, Pi.smul_apply, pencil_zRow_coe, tens_eq_smul]
  refine Submodule.smul_mem _ _ (Submodule.smul_mem _ _ ?_)
  rw [qSumT, Fintype.range_linearCombination]
  exact Submodule.subset_span ⟨L, rfl⟩

/-- **Rank of the deformed `q`.** For `M(t)` injective, `dim span {q′_L} ≥ 7`. -/
theorem seven_le_finrank_range_qSumT (hA : CaseA alg M) (hf : DiagWitness M f) {t : F}
    (ht : Function.Injective (pencil (rowT hA hf) (rowN hA hf) 1 t)) :
    7 ≤ finrank F (LinearMap.range (qSumT M f t)) := by
  have hinj : Function.Injective (pencil (rowT hA hf) (rowN hA hf) 1 t ∘ₗ zSum hf) := by
    rw [LinearMap.coe_comp]
    exact ht.comp (zSum_injective hA hf)
  have hc : finrank F ({L // L ∈ Om M} → F) = 10 := by
    rw [Module.finrank_fintype_fun_eq_card, card_Om_subtype hA]
  have hz := (LinearMap.finrank_range_of_inj hinj).trans hc
  have hmap := (Submodule.finrank_map_subtype_eq (rowSpace F)
    (LinearMap.range (pencil (rowT hA hf) (rowN hA hf) 1 t ∘ₗ zSum hf))).trans hz
  have hle := Submodule.finrank_mono (map_range_pencil_zSum_le hA hf t)
  have hdim := finrank_AQ_inf_T hA hf t
  omega

/-- **`ker qSum′ = R`** for `M(t)` injective. -/
theorem ker_qSumT_eq (hA : CaseA alg M) (hf : DiagWitness M f) {t : F}
    (ht : Function.Injective (pencil (rowT hA hf) (rowN hA hf) 1 t)) :
    LinearMap.ker (qSumT M f t) = relSp M f := by
  have h7 := seven_le_finrank_range_qSumT hA hf ht
  have hrn := LinearMap.finrank_range_add_finrank_ker (qSumT M f t)
  rw [Module.finrank_fintype_fun_eq_card, card_Om_subtype hA] at hrn
  have hR := (defect_line_G0 hA hf).2.1
  symm
  refine Submodule.eq_of_le_of_finrank_le (relSp_le_ker_qSumT t) ?_
  omega

/-- **Contraction with `n_E`.** For `c ∈ C_E`, `D_E c ∈ ker qSum′`. -/
theorem diagD_mem_ker_qSumT (hA : CaseA alg M) (hf : DiagWitness M f) {E : Fin 44}
    (hE : E ∈ excSet hA hf) (t : F) {c : {L // L ∈ Om M} → F} (hc : c ∈ Cex hA hf E) :
    diagD M E t c ∈ LinearMap.ker (qSumT M f t) := by
  have hz := zSum_mem_XL_of_mem_Cex hA hf hE hc
  -- `M(t) z(c) ∈ X_E`
  have hMz : pencil (rowT hA hf) (rowN hA hf) 1 t (zSum hf c) ∈ XL M f E := by
    obtain ⟨hT, hN⟩ := rowTN_mem_XL hA hf E hz
    rw [pencil_apply]
    exact add_mem (add_mem (Submodule.smul_mem _ _ hz) (Submodule.smul_mem _ _ hT))
      (Submodule.smul_mem _ _ hN)
  have h0 := XL_le_planeSpace hA hf E hMz
  rw [planeSpace, LinearMap.mem_ker, zSum_apply, map_sum, map_sum] at h0
  simp only [map_smul, piRow_pencil_zRow] at h0
  rw [LinearMap.mem_ker, qSumT_apply, ← h0]
  refine Finset.sum_congr rfl fun L _ => ?_
  rw [diagD_apply, smul_smul, mul_comm]

omit [CharP k 2] in
/-- With a generic `t`, `ker D_E` is at most the line of the coordinate vector of `E`. -/
theorem finrank_ker_diagD_le {E : Fin 44} (hE : E ∈ Om M) {t : F}
    (ht : Generic M t) : finrank F (LinearMap.ker (diagD M E t)) ≤ 1 := by
  classical
  set e : {L // L ∈ Om M} := ⟨E, hE⟩
  have hle : LinearMap.ker (diagD M E t) ≤ F ∙ (Pi.single e (1 : F)) := by
    intro c hc
    rw [LinearMap.mem_ker] at hc
    rw [Submodule.mem_span_singleton]
    refine ⟨c e, ?_⟩
    funext L
    by_cases hL : L = e
    · subst hL
      simp
    · have hne : E ≠ L.1 := fun h => hL (Subtype.ext h.symm)
      have h1 := congrFun hc L
      rw [diagD_apply, Pi.zero_apply, mul_eq_zero] at h1
      rw [Pi.smul_apply, Pi.single_eq_of_ne hL, smul_zero,
        h1.resolve_left (ht.2 E hE L.1 L.2 hne)]
  have := Submodule.finrank_mono hle
  rw [finrank_span_singleton (Pi.single_ne_zero_iff.mpr one_ne_zero)] at this
  exact this

/-! ### Existence of a generic parameter -/

/-- For `E ≠ L` in `Ω`, `n_E` does not vanish on both `a_L` and `b_L`. -/
theorem not_dot_both_zero (hA : CaseA alg M) (hf : DiagWitness M f) {E L : Fin 44}
    (hE : E ∈ Om M) (hL : L ∈ Om M) (hne : E ≠ L) :
    ¬ (normal M E ⬝ᵥ aPt M L = 0 ∧ normal M E ⬝ᵥ bPt M L = 0) := by
  rintro ⟨ha, hb⟩
  obtain ⟨c, hc⟩ := eq_smul_cross_of_dot (aPt M L) (bPt M L) (normal M E)
    (normal_ne_zero' hA hL) (by rwa [dotProduct_comm]) (by rwa [dotProduct_comm])
  exact normal_ne_smul hA hf hE hL hne c hc

/-- A generic parameter exists: only finitely many `t ∈ F` are excluded. -/
theorem exists_generic (hA : CaseA alg M) (hf : DiagWitness M f) : ∃ t : F, Generic M t := by
  classical
  have : Infinite (RatFunc k) := infinite_ratFunc
  let S₁ : Finset F := Finset.univ.image fun s : Fin 44 => (bVec M 0 s)⁻¹
  let S₂ : Finset F := Finset.univ.image fun p : Fin 44 × Fin 44 =>
    -(normal M p.1 ⬝ᵥ aPt M p.2) / (normal M p.1 ⬝ᵥ bPt M p.2)
  obtain ⟨t, ht⟩ := Infinite.exists_notMem_finset (S₁ ∪ S₂)
  refine ⟨t, fun s _ h1 => ?_, fun E hE L hL hne h0 => ?_⟩
  · apply ht
    refine Finset.mem_union_left _ (Finset.mem_image.mpr ⟨s, Finset.mem_univ _, ?_⟩)
    exact (eq_inv_of_mul_eq_one_left h1).symm
  · rw [coefD_eq] at h0
    by_cases hb : normal M E ⬝ᵥ bPt M L = 0
    · rw [hb, mul_zero, add_zero] at h0
      exact not_dot_both_zero hA hf hE hL hne ⟨h0, hb⟩
    · apply ht
      refine Finset.mem_union_right _ (Finset.mem_image.mpr ⟨(E, L), Finset.mem_univ _, ?_⟩)
      change -(normal M E ⬝ᵥ aPt M L) / (normal M E ⬝ᵥ bPt M L) = t
      rw [div_eq_iff hb]
      linear_combination -h0

/-- **Item 23 (`deformed_relations`), G7.** For a nondefective exception `E` and a generic
`t ∈ F`: `ker qSum′ = R` and `D_E (C_E) = R`, with `q′ = q + t p` and `D_E(L) = n_E (a_L + t b_L)`.
Along the way `dim C_E = 4`. -/
theorem deformed_relations (hA : CaseA alg M) (hf : DiagWitness M f) {E : Fin 44}
    (hE : E ∈ excSet hA hf) {t : F} (ht : Generic M t) :
    LinearMap.ker (qSumT M f t) = relSp M f ∧ (Cex hA hf E).map (diagD M E t) = relSp M f ∧
      finrank F (Cex hA hf E) = 4 := by
  have hOm := ((mem_excSet hA hf).mp hE).1
  have hker := ker_qSumT_eq hA hf (pencil_one_injective hA hf ht.1)
  have hle : (Cex hA hf E).map (diagD M E t) ≤ relSp M f := by
    rw [← hker]
    rintro _ ⟨c, hc, rfl⟩
    exact diagD_mem_ker_qSumT hA hf hE t hc
  have hR := (defect_line_G0 hA hf).2.1
  have h3 := three_le_finrank_Alt_inf_XL hA hf hE
  have hC := finrank_Cex hA hf E
  have hrn := finrank_inf_ker_add_map (Cex hA hf E) (diagD M E t)
  have hk : finrank F ↥(Cex hA hf E ⊓ LinearMap.ker (diagD M E t)) ≤ 1 :=
    (Submodule.finrank_mono inf_le_right).trans (finrank_ker_diagD_le hOm ht)
  have hmap := Submodule.finrank_mono hle
  refine ⟨hker, Submodule.eq_of_le_of_finrank_le hle (by omega), by omega⟩

/-- **Item 23 (`exception_slice`), G7.** For a nondefective exception `E`: `X_E = V_E`,
`dim (𝒜 ∩ X_E) = 3`, `dim C_E = 4` and `zSum (C_E) ⊆ X_E`. -/
theorem exception_slice (hA : CaseA alg M) (hf : DiagWitness M f) {E : Fin 44}
    (hE : E ∈ excSet hA hf) :
    XL M f E = planeSpace M E ∧ finrank F ↥(Alt F ⊓ XL M f E) = 3 ∧
      finrank F (Cex hA hf E) = 4 ∧ (Cex hA hf E).map (zSum hf) ≤ XL M f E := by
  obtain ⟨t, ht⟩ := exists_generic hA hf
  have h4 := (deformed_relations hA hf hE ht).2.2
  have hC := finrank_Cex hA hf E
  exact ⟨XL_eq_planeSpace hA hf hE, by omega, h4, map_Cex_zSum_le hA hf hE⟩

/-! ### Return to `F` -/

/-- Every relation of the pairs has zero coordinate at a nondefective exception. -/
theorem relSp_coord_exception (hA : CaseA alg M) (hf : DiagWitness M f)
    (L : {L // L ∈ Om M}) (hL : L.1 ∈ excSet hA hf) {c : {L // L ∈ Om M} → F}
    (hc : c ∈ relSp M f) : c L = 0 := by
  obtain ⟨t, ht⟩ := exists_generic hA hf
  rw [← (deformed_relations hA hf hL ht).2.1] at hc
  obtain ⟨c', -, rfl⟩ := hc
  rw [diagD_apply, coefD_self, zero_mul]

/-- **Item 23 (`exception_coords`), return over `F`.** At a nondefective exception `E`, every
relation `c ∈ R` and every `c ∈ ker lSum` has `c_E = 0`. -/
theorem exception_coords (hA : CaseA alg M) (hf : DiagWitness M f)
    (L : {L // L ∈ Om M}) (hL : L.1 ∈ excSet hA hf) :
    (∀ c ∈ relSp M f, c L = 0) ∧ ∀ c ∈ LinearMap.ker (lSum hA hf), c L = 0 := by
  refine ⟨fun c hc => relSp_coord_exception hA hf L hL hc, fun c hc => ?_⟩
  -- the other exception `E′`
  obtain ⟨P, hP⟩ := exists_singular hA hf
  obtain ⟨E₁, E₂, h12, hS, -⟩ := singular_intersection hA hf hP
  obtain ⟨E', hE', hne⟩ : ∃ E', E' ∈ excSet hA hf ∧ E' ≠ L.1 := by
    by_cases h : L.1 = E₁
    · exact ⟨E₂, by rw [hS]; simp, fun e => h12 (h.symm.trans e.symm)⟩
    · exact ⟨E₁, by rw [hS]; simp, fun e => h e.symm⟩
  have hE'Om := ((mem_excSet hA hf).mp hE').1
  obtain ⟨t, ht⟩ := exists_generic hA hf
  have hmem : diagD M E' t c ∈ relSp M f := by
    rw [← (deformed_relations hA hf hE' ht).2.1]
    exact ⟨c, ker_lSum_le_Cex hA hf E' hc, rfl⟩
  have h0 := relSp_coord_exception hA hf L hL hmem
  rw [diagD_apply, mul_eq_zero] at h0
  exact h0.resolve_left (ht.2 E' hE'Om L.1 L.2 hne)

end CharTwo

end Nine

#print axioms piRow_surjective
#print axioms finrank_ker_piRow
#print axioms sym3_symT_mem
#print axioms symT_ne_zero
#print axioms sym3L_symT_injective
#print axioms contr_sym3_symT
#print axioms sym3_symT_diag
#print axioms eq_zero_of_eigenbasis
#print axioms qSumT_apply
#print axioms coefD_eq
#print axioms coefD_self
#print axioms infinite_ratFunc
#print axioms XL_le_planeSpace
#print axioms finrank_planeSpace
#print axioms XL_eq_planeSpace
#print axioms rowTN_mem_XL
#print axioms mixMap_injective
#print axioms mixMap_mem
#print axioms three_le_finrank_Alt_inf_XL
#print axioms ker_lSum_le_Cex
#print axioms finrank_Cex
#print axioms single_mem_Cex
#print axioms zSum_mem_XL_of_mem_Cex
#print axioms map_Cex_zSum_le
#print axioms companion_pair_apply
#print axioms companion_pair
#print axioms pencil_one_injective
#print axioms pencil_zRow_coe
#print axioms piRow_pencil_zRow
#print axioms relSp_le_ker_qSumT
#print axioms tens_add_right
#print axioms tens_smul_right
#print axioms map_AQ_quotMap_T
#print axioms finrank_AQ_inf_T
#print axioms map_range_pencil_zSum_le
#print axioms seven_le_finrank_range_qSumT
#print axioms ker_qSumT_eq
#print axioms diagD_mem_ker_qSumT
#print axioms finrank_ker_diagD_le
#print axioms not_dot_both_zero
#print axioms exists_generic
#print axioms deformed_relations
#print axioms exception_slice
#print axioms relSp_coord_exception
#print axioms exception_coords

end YangBounds.Rigid
