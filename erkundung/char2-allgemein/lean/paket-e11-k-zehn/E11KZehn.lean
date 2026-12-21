module

public import YangBounds.E11Kubik
public import YangBounds.SlopeTwentyOne

@[expose] public section

/-! # The case `k = 10` of E₁₁: the error triples and the injectivity of `Θ` on `T`

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source: `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §3, paragraphs four and five
(the error triples `u(h)`, `w(h)` and the final contradiction). Notation: `H = D_N`, `U = K′ ∩ F^Ω`,
`ℓ = dim M_Y` (main tree, `Slope.Brent.ell`), `δᵢ(h) = π(aᵢh) + bᵢh` (Astra's `p(h) − bh`, sign
for arbitrary characteristic).

* `map_cross_eq`, `syz_S_eq_cross`: every `a`-syzygy in `S³` is `a × j` with `j ∈ J³`
  (image rank `33 − 4 = 29 = 3 dim S − dim C`).
* `ell_eq_zero`: in the E₁₁ frame with `u = 2` the pair dimension `ℓ` vanishes (`ℓ₀ = 0`).
* `pair_mem_U`: if `ℓ = 0`, both components of every pair in `D` lie in `U`.
* `SyzU`: every `a`-syzygy `s ∈ U³` (`Σ aᵢsᵢ = 0`) vanishes.
* `errors_zero`: with `ℓ = 0` and `SyzU`, `u_λ(h) = w_λ(h) = 0` for the two coordinate
  directions, via the triples `a × δ(h)` and `b × δ(h)`.
* `delta_zero_on_Om`: then `π(aᵢh) = −bᵢh` on `Ω` for every `h ∈ H` (Astra: `p(h) = bh`).
* `relation_zero`: then no nonzero linear relation `Σ aᵢjᵢ = 0` with `jᵢ ∈ H` exists
  (`Θ` is injective on `T`).
* `k10_excluded`: the case `(k, L, u) = (10, 18, 2)` contradicts `SyzU`.
* `Tsp_le_HP1`, `mem_HP1_of_cross`: `T = a × H³ ⊆ (HP₁)³`, and `a × j ∈ (HP₂)³` forces
  `j ∈ (HP₁)³`.
* `CrossU`, `CrossY`: `a × j ∈ U³` (`j ∈ J³`) vanishes, resp. Astra's rank-13 statement
  `j ∈ (HP₁)³`, `(a × j)_Y = 0` ⇒ `a × j = 0`. `CrossU ⇒ SyzU`; in the case `(10, 18, 2)`
  `CrossY ⇒ CrossU`. `CrossY` is the remaining input (Astra §3, paragraphs two and three).
* `a_binary_on_Y`: on `Y` the vector `a(t)` is a binary point with `a₀ = 1`.
* `e11_k11_of_syzU`, `e11_k11_of_crossU`, `e11_k11_of_crossY`: over binary coefficients, with
  the respective input in the case `k = 10`, only `(k, L) = (11, 21)` remains. -/

noncomputable section

namespace YangBounds.E11KZehn

open Module S4BedingterAusschluss K327 Fam Fam3
open MovingFrame (mulP1 HP Hsp Tsp piU mem_Hsp mem_piU)
open Slope.Brent (uOnH wOnH piA1 piA2 mixSyz brentU brentQ)
open R328 (Dsp Gmap Usp cLam lVec)

universe u

/-! ## Syzygies in `S³` are cross products -/

section Cross

variable {K : Type*} [Field K] {A : Type*} [CommRing A] [Algebra K A] [FiniteDimensional K A]
  {a : Fin 3 → A}

open MovingFrame (cross_mem_Tsp finrank_map_add_inf_ker finrank_piU
  finrank_Tsp lin_apply)

/-- The kernel of `a×` on `J³` embeds into `H` by `j ↦ j₀` (a kernel triple is `j₀ a`). -/
theorem finrank_ker_cross_le (h0 : a 0 = 1) (J : Submodule K A) :
    finrank K ↥(piU 3 J ⊓ LinearMap.ker (MovingFrame.cross K a)) ≤ finrank K (Hsp a J) := by
  set W := piU 3 J ⊓ LinearMap.ker (MovingFrame.cross K a)
  have key (j : Fin 3 → A) (hj : j ∈ W) : j 1 = a 1 * j 0 ∧ j 2 = a 2 * j 0 := by
    have hc : MovingFrame.cross K a j = 0 := hj.2
    have e1 := congrFun hc 1
    have e2 := congrFun hc 2
    simp only [MovingFrame.cross_apply, Matrix.cons_val, Pi.zero_apply, h0, one_mul] at e1 e2
    exact ⟨by linear_combination e2, by linear_combination -e1⟩
  have hmap : W.map (LinearMap.proj (R := K) (φ := fun _ : Fin 3 => A) 0) ≤ Hsp a J := by
    rintro _ ⟨j, hj, rfl⟩
    have hm := mem_piU.1 hj.1
    obtain ⟨k1, k2⟩ := key j hj
    refine mem_Hsp.2 ⟨hm 0, fun i => ?_⟩
    fin_cases i
    · simpa [h0] using hm 0
    · simpa [← k1] using hm 1
    · simpa [← k2] using hm 2
  have hker : W ⊓ LinearMap.ker (LinearMap.proj (R := K) (φ := fun _ : Fin 3 => A) 0) = ⊥ := by
    rw [eq_bot_iff]
    rintro j ⟨hj, hz⟩
    have hz' : j 0 = 0 := hz
    obtain ⟨k1, k2⟩ := key j hj
    rw [Submodule.mem_bot]
    funext i
    fin_cases i
    · exact hz'
    · simp [k1, hz']
    · simp [k2, hz']
  have hr := finrank_map_add_inf_ker (LinearMap.proj (R := K) (φ := fun _ : Fin 3 => A) 0) W
  rw [hker, finrank_bot] at hr
  have := Submodule.finrank_mono hmap
  omega

/-- **Every `a`-syzygy in `(J·P₁)³` is a cross product** `a × j` with `j ∈ J³`, as soon as
`dim T(J·P₁) + dim H ≤ 3 dim J` (Astra §3, fourth paragraph: image rank `3m − 4`, equal to
`3 dim S − dim C`). -/
theorem map_cross_eq (h0 : a 0 = 1) (J : Submodule K A)
    (hdim : finrank K (Tsp a (mulP1 a J)) + finrank K (Hsp a J) ≤ 3 * finrank K J) :
    (piU 3 J).map (MovingFrame.cross K a) = Tsp a (mulP1 a J) := by
  have hle : (piU 3 J).map (MovingFrame.cross K a) ≤ Tsp a (mulP1 a J) := by
    rintro _ ⟨h, hh, rfl⟩
    exact cross_mem_Tsp hh
  have hr := finrank_map_add_inf_ker (MovingFrame.cross K a) (piU 3 J)
  rw [finrank_piU] at hr
  have hk := finrank_ker_cross_le h0 J
  exact Submodule.eq_of_le_of_finrank_le hle (by omega)

end Cross

/-! ## Pairs in `D` lie in `U` when `ℓ = 0` -/

section Pairs

variable {K : Type u} [Field K] {m r : ℕ} (M : BilinearAlgorithm K 3 2 m r)

local notation "V" => (Fin r → K)

/-- If `ℓ = dim M_Y = 0`, then for every pair `(x, y) ∈ D` the `Y`-part of `x` vanishes. -/
theorem fst_Y_zero (hℓ : Slope.Brent.ell M = 0) {p : V × V} (hp : p ∈ Dsp M) :
    onSet (Yset M) p.1 = 0 := by
  obtain ⟨⟨hx, hy⟩, hY⟩ := (Slope.Brent.mem_Dsp' M).1 hp
  have hmem : onSet (Yset M) p.1 ∈ Slope.Brent.MY M := by
    refine ⟨⟨p.1, hx, rfl⟩, ?_⟩
    change bVec M 0 * onSet (Yset M) p.1 ∈ Slope.Brent.CY M
    have e : bVec M 0 * onSet (Yset M) p.1 = onSet (Yset M) p.2 := by
      rw [← Slope.Brent.onSet_mul]
      have h2 := hY
      rw [map_sub] at h2
      exact sub_eq_zero.mp h2
    rw [e]
    exact ⟨p.2, decomp_Kprime_le_Kpp M hy, rfl⟩
  have hbot : Slope.Brent.MY M = ⊥ := Submodule.finrank_eq_zero.mp hℓ
  rw [hbot] at hmem
  exact (Submodule.mem_bot K).mp hmem

/-- If `ℓ = 0`, both components of every pair in `D` lie in `U = K′ ∩ F^Ω`. -/
theorem pair_mem_U (hs : Scaled M) (hℓ : Slope.Brent.ell M = 0) {p : V × V}
    (hp : p ∈ Dsp M) : p.1 ∈ Usp M ∧ p.2 ∈ Usp M := by
  obtain ⟨⟨hx, hy⟩, hY⟩ := (Slope.Brent.mem_Dsp' M).1 hp
  have h1 := fst_Y_zero M hℓ hp
  have h2 : onSet (Yset M) p.2 = 0 := by
    have h3 := hY
    rw [map_sub, Slope.Brent.onSet_mul, h1, mul_zero, zero_sub, neg_eq_zero] at h3
    exact h3
  exact ⟨⟨hx, (Slope.Brent.onSet_Om_of_Y_zero M hs h1).1⟩,
    ⟨hy, (Slope.Brent.onSet_Om_of_Y_zero M hs h2).1⟩⟩

/-! ## The error triples -/

local notation "H" => S8.f0N

/-- The syzygy condition on `U³`: every `s ∈ U³` with `Σ aᵢ sᵢ = 0` vanishes. -/
def SyzU : Prop :=
  ∀ s : Fin 3 → V, (∀ i, s i ∈ Usp M) → ∑ i, aVec M i * s i = 0 → s = 0

theorem uOnH_e1 (h : H M) :
    uOnH M ![1, 0] h = piA1 M h - aVec M 1 * R328.piN M h + cVec M 1 * (h : V) := by
  rw [Slope.Brent.uOnH_eq]
  funext t
  simp [lVec, cLam, Pi.add_apply, Pi.sub_apply, Pi.mul_apply]

theorem uOnH_e2 (h : H M) :
    uOnH M ![0, 1] h = piA2 M h - aVec M 2 * R328.piN M h + cVec M 2 * (h : V) := by
  rw [Slope.Brent.uOnH_eq]
  funext t
  simp [lVec, cLam, Pi.add_apply, Pi.sub_apply, Pi.mul_apply]

theorem wOnH_e1 (h : H M) :
    wOnH M ![1, 0] h = bVec M 0 * piA1 M h -
      (aVec M 1 * bVec M 0 + cVec M 1) * R328.piN M h := by
  rw [Slope.Brent.wOnH_eq]
  funext t
  simp [lVec, cLam, Pi.add_apply, Pi.sub_apply, Pi.mul_apply]

theorem wOnH_e2 (h : H M) :
    wOnH M ![0, 1] h = bVec M 0 * piA2 M h -
      (aVec M 2 * bVec M 0 + cVec M 2) * R328.piN M h := by
  rw [Slope.Brent.wOnH_eq]
  funext t
  simp [lVec, cLam, Pi.add_apply, Pi.sub_apply, Pi.mul_apply]

theorem dir_pair_mem (hs : Scaled M) (l : Fin 2 → K) (h : H M) :
    (uOnH M l h, wOnH M l h) ∈ Dsp M :=
  (Slope.Brent.directional_d2 M hs l (Submodule.inclusion (Slope.Brent.f0N_le_HLambda M l) h)).1

/-- **The error triples vanish** (Astra §3, fourth paragraph): with `ℓ = 0` and `SyzU`, the
directional errors `u_λ(h)`, `w_λ(h)` vanish for `λ = (1, 0), (0, 1)`. The triples are
`a × δ(h) = (m(h), −u₂(h), u₁(h))` and `b × δ(h) = (q(h), −w₂(h), w₁(h))`, with `(m, q)` the Brent
pair of the mixed syzygy `(0, a₂h, −a₁h)`, and `a · (b × δ) = −b · (a × δ)`. -/
theorem errors_zero (hs : Scaled M) (hℓ : Slope.Brent.ell M = 0) (hU : SyzU M) (h : H M) :
    uOnH M ![1, 0] h = 0 ∧ uOnH M ![0, 1] h = 0 ∧
      wOnH M ![1, 0] h = 0 ∧ wOnH M ![0, 1] h = 0 := by
  have h0 := decomp_aVec_zero M hs
  have p1 := pair_mem_U M hs hℓ (dir_pair_mem M hs ![1, 0] h)
  have p2 := pair_mem_U M hs hℓ (dir_pair_mem M hs ![0, 1] h)
  have pm := pair_mem_U M hs hℓ (Slope.Brent.brent_pair_mem M hs (mixSyz M h))
  -- the triple `a × δ`
  have hs1 := hU ![brentU M (mixSyz M h), -uOnH M ![0, 1] h, uOnH M ![1, 0] h] (by
    intro i
    fin_cases i
    · exact pm.1
    · exact (Usp M).neg_mem p2.1
    · exact p1.1) (by
    rw [Fin.sum_univ_three]
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.head_cons, Matrix.tail_cons]
    rw [Slope.Brent.brentU_mix M hs, uOnH_e1, uOnH_e2, h0]
    funext t
    simp only [cVec, Pi.add_apply, Pi.sub_apply, Pi.mul_apply, Pi.neg_apply, Pi.one_apply,
      Pi.zero_apply]
    ring)
  have em := congrFun hs1 0
  have eu2 := congrFun hs1 1
  have eu1 := congrFun hs1 2
  simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons,
    Matrix.tail_cons, Pi.zero_apply, neg_eq_zero] at em eu2 eu1
  -- the triple `b × δ`
  have hs2 := hU ![brentQ M (mixSyz M h), -wOnH M ![0, 1] h, wOnH M ![1, 0] h] (by
    intro i
    fin_cases i
    · exact pm.2
    · exact (Usp M).neg_mem p2.2
    · exact p1.2) (by
    rw [Fin.sum_univ_three]
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.head_cons, Matrix.tail_cons]
    have k1 := uOnH_e1 M h
    have k2 := uOnH_e2 M h
    have km := Slope.Brent.brentU_mix M hs h
    rw [eu1] at k1
    rw [eu2] at k2
    rw [em] at km
    rw [Slope.Brent.brentQ_mix, wOnH_e1, wOnH_e2, h0]
    funext t
    have k1t := congrFun k1 t
    have k2t := congrFun k2 t
    have kmt := congrFun km t
    simp only [cVec, Pi.add_apply, Pi.sub_apply, Pi.mul_apply, Pi.neg_apply, Pi.one_apply,
      Pi.zero_apply] at k1t k2t kmt ⊢
    linear_combination bVec M 0 t * kmt - bVec M 1 t * k2t + bVec M 2 t * k1t)
  have ew2 := congrFun hs2 1
  have ew1 := congrFun hs2 2
  simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons,
    Matrix.tail_cons, Pi.zero_apply, neg_eq_zero] at ew2 ew1
  exact ⟨eu1, eu2, ew1, ew2⟩

/-- On `Ω` not both minors `c₁`, `c₂` vanish. -/
theorem c_ne_zero_on_Om (hs : Scaled M) {t : Fin r} (ht : t ∈ Om M) :
    cVec M 1 t ≠ 0 ∨ cVec M 2 t ≠ 0 := by
  by_contra hc
  push Not at hc
  have h1 := ((scaled_basics_gen M hs).2.2.2.2 t).mpr hc
  have h2 := satzG_mem_Om.mp ht
  omega

/-- **`p(h) = −bh` on `Ω`** (Astra §3, fifth paragraph, first sentence): from the vanishing
errors, `π(h) + b₀h`, `π(a₁h) + b₁h` and `π(a₂h) + b₂h` vanish on `Ω`. -/
theorem delta_zero_on_Om (hs : Scaled M) (hℓ : Slope.Brent.ell M = 0) (hU : SyzU M) (h : H M)
    {t : Fin r} (ht : t ∈ Om M) :
    R328.piN M h t + bVec M 0 t * (h : V) t = 0 ∧
      piA1 M h t + bVec M 1 t * (h : V) t = 0 ∧
      piA2 M h t + bVec M 2 t * (h : V) t = 0 := by
  obtain ⟨u1, u2, w1, w2⟩ := errors_zero M hs hℓ hU h
  have k1 := congrFun (uOnH_e1 M h) t
  have k2 := congrFun (uOnH_e2 M h) t
  have k3 := congrFun (wOnH_e1 M h) t
  have k4 := congrFun (wOnH_e2 M h) t
  rw [u1] at k1; rw [u2] at k2; rw [w1] at k3; rw [w2] at k4
  simp only [Pi.add_apply, Pi.sub_apply, Pi.mul_apply, Pi.zero_apply] at k1 k2 k3 k4
  -- `cᵢ δ₀ = 0`
  have c1 : cVec M 1 t * (R328.piN M h t + bVec M 0 t * (h : V) t) = 0 := by
    simp only [cVec, Pi.sub_apply, Pi.mul_apply] at k1 k3 ⊢
    linear_combination (-(bVec M 0 t)) * k1 + k3
  have c2 : cVec M 2 t * (R328.piN M h t + bVec M 0 t * (h : V) t) = 0 := by
    simp only [cVec, Pi.sub_apply, Pi.mul_apply] at k2 k4 ⊢
    linear_combination (-(bVec M 0 t)) * k2 + k4
  have d0 : R328.piN M h t + bVec M 0 t * (h : V) t = 0 := by
    rcases c_ne_zero_on_Om M hs ht with hc | hc
    · exact (mul_eq_zero.mp c1).resolve_left hc
    · exact (mul_eq_zero.mp c2).resolve_left hc
  refine ⟨d0, ?_, ?_⟩
  · simp only [cVec, Pi.sub_apply, Pi.mul_apply] at k1
    linear_combination -k1 + aVec M 1 t * d0
  · simp only [cVec, Pi.sub_apply, Pi.mul_apply] at k2
    linear_combination -k2 + aVec M 2 t * d0

/-! ## No linear relation on `H` -/

/-- **No linear relation** (Astra §3, fifth paragraph): if `π(aᵢh) = −bᵢh` on `Ω` for all
`h ∈ H`, then every `j ∈ H³` with `Σ aᵢjᵢ = 0` vanishes, since `Θ(j) = 0` and `Θ` is injective
on `T`. -/
theorem relation_zero (hs : Scaled M)
    (hδ : ∀ h : H M, ∀ t ∈ Om M, R328.piN M h t + bVec M 0 t * (h : V) t = 0 ∧
      piA1 M h t + bVec M 1 t * (h : V) t = 0 ∧ piA2 M h t + bVec M 2 t * (h : V) t = 0)
    {j : Fin 3 → V} (hj : ∀ i, j i ∈ H M) (hsum : j 0 + aVec M 1 * j 1 + aVec M 2 * j 2 = 0) :
    j = 0 := by
  have hJ (i : Fin 3) : j i ∈ Jspace M := famV0_f0N_le_J M (hj i)
  have hT : j ∈ J30 M := (mem_J30 M).2 ⟨hJ, hsum⟩
  -- `π` of the relation
  have hpi : R328.piN M ⟨j 0, hj 0⟩ + piA1 M ⟨j 1, hj 1⟩ + piA2 M ⟨j 2, hj 2⟩ = 0 := by
    rw [R328.piN_apply, Slope.Brent.piA1, Slope.Brent.piA2, ← map_add, ← map_add]
    have e : (⟨j 0, famV0_f0N_le_J M (hj 0)⟩ : Jspace M) +
        ⟨aVec M 1 * j 1, (Slope.Brent.mem_H_parts M ⟨j 1, hj 1⟩).2.1⟩ +
        ⟨aVec M 2 * j 2, (Slope.Brent.mem_H_parts M ⟨j 2, hj 2⟩).2.2⟩ = 0 :=
      Subtype.ext hsum
    rw [e, map_zero]
  have hθ : Theta M j = 0 := by
    rw [Theta_apply, Fin.sum_univ_three]
    funext t
    simp only [Pi.add_apply, Pi.mul_apply, Pi.zero_apply]
    by_cases ht : t ∈ Om M
    · obtain ⟨d0, -, -⟩ := hδ ⟨j 0, hj 0⟩ t ht
      obtain ⟨-, d1, -⟩ := hδ ⟨j 1, hj 1⟩ t ht
      obtain ⟨-, -, d2⟩ := hδ ⟨j 2, hj 2⟩ t ht
      have e := congrFun hpi t
      simp only [Pi.add_apply, Pi.zero_apply] at e d0 d1 d2
      linear_combination d0 + d1 + d2 - e
    · have c1 := Slope.Brent.cVec_zero_off_Om M hs ht 1
      have c2 := Slope.Brent.cVec_zero_off_Om M hs ht 2
      have e := congrFun hsum t
      simp only [cVec, Pi.sub_apply, Pi.mul_apply, Pi.add_apply, Pi.zero_apply] at c1 c2 e
      linear_combination c1 * j 1 t + c2 * j 2 t + bVec M 0 t * e
  exact (decomp_gen M hs).2.2.2.1 hT (J30 M).zero_mem (by rw [hθ, map_zero])

end Pairs

/-! ## The points of `Y` in the moving frame -/

section Points

variable {k : Type u} [Field k] {m r : ℕ} {alg : BilinearAlgorithm k 3 2 m r}
  {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

theorem idem_cases (hbin : ∀ x : k, x * x = x) (x : k) : x = 0 ∨ x = 1 := by
  have h := hbin x
  have : x * (x - 1) = 0 := by linear_combination h
  rcases mul_eq_zero.mp this with h0 | h1
  · exact Or.inl h0
  · exact Or.inr (sub_eq_zero.mp h1)

/-- **Start of the point decomposition** (Astra §3, second paragraph): for binary coefficients
the left vector `a(t)` at a rank-one position `t ∈ Y` is a binary point, embedded as a constant.
With `a₀ = 1` it is one of the four points `(1, x, y)`, `x, y ∈ {0, 1}`: in this frame
`A₀ + zB₀ ≠ 0` at every position, so the three binary points with first coordinate `0` do not
occur on `Y`. -/
theorem a_binary_on_Y (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M) (hs : Scaled M)
    {t : Fin r} (ht : t ∈ Yset M) (i : Fin 3) :
    ∃ e : k, e * e = e ∧ aVec M i t = algebraMap k (RatFunc k) e := by
  have hY := (Fam.scaled_basics_gen M hs).2.2.2.2 t |>.mp (K327.satzG_mem_Yset.mp ht)
  have hc : cVec M i t = 0 := by
    fin_cases i
    · simp [cVec, decomp_aVec_zero M hs]
    · exact hY.1
    · exact hY.2
  have hl := hm.a0_ne_zero t
  have ha := hm.a_eq i t
  have hb := hm.b_eq i t
  have hb0 := hm.b_eq 0 t
  simp only [cVec, Pi.sub_apply, Pi.mul_apply] at hc
  rw [ha, hb, hb0] at hc
  simp only [Slope.shearedA, Slope.Acoeff, Slope.Bcoeff] at hc hl ha
  set ι := algebraMap k (RatFunc k)
  set α₀ := aVec alg 0 t
  set β₀ := bVec alg 0 t
  set α := aVec alg i t
  set β := bVec alg i t
  -- `β λ = X_i β₀`, hence `β α₀ = α β₀`
  have e1 : ι β * (ι α₀ + Slope.z k * ι β₀) = (ι α + Slope.z k * ι β) * ι β₀ := by
    field_simp at hc
    linear_combination hc
  have e2 : ι (β * α₀) = ι (α * β₀) := by
    rw [map_mul, map_mul]
    linear_combination e1
  have e3 : β * α₀ = α * β₀ := (algebraMap k (RatFunc k)).injective e2
  rcases idem_cases hbin β₀ with h0 | h1
  · -- `β₀ = 0`: then `α₀ = 1`, `β = 0`, `a_i = α`
    have hα₀ : α₀ = 1 := by
      rcases idem_cases hbin α₀ with h | h
      · exfalso; apply hl; simp [h, h0]
      · exact h
    have hβ : β = 0 := by simpa [hα₀, h0] using e3
    refine ⟨α, hbin α, ?_⟩
    rw [ha, hα₀, h0, hβ]
    simp
  · -- `β₀ = 1`: then `α = β α₀`, `a_i = β`
    have hα : α = β * α₀ := by simpa [h1] using e3.symm
    refine ⟨β, hbin β, ?_⟩
    have hne : ι α₀ + Slope.z k ≠ 0 := by simpa [h1] using hl
    rw [ha, hα, h1, map_mul, map_one, mul_one]
    field_simp

end Points

/-! ## E₁₁ -/

section E11

variable {k : Type u} [Field k] {alg : BilinearAlgorithm k 3 2 11 54}
  {M : BilinearAlgorithm (RatFunc k) 3 2 11 54}

local notation "HP₁ᴱ" => mulP1 (aVec M) (Hsp (aVec M) (Jspace M))
local notation "HP₂ᴱ" => mulP1 (aVec M) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M)))

/-- **`ℓ₀ = 0`** (Astra §3, fourth paragraph, "Weil ℓ₀ = 0"): in the E₁₁ frame with `u = 2`,
`ℓ = g + d + q − u = 0`, since `g = 0`, `d = 1`, `q ≤ 1`. -/
theorem ell_eq_zero (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hu : Slope.Brent.uDim M = 2) :
    Slope.Brent.ell M = 0 := by
  obtain ⟨hg, hd, -, -⟩ := E11Bridge.profile_components hP
  have h1 := Slope.Brent.ell_eq M hs
  have h2 := Slope.Brent.qOm_le (M := M) hs
  have hq : (Slope.Brent.qDim M : ℤ) = (Slope.Brent.qOm M : ℤ) := rfl
  omega


variable (M) in
/-- The remaining input: an `a × j` with `j ∈ J³` and all components in `U` vanishes
(Astra §3, third paragraph and the second half of the fourth). -/
def CrossU : Prop :=
  ∀ j ∈ piU 3 (Jspace M), (∀ i, MovingFrame.cross (RatFunc k) (aVec M) j i ∈ Usp M) →
    MovingFrame.cross (RatFunc k) (aVec M) j = 0

/-- In the E₁₁ frame every `a`-syzygy in `S³` is `a × j` with `j ∈ J³` (`29 = 33 − 4`). -/
theorem syz_S_eq_cross (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) :
    (piU 3 (Jspace M)).map (MovingFrame.cross (RatFunc k) (aVec M)) =
      Tsp (aVec M) (mulP1 (aVec M) (Jspace M)) := by
  obtain ⟨h0, -, -, -, -, -, dJ, dS, dC, dH, -, -, -⟩ := E11Bridge.e11_data hm hs hP
  have hT := MovingFrame.finrank_Tsp (K := RatFunc k) (a := aVec M)
    (J := mulP1 (aVec M) (Jspace M))
  rw [dS, dC] at hT
  exact map_cross_eq h0 _ (by rw [dJ, dH]; omega)

/-- `CrossU` gives `SyzU` in the E₁₁ frame. -/
theorem syzU_of_crossU (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hC : CrossU M) : SyzU M := by
  obtain ⟨-, hK, -⟩ := E11Bridge.e11_data hm hs hP
  intro s hsU hsum
  have hsT : s ∈ Tsp (aVec M) (mulP1 (aVec M) (Jspace M)) := by
    refine ⟨mem_piU.2 fun i => ?_, ?_⟩
    · rw [← hK]; exact (hsU i).1
    · change MovingFrame.lin (RatFunc k) (aVec M) s = 0
      rw [MovingFrame.lin_apply]; exact hsum
  rw [← syz_S_eq_cross hm hs hP] at hsT
  obtain ⟨j, hj, rfl⟩ := hsT
  exact hC j hj hsU


/-- In the E₁₁ frame `T = a × H³` (both have dimension `12`), so `T ⊆ (HP₁)³`. -/
theorem Tsp_le_HP1 (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) :
    Tsp (aVec M) (Jspace M) ≤ piU 3 HP₁ᴱ := by
  obtain ⟨h0, -, -, -, -, -, -, -, -, dH, dT, hV, -⟩ := E11Bridge.e11_data hm hs hP
  have hle : (piU 3 (Hsp (aVec M) (Jspace M))).map (MovingFrame.cross (RatFunc k) (aVec M)) ≤
      Tsp (aVec M) (Jspace M) := by
    rintro _ ⟨h, hh, rfl⟩
    exact MovingFrame.Tsp_mono (MovingFrame.mulP1_Hsp_le _) (MovingFrame.cross_mem_Tsp hh)
  have hker : piU 3 (Hsp (aVec M) (Jspace M)) ⊓
      LinearMap.ker (MovingFrame.cross (RatFunc k) (aVec M)) = ⊥ := by
    rw [eq_bot_iff]
    rintro h ⟨hh, hc⟩
    exact (Submodule.mem_bot _).2 (MovingFrame.cross_injective h0 hV hh hc)
  have hr := MovingFrame.finrank_map_add_inf_ker (MovingFrame.cross (RatFunc k) (aVec M))
    (piU 3 (Hsp (aVec M) (Jspace M)))
  rw [hker, finrank_bot, MovingFrame.finrank_piU, dH] at hr
  have heq := Submodule.eq_of_le_of_finrank_le hle (by omega)
  rw [← heq]
  rintro _ ⟨h, hh, rfl⟩
  exact (MovingFrame.cross_mem_Tsp hh).1

/-- **`a × j ∈ (HP₂)³` forces `j ∈ (HP₁)³`** (Astra §3, fourth paragraph): already the
components `1` and `2` suffice. A representation `(a × j)ᵢ = Σ aₗxₗ` with `x ∈ (HP₁)³` gives a
relation in `T ⊆ (HP₁)³`. -/
theorem mem_HP1_of_cross (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) {j : Fin 3 → Fin 54 → RatFunc k} (hj : j ∈ piU 3 (Jspace M))
    (h1 : MovingFrame.cross (RatFunc k) (aVec M) j 1 ∈ HP₂ᴱ)
    (h2 : MovingFrame.cross (RatFunc k) (aVec M) j 2 ∈ HP₂ᴱ) : j ∈ piU 3 HP₁ᴱ := by
  have h0 := decomp_aVec_zero M hs
  have hTle := Tsp_le_HP1 hm hs hP
  have hJ := mem_piU.1 hj
  have hHJ : HP₁ᴱ ≤ Jspace M := MovingFrame.mulP1_Hsp_le _
  rw [← MovingFrame.map_lin (K := RatFunc k)] at h1 h2
  obtain ⟨x, hx, ex⟩ := h2
  obtain ⟨y, hy, ey⟩ := h1
  have hxm := mem_piU.1 hx
  have hym := mem_piU.1 hy
  rw [MovingFrame.lin_apply, Fin.sum_univ_three] at ex ey
  simp only [MovingFrame.cross_apply, Matrix.cons_val, h0, one_mul] at ex ey
  -- the relation from component `2`
  have t2 : ![j 1 - x 0, -j 0 - x 1, -x 2] ∈ Tsp (aVec M) (Jspace M) := by
    refine MovingFrame.mem_Tsp.2 ⟨fun i => ?_, ?_⟩
    · fin_cases i
      · exact Submodule.sub_mem _ (hJ 1) (hHJ (hxm 0))
      · exact Submodule.sub_mem _ (Submodule.neg_mem _ (hJ 0)) (hHJ (hxm 1))
      · exact Submodule.neg_mem _ (hHJ (hxm 2))
    · simp only [Matrix.cons_val, h0, one_mul]
      linear_combination -ex
  -- the relation from component `1`
  have t1 : ![-j 2 - y 0, -y 1, j 0 - y 2] ∈ Tsp (aVec M) (Jspace M) := by
    refine MovingFrame.mem_Tsp.2 ⟨fun i => ?_, ?_⟩
    · fin_cases i
      · exact Submodule.sub_mem _ (Submodule.neg_mem _ (hJ 2)) (hHJ (hym 0))
      · exact Submodule.neg_mem _ (hHJ (hym 1))
      · exact Submodule.sub_mem _ (hJ 0) (hHJ (hym 2))
    · simp only [Matrix.cons_val, h0, one_mul]
      linear_combination -ey
  have u2 := mem_piU.1 (hTle t2)
  have u1 := mem_piU.1 (hTle t1)
  have a0 := u2 0
  have a1 := u2 1
  have a2 := u1 0
  simp only [Matrix.cons_val] at a0 a1 a2
  refine mem_piU.2 fun i => ?_
  fin_cases i
  · have := Submodule.add_mem _ a1 (hxm 1)
    simpa using Submodule.neg_mem _ this
  · simpa using Submodule.add_mem _ a0 (hxm 0)
  · have := Submodule.add_mem _ a2 (hym 0)
    simpa using Submodule.neg_mem _ this

variable (M) in
/-- Astra's rank-13 statement (§3, third paragraph): a triple `j ∈ (HP₁)³` with
`(a × j)_Y = 0` has `a × j = 0`. -/
def CrossY : Prop :=
  ∀ j ∈ piU 3 HP₁ᴱ, (∀ i, onSet (Yset M) (MovingFrame.cross (RatFunc k) (aVec M) j i) = 0) →
    MovingFrame.cross (RatFunc k) (aVec M) j = 0

/-- In the case `(10, 18, 2)`, `CrossY` gives `CrossU` (via `U ⊆ HP₂`). -/
theorem crossU_of_crossY (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank (RatFunc k) HP₁ᴱ = 10) (hL : finrank (RatFunc k) HP₂ᴱ = 18)
    (hu : Slope.Brent.uDim M = 2) (hY : CrossY M) : CrossU M := by
  obtain ⟨-, eU, -⟩ := E11Kubik.e11_k10_sharp (alg := alg) hbin hm hs hP hk hL hu
  have hUle : Usp M ≤ HP₂ᴱ := by rw [← eU]; exact inf_le_left
  intro j hj hjU
  have hj1 := mem_HP1_of_cross hm hs hP hj (hUle (hjU 1)) (hUle (hjU 2))
  exact hY j hj1 fun i => Slope.Brent.onSet_Y_eq_zero_of_KOn M (hjU i).2

/-- **`k = 10` is excluded, given `SyzU`** (Astra §3, paragraphs four and five): in the case
`(k, L, u) = (10, 18, 2)` the syzygy condition on `U³` fails. -/
theorem k10_excluded (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank (RatFunc k) HP₁ᴱ = 10) (hu : Slope.Brent.uDim M = 2) (hU : SyzU M) : False := by
  obtain ⟨-, -, -, -, -, -, -, -, -, dH, -, -, -⟩ := E11Bridge.e11_data hm hs hP
  have hℓ := ell_eq_zero hs hP hu
  have hH := E11Bridge.f0N_eq M hs
  have hδ := fun h t ht => delta_zero_on_Om M hs hℓ hU h (t := t) ht
  have hbot : Tsp (aVec M) (Hsp (aVec M) (Jspace M)) = ⊥ := by
    rw [eq_bot_iff]
    intro j hj
    obtain ⟨hjH, hsum⟩ := MovingFrame.mem_Tsp.1 hj
    have hj' (i : Fin 3) : j i ∈ S8.f0N M := by rw [hH]; exact hjH i
    rw [decomp_aVec_zero M hs, one_mul] at hsum
    exact (Submodule.mem_bot _).2 (relation_zero M hs hδ hj' hsum)
  have hc := MovingFrame.finrank_Tsp (K := RatFunc k) (a := aVec M)
    (J := Hsp (aVec M) (Jspace M))
  rw [hbot, finrank_bot, hk, dH] at hc
  omega

/-- **Only `(11, 21)` remains, given `SyzU` in the case `k = 10`**: for binary coefficients. -/
theorem e11_k11_of_syzU (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hU : finrank (RatFunc k) HP₁ᴱ = 10 → finrank (RatFunc k) HP₂ᴱ = 18 →
      Slope.Brent.uDim M = 2 → SyzU M) :
    finrank (RatFunc k) HP₁ᴱ = 11 ∧ finrank (RatFunc k) HP₂ᴱ = 21 := by
  rcases E11Kubik.e11_cases hbin hm hs hP with h | ⟨hk, hL, hu⟩
  · exact h
  · exact (k10_excluded hm hs hP hk hu (hU hk hL hu)).elim

/-- **Only `(11, 21)` remains, given `CrossU` in the case `k = 10`**: for binary
coefficients. -/
theorem e11_k11_of_crossU (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M)
    (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hC : finrank (RatFunc k) HP₁ᴱ = 10 → finrank (RatFunc k) HP₂ᴱ = 18 →
      Slope.Brent.uDim M = 2 → CrossU M) :
    finrank (RatFunc k) HP₁ᴱ = 11 ∧ finrank (RatFunc k) HP₂ᴱ = 21 :=
  e11_k11_of_syzU hbin hm hs hP fun hk hL hu => syzU_of_crossU hm hs hP (hC hk hL hu)


/-- **Only `(11, 21)` remains, given Astra's rank-13 statement `CrossY` in the case
`k = 10`**: for binary coefficients. -/
theorem e11_k11_of_crossY (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M)
    (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hY : finrank (RatFunc k) HP₁ᴱ = 10 → finrank (RatFunc k) HP₂ᴱ = 18 →
      Slope.Brent.uDim M = 2 → CrossY M) :
    finrank (RatFunc k) HP₁ᴱ = 11 ∧ finrank (RatFunc k) HP₂ᴱ = 21 :=
  e11_k11_of_crossU hbin hm hs hP fun hk hL hu =>
    crossU_of_crossY hbin hm hs hP hk hL hu (hY hk hL hu)

end E11

end YangBounds.E11KZehn
