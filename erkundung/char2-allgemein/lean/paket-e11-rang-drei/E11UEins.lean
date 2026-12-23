module

public import YangBounds.E11Schluss

@[expose] public section

/-! # E₁₁: `u ≥ 1`, and `R_F₂(⟨3,2,11⟩) ≥ 55` reduced to the case `u = 1`

Außerhalb der Stufen, ungeprüft, kein Status.

Order: `erkundung/char2-allgemein/auftrag-opus-lean-e11-u-eins.md`.
Report: `erkundung/char2-allgemein/opus-lean-e11-u-eins.md`.

Prose source: `erkundung/a10-a12/chatgpt-e11-f2-letzter-datensatz.md` §2 (Dot), last paragraph:
"Sei 𝒬 = R(𝐗^[2]) die formale quadratische Spalte in diesen Koordinaten. Auf jedem binären
Repräsentanten P gilt 𝒬(P) = R(P); ihr ausgewerteter Vektor verschwindet also auf Y. Formal ist
𝒬 kein lineares Vielfaches von R … Somit ist ihre Auswertung ein nichtnulliger Erzeuger U₀ der
Geraden U."

Here this is done in the frame coordinates `ã = S^{-T} a` of a `BinaryFrame` (`E11Rahmen.aT`).
Let `R` be the linear relation on a basis `h` of `H` (`E11Elf.e11_rel`), written in `ã` as
`Rⱼ(a) = Σₗ ρⱼₗ ãₗ`. Put `Q = Σⱼ Σₗ ρⱼₗ ãₗ² hⱼ`.

* `Q ∈ HP₂ ⊆ S` (`aT_mul_mem` twice).
* On a point class `Y_q` the vector `ã(t)` is `μ · u_q` with a binary `u_q`
  (`E11Quadrik.aT_on_Yc`), so `ãₗ(t)² = μ ãₗ(t)` and `Q(t) = μ Σⱼ Rⱼ(a(t)) hⱼ(t) = 0`.
  Hence `Q ∈ U = S ∩ F^Ω`.
* If `Q = 0`, the column `(Σₗ ρⱼₗ Yₗ²)ⱼ` (with `Yₗ` the linear form giving `ãₗ`) is a quadratic
  relation, hence `D · R` with a linear form `D` (`Rel₂ = P₁ R`). Comparing at the points
  `eₗ` and `eₗ + eₘ` of the `ã`-coordinates gives `ρⱼₗ = δₗ ρⱼₗ` and, for `δₗ = δₘ = 1`,
  `ρⱼₗ = ρⱼₘ` (characteristic two). So `ρⱼₗ = cⱼ [δₗ = 1]` and `R = c ⊗ ℓ` has rank one,
  against `RankTwo R`.

Main results:

* `u_pos`: in the profile `E₁₁` with `k_H = 11`, for a frame algorithm in characteristic two,
  `U ≠ 0`, i.e. `u ≥ 1`. This replaces, for `u = 0`, the annihilator route of
  `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §6 together with `E11EndtestDrei.sec3_aug`.
* `u_eq_one_noProfile`: in the setting of `NoProfile11AB (ZMod 2) profileE11` only
  `(k_H, L, u) = (11, 21, 1)` remains (`E11Quadrik.e11_k11_noProfile`, `E11Kubik.u_le_two`,
  `E11Schluss.noE11AB_u_two`, `u_pos`).
* `NoE11U1`, `noProfile11AB_of_noU1`, `eleven_rank_of_noU1`: `55 ≤ R_F₂(⟨3,2,11⟩)` follows from
  the exclusion of the single remaining case `(11, 21, 1)`.

Steps inside the case `u = 1` (Dot §2 and §3, first paragraph; Astra §2 and §6, first
paragraph):

* `syzU_u_one`, `ell_eq_one`: `SyzU`, and `ℓ = q_Ω = 1`.
* `first_error_exists`, `first_syzygy`: some first error triple `a × δ(h)` is nonzero; its
  components are `dᵢ U₀ + eᵢ f` with `U₀` spanning `U`, `f ∈ S`, `f_Y ≠ 0`, and
  `D(a) U₀ + E(a) f = 0` with independent linear forms `D`, `E`.
* `card_Y_le`, `CY_le_u1`: `|Y| ≤ 39` and `dim C_Y ≤ 20`.
* `sup_ker_u1`, `local_kernels_u1`: `Σ_P dim K_P ≤ 8` and `⨆_P K_P = F⁴` for the local kernels.
* `binary_zero`, `rel_rank_three_or_binary`: the relation has rank three, or rank two with a
  binary zero.
* `quad_data`: the quadric `Q = ρ(Y^[2])` as data (used by `u_pos`).
* `rank_three_false`, `rank_two_line` (plane geometry over an infinite field of characteristic
  two) and `first_syzygy_line`: the relation has rank two, its kernel is a binary point `u_q`,
  and `E` is parallel to one of the three binary lines through `u_q`.
-/

noncomputable section

namespace YangBounds.E11UEins

open Module MvPolynomial S4BedingterAusschluss K327
open MovingFrame (mulP1 HP Hsp Tsp piU mem_Hsp mem_piU mul_mem_mulP1)
open scoped Matrix

universe u

/-! ## Linear forms -/

section Lin

variable {K : Type*} [Field K]

/-- A form of degree one is `Σᵢ κᵢ Xᵢ`. -/
theorem lin_repr {p : MvPolynomial (Fin 3) K} (hp : p.IsHomogeneous 1) :
    ∃ κ : Fin 3 → K, p = ∑ i, C (κ i) * X i := by
  have hmem : p ∈ homogeneousSubmodule (Fin 3) K 1 := (mem_homogeneousSubmodule 1 p).2 hp
  rw [homogeneousSubmodule_one_eq_span_X] at hmem
  obtain ⟨κ, hκ⟩ := (Submodule.mem_span_range_iff_exists_fun K).1 hmem
  exact ⟨κ, by rw [← hκ]; simp only [smul_eq_C_mul]⟩

theorem isHomogeneous_lin (κ : Fin 3 → K) : (∑ i, C (κ i) * X i : MvPolynomial (Fin 3) K).IsHomogeneous 1 :=
  IsHomogeneous.sum _ _ _ fun i _ => isHomogeneous_C_mul_X (κ i) i

theorem eval_lin (κ x : Fin 3 → K) : eval x (∑ i, C (κ i) * X i) = κ ⬝ᵥ x := by
  simp [dotProduct]

open Classical in
/-- The indicator of `δ = 1`. -/
def ind (δ : Fin 3 → K) (m : Fin 3) : K := if δ m = 1 then 1 else 0

theorem ind_of_eq {δ : Fin 3 → K} {m : Fin 3} (h : δ m = 1) : ind δ m = 1 := by
  classical
  simp [ind, h]

theorem ind_of_ne {δ : Fin 3 → K} {m : Fin 3} (h : δ m ≠ 1) : ind δ m = 0 := by
  classical
  simp [ind, h]

/-- **The squaring identity forces rank one.** If `Σₗ ρₗ yₗ² = (δ · y)(ρ · y)` for all `y` in
characteristic two, then for `δₗ = 1`: `ρₘ = ρₗ` when `δₘ = 1`, and `ρₘ = 0` otherwise. -/
theorem sq_rel (h2 : (2 : K) = 0) {ρ δ : Fin 3 → K}
    (hI : ∀ y : Fin 3 → K, ∑ l, ρ l * y l ^ 2 = (∑ l, δ l * y l) * ∑ l, ρ l * y l)
    {l : Fin 3} (hl : δ l = 1) (m : Fin 3) : ρ m = ρ l * ind δ m := by
  have e1 : ρ m = δ m * ρ m := by
    have := hI (Pi.single m 1)
    fin_cases m <;> simpa [Fin.sum_univ_three] using this
  by_cases hm : δ m = 1
  · rw [ind_of_eq hm, mul_one]
    by_cases hlm : l = m
    · rw [hlm]
    · have key : ρ l + ρ m = (δ l + δ m) * (ρ l + ρ m) := by
        have := hI (Pi.single l 1 + Pi.single m 1)
        fin_cases l <;> fin_cases m <;> simp at hlm <;>
          simp only [Fin.sum_univ_three, Pi.add_apply, Pi.single_apply] at this <;>
          norm_num at this ⊢ <;> linear_combination this
      rw [hl, hm] at key
      linear_combination -key - ρ l * h2
  · rw [ind_of_ne hm, mul_zero]
    have e : ρ m * (1 - δ m) = 0 := by linear_combination e1
    exact (mul_eq_zero.1 e).resolve_right (sub_ne_zero.2 (Ne.symm hm))

/-- `ρ = c · [δ = 1]` for one scalar `c`. -/
theorem sq_rel' (h2 : (2 : K) = 0) {ρ δ : Fin 3 → K}
    (hI : ∀ y : Fin 3 → K, ∑ l, ρ l * y l ^ 2 = (∑ l, δ l * y l) * ∑ l, ρ l * y l) :
    ∃ c : K, ∀ m, ρ m = c * ind δ m := by
  by_cases hS : ∃ l, δ l = 1
  · obtain ⟨l, hl⟩ := hS
    exact ⟨ρ l, fun m => sq_rel h2 hI hl m⟩
  · push Not at hS
    refine ⟨0, fun m => ?_⟩
    have := hI (Pi.single m 1)
    have e1 : ρ m = δ m * ρ m := by fin_cases m <;> simpa [Fin.sum_univ_three] using this
    have e : ρ m * (1 - δ m) = 0 := by linear_combination e1
    rw [(mul_eq_zero.1 e).resolve_right (sub_ne_zero.2 (Ne.symm (hS m))), zero_mul]

theorem lin_ne_zero {c : Fin 3 → K} (hc : c ≠ 0) :
    (∑ i, C (c i) * X i : MvPolynomial (Fin 3) K) ≠ 0 := by
  intro h
  apply hc
  funext i
  have := congrArg (eval (Pi.single i 1)) h
  rw [eval_lin, map_zero] at this
  fin_cases i <;> simpa [dotProduct, Fin.sum_univ_three] using this

end Lin

/-! ## `u ≥ 1` in the frame -/

section Upos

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

/-- The binary points have binary coordinates. -/
theorem bpt_idem (q : Fin 7) (n : Fin 3) : E11Quadrik.bpt F q n * E11Quadrik.bpt F q n =
    E11Quadrik.bpt F q n := by
  fin_cases q <;> fin_cases n <;> simp [E11Quadrik.bpt]

/-- On a point class `ã(t)` is `μ · u` with a binary `u`, so `ãₗ(t)² = μ ãₗ(t)`. -/
theorem aT_sq_on_Ys (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M) {q : Fin 7}
    {t : Fin 54} (ht : t ∈ E11Festigkeit.Ys M S q) (l : Fin 3) :
    ã l t * ã l t = (ι (E11Quadrik.sTu S q))⁻¹ * ã l t := by
  rw [E11Quadrik.aT_on_Yc hF hm ht l]
  calc _ = (ι (E11Quadrik.sTu S q))⁻¹ * ((ι (E11Quadrik.sTu S q))⁻¹ *
        (E11Quadrik.bpt F q l * E11Quadrik.bpt F q l)) := by ring
    _ = _ := by rw [bpt_idem]

/-- `a = SFᵀ ã` pointwise, as a `mulVec`. -/
theorem aVec_mulVec (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M) (t : Fin 54) :
    (fun i => aVec M i t) = (E11Rahmen.SF S)ᵀ *ᵥ (fun a => ã a t) := by
  funext i
  rw [E11Rahmen.aVec_eq hF hm i t]
  simp [Matrix.mulVec, dotProduct, Matrix.transpose_apply, E11Rahmen.SF_apply]

theorem aT_mulVec (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M) (t : Fin 54) :
    (fun a => ã a t) = ((E11Rahmen.SF S)ᵀ)⁻¹ *ᵥ (fun i => aVec M i t) := by
  funext a
  rw [E11Quadrik.aT_eq_R hF hm a t]
  simp [Matrix.mulVec, dotProduct]

/-- **The quadric of the relation, as data** (Dot §2, last paragraph): a basis `h` of `H`, the
linear relation `R` (`E11Elf.e11_rel`) with coefficient matrix `ρ` in the frame coordinates
`ã = S^{-T} a`, and the quadratic column `Q = ρ(Y^[2])` whose evaluation is a nonzero vector of
`U`. Here `Y` is the coordinate vector with `Y(a) = ã`, i.e. `x = Sᵀ y` for `x = a`, `y = ã`. -/
theorem quad_data (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) :
    ∃ (h : Fin 4 → V) (R Qp : Fin 4 → MvPolynomial (Fin 3) F) (ρ : Matrix (Fin 4) (Fin 3) F),
      Submodule.span F (Set.range h) = Hᴱ ∧ LinearIndependent F h ∧
      R ∈ MovingFrame.Rel F (aVec M) h 1 ∧ MovingFrame.RankTwo R ∧
      MovingFrame.Rel F (aVec M) h 3 = (MovingFrame.Pdeg F 2).map (MovingFrame.byVec 4 R) ∧
      (∀ j, (Qp j).IsHomogeneous 2) ∧
      (∀ y j, eval ((E11Rahmen.SF S)ᵀ *ᵥ y) (R j) = ∑ l, ρ j l * y l) ∧
      (∀ y j, eval ((E11Rahmen.SF S)ᵀ *ᵥ y) (Qp j) = ∑ l, ρ j l * y l ^ 2) ∧
      (∀ j t, aeval (aVec M) (R j) t = ∑ l, ρ j l * ã l t) ∧
      MovingFrame.fev F (aVec M) h Qp ∈ R328.Usp M ∧ MovingFrame.fev F (aVec M) h Qp ≠ 0 := by
  classical
  have h2F := E11Rahmen.two_eq_zero_F h2
  obtain ⟨-, hKp, -⟩ := E11Bridge.e11_data hm hs hP
  obtain ⟨h, hh⟩ := E11Elf.exists_span_H hm hs hP
  obtain ⟨hli, R, hR, hR0, hR2, -, r2, r3, -⟩ := E11Elf.e11_rel hm hs hP hk h hh
  have hRh := (MovingFrame.mem_Rel.1 hR).1
  have hRf := (MovingFrame.mem_Rel.1 hR).2
  choose κ hκ using fun j => lin_repr (hRh j)
  set P : Matrix (Fin 3) (Fin 3) F := (E11Rahmen.SF S)ᵀ with hPdef
  set G : Matrix (Fin 3) (Fin 3) F := P⁻¹ with hGdef
  have hPu : IsUnit P.det := by
    rw [hPdef, Matrix.det_transpose]; exact E11Rahmen.isUnit_det_SF hF.2.1
  have hGP : G * P = 1 := Matrix.nonsing_inv_mul P hPu
  have hPG : P * G = 1 := Matrix.mul_nonsing_inv P hPu
  -- the coefficients of `R` in the coordinates `ã`
  set ρ : Fin 4 → Fin 3 → F := fun j => κ j ᵥ* P with hρ
  -- the linear forms `Yₗ` with `Yₗ(a) = ãₗ`
  set Yf : Fin 3 → MvPolynomial (Fin 3) F := fun l => ∑ i, C (G l i) * X i with hYf
  set Qp : Fin 4 → MvPolynomial (Fin 3) F := fun j => ∑ l, C (ρ j l) * Yf l ^ 2 with hQp
  have hYh (l : Fin 3) : (Yf l).IsHomogeneous 1 := isHomogeneous_lin _
  have hQh (j : Fin 4) : (Qp j).IsHomogeneous 2 :=
    IsHomogeneous.sum _ _ _ fun l _ => ((hYh l).pow 2).C_mul _
  -- pointwise values
  have hRt (j : Fin 4) (t : Fin 54) :
      aeval (aVec M) (R j) t = ∑ l, ρ j l * ã l t := by
    rw [hκ j]
    have e : (∑ i, κ j i * aVec M i t) = κ j ⬝ᵥ (fun i => aVec M i t) := rfl
    simp only [map_sum, map_mul, aeval_C, aeval_X, Finset.sum_apply, Pi.mul_apply,
      Pi.algebraMap_apply, Algebra.algebraMap_self, RingHom.id_apply]
    rw [e, aVec_mulVec hF hm t, Matrix.dotProduct_mulVec]
    rfl
  have hYt (l : Fin 3) (t : Fin 54) : aeval (aVec M) (Yf l) t = ã l t := by
    have e := congrFun (aT_mulVec hF hm t) l
    simp only [hYf, map_sum, map_mul, aeval_C, aeval_X, Finset.sum_apply, Pi.mul_apply,
      Pi.algebraMap_apply, Algebra.algebraMap_self, RingHom.id_apply]
    rw [e]
    simp [Matrix.mulVec, dotProduct, hGdef, hPdef]
  have hQt (j : Fin 4) (t : Fin 54) :
      aeval (aVec M) (Qp j) t = ∑ l, ρ j l * (ã l t * ã l t) := by
    simp only [hQp, map_sum, map_mul, map_pow, aeval_C, Finset.sum_apply, Pi.mul_apply,
      Pi.pow_apply, Pi.algebraMap_apply, Algebra.algebraMap_self, RingHom.id_apply, hYt]
    exact Finset.sum_congr rfl fun l _ => by ring
  -- evaluations at `x = Sᵀ y`
  have hYe (y : Fin 3 → F) (l : Fin 3) : eval (P *ᵥ y) (Yf l) = y l := by
    have e : eval (P *ᵥ y) (Yf l) = (G *ᵥ (P *ᵥ y)) l := by
      simp [hYf, Matrix.mulVec, dotProduct]
    rw [e, Matrix.mulVec_mulVec, hGP, Matrix.one_mulVec]
  have hRe (y : Fin 3 → F) (j : Fin 4) : eval (P *ᵥ y) (R j) = ∑ l, ρ j l * y l := by
    rw [hκ j, eval_lin, Matrix.dotProduct_mulVec]
    rfl
  have hQe (y : Fin 3 → F) (j : Fin 4) : eval (P *ᵥ y) (Qp j) = ∑ l, ρ j l * y l ^ 2 := by
    simp only [hQp, map_sum, map_mul, map_pow, eval_C, hYe]
  -- the vector `Q`
  set Qv : V := MovingFrame.fev F (aVec M) h Qp with hQv
  have hQvU : Qv ∈ R328.Usp M := by
    refine ⟨?_, ?_⟩
    · rw [hKp]
      have hmem : Qv ∈ HP (aVec M) (Submodule.span F (Set.range h)) 2 :=
        MovingFrame.map_fev (K := F) (a := aVec M) (h := h) 2 ▸
          Submodule.mem_map_of_mem (MovingFrame.mem_Fdeg.2 hQh)
      rw [hh] at hmem
      exact MovingFrame.mulP1_mono (MovingFrame.mulP1_Hsp_le _) hmem
    · intro t ht
      obtain ⟨q, hq⟩ := E11Festigkeit.Ys_cover hF hm hs (Slope.Brent.mem_Y_of_not_mem_Om hm ht)
      have e := congrFun hRf t
      rw [MovingFrame.fev_apply] at e
      simp only [Finset.sum_apply, Pi.mul_apply, Pi.zero_apply, hRt] at e
      rw [hQv, MovingFrame.fev_apply, Finset.sum_apply]
      simp only [Pi.mul_apply, hQt, aT_sq_on_Ys hF hm hq]
      set μ := (ι (E11Quadrik.sTu S q))⁻¹ with hμ
      calc _ = ∑ j, μ * ((∑ l, ρ j l * ã l t) * h j t) := by
            refine Finset.sum_congr rfl fun j _ => ?_
            rw [show (∑ l, ρ j l * (μ * ã l t)) = μ * ∑ l, ρ j l * ã l t from by
              rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun _ _ => by ring]
            ring
        _ = μ * ∑ j, (∑ l, ρ j l * ã l t) * h j t := by rw [Finset.mul_sum]
        _ = 0 := by rw [e, mul_zero]
  have hQv0 : Qv ≠ 0 := by
    intro hQ0
    have hQrel : Qp ∈ MovingFrame.Rel F (aVec M) h 2 :=
      MovingFrame.mem_Rel.2 ⟨hQh, hQ0⟩
    rw [r2] at hQrel
    obtain ⟨D, hD, hDQ⟩ := hQrel
    have hDh : D.IsHomogeneous 1 := (mem_homogeneousSubmodule 1 D).1 hD
    obtain ⟨δ', hδ'⟩ := lin_repr hDh
    have hDQ' (j : Fin 4) : D * R j = Qp j := by
      have := congrFun hDQ j
      simpa using this
    set δ : Fin 3 → F := δ' ᵥ* P with hδ
    have hDe (y : Fin 3 → F) : eval (P *ᵥ y) D = ∑ l, δ l * y l := by
      rw [hδ', eval_lin, Matrix.dotProduct_mulVec]
      rfl
    have hI (j : Fin 4) (y : Fin 3 → F) :
        ∑ l, ρ j l * y l ^ 2 = (∑ l, δ l * y l) * ∑ l, ρ j l * y l := by
      have e := congrArg (eval (P *ᵥ y)) (hDQ' j)
      rw [map_mul, hDe, hRe] at e
      rw [e]
      simp only [hQp, map_sum, map_mul, map_pow, eval_C, hYe]
    choose cj hcj using fun j => sq_rel' h2F (hI j)
    -- `R = c ⊗ ℓ`
    refine hR2 (∑ l, C (ind δ l) * Yf l) fun j => ⟨cj j, ?_⟩
    apply MvPolynomial.funext
    intro x
    have hx : x = P *ᵥ (G *ᵥ x) := by rw [Matrix.mulVec_mulVec, hPG, Matrix.one_mulVec]
    rw [hx, hRe, map_mul, eval_C, map_sum]
    simp only [map_mul, eval_C, hYe, hcj j, Finset.mul_sum]
    exact Finset.sum_congr rfl fun l _ => by ring
  exact ⟨h, R, Qp, ρ, hh, hli, hR, hR2, r3, hQh, hRe, hQe, hRt, hQvU, hQv0⟩

/-- **`u ≥ 1`** (Dot, `chatgpt-e11-f2-letzter-datensatz.md` §2): in the profile `E₁₁` with
`k_H = 11`, for a frame algorithm in characteristic two, `U = S ∩ F^Ω` is not zero. The
quadric `R(ã^[2])` of the linear `H`-relation, evaluated, is a nonzero vector of `U`
(`quad_data`). -/
theorem u_pos (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M)
    (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) :
    0 < Slope.Brent.uDim M := by
  obtain ⟨_, _, _, _, -, -, -, -, -, -, -, -, -, hQvU, hQv0⟩ := quad_data h2 hF hm hs hP hk
  have hpos : Slope.Brent.uDim M ≠ 0 := by
    intro h0
    have hbot : R328.Usp M = ⊥ := Submodule.finrank_eq_zero.1 h0
    exact hQv0 ((Submodule.mem_bot F).1 (hbot ▸ hQvU))
  omega

end Upos

/-! ## `u = 1`: `SyzU`, `ℓ = q_Ω = 1` (Astra §6, first paragraph)

Astra §6: "Mindestens ein erstes Fehlertripel aus §3 ist nicht null. … Somit dim ℒ = 2,
d_Ω = q_Ω = 1." In Lean: with `u = 1` every `a`-syzygy in `U³` vanishes (`syzU_u_one`, from the
missing linear annihilator), and `ℓ = 0` would make all error triples vanish and kill the linear
relation on `H` (the argument of `E11Elf.syzU_false`). So `ℓ = dim M_Y = 1`, hence
`dim ℒ = ℓ + u = 2` and `q_Ω = 1` by `ℓ = g + d + q − u`. -/

section UOne

variable {k : Type u} [Field k] {alg : BilinearAlgorithm k 3 2 11 54}
  {M : BilinearAlgorithm (RatFunc k) 3 2 11 54}

local notation "F" => RatFunc k
local notation "V" => (Fin 54 → RatFunc k)
local notation "Hᴱ" => Hsp (aVec M) (Jspace M)
local notation "HP₁ᴱ" => mulP1 (aVec M) (Hsp (aVec M) (Jspace M))

/-- **`SyzU` for `u = 1`**: every `s ∈ U³` with `Σ aᵢ sᵢ = 0` vanishes. Write `sᵢ = cᵢ U₀`; then
`(Σ cᵢ aᵢ) U₀ = 0`, and no nonzero vector of `S` has a linear annihilator. -/
theorem syzU_u_one (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 1) :
    E11KZehn.SyzU M := by
  obtain ⟨-, hKp, -⟩ := E11Bridge.e11_data hm hs hP
  intro s hsU hsum
  have hu' : finrank F (R328.Usp M) = 1 := hu
  obtain ⟨U₀, hU₀⟩ := finrank_eq_one_iff'.1 hu'
  obtain ⟨hU₀0, hgen⟩ := hU₀
  choose c hc using fun i => hgen ⟨s i, hsU i⟩
  have hs' (i : Fin 3) : s i = c i • (U₀ : V) := by
    have := congrArg Subtype.val (hc i)
    simpa using this.symm
  set D : MvPolynomial (Fin 3) F := ∑ i, C (c i) * X i with hD
  have hDx : aeval (aVec M) D * (U₀ : V) = 0 := by
    rw [← hsum]
    funext t
    simp only [hD, map_sum, map_mul, aeval_C, aeval_X, Finset.sum_apply, Pi.mul_apply,
      Pi.algebraMap_apply, Algebra.algebraMap_self, RingHom.id_apply, hs', Pi.smul_apply,
      smul_eq_mul, Finset.sum_mul]
    exact Finset.sum_congr rfl fun i _ => by ring
  have hU₀S : (U₀ : V) ∈ mulP1 (aVec M) (Jspace M) := by rw [← hKp]; exact U₀.2.1
  have hD0 : D = 0 := by
    by_contra hD0
    exact hU₀0 (Subtype.ext (E11Elf.no_annihilator hm hs hP hk (isHomogeneous_lin c) hD0
      hU₀S hDx))
  have hc0 (i : Fin 3) : c i = 0 := by
    have := congrArg (eval (Pi.single i 1)) hD0
    rw [eval_lin, map_zero] at this
    fin_cases i <;> simpa [dotProduct, Fin.sum_univ_three] using this
  funext i
  rw [hs' i, hc0 i, zero_smul]
  rfl

/-- **`ℓ = q_Ω = 1` for `u = 1`** (Astra §6, first paragraph). With `ℓ = 0`, `SyzU` makes all
error triples vanish (`E11KZehn.errors_zero`), so `π(aᵢh) = −bᵢh` on `Ω` and the linear relation
on `H` dies (`E11KZehn.relation_zero`), but `dim T(H) = 3 · 4 − 11 = 1`. -/
theorem ell_eq_one (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 1) :
    Slope.Brent.ell M = 1 ∧ Slope.Brent.qDim M = 1 := by
  obtain ⟨-, -, -, -, -, -, -, -, -, dH, -, -, -⟩ := E11Bridge.e11_data hm hs hP
  obtain ⟨hg, hd, -, -⟩ := E11Bridge.profile_components hP
  have he := Slope.Brent.ell_eq M hs
  have hq := Slope.Brent.qOm_le (M := M) hs
  have hq' : (Slope.Brent.qDim M : ℤ) = (Slope.Brent.qOm M : ℤ) := rfl
  have hU := syzU_u_one hm hs hP hk hu
  have hℓ : Slope.Brent.ell M ≠ 0 := by
    intro hℓ
    have hH := E11Bridge.f0N_eq M hs
    have hδ := fun h t ht => E11KZehn.delta_zero_on_Om M hs hℓ hU h (t := t) ht
    have hbot : Tsp (aVec M) Hᴱ = ⊥ := by
      rw [eq_bot_iff]
      intro j hj
      obtain ⟨hjH, hsum⟩ := MovingFrame.mem_Tsp.1 hj
      have hj' (i : Fin 3) : j i ∈ S8.f0N M := by rw [hH]; exact hjH i
      rw [decomp_aVec_zero M hs, one_mul] at hsum
      exact (Submodule.mem_bot _).2 (E11KZehn.relation_zero M hs hδ hj' hsum)
    have hc := MovingFrame.finrank_Tsp (K := F) (a := aVec M) (J := Hᴱ)
    rw [hbot, finrank_bot, hk, dH] at hc
    omega
  omega

/-- A pair of `D` whose first component vanishes has its second component in `U`. -/
theorem snd_mem_U (hs : Scaled M) {p : V × V} (hp : p ∈ R328.Dsp M) (h0 : p.1 = 0) :
    p.2 ∈ R328.Usp M := by
  obtain ⟨⟨-, hy⟩, hY⟩ := (Slope.Brent.mem_Dsp' M).1 hp
  have h2 : onSet (Yset M) p.2 = 0 := by
    have h3 := hY
    rw [map_sub, Slope.Brent.onSet_mul, h0, map_zero, mul_zero, zero_sub, neg_eq_zero] at h3
    exact h3
  exact ⟨hy, (Slope.Brent.onSet_Om_of_Y_zero M hs h2).1⟩

/-- **The first error triples do not all vanish** (Dot §3, start, for `u = 1`). If
`a × δ(h) = (m(h), −u₂(h), u₁(h))` vanished for every `h ∈ H`, then the pairs `(uᵢ, wᵢ)` and
`(m, q)` of `D` would have vanishing first component, so `wᵢ(h)`, `q(h) ∈ U`; `SyzU` applied to
`b × δ(h) = (q(h), −w₂(h), w₁(h))` kills the second errors too, and then `π(aᵢh) = −bᵢh` on `Ω`
kills the linear relation on `H`, against `dim T(H) = 1` (as in `E11KZehn.errors_zero`,
`E11KZehn.delta_zero_on_Om`, with `ℓ = 0` replaced by the vanishing of the first triples). -/
theorem first_error_exists (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 1) :
    ∃ h : S8.f0N M, (![Slope.Brent.brentU M (Slope.Brent.mixSyz M h),
      -Slope.Brent.uOnH M ![0, 1] h, Slope.Brent.uOnH M ![1, 0] h] : Fin 3 → V) ≠ 0 := by
  obtain ⟨-, -, -, -, -, -, -, -, -, dH, -, -, -⟩ := E11Bridge.e11_data hm hs hP
  have hU := syzU_u_one hm hs hP hk hu
  by_contra hall
  push Not at hall
  have h0 := decomp_aVec_zero M hs
  -- all four directional errors vanish
  have herr (h : S8.f0N M) : Slope.Brent.uOnH M ![1, 0] h = 0 ∧
      Slope.Brent.uOnH M ![0, 1] h = 0 ∧ Slope.Brent.wOnH M ![1, 0] h = 0 ∧
      Slope.Brent.wOnH M ![0, 1] h = 0 := by
    have hs1 := hall h
    have em := congrFun hs1 0
    have eu2 := congrFun hs1 1
    have eu1 := congrFun hs1 2
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.head_cons, Matrix.tail_cons, Pi.zero_apply, neg_eq_zero] at em eu2 eu1
    have q1 := snd_mem_U hs (E11KZehn.dir_pair_mem M hs ![1, 0] h) eu1
    have q2 := snd_mem_U hs (E11KZehn.dir_pair_mem M hs ![0, 1] h) eu2
    have qm := snd_mem_U hs (Slope.Brent.brent_pair_mem M hs (Slope.Brent.mixSyz M h)) em
    have hs2 := hU ![Slope.Brent.brentQ M (Slope.Brent.mixSyz M h),
      -Slope.Brent.wOnH M ![0, 1] h, Slope.Brent.wOnH M ![1, 0] h] (by
      intro i
      fin_cases i
      · exact qm
      · exact (R328.Usp M).neg_mem q2
      · exact q1) (by
      rw [Fin.sum_univ_three]
      simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
        Matrix.head_cons, Matrix.tail_cons]
      have k1 := E11KZehn.uOnH_e1 M h
      have k2 := E11KZehn.uOnH_e2 M h
      have km := Slope.Brent.brentU_mix M hs h
      rw [eu1] at k1
      rw [eu2] at k2
      rw [em] at km
      rw [Slope.Brent.brentQ_mix, E11KZehn.wOnH_e1, E11KZehn.wOnH_e2, h0]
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
  -- hence `π(aᵢh) = −bᵢh` on `Ω`
  have hδ (h : S8.f0N M) (t : Fin 54) (ht : t ∈ Om M) :
      R328.piN M h t + bVec M 0 t * (h : V) t = 0 ∧
        Slope.Brent.piA1 M h t + bVec M 1 t * (h : V) t = 0 ∧
        Slope.Brent.piA2 M h t + bVec M 2 t * (h : V) t = 0 := by
    obtain ⟨u1, u2, w1, w2⟩ := herr h
    have k1 := congrFun (E11KZehn.uOnH_e1 M h) t
    have k2 := congrFun (E11KZehn.uOnH_e2 M h) t
    have k3 := congrFun (E11KZehn.wOnH_e1 M h) t
    have k4 := congrFun (E11KZehn.wOnH_e2 M h) t
    rw [u1] at k1; rw [u2] at k2; rw [w1] at k3; rw [w2] at k4
    simp only [Pi.add_apply, Pi.sub_apply, Pi.mul_apply, Pi.zero_apply] at k1 k2 k3 k4
    have c1 : cVec M 1 t * (R328.piN M h t + bVec M 0 t * (h : V) t) = 0 := by
      simp only [cVec, Pi.sub_apply, Pi.mul_apply] at k1 k3 ⊢
      linear_combination (-(bVec M 0 t)) * k1 + k3
    have c2 : cVec M 2 t * (R328.piN M h t + bVec M 0 t * (h : V) t) = 0 := by
      simp only [cVec, Pi.sub_apply, Pi.mul_apply] at k2 k4 ⊢
      linear_combination (-(bVec M 0 t)) * k2 + k4
    have d0 : R328.piN M h t + bVec M 0 t * (h : V) t = 0 := by
      rcases E11KZehn.c_ne_zero_on_Om M hs ht with hc | hc
      · exact (mul_eq_zero.mp c1).resolve_left hc
      · exact (mul_eq_zero.mp c2).resolve_left hc
    refine ⟨d0, ?_, ?_⟩
    · simp only [cVec, Pi.sub_apply, Pi.mul_apply] at k1
      linear_combination -k1 + aVec M 1 t * d0
    · simp only [cVec, Pi.sub_apply, Pi.mul_apply] at k2
      linear_combination -k2 + aVec M 2 t * d0
  -- the linear relation on `H` dies
  have hH := E11Bridge.f0N_eq M hs
  have hbot : Tsp (aVec M) Hᴱ = ⊥ := by
    rw [eq_bot_iff]
    intro j hj
    obtain ⟨hjH, hsum⟩ := MovingFrame.mem_Tsp.1 hj
    have hj' (i : Fin 3) : j i ∈ S8.f0N M := by rw [hH]; exact hjH i
    rw [decomp_aVec_zero M hs, one_mul] at hsum
    exact (Submodule.mem_bot _).2 (E11KZehn.relation_zero M hs hδ hj' hsum)
  have hc := MovingFrame.finrank_Tsp (K := F) (a := aVec M) (J := Hᴱ)
  rw [hbot, finrank_bot, hk, dH] at hc
  omega

/-! ## The first syzygy `D(a) U₀ + E(a) f = 0` -/

/-- The first error triple `a × δ(h) = (m(h), −u₂(h), u₁(h))`. -/
def firstTriple (h : S8.f0N M) : Fin 3 → V :=
  ![Slope.Brent.brentU M (Slope.Brent.mixSyz M h), -Slope.Brent.uOnH M ![0, 1] h,
    Slope.Brent.uOnH M ![1, 0] h]

/-- The first component of a pair of `D` lies in `K′`, and its `Y`-part in `M_Y`. -/
theorem fst_mem {p : V × V} (hp : p ∈ R328.Dsp M) :
    p.1 ∈ Kprime M ∧ onSet (Yset M) p.1 ∈ Slope.Brent.MY M := by
  obtain ⟨⟨hx, hy⟩, hY⟩ := (Slope.Brent.mem_Dsp' M).1 hp
  refine ⟨hx, ⟨p.1, hx, rfl⟩, ?_⟩
  change bVec M 0 * onSet (Yset M) p.1 ∈ Slope.Brent.CY M
  have e : bVec M 0 * onSet (Yset M) p.1 = onSet (Yset M) p.2 := by
    rw [← Slope.Brent.onSet_mul]
    have h2 := hY
    rw [map_sub] at h2
    exact sub_eq_zero.mp h2
  rw [e]
  exact ⟨p.2, decomp_Kprime_le_Kpp M hy, rfl⟩

theorem firstTriple_mem (hs : Scaled M) (h : S8.f0N M) (i : Fin 3) :
    firstTriple h i ∈ Kprime M ∧ onSet (Yset M) (firstTriple h i) ∈ Slope.Brent.MY M := by
  fin_cases i
  · exact fst_mem (Slope.Brent.brent_pair_mem M hs (Slope.Brent.mixSyz M h))
  · obtain ⟨h1, h2⟩ := fst_mem (E11KZehn.dir_pair_mem M hs ![0, 1] h)
    change -Slope.Brent.uOnH M ![0, 1] h ∈ Kprime M ∧
      onSet (Yset M) (-Slope.Brent.uOnH M ![0, 1] h) ∈ Slope.Brent.MY M
    rw [map_neg]
    exact ⟨(Kprime M).neg_mem h1, (Slope.Brent.MY M).neg_mem h2⟩
  · exact fst_mem (E11KZehn.dir_pair_mem M hs ![1, 0] h)

theorem firstTriple_sum (hs : Scaled M) (h : S8.f0N M) :
    ∑ i, aVec M i * firstTriple h i = 0 := by
  have h0 := decomp_aVec_zero M hs
  rw [Fin.sum_univ_three]
  simp only [firstTriple, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
    Matrix.head_cons, Matrix.tail_cons]
  rw [Slope.Brent.brentU_mix M hs, E11KZehn.uOnH_e1, E11KZehn.uOnH_e2, h0]
  funext t
  simp only [cVec, Pi.add_apply, Pi.sub_apply, Pi.mul_apply, Pi.neg_apply, Pi.one_apply,
    Pi.zero_apply]
  ring

/-- No nonzero vector of `S` has a linear annihilator, in coordinates. -/
theorem no_lin_ann (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) {c : Fin 3 → F} (hc : c ≠ 0) {x : V}
    (hx : x ∈ mulP1 (aVec M) (Jspace M)) (hcx : ∀ t, (∑ i, c i * aVec M i t) * x t = 0) :
    x = 0 := by
  refine E11Elf.no_annihilator hm hs hP hk (isHomogeneous_lin c) (lin_ne_zero hc) hx ?_
  funext t
  simp only [map_sum, map_mul, aeval_C, aeval_X, Finset.sum_apply, Pi.mul_apply,
    Pi.algebraMap_apply, Algebra.algebraMap_self, RingHom.id_apply, Pi.zero_apply]
  exact hcx t

/-- **The first syzygy** (Dot §3, first paragraph, for `u = 1`): there are `h ∈ H`, a generator
`U₀` of `U`, a vector `f ∈ S` with `f_Y ≠ 0`, and coefficient vectors `d`, `e` of independent
linear forms `D`, `E` with `firstTriple h = d U₀ + e f` and `D(a) U₀ + E(a) f = 0`.

The components of a nonzero first triple lie in `K′` with `Y`-parts in the line `M_Y`
(`ℓ = 1`); not all `Y`-parts vanish (`SyzU`); subtracting multiples of one component `f` leaves
vectors of `U`. `E = 0` or `D = c E` would give a linear annihilator of `U₀` or of `c U₀ + f`. -/
theorem first_syzygy (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 1) :
    ∃ (h : S8.f0N M) (U₀ f : V) (d e : Fin 3 → F), U₀ ∈ R328.Usp M ∧ U₀ ≠ 0 ∧
      f ∈ mulP1 (aVec M) (Jspace M) ∧ onSet (Yset M) f ≠ 0 ∧
      (∀ i, firstTriple h i = d i • U₀ + e i • f) ∧ e ≠ 0 ∧ (∀ c : F, d ≠ c • e) ∧
      ∀ t, (∑ i, d i * aVec M i t) * U₀ t + (∑ i, e i * aVec M i t) * f t = 0 := by
  obtain ⟨-, hKp, -⟩ := E11Bridge.e11_data hm hs hP
  have hU := syzU_u_one hm hs hP hk hu
  obtain ⟨hℓ, -⟩ := ell_eq_one hm hs hP hk hu
  obtain ⟨h, hT⟩ := first_error_exists hm hs hP hk hu
  change firstTriple h ≠ 0 at hT
  have hmem := firstTriple_mem hs h
  have hsum := firstTriple_sum hs h
  -- a component with nonzero `Y`-part
  obtain ⟨i₀, hi₀⟩ : ∃ i, onSet (Yset M) (firstTriple h i) ≠ 0 := by
    by_contra hall
    push Not at hall
    exact hT (hU _ (fun i => ⟨(hmem i).1, (Slope.Brent.onSet_Om_of_Y_zero M hs (hall i)).1⟩)
      hsum)
  obtain ⟨f, hf⟩ : ∃ f, f = firstTriple h i₀ := ⟨_, rfl⟩
  have hfK : f ∈ Kprime M := hf ▸ (hmem i₀).1
  have hfY : onSet (Yset M) f ≠ 0 := hf ▸ hi₀
  have hfMY : onSet (Yset M) f ∈ Slope.Brent.MY M := hf ▸ (hmem i₀).2
  -- the generator `U₀` of `U`
  have hu' : finrank F (R328.Usp M) = 1 := hu
  obtain ⟨U₀, hU₀0, hgen⟩ := finrank_eq_one_iff'.1 hu'
  have hU₀0' : (U₀ : V) ≠ 0 := fun e => hU₀0 (Subtype.ext e)
  have hU₀S : (U₀ : V) ∈ mulP1 (aVec M) (Jspace M) := by rw [← hKp]; exact U₀.2.1
  have hU₀Y : onSet (Yset M) (U₀ : V) = 0 := by
    funext t
    simp only [onSet_apply, Pi.zero_apply]
    split_ifs with ht
    · exact mem_KOn.mp U₀.2.2 t (fun hO => R328.fas_not_mem_Y_of_Om M hO ht)
    · rfl
  -- `M_Y` is spanned by `f_Y`
  have hfY' : (⟨onSet (Yset M) f, hfMY⟩ : Slope.Brent.MY M) ≠ 0 :=
    fun e => hfY (congrArg Subtype.val e)
  have hMY := (finrank_eq_one_iff_of_ne_zero' _ hfY').1 hℓ
  have hdec (i : Fin 3) : ∃ d e : F, firstTriple h i = d • (U₀ : V) + e • f := by
    obtain ⟨c, hc⟩ := hMY ⟨_, (hmem i).2⟩
    have hc' : c • onSet (Yset M) f = onSet (Yset M) (firstTriple h i) :=
      congrArg Subtype.val hc
    have hY0 : onSet (Yset M) (firstTriple h i - c • f) = 0 := by
      rw [map_sub, map_smul, hc', sub_self]
    have hK : firstTriple h i - c • f ∈ Kprime M := sub_mem (hmem i).1 ((Kprime M).smul_mem _ hfK)
    obtain ⟨μ, hμ⟩ := hgen ⟨_, ⟨hK, (Slope.Brent.onSet_Om_of_Y_zero M hs hY0).1⟩⟩
    refine ⟨μ, c, ?_⟩
    have hμ' : μ • (U₀ : V) = firstTriple h i - c • f := congrArg Subtype.val hμ
    rw [hμ']
    abel
  choose d e hde using hdec
  have key (t : Fin 54) :
      (∑ i, d i * aVec M i t) * (U₀ : V) t + (∑ i, e i * aVec M i t) * f t = 0 := by
    have := congrFun hsum t
    simp only [Finset.sum_apply, Pi.mul_apply, hde, Pi.add_apply, Pi.smul_apply, smul_eq_mul,
      Fin.sum_univ_three, Pi.zero_apply] at this ⊢
    linear_combination this
  -- `E ≠ 0`
  have he : e ≠ 0 := by
    intro he
    have hd : d ≠ 0 := by
      intro hd
      apply hT
      funext i
      rw [hde i, hd, he]
      simp
    exact hU₀0' (no_lin_ann hm hs hP hk hd hU₀S fun t => by
      have := key t
      simp only [he, Pi.zero_apply, zero_mul, Finset.sum_const_zero, add_zero] at this
      exact this)
  -- `D` is not a multiple of `E`
  have hde' (c : F) : d ≠ c • e := by
    intro hdc
    have hx : c • (U₀ : V) + f ∈ mulP1 (aVec M) (Jspace M) :=
      add_mem ((mulP1 (aVec M) (Jspace M)).smul_mem _ hU₀S) (by rw [← hKp]; exact hfK)
    have h0 := no_lin_ann hm hs hP hk he hx fun t => by
      have := key t
      simp only [hdc, Pi.smul_apply, smul_eq_mul] at this
      simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
      have e1 : ∑ i, c * e i * aVec M i t = c * ∑ i, e i * aVec M i t := by
        rw [Finset.mul_sum]
        exact Finset.sum_congr rfl fun i _ => by ring
      rw [e1] at this
      linear_combination this
    apply hfY
    have : f = -(c • (U₀ : V)) := eq_neg_of_add_eq_zero_right h0
    rw [this, map_neg, map_smul, hU₀Y, smul_zero, neg_zero]
  exact ⟨h, U₀, f, d, e, U₀.2, hU₀0', by rw [← hKp]; exact hfK, hfY, hde, he, hde', key⟩

/-! ## `dim C_Y ≤ 20` for `u = 1` -/

/-- For a pair `(x, y)` of `D`, `b₀ x_Y = y_Y ∈ K′_Y`. -/
theorem b0_fst_mem {p : V × V} (hp : p ∈ R328.Dsp M) :
    bVec M 0 * onSet (Yset M) p.1 ∈ Slope.Brent.KpY M := by
  obtain ⟨⟨-, hy⟩, hY⟩ := (Slope.Brent.mem_Dsp' M).1 hp
  have e : bVec M 0 * onSet (Yset M) p.1 = onSet (Yset M) p.2 := by
    rw [← Slope.Brent.onSet_mul]
    have h2 := hY
    rw [map_sub] at h2
    exact sub_eq_zero.mp h2
  rw [e]
  exact ⟨p.2, hy, rfl⟩

theorem firstTriple_b0 (hs : Scaled M) (h : S8.f0N M) (i : Fin 3) :
    bVec M 0 * onSet (Yset M) (firstTriple h i) ∈ Slope.Brent.KpY M := by
  fin_cases i
  · exact b0_fst_mem (Slope.Brent.brent_pair_mem M hs (Slope.Brent.mixSyz M h))
  · have := b0_fst_mem (E11KZehn.dir_pair_mem M hs ![0, 1] h)
    change bVec M 0 * onSet (Yset M) (-Slope.Brent.uOnH M ![0, 1] h) ∈ Slope.Brent.KpY M
    rw [map_neg, mul_neg]
    exact (Slope.Brent.KpY M).neg_mem this
  · exact b0_fst_mem (E11KZehn.dir_pair_mem M hs ![1, 0] h)

/-- `F^Y = K′_Y + b₀ K′_Y`: Brent gives `Fʳ = K′ + span{bᵢ q_k}`, and on `Y`, `bᵢ = aᵢ b₀`
with `aᵢ q_k ∈ K′`. -/
theorem onSet_mem_sup (hs : Scaled M) (v : V) :
    onSet (Yset M) v ∈ Slope.Brent.KpY M ⊔
      (Slope.Brent.KpY M).map (LinearMap.mulLeft F (bVec M 0)) := by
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
  have hv' : v ∈ Kprime M ⊔ Submodule.span F
      (Set.range fun ik : Fin 3 × Fin 11 => bVec M ik.1 * qVec M ik.2) := by
    rw [decomp_Kprime_sup_span M]; trivial
  obtain ⟨k', hk', w, hw, rfl⟩ := Submodule.mem_sup.1 hv'
  obtain ⟨w', hw'K, hw'Y⟩ := hspan w hw
  rw [map_add, hw'Y]
  exact Submodule.add_mem_sup ⟨k', hk', rfl⟩ ⟨onSet (Yset M) w', ⟨w', hw'K, rfl⟩, rfl⟩

/-- `dim K′_Y = dim S − u = 20`. -/
theorem finrank_KpY (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hu : Slope.Brent.uDim M = 1) :
    finrank F (Slope.Brent.KpY M) = 20 := by
  obtain ⟨-, hKp, -, -, -, -, -, dS, -⟩ := E11Bridge.e11_data hm hs hP
  have e := YangN3Teil3.finrank_map_add_finrank_inf_ker (onSet (K := F) (Yset M)) (Kprime M)
  rw [Slope.Brent.inf_ker_onSet_Y M hs] at e
  have hU : finrank F ↥(Kprime M ⊓ KOn (Om M)) = 1 := hu
  have hK : finrank F (Kprime M) = 21 := by rw [hKp]; exact dS
  change finrank F ((Kprime M).map (onSet (Yset M))) = 20
  omega

/-- **`|Y| ≤ 39`** (Astra §2, "ℓ₀ = 2 dim S_Y − |Y|"): `F^Y = K′_Y + b₀K′_Y`, and the map
`x ↦ b₀x mod K′_Y` on `K′_Y` has the nonzero vector `f_Y` of a first triple in its kernel. -/
theorem card_Y_le (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 1) :
    (Yset M).card ≤ 39 := by
  set Ky := Slope.Brent.KpY M with hKydef
  have hKy : finrank F Ky = 20 := finrank_KpY hm hs hP hu
  -- a nonzero vector of `K′_Y` with `b₀ x ∈ K′_Y`
  obtain ⟨x, hxK, hx0, hbx⟩ : ∃ x ∈ Ky, x ≠ 0 ∧ bVec M 0 * x ∈ Ky := by
    have hU := syzU_u_one hm hs hP hk hu
    obtain ⟨h, hT⟩ := first_error_exists hm hs hP hk hu
    change firstTriple h ≠ 0 at hT
    have hmem := firstTriple_mem hs h
    obtain ⟨i₀, hi₀⟩ : ∃ i, onSet (Yset M) (firstTriple h i) ≠ 0 := by
      by_contra hall
      push Not at hall
      exact hT (hU _ (fun i => ⟨(hmem i).1, (Slope.Brent.onSet_Om_of_Y_zero M hs (hall i)).1⟩)
        (firstTriple_sum hs h))
    exact ⟨_, ⟨_, (hmem i₀).1, rfl⟩, hi₀, firstTriple_b0 hs h i₀⟩
  let φ : V →ₗ[F] V ⧸ Ky := Ky.mkQ ∘ₗ LinearMap.mulLeft F (bVec M 0)
  have hr := YangN3Teil3.finrank_map_add_finrank_inf_ker φ Ky
  have hxm : x ∈ Ky ⊓ LinearMap.ker φ := by
    refine ⟨hxK, ?_⟩
    change Ky.mkQ (bVec M 0 * x) = 0
    rw [Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero]
    exact hbx
  have hker : finrank F ↥(Ky ⊓ LinearMap.ker φ) ≠ 0 := by
    intro h0
    rw [Submodule.finrank_eq_zero] at h0
    rw [h0] at hxm
    exact hx0 ((Submodule.mem_bot F).1 hxm)
  set B := Ky.map (LinearMap.mulLeft F (bVec M 0))
  have hp := YangN3Teil3.finrank_map_mkQ_add (Ky ⊔ B) Ky le_sup_left
  rw [Submodule.map_sup] at hp
  have hzero : Ky.map Ky.mkQ = ⊥ := by simp
  rw [hzero, bot_sup_eq, ← Submodule.map_comp] at hp
  change finrank F (Ky.map φ) + _ = _ at hp
  -- `F^Y ⊆ K′_Y + b₀K′_Y`
  have hY : KOn (K := F) (Yset M) ≤ Ky ⊔ B := by
    intro v hv
    have e : onSet (Yset M) v = v := by
      funext t
      simp only [onSet_apply]
      split_ifs with ht
      · rfl
      · exact (mem_KOn.mp hv t ht).symm
    rw [← e]
    exact onSet_mem_sup hs v
  have hcard := Submodule.finrank_mono hY
  rw [finrank_KOn] at hcard
  omega

/-- **`dim C_Y ≤ 20`** for `u = 1` (Astra §2, "Bei dΩ = 1 ist S_Y = C_Y"): from
`dim C_Y = dim C − dim (C ∩ F^Ω) = 34 − (|Ω| − q_Ω)`, `q_Ω = 1` and `|Ω| = 54 − |Y| ≥ 15`. -/
theorem CY_le_u1 (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 1) :
    finrank F ((mulP1 (aVec M) (mulP1 (aVec M) (mulP1 (aVec M) Hᴱ))).map
      (onSet (Yset M))) ≤ 20 := by
  obtain ⟨-, -, hKpp, -, -, -, -, -, dC, -⟩ := E11Bridge.e11_data hm hs hP
  have hJ := E11Elf.J_eq_HP1 hm hs hP hk
  have hC : mulP1 (aVec M) (mulP1 (aVec M) (mulP1 (aVec M) Hᴱ)) = Kpp M := by
    rw [hKpp, hJ]
  rw [hC]
  have hCdim : finrank F (Kpp M) = 34 := by rw [hKpp]; exact dC
  have hY := card_Y_le hm hs hP hk hu
  have hcard := Slope.Binary.card_Y_add_card_Om (M := M) hs
  have hq1 := (ell_eq_one hm hs hP hk hu).2
  have hC1 := YangN3Teil3.finrank_map_add_finrank_inf_ker (onSet (K := F) (Yset M)) (Kpp M)
  rw [Slope.Brent.inf_ker_onSet_Y M hs] at hC1
  have hq := YangN3Teil3.finrank_map_add_finrank_inf_ker (Kpp M).mkQ (KOn (K := F) (Om M))
  rw [Submodule.ker_mkQ, finrank_KOn] at hq
  have hcomm : finrank F ↥(KOn (K := F) (Om M) ⊓ Kpp M) = finrank F ↥(Kpp M ⊓ KOn (Om M)) := by
    rw [inf_comm]
  have e3 : Slope.Brent.qDim M = finrank F ↥((KOn (K := F) (Om M)).map (Kpp M).mkQ) := rfl
  omega

end UOne


/-! ## Plane geometry for the first syzygy (Dot §3) -/

section Plane

variable {K : Type*} [Field K]

local notation "pt" => E11Quadrik.bpt K

/-- The linear form `y ↦ v ⬝ᵥ y`. -/
def dotL (v : Fin 3 → K) : Module.Dual K (Fin 3 → K) where
  toFun y := v ⬝ᵥ y
  map_add' x y := dotProduct_add v x y
  map_smul' c x := by simp [dotProduct_smul]

/-- A product of linear forms vanishing on a subspace over an infinite field has a factor
vanishing on it (`Module.Dual.exists_forall_mem_ne_zero_of_forall_exists`). -/
theorem avoid [Infinite K] {n : ℕ} (P : Submodule K (Fin 3 → K)) (ℓ : Fin n → Fin 3 → K)
    (h : ∀ y ∈ P, ∏ i, ℓ i ⬝ᵥ y = 0) : ∃ i, ∀ y ∈ P, ℓ i ⬝ᵥ y = 0 := by
  by_contra hne
  push Not at hne
  obtain ⟨y, hyP, hy⟩ := Module.Dual.exists_forall_mem_ne_zero_of_forall_exists P
    (fun i => dotL (ℓ i)) hne
  exact Finset.prod_ne_zero_iff.2 (fun i _ => hy i) (h y hyP)

/-- A linear form vanishing on `ker ε` is parallel to `ε`. -/
theorem par_of_ker {ε β : Fin 3 → K} (h : ∀ y, ε ⬝ᵥ y = 0 → β ⬝ᵥ y = 0) (i j : Fin 3) :
    β i * ε j = β j * ε i := by
  have := h (Pi.single i (ε j) - Pi.single j (ε i)) (by
    simp only [dotProduct_sub, dotProduct_single]; ring)
  simp only [dotProduct_sub, dotProduct_single] at this
  linear_combination this

theorem smul_of_par {ε δ : Fin 3 → K} (hε : ε ≠ 0) (h : ∀ i j, δ i * ε j = δ j * ε i) :
    ∃ c : K, δ = c • ε := by
  obtain ⟨m, hm⟩ := Function.ne_iff.1 hε
  have hm' : ε m ≠ 0 := hm
  refine ⟨δ m / ε m, funext fun l => ?_⟩
  have e := h l m
  simp only [Pi.smul_apply, smul_eq_mul]
  field_simp
  linear_combination e

/-- **One of three lines** (Dot §3, "E | R ∧ 𝒬", in evaluated form): if `(α·y)(β·y)(γ·y)`
vanishes on `ker ε` off `ker δ`, with `δ ∦ ε`, then one of `α, β, γ` vanishes on `ker ε`. -/
theorem one_of_three [Infinite K] {ε δ : Fin 3 → K} (hε : ε ≠ 0) (hδ : ∀ c : K, δ ≠ c • ε)
    (α β γ : Fin 3 → K)
    (h : ∀ y, ε ⬝ᵥ y = 0 → δ ⬝ᵥ y ≠ 0 → (α ⬝ᵥ y) * (β ⬝ᵥ y) * (γ ⬝ᵥ y) = 0) :
    (∀ y, ε ⬝ᵥ y = 0 → α ⬝ᵥ y = 0) ∨ (∀ y, ε ⬝ᵥ y = 0 → β ⬝ᵥ y = 0) ∨
      (∀ y, ε ⬝ᵥ y = 0 → γ ⬝ᵥ y = 0) := by
  obtain ⟨i, hi⟩ := avoid (LinearMap.ker (dotL ε)) ![δ, α, β, γ] fun y hy => by
    have hy' : ε ⬝ᵥ y = 0 := hy
    simp only [Fin.prod_univ_four, Matrix.cons_val_zero, Matrix.cons_val_one,
      Matrix.cons_val_two, Matrix.cons_val_three, Matrix.head_cons, Matrix.tail_cons]
    by_cases hd : δ ⬝ᵥ y = 0
    · rw [hd]; ring
    · rw [mul_assoc, mul_assoc, ← mul_assoc (α ⬝ᵥ y), h y hy' hd, mul_zero]
  have hi' (y : Fin 3 → K) (hy : ε ⬝ᵥ y = 0) := hi y hy
  fin_cases i
  · exfalso
    obtain ⟨c, hc⟩ := smul_of_par hε (par_of_ker fun y hy => by simpa using hi' y hy)
    exact hδ c hc
  · exact Or.inl fun y hy => by simpa using hi' y hy
  · exact Or.inr (Or.inl fun y hy => by simpa using hi' y hy)
  · exact Or.inr (Or.inr fun y hy => by simpa using hi' y hy)

/-- If one of three linear forms with vanishing `k`-th coefficient vanishes on `ker ε`, then
`ε_k = 0`. -/
theorem third_zero [Infinite K] {ε δ : Fin 3 → K} (hε : ε ≠ 0) (hδ : ∀ c : K, δ ≠ c • ε)
    {α β γ : Fin 3 → K} {k a b c : Fin 3} (hα : α k = 0) (hβ : β k = 0) (hγ : γ k = 0)
    (ha : α a ≠ 0) (hb : β b ≠ 0) (hc : γ c ≠ 0)
    (h : ∀ y, ε ⬝ᵥ y = 0 → δ ⬝ᵥ y ≠ 0 → (α ⬝ᵥ y) * (β ⬝ᵥ y) * (γ ⬝ᵥ y) = 0) :
    ε k = 0 := by
  rcases one_of_three hε hδ α β γ h with hA | hA | hA
  · have := par_of_ker hA a k
    rw [hα, zero_mul] at this
    exact (mul_eq_zero.1 this).resolve_left ha
  · have := par_of_ker hA b k
    rw [hβ, zero_mul] at this
    exact (mul_eq_zero.1 this).resolve_left hb
  · have := par_of_ker hA c k
    rw [hγ, zero_mul] at this
    exact (mul_eq_zero.1 this).resolve_left hc

/-- **Rank three is impossible** (Dot §3, "Bei Rang drei ist dies unmöglich"): if `ρ` is
injective and `ρy ∥ ρy^[2]` on `ker ε` off `ker δ` with `δ ∦ ε`, then `y ∥ y^[2]` there, so
`yᵢyⱼ(yⱼ − yᵢ) = 0`, and every coordinate of `ε` vanishes. -/
theorem rank_three_false [Infinite K] {ρ : Matrix (Fin 4) (Fin 3) K}
    (hinj : ∀ y, ρ *ᵥ y = 0 → y = 0) {ε δ : Fin 3 → K} (hε : ε ≠ 0) (hδ : ∀ c : K, δ ≠ c • ε)
    (hpar : ∀ y, ε ⬝ᵥ y = 0 → δ ⬝ᵥ y ≠ 0 →
      E11RangEins.Par4 (ρ *ᵥ y) (ρ *ᵥ fun l => y l ^ 2)) : False := by
  have key (y : Fin 3 → K) (hy : ε ⬝ᵥ y = 0) (hd : δ ⬝ᵥ y ≠ 0) (i j : Fin 3) :
      y i * y j ^ 2 = y j * y i ^ 2 := by
    by_cases h0 : ρ *ᵥ y = 0
    · rw [hinj y h0]; simp
    · obtain ⟨c, hc⟩ := E11RangEins.exists_smul_of_par4 h0 (hpar y hy hd)
      have hy2 : (fun l => y l ^ 2) = c • y := sub_eq_zero.1 (hinj _ (by
        rw [Matrix.mulVec_sub, hc, Matrix.mulVec_smul, sub_self]))
      have ei := congrFun hy2 i
      have ej := congrFun hy2 j
      simp only [Pi.smul_apply, smul_eq_mul] at ei ej
      rw [ei, ej]; ring
  have h2 : ε 2 = 0 := third_zero (α := ![1, 0, 0]) (β := ![0, 1, 0]) (γ := ![-1, 1, 0])
    (a := 0) (b := 1) (c := 1) hε hδ (by simp) (by simp) (by simp) (by simp) (by simp)
    (by simp) fun y hy hd => by
      have := key y hy hd 0 1
      simp [dotProduct, Fin.sum_univ_three, -mul_eq_zero]
      linear_combination this
  have h1 : ε 1 = 0 := third_zero (α := ![1, 0, 0]) (β := ![0, 0, 1]) (γ := ![-1, 0, 1])
    (a := 0) (b := 2) (c := 2) hε hδ (by simp) (by simp) (by simp) (by simp) (by simp)
    (by simp) fun y hy hd => by
      have := key y hy hd 0 2
      simp [dotProduct, Fin.sum_univ_three, -mul_eq_zero]
      linear_combination this
  have h0 : ε 0 = 0 := third_zero (α := ![0, 1, 0]) (β := ![0, 0, 1]) (γ := ![0, -1, 1])
    (a := 1) (b := 2) (c := 2) hε hδ (by simp) (by simp) (by simp) (by simp) (by simp)
    (by simp) fun y hy hd => by
      have := key y hy hd 1 2
      simp [dotProduct, Fin.sum_univ_three, -mul_eq_zero]
      linear_combination this
  apply hε
  funext i
  fin_cases i <;> assumption

/-- **Rank two: `E` is a binary line through the zero** (Dot §3, "Bei Rang zwei ist die einzige
möglicherweise nichtnullige Komponente XY(X+Y)"): if `ker ρ = ⟨u_q⟩` for a binary point `u_q`
and `ρy ∥ ρy^[2]` on `ker ε` off `ker δ` with `δ ∦ ε`, then `y^[2] ∈ ⟨y, u_q⟩` there, so the
product of the three binary lines through `u_q` vanishes, and `ε` is parallel to one of them. -/
theorem rank_two_line [Infinite K] (h2 : (2 : K) = 0) {ρ : Matrix (Fin 4) (Fin 3) K} {q : Fin 7}
    (hker : ∀ y, ρ *ᵥ y = 0 → ∃ s : K, y = s • pt q) {ε δ : Fin 3 → K} (hε : ε ≠ 0)
    (hδ : ∀ c : K, δ ≠ c • ε)
    (hpar : ∀ y, ε ⬝ᵥ y = 0 → δ ⬝ᵥ y ≠ 0 →
      E11RangEins.Par4 (ρ *ᵥ y) (ρ *ᵥ fun l => y l ^ 2)) :
    ∃ q' : Fin 7, pt q' ⬝ᵥ pt q = 0 ∧ ∀ i j, pt q' i * ε j = pt q' j * ε i := by
  have hz (i : Fin 3) : pt q i ^ 2 = pt q i := by
    fin_cases q <;> fin_cases i <;> simp [E11Quadrik.bpt]
  have key (y : Fin 3 → K) (hy : ε ⬝ᵥ y = 0) (hd : δ ⬝ᵥ y ≠ 0) :
      ∃ c s : K, ∀ i, y i ^ 2 = c * y i + s * pt q i := by
    by_cases h0 : ρ *ᵥ y = 0
    · obtain ⟨s, rfl⟩ := hker y h0
      refine ⟨0, s ^ 2, fun i => ?_⟩
      simp only [Pi.smul_apply, smul_eq_mul]
      rw [mul_pow, hz i]; ring
    · obtain ⟨c, hc⟩ := E11RangEins.exists_smul_of_par4 h0 (hpar y hy hd)
      obtain ⟨s, hs⟩ := hker ((fun l => y l ^ 2) - c • y) (by
        rw [Matrix.mulVec_sub, hc, Matrix.mulVec_smul, sub_self])
      refine ⟨c, s, fun i => ?_⟩
      have e := congrFun hs i
      simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul] at e
      linear_combination e
  fin_cases q
  · -- the lines through `u_0`
    rcases one_of_three hε hδ (pt 1) (pt 2) (pt 5) (fun y hy hd => by
        obtain ⟨c, s, hcs⟩ := key y hy hd
        have e0 := hcs 0
        have e1 := hcs 1
        have e2 := hcs 2
        simp [E11Quadrik.bpt, dotProduct, Fin.sum_univ_three, -mul_eq_zero] at e0 e1 e2 ⊢
        linear_combination (0) * e0 + (-y 2) * e1 + (y 1) * e2 + (y 1 ^ 2 * y 2) * h2) with
      hA | hA | hA
    · exact ⟨1, by simp [E11Quadrik.bpt, dotProduct, Fin.sum_univ_three],
        par_of_ker hA⟩
    · exact ⟨2, by simp [E11Quadrik.bpt, dotProduct, Fin.sum_univ_three],
        par_of_ker hA⟩
    · exact ⟨5, by simp [E11Quadrik.bpt, dotProduct, Fin.sum_univ_three],
        par_of_ker hA⟩
  · -- the lines through `u_1`
    rcases one_of_three hε hδ (pt 0) (pt 2) (pt 4) (fun y hy hd => by
        obtain ⟨c, s, hcs⟩ := key y hy hd
        have e0 := hcs 0
        have e1 := hcs 1
        have e2 := hcs 2
        simp [E11Quadrik.bpt, dotProduct, Fin.sum_univ_three, -mul_eq_zero] at e0 e1 e2 ⊢
        linear_combination (y 2) * e0 + (0) * e1 + (-y 0) * e2 + (y 0 * y 2 ^ 2) * h2) with
      hA | hA | hA
    · exact ⟨0, by simp [E11Quadrik.bpt, dotProduct, Fin.sum_univ_three],
        par_of_ker hA⟩
    · exact ⟨2, by simp [E11Quadrik.bpt, dotProduct, Fin.sum_univ_three],
        par_of_ker hA⟩
    · exact ⟨4, by simp [E11Quadrik.bpt, dotProduct, Fin.sum_univ_three],
        par_of_ker hA⟩
  · -- the lines through `u_2`
    rcases one_of_three hε hδ (pt 0) (pt 1) (pt 3) (fun y hy hd => by
        obtain ⟨c, s, hcs⟩ := key y hy hd
        have e0 := hcs 0
        have e1 := hcs 1
        have e2 := hcs 2
        simp [E11Quadrik.bpt, dotProduct, Fin.sum_univ_three, -mul_eq_zero] at e0 e1 e2 ⊢
        linear_combination (-y 1) * e0 + (y 0) * e1 + (0) * e2 + (y 0 ^ 2 * y 1) * h2) with
      hA | hA | hA
    · exact ⟨0, by simp [E11Quadrik.bpt, dotProduct, Fin.sum_univ_three],
        par_of_ker hA⟩
    · exact ⟨1, by simp [E11Quadrik.bpt, dotProduct, Fin.sum_univ_three],
        par_of_ker hA⟩
    · exact ⟨3, by simp [E11Quadrik.bpt, dotProduct, Fin.sum_univ_three],
        par_of_ker hA⟩
  · -- the lines through `u_3`
    rcases one_of_three hε hδ (pt 2) (pt 3) (pt 6) (fun y hy hd => by
        obtain ⟨c, s, hcs⟩ := key y hy hd
        have e0 := hcs 0
        have e1 := hcs 1
        have e2 := hcs 2
        simp [E11Quadrik.bpt, dotProduct, Fin.sum_univ_three, -mul_eq_zero] at e0 e1 e2 ⊢
        linear_combination (y 2) * e0 + (-y 2) * e1 + (-y 0 + y 1) * e2 + (y 0 * y 1 * y 2 + y 0 * y 2 ^ 2 + y 1 ^ 2 * y 2) * h2) with
      hA | hA | hA
    · exact ⟨2, by simp [E11Quadrik.bpt, dotProduct, Fin.sum_univ_three],
        par_of_ker hA⟩
    · exact ⟨3, by
        simp [E11Quadrik.bpt, dotProduct, Fin.sum_univ_three]; linear_combination h2,
        par_of_ker hA⟩
    · exact ⟨6, by
        simp [E11Quadrik.bpt, dotProduct, Fin.sum_univ_three]; linear_combination h2,
        par_of_ker hA⟩
  · -- the lines through `u_4`
    rcases one_of_three hε hδ (pt 1) (pt 4) (pt 6) (fun y hy hd => by
        obtain ⟨c, s, hcs⟩ := key y hy hd
        have e0 := hcs 0
        have e1 := hcs 1
        have e2 := hcs 2
        simp [E11Quadrik.bpt, dotProduct, Fin.sum_univ_three, -mul_eq_zero] at e0 e1 e2 ⊢
        linear_combination (-y 1) * e0 + (y 0 - y 2) * e1 + (y 1) * e2 + (y 0 ^ 2 * y 1 + y 0 * y 1 * y 2 + y 1 ^ 2 * y 2) * h2) with
      hA | hA | hA
    · exact ⟨1, by simp [E11Quadrik.bpt, dotProduct, Fin.sum_univ_three],
        par_of_ker hA⟩
    · exact ⟨4, by
        simp [E11Quadrik.bpt, dotProduct, Fin.sum_univ_three]; linear_combination h2,
        par_of_ker hA⟩
    · exact ⟨6, by
        simp [E11Quadrik.bpt, dotProduct, Fin.sum_univ_three]; linear_combination h2,
        par_of_ker hA⟩
  · -- the lines through `u_5`
    rcases one_of_three hε hδ (pt 0) (pt 5) (pt 6) (fun y hy hd => by
        obtain ⟨c, s, hcs⟩ := key y hy hd
        have e0 := hcs 0
        have e1 := hcs 1
        have e2 := hcs 2
        simp [E11Quadrik.bpt, dotProduct, Fin.sum_univ_three, -mul_eq_zero] at e0 e1 e2 ⊢
        linear_combination (-y 1 + y 2) * e0 + (y 0) * e1 + (-y 0) * e2 + (y 0 ^ 2 * y 1 + y 0 * y 1 * y 2 + y 0 * y 2 ^ 2) * h2) with
      hA | hA | hA
    · exact ⟨0, by simp [E11Quadrik.bpt, dotProduct, Fin.sum_univ_three],
        par_of_ker hA⟩
    · exact ⟨5, by
        simp [E11Quadrik.bpt, dotProduct, Fin.sum_univ_three]; linear_combination h2,
        par_of_ker hA⟩
    · exact ⟨6, by
        simp [E11Quadrik.bpt, dotProduct, Fin.sum_univ_three]; linear_combination h2,
        par_of_ker hA⟩
  · -- the lines through `u_6`
    rcases one_of_three hε hδ (pt 3) (pt 4) (pt 5) (fun y hy hd => by
        obtain ⟨c, s, hcs⟩ := key y hy hd
        have e0 := hcs 0
        have e1 := hcs 1
        have e2 := hcs 2
        simp [E11Quadrik.bpt, dotProduct, Fin.sum_univ_three, -mul_eq_zero] at e0 e1 e2 ⊢
        linear_combination (-y 1 + y 2) * e0 + (y 0 - y 2) * e1 + (-y 0 + y 1) * e2 + (y 0 ^ 2 * y 1 + y 0 * y 1 * y 2 + y 0 * y 2 ^ 2 + y 1 ^ 2 * y 2) * h2) with
      hA | hA | hA
    · exact ⟨3, by
        simp [E11Quadrik.bpt, dotProduct, Fin.sum_univ_three]; linear_combination h2,
        par_of_ker hA⟩
    · exact ⟨4, by
        simp [E11Quadrik.bpt, dotProduct, Fin.sum_univ_three]; linear_combination h2,
        par_of_ker hA⟩
    · exact ⟨5, by
        simp [E11Quadrik.bpt, dotProduct, Fin.sum_univ_three]; linear_combination h2,
        par_of_ker hA⟩

end Plane

/-! ## The local kernels for `u = 1` -/

section LocalKernels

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
local notation "HP₂ᴱ" => mulP1 (aVec M) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M)))
local notation "Dᴱ" => E11Sieben.Dloc (aVec M) (Yset M) (Hsp (aVec M) (Jspace M))

/-- **The local kernels span `H` for `u = 1`**: `E11RangDrei.sup_ker_e11` with `20 = dim (HP₂)_Y`
(`finrank_KpY`) in place of `19`, under `Σ_P dim H_{Y_P} ≤ 20`. -/
theorem sup_ker_u1 (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 1)
    (hsT : ∀ i, E11Quadrik.sTu S i ≠ 0)
    (hpts : ∀ i, E11Sieben.framePt S (E11Quadrik.fano i) ∈ E11Sieben.pts (aVec M) (Yset M))
    (hsum : ∑ q ∈ E11Sieben.pts (aVec M) (Yset M), Dᴱ q ≤ 20) :
    (⨆ i : Fin 7, Hᴱ ⊓ LinearMap.ker
      (onSet (E11Sieben.Yc (aVec M) (Yset M) (E11Sieben.framePt S (E11Quadrik.fano i))))) =
      Hᴱ := by
  classical
  set Yi : Fin 7 → Finset (Fin 54) := fun i =>
    E11Sieben.Yc (aVec M) (Yset M) (E11Sieben.framePt S (E11Quadrik.fano i)) with hYi
  set W' := ⨆ p ∈ E11Sieben.pts (aVec M) (Yset M),
    (Hᴱ).map (onSet (E11Sieben.Yc (aVec M) (Yset M) p)) with hW'
  have hsub : HP₂ᴱ.map (onSet (Yset M)) ≤ W' := by
    rintro _ ⟨v, hv, rfl⟩
    rw [E11Sieben.onSet_Y_sum (a := aVec M) (Yset M) v]
    refine Submodule.sum_mem _ fun p hp => ?_
    exact Submodule.mem_iSup_of_mem p (Submodule.mem_iSup_of_mem hp
      (E11Sieben.map_onSet_Yc_le (Yset M) p Hᴱ ⟨v, hv, rfl⟩))
  have hW'le : finrank F W' ≤ 20 := (E11Sieben.finrank_biSup_le _ _).trans hsum
  have h19 : finrank F ((mulP1 (aVec M) (Jspace M)).map (onSet (Yset M))) = 20 := by
    obtain ⟨-, hKp, -⟩ := E11Bridge.e11_data hm hs hP
    rw [← hKp]
    exact finrank_KpY hm hs hP hu
  rw [← E11Elf.J_eq_HP1 hm hs hP hk] at h19
  have heq : HP₂ᴱ.map (onSet (Yset M)) = W' :=
    Submodule.eq_of_le_of_finrank_le hsub (by omega)
  apply le_antisymm (iSup_le fun i => inf_le_left)
  intro h hh
  set i₀ : Fin 7 := 0
  have hmemW : onSet (Yi i₀) h ∈ W' :=
    Submodule.mem_iSup_of_mem _ (Submodule.mem_iSup_of_mem (hpts i₀) ⟨h, hh, rfl⟩)
  rw [← heq] at hmemW
  obtain ⟨z, hz, hzY⟩ := hmemW
  rw [← MovingFrame.map_eval2 (K := F)] at hz
  obtain ⟨g, hg, rfl⟩ := hz
  have hgH := mem_piU.1 hg
  let v : Fin 7 → Fin 54 → F := fun i =>
    ∑ m, E11Quadrik.w2c (E11Sieben.framePt S (E11Quadrik.fano i)) m • g m
  have hvH (i : Fin 7) : v i ∈ Hᴱ :=
    Submodule.sum_mem _ fun m _ => Submodule.smul_mem _ _ (hgH m)
  have hvY (i : Fin 7) :
      onSet (Yi i) (v i) = onSet (Yi i) (MovingFrame.eval2 F (aVec M) g) := by
    rw [MovingFrame.eval2_apply, map_sum, map_sum]
    refine Finset.sum_congr rfl fun m _ => ?_
    rw [E11Quadrik.onSet_w2 E11Sieben.val_eq_of_mem_Yc, map_smul]
  have hsubY (i : Fin 7) : Yi i ⊆ Yset M := fun t ht => (E11Sieben.mem_Yc.1 ht).1
  have hYY (i : Fin 7) : onSet (Yi i) (MovingFrame.eval2 F (aVec M) g) =
      if i = i₀ then onSet (Yi i₀) h else 0 := by
    rw [← E11Quadrik.onSet_onSet_of_subset (hsubY i), hzY]
    split_ifs with hi
    · rw [hi, E11Quadrik.onSet_onSet_of_subset (subset_refl _)]
    · refine E11Quadrik.onSet_onSet_of_disj (fun t ht ht' => hi ?_) h
      exact E11Quadrik.framePt_inj hF.2.1 (hsT i) (hsT i₀)
        ((E11Sieben.mem_Yc.1 ht).2.symm.trans (E11Sieben.mem_Yc.1 ht').2)
  have hK (i : Fin 7) : v i - (if i = i₀ then h else 0) ∈
      Hᴱ ⊓ LinearMap.ker (onSet (Yi i)) := by
    refine ⟨Submodule.sub_mem _ (hvH i) (by split_ifs; exacts [hh, Submodule.zero_mem _]), ?_⟩
    change onSet (Yi i) (v i - (if i = i₀ then h else 0)) = 0
    rw [map_sub, hvY, hYY]
    split_ifs with hi
    · rw [hi, sub_self]
    · rw [map_zero, sub_zero]
  have hrel : ∑ i, (ι (E11Quadrik.sTu S i)) ^ 2 • v i = 0 := by
    simp only [v, Finset.smul_sum, smul_smul]
    rw [Finset.sum_comm]
    refine Finset.sum_eq_zero fun m _ => ?_
    rw [← Finset.sum_smul, E11Quadrik.quad_rel_framePt h2 S hsT m, zero_smul]
  have hs0 : (ι (E11Quadrik.sTu S i₀)) ^ 2 ≠ 0 := pow_ne_zero _ ((map_ne_zero _).2 (hsT i₀))
  have key : (ι (E11Quadrik.sTu S i₀)) ^ 2 • h =
      -∑ i, (ι (E11Quadrik.sTu S i)) ^ 2 • (v i - (if i = i₀ then h else 0)) := by
    simp only [smul_sub, Finset.sum_sub_distrib, hrel, zero_sub, neg_neg]
    rw [Finset.sum_eq_single i₀ (fun j _ hj => by simp [hj]) (by simp)]
    simp
  have hmem : (ι (E11Quadrik.sTu S i₀)) ^ 2 • h ∈
      ⨆ i : Fin 7, Hᴱ ⊓ LinearMap.ker (onSet (Yi i)) := by
    rw [key]
    exact Submodule.neg_mem _ (Submodule.sum_mem _ fun i _ =>
      Submodule.smul_mem _ _ (Submodule.mem_iSup_of_mem i (hK i)))
  have := Submodule.smul_mem _ ((ι (E11Quadrik.sTu S i₀)) ^ 2)⁻¹ hmem
  rwa [smul_smul, inv_mul_cancel₀ hs0, one_smul] at this

/-- **The local kernels for `u = 1`** (Dot §2, "Σ dim D_P = 20, ⋂ D_P = 0"; `E11RangEins.local_kernels`
with `u = 1`): in the coordinates of a basis `b` of `H`, `K_p = {γ : Σ γ_m b_m = 0 on Y_p}` has
`Σ_p dim K_p ≤ 8`, and the `K_p` span `F⁴`. -/
theorem local_kernels_u1 (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 1)
    {b : Fin 4 → V} (hbli : LinearIndependent F b) (hbH : Submodule.span F (Set.range b) = Hᴱ) :
    ∃ Ks : Fin 7 → Submodule F (Fin 4 → F),
      (∀ p γ, γ ∈ Ks p ↔ ∀ t ∈ E11Festigkeit.Ys M S p, ∑ n, γ n * b n t = 0) ∧
      ∑ p, finrank F (Ks p) ≤ 8 ∧ ⨆ p, Ks p = ⊤ := by
  classical
  obtain ⟨h0, -, -, -, -, -, -, dS, -, dH, -⟩ := E11Bridge.e11_data hm hs hP
  set Ys : Fin 7 → Finset (Fin 54) := fun p => E11Festigkeit.Ys M S p with hYs
  set e := Fintype.linearCombination F b with he
  have heinj : Function.Injective e :=
    linearIndependent_iff_injective_fintypeLinearCombination.1 hbli
  have hrange : LinearMap.range e = Hᴱ := by rw [he, Fintype.range_linearCombination, hbH]
  set Kl : Fin 7 → Submodule F V := fun p => Hᴱ ⊓ LinearMap.ker (onSet (Ys p)) with hKl
  set Ks : Fin 7 → Submodule F (Fin 4 → F) := fun p => (Kl p).comap e with hKs
  have hev (γ : Fin 4 → F) (t : Fin 54) : e γ t = ∑ n, γ n * b n t := by
    simp [he, Fintype.linearCombination_apply, Finset.sum_apply]
  have hmemKs (p : Fin 7) (γ : Fin 4 → F) :
      γ ∈ Ks p ↔ ∀ t ∈ Ys p, ∑ n, γ n * b n t = 0 := by
    have hγH : e γ ∈ Hᴱ := hrange ▸ LinearMap.mem_range_self e γ
    change e γ ∈ Hᴱ ⊓ LinearMap.ker (onSet (Ys p)) ↔ _
    rw [Submodule.mem_inf, LinearMap.mem_ker]
    constructor
    · rintro ⟨-, hk0⟩ t ht
      have := congrFun hk0 t
      simp only [onSet_apply, ht, ↓reduceIte, Pi.zero_apply] at this
      rwa [← hev]
    · intro h
      refine ⟨hγH, funext fun t => ?_⟩
      simp only [onSet_apply, Pi.zero_apply]
      split_ifs with ht
      · rw [hev]; exact h t ht
      · rfl
  have hdim (p : Fin 7) :
      finrank F (Ks p) + Dᴱ (E11Sieben.framePt S (E11Quadrik.fano p)) = 4 := by
    have h1 : finrank F (Ks p) = finrank F (Kl p) :=
      E11RangDrei.finrank_comap_of_le heinj (hrange ▸ inf_le_left)
    have h2 := MovingFrame.finrank_map_add_inf_ker (onSet (Ys p)) Hᴱ
    rw [dH] at h2
    unfold E11Sieben.Dloc
    rw [h1, add_comm]
    exact h2
  -- `Σ_P dim H_{Y_P} ≥ 19`, hence `Σ_P dim K_P ≤ 9`
  have hL : finrank F (mulP1 (aVec M) (mulP1 (aVec M) Hᴱ)) = 21 := by
    have := dS
    rwa [← E11Elf.J_eq_HP1 hm hs hP hk] at this
  have hge := E11Sieben.sum_local_ge hm hs hP
  rw [hL, hu] at hge
  have hle7 : ∑ q ∈ E11Sieben.pts (aVec M) (Yset M), Dᴱ q ≤
      ∑ i : Fin 7, Dᴱ (E11Sieben.framePt S (E11Quadrik.fano i)) :=
    calc _ ≤ ∑ q ∈ Finset.univ.image (fun i => E11Sieben.framePt S (E11Quadrik.fano i)), Dᴱ q :=
          Finset.sum_le_sum_of_subset (E11Quadrik.pts_subset_fano hF hm hs)
      _ ≤ _ := Finset.sum_image_le_of_nonneg fun _ _ => Nat.zero_le _
  have hsum28 : ∑ p : Fin 7, (finrank F (Ks p) +
      Dᴱ (E11Sieben.framePt S (E11Quadrik.fano p))) = ∑ _p : Fin 7, 4 :=
    Finset.sum_congr rfl fun p _ => hdim p
  rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
    smul_eq_mul] at hsum28
  have hsumK : ∑ p, finrank F (Ks p) ≤ 8 := by omega
  refine ⟨Ks, hmemKs, hsumK, ?_⟩
  by_cases hne : ∀ p, (Ys p).Nonempty
  · have hsT (p : Fin 7) : E11Quadrik.sTu S p ≠ 0 := by
      obtain ⟨t, ht⟩ := hne p
      exact E11RangDrei.sTu_ne_of_mem hs ht
    have hpts (p : Fin 7) :
        E11Sieben.framePt S (E11Quadrik.fano p) ∈ E11Sieben.pts (aVec M) (Yset M) := by
      obtain ⟨t, ht⟩ := hne p
      obtain ⟨htY, hval⟩ := E11Sieben.mem_Yc.1 ht
      exact hval ▸ E11Sieben.val_mem_pts htY
    have hsum := (E11RangDrei.sum_D_le_CY h2 hF hm hs).trans (CY_le_u1 hm hs hP hk hu)
    have hsup := sup_ker_u1 h2 hF hm hs hP hk hu hsT hpts hsum
    have hmapK (p : Fin 7) : (Ks p).map e = Kl p :=
      Submodule.map_comap_eq_self (hrange ▸ inf_le_left)
    apply Submodule.map_injective_of_injective heinj
    rw [Submodule.map_iSup, Submodule.map_top, hrange]
    simp only [hmapK]
    exact hsup
  · push Not at hne
    obtain ⟨p, hp⟩ := hne
    rw [eq_top_iff]
    intro γ _
    refine Submodule.mem_iSup_of_mem p ((hmemKs p γ).2 fun t ht => ?_)
    rw [hp] at ht
    exact absurd ht (Finset.notMem_empty t)

/-- **A relation of rank at most two has a binary zero** (Dot §2, second paragraph, rank two,
for `u = 1`): if `Σ_m (R ã)_m b_m = 0` and `R` had no zero among the seven binary points, the
seven lines `⟨R u_q⟩ ⊆ K_q ∩ im R` would give, by `E11RangEins.count_le`,
`4 + 7 ≤ Σ dim K_q + rk R ≤ 8 + 2`. -/
theorem binary_zero (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 1)
    {b : Fin 4 → V} (hbli : LinearIndependent F b) (hbH : Submodule.span F (Set.range b) = Hᴱ)
    {R : Matrix (Fin 4) (Fin 3) F} (hR : E11RangEins.evH c S T b R = 0)
    (hr : finrank F (LinearMap.range R.mulVecLin) ≤ 2) :
    ∃ q : Fin 7, R *ᵥ E11Quadrik.bpt F q = 0 := by
  obtain ⟨Ks, hmemKs, hsumK, htop⟩ := local_kernels_u1 h2 hF hm hs hP hk hu hbli hbH
  by_contra hne
  push Not at hne
  set B := LinearMap.range R.mulVecLin with hB
  set N : Fin 7 → Submodule F (Fin 4 → F) :=
    fun q => Submodule.span F {R *ᵥ E11Quadrik.bpt F q} with hNdef
  have hN (q : Fin 7) : N q ≤ Ks q ⊓ B := by
    rw [hNdef, Submodule.span_singleton_le_iff_mem]
    refine ⟨(hmemKs q _).2 fun t ht => ?_, ⟨E11Quadrik.bpt F q, rfl⟩⟩
    have e := E11RangEins.evH_on_Ys hF hm b R ht
    rw [hR, Pi.zero_apply] at e
    have hsT : E11Quadrik.sTu S q ≠ 0 := E11RangDrei.sTu_ne_of_mem hs ht
    have hι : (ι (E11Quadrik.sTu S q))⁻¹ ≠ 0 := inv_ne_zero ((map_ne_zero _).2 hsT)
    exact (mul_eq_zero.1 e.symm).resolve_left hι
  have hc := E11RangEins.count_le Ks N B hN htop
  have hN1 (q : Fin 7) : finrank F (N q) = 1 := finrank_span_singleton (hne q)
  simp only [hN1, Finset.sum_const, Finset.card_univ, Fintype.card_fin, smul_eq_mul,
    Module.finrank_fin_fun] at hc
  omega

/-- **The relation on `H` for `u = 1`** (Dot §2, second paragraph): there is a relation
`Σ_m (R ã)_m b_m = 0` with `R` of rank three, or of rank two with a zero at a binary point. -/
theorem rel_rank_three_or_binary (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 1)
    {b : Fin 4 → V} (hbli : LinearIndependent F b) (hbH : Submodule.span F (Set.range b) = Hᴱ) :
    ∃ R : Matrix (Fin 4) (Fin 3) F, E11RangEins.evH c S T b R = 0 ∧
      (finrank F (LinearMap.range R.mulVecLin) = 3 ∨
        (finrank F (LinearMap.range R.mulVecLin) = 2 ∧
          ∃ q : Fin 7, R *ᵥ E11Quadrik.bpt F q = 0)) := by
  obtain ⟨R, hR, h2le⟩ := E11RangEins.exists_rel hF hm hs hP hk hbli hbH
  refine ⟨R, hR, ?_⟩
  have h3 : finrank F (LinearMap.range R.mulVecLin) ≤ 3 := by
    have := LinearMap.finrank_range_le R.mulVecLin
    rwa [Module.finrank_fin_fun] at this
  rcases Nat.lt_or_ge (finrank F (LinearMap.range R.mulVecLin)) 3 with hlt | hge
  · exact Or.inr ⟨by omega, binary_zero h2 hF hm hs hP hk hu hbli hbH hR (by omega)⟩
  · exact Or.inl (by omega)

/-- **The first syzygy forces rank two and a binary line** (Dot §3, first paragraph, for
`u = 1`). Let `R` be the linear relation on a basis `h` of `H`, with coefficient matrix `ρ` in
the frame coordinates `ã`, and `U₀ = Q(a)` the evaluated quadric (`quad_data`). The first
syzygy `D(a) U₀ + E(a) f = 0` (`first_syzygy`), with `f = 𝓕(a)` for a quadratic column `𝓕`,
lifts to `D Q + E 𝓕 ∈ Rel₃ = P₂ R`, so `D Q + E 𝓕 = B R`. On `ker E` off `ker D`, hence
`ρy ∥ ρy^[2]`. Rank three is then impossible (`rank_three_false`), so `ρ` has rank two, its kernel
is a binary point `u_q` (`binary_zero`), and `E` is parallel to a binary line through `u_q`
(`rank_two_line`). Here `δ`, `ε` are the coefficients of `D`, `E` in the coordinates `ã`. -/
theorem first_syzygy_line (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 1) :
    ∃ (h : Fin 4 → V) (ρ : Matrix (Fin 4) (Fin 3) F) (q : Fin 7),
      Submodule.span F (Set.range h) = Hᴱ ∧ E11RangEins.evH c S T h ρ = 0 ∧
      finrank F (LinearMap.range ρ.mulVecLin) = 2 ∧ ρ *ᵥ E11Quadrik.bpt F q = 0 ∧
      ∃ (U₀ f : V) (δ ε : Fin 3 → F), U₀ ∈ R328.Usp M ∧ U₀ ≠ 0 ∧
        f ∈ mulP1 (aVec M) (Jspace M) ∧ onSet (Yset M) f ≠ 0 ∧ ε ≠ 0 ∧
        (∀ c : F, δ ≠ c • ε) ∧
        (∀ t, (δ ⬝ᵥ fun l => ã l t) * U₀ t + (ε ⬝ᵥ fun l => ã l t) * f t = 0) ∧
        ∃ q' : Fin 7, E11Quadrik.bpt F q' ⬝ᵥ E11Quadrik.bpt F q = 0 ∧
          ∀ i j, E11Quadrik.bpt F q' i * ε j = E11Quadrik.bpt F q' j * ε i := by
  classical
  have h2F := E11Rahmen.two_eq_zero_F h2
  obtain ⟨h, R, Qp, ρ, hh, hli, hR, hR2, r3, hQh, hRe, hQe, hRt, hQvU, hQv0⟩ :=
    quad_data h2 hF hm hs hP hk
  set Qv := MovingFrame.fev F (aVec M) h Qp with hQv
  obtain ⟨_, U₀', f, d, e, hU₀'U, hU₀'0, hfS, hfY, -, he, hde, key⟩ :=
    first_syzygy hm hs hP hk hu
  -- `U₀' = λ Q`
  have hu' : finrank F (R328.Usp M) = 1 := hu
  have hQne : (⟨Qv, hQvU⟩ : R328.Usp M) ≠ 0 := fun e => hQv0 (congrArg Subtype.val e)
  obtain ⟨l0, hl0⟩ := (finrank_eq_one_iff_of_ne_zero' _ hQne).1 hu' ⟨U₀', hU₀'U⟩
  have hl0' : l0 • Qv = U₀' := congrArg Subtype.val hl0
  have hl00 : l0 ≠ 0 := by
    rintro rfl
    apply hU₀'0
    rw [← hl0', zero_smul]
  set d' : Fin 3 → F := l0 • d with hd'
  -- frame coordinates
  set P : Matrix (Fin 3) (Fin 3) F := (E11Rahmen.SF S)ᵀ with hPdef
  have hPu : IsUnit P.det := by
    rw [hPdef, Matrix.det_transpose]; exact E11Rahmen.isUnit_det_SF hF.2.1
  have hPG : P * P⁻¹ = 1 := Matrix.mul_nonsing_inv P hPu
  set δ : Fin 3 → F := d' ᵥ* P with hδ
  set ε : Fin 3 → F := e ᵥ* P with hε
  have hback (v : Fin 3 → F) : v ᵥ* P ᵥ* P⁻¹ = v := by
    rw [Matrix.vecMul_vecMul, hPG, Matrix.vecMul_one]
  have hε0 : ε ≠ 0 := by
    intro h0
    apply he
    rw [← hback e, ← hε, h0, Matrix.zero_vecMul]
  have hδε (c : F) : δ ≠ c • ε := by
    intro hc
    apply hde (l0⁻¹ * c)
    have e1 : d' = c • e := by
      rw [← hback d', ← hδ, hc, Matrix.smul_vecMul, hback]
    funext i
    have e2 := congrFun e1 i
    simp only [hd', Pi.smul_apply, smul_eq_mul] at e2 ⊢
    rw [mul_assoc, ← e2, ← mul_assoc, inv_mul_cancel₀ hl00, one_mul]
  have hcoord (v : Fin 3 → F) (t : Fin 54) :
      ((v ᵥ* P) ⬝ᵥ fun l => ã l t) = ∑ i, v i * aVec M i t := by
    rw [← Matrix.dotProduct_mulVec, ← aVec_mulVec hF hm t]
    rfl
  -- the relation in the coordinates `ã`
  have hrel (t : Fin 54) :
      (δ ⬝ᵥ fun l => ã l t) * Qv t + (ε ⬝ᵥ fun l => ã l t) * f t = 0 := by
    rw [hδ, hε, hcoord, hcoord]
    have k0 := key t
    rw [← hl0'] at k0
    simp only [hd', Pi.smul_apply, smul_eq_mul] at k0 ⊢
    rw [show (∑ i, l0 * d i * aVec M i t) = l0 * ∑ i, d i * aVec M i t by
      rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun _ _ => by ring]
    linear_combination k0
  -- a quadratic representative of `f`
  have hJ := E11Elf.J_eq_HP1 hm hs hP hk
  have hfHP : f ∈ (MovingFrame.Fdeg F 4 2).map (MovingFrame.fev F (aVec M) h) := by
    rw [MovingFrame.map_fev, hh]
    rw [← hJ] at hfS
    exact hfS
  obtain ⟨Fp, hFp, hFf⟩ := hfHP
  have hFh : ∀ j, (Fp j).IsHomogeneous 2 := MovingFrame.mem_Fdeg.1 hFp
  -- the formal column `D Q + E 𝓕`
  set Dp : MvPolynomial (Fin 3) F := ∑ i, C (d' i) * X i with hDp
  set Ep : MvPolynomial (Fin 3) F := ∑ i, C (e i) * X i with hEp
  set W : Fin 4 → MvPolynomial (Fin 3) F := fun j => Dp * Qp j + Ep * Fp j with hW
  have hDt (t : Fin 54) : aeval (aVec M) Dp t = ∑ i, d' i * aVec M i t := by
    simp only [hDp, map_sum, map_mul, aeval_C, aeval_X, Finset.sum_apply, Pi.mul_apply,
      Pi.algebraMap_apply, Algebra.algebraMap_self, RingHom.id_apply]
  have hEt (t : Fin 54) : aeval (aVec M) Ep t = ∑ i, e i * aVec M i t := by
    simp only [hEp, map_sum, map_mul, aeval_C, aeval_X, Finset.sum_apply, Pi.mul_apply,
      Pi.algebraMap_apply, Algebra.algebraMap_self, RingHom.id_apply]
  have hWrel : W ∈ MovingFrame.Rel F (aVec M) h 3 := by
    refine MovingFrame.mem_Rel.2 ⟨fun j => ?_, ?_⟩
    · exact ((isHomogeneous_lin d').mul (hQh j)).add ((isHomogeneous_lin e).mul (hFh j))
    · funext t
      have hQt : Qv t = ∑ j, aeval (aVec M) (Qp j) t * h j t := by
        rw [hQv, MovingFrame.fev_apply]; simp [Finset.sum_apply]
      have hFt : f t = ∑ j, aeval (aVec M) (Fp j) t * h j t := by
        rw [← hFf, MovingFrame.fev_apply]; simp [Finset.sum_apply]
      rw [MovingFrame.fev_apply]
      simp only [Finset.sum_apply, Pi.mul_apply, hW, map_add, map_mul, Pi.add_apply,
        Pi.zero_apply]
      have e1 : ∑ j, (aeval (aVec M) Dp t * aeval (aVec M) (Qp j) t +
          aeval (aVec M) Ep t * aeval (aVec M) (Fp j) t) * h j t =
          aeval (aVec M) Dp t * Qv t + aeval (aVec M) Ep t * f t := by
        rw [hQt, hFt, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
        exact Finset.sum_congr rfl fun j _ => by ring
      rw [e1, hDt, hEt, ← hcoord, ← hcoord]
      exact hrel t
  rw [r3] at hWrel
  obtain ⟨B, -, hBW⟩ := hWrel
  have hBj (j : Fin 4) : B * R j = W j := by
    have := congrFun hBW j
    simpa using this
  -- `ρy ∥ ρy^[2]` on `ker ε` off `ker δ`
  have hpar : ∀ y : Fin 3 → F, ε ⬝ᵥ y = 0 → δ ⬝ᵥ y ≠ 0 →
      E11RangEins.Par4 (ρ *ᵥ y) (ρ *ᵥ fun l => y l ^ 2) := by
    intro y hy hd i l
    have hDe : eval (P *ᵥ y) Dp = δ ⬝ᵥ y := by
      rw [hDp, eval_lin, Matrix.dotProduct_mulVec]
    have hEe : eval (P *ᵥ y) Ep = ε ⬝ᵥ y := by
      rw [hEp, eval_lin, Matrix.dotProduct_mulVec]
    have wj (j : Fin 4) : δ ⬝ᵥ y * ∑ m, ρ j m * y m ^ 2 =
        eval (P *ᵥ y) B * ∑ m, ρ j m * y m := by
      have := congrArg (eval (P *ᵥ y)) (hBj j)
      rw [map_mul, hRe] at this
      simp only [hW, map_add, map_mul, hDe, hEe, hy, zero_mul, add_zero, hQe] at this
      exact this.symm
    have ei := wj i
    have el := wj l
    simp only [Matrix.mulVec, dotProduct]
    apply mul_left_cancel₀ hd
    linear_combination (∑ m, ρ i m * y m) * el - (∑ m, ρ l m * y m) * ei
  -- the relation in the form of `evH`
  have hevH : E11RangEins.evH c S T h ρ = 0 := by
    funext t
    rw [E11RangEins.evH_apply]
    have e1 := congrFun (MovingFrame.mem_Rel.1 hR).2 t
    rw [MovingFrame.fev_apply] at e1
    simp only [Finset.sum_apply, Pi.mul_apply, Pi.zero_apply, hRt] at e1
    simp only [Matrix.mulVec, dotProduct, Pi.zero_apply]
    rw [← e1]
    exact Finset.sum_congr rfl fun j _ => by ring
  -- rank at least two
  have hge : 2 ≤ finrank F (LinearMap.range ρ.mulVecLin) := by
    by_contra hlt
    have h1 : finrank F (LinearMap.range ρ.mulVecLin) ≤ 1 := by omega
    obtain ⟨v, hv⟩ := finrank_le_one_iff.1 h1
    choose cc hcc using fun i : Fin 3 => hv ⟨ρ *ᵥ Pi.single i 1, ⟨_, rfl⟩⟩
    have hρy (y : Fin 3 → F) : ρ *ᵥ y = (∑ i, cc i * y i) • (v : Fin 4 → F) := by
      have hy : y = ∑ i, y i • (Pi.single i 1 : Fin 3 → F) := by
        funext j; simp [Finset.sum_apply, Pi.single_apply]
      conv_lhs => rw [hy]
      rw [Matrix.mulVec_sum]
      simp only [Matrix.mulVec_smul]
      have e1 (i : Fin 3) : ρ *ᵥ Pi.single i 1 = cc i • (v : Fin 4 → F) := by
        have := congrArg Subtype.val (hcc i)
        simpa using this.symm
      simp only [e1, smul_smul, ← Finset.sum_smul]
      congr 1
      exact Finset.sum_congr rfl fun i _ => by ring
    refine hR2 (∑ i, C ((cc ᵥ* P⁻¹) i) * X i) fun j => ⟨(v : Fin 4 → F) j, ?_⟩
    apply MvPolynomial.funext
    intro x
    obtain ⟨y, rfl⟩ : ∃ y, P *ᵥ y = x :=
      ⟨P⁻¹ *ᵥ x, by rw [Matrix.mulVec_mulVec, hPG, Matrix.one_mulVec]⟩
    rw [map_mul, eval_C, eval_lin, ← Matrix.dotProduct_mulVec, hRe, Matrix.mulVec_mulVec,
      Matrix.nonsing_inv_mul P hPu, Matrix.one_mulVec]
    have e1 := congrFun (hρy y) j
    simp only [Matrix.mulVec, dotProduct, Pi.smul_apply, smul_eq_mul] at e1 ⊢
    rw [e1]
    ring
  have hle3 : finrank F (LinearMap.range ρ.mulVecLin) ≤ 3 := by
    have := LinearMap.finrank_range_le ρ.mulVecLin
    rwa [Module.finrank_fin_fun] at this
  have hrk := LinearMap.finrank_range_add_finrank_ker ρ.mulVecLin
  rw [Module.finrank_fin_fun] at hrk
  -- rank three is impossible
  have h2r : finrank F (LinearMap.range ρ.mulVecLin) = 2 := by
    by_contra h3
    have hker0 : finrank F (LinearMap.ker ρ.mulVecLin) = 0 := by omega
    rw [Submodule.finrank_eq_zero] at hker0
    exact rank_three_false (fun y hy => by
      have : y ∈ LinearMap.ker ρ.mulVecLin := hy
      rw [hker0] at this
      exact (Submodule.mem_bot F).1 this) hε0 hδε hpar
  -- rank two: a binary zero, and `E` is a binary line through it
  obtain ⟨q, hq⟩ := binary_zero h2 hF hm hs hP hk hu hli hh hevH h2r.le
  have hq0 : E11Quadrik.bpt F q ≠ 0 := E11RangEins.pt_ne_zero q
  have hker1 : finrank F (LinearMap.ker ρ.mulVecLin) = 1 := by omega
  have hqk : (⟨E11Quadrik.bpt F q, hq⟩ : LinearMap.ker ρ.mulVecLin) ≠ 0 :=
    fun e1 => hq0 (congrArg Subtype.val e1)
  have hkerq : ∀ y, ρ *ᵥ y = 0 → ∃ s : F, y = s • E11Quadrik.bpt F q := by
    intro y hy
    obtain ⟨s, hs'⟩ := (finrank_eq_one_iff_of_ne_zero' _ hqk).1 hker1 ⟨y, hy⟩
    exact ⟨s, (congrArg Subtype.val hs').symm⟩
  obtain ⟨q', hq'z, hq'ε⟩ := rank_two_line h2F hkerq hε0 hδε hpar
  exact ⟨h, ρ, q, hh, hevH, h2r, hq, Qv, f, δ, ε, hQvU, hQv0, hfS, hfY, hε0, hδε, hrel, q',
    hq'z, hq'ε⟩

end LocalKernels

/-! ## Only `(k_H, L, u) = (11, 21, 1)` remains -/

section Statement

/-- `u ≠ 0` for a frame algorithm (`BinaryFrame`) in characteristic two, `k_H = 11`. -/
theorem u_ne_zero_frame {k : Type u} [Field k] (h2 : (2 : k) = 0)
    {alg : BilinearAlgorithm k 3 2 11 54} {M : BilinearAlgorithm (RatFunc k) 3 2 11 54}
    (hb : Slope.Binary.BinaryFrame alg) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank (RatFunc k) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M))) = 11) :
    Slope.Brent.uDim M ≠ 0 := by
  obtain ⟨c, S, T, ν, hF⟩ := hb
  have := u_pos h2 hF hm hs hP hk
  omega

local notation "F₂" => RatFunc (RatFunc (ZMod 2))

/-- **Only `(k_H, L, u) = (11, 21, 1)` remains** in the setting of
`NoProfile11AB (ZMod 2) profileE11`. -/
theorem u_eq_one_noProfile (alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 11 54)
    (M : BilinearAlgorithm F₂ 3 2 11 54)
    (hb : Slope.Binary.BinaryFrameAB alg) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) :
    finrank F₂ (mulP1 (aVec M) (Hsp (aVec M) (Jspace M))) = 11 ∧
      finrank F₂ (mulP1 (aVec M) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M)))) = 21 ∧
      Slope.Brent.uDim M = 1 := by
  obtain ⟨hk, hL⟩ := E11Quadrik.e11_k11_noProfile hb.binaryFrame hm hs hP
  have h2 := E11Rahmen.two_eq_zero_ratFunc_zmod_two
  have hle := E11Kubik.u_le_two hs hP
  have hn2 := E11Schluss.noE11AB_u_two alg M hb hm hs hP hk
  have hn0 := u_ne_zero_frame h2 hb.binaryFrame hm hs hP hk
  exact ⟨hk, hL, by omega⟩

/-- The single remaining case of `E₁₁` over `F₂`: no `BinaryFrameAB` with a moving frame of
profile `E₁₁` and `(k_H, L, u) = (11, 21, 1)`. -/
def NoE11U1 : Prop :=
  ∀ (alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 11 54) (M : BilinearAlgorithm F₂ 3 2 11 54),
    Slope.Binary.BinaryFrameAB alg → Slope.Moves alg M → Scaled M → FiberProp M →
      (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
        Slope.Binary.profileE11 →
      finrank F₂ (mulP1 (aVec M) (Hsp (aVec M) (Jspace M))) = 11 →
      finrank F₂ (mulP1 (aVec M) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M)))) = 21 →
      Slope.Brent.uDim M = 1 → False

/-- `NoProfile11AB (ZMod 2) profileE11` from the exclusion of the case `u = 1`. -/
theorem noProfile11AB_of_noU1 (h : NoE11U1) :
    Slope.Binary.NoProfile11AB (ZMod 2) Slope.Binary.profileE11 := by
  intro alg M hb hm hs hf hP
  obtain ⟨hk, hL, hu⟩ := u_eq_one_noProfile alg M hb hm hs hP
  exact h alg M hb hm hs hf hP hk hL hu

/-- **`55 ≤ R_F₂(⟨3,2,11⟩)` from the case `u = 1`.** -/
theorem eleven_rank_of_noU1 (h : NoE11U1) : 55 ≤ tensorRank (ZMod 2) 3 2 11 :=
  A10.eleven_rank_of_noE11AB (noProfile11AB_of_noU1 h)

end Statement

end YangBounds.E11UEins
