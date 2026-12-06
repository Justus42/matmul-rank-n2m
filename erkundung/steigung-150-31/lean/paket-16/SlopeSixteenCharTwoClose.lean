module

public import YangBounds.SlopeSixteenCharTwo
public import Mathlib.LinearAlgebra.CrossProduct

@[expose] public section

/-! # `C16` in characteristic 2: the full triangle witness

Prose sources: `erkundung/char2-allgemein/chatgpt-c16-char2-abschluss.md`, §0.1 ((A5)–(A7)),
and the cross reading `erkundung/char2-allgemein/gegenlesung-c16-char2-claude.md`, §8 (i).

* (A7) The diagonal kernels `D_H ⊇ D_E` of `(e₀, e₁, e₂) ↦ e₀ + a₁²e₁ + a₂²e₂` (`DH`, `DE`).
* (A5)/(A6) The triangle witness: on the common kernel of the three row errors
  `fᵢ = u₁(T_{i1}) + u₂(T_{i2})` and of the `Y`-part of the first Brent error of `j = T a`,
  every relation `x ∈ K₂(E)` has `j_∇ = 0` (`theta_grad_ker`); in characteristic 2 its
  off-diagonal entries then vanish and `x ↦ (x₀₀, x₁₁, x₂₂)` embeds the kernel into `D_E`
  (`offdiag_zero`). Rank–nullity gives `dim K₂(E) ≤ q_Y + 3·dim EE + dim D_E`
  (`triangle_witness`).

The caps (A8) are not formalised; they are not needed. -/

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open R328 (cLam lVec)

universe v

section Witness

variable {k : Type v} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N

variable (M) in
/-- (A7): the diagonal evaluation `(e₀, e₁, e₂) ↦ e₀ + a₁²e₁ + a₂²e₂` on `H³`. -/
def diagEval : (Fin 3 → H M) →ₗ[F] V where
  toFun e := (e 0 : V) + aVec M 1 * aVec M 1 * (e 1 : V) + aVec M 2 * aVec M 2 * (e 2 : V)
  map_add' e e' := by
    funext t
    simp only [Pi.add_apply, Submodule.coe_add, Pi.mul_apply]
    ring
  map_smul' c e := by
    funext t
    simp only [Pi.smul_apply, Submodule.coe_smul, Pi.add_apply, Pi.mul_apply, smul_eq_mul,
      RingHom.id_apply]
    ring

theorem diagEval_apply (e : Fin 3 → H M) :
    diagEval M e = (e 0 : V) + aVec M 1 * aVec M 1 * (e 1 : V) + aVec M 2 * aVec M 2 * (e 2 : V) :=
  rfl

variable (M) in
/-- (A7): `D_H`, the kernel of the diagonal evaluation on `H³`. -/
def DH : Submodule F (Fin 3 → H M) := LinearMap.ker (diagEval M)

variable (M) in
/-- (A7): `D_E = D_H ∩ E³`. -/
def DE : Submodule F (Fin 3 → H M) := DH M ⊓ ⨅ i : Fin 3, (HE M).comap (LinearMap.proj i)

theorem mem_DE {e : Fin 3 → H M} :
    e ∈ DE M ↔ diagEval M e = 0 ∧ ∀ i, psi M (e i) = 0 := by
  simp only [DE, DH, Submodule.mem_inf, LinearMap.mem_ker, Submodule.mem_iInf,
    Submodule.mem_comap, LinearMap.proj_apply]
  rfl

theorem DE_le_DH : DE M ≤ DH M := inf_le_left

variable (M) in
/-- The triangle syzygy `j = T a` of a six-tuple, `T` upper triangular with rows
`(x₀, x₁, x₂)`, `(0, x₃, x₄)`, `(0, 0, x₅)`. -/
def triJ (X : Fin 6 → V) : Fin 3 → V :=
  ![X 0 + aVec M 1 * X 1 + aVec M 2 * X 2, aVec M 1 * X 3 + aVec M 2 * X 4, aVec M 2 * X 5]

variable (M) in
/-- The row errors `fᵢ = u₁(T_{i1}) + u₂(T_{i2})` of the triangle. -/
def rowErr (x : Fin 6 → H M) : Fin 3 → V :=
  ![uOnH M (direction 0) (x 1) + uOnH M (direction 1) (x 2),
    uOnH M (direction 0) (x 3) + uOnH M (direction 1) (x 4),
    uOnH M (direction 1) (x 5)]


set_option linter.unusedSimpArgs false in
/-- (A5) on the witness kernel: if the three row errors vanish and the first Brent error of
`j = T a` has no `Y`-part, the gradient tuple `j_∇(x)` vanishes. This is `theta_grad_E0` with
its two global hypotheses replaced by the two kernel conditions on `x`. -/
theorem theta_grad_ker (hs : Scaled M) (x : Fin 6 → HE M)
    (hx : ((x 0 : H M) : V) + aVec M 1 * ((x 1 : H M) : V) + aVec M 2 * ((x 2 : H M) : V) +
      aVec M 1 * aVec M 1 * ((x 3 : H M) : V) + aVec M 1 * aVec M 2 * ((x 4 : H M) : V) +
      aVec M 2 * aVec M 2 * ((x 5 : H M) : V) = 0)
    (he : rowErr M (fun b => (x b : H M)) = 0)
    (hY : ∀ hj : triJ M (fun b => ((x b : H M) : V)) ∈ J30 M,
      onSet (Yset M) (brentU M ⟨_, hj⟩) = 0) :
    gradV M (fun b => ((x b : H M) : V)) = 0 := by
  classical
  have ha0 : aVec M 0 = 1 := basics_aVec_zero M hs
  set X : Fin 6 → V := fun b => ((x b : H M) : V) with hXdef
  have hXH (b : Fin 6) : X b ∈ H M := (x b : H M).2
  have hxs : X 0 + aVec M 1 * X 1 + aVec M 2 * X 2 + aVec M 1 * aVec M 1 * X 3 +
      aVec M 1 * aVec M 2 * X 4 + aVec M 2 * aVec M 2 * X 5 = 0 := hx
  have hJ (h : V) (hh : h ∈ H M) (i : Fin 3) : aVec M i * h ∈ S4BedingterAusschluss.Jspace M :=
    a_mul_H_mem_J M hs i ⟨h, hh⟩
  have hJ0 (h : V) (hh : h ∈ H M) : h ∈ S4BedingterAusschluss.Jspace M := by
    simpa [ha0] using hJ h hh 0
  have hgradJ : gradV M X ∈ J30 M := by
    refine (mem_J30 M).mpr ⟨fun i => ?_, ?_⟩
    · fin_cases i <;> simp only [gradV, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk,
        Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.vecHead,
        Matrix.vecTail, Function.comp_apply, Fin.succ_zero_eq_one]
      · exact add_mem (add_mem (Submodule.smul_mem _ _ (hJ0 _ (hXH 0))) (hJ _ (hXH 1) 1))
          (hJ _ (hXH 2) 2)
      · exact add_mem (add_mem (hJ0 _ (hXH 1)) (Submodule.smul_mem _ _ (hJ _ (hXH 3) 1)))
          (hJ _ (hXH 4) 2)
      · exact add_mem (add_mem (hJ0 _ (hXH 2)) (hJ _ (hXH 4) 1))
          (Submodule.smul_mem _ _ (hJ _ (hXH 5) 2))
    · funext t
      have := congrFun hxs t
      simp only [gradV, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
        Matrix.vecHead, Matrix.vecTail, Function.comp_apply, Fin.succ_zero_eq_one,
        Pi.add_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at this ⊢
      linear_combination 2 * this
  apply syzygy_zero_of_Theta_mem hs hgradJ
  obtain ⟨g, hg'⟩ := LinearMap.exists_extend (piJ M)
  have hg : ∀ (v : V) (hv : v ∈ S4BedingterAusschluss.Jspace M), g v = piJ M ⟨v, hv⟩ :=
    fun v hv => by rw [← hg']; rfl
  let TE : Fin 3 → Fin 3 → HE M := ![![x 0, x 1, x 2], ![0, x 3, x 4], ![0, 0, x 5]]
  let T : Fin 3 → Fin 3 → H M := fun i k => (TE i k : H M)
  have hT : ∀ i k, psi M (T i k) = 0 := fun i k => (TE i k).2
  let e : Fin 3 → V := fun i => uOnHE M (direction 0) (TE i 1) + uOnHE M (direction 1) (TE i 2)
  have he0 (i : Fin 3) : e i = 0 := by
    have := congrFun he i
    fin_cases i <;> simpa [e, TE, rowErr, uOnHE] using this
  let j : Fin 3 → V := fun i => ∑ k, aVec M k * (T i k : V)
  have hjJ : j ∈ J30 M := by
    refine (mem_J30 M).mpr ⟨fun i => Submodule.sum_mem _ fun k _ => hJ _ (T i k).2 k, ?_⟩
    funext t
    have := congrFun hxs t
    simp only [j, T, TE, Fin.sum_univ_three, ha0, Matrix.cons_val_zero, Matrix.cons_val_one,
      Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, Function.comp_apply,
      Fin.succ_zero_eq_one, Pi.add_apply, Pi.mul_apply, Pi.one_apply, Pi.zero_apply,
      ZeroMemClass.coe_zero, hXdef] at this ⊢
    linear_combination this
  have hjT : j = triJ M X := by
    funext i
    fin_cases i <;>
    · simp only [j, T, TE, triJ, Fin.sum_univ_three, ha0, Matrix.cons_val_zero,
        Matrix.cons_val_one, Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail,
        Function.comp_apply, Fin.succ_zero_eq_one, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk,
        ZeroMemClass.coe_zero, mul_zero, one_mul, zero_add, hXdef]
  have hbY : onSet (Yset M) (brentU M ⟨j, hjJ⟩) = 0 := by
    have hjJ' : triJ M X ∈ J30 M := hjT ▸ hjJ
    have hsub : (⟨j, hjJ⟩ : J30 M) = ⟨triJ M X, hjJ'⟩ := Subtype.ext hjT
    rw [hsub]
    exact hY hjJ'
  have hbU : brentU M ⟨j, hjJ⟩ ∈ R328.Usp M :=
    ⟨(brent_pair_facts M hs _).1, (onSet_Om_of_Y_zero M hs hbY).1⟩
  have hsum : Theta M (gradV M X) = Theta M (gradV M X) - ∑ i, aVec M i * e i := by
    simp [he0]
  rw [hsum]
  convert (Kprime M).neg_mem hbU.1 using 1
  funext t
  by_cases ht : t ∈ Om M
  · have htri := triangle_coupling M hs hg T hT ht
    have hbr : brentU M ⟨j, hjJ⟩ t =
        ∑ i, aVec M i t * g (j i) t - Theta M j t := by
      have hpi (i : Fin 3) : piSyzygy M i ⟨j, hjJ⟩ = g (j i) := by
        rw [hg _ ((mem_J30 M).mp hjJ |>.1 i)]
        rfl
      simp only [brentU, LinearMap.sub_apply, LinearMap.sum_apply,
        LinearMap.comp_apply, LinearMap.mulLeft_apply, hpi, LinearMap.domRestrict_apply,
        Pi.sub_apply, Finset.sum_apply, Pi.mul_apply]
    have hgr : (fun i => ∑ k, aVec M k * ((T i k : V) + (T k i : V))) = gradV M X := by
      funext i
      fin_cases i <;>
      · simp only [T, TE, Fin.sum_univ_three, Matrix.cons_val_zero, Matrix.cons_val_one,
          Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail, Function.comp_apply,
          Fin.succ_zero_eq_one, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, ZeroMemClass.coe_zero,
          ha0, gradV, hXdef, add_zero, mul_zero, one_mul]
        funext t'
        simp only [Pi.add_apply, Pi.mul_apply, Pi.smul_apply, Pi.one_apply, smul_eq_mul,
          Pi.zero_apply, zero_mul, zero_add, add_zero]
        ring
    rw [hgr] at htri
    simp only [Pi.sub_apply, Pi.neg_apply, Finset.sum_apply, Pi.mul_apply, e,
      Pi.add_apply]
    rw [hbr]
    change _ = -(∑ i, aVec M i t * g (j i) t - Theta M j t)
    have e0' : ∀ i, uOnHE M (direction 0) (TE i 1) = uOnH M (direction 0) (T i 1) :=
      fun _ => rfl
    have e1' : ∀ i, uOnHE M (direction 1) (TE i 2) = uOnH M (direction 1) (T i 2) :=
      fun _ => rfl
    simp only [e0', e1']
    linear_combination -htri
  · have hr1 : (coeffMat (M.alpha t)).rank = 1 := by
      have := (scaled_basics_gen M hs).2.2.2.1 t
      have hO : ¬ (coeffMat (M.alpha t)).rank = 2 := fun h => ht (satzG_mem_Om.mpr h)
      omega
    have hc := ((scaled_basics_gen M hs).2.2.2.2 t).mp hr1
    have hbi (i : Fin 3) : bVec M i t = aVec M i t * bVec M 0 t := by
      fin_cases i
      · simp [ha0]
      · have := hc.1; simp [cVec] at this; simpa using (sub_eq_zero.mp this)
      · have := hc.2; simp [cVec] at this; simpa using (sub_eq_zero.mp this)
    have heO (i : Fin 3) : e i t = 0 := by rw [he0 i]; rfl
    have hbO : brentU M ⟨j, hjJ⟩ t = 0 := mem_KOn.mp hbU.2 t ht
    simp only [Pi.sub_apply, Pi.neg_apply, Finset.sum_apply, Pi.mul_apply, heO, mul_zero,
      Finset.sum_const_zero, sub_zero, hbO, neg_zero, Theta_apply, Fin.sum_univ_three]
    simp only [Pi.add_apply, Pi.mul_apply, heO, mul_zero, add_zero, sub_zero]
    rw [hbi 1, hbi 2]
    have := congrFun hxs t
    simp only [gradV, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.vecHead, Matrix.vecTail, Function.comp_apply, Fin.succ_zero_eq_one,
      Pi.add_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply, ha0,
      Pi.one_apply] at this ⊢
    linear_combination 2 * bVec M 0 t * this

/-- On `Ω`, `π(x) = −b₀x` for `x ∈ E`. -/
theorem piN_of_psi_zero {x : H M} (hx : psi M x = 0) {t : Fin r} (ht : t ∈ Om M) :
    R328.piN M x t = -(bVec M 0 t * (x : V) t) := by
  have := congrFun hx t
  change onSet (Om M) (R328.piN M x + bVec M 0 * (x : V)) t = 0 at this
  simp only [onSet_apply, ht, ite_true, Pi.add_apply, Pi.mul_apply] at this
  linear_combination this

/-- (A5)–(A7), characteristic 2: a relation with `j_∇ = 0` and vanishing first row error has
zero off-diagonal entries. Gradient zero gives `x₀₁ = −a₂y`, `x₀₂ = −a₁y` with `y = x₁₂`; the row
error `f₀ = u₁(x₀₁) + u₂(x₀₂)` then reduces on `Ω` to `c₁x₀₁ + c₂x₀₂`, which (A3) kills, and
K35a gives `y = 0`. -/
theorem offdiag_zero (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0)
    (x : Fin 6 → H M) (hE : ∀ b, psi M (x b) = 0)
    (hgrad : gradV M (fun b => (x b : V)) = 0) (hf0 : rowErr M x 0 = 0) :
    (x 1 : V) = 0 ∧ (x 2 : V) = 0 ∧ (x 4 : V) = 0 := by
  have g1 := congrFun hgrad 1
  have g2 := congrFun hgrad 2
  simp only [gradV, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail,
    Function.comp_apply, Matrix.cons_val_zero, Fin.succ_zero_eq_one, Pi.zero_apply,
    hTwo, zero_smul, add_zero] at g1 g2
  -- `x₀₁ = −a₂ y`, `x₀₂ = −a₁ y`
  have e1 : (x 1 : V) = -(aVec M 2 * (x 4 : V)) := eq_neg_of_add_eq_zero_left g1
  have e2 : (x 2 : V) = -(aVec M 1 * (x 4 : V)) := eq_neg_of_add_eq_zero_left g2
  -- the two `π`-terms agree
  have hP : R328.piNl M (direction 0) (x 1) = R328.piNl M (direction 1) (x 2) := by
    have hv : lVec M (direction 0) * (x 1 : V) = lVec M (direction 1) * (x 2 : V) := by
      rw [lVec_direction', lVec_direction', e1, e2]
      simp only [Fin.succ_zero_eq_one, Fin.succ_one_eq_two, mul_neg]
      ring
    change piJ M ⟨_, _⟩ = piJ M ⟨_, _⟩
    congr 1
    exact Subtype.ext hv
  have hf := hf0
  simp only [rowErr, Matrix.cons_val_zero, uOnH_formula', hP, lVec_direction',
    cLam_direction', Fin.succ_zero_eq_one, Fin.succ_one_eq_two] at hf
  -- `c₁x₀₁ + c₂x₀₂ = 0`
  have hc : cVec M 1 * (x 1 : V) + cVec M 2 * (x 2 : V) = 0 := by
    funext t
    by_cases ht : t ∈ Om M
    · have h1 := piN_of_psi_zero (hE 1) ht
      have h2 := piN_of_psi_zero (hE 2) ht
      have := congrFun hf t
      have e1t := congrFun e1 t
      have e2t := congrFun e2 t
      simp only [Pi.add_apply, Pi.sub_apply, Pi.mul_apply, Pi.zero_apply, Pi.neg_apply,
        h1, h2] at this e1t e2t ⊢
      have h2t : (2 : F) * R328.piNl M (direction 1) (x 2) t = 0 := by rw [hTwo, zero_mul]
      have h2u : (2 : F) * (aVec M 1 t * aVec M 2 t * bVec M 0 t * (x 4 : V) t) = 0 := by
        rw [hTwo, zero_mul]
      rw [e1t, e2t] at this ⊢
      linear_combination this - h2t + h2u
    · simp [cVec_zero_off_Om M hs ht]
  obtain ⟨z1, z2⟩ := c_comb_Kprime M hs (x 1).2 (x 2).2 (by rw [hc]; exact (Kprime M).zero_mem)
  refine ⟨z1, z2, ?_⟩
  by_contra hy
  have hJ : (x 4 : V) ∈ S4BedingterAusschluss.Jspace M := famV0_f0N_le_J M (x 4).2
  have hli := degree_one_independent hm hJ hy
  have ha2 : aVec M 2 * (x 4 : V) = 0 := by
    have := e1; rw [z1] at this; exact neg_eq_zero.mp this.symm
  exact hli.ne_zero 2 (by simpa using ha2)

variable (M) in
/-- `x ↦ T a` as a linear map on `H⁶`. -/
def triJL : (Fin 6 → H M) →ₗ[F] (Fin 3 → V) where
  toFun x := triJ M (fun b => (x b : V))
  map_add' x y := by
    funext i t
    fin_cases i <;> simp [triJ] <;> ring
  map_smul' c x := by
    funext i t
    fin_cases i <;> simp [triJ] <;> ring

theorem triJ_mem (hs : Scaled M) {x : Fin 6 → H M} (hx : x ∈ K2E M) :
    triJ M (fun b => (x b : V)) ∈ J30 M := by
  have ha0 : aVec M 0 = 1 := basics_aVec_zero M hs
  have hJ (h : H M) (i : Fin 3) : aVec M i * (h : V) ∈ S4BedingterAusschluss.Jspace M :=
    a_mul_H_mem_J M hs i h
  have hJ0 (h : H M) : (h : V) ∈ S4BedingterAusschluss.Jspace M := by
    simpa [ha0] using hJ h 0
  have hq := (Submodule.mem_inf.mp hx).2
  rw [LinearMap.mem_ker, quadraticEval_H_apply] at hq
  refine (mem_J30 M).mpr ⟨fun i => ?_, ?_⟩
  · fin_cases i <;> simp only [triJ, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk,
      Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.vecHead,
      Matrix.vecTail, Function.comp_apply, Fin.succ_zero_eq_one]
    · exact add_mem (add_mem (hJ0 _) (hJ _ 1)) (hJ _ 2)
    · exact add_mem (hJ _ 1) (hJ _ 2)
    · exact hJ _ 2
  · funext t
    have := congrFun hq t
    simp only [triJ, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.vecHead, Matrix.vecTail, Function.comp_apply, Fin.succ_zero_eq_one,
      Pi.add_apply, Pi.mul_apply, Pi.zero_apply] at this ⊢
    linear_combination this

variable (M) in
/-- The row errors as a linear map on `H⁶`. -/
def rowErrL : (Fin 6 → H M) →ₗ[F] (Fin 3 → V) where
  toFun x := rowErr M x
  map_add' x y := by
    funext i
    fin_cases i <;> simp [rowErr] <;> abel
  map_smul' c x := by
    funext i
    fin_cases i <;> simp [rowErr]

theorem rowErr_mem_EE {x : Fin 6 → H M} (hx : x ∈ Epow M) (i : Fin 3) : rowErr M x i ∈ EE M := by
  have hE := (mem_Epow M).mp hx
  have h0 (b : Fin 6) : uOnH M (direction 0) (x b) ∈ EE M :=
    Submodule.mem_sup_left ⟨⟨x b, hE b⟩, rfl⟩
  have h1 (b : Fin 6) : uOnH M (direction 1) (x b) ∈ EE M :=
    Submodule.mem_sup_right ⟨⟨x b, hE b⟩, rfl⟩
  fin_cases i
  · exact add_mem (h0 1) (h1 2)
  · exact add_mem (h0 3) (h1 4)
  · exact h1 5

variable (M) in
/-- `x ↦ (x₀₀, x₁₁, x₂₂)`. -/
def diagPart : (Fin 6 → H M) →ₗ[F] (Fin 3 → H M) where
  toFun x := ![x 0, x 3, x 5]
  map_add' x y := by
    funext i
    fin_cases i <;> rfl
  map_smul' c x := by
    funext i
    fin_cases i <;> rfl

/-- The kernel conditions of the witness force the diagonal shape: if `x ∈ K₂(E)` has vanishing
row errors and its first Brent error has no `Y`-part, then `x₀₁ = x₀₂ = x₁₂ = 0` and
`(x₀₀, x₁₁, x₂₂) ∈ D_E` (characteristic 2). -/
theorem witness_kernel_diag (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0)
    {x : Fin 6 → H M} (hx : x ∈ K2E M) (hrow : rowErr M x = 0)
    (hY : onSet (Yset M) (brentU M ⟨_, triJ_mem hs hx⟩) = 0) :
    diagPart M x ∈ DE M ∧ (x 1 : V) = 0 ∧ (x 2 : V) = 0 ∧ (x 4 : V) = 0 := by
  have hEp := (mem_Epow M).mp (Submodule.mem_inf.mp hx).1
  have hq := (Submodule.mem_inf.mp hx).2
  rw [LinearMap.mem_ker, quadraticEval_H_apply] at hq
  let xE : Fin 6 → HE M := fun b => ⟨x b, hEp b⟩
  have hgrad := theta_grad_ker hs xE hq hrow (fun hj => hY)
  obtain ⟨z1, z2, z4⟩ := offdiag_zero hm hs hTwo _ hEp hgrad (congrFun hrow 0)
  refine ⟨(mem_DE).mpr ⟨?_, fun i => ?_⟩, z1, z2, z4⟩
  · rw [diagEval_apply]
    rw [z1, z2, z4] at hq
    simp only [diagPart, LinearMap.coe_mk, AddHom.coe_mk, Matrix.cons_val_zero,
      Matrix.cons_val_one, Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail,
      Function.comp_apply]
    simpa using hq
  · fin_cases i
    · exact hEp 0
    · exact hEp 3
    · exact hEp 5

/-- (A6) with the embedding `𝒟 ↪ D_E` (characteristic 2, any branch):
`dim K₂(E) ≤ q_Y + 3·dim EE + dim D_E`. -/
theorem triangle_witness (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0) :
    finrank F (K2E M) ≤ qY M + 3 * finrank F (EE M) + finrank F (DE M) := by
  classical
  obtain ⟨bU, hbU⟩ := LinearMap.exists_extend (brentU M)
  have hbU' : ∀ (j : Fin 3 → V) (hj : j ∈ J30 M), bU j = brentU M ⟨j, hj⟩ :=
    fun j hj => by rw [← hbU]; rfl
  let fY : (Fin 6 → H M) →ₗ[F] V := (onSet (Yset M)).comp (bU.comp (triJL M))
  let f (i : Fin 3) : (Fin 6 → H M) →ₗ[F] V := (LinearMap.proj i).comp (rowErrL M)
  let P1 := K2E M ⊓ LinearMap.ker fY
  let P2 := P1 ⊓ LinearMap.ker (f 0)
  let P3 := P2 ⊓ LinearMap.ker (f 1)
  let P4 := P3 ⊓ LinearMap.ker (f 2)
  have s1 : _ + finrank F P1 = _ := finrank_inf_ker_add (K2E M) fY
  have s2 : _ + finrank F P2 = _ := finrank_inf_ker_add P1 (f 0)
  have s3 : _ + finrank F P3 = _ := finrank_inf_ker_add P2 (f 1)
  have s4 : _ + finrank F P4 = _ := finrank_inf_ker_add P3 (f 2)
  have s5 := finrank_inf_ker_add P4 (diagPart M)
  have hfY (x : Fin 6 → H M) (hx : x ∈ K2E M) :
      fY x = onSet (Yset M) (brentU M ⟨_, triJ_mem hs hx⟩) := by
    change onSet (Yset M) (bU (triJ M (fun b => (x b : V)))) = _
    rw [hbU' _ (triJ_mem hs hx)]
  have b1 : finrank F ((K2E M).map fY) ≤ qY M := by
    have hle : (K2E M).map fY ≤ LinearMap.range ((onSet (Yset M)).comp (brentU M)) := by
      rintro _ ⟨x, hx, rfl⟩
      exact ⟨⟨_, triJ_mem hs hx⟩, (hfY x hx).symm⟩
    exact Submodule.finrank_mono hle
  have hEE (P : Submodule F (Fin 6 → H M)) (hP : P ≤ K2E M) (i : Fin 3) :
      finrank F (P.map (f i)) ≤ finrank F (EE M) := by
    apply Submodule.finrank_mono
    rintro _ ⟨x, hx, rfl⟩
    exact rowErr_mem_EE (Submodule.mem_inf.mp (hP hx)).1 i
  have hP1 : P1 ≤ K2E M := inf_le_left
  have hP2 : P2 ≤ K2E M := inf_le_left.trans hP1
  have hP3 : P3 ≤ K2E M := inf_le_left.trans hP2
  have b2 := hEE P1 hP1 0
  have b3 := hEE P2 hP2 1
  have b4 := hEE P3 hP3 2
  have hP4 (x : Fin 6 → H M) (hx : x ∈ P4) :
      diagPart M x ∈ DE M ∧ (x 1 : V) = 0 ∧ (x 2 : V) = 0 ∧ (x 4 : V) = 0 := by
    have hx4 := Submodule.mem_inf.mp hx
    have hx3 := Submodule.mem_inf.mp hx4.1
    have hx2 := Submodule.mem_inf.mp hx3.1
    have hx1 := Submodule.mem_inf.mp hx2.1
    have hK := hx1.1
    have hY : fY x = 0 := LinearMap.mem_ker.mp hx1.2
    have h0 : f 0 x = 0 := LinearMap.mem_ker.mp hx2.2
    have h1 : f 1 x = 0 := LinearMap.mem_ker.mp hx3.2
    have h2 : f 2 x = 0 := LinearMap.mem_ker.mp hx4.2
    refine witness_kernel_diag hm hs hTwo hK ?_ ((hfY x hK).symm.trans hY)
    funext i
    fin_cases i
    · exact h0
    · exact h1
    · exact h2
  have b5 : finrank F (P4.map (diagPart M)) ≤ finrank F (DE M) := by
    apply Submodule.finrank_mono
    rintro _ ⟨x, hx, rfl⟩
    exact (hP4 x hx).1
  have b6 : P4 ⊓ LinearMap.ker (diagPart M) = ⊥ := by
    rw [eq_bot_iff]
    intro x hx'
    obtain ⟨hx, hd⟩ := Submodule.mem_inf.mp hx'
    have hd : diagPart M x = 0 := LinearMap.mem_ker.mp hd
    obtain ⟨-, z1, z2, z4⟩ := hP4 x hx
    rw [Submodule.mem_bot]
    funext b
    apply Subtype.ext
    have d0 := congrArg Subtype.val (congrFun hd 0)
    have d1 := congrArg Subtype.val (congrFun hd 1)
    have d2 := congrArg Subtype.val (congrFun hd 2)
    simp only [diagPart, LinearMap.coe_mk, AddHom.coe_mk, Matrix.cons_val_zero,
      Matrix.cons_val_one, Matrix.cons_val_two, Matrix.vecHead, Matrix.vecTail,
      Function.comp_apply, Pi.zero_apply, ZeroMemClass.coe_zero] at d0 d1 d2
    fin_cases b
    · simpa using d0
    · simpa using z1
    · simpa using z2
    · simpa using d1
    · simpa using z4
    · simpa using d2
  rw [b6, finrank_bot] at s5
  omega

end Witness

section DiagSurj

variable {k : Type v} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N

variable (M) in
/-- The evaluation `W ⊗ P₁ → V`, `(x₀, x₁, x₂) ↦ x₀ + a₁x₁ + a₂x₂`. -/
def ev3 : (Fin 3 → V) →ₗ[F] V where
  toFun x := x 0 + aVec M 1 * x 1 + aVec M 2 * x 2
  map_add' x y := by
    funext t
    simp only [Pi.add_apply, Pi.mul_apply]
    ring
  map_smul' c x := by
    funext t
    simp only [Pi.add_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul, RingHom.id_apply]
    ring

theorem ev3_apply (x : Fin 3 → V) : ev3 M x = x 0 + aVec M 1 * x 1 + aVec M 2 * x 2 := rfl

/-- `X³` inside `V³`. -/
def cube (X : Submodule F V) : Submodule F (Fin 3 → V) := ⨅ i : Fin 3, X.comap (LinearMap.proj i)

theorem mem_cube {X : Submodule F V} {x : Fin 3 → V} : x ∈ cube X ↔ ∀ i, x i ∈ X := by
  simp only [cube, Submodule.mem_iInf, Submodule.mem_comap, LinearMap.proj_apply]

/-- `(Fin 3 → X) ≃ X³`. -/
def cubeEquiv (X : Submodule F V) : (Fin 3 → X) ≃ₗ[F] cube X where
  toFun y := ⟨fun i => y i, mem_cube.mpr fun i => (y i).2⟩
  invFun x := fun i => ⟨(x : Fin 3 → V) i, mem_cube.mp x.2 i⟩
  map_add' _ _ := rfl
  map_smul' _ _ := rfl
  left_inv _ := rfl
  right_inv _ := rfl

theorem finrank_cube (X : Submodule F V) : finrank F (cube X) = 3 * finrank F X := by
  rw [← (cubeEquiv X).finrank_eq, Module.finrank_pi_fintype]
  simp

theorem subP1_le_map_cube (X : Submodule F V) : subP1 M X ≤ (cube X).map (ev3 M) := by
  refine sup_le (sup_le ?_ ?_) ?_
  · intro x hx
    refine ⟨![x, 0, 0], mem_cube.mpr fun i => ?_, by simp [ev3_apply]⟩
    fin_cases i <;> simp [hx]
  · rintro _ ⟨x, hx, rfl⟩
    refine ⟨![0, x, 0], mem_cube.mpr fun i => ?_, by simp [ev3_apply]⟩
    fin_cases i <;> simp
    exact hx
  · rintro _ ⟨x, hx, rfl⟩
    refine ⟨![0, 0, x], mem_cube.mpr fun i => ?_, by simp [ev3_apply]⟩
    fin_cases i <;> simp
    exact hx

/-- The linear syzygies of `X`: `dim Syz(X) + dim XP₁ ≤ 3·dim X`. -/
theorem syz_bound (X : Submodule F V) :
    finrank F ↥(cube X ⊓ LinearMap.ker (ev3 M)) + finrank F (subP1 M X) ≤ 3 * finrank F X := by
  have h := finrank_inf_ker_add (cube X) (ev3 M)
  have h2 := Submodule.finrank_mono (subP1_le_map_cube (M := M) X)
  rw [finrank_cube] at h
  omega

/-- `dim W = 3`, `dim H = 7`: `W` has at least two linear syzygies, because `WP₁ ⊆ H`. -/
theorem two_le_syz (hn : finrank F (H M) = 7) (hW : finrank F (V0 M) = 3) :
    2 ≤ finrank F ↥(cube (V0 M) ⊓ LinearMap.ker (ev3 M)) := by
  have h := finrank_inf_ker_add (cube (V0 M)) (ev3 M)
  have hle : (cube (V0 M)).map (ev3 M) ≤ H M := by
    rintro _ ⟨x, hx, rfl⟩
    have hx' := mem_cube.mp hx
    have h0 := (mem_V0_iff.mp (hx' 0)).1
    have h1 := (mem_V0_iff.mp (hx' 1)).2.1
    have h2 := (mem_V0_iff.mp (hx' 2)).2.2
    rw [ev3_apply]
    exact add_mem (add_mem h0 h1) h2
  have h2 := Submodule.finrank_mono hle
  rw [finrank_cube, hW] at h
  omega

variable (M) in
/-- The `w` with `a₁a₂w` in the diagonal image `H + a₁²H + a₂²H`. -/
def midSet : Submodule F V :=
  (LinearMap.range (diagEval M)).comap (LinearMap.mulLeft F (aVec M 1 * aVec M 2))

theorem diag_mem0 {v : V} (hv : v ∈ H M) : v ∈ LinearMap.range (diagEval M) :=
  ⟨![⟨v, hv⟩, 0, 0], by simp [diagEval_apply]⟩

theorem diag_mem1 {v : V} (hv : v ∈ H M) :
    aVec M 1 * aVec M 1 * v ∈ LinearMap.range (diagEval M) :=
  ⟨![0, ⟨v, hv⟩, 0], by simp [diagEval_apply]⟩

theorem diag_mem2 {v : V} (hv : v ∈ H M) :
    aVec M 2 * aVec M 2 * v ∈ LinearMap.range (diagEval M) :=
  ⟨![0, 0, ⟨v, hv⟩], by simp [diagEval_apply]⟩

/-- (A10), first step: the coefficients of a linear syzygy of `W` lie in `midSet`. Multiply
`x₀ + a₁x₁ + a₂x₂ = 0` by `a₁a₂`, `a₂` and `a₁`. -/
theorem syz_mem_midSet {x : Fin 3 → V} (hx : x ∈ cube (V0 M) ⊓ LinearMap.ker (ev3 M))
    (i : Fin 3) : x i ∈ midSet M := by
  obtain ⟨hc, hk⟩ := Submodule.mem_inf.mp hx
  have hc' := mem_cube.mp hc
  rw [LinearMap.mem_ker, ev3_apply] at hk
  have hV (j : Fin 3) := mem_V0_iff.mp (hc' j)
  change aVec M 1 * aVec M 2 * x i ∈ LinearMap.range (diagEval M)
  fin_cases i
  · have e : aVec M 1 * aVec M 2 * x 0 =
        aVec M 1 * aVec M 1 * (-(aVec M 2 * x 1)) + aVec M 2 * aVec M 2 * (-(aVec M 1 * x 2)) := by
      have : x 0 = -(aVec M 1 * x 1 + aVec M 2 * x 2) := eq_neg_of_add_eq_zero_left (by
        rw [← hk]; ring)
      rw [this]; ring
    simp only [Fin.zero_eta]
    rw [e]
    exact add_mem (diag_mem1 (neg_mem (hV 1).2.2)) (diag_mem2 (neg_mem (hV 2).2.1))
  · have e : aVec M 1 * aVec M 2 * x 1 = -(aVec M 2 * x 0) + aVec M 2 * aVec M 2 * (-(x 2)) := by
      have : aVec M 2 * (x 0 + aVec M 1 * x 1 + aVec M 2 * x 2) = 0 := by rw [hk, mul_zero]
      linear_combination this
    simp only [Fin.mk_one]
    rw [e]
    exact add_mem (diag_mem0 (neg_mem (hV 0).2.2)) (diag_mem2 (neg_mem (hV 2).1))
  · have e : aVec M 1 * aVec M 2 * x 2 = -(aVec M 1 * x 0) + aVec M 1 * aVec M 1 * (-(x 1)) := by
      have : aVec M 1 * (x 0 + aVec M 1 * x 1 + aVec M 2 * x 2) = 0 := by rw [hk, mul_zero]
      linear_combination this
    simp only [Fin.reduceFinMk]
    rw [e]
    exact add_mem (diag_mem0 (neg_mem (hV 0).2.1)) (diag_mem1 (neg_mem (hV 1).1))

/-- (A10), second step: the syzygy coefficients span `W`, so `a₁a₂W` lies in the diagonal
image. A proper subspace `X ⊊ W` carries at most one linear syzygy by the growth bounds of
degree one and two (`degree_one_growth`, `degree_two_growth`), but `W` has two. -/
theorem V0_le_midSet (hm : Moves alg M) (hn : finrank F (H M) = 7)
    (hW : finrank F (V0 M) = 3) : V0 M ≤ midSet M := by
  set X := V0 M ⊓ midSet M with hX
  by_contra hne
  have hlt : X < V0 M := lt_of_le_of_ne inf_le_left (fun h => hne (h ▸ inf_le_right))
  have hXd := Submodule.finrank_lt_finrank_of_lt hlt
  rw [hW] at hXd
  have hsyz : cube (V0 M) ⊓ LinearMap.ker (ev3 M) ≤ cube X ⊓ LinearMap.ker (ev3 M) := by
    intro x hx
    refine Submodule.mem_inf.mpr ⟨mem_cube.mpr fun i => ?_, (Submodule.mem_inf.mp hx).2⟩
    exact Submodule.mem_inf.mpr ⟨mem_cube.mp (Submodule.mem_inf.mp hx).1 i, syz_mem_midSet hx i⟩
  have h1 := Submodule.finrank_mono hsyz
  have h2 := two_le_syz hn hW
  have hb := syz_bound (M := M) X
  have hXH : X ≤ H M := inf_le_left.trans (inf_le_left.trans inf_le_left)
  rcases Nat.lt_or_ge (finrank F X) 2 with hlt2 | hge
  · rcases Nat.eq_zero_or_pos (finrank F X) with h0 | hpos
    · omega
    · have hne0 : X ≠ ⊥ := fun h => by rw [h, finrank_bot] at hpos; omega
      have hg := degree_one_growth hm X (hXH.trans (famV0_f0N_le_J M)) hne0
      omega
  · have hg := degree_two_growth hm X hXH hge
    omega

/-- (A10): if `H = WP₁`, the diagonal image `H + a₁²H + a₂²H` is all of `HP₂`. -/
theorem HP2_le_diag (hm : Moves alg M) (hn : finrank F (H M) = 7)
    (hW : finrank F (V0 M) = 3) (hWH : H M ≤ subP1 M (V0 M)) :
    HP2 M ≤ LinearMap.range (diagEval M) := by
  set R := LinearMap.range (diagEval M)
  have hC := V0_le_midSet hm hn hW
  have hmid {w : V} (hw : w ∈ V0 M) : aVec M 1 * aVec M 2 * w ∈ R := hC hw
  let Tsub : Submodule F V := R ⊓ R.comap (LinearMap.mulLeft F (aVec M 1)) ⊓
    R.comap (LinearMap.mulLeft F (aVec M 2)) ⊓
    R.comap (LinearMap.mulLeft F (aVec M 1 * aVec M 1)) ⊓
    R.comap (LinearMap.mulLeft F (aVec M 1 * aVec M 2)) ⊓
    R.comap (LinearMap.mulLeft F (aVec M 2 * aVec M 2))
  have hT {v : V} (h0 : v ∈ R) (h1 : aVec M 1 * v ∈ R) (h2 : aVec M 2 * v ∈ R)
      (h3 : aVec M 1 * aVec M 1 * v ∈ R) (h4 : aVec M 1 * aVec M 2 * v ∈ R)
      (h5 : aVec M 2 * aVec M 2 * v ∈ R) : v ∈ Tsub :=
    ⟨⟨⟨⟨⟨h0, h1⟩, h2⟩, h3⟩, h4⟩, h5⟩
  have hsub : subP1 M (V0 M) ≤ Tsub := by
    refine sup_le (sup_le ?_ ?_) ?_
    · intro w hw
      obtain ⟨hw0, hw1, hw2⟩ := mem_V0_iff.mp hw
      exact hT (diag_mem0 hw0) (diag_mem0 hw1) (diag_mem0 hw2) (diag_mem1 hw0) (hmid hw)
        (diag_mem2 hw0)
    · rintro _ ⟨w, hw, rfl⟩
      obtain ⟨hw0, hw1, hw2⟩ := mem_V0_iff.mp hw
      simp only [LinearMap.mulLeft_apply]
      refine hT (diag_mem0 hw1) ?_ ?_ ?_ ?_ (diag_mem2 hw1)
      · rw [← mul_assoc]; exact diag_mem1 hw0
      · have : aVec M 2 * (aVec M 1 * w) = aVec M 1 * aVec M 2 * w := by ring
        rw [this]; exact hmid hw
      · exact diag_mem1 hw1
      · have : aVec M 1 * aVec M 2 * (aVec M 1 * w) = aVec M 1 * aVec M 1 * (aVec M 2 * w) := by
          ring
        rw [this]; exact diag_mem1 hw2
    · rintro _ ⟨w, hw, rfl⟩
      obtain ⟨hw0, hw1, hw2⟩ := mem_V0_iff.mp hw
      simp only [LinearMap.mulLeft_apply]
      refine hT (diag_mem0 hw2) ?_ ?_ (diag_mem1 hw2) ?_
        (diag_mem2 hw2)
      · rw [← mul_assoc]; exact hmid hw
      · rw [← mul_assoc]; exact diag_mem2 hw0
      · have : aVec M 1 * aVec M 2 * (aVec M 2 * w) = aVec M 2 * aVec M 2 * (aVec M 1 * w) := by
          ring
        rw [this]; exact diag_mem2 hw1
  rintro _ ⟨x, rfl⟩
  rw [quadraticEval_H_apply]
  have hx (b : Fin 6) : (x b : V) ∈ Tsub := hsub (hWH (x b).2)
  have m := fun b => Submodule.mem_inf.mp (Submodule.mem_inf.mp (Submodule.mem_inf.mp
    (Submodule.mem_inf.mp (Submodule.mem_inf.mp (hx b)).1).1).1).1
  refine add_mem (add_mem (add_mem (add_mem (add_mem ?_ ?_) ?_) ?_) ?_) ?_
  · exact (m 0).1
  · exact (m 1).2
  · exact (Submodule.mem_inf.mp (Submodule.mem_inf.mp (Submodule.mem_inf.mp
      (Submodule.mem_inf.mp (hx 2)).1).1).1).2
  · exact (Submodule.mem_inf.mp (Submodule.mem_inf.mp (Submodule.mem_inf.mp (hx 3)).1).1).2
  · exact (Submodule.mem_inf.mp (Submodule.mem_inf.mp (hx 4)).1).2
  · exact (Submodule.mem_inf.mp (hx 5)).2

/-- (A10) in dimension form: `dim D_H + dim HP₂ ≤ 3n`. -/
theorem finrank_DH_add_HP2_le (hm : Moves alg M) (hn : finrank F (H M) = 7)
    (hW : finrank F (V0 M) = 3) (hWH : H M ≤ subP1 M (V0 M)) :
    finrank F (DH M) + finrank F (HP2 M) ≤ 21 := by
  have h := finrank_inf_ker_add (⊤ : Submodule F (Fin 3 → H M)) (diagEval M)
  rw [Submodule.map_top, top_inf_eq, finrank_top, Module.finrank_pi_fintype] at h
  simp only [hn, Finset.sum_const, Finset.card_univ, Fintype.card_fin, smul_eq_mul] at h
  have h2 := Submodule.finrank_mono (HP2_le_diag hm hn hW hWH)
  change finrank F (LinearMap.range (diagEval M)) + finrank F (DH M) = 21 at h
  omega

/-- `6·dim E ≤ dim HP₂ + dim K₂(E)` (the second form of (16) before the kernel count). -/
theorem six_E_le (M : BilinearAlgorithm F 3 2 m r) :
    6 * finrank F (HE M) ≤ finrank F (HP2 M) + finrank F (K2E M) := by
  have hrn := finrank_inf_ker_add (Epow M) (quadraticEval M (H M).subtype)
  have hr := Submodule.finrank_mono
    (show (Epow M).map (quadraticEval M (H M).subtype) ≤ HP2 M from LinearMap.map_le_range)
  change _ + finrank F (K2E M) = _ at hrn
  have hP := finrank_Epow M
  omega

/-- §1.2, `w = 0`, `R = 0` (both `ν`-branches), characteristic 2, **under the presentation
`H ⊆ WP₁`** of §1.1: a good direction with `R = 0` is impossible. With `EE = 0` and
`q_Y ≤ ℓ ≤ 1` the witness gives `24 ≤ dim HP₂ + 1 + dim D_H`, and (A10) gives
`dim D_H + dim HP₂ ≤ 21`. -/
theorem c16_w0_R0_false_of_WP1 (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0)
    (hg : g M = 0) (hd : d M = 1) (hn : n M = 7) (hsv : s M = 3) (hB : bE M = 3)
    (hWH : H M ≤ subP1 M (V0 M)) {l : Fin 2 → F} (hgood : GoodDirection M l)
    (hR : rE M l = 0) : False := by
  have hn' : finrank F (H M) = 7 := by
    have : n M = (finrank F (H M) : ℤ) := rfl
    omega
  have hs' : finrank F (V0 M) = 3 := by
    have : s M = (finrank F (V0 M) : ℤ) := rfl
    omega
  have hE := finrank_HE_add_bE M
  have h6 := six_E_le M
  have hw := triangle_witness hm hs hTwo
  have hEE := rank_EE_le M l hgood
  have hDE := Submodule.finrank_mono (DE_le_DH (M := M))
  have hDH := finrank_DH_add_HP2_le hm hn' hs' hWH
  have hqY := qY_le_ell hs
  have hell := ell_eq M hs
  obtain ⟨l', -, -, -, -, -, hbr⟩ := c16_B3_branch_any hm hs hg hd hn hsv hB
  have hu : 1 ≤ uDim M ∧ qDim M = 1 := by
    rcases hbr with h | h
    · exact ⟨h.2.2.1.ge, h.2.2.2.1⟩
    · exact ⟨by rw [h.2.1]; omega, h.2.2.1⟩
  omega

/-- (A11), §1.2, `w = 0`, `R = 1`, characteristic 2, **under the presentation `H ⊆ WP₁`**:
with `u = 2`, `q = 1` (so `ℓ = 0`, `q_Y = 0`) and `dim EE = 1` the witness gives
`24 ≤ dim HP₂ + 3 + dim D_E`, and (A10) forces full diagonal saturation `D_E = D_H`,
i.e. every triple of `D_H` has its three entries in `E`. -/
theorem c16_w0_R1_DE_eq_DH (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0)
    (hg : g M = 0) (hd : d M = 1) (hn : n M = 7) (hsv : s M = 3) (hB : bE M = 3)
    (hWH : H M ≤ subP1 M (V0 M)) (hu : uDim M = 2) (hq : qDim M = 1)
    (hEE : finrank F (EE M) = 1) : DE M = DH M := by
  have hn' : finrank F (H M) = 7 := by
    have : n M = (finrank F (H M) : ℤ) := rfl
    omega
  have hs' : finrank F (V0 M) = 3 := by
    have : s M = (finrank F (V0 M) : ℤ) := rfl
    omega
  have hE := finrank_HE_add_bE M
  have h6 := six_E_le M
  have hw := triangle_witness hm hs hTwo
  have hDE := Submodule.finrank_mono (DE_le_DH (M := M))
  have hDH := finrank_DH_add_HP2_le hm hn' hs' hWH
  have hqY := qY_le_ell hs
  have hell := ell_eq M hs
  have heq : finrank F (DE M) = finrank F (DH M) := by omega
  exact Submodule.eq_of_le_of_finrank_eq (DE_le_DH (M := M)) heq

end DiagSurj

section YLine

variable {k : Type v} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N

theorem inner_mul_mem_H {h₀ : V} (hI : h₀ ∈ Isp M) :
    h₀ ∈ H M ∧ aVec M 1 * h₀ ∈ H M ∧ aVec M 2 * h₀ ∈ H M ∧ aVec M 1 * aVec M 1 * h₀ ∈ H M ∧
      aVec M 1 * aVec M 2 * h₀ ∈ H M ∧ aVec M 2 * aVec M 2 * h₀ ∈ H M := by
  have hq (b : Fin 6) : quadWeight M b * h₀ ∈ H M := quad_mul_mem_H hI b
  refine ⟨?_, hq 1, hq 2, hq 3, hq 4, hq 5⟩
  simpa [quadWeight] using hq 0

/-- (A18), `w = 1`: with `0 ≠ h₀ ∈ I` and `dim H = 7`, the diagonal image has codimension at
most three in `HP₂`. Every quartic multiple of `h₀` is a square times a quadratic multiple, and
`H = h₀P₂ ⊕ Fh′`; only `a₁h′`, `a₂h′`, `a₁a₂h′` may be missing. -/
theorem HP2_le_diag_add_three (hm : Moves alg M) (hn : finrank F (H M) = 7) {h₀ : V}
    (hI : h₀ ∈ Isp M) (h0 : h₀ ≠ 0) :
    finrank F (HP2 M) ≤ finrank F (LinearMap.range (diagEval M)) + 3 := by
  classical
  set R := LinearMap.range (diagEval M) with hRdef
  obtain ⟨q0, q1, q2, q3, q4, q5⟩ := inner_mul_mem_H hI
  have hR {v w : V} (e : v = w) (hw : w ∈ R) : v ∈ R := e ▸ hw
  -- `a₁y, a₂y, a₁a₂y ∈ R` for `y ∈ h₀P₂`
  let S : Submodule F V := R.comap (LinearMap.mulLeft F (aVec M 1)) ⊓
    R.comap (LinearMap.mulLeft F (aVec M 2)) ⊓ R.comap (LinearMap.mulLeft F (aVec M 1 * aVec M 2))
  have hS : quadSpan M h₀ ≤ S := by
    rw [quadSpan, Submodule.span_le]
    rintro _ ⟨b, rfl⟩
    show (aVec M 1 * (quadWeight M b * h₀) ∈ R ∧ aVec M 2 * (quadWeight M b * h₀) ∈ R) ∧
      aVec M 1 * aVec M 2 * (quadWeight M b * h₀) ∈ R
    fin_cases b <;> simp only [quadWeight, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk,
      Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.cons_val,
      Matrix.vecHead, Matrix.vecTail, Function.comp_apply, one_mul]
    · exact ⟨⟨diag_mem0 q1, diag_mem0 q2⟩, diag_mem0 q4⟩
    · exact ⟨⟨hR (by ring) (diag_mem1 q0), diag_mem0 (by rw [← mul_assoc, mul_comm (aVec M 2)]; exact q4)⟩,
        hR (by ring) (diag_mem1 q2)⟩
    · exact ⟨⟨diag_mem0 (by rw [← mul_assoc]; exact q4),
        hR (by simp only [Matrix.cons_val_succ, Matrix.cons_val_zero]; ring) (diag_mem2 q0)⟩,
        hR (by simp only [Matrix.cons_val_succ, Matrix.cons_val_zero]; ring) (diag_mem2 q1)⟩
    · exact ⟨⟨hR (by ring) (diag_mem1 q1), hR (by ring) (diag_mem1 q2)⟩, hR (by ring) (diag_mem1 q4)⟩
    · exact ⟨⟨hR (by ring) (diag_mem1 q2), hR (by ring) (diag_mem2 q1)⟩, hR (by ring) (diag_mem1 q5)⟩
    · exact ⟨⟨hR (by ring) (diag_mem2 q1), hR (by ring) (diag_mem2 q2)⟩, hR (by ring) (diag_mem2 q4)⟩
  -- `H = h₀P₂ ⊕ Fh′`
  have hQH : quadSpan M h₀ ≤ H M := quadSpan_le_H hI
  have hQ6 : finrank F (quadSpan M h₀) = 6 := finrank_quadSpan hm q0 h0
  have hlt : quadSpan M h₀ < H M := lt_of_le_of_ne hQH (fun h => by
    rw [h, hn] at hQ6; omega)
  obtain ⟨h', hh'H, hh'Q⟩ := IsConcreteLE.exists_of_lt hlt
  have hHsup : H M ≤ quadSpan M h₀ ⊔ Submodule.span F {h'} := by
    have hle : quadSpan M h₀ ⊔ Submodule.span F {h'} ≤ H M :=
      sup_le hQH (Submodule.span_le.mpr (Set.singleton_subset_iff.mpr hh'H))
    have hlt' : quadSpan M h₀ < quadSpan M h₀ ⊔ Submodule.span F {h'} :=
      lt_of_le_of_ne le_sup_left (fun h => hh'Q (h ▸ Submodule.mem_sup_right
        (Submodule.mem_span_singleton_self h')))
    have h1 := Submodule.finrank_lt_finrank_of_lt hlt'
    have h2 := Submodule.finrank_mono hle
    exact (Submodule.eq_of_le_of_finrank_eq hle (by omega)).ge
  -- the three possibly missing vectors
  set P' := Submodule.span F (Set.range ![aVec M 1 * h', aVec M 2 * h', aVec M 1 * aVec M 2 * h'])
  let Tg : Submodule F V := ⨅ b : Fin 6, (R ⊔ P').comap (LinearMap.mulLeft F (quadWeight M b))
  have hTg : H M ≤ Tg := by
    refine hHsup.trans (sup_le ?_ ?_)
    · intro y hy
      have hyS := hS hy
      have hyH := hQH hy
      obtain ⟨⟨s1, s2⟩, s4⟩ := hyS
      refine Submodule.mem_iInf _ |>.mpr fun b => ?_
      show quadWeight M b * y ∈ R ⊔ P'
      fin_cases b <;> simp only [quadWeight, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk,
        Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.cons_val, one_mul]
      · exact Submodule.mem_sup_left (diag_mem0 hyH)
      · exact Submodule.mem_sup_left s1
      · exact Submodule.mem_sup_left s2
      · exact Submodule.mem_sup_left (diag_mem1 hyH)
      · exact Submodule.mem_sup_left s4
      · exact Submodule.mem_sup_left (diag_mem2 hyH)
    · rw [Submodule.span_le, Set.singleton_subset_iff]
      refine Submodule.mem_iInf _ |>.mpr fun b => ?_
      show quadWeight M b * h' ∈ R ⊔ P'
      fin_cases b <;> simp only [quadWeight, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk,
        Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.cons_val, one_mul]
      · exact Submodule.mem_sup_left (diag_mem0 hh'H)
      · exact Submodule.mem_sup_right (Submodule.subset_span ⟨0, rfl⟩)
      · exact Submodule.mem_sup_right (Submodule.subset_span ⟨1, rfl⟩)
      · exact Submodule.mem_sup_left (diag_mem1 hh'H)
      · exact Submodule.mem_sup_right (Submodule.subset_span ⟨2, rfl⟩)
      · exact Submodule.mem_sup_left (diag_mem2 hh'H)
  have hHP : HP2 M ≤ R ⊔ P' := by
    rintro _ ⟨x, rfl⟩
    rw [quadraticEval_H_apply]
    have hx (b b' : Fin 6) : quadWeight M b' * (x b : V) ∈ R ⊔ P' :=
      (Submodule.mem_iInf _).mp (hTg (x b).2) b'
    have e0 : (x 0 : V) = quadWeight M 0 * (x 0 : V) := by simp [quadWeight]
    refine add_mem (add_mem (add_mem (add_mem (add_mem ?_ (hx 1 1)) (hx 2 2)) (hx 3 3))
      (hx 4 4)) (hx 5 5)
    rw [e0]; exact hx 0 0
  have hP' : finrank F P' ≤ 3 := by
    have := finrank_range_le_card (R := F)
      (b := ![aVec M 1 * h', aVec M 2 * h', aVec M 1 * aVec M 2 * h'])
    exact this
  have h1 := Submodule.finrank_mono hHP
  have h2 := Submodule.finrank_add_le_finrank_add_finrank R P'
  omega

/-- (A20), pointwise congruence lemma (any field): if two coefficient triples with nonzero cross
product both annihilate `(x, y, z)` through the three relations of the square syzygies, then
`x = y = z = 0`. -/
theorem cong_point {K' : Type*} [Field K'] {α β γ α' β' γ' x y z : K'}
    (e1 : α * y + β * z = 0) (e2 : α * x + γ * z = 0) (e3 : β * x + γ * y = 0)
    (e1' : α' * y + β' * z = 0) (e2' : α' * x + γ' * z = 0) (e3' : β' * x + γ' * y = 0)
    (hc : crossProduct ![α, β, γ] ![α', β', γ'] ≠ 0) : x = 0 ∧ y = 0 ∧ z = 0 := by
  by_contra hne
  apply hc
  have hm : β * γ' - γ * β' = 0 ∧ γ * α' - α * γ' = 0 ∧ α * β' - β * α' = 0 := by
    by_cases hx : x = 0
    · by_cases hy : y = 0
      · have hz : z ≠ 0 := fun hz => hne ⟨hx, hy, hz⟩
        have m3 : z * (α * β' - β * α') = 0 := by linear_combination α * e1' - α' * e1
        have m2 : z * (γ * α' - α * γ') = 0 := by linear_combination α' * e2 - α * e2'
        have m1 : z ^ 2 * (β * γ' - γ * β') = 0 := by
          linear_combination (γ' * z) * e1 - (α * y) * e2' - (γ * z) * e1' + (α' * y) * e2
        exact ⟨(mul_eq_zero.mp m1).resolve_left (pow_ne_zero 2 hz),
          (mul_eq_zero.mp m2).resolve_left hz, (mul_eq_zero.mp m3).resolve_left hz⟩
      · have m3 : y * (α * β' - β * α') = 0 := by linear_combination β' * e1 - β * e1'
        have m1 : y * (β * γ' - γ * β') = 0 := by linear_combination β * e3' - β' * e3
        have m2 : y ^ 2 * (γ * α' - α * γ') = 0 := by
          linear_combination (β * z) * e3' - (γ' * y) * e1 + (γ * y) * e1' - (β' * z) * e3
        exact ⟨(mul_eq_zero.mp m1).resolve_left hy,
          (mul_eq_zero.mp m2).resolve_left (pow_ne_zero 2 hy), (mul_eq_zero.mp m3).resolve_left hy⟩
    · have m2 : x * (γ * α' - α * γ') = 0 := by linear_combination γ * e2' - γ' * e2
      have m1 : x * (β * γ' - γ * β') = 0 := by linear_combination γ' * e3 - γ * e3'
      have m3 : x ^ 2 * (α * β' - β * α') = 0 := by
        linear_combination (β' * x) * e2 - (γ * z) * e3' - (β * x) * e2' + (γ' * z) * e3
      exact ⟨(mul_eq_zero.mp m1).resolve_left hx,
        (mul_eq_zero.mp m2).resolve_left hx, (mul_eq_zero.mp m3).resolve_left (pow_ne_zero 2 hx)⟩
  obtain ⟨m1, m2, m3⟩ := hm
  rw [cross_apply]
  ext i
  fin_cases i
  · simpa using m1
  · simpa using m2
  · simpa using m3

/-- `D_E` has codimension at most one in `D_H` in the `Y`-line setting (`w = 1`, `dim H = 7`,
`dim E = 4`, `EE = 0`, `q_Y ≤ 1`): from (16), the triangle witness and (A18). -/
theorem DH_le_DE_add_one (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0)
    (hn : finrank F (H M) = 7) (hHE : finrank F (HE M) = 4) (hEE : finrank F (EE M) = 0)
    (hqY : qY M ≤ 1) {h₀ : V} (hI : h₀ ∈ Isp M) (h0 : h₀ ≠ 0) :
    finrank F (DH M) ≤ finrank F (DE M) + 1 := by
  have h := finrank_inf_ker_add (⊤ : Submodule F (Fin 3 → H M)) (diagEval M)
  rw [Submodule.map_top, top_inf_eq, finrank_top, Module.finrank_pi_fintype] at h
  simp only [hn, Finset.sum_const, Finset.card_univ, Fintype.card_fin, smul_eq_mul] at h
  change finrank F (LinearMap.range (diagEval M)) + finrank F (DH M) = 21 at h
  have h18 := HP2_le_diag_add_three hm hn hI h0
  have h16 := six_E_le M
  have hw := triangle_witness hm hs hTwo
  omega

/-- (A19)–(A21), `Y`-line branch: with `0 ≠ h₀ ∈ I`, the square plane
`G₂ = ⟨h₀, a₁²h₀, a₂²h₀⟩` lies in `E`. The square syzygies `T₁ = (a₁²h₀, h₀, 0)`,
`T₂ = (a₂²h₀, 0, h₀)`, `T₃ = (0, a₂²h₀, a₁²h₀)` lie in `D_H` (characteristic 2); since `D_E` has
codimension at most one, a two-dimensional space of coefficient triples lands in `D_E`, and the
congruence lemma `cong_point` kills `ψ` on all three vectors pointwise. -/
theorem Yline_square_plane_in_E (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0)
    (hn : finrank F (H M) = 7) (hHE : finrank F (HE M) = 4) (hEE : finrank F (EE M) = 0)
    (hqY : qY M ≤ 1) {h₀ : V} (hI : h₀ ∈ Isp M) (h0 : h₀ ≠ 0) :
    psi M ⟨h₀, (inner_mul_mem_H hI).1⟩ = 0 ∧
      psi M ⟨aVec M 1 * aVec M 1 * h₀, (inner_mul_mem_H hI).2.2.2.1⟩ = 0 ∧
      psi M ⟨aVec M 2 * aVec M 2 * h₀, (inner_mul_mem_H hI).2.2.2.2.2⟩ = 0 := by
  classical
  set g0 : H M := ⟨h₀, (inner_mul_mem_H hI).1⟩ with hg0
  set g1 : H M := ⟨aVec M 1 * aVec M 1 * h₀, (inner_mul_mem_H hI).2.2.2.1⟩ with hg1
  set g2 : H M := ⟨aVec M 2 * aVec M 2 * h₀, (inner_mul_mem_H hI).2.2.2.2.2⟩ with hg2
  let T0 : Fin 3 → H M := ![g1, g0, 0]
  let T1 : Fin 3 → H M := ![g2, 0, g0]
  let T2 : Fin 3 → H M := ![0, g2, g1]
  have two (v : V) : v + v = 0 := by
    funext t; simp only [Pi.add_apply, Pi.zero_apply]; linear_combination v t * hTwo
  have hT0 : T0 ∈ DH M := by
    show diagEval M T0 = 0
    rw [diagEval_apply]; simp [T0, g0, g1, two]
  have hT1 : T1 ∈ DH M := by
    show diagEval M T1 = 0
    rw [diagEval_apply]; simp [T1, g0, g2, two]
  have hT2 : T2 ∈ DH M := by
    show diagEval M T2 = 0
    rw [diagEval_apply]
    simp only [T2, g1, g2, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.head_cons, Matrix.tail_cons, ZeroMemClass.coe_zero, zero_add]
    have e : aVec M 1 * aVec M 1 * (aVec M 2 * aVec M 2 * h₀) =
        aVec M 2 * aVec M 2 * (aVec M 1 * aVec M 1 * h₀) := by ring
    rw [e]; exact two _
  let φ : (Fin 3 → F) →ₗ[F] (Fin 3 → H M) :=
    (LinearMap.proj 0).smulRight T0 + (LinearMap.proj 1).smulRight T1 +
      (LinearMap.proj 2).smulRight T2
  have hφ (c : Fin 3 → F) : φ c = c 0 • T0 + c 1 • T1 + c 2 • T2 := rfl
  have hφDH (c : Fin 3 → F) : φ c ∈ DH M := by
    rw [hφ]
    exact add_mem (add_mem (Submodule.smul_mem _ _ hT0) (Submodule.smul_mem _ _ hT1))
      (Submodule.smul_mem _ _ hT2)
  -- the coefficient triples landing in `D_E`
  set C := (DE M).comap φ with hCdef
  have hC : 2 ≤ finrank F C := by
    let f := (DE M).mkQ.comp φ
    have h1 := finrank_inf_ker_add (⊤ : Submodule F (Fin 3 → F)) f
    rw [finrank_top, Module.finrank_fin_fun, top_inf_eq] at h1
    have hker : LinearMap.ker f = C := by
      rw [LinearMap.ker_comp, Submodule.ker_mkQ]
    rw [hker] at h1
    have h2 := finrank_inf_ker_add (DH M) (DE M).mkQ
    rw [Submodule.ker_mkQ, inf_eq_right.mpr (DE_le_DH (M := M))] at h2
    have hle : (⊤ : Submodule F (Fin 3 → F)).map f ≤ (DH M).map (DE M).mkQ := by
      rintro _ ⟨c, -, rfl⟩
      exact ⟨φ c, hφDH c, rfl⟩
    have h3 := Submodule.finrank_mono hle
    have h4 := DH_le_DE_add_one hm hs hTwo hn hHE hEE hqY hI h0
    omega
  -- pointwise relations
  have key (c : Fin 3 → F) (hc : c ∈ C) (t : Fin r) :
      c 0 * psi M g1 t + c 1 * psi M g2 t = 0 ∧ c 0 * psi M g0 t + c 2 * psi M g2 t = 0 ∧
        c 1 * psi M g0 t + c 2 * psi M g1 t = 0 := by
    have hE := (mem_DE.mp (show φ c ∈ DE M from hc)).2
    have e0 := congrFun (hE 0) t
    have e1 := congrFun (hE 1) t
    have e2 := congrFun (hE 2) t
    simp only [hφ, T0, T1, T2, Pi.add_apply, Pi.smul_apply, Matrix.cons_val_zero,
      Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, smul_zero,
      add_zero, zero_add, map_add, map_smul, smul_eq_mul, Pi.zero_apply] at e0 e1 e2
    exact ⟨e0, e1, e2⟩
  -- two independent coefficient triples
  obtain ⟨x, hx0⟩ : ∃ x : C, x ≠ 0 := by
    have : Nontrivial C := Module.nontrivial_of_finrank_pos (show 0 < finrank F C by omega)
    exact exists_ne 0
  obtain ⟨y, hxy⟩ := exists_linearIndependent_pair_of_one_lt_finrank (show 1 < finrank F C by omega) hx0
  have hind : LinearIndependent F ![(x : Fin 3 → F), (y : Fin 3 → F)] := by
    have := hxy.map' C.subtype (Submodule.ker_subtype C)
    convert this using 1
    funext i; fin_cases i <;> rfl
  have hcross := (crossProduct_ne_zero_iff_linearIndependent).mpr hind
  have hvec (u : Fin 3 → F) : u = ![u 0, u 1, u 2] := by
    funext i; fin_cases i <;> rfl
  rw [hvec (x : Fin 3 → F), hvec (y : Fin 3 → F)] at hcross
  have pt (t : Fin r) := by
    obtain ⟨a1, a2, a3⟩ := key x x.2 t
    obtain ⟨b1, b2, b3⟩ := key y y.2 t
    exact cong_point a1 a2 a3 b1 b2 b3 hcross
  refine ⟨funext fun t => (pt t).1, funext fun t => (pt t).2.1, funext fun t => (pt t).2.2⟩

/-- (A21) in the branch form, §2, `w = 1`, `B = 3`, `R = 0`, characteristic 2: for every
`0 ≠ h₀ ∈ I` the square plane `⟨h₀, a₁²h₀, a₂²h₀⟩` lies in `E`. The hypotheses `EE = 0`,
`dim E = 4` and `q_Y ≤ ℓ ≤ 1` are taken from `rank_EE_le`, `finrank_HE_add_bE`, `qY_le_ell`,
`ell_eq` and the residual list `c16_B3_branch_any`. -/
theorem c16_Yline_square_plane (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0)
    (hg : g M = 0) (hd : d M = 1) (hn : n M = 7) (hsv : s M = 3) (hB : bE M = 3)
    {l : Fin 2 → F} (hgood : GoodDirection M l) (hR : rE M l = 0)
    {h₀ : V} (hI : h₀ ∈ Isp M) (h0 : h₀ ≠ 0) :
    psi M ⟨h₀, (inner_mul_mem_H hI).1⟩ = 0 ∧
      psi M ⟨aVec M 1 * aVec M 1 * h₀, (inner_mul_mem_H hI).2.2.2.1⟩ = 0 ∧
      psi M ⟨aVec M 2 * aVec M 2 * h₀, (inner_mul_mem_H hI).2.2.2.2.2⟩ = 0 := by
  have hn' : finrank F (H M) = 7 := by
    have : n M = (finrank F (H M) : ℤ) := rfl
    omega
  have hE := finrank_HE_add_bE M
  have hEE := rank_EE_le M l hgood
  have hqY := qY_le_ell hs
  have hell := ell_eq M hs
  obtain ⟨l', -, -, -, -, -, hbr⟩ := c16_B3_branch_any hm hs hg hd hn hsv hB
  have hu : 1 ≤ uDim M ∧ qDim M = 1 := by
    rcases hbr with h | h
    · exact ⟨h.2.2.1.ge, h.2.2.2.1⟩
    · exact ⟨by rw [h.2.1]; omega, h.2.2.1⟩
  exact Yline_square_plane_in_E hm hs hTwo hn' (by omega) (by omega) (by omega) hI h0

/-- (A2), second line, on `Ω`: `ψ_J(aᵢx) = aᵢψ(x) + uᵢ(x) − cᵢx` for `x, aᵢx ∈ H`. -/
theorem psi_lift (i : Fin 2) (x : H M) (hx : aVec M i.succ * (x : V) ∈ H M) {t : Fin r}
    (ht : t ∈ Om M) :
    psi M ⟨_, hx⟩ t = aVec M i.succ t * psi M x t + uOnH M (direction i) x t -
      cVec M i.succ t * (x : V) t := by
  have hP : R328.piNl M (direction i) x = R328.piN M ⟨_, hx⟩ := by
    change piJ M ⟨_, _⟩ = piJ M ⟨_, _⟩
    congr 1
    exact Subtype.ext (show lVec M (direction i) * (x : V) = aVec M i.succ * (x : V) by
      rw [lVec_direction'])
  have e1 : psi M ⟨_, hx⟩ t = R328.piN M ⟨_, hx⟩ t + bVec M 0 t * (aVec M i.succ t * (x : V) t) := by
    change onSet (Om M) (R328.piN M _ + bVec M 0 * _) t = _
    simp only [onSet_apply, ht, ite_true, Pi.add_apply, Pi.mul_apply]
    rfl
  have e2 : psi M x t = R328.piN M x t + bVec M 0 t * (x : V) t := by
    change onSet (Om M) (R328.piN M x + bVec M 0 * (x : V)) t = _
    simp only [onSet_apply, ht, ite_true, Pi.add_apply, Pi.mul_apply]
  rw [e1, e2, uOnH_formula', hP, lVec_direction', cLam_direction']
  simp only [Pi.add_apply, Pi.sub_apply, Pi.mul_apply]
  ring

/-- (A22), characteristic 2, on `Ω`: for `h ∈ E` with `uᵢ(h) = 0`, `aᵢh ∈ H` and
`ψ(aᵢ²h) = 0` one has `ψ(aᵢh) = −cᵢh` and `uᵢ(aᵢh)|_Ω = 0`. -/
theorem lift_square_Om (hTwo : (2 : F) = 0) (i : Fin 2) (x : H M)
    (hx : aVec M i.succ * (x : V) ∈ H M)
    (hxx : aVec M i.succ * (aVec M i.succ * (x : V)) ∈ H M)
    (hψ : psi M x = 0) (hu : uOnH M (direction i) x = 0)
    (hψ2 : psi M ⟨_, hxx⟩ = 0) {t : Fin r} (ht : t ∈ Om M) :
    psi M ⟨_, hx⟩ t = -(cVec M i.succ t * (x : V) t) ∧
      uOnH M (direction i) ⟨_, hx⟩ t = 0 := by
  have l1 := psi_lift i x hx ht
  have l2 := psi_lift (x := ⟨_, hx⟩) i hxx ht
  rw [hψ, hu] at l1
  rw [hψ2] at l2
  simp only [Pi.zero_apply, mul_zero, zero_add, Pi.mul_apply] at l1 l2
  refine ⟨by rw [l1]; ring, ?_⟩
  rw [l1] at l2
  have h2 : (2 : F) * (aVec M i.succ t * (cVec M i.succ t * (x : V) t)) = 0 := by
    rw [hTwo, zero_mul]
  linear_combination -l2 + h2

/-- (A22) in the branch form (§2, `w = 1`, `B = 3`, `R = 0`, characteristic 2): for
`0 ≠ h₀ ∈ I` and each coordinate direction, `ψ(aᵢh₀) = −cᵢh₀` and the first directional error
`uᵢ(aᵢh₀)` vanishes on `Ω`. The input `uᵢ(h₀) = 0` comes from `EE = 0` (`rank_EE_le`, `R = 0`),
and `ψ(aᵢ²h₀) = 0` from `c16_Yline_square_plane`. -/
theorem c16_Yline_lift (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0)
    (hg : g M = 0) (hd : d M = 1) (hn : n M = 7) (hsv : s M = 3) (hB : bE M = 3)
    {l : Fin 2 → F} (hgood : GoodDirection M l) (hR : rE M l = 0)
    {h₀ : V} (hI : h₀ ∈ Isp M) (h0 : h₀ ≠ 0) (i : Fin 2) (hx : aVec M i.succ * h₀ ∈ H M)
    {t : Fin r} (ht : t ∈ Om M) :
    psi M ⟨_, hx⟩ t = -(cVec M i.succ t * h₀ t) ∧ uOnH M (direction i) ⟨_, hx⟩ t = 0 := by
  obtain ⟨q0, -, -, q3, -, q5⟩ := inner_mul_mem_H hI
  obtain ⟨p0, p1, p2⟩ := c16_Yline_square_plane hm hs hTwo hg hd hn hsv hB hgood hR hI h0
  have hEE : EE M = ⊥ := by
    have := rank_EE_le M l hgood
    rw [hR] at this
    exact Submodule.finrank_eq_zero.mp (by omega)
  have hψ : psi M ⟨h₀, q0⟩ = 0 := p0
  have hu : uOnH M (direction i) ⟨h₀, q0⟩ = 0 := by
    have hmem : uOnH M (direction i) ⟨h₀, q0⟩ ∈ EE M := by
      fin_cases i
      · exact Submodule.mem_sup_left ⟨⟨⟨h₀, q0⟩, hψ⟩, rfl⟩
      · exact Submodule.mem_sup_right ⟨⟨⟨h₀, q0⟩, hψ⟩, rfl⟩
    rw [hEE] at hmem
    exact (Submodule.mem_bot F).mp hmem
  have hxx : aVec M i.succ * (aVec M i.succ * ((⟨h₀, q0⟩ : H M) : V)) ∈ H M := by
    fin_cases i
    · simpa [mul_assoc] using q3
    · simpa [mul_assoc] using q5
  have hψ2 : psi M ⟨_, hxx⟩ = 0 := by
    fin_cases i
    · have e : (⟨_, hxx⟩ : H M) = ⟨aVec M 1 * aVec M 1 * h₀, q3⟩ :=
        Subtype.ext (by simp [mul_assoc])
      rw [e]; exact p1
    · have e : (⟨_, hxx⟩ : H M) = ⟨aVec M 2 * aVec M 2 * h₀, q5⟩ :=
        Subtype.ext (by simp [mul_assoc])
      rw [e]; exact p2
  exact lift_square_Om hTwo i ⟨h₀, q0⟩ hx hxx hψ hu hψ2 ht

/-- (A2), third line, when the first error vanishes: if `uᵢ(x) = 0` then the second directional
error is `wᵢ(x) = −cᵢψ(x)`, and it lies in `K′`. -/
theorem w_of_u_zero (hs : Scaled M) (i : Fin 2) (x : H M) (hu : uOnH M (direction i) x = 0) :
    directionalW M (direction i) (Submodule.inclusion (f0N_le_HLambda M (direction i)) x) =
        -(cVec M i.succ * psi M x) ∧
      directionalW M (direction i) (Submodule.inclusion (f0N_le_HLambda M (direction i)) x) ∈
        Kprime M := by
  have hd := directional_d2 M hs (direction i)
    (Submodule.inclusion (f0N_le_HLambda M (direction i)) x)
  refine ⟨?_, (Submodule.mem_inf.mp hd.1).1.2⟩
  have hg := hd.2
  rw [R328.Gmap_apply] at hg
  have hU : (directionalF M (direction i)
      (Submodule.inclusion (f0N_le_HLambda M (direction i)) x)).1 = uOnH M (direction i) x := rfl
  have hW : (directionalF M (direction i)
      (Submodule.inclusion (f0N_le_HLambda M (direction i)) x)).2 =
      directionalW M (direction i) (Submodule.inclusion (f0N_le_HLambda M (direction i)) x) :=
    rfl
  rw [hU, hW, hu, mul_zero, zero_sub, cLam_direction'] at hg
  have hB : piBase M (direction i) (Submodule.inclusion (f0N_le_HLambda M (direction i)) x) =
      R328.piN M x := rfl
  rw [hB] at hg
  funext t
  have := congrFun hg t
  simp only [Pi.neg_apply, Pi.mul_apply, Pi.add_apply, Submodule.coe_inclusion] at this ⊢
  by_cases ht : t ∈ Om M
  · have e2 : psi M x t = R328.piN M x t + bVec M 0 t * (x : V) t := by
      change onSet (Om M) (R328.piN M x + bVec M 0 * (x : V)) t = _
      simp only [onSet_apply, ht, ite_true, Pi.add_apply, Pi.mul_apply]
    rw [e2]
    linear_combination -this
  · have hc := cVec_zero_off_Om M hs ht i.succ
    rw [hc] at this ⊢
    linear_combination -this

/-- (A23), first half, in the coordinate directions (§2.3, `ν = 1`, `u = 1`): the two first
errors `e₁ = u₁(a₁h₀)`, `e₂ = u₂(a₂h₀)` do not both vanish. Otherwise
`wᵢ(aᵢh₀) = cᵢ²h₀` (by (A22)) would put the two independent squares (`sq_minors_independent`)
into `U = K′ ∩ F^Ω`, against `dim U = 1`. -/
theorem c16_Yline_errors_not_both_zero (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0)
    (hg : g M = 0) (hd : d M = 1) (hn : n M = 7) (hsv : s M = 3) (hB : bE M = 3)
    {l : Fin 2 → F} (hgood : GoodDirection M l) (hR : rE M l = 0) (hu1 : uDim M = 1)
    {h₀ : V} (hI : h₀ ∈ Isp M) (h0 : h₀ ≠ 0)
    (hx : ∀ i : Fin 2, aVec M i.succ * h₀ ∈ H M) :
    ¬ (uOnH M (direction 0) ⟨_, hx 0⟩ = 0 ∧ uOnH M (direction 1) ⟨_, hx 1⟩ = 0) := by
  rintro ⟨z0, z1⟩
  have hsq (i : Fin 2) (hz : uOnH M (direction i) ⟨_, hx i⟩ = 0) :
      cVec M i.succ * cVec M i.succ * h₀ ∈ R328.Usp M := by
    obtain ⟨hw, hK⟩ := w_of_u_zero hs i ⟨_, hx i⟩ hz
    have hψ : psi M ⟨_, hx i⟩ = -(cVec M i.succ * h₀) := by
      funext t
      by_cases ht : t ∈ Om M
      · exact (c16_Yline_lift hm hs hTwo hg hd hn hsv hB hgood hR hI h0 i (hx i) ht).1
      · have h1 : psi M ⟨_, hx i⟩ t = 0 := by
          change onSet (Om M) _ t = 0
          simp [onSet_apply, ht]
        rw [h1]
        simp [cVec_zero_off_Om M hs ht]
    have he : directionalW M (direction i)
        (Submodule.inclusion (f0N_le_HLambda M (direction i)) ⟨_, hx i⟩) =
        cVec M i.succ * cVec M i.succ * h₀ := by
      rw [hw, hψ]; ring
    refine Submodule.mem_inf.mpr ⟨he ▸ hK, mem_KOn.mpr fun t ht => ?_⟩
    simp [cVec_zero_off_Om M hs ht]
  have : CharP F 2 := CharTwo.of_one_ne_zero_of_two_eq_zero one_ne_zero hTwo
  have hli := sq_minors_independent M hs (inner_mul_mem_H hI).1 h0
  have hle : Submodule.span F (Set.range ![cVec M 1 * cVec M 1 * h₀, cVec M 2 * cVec M 2 * h₀]) ≤
      R328.Usp M := by
    rw [Submodule.span_le]
    rintro _ ⟨j, rfl⟩
    fin_cases j
    · exact hsq 0 z0
    · exact hsq 1 z1
  have h2 := Submodule.finrank_mono hle
  rw [finrank_span_eq_card hli, Fintype.card_fin] at h2
  have : uDim M = finrank F (R328.Usp M) := rfl
  omega

end YLine

end YangBounds.Slope.Brent
open YangBounds.Slope.Brent in
#print axioms theta_grad_ker
open YangBounds.Slope.Brent in
#print axioms offdiag_zero
open YangBounds.Slope.Brent in
#print axioms witness_kernel_diag
open YangBounds.Slope.Brent in
#print axioms triangle_witness
open YangBounds.Slope.Brent in
#print axioms V0_le_midSet
open YangBounds.Slope.Brent in
#print axioms HP2_le_diag
open YangBounds.Slope.Brent in
#print axioms finrank_DH_add_HP2_le
open YangBounds.Slope.Brent in
#print axioms six_E_le
open YangBounds.Slope.Brent in
#print axioms c16_w0_R0_false_of_WP1
open YangBounds.Slope.Brent in
#print axioms c16_w0_R1_DE_eq_DH
open YangBounds.Slope.Brent in
#print axioms HP2_le_diag_add_three
open YangBounds.Slope.Brent in
#print axioms cong_point
open YangBounds.Slope.Brent in
#print axioms DH_le_DE_add_one
open YangBounds.Slope.Brent in
#print axioms Yline_square_plane_in_E
open YangBounds.Slope.Brent in
#print axioms c16_Yline_square_plane
open YangBounds.Slope.Brent in
#print axioms psi_lift
open YangBounds.Slope.Brent in
#print axioms lift_square_Om
open YangBounds.Slope.Brent in
#print axioms c16_Yline_lift
open YangBounds.Slope.Brent in
#print axioms w_of_u_zero
open YangBounds.Slope.Brent in
#print axioms c16_Yline_errors_not_both_zero
