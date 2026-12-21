module

public import Mathlib

@[expose] public section

/-! # The spaces `X·P_i` of the moving frame and the Koszul bound

Außerhalb der Stufen, ungeprüft, kein Status.

Prose sources: `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §1 (the frame data `J`, `S = JP₁`,
`C = SP₁`, `H`), §2 (the kernel of `T ⊗ P₁ → J ⊗ P₂` consists of alternating matrices, rank
loss `dim H`), `erkundung/char2-allgemein/chatgpt-m15-frobenius-koszul.md` §1 (upper bound
`dim SP₁ ≤ 6m − 3ρ + n`) and `erkundung/a10-a12/opus-c12-eingaenge.md` A (E1, E2:
`J = HP₁ + Kg`, `S = HP₂ + gP₁`, `C = HP₃ + gP₂`).

The setting is abstract: `K` is a field, `A` a commutative `K`-algebra (in the applications
`A = F^r` with coordinatewise product, `F` the moving field) and `a : Fin 3 → A` the three
left columns. For a subspace `X ⊆ A`
* `mulP1 a X = a₀X + a₁X + a₂X` is `X·P₁` (evaluated),
* `HP a X i = X·P_i`, defined by `X·P₀ = X`, `X·P_{i+1} = (X·P_i)·P₁`,
* `Hsp a J = {h ∈ J : a_i h ∈ J for all i}` is the space `H` of the frame,
* `lin K a J : J³ → A`, `(j_i) ↦ Σ a_i j_i`, has range `J·P₁` and kernel `T` (`Tsp a J`),
* `eval2 K a J : J⁶ → A` is the formal degree-two evaluation `J ⊗ P₂ → J·P₂`
  (monomials `x₀², x₀x₁, x₀x₂, x₁², x₁x₂, x₂²`),
* `koszul a J : T³ → J⁶` is the multiplication `T ⊗ P₁ → J ⊗ P₂`.

Results: `range_lin`, `range_eval2`, `finrank_Tsp` (`dim T + dim JP₁ = 3 dim J`),
`eval2_koszul` (formal degree-two relations from `T`), `finrank_ker_koszul` (with `a₀ = 1` the
kernel of `koszul` has dimension `dim H`) and the bound

  `koszul_bound : dim JP₂ + 3 dim J ≤ 3 dim JP₁ + dim H`        (`a₀ = 1`).

With `S = JP₁` it reads `dim SP₁ ≤ 3 dim S − 3 dim J + dim H`, which is the upper bound of
`chatgpt-m15-frobenius-koszul.md` §1 before the DIM identities are inserted. -/

noncomputable section

namespace YangBounds.MovingFrame

open Module

universe u v

variable {K : Type u} [Field K] {A : Type v} [CommRing A] [Algebra K A]

section Spaces

variable (a : Fin 3 → A)

/-- `X·P₁ = a₀X + a₁X + a₂X`. -/
def mulP1 (X : Submodule K A) : Submodule K A :=
  ⨆ i, X.map (LinearMap.mulLeft K (a i))

/-- `X·P_i`. -/
def HP (X : Submodule K A) : ℕ → Submodule K A
  | 0 => X
  | i + 1 => mulP1 a (HP X i)

@[simp] theorem HP_zero (X : Submodule K A) : HP a X 0 = X := rfl

theorem HP_succ (X : Submodule K A) (i : ℕ) : HP a X (i + 1) = mulP1 a (HP a X i) := rfl

/-- The space `H = {h ∈ J : a_i h ∈ J}` of the frame. -/
def Hsp (J : Submodule K A) : Submodule K A :=
  J ⊓ ⨅ i, J.comap (LinearMap.mulLeft K (a i))

variable {a}

theorem mem_Hsp {J : Submodule K A} {h : A} : h ∈ Hsp a J ↔ h ∈ J ∧ ∀ i, a i * h ∈ J := by
  simp [Hsp, Submodule.mem_iInf]

theorem mul_mem_mulP1 {X : Submodule K A} {x : A} (hx : x ∈ X) (i : Fin 3) :
    a i * x ∈ mulP1 a X :=
  Submodule.mem_iSup_of_mem i ⟨x, hx, rfl⟩

theorem mulP1_le_iff {X Y : Submodule K A} :
    mulP1 a X ≤ Y ↔ ∀ i, ∀ x ∈ X, a i * x ∈ Y := by
  simp only [mulP1, iSup_le_iff, Submodule.map_le_iff_le_comap]
  exact forall_congr' fun i => ⟨fun h x hx => h hx, fun h x hx => h x hx⟩

theorem mulP1_mono {X Y : Submodule K A} (h : X ≤ Y) : mulP1 a X ≤ mulP1 a Y :=
  mulP1_le_iff.2 fun i _ hx => mul_mem_mulP1 (h hx) i

theorem mulP1_sup (X Y : Submodule K A) : mulP1 a (X ⊔ Y) = mulP1 a X ⊔ mulP1 a Y := by
  apply le_antisymm
  · refine mulP1_le_iff.2 fun i x hx => ?_
    obtain ⟨y, hy, z, hz, rfl⟩ := Submodule.mem_sup.1 hx
    rw [mul_add]
    exact Submodule.add_mem_sup (mul_mem_mulP1 hy i) (mul_mem_mulP1 hz i)
  · exact sup_le (mulP1_mono le_sup_left) (mulP1_mono le_sup_right)

theorem mulP1_bot : mulP1 a (⊥ : Submodule K A) = ⊥ := by
  simp [mulP1]

/-- With `a₀ = 1` we have `X ⊆ X·P₁`. -/
theorem le_mulP1 (h0 : a 0 = 1) (X : Submodule K A) : X ≤ mulP1 a X := by
  intro x hx
  simpa [h0] using mul_mem_mulP1 (a := a) hx 0

instance mulP1_finiteDimensional (X : Submodule K A) [FiniteDimensional K X] :
    FiniteDimensional K (mulP1 a X) := by
  unfold mulP1; infer_instance

instance HP_finiteDimensional (X : Submodule K A) [FiniteDimensional K X] (i : ℕ) :
    FiniteDimensional K (HP a X i) := by
  induction i with
  | zero => change FiniteDimensional K X; infer_instance
  | succ i ih => rw [HP_succ]; infer_instance

theorem HP_mono {X Y : Submodule K A} (h : X ≤ Y) (i : ℕ) : HP a X i ≤ HP a Y i := by
  induction i with
  | zero => exact h
  | succ i ih => exact mulP1_mono ih

theorem HP_sup (X Y : Submodule K A) (i : ℕ) : HP a (X ⊔ Y) i = HP a X i ⊔ HP a Y i := by
  induction i with
  | zero => rfl
  | succ i ih => rw [HP_succ, ih, mulP1_sup]; rfl

theorem HP_add (X : Submodule K A) (i j : ℕ) : HP a X (i + j) = HP a (HP a X i) j := by
  induction j with
  | zero => rfl
  | succ j ih => rw [← add_assoc, HP_succ, ih, HP_succ]

theorem HP_le_succ (h0 : a 0 = 1) (X : Submodule K A) (i : ℕ) : HP a X i ≤ HP a X (i + 1) :=
  le_mulP1 h0 _

theorem HP_monotone (h0 : a 0 = 1) (X : Submodule K A) : Monotone (HP a X) :=
  monotone_nat_of_le_succ (HP_le_succ h0 X)

theorem Hsp_le (J : Submodule K A) : Hsp a J ≤ J := inf_le_left

/-- `H·P₁ ⊆ J`. -/
theorem mulP1_Hsp_le (J : Submodule K A) : mulP1 a (Hsp a J) ≤ J :=
  mulP1_le_iff.2 fun i _ hx => (mem_Hsp.1 hx).2 i

/-- If `J = X·P₁` then `J·P_i = X·P_{i+1}`. -/
theorem HP_of_eq_mulP1 {X J : Submodule K A} (hJ : J = mulP1 a X) (i : ℕ) :
    HP a J i = HP a X (i + 1) := by
  rw [add_comm, HP_add]; simp [hJ, HP]

/-- `J = H·P₁ + Kg` gives `J·P_i = H·P_{i+1} + g·P_i` (the splitting used in E1 and E2). -/
theorem HP_split {X J : Submodule K A} (g : A) (hJ : J = mulP1 a X ⊔ K ∙ g) (i : ℕ) :
    HP a J i = HP a X (i + 1) ⊔ HP a (K ∙ g) i := by
  rw [hJ, HP_sup, ← HP_of_eq_mulP1 rfl]

end Spaces

section Finrank

variable {M : Type*} [AddCommGroup M] [Module K M] {N : Type*} [AddCommGroup N] [Module K N]

/-- Rank–nullity on a subspace: `dim f(p) + dim (p ∩ ker f) = dim p`. -/
theorem finrank_map_add_inf_ker (f : M →ₗ[K] N) (p : Submodule K M) [FiniteDimensional K p] :
    finrank K (p.map f) + finrank K ↥(p ⊓ LinearMap.ker f) = finrank K p := by
  have h := LinearMap.lift_rank_map_add_rank_inf_ker f p
  have : FiniteDimensional K ↥(p ⊓ LinearMap.ker f) := Submodule.finiteDimensional_of_le inf_le_left
  rw [← Module.finrank_eq_rank, ← Module.finrank_eq_rank, ← Module.finrank_eq_rank] at h
  simp only [Cardinal.lift_natCast] at h
  exact_mod_cast h

end Finrank

section PiU

variable {M : Type*} [AddCommGroup M] [Module K M]

/-- `W^n` as a subspace of `M^n`. -/
def piU (n : ℕ) (W : Submodule K M) : Submodule K (Fin n → M) := Submodule.pi Set.univ fun _ => W

theorem mem_piU {n : ℕ} {W : Submodule K M} {x : Fin n → M} : x ∈ piU n W ↔ ∀ i, x i ∈ W := by
  simp [piU, Submodule.mem_pi]

/-- `W^n ≃ (Fin n → W)`. -/
def piUEquiv (n : ℕ) (W : Submodule K M) : piU n W ≃ₗ[K] (Fin n → W) where
  toFun x i := ⟨x.1 i, mem_piU.1 x.2 i⟩
  invFun y := ⟨fun i => y i, mem_piU.2 fun i => (y i).2⟩
  map_add' x y := by ext; simp
  map_smul' c x := by ext; simp
  left_inv x := by ext; simp
  right_inv y := by ext; simp

instance (n : ℕ) (W : Submodule K M) [FiniteDimensional K W] : FiniteDimensional K (piU n W) :=
  LinearEquiv.finiteDimensional (piUEquiv n W).symm

theorem finrank_piU (n : ℕ) (W : Submodule K M) [FiniteDimensional K W] :
    finrank K (piU n W) = n * finrank K W := by
  rw [(piUEquiv n W).finrank_eq, Module.finrank_pi_fintype]
  simp

end PiU

section Linear

variable (K) in

/-- `(x_i) ↦ Σ a_i x_i`; on `J³` this is the evaluation `J ⊗ P₁ → J·P₁`. -/
def lin (a : Fin 3 → A) : (Fin 3 → A) →ₗ[K] A :=
  ∑ i, (LinearMap.mulLeft K (a i)).comp (LinearMap.proj i)

variable (a : Fin 3 → A) (J : Submodule K A)

/-- The linear formal relations `T = ker(J ⊗ P₁ → J·P₁)`, inside `J³ ⊆ A³`. -/
def Tsp : Submodule K (Fin 3 → A) := piU 3 J ⊓ LinearMap.ker (lin K a)

variable {a J}

theorem lin_apply (x : Fin 3 → A) : lin K a x = ∑ i, a i * x i := by
  simp [lin, LinearMap.sum_apply]

theorem mem_Tsp {x : Fin 3 → A} :
    x ∈ Tsp a J ↔ (∀ i, x i ∈ J) ∧ a 0 * x 0 + a 1 * x 1 + a 2 * x 2 = 0 := by
  simp [Tsp, mem_piU, lin_apply, Fin.sum_univ_three]

theorem map_lin : (piU 3 J).map (lin K a) = mulP1 a J := by
  apply le_antisymm
  · rintro _ ⟨x, hx, rfl⟩
    rw [lin_apply]
    exact Submodule.sum_mem _ fun i _ => mul_mem_mulP1 (mem_piU.1 hx i) i
  · refine mulP1_le_iff.2 fun i x hx => ⟨Pi.single i x, mem_piU.2 fun j => ?_, ?_⟩
    · by_cases h : j = i
      · subst h; simpa using hx
      · simp [h]
    · rw [lin_apply, Finset.sum_eq_single i]
      · simp
      · intro j _ hj; simp [hj]
      · simp

variable [FiniteDimensional K J]

instance : FiniteDimensional K (Tsp a J) := Submodule.finiteDimensional_of_le inf_le_left

/-- `dim T + dim J·P₁ = 3 dim J`. -/
theorem finrank_Tsp :
    finrank K (Tsp a J) + finrank K (mulP1 a J) = 3 * finrank K J := by
  have h := finrank_map_add_inf_ker (lin K a) (piU 3 J)
  rw [map_lin, finrank_piU] at h
  rw [Tsp]; omega

end Linear

section Quadratic

variable (K) (a : Fin 3 → A) (J : Submodule K A)

/-- The six quadratic monomials `x₀², x₀x₁, x₀x₂, x₁², x₁x₂, x₂²`, evaluated. -/
def w2 : Fin 6 → A :=
  ![a 0 * a 0, a 0 * a 1, a 0 * a 2, a 1 * a 1, a 1 * a 2, a 2 * a 2]

/-- `(x_k) ↦ Σ w_k x_k`; on `J⁶` this is the formal evaluation `J ⊗ P₂ → J·P₂`. -/
def eval2 : (Fin 6 → A) →ₗ[K] A :=
  ∑ k, (LinearMap.mulLeft K (w2 a k)).comp (LinearMap.proj k)

/-- The entry `t_{ij} = t j i` of a matrix `t` (column `j` is `t j`). -/
def ent (i j : Fin 3) : (Fin 3 → Fin 3 → A) →ₗ[K] A :=
  (LinearMap.proj (R := K) (φ := fun _ : Fin 3 => A) i).comp
    (LinearMap.proj (R := K) (φ := fun _ : Fin 3 => Fin 3 → A) j)

/-- The multiplication `T ⊗ P₁ → J ⊗ P₂`, `Σ_j t_j ⊗ x_j ↦ Σ_{i,j} t_{ij} x_i x_j`, on all
`3 × 3` matrices. -/
def koszul : (Fin 3 → Fin 3 → A) →ₗ[K] (Fin 6 → A) :=
  LinearMap.pi ![ent K 0 0, ent K 0 1 + ent K 1 0, ent K 0 2 + ent K 2 0, ent K 1 1,
    ent K 1 2 + ent K 2 1, ent K 2 2]

variable {K} in
/-- `T³`: matrices whose columns lie in `T`. -/
def T3 : Submodule K (Fin 3 → Fin 3 → A) := piU 3 (Tsp a J)

variable {K a J}

theorem eval2_apply (x : Fin 6 → A) : eval2 K a x = ∑ k, w2 a k * x k := by
  simp [eval2, LinearMap.sum_apply]

theorem map_eval2 : (piU 6 J).map (eval2 K a) = mulP1 a (mulP1 a J) := by
  apply le_antisymm
  · rintro _ ⟨x, hx, rfl⟩
    rw [eval2_apply]
    refine Submodule.sum_mem _ fun k _ => ?_
    have h : ∀ i j : Fin 3, ∀ y ∈ J, a i * a j * y ∈ mulP1 a (mulP1 a J) := by
      intro i j y hy
      rw [mul_assoc]; exact mul_mem_mulP1 (mul_mem_mulP1 hy j) i
    have hx' := mem_piU.1 hx
    fin_cases k
    · exact h 0 0 _ (hx' 0)
    · exact h 0 1 _ (hx' 1)
    · exact h 0 2 _ (hx' 2)
    · exact h 1 1 _ (hx' 3)
    · exact h 1 2 _ (hx' 4)
    · exact h 2 2 _ (hx' 5)
  · have key : ∀ k : Fin 6, ∀ y ∈ J, w2 a k * y ∈ (piU 6 J).map (eval2 K a) := by
      intro k y hy
      refine ⟨Pi.single k y, mem_piU.2 fun l => ?_, ?_⟩
      · by_cases h : l = k
        · subst h; simpa using hy
        · simp [h]
      · rw [eval2_apply, Finset.sum_eq_single k]
        · simp
        · intro l _ hl; simp [hl]
        · simp
    have hw : ∀ i j : Fin 3, ∃ k : Fin 6, w2 a k = a i * a j := by
      intro i j
      fin_cases i <;> fin_cases j
      · exact ⟨0, rfl⟩
      · exact ⟨1, rfl⟩
      · exact ⟨2, rfl⟩
      · exact ⟨1, mul_comm _ _⟩
      · exact ⟨3, rfl⟩
      · exact ⟨4, rfl⟩
      · exact ⟨2, mul_comm _ _⟩
      · exact ⟨4, mul_comm _ _⟩
      · exact ⟨5, rfl⟩
    refine mulP1_le_iff.2 fun i y hy => ?_
    rw [← map_lin] at hy
    obtain ⟨x, hx, rfl⟩ := hy
    rw [lin_apply, Finset.mul_sum]
    refine Submodule.sum_mem _ fun j _ => ?_
    obtain ⟨k, hk⟩ := hw i j
    rw [← mul_assoc, ← hk]
    exact key k _ (mem_piU.1 hx j)

theorem koszul_apply (t : Fin 3 → Fin 3 → A) :
    koszul K t = ![t 0 0, t 1 0 + t 0 1, t 2 0 + t 0 2, t 1 1, t 2 1 + t 1 2, t 2 2] := by
  funext k
  fin_cases k <;> simp [koszul, ent]

theorem mem_T3 {t : Fin 3 → Fin 3 → A} :
    t ∈ T3 a J ↔ ∀ j, (∀ i, t j i ∈ J) ∧ a 0 * t j 0 + a 1 * t j 1 + a 2 * t j 2 = 0 := by
  simp [T3, mem_piU, mem_Tsp]

/-- The image of `T ⊗ P₁` consists of formal degree-two relations of `J`. -/
theorem map_koszul_le : (T3 a J).map (koszul K) ≤ piU 6 J ⊓ LinearMap.ker (eval2 K a) := by
  rintro _ ⟨t, ht, rfl⟩
  have h := mem_T3.1 ht
  refine ⟨mem_piU.2 fun k => ?_, ?_⟩
  · rw [koszul_apply]
    fin_cases k
    · exact (h 0).1 0
    · exact J.add_mem ((h 1).1 0) ((h 0).1 1)
    · exact J.add_mem ((h 2).1 0) ((h 0).1 2)
    · exact (h 1).1 1
    · exact J.add_mem ((h 2).1 1) ((h 1).1 2)
    · exact (h 2).1 2
  · change eval2 K a (koszul K t) = 0
    rw [eval2_apply, koszul_apply]
    simp only [Fin.sum_univ_six, w2, Matrix.cons_val]
    linear_combination a 0 * (h 0).2 + a 1 * (h 1).2 + a 2 * (h 2).2

/-- With `a₀ = 1`, a kernel element of `T³ → J ⊗ P₂` is the alternating matrix of
`h = t₁₂ ∈ H`: `t₀₁ = a₂h`, `t₀₂ = −a₁h`. -/
theorem ker_koszul_shape (h0 : a 0 = 1) {t : Fin 3 → Fin 3 → A} (ht : t ∈ T3 a J)
    (hk : koszul K t = 0) :
    t 2 1 ∈ Hsp a J ∧ t = ![![0, -a 2 * t 2 1, a 1 * t 2 1], ![a 2 * t 2 1, 0, -t 2 1],
      ![-a 1 * t 2 1, t 2 1, 0]] := by
  have h := mem_T3.1 ht
  rw [koszul_apply] at hk
  have e : ∀ k, (![t 0 0, t 1 0 + t 0 1, t 2 0 + t 0 2, t 1 1, t 2 1 + t 1 2, t 2 2] : Fin 6 → A) k
      = 0 := fun k => congrFun hk k
  have e0 := e 0; have e1 := e 1; have e2 := e 2; have e3 := e 3; have e4 := e 4; have e5 := e 5
  simp only [Matrix.cons_val] at e0 e1 e2 e3 e4 e5
  have c1 := (h 1).2
  have c2 := (h 2).2
  rw [h0] at c1 c2
  have h01 : t 1 0 = a 2 * t 2 1 := by linear_combination c1 - a 2 * e4 - a 1 * e3
  have h02 : t 2 0 = -(a 1 * t 2 1) := by linear_combination c2 - a 2 * e5
  refine ⟨mem_Hsp.2 ⟨(h 2).1 1, fun i => ?_⟩, ?_⟩
  · fin_cases i
    · simpa [h0] using (h 2).1 1
    · have : a 1 * t 2 1 = -t 2 0 := by rw [h02]; ring
      simp only [Fin.mk_one]; rw [this]; exact J.neg_mem ((h 2).1 0)
    · have : a 2 * t 2 1 = t 1 0 := h01.symm
      show a 2 * t 2 1 ∈ J
      rw [this]; exact (h 1).1 0
  · funext j i
    fin_cases j <;> fin_cases i <;> simp
    · exact e0
    · linear_combination e1 - h01
    · linear_combination e2 - h02
    · exact h01
    · exact e3
    · linear_combination e4
    · exact h02
    · exact e5

/-- The alternating matrix of `h ∈ H`. -/
def altH (x : A) : Fin 3 → Fin 3 → A :=
  ![![0, -a 2 * x, a 1 * x], ![a 2 * x, 0, -x], ![-a 1 * x, x, 0]]

theorem altH_mem (h0 : a 0 = 1) {x : A} (hx : x ∈ Hsp a J) :
    altH (a := a) x ∈ T3 a J ⊓ LinearMap.ker (koszul K) := by
  obtain ⟨hJ, hH⟩ := mem_Hsp.1 hx
  refine ⟨mem_T3.2 fun j => ⟨fun i => ?_, ?_⟩, ?_⟩
  · fin_cases j <;> fin_cases i <;> simp [altH]
    all_goals first
      | exact hJ
      | exact hH _
  · rw [h0]; fin_cases j <;> simp [altH]; ring
  · change koszul K (altH (a := a) x) = 0
    rw [koszul_apply]; funext k; fin_cases k <;> simp [altH]

variable [FiniteDimensional K J]

instance : FiniteDimensional K (Hsp a J) := Submodule.finiteDimensional_of_le (Hsp_le J)

instance : FiniteDimensional K (T3 a J) := by unfold T3; infer_instance

instance : FiniteDimensional K ↥(T3 a J ⊓ LinearMap.ker (koszul K)) :=
  Submodule.finiteDimensional_of_le inf_le_left

/-- With `a₀ = 1` the kernel of `T ⊗ P₁ → J ⊗ P₂` has dimension `dim H`. -/
theorem finrank_ker_koszul (h0 : a 0 = 1) :
    finrank K ↥(T3 a J ⊓ LinearMap.ker (koszul K)) = finrank K (Hsp a J) := by
  let Z := T3 a J ⊓ LinearMap.ker (koszul K)
  let f : Z →ₗ[K] Hsp a J :=
    LinearMap.codRestrict (Hsp a J) ((ent K 1 2).comp Z.subtype)
      (fun t => (ker_koszul_shape h0 t.2.1 t.2.2).1)
  let g : Hsp a J →ₗ[K] Z :=
    LinearMap.codRestrict Z
      { toFun := fun x => altH (a := a) (x : A)
        map_add' := fun x y => by funext j i; fin_cases j <;> fin_cases i <;> simp [altH] <;> ring
        map_smul' := fun c x => by
          funext j i; fin_cases j <;> fin_cases i <;> simp [altH, Algebra.mul_smul_comm] }
      (fun x => altH_mem h0 x.2)
  have hf : Function.Injective f := by
    refine (injective_iff_map_eq_zero f).2 fun t ht => ?_
    have h21 : (t : Fin 3 → Fin 3 → A) 2 1 = 0 := by
      have := congrArg Subtype.val ht; simpa [f, ent] using this
    have := (ker_koszul_shape h0 t.2.1 t.2.2).2
    rw [h21] at this
    apply Subtype.ext
    rw [this]; funext j i; fin_cases j <;> fin_cases i <;> simp
  have hg : Function.Injective g := by
    refine (injective_iff_map_eq_zero g).2 fun x hx => ?_
    have := congrArg (fun z : Z => (z : Fin 3 → Fin 3 → A) 2 1) hx
    simp [g, altH] at this
    exact this
  exact le_antisymm (LinearMap.finrank_le_finrank_of_injective hf)
    (LinearMap.finrank_le_finrank_of_injective hg)

/-- `dim J·P₂ + dim ker(J ⊗ P₂ → J·P₂) = 6 dim J`. -/
theorem finrank_eval2 :
    finrank K (mulP1 a (mulP1 a J)) + finrank K ↥(piU 6 J ⊓ LinearMap.ker (eval2 K a)) =
      6 * finrank K J := by
  have h := finrank_map_add_inf_ker (eval2 K a) (piU 6 J)
  rwa [map_eval2, finrank_piU] at h

/-- **Koszul bound** (`a₀ = 1`): `dim J·P₂ + 3 dim J ≤ 3 dim J·P₁ + dim H`.
Equivalently `dim J·P₂ ≤ 6 dim J − 3 dim T + dim H`. -/
theorem koszul_bound (h0 : a 0 = 1) :
    finrank K (mulP1 a (mulP1 a J)) + 3 * finrank K J ≤
      3 * finrank K (mulP1 a J) + finrank K (Hsp a J) := by
  have h1 := finrank_Tsp (a := a) (J := J)
  have h2 := finrank_map_add_inf_ker (koszul K) (T3 a J)
  rw [finrank_ker_koszul h0, T3, finrank_piU] at h2
  have h3 := finrank_eval2 (a := a) (J := J)
  have h4 := Submodule.finrank_mono (map_koszul_le (a := a) (J := J))
  rw [T3] at h4
  omega

/-- The same bound, written with `T`: `dim J·P₂ + 3 dim T ≤ 6 dim J + dim H`. -/
theorem koszul_bound_T (h0 : a 0 = 1) :
    finrank K (mulP1 a (mulP1 a J)) + 3 * finrank K (Tsp a J) ≤
      6 * finrank K J + finrank K (Hsp a J) := by
  have h1 := finrank_Tsp (a := a) (J := J)
  have := koszul_bound (J := J) h0
  omega

end Quadratic

end YangBounds.MovingFrame
