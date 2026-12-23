module

public import Mathlib

@[expose] public section

/-! # The image rank bound `4j − 4` over the Fano plane (step 4, standalone)

Prose source: `erkundung/char2-allgemein/chatgpt-m19-bildrang-kurzbeweis.md` (§§1–3), on top of
`erkundung/char2-allgemein/chatgpt-m19-f2-kopplungspreis-abschluss.md`, §3.

This file is a finite statement over `F₂ = ZMod 2` and does not depend on any algorithm.

Setting. `V3 = F₂³`. A binary vector quadric `Q` is seen through its value table `U ↦ Q(U)`
(`ev` turns six coefficient vectors into a value table; `ev_zero`, `ev_parity` give the two
properties used below). For a family `v : Fin j → V3 → V3` of value tables with an assignment
`p : Fin j → Option V3` (`some P`: a local quadric with parallelism error only at `P`;
`none`: the wall quadric `Q_*`, up to gauge) the hypotheses `LocalImage v p` are:
* `v i 0 = 0` and the parity `∑_U v i U = 0` (true for every quadric, `ev_zero`, `ev_parity`);
* local: `P ≠ 0` and `U × v i U = 0` for `U ≠ P`;
* wall: `v i U = (1 + λ·U) U` for some `λ`, i.e. `Q_*` plus a gauge `X ℓ(X)`;
* at each point `P` the errors `P × v i P` of the quadrics assigned to `P` are independent;
* at most one wall quadric.

For a nonzero normal `N`, the admissible space on the line `N^⊥` is
`E N = {η | ∃ λ, ∀ U ⊥ N, ∑ η_i v_i(U) = (λ·U) U}`, i.e. `Q_η = X ℓ(X)` on the line, checked at
the points of the line. (On a two-dimensional `F₂`-space a binary quadric is determined by its
values at the three nonzero points, so this is the formal identity of the prose.)

Main theorem `image_rank_le`: if the mixed cross-cubic coefficients `∑_U U × v i U` span `F₂³`,
then `∑_{N ≠ 0} dim E N ≤ 4j − 4`.

The proof follows the prose: (A) on `N^⊥` the quadrics whose point lies on the line are forced
to `0`, and the line sum `σ_N` of (2) must vanish (`finrank_E_add`); (B) every local quadric is
available on four lines, the wall quadric on seven; (C) with a wall all seven lines are active,
without a wall the two-line identity (5)/(6) and the pair-sum lemma give at least four active
lines. -/

noncomputable section

namespace YangBounds.Slope.Binary.Fano

open Module

/-- The space `F₂³`. -/
abbrev V3 := Fin 3 → ZMod 2

/-- The dot product on `F₂³`. -/
def dot (u v : V3) : ZMod 2 := u 0 * v 0 + u 1 * v 1 + u 2 * v 2

/-- The cross product on `F₂³` (signs are irrelevant in characteristic 2). -/
def cross (u v : V3) : V3 :=
  ![u 1 * v 2 + u 2 * v 1, u 2 * v 0 + u 0 * v 2, u 0 * v 1 + u 1 * v 0]

/-- A coordinate vector `e_k` with `U k = 1` (or `0` for `U = 0`). -/
def pick (U : V3) : V3 :=
  if U 0 = 1 then ![1, 0, 0] else if U 1 = 1 then ![0, 1, 0] else if U 2 = 1 then ![0, 0, 1]
  else 0

/-- The coefficient of a value parallel to `U`: `coef U (c • U) = c` for `U ≠ 0`. -/
def coef (U v : V3) : ZMod 2 := dot (pick U) v

/-- The points of the line `N^⊥`, together with `0`. -/
def line (N : V3) : Finset V3 := Finset.univ.filter fun U => dot N U = 0

/-! ## Finite facts over `F₂³` -/

theorem forall_V3 {P : V3 → Prop} : (∀ x, P x) ↔ ∀ a b c : ZMod 2, P ![a, b, c] := by
  constructor
  · intro h a b c
    exact h _
  · intro h x
    have : x = ![x 0, x 1, x 2] := by
      ext i
      fin_cases i <;> rfl
    rw [this]
    exact h _ _ _

theorem exists_V3 {P : V3 → Prop} : (∃ x, P x) ↔ ∃ a b c : ZMod 2, P ![a, b, c] := by
  constructor
  · rintro ⟨x, hx⟩
    have : x = ![x 0, x 1, x 2] := by
      ext i
      fin_cases i <;> rfl
    exact ⟨x 0, x 1, x 2, this ▸ hx⟩
  · rintro ⟨a, b, c, h⟩
    exact ⟨_, h⟩

theorem add_self_V3 : ∀ x : V3, x + x = 0 := by
  simp only [forall_V3]
  decide

theorem neg_V3 : ∀ x : V3, -x = x := by
  simp only [forall_V3]
  decide

theorem eq_zero_of_ne_one : ∀ x : ZMod 2, x ≠ 1 → x = 0 := by
  decide

theorem eq_one_of_ne_zero : ∀ x : ZMod 2, x ≠ 0 → x = 1 := by
  decide

theorem coef_smul_self : ∀ lam U : V3, coef U (dot lam U • U) = dot lam U := by
  simp only [forall_V3]
  decide

theorem par_coef : ∀ U w : V3, U ≠ 0 → cross U w = 0 → w = coef U w • U := by
  simp only [forall_V3]
  decide

theorem cross_smul_self : ∀ U : V3, ∀ c : ZMod 2, cross U (c • U) = 0 := by
  simp only [forall_V3]
  decide

theorem coef_zero : ∀ w : V3, coef 0 w = 0 := by
  simp only [forall_V3]
  decide

/-- The values of a linear form on a line through `0` add up to `0`. -/
theorem line_sum_dot : ∀ N lam : V3, ∑ U ∈ line N, dot lam U = 0 := by
  simp only [forall_V3]
  decide

/-- For the wall quadric the line sum of (2) is `1` on every line. -/
theorem line_sum_wall : ∀ N lam : V3, N ≠ 0 →
    ∑ U ∈ line N, coef U ((1 + dot lam U) • U) = 1 := by
  simp only [forall_V3]
  decide

theorem card_dot_one : ∀ P : V3, P ≠ 0 →
    ∑ N ∈ Finset.univ.filter (fun N : V3 => N ≠ 0), (if dot N P = 1 then 1 else 0 : ℕ) = 4 := by
  simp only [forall_V3]
  decide

theorem card_nonzero : (Finset.univ.filter (fun N : V3 => N ≠ 0)).card = 7 := by
  decide

theorem indicator_line : ∀ x : ZMod 2, (if x = 0 then (1 : ZMod 2) else 0) = 1 + x := by
  decide

theorem basis_zero : ∀ w : V3,
    dot w ![1, 0, 0] = 0 → dot w ![0, 1, 0] = 0 → dot w ![0, 0, 1] = 0 → w = 0 := by
  simp only [forall_V3]
  decide

/-- **Pair-sum lemma.** The pair sums of at most three vectors lie in a plane. -/
theorem pair_lemma : ∀ a b c : V3, ∃ w : V3, w ≠ 0 ∧
    dot w (a + b) = 0 ∧ dot w (a + c) = 0 ∧ dot w (b + c) = 0 := by
  simp only [forall_V3, exists_V3]
  decide

/-- **The two-line identity (5)/(6).** For `P × u ≠ 0` and every constant `c`, exactly two normals
`N` with `N·P = 1` have `c + N·u = 1`; their sum is `P × u`. -/
theorem two_normals : ∀ P u : V3, ∀ c : ZMod 2, cross P u ≠ 0 →
    ∃ N N' : V3, dot N P = 1 ∧ dot N' P = 1 ∧ c + dot N u = 1 ∧ c + dot N' u = 1 ∧
      N + N' = cross P u := by
  simp only [forall_V3, exists_V3]
  decide

/-! ## Linearity -/

theorem dot_add (u v w : V3) : dot u (v + w) = dot u v + dot u w := by
  simp only [dot, Pi.add_apply]
  ring

theorem dot_add_left (u v w : V3) : dot (u + v) w = dot u w + dot v w := by
  simp only [dot, Pi.add_apply]
  ring

theorem dot_smul (u v : V3) (c : ZMod 2) : dot u (c • v) = c * dot u v := by
  simp only [dot, Pi.smul_apply, smul_eq_mul]
  ring

theorem dot_smul_left (u v : V3) (c : ZMod 2) : dot (c • u) v = c * dot u v := by
  simp only [dot, Pi.smul_apply, smul_eq_mul]
  ring

theorem dot_zero_left (v : V3) : dot 0 v = 0 := by
  simp [dot]

theorem dot_zero (v : V3) : dot v 0 = 0 := by
  simp [dot]

/-- `dot u` as a linear form. -/
def dotL (u : V3) : V3 →ₗ[ZMod 2] ZMod 2 where
  toFun := dot u
  map_add' := dot_add u
  map_smul' c v := dot_smul u v c

/-- `cross u` as a linear map. -/
def crossL (u : V3) : V3 →ₗ[ZMod 2] V3 where
  toFun := cross u
  map_add' v w := by
    ext i
    fin_cases i <;> simp [cross] <;> ring
  map_smul' c v := by
    ext i
    fin_cases i <;> simp [cross] <;> ring

theorem dot_sum {ι : Type*} (s : Finset ι) (u : V3) (f : ι → V3) :
    dot u (∑ i ∈ s, f i) = ∑ i ∈ s, dot u (f i) :=
  map_sum (dotL u) f s

theorem cross_sum {ι : Type*} (s : Finset ι) (u : V3) (f : ι → V3) :
    cross u (∑ i ∈ s, f i) = ∑ i ∈ s, cross u (f i) :=
  map_sum (crossL u) f s

theorem cross_smul (u v : V3) (c : ZMod 2) : cross u (c • v) = c • cross u v :=
  (crossL u).map_smul c v

theorem coef_sum {ι : Type*} (s : Finset ι) (U : V3) (f : ι → V3) :
    coef U (∑ i ∈ s, f i) = ∑ i ∈ s, coef U (f i) :=
  dot_sum s (pick U) f

theorem coef_smul (U v : V3) (c : ZMod 2) : coef U (c • v) = c * coef U v :=
  dot_smul _ _ _

/-! ## Binary vector quadrics -/

/-- The value of the vector quadric with coefficient vectors `q` (monomials
`X₀², X₁², X₂², X₀X₁, X₀X₂, X₁X₂`) at `x`. -/
def ev (q : Fin 6 → V3) (x : V3) : V3 :=
  (x 0 * x 0) • q 0 + (x 1 * x 1) • q 1 + (x 2 * x 2) • q 2 + (x 0 * x 1) • q 3 +
    (x 0 * x 2) • q 4 + (x 1 * x 2) • q 5

theorem ev_zero (q : Fin 6 → V3) : ev q 0 = 0 := by
  simp [ev]

/-- **Fano parity (1).** Every binary vector quadric has value sum `0` over `F₂³`. -/
theorem ev_parity (q : Fin 6 → V3) : ∑ x, ev q x = 0 := by
  simp only [ev, Finset.sum_add_distrib, ← Finset.sum_smul]
  rw [show ∑ x : V3, x 0 * x 0 = 0 by decide, show ∑ x : V3, x 1 * x 1 = 0 by decide,
    show ∑ x : V3, x 2 * x 2 = 0 by decide, show ∑ x : V3, x 0 * x 1 = 0 by decide,
    show ∑ x : V3, x 0 * x 2 = 0 by decide, show ∑ x : V3, x 1 * x 2 = 0 by decide]
  simp

/-! ## The local image and the admissible spaces -/

section Main

variable {j : ℕ} (v : Fin j → V3 → V3) (p : Fin j → Option V3)

/-- The hypotheses on the adapted basis of a locally generated image. -/
structure LocalImage : Prop where
  zero : ∀ i, v i 0 = 0
  parity : ∀ i, ∑ U, v i U = 0
  loc : ∀ i P, p i = some P → P ≠ 0 ∧ ∀ U, U ≠ P → cross U (v i U) = 0
  wall : ∀ i, p i = none → ∃ lam : V3, ∀ U, v i U = (1 + dot lam U) • U
  indep : ∀ P, LinearIndependent (ZMod 2) (fun i : {i // p i = some P} => cross P (v i P))
  wall_unique : ∀ i i', p i = none → p i' = none → i = i'

/-- `i` is available on the line `N^⊥`: a wall quadric, or a local quadric whose point is off
the line. -/
def avail (N : V3) (i : Fin j) : Prop :=
  match p i with
  | none => True
  | some P => dot N P = 1

instance (N : V3) : DecidablePred (avail p N) := fun i =>
  match h : p i with
  | none => isTrue (by simp [avail, h])
  | some P => decidable_of_iff (dot N P = 1) (by simp [avail, h])


/-- The line sum `σ_N(Q_i) = ∑_{U ∈ N^⊥} f_i(U)` of (2). -/
@[irreducible] def lineVal (N : V3) (i : Fin j) : ZMod 2 := ∑ U ∈ line N, coef U (v i U)

/-- The admissible source space on the line `N^⊥`. -/
def E (N : V3) : Submodule (ZMod 2) (Fin j → ZMod 2) where
  carrier := {η | ∃ lam : V3, ∀ U, dot N U = 0 → ∑ i, η i • v i U = dot lam U • U}
  zero_mem' := ⟨0, fun U _ => by simp [dot_zero_left]⟩
  add_mem' := by
    rintro η η' ⟨l, hl⟩ ⟨l', hl'⟩
    refine ⟨l + l', fun U hU => ?_⟩
    simp only [Pi.add_apply, add_smul, Finset.sum_add_distrib, hl U hU, hl' U hU, dot_add_left]
  smul_mem' := by
    rintro c η ⟨l, hl⟩
    refine ⟨c • l, fun U hU => ?_⟩
    simp only [Pi.smul_apply, smul_eq_mul, mul_smul, ← Finset.smul_sum, hl U hU, dot_smul_left]

/-- The restriction to the available coordinates. -/
def restr (N : V3) : (Fin j → ZMod 2) →ₗ[ZMod 2] ({i // avail p N i} → ZMod 2) :=
  LinearMap.funLeft (ZMod 2) (ZMod 2) Subtype.val

/-- The line functional on the available coordinates. -/
def tau (N : V3) : ({i // avail p N i} → ZMod 2) →ₗ[ZMod 2] ZMod 2 where
  toFun x := ∑ i, x i * lineVal v N i
  map_add' x y := by simp [add_mul, Finset.sum_add_distrib]
  map_smul' c x := by simp [Finset.mul_sum, mul_assoc]

/-- A line is active if the line functional is not zero on the available coordinates. -/
def Active (N : V3) : Prop := ∃ i, avail p N i ∧ lineVal v N i ≠ 0

instance (N : V3) : Decidable (Active v p N) :=
  inferInstanceAs (Decidable (∃ i, avail p N i ∧ lineVal v N i ≠ 0))

theorem tau_apply (N : V3) (x : {i // avail p N i} → ZMod 2) :
    tau v p N x = ∑ i, x i * lineVal v N i := rfl

variable {v p}

theorem avail_none {N : V3} {i : Fin j} (h : p i = none) : avail p N i := by
  simp [avail, h]

theorem avail_some {N : V3} {i : Fin j} {P : V3} (h : p i = some P) :
    avail p N i ↔ dot N P = 1 := by
  simp [avail, h]

/-- **(A), first half.** On `N^⊥`, a quadric whose point lies on the line is forced to `0`. -/
theorem E_eq_zero_of_not_avail (h : LocalImage v p) {N : V3} {η : Fin j → ZMod 2}
    (hη : η ∈ E v N) {i : Fin j} (hi : ¬ avail p N i) : η i = 0 := by
  obtain ⟨lam, hl⟩ := hη
  obtain ⟨P, hP⟩ : ∃ P, p i = some P := by
    cases hpi : p i with
    | none => exact absurd (avail_none hpi) hi
    | some P => exact ⟨P, rfl⟩
  have hNP : dot N P ≠ 1 := fun e => hi ((avail_some hP).mpr e)
  have hNP0 : dot N P = 0 := eq_zero_of_ne_one _ hNP
  have h1 := hl P hNP0
  have h2 : ∑ k, η k • cross P (v k P) = 0 := by
    have := congrArg (cross P) h1
    rw [cross_sum, cross_smul_self] at this
    simpa [cross_smul] using this
  have h3 : ∀ k, p k ≠ some P → η k • cross P (v k P) = 0 := by
    intro k hk
    cases hpk : p k with
    | none =>
      obtain ⟨l, hl'⟩ := h.wall k hpk
      rw [hl' P, cross_smul_self, smul_zero]
    | some Q =>
      have hQP : P ≠ Q := fun e => hk (by rw [hpk, e])
      rw [(h.loc k Q hpk).2 P hQP, smul_zero]
  have h4 : ∑ k : {k // p k = some P}, η k • cross P (v k P) = 0 := by
    rw [← h2, ← Finset.sum_subtype (Finset.univ.filter fun k => p k = some P) (by simp)
      (fun k => η k • cross P (v k P))]
    exact Finset.sum_subset (Finset.subset_univ _) fun k _ hk => h3 k (by simpa using hk)
  exact (Fintype.linearIndependent_iff.mp (h.indep P)) (fun k => η k) h4 ⟨i, hP⟩

/-- **(A), second half.** On `N^⊥` the line sum (2) vanishes. -/
theorem tau_restr_E (h : LocalImage v p) {N : V3} {η : Fin j → ZMod 2} (hη : η ∈ E v N) :
    tau v p N (restr p N η) = 0 := by
  have hzero := fun i => E_eq_zero_of_not_avail h hη (i := i)
  obtain ⟨lam, hl⟩ := hη
  rw [tau_apply]
  change ∑ i : {i // avail p N i}, η i * lineVal v N i = 0
  have e1 : ∑ i : {i // avail p N i}, η i * lineVal v N i = ∑ i, η i * lineVal v N i := by
    rw [← Finset.sum_subtype (Finset.univ.filter (avail p N)) (by simp)
      (fun i => η i * lineVal v N i)]
    refine Finset.sum_subset (Finset.subset_univ _) fun i _ hi => ?_
    rw [hzero i (by simpa using hi), zero_mul]
  rw [e1]
  simp only [lineVal.eq_1, Finset.mul_sum]
  rw [Finset.sum_comm]
  have e2 : ∀ U ∈ line N, ∑ i, η i * coef U (v i U) = dot lam U := by
    intro U hU
    have hU' : dot N U = 0 := (Finset.mem_filter.mp hU).2
    have := congrArg (coef U) (hl U hU')
    rw [coef_sum, coef_smul_self] at this
    simpa [coef_smul] using this
  rw [Finset.sum_congr rfl e2]
  exact line_sum_dot N lam

/-- **(A), dimension.** `dim E_N + [N active] ≤ #available`. -/
theorem finrank_E_add (h : LocalImage v p) (N : V3) :
    finrank (ZMod 2) (E v N) + (if Active v p N then 1 else 0) ≤
      Fintype.card {i // avail p N i} := by
  let f : E v N →ₗ[ZMod 2] ({i // avail p N i} → ZMod 2) :=
    (restr p N).comp (E v N).subtype
  have hf : Function.Injective f := by
    intro x y hxy
    apply Subtype.ext
    funext i
    by_cases hi : avail p N i
    · exact congrFun hxy ⟨i, hi⟩
    · rw [E_eq_zero_of_not_avail h x.2 hi, E_eq_zero_of_not_avail h y.2 hi]
  split_ifs with hact
  · obtain ⟨i0, hav, hne⟩ := hact
    have hmem : ∀ x : E v N, f x ∈ LinearMap.ker (tau v p N) := fun x =>
      tau_restr_E h x.2
    let g : E v N →ₗ[ZMod 2] LinearMap.ker (tau v p N) := f.codRestrict _ hmem
    have hg : Function.Injective g := by
      intro x y hxy
      exact hf (congrArg Subtype.val hxy)
    have h1 := LinearMap.finrank_le_finrank_of_injective hg
    have h2 := LinearMap.finrank_range_add_finrank_ker (tau v p N)
    have hsurj : Function.Surjective (tau v p N) := by
      intro c
      refine ⟨c • Pi.single ⟨i0, hav⟩ 1, ?_⟩
      rw [map_smul, tau_apply]
      rw [Finset.sum_eq_single ⟨i0, hav⟩ (fun b _ hb => by simp [hb])
        (by simp)]
      simp [eq_one_of_ne_zero _ hne]
    have h3 : finrank (ZMod 2) (LinearMap.range (tau v p N)) = 1 := by
      rw [LinearMap.range_eq_top.mpr hsurj, finrank_top, Module.finrank_self]
    rw [Module.finrank_fintype_fun_eq_card] at h2
    omega
  · have := LinearMap.finrank_le_finrank_of_injective hf
    rw [Module.finrank_fintype_fun_eq_card] at this
    omega

/-- The nonzero normals. -/
def nz : Finset V3 := Finset.univ.filter fun N : V3 => N ≠ 0

/-- **(B)** A wall quadric is available on all seven lines, a local quadric on four. -/
theorem count_avail (h : LocalImage v p) (i : Fin j) :
    ∑ N ∈ nz, (if avail p N i then 1 else 0 : ℕ) = if p i = none then 7 else 4 := by
  cases hpi : p i with
  | none =>
    have : ∀ N, avail p N i := fun N => avail_none hpi
    simp only [this, ite_true, Finset.sum_const, smul_eq_mul, mul_one]
    exact card_nonzero
  | some P =>
    have hP0 := (h.loc i P hpi).1
    have : ∀ N, avail p N i ↔ dot N P = 1 := fun N => avail_some hpi
    simp only [this, reduceCtorEq, ite_false]
    exact card_dot_one P hP0

/-- The sum of the available counts: `4j + 3w` with `w` the number of wall quadrics. -/
theorem sum_avail (h : LocalImage v p) :
    ∑ N ∈ nz, Fintype.card {i // avail p N i} =
      4 * j + 3 * (Finset.univ.filter fun i => p i = none).card := by
  have e1 : ∀ N, Fintype.card {i // avail p N i} = ∑ i, (if avail p N i then 1 else 0 : ℕ) := by
    intro N
    rw [Fintype.card_subtype, Finset.card_filter]
  simp only [e1]
  rw [Finset.sum_comm]
  simp only [count_avail h]
  rw [Finset.card_filter, Finset.mul_sum]
  have : ∀ i : Fin j, (if p i = none then 7 else 4 : ℕ) = 4 + 3 * (if p i = none then 1 else 0) := by
    intro i
    split_ifs <;> rfl
  simp only [this, Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
    smul_eq_mul]
  ring

/-- **(C), wall.** With a wall quadric every line is active. -/
theorem active_of_wall (h : LocalImage v p) {i0 : Fin j} (h0 : p i0 = none) {N : V3}
    (hN : N ≠ 0) : Active v p N := by
  obtain ⟨lam, hl⟩ := h.wall i0 h0
  refine ⟨i0, avail_none h0, ?_⟩
  have : lineVal v N i0 = 1 := by
    rw [lineVal.eq_1]
    simp only [hl]
    exact line_sum_wall N lam hN
  rw [this]
  exact one_ne_zero

/-- **The line value (5)** for a local quadric and a normal `N` with `N·P = 1`. -/
theorem lineVal_local (h : LocalImage v p) {i : Fin j} {P : V3} (hP : p i = some P) {N : V3}
    (hNP : dot N P = 1) :
    lineVal v N i = (∑ U, if U = P then 0 else coef U (v i U)) + dot N (v i P) := by
  obtain ⟨hP0, hpar⟩ := h.loc i P hP
  set g : V3 → ZMod 2 := fun U => if U = P then 0 else coef U (v i U) with hg
  -- (4): `v i P = ∑ g(U) U`.
  have hval : ∀ U, v i U = (if U = P then v i P else 0) + g U • U := by
    intro U
    by_cases hUP : U = P
    · subst hUP
      simp [hg]
    · simp only [hUP, ite_false, zero_add, hg]
      by_cases hU0 : U = 0
      · subst hU0
        simp [h.zero i]
      · exact par_coef U (v i U) hU0 (hpar U hUP)
  have h4 : v i P = ∑ U, g U • U := by
    have hsum := h.parity i
    rw [Finset.sum_congr rfl fun U _ => hval U, Finset.sum_add_distrib,
      Finset.sum_ite_eq' Finset.univ P] at hsum
    simp only [Finset.mem_univ, ite_true] at hsum
    have := congrArg (fun x => x + ∑ U, g U • U) hsum
    simp only [zero_add, add_assoc, add_self_V3, add_zero] at this
    exact this
  -- the line sum
  have hline : lineVal v N i = ∑ U, (1 + dot N U) * g U := by
    rw [lineVal.eq_1, line, Finset.sum_filter]
    refine Finset.sum_congr rfl fun U _ => ?_
    rw [← indicator_line]
    by_cases hU : dot N U = 0
    · have hUP : U ≠ P := by
        rintro rfl
        rw [hU] at hNP
        exact zero_ne_one hNP
      simp [hU, hg, hUP]
    · simp [hU]
  rw [hline, h4, dot_sum]
  simp only [add_mul, one_mul, Finset.sum_add_distrib, dot_smul]
  congr 1
  exact Finset.sum_congr rfl fun U _ => mul_comm _ _

/-- **(C), no wall.** Without a wall quadric, mixed rank three forces four active lines. -/
theorem four_active (h : LocalImage v p) (hnw : ∀ i, p i ≠ none)
    (hmix : Submodule.span (ZMod 2) (Set.range fun i => ∑ U, cross U (v i U)) = ⊤) :
    4 ≤ (nz.filter (Active v p)).card := by
  by_contra hlt
  replace hlt := Nat.lt_of_not_le hlt
  -- At most three active normals: they lie in `{a, b, c}`.
  obtain ⟨a, b, c, habc⟩ : ∃ a b c : V3, ∀ N ∈ nz.filter (Active v p), N = a ∨ N = b ∨ N = c := by
    set S := nz.filter (Active v p)
    interval_cases hS : S.card
    · exact ⟨0, 0, 0, fun N hN => by simp [Finset.card_eq_zero.mp hS] at hN⟩
    · obtain ⟨x, hx⟩ := Finset.card_eq_one.mp hS
      exact ⟨x, x, x, fun N hN => by rw [hx] at hN; simp at hN; exact Or.inl hN⟩
    · obtain ⟨x, y, -, hxy⟩ := Finset.card_eq_two.mp hS
      exact ⟨x, y, y, fun N hN => by rw [hxy] at hN; simp at hN; tauto⟩
    · obtain ⟨x, y, z, -, -, -, hxyz⟩ := Finset.card_eq_three.mp hS
      exact ⟨x, y, z, fun N hN => by rw [hxyz] at hN; simpa using hN⟩
  obtain ⟨w, hw0, hab, hac, hbc⟩ := pair_lemma a b c
  have hpair : ∀ N ∈ nz.filter (Active v p), ∀ N' ∈ nz.filter (Active v p),
      dot w (N + N') = 0 := by
    intro N hN N' hN'
    rcases habc N hN with rfl | rfl | rfl <;> rcases habc N' hN' with rfl | rfl | rfl <;>
      first
      | rw [add_self_V3, dot_zero]
      | assumption
      | rwa [add_comm]
  -- Every mixed coefficient is orthogonal to `w`.
  have hperp : ∀ i, dot w (∑ U, cross U (v i U)) = 0 := by
    intro i
    obtain ⟨P, hP⟩ := Option.ne_none_iff_exists'.mp (hnw i)
    obtain ⟨hP0, hpar⟩ := h.loc i P hP
    have hmixed : ∑ U, cross U (v i U) = cross P (v i P) :=
      Finset.sum_eq_single P (fun U _ hUP => hpar U hUP) (by simp)
    have hne : cross P (v i P) ≠ 0 := (h.indep P).ne_zero ⟨i, hP⟩
    obtain ⟨N, N', hN, hN', hc, hc', hsum⟩ :=
      two_normals P (v i P) (∑ U, if U = P then 0 else coef U (v i U)) hne
    have hact : ∀ M, dot M P = 1 →
        (∑ U, if U = P then 0 else coef U (v i U)) + dot M (v i P) = 1 →
        M ∈ nz.filter (Active v p) := by
      intro M hM hval
      refine Finset.mem_filter.mpr ⟨?_, i, ?_, ?_⟩
      · refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, ?_⟩
        rintro rfl
        rw [dot_zero_left] at hM
        exact zero_ne_one hM
      · exact (avail_some hP).mpr hM
      · rw [lineVal_local h hP hM, hval]
        exact one_ne_zero
    rw [hmixed, ← hsum]
    exact hpair N (hact N hN hc) N' (hact N' hN' hc')
  -- Hence `w = 0`.
  have hle : Submodule.span (ZMod 2) (Set.range fun i => ∑ U, cross U (v i U)) ≤
      LinearMap.ker (dotL w) := by
    rw [Submodule.span_le]
    rintro x ⟨i, rfl⟩
    exact hperp i
  rw [hmix] at hle
  have hk : ∀ x : V3, dot w x = 0 := fun x => hle (Submodule.mem_top (x := x))
  exact hw0 (basis_zero w (hk _) (hk _) (hk _))

/-- **Image rank `≤ 4j − 4`.** For a locally generated image with mixed rank three,
`∑_{N ≠ 0} dim E_N ≤ 4j − 4`. -/
theorem image_rank_le (h : LocalImage v p)
    (hmix : Submodule.span (ZMod 2) (Set.range fun i => ∑ U, cross U (v i U)) = ⊤) :
    ∑ N ∈ nz, finrank (ZMod 2) (E v N) ≤ 4 * j - 4 := by
  have h1 : ∑ N ∈ nz, (finrank (ZMod 2) (E v N) + (if Active v p N then 1 else 0)) ≤
      ∑ N ∈ nz, Fintype.card {i // avail p N i} :=
    Finset.sum_le_sum fun N _ => finrank_E_add h N
  rw [sum_avail h, Finset.sum_add_distrib, ← Finset.card_filter] at h1
  have hw1 : (Finset.univ.filter fun i => p i = none).card ≤ 1 :=
    Finset.card_le_one.mpr fun a ha b hb =>
      h.wall_unique a b (Finset.mem_filter.mp ha).2 (Finset.mem_filter.mp hb).2
  by_cases hw : ∃ i0, p i0 = none
  · obtain ⟨i0, h0⟩ := hw
    have hpos : 1 ≤ (Finset.univ.filter fun i => p i = none).card :=
      Finset.card_pos.mpr ⟨i0, by simp [h0]⟩
    have hall : nz.filter (Active v p) = nz :=
      Finset.filter_true_of_mem fun N hN => active_of_wall h h0 (Finset.mem_filter.mp hN).2
    rw [hall, show nz.card = 7 from card_nonzero] at h1
    omega
  · have hw : ∀ i, p i ≠ none := fun i hi => hw ⟨i, hi⟩
    have h4 := four_active h hw hmix
    have hb0 : (Finset.univ.filter fun i => p i = none).card = 0 :=
      Finset.card_eq_zero.mpr (Finset.filter_eq_empty_iff.mpr fun i _ => hw i)
    have he : (nz.filter (Active v p)).card = (nz.filter fun N => Active v p N).card := rfl
    omega

/-- **At `m = 19`.** With the reduction "rank of the six-model = image rank + `3(6 − j)`"
(prose, §3 of the closing note), the bound gives at most `20 < 21` for `j ≤ 6`. -/
theorem image_rank_six (h : LocalImage v p)
    (hmix : Submodule.span (ZMod 2) (Set.range fun i => ∑ U, cross U (v i U)) = ⊤)
    (hj : j ≤ 6) :
    ∑ N ∈ nz, finrank (ZMod 2) (E v N) + 3 * (6 - j) ≤ 20 := by
  have := image_rank_le h hmix
  omega

end Main

end YangBounds.Slope.Binary.Fano

open YangBounds.Slope.Binary.Fano in
#print axioms ev_parity
open YangBounds.Slope.Binary.Fano in
#print axioms two_normals
open YangBounds.Slope.Binary.Fano in
#print axioms image_rank_le
open YangBounds.Slope.Binary.Fano in
#print axioms image_rank_six
