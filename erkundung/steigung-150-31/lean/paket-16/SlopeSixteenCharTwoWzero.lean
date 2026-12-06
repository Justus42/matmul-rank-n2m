module

public import YangBounds.SlopeSixteenCharTwoYline

@[expose] public section

/-! # `C16`, `w = 0`: the presentation `H = WP₁` without a gcd argument

Prose source: `erkundung/char2-allgemein/chatgpt-c16-char2-abschluss.md`, §1.1 (first part:
`w = 0 ⇒ dim WP₁ = 7`). The prose uses the polynomial ring `F[X₀, X₁, X₂]` (primitive cross
products, gcd). Here the step is done with linear algebra and the existing growth and
independence theorems:

* `det_cubic`: `p ↦ det(Σ pᵢXᵢ)` is a cubic form (`toP10`).
* `syz_proj_not_inj` (determinant trick): if `dim WP₁ ≤ 6`, then for every `μ` some nonzero
  linear syzygy `(x₀, x₁, x₂)` of `W` has `Σ μᵢxᵢ = 0`. Otherwise `x ↦ Σ μᵢxᵢ` is an isomorphism
  from the syzygies onto `W`, its inverse gives matrices `Xᵢ` with `Σ μᵢXᵢ = 1`, and the
  cubic `det(X₀ + a₁X₁ + a₂X₂)` kills every vector of `W` (adjugate); `cubic_form_zero` forces
  the cubic to vanish, against its value `1` at `μ`.
* `false_of_syz_of_Isp_zero`: with `I = 0`, four such syzygies (`μ = e₂, e₁, e₁ − e₂,
  c e₁ − e₂`, `c ∉ {0, 1}`) are either four independent syzygies (against `dim Syz(W) ≤ 3`,
  from `syz_bound` and `degree_two_growth`) or three independent syzygies over a plane `X ⊂ W`
  (against `dim Syz(X) ≤ 1` and `dim W/X = 1`).
* `H_le_WP1_of_w0`: `w = 0`, `dim H = 7`, `dim W = 3` ⇒ `H ⊆ WP₁`.
* `c16_w0_R0_false`, `c16_w0_R1_DE_eq_DH'`: the two presentation-conditional theorems of
  `SlopeSixteenCharTwoClose` without the hypothesis `H ⊆ WP₁`.
* `c16_B3_char_two_R0_false`: `B = 3`, characteristic 2, `FiberProp`: no good direction with
  `R = 0`.
* `syz_pair_triple_mem_DH`: the construction (A12) of §1.3 in the frame. -/

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open R328 (cLam lVec)

universe v

section DetCubic

variable {K : Type*} [Field K]

theorem toP10_add' (c c' : Fin 10 → K) : toP10 (c + c') = toP10 c + toP10 c' := by
  simp [toP10, map_add]
  ring

theorem toP10_sub' (c c' : Fin 10 → K) : toP10 (c - c') = toP10 c - toP10 c' := by
  simp [toP10, map_sub]
  ring

/-- `p ↦ det(Σ pᵢXᵢ)` is a cubic form. -/
theorem det_cubic (X : Fin 3 → Matrix (Fin 3) (Fin 3) K) :
    ∃ c : Fin 10 → K, ∀ p : Fin 3 → K,
      MvPolynomial.eval p (toP10 c) = (∑ i, p i • X i).det := by
  let l : Fin 3 → Fin 3 → Fin 3 → K := fun k j i => X i k j
  refine ⟨lqCoeff (l 0 0) (llCoeff (l 1 1) (l 2 2)) - lqCoeff (l 0 0) (llCoeff (l 1 2) (l 2 1))
    - lqCoeff (l 0 1) (llCoeff (l 1 0) (l 2 2)) + lqCoeff (l 0 1) (llCoeff (l 1 2) (l 2 0))
    + lqCoeff (l 0 2) (llCoeff (l 1 0) (l 2 1)) - lqCoeff (l 0 2) (llCoeff (l 1 1) (l 2 0)),
    fun p => ?_⟩
  simp only [toP10_add', toP10_sub', toP10_lqCoeff, toP6_llCoeff, map_add, map_sub, map_mul]
  rw [Matrix.det_fin_three]
  simp only [toP3, Fin.sum_univ_three, map_add, map_mul, MvPolynomial.eval_C,
    MvPolynomial.eval_X, Matrix.smul_apply, smul_eq_mul, l, Matrix.sum_apply]
  ring

end DetCubic

section SyzW

variable {k : Type v} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r}
variable {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N

variable (M) in
/-- The linear syzygies of `W = V₀`. -/
abbrev SyzW : Submodule F (Fin 3 → V) := cube (V0 M) ⊓ LinearMap.ker (ev3 M)

/-- The determinant trick of §1.1: there is no linear map `ρ : W → Syz(W)` with
`Σ μᵢρ(w)ᵢ = w`. The cubic `det(X₀ + a₁X₁ + a₂X₂)` would kill `W` (adjugate) but take the value
`det(Σ μᵢXᵢ) = 1` at `μ`. -/
theorem no_syz_section (hm : Moves alg M) (hW : finrank F (V0 M) = 3) (μ : Fin 3 → F)
    (ρ : V0 M →ₗ[F] (Fin 3 → V)) (hρS : ∀ w, ρ w ∈ SyzW M)
    (hρμ : ∀ w : V0 M, ∑ i, μ i • ρ w i = (w : V)) : False := by
  classical
  let b := Module.finBasisOfFinrankEq F (V0 M) hW
  have hmem (j i : Fin 3) : ρ (b j) i ∈ V0 M :=
    mem_cube.mp (Submodule.mem_inf.mp (hρS (b j))).1 i
  obtain ⟨X, hX⟩ : ∃ X : Fin 3 → Matrix (Fin 3) (Fin 3) F,
      ∀ i k j, X i k j = b.repr ⟨ρ (b j) i, hmem j i⟩ k := ⟨_, fun _ _ _ => rfl⟩
  have hexp (i j : Fin 3) : ρ (b j) i = ∑ k, X i k j • (b k : V) := by
    have e := congrArg Subtype.val (b.sum_repr ⟨ρ (b j) i, hmem j i⟩)
    rw [Submodule.coe_sum] at e
    simp only [Submodule.coe_smul] at e
    rw [← e]
    simp only [hX]
  have hone : (∑ i, μ i • X i) = 1 := by
    ext k j
    have h1 : (∑ i, μ i • (⟨ρ (b j) i, hmem j i⟩ : V0 M)) = b j :=
      Subtype.ext (by rw [Submodule.coe_sum]; simpa using hρμ (b j))
    have h2 : ∑ i, μ i * b.repr ⟨ρ (b j) i, hmem j i⟩ k = (Finsupp.single j 1 : Fin 3 →₀ F) k := by
      have e := congrArg (fun v => b.repr v k) h1
      simp only [map_sum, map_smul, Finsupp.finsetSum_apply, Finsupp.smul_apply, smul_eq_mul,
        Basis.repr_self] at e
      exact e
    rw [Matrix.sum_apply]
    simp only [Matrix.smul_apply, smul_eq_mul, Matrix.one_apply, hX]
    rw [h2, Finsupp.single_apply]
    by_cases hjk : j = k
    · simp [hjk]
    · simp [hjk, Ne.symm hjk]
  obtain ⟨c, hc⟩ := det_cubic X
  have hb0 : ((b 0 : V0 M) : V) ≠ 0 := fun h0 => b.ne_zero 0 (Subtype.ext h0)
  have hkill : ∀ t, (b 0 : V) t * MvPolynomial.eval (ptv M t) (toP10 c) = 0 := by
    intro t
    rw [hc]
    set A := ∑ i, ptv M t i • X i with hA
    let β : Fin 3 → F := fun k => (b k : V) t
    have hβA : Matrix.vecMul β A = 0 := by
      funext j
      have hz := LinearMap.mem_ker.mp (Submodule.mem_inf.mp (hρS (b j))).2
      rw [ev3_apply] at hz
      have hzt := congrFun hz t
      simp only [Pi.add_apply, Pi.mul_apply, Pi.zero_apply] at hzt
      rw [hexp 0 j, hexp 1 j, hexp 2 j] at hzt
      simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Fin.sum_univ_three] at hzt
      simp only [Matrix.vecMul, dotProduct, Fin.sum_univ_three, hA, Matrix.add_apply,
        Matrix.smul_apply, smul_eq_mul, ptv, β, Matrix.cons_val_zero, Matrix.cons_val_one,
        Matrix.cons_val_two, Matrix.tail_cons, Matrix.head_cons, Pi.zero_apply, one_mul]
      linear_combination hzt
    have hd : A.det • β = 0 := by
      have := congrArg (fun v => Matrix.vecMul v (Matrix.adjugate A)) hβA
      simp only [Matrix.vecMul_vecMul, Matrix.mul_adjugate, Matrix.zero_vecMul] at this
      rw [Matrix.vecMul_smul, Matrix.vecMul_one] at this
      exact this
    have := congrFun hd 0
    simp only [Pi.smul_apply, smul_eq_mul, Pi.zero_apply, β] at this
    rw [mul_comm]
    exact this
  have hc0 := cubic_form_zero hm (b 0).2 hb0 c hkill
  have hμ := hc μ
  rw [hone, Matrix.det_one, hc0] at hμ
  simp [toP10] at hμ

/-- Consequence of `no_syz_section`: if `Syz(W)` has dimension at least `3 = dim W`, then for every
`μ` some nonzero syzygy has `Σ μᵢxᵢ = 0`. -/
theorem syz_proj_not_inj (hm : Moves alg M) (hW : finrank F (V0 M) = 3)
    (hS : 3 ≤ finrank F (SyzW M)) (μ : Fin 3 → F) :
    ∃ x ∈ SyzW M, x ≠ 0 ∧ ∑ i, μ i • x i = 0 := by
  classical
  by_contra hne
  push Not at hne
  have hmemW (x : SyzW M) : ∑ i, μ i • (x : Fin 3 → V) i ∈ V0 M :=
    Submodule.sum_mem _ fun i _ => Submodule.smul_mem _ _
      (mem_cube.mp (Submodule.mem_inf.mp x.2).1 i)
  let π : SyzW M →ₗ[F] V0 M :=
    { toFun := fun x => ⟨∑ i, μ i • (x : Fin 3 → V) i, hmemW x⟩
      map_add' := fun x y => Subtype.ext (by
        simp only [Submodule.coe_add, Pi.add_apply, smul_add, Finset.sum_add_distrib])
      map_smul' := fun a x => Subtype.ext (by
        simp only [Submodule.coe_smul, Pi.smul_apply, RingHom.id_apply, smul_comm (μ _) a,
          ← Finset.smul_sum]) }
  have hinj : Function.Injective π := by
    rw [← LinearMap.ker_eq_bot, eq_bot_iff]
    intro x hx
    rw [LinearMap.mem_ker] at hx
    have h0 : ∑ i, μ i • (x : Fin 3 → V) i = 0 := congrArg Subtype.val hx
    by_contra hx0
    exact hne x x.2 (fun h => hx0 (by rw [Submodule.mem_bot]; exact Subtype.ext h)) h0
  have hdim : finrank F (SyzW M) = finrank F (V0 M) := by
    have := LinearMap.finrank_le_finrank_of_injective hinj
    omega
  have hsurj := (LinearMap.injective_iff_surjective_of_finrank_eq_finrank hdim).mp hinj
  let e := LinearEquiv.ofBijective π ⟨hinj, hsurj⟩
  refine no_syz_section hm hW μ ((SyzW M).subtype.comp e.symm.toLinearMap)
    (fun w => (e.symm w).2) (fun w => ?_)
  have := congrArg Subtype.val (e.apply_symm_apply w)
  exact this

theorem syz_mem {x : Fin 3 → V} (hx : x ∈ SyzW M) (i : Fin 3) : x i ∈ V0 M :=
  mem_cube.mp (Submodule.mem_inf.mp hx).1 i

theorem syz_rel {x : Fin 3 → V} (hx : x ∈ SyzW M) :
    x 0 + aVec M 1 * x 1 + aVec M 2 * x 2 = 0 := by
  have h := LinearMap.mem_ker.mp (Submodule.mem_inf.mp hx).2
  rwa [ev3_apply] at h

theorem syz_ext {x : Fin 3 → V} (hx : x ∈ SyzW M) (h1 : x 1 = 0) (h2 : x 2 = 0) : x = 0 := by
  have h := syz_rel hx
  rw [h1, h2, mul_zero, mul_zero, add_zero, add_zero] at h
  funext i
  fin_cases i
  · exact h
  · exact h1
  · exact h2

theorem solve_smul {E : Type*} [AddCommGroup E] [Module F E] {a b : F} {x y : E} (ha : a ≠ 0)
    (h : a • x + b • y = 0) : x = (-(a⁻¹ * b)) • y := by
  calc x = a⁻¹ • (a • x) := by rw [smul_smul, inv_mul_cancel₀ ha, one_smul]
    _ = a⁻¹ • (-(b • y)) := by rw [eq_neg_of_add_eq_zero_left h]
    _ = (-(a⁻¹ * b)) • y := by rw [smul_neg, smul_smul, neg_smul]

/-- (A9) without primitivity: if `dim W = 3`, `dim Syz(W) ≥ 3` and `I = 0`, contradiction. -/
theorem false_of_syz_of_Isp_zero (hm : Moves alg M) (hW : finrank F (V0 M) = 3)
    (hS : 3 ≤ finrank F (SyzW M)) (hw : finrank F (Isp M) = 0) : False := by
  classical
  have hI : ∀ h : V, h ∈ V0 M → aVec M 1 * h ∈ V0 M → aVec M 2 * h ∈ V0 M → h = 0 := by
    intro h h0 h1 h2
    have hh : h ∈ Isp M := mem_Isp_iff.mpr ⟨h0, h1, h2⟩
    rw [Submodule.finrank_eq_zero.mp hw] at hh
    exact (Submodule.mem_bot F).mp hh
  have hWH : V0 M ≤ H M := fun h hh => (mem_V0_iff.mp hh).1
  have hS3 : finrank F (SyzW M) ≤ 3 := by
    have h1 : finrank F (SyzW M) + finrank F (subP1 M (V0 M)) ≤ 3 * finrank F (V0 M) :=
      syz_bound (V0 M)
    have h2 := degree_two_growth hm (V0 M) hWH (by omega)
    omega
  have hsm (t : F) {x : V} (hx : x ∈ V0 M) : t • x ∈ V0 M := Submodule.smul_mem _ t hx
  -- first syzygy: `μ = (0,0,1)`
  obtain ⟨p, hp, hp0, hpμ⟩ := syz_proj_not_inj hm hW hS ![0, 0, 1]
  simp only [Fin.sum_univ_three, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
    Matrix.head_cons, Matrix.tail_cons, zero_smul, one_smul, zero_add] at hpμ
  set u := p 1 with hu
  have hu0 : u ≠ 0 := fun h => hp0 (syz_ext hp h hpμ)
  have hpr := syz_rel hp
  rw [hpμ, mul_zero, add_zero] at hpr
  have hau : aVec M 1 * u ∈ V0 M := by
    rw [eq_neg_of_add_eq_zero_right hpr]; exact neg_mem (syz_mem hp 0)
  have huW : u ∈ V0 M := syz_mem hp 1
  -- second syzygy: `μ = (0,1,0)`
  obtain ⟨q, hq, hq0, hqμ⟩ := syz_proj_not_inj hm hW hS ![0, 1, 0]
  simp only [Fin.sum_univ_three, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
    Matrix.head_cons, Matrix.tail_cons, zero_smul, one_smul, zero_add, add_zero] at hqμ
  set v := q 2 with hv
  have hv0 : v ≠ 0 := fun h => hq0 (syz_ext hq hqμ h)
  have hqr := syz_rel hq
  rw [hqμ, mul_zero, add_zero] at hqr
  have hav : aVec M 2 * v ∈ V0 M := by
    rw [eq_neg_of_add_eq_zero_right hqr]; exact neg_mem (syz_mem hq 0)
  have hvW : v ∈ V0 M := syz_mem hq 2
  -- third syzygy: `μ = (0,1,-1)`
  obtain ⟨r', hr, hr0, hrμ⟩ := syz_proj_not_inj hm hW hS ![0, 1, -1]
  simp only [Fin.sum_univ_three, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
    Matrix.head_cons, Matrix.tail_cons, zero_smul, one_smul, zero_add, neg_smul] at hrμ
  have hr12 : r' 2 = r' 1 := (add_neg_eq_zero.mp hrμ).symm
  set y := r' 1 with hy
  have hy0 : y ≠ 0 := fun h => hr0 (syz_ext hr h (by rw [hr12, h]))
  have hrr := syz_rel hr
  rw [hr12] at hrr
  have hyW : y ∈ V0 M := syz_mem hr 1
  -- `u` and `v` are independent
  have hA : ∀ a b : F, a • u + b • v = 0 → a = 0 ∧ b = 0 := by
    intro a b hab
    by_cases ha : a = 0
    · rw [ha, zero_smul, zero_add, smul_eq_zero] at hab
      exact ⟨ha, hab.resolve_right hv0⟩
    · exfalso
      have e := solve_smul ha hab
      apply hu0
      apply hI u huW hau
      rw [e, mul_smul_comm]
      exact hsm _ hav
  -- `y` is not a multiple of `u`
  have hB : ∀ a b : F, a • u + b • y = 0 → b = 0 := by
    intro a b hab
    by_contra hb
    have e := solve_smul (a := b) (b := a) (x := y) (y := u) hb (by rw [add_comm]; exact hab)
    apply hy0
    have h1 : aVec M 1 * y ∈ V0 M := by rw [e, mul_smul_comm]; exact hsm _ hau
    refine hI y hyW h1 ?_
    have : aVec M 2 * y = -r' 0 - aVec M 1 * y := by linear_combination hrr
    rw [this]
    exact sub_mem (neg_mem (syz_mem hr 0)) h1
  -- `p, q, r` are independent
  have hpqr : LinearIndependent F ![p, q, r'] := by
    rw [Fintype.linearIndependent_iff]
    intro g hg
    rw [Fin.sum_univ_three] at hg
    have e1 := congrFun hg 1
    have e2 := congrFun hg 2
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons,
      Matrix.tail_cons, Pi.add_apply, Pi.smul_apply, Pi.zero_apply] at e1 e2
    rw [hqμ, smul_zero, add_zero] at e1
    rw [hpμ, smul_zero, zero_add, hr12] at e2
    have g2 := hB _ _ e1
    rw [g2, zero_smul, add_zero, smul_eq_zero] at e1
    rw [g2, zero_smul, add_zero, smul_eq_zero] at e2
    have g0 := e1.resolve_right hu0
    have g1 := e2.resolve_right hv0
    intro i
    fin_cases i
    · exact g0
    · exact g1
    · exact g2
  have hspan_le (D : Submodule F (Fin 3 → V)) (h0 : p ∈ D) (h1 : q ∈ D) (h2 : r' ∈ D) :
      3 ≤ finrank F D := by
    have hle : Submodule.span F (Set.range ![p, q, r']) ≤ D := by
      rw [Submodule.span_le]
      rintro _ ⟨i, rfl⟩
      fin_cases i
      · exact h0
      · exact h1
      · exact h2
    have := Submodule.finrank_mono hle
    rw [finrank_span_eq_card hpqr, Fintype.card_fin] at this
    exact this
  let X := Submodule.span F (Set.range ![u, v])
  have huX : u ∈ X := Submodule.subset_span ⟨0, rfl⟩
  have hvX : v ∈ X := Submodule.subset_span ⟨1, rfl⟩
  have hXW : X ≤ V0 M := by
    rw [Submodule.span_le]
    rintro _ ⟨i, rfl⟩
    fin_cases i
    · exact huW
    · exact hvW
  have hX2 : finrank F X = 2 := by
    rw [finrank_span_eq_card (LinearIndependent.pair_iff.mpr hA), Fintype.card_fin]
  by_cases hyX : y ∈ X
  · -- all of `p, q, r` lie in `D = {x ∈ Syz : x₁, x₂ ∈ X}`, which has dimension at most two
    let f : (Fin 3 → V) →ₗ[F] V ⧸ X := X.mkQ ∘ₗ LinearMap.proj 0
    let D := SyzW M ⊓ (X.comap (LinearMap.proj 1) ⊓ X.comap (LinearMap.proj 2))
    have hD (x : Fin 3 → V) (hx : x ∈ SyzW M) (h1 : x 1 ∈ X) (h2 : x 2 ∈ X) : x ∈ D :=
      Submodule.mem_inf.mpr ⟨hx, Submodule.mem_inf.mpr ⟨h1, h2⟩⟩
    have hpD : p ∈ D := hD p hp huX (by rw [hpμ]; exact X.zero_mem)
    have hqD : q ∈ D := hD q hq (by rw [hqμ]; exact X.zero_mem) hvX
    have hrD : r' ∈ D := hD r' hr hyX (by rw [hr12]; exact hyX)
    have hlow := hspan_le D hpD hqD hrD
    have hsplit := finrank_inf_ker_add D f
    have hker : D ⊓ LinearMap.ker f ≤ cube X ⊓ LinearMap.ker (ev3 M) := by
      intro x hx
      obtain ⟨hxD, hxf⟩ := Submodule.mem_inf.mp hx
      obtain ⟨hxS, hx12⟩ := Submodule.mem_inf.mp hxD
      obtain ⟨hx1, hx2⟩ := Submodule.mem_inf.mp hx12
      have hx0 : x 0 ∈ X := by
        have := LinearMap.mem_ker.mp hxf
        simpa [f, Submodule.Quotient.mk_eq_zero] using this
      refine Submodule.mem_inf.mpr ⟨mem_cube.mpr fun i => ?_, (Submodule.mem_inf.mp hxS).2⟩
      fin_cases i
      · exact hx0
      · exact hx1
      · exact hx2
    have hmap : D.map f ≤ (V0 M).map X.mkQ := by
      rintro _ ⟨x, hx, rfl⟩
      exact ⟨x 0, syz_mem (Submodule.mem_inf.mp hx).1 0, rfl⟩
    have hq1 := YangN3Teil3.finrank_map_mkQ_add (V0 M) X hXW
    have hs1 : finrank F ↥(cube X ⊓ LinearMap.ker (ev3 M)) + finrank F (subP1 M X) ≤
        3 * finrank F X := syz_bound X
    have hg1 := degree_two_growth hm X (hXW.trans hWH) (by omega)
    have m1 := Submodule.finrank_mono hker
    have m2 := Submodule.finrank_mono hmap
    omega
  · -- `u, v, y` independent: the fourth syzygy `μ = (0,c,-1)` gives four independent syzygies
    have hC : ∀ a b d : F, a • u + b • v + d • y = 0 → a = 0 ∧ b = 0 ∧ d = 0 := by
      intro a b d habd
      by_cases hd : d = 0
      · rw [hd, zero_smul, add_zero] at habd
        exact ⟨(hA a b habd).1, (hA a b habd).2, hd⟩
      · exfalso
        apply hyX
        have e := solve_smul hd (b := 1) (y := a • u + b • v) (by rw [one_smul, add_comm]; exact habd)
        rw [e]
        exact X.smul_mem _ (X.add_mem (X.smul_mem _ huX) (X.smul_mem _ hvX))
    let _ : Infinite F := infinite_ratFunc k
    obtain ⟨c, hc⟩ := Infinite.exists_notMem_finset ({0, 1} : Finset F)
    have hc0 : c ≠ 0 := fun h => hc (by simp [h])
    have hc1 : c ≠ 1 := fun h => hc (by simp [h])
    obtain ⟨s', hs, hs0, hsμ⟩ := syz_proj_not_inj hm hW hS ![0, c, -1]
    simp only [Fin.sum_univ_three, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.head_cons, Matrix.tail_cons, zero_smul, zero_add, neg_smul, one_smul] at hsμ
    have hs12 : s' 2 = c • s' 1 := (add_neg_eq_zero.mp hsμ).symm
    have hz0 : s' 1 ≠ 0 := fun h => hs0 (syz_ext hs h (by rw [hs12, h, smul_zero]))
    have h4 : LinearIndependent F ![p, q, r', s'] := by
      rw [Fintype.linearIndependent_iff]
      intro g hg
      rw [Fin.sum_univ_four] at hg
      have e1 := congrFun hg 1
      have e2 := congrFun hg 2
      simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
        Matrix.cons_val_three, Matrix.head_cons, Matrix.tail_cons, Pi.add_apply, Pi.smul_apply,
        Pi.zero_apply] at e1 e2
      rw [hqμ, smul_zero, add_zero] at e1
      rw [hpμ, smul_zero, zero_add, hr12, hs12] at e2
      have e3 : (c * g 0) • u + (-g 1) • v + ((c - 1) * g 2) • y = 0 := by
        have : (c * g 0) • u + (-g 1) • v + ((c - 1) * g 2) • y =
            c • (g 0 • u + g 2 • y + g 3 • s' 1) - (g 1 • v + g 2 • y + g 3 • c • s' 1) := by
          funext t
          simp only [Pi.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
          ring
        rw [this, e1, e2, smul_zero, sub_zero]
      obtain ⟨k0, k1, k2⟩ := hC _ _ _ e3
      have g0 : g 0 = 0 := (mul_eq_zero.mp k0).resolve_left hc0
      have g1 : g 1 = 0 := neg_eq_zero.mp k1
      have g2 : g 2 = 0 := (mul_eq_zero.mp k2).resolve_left (sub_ne_zero.mpr hc1)
      rw [g0, g2, zero_smul, zero_smul, zero_add, zero_add, smul_eq_zero] at e1
      have g3 := e1.resolve_right hz0
      intro i
      fin_cases i
      · exact g0
      · exact g1
      · exact g2
      · exact g3
    have hle : Submodule.span F (Set.range ![p, q, r', s']) ≤ SyzW M := by
      rw [Submodule.span_le]
      rintro _ ⟨i, rfl⟩
      fin_cases i
      · exact hp
      · exact hq
      · exact hr
      · exact hs
    have := Submodule.finrank_mono hle
    rw [finrank_span_eq_card h4, Fintype.card_fin] at this
    omega

/-- (A9): `w = 0` forces `H ⊆ WP₁`. -/
theorem H_le_WP1_of_w0 (hm : Moves alg M) (hn : finrank F (H M) = 7)
    (hW : finrank F (V0 M) = 3) (hw : finrank F (Isp M) = 0) : H M ≤ subP1 M (V0 M) := by
  by_contra hle
  have hmapH : (cube (V0 M)).map (ev3 M) ≤ H M := by
    rintro _ ⟨x, hx, rfl⟩
    have hx' := mem_cube.mp hx
    rw [ev3_apply]
    exact add_mem (add_mem (mem_V0_iff.mp (hx' 0)).1 (mem_V0_iff.mp (hx' 1)).2.1)
      (mem_V0_iff.mp (hx' 2)).2.2
  have hmapP : (cube (V0 M)).map (ev3 M) ≤ subP1 M (V0 M) := by
    rintro _ ⟨x, hx, rfl⟩
    have hx' := mem_cube.mp hx
    rw [ev3_apply]
    refine add_mem (add_mem ?_ ?_) ?_
    · exact Submodule.mem_sup_left (Submodule.mem_sup_left (hx' 0))
    · exact Submodule.mem_sup_left (Submodule.mem_sup_right ⟨x 1, hx' 1, rfl⟩)
    · exact Submodule.mem_sup_right ⟨x 2, hx' 2, rfl⟩
  have hPH : subP1 M (V0 M) ≤ H M := (subP1_le_map_cube (M := M) (V0 M)).trans hmapH
  have hlt : subP1 M (V0 M) < H M := lt_of_le_of_ne hPH (fun e => hle (e ▸ le_rfl))
  have h1 := Submodule.finrank_lt_finrank_of_lt hlt
  have h2 := finrank_inf_ker_add (cube (V0 M)) (ev3 M)
  have h3 := Submodule.finrank_mono hmapP
  rw [finrank_cube, hW] at h2
  exact false_of_syz_of_Isp_zero hm hW (by change 3 ≤ finrank F ↥(cube (V0 M) ⊓ _); omega) hw

/-- §1.2, `w = 0`, `R = 0`, characteristic 2, now without the presentation hypothesis:
`H ⊆ WP₁` follows from `w = 0` by `H_le_WP1_of_w0`. -/
theorem c16_w0_R0_false (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0)
    (hg : g M = 0) (hd : d M = 1) (hn : n M = 7) (hsv : s M = 3) (hB : bE M = 3)
    (hw : finrank F (Isp M) = 0) {l : Fin 2 → F} (hgood : GoodDirection M l)
    (hR : rE M l = 0) : False := by
  have hn' : finrank F (H M) = 7 := by
    have : n M = (finrank F (H M) : ℤ) := rfl
    omega
  have hs' : finrank F (V0 M) = 3 := by
    have : s M = (finrank F (V0 M) : ℤ) := rfl
    omega
  exact c16_w0_R0_false_of_WP1 hm hs hTwo hg hd hn hsv hB (H_le_WP1_of_w0 hm hn' hs' hw)
    hgood hR

/-- (A11), `w = 0`, `R = 1`, characteristic 2, without the presentation hypothesis. -/
theorem c16_w0_R1_DE_eq_DH' (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0)
    (hg : g M = 0) (hd : d M = 1) (hn : n M = 7) (hsv : s M = 3) (hB : bE M = 3)
    (hw : finrank F (Isp M) = 0) (hu : uDim M = 2) (hq : qDim M = 1)
    (hEE : finrank F (EE M) = 1) : DE M = DH M := by
  have hn' : finrank F (H M) = 7 := by
    have : n M = (finrank F (H M) : ℤ) := rfl
    omega
  have hs' : finrank F (V0 M) = 3 := by
    have : s M = (finrank F (V0 M) : ℤ) := rfl
    omega
  exact c16_w0_R1_DE_eq_DH hm hs hTwo hg hd hn hsv hB (H_le_WP1_of_w0 hm hn' hs' hw) hu hq hEE

/-- `B = 3`, characteristic 2, `FiberProp`: no good direction has `R = 0`
(`c16_B3_char_two_w_zero` gives `w = 0`, then `c16_w0_R0_false`). -/
theorem c16_B3_char_two_R0_false (hm : Moves alg M) (hs : Scaled M) (hF : FiberProp M)
    (hTwo : (2 : F) = 0) (hg : g M = 0) (hd : d M = 1) (hn : n M = 7) (hsv : s M = 3)
    (hB : bE M = 3) {l : Fin 2 → F} (hgood : GoodDirection M l) (hR : rE M l = 0) : False :=
  c16_w0_R0_false hm hs hTwo hg hd hn hsv hB
    (c16_B3_char_two_w_zero hm hs hF hTwo hg hd hn hsv hB) hgood hR

/-- `c16_B3_char_two_R0_false` with the fibre property of the moving frame from that of `alg`. -/
theorem c16_B3_char_two_R0_false_of_alg (hsa : Scaled alg) (hfa : FiberProp alg)
    (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : F) = 0) (hg : g M = 0) (hd : d M = 1)
    (hn : n M = 7) (hsv : s M = 3) (hB : bE M = 3) {l : Fin 2 → F}
    (hgood : GoodDirection M l) (hR : rE M l = 0) : False :=
  c16_B3_char_two_R0_false hm hs (moving_fiberProp hsa hfa hs hm) hTwo hg hd hn hsv hB hgood hR

/-- (A12) in the frame, any characteristic: two syzygies `x, y` of `W` and coefficient vectors
`r, s` with `Σᵢ (rᵢxᵢ + sᵢyᵢ) = 0` give a triple of `D_H`. Its entries are the evaluated
coefficients of `X₀², X₁², X₂²` in `Q_r·L_x + Q_s·L_y` with `Q_r = r₀X₁X₂ + r₁X₀X₂ + r₂X₀X₁`. -/
theorem syz_pair_triple_mem_DH {x y : Fin 3 → V} (hx : x ∈ SyzW M) (hy : y ∈ SyzW M)
    (r s : Fin 3 → F) (hrs : ∑ i, (r i • x i + s i • y i) = 0) :
    ∃ e ∈ DH M,
      (e 0 : V) = r 2 • (aVec M 1 * x 0) + r 1 • (aVec M 2 * x 0) +
        s 2 • (aVec M 1 * y 0) + s 1 • (aVec M 2 * y 0) ∧
      (e 1 : V) = r 2 • x 1 + r 0 • (aVec M 2 * x 1) + s 2 • y 1 + s 0 • (aVec M 2 * y 1) ∧
      (e 2 : V) = r 1 • x 2 + r 0 • (aVec M 1 * x 2) + s 1 • y 2 + s 0 • (aVec M 1 * y 2) := by
  have hxm (i : Fin 3) := mem_V0_iff.mp (syz_mem hx i)
  have hym (i : Fin 3) := mem_V0_iff.mp (syz_mem hy i)
  have m0 : r 2 • (aVec M 1 * x 0) + r 1 • (aVec M 2 * x 0) +
      s 2 • (aVec M 1 * y 0) + s 1 • (aVec M 2 * y 0) ∈ H M :=
    add_mem (add_mem (add_mem (Submodule.smul_mem _ _ (hxm 0).2.1)
      (Submodule.smul_mem _ _ (hxm 0).2.2)) (Submodule.smul_mem _ _ (hym 0).2.1))
      (Submodule.smul_mem _ _ (hym 0).2.2)
  have m1 : r 2 • x 1 + r 0 • (aVec M 2 * x 1) + s 2 • y 1 + s 0 • (aVec M 2 * y 1) ∈ H M :=
    add_mem (add_mem (add_mem (Submodule.smul_mem _ _ (hxm 1).1)
      (Submodule.smul_mem _ _ (hxm 1).2.2)) (Submodule.smul_mem _ _ (hym 1).1))
      (Submodule.smul_mem _ _ (hym 1).2.2)
  have m2 : r 1 • x 2 + r 0 • (aVec M 1 * x 2) + s 1 • y 2 + s 0 • (aVec M 1 * y 2) ∈ H M :=
    add_mem (add_mem (add_mem (Submodule.smul_mem _ _ (hxm 2).1)
      (Submodule.smul_mem _ _ (hxm 2).2.1)) (Submodule.smul_mem _ _ (hym 2).1))
      (Submodule.smul_mem _ _ (hym 2).2.1)
  refine ⟨![⟨_, m0⟩, ⟨_, m1⟩, ⟨_, m2⟩], ?_, rfl, rfl, rfl⟩
  rw [DH, LinearMap.mem_ker, diagEval_apply]
  have ex := syz_rel hx
  have ey := syz_rel hy
  funext t
  have ext := congrFun ex t
  have eyt := congrFun ey t
  have ert := congrFun hrs t
  simp only [Fin.sum_univ_three, Pi.add_apply, Pi.smul_apply, Pi.mul_apply, smul_eq_mul,
    Pi.zero_apply] at ext eyt ert
  simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons,
    Matrix.tail_cons, Pi.add_apply, Pi.smul_apply, Pi.mul_apply, smul_eq_mul, Pi.zero_apply]
  linear_combination
    (r 0 * aVec M 1 t * aVec M 2 t + r 1 * aVec M 2 t + r 2 * aVec M 1 t) * ext +
    (s 0 * aVec M 1 t * aVec M 2 t + s 1 * aVec M 2 t + s 2 * aVec M 1 t) * eyt -
    aVec M 1 t * aVec M 2 t * ert

end SyzW

end YangBounds.Slope.Brent
open YangBounds.Slope.Brent in
#print axioms toP10_add'
open YangBounds.Slope.Brent in
#print axioms toP10_sub'
open YangBounds.Slope.Brent in
#print axioms det_cubic
open YangBounds.Slope.Brent in
#print axioms no_syz_section
open YangBounds.Slope.Brent in
#print axioms syz_proj_not_inj
open YangBounds.Slope.Brent in
#print axioms syz_mem
open YangBounds.Slope.Brent in
#print axioms syz_rel
open YangBounds.Slope.Brent in
#print axioms syz_ext
open YangBounds.Slope.Brent in
#print axioms solve_smul
open YangBounds.Slope.Brent in
#print axioms false_of_syz_of_Isp_zero
open YangBounds.Slope.Brent in
#print axioms H_le_WP1_of_w0
open YangBounds.Slope.Brent in
#print axioms c16_w0_R0_false
open YangBounds.Slope.Brent in
#print axioms c16_w0_R1_DE_eq_DH'
open YangBounds.Slope.Brent in
#print axioms c16_B3_char_two_R0_false
open YangBounds.Slope.Brent in
#print axioms c16_B3_char_two_R0_false_of_alg
open YangBounds.Slope.Brent in
#print axioms syz_pair_triple_mem_DH
