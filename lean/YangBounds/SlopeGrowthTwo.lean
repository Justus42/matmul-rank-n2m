module

public import YangBounds.SlopeGrowth
public import YangBounds.SlopeQuadratic

@[expose] public section

/-! # Degree-two growth in the moving frame -/

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Module Matrix
open scoped BigOperators

universe u

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "J" => S4BedingterAusschluss.Jspace
local notation "H" => S8.f0N

private theorem scaled_of_moves (hm : Moves alg M) : Scaled M := by
  intro t
  change aVec M 0 t = 1
  rw [hm.a_eq, div_self (hm.a0_ne_zero t)]

private theorem quadWeight_mul_mem_Kprime (hs : Scaled M) (h : H M) (i : Fin 6) :
    quadWeight M i * (h : V) ∈ Kprime M := by
  have hj := famV0_f0N_le_J M h.2
  fin_cases i
  · change (1 : V) * (h : V) ∈ Kprime M
    simpa only [decomp_aVec_zero M hs] using aVec_mul_mem_Kprime M 0 hj
  · exact aVec_mul_mem_Kprime M 1 hj
  · exact aVec_mul_mem_Kprime M 2 hj
  · change (aVec M 1 * aVec M 1) * (h : V) ∈ Kprime M
    rw [mul_assoc]
    exact aVec_mul_mem_Kprime M 1 (a_mul_H_mem_J M hs 1 h)
  · change (aVec M 1 * aVec M 2) * (h : V) ∈ Kprime M
    rw [mul_assoc]
    exact aVec_mul_mem_Kprime M 1 (a_mul_H_mem_J M hs 2 h)
  · change (aVec M 2 * aVec M 2) * (h : V) ∈ Kprime M
    rw [mul_assoc]
    exact aVec_mul_mem_Kprime M 2 (a_mul_H_mem_J M hs 2 h)

private theorem square_columns_independent [CharP F 2] (f : Fin 3 → V)
    (hf : LinearIndependent F f) (q : Fin 3 → F)
    (hq : ∀ t, ∑ i, f i t ^ 2 * q i = 0) : q = 0 := by
  classical
  let A : Matrix (Fin r) (Fin 3) F := Matrix.of fun t i => f i t
  have hdim : finrank F (Submodule.span F (Set.range A.row)) = 3 := by
    rw [← A.rank_eq_finrank_span_row, ← A.rank_transpose]
    simpa only [Fintype.card_fin] using (LinearIndependent.rank_matrix (M := Aᵀ) hf)
  have he := Submodule.exists_fun_fin_finrank_span_eq F (Set.range A.row)
  rw [hdim] at he
  obtain ⟨rows, hrows, -, hi⟩ := he
  choose p hp using hrows
  let P : Matrix (Fin 3) (Fin 3) F := A.submatrix p id
  have hrow : P.row = rows := funext hp
  have hdet : P.det ≠ 0 := by
    intro hz
    obtain ⟨v, hv, hP⟩ := (Matrix.exists_vecMul_eq_zero_iff (M := P)).2 hz
    apply hv
    have hinj := Matrix.vecMul_injective_iff.mpr (hrow.symm ▸ hi)
    exact hinj (by simpa only [zero_vecMul] using hP)
  let Q := (frobenius F 2).mapMatrix P
  have hQ : Q.det ≠ 0 := by
    rw [← (frobenius F 2).map_det P]
    exact pow_ne_zero _ hdet
  apply Matrix.eq_zero_of_mulVec_eq_zero hQ
  funext t
  exact hq (p t)

/-- T-60, K35b. The six quadratic multiples of a nonzero H-vector are independent. -/
theorem degree_two_independent (hm : Moves alg M) {h : V}
    (hH : h ∈ H M) (h0 : h ≠ 0) :
    LinearIndependent F (fun i : Fin 6 => quadWeight M i * h) := by
  have hs := scaled_of_moves hm
  let hH' : H M := ⟨h, hH⟩
  have hJ := famV0_f0N_le_J M hH
  have hJ1 : aVec M 1 * h ∈ J M := a_mul_H_mem_J M hs 1 hH'
  have hJ2 : aVec M 2 * h ∈ J M := a_mul_H_mem_J M hs 2 hH'
  let f : Fin 3 → V := ![h, aVec M 1 * h, aVec M 2 * h]
  have hf : LinearIndependent F f := degree_one_independent hm hJ h0
  rw [Fintype.linearIndependent_iff]
  intro q hq i
  obtain ⟨D, hz⟩ := exists_parameter_derivation k
  let j : Fin 3 → V :=
    ![(2 * q 0) • h + q 1 • (aVec M 1 * h) + q 2 • (aVec M 2 * h),
      q 1 • h + (2 * q 3) • (aVec M 1 * h) + q 4 • (aVec M 2 * h),
      q 2 • h + q 4 • (aVec M 1 * h) + (2 * q 5) • (aVec M 2 * h)]
  have hre (t : Fin r) :
      q 0 * h t + q 1 * aVec M 1 t * h t + q 2 * aVec M 2 t * h t +
        q 3 * (aVec M 1 t * aVec M 1 t) * h t +
        q 4 * (aVec M 1 t * aVec M 2 t) * h t +
        q 5 * (aVec M 2 t * aVec M 2 t) * h t = 0 := by
    have ht := congrFun hq t
    simpa [Fin.sum_univ_six, quadWeight, Pi.mul_apply, Pi.one_apply, Pi.smul_apply,
      smul_eq_mul, mul_assoc] using ht
  have hj : j ∈ J30 M := by
    apply (mem_J30 M).2
    refine ⟨?_, ?_⟩
    · have hmem (x y z : F) : x • h + y • (aVec M 1 * h) + z • (aVec M 2 * h) ∈ J M :=
        (J M).add_mem ((J M).add_mem ((J M).smul_mem x hJ) ((J M).smul_mem y hJ1))
          ((J M).smul_mem z hJ2)
      intro a
      fin_cases a <;> exact hmem _ _ _
    · funext t
      simp [j, Pi.add_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul]
      linear_combination 2 * hre t
  have htheta : Theta M j = -(∑ a, D (q a) • (quadWeight M a * h)) := by
    rw [Theta_apply]
    funext t
    simp [Fin.sum_univ_three, Fin.sum_univ_six, j, quadWeight, Pi.add_apply, Pi.mul_apply,
      Pi.smul_apply, smul_eq_mul, Pi.neg_apply]
    by_cases ht : h t = 0
    · simp [ht]
    · have hpol :
          q 0 + q 1 * aVec M 1 t + q 2 * aVec M 2 t +
            q 3 * (aVec M 1 t * aVec M 1 t) +
            q 4 * (aVec M 1 t * aVec M 2 t) +
            q 5 * (aVec M 2 t * aVec M 2 t) = 0 := by
        apply (mul_eq_zero.mp ?_).resolve_right ht
        linear_combination hre t
      have hd := congrArg (fun x : F => D x) hpol
      simp only [map_add, Derivation.leibniz, smul_eq_mul, alpha_derivative hm D hz,
        map_zero, cVec, Pi.sub_apply, Pi.mul_apply] at hd
      linear_combination h t * hd + 2 * bVec M 0 t * hre t
  have hK : Theta M j ∈ Kprime M := by
    rw [htheta]
    apply (Kprime M).neg_mem
    exact (Kprime M).sum_mem fun a _ =>
      (Kprime M).smul_mem (D (q a)) (quadWeight_mul_mem_Kprime hs hH' a)
  have hZ : Theta M j ∈ Z M := ⟨j, hj, rfl⟩
  have hzj := Submodule.disjoint_def.mp (decomp_gen M hs).2.2.2.2.1 (Theta M j) hZ hK
  have hj0 : j = 0 :=
    (decomp_gen M hs).2.2.2.1 hj ((J30 M).zero_mem) (by rwa [map_zero])
  have grad (a : Fin 3 → F) (ha : ∑ l, a l • f l = 0) : a = 0 :=
    funext (Fintype.linearIndependent_iff.mp hf a ha)
  have hgrad0 : ![2 * q 0, q 1, q 2] = 0 := grad _ (by
    simpa [Fin.sum_univ_three, f, j] using congrFun hj0 (0 : Fin 3))
  have hgrad1 : ![q 1, 2 * q 3, q 4] = 0 := grad _ (by
    simpa [Fin.sum_univ_three, f, j] using congrFun hj0 (1 : Fin 3))
  have hgrad2 : ![q 2, q 4, 2 * q 5] = 0 := grad _ (by
    simpa [Fin.sum_univ_three, f, j] using congrFun hj0 (2 : Fin 3))
  have hq1 : q 1 = 0 := congrFun hgrad0 (1 : Fin 3)
  have hq2 : q 2 = 0 := congrFun hgrad0 (2 : Fin 3)
  have hq4 : q 4 = 0 := congrFun hgrad1 (2 : Fin 3)
  by_cases hTwo : (2 : F) = 0
  · have : CharP F 2 := CharTwo.of_one_ne_zero_of_two_eq_zero one_ne_zero hTwo
    have hdiag : ![q 0, q 3, q 5] = 0 := square_columns_independent f hf _ (by
      intro t
      simp [Fin.sum_univ_three, f, Pi.mul_apply]
      have ht := hre t
      rw [hq1, hq2, hq4] at ht
      linear_combination h t * ht)
    have hq0 : q 0 = 0 := congrFun hdiag (0 : Fin 3)
    have hq3 : q 3 = 0 := congrFun hdiag (1 : Fin 3)
    have hq5 : q 5 = 0 := congrFun hdiag (2 : Fin 3)
    fin_cases i <;> assumption
  · have hq0 : q 0 = 0 := (mul_eq_zero.mp (congrFun hgrad0 (0 : Fin 3))).resolve_left hTwo
    have hq3 : q 3 = 0 := (mul_eq_zero.mp (congrFun hgrad1 (1 : Fin 3))).resolve_left hTwo
    have hq5 : q 5 = 0 := (mul_eq_zero.mp (congrFun hgrad2 (2 : Fin 3))).resolve_left hTwo
    fin_cases i <;> assumption

private theorem line_span (M : BilinearAlgorithm F 3 2 m r) (h : V) :
    subP1 M (Submodule.span F {h}) =
      Submodule.span F (Set.range (![h, aVec M 1 * h, aVec M 2 * h] : Fin 3 → V)) := by
  simp only [subP1, Submodule.map_span, Set.image_singleton, LinearMap.mulLeft_apply,
    ← Submodule.span_union]
  congr 1
  ext w
  constructor
  · intro hw
    simp only [Set.mem_union, Set.mem_singleton_iff] at hw
    rcases hw with (rfl | rfl) | rfl
    · exact ⟨0, rfl⟩
    · exact ⟨1, rfl⟩
    · exact ⟨2, rfl⟩
  · rintro ⟨i, rfl⟩
    fin_cases i <;> simp

private def linearForm (a : Fin 3 → F) : (Fin 3 → F) →ₗ[F] F :=
  ∑ i, a i • LinearMap.proj i

private theorem linearForm_apply (a x : Fin 3 → F) :
    linearForm a x = a 0 * x 0 + a 1 * x 1 + a 2 * x 2 := by
  simp [linearForm, Fin.sum_univ_three]

private theorem mem_line_eval {h w : V} (hw : w ∈ subP1 M (Submodule.span F {h})) :
    ∃ a : Fin 3 → F, ∀ t, w t = h t * linearForm a ![1, aVec M 1 t, aVec M 2 t] := by
  rw [line_span] at hw
  obtain ⟨a, ha⟩ := (Submodule.mem_span_range_iff_exists_fun F).mp hw
  refine ⟨a, fun t => ?_⟩
  have ht := congrFun ha t
  simp [linearForm_apply, Fin.sum_univ_three, Pi.mul_apply, Pi.smul_apply] at ht ⊢
  linear_combination -ht

private theorem scalar_of_ker {E : Type*} [AddCommGroup E] [Module F E]
    (f g : E →ₗ[F] F) {x : E} (hx : f x ≠ 0)
    (hker : ∀ y, f y = 0 → g y = 0) : g = (g x / f x) • f := by
  ext y
  have hy := hker (f x • y - f y • x) (by simp [mul_comm])
  simp only [map_sub, map_smul, smul_eq_mul, sub_eq_zero] at hy
  simp only [LinearMap.smul_apply, smul_eq_mul]
  rw [div_mul_eq_mul_div, eq_div_iff hx]
  simpa only [mul_comm] using hy

private theorem proportional_forms {E : Type*} [AddCommGroup E] [Module F E]
    (f₁ f₂ g₁ g₂ : E →ₗ[F] F) (hf₁ : f₁ ≠ 0)
    (hf₂ : ∀ c : F, f₂ ≠ c • f₁)
    (h : ∀ x, f₁ x * g₂ x = f₂ x * g₁ x) :
    ∃ c : F, g₁ = c • f₁ ∧ g₂ = c • f₂ := by
  obtain ⟨x, hx⟩ : ∃ x, f₁ x ≠ 0 := by
    by_contra! hz
    exact hf₁ (LinearMap.ext hz)
  obtain ⟨y, hy₁, hy₂⟩ : ∃ y, f₁ y = 0 ∧ f₂ y ≠ 0 := by
    by_contra! hy
    exact hf₂ _ (scalar_of_ker f₁ f₂ hx hy)
  have hg (z : E) (hz₁ : f₁ z = 0) (hz₂ : f₂ z ≠ 0) : g₁ z = 0 := by
    have hz := h z
    rw [hz₁, zero_mul] at hz
    exact (mul_eq_zero.mp hz.symm).resolve_left hz₂
  have hgker (z : E) (hz₁ : f₁ z = 0) : g₁ z = 0 := by
    by_cases hz₂ : f₂ z = 0
    · have hzy := hg (z + y) (by simp [hz₁, hy₁]) (by simpa only [map_add, hz₂, zero_add] using hy₂)
      simpa only [map_add, hg y hy₁ hy₂, add_zero] using hzy
    · exact hg z hz₁ hz₂
  let c := g₁ x / f₁ x
  have hg₁ : g₁ = c • f₁ := scalar_of_ker f₁ g₁ hx hgker
  have hmatch (z : E) (hz : f₁ z ≠ 0) : g₂ z = c * f₂ z := by
    have hp := h z
    rw [hg₁, LinearMap.smul_apply, smul_eq_mul] at hp
    apply mul_left_cancel₀ hz
    linear_combination hp
  refine ⟨c, hg₁, LinearMap.ext fun z => ?_⟩
  change g₂ z = c * f₂ z
  by_cases hz : f₁ z = 0
  · have hzx := hmatch (z + x) (by simpa only [map_add, hz, zero_add] using hx)
    simp only [map_add, hmatch x hx, mul_add] at hzx
    exact add_right_cancel hzx
  · exact hmatch z hz

/-- T-61. The degree-one spaces of two independent H-vectors intersect in dimension at most one. -/
theorem degree_one_lines_inter_bound (hm : Moves alg M) {h h' : V}
    (hh : h ∈ H M) (hh' : h' ∈ H M)
    (hind : LinearIndependent F ![h, h']) :
    finrank F ↥(subP1 M (Submodule.span F {h}) ⊓
      subP1 M (Submodule.span F {h'})) ≤ 1 := by
  by_contra! hdim
  let P := subP1 M (Submodule.span F {h}) ⊓ subP1 M (Submodule.span F {h'})
  have hP : 2 ≤ finrank F P := hdim
  let w := Module.finBasis F P
  let e : Fin 2 → Fin (finrank F P) := Fin.castLE hP
  have hw' : LinearIndependent F ![(w (e 0) : V), (w (e 1) : V)] := by
    have hi := (w.linearIndependent.comp e (Fin.castLE_injective hP)).map' P.subtype (by simp)
    convert hi using 1
    funext j
    fin_cases j <;> rfl
  let w₁ : P := w (e 1)
  let w₂ : P := w (e 0)
  have hw₁ : (w₁ : V) ≠ 0 := (linearIndependent_fin2.mp hw').1
  have hw₂ (c : F) : c • (w₁ : V) ≠ (w₂ : V) := (linearIndependent_fin2.mp hw').2 c
  obtain ⟨a, ha⟩ := mem_line_eval w₁.2.1
  obtain ⟨b, hb⟩ := mem_line_eval w₂.2.1
  obtain ⟨a', ha'⟩ := mem_line_eval w₁.2.2
  obtain ⟨b', hb'⟩ := mem_line_eval w₂.2.2
  have hne := linearIndependent_fin2.mp hind
  have hh0 : h ≠ 0 := fun h0 => hne.2 0 (by simp [h0])
  let Q : Fin 6 → F :=
    ![a 0 * b' 0 - b 0 * a' 0,
      a 0 * b' 1 + a 1 * b' 0 - (b 0 * a' 1 + b 1 * a' 0),
      a 0 * b' 2 + a 2 * b' 0 - (b 0 * a' 2 + b 2 * a' 0),
      a 1 * b' 1 - b 1 * a' 1,
      a 1 * b' 2 + a 2 * b' 1 - (b 1 * a' 2 + b 2 * a' 1),
      a 2 * b' 2 - b 2 * a' 2]
  have hdet (x : Fin 3 → F) : linearForm a x * linearForm b' x -
      linearForm b x * linearForm a' x =
      Q 0 * x 0 ^ 2 + Q 1 * x 0 * x 1 + Q 2 * x 0 * x 2 +
        Q 3 * x 1 ^ 2 + Q 4 * x 1 * x 2 + Q 5 * x 2 ^ 2 := by
    simp [Q, linearForm_apply]
    ring
  have hrel : ∑ i, Q i • (quadWeight M i * h) = 0 := by
    funext t
    let x : Fin 3 → F := ![1, aVec M 1 t, aVec M 2 t]
    have h₁ : h t * linearForm a x = h' t * linearForm a' x := (ha t).symm.trans (ha' t)
    have h₂ : h t * linearForm b x = h' t * linearForm b' x := (hb t).symm.trans (hb' t)
    have heq : h t * (linearForm a x * linearForm b' x -
        linearForm b x * linearForm a' x) = 0 := by
      linear_combination linearForm b' x * h₁ - linearForm a' x * h₂
    rw [hdet] at heq
    simp [Fin.sum_univ_six, quadWeight, Pi.mul_apply, Pi.smul_apply, smul_eq_mul]
    change h t * (Q 0 * (1 : F) ^ 2 + Q 1 * 1 * aVec M 1 t + Q 2 * 1 * aVec M 2 t +
      Q 3 * aVec M 1 t ^ 2 + Q 4 * aVec M 1 t * aVec M 2 t + Q 5 * aVec M 2 t ^ 2) = 0 at heq
    linear_combination heq
  have hQ : Q = 0 :=
    funext (Fintype.linearIndependent_iff.mp (degree_two_independent hm hh hh0) Q hrel)
  have hforms (x : Fin 3 → F) :
      linearForm a x * linearForm b' x = linearForm b x * linearForm a' x := by
    apply sub_eq_zero.mp
    simp [hdet, hQ]
  have ha0 : linearForm a ≠ 0 := by
    intro hz
    apply hw₁
    funext t
    simp [ha t, hz]
  have hb0 (c : F) : linearForm b ≠ c • linearForm a := by
    intro hz
    apply hw₂ c
    funext t
    simp only [hb t, ha t, hz, Pi.smul_apply, LinearMap.smul_apply, smul_eq_mul]
    ring
  obtain ⟨c, hc, -⟩ := proportional_forms _ _ _ _ ha0 hb0 hforms
  have hdiff : h - c • h' ≠ 0 := fun hz => hne.2 c (sub_eq_zero.mp hz).symm
  have hJ : h - c • h' ∈ J M := (J M).sub_mem (famV0_f0N_le_J M hh)
    ((J M).smul_mem c (famV0_f0N_le_J M hh'))
  have hlin : ∑ i, a i • (![h - c • h', aVec M 1 * (h - c • h'),
      aVec M 2 * (h - c • h')] : Fin 3 → V) i = 0 := by
    funext t
    have ht := (ha t).symm.trans (ha' t)
    rw [hc, LinearMap.smul_apply, smul_eq_mul] at ht
    simp [Fin.sum_univ_three, Pi.mul_apply, Pi.smul_apply, Pi.sub_apply, smul_eq_mul]
    simp [linearForm_apply] at ht
    linear_combination ht
  have hzero : a = 0 :=
    funext (Fintype.linearIndependent_iff.mp (degree_one_independent hm hJ hdiff) a hlin)
  exact ha0 (LinearMap.ext fun x => by simp [linearForm_apply, hzero])

private def prefixNat (p : ℕ) : Submodule F V where
  carrier := {h | ∀ t : Fin r, t.val < p → h t = 0}
  zero_mem' := fun _ _ => rfl
  add_mem' := fun hx hy t ht => by simp only [Pi.add_apply, hx t ht, hy t ht, add_zero]
  smul_mem' := fun c h hx t ht => by simp only [Pi.smul_apply, hx t ht, smul_zero]

private theorem prefix_two (W : Submodule F V) (hWdim : 2 ≤ finrank F W) :
    ∃ p : ℕ, finrank F ↥(W ⊓ prefixNat p) = 2 := by
  classical
  let X (p : ℕ) : Submodule F V := W ⊓ prefixNat p
  have hr : X r = ⊥ := by
    rw [eq_bot_iff]
    intro h hh
    exact (Submodule.mem_bot F).mpr (funext fun t => hh.2 t t.isLt)
  have hrank : finrank F (X r) ≤ 2 := (Submodule.finrank_eq_zero.mpr hr).le.trans (by decide)
  have he : ∃ p, finrank F (X p) ≤ 2 := ⟨r, hrank⟩
  let p := Nat.find he
  have hp := Nat.find_spec he
  have hpr : p ≤ r := Nat.find_min' he hrank
  refine ⟨p, le_antisymm hp ?_⟩
  by_cases hp0 : p = 0
  · have htop : prefixNat (k := k) (r := r) 0 = ⊤ := by
      exact eq_top_iff.mpr fun h _ t ht => (Nat.not_lt_zero t.val ht).elim
    change 2 ≤ finrank F (X p)
    have hX : X p = W := by
      change W ⊓ prefixNat p = W
      rw [hp0, htop, inf_top_eq]
    rw [hX]
    exact hWdim
  · let q := p - 1
    have hqp : q + 1 = p := by omega
    let i : Fin r := ⟨q, by omega⟩
    have hpker : X p = X q ⊓ LinearMap.ker (LinearMap.proj i) := by
      ext h
      constructor
      · intro hh
        exact ⟨⟨hh.1, fun t ht => hh.2 t (by omega)⟩, hh.2 i (by change q < p; omega)⟩
      · intro hh
        refine ⟨hh.1.1, fun t ht => ?_⟩
        rcases lt_or_eq_of_le (show t.val ≤ q by omega) with htq | htq
        · exact hh.1.2 t htq
        · have e : t = i := Fin.ext htq
          exact e.symm ▸ hh.2
    have hdim := YangN3Teil3.finrank_map_add_finrank_inf_ker (LinearMap.proj i) (X q)
    rw [← hpker] at hdim
    have hle : finrank F ((X q).map (LinearMap.proj i)) ≤ 1 := by
      simpa using Submodule.finrank_le ((X q).map (LinearMap.proj i))
    have hmin := Nat.find_min he (show q < p by omega)
    change 2 ≤ finrank F (X p)
    omega

private theorem line_le_prefix (M : BilinearAlgorithm F 3 2 m r) {p : ℕ} {h : V}
    (hh : h ∈ prefixNat p) : subP1 M (Submodule.span F {h}) ≤ prefixNat p := by
  rw [line_span]
  refine Submodule.span_le.mpr ?_
  rintro _ ⟨i, rfl⟩
  change ∀ t : Fin r, t.val < p → (![h, aVec M 1 * h, aVec M 2 * h] : Fin 3 → V) i t = 0
  intro t ht
  fin_cases i
  · exact hh t ht
  · change aVec M 1 t * h t = 0
    rw [hh t ht, mul_zero]
  · change aVec M 2 t * h t = 0
    rw [hh t ht, mul_zero]

/-- T-62, Growth Lemma II. A two-dimensional prefix gives three new dimensions. -/
theorem degree_two_growth (hm : Moves alg M) (W : Submodule F V)
    (hW : W ≤ H M) (hWdim : 2 ≤ finrank F W) :
    finrank F W + 3 ≤ finrank F (subP1 M W) := by
  obtain ⟨p, hp⟩ := prefix_two W hWdim
  let X := W ⊓ prefixNat p
  let b := Module.finBasisOfFinrankEq F ↥X hp
  let h : V := b 0
  let h' : V := b 1
  have h₀ : h ∈ X := (b 0).2
  have h₁ : h' ∈ X := (b 1).2
  have hind : LinearIndependent F ![h, h'] := by
    have hi := b.linearIndependent.map' X.subtype (by simp)
    convert hi using 1
    funext j
    fin_cases j <;> rfl
  have hn := linearIndependent_fin2.mp hind
  have hh : h ≠ 0 := fun hzero => hn.2 0 (by simp [hzero])
  let A := subP1 M (Submodule.span F {h})
  let B := subP1 M (Submodule.span F {h'})
  have ha : finrank F A = 3 := by
    change finrank F (subP1 M (Submodule.span F {h})) = 3
    rw [line_span, finrank_span_eq_card
      (degree_one_independent hm (famV0_f0N_le_J M (hW h₀.1)) hh), Fintype.card_fin]
  have hb : finrank F B = 3 := by
    change finrank F (subP1 M (Submodule.span F {h'})) = 3
    rw [line_span, finrank_span_eq_card
      (degree_one_independent hm (famV0_f0N_le_J M (hW h₁.1)) hn.1), Fintype.card_fin]
  have hab := degree_one_lines_inter_bound hm (hW h₀.1) (hW h₁.1) hind
  have hSum := Submodule.finrank_sup_add_finrank_inf_eq A B
  have hPrefix : A ⊔ B ≤ prefixNat p :=
    sup_le (line_le_prefix M h₀.2) (line_le_prefix M h₁.2)
  have hInf := Submodule.finrank_mono (inf_le_inf_left W hPrefix)
  have hline (z : V) (hz : z ∈ W) :
      subP1 M (Submodule.span F {z}) ≤ subP1 M W := by
    have hspan := (Submodule.span_singleton_le_iff_mem z W).mpr hz
    exact sup_le_sup (sup_le_sup hspan (Submodule.map_mono hspan)) (Submodule.map_mono hspan)
  have hWle : W ≤ subP1 M W := le_trans le_sup_left le_sup_left
  have hSup : finrank F ↥(W ⊔ (A ⊔ B)) ≤ finrank F (subP1 M W) :=
    Submodule.finrank_mono (sup_le hWle (sup_le (hline h h₀.1) (hline h' h₁.1)))
  have hDim := Submodule.finrank_sup_add_finrank_inf_eq W (A ⊔ B)
  change finrank F ↥(A ⊓ B) ≤ 1 at hab
  omega

/-- T-63, K39b. A defect of at least two forces three dimensions of growth. -/
theorem large_s_defect (hm : Moves alg M) (hpos : 2 ≤ s M) : 3 ≤ v M := by
  have hdim : 2 ≤ finrank F (V0 M) := by
    unfold s at hpos
    omega
  have hGrowth := degree_two_growth hm (V0 M) (famV0_V0_le_f0N M) hdim
  have hH := Submodule.finrank_mono (famV0_subP1_le M)
  unfold v n s
  omega

#print axioms degree_two_independent
#print axioms degree_one_lines_inter_bound
#print axioms degree_two_growth
#print axioms large_s_defect

end YangBounds.Slope.Brent
