module

public import YangBounds.BinaryRestProfiles
public import YangBounds.RBCount

@[expose] public section

/-! # The frame bridge (Fable's K3): `|Ω| + r ≤ 6m + 4g + 4d`

Außerhalb der Stufen, ungeprüft, kein Status.

Prose sources: `erkundung/a10-a12/fable-beweisarchitektur.md`, §2 (last paragraph) and §7
(`g = d = 0 ⇒ |Ω| = m + 1`; "Ω im Rahmen ist dieselbe Menge wie im binären Verfahren");
`erkundung/a10-a12/codex-astra-a11-a12-f2.md`, §2, first paragraph (`F^Ω ⊆ C`, `K′ ∩ F^Ω = 0`);
`erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`, §0 (`dim C = 3m + g + d`).

Two parts.

* **In the moving frame** (`card_Om_add_le`, any field `k`, any `m`, `r`): from the main-tree
  bounds `q ≤ g + d` (`qOm_le`), `u ≤ u_S + g` (`uU_le`), `u_S + ν ≤ d + q` (`uS_add_nu_le`),
  `dim J³₀ + dim S = 3m` (`syzygy_dimension`) and `dim K′ + 3m = r` (`decomp_finrank_Kprime`)
  one gets `|Ω_M| + r ≤ 6m + 4g + 4d`: `K^Ω` splits into its image modulo `C = K″` (dimension
  `q`) and `K^Ω ∩ C`, and `K^Ω ∩ C` meets `K′` in `U` (dimension `u`).
* **Back to the binary algorithm** (`card_Om_eq_card_OmegaT`): `Ω_M` has as many elements as the
  rank-two terms `OmegaT alg0` of the binary algorithm. The rank of a `3 × 2` coefficient matrix
  is two exactly when its minors (cross product of the columns) do not vanish (`rank_eq_two_iff`);
  base change, the frame `scaleAlg (changeBasis …)` (recorded as `FrameOf`, from a copy of
  `frame_gen_binary` with this extra conclusion) and the moving frame (`Moves`) keep this.

Together (`binary_frame_omega`): every algorithm over `ZMod 2` with independent products has a
binary frame and a moving frame `M` with `|Ω| + r ≤ 6m + 4g(M) + 4d(M)`; with the profile list
of `paket-f2-rest` (`binary_rest_profile_omega`) for `10 ≤ m ≤ 15`, `r = 5m − 1`. -/

noncomputable section

namespace YangBounds.Slope.Binary

open S4BedingterAusschluss K327 Fam Module Matrix
open Brent

universe u

/-! ## The bound in the moving frame -/

section Bound

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r} {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

/-- **K3 in the moving frame**: `|Ω| + r ≤ 6m + 4g + 4d`. At `g = d = 0` this is
`|Ω| ≤ 6m − r`, i.e. `|Ω| ≤ m + 1` at `r = 5m − 1`. -/
theorem card_Om_add_le (hm : Moves alg M) (hs : Scaled M) :
    ((Om M).card : ℤ) + r ≤ 6 * m + 4 * g M + 4 * d M := by
  have hq := qOm_le (M := M) hs
  have hu := uU_le M hs
  have hus := uS_add_nu_le hm hs ![1, 0]
  have hsyz := (syzygy_dimension M hs).2
  have hk := decomp_finrank_Kprime M
  have e1 := YangN3Teil3.finrank_map_add_finrank_inf_ker (P M) (KOn (Om M))
  have hker : LinearMap.ker (P M) = Kpp M := Submodule.ker_mkQ _
  rw [hker] at e1
  have hKp : Kprime M ≤ Kpp M := le_sup_left.trans le_sup_left
  have e2 := Submodule.finrank_sup_add_finrank_inf_eq (KOn (Om M) ⊓ Kpp M) (Kprime M)
  have h3 := Submodule.finrank_mono
    (sup_le inf_le_right hKp : KOn (Om M) ⊓ Kpp M ⊔ Kprime M ≤ Kpp M)
  have h4 := Submodule.finrank_mono
    (show KOn (Om M) ⊓ Kpp M ⊓ Kprime M ≤ R328.Usp M from fun x hx => ⟨hx.2, hx.1.1⟩)
  have hO := finrank_KOn (K := RatFunc k) (Om M)
  have hgdef : g M = (finrank (RatFunc k) (Kprime M) : ℤ) -
      finrank (RatFunc k) (subP1 M (S4BedingterAusschluss.Jspace M)) := rfl
  have hddef : d M = (finrank (RatFunc k) (Kpp M) : ℤ) - finrank (RatFunc k) (Kprime M) -
      finrank (RatFunc k) (J30 M) := rfl
  have hqdef : qOm M = finrank (RatFunc k) ((KOn (Om M)).map (P M)) := rfl
  have hudef : uU M = finrank (RatFunc k) (R328.Usp M) := rfl
  omega

end Bound

/-! ## Rank two of a `3 × 2` matrix through its minors -/

section Rank

variable {K : Type*} [Field K]

/-- The three `2 × 2` minors of a `3 × 2` matrix: the cross product of its columns. -/
def mn (A : Matrix (Fin 3) (Fin 2) K) : Fin 3 → K :=
  crossProduct (fun i => A i 0) (fun i => A i 1)

theorem rank_eq_two_iff (A : Matrix (Fin 3) (Fin 2) K) : A.rank = 2 ↔ mn A ≠ 0 := by
  rw [mn, crossProduct_ne_zero_iff_linearIndependent, linearIndependent_iff_card_eq_finrank_span,
    Matrix.rank_eq_finrank_span_cols]
  have hT : A.col = ![fun i => A i 0, fun i => A i 1] := by
    ext j i
    fin_cases j <;> rfl
  rw [hT, Set.finrank, Fintype.card_fin, eq_comm]

theorem mn_mul (A : Matrix (Fin 3) (Fin 2) K) (N : Matrix (Fin 2) (Fin 2) K) :
    mn (A * N) = N.det • mn A := by
  ext i
  fin_cases i <;>
    simp [mn, cross_apply, Matrix.mul_apply, Fin.sum_univ_two, Matrix.det_fin_two] <;> ring

theorem mn_map {L : Type*} [Field L] (f : K →+* L) (A : Matrix (Fin 3) (Fin 2) K) :
    mn (A.map f) = fun i => f (mn A i) := by
  ext i
  fin_cases i <;> simp [mn, cross_apply]

theorem mn_map_ne_zero {L : Type*} [Field L] (f : K →+* L) (A : Matrix (Fin 3) (Fin 2) K) :
    mn (A.map f) ≠ 0 ↔ mn A ≠ 0 := by
  rw [mn_map, not_iff_not]
  constructor
  · intro h
    funext i
    exact f.injective (by simpa using congrFun h i)
  · intro h
    funext i
    simp [h]

theorem rank_smul_mul (ν : K) (hν : ν ≠ 0) (S : Matrix (Fin 3) (Fin 3) K)
    (T : Matrix (Fin 2) (Fin 2) K) (hS : S.det ≠ 0) (hT : T.det ≠ 0)
    (C : Matrix (Fin 3) (Fin 2) K) : (ν • (S * C * T)).rank = C.rank := by
  have e : ν • (S * C * T) = ((ν • (1 : Matrix (Fin 3) (Fin 3) K)) * S) * C * T := by
    simp [Matrix.smul_mul, Matrix.mul_assoc]
  rw [e, Matrix.rank_mul_eq_left_of_isUnit_det T _ (isUnit_iff_ne_zero.mpr hT),
    Matrix.rank_mul_eq_right_of_isUnit_det _ C]
  rw [Matrix.det_mul, Matrix.det_smul, Matrix.det_one]
  simp [hν, hS]

end Rank

/-! ## The frame records the binary algorithm -/

section FrameOf

variable {K : Type u} [Field K] {m r : ℕ}

/-- `B` is the frame of `A`: `β_t(X) = ν_t · α_t(S X T)` with `det S ≠ 0`, `det T ≠ 0`,
`ν_t ≠ 0`. -/
def FrameOf (A B : BilinearAlgorithm K 3 2 m r) : Prop :=
  ∃ (S : Matrix (Fin 3) (Fin 3) K) (T : Matrix (Fin 2) (Fin 2) K) (ν : Fin r → K),
    S.det ≠ 0 ∧ T.det ≠ 0 ∧ (∀ t, ν t ≠ 0) ∧
      ∀ (t : Fin r) (X : Matrix (Fin 3) (Fin 2) K), B.alpha t X = ν t * A.alpha t (S * X * T)

theorem coeffMat_frameOf (S : Matrix (Fin 3) (Fin 3) K) (T : Matrix (Fin 2) (Fin 2) K) (ν : K)
    (α β : Matrix (Fin 3) (Fin 2) K →ₗ[K] K) (h : ∀ X, β X = ν * α (S * X * T)) :
    coeffMat β = ν • (Sᵀ * coeffMat α * Tᵀ) := by
  ext i j
  rw [Matrix.smul_apply, smul_eq_mul, coeffMat, Matrix.of_apply, h, form_expand]
  simp only [mul_unit_mul]
  congr 1
  simp only [Matrix.mul_apply, Matrix.transpose_apply, coeffMat, Matrix.of_apply, Finset.sum_mul]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun b _ => Finset.sum_congr rfl fun a _ => ?_
  ring

theorem rank_frameOf {A B : BilinearAlgorithm K 3 2 m r} (h : FrameOf A B) (t : Fin r) :
    (coeffMat (B.alpha t)).rank = (coeffMat (A.alpha t)).rank := by
  obtain ⟨S, T, ν, hS, hT, hν, hB⟩ := h
  rw [coeffMat_frameOf S T (ν t) (A.alpha t) (B.alpha t) (hB t)]
  exact rank_smul_mul _ (hν t) _ _ (by rwa [Matrix.det_transpose])
    (by rwa [Matrix.det_transpose]) _

theorem card_Om_frameOf {A B : BilinearAlgorithm K 3 2 m r} (h : FrameOf A B) :
    (Om B).card = (Om A).card := by
  unfold Om
  congr 1
  exact Finset.filter_congr fun t _ => by rw [rank_frameOf h t]

/-- `Fam.frame_gen` with binary coefficients, recording `FrameOf` (copy of
`frame_gen_binary` from `paket-lemma-f` with the additional conclusion). -/
theorem frame_gen_binary_of [Infinite K] (alg : BilinearAlgorithm K 3 2 m r)
    (h0 : ∀ t, alg.alpha t ≠ 0) (hbin : BinaryCoeffs alg) :
    ∃ alg' : BilinearAlgorithm K 3 2 m r,
      Scaled alg' ∧ YangN3Teil3.SN2 alg' ∧ FiberProp alg' ∧ BinaryFrame alg' ∧
        FrameOf alg alg' := by
  classical
  let P : Fin r × Fin r → Prop := fun p =>
    (¬ ∃ c : K, c ≠ 0 ∧ alg.alpha p.2 = c • alg.alpha p.1) ∧
      ¬ ((coeffMat (alg.alpha p.1)).rank = 1 ∧ (coeffMat (alg.alpha p.2)).rank = 1 ∧
        LinearMap.range (coeffMat (alg.alpha p.1)).mulVecLin =
          LinearMap.range (coeffMat (alg.alpha p.2)).mulVecLin)
  have hex : ∀ p, P p → ∃ g : (YangN3Teil2.Var → K) → K, YangN3Teil2.IsNonzeroPolyFun g ∧
      ∀ x, g x ≠ 0 →
        LinearIndependent K ![coeffMat (alg.alpha p.1) *ᵥ YangN3Teil2.rowT x,
          coeffMat (alg.alpha p.2) *ᵥ YangN3Teil2.rowT x] :=
    fun p hp => pair_forms _ _ (h0 p.1) (h0 p.2) hp.1 hp.2
  let gp : Fin r × Fin r → (YangN3Teil2.Var → K) → K := fun p =>
    if hp : P p then Classical.choose (hex p hp) else fun _ => 1
  have hgp : ∀ p, YangN3Teil2.IsNonzeroPolyFun (gp p) := by
    intro p
    by_cases hp : P p
    · simp only [gp, hp, dite_true]
      exact (Classical.choose_spec (hex p hp)).1
    · simp only [gp, hp, dite_false]
      exact ⟨YangN3Teil2.IsPolyFun.const 1, 0, one_ne_zero⟩
  have hg := YangN3Teil2.IsNonzeroPolyFun.prod Finset.univ (fun p _ => hgp p)
  obtain ⟨x, hS, hT, hgx, hSN⟩ := lemmaA_with_factor alg h0 _ hg
  have h1 : YangN3Teil3.SN1
      (YangN3Teil2.changeBasis alg (YangN3Teil2.matS x) (YangN3Teil2.matT x) hS hT) := hSN.1
  have h2 := YangN3.sn2_of_stronglyNormalized hSN
  obtain ⟨hsc, hsn2, hrk⟩ := scale_props _ h1
  obtain ⟨hv, hiv, hrk'⟩ := apoint_change alg h0 x hS hT h1
  have hfo : FrameOf alg (scaleAlg (YangN3Teil2.changeBasis alg (YangN3Teil2.matS x)
      (YangN3Teil2.matT x) hS hT) h1) :=
    ⟨YangN3Teil2.matS x, YangN3Teil2.matT x,
      fun t => ((YangN3Teil2.changeBasis alg (YangN3Teil2.matS x) (YangN3Teil2.matT x) hS
        hT).alpha t (unitMatrix 0 0))⁻¹, hS.ne_zero, hT.ne_zero,
      fun t => inv_ne_zero (h1 t), fun t X => rfl⟩
  refine ⟨_, hsc, hsn2 h2, ?_, binaryFrame_scaleAlg_changeBasis hbin _ _ hS hT h1, hfo⟩
  intro t t' _ hpt
  by_cases hp : P (t, t')
  · exfalso
    have hne : gp (t, t') x ≠ 0 := by
      have hgx' : ∏ p ∈ Finset.univ, gp p x ≠ 0 := hgx
      rw [Finset.prod_ne_zero_iff] at hgx'
      exact hgx' _ (Finset.mem_univ _)
    simp only [gp, hp, dite_true] at hne
    exact ((hv t t').mp hpt) ((Classical.choose_spec (hex (t, t') hp)).2 x hne)
  · rcases not_and_or.mp hp with hI | hII
    · exact Or.inl (hiv t t' (not_not.mp hI)).symm
    · obtain ⟨hr1, hr2, -⟩ := not_not.mp hII
      exact Or.inr ⟨by rw [hrk, hrk', hr1], by rw [hrk, hrk', hr2]⟩

end FrameOf

/-! ## The moving frame keeps `Ω` -/

section MovesOmega

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r} {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

theorem coeffMat_moves (hm : Moves alg M) (t : Fin r) :
    coeffMat (M.alpha t) = (coeffMat (alg.alpha t)).map (algebraMap k (RatFunc k)) *
      !![(shearedA alg 0 t)⁻¹, 0; z k * (shearedA alg 0 t)⁻¹, (shearedA alg 0 t)⁻¹] := by
  ext i j
  fin_cases j
  · have := hm.a_eq i t
    simp only [aVec] at this
    simp [coeffMat, Matrix.mul_apply, Fin.sum_univ_two, this, shearedA, Acoeff, Bcoeff, aVec,
      bVec, div_eq_mul_inv]
    ring
  · have := hm.b_eq i t
    simp only [bVec] at this
    simp [coeffMat, Matrix.mul_apply, Fin.sum_univ_two, this, Bcoeff, bVec, div_eq_mul_inv]

theorem rank_moves (hm : Moves alg M) (t : Fin r) :
    (coeffMat (M.alpha t)).rank = 2 ↔ (coeffMat (alg.alpha t)).rank = 2 := by
  rw [rank_eq_two_iff, rank_eq_two_iff, coeffMat_moves hm t, mn_mul, smul_ne_zero_iff,
    mn_map_ne_zero]
  have hs := hm.a0_ne_zero t
  have hdet : (!![(shearedA alg 0 t)⁻¹, 0; z k * (shearedA alg 0 t)⁻¹,
      (shearedA alg 0 t)⁻¹] : Matrix (Fin 2) (Fin 2) (RatFunc k)).det ≠ 0 := by
    rw [Matrix.det_fin_two_of]
    simp [hs]
  simp [hdet, hs]

theorem card_Om_moves (hm : Moves alg M) : (Om M).card = (Om alg).card := by
  unfold Om
  have e : (Finset.univ.filter fun t => (coeffMat (M.alpha t)).rank = 2) =
      Finset.univ.filter fun t => (coeffMat (alg.alpha t)).rank = 2 :=
    Finset.filter_congr fun t _ => rank_moves hm t
  rw [e]

end MovesOmega

/-! ## Back to `F₂` -/

section Binary

variable {m r : ℕ}

theorem f2_minors : ∀ a0 a1 a2 b0 b1 b2 : ZMod 2,
    (![a1 * b2 - a2 * b1, a2 * b0 - a0 * b2, a0 * b1 - a1 * b0] ≠ 0 ↔
      (![a0, a1, a2] ≠ 0 ∧ ![b0, b1, b2] ≠ 0 ∧ ![a0 + b0, a1 + b1, a2 + b2] ≠ 0)) := by
  decide

theorem vec3_eta (v : Fin 3 → ZMod 2) : v = ![v 0, v 1, v 2] := by
  funext i
  fin_cases i <;> rfl

theorem mn_ne_zero_iff_omega (alg0 : BilinearAlgorithm (ZMod 2) 3 2 m r) (t : Fin r) :
    mn (coeffMat (alg0.alpha t)) ≠ 0 ↔ ∀ c, A10.leftVal alg0 t c ≠ 0 := by
  have h := f2_minors (A10.amat alg0 t 0 0) (A10.amat alg0 t 1 0) (A10.amat alg0 t 2 0)
    (A10.amat alg0 t 0 1) (A10.amat alg0 t 1 1) (A10.amat alg0 t 2 1)
  have hmn : mn (coeffMat (alg0.alpha t)) = ![A10.amat alg0 t 1 0 * A10.amat alg0 t 2 1 -
      A10.amat alg0 t 2 0 * A10.amat alg0 t 1 1, A10.amat alg0 t 2 0 * A10.amat alg0 t 0 1 -
      A10.amat alg0 t 0 0 * A10.amat alg0 t 2 1, A10.amat alg0 t 0 0 * A10.amat alg0 t 1 1 -
      A10.amat alg0 t 1 0 * A10.amat alg0 t 0 1] := rfl
  rw [hmn, h]
  have l0 : A10.leftVal alg0 t 0 = ![A10.amat alg0 t 0 0, A10.amat alg0 t 1 0,
      A10.amat alg0 t 2 0] := vec3_eta _
  have l1 : A10.leftVal alg0 t 1 = ![A10.amat alg0 t 0 1, A10.amat alg0 t 1 1,
      A10.amat alg0 t 2 1] := vec3_eta _
  have l2 : A10.leftVal alg0 t 2 = ![A10.amat alg0 t 0 0 + A10.amat alg0 t 0 1,
      A10.amat alg0 t 1 0 + A10.amat alg0 t 1 1, A10.amat alg0 t 2 0 + A10.amat alg0 t 2 1] :=
    vec3_eta _
  have hall : (∀ c, A10.leftVal alg0 t c ≠ 0) ↔ (A10.leftVal alg0 t 0 ≠ 0 ∧
      A10.leftVal alg0 t 1 ≠ 0 ∧ A10.leftVal alg0 t 2 ≠ 0) := by
    constructor
    · intro hc
      exact ⟨hc 0, hc 1, hc 2⟩
    · rintro ⟨h0, h1, h2⟩ c
      fin_cases c
      exacts [h0, h1, h2]
  rw [hall, l0, l1, l2]

theorem map_unit {L : Type*} [Field L] [Algebra (ZMod 2) L] {a b : ℕ} (i : Fin a) (j : Fin b) :
    (unitMatrix i j : Matrix (Fin a) (Fin b) (ZMod 2)).map (algebraMap (ZMod 2) L) =
      unitMatrix i j := by
  ext i' j'
  simp only [Matrix.map_apply, unitMatrix, Matrix.of_apply]
  split <;> simp

theorem coeffMat_baseChange {L : Type*} [Field L] [Algebra (ZMod 2) L]
    (alg0 : BilinearAlgorithm (ZMod 2) 3 2 m r) (t : Fin r) :
    coeffMat ((alg0.baseChange L).alpha t) =
      (coeffMat (alg0.alpha t)).map (algebraMap (ZMod 2) L) := by
  ext i j
  simp only [coeffMat, Matrix.of_apply, Matrix.map_apply]
  simpa only [map_unit] using alg0.baseChange_alpha_map (L := L) t (unitMatrix i j)

theorem card_Om_baseChange (alg0 : BilinearAlgorithm (ZMod 2) 3 2 m r) :
    (Om (alg0.baseChange (RatFunc (ZMod 2)))).card = Fintype.card (A10.OmegaT alg0) := by
  rw [A10.card_OmegaT]
  unfold Om
  congr 1
  refine Finset.filter_congr fun t _ => ?_
  rw [rank_eq_two_iff, coeffMat_baseChange, mn_map_ne_zero, mn_ne_zero_iff_omega]

theorem baseChange_alpha_ne_zero (alg0 : BilinearAlgorithm (ZMod 2) 3 2 m r) (t : Fin r)
    (h : alg0.alpha t ≠ 0) : (alg0.baseChange (RatFunc (ZMod 2))).alpha t ≠ 0 := by
  intro h0
  apply h
  apply LinearMap.ext
  intro X
  rw [A10.form_expand' (alg0.alpha t) X]
  refine Finset.sum_eq_zero fun i _ => Finset.sum_eq_zero fun j _ => ?_
  have e := alg0.baseChange_alpha_map (L := RatFunc (ZMod 2)) t (unitMatrix i j)
  rw [map_unit, h0, LinearMap.zero_apply] at e
  have : alg0.alpha t (unitMatrix i j) = 0 :=
    (algebraMap (ZMod 2) (RatFunc (ZMod 2))).injective (by rw [← e, map_zero])
  simp [this]

/-- **The frame bridge with `Ω`.** Every algorithm over `ZMod 2` whose alpha forms are nonzero
has a binary frame `alg` and a moving frame `M` of the same length such that `Ω_M` has as many
elements as the rank-two terms of the binary algorithm. -/
theorem binary_moving_frame_omega (alg0 : BilinearAlgorithm (ZMod 2) 3 2 m r)
    (h0 : ∀ t, alg0.alpha t ≠ 0) :
    ∃ (alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 m r)
      (M : BilinearAlgorithm (RatFunc (RatFunc (ZMod 2))) 3 2 m r),
      Scaled alg ∧ FiberProp alg ∧ BinaryFrame alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧
        (Om M).card = Fintype.card (A10.OmegaT alg0) := by
  classical
  let : Infinite (RatFunc (ZMod 2)) := infinite_ratFunc (ZMod 2)
  obtain ⟨alg, hs, -, hf, hb, hfo⟩ := frame_gen_binary_of (alg0.baseChange (RatFunc (ZMod 2)))
    (baseChange_alpha_ne_zero alg0 · (h0 _))
    (binaryCoeffs_baseChange (binaryCoeffs_zmod_two alg0))
  obtain ⟨M, hsM, hm⟩ := exists_moving_frame alg hs
  have hfM := moving_fiberProp hs hf hsM hm
  refine ⟨alg, M, hs, hf, hb, hm, hsM, hfM, ?_⟩
  rw [card_Om_moves hm, card_Om_frameOf hfo, card_Om_baseChange]

/-- **K3** for the binary algorithm: with independent products there is a binary frame with
moving frame `M` such that `|Ω| + r ≤ 6m + 4g(M) + 4d(M)`. -/
theorem binary_frame_omega (alg0 : BilinearAlgorithm (ZMod 2) 3 2 m r)
    (hI : A10.IndepProducts alg0) :
    ∃ (alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 m r)
      (M : BilinearAlgorithm (RatFunc (RatFunc (ZMod 2))) 3 2 m r),
      BinaryFrame alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧
        (Fintype.card (A10.OmegaT alg0) : ℤ) + r ≤ 6 * m + 4 * g M + 4 * d M := by
  obtain ⟨alg, M, -, -, hb, hm, hsM, hfM, hc⟩ :=
    binary_moving_frame_omega alg0 (A10.alpha_ne_zero_of_indep alg0 hI)
  refine ⟨alg, M, hb, hm, hsM, hfM, ?_⟩
  have := card_Om_add_le hm hsM
  rw [hc] at this
  exact this

/-! ## With the profile list (copy of the arithmetic of `paket-f2-rest`) -/

private theorem rb_rest_arith {m r x v g d e hStar n s kp dimS : ℤ}
    (hm : m ≤ 15) (hrle : r ≤ 5 * m - 1)
    (hx : x = 5 * r - 24 * m)
    (hg : 0 ≤ g) (hd : 0 ≤ d) (he : 0 ≤ e) (hh : 0 ≤ hStar) (hs : s = 0)
    (hvDim : v = n - s)
    (hDIM1 : x = v + g + 2 * d + 2 * e + hStar)
    (hDIM2 : 5 * s = 3 * m - 8 * x + 10 * g + 15 * d + 15 * e + 5 * hStar)
    (hKp : kp + 3 * m = r) (hgDef : g = kp - dimS)
    (hSix : d = 0 → 6 * n ≤ dimS) :
    r = 5 * m - 1 ∧ n = 3 + g + d + e ∧ hStar = m - 8 - 2 * g - 3 * d - 3 * e ∧
      (d = 0 → 7 * g + 6 * e ≤ 2 * m - 19) := by
  have hr : r = 5 * m - 1 := by omega
  refine ⟨hr, by omega, by omega, fun hd0 => ?_⟩
  have := hSix hd0
  omega

private theorem rb_rest_list {m : ℕ} {v g d e hStar n s : ℤ} (hm10 : 10 ≤ m) (hm15 : m ≤ 15)
    (hg : 0 ≤ g) (hd : 0 ≤ d) (he : 0 ≤ e) (hh : 0 ≤ hStar) (hs : s = 0) (hv : v = n - s)
    (hn : n = 3 + g + d + e) (hH : hStar = (m : ℤ) - 8 - 2 * g - 3 * d - 3 * e)
    (hSix : d = 0 → 7 * g + 6 * e ≤ 2 * (m : ℤ) - 19) :
    (v, g, d, e, hStar, n, s) ∈ restProfiles m := by
  have hg3 : g ≤ 3 := by omega
  have hd2 : d ≤ 2 := by omega
  have he2 : e ≤ 2 := by omega
  subst hs
  subst hv
  subst hn
  subst hH
  interval_cases m <;> interval_cases g <;> interval_cases d <;> interval_cases e <;>
    first | (exfalso; omega) | simp [restProfiles]

/-- **Rest profiles with `Ω`** (as `binary_rest_profile` of `paket-f2-rest`, for `ZMod 2` and
independent products, with the frame bound added). -/
theorem binary_rest_profile_omega (hm10 : 10 ≤ m) (hm15 : m ≤ 15) (hr : r + 1 = 5 * m)
    (alg0 : BilinearAlgorithm (ZMod 2) 3 2 m r) (hI : A10.IndepProducts alg0) :
    ∃ (alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 m r)
      (M : BilinearAlgorithm (RatFunc (RatFunc (ZMod 2))) 3 2 m r),
      BinaryFrame alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧
        (v M, g M, d M, e M, hStar M, n M, s M) ∈ restProfiles m ∧
        (Fintype.card (A10.OmegaT alg0) : ℤ) + r ≤ 6 * m + 4 * g M + 4 * d M := by
  classical
  obtain ⟨alg, M, hb, hm, hsM, hfM, hc⟩ := binary_frame_omega alg0 hI
  have hTwo' : (2 : RatFunc (RatFunc (ZMod 2))) = 0 :=
    two_eq_zero_ratFunc (two_eq_zero_ratFunc (by decide))
  have hx : x M = 5 * (r : ℤ) - 24 * (m : ℤ) := by simp [x]
  have hsZero : s M = 0 := binary_s_eq_zero hTwo' hb hm
  have hvDim : v M = n M - s M := rfl
  obtain ⟨hDIM1, hDIM2⟩ := slope_dimension_identities M hsM
  obtain ⟨-, hg, hd, he, hh⟩ := koszul_defects_nonneg M hsM
  have hKpZ : (finrank (RatFunc (RatFunc (ZMod 2))) (Kprime M) : ℤ) + 3 * (m : ℤ) = r := by
    exact_mod_cast decomp_finrank_Kprime M
  have hgDef : g M = (finrank (RatFunc (RatFunc (ZMod 2))) (Kprime M) : ℤ) -
      (finrank (RatFunc (RatFunc (ZMod 2))) (subP1 M (Jspace M)) : ℤ) := rfl
  have hSix : d M = 0 → 6 * n M ≤
      (finrank (RatFunc (RatFunc (ZMod 2))) (subP1 M (Jspace M)) : ℤ) :=
    fun hd0 => six_n_le_S hm hsM hfM hd0 hTwo' (frobWitness_of_moves hTwo' hb hm)
  obtain ⟨-, hn, hH, hSix'⟩ := rb_rest_arith (m := (m : ℤ)) (r := (r : ℤ))
    (by exact_mod_cast hm15) (by omega) hx hg hd he hh hsZero hvDim hDIM1 hDIM2 hKpZ hgDef hSix
  exact ⟨alg, M, hb, hm, hsM, hfM,
    rb_rest_list hm10 hm15 hg hd he hh hsZero hvDim hn hH hSix', hc⟩

end Binary

end YangBounds.Slope.Binary
