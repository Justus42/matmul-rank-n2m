module

public import YangBounds.SlopeQuotientKappa

@[expose] public section

/-! # Quadratic return and RET0 (Lean package 23)

Prose source: `erkundung/char2-allgemein/chatgpt-diagonalkern-2.md` (RET) §1.1, §3.1, §3.2.
Frame: the moving frame `Moves alg M` over `F = k(z)` from packages 21 and 22, with
`𝒟₀ = D0`, `𝒬₀ = Q0V`, `E₀ = E0V`, `H = f₀(N)`, `W = V0`, `ℳ = Mw`, `α = alphaE`.
The fixed index of RET §3.1 is `i = 1`; we write `a = a₁`, `c = c₁`.

* Goal 0, the matching with the certificate `weighted_Z63_two`:
  `cost_v`: the condition `a f ∈ W` costs at most `v M = dim H − dim W` on any subspace of `W`;
  `cost_qY`: the condition `u_B(j(F(f)))|_Y = 0` costs at most `qY M` on any subspace of `W`.
* Goal 1, RET (15) to (17) as additive rank statements: `ret15`, `ret16`, `ret17`.
* Goal 2, RET (18): `ret_mem_D0` (`F(f) ∈ 𝒟₀`), `w_ret` (`w(F(f)) = c²f`),
  `c_sq_mul_eq_zero` (`c²` is injective on `H`), `ret18` (`dim Mᵢ⁰ ≤ r_w`).
* Goal 3, RET (19) and RET0: `ret19`, `ret0`; with `alphaE_le_v` also `ret0_v`.

All of it in characteristic two except the rank statements that do not need it. -/

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open scoped BigOperators

universe u

section Return

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r} {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N
local notation "J" => S4BedingterAusschluss.Jspace

/-! ## Basic facts on `E₀`, `W` and `H` -/

theorem E0V_le_H : E0V M ≤ H M := by
  rintro _ ⟨h, -, rfl⟩
  exact h.2

theorem V0_le_H : V0 M ≤ H M := famV0_V0_le_f0N M

theorem E0V_le_Q0V : E0V M ≤ Q0V M := le_sup_left.trans le_sup_left

/-- `a x ∈ H` for `x ∈ W` (`W = V0`). -/
theorem a_mul_mem_H_of_mem_V0 {x : V} (hx : x ∈ V0 M) : aVec M 1 * x ∈ H M :=
  hx.1.2

/-- `α + dim(E₀ ∩ W) = N₀`. -/
theorem alphaE_add : alphaE M + finrank F ↥(E0V M ⊓ V0 M) = finrank F ↥(E0V M) := by
  have h : finrank F ↥(E0V M ⊓ V0 M) ≤ finrank F ↥(E0V M) := Submodule.finrank_mono inf_le_left
  unfold alphaE
  omega

/-- `α ≤ v`: the codimension of `E₀ ∩ W` in `E₀` is at most that of `W` in `H`. -/
theorem alphaE_le_v : (alphaE M : ℤ) ≤ v M := by
  have h1 := Submodule.finrank_sup_add_finrank_inf_eq (E0V M) (V0 M)
  have h2 : finrank F ↥(E0V M ⊔ V0 M) ≤ finrank F ↥(H M) :=
    Submodule.finrank_mono (sup_le E0V_le_H V0_le_H)
  have h3 := alphaE_add (M := M)
  simp only [v, n, s]
  omega

/-! ## Goal 0: the costs `v` and `q_Y` -/

/-- `{x ∈ P : a x ∈ W}`. -/
def retW (P : Submodule F V) : Submodule F V :=
  P ⊓ (V0 M).comap (LinearMap.mulLeft F (aVec M 1))

/-- Goal 0, the cost `v`: on a subspace `P ⊆ W`, the condition `a x ∈ W` has codimension at
most `dim H − dim W`. -/
theorem cost_v_nat (P : Submodule F V) (hP : P ≤ V0 M) :
    finrank F ↥P ≤ finrank F ↥(retW (M := M) P) + (finrank F ↥(H M) - finrank F ↥(V0 M)) := by
  set φ := (V0 M).mkQ ∘ₗ LinearMap.mulLeft F (aVec M 1)
  have h := YangN3Teil3.finrank_map_add_finrank_inf_ker φ P
  have hker : P ⊓ LinearMap.ker φ = retW (M := M) P := by
    simp only [retW, φ, LinearMap.ker_comp, Submodule.ker_mkQ]
  have hmap : P.map φ ≤ (H M).map (V0 M).mkQ := by
    rintro _ ⟨x, hx, rfl⟩
    exact ⟨_, a_mul_mem_H_of_mem_V0 (hP hx), rfl⟩
  have h2 := Submodule.finrank_mono hmap
  have h3 := YangN3Teil3.finrank_map_mkQ_add (H M) (V0 M) V0_le_H
  rw [hker] at h
  omega

/-- Goal 0, the cost `v` with the certificate's `v M`. -/
theorem cost_v (P : Submodule F V) (hP : P ≤ V0 M) :
    (finrank F ↥P : ℤ) ≤ finrank F ↥(retW (M := M) P) + v M := by
  have h := cost_v_nat (M := M) P hP
  have h3 := Submodule.finrank_mono (V0_le_H (M := M))
  simp only [v, n, s]
  omega

variable (M) in
/-- `j(F(x)) = (a²x, a x, 0)`. -/
def jRet (x : V) : Fin 3 → V := ![aVec M 1 * aVec M 1 * x, aVec M 1 * x, 0]

theorem jRet_mem_J30 (hs : Scaled M) (hTwo : (2 : F) = 0) {x : V} (hx : x ∈ V0 M) :
    jRet M x ∈ J30 M := by
  rw [mem_J30]
  refine ⟨fun i => ?_, ?_⟩
  · fin_cases i
    · exact a_sq_mul_mem_J hs 1 (by decide) hx
    · exact a_mul_H_mem_J M hs 1 ⟨x, hx.1.1⟩
    · exact (J M).zero_mem
  · funext t
    simp only [jRet, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.vecHead, Matrix.vecTail, Function.comp_apply, Fin.succ_zero_eq_one, Pi.add_apply,
      Pi.mul_apply, Pi.zero_apply, mul_zero, add_zero]
    linear_combination (aVec M 1 t * aVec M 1 t * x t) * hTwo

variable (M) in
/-- `x ↦ j(F(x))` as a linear map `W → J³₀`. -/
def retJ (hs : Scaled M) (hTwo : (2 : F) = 0) : V0 M →ₗ[F] J30 M where
  toFun x := ⟨jRet M x, jRet_mem_J30 hs hTwo x.2⟩
  map_add' x y := by
    apply Subtype.ext
    funext i t
    fin_cases i <;> simp [jRet, mul_add]
  map_smul' c x := by
    apply Subtype.ext
    funext i t
    fin_cases i <;> simp [jRet]

variable (M) in
/-- `x ↦ u_B(j(F(x)))|_Y` on `W`. -/
def retY (hs : Scaled M) (hTwo : (2 : F) = 0) : V0 M →ₗ[F] V :=
  (onSet (Yset M)).comp ((brentU M).comp (retJ M hs hTwo))

theorem retY_apply (hs : Scaled M) (hTwo : (2 : F) = 0) (x : V0 M) :
    retY M hs hTwo x = onSet (Yset M) (brentU M ⟨jRet M x, jRet_mem_J30 hs hTwo x.2⟩) := rfl

/-- `{x ∈ P : u_B(j(F(x)))|_Y = 0}` for `P ⊆ W`. -/
def retKer (hs : Scaled M) (hTwo : (2 : F) = 0) (P : Submodule F V) : Submodule F V :=
  ((P.comap (V0 M).subtype) ⊓ LinearMap.ker (retY M hs hTwo)).map (V0 M).subtype

theorem mem_retKer {hs : Scaled M} {hTwo : (2 : F) = 0} {P : Submodule F V} {x : V} :
    x ∈ retKer hs hTwo P ↔ x ∈ P ∧ ∃ hx : x ∈ V0 M, retY M hs hTwo ⟨x, hx⟩ = 0 := by
  constructor
  · rintro ⟨y, hy, rfl⟩
    exact ⟨(Submodule.mem_inf.mp hy).1, y.2, (Submodule.mem_inf.mp hy).2⟩
  · rintro ⟨hxP, hx, hY⟩
    exact ⟨⟨x, hx⟩, Submodule.mem_inf.mpr ⟨hxP, hY⟩, rfl⟩

theorem retKer_le (hs : Scaled M) (hTwo : (2 : F) = 0) (P : Submodule F V) :
    retKer hs hTwo P ≤ P := fun _ hx => (mem_retKer.mp hx).1

/-- Goal 0, the cost `q_Y`: on a subspace `P ⊆ W`, the condition `u_B(j(F(x)))|_Y = 0` has
codimension at most `qY M`, since the map factors through `J³₀` and `u_B|_Y`. -/
theorem cost_qY (hs : Scaled M) (hTwo : (2 : F) = 0) (P : Submodule F V) (hP : P ≤ V0 M) :
    finrank F ↥P ≤ finrank F ↥(retKer hs hTwo P) + qY M := by
  set P' := P.comap (V0 M).subtype
  have hP' : finrank F ↥P' = finrank F ↥P :=
    (Submodule.comapSubtypeEquivOfLe hP).finrank_eq
  have hK : finrank F ↥(retKer hs hTwo P) = finrank F ↥(P' ⊓ LinearMap.ker (retY M hs hTwo)) :=
    Submodule.finrank_map_subtype_eq _ _
  have h := YangN3Teil3.finrank_map_add_finrank_inf_ker (retY M hs hTwo) P'
  have hmap : P'.map (retY M hs hTwo) ≤ LinearMap.range ((onSet (Yset M)).comp (brentU M)) := by
    rintro _ ⟨x, -, rfl⟩
    exact ⟨retJ M hs hTwo x, rfl⟩
  have h2 := Submodule.finrank_mono hmap
  unfold qY
  omega

/-! ## Goal 1: RET (15) to (17) -/

variable (M) in
/-- `(fᵢ) ↦ Σ aᵢ² fᵢ` on `E₀³`. -/
def diagEvalE0 : (Fin 3 → E0V M) →ₗ[F] V :=
  (E0V M).subtype.comp (LinearMap.proj 0) +
    (LinearMap.mulLeft F (aVec M 1 * aVec M 1)).comp ((E0V M).subtype.comp (LinearMap.proj 1)) +
    (LinearMap.mulLeft F (aVec M 2 * aVec M 2)).comp ((E0V M).subtype.comp (LinearMap.proj 2))

theorem diagEvalE0_apply (g : Fin 3 → E0V M) :
    diagEvalE0 M g = (g 0 : V) + aVec M 1 * aVec M 1 * (g 1 : V) +
      aVec M 2 * aVec M 2 * (g 2 : V) := rfl

theorem Q0V_le_range_diagEvalE0 : Q0V M ≤ LinearMap.range (diagEvalE0 M) := by
  refine sup_le (sup_le ?_ ?_) ?_
  · intro x hx
    exact ⟨![⟨x, hx⟩, 0, 0], by simp [diagEvalE0_apply]⟩
  · rintro _ ⟨x, hx, rfl⟩
    exact ⟨![0, ⟨x, hx⟩, 0], by simp [diagEvalE0_apply, mul_assoc]⟩
  · rintro _ ⟨x, hx, rfl⟩
    exact ⟨![0, 0, ⟨x, hx⟩], by simp [diagEvalE0_apply, mul_assoc]⟩

variable (M) in
/-- `𝒟₀ → E₀³`, the components. -/
def D0toE0 : D0 M →ₗ[F] (Fin 3 → E0V M) :=
  LinearMap.pi fun i => LinearMap.codRestrict (E0V M)
    ((H M).subtype.comp ((LinearMap.proj i).comp (D0 M).subtype))
    (fun f => mem_E0V_of_mem_E0 ((mem_D0.mp f.2).2 i))

/-- Goal 1, RET (15): `dim 𝒬₀ + k ≤ 3 N₀`, with `k = dim 𝒟₀`, `N₀ = dim E₀`. -/
theorem ret15 :
    finrank F ↥(Q0V M) + finrank F ↥(D0 M) ≤ 3 * finrank F ↥(E0V M) := by
  have hrn := LinearMap.finrank_range_add_finrank_ker (diagEvalE0 M)
  have hpi : finrank F (Fin 3 → E0V M) = 3 * finrank F ↥(E0V M) := by
    rw [Module.finrank_pi_fintype]
    simp
  have h1 := Submodule.finrank_mono (Q0V_le_range_diagEvalE0 (M := M))
  have hker : ∀ f : D0 M, D0toE0 M f ∈ LinearMap.ker (diagEvalE0 M) := by
    intro f
    rw [LinearMap.mem_ker, diagEvalE0_apply]
    have h := ((mem_DE).mp (DEprime_le_DE (mem_D0.mp f.2).1)).1
    rw [diagEval_apply] at h
    exact h
  have hinj : Function.Injective ((D0toE0 M).codRestrict _ hker) := by
    intro f g hfg
    apply Subtype.ext
    funext i
    apply Subtype.ext
    exact congrArg (fun x : LinearMap.ker (diagEvalE0 M) => ((x : Fin 3 → E0V M) i : V)) hfg
  have h2 := LinearMap.finrank_le_finrank_of_injective hinj
  omega

/-- Goal 1, RET (16): `dim(𝒬₀ ∩ H) + r_w ≤ dim 𝒬₀ + r_H`, and `E₀ ⊆ 𝒬₀ ∩ H`.
Characteristic two (for `ℳ ⊆ 𝒬₀`). -/
theorem ret16 (hm : Moves alg M) (hTwo : (2 : F) = 0) :
    finrank F ↥(Q0V M ⊓ H M) + finrank F ↥(Mw M) ≤
      finrank F ↥(Q0V M) + finrank F ↥(Mw M ⊓ H M) := by
  have hMQ := Mw_le_Q0V hm hTwo
  have h := Submodule.finrank_sup_add_finrank_inf_eq (Q0V M ⊓ H M) (Mw M)
  have hinf : Q0V M ⊓ H M ⊓ Mw M = Mw M ⊓ H M := by
    apply le_antisymm
    · exact le_inf inf_le_right (inf_le_left.trans inf_le_right)
    · exact le_inf (le_inf (inf_le_left.trans hMQ) inf_le_right) inf_le_left
  have hsup := Submodule.finrank_mono (sup_le (inf_le_left : Q0V M ⊓ H M ≤ Q0V M) hMQ)
  rw [hinf] at h
  omega

theorem E0V_le_Q0V_inf_H : E0V M ≤ Q0V M ⊓ H M := le_inf E0V_le_Q0V E0V_le_H

/-- `Fᵢ = {f ∈ E₀ ∩ W : a f ∈ W}` (RET §3.1, `i = 1`). -/
def Fret : Submodule F V := retW (M := M) (E0V M ⊓ V0 M)

/-- `Mᵢ = {f ∈ Fᵢ : a² f ∈ E₀}`. -/
def Mret : Submodule F V := Fret (M := M) ⊓ (E0V M).comap (LinearMap.mulLeft F (aVec M 1 * aVec M 1))

theorem Fret_le_V0 : Fret (M := M) ≤ V0 M := inf_le_left.trans inf_le_right

theorem Mret_le_V0 : Mret (M := M) ≤ V0 M := inf_le_left.trans Fret_le_V0

/-- Goal 1, RET (17), first step: `dim Fᵢ + N₀ ≤ dim Mᵢ + dim(𝒬₀ ∩ H)`, i.e.
`dim Fᵢ − dim Mᵢ ≤ dim((𝒬₀ ∩ H)/E₀)`. -/
theorem ret17_rank :
    finrank F ↥(Fret (M := M)) + finrank F ↥(E0V M) ≤
      finrank F ↥(Mret (M := M)) + finrank F ↥(Q0V M ⊓ H M) := by
  set φ := (E0V M).mkQ ∘ₗ LinearMap.mulLeft F (aVec M 1 * aVec M 1)
  have h := YangN3Teil3.finrank_map_add_finrank_inf_ker φ (Fret (M := M))
  have hker : Fret (M := M) ⊓ LinearMap.ker φ = Mret (M := M) := by
    simp only [Mret, φ, LinearMap.ker_comp, Submodule.ker_mkQ]
  have hmap : (Fret (M := M)).map φ ≤ (Q0V M ⊓ H M).map (E0V M).mkQ := by
    rintro _ ⟨x, hx, rfl⟩
    refine ⟨aVec M 1 * aVec M 1 * x, Submodule.mem_inf.mpr ⟨?_, ?_⟩, rfl⟩
    · exact Submodule.mem_sup_left (Submodule.mem_sup_right
        ⟨x, (Submodule.mem_inf.mp (Submodule.mem_inf.mp hx).1).1, rfl⟩)
    · have h1 : aVec M 1 * x ∈ V0 M := (Submodule.mem_inf.mp hx).2
      have h2 := a_mul_mem_H_of_mem_V0 h1
      rwa [← mul_assoc] at h2
  have h2 := Submodule.finrank_mono hmap
  have h3 := YangN3Teil3.finrank_map_mkQ_add (Q0V M ⊓ H M) (E0V M) E0V_le_Q0V_inf_H
  rw [hker] at h
  omega

/-- Goal 0 applied: `dim(E₀ ∩ W) ≤ dim Fᵢ + v`, i.e. `dim Fᵢ ≥ N₀ − α − v`. -/
theorem Fret_cost : (finrank F ↥(E0V M ⊓ V0 M) : ℤ) ≤ finrank F ↥(Fret (M := M)) + v M :=
  cost_v _ inf_le_right

/-- Goal 1, RET (17): `k − N₀ − α − v + r_w − r_H ≤ dim Mᵢ`, as an integer inequality.
Characteristic two. -/
theorem ret17 (hm : Moves alg M) (hTwo : (2 : F) = 0) :
    (finrank F ↥(D0 M) : ℤ) - finrank F ↥(E0V M) - alphaE M - v M + finrank F ↥(Mw M) -
      finrank F ↥(Mw M ⊓ H M) ≤ finrank F ↥(Mret (M := M)) := by
  have h15 := ret15 (M := M)
  have h16 := ret16 hm hTwo
  have h17 := ret17_rank (M := M)
  have hF := Fret_cost (M := M)
  have hα := alphaE_add (M := M)
  omega

/-! ## Goal 2: RET (18) -/

/-- RET (3) for `𝒟₀` on `Ω`: `w(f) = Σ bⱼ² fⱼ`. Characteristic two. -/
theorem w_omega (hm : Moves alg M) (hTwo : (2 : F) = 0) {f : Fin 3 → H M} (hf : f ∈ D0 M)
    (hj : jDiag M f ∈ J30 M) {t : Fin r} (ht : t ∈ Om M) :
    brentQ M ⟨_, hj⟩ t = bVec M 0 t * bVec M 0 t * (f 0 : V) t +
      bVec M 1 t * bVec M 1 t * (f 1 : V) t + bVec M 2 t * bVec M 2 t * (f 2 : V) t := by
  obtain ⟨ξ, hξ⟩ := exists_inputs hm f
  have hE0V : ∀ i, Q alg (ξ i) ∈ E0V M :=
    fun i => hξ i ▸ mem_E0V_of_mem_E0 ((mem_D0.mp hf).2 i)
  have hDW := D_mul_w_omega hm hTwo hf hξ ht
  rw [w_formula hm hTwo hf hξ hj]
  simp only [Pi.add_apply, Pi.mul_apply]
  have hD := D_ne_zero hm t
  have hb0 := b_mul_D hm 0 t
  have hb1 := b_mul_D hm 1 t
  have hb2 := b_mul_D hm 2 t
  have hf0 : (f 0 : V) t = -((Acoeff alg 0 t + z k * Bcoeff alg 0 t) * phiOm alg (ξ 0) t) := by
    rw [hξ 0]; exact input_of_mem_E0V hm (hE0V 0) ht
  have hf1 : (f 1 : V) t = -((Acoeff alg 0 t + z k * Bcoeff alg 0 t) * phiOm alg (ξ 1) t) := by
    rw [hξ 1]; exact input_of_mem_E0V hm (hE0V 1) ht
  have hf2 : (f 2 : V) t = -((Acoeff alg 0 t + z k * Bcoeff alg 0 t) * phiOm alg (ξ 2) t) := by
    rw [hξ 2]; exact input_of_mem_E0V hm (hE0V 2) ht
  rw [hf0, hf1, hf2]
  set D := Acoeff alg 0 t + z k * Bcoeff alg 0 t
  apply mul_left_cancel₀ hD
  linear_combination hDW -
    (Bcoeff alg 0 t + bVec M 0 t * D) * phiOm alg (ξ 0) t * hb0 -
    (Bcoeff alg 1 t + bVec M 1 t * D) * phiOm alg (ξ 1) t * hb1 -
    (Bcoeff alg 2 t + bVec M 2 t * D) * phiOm alg (ξ 2) t * hb2 +
    (D * D * (bVec M 0 t * bVec M 0 t * phiOm alg (ξ 0) t +
      bVec M 1 t * bVec M 1 t * phiOm alg (ξ 1) t +
      bVec M 2 t * bVec M 2 t * phiOm alg (ξ 2) t)) * hTwo

/-- RET (3) for `𝒟₀` on `Y`: `w(f) = 0`. Characteristic two. -/
theorem w_Y (hm : Moves alg M) (hTwo : (2 : F) = 0) {f : Fin 3 → H M} (hf : f ∈ D0 M)
    (hj : jDiag M f ∈ J30 M) {t : Fin r} (ht : t ∈ Yset M) : brentQ M ⟨_, hj⟩ t = 0 := by
  obtain ⟨ξ, hξ⟩ := exists_inputs hm f
  rw [w_formula hm hTwo hf hξ hj]
  obtain ⟨hP, hR⟩ := D0_Y_eqs hm hf hξ 2 ht
  simp only [Pi.add_apply, Pi.mul_apply, Q_apply_raw]
  linear_combination hR - z k * hP

/-- The return triple `F(f) = (a²f, f, 0)`, from `g = a²f` and `f` in `H`. -/
def retTriple (g h : H M) : Fin 3 → H M := ![g, h, 0]

theorem jDiag_retTriple {g h : H M} (hgh : (g : V) = aVec M 1 * aVec M 1 * (h : V)) :
    jDiag M (retTriple g h) = jRet M (h : V) := by
  funext i
  fin_cases i <;> simp [jDiag, retTriple, jRet, hgh]

/-- Goal 2, RET §3.2: `F(f) ∈ 𝒟₀` for `f ∈ E₀ ∩ W` with `a²f ∈ E₀` and
`u_B(j(F(f)))|_Y = 0`. Characteristic two. -/
theorem ret_mem_D0 (hm : Moves alg M) (hTwo : (2 : F) = 0) {g h : H M} (hg : g ∈ E0 M)
    (hh : h ∈ E0 M) (hgh : (g : V) = aVec M 1 * aVec M 1 * (h : V)) (hW : (h : V) ∈ V0 M)
    (hY : retY M (scaled_of_moves hm) hTwo ⟨h, hW⟩ = 0) : retTriple g h ∈ D0 M := by
  have hs := scaled_of_moves hm
  have hE : ∀ i, retTriple g h i ∈ E0 M := by
    intro i
    fin_cases i
    · exact hg
    · exact hh
    · exact (E0 M).zero_mem
  have hdiag : diagEval M (retTriple g h) = 0 := by
    rw [diagEval_apply]
    funext t
    simp only [retTriple, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.vecHead, Matrix.vecTail, Function.comp_apply, Fin.succ_zero_eq_one, Pi.add_apply,
      Pi.mul_apply, Pi.zero_apply, ZeroMemClass.coe_zero, mul_zero, add_zero, hgh]
    linear_combination (aVec M 1 t * aVec M 1 t * (h : V) t) * hTwo
  have hDE : retTriple g h ∈ DE M := (mem_DE).mpr ⟨hdiag, fun i => (hE i).1.1⟩
  have hu1 : uOnH M (direction 0) (retTriple g h 1) = 0 := (hE 1).1.2
  have hu2 : uOnH M (direction 1) (retTriple g h 2) = 0 := (hE 2).2
  have hj : jDiag M (retTriple g h) ∈ J30 M :=
    (jDiag_retTriple hgh) ▸ jRet_mem_J30 hs hTwo hW
  have hsub : (⟨jDiag M (retTriple g h), hj⟩ : J30 M) = ⟨jRet M (h : V), jRet_mem_J30 hs hTwo hW⟩ :=
    Subtype.ext (jDiag_retTriple hgh)
  have hYp : onSet (Yset M) (brentU M ⟨_, hj⟩) = 0 := by
    rw [hsub]
    exact hY
  exact mem_D0.mpr ⟨(mem_DEprime).mpr ⟨hDE, hu1, hu2, hj,
    brentU_jDiag_eq_zero hs hTwo hDE hu1 hu2 hj hYp⟩, hE⟩

/-- Goal 2, RET (18): `w(F(f)) = c² f`, with `c = c₁ = b₁ − a₁ b₀`. Characteristic two. -/
theorem w_ret (hm : Moves alg M) (hTwo : (2 : F) = 0) {g h : H M}
    (hgh : (g : V) = aVec M 1 * aVec M 1 * (h : V)) (hD : retTriple g h ∈ D0 M) :
    wD0 M ⟨_, hD⟩ = cVec M 1 * cVec M 1 * (h : V) := by
  rw [wD0_apply]
  funext t
  by_cases ht : t ∈ Om M
  · rw [w_omega hm hTwo hD _ ht]
    simp only [retTriple, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.vecHead, Matrix.vecTail, Function.comp_apply, Fin.succ_zero_eq_one,
      ZeroMemClass.coe_zero, Pi.zero_apply, mul_zero, add_zero, hgh, Pi.mul_apply, cVec,
      Pi.sub_apply]
    linear_combination (aVec M 1 t * bVec M 0 t * bVec M 1 t * (h : V) t) * hTwo
  · have hY := mem_Y_of_not_mem_Om hm ht
    rw [w_Y hm hTwo hD _ hY]
    simp [c_eq_zero_of_mem_Y hm hY 1]

/-- Goal 2: multiplication by `c²` is injective on `H` (pointwise `c²h = 0 ⇒ ch = 0`). -/
theorem c_sq_mul_eq_zero (hs : Scaled M) {h : V} (hh : h ∈ H M)
    (hc : cVec M 1 * cVec M 1 * h = 0) : h = 0 := by
  refine c_mul_eq_zero M hs 0 hh ?_
  show cVec M 1 * h = 0
  funext t
  have h1 := congrFun hc t
  simp only [Pi.mul_apply, Pi.zero_apply] at h1 ⊢
  rcases mul_eq_zero.mp h1 with h2 | h2
  · rw [mul_self_eq_zero.mp h2, zero_mul]
  · rw [h2, mul_zero]

/-- `Mᵢ⁰ = {f ∈ Mᵢ : u_B(j(F(f)))|_Y = 0}`. -/
def Mret0 (hs : Scaled M) (hTwo : (2 : F) = 0) : Submodule F V := retKer hs hTwo (Mret (M := M))

/-- Goal 0 applied: `dim Mᵢ ≤ dim Mᵢ⁰ + q_Y`. -/
theorem Mret0_cost (hs : Scaled M) (hTwo : (2 : F) = 0) :
    finrank F ↥(Mret (M := M)) ≤ finrank F ↥(Mret0 hs hTwo) + qY M :=
  cost_qY hs hTwo _ Mret_le_V0

/-- Goal 2, RET (18): `dim Mᵢ⁰ ≤ r_w`. Characteristic two. -/
theorem ret18 (hm : Moves alg M) (hTwo : (2 : F) = 0) :
    finrank F ↥(Mret0 (scaled_of_moves hm) hTwo) ≤ finrank F ↥(Mw M) := by
  have hs := scaled_of_moves hm
  set φ := LinearMap.mulLeft F (cVec M 1 * cVec M 1)
  have h := YangN3Teil3.finrank_map_add_finrank_inf_ker φ (Mret0 hs hTwo)
  have hle : (Mret0 hs hTwo).map φ ≤ Mw M := by
    rintro _ ⟨x, hx, rfl⟩
    obtain ⟨hxM, hxW, hY⟩ := mem_retKer.mp hx
    obtain ⟨hxF, hxE⟩ := Submodule.mem_inf.mp hxM
    have hxE0 : x ∈ E0V M :=
      (Submodule.mem_inf.mp (Submodule.mem_inf.mp hxF).1).1
    obtain ⟨h, hh, rfl⟩ := hxE0
    obtain ⟨g, hg, hgh⟩ := (Submodule.mem_comap.mp hxE)
    have hgh' : (g : V) = aVec M 1 * aVec M 1 * (h : V) := hgh
    have hD := ret_mem_D0 hm hTwo hg hh hgh' hxW hY
    exact ⟨⟨_, hD⟩, w_ret hm hTwo hgh' hD⟩
  have hbot : Mret0 hs hTwo ⊓ LinearMap.ker φ = ⊥ := by
    rw [eq_bot_iff]
    intro x hx
    obtain ⟨hx1, hx2⟩ := Submodule.mem_inf.mp hx
    obtain ⟨-, hxW, -⟩ := mem_retKer.mp hx1
    rw [Submodule.mem_bot]
    exact c_sq_mul_eq_zero hs (V0_le_H hxW) (LinearMap.mem_ker.mp hx2)
  rw [hbot, finrank_bot] at h
  have h2 := Submodule.finrank_mono hle
  omega

/-! ## Goal 3: RET (19) and RET0 -/

/-- Goal 3, RET (19): `k ≤ N₀ + α + v + q_Y + r_H`. Characteristic two. -/
theorem ret19 (hm : Moves alg M) (hTwo : (2 : F) = 0) :
    (finrank F ↥(D0 M) : ℤ) ≤ finrank F ↥(E0V M) + alphaE M + v M + qY M +
      finrank F ↥(Mw M ⊓ H M) := by
  have h17 := ret17 hm hTwo
  have hc := Mret0_cost (M := M) (scaled_of_moves hm) hTwo
  have h18 := ret18 hm hTwo
  omega

/-- Goal 3, RET0: `dim 𝒟₀ ≤ N₀ + 3α + v + q_Y`, with `N₀ = dim E₀`, `α = alphaE M`, and the
certificate's `v M` and `qY M`. Characteristic two. -/
theorem ret0 (hm : Moves alg M) (hTwo : (2 : F) = 0) :
    (finrank F ↥(D0 M) : ℤ) ≤ finrank F ↥(E0V M) + 3 * alphaE M + v M + qY M := by
  have h19 := ret19 hm hTwo
  have hH2 := H2_of_moves hm hTwo
  omega

/-- RET0 with `α ≤ v`: `dim 𝒟₀ ≤ N₀ + 4v + q_Y`. Characteristic two. -/
theorem ret0_v (hm : Moves alg M) (hTwo : (2 : F) = 0) :
    (finrank F ↥(D0 M) : ℤ) ≤ finrank F ↥(E0V M) + 4 * v M + qY M := by
  have h := ret0 hm hTwo
  have hα := alphaE_le_v (M := M)
  omega

end Return

#print axioms alphaE_add
#print axioms alphaE_le_v
#print axioms cost_v_nat
#print axioms cost_v
#print axioms jRet_mem_J30
#print axioms cost_qY
#print axioms ret15
#print axioms ret16
#print axioms ret17_rank
#print axioms Fret_cost
#print axioms ret17
#print axioms w_omega
#print axioms w_Y
#print axioms ret_mem_D0
#print axioms w_ret
#print axioms c_sq_mul_eq_zero
#print axioms Mret0_cost
#print axioms ret18
#print axioms ret19
#print axioms ret0
#print axioms ret0_v

end YangBounds.Slope.Brent
