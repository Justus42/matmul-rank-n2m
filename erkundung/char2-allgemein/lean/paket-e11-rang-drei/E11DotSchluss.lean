module

public import YangBounds.E11UEins

@[expose] public section

/-! # E₁₁: the case `u = 1`, and `R_F₂(⟨3,2,11⟩) ≥ 55`

Außerhalb der Stufen, ungeprüft, kein Status.

Order: `erkundung/char2-allgemein/auftrag-opus-lean-e11-dot-schluss.md`.
Report: `erkundung/char2-allgemein/opus-lean-e11-dot-schluss.md`.

Prose source: `erkundung/a10-a12/chatgpt-e11-f2-letzter-datensatz.md` §§3–5 (Dot), with the
close of the case `u = 2` (`E11Schluss.u_two_false`) in place of Dot's `⟨2,2,3⟩` projection.

Notation (frame coordinates `ã`, `E11Rahmen.aT`). From `E11UEins` there are a basis `h` of
`H`, the linear relation `Σ_{j,l} ρ_{jl} ã_l h_j = 0` of rank two with binary kernel point `u_q`,
a generator `U` of the line `U`, a vector `f ∈ S`, and a binary line `X` through `u_q` with
`δ(ã) U + ε(ã) f = 0`, `ε ∥ X`.

* `X, Y` are two binary lines through `u_q`; the relation splits as `X(ã) H₁ + Y(ã) H₂ = 0`
  with `H₁, H₂ ∈ H`, both nonzero.
* `U = λ X(ã)(X+Y)(ã) H₁` and `f = D(ã)(X+Y)(ã) H₁` with `D ∦ X` (normal form).
* Every first error triple `a × π(h) + (a × b) h` (`E11UEins.firstTriple`) is `d U + c f` with
  `c ∥ X` (uniqueness, through the cubic relations `Rel₃ = P₂ R`).
* Hence, on `Y`, `π(L(ã) h)` vanishes on the classes where the binary form `L` does and either
  `X ≠ 0` or `L = X`. This gives three binary right functionals `λ_J, λ_B, λ_C` with
  `Σ λ q ∥ X(ã) H₁, (X+Y)(ã) H₁, (X+Y)(ã) H₂`; they are independent (disjoint `Y`-supports),
  and the targets of Dot's equations close the case as in `E11Schluss.u_two_false`.
-/

noncomputable section

namespace YangBounds.E11DotSchluss

open Module MvPolynomial S4BedingterAusschluss K327
open MovingFrame (mulP1 HP Hsp Tsp piU mem_Hsp mem_piU mul_mem_mulP1)
open scoped Matrix
open E11UEins

universe u

/-! ## The data of `E11UEins.first_syzygy_line`, with the decomposition of `M_Y` -/

section Data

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

/-- `E11UEins.first_syzygy_line` (same proof), with more of its data: the relation `R` with
`RankTwo R` and `Rel₃ = P₂ R`, the independence of `h`, and the decomposition
`g = d U + e f` of every `g ∈ K′` with `g_Y ∈ M_Y`. -/
theorem syz_data (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 1) :
    ∃ (h : Fin 4 → V) (R : Fin 4 → MvPolynomial (Fin 3) F) (ρ : Matrix (Fin 4) (Fin 3) F)
      (q : Fin 7),
      Submodule.span F (Set.range h) = Hᴱ ∧ LinearIndependent F h ∧ MovingFrame.RankTwo R ∧
      MovingFrame.Rel F (aVec M) h 3 = (MovingFrame.Pdeg F 2).map (MovingFrame.byVec 4 R) ∧
      (∀ y j, eval ((E11Rahmen.SF S)ᵀ *ᵥ y) (R j) = ∑ l, ρ j l * y l) ∧
      E11RangEins.evH c S T h ρ = 0 ∧
      finrank F (LinearMap.range ρ.mulVecLin) = 2 ∧ ρ *ᵥ E11Quadrik.bpt F q = 0 ∧
      ∃ (U₀ f : V) (δ ε : Fin 3 → F), U₀ ∈ R328.Usp M ∧ U₀ ≠ 0 ∧
        f ∈ mulP1 (aVec M) (Jspace M) ∧ ε ≠ 0 ∧ (∀ c : F, δ ≠ c • ε) ∧
        (∀ t, (δ ⬝ᵥ fun l => ã l t) * U₀ t + (ε ⬝ᵥ fun l => ã l t) * f t = 0) ∧
        (∀ g ∈ Kprime M, onSet (Yset M) g ∈ Slope.Brent.MY M →
          ∃ d₁ e₁ : F, g = d₁ • U₀ + e₁ • f) ∧
        ∃ q' : Fin 7, E11Quadrik.bpt F q' ⬝ᵥ E11Quadrik.bpt F q = 0 ∧
          ∀ i j, E11Quadrik.bpt F q' i * ε j = E11Quadrik.bpt F q' j * ε i := by
  classical
  have h2F := E11Rahmen.two_eq_zero_F h2
  obtain ⟨h, R, Qp, ρ, hh, hli, hR, hR2, r3, hQh, hRe, hQe, hRt, hQvU, hQv0⟩ :=
    quad_data h2 hF hm hs hP hk
  set Qv := MovingFrame.fev F (aVec M) h Qp with hQv
  obtain ⟨h₀, U₀', f, d, e, hU₀'U, hU₀'0, hfS, hfY, hTd, he, hde, key⟩ :=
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
  -- the decomposition of `S`-vectors with `Y`-part in `M_Y`
  have hspan : ∀ g ∈ Kprime M, onSet (Yset M) g ∈ Slope.Brent.MY M →
      ∃ d₁ e₁ : F, g = d₁ • Qv + e₁ • f := by
    obtain ⟨-, hKp, -⟩ := E11Bridge.e11_data hm hs hP
    obtain ⟨hℓ, -⟩ := ell_eq_one hm hs hP hk hu
    have hU0Y : onSet (Yset M) U₀' = 0 := by
      funext t
      simp only [onSet_apply, Pi.zero_apply]
      split_ifs with ht
      · exact mem_KOn.mp hU₀'U.2 t (fun hO => R328.fas_not_mem_Y_of_Om M hO ht)
      · rfl
    obtain ⟨i₀, hi₀⟩ : ∃ i, e i ≠ 0 := Function.ne_iff.1 he
    have hfMY : onSet (Yset M) f ∈ Slope.Brent.MY M := by
      have hTi := (firstTriple_mem hs h₀ i₀).2
      rw [hTd i₀, map_add, map_smul, map_smul, hU0Y, smul_zero, zero_add] at hTi
      have := (Slope.Brent.MY M).smul_mem (e i₀)⁻¹ hTi
      rwa [smul_smul, inv_mul_cancel₀ hi₀, one_smul] at this
    have hfK : f ∈ Kprime M := by rw [hKp]; exact hfS
    have hfY' : (⟨onSet (Yset M) f, hfMY⟩ : Slope.Brent.MY M) ≠ 0 :=
      fun e' => hfY (congrArg Subtype.val e')
    have hMY := (finrank_eq_one_iff_of_ne_zero' _ hfY').1 hℓ
    have hU₀ne : (⟨U₀', hU₀'U⟩ : R328.Usp M) ≠ 0 := fun e' => hU₀'0 (congrArg Subtype.val e')
    intro g hg hgY
    obtain ⟨c₁, hc₁⟩ := hMY ⟨_, hgY⟩
    have hc₁' : c₁ • onSet (Yset M) f = onSet (Yset M) g := congrArg Subtype.val hc₁
    have hY0 : onSet (Yset M) (g - c₁ • f) = 0 := by rw [map_sub, map_smul, hc₁', sub_self]
    have hK : g - c₁ • f ∈ Kprime M := sub_mem hg ((Kprime M).smul_mem _ hfK)
    obtain ⟨μ, hμ⟩ := (finrank_eq_one_iff_of_ne_zero' _ hU₀ne).1 hu'
      ⟨_, ⟨hK, (Slope.Brent.onSet_Om_of_Y_zero M hs hY0).1⟩⟩
    have hμ' : μ • U₀' = g - c₁ • f := congrArg Subtype.val hμ
    refine ⟨μ * l0, c₁, ?_⟩
    rw [mul_smul, hl0', hμ']
    abel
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
  exact ⟨h, R, ρ, q, hh, hli, hR2, r3, hRe, hevH, h2r, hq, Qv, f, δ, ε, hQvU, hQv0, hfS, hε0,
    hδε, hrel, hspan, q', hq'z, hq'ε⟩

end Data

/-! ## Binary coordinates around the kernel point -/

section Coord

local notation "b₂" => E11Quadrik.bpt (ZMod 2)

/-- For a binary point `q` and a binary line `q'` through it: a second line `y ≠ q'` and binary
vectors `vx, vy, z` with `1 = vx q'ᵀ + vy yᵀ + u_q zᵀ`. -/
def wtab : Fin 7 → Fin 7 → Fin 7 × Fin 7 × Fin 7 × Fin 7 :=
  ![![(0, 0, 0, 0), (2, 1, 2, 0), (1, 2, 1, 0), (0, 0, 0, 0), (0, 0, 0, 0), (1, 2, 5, 0), (0, 0, 0, 0)],
    ![(2, 0, 2, 1), (0, 0, 0, 0), (0, 2, 0, 1), (0, 0, 0, 0), (0, 2, 4, 1), (0, 0, 0, 0), (0, 0, 0, 0)],
    ![(1, 0, 1, 2), (0, 1, 0, 2), (0, 0, 0, 0), (0, 1, 3, 2), (0, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0)],
    ![(0, 0, 0, 0), (0, 0, 0, 0), (3, 2, 0, 1), (2, 0, 2, 1), (0, 0, 0, 0), (0, 0, 0, 0), (2, 0, 4, 1)],
    ![(0, 0, 0, 0), (4, 1, 0, 2), (0, 0, 0, 0), (0, 0, 0, 0), (1, 0, 1, 2), (0, 0, 0, 0), (1, 0, 3, 2)],
    ![(5, 0, 1, 2), (0, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0), (0, 1, 0, 2), (0, 1, 3, 2)],
    ![(0, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0), (4, 1, 2, 0), (3, 2, 1, 0), (3, 2, 0, 1), (0, 0, 0, 0)]]

set_option maxRecDepth 100000 in
theorem wtab_spec : ∀ q q' : Fin 7, b₂ q' ⬝ᵥ b₂ q = 0 →
    (wtab q q').1 ≠ q' ∧ ∀ l m : Fin 3, (if l = m then 1 else 0 : ZMod 2) =
      b₂ (wtab q q').2.1 l * b₂ q' m + b₂ (wtab q q').2.2.1 l * b₂ (wtab q q').1 m +
        b₂ q l * b₂ (wtab q q').2.2.2 m := by
  decide

variable {K : Type*} [Field K]

local notation "pt" => E11Quadrik.bpt K

/-- The relation matrix splits along the two lines `q'`, `y` through its kernel point. -/
theorem split_rel (h2 : (2 : K) = 0) {ρ : Matrix (Fin 4) (Fin 3) K} {q q' : Fin 7}
    (hq : ρ *ᵥ pt q = 0) (hqq : b₂ q' ⬝ᵥ b₂ q = 0) (y : Fin 3 → K) :
    ρ *ᵥ y = E11Quadrik.Lf (pt q') y • (ρ *ᵥ pt (wtab q q').2.1) +
      E11Quadrik.Lf (pt (wtab q q').1) y • (ρ *ᵥ pt (wtab q q').2.2.1) := by
  obtain ⟨-, hid⟩ := wtab_spec q q' hqq
  set w := wtab q q' with hw
  have hidK : ∀ l m : Fin 3, (if l = m then 1 else 0 : K) =
      pt w.2.1 l * pt q' m + pt w.2.2.1 l * pt w.1 m + pt q l * pt w.2.2.2 m := by
    intro l m
    have e := congrArg (E11RangEins.phi h2) (hid l m)
    simp only [map_add, map_mul, apply_ite (E11RangEins.phi h2), map_one, map_zero] at e
    simp only [E11RangEins.bpt_map h2]
    exact e
  have hy : y = E11Quadrik.Lf (pt q') y • pt w.2.1 + E11Quadrik.Lf (pt w.1) y • pt w.2.2.1 +
      E11Quadrik.Lf (pt w.2.2.2) y • pt q := by
    funext l
    calc y l = ∑ m, (if l = m then (1 : K) else 0) * y m := by simp
      _ = ∑ m, (pt w.2.1 l * pt q' m + pt w.2.2.1 l * pt w.1 m + pt q l * pt w.2.2.2 m) * y m :=
          Finset.sum_congr rfl fun m _ => by rw [hidK l m]
      _ = _ := by
          simp only [Fin.sum_univ_three, Pi.add_apply, Pi.smul_apply, smul_eq_mul,
            E11Quadrik.Lf]
          ring
  conv_lhs => rw [hy]
  simp only [Matrix.mulVec_add, Matrix.mulVec_smul, hq, smul_zero, add_zero]

end Coord

/-! ## The split relation `X(ã) H₁ + Y(ã) H₂ = 0` -/

section Split

variable {k : Type u} [Field k] {alg : BilinearAlgorithm k 3 2 11 54}
  {M : BilinearAlgorithm (RatFunc k) 3 2 11 54}
  {c : Fin 54 → Fin 3 → Fin 2 → k} {S : Matrix (Fin 3) (Fin 3) k}
  {T : Matrix (Fin 2) (Fin 2) k} {ν : Fin 54 → k}

local notation "F" => RatFunc k
local notation "V" => (Fin 54 → RatFunc k)
local notation "ι" => algebraMap k (RatFunc k)
local notation "ã" => E11Rahmen.aT c S T
local notation "Hᴱ" => Hsp (aVec M) (Jspace M)
local notation "pt" => E11Quadrik.bpt (RatFunc k)
local notation "b₂" => E11Quadrik.bpt (ZMod 2)

/-- A binary form that kills a nonzero `h ∈ H` in frame coordinates is zero. -/
theorem lf_ann (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M) (hs : Scaled M)
    {g : V} (hg : g ∈ Hᴱ) {β : Fin 3 → F} (hβ : β ≠ 0)
    (h0 : ∀ t, E11Quadrik.Lf β (fun i => ã i t) * g t = 0) : g = 0 := by
  by_contra hg0
  apply hβ
  refine E11Quadrik.indep_frame hF hm hs g hg hg0 β ?_
  funext t
  rw [Pi.zero_apply, ← h0 t]
  simp only [E11Quadrik.Lf, Finset.sum_apply, Fin.sum_univ_three, Pi.smul_apply, Pi.mul_apply,
    smul_eq_mul]
  ring

/-- **The split relation**: `X(ã) H₁ + Y(ã) H₂ = 0` with `H₁, H₂ ∈ H` nonzero. -/
theorem split_H (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hm : Slope.Moves alg M) (hs : Scaled M) {h : Fin 4 → V}
    (hh : Submodule.span F (Set.range h) = Hᴱ) (hli : LinearIndependent F h)
    {ρ : Matrix (Fin 4) (Fin 3) F} (hev : E11RangEins.evH c S T h ρ = 0)
    (hr : finrank F (LinearMap.range ρ.mulVecLin) = 2) {q q' : Fin 7} (hq : ρ *ᵥ pt q = 0)
    (hqq : b₂ q' ⬝ᵥ b₂ q = 0) :
    ∃ H₁ H₂ : V, (∃ w : Fin 4 → F, H₁ = ∑ j, w j • h j) ∧ H₁ ∈ Hᴱ ∧ H₂ ∈ Hᴱ ∧ H₁ ≠ 0 ∧ H₂ ≠ 0 ∧
      ∀ t, E11Quadrik.Lf (pt q') (fun i => ã i t) * H₁ t +
        E11Quadrik.Lf (pt (wtab q q').1) (fun i => ã i t) * H₂ t = 0 := by
  have h2F := E11Rahmen.two_eq_zero_F h2
  set w := wtab q q' with hw
  set A : Fin 4 → F := ρ *ᵥ pt w.2.1 with hA
  set B : Fin 4 → F := ρ *ᵥ pt w.2.2.1 with hB
  have hmem : ∀ x : Fin 4 → F, ∑ j, x j • h j ∈ Hᴱ := fun x => by
    rw [← hh]
    exact Submodule.sum_mem _ fun j _ => Submodule.smul_mem _ _ (Submodule.subset_span ⟨j, rfl⟩)
  have hrel : ∀ t, E11Quadrik.Lf (pt q') (fun i => ã i t) * (∑ j, A j • h j) t +
      E11Quadrik.Lf (pt w.1) (fun i => ã i t) * (∑ j, B j • h j) t = 0 := by
    intro t
    have e := congrFun hev t
    rw [E11RangEins.evH_apply, split_rel h2F hq hqq] at e
    simp only [Pi.zero_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul] at e
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Finset.mul_sum]
    rw [← e, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun j _ => by rw [← hA, ← hB]; ring
  have hne : ∀ i : Fin 7, pt i ≠ 0 := E11RangEins.pt_ne_zero
  -- if one of them vanishes, both do, and then `ρ = 0`
  have hboth : (∑ j, A j • h j = 0 ∨ ∑ j, B j • h j = 0) → False := by
    intro h0
    have hA0 : ∑ j, A j • h j = 0 ∧ ∑ j, B j • h j = 0 := by
      rcases h0 with h0 | h0
      · refine ⟨h0, lf_ann hF hm hs (hmem B) (hne w.1) fun t => ?_⟩
        have := hrel t
        rw [h0, Pi.zero_apply, mul_zero, zero_add] at this
        exact this
      · refine ⟨lf_ann hF hm hs (hmem A) (hne q') fun t => ?_, h0⟩
        have := hrel t
        rw [h0, Pi.zero_apply, mul_zero, add_zero] at this
        exact this
    have eA := Fintype.linearIndependent_iff.1 hli A hA0.1
    have eB := Fintype.linearIndependent_iff.1 hli B hA0.2
    have hρ : ∀ y, ρ *ᵥ y = 0 := by
      intro y
      have hA' : A = 0 := funext eA
      have hB' : B = 0 := funext eB
      rw [hA, hw] at hA'
      rw [hB, hw] at hB'
      rw [split_rel h2F hq hqq y, hA', hB', smul_zero, smul_zero, add_zero]
    have : LinearMap.range ρ.mulVecLin = ⊥ := by
      rw [eq_bot_iff]
      rintro _ ⟨y, rfl⟩
      simp [hρ y]
    rw [this, finrank_bot] at hr
    exact absurd hr (by norm_num)
  refine ⟨_, _, ⟨A, rfl⟩, hmem A, hmem B, fun h0 => hboth (Or.inl h0), fun h0 => hboth (Or.inr h0), hrel⟩

end Split

/-! ## Linear algebra: a quadric `α X + γ D` and a cubic relation -/

section Par

variable {K : Type*} [Field K]

theorem lf_dot (r x : Fin 3 → K) : E11Quadrik.Lf r x = r ⬝ᵥ x := by
  simp [E11Quadrik.Lf, dotProduct, Fin.sum_univ_three]

/-- If `α(y) X(y) + γ(y) D(y)` vanishes identically and `D ∦ X`, then `γ ∥ X`. -/
theorem par_of_quad [Infinite K] {X D γ α : Fin 3 → K} (hX : X ≠ 0) (hD : ∀ c : K, D ≠ c • X)
    (h : ∀ y, (α ⬝ᵥ y) * (X ⬝ᵥ y) + (γ ⬝ᵥ y) * (D ⬝ᵥ y) = 0) : ∃ c : K, γ = c • X := by
  obtain ⟨i, hi⟩ := avoid (LinearMap.ker (dotL X)) ![γ, D] fun y hy => by
    have hy' : X ⬝ᵥ y = 0 := hy
    have := h y
    rw [hy', mul_zero, zero_add] at this
    simpa [Fin.prod_univ_two] using this
  have hker : ∀ β : Fin 3 → K, (∀ y ∈ LinearMap.ker (dotL X), β ⬝ᵥ y = 0) →
      ∃ c : K, β = c • X := fun β hβ =>
    smul_of_par hX (par_of_ker fun y hy => hβ y hy)
  fin_cases i
  · exact hker γ hi
  · obtain ⟨c, hc⟩ := hker D hi
    exact absurd hc (hD c)

end Par

/-! ## Frame coordinates, the normal form and the uniqueness of the first triples -/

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
local notation "pt" => E11Quadrik.bpt (RatFunc k)
local notation "b₂" => E11Quadrik.bpt (ZMod 2)
local notation "Pᴿ" => (E11Rahmen.SF S)ᵀ

theorem isUnit_P (hF : E11Rahmen.IsFrame alg c S T ν) : IsUnit (Pᴿ).det := by
  rw [Matrix.det_transpose]; exact E11Rahmen.isUnit_det_SF hF.2.1

/-- A frame form in the coordinates `a`. -/
theorem dot_aT (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M) (r : Fin 3 → F)
    (t : Fin 54) :
    (r ᵥ* (Pᴿ)⁻¹) ⬝ᵥ (fun i => aVec M i t) = r ⬝ᵥ fun i => ã i t := by
  rw [aVec_mulVec hF hm t, Matrix.dotProduct_mulVec, Matrix.vecMul_vecMul,
    Matrix.nonsing_inv_mul _ (isUnit_P hF), Matrix.vecMul_one]

/-- A form in the coordinates `a`, in frame coordinates. -/
theorem dot_a (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M) (v : Fin 3 → F)
    (t : Fin 54) : v ⬝ᵥ (fun i => aVec M i t) = (v ᵥ* Pᴿ) ⬝ᵥ fun i => ã i t := by
  rw [aVec_mulVec hF hm t, Matrix.dotProduct_mulVec]

theorem toA_ne (hF : E11Rahmen.IsFrame alg c S T ν) {r : Fin 3 → F} (hr : r ≠ 0) :
    r ᵥ* (Pᴿ)⁻¹ ≠ 0 := by
  intro h0
  apply hr
  have := congrArg (· ᵥ* Pᴿ) h0
  simpa [Matrix.vecMul_vecMul, Matrix.nonsing_inv_mul _ (isUnit_P hF)] using this

/-- No nonzero vector of `S` has a linear annihilator, in frame coordinates. -/
theorem no_lf_ann (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) {r : Fin 3 → F} (hr : r ≠ 0) {x : V}
    (hx : x ∈ mulP1 (aVec M) (Jspace M)) (h0 : ∀ t, (r ⬝ᵥ fun i => ã i t) * x t = 0) : x = 0 :=
  no_lin_ann hm hs hP hk (toA_ne hF hr) hx fun t => by
    have e : (∑ i, (r ᵥ* (Pᴿ)⁻¹) i * aVec M i t) = (r ᵥ* (Pᴿ)⁻¹) ⬝ᵥ fun i => aVec M i t := rfl
    rw [e, dot_aT hF hm]
    exact h0 t

theorem frame_mul_mem (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M)
    {W : Submodule F V} {v : V} (hv : v ∈ W) (r : Fin 3 → F) :
    (fun t => (r ⬝ᵥ fun i => ã i t) * v t) ∈ mulP1 (aVec M) W := by
  have e : (fun t => (r ⬝ᵥ fun i => ã i t) * v t) = ∑ a, r a • (ã a * v) := by
    funext t
    simp [dotProduct, Finset.sum_apply, Finset.sum_mul, mul_assoc]
  rw [e]
  exact Submodule.sum_mem _ fun a _ => Submodule.smul_mem _ _ (E11Rahmen.aT_mul_mem hF hm hv a)

theorem J_le_S (hs : Scaled M) {v : V} (hv : v ∈ Jspace M) :
    v ∈ mulP1 (aVec M) (Jspace M) := by
  have := mul_mem_mulP1 (a := aVec M) hv 0
  rwa [decomp_aVec_zero M hs, one_mul] at this

/-- Values on a point class. -/
theorem cls (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M) {p : Fin 7}
    {t : Fin 54} (ht : t ∈ E11Festigkeit.Ys M S p) (r : Fin 3 → F) :
    (r ⬝ᵥ fun i => ã i t) = (ι (E11Quadrik.sTu S p))⁻¹ * (r ⬝ᵥ pt p) := by
  rw [show (fun i => ã i t) = (ι (E11Quadrik.sTu S p))⁻¹ • pt p from
    funext fun i => E11Quadrik.aT_on_Yc hF hm ht i, dotProduct_smul, smul_eq_mul]

theorem dot_pt (h2F : (2 : F) = 0) (i j : Fin 7) :
    pt i ⬝ᵥ pt j = E11RangEins.phi h2F (b₂ i ⬝ᵥ b₂ j) := by
  rw [E11RangEins.bpt_map h2F i, E11RangEins.bpt_map h2F j]
  simp [dotProduct, map_sum, map_mul]

theorem bin01 (h2F : (2 : F) = 0) (i j : Fin 7) : pt i ⬝ᵥ pt j = 0 ∨ pt i ⬝ᵥ pt j = 1 := by
  have e := dot_pt h2F i j
  have : ∀ x : ZMod 2, x = 0 ∨ x = 1 := by decide
  rcases this (b₂ i ⬝ᵥ b₂ j) with h | h
  · left; rw [e, h, map_zero]
  · right; rw [e, h, map_one]

/-- **The cubic step** (Dot §4, uniqueness): a cubic `(A₁A₂ + B₁B₂)·L` in `ã` that kills a
nonzero element `Σ wⱼ hⱼ` of `H` gives the zero quadric `A₁A₂ + B₁B₂`, because
`Rel₃ = P₂ R` and `R` has rank two. -/
theorem cubic_zero (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M)
    {h : Fin 4 → V} {R : Fin 4 → MvPolynomial (Fin 3) F} (hR2 : MovingFrame.RankTwo R)
    (r3 : MovingFrame.Rel F (aVec M) h 3 = (MovingFrame.Pdeg F 2).map (MovingFrame.byVec 4 R))
    {w : Fin 4 → F} (hw : w ≠ 0) {A₁ A₂ B₁ B₂ L : Fin 3 → F} (hL : L ≠ 0)
    (h0 : ∀ t, ((A₁ ⬝ᵥ fun i => ã i t) * (A₂ ⬝ᵥ fun i => ã i t) +
      (B₁ ⬝ᵥ fun i => ã i t) * (B₂ ⬝ᵥ fun i => ã i t)) * (L ⬝ᵥ fun i => ã i t) *
        (∑ j, w j * h j t) = 0) :
    ∀ y, (A₁ ⬝ᵥ y) * (A₂ ⬝ᵥ y) + (B₁ ⬝ᵥ y) * (B₂ ⬝ᵥ y) = 0 := by
  classical
  have hPu := isUnit_P hF
  set lin : (Fin 3 → F) → MvPolynomial (Fin 3) F := fun r => ∑ i, C ((r ᵥ* (Pᴿ)⁻¹) i) * X i
    with hlin
  have hlinh : ∀ r, (lin r).IsHomogeneous 1 := fun r => isHomogeneous_lin _
  have hlint : ∀ r t, aeval (aVec M) (lin r) t = r ⬝ᵥ fun i => ã i t := by
    intro r t
    simp only [hlin, map_sum, map_mul, aeval_C, aeval_X, Finset.sum_apply, Pi.mul_apply,
      Pi.algebraMap_apply, Algebra.algebraMap_self, RingHom.id_apply]
    exact dot_aT hF hm r t
  have hline : ∀ r y, eval (Pᴿ *ᵥ y) (lin r) = r ⬝ᵥ y := by
    intro r y
    rw [hlin, eval_lin, Matrix.dotProduct_mulVec, Matrix.vecMul_vecMul,
      Matrix.nonsing_inv_mul _ hPu, Matrix.vecMul_one]
  set Qp := lin A₁ * lin A₂ + lin B₁ * lin B₂ with hQp
  set Cp := Qp * lin L with hCp
  set W : Fin 4 → MvPolynomial (Fin 3) F := fun j => Cp * C (w j) with hW
  have hCh : Cp.IsHomogeneous 3 :=
    (((hlinh A₁).mul (hlinh A₂)).add ((hlinh B₁).mul (hlinh B₂))).mul (hlinh L)
  have hWrel : W ∈ MovingFrame.Rel F (aVec M) h 3 := by
    refine MovingFrame.mem_Rel.2 ⟨fun j => ?_, ?_⟩
    · exact hCh.mul (isHomogeneous_C _ _)
    · funext t
      rw [MovingFrame.fev_apply]
      have e1 : ∀ j, aeval (aVec M) (W j) t = aeval (aVec M) Cp t * w j := by
        intro j
        simp [hW, map_mul, Pi.mul_apply, Pi.algebraMap_apply]
      simp only [Finset.sum_apply, Pi.mul_apply, Pi.zero_apply, e1]
      have e2 : aeval (aVec M) Cp t = ((A₁ ⬝ᵥ fun i => ã i t) * (A₂ ⬝ᵥ fun i => ã i t) +
          (B₁ ⬝ᵥ fun i => ã i t) * (B₂ ⬝ᵥ fun i => ã i t)) * (L ⬝ᵥ fun i => ã i t) := by
        simp only [hCp, hQp, map_mul, map_add, Pi.mul_apply, Pi.add_apply, hlint]
      rw [e2]
      have := h0 t
      rw [Finset.mul_sum] at this
      rw [← this]
      exact Finset.sum_congr rfl fun j _ => by ring
  rw [r3] at hWrel
  obtain ⟨B, -, hBW⟩ := hWrel
  have hBj (j : Fin 4) : B * R j = W j := by
    have := congrFun hBW j
    simpa using this
  obtain ⟨j₀, hj₀⟩ := Function.ne_iff.1 hw
  have hj₀' : w j₀ ≠ 0 := hj₀
  have hB0 : B = 0 := by
    by_contra hB
    apply hR2 (R j₀)
    intro j
    refine ⟨w j / w j₀, ?_⟩
    have e : B * (C (w j₀) * R j - C (w j) * R j₀) = 0 := by
      have e4 : B * (C (w j₀) * R j - C (w j) * R j₀) =
          C (w j₀) * (B * R j) - C (w j) * (B * R j₀) := by ring
      rw [e4, hBj, hBj]
      simp only [hW]
      ring
    rcases mul_eq_zero.1 e with h1 | h1
    · exact absurd h1 hB
    · have e3 : C (w j₀) * R j = C (w j) * R j₀ := sub_eq_zero.1 h1
      calc R j = C (w j₀)⁻¹ * (C (w j₀) * R j) := by
            rw [← mul_assoc, ← C_mul, inv_mul_cancel₀ hj₀', C_1, one_mul]
        _ = C (w j / w j₀) * R j₀ := by
            rw [e3, ← mul_assoc, ← C_mul, div_eq_mul_inv, mul_comm (w j)]
  have hW0 : Cp * C (w j₀) = 0 := by
    have := hBj j₀
    rw [hB0, zero_mul] at this
    exact this.symm
  have hC0 : Cp = 0 := by
    rcases mul_eq_zero.1 hW0 with h1 | h1
    · exact h1
    · exact absurd (MvPolynomial.C_eq_zero.1 h1) hj₀'
  have hQ0 : Qp = 0 := by
    rcases mul_eq_zero.1 hC0 with h1 | h1
    · exact h1
    · exact absurd h1 (lin_ne_zero (toA_ne hF hL))
  intro y
  have := congrArg (eval (Pᴿ *ᵥ y)) hQ0
  simpa only [hQp, map_add, map_mul, hline, map_zero] using this

/-- The first error triple on `Y`: `a × π(h)` with `π(h) = (π h, π(a₁h), π(a₂h))`. -/
theorem T_on_Y (hs : Scaled M) (h : S8.f0N M) {t : Fin 54} (ht : t ∈ Yset M) :
    firstTriple h 0 t = aVec M 1 t * Slope.Brent.piA2 M h t -
        aVec M 2 t * Slope.Brent.piA1 M h t ∧
      firstTriple h 1 t = aVec M 2 t * R328.piN M h t - Slope.Brent.piA2 M h t ∧
      firstTriple h 2 t = Slope.Brent.piA1 M h t - aVec M 1 t * R328.piN M h t := by
  have hb1 := E11Rahmen.b_eq_on_Y hs ht 1
  have hb2 := E11Rahmen.b_eq_on_Y hs ht 2
  simp only [firstTriple, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
    Matrix.head_cons, Matrix.tail_cons]
  rw [Slope.Brent.brentU_mix M hs, E11KZehn.uOnH_e1, E11KZehn.uOnH_e2]
  simp only [Pi.sub_apply, Pi.mul_apply, Pi.add_apply, Pi.neg_apply, cVec, hb1, hb2]
  refine ⟨by ring, by ring, by ring⟩

/-- `π` of a frame multiple of `h ∈ H`. -/
theorem pi_comb (hs : Scaled M) (h : S8.f0N M) (ℓ : Fin 3 → F) (ψ : Fin 11 → F)
    (hψ : ∑ j, ψ j • qVec M j = ∑ i, ℓ i • (aVec M i * (h : V))) :
    ∑ j, ψ j • pVec M j = ℓ 0 • R328.piN M h + ℓ 1 • Slope.Brent.piA1 M h +
      ℓ 2 • Slope.Brent.piA2 M h := by
  have hJ := Slope.Brent.mem_H_parts M h
  have h0 := decomp_aVec_zero M hs
  have hmem : ∑ j, ψ j • qVec M j ∈ Jspace M := (mem_Jspace M).2 ⟨ψ, rfl⟩
  have e1 : Fam3.piJ M ⟨_, hmem⟩ = ∑ j, ψ j • pVec M j := Fam3.piJ_eq M _ ψ rfl
  have e2 : (⟨_, hmem⟩ : Jspace M) = ℓ 0 • (⟨(h : V), hJ.1⟩ : Jspace M) +
      ℓ 1 • (⟨_, hJ.2.1⟩ : Jspace M) + ℓ 2 • (⟨_, hJ.2.2⟩ : Jspace M) := by
    apply Subtype.ext
    simp only [Submodule.coe_add, Submodule.coe_smul, hψ, Fin.sum_univ_three, h0, one_mul]
  rw [← e1, e2, map_add, map_add, map_smul, map_smul, map_smul]
  rfl

/-- **(A)**: where `f` vanishes on `Y`, `π(h) ∥ a`. -/
theorem pi_par (hs : Scaled M) (h : S8.f0N M) {U₀ f : V} {d e : Fin 3 → F}
    (hT : ∀ i, firstTriple h i = d i • U₀ + e i • f) {t : Fin 54} (ht : t ∈ Yset M)
    (hU : U₀ t = 0) (hf : f t = 0) :
    Slope.Brent.piA1 M h t = aVec M 1 t * R328.piN M h t ∧
      Slope.Brent.piA2 M h t = aVec M 2 t * R328.piN M h t := by
  obtain ⟨-, e1, e2⟩ := T_on_Y hs h ht
  have g1 := congrFun (hT 1) t
  have g2 := congrFun (hT 2) t
  simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, hU, hf, mul_zero, add_zero] at g1 g2
  constructor
  · linear_combination e2.symm.trans g2
  · linear_combination -(e1.symm.trans g1)

/-- **(B)**: where the line `x` (coordinates `a`) vanishes on `Y` and the triple is `∥ x`,
`x · π(h) = 0`. -/
theorem pi_perp (hs : Scaled M) (h : S8.f0N M) {U₀ f : V} {d e x : Fin 3 → F} {lam : F}
    (hT : ∀ i, firstTriple h i = d i • U₀ + e i • f) (he : e = lam • x) {t : Fin 54}
    (ht : t ∈ Yset M) (hU : U₀ t = 0) (hx : x ⬝ᵥ (fun i => aVec M i t) = 0) :
    x 0 * R328.piN M h t + x 1 * Slope.Brent.piA1 M h t + x 2 * Slope.Brent.piA2 M h t = 0 := by
  obtain ⟨-, e1, e2⟩ := T_on_Y hs h ht
  have g1 := congrFun (hT 1) t
  have g2 := congrFun (hT 2) t
  simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, hU, mul_zero, zero_add, he] at g1 g2
  have h0 := congrFun (decomp_aVec_zero M hs) t
  simp only [Pi.one_apply] at h0
  simp only [dotProduct, Fin.sum_univ_three, h0] at hx
  have g1' := e1.symm.trans g1
  have g2' := e2.symm.trans g2
  linear_combination x 1 * g2' - x 2 * g1' + R328.piN M h t * hx

end Frame

/-! ## Binary right functionals -/

section Functional

variable {k : Type u} [Field k] {alg : BilinearAlgorithm k 3 2 11 54}
  {M : BilinearAlgorithm (RatFunc k) 3 2 11 54}
  {c : Fin 54 → Fin 3 → Fin 2 → k} {S : Matrix (Fin 3) (Fin 3) k}
  {T : Matrix (Fin 2) (Fin 2) k} {ν : Fin 54 → k} {e : Fin 54 → Fin 2 → Fin 11 → k}

local notation "F" => RatFunc k
local notation "V" => (Fin 54 → RatFunc k)
local notation "ι" => algebraMap k (RatFunc k)
local notation "ã" => E11Rahmen.aT c S T
local notation "HP₁ᴱ" => mulP1 (aVec M) (Hsp (aVec M) (Jspace M))
local notation "pt" => E11Quadrik.bpt (RatFunc k)

/-- **A binary right functional** (Dot §4, "drei binäre Rechtsformen"): if `z = Σ ψⱼ qⱼ ∈ J`
is nonzero and `z`, `Σ ψⱼ pⱼ` vanish on the point classes of `P`, and a nonzero frame form `L`
vanishes on the other classes, then `z` is a nonzero multiple of `Σ λⱼ qⱼ` with a binary `λ`. -/
theorem bin_functional (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hβ : ∀ (t : Fin 54) (Y : Matrix (Fin 2) (Fin 11) k),
      alg.beta t Y = ∑ b, ∑ j, e t b j * (T⁻¹ * Y) b j)
    (he : ∀ t b j, e t b j * e t b j = e t b j)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 1)
    (Pc : Fin 7 → Prop) {L : Fin 3 → F} (hL : L ≠ 0)
    (hLc : ∀ p, ¬ Pc p → L ⬝ᵥ pt p = 0)
    {ψ : Fin 11 → F} {z : V} (hz : ∑ j, ψ j • qVec M j = z) (hz0 : z ≠ 0)
    (hvan : ∀ p, Pc p → ∀ t ∈ E11Festigkeit.Ys M S p,
      z t = 0 ∧ ∑ j, ψ j * pVec M j t = 0) :
    ∃ (l : Fin 11 → k) (κ : F), (∀ j, l j * l j = l j) ∧ κ ≠ 0 ∧
      ∀ t, ∑ j, ι (l j) * qVec M j t = κ * z t := by
  classical
  have h2F := E11Rahmen.two_eq_zero_F h2
  have hT : T.det ≠ 0 := hF.2.2.1
  obtain ⟨-, hKp, -⟩ := E11Bridge.e11_data hm hs hP
  set φ := E11RangEins.phi h2F with hφ
  set W : Finset (Fin 54) := Finset.univ.filter fun t => ∃ p, Pc p ∧ t ∈ E11Festigkeit.Ys M S p
    with hWdef
  have hW : ∀ t, t ∈ W ↔ ∃ p, Pc p ∧ t ∈ E11Festigkeit.Ys M S p := fun t => by simp [hWdef]
  set eb : Fin 54 → Fin 2 → Fin 11 → ZMod 2 := fun t s j => if e t s j = 0 then 0 else 1
    with heb_def
  have heb : ∀ t s j, φ (eb t s j) = ι (e t s j) := by
    intro t s j
    rcases E11Anschluss.bin_cases (he t s j) with h0 | h0 <;> simp [heb_def, h0]
  set AZ : Matrix (Fin 54 × Fin 2) (Fin 11) (ZMod 2) :=
    Matrix.of fun ts j => if ts.1 ∈ W then eb ts.1 ts.2 j else 0 with hAZ
  set AF : Matrix (Fin 54 × Fin 2) (Fin 11) F :=
    Matrix.of fun ts j => if ts.1 ∈ W then ι (e ts.1 ts.2 j) else 0 with hAF
  have hmap : AZ.map φ = AF := by
    ext ⟨t, s⟩ j
    simp only [hAZ, hAF, Matrix.map_apply, Matrix.of_apply]
    split_ifs <;> simp [heb]
  have hcompat : ∀ x : Fin 11 → ZMod 2,
      AF.mulVecLin (fun i => φ (x i)) = fun j => φ (AZ.mulVecLin x j) := by
    intro x
    funext j
    simp only [Matrix.mulVecLin_apply]
    rw [RingHom.map_mulVec, hmap]
    rfl
  have hAFv : ∀ (v : Fin 11 → F) (t : Fin 54) (s : Fin 2), t ∈ W →
      (AF *ᵥ v) (t, s) = ∑ j, v j * ι (e t s j) := by
    intro v t s ht
    simp only [Matrix.mulVec, dotProduct, hAF, Matrix.of_apply, ht, ite_true]
    exact Finset.sum_congr rfl fun j _ => mul_comm _ _
  have hAFv' : ∀ (v : Fin 11 → F) (t : Fin 54) (s : Fin 2), t ∉ W → (AF *ᵥ v) (t, s) = 0 := by
    intro v t s ht
    simp [Matrix.mulVec, dotProduct, hAF, ht]
  -- `ψ` solves the system
  have hsolF : AF.mulVecLin ψ = 0 := by
    funext ⟨t, s⟩
    simp only [Matrix.mulVecLin_apply, Pi.zero_apply]
    by_cases ht : t ∈ W
    · rw [hAFv ψ t s ht]
      obtain ⟨p, hp, htp⟩ := (hW t).1 ht
      obtain ⟨hz1, hp1⟩ := hvan p hp t htp
      have hq1 : ∑ j, ψ j * qVec M j t = 0 := by
        rw [← hz1, ← hz, Finset.sum_apply]; rfl
      obtain ⟨e1, e0⟩ := E11Anschluss.pair_zero h2 hT hβ he hm ψ t hq1 hp1
      fin_cases s
      · exact e0
      · exact e1
    · exact hAFv' ψ t s ht
  have hψ0 : ψ ≠ 0 := by
    intro h0
    apply hz0
    rw [← hz, h0]
    simp
  obtain ⟨x, hx0, hx⟩ := E11Festigkeit.exists_ne_zero_of_map φ AZ.mulVecLin AF.mulVecLin
    hcompat hψ0 hsolF
  have hsolx : AF.mulVecLin (fun j => φ (x j)) = 0 := by
    rw [hcompat, hx]; funext j; simp
  -- the vector `z' = Σ φ(xⱼ) qⱼ` vanishes on the classes of `P`
  set z' : V := ∑ j, φ (x j) • qVec M j with hz'
  have hz'J : z' ∈ Jspace M := (mem_Jspace M).2 ⟨_, rfl⟩
  have hzJ : z ∈ Jspace M := (mem_Jspace M).2 ⟨_, hz⟩
  have hz'W : ∀ t ∈ W, z' t = 0 := by
    intro t ht
    have r0 := congrFun hsolx (t, 0)
    have r1 := congrFun hsolx (t, 1)
    simp only [Matrix.mulVecLin_apply, Pi.zero_apply] at r0 r1
    rw [hAFv _ t 0 ht] at r0
    rw [hAFv _ t 1 ht] at r1
    have e1 := E11Schluss.sum_q_rows h2 hT hβ he hm (fun j => φ (x j)) t
    rw [r0, r1] at e1
    simp only [hz', Finset.sum_apply, Pi.smul_apply, smul_eq_mul]
    rw [e1]
    ring
  have hzW : ∀ t ∈ W, z t = 0 := by
    intro t ht
    obtain ⟨p, hp, htp⟩ := (hW t).1 ht
    exact (hvan p hp t htp).1
  -- multiplied by `L`, both lie in `U`
  have hU : ∀ g : V, g ∈ Jspace M → (∀ t ∈ W, g t = 0) →
      (fun t => (L ⬝ᵥ fun i => ã i t) * g t) ∈ R328.Usp M := by
    intro g hg hgW
    have hK : (fun t => (L ⬝ᵥ fun i => ã i t) * g t) ∈ Kprime M := by
      rw [hKp]; exact frame_mul_mem hF hm hg L
    have hY0 : onSet (Yset M) (fun t => (L ⬝ᵥ fun i => ã i t) * g t) = 0 := by
      funext t
      rw [onSet_apply]
      split_ifs with htY
      · obtain ⟨p, hp⟩ := E11Festigkeit.Ys_cover hF hm hs htY
        by_cases hPp : Pc p
        · rw [hgW t ((hW t).2 ⟨p, hPp, hp⟩), mul_zero, Pi.zero_apply]
        · rw [cls hF hm hp, hLc p hPp, mul_zero, zero_mul, Pi.zero_apply]
      · rfl
    exact ⟨hK, (Slope.Brent.onSet_Om_of_Y_zero M hs hY0).1⟩
  have hLz0 : (⟨_, hU z hzJ hzW⟩ : R328.Usp M) ≠ 0 := by
    intro h0
    have h1 := congrArg Subtype.val h0
    exact hz0 (no_lf_ann hF hm hs hP hk hL (J_le_S hs hzJ) fun t => congrFun h1 t)
  have hu' : finrank F (R328.Usp M) = 1 := hu
  obtain ⟨κ, hκ⟩ := (finrank_eq_one_iff_of_ne_zero' _ hLz0).1 hu' ⟨_, hU z' hz'J hz'W⟩
  have hκ' := congrArg Subtype.val hκ
  have hz'z : z' = κ • z := by
    have hd : z' - κ • z ∈ mulP1 (aVec M) (Jspace M) :=
      J_le_S hs (sub_mem hz'J (Submodule.smul_mem _ _ hzJ))
    have := no_lf_ann hF hm hs hP hk hL hd fun t => by
      have e1 := congrFun hκ' t
      simp only [Submodule.coe_smul, Pi.smul_apply, smul_eq_mul] at e1
      simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
      linear_combination -e1
    exact sub_eq_zero.1 this
  have hκ0 : κ ≠ 0 := by
    intro h0
    apply hx0
    rw [h0, zero_smul] at hz'z
    have hli := E11Schluss.qVec_indep hm hs hP
    funext j
    have := Fintype.linearIndependent_iff.1 hli (fun j => φ (x j)) hz'z j
    exact (map_eq_zero_iff _ φ.injective).1 this
  refine ⟨fun j => E11RangEins.phi h2 (x j), κ, fun j => E11Schluss.phi_bin h2 _, hκ0, fun t => ?_⟩
  have e1 := congrFun hz'z t
  simp only [hz', Finset.sum_apply, Pi.smul_apply, smul_eq_mul] at e1
  rw [← e1]
  exact Finset.sum_congr rfl fun j _ => by rw [E11Schluss.phi_comm h2]

end Functional

/-! ## The close of the case `u = 1` -/

section Close

variable {k : Type u} [Field k] {alg : BilinearAlgorithm k 3 2 11 54}
  {M : BilinearAlgorithm (RatFunc k) 3 2 11 54}
  {c : Fin 54 → Fin 3 → Fin 2 → k} {S : Matrix (Fin 3) (Fin 3) k}
  {T : Matrix (Fin 2) (Fin 2) k} {ν : Fin 54 → k} {e : Fin 54 → Fin 2 → Fin 11 → k}

local notation "F" => RatFunc k
local notation "V" => (Fin 54 → RatFunc k)
local notation "ι" => algebraMap k (RatFunc k)
local notation "ã" => E11Rahmen.aT c S T
local notation "Hᴱ" => Hsp (aVec M) (Jspace M)
local notation "HP₁ᴱ" => mulP1 (aVec M) (Hsp (aVec M) (Jspace M))
local notation "pt" => E11Quadrik.bpt (RatFunc k)
local notation "b₂" => E11Quadrik.bpt (ZMod 2)
local notation "Pᴿ" => (E11Rahmen.SF S)ᵀ

theorem pt_add_ne (h2F : (2 : F) = 0) {i j : Fin 7} (hij : i ≠ j) : pt i + pt j ≠ 0 := by
  have key : ∀ i j : Fin 7, i ≠ j → ¬ ∀ a : Fin 3, b₂ i a + b₂ j a = 0 := by decide
  intro h0
  refine key i j hij fun a => ?_
  have e := congrFun h0 a
  rw [Pi.add_apply, E11RangEins.bpt_map h2F i, E11RangEins.bpt_map h2F j] at e
  simp only [Pi.zero_apply, ← map_add] at e
  exact (map_eq_zero_iff _ (E11RangEins.phi h2F).injective).1 e

/-- The four value pairs of two binary lines on a point class. -/
theorem cases4 (h2F : (2 : F) = 0) {μ X Y Z h₁ h₂ x y : F} (hμ : μ ≠ 0)
    (hx : x = 0 ∨ x = 1) (hy : y = 0 ∨ y = 1) (hX : X = μ * x) (hY : Y = μ * y)
    (hZ : Z = μ * (x + y)) (hs : X * h₁ = Y * h₂) :
    X * (Z * h₁) = 0 ∧ (X * h₁) * (Z * h₁) = 0 ∧ (X * h₁) * (Z * h₂) = 0 ∧
      (Z * h₁) * (Z * h₂) = 0 := by
  rcases hx with rfl | rfl <;> rcases hy with rfl | rfl
  · simp [hX, hZ]
  · have h₂0 : h₂ = 0 := by
      rw [hX, hY] at hs
      simpa [hμ] using hs.symm
    simp [hX, h₂0]
  · have h₁0 : h₁ = 0 := by
      rw [hX, hY] at hs
      simpa [hμ] using hs
    simp [h₁0]
  · have hZ0 : Z = 0 := by rw [hZ, one_add_one_eq_two, h2F, mul_zero]
    simp [hZ0]

theorem lf_ann' (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M) (hs : Scaled M)
    {g : V} (hg : g ∈ Hᴱ) {β : Fin 3 → F} (hβ : β ≠ 0)
    (h0 : ∀ t, (β ⬝ᵥ fun i => ã i t) * g t = 0) : g = 0 :=
  lf_ann hF hm hs hg hβ fun t => by rw [lf_dot]; exact h0 t

set_option hygiene false in
local notation "φF" => E11RangEins.phi (E11Rahmen.two_eq_zero_F h2)
set_option hygiene false in
local notation "φk" => E11RangEins.phi h2

set_option maxHeartbeats 1000000 in
open E11Anschluss (lab lab_lt) in
/-- **The case `u = 1` is impossible** (Dot §§3–5, closed as in `E11Schluss.u_two_false`): in
the profile `E₁₁` with `k_H = 11`, a frame with binary right factors does not have `u = 1`. -/
theorem u_one_false (h2 : (2 : k) = 0) (hF : E11Rahmen.IsFrame alg c S T ν)
    (hβ : ∀ (t : Fin 54) (Y : Matrix (Fin 2) (Fin 11) k),
      alg.beta t Y = ∑ b, ∑ j, e t b j * (T⁻¹ * Y) b j)
    (he : ∀ t b j, e t b j * e t b j = e t b j)
    (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (hk : finrank F HP₁ᴱ = 11) (hu : Slope.Brent.uDim M = 1) :
    False := by
  classical
  have h2F : (2 : F) = 0 := E11Rahmen.two_eq_zero_F h2
  have hT : T.det ≠ 0 := hF.2.2.1
  have hS : S.det ≠ 0 := hF.2.1
  have hc := hF.1
  have hD : ι T.det ≠ 0 := (map_ne_zero _).2 hT
  have h0a := decomp_aVec_zero M hs
  obtain ⟨-, hKp, -, hf0N, -⟩ := E11Bridge.e11_data hm hs hP
  have hJeq := E11Elf.J_eq_HP1 hm hs hP hk
  have hu' : finrank F (R328.Usp M) = 1 := hu
  obtain ⟨h, R, ρ, q, hh, hli, hR2, r3, -, hev, h2r, hq, U₀, f, δ, ε, hU₀, hU₀0, hfS, hε0, hδε,
    hrel, hspan, q', hq'z, hq'ε⟩ := syz_data h2 hF hm hs hP hk hu
  have hqq : b₂ q' ⬝ᵥ b₂ q = 0 := by
    rw [dot_pt h2F] at hq'z
    exact (map_eq_zero_iff _ (E11RangEins.phi h2F).injective).1 hq'z
  set y := (wtab q q').1 with hy
  have hyq : y ≠ q' := (wtab_spec q q' hqq).1
  obtain ⟨H₁, H₂, ⟨w, hw⟩, hH₁, hH₂, hH₁0, hH₂0, hsplit⟩ :=
    split_H h2 hF hm hs hh hli hev h2r hq hqq
  set XF := pt q' with hXF
  set YF := pt y with hYF
  have hX0 : XF ≠ 0 := E11RangEins.pt_ne_zero q'
  have hY0 : YF ≠ 0 := E11RangEins.pt_ne_zero y
  have hXY0 : XF + YF ≠ 0 := pt_add_ne h2F hyq.symm
  obtain ⟨Xv, hXv⟩ : ∃ v : V, ∀ t, v t = XF ⬝ᵥ fun i => ã i t := ⟨_, fun _ => rfl⟩
  obtain ⟨Yv, hYv⟩ : ∃ v : V, ∀ t, v t = YF ⬝ᵥ fun i => ã i t := ⟨_, fun _ => rfl⟩
  have hZv : ∀ t, ((XF + YF) ⬝ᵥ fun i => ã i t) = Xv t + Yv t := fun t => by
    rw [add_dotProduct, hXv, hYv]
  have hsp : ∀ t, Xv t * H₁ t = Yv t * H₂ t := fun t => by
    have := hsplit t
    rw [lf_dot, lf_dot, ← hXv, ← hYv] at this
    linear_combination this - (Yv t * H₂ t) * h2F
  -- values on the point classes
  have hcl : ∀ t ∈ Yset M, ∃ p : Fin 7, ∃ μ : F, t ∈ E11Festigkeit.Ys M S p ∧ μ ≠ 0 ∧
      ∀ r : Fin 3 → F, (r ⬝ᵥ fun i => ã i t) = μ * (r ⬝ᵥ pt p) := by
    intro t ht
    obtain ⟨p, hp⟩ := E11Festigkeit.Ys_cover hF hm hs ht
    exact ⟨p, _, hp, inv_ne_zero ((map_ne_zero _).2 (E11RangDrei.sTu_ne_of_mem hs hp)),
      fun r => cls hF hm hp r⟩
  have hc4 : ∀ t ∈ Yset M, Xv t * ((Xv t + Yv t) * H₁ t) = 0 ∧
      (Xv t * H₁ t) * ((Xv t + Yv t) * H₁ t) = 0 ∧ (Xv t * H₁ t) * ((Xv t + Yv t) * H₂ t) = 0 ∧
      ((Xv t + Yv t) * H₁ t) * ((Xv t + Yv t) * H₂ t) = 0 := by
    intro t ht
    obtain ⟨p, μ, hp, hμ, hval⟩ := hcl t ht
    refine cases4 h2F hμ (bin01 h2F q' p) (bin01 h2F y p) (by rw [hXv, hval]) (by rw [hYv, hval])
      (by rw [← hZv, hval, add_dotProduct]) (hsp t)
  -- the vector `U' = X(ã)(X+Y)(ã)H₁` spans `U`
  obtain ⟨G₁, hG₁⟩ : ∃ v : V, ∀ t, v t = (Xv t + Yv t) * H₁ t := ⟨_, fun _ => rfl⟩
  have hG₁J : G₁ ∈ Jspace M := by
    rw [← hJeq]
    have := frame_mul_mem hF hm hH₁ (XF + YF)
    convert this using 1
    funext t; rw [hG₁, hZv]
  have hU'S : (fun t => Xv t * G₁ t) ∈ mulP1 (aVec M) (Jspace M) := by
    have := frame_mul_mem hF hm hG₁J XF
    convert this using 1
    funext t; rw [hXv]
  have hU'U : (fun t => Xv t * G₁ t) ∈ R328.Usp M := by
    have hY0 : onSet (Yset M) (fun t => Xv t * G₁ t) = 0 := by
      funext t
      rw [onSet_apply]
      split_ifs with ht
      · rw [hG₁]; exact (hc4 t ht).1
      · rfl
    exact ⟨by rw [hKp]; exact hU'S, (Slope.Brent.onSet_Om_of_Y_zero M hs hY0).1⟩
  have hG₁0 : G₁ ≠ 0 := by
    intro h0
    apply hH₁0
    refine lf_ann' hF hm hs hH₁ hXY0 fun t => ?_
    rw [hZv, ← hG₁, h0, Pi.zero_apply]
  have hU'ne : (⟨_, hU'U⟩ : R328.Usp M) ≠ 0 := by
    intro h0
    apply hG₁0
    refine no_lf_ann hF hm hs hP hk hX0 (J_le_S hs hG₁J) fun t => ?_
    have := congrFun (congrArg Subtype.val h0) t
    rw [← hXv]; exact this
  obtain ⟨l, hl⟩ := (finrank_eq_one_iff_of_ne_zero' _ hU'ne).1 hu' ⟨U₀, hU₀⟩
  have hl' : ∀ t, U₀ t = l * (Xv t * G₁ t) := fun t => by
    have := congrFun (congrArg Subtype.val hl) t
    simp only [Submodule.coe_smul, Pi.smul_apply, smul_eq_mul] at this
    exact this.symm
  have hl0 : l ≠ 0 := by
    rintro rfl
    apply hU₀0; funext t; rw [hl', zero_mul, Pi.zero_apply]
  have hU₀Y : ∀ t ∈ Yset M, U₀ t = 0 := fun t ht =>
    mem_KOn.mp hU₀.2 t (fun hO => R328.fas_not_mem_Y_of_Om M hO ht)
  -- `ε = e₀ X`
  obtain ⟨e₀, he₀⟩ := smul_of_par hX0 (δ := ε) fun i j => by linear_combination -(hq'ε i j)
  have he₀0 : e₀ ≠ 0 := by
    rintro rfl; apply hε0; rw [he₀, zero_smul]
  have hεt : ∀ t, (ε ⬝ᵥ fun i => ã i t) = e₀ * Xv t := fun t => by
    rw [he₀, smul_dotProduct, smul_eq_mul, hXv]
  -- the normal form `f = D(ã) G₁`
  set D : Fin 3 → F := (-(l / e₀)) • δ with hDdef
  have hnf : ∀ t, f t = (D ⬝ᵥ fun i => ã i t) * G₁ t := by
    have hg : e₀ • f + l • (fun t => (δ ⬝ᵥ fun i => ã i t) * G₁ t) ∈ mulP1 (aVec M) (Jspace M) :=
      add_mem (Submodule.smul_mem _ _ hfS) (Submodule.smul_mem _ _ (frame_mul_mem hF hm hG₁J δ))
    have h0 := no_lf_ann hF hm hs hP hk hX0 hg fun t => by
      have := hrel t
      rw [hl', hεt] at this
      simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
      rw [← hXv]
      linear_combination this
    intro t
    have := congrFun h0 t
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at this
    rw [hDdef, smul_dotProduct, smul_eq_mul]
    field_simp
    linear_combination this
  have hDX : ∀ c₀ : F, D ≠ c₀ • XF := by
    intro c₀ hc₀
    apply hδε (-(c₀ / l))
    funext i
    have e1 := congrFun hc₀ i
    have e2 := congrFun he₀ i
    simp only [hDdef, Pi.smul_apply, smul_eq_mul] at e1 e2 ⊢
    have e3 : δ i = -(e₀ / l) * (c₀ * XF i) := by
      rw [← e1]
      field_simp
    rw [e3, e2]
    field_simp
  -- uniqueness: every first triple is `d U₀ + e' f` with `e' ∥ X`
  set x : Fin 3 → F := XF ᵥ* (Pᴿ)⁻¹ with hxdef
  have hw0 : w ≠ 0 := fun h0 => hH₁0 (by rw [hw, h0]; simp)
  have huniq : ∀ g (hg : g ∈ Hᴱ), ∃ (d e' : Fin 3 → F) (lam : F),
      (∀ i, firstTriple (⟨g, by rw [hf0N]; exact hg⟩ : S8.f0N M) i = d i • U₀ + e' i • f) ∧
        e' = lam • x := by
    intro g hg
    set g' : S8.f0N M := ⟨g, by rw [hf0N]; exact hg⟩
    choose d e' hde using fun i =>
      hspan _ (firstTriple_mem hs g' i).1 (firstTriple_mem hs g' i).2
    have hpt : ∀ t, ((d ᵥ* Pᴿ) ⬝ᵥ fun i => ã i t) * U₀ t +
        ((e' ᵥ* Pᴿ) ⬝ᵥ fun i => ã i t) * f t = 0 := by
      intro t
      have := congrFun (firstTriple_sum hs g') t
      simp only [Finset.sum_apply, Pi.mul_apply, hde, Pi.add_apply, Pi.smul_apply, smul_eq_mul,
        Pi.zero_apply] at this
      rw [← dot_a hF hm, ← dot_a hF hm]
      simp only [dotProduct, Fin.sum_univ_three] at this ⊢
      linear_combination this
    have hcub := cubic_zero hF hm hR2 r3 hw0 (A₁ := l • (d ᵥ* Pᴿ)) (A₂ := XF) (B₁ := e' ᵥ* Pᴿ)
      (B₂ := D) hXY0 fun t => by
        have e1 := hpt t
        rw [hl', hnf, hG₁] at e1
        have eH : (∑ j, w j * h j t) = H₁ t := by
          rw [hw, Finset.sum_apply]; rfl
        rw [eH, smul_dotProduct, smul_eq_mul, hZv, ← hXv]
        linear_combination e1
    obtain ⟨lam, hlam⟩ := par_of_quad hX0 hDX (α := l • (d ᵥ* Pᴿ)) (γ := e' ᵥ* Pᴿ) fun y' => by
      have := hcub y'
      linear_combination this
    refine ⟨d, e', lam, hde, ?_⟩
    have := congrArg (· ᵥ* (Pᴿ)⁻¹) hlam
    simpa [Matrix.vecMul_vecMul, Matrix.mul_nonsing_inv _ (isUnit_P hF), Matrix.smul_vecMul,
      hxdef] using this
  -- (A): `f` vanishes where `X ≠ 0`
  have hfA : ∀ p, XF ⬝ᵥ pt p = 1 → ∀ t ∈ E11Festigkeit.Ys M S p, f t = 0 := by
    intro p hp t ht
    have htY := E11Festigkeit.Ys_sub p ht
    have e1 := hrel t
    rw [hU₀Y t htY, mul_zero, zero_add, hεt, hXv, cls hF hm ht, hp, mul_one] at e1
    have hμ : (ι (E11Quadrik.sTu S p))⁻¹ ≠ 0 :=
      inv_ne_zero ((map_ne_zero _).2 (E11RangDrei.sTu_ne_of_mem hs ht))
    exact (mul_eq_zero.1 e1).resolve_left (mul_ne_zero he₀0 hμ)
  -- the vanishing of `z` and `π z` on a class, from a representation `z = L(ã) g`
  have hrep : ∀ (L : Fin 3 → F) (g : V), g ∈ Hᴱ → ∀ (z : V) (ψ : Fin 11 → F),
      ∑ j, ψ j • qVec M j = z → (∀ t, z t = (L ⬝ᵥ fun i => ã i t) * g t) → ∀ p : Fin 7,
      ((L ⬝ᵥ pt p = 0 ∧ XF ⬝ᵥ pt p = 1) ∨ (L = XF ∧ XF ⬝ᵥ pt p = 0)) →
      ∀ t ∈ E11Festigkeit.Ys M S p, z t = 0 ∧ ∑ j, ψ j * pVec M j t = 0 := by
    intro L g hg z ψ hψ hzg p hcase t ht
    have htY := E11Festigkeit.Ys_sub p ht
    obtain ⟨d, e', lam, hde, hlam⟩ := huniq g hg
    set g' : S8.f0N M := ⟨g, by rw [hf0N]; exact hg⟩
    have hzsum : ∑ j, ψ j • qVec M j = ∑ i, (L ᵥ* (Pᴿ)⁻¹) i • (aVec M i * (g' : V)) := by
      rw [hψ]
      funext t'
      rw [hzg t', ← dot_aT hF hm L t']
      simp [dotProduct, Finset.sum_apply, Finset.sum_mul, mul_assoc, g']
    have hpit := congrFun (pi_comb hs g' _ ψ hzsum) t
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Pi.add_apply] at hpit
    rcases hcase with ⟨hL, hXp⟩ | ⟨rfl, hXp⟩
    · have hf0 := hfA p hXp t ht
      obtain ⟨e1, e2⟩ := pi_par hs g' hde htY (hU₀Y t htY) hf0
      have hLt : (L ⬝ᵥ fun i => ã i t) = 0 := by rw [cls hF hm ht, hL, mul_zero]
      refine ⟨by rw [hzg, hLt, zero_mul], ?_⟩
      rw [hpit, e1, e2]
      have := dot_aT hF hm L t
      rw [hLt] at this
      have ha0 := congrFun h0a t
      simp only [Pi.one_apply] at ha0
      simp only [dotProduct, Fin.sum_univ_three, ha0] at this
      linear_combination R328.piN M g' t * this
    · have hXt : (XF ⬝ᵥ fun i => ã i t) = 0 := by rw [cls hF hm ht, hXp, mul_zero]
      refine ⟨by rw [hzg, hXt, zero_mul], ?_⟩
      have := pi_perp hs g' hde hlam htY (hU₀Y t htY) (by rw [hxdef, dot_aT hF hm]; exact hXt)
      rw [hpit]
      exact this
  have hJmem : ∀ (L : Fin 3 → F) {g : V}, g ∈ Hᴱ →
      (fun t => (L ⬝ᵥ fun i => ã i t) * g t) ∈ Jspace M := fun L g hg => by
    rw [← hJeq]; exact frame_mul_mem hF hm hg L
  have hH₁₂ : H₁ + H₂ ∈ Hᴱ := add_mem hH₁ hH₂
  have hval : ∀ p : Fin 7, ∀ r : Fin 7, pt r ⬝ᵥ pt p = 0 ∨ pt r ⬝ᵥ pt p = 1 := fun p r =>
    bin01 h2F r p
  -- the three carriers
  obtain ⟨zJ, hzJ⟩ : ∃ v : V, ∀ t, v t = Xv t * H₁ t := ⟨_, fun _ => rfl⟩
  obtain ⟨zB, hzB⟩ : ∃ v : V, ∀ t, v t = (Xv t + Yv t) * H₁ t := ⟨_, fun _ => rfl⟩
  obtain ⟨zC, hzC⟩ : ∃ v : V, ∀ t, v t = (Xv t + Yv t) * H₂ t := ⟨_, fun _ => rfl⟩
  have hzJJ : zJ ∈ Jspace M := by
    convert hJmem XF hH₁ using 1; funext t; rw [hzJ, hXv]
  have hzBJ : zB ∈ Jspace M := by
    convert hJmem (XF + YF) hH₁ using 1; funext t; rw [hzB, hZv]
  have hzCJ : zC ∈ Jspace M := by
    convert hJmem (XF + YF) hH₂ using 1; funext t; rw [hzC, hZv]
  obtain ⟨ψJ, hψJ⟩ := (mem_Jspace M).1 hzJJ
  obtain ⟨ψB, hψB⟩ := (mem_Jspace M).1 hzBJ
  obtain ⟨ψC, hψC⟩ := (mem_Jspace M).1 hzCJ
  have hzJ0 : zJ ≠ 0 := fun h0 => hH₁0 (lf_ann' hF hm hs hH₁ hX0 fun t => by
    rw [← hXv, ← hzJ, h0, Pi.zero_apply])
  have hzB0 : zB ≠ 0 := fun h0 => hH₁0 (lf_ann' hF hm hs hH₁ hXY0 fun t => by
    rw [hZv, ← hzB, h0, Pi.zero_apply])
  have hzC0 : zC ≠ 0 := fun h0 => hH₂0 (lf_ann' hF hm hs hH₂ hXY0 fun t => by
    rw [hZv, ← hzC, h0, Pi.zero_apply])
  -- `λ_J`: classes with `X ≠ Y`, multiplier `X + Y`
  obtain ⟨lJ, κJ, hlJb, hκJ, hRJ⟩ := bin_functional h2 hF hβ he hm hs hP hk hu
    (fun p => XF ⬝ᵥ pt p ≠ YF ⬝ᵥ pt p) hXY0
    (fun p hp => by
      push Not at hp
      rw [add_dotProduct, hp, ← two_mul, h2F, zero_mul])
    hψJ hzJ0 fun p hp t ht => by
      rcases hval p q' with hx | hx <;> rcases hval p y with hy' | hy'
      · exact absurd (hx.trans hy'.symm) hp
      · exact hrep XF H₁ hH₁ zJ ψJ hψJ (fun t => by rw [hzJ, hXv]) p (Or.inr ⟨rfl, hx⟩) t ht
      · exact hrep YF H₂ hH₂ zJ ψJ hψJ (fun t => by rw [hzJ, hsp, hYv]) p (Or.inl ⟨hy', hx⟩) t ht
      · exact absurd (hx.trans hy'.symm) hp
  -- `λ_B`: classes with `X ≠ 0`, multiplier `X`
  obtain ⟨lB, κB, hlBb, hκB, hRB⟩ := bin_functional h2 hF hβ he hm hs hP hk hu
    (fun p => XF ⬝ᵥ pt p = 1) hX0
    (fun p hp => (hval p q').resolve_right hp)
    hψB hzB0 fun p hp t ht => by
      rcases hval p y with hy' | hy'
      · exact hrep YF (H₁ + H₂) hH₁₂ zB ψB hψB (fun t => by
          rw [hzB, Pi.add_apply, ← hYv]; linear_combination hsp t)
          p (Or.inl ⟨hy', hp⟩) t ht
      · exact hrep (XF + YF) H₁ hH₁ zB ψB hψB (fun t => by rw [hzB, hZv]) p
          (Or.inl ⟨by rw [add_dotProduct, hp, hy', one_add_one_eq_two, h2F], hp⟩) t ht
  -- `λ_C`: classes with `Y ≠ 0`, multiplier `Y`
  obtain ⟨lC, κC, hlCb, hκC, hRC⟩ := bin_functional h2 hF hβ he hm hs hP hk hu
    (fun p => YF ⬝ᵥ pt p = 1) hY0
    (fun p hp => (hval p y).resolve_right hp)
    hψC hzC0 fun p hp t ht => by
      rcases hval p q' with hx | hx
      · exact hrep XF (H₁ + H₂) hH₁₂ zC ψC hψC (fun t => by
          rw [hzC, Pi.add_apply, ← hXv]; linear_combination -(hsp t)) p (Or.inr ⟨rfl, hx⟩) t ht
      · exact hrep (XF + YF) H₂ hH₂ zC ψC hψC (fun t => by rw [hzC, hZv]) p
          (Or.inl ⟨by rw [add_dotProduct, hx, hp, one_add_one_eq_two, h2F], hx⟩) t ht
  -- independence of `λ_J, λ_B, λ_C`
  have hli3 : LinearIndependent k ![lJ, lB, lC] := by
    rw [Fintype.linearIndependent_iff]
    intro g hg
    have hj : ∀ j, g 0 * lJ j + g 1 * lB j + g 2 * lC j = 0 := by
      intro j
      have := congrFun hg j
      simpa [Fin.sum_univ_three] using this
    have hsum : ∀ t, ι (g 0) * κJ * zJ t + ι (g 1) * κB * zB t + ι (g 2) * κC * zC t = 0 := by
      intro t
      have key : ∑ j, ι (g 0 * lJ j + g 1 * lB j + g 2 * lC j) * qVec M j t =
          ι (g 0) * (∑ j, ι (lJ j) * qVec M j t) + ι (g 1) * (∑ j, ι (lB j) * qVec M j t) +
            ι (g 2) * (∑ j, ι (lC j) * qVec M j t) := by
        simp only [map_add, map_mul, add_mul, Finset.sum_add_distrib, Finset.mul_sum, mul_assoc]
      rw [hRJ, hRB, hRC] at key
      simp only [hj, map_zero, zero_mul, Finset.sum_const_zero] at key
      linear_combination -key
    have hpt : ∀ t ∈ Yset M, ι (g 0) * κJ * zJ t = 0 ∧ ι (g 1) * κB * zB t = 0 ∧
        ι (g 2) * κC * zC t = 0 := by
      intro t ht
      obtain ⟨-, p1, p2, p3⟩ := hc4 t ht
      rw [← hzJ, ← hzB] at p1
      rw [← hzJ, ← hzC] at p2
      rw [← hzB, ← hzC] at p3
      exact E11Schluss.split_three p1 p2 p3 (hsum t)
    have hvan : ∀ {z : V}, z ∈ Jspace M → z ≠ 0 → ∀ {cst : F},
        (∀ t ∈ Yset M, cst * z t = 0) → cst = 0 := by
      intro z hz hz0 cst hc0
      by_contra hcst
      apply hz0
      refine E11Elf.eq_zero_of_onY hm hs hP hz ?_
      funext t
      rw [onSet_apply]
      split_ifs with htY
      · exact (mul_eq_zero.1 (hc0 t htY)).resolve_left hcst
      · rfl
    have hι : ∀ x : k, ι x = 0 → x = 0 := fun x hx =>
      (map_eq_zero_iff _ (algebraMap k F).injective).1 hx
    have a0 := hvan hzJJ hzJ0 fun t ht => (hpt t ht).1
    have b0 := hvan hzBJ hzB0 fun t ht => (hpt t ht).2.1
    have d0 := hvan hzCJ hzC0 fun t ht => (hpt t ht).2.2
    intro i
    fin_cases i
    · exact hι _ ((mul_eq_zero.1 a0).resolve_right hκJ)
    · exact hι _ ((mul_eq_zero.1 b0).resolve_right hκB)
    · exact hι _ ((mul_eq_zero.1 d0).resolve_right hκC)
  -- the outer forms over `k`
  set nk₁ : Fin 3 → k := fun i => φk (b₂ q' i) with hnk₁
  set nk₂ : Fin 3 → k := fun i => φk (b₂ y i) with hnk₂
  have hXk : XF = fun i => ι (nk₁ i) := by
    rw [hXF, E11RangEins.bpt_map h2F q']
    funext i
    exact (E11Schluss.phi_comm h2 _).symm
  have hYk : YF = fun i => ι (nk₂ i) := by
    rw [hYF, E11RangEins.bpt_map h2F y]
    funext i
    exact (E11Schluss.phi_comm h2 _).symm
  have hιinj : ∀ v : Fin 3 → k, (fun i => ι (v i)) = 0 → v = 0 := fun v hv => funext fun i =>
    (map_eq_zero_iff _ (algebraMap k F).injective).1 (congrFun hv i)
  have hn₁0 : nk₁ ≠ 0 := fun h0 => hX0 (by rw [hXk, h0]; funext i; simp)
  have hn₂0 : nk₂ ≠ 0 := fun h0 => hY0 (by rw [hYk, h0]; funext i; simp)
  have hn12 : nk₁ + nk₂ ≠ 0 := fun h0 => hXY0 (by
    rw [hXk, hYk]; funext i
    have := congrFun h0 i
    simp only [Pi.add_apply, Pi.zero_apply] at this ⊢
    rw [← map_add, this, map_zero])
  have ht := E11Schluss.dot_targets h2 hF.2.2.2 hβ hS hT hc he (fun a => E11Schluss.phi_bin h2 _)
    (fun a => E11Schluss.phi_bin h2 _) hn₁0 hn₂0 hn12 hlJb hlBb hlCb hli3
  have eX : ∀ t, E11EndtestZwei.lfK (T 0 0) (T 1 0) (T 0 1) (T 1 1)
      (lab (E11Schluss.Lv c nk₁ t 0) (E11Schluss.Lv c nk₁ t 1)) = E11Rahmen.ell c S T t * Xv t :=
    fun t => by
      have hℓ := E11Rahmen.ell_ne hF hm t
      rw [hXv, ← lf_dot, hXk, E11Schluss.lab_form h2 hc (fun a => E11Schluss.phi_bin h2 _) t]
      field_simp
      rfl
  have eY : ∀ t, E11EndtestZwei.lfK (T 0 0) (T 1 0) (T 0 1) (T 1 1)
      (lab (E11Schluss.Lv c nk₂ t 0) (E11Schluss.Lv c nk₂ t 1)) = E11Rahmen.ell c S T t * Yv t :=
    fun t => by
      have hℓ := E11Rahmen.ell_ne hF hm t
      rw [hYv, ← lf_dot, hYk, E11Schluss.lab_form h2 hc (fun a => E11Schluss.phi_bin h2 _) t]
      field_simp
      rfl
  have eR : ∀ (l : Fin 11 → k) (κ : F) (z : V), (∀ j, l j * l j = l j) →
      (∀ t, ∑ j, ι (l j) * qVec M j t = κ * z t) → ∀ t,
      E11EndtestZwei.lfK (T 0 0) (T 1 0) (T 0 1) (T 1 1)
        (lab (E11Schluss.Rv e l t 1) (E11Schluss.Rv e l t 0)) = ι T.det * (κ * z t) := by
    intro l κ z hl hR t
    rw [← hR t, E11Anschluss.carrier_label h2 hT hβ he hm hl t, ← mul_assoc,
      mul_inv_cancel₀ hD, one_mul]
    rfl
  have exor : ∀ x y : ℕ, x < 4 → y < 4 →
      E11EndtestZwei.lfK (T 0 0) (T 1 0) (T 0 1) (T 1 1) (x ^^^ y) =
        E11EndtestZwei.lfK (T 0 0) (T 1 0) (T 0 1) (T 1 1) x +
          E11EndtestZwei.lfK (T 0 0) (T 1 0) (T 0 1) (T 1 1) y := by
    intro x y hx hy
    simp only [E11EndtestZwei.lfK]
    rw [E11EndtestZwei.lf_xor h2 _ _ _ _ hx hy, map_add]
  have hdet : T 0 0 * T 1 1 - T 1 0 * T 0 1 ≠ 0 := by
    rw [Matrix.det_fin_two] at hT
    intro h0; apply hT; linear_combination h0
  refine E11EndtestZwei.sec2_core h2 (T 0 0) (T 1 0) (T 0 1) (T 1 1) hdet
    (fun t => lab (E11Schluss.Lv c nk₁ t 0) (E11Schluss.Lv c nk₁ t 1))
    (fun t => lab (E11Schluss.Lv c nk₂ t 0) (E11Schluss.Lv c nk₂ t 1))
    (fun t => lab (E11Schluss.Rv e lJ t 1) (E11Schluss.Rv e lJ t 0))
    (fun t => lab (E11Schluss.Rv e lB t 1) (E11Schluss.Rv e lB t 0))
    (fun t => lab (E11Schluss.Rv e lC t 1) (E11Schluss.Rv e lC t 0))
    (fun _ => lab_lt _ _) (fun _ => lab_lt _ _) (fun _ => lab_lt _ _) (fun _ => lab_lt _ _)
    (fun _ => lab_lt _ _) (div_ne_zero hκJ hκB) (div_ne_zero hκJ hκC) ?_ ?_ ht
  · intro t
    rw [exor _ _ (lab_lt _ _) (lab_lt _ _), eX, eY, eR lJ κJ zJ hlJb hRJ t,
      eR lB κB zB hlBb hRB t, hzJ, hzB]
    field_simp
  · intro t
    rw [exor _ _ (lab_lt _ _) (lab_lt _ _), eX, eY, eR lJ κJ zJ hlJb hRJ t,
      eR lC κC zC hlCb hRC t, hzJ, hzC, hsp]
    field_simp

end Close

/-! ## `R_F₂(⟨3,2,11⟩) ≥ 55` -/

section Statement

/-- **No `u = 1` in `E₁₁` with `k_H = 11`** for a frame with binary left and right factors
(`BinaryFrameAB`), over any field of characteristic two. -/
theorem u_ne_one_AB {k : Type u} [Field k] (h2 : (2 : k) = 0)
    {alg : BilinearAlgorithm k 3 2 11 54} {M : BilinearAlgorithm (RatFunc k) 3 2 11 54}
    (hb : Slope.Binary.BinaryFrameAB alg) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank (RatFunc k)
      (MovingFrame.mulP1 (aVec M) (MovingFrame.Hsp (aVec M) (Jspace M))) = 11) :
    Slope.Brent.uDim M ≠ 1 := by
  obtain ⟨c, S, T, ν, e, hc, hS, hT, hα, he, hβ⟩ := hb
  exact fun hu => u_one_false h2 ⟨hc, hS, hT, hα⟩ hβ he hm hs hP hk hu

/-- **The case `u = 1` of `E₁₁` over `F₂`** (`E11UEins.NoE11U1`). -/
theorem noE11U1 : E11UEins.NoE11U1 := by
  intro alg M hb hm hs _ hP hk _ hu
  exact u_ne_one_AB E11Rahmen.two_eq_zero_ratFunc_zmod_two hb hm hs hP hk hu

/-- **`55 ≤ R_F₂(⟨3,2,11⟩)`.** -/
theorem eleven_rank : 55 ≤ tensorRank (ZMod 2) 3 2 11 :=
  E11UEins.eleven_rank_of_noU1 noE11U1

end Statement

end YangBounds.E11DotSchluss
