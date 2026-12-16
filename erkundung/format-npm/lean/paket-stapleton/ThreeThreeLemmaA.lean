module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import Mathlib.LinearAlgebra.Dual.Lemmas
public import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
public import Mathlib.Algebra.Algebra.Pi
public import Mathlib.Data.Matrix.Mul

@[expose] public section

/-!
# ⟨3,3,m⟩ ≥ 6m + 2, stage 2, part A: Lemma A in an abstract form

Exploration package `erkundung/format-npm/lean/paket-stapleton/`, outside the project stages,
not checked, no status. Prose source: `erkundung/fable-333-plus-eins.md` §5.1 (Lemma A), read
together with `erkundung/antigravity-gegenlesung-333.md`, check point 3. Task:
`erkundung/format-npm/auftrag-opus-lean-333-etappe2.md`, part A.

The file imports only Mathlib. It is abstract: no bilinear algorithm occurs.

## Setting

* `K`, `F` fields with `[Algebra K F]` (later `F = K(z₁, z₂)`); `ι` a finite index set
  (later `Fin r`). `extL K F : K^ι → F^ι` is the coordinatewise scalar extension and
  `extend V = span_F (extL V)` is `V ⊗ F` inside `F^ι`.
* `q : X →ₗ[F] F^ι` with `q x₀ = 1` (later `q_x = a(x)/u`, so `𝒜 = range q`).
* `t, t'` are *of the same kind* (`Same q t t'`) if `q x t = q x t'` for every `x`;
  `ind q t` is the `0/1` indicator of the class of `t` (over any ring, in particular over `K`).
* `H : Submodule F F^ι` (later `im W_Fᵀ = 𝒦^⊥`) and `L ≤ H` with
  (inv) `q x * f ∈ L` for `f ∈ L` (Fable: `𝒜L = L`) and
  (max) every `f` with `q x * f ∈ H` for all `x` lies in `L`.
  For `L = (𝒜𝒦)^⊥` and `H = 𝒦^⊥` (max) and `L ≤ H` hold automatically (`orth_hyps`).

## Results

* `ind_invariant`: under (inv), `ind q t * f ∈ L` for `f ∈ L`. The indicator is a product of
  elements `q y` (one factor per coordinate of another kind), so no separating `x`, no Lagrange
  interpolation in one operator and no infinite field are needed.
* `lemma_A_split`: `L = {f | ∀ t, ind q t * f ∈ H}`;
  `lemma_A_iSup`: `L = ⨆ t, (H ⊓ F^{I_t})` with `F^{I_t} = {f | ind q t * f = f}`;
  `lemma_A_indep`: the coordinate spaces `F^{I_γ}` over the classes `γ` are independent, so the
  supremum is direct (`L = ⊕_γ (im W_Fᵀ ∩ F^{I_γ})`, Fable §5.1).
* `extend_splitSubK`: for `H = extend Hk` the space `{f | ∀ t, ind q t * f ∈ H}` is
  `extend {g | ∀ t, ind q t * g ∈ Hk}`, so `L` is defined over `K`.
* `lemma_A`: for a `K`-linear injective `Wt : E_K → K^ι` (later `W_Kᵀ`) with an `F`-linear
  extension `WF : E_F → F^ι` (later `W_Fᵀ`), i.e. `WF ∘ e = extL ∘ Wt` for a `K`-linear
  `e : E_K → E_F` whose image spans `E_F`, and `L ≤ range WF` with (inv), (max), there is a
  `K`-subspace `S₀ ≤ E_K` with `WF (span_F (e S₀)) = L` and `dim_K S₀ = dim_F L`.
  `lemma_A_orth` is the same with `L = (𝒜𝒦)^⊥` and `range WF = 𝒦^⊥`.

Auxiliary descent (`exists_decomp`, `mem_of_sum_mem_extend`, `finrank_extend`): every
`f ∈ F^ι` is `∑ b_j • extL h_j` with `K`-linearly independent `b_j ∈ F`; if such a sum lies in
`extend V`, every `h_j` lies in `V`; and `dim_F (extend V) = dim_K V`.
-/

namespace YangBounds
namespace ThreeThreeA

open Module

/-! ## Scalar extension of coordinate spaces -/

section Ext

variable (K F : Type*) [Field K] [Field F] [Algebra K F] {ι : Type*}

/-- Coordinatewise scalar extension `K^ι → F^ι`, `K`-linear. -/
def extL : (ι → K) →ₗ[K] (ι → F) where
  toFun g := fun t => algebraMap K F (g t)
  map_add' g h := by funext t; simp
  map_smul' c g := by funext t; simp [Algebra.smul_def]

variable {K F}

@[simp] theorem extL_apply (g : ι → K) (t : ι) : extL K F g t = algebraMap K F (g t) := rfl

theorem extL_mul (g h : ι → K) : extL K F (g * h) = extL K F g * extL K F h := by
  funext t; simp

/-- `V ⊗ F` inside `F^ι`: the `F`-span of the extended vectors of `V`. -/
def extend (V : Submodule K (ι → K)) : Submodule F (ι → F) :=
  Submodule.span F (extL K F '' (V : Set (ι → K)))

theorem extL_mem_extend {V : Submodule K (ι → K)} {g : ι → K} (hg : g ∈ V) :
    extL K F g ∈ extend V :=
  Submodule.subset_span ⟨g, hg, rfl⟩

variable [Fintype ι]

/-- Every `f ∈ F^ι` is `∑ j, b j • extL (h j)` with `K`-linearly independent `b j ∈ F`. -/
theorem exists_decomp (f : ι → F) :
    ∃ (n : ℕ) (b : Fin n → F) (h : Fin n → ι → K),
      LinearIndependent K b ∧ f = ∑ j, b j • extL K F (h j) := by
  set V : Submodule K F := Submodule.span K (Set.range f)
  have : FiniteDimensional K V := FiniteDimensional.span_of_finite K (Set.finite_range f)
  let B := Module.finBasis K V
  have hmem : ∀ t, f t ∈ V := fun t => Submodule.subset_span ⟨t, rfl⟩
  refine ⟨finrank K V, fun j => (B j : F), fun j t => B.repr ⟨f t, hmem t⟩ j, ?_, ?_⟩
  · exact B.linearIndependent.map' V.subtype (Submodule.ker_subtype V)
  · funext t
    have h1 := congrArg Subtype.val (B.sum_repr ⟨f t, hmem t⟩)
    simp only [Submodule.coe_sum, Submodule.coe_smul] at h1
    rw [Finset.sum_apply]
    conv_lhs => rw [← h1]
    refine Finset.sum_congr rfl fun j _ => ?_
    simp only [Pi.smul_apply, extL_apply, smul_eq_mul, Algebra.smul_def]
    ring

variable [DecidableEq ι]

/-- The `F`-linear extension of a `K`-linear functional on `K^ι`. -/
def dualExt (φ : Module.Dual K (ι → K)) : (ι → F) →ₗ[F] F where
  toFun g := ∑ s, algebraMap K F (φ fun j => if s = j then 1 else 0) * g s
  map_add' g h := by simp [mul_add, Finset.sum_add_distrib]
  map_smul' c g := by
    simp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply, Finset.mul_sum]
    exact Finset.sum_congr rfl fun _ _ => by ring

theorem dualExt_extL (φ : Module.Dual K (ι → K)) (g : ι → K) :
    dualExt φ (extL K F g) = algebraMap K F (φ g) := by
  rw [LinearMap.pi_apply_eq_sum_univ φ g, map_sum]
  simp only [dualExt, LinearMap.coe_mk, AddHom.coe_mk, extL_apply, smul_eq_mul, map_mul]
  exact Finset.sum_congr rfl fun _ _ => by ring

/-- Descent: if `∑ j, b j • extL (h j) ∈ extend V` with `K`-linearly independent `b`, then
every `h j` lies in `V`. -/
theorem mem_of_sum_mem_extend {V : Submodule K (ι → K)} {n : ℕ} {b : Fin n → F}
    {h : Fin n → ι → K} (hb : LinearIndependent K b)
    (hmem : ∑ j, b j • extL K F (h j) ∈ extend V) (j : Fin n) : h j ∈ V := by
  rw [← Subspace.dualAnnihilator_dualCoannihilator_eq (W := V), Submodule.mem_dualCoannihilator]
  intro φ hφ
  rw [Submodule.mem_dualAnnihilator] at hφ
  have hle : extend V ≤ LinearMap.ker (dualExt (F := F) φ) := by
    refine Submodule.span_le.2 ?_
    rintro _ ⟨g, hg, rfl⟩
    simp [dualExt_extL, hφ g hg]
  have h0 := hle hmem
  rw [LinearMap.mem_ker, map_sum] at h0
  simp only [map_smul, dualExt_extL, smul_eq_mul] at h0
  have h0' : ∑ i, φ (h i) • b i = 0 := by
    rw [← h0]
    exact Finset.sum_congr rfl fun i _ => by rw [Algebra.smul_def, mul_comm]
  exact Fintype.linearIndependent_iff.1 hb _ h0' j

theorem mem_of_extL_mem_extend {V : Submodule K (ι → K)} {g : ι → K}
    (hg : extL K F g ∈ extend V) : g ∈ V := by
  have hb : LinearIndependent K (fun _ : Fin 1 => (1 : F)) := by
    refine Fintype.linearIndependent_iff.2 fun c hc i => ?_
    rw [Fin.sum_univ_one, smul_eq_zero] at hc
    have hi : i = 0 := Subsingleton.elim _ _
    subst hi
    exact hc.resolve_right one_ne_zero
  exact mem_of_sum_mem_extend (h := fun _ => g) hb (by simpa using hg) 0

/-- `dim_F (V ⊗ F) = dim_K V`. -/
theorem finrank_extend (V : Submodule K (ι → K)) :
    finrank F (extend (F := F) V) = finrank K V := by
  let B := Module.finBasis K V
  let v : Fin (finrank K V) → ι → K := fun j => (B j : ι → K)
  have hv : LinearIndependent K v :=
    B.linearIndependent.map' V.subtype (Submodule.ker_subtype V)
  have hspan : extend (F := F) V = Submodule.span F (Set.range fun j => extL K F (v j)) := by
    refine le_antisymm (Submodule.span_le.2 ?_) (Submodule.span_le.2 ?_)
    · rintro _ ⟨g, hg, rfl⟩
      have h1 := congrArg Subtype.val (B.sum_repr ⟨g, hg⟩)
      simp only [Submodule.coe_sum, Submodule.coe_smul] at h1
      rw [← h1, map_sum]
      refine Submodule.sum_mem _ fun j _ => ?_
      rw [map_smul]
      exact Submodule.smul_of_tower_mem _ _ (Submodule.subset_span ⟨j, rfl⟩)
    · rintro _ ⟨j, rfl⟩
      exact Submodule.subset_span ⟨v j, (B j).2, rfl⟩
  have hind : LinearIndependent F fun j => extL K F (v j) := by
    refine Fintype.linearIndependent_iff.2 fun a ha => ?_
    obtain ⟨n, c, α, hc, rfl⟩ := exists_decomp (K := K) a
    have hrw : ∑ i, (∑ j, c j • extL K F (α j)) i • extL K F (v i) =
        ∑ j, c j • extL K F (∑ i, α j i • v i) := by
      funext t
      simp only [Finset.sum_apply, Pi.smul_apply, extL_apply, smul_eq_mul, map_sum, map_mul,
        Finset.sum_mul, Finset.mul_sum]
      rw [Finset.sum_comm]
      exact Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => by ring
    rw [hrw] at ha
    have hzero : ∀ j, ∑ i, α j i • v i = 0 := fun j => by
      have := mem_of_sum_mem_extend (V := ⊥) hc (by rw [ha]; exact Submodule.zero_mem _) j
      simpa using this
    have hα : ∀ j i, α j i = 0 := fun j => Fintype.linearIndependent_iff.1 hv _ (hzero j)
    intro i
    simp [hα]
  rw [hspan, finrank_span_eq_card hind, Fintype.card_fin]

end Ext

/-! ## Classes of coordinates of the same kind -/

section Classes

variable {F : Type*} [Field F] {ι : Type*} {X : Type*} [AddCommGroup X]
  [Module F X] (q : X →ₗ[F] (ι → F))

/-- `t` and `t'` are of the same kind: `q x t = q x t'` for every `x`. -/
def Same (t t' : ι) : Prop := ∀ x, q x t = q x t'

theorem same_refl (t : ι) : Same q t t := fun _ => rfl
theorem same_symm {t t' : ι} (h : Same q t t') : Same q t' t := fun x => (h x).symm
theorem same_trans {t t' t'' : ι} (h : Same q t t') (h' : Same q t' t'') : Same q t t'' :=
  fun x => (h x).trans (h' x)

/-- The relation `Same q` as a setoid. -/
def sameSetoid : Setoid ι where
  r := Same q
  iseqv := ⟨same_refl q, same_symm q, same_trans q⟩

open Classical in
/-- The `0/1` indicator of the class of `t`, over any ring `R`. -/
noncomputable def ind (R : Type*) [Zero R] [One R] (t : ι) : ι → R :=
  fun s => if Same q s t then 1 else 0

theorem ind_apply_of_same {R : Type*} [Zero R] [One R] {t s : ι} (h : Same q s t) :
    ind q R t s = 1 := by
  classical
  simp [ind, h]

theorem ind_apply_of_not_same {R : Type*} [Zero R] [One R] {t s : ι} (h : ¬ Same q s t) :
    ind q R t s = 0 := by
  classical
  simp [ind, h]

theorem ind_mul_ind (R : Type*) [MulZeroOneClass R] (t : ι) :
    ind q R t * ind q R t = ind q R t := by
  funext s
  by_cases h : Same q s t
  · simp [ind_apply_of_same q h]
  · simp [ind_apply_of_not_same q h]

theorem extL_ind (K : Type*) [Field K] [Algebra K F] (t : ι) :
    extL K F (ind q K t) = ind q F t := by
  funext s
  by_cases h : Same q s t
  · simp [ind_apply_of_same q h]
  · simp [ind_apply_of_not_same q h]

/-- `q x * (ind t * f) = q x t • (ind t * f)`: on the class of `t`, `q x` is constant. -/
theorem q_mul_ind_mul (x : X) (t : ι) (f : ι → F) :
    q x * (ind q F t * f) = q x t • (ind q F t * f) := by
  funext s
  by_cases h : Same q s t
  · simp [ind_apply_of_same q h, h x]
  · simp [ind_apply_of_not_same q h]

open Classical in
/-- The classes cover: `∑_γ ind (γ.out) * f = f`, summed over the classes `γ`. -/
theorem sum_ind_mul [Fintype ι] (f : ι → F) :
    ∑ γ : Quotient (sameSetoid q), ind q F γ.out * f = f := by
  funext s
  rw [Finset.sum_apply]
  have hγ : ∀ γ : Quotient (sameSetoid q),
      (ind q F γ.out * f) s = if (⟦s⟧ : Quotient (sameSetoid q)) = γ then f s else 0 := by
    intro γ
    have hiff : Same q s γ.out ↔ (⟦s⟧ : Quotient (sameSetoid q)) = γ := by
      conv_rhs => rw [← Quotient.out_eq γ]
      exact ⟨fun h => Quotient.sound h, fun h => Quotient.exact h⟩
    by_cases h : Same q s γ.out
    · simp [ind_apply_of_same q h, hiff.1 h]
    · simp [ind_apply_of_not_same q h, mt hiff.2 h]
  simp only [hγ, Finset.sum_ite_eq, Finset.mem_univ, ite_true]

/-! ### The class indicators preserve an invariant subspace -/

variable (L : Submodule F (ι → F))

/-- Multiplication by `g` maps `L` into `L`. -/
def Invariant (g : ι → F) : Prop := ∀ f ∈ L, g * f ∈ L

theorem invariant_one : Invariant L 1 := fun f hf => by simpa using hf

theorem invariant_mul {g g' : ι → F} (hg : Invariant L g) (hg' : Invariant L g') :
    Invariant L (g * g') := fun f hf => by rw [mul_assoc]; exact hg _ (hg' f hf)

variable {q}

/-- Under `q x · L ⊆ L` for all `x` (Fable: `𝒜L = L`), multiplication by the indicator of every
class preserves `L`. The indicator of the class of `t` is the product over the coordinates `s`
of another kind of `q y_s` with `y_s = (q x_s t - q x_s s)⁻¹ • (x_s - q x_s s • x₀)`, where
`x_s` separates `s` from `t`. -/
theorem ind_invariant [Fintype ι] {x₀ : X} (hq0 : q x₀ = 1)
    (hinv : ∀ x, ∀ f ∈ L, q x * f ∈ L) (t : ι) :
    Invariant L (ind q F t) := by
  classical
  have hsep : ∀ s, ¬ Same q s t → ∃ x, q x s ≠ q x t := fun s hs => by
    simpa [Same] using hs
  choose! xs hxs using hsep
  let y : ι → X := fun s => (q (xs s) t - q (xs s) s)⁻¹ • (xs s - q (xs s) s • x₀)
  have hy : ∀ s u, q (y s) u = (q (xs s) t - q (xs s) s)⁻¹ * (q (xs s) u - q (xs s) s) := by
    intro s u
    simp [y, hq0]
  have hprod : ind q F t = ∏ s ∈ Finset.univ.filter (fun s => ¬ Same q s t), q (y s) := by
    funext u
    rw [Finset.prod_apply]
    by_cases hu : Same q u t
    · rw [ind_apply_of_same q hu]
      refine (Finset.prod_eq_one fun s hs => ?_).symm
      have hs' : q (xs s) t - q (xs s) s ≠ 0 :=
        sub_ne_zero.2 (hxs s (Finset.mem_filter.1 hs).2).symm
      rw [hy, hu (xs s)]
      exact inv_mul_cancel₀ hs'
    · rw [ind_apply_of_not_same q hu]
      refine (Finset.prod_eq_zero (Finset.mem_filter.2 ⟨Finset.mem_univ u, hu⟩) ?_).symm
      rw [hy, sub_self, mul_zero]
  rw [hprod]
  exact Finset.prod_induction _ (Invariant L) (fun _ _ => invariant_mul L)
    (invariant_one L) fun s _ => hinv (y s)

/-! ### The decomposition `L = ⊕_γ (H ∩ F^{I_γ})` -/

variable (q)

/-- `{f | ∀ t, ind t * f ∈ H}`: the vectors whose restriction to every class lies in `H`. -/
def splitSub (H : Submodule F (ι → F)) : Submodule F (ι → F) where
  carrier := {f | ∀ t, ind q F t * f ∈ H}
  zero_mem' := fun t => by simp
  add_mem' := fun ha hb t => by rw [mul_add]; exact H.add_mem (ha t) (hb t)
  smul_mem' := fun c f hf t => by rw [mul_smul_comm]; exact H.smul_mem c (hf t)

/-- `F^{I_t}`: the vectors supported on the class of `t`. -/
def supp (t : ι) : Submodule F (ι → F) where
  carrier := {f | ind q F t * f = f}
  zero_mem' := by simp
  add_mem' := fun ha hb => by simp only [Set.mem_ofPred_eq] at *; rw [mul_add, ha, hb]
  smul_mem' := fun c f hf => by simp only [Set.mem_ofPred_eq] at *; rw [mul_smul_comm, hf]

variable {q}

/-- A vector of `H` supported on one class lies in `L` (by (max)). -/
theorem mem_of_supp {H : Submodule F (ι → F)} (hmax : ∀ f, (∀ x, q x * f ∈ H) → f ∈ L)
    {t : ι} {g : ι → F} (hgH : g ∈ H) (hg : g ∈ supp q t) : g ∈ L := by
  refine hmax g fun x => ?_
  have hg' : ind q F t * g = g := hg
  rw [← hg', q_mul_ind_mul]
  exact H.smul_mem _ (by rw [hg']; exact hgH)

/-- **Lemma A, decomposition.** If `L ≤ H`, `q x · L ⊆ L` for every `x`, and every `f` with
`q x · f ∈ H` for all `x` lies in `L`, then `L = {f | ∀ t, ind t * f ∈ H}`. -/
theorem lemma_A_split [Fintype ι] [DecidableEq ι] {x₀ : X} (hq0 : q x₀ = 1)
    {H : Submodule F (ι → F)} (hLH : L ≤ H) (hinv : ∀ x, ∀ f ∈ L, q x * f ∈ L)
    (hmax : ∀ f, (∀ x, q x * f ∈ H) → f ∈ L) : L = splitSub q H := by
  refine le_antisymm (fun f hf t => hLH (ind_invariant L hq0 hinv t f hf)) fun f hf => ?_
  rw [← sum_ind_mul q f]
  refine L.sum_mem fun γ _ => mem_of_supp L hmax (t := γ.out) (hf γ.out) ?_
  show ind q F γ.out * (ind q F γ.out * f) = ind q F γ.out * f
  rw [← mul_assoc, ind_mul_ind]

/-- **Lemma A, decomposition as a supremum:** `L = ⨆ t, (H ⊓ F^{I_t})`. -/
theorem lemma_A_iSup [Fintype ι] [DecidableEq ι] {x₀ : X} (hq0 : q x₀ = 1)
    {H : Submodule F (ι → F)} (hLH : L ≤ H) (hinv : ∀ x, ∀ f ∈ L, q x * f ∈ L)
    (hmax : ∀ f, (∀ x, q x * f ∈ H) → f ∈ L) : L = ⨆ t, (H ⊓ supp q t) := by
  refine le_antisymm (fun f hf => ?_) (iSup_le fun t g hg => mem_of_supp L hmax hg.1 hg.2)
  rw [← sum_ind_mul q f]
  refine Submodule.sum_mem _ fun γ _ => Submodule.mem_iSup_of_mem γ.out ⟨?_, ?_⟩
  · exact hLH (ind_invariant L hq0 hinv γ.out f hf)
  · show ind q F γ.out * (ind q F γ.out * f) = ind q F γ.out * f
    rw [← mul_assoc, ind_mul_ind]

variable (q) in
/-- The coordinate spaces `F^{I_γ}` of the classes `γ` are independent, so the supremum in
`lemma_A_iSup` is direct. -/
theorem lemma_A_indep :
    iSupIndep fun γ : Quotient (sameSetoid q) => supp q γ.out := by
  classical
  refine iSupIndep_def.2 fun γ => Submodule.disjoint_def.2 fun f hf hf' => ?_
  have hf1 : ind q F γ.out * f = f := hf
  -- every vector in the supremum of the other classes vanishes on the class of `γ.out`
  have hzero : ∀ g ∈ ⨆ (δ) (_ : δ ≠ γ), supp q δ.out, ind q F γ.out * g = 0 := by
    intro g hg
    refine Submodule.iSup_induction (motive := fun g => ind q F γ.out * g = 0) _ hg ?_
      (by simp) fun a b ha hb => by rw [mul_add, ha, hb, add_zero]
    intro δ g hg
    refine Submodule.iSup_induction (motive := fun g => ind q F γ.out * g = 0) _ hg ?_
      (by simp) fun a b ha hb => by rw [mul_add, ha, hb, add_zero]
    intro hδ g hg
    have hg1 : ind q F δ.out * g = g := hg
    funext s
    have hgs := congrFun hg1 s
    simp only [Pi.mul_apply, Pi.zero_apply] at hgs ⊢
    by_cases hsγ : Same q s γ.out
    · have hsδ : ¬ Same q s δ.out := by
        intro hsδ
        apply hδ
        rw [← Quotient.out_eq δ, ← Quotient.out_eq γ]
        exact Quotient.sound (same_trans q (same_symm q hsδ) hsγ)
      rw [ind_apply_of_not_same q hsδ, zero_mul] at hgs
      rw [← hgs, mul_zero]
    · rw [ind_apply_of_not_same q hsγ, zero_mul]
  rw [← hf1]
  exact hzero f hf'

/-- `L = (𝒜𝒦)^⊥` and `H = 𝒦^⊥` satisfy `L ≤ H` and (max). -/
theorem orth_hyps [Fintype ι] {x₀ : X} (hq0 : q x₀ = 1) {H : Submodule F (ι → F)}
    (𝒦 : Submodule F (ι → F))
    (hH : ∀ f, f ∈ H ↔ ∀ κ ∈ 𝒦, f ⬝ᵥ κ = 0)
    (hL : ∀ f, f ∈ L ↔ ∀ x, ∀ κ ∈ 𝒦, f ⬝ᵥ (q x * κ) = 0) :
    L ≤ H ∧ ∀ f, (∀ x, q x * f ∈ H) → f ∈ L := by
  have hcomm : ∀ (x : X) (f κ : ι → F), f ⬝ᵥ (q x * κ) = (q x * f) ⬝ᵥ κ := by
    intro x f κ
    simp only [dotProduct, Pi.mul_apply]
    exact Finset.sum_congr rfl fun _ _ => by ring
  refine ⟨fun f hf => (hH f).2 fun κ hκ => ?_, fun f hf => (hL f).2 fun x κ hκ => ?_⟩
  · have := (hL f).1 hf x₀ κ hκ
    rwa [hq0, one_mul] at this
  · rw [hcomm]
    exact (hH _).1 (hf x) κ hκ

/-- `(𝒜𝒦)^⊥` written with the product of submodules: `f ⊥ range q * 𝒦` iff
`f ⊥ q x * κ` for every `x` and every `κ ∈ 𝒦`. -/
theorem orth_mul_iff [Fintype ι] (𝒦 : Submodule F (ι → F)) (f : ι → F) :
    (∀ c ∈ LinearMap.range q * 𝒦, f ⬝ᵥ c = 0) ↔ ∀ x, ∀ κ ∈ 𝒦, f ⬝ᵥ (q x * κ) = 0 := by
  refine ⟨fun h x κ hκ => h _ (Submodule.mul_mem_mul (LinearMap.mem_range_self q x) hκ),
    fun h c hc => ?_⟩
  refine Submodule.mul_induction_on hc ?_ fun a b ha hb => by rw [dotProduct_add, ha, hb, add_zero]
  rintro _ ⟨x, rfl⟩ κ hκ
  exact h x κ hκ

end Classes

/-! ## Rationality over `K` -/

section Rational

variable {K F : Type*} [Field K] [Field F] [Algebra K F] {ι : Type*} [Fintype ι] [DecidableEq ι]
  {X : Type*} [AddCommGroup X] [Module F X] (q : X →ₗ[F] (ι → F))

/-- The `K`-version of `splitSub`: `{g ∈ K^ι | ∀ t, ind t * g ∈ Hk}`. -/
def splitSubK (Hk : Submodule K (ι → K)) : Submodule K (ι → K) where
  carrier := {g | ∀ t, ind q K t * g ∈ Hk}
  zero_mem' := fun t => by simp
  add_mem' := fun ha hb t => by rw [mul_add]; exact Hk.add_mem (ha t) (hb t)
  smul_mem' := fun c f hf t => by rw [mul_smul_comm]; exact Hk.smul_mem c (hf t)

/-- `splitSub` commutes with scalar extension: for `H = Hk ⊗ F`,
`{f | ∀ t, ind t * f ∈ H} = {g | ∀ t, ind t * g ∈ Hk} ⊗ F`. -/
theorem extend_splitSubK (Hk : Submodule K (ι → K)) :
    extend (F := F) (splitSubK q Hk) = splitSub q (extend Hk) := by
  refine le_antisymm (Submodule.span_le.2 ?_) fun f hf => ?_
  · rintro _ ⟨g, hg, rfl⟩ t
    show ind q F t * extL K F g ∈ extend Hk
    rw [← extL_ind q K, ← extL_mul]
    exact extL_mem_extend (hg t)
  · obtain ⟨n, b, h, hb, rfl⟩ := exists_decomp (K := K) f
    have hh : ∀ j, h j ∈ splitSubK q Hk := fun j t => by
      refine mem_of_sum_mem_extend (h := fun j => ind q K t * h j) hb ?_ j
      have := hf t
      rw [Finset.mul_sum] at this
      convert this using 2 with i
      rw [extL_mul, extL_ind, mul_smul_comm]
    exact Submodule.sum_mem _ fun j _ => Submodule.smul_mem _ _ (extL_mem_extend (hh j))

variable {EK EF : Type*} [AddCommGroup EK] [Module K EK] [AddCommGroup EF] [Module F EF]
  [Module K EF]

omit [Fintype ι] [DecidableEq ι] in
/-- If `WF ∘ e = extL ∘ Wt` and `e(E_K)` spans `E_F`, then `range WF = range Wt ⊗ F`. -/
theorem range_eq_extend {e : EK →ₗ[K] EF} {Wt : EK →ₗ[K] (ι → K)} {WF : EF →ₗ[F] (ι → F)}
    (hW : ∀ φ, WF (e φ) = extL K F (Wt φ)) (he : Submodule.span F (Set.range e) = ⊤) :
    LinearMap.range WF = extend (LinearMap.range Wt) := by
  rw [LinearMap.range_eq_map, ← he, Submodule.map_span, extend]
  congr 1
  ext f
  simp [hW]

omit [Fintype ι] [DecidableEq ι] in
/-- `WF (span_F (e S)) = (Wt S) ⊗ F`. -/
theorem map_span_e {e : EK →ₗ[K] EF} {Wt : EK →ₗ[K] (ι → K)} {WF : EF →ₗ[F] (ι → F)}
    (hW : ∀ φ, WF (e φ) = extL K F (Wt φ)) (S : Submodule K EK) :
    (Submodule.span F (e '' (S : Set EK))).map WF = extend (S.map Wt) := by
  rw [Submodule.map_span, extend, Submodule.map_coe, Set.image_image, Set.image_image]
  congr 2
  funext φ
  exact hW φ

variable {L : Submodule F (ι → F)}

/-- **Lemma A** (Fable §5.1, abstract form). `Wt : E_K → K^ι` is `K`-linear and injective
(later `W_Kᵀ`), `WF : E_F → F^ι` its `F`-linear extension along `e : E_K → E_F`
(later `W_Fᵀ`). `q : X → F^ι` is `F`-linear with `q x₀ = 1`. Let `L ≤ range WF` with
`q x · L ⊆ L` for every `x`, and such that every `f` with `q x · f ∈ range WF` for all `x` lies
in `L`. Then there is a `K`-subspace `S₀ ≤ E_K` with `WF (S₀ ⊗ F) = L` and `dim_K S₀ = dim_F L`.
The field `F` may be finite; no separating element is used. -/
theorem lemma_A {e : EK →ₗ[K] EF} {Wt : EK →ₗ[K] (ι → K)} {WF : EF →ₗ[F] (ι → F)}
    (hW : ∀ φ, WF (e φ) = extL K F (Wt φ)) (he : Submodule.span F (Set.range e) = ⊤)
    (hinj : Function.Injective Wt) {x₀ : X} (hq0 : q x₀ = 1)
    (hLH : L ≤ LinearMap.range WF) (hinv : ∀ x, ∀ f ∈ L, q x * f ∈ L)
    (hmax : ∀ f, (∀ x, q x * f ∈ LinearMap.range WF) → f ∈ L) :
    ∃ S₀ : Submodule K EK,
      (Submodule.span F (e '' (S₀ : Set EK))).map WF = L ∧ finrank K S₀ = finrank F L := by
  have hH := range_eq_extend hW he
  have hL : L = extend (splitSubK q (LinearMap.range Wt)) := by
    rw [extend_splitSubK, ← hH]
    exact lemma_A_split L hq0 hLH hinv hmax
  set Lk := splitSubK q (LinearMap.range Wt)
  have hLk : Lk ≤ LinearMap.range Wt := fun g hg => by
    have h1 : extL K F g ∈ L := hL ▸ extL_mem_extend hg
    have h2 := hLH h1
    rw [hH] at h2
    exact mem_of_extL_mem_extend h2
  refine ⟨Lk.comap Wt, ?_, ?_⟩
  · rw [map_span_e hW, Submodule.map_comap_eq, inf_eq_right.2 hLk, hL]
  · rw [hL, finrank_extend]
    have he' := Submodule.equivMapOfInjective Wt hinj (Lk.comap Wt)
    rw [he'.finrank_eq, Submodule.map_comap_eq, inf_eq_right.2 hLk]

/-- **Lemma A** with `L = (𝒜𝒦)^⊥` and `range WF = 𝒦^⊥` (Fable's objects; `𝒜 = range q`):
if `q x · L ⊆ L` for every `x`, there is `S₀ ≤ E_K` with `WF (S₀ ⊗ F) = L` and
`dim_K S₀ = dim_F L`. -/
theorem lemma_A_orth {e : EK →ₗ[K] EF} {Wt : EK →ₗ[K] (ι → K)} {WF : EF →ₗ[F] (ι → F)}
    (hW : ∀ φ, WF (e φ) = extL K F (Wt φ)) (he : Submodule.span F (Set.range e) = ⊤)
    (hinj : Function.Injective Wt) {x₀ : X} (hq0 : q x₀ = 1) (𝒦 : Submodule F (ι → F))
    (hK : ∀ f, f ∈ LinearMap.range WF ↔ ∀ κ ∈ 𝒦, f ⬝ᵥ κ = 0)
    (hLdef : ∀ f, f ∈ L ↔ ∀ c ∈ LinearMap.range q * 𝒦, f ⬝ᵥ c = 0)
    (hinv : ∀ x, ∀ f ∈ L, q x * f ∈ L) :
    ∃ S₀ : Submodule K EK,
      (Submodule.span F (e '' (S₀ : Set EK))).map WF = L ∧ finrank K S₀ = finrank F L := by
  have hL' : ∀ f, f ∈ L ↔ ∀ x, ∀ κ ∈ 𝒦, f ⬝ᵥ (q x * κ) = 0 := fun f => by
    rw [hLdef, orth_mul_iff]
  obtain ⟨hLH, hmax⟩ := orth_hyps L hq0 𝒦 hK hL'
  exact lemma_A q hW he hinj hq0 hLH hinv hmax

end Rational

end ThreeThreeA
end YangBounds
