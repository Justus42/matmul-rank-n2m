module

public import YangBounds.SlopeSixteenCharTwo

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

end YangBounds.Slope.Brent
