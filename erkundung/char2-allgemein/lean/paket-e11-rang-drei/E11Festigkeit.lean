module

public import YangBounds.E11BinaerPunkt

@[expose] public section

/-! # E₁₁, the case `(k, L) = (11, 21)` with `u = 2`: the fixed symmetric matrix

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source: `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §4, second and sixth paragraphs
("Bei u=2 sind die Räume der rechten Y-Zeilen je Punkt nach Skalierung über F₂ definiert und
unabhängig vom bewegten Parameter", "Es gibt eine nichtverschwindende feste symmetrische Matrix
M von linearen Formen auf W mit Spalten in D"), and the section "Nächster Schritt" of
`erkundung/char2-allgemein/opus-lean-e11-binaerer-punkt.md`.

The fixed right spaces are obtained here without Astra's decomposition into three groups:

* `Kpp_Y_le`, `KpY_lf`, `onSet_Ys_mem`: `C_Y ⊆ S_Y`, so `S_Y` is stable under multiplication by
  the coordinates of `a`, hence (cubic separation) under restriction to each point class `Y_P`.
* `pi_zero_of_zero`: **fixed right spaces.** If `f = Σ v_j q_j ∈ J` vanishes on `Y_P`, then so
  does `π f = Σ v_j p_j`. Proof: `π f − b₀ f` and `b₀ π f` lie in `S` (Brent), so the restriction
  of `π f − b₀ f` to `Y_P` lies in `M_Y = {g ∈ S_Y : b₀ g ∈ C_Y}`, which is zero (`ℓ = 0`).
  Equivalently: the span of the moving rows `q_t − z p_t`, `t ∈ Y_P`, contains `p_t` and `q_t`.
* `exists_ne_zero_of_map`: a linear system with coefficients in `k` that has a nonzero solution
  over `F` has one over `k`.
* `exists_const_sym`: there is a nonzero symmetric `N` with columns in `D` whose entries are
  fixed combinations `Σ_j Λ_{abj} q_j`, `Λ` over `k` (`IsConstMat` with `μ = 1`).
* `exists_const_sym_rank_ne_three`, `exists_const_rank_one`, `exists_point_carrier`: for this `N`
  rank three and rank two are impossible, so it has rank one, and Astra's special case of §5
  occurs (`E11Elf.rank_one`).
-/

noncomputable section

namespace YangBounds.E11Festigkeit

open Module S4BedingterAusschluss K327 Fam Fam3
open MovingFrame (mulP1 HP Hsp Tsp piU mem_Hsp mem_piU mul_mem_mulP1)
open E11Elf (crs3)
open scoped Matrix

universe u

/-! ## Rational solutions of a system defined over `k` -/

section Rational

variable {k L : Type*} [Field k] [Field L]

/-- The matrix of a system over `L` that is the base change of a system over `k`. -/
theorem toMatrix'_of_compat (ι : k →+* L) {n e : Type*} [Fintype n] [DecidableEq n] [Fintype e]
    (Φk : (n → k) →ₗ[k] (e → k)) (ΦL : (n → L) →ₗ[L] (e → L))
    (hc : ∀ x : n → k, ΦL (fun i => ι (x i)) = fun j => ι (Φk x j)) :
    LinearMap.toMatrix' ΦL = (LinearMap.toMatrix' Φk).map ι := by
  ext i j
  rw [LinearMap.toMatrix'_apply, Matrix.map_apply, LinearMap.toMatrix'_apply]
  have e : (Pi.single j 1 : n → L) = fun i => ι ((Pi.single j 1 : n → k) i) := by
    funext i'
    by_cases h : i' = j
    · subst h; simp
    · simp [h]
  rw [e, hc]

/-- **A system over `k` with a nonzero solution over `L` has a nonzero solution over `k`.** If
`Φ_k` were injective it would have a left inverse `B`; then `B` (mapped to `L`) is a left inverse
of `Φ_L`. -/
theorem exists_ne_zero_of_map (ι : k →+* L) {n e : Type*} [Fintype n] [DecidableEq n]
    [Fintype e] [DecidableEq e] (Φk : (n → k) →ₗ[k] (e → k)) (ΦL : (n → L) →ₗ[L] (e → L))
    (hc : ∀ x : n → k, ΦL (fun i => ι (x i)) = fun j => ι (Φk x j))
    {w : n → L} (hw : w ≠ 0) (hΦ : ΦL w = 0) :
    ∃ x : n → k, x ≠ 0 ∧ Φk x = 0 := by
  by_contra hne
  push Not at hne
  have hker : LinearMap.ker Φk = ⊥ := by
    rw [eq_bot_iff]
    intro x hx
    rw [Submodule.mem_bot]
    by_contra h
    exact hne x h (LinearMap.mem_ker.1 hx)
  obtain ⟨g, hg⟩ := Φk.exists_leftInverse_of_injective hker
  have hBA : LinearMap.toMatrix' g * LinearMap.toMatrix' Φk = 1 := by
    rw [← LinearMap.toMatrix'_comp, hg, LinearMap.toMatrix'_id]
  have hmap : (LinearMap.toMatrix' g).map ι * LinearMap.toMatrix' ΦL = 1 := by
    rw [toMatrix'_of_compat ι Φk ΦL hc, ← Matrix.map_mul, hBA,
      Matrix.map_one _ ι.map_zero ι.map_one]
  apply hw
  have e1 : LinearMap.toMatrix' ΦL *ᵥ w = 0 := by
    rw [LinearMap.toMatrix'_mulVec]; exact hΦ
  calc w = ((LinearMap.toMatrix' g).map ι * LinearMap.toMatrix' ΦL) *ᵥ w := by
        rw [hmap, Matrix.one_mulVec]
    _ = 0 := by rw [← Matrix.mulVec_mulVec, e1, Matrix.mulVec_zero]

end Rational

/-! ## The linear system of fixed symmetric matrices with columns in `D` -/

section System

variable {k : Type*} [Field k]

/-- Unknowns: the coefficients `Λ_{abj}` of a matrix `N_{ab} = Σ_j Λ_{abj} q_j`. -/
abbrev Unk := Fin 3 × Fin 3 × Fin 11

/-- Equations: for each point class `p`, place `t ∈ Y_p`, column `l`, component `i` and part
`s` (`s = 0`: the rows `Q_t`, `s = 1`: the rows `P_t`) one equation, and the symmetry
equations. -/
abbrev Eqn := (Fin 7 × Fin 54 × Fin 3 × Fin 3 × Fin 2) ⊕ (Fin 3 × Fin 3 × Fin 11)

theorem crs3_add_right {K : Type*} [Field K] (u v w : Fin 3 → K) :
    crs3 u (v + w) = crs3 u v + crs3 u w := by
  funext i; fin_cases i <;> simp [crs3] <;> ring

theorem crs3_smul_right {K : Type*} [Field K] (c : K) (u v : Fin 3 → K) :
    crs3 u (c • v) = c • crs3 u v := by
  funext i; fin_cases i <;> simp [crs3] <;> ring

/-- `crs3 u (Σ_j v_j x_j) = Σ_j crs3 u v_j · x_j`, componentwise. -/
theorem crs3_sum {K : Type*} [Field K] (u : Fin 3 → K) (x : Fin 11 → K)
    (v : Fin 11 → Fin 3 → K) (i : Fin 3) :
    crs3 u (fun a => ∑ j, v j a * x j) i = ∑ j, crs3 u (v j) i * x j := by
  fin_cases i <;> simp [crs3, Finset.mul_sum, ← Finset.sum_sub_distrib] <;>
    refine Finset.sum_congr rfl fun j _ => by ring

theorem crs3_sub_smul {K : Type*} [Field K] (u v w : Fin 3 → K) (z : K) (i : Fin 3) :
    crs3 u (fun a => v a - z * w a) i = crs3 u v i - z * crs3 u w i := by
  fin_cases i <;> simp [crs3] <;> ring

variable {L : Type*} [Field L]

/-- The equations, over a field `L` with a ring map `ι : k → L`. -/
def sysF (ι : k →+* L) (Ys : Fin 7 → Finset (Fin 54)) (u : Fin 7 → Fin 3 → k)
    (R : Fin 2 → Fin 11 → Fin 54 → k) (x : Unk → L) : Eqn → L
  | Sum.inl (p, t, l, i, s) =>
      if t ∈ Ys p then crs3 (fun a => ι (u p a)) (fun a => ∑ j, x (a, l, j) * ι (R s j t)) i
      else 0
  | Sum.inr (a, b, j) => x (a, b, j) - x (b, a, j)

/-- The system as a linear map. -/
def sys (ι : k →+* L) (Ys : Fin 7 → Finset (Fin 54)) (u : Fin 7 → Fin 3 → k)
    (R : Fin 2 → Fin 11 → Fin 54 → k) : (Unk → L) →ₗ[L] (Eqn → L) where
  toFun := sysF ι Ys u R
  map_add' x y := by
    funext e
    rcases e with ⟨p, t, l, i, s⟩ | ⟨a, b, j⟩
    · simp only [sysF, Pi.add_apply]
      split_ifs
      · have e : (fun a => ∑ j, (x (a, l, j) + y (a, l, j)) * ι (R s j t)) =
            (fun a => ∑ j, x (a, l, j) * ι (R s j t)) + fun a => ∑ j, y (a, l, j) * ι (R s j t) := by
          funext a; simp [add_mul, Finset.sum_add_distrib]
        rw [e, crs3_add_right]; rfl
      · simp
    · simp only [sysF, Pi.add_apply]; ring
  map_smul' c x := by
    funext e
    rcases e with ⟨p, t, l, i, s⟩ | ⟨a, b, j⟩
    · simp only [sysF, Pi.smul_apply, smul_eq_mul, RingHom.id_apply]
      split_ifs
      · have e : (fun a => ∑ j, c * x (a, l, j) * ι (R s j t)) =
            c • (fun a => ∑ j, x (a, l, j) * ι (R s j t)) := by
          funext a; simp [Finset.mul_sum, mul_assoc]
        rw [e, crs3_smul_right]; rfl
      · simp
    · simp only [sysF, Pi.smul_apply, smul_eq_mul, RingHom.id_apply]; ring

theorem sys_apply (ι : k →+* L) (Ys : Fin 7 → Finset (Fin 54)) (u : Fin 7 → Fin 3 → k)
    (R : Fin 2 → Fin 11 → Fin 54 → k) (x : Unk → L) (e : Eqn) :
    sys ι Ys u R x e = sysF ι Ys u R x e := rfl

/-- The system over `L` is the base change of the system over `k`. -/
theorem sys_map (ι : k →+* L) (Ys : Fin 7 → Finset (Fin 54)) (u : Fin 7 → Fin 3 → k)
    (R : Fin 2 → Fin 11 → Fin 54 → k) (x : Unk → k) :
    sys ι Ys u R (fun n => ι (x n)) = fun e => ι (sys (RingHom.id k) Ys u R x e) := by
  funext e
  rcases e with ⟨p, t, l, i, s⟩ | ⟨a, b, j⟩
  · simp only [sys_apply, sysF, RingHom.id_apply]
    split_ifs
    · fin_cases i <;> simp [crs3, map_sum, map_mul, map_sub]
    · simp
  · simp [sys_apply, sysF]

/-- The vanishing conditions of `f = Σ_j x_j q_j` on a set `X` of places, split into the rows
`Q_t` and `P_t`. -/
def vanF (ι : k →+* L) (X : Finset (Fin 54)) (R : Fin 2 → Fin 11 → Fin 54 → k)
    (x : Fin 11 → L) : Fin 54 × Fin 2 → L :=
  fun e => if e.1 ∈ X then ∑ j, x j * ι (R e.2 j e.1) else 0

/-- The vanishing system as a linear map. -/
def van (ι : k →+* L) (X : Finset (Fin 54)) (R : Fin 2 → Fin 11 → Fin 54 → k) :
    (Fin 11 → L) →ₗ[L] (Fin 54 × Fin 2 → L) where
  toFun := vanF ι X R
  map_add' x y := by
    funext e
    simp only [vanF, Pi.add_apply]
    split_ifs
    · simp [add_mul, Finset.sum_add_distrib]
    · simp
  map_smul' c x := by
    funext e
    simp only [vanF, Pi.smul_apply, smul_eq_mul, RingHom.id_apply]
    split_ifs
    · simp [Finset.mul_sum, mul_assoc]
    · simp

theorem van_apply (ι : k →+* L) (X : Finset (Fin 54)) (R : Fin 2 → Fin 11 → Fin 54 → k)
    (x : Fin 11 → L) (e : Fin 54 × Fin 2) : van ι X R x e = vanF ι X R x e := rfl

theorem van_map (ι : k →+* L) (X : Finset (Fin 54)) (R : Fin 2 → Fin 11 → Fin 54 → k)
    (x : Fin 11 → k) :
    van ι X R (fun n => ι (x n)) = fun e => ι (van (RingHom.id k) X R x e) := by
  funext e
  simp only [van_apply, vanF, RingHom.id_apply]
  split_ifs
  · simp [map_sum, map_mul]
  · simp

end System

/-! ## Fixed right spaces in the frame -/

section Frame

variable {k : Type u} [Field k] {alg : BilinearAlgorithm k 3 2 11 54}
  {M : BilinearAlgorithm (RatFunc k) 3 2 11 54}
  {c : Fin 54 → Fin 3 → Fin 2 → k} {S : Matrix (Fin 3) (Fin 3) k}
  {T : Matrix (Fin 2) (Fin 2) k} {ν : Fin 54 → k}

local notation "F" => RatFunc k
local notation "V" => (Fin 54 → RatFunc k)
local notation "ι" => algebraMap k (RatFunc k)
local notation "ã" => E11Rahmen.aT c S T
local notation "Hᴱ" => Hsp (aVec M) (Jspace M)
local notation "HP₁ᴱ" => mulP1 (aVec M) (Hsp (aVec M) (Jspace M))

variable (M S) in
/-- The point class `Y_p = {t ∈ Y : a(t) = Sᵀu_p / (Sᵀu_p)₀}` of the binary point `u_p`. -/
abbrev Ys (p : Fin 7) : Finset (Fin 54) :=
  E11Sieben.Yc (aVec M) (Yset M) (E11Sieben.framePt S (E11Quadrik.fano p))

theorem Ys_sub (p : Fin 7) : Ys M S p ⊆ Yset M := fun _ ht => (E11Sieben.mem_Yc.1 ht).1

theorem Ys_disj (hF : E11Rahmen.IsFrame alg c S T ν) (hs : Scaled M) {i j : Fin 7} (hij : i ≠ j)
    {t : Fin 54} (hi : t ∈ Ys M S i) (hj : t ∈ Ys M S j) : False :=
  hij (E11Quadrik.framePt_inj hF.2.1 (E11RangDrei.sTu_ne_of_mem hs hi)
    (E11RangDrei.sTu_ne_of_mem hs hj)
    ((E11Sieben.mem_Yc.1 hi).2.symm.trans (E11Sieben.mem_Yc.1 hj).2))

theorem Ys_cover (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M) (hs : Scaled M)
    {t : Fin 54} (htY : t ∈ Yset M) : ∃ q, t ∈ Ys M S q := by
  classical
  have hv := E11Quadrik.pts_subset_fano hF hm hs (E11Sieben.val_mem_pts (a := aVec M) htY)
  obtain ⟨q, -, hq⟩ := Finset.mem_image.1 hv
  exact ⟨q, E11Sieben.mem_Yc.2 ⟨htY, hq.symm⟩⟩

/-- On `Y_p` the vector `a(t)` is the constant `(Sᵀu_p) / (Sᵀu_p)₀`. -/
theorem a_on_Ys {p : Fin 7} {t : Fin 54} (ht : t ∈ Ys M S p) (l : Fin 3) :
    aVec M l t = (ι (E11Quadrik.sTu S p))⁻¹ * ι (E11Quadrik.sTuL S p l) := by
  rw [E11Sieben.val_eq_of_mem_Yc t ht l, E11Quadrik.framePt_eq, div_eq_mul_inv, mul_comm]

/-- **`C_Y ⊆ S_Y`** (the inclusion inside `E11RangDrei.CY_le`): `M_Y = 0` and the Brent
decomposition `Fʳ = K′ + span{bᵢ q_k}`. -/
theorem Kpp_Y_le (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hu : Slope.Brent.uDim M = 2) :
    (Kpp M).map (onSet (Yset M)) ≤ (Kprime M).map (onSet (Yset M)) := by
  have hMY : Slope.Brent.MY M = ⊥ :=
    Submodule.finrank_eq_zero.1 (E11KZehn.ell_eq_zero hs hP hu)
  have hspan : ∀ w ∈ Submodule.span F
      (Set.range fun ik : Fin 3 × Fin 11 => bVec M ik.1 * qVec M ik.2),
      ∃ w' ∈ Kprime M, onSet (Yset M) w = bVec M 0 * onSet (Yset M) w' := by
    intro w hw
    induction hw using Submodule.span_induction with
    | mem x hx =>
      obtain ⟨⟨i, k⟩, rfl⟩ := hx
      refine ⟨aVec M i * qVec M k,
        aVec_mul_mem_Kprime M i (Submodule.subset_span ⟨k, rfl⟩), ?_⟩
      funext t
      simp only [onSet_apply, Pi.mul_apply]
      split_ifs with ht
      · rw [E11Rahmen.b_eq_on_Y hs ht]; ring
      · simp
    | zero => exact ⟨0, Submodule.zero_mem _, by simp⟩
    | add x y _ _ hx hy =>
      obtain ⟨x', hx', ex⟩ := hx
      obtain ⟨y', hy', ey⟩ := hy
      exact ⟨x' + y', Submodule.add_mem _ hx' hy', by rw [map_add, map_add, ex, ey, mul_add]⟩
    | smul c x _ hx =>
      obtain ⟨x', hx', ex⟩ := hx
      exact ⟨c • x', Submodule.smul_mem _ c hx',
        by rw [map_smul, map_smul, ex, mul_smul_comm]⟩
  rintro _ ⟨v, hv, rfl⟩
  have hv' : v ∈ Kprime M ⊔ Submodule.span F
      (Set.range fun ik : Fin 3 × Fin 11 => bVec M ik.1 * qVec M ik.2) := by
    rw [decomp_Kprime_sup_span M]; trivial
  obtain ⟨k', hk', w, hw, rfl⟩ := Submodule.mem_sup.1 hv'
  obtain ⟨w', hw'K, hw'Y⟩ := hspan w hw
  have hmem : onSet (Yset M) w' ∈ Slope.Brent.MY M := by
    refine ⟨⟨w', hw'K, rfl⟩, ?_⟩
    show LinearMap.mulLeft F (bVec M 0) (onSet (Yset M) w') ∈ Slope.Brent.CY M
    rw [LinearMap.mulLeft_apply, ← hw'Y]
    have e : onSet (Yset M) w = onSet (Yset M) (k' + w) - onSet (Yset M) k' := by
      rw [map_add]; abel
    rw [e]
    exact Submodule.sub_mem _ ⟨k' + w, hv, rfl⟩ ⟨k', decomp_Kprime_le_Kpp M hk', rfl⟩
  rw [hMY, Submodule.mem_bot] at hmem
  refine ⟨k', hk', ?_⟩
  rw [map_add, hw'Y, hmem, mul_zero, add_zero]

/-- `S_Y` is stable under multiplication by a linear form in `ã` (Astra §2: "S_Y = C_Y unter a
invariant"). -/
theorem KpY_lf (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hu : Slope.Brent.uDim M = 2)
    {w : V} (hw : w ∈ (Kprime M).map (onSet (Yset M))) (n : Fin 3 → F) :
    (fun t => E11Quadrik.Lf n (fun i => ã i t) * w t) ∈ (Kprime M).map (onSet (Yset M)) := by
  obtain ⟨-, hKp, hKpp, -⟩ := E11Bridge.e11_data hm hs hP
  obtain ⟨s, hs', rfl⟩ := hw
  have h1 := E11RangDrei.lf_mem hF hm hs' n
  rw [hKp, ← hKpp] at h1
  have e : (fun t => E11Quadrik.Lf n (fun i => ã i t) * onSet (Yset M) s t) =
      onSet (Yset M) (fun t => E11Quadrik.Lf n (fun i => ã i t) * s t) := by
    funext t
    simp only [onSet_apply]
    split_ifs <;> simp
  rw [e]
  exact Kpp_Y_le hs hP hu ⟨_, h1, rfl⟩

/-- **Interpolation on `Y`** (Astra §2, "zerfällt also nach Punkten"): restriction to a point
class `Y_p` maps `S_Y` into itself. The separating cubic `cub p` in `ã` is a nonzero constant on
`Y_p` and zero on the other six classes. -/
theorem onSet_Ys_mem (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hu : Slope.Brent.uDim M = 2)
    {w : V} (hw : w ∈ (Kprime M).map (onSet (Yset M))) (i : Fin 7) :
    onSet (Ys M S i) w ∈ (Kprime M).map (onSet (Yset M)) := by
  classical
  by_cases hne : (Ys M S i).Nonempty
  · obtain ⟨t₀, ht₀⟩ := hne
    have hsT := E11RangDrei.sTu_ne_of_mem hs ht₀
    set σ : F := (ι (E11Quadrik.sTu S i))⁻¹ with hσ
    have hσ0 : σ ≠ 0 := inv_ne_zero ((map_ne_zero _).2 hsT)
    have hwY : onSet (Yset M) w = w := by
      obtain ⟨s, -, rfl⟩ := hw
      exact E11Quadrik.onSet_onSet_of_subset (subset_refl _) s
    have key : (fun t => E11RangDrei.cub i (fun l => ã l t) * w t) = σ ^ 3 • onSet (Ys M S i) w := by
      funext t
      simp only [onSet_apply, Pi.smul_apply, smul_eq_mul]
      by_cases htY : t ∈ Yset M
      · obtain ⟨q, hq⟩ := Ys_cover hF hm hs htY
        have hA : (fun l => ã l t) = (ι (E11Quadrik.sTu S q))⁻¹ • E11Quadrik.bpt F q :=
          funext fun n => E11Quadrik.aT_on_Yc hF hm hq n
        rw [hA, E11RangDrei.cub_smul, E11RangDrei.cub_bpt (E11Rahmen.two_eq_zero_F h2)]
        by_cases hqi : q = i
        · subst hqi
          simp [hq, hσ]
        · have hti : t ∉ Ys M S i := fun h' => Ys_disj hF hs hqi hq h'
          simp [hqi, hti]
      · have hti : t ∉ Ys M S i := fun h' => htY (Ys_sub i h')
        have hw0 : w t = 0 := by
          have := congrFun hwY t
          simp only [onSet_apply, htY, ↓reduceIte] at this
          exact this.symm
        simp [hti, hw0]
    have hcub : (fun t => E11RangDrei.cub i (fun l => ã l t) * w t) ∈
        (Kprime M).map (onSet (Yset M)) := by
      have e : (fun t => E11RangDrei.cub i (fun l => ã l t) * w t) = fun t =>
          E11Quadrik.Lf (E11Quadrik.bpt F (E11RangDrei.sepLines i 0)) (fun l => ã l t) *
            (fun t => E11Quadrik.Lf (E11Quadrik.bpt F (E11RangDrei.sepLines i 1))
              (fun l => ã l t) *
              (fun t => E11Quadrik.Lf (E11Quadrik.bpt F (E11RangDrei.sepLines i 2))
                (fun l => ã l t) * w t) t) t := by
        funext t
        simp only [E11RangDrei.cub]
        ring
      rw [e]
      exact KpY_lf hF hm hs hP hu (KpY_lf hF hm hs hP hu (KpY_lf hF hm hs hP hu hw _) _) _
    rw [key] at hcub
    have := Submodule.smul_mem _ (σ ^ 3)⁻¹ hcub
    rwa [smul_smul, inv_mul_cancel₀ (pow_ne_zero 3 hσ0), one_smul] at this
  · rw [Finset.not_nonempty_iff_eq_empty] at hne
    have : onSet (Ys M S i) w = 0 := by
      funext t
      simp [onSet_apply, hne]
    rw [this]
    exact Submodule.zero_mem _

/-- Brent: `b₀ · Σ v_k p_k ∈ K′` (`W(b₀ p_k) = e_{01} e_{0k} = 0`). -/
theorem b0_pi_mem (v : Fin 11 → F) : bVec M 0 * (∑ j, v j • pVec M j) ∈ Kprime M := by
  show Wmap M _ = 0
  rw [W_mul_sum]
  refine Finset.sum_eq_zero fun j _ => ?_
  have : Wmap M (bVec M 0 * pVec M j) = 0 := by
    show Wmap M ((fun t => M.alpha t (unitMatrix 0 1)) * (fun t => M.beta t (unitMatrix 0 j))) = 0
    rw [brent, unitMatrix_mul_unitMatrix]; simp
  rw [this, smul_zero]

/-- **Fixed right spaces** (Astra §4, second paragraph). If `f = Σ v_j q_j ∈ J` vanishes on the
point class `Y_p`, then `π f = Σ v_j p_j` vanishes on `Y_p` too. With `g = π f`: `g − b₀ f` and
`b₀ g` lie in `S = K′`, so `G = (g − b₀ f)|_{Y_p}` lies in `S_Y` and `b₀ G = (b₀ g)|_{Y_p}` lies
in `S_Y ⊆ C_Y`; thus `G ∈ M_Y = 0`. -/
theorem pi_zero_of_zero (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hu : Slope.Brent.uDim M = 2)
    (v : Fin 11 → F) (p : Fin 7) (hf : ∀ t ∈ Ys M S p, (∑ j, v j • qVec M j) t = 0) :
    ∀ t ∈ Ys M S p, (∑ j, v j • pVec M j) t = 0 := by
  have hMY : Slope.Brent.MY M = ⊥ :=
    Submodule.finrank_eq_zero.1 (E11KZehn.ell_eq_zero hs hP hu)
  set f := ∑ j, v j • qVec M j with hfdef
  set g := ∑ j, v j • pVec M j with hgdef
  have h0 := decomp_aVec_zero M hs
  have hC : g - bVec M 0 * f ∈ Kprime M := by
    have := C_mem_Kprime M 0 v
    rwa [h0, one_mul] at this
  have hB : bVec M 0 * g ∈ Kprime M := b0_pi_mem v
  have hYs := Ys_sub (M := M) (S := S) p
  set G := onSet (Ys M S p) (g - bVec M 0 * f) with hG
  have hGY : G ∈ (Kprime M).map (onSet (Yset M)) := by
    rw [hG, ← E11Quadrik.onSet_onSet_of_subset hYs]
    exact onSet_Ys_mem h2 hF hm hs hP hu ⟨_, hC, rfl⟩ p
  have hbG : bVec M 0 * G = onSet (Ys M S p) (bVec M 0 * g) := by
    funext t
    simp only [hG, onSet_apply, Pi.mul_apply, Pi.sub_apply]
    split_ifs with ht
    · rw [hf t ht]; ring
    · simp
  have hbGY : bVec M 0 * G ∈ Slope.Brent.CY M := by
    rw [hbG, ← E11Quadrik.onSet_onSet_of_subset hYs]
    obtain ⟨s, hs', e⟩ := onSet_Ys_mem h2 hF hm hs hP hu ⟨_, hB, rfl⟩ p
    exact ⟨s, decomp_Kprime_le_Kpp M hs', e⟩
  have hmem : G ∈ Slope.Brent.MY M := by
    obtain ⟨s, hs', e⟩ := hGY
    exact ⟨⟨s, hs', e⟩, hbGY⟩
  rw [hMY, Submodule.mem_bot] at hmem
  intro t ht
  have e := congrFun hmem t
  simp only [hG, onSet_apply, ht, ↓reduceIte, Pi.sub_apply, Pi.mul_apply, Pi.zero_apply] at e
  rw [hf t ht, mul_zero, sub_zero] at e
  exact e

/-- The row coefficients over `k`: `R 0 = Q` (row one of the original algorithm), `R 1 = P`
(row zero). -/
def Rk (alg : BilinearAlgorithm k 3 2 11 54) : Fin 2 → Fin 11 → Fin 54 → k :=
  ![fun j t => qVec alg j t, fun j t => pVec alg j t]

theorem q_eq_Rk (hm : Slope.Moves alg M) (j : Fin 11) (t : Fin 54) :
    qVec M j t = ι (Rk alg 0 j t) - Slope.z k * ι (Rk alg 1 j t) := by
  rw [hm.q_eq]; rfl

theorem p_eq_Rk (hm : Slope.Moves alg M) (j : Fin 11) (t : Fin 54) :
    pVec M j t = ι (Rk alg 1 j t) := by
  rw [hm.p_eq]; rfl

/-- On `Y_p` the condition `a × j = 0` is `u_p × j = 0` with the constant `u_p = Sᵀ(binary p)`. -/
theorem crs3_on_Ys {p : Fin 7} {t : Fin 54} (ht : t ∈ Ys M S p) (j : Fin 3 → F) (i : Fin 3) :
    crs3 (fun l => aVec M l t) j i =
      (ι (E11Quadrik.sTu S p))⁻¹ * crs3 (fun l => ι (E11Quadrik.sTuL S p l)) j i := by
  simp only [a_on_Ys ht]
  fin_cases i <;> simp [crs3] <;> ring

/-- **A fixed nonzero symmetric matrix with columns in `D`** (Astra §4, sixth paragraph, "Es gibt
eine nichtverschwindende feste symmetrische Matrix M von linearen Formen auf W mit Spalten in D").
The conditions on the coefficients `Λ` of `N_{la} = Σ_j Λ_{alj} q_j` are: symmetry, and
`u_p × N_l(t) = 0` on each `Y_p`. By `pi_zero_of_zero` the latter splits into the two conditions
with the rows `Q_t` and `P_t` of the original algorithm, so the system is defined over `k`; it has
a nonzero solution over `F` (`E11Elf.exists_sym`), hence one over `k`. -/
theorem exists_const_sym (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2) :
    ∃ N : Fin 3 → Fin 3 → V, N ≠ 0 ∧ (∀ l, N l ∈ E11Elf.Dtr M) ∧ (∀ k l, N l k = N k l) ∧
      ∃ Λ : Fin 3 → Fin 3 → Fin 11 → k, ∀ a b, N a b = ∑ j, ι (Λ a b j) • qVec M j := by
  classical
  obtain ⟨-, -, -, -, -, -, dJ, -⟩ := E11Bridge.e11_data hm hs hP
  obtain ⟨N₀, hN0, hN₀D, hsym₀⟩ := E11Elf.exists_sym hm hs hP hk hu
  -- coefficients of `N₀`
  have hJ₀ : ∀ l a, ∃ y : Fin 11 → F, ∑ j, y j • qVec M j = N₀ l a :=
    fun l a => (mem_Jspace M).1 (mem_piU.1 (hN₀D l).1 a)
  choose v hv using hJ₀
  set w : Unk → F := fun n => if n.1 ≤ n.2.1 then v n.2.1 n.1 n.2.2 else v n.1 n.2.1 n.2.2
    with hwdef
  have hw (l a : Fin 3) : ∑ j, w (a, l, j) • qVec M j = N₀ l a := by
    by_cases hal : a ≤ l
    · simp only [hwdef, hal, ↓reduceIte]; exact hv l a
    · simp only [hwdef, hal, ↓reduceIte]; rw [hv a l, hsym₀]
  have hw0 : w ≠ 0 := by
    intro h
    apply hN0
    funext l a
    rw [← hw l a, h]
    simp
  have hwt (l a : Fin 3) (t : Fin 54) : ∑ j, w (a, l, j) * qVec M j t = N₀ l a t := by
    rw [← hw l a, Finset.sum_apply]; rfl
  -- the system over `F` vanishes at `w`
  have hsysF : sys ι (Ys M S) (E11Quadrik.sTuL S) (Rk alg) w = 0 := by
    funext e
    rcases e with ⟨p, t, l, i, s⟩ | ⟨a, b, j⟩
    · rw [sys_apply]
      simp only [sysF, Pi.zero_apply]
      split_ifs with ht
      · set u : Fin 3 → F := fun a => ι (E11Quadrik.sTuL S p a) with hu'
        set νv : Fin 11 → F := fun j => crs3 u (fun a => w (a, l, j)) i with hν
        have hf : ∀ t' ∈ Ys M S p, (∑ j, νv j • qVec M j) t' = 0 := by
          intro t' ht'
          have htY : t' ∈ Yset M := Ys_sub p ht'
          rw [Finset.sum_apply]
          have e1 : ∑ j, (νv j • qVec M j) t' = crs3 u (fun a => N₀ l a t') i := by
            calc ∑ j, (νv j • qVec M j) t' = ∑ j, νv j * qVec M j t' := rfl
              _ = crs3 u (fun a => ∑ j, w (a, l, j) * qVec M j t') i :=
                (crs3_sum u (fun j => qVec M j t') (fun j a => w (a, l, j)) i).symm
              _ = crs3 u (fun a => N₀ l a t') i := by simp_rw [hwt]
          rw [e1]
          have hz : crs3 (fun l' => aVec M l' t') (fun a => N₀ l a t') i = 0 := by
            have := congrFun ((E11Elf.mem_Dtr_iff hm hs hP (hN₀D l).1).1 (hN₀D l) i) t'
            simp only [onSet_apply, htY, ↓reduceIte] at this
            rw [← E11RangDrei.cross_eval]
            exact this
          rw [crs3_on_Ys ht'] at hz
          have hsT : (ι (E11Quadrik.sTu S p))⁻¹ ≠ 0 :=
            inv_ne_zero ((map_ne_zero _).2 (E11RangDrei.sTu_ne_of_mem hs ht'))
          exact (mul_eq_zero.1 hz).resolve_left hsT
        have hg := pi_zero_of_zero h2 hF hm hs hP hu νv p hf t ht
        have hf' := hf t ht
        rw [Finset.sum_apply] at hg hf'
        simp only [Pi.smul_apply, smul_eq_mul] at hg hf'
        have e2 : crs3 u (fun a => ∑ j, w (a, l, j) * ι (Rk alg s j t)) i =
            ∑ j, νv j * ι (Rk alg s j t) := crs3_sum u _ (fun j a => w (a, l, j)) i
        rw [e2]
        fin_cases s
        · have e3 : ∀ j, ι (Rk alg 0 j t) = qVec M j t + Slope.z k * pVec M j t := by
            intro j; rw [q_eq_Rk hm, p_eq_Rk hm]; ring
          simp only [Fin.zero_eta, e3, mul_add, Finset.sum_add_distrib]
          rw [hf']
          have e4 : ∑ j, νv j * (Slope.z k * pVec M j t) = Slope.z k * ∑ j, νv j * pVec M j t := by
            rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun j _ => by ring
          rw [e4, hg, mul_zero, add_zero]
        · simp only [Fin.mk_one, ← p_eq_Rk hm]
          exact hg
      · rfl
    · rw [sys_apply]
      simp only [sysF, Pi.zero_apply, hwdef]
      rcases le_total a b with hab | hab
      · by_cases hba : b ≤ a
        · have := le_antisymm hab hba; subst this; simp
        · simp [hab, hba]
      · by_cases hab' : a ≤ b
        · have := le_antisymm hab hab'; subst this; simp
        · simp [hab, hab']
  -- a nonzero solution over `k`
  obtain ⟨lam, hlam0, hlam⟩ := exists_ne_zero_of_map ι
    (sys (RingHom.id k) (Ys M S) (E11Quadrik.sTuL S) (Rk alg))
    (sys ι (Ys M S) (E11Quadrik.sTuL S) (Rk alg)) (sys_map ι _ _ _) hw0 hsysF
  have hlamF : ∀ e, sys ι (Ys M S) (E11Quadrik.sTuL S) (Rk alg) (fun n => ι (lam n)) e = 0 := by
    intro e
    rw [sys_map, hlam]
    simp
  have hsymL : ∀ a b j, lam (a, b, j) = lam (b, a, j) := by
    intro a b j
    have := congrFun hlam (Sum.inr (a, b, j))
    simp only [sys_apply, sysF, Pi.zero_apply] at this
    exact sub_eq_zero.1 this
  set N : Fin 3 → Fin 3 → V := fun l a => ∑ j, ι (lam (a, l, j)) • qVec M j with hNdef
  have hli : LinearIndependent F (qVec M) := by
    rw [linearIndependent_iff_card_eq_finrank_span, Set.finrank]
    change Fintype.card (Fin 11) = finrank F (Jspace M)
    rw [dJ]; simp
  refine ⟨N, ?_, ?_, ?_, fun a b j => lam (b, a, j), fun a b => rfl⟩
  · -- `N ≠ 0`
    intro h0
    apply hlam0
    funext n
    obtain ⟨a, l, j⟩ := n
    have e := congrFun (congrFun h0 l) a
    simp only [hNdef, Pi.zero_apply] at e
    have := Fintype.linearIndependent_iff.1 hli _ e j
    simpa using this
  · -- columns in `D`
    intro l
    have hJ : N l ∈ piU 3 (Jspace M) := mem_piU.2 fun a =>
      Submodule.sum_mem _ fun j _ => Submodule.smul_mem _ _ (Submodule.subset_span ⟨j, rfl⟩)
    refine (E11Elf.mem_Dtr_iff hm hs hP hJ).2 fun i => ?_
    funext t
    simp only [onSet_apply, Pi.zero_apply]
    split_ifs with htY
    · obtain ⟨q, hq⟩ := Ys_cover hF hm hs htY
      rw [E11RangDrei.cross_eval, crs3_on_Ys hq]
      have hNt : (fun a => N l a t) = fun a =>
          (∑ j, ι (lam (a, l, j)) * ι (Rk alg 0 j t)) -
            Slope.z k * ∑ j, ι (lam (a, l, j)) * ι (Rk alg 1 j t) := by
        funext a
        simp only [hNdef, Finset.sum_apply, Pi.smul_apply, smul_eq_mul, q_eq_Rk hm, mul_sub,
          Finset.sum_sub_distrib, Finset.mul_sum]
        exact congrArg _ (Finset.sum_congr rfl fun j _ => by ring)
      rw [hNt, crs3_sub_smul]
      have e0 := hlamF (Sum.inl (q, t, l, i, 0))
      have e1 := hlamF (Sum.inl (q, t, l, i, 1))
      simp only [sys_apply, sysF, hq, ↓reduceIte] at e0 e1
      rw [e0, e1, mul_zero, sub_zero, mul_zero]
    · rfl
  · -- symmetry
    intro a b
    simp only [hNdef, hsymL]

/-- `IsConstMat` with `μ = 1`. -/
theorem isConstMat_of (N : Fin 3 → Fin 3 → V) (Λ : Fin 3 → Fin 3 → Fin 11 → k)
    (h : ∀ a b, N a b = ∑ j, ι (Λ a b j) • qVec M j) : E11BinaerPunkt.IsConstMat M N :=
  ⟨1, Λ, fun a b => by rw [one_smul, h]⟩

/-- **Rank three without assumption** (Astra §4, eighth and ninth paragraphs, with step 2(b)):
there is a fixed nonzero symmetric `N` with columns in `D`, and `x ↦ N x` does not have rank
three. -/
theorem exists_const_sym_rank_ne_three (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2) :
    ∃ N : Fin 3 → Fin 3 → V, N ≠ 0 ∧ (∀ l, N l ∈ E11Elf.Dtr M) ∧ (∀ k l, N l k = N k l) ∧
      E11BinaerPunkt.IsConstMat M N ∧
      finrank F (LinearMap.range (Fintype.linearCombination F N)) ≠ 3 := by
  obtain ⟨N, hN0, hND, hsym, Λ, hΛ⟩ := exists_const_sym h2 hF hm hs hP hk hu
  have hc := isConstMat_of N Λ hΛ
  exact ⟨N, hN0, hND, hsym, hc, fun h3 =>
    E11BinaerPunkt.rank_three_false_of_const h2 hF hm hs hP hk hu hND hsym hc h3⟩

/-- **The fixed matrix has rank one** (Astra §4, seventh paragraph): rank two is excluded by
`E11Elf.rank_ne_two`, rank three by `exists_const_sym_rank_ne_three`, rank zero by `N ≠ 0`. -/
theorem exists_const_rank_one (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2) :
    ∃ N : Fin 3 → Fin 3 → V, N ≠ 0 ∧ (∀ l, N l ∈ E11Elf.Dtr M) ∧ (∀ k l, N l k = N k l) ∧
      E11BinaerPunkt.IsConstMat M N ∧
      finrank F (LinearMap.range (Fintype.linearCombination F N)) = 1 := by
  obtain ⟨N, hN0, hND, hsym, hc, h3⟩ := exists_const_sym_rank_ne_three h2 hF hm hs hP hk hu
  refine ⟨N, hN0, hND, hsym, hc, ?_⟩
  have h2' := E11Elf.rank_ne_two hm hs hP hk hu hND hsym
  have hle : finrank F (LinearMap.range (Fintype.linearCombination F N)) ≤ 3 := by
    have := LinearMap.finrank_range_le (Fintype.linearCombination F N)
    simpa using this
  have hpos : finrank F (LinearMap.range (Fintype.linearCombination F N)) ≠ 0 := by
    intro h0
    apply hN0
    have hbot := Submodule.finrank_eq_zero.1 h0
    funext l
    have hmem : Fintype.linearCombination F N (Pi.single l 1) ∈
        LinearMap.range (Fintype.linearCombination F N) := LinearMap.mem_range_self _ _
    rw [hbot, Submodule.mem_bot, Fintype.linearCombination_apply_single, one_smul] at hmem
    exact hmem
  omega

/-- **Entry to Astra §5** (the special case at `u = 2`): in the case `(11, 21)` with `u = 2` there
is a nonzero `f ∈ J` and a nonzero constant vector `c` such that on `Y` the function `f` is carried
only at places `t` with `a(t) ∥ c`. -/
theorem exists_point_carrier (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2) :
    ∃ c : Fin 3 → F, c ≠ 0 ∧ ∃ f ∈ Jspace M, f ≠ 0 ∧
      ∀ t ∈ Yset M, f t ≠ 0 → ∀ k, c k = c 0 * aVec M k t := by
  obtain ⟨N, -, hND, hsym, -, h1⟩ := exists_const_rank_one h2 hF hm hs hP hk hu
  exact E11Elf.rank_one hm hs hP hND hsym h1

/-- **The special case with a fixed form** (Astra §5.1, first paragraph, "Da die W_P fest und
binär sind, wähle j binär"): in the case `(11, 21)` with `u = 2` there are a point class `Y_p`
and a nonzero fixed `j = Σ_j Λ_j q_j ∈ J`, `Λ` over `k`, that vanishes on `Y` outside `Y_p`. -/
theorem exists_fixed_carrier (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2) :
    ∃ p : Fin 7, ∃ Λ : Fin 11 → k, (∑ j, ι (Λ j) • qVec M j) ≠ 0 ∧
      ∀ t ∈ Yset M, t ∉ Ys M S p → (∑ j, ι (Λ j) • qVec M j) t = 0 := by
  classical
  obtain ⟨h0, -, -, -, -, -, dJ, -⟩ := E11Bridge.e11_data hm hs hP
  obtain ⟨cc, hc0, f, hfJ, hf0, hcar⟩ := exists_point_carrier h2 hF hm hs hP hk hu
  -- `f` is carried somewhere on `Y`
  have hY : ∃ t₀ ∈ Yset M, f t₀ ≠ 0 := by
    by_contra hcon
    push Not at hcon
    apply hf0
    refine E11Elf.eq_zero_of_onY hm hs hP hfJ ?_
    funext t
    simp only [onSet_apply, Pi.zero_apply]
    split_ifs with ht
    · exact hcon t ht
    · rfl
  obtain ⟨t₀, ht₀Y, ht₀⟩ := hY
  obtain ⟨p, hp⟩ := Ys_cover hF hm hs ht₀Y
  -- all of the carrier on `Y` lies in `Y_p`
  have hc00 : cc 0 ≠ 0 := by
    intro h
    apply hc0
    funext l
    rw [hcar t₀ ht₀Y ht₀ l, h, zero_mul, Pi.zero_apply]
  have hval : ∀ t ∈ Yset M, f t ≠ 0 → E11Sieben.val (aVec M) t = E11Sieben.val (aVec M) t₀ := by
    intro t htY hft
    funext l
    have e1 := hcar t htY hft l
    have e2 := hcar t₀ ht₀Y ht₀ l
    simp only [E11Sieben.val]
    have : cc 0 * aVec M l t = cc 0 * aVec M l t₀ := by rw [← e1, ← e2]
    exact mul_left_cancel₀ hc00 this
  have hzero : ∀ t ∈ Yset M, t ∉ Ys M S p → f t = 0 := by
    intro t htY htp
    by_contra hft
    apply htp
    refine E11Sieben.mem_Yc.2 ⟨htY, ?_⟩
    rw [hval t htY hft]
    exact (E11Sieben.mem_Yc.1 hp).2
  -- coefficients of `f` and the system over `F`
  obtain ⟨v, hv⟩ := (mem_Jspace M).1 hfJ
  set X : Finset (Fin 54) := (Yset M).filter fun t => t ∉ Ys M S p with hX
  have hv0 : v ≠ 0 := by
    intro h; apply hf0; rw [← hv, h]; simp
  have hvanF : van ι X (Rk alg) v = 0 := by
    funext e
    obtain ⟨t, s⟩ := e
    simp only [van_apply, vanF, Pi.zero_apply]
    split_ifs with ht
    · obtain ⟨htY, htp⟩ := Finset.mem_filter.1 ht
      obtain ⟨q, hq⟩ := Ys_cover hF hm hs htY
      have hqp : q ≠ p := fun h => htp (h ▸ hq)
      have hfq : ∀ t' ∈ Ys M S q, (∑ j, v j • qVec M j) t' = 0 := by
        intro t' ht'
        rw [hv]
        exact hzero t' (Ys_sub q ht') fun h' => Ys_disj hF hs hqp ht' h'
      have hg := pi_zero_of_zero h2 hF hm hs hP hu v q hfq t hq
      have hf' := hfq t hq
      rw [Finset.sum_apply] at hg hf'
      simp only [Pi.smul_apply, smul_eq_mul] at hg hf'
      fin_cases s
      · have e3 : ∀ j, ι (Rk alg 0 j t) = qVec M j t + Slope.z k * pVec M j t := by
          intro j; rw [q_eq_Rk hm, p_eq_Rk hm]; ring
        simp only [Fin.zero_eta, e3, mul_add, Finset.sum_add_distrib]
        rw [hf']
        have e4 : ∑ j, v j * (Slope.z k * pVec M j t) = Slope.z k * ∑ j, v j * pVec M j t := by
          rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun j _ => by ring
        rw [e4, hg, mul_zero, add_zero]
      · simp only [Fin.mk_one, ← p_eq_Rk hm]
        exact hg
    · rfl
  obtain ⟨lam, hlam0, hlam⟩ := exists_ne_zero_of_map ι (van (RingHom.id k) X (Rk alg))
    (van ι X (Rk alg)) (van_map ι _ _) hv0 hvanF
  have hli : LinearIndependent F (qVec M) := by
    rw [linearIndependent_iff_card_eq_finrank_span, Set.finrank]
    change Fintype.card (Fin 11) = finrank F (Jspace M)
    rw [dJ]; simp
  refine ⟨p, lam, ?_, ?_⟩
  · intro h
    apply hlam0
    funext j
    have := Fintype.linearIndependent_iff.1 hli _ h j
    simpa using this
  · intro t htY htp
    have ht : t ∈ X := Finset.mem_filter.2 ⟨htY, htp⟩
    have hlamF : ∀ e, van ι X (Rk alg) (fun n => ι (lam n)) e = 0 := by
      intro e; rw [van_map, hlam]; simp
    have e0 := hlamF (t, 0)
    have e1 := hlamF (t, 1)
    simp only [van_apply, vanF, ht, ↓reduceIte] at e0 e1
    rw [Finset.sum_apply]
    simp only [Pi.smul_apply, smul_eq_mul, q_eq_Rk hm, mul_sub, Finset.sum_sub_distrib]
    have e5 : ∑ j, ι (lam j) * (Slope.z k * ι (Rk alg 1 j t)) =
        Slope.z k * ∑ j, ι (lam j) * ι (Rk alg 1 j t) := by
      rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun j _ => by ring
    rw [e5, e0, e1, mul_zero, sub_zero]

/-! ## The carrier triple (Astra §5.1, first paragraph) -/

variable (S) in
/-- The constant vector `ζ_p = Sᵀu_p` of the point class `Y_p` (`a = ζ_p / (ζ_p)₀` on `Y_p`). -/
def zeta (p : Fin 7) : Fin 3 → F := fun l => ι (E11Quadrik.sTuL S p l)

/-- `f` is carried on `Y` only in the point class `Y_p`. -/
def CarriedAt (M : BilinearAlgorithm (RatFunc k) 3 2 11 54) (S : Matrix (Fin 3) (Fin 3) k)
    (p : Fin 7) (f : V) : Prop :=
  ∀ t ∈ Yset M, t ∉ Ys M S p → f t = 0

theorem CarriedAt.sub {p : Fin 7} {f g : V} (hf : CarriedAt M S p f) (hg : CarriedAt M S p g)
    (cst : F) : CarriedAt M S p (f - cst • g) := by
  intro t ht htp
  simp [hf t ht htp, hg t ht htp]

/-- A nonzero `f ∈ J` carried at `Y_p` meets `Y_p`, so `(ζ_p)₀ = (Sᵀu_p)₀ ≠ 0`. -/
theorem sTu_ne_of_carried (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) {p : Fin 7} {f : V} (hfJ : f ∈ Jspace M) (hf0 : f ≠ 0)
    (hcar : CarriedAt M S p f) : E11Quadrik.sTu S p ≠ 0 := by
  have hY : ∃ t ∈ Yset M, f t ≠ 0 := by
    by_contra hcon
    push Not at hcon
    apply hf0
    refine E11Elf.eq_zero_of_onY hm hs hP hfJ ?_
    funext t
    simp only [onSet_apply, Pi.zero_apply]
    split_ifs with ht
    · exact hcon t ht
    · rfl
  obtain ⟨t, htY, ht⟩ := hY
  by_cases htp : t ∈ Ys M S p
  · exact E11RangDrei.sTu_ne_of_mem hs htp
  · exact absurd (hcar t htY htp) ht

/-- **The carrier triple lies in `D`**: `ζ_p · f ∈ D` for `f ∈ J` carried at `Y_p`. -/
theorem carrier_mem_Dtr (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) {p : Fin 7} {f : V} (hfJ : f ∈ Jspace M)
    (hcar : CarriedAt M S p f) : (fun i => zeta S p i • f) ∈ E11Elf.Dtr M := by
  have hJ : (fun i => zeta S p i • f) ∈ piU 3 (Jspace M) :=
    mem_piU.2 fun i => Submodule.smul_mem _ _ hfJ
  refine (E11Elf.mem_Dtr_iff hm hs hP hJ).2 fun i => ?_
  funext t
  simp only [onSet_apply, Pi.zero_apply]
  split_ifs with htY
  · rw [E11RangDrei.cross_eval]
    by_cases htp : t ∈ Ys M S p
    · rw [crs3_on_Ys htp]
      have e : crs3 (fun l => ι (E11Quadrik.sTuL S p l)) (fun l => (zeta S p l • f) t) i = 0 := by
        fin_cases i <;> simp [crs3, zeta] <;> ring
      rw [e, mul_zero]
    · have h0 := hcar t htY htp
      fin_cases i <;> simp [crs3, h0]
  · rfl

/-- **The carrier triple is not in `a·H`** (K35a): `ζ_p · f = a · h` would give the linear
annihilator `(ζ_p)₀ a₁ − (ζ_p)₁ a₀` of `f ∈ S`. -/
theorem carrier_not_mem_Dker (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) {p : Fin 7} {f : V}
    (hfJ : f ∈ Jspace M) (hf0 : f ≠ 0) (hcar : CarriedAt M S p f) :
    (fun i => zeta S p i • f) ∉ E11Elf.Dker M := by
  intro hD
  have h0 := decomp_aVec_zero M hs
  have hz0 : zeta S p 0 ≠ 0 :=
    (map_ne_zero _).2 (sTu_ne_of_carried hm hs hP hfJ hf0 hcar)
  obtain ⟨-, hrel⟩ := E11Elf.mem_Dker_iff hm hs hP hD
  have e1 := hrel 1
  set D : MvPolynomial (Fin 3) F :=
    MvPolynomial.C (zeta S p 0) * MvPolynomial.X 1 - MvPolynomial.C (zeta S p 1) * MvPolynomial.X 0
    with hDdef
  have hDh : D.IsHomogeneous 1 :=
    (MvPolynomial.isHomogeneous_C_mul_X _ _).sub (MvPolynomial.isHomogeneous_C_mul_X _ _)
  have hD0 : D ≠ 0 := by
    intro h
    have := congrArg (MvPolynomial.eval ![0, 1, 0]) h
    simp [hDdef] at this
    exact hz0 this
  have hfS : f ∈ mulP1 (aVec M) (Jspace M) := by
    have := mul_mem_mulP1 (a := aVec M) hfJ 0
    rwa [h0, one_mul] at this
  apply hf0
  refine E11Elf.no_annihilator hm hs hP hk hDh hD0 hfS ?_
  funext t
  have et := congrFun e1 t
  have e0 : aVec M 0 t = 1 := congrFun h0 t
  simp only [Pi.smul_apply, smul_eq_mul, Pi.mul_apply] at et
  simp only [hDdef, map_sub, map_mul, MvPolynomial.aeval_C, MvPolynomial.aeval_X, Pi.mul_apply,
    Pi.sub_apply, Pi.zero_apply]
  simp only [Pi.algebraMap_apply, Algebra.algebraMap_self, RingHom.id_apply, e0]
  linear_combination -et

/-- **`D = a·H ⊕ F·(ζ_p f)`**: the carrier triple spans `D` modulo `a·H`. -/
theorem Dtr_eq_carrier (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {p : Fin 7} {f : V} (hfJ : f ∈ Jspace M) (hf0 : f ≠ 0) (hcar : CarriedAt M S p f) :
    E11Elf.Dtr M = E11Elf.Dker M ⊔ F ∙ (fun i => zeta S p i • f) := by
  have hmem := carrier_mem_Dtr hm hs hP hfJ hcar
  have hnot := carrier_not_mem_Dker hm hs hP hk hfJ hf0 hcar
  obtain ⟨hlt, -⟩ := E11Elf.five_le_finrank_D hm hs hP hk hu
  have hle : E11Elf.Dker M ⊔ F ∙ (fun i => zeta S p i • f) ≤ E11Elf.Dtr M :=
    sup_le hlt.le ((Submodule.span_singleton_le_iff_mem _ _).2 hmem)
  refine (Submodule.eq_of_le_of_finrank_le hle ?_).symm
  rw [E11Elf.finrank_D hm hs hP hk hu]
  have hlt' : E11Elf.Dker M < E11Elf.Dker M ⊔ F ∙ (fun i => zeta S p i • f) :=
    lt_of_le_of_ne le_sup_left fun e => hnot (e ▸ Submodule.mem_sup_right
      (Submodule.mem_span_singleton_self _))
  have := Submodule.finrank_lt_finrank_of_lt hlt'
  rw [E11Elf.finrank_Dker hm hs hP] at this
  omega

/-- **The components of `a × ζ_p f` span `U`** (Astra §5.1: "Für jedes solche j spannen die
beiden Multiplikate mit P annullierenden Formen ganz U nach K35a"). -/
theorem carrier_span_U (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {p : Fin 7} {f : V} (hfJ : f ∈ Jspace M) (hf0 : f ≠ 0) (hcar : CarriedAt M S p f) :
    Submodule.span F (Set.range (MovingFrame.cross F (aVec M) (fun i => zeta S p i • f))) =
      R328.Usp M := by
  have hmem := carrier_mem_Dtr hm hs hP hfJ hcar
  refine E11Elf.span_cross_eq_U hm hs hP hk hu hmem fun hc => ?_
  exact carrier_not_mem_Dker hm hs hP hk hfJ hf0 hcar ⟨hmem.1, LinearMap.mem_ker.2 hc⟩

/-- **Uniqueness** (Astra §5.1: "Der Raum der Formen j auf W mit Y-Träger nur P ist
eindimensional"): two forms of `J` carried at the same `Y_p` are proportional. -/
theorem carrier_unique (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 2)
    {p : Fin 7} {f g : V} (hfJ : f ∈ Jspace M) (hf0 : f ≠ 0) (hcar : CarriedAt M S p f)
    (hgJ : g ∈ Jspace M) (hgcar : CarriedAt M S p g) : ∃ cst : F, g = cst • f := by
  have hg := carrier_mem_Dtr hm hs hP hgJ hgcar
  rw [Dtr_eq_carrier hm hs hP hk hu hfJ hf0 hcar] at hg
  obtain ⟨d, hd, e, he, hde⟩ := Submodule.mem_sup.1 hg
  obtain ⟨cst, rfl⟩ := Submodule.mem_span_singleton.1 he
  refine ⟨cst, ?_⟩
  by_contra hne
  have hJ' : g - cst • f ∈ Jspace M := Submodule.sub_mem _ hgJ (Submodule.smul_mem _ _ hfJ)
  have hne' : g - cst • f ≠ 0 := sub_ne_zero.2 hne
  apply carrier_not_mem_Dker hm hs hP hk hJ' hne' (hgcar.sub hcar cst)
  have hd' : d = (fun i => zeta S p i • g) - cst • (fun i => zeta S p i • f) := by
    rw [← hde]; abel
  have e : (fun i => zeta S p i • (g - cst • f)) = d := by
    rw [hd']
    funext i
    simp only [Pi.sub_apply, Pi.smul_apply, smul_sub, smul_smul, mul_comm]
  rw [e]
  exact hd

end Frame

end YangBounds.E11Festigkeit
