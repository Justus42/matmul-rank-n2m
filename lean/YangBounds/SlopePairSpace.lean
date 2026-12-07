module

public import YangBounds.SlopeKappa

@[expose] public section

/-! # The linear cut (N1) and the slope 1647/340 over every field

Prose source: `erkundung/steigung-150-31/quadratisch/chatgpt-ecke-deltaA-vier.md`, §1, §5.1–§5.5.

* `DS = 𝒟_S = 𝒟 ∩ (S × K′)`, `dS = D_S`, `Mcal = 𝓜 = δ(𝒟_S)` with `δ = Gmap`, and
  `aS = a″_S = dim {f ∈ S : b₀ f ∈ K′}`; `dim 𝓜 + a″_S = D_S` (`finrank_Mcal_add_aS`).
* The mixed Koszul syzygy `(0, a₂h, -a₁h)` and the identity (10)/(14) (`mixed_identity`).
* The lifting costs (13), the lift (17)/(18) and the count (19): (N0)
  `2s + B + R + 2a″_S ≤ 3D_S + u_S + 3ν` (`N0_moving`).
* Caps: `D_S ≤ u + d + q`, `u + u_S + ν ≤ D_S`, `u ≤ u_S + g`, `q ≤ g + d`.
* (N1) with `d` in place of `d_Ω`: `2s + B + 3R ≤ 3g + 4u_S + 3d + 3q + 3ν` (`N1_moving`).
* (N2) `15m + 28v + 131e + 53h* + 13R ≤ 68x` and `1647 m ≤ 340 r`.

The second direction is the coordinate direction `direction 1`; the good direction `l` has
`l 0 = 1`. No statement uses an assumption on the characteristic. -/

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open R328 (Dsp Gmap cLam lVec Usp)
open scoped BigOperators

universe u

/-! ### Algebraic identities in a fixed frame -/

section Fixed

variable {K : Type u} [Field K] {m r : ℕ}
variable (M : BilinearAlgorithm K 3 2 m r)

local notation "V" => (Fin r → K)
local notation "H" => S8.f0N

/-- The second directional error on `H`. -/
def wOnH (l : Fin 2 → K) : H M →ₗ[K] V :=
  (directionalW M l).comp (Submodule.inclusion (f0N_le_HLambda M l))

theorem directionalOnH_apply (l : Fin 2 → K) (h : H M) :
    directionalOnH M l h = (uOnH M l h, wOnH M l h) := rfl

theorem mem_H_parts (h : H M) :
    (h : V) ∈ S4BedingterAusschluss.Jspace M ∧ aVec M 1 * (h : V) ∈ S4BedingterAusschluss.Jspace M ∧
      aVec M 2 * (h : V) ∈ S4BedingterAusschluss.Jspace M := by
  have h2 := h.2
  simp only [S8.f0N, Submodule.mem_inf, Submodule.mem_comap, LinearMap.mulLeft_apply] at h2
  exact ⟨h2.1.1, h2.1.2, h2.2⟩

/-- `π(a₁h)`. -/
def piA1 (h : H M) : V := piJ M ⟨aVec M 1 * (h : V), (mem_H_parts M h).2.1⟩

/-- `π(a₂h)`. -/
def piA2 (h : H M) : V := piJ M ⟨aVec M 2 * (h : V), (mem_H_parts M h).2.2⟩

theorem piNl_eq (l : Fin 2 → K) (h : H M) :
    R328.piNl M l h = l 0 • piA1 M h + l 1 • piA2 M h := by
  rw [R328.piNl_apply, piA1, piA2, ← map_smul, ← map_smul, ← map_add]
  apply congrArg (piJ M)
  apply Subtype.ext
  funext t
  simp only [lVec, Submodule.coe_add, Submodule.coe_smul, Pi.mul_apply, Pi.add_apply,
    Pi.smul_apply, smul_eq_mul]
  ring

theorem uOnH_eq (l : Fin 2 → K) (h : H M) :
    uOnH M l h = (l 0 • piA1 M h + l 1 • piA2 M h) - lVec M l * R328.piN M h +
      cLam M l * (h : V) := by
  rw [uOnH_formula', piNl_eq]

theorem wOnH_eq (l : Fin 2 → K) (h : H M) :
    wOnH M l h = bVec M 0 * (l 0 • piA1 M h + l 1 • piA2 M h) -
      (lVec M l * bVec M 0 + cLam M l) * R328.piN M h := by
  have he := congrArg (fun f : H M →ₗ[K] V × V => (f h).2) (directionalF_restrict M l)
  change wOnH M l h = (R328.Fl M l h).2 at he
  rw [he, R328.Fl_snd, piNl_eq]

/-- The mixed Koszul syzygy `(0, a₂h, -a₁h)` of §5.2. -/
def mixSyz (h : H M) : J30 M :=
  ⟨![0, aVec M 2 * (h : V), -(aVec M 1 * (h : V))], (mem_J30 M).2 ⟨by
    intro i
    fin_cases i
    · exact (S4BedingterAusschluss.Jspace M).zero_mem
    · exact (mem_H_parts M h).2.2
    · exact (S4BedingterAusschluss.Jspace M).neg_mem (mem_H_parts M h).2.1, by
    change 0 + aVec M 1 * (aVec M 2 * (h : V)) + aVec M 2 * -(aVec M 1 * (h : V)) = 0
    ring⟩⟩

theorem piSyzygy_mix (h : H M) :
    piSyzygy M 0 (mixSyz M h) = 0 ∧ piSyzygy M 1 (mixSyz M h) = piA2 M h ∧
      piSyzygy M 2 (mixSyz M h) = -piA1 M h := by
  refine ⟨?_, rfl, ?_⟩
  · change piJ M ⟨0, _⟩ = 0
    exact map_zero (piJ M)
  · change piJ M ⟨-(aVec M 1 * (h : V)), _⟩ = -piJ M ⟨aVec M 1 * (h : V), _⟩
    rw [← map_neg]
    rfl

theorem brentU_mix (hs : Scaled M) (h : H M) :
    brentU M (mixSyz M h) = aVec M 1 * piA2 M h - aVec M 2 * piA1 M h -
      (bVec M 1 * (aVec M 2 * (h : V)) - bVec M 2 * (aVec M 1 * (h : V))) := by
  obtain ⟨h0, h1, h2⟩ := piSyzygy_mix M h
  rw [brentU_apply, Fin.sum_univ_three, Theta_apply, Fin.sum_univ_three, h0, h1, h2]
  change _ - (bVec M 0 * 0 + bVec M 1 * (aVec M 2 * (h : V)) +
    bVec M 2 * -(aVec M 1 * (h : V))) = _
  rw [decomp_aVec_zero M hs]
  ring

theorem brentQ_mix (h : H M) :
    brentQ M (mixSyz M h) = bVec M 1 * piA2 M h - bVec M 2 * piA1 M h := by
  obtain ⟨h0, h1, h2⟩ := piSyzygy_mix M h
  rw [brentQ_apply, Fin.sum_univ_three, h0, h1, h2]
  ring

/-- (10), first line: `m(h) = a_λ u₂(h) - a₂ u_λ(h)` for `λ = (1, λ₂)`. -/
theorem brentU_mix_eq (hs : Scaled M) (l : Fin 2 → K) (hl : l 0 = 1) (h : H M) :
    brentU M (mixSyz M h) =
      lVec M l * uOnH M (direction 1) h - aVec M 2 * uOnH M l h := by
  rw [brentU_mix M hs, uOnH_eq, uOnH_eq]
  funext t
  simp only [lVec, cLam, cVec, direction, hl, Pi.add_apply, Pi.sub_apply, Pi.mul_apply,
    Pi.smul_apply, smul_eq_mul, Matrix.cons_val_one, Matrix.cons_val_zero]
  ring

/-- (11)/(14) without division and without restriction to `Ω`:
`c₂ u_λ = c_λ u₂ + δ(m, w) - b₀ m - a₂ w_λ + a_λ w₂`, with `(m, w)` the Brent pair of the
mixed syzygy and `λ = (1, λ₂)`. -/
theorem mixed_identity (hs : Scaled M) (l : Fin 2 → K) (hl : l 0 = 1) (h : H M) :
    cVec M 2 * uOnH M l h =
      cLam M l * uOnH M (direction 1) h +
        Gmap M (brentU M (mixSyz M h), brentQ M (mixSyz M h)) -
        bVec M 0 * brentU M (mixSyz M h) - aVec M 2 * wOnH M l h +
        lVec M l * wOnH M (direction 1) h := by
  rw [R328.Gmap_apply, brentU_mix M hs, brentQ_mix, uOnH_eq, uOnH_eq, wOnH_eq, wOnH_eq]
  funext t
  simp only [lVec, cLam, cVec, direction, hl, Pi.add_apply, Pi.sub_apply, Pi.mul_apply,
    Pi.smul_apply, smul_eq_mul, Matrix.cons_val_one, Matrix.cons_val_zero]
  ring

end Fixed

/-! ### The pair space `𝒟_S` and its numbers (§5.1) -/

section PairSpace

variable {K : Type u} [Field K] {m r : ℕ}
variable (M : BilinearAlgorithm K 3 2 m r)

local notation "V" => (Fin r → K)
local notation "H" => S8.f0N

/-- (6): `𝒟_S = 𝒟 ∩ (S × K′)`, the pairs `(f, w) ∈ K′²` with `w_Y = b₀ f_Y` and `f ∈ S`. -/
def DS : Submodule K (V × V) := Dsp M ⊓ (subP1 M (S4BedingterAusschluss.Jspace M)).prod ⊤

/-- `D_S = dim 𝒟_S`. -/
def dS : ℕ := finrank K (DS M)

/-- `𝓜 = δ(𝒟_S)` with `δ(f, w) = b₀ f - w` (`Gmap`). -/
def Mcal : Submodule K V := (DS M).map (Gmap M)

/-- `a″_S = dim {f ∈ S : b₀ f ∈ K′}`. -/
def aS : ℕ := finrank K ↥(subP1 M (S4BedingterAusschluss.Jspace M) ⊓
  (Kprime M).comap (LinearMap.mulLeft K (bVec M 0)))

/-- `U_S = S ∩ U`. -/
def USp : Submodule K V := subP1 M (S4BedingterAusschluss.Jspace M) ⊓ Usp M

/-- `u_S = dim U_S`. -/
def uS : ℕ := finrank K (USp M)

/-- `u = dim U`, `U = K′ ∩ K^Ω`. -/
def uU : ℕ := finrank K (Usp M)

/-- `q = dim P(K^Ω)`. -/
def qOm : ℕ := finrank K ((KOn (Om M)).map (P M))

/-- `X = 𝓜 + a_λ𝓜 + c_λU_S` of (16). -/
abbrev Xcal (l : Fin 2 → K) : Submodule K V :=
  Mcal M ⊔ (Mcal M).map (LinearMap.mulLeft K (lVec M l)) ⊔
    (USp M).map (LinearMap.mulLeft K (cLam M l))

theorem mem_DS {p : V × V} :
    p ∈ DS M ↔ p ∈ Dsp M ∧ p.1 ∈ subP1 M (S4BedingterAusschluss.Jspace M) := by
  simp only [DS, Submodule.mem_inf, Submodule.mem_prod, Submodule.mem_top, and_true]

theorem mem_Dsp' {p : V × V} :
    p ∈ Dsp M ↔ (p.1 ∈ Kprime M ∧ p.2 ∈ Kprime M) ∧
      onSet (Yset M) (bVec M 0 * p.1 - p.2) = 0 := Iff.rfl

theorem onSet_Y_eq_zero_of_KOn {w : V} (hw : w ∈ KOn (Om M)) : onSet (Yset M) w = 0 := by
  funext t
  rw [onSet_apply]
  split_ifs with ht
  · apply mem_KOn.mp hw t
    intro hO
    have h1 := satzG_mem_Yset.mp ht
    have h2 := satzG_mem_Om.mp hO
    omega
  · rfl

theorem mul_mem_KOn (a : V) {w : V} (hw : w ∈ KOn (Om M)) : a * w ∈ KOn (Om M) :=
  mem_KOn.mpr fun t ht => by simp [Pi.mul_apply, mem_KOn.mp hw t ht]

/-- The kernel of `δ` on `𝒟_S` is `{(f, b₀f) : f ∈ S, b₀f ∈ K′}`. -/
theorem DS_inf_ker_eq (hs : Scaled M) :
    DS M ⊓ LinearMap.ker (Gmap M) =
      (subP1 M (S4BedingterAusschluss.Jspace M) ⊓
        (Kprime M).comap (LinearMap.mulLeft K (bVec M 0))).map
          (LinearMap.id.prod (LinearMap.mulLeft K (bVec M 0))) := by
  have hSK := (syzygy_dimension M hs).1
  apply le_antisymm
  · rintro ⟨f, w⟩ ⟨hD, hG⟩
    obtain ⟨⟨⟨-, hw⟩, -⟩, hfS⟩ := (mem_DS M).1 hD
    have hw' : w = bVec M 0 * f := by
      have h0 : bVec M 0 * f - w = 0 := hG
      exact (sub_eq_zero.mp h0).symm
    subst hw'
    exact ⟨f, ⟨hfS, hw⟩, rfl⟩
  · rintro _ ⟨f, ⟨hfS, hb⟩, rfl⟩
    refine ⟨(mem_DS M).2 ⟨⟨⟨hSK hfS, hb⟩, ?_⟩, hfS⟩, ?_⟩
    · change onSet (Yset M) (bVec M 0 * f - bVec M 0 * f) = 0
      rw [sub_self, map_zero]
    · change bVec M 0 * f - bVec M 0 * f = 0
      exact sub_self _

theorem finrank_DS_inf_ker (hs : Scaled M) :
    finrank K ↥(DS M ⊓ LinearMap.ker (Gmap M)) = aS M := by
  have hinj : Function.Injective
      (LinearMap.id.prod (LinearMap.mulLeft K (bVec M 0)) : V →ₗ[K] V × V) :=
    fun x y hxy => congrArg Prod.fst hxy
  rw [DS_inf_ker_eq M hs, ← (Submodule.equivMapOfInjective _ hinj _).finrank_eq]
  rfl

/-- (7), first part: `dim 𝓜 = D_S - a″_S`. -/
theorem finrank_Mcal_add_aS (hs : Scaled M) : finrank K (Mcal M) + aS M = dS M := by
  have h := YangN3Teil3.finrank_map_add_finrank_inf_ker (Gmap M) (DS M)
  rw [finrank_DS_inf_ker M hs] at h
  exact h

/-- `δ(u_λ(h), w_λ(h)) = c_λ ψ(h)` on `H`. -/
theorem Gmap_pair (hs : Scaled M) (l : Fin 2 → K) (h : H M) :
    Gmap M (uOnH M l h, wOnH M l h) = cLam M l * psi M h := by
  have hG := (directional_d2 M hs l (Submodule.inclusion (f0N_le_HLambda M l) h)).2
  change Gmap M (uOnH M l h, wOnH M l h) =
    cLam M l * (R328.piN M h + bVec M 0 * (h : V)) at hG
  rw [hG]
  change _ = cLam M l * onSet (Om M) (R328.piN M h + bVec M 0 * (h : V))
  rw [cLam_mul_onSet_Om M hs]

theorem pair_mem_DS (hs : Scaled M) (l : Fin 2 → K) (h : H M)
    (hS : uOnH M l h ∈ subP1 M (S4BedingterAusschluss.Jspace M)) :
    (uOnH M l h, wOnH M l h) ∈ DS M :=
  (mem_DS M).2 ⟨(directional_d2 M hs l (Submodule.inclusion (f0N_le_HLambda M l) h)).1, hS⟩

/-- Cap: `D_S ≤ u + d + q`. The map `P∘δ` sends `𝒟_S` into `P(K^Ω)`; on its kernel the first
component lies in `S ∩ L₀` (dimension `d`) and the second is fixed up to `U`. -/
theorem dS_le (hs : Scaled M) : (dS M : ℤ) ≤ uU M + d M + qOm M := by
  have e1 := YangN3Teil3.finrank_map_add_finrank_inf_ker ((P M).comp (Gmap M)) (DS M)
  have e2 := YangN3Teil3.finrank_map_add_finrank_inf_ker (LinearMap.fst K V V)
    (DS M ⊓ LinearMap.ker ((P M).comp (Gmap M)))
  have h1 : (DS M).map ((P M).comp (Gmap M)) ≤ (KOn (Om M)).map (P M) := by
    rintro _ ⟨p, hp, rfl⟩
    have hY : onSet (Yset M) (Gmap M p) = 0 := ((mem_DS M).1 hp).1.2
    exact ⟨Gmap M p, (onSet_Om_of_Y_zero M hs hY).1, rfl⟩
  have h2 : (DS M ⊓ LinearMap.ker ((P M).comp (Gmap M))).map (LinearMap.fst K V V) ≤
      subP1 M (S4BedingterAusschluss.Jspace M) ⊓ L0 M := by
    rintro _ ⟨p, ⟨hp, hφ⟩, rfl⟩
    obtain ⟨⟨⟨hf, hw⟩, -⟩, hfS⟩ := (mem_DS M).1 hp
    have hP : bVec M 0 * p.1 - p.2 ∈ Kpp M := (Submodule.Quotient.mk_eq_zero (Kpp M)).1 hφ
    refine ⟨hfS, hf, ?_⟩
    have h3 := (Kpp M).add_mem hP (decomp_Kprime_le_Kpp M hw)
    rwa [sub_add_cancel] at h3
  have h3 : DS M ⊓ LinearMap.ker ((P M).comp (Gmap M)) ⊓ LinearMap.ker (LinearMap.fst K V V) ≤
      (Usp M).map (LinearMap.inr K V V) := by
    rintro ⟨f, w⟩ ⟨⟨hp, -⟩, hf0⟩
    have hf0' : f = 0 := hf0
    subst hf0'
    obtain ⟨⟨⟨-, hw⟩, hY⟩, -⟩ := (mem_DS M).1 hp
    have hY' : onSet (Yset M) w = 0 := by
      have h4 : onSet (Yset M) (bVec M 0 * 0 - w) = 0 := hY
      rwa [mul_zero, zero_sub, map_neg, neg_eq_zero] at h4
    exact ⟨w, ⟨hw, (onSet_Om_of_Y_zero M hs hY').1⟩, rfl⟩
  have k1 := Submodule.finrank_mono h1
  have k2 := Submodule.finrank_mono h2
  have k3 := Submodule.finrank_mono h3
  have k4 := Submodule.finrank_map_le (LinearMap.inr K V V) (Usp M)
  have hd : (finrank K ↥(subP1 M (S4BedingterAusschluss.Jspace M) ⊓ L0 M) : ℤ) = d M :=
    finrank_S_inf_L0 M hs
  unfold dS uU qOm
  omega

/-- `u ≤ u_S + g`: `U_S = S ∩ U` and `S` has codimension `g` in `K′`. -/
theorem uU_le (hs : Scaled M) : (uU M : ℤ) ≤ uS M + g M := by
  have hSK := (syzygy_dimension M hs).1
  have e := Submodule.finrank_sup_add_finrank_inf_eq
    (subP1 M (S4BedingterAusschluss.Jspace M)) (Usp M)
  have hle : subP1 M (S4BedingterAusschluss.Jspace M) ⊔ Usp M ≤ Kprime M :=
    sup_le hSK inf_le_left
  have k := Submodule.finrank_mono hle
  unfold uU uS USp g
  omega

end PairSpace

/-! ### (N0) in the moving frame (§5.2, §5.3) -/

section Moving

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r} {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N

/-- Input (i): in the moving frame every directional first error lies in `S`. -/
theorem directionalU_mem_S (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F)
    (h : HLambda M l) : directionalU M l h ∈ subP1 M (S4BedingterAusschluss.Jspace M) := by
  have hf := congrArg Prod.fst (directional_factor M hs l h)
  change directionalU M l h = -brentU M (directionSyzygy M l h) at hf
  rw [hf]
  exact (subP1 M _).neg_mem (moving_brent_range hm (LinearMap.mem_range_self _ _))

theorem uOnH_mem_S (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) (h : H M) :
    uOnH M l h ∈ subP1 M (S4BedingterAusschluss.Jspace M) :=
  directionalU_mem_S hm hs l _

theorem uOnH_mem_USp (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) (h : H M)
    (hY : onSet (Yset M) (uOnH M l h) = 0) : uOnH M l h ∈ USp M :=
  ⟨uOnH_mem_S hm hs l h, uOnH_mem_Kprime M hs l h, (onSet_Om_of_Y_zero M hs hY).1⟩

/-- (7): `c_λ ψ(H) ⊆ 𝓜` for every direction. -/
theorem cLam_psi_mem (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) (h : H M) :
    cLam M l * psi M h ∈ Mcal M := by
  rw [← Gmap_pair M hs]
  exact ⟨_, pair_mem_DS M hs l h (uOnH_mem_S hm hs l h), rfl⟩

/-- (7): `a″_S ≥ R`, since `(u_λ(e), w_λ(e)) ∈ ker δ` for `e ∈ E`. -/
theorem rE_le_aS (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) : rE M l ≤ aS M := by
  have hle : LinearMap.range (uOnHE M l) ≤
      (DS M ⊓ LinearMap.ker (Gmap M)).map (LinearMap.fst F V V) := by
    rintro _ ⟨e, rfl⟩
    refine ⟨(uOnH M l e, wOnH M l e), ⟨pair_mem_DS M hs l e (uOnH_mem_S hm hs l e), ?_⟩, rfl⟩
    change Gmap M (uOnH M l e, wOnH M l e) = 0
    rw [Gmap_pair M hs]
    have he : psi M (e : H M) = 0 := e.2
    rw [he, mul_zero]
  have k1 := Submodule.finrank_mono hle
  have k2 := Submodule.finrank_map_le (LinearMap.fst F V V) (DS M ⊓ LinearMap.ker (Gmap M))
  have k3 := finrank_DS_inf_ker M hs
  unfold rE
  omega

/-- Cap: `u + u_S + ν ≤ D_S`. The kernel of `(f, w) ↦ f` contains `0 × U`, the kernel of the
following restriction to `Y` contains `U_S`, and its image contains the `Y`-error. -/
theorem le_dS (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) :
    uU M + uS M + nu M l ≤ dS M := by
  have e1 := YangN3Teil3.finrank_map_add_finrank_inf_ker (LinearMap.fst F V V) (DS M)
  have e2 := YangN3Teil3.finrank_map_add_finrank_inf_ker (onSet (Yset M))
    ((DS M).map (LinearMap.fst F V V))
  have h1 : (Usp M).map (LinearMap.inr F V V) ≤ DS M ⊓ LinearMap.ker (LinearMap.fst F V V) := by
    rintro _ ⟨w, hw, rfl⟩
    refine ⟨(mem_DS M).2 ⟨⟨⟨(Kprime M).zero_mem, hw.1⟩, ?_⟩, (subP1 M _).zero_mem⟩, rfl⟩
    change onSet (Yset M) (bVec M 0 * 0 - w) = 0
    rw [mul_zero, zero_sub, map_neg, onSet_Y_eq_zero_of_KOn M hw.2, neg_zero]
  have h2 : USp M ≤ (DS M).map (LinearMap.fst F V V) ⊓ LinearMap.ker (onSet (Yset M)) := by
    intro f hf
    refine ⟨⟨(f, 0), (mem_DS M).2 ⟨⟨⟨hf.2.1, (Kprime M).zero_mem⟩, ?_⟩, hf.1⟩, rfl⟩, ?_⟩
    · change onSet (Yset M) (bVec M 0 * f - 0) = 0
      rw [sub_zero]
      exact onSet_Y_eq_zero_of_KOn M (mul_mem_KOn M _ hf.2.2)
    · exact onSet_Y_eq_zero_of_KOn M hf.2.2
  have h3 : LinearMap.range ((onSet (Yset M)).comp (directionalU M l)) ≤
      ((DS M).map (LinearMap.fst F V V)).map (onSet (Yset M)) := by
    rintro _ ⟨h, rfl⟩
    exact ⟨directionalU M l h, ⟨directionalF M l h,
      (mem_DS M).2 ⟨(directional_d2 M hs l h).1, directionalU_mem_S hm hs l h⟩, rfl⟩, rfl⟩
  have hinr : finrank F ((Usp M).map (LinearMap.inr F V V)) = uU M :=
    (Submodule.equivMapOfInjective _ LinearMap.inr_injective _).finrank_eq.symm
  have k1 := Submodule.finrank_mono h1
  have k2 := Submodule.finrank_mono h2
  have k3 := Submodule.finrank_mono h3
  unfold nu dS uS
  omega

/-- (17): on `W` with `u_λ(h)|_Y = 0`, `c_ν c_λ h - c_ν u_λ(h) ∈ 𝓜 + a_λ𝓜` for every `ν`. -/
theorem lift_mem (hm : Moves alg M) (hs : Scaled M) (l ν : Fin 2 → F) (h : H M)
    (hv : (h : V) ∈ V0 M) (hY : onSet (Yset M) (uOnH M l h) = 0) :
    cLam M ν * (cLam M l * (h : V)) - cLam M ν * uOnH M l h ∈
      Mcal M ⊔ (Mcal M).map (LinearMap.mulLeft F (lVec M l)) := by
  have hl := psi_liftH_eq M hs l h hv
  rw [(onSet_Om_of_Y_zero M hs hY).2] at hl
  have e : cLam M ν * (cLam M l * (h : V)) - cLam M ν * uOnH M l h =
      lVec M l * (cLam M ν * psi M h) - cLam M ν * psi M (liftH M l h hv) := by
    rw [hl]
    ring
  rw [e]
  exact Submodule.sub_mem _ (Submodule.mem_sup_right ⟨_, cLam_psi_mem hm hs ν h, rfl⟩)
    (Submodule.mem_sup_left (cLam_psi_mem hm hs ν _))

/-- (15): for `h ∈ H` with `w_λ(h) = 0`, `u_λ(h)|_Y = 0` and `u₂(h)|_Y = 0`,
`c₂ u_λ(h) ∈ 𝓜 + a_λ𝓜 + c_λU_S`. -/
theorem c2_mem_Xcal (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) (hl : l 0 = 1)
    (h : H M) (hw : wOnH M l h = 0) (hYl : onSet (Yset M) (uOnH M l h) = 0)
    (hY2 : onSet (Yset M) (uOnH M (direction 1) h) = 0) :
    cVec M 2 * uOnH M l h ∈ Xcal M l := by
  rw [mixed_identity M hs l hl h, hw, mul_zero, sub_zero]
  have hmS : brentU M (mixSyz M h) ∈ subP1 M (S4BedingterAusschluss.Jspace M) :=
    moving_brent_range hm (LinearMap.mem_range_self _ _)
  have hpair := brent_pair_mem M hs (mixSyz M h)
  have t1 : cLam M l * uOnH M (direction 1) h ∈ Xcal M l :=
    Submodule.mem_sup_right ⟨_, uOnH_mem_USp hm hs _ h hY2, rfl⟩
  have t2 : Gmap M (brentU M (mixSyz M h), brentQ M (mixSyz M h)) ∈ Xcal M l :=
    Submodule.mem_sup_left (Submodule.mem_sup_left ⟨_, (mem_DS M).2 ⟨hpair, hmS⟩, rfl⟩)
  have t3 : bVec M 0 * brentU M (mixSyz M h) ∈ Xcal M l := by
    refine Submodule.mem_sup_left (Submodule.mem_sup_left
      ⟨(brentU M (mixSyz M h), 0), (mem_DS M).2 ⟨⟨⟨((mem_Dsp' M).1 hpair).1.1,
        (Kprime M).zero_mem⟩, ?_⟩, hmS⟩, ?_⟩)
    · change onSet (Yset M) (bVec M 0 * brentU M (mixSyz M h) - 0) = 0
      rw [sub_zero, brentU_mix_eq M hs l hl h, onSet_mul_left', map_sub, onSet_mul_left',
        onSet_mul_left', hYl, hY2, mul_zero, mul_zero, sub_zero, mul_zero]
    · rw [R328.Gmap_apply, sub_zero]
  have t4 : lVec M l * wOnH M (direction 1) h ∈ Xcal M l := by
    obtain ⟨⟨⟨-, hwK⟩, hYp⟩, -⟩ :=
      (mem_DS M).1 (pair_mem_DS M hs (direction 1) h (uOnH_mem_S hm hs _ h))
    have hwY : onSet (Yset M) (wOnH M (direction 1) h) = 0 := by
      have h0 : onSet (Yset M) (bVec M 0 * uOnH M (direction 1) h - wOnH M (direction 1) h) =
        0 := hYp
      rwa [map_sub, onSet_mul_left', hY2, mul_zero, zero_sub, neg_eq_zero] at h0
    have hmem : Gmap M (0, wOnH M (direction 1) h) ∈ Mcal M := by
      refine ⟨(0, wOnH M (direction 1) h),
        (mem_DS M).2 ⟨⟨⟨(Kprime M).zero_mem, hwK⟩, ?_⟩, (subP1 M _).zero_mem⟩, rfl⟩
      change onSet (Yset M) (bVec M 0 * 0 - wOnH M (direction 1) h) = 0
      rw [mul_zero, zero_sub, map_neg, hwY, neg_zero]
    rw [R328.Gmap_apply, mul_zero, zero_sub] at hmem
    have hm0 : wOnH M (direction 1) h ∈ Mcal M := by
      simpa using (Mcal M).neg_mem hmem
    exact Submodule.mem_sup_left (Submodule.mem_sup_right ⟨_, hm0, rfl⟩)
  exact (Xcal M l).add_mem ((Xcal M l).sub_mem ((Xcal M l).add_mem t1 t2) t3) t4


/-- (N0), from (13), (16), (18) and (19): for a good direction `λ = (1, λ₂)` and the second
coordinate direction, `2s + B + R + 2a″_S ≤ 3D_S + u_S + 3ν`. -/
theorem N0_moving (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) (hl : l 0 = 1)
    (hgood : GoodDirection M l) :
    2 * finrank F (V0 M) + bE M + rE M l + 2 * aS M ≤ 3 * dS M + uS M + 3 * nu M l := by
  classical
  -- `Y`-ranks on `H`
  have hYl : finrank F (LinearMap.range ((onSet (Yset M)).comp (uOnH M l))) ≤ nu M l := by
    refine Submodule.finrank_mono ?_
    rintro _ ⟨y, rfl⟩
    exact ⟨_, rfl⟩
  have hY2 : finrank F (LinearMap.range ((onSet (Yset M)).comp (uOnH M (direction 1)))) ≤
      nu M l := (hgood.2.2 1).trans hYl
  -- (13): the pair map on `H` meets `U_S × 0`
  have hBR : bE M + rE M l = finrank F (LinearMap.range (directionalOnH M l)) :=
    rank_directional_H_eq M hs l hgood.1
  have hFD : LinearMap.range (directionalOnH M l) ≤ DS M := by
    rintro _ ⟨h, rfl⟩
    exact pair_mem_DS M hs l h (uOnH_mem_S hm hs l h)
  have hU0 : finrank F ((USp M).map (LinearMap.inl F V V)) = uS M :=
    (Submodule.equivMapOfInjective _ LinearMap.inl_injective _).finrank_eq.symm
  have hU0D : (USp M).map (LinearMap.inl F V V) ≤ DS M := by
    rintro _ ⟨f, hf, rfl⟩
    refine (mem_DS M).2 ⟨⟨⟨hf.2.1, (Kprime M).zero_mem⟩, ?_⟩, hf.1⟩
    change onSet (Yset M) (bVec M 0 * f - 0) = 0
    rw [sub_zero]
    exact onSet_Y_eq_zero_of_KOn M (mul_mem_KOn M _ hf.2.2)
  have eG := Submodule.finrank_sup_add_finrank_inf_eq (LinearMap.range (directionalOnH M l))
    ((USp M).map (LinearMap.inl F V V))
  have kG := Submodule.finrank_mono (sup_le hFD hU0D)
  have hInt : LinearMap.range (directionalOnH M l) ⊓ (USp M).map (LinearMap.inl F V V) ≤
      ((LinearMap.ker (wOnH M l) ⊓ LinearMap.ker ((onSet (Yset M)).comp (uOnH M l))).map
        (uOnH M l)).map (LinearMap.inl F V V) := by
    rintro _ ⟨⟨h, rfl⟩, ⟨f, hf, hfe⟩⟩
    have hfe' : (f, (0 : V)) = (uOnH M l h, wOnH M l h) := hfe
    have hu : uOnH M l h = f := (congrArg Prod.fst hfe').symm
    have hw : wOnH M l h = 0 := (congrArg Prod.snd hfe').symm
    refine ⟨uOnH M l h, ⟨h, ⟨hw, ?_⟩, rfl⟩, ?_⟩
    · change onSet (Yset M) (uOnH M l h) = 0
      rw [hu]
      exact onSet_Y_eq_zero_of_KOn M hf.2.2
    · change (uOnH M l h, (0 : V)) = (uOnH M l h, wOnH M l h)
      rw [hw]
  have kInt := Submodule.finrank_mono hInt
  have kInl := Submodule.finrank_map_le (LinearMap.inl F V V)
    ((LinearMap.ker (wOnH M l) ⊓ LinearMap.ker ((onSet (Yset M)).comp (uOnH M l))).map
      (uOnH M l))
  -- (13): removing the second `Y`-error costs at most `ν`
  have c1 := YangN3Teil3.finrank_map_add_finrank_inf_ker (uOnH M l)
    (LinearMap.ker (wOnH M l) ⊓ LinearMap.ker ((onSet (Yset M)).comp (uOnH M l)))
  have c2 := YangN3Teil3.finrank_map_add_finrank_inf_ker (uOnH M l)
    (LinearMap.ker (wOnH M l) ⊓ LinearMap.ker ((onSet (Yset M)).comp (uOnH M l)) ⊓
      LinearMap.ker ((onSet (Yset M)).comp (uOnH M (direction 1))))
  have c3 := finrank_le_inf_ker_add
    (LinearMap.ker (wOnH M l) ⊓ LinearMap.ker ((onSet (Yset M)).comp (uOnH M l)))
    ((onSet (Yset M)).comp (uOnH M (direction 1)))
  have c4 := Submodule.finrank_mono (inf_le_inf_right (LinearMap.ker (uOnH M l))
    (inf_le_left : LinearMap.ker (wOnH M l) ⊓ LinearMap.ker ((onSet (Yset M)).comp (uOnH M l)) ⊓
      LinearMap.ker ((onSet (Yset M)).comp (uOnH M (direction 1))) ≤
      LinearMap.ker (wOnH M l) ⊓ LinearMap.ker ((onSet (Yset M)).comp (uOnH M l))))
  -- (15), (16): `c₂ V₂ ⊆ X`
  have hV2 : (LinearMap.ker (wOnH M l) ⊓ LinearMap.ker ((onSet (Yset M)).comp (uOnH M l)) ⊓
      LinearMap.ker ((onSet (Yset M)).comp (uOnH M (direction 1)))).map (uOnH M l) ≤
      USp M ⊓ LinearMap.ker ((Xcal M l).mkQ.comp (LinearMap.mulLeft F (cVec M 2))) := by
    rintro _ ⟨h, ⟨⟨hw, hYl0⟩, hY20⟩, rfl⟩
    have hYl' : onSet (Yset M) (uOnH M l h) = 0 := hYl0
    refine ⟨uOnH_mem_USp hm hs l h hYl', ?_⟩
    change (Xcal M l).mkQ (cVec M 2 * uOnH M l h) = 0
    rw [Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero]
    exact c2_mem_Xcal hm hs l hl h hw hYl' hY20
  have kV2 := Submodule.finrank_mono hV2
  have d1 := YangN3Teil3.finrank_map_add_finrank_inf_ker
    ((Xcal M l).mkQ.comp (LinearMap.mulLeft F (cVec M 2))) (USp M)
  have d3 : finrank F ↥(Xcal M l ⊔ (USp M).map (LinearMap.mulLeft F (cVec M 2))) ≤
      finrank F (Xcal M l) +
        finrank F ((USp M).map ((Xcal M l).mkQ.comp (LinearMap.mulLeft F (cVec M 2)))) := by
    have hr := YangN3Teil3.finrank_map_add_finrank_inf_ker (Xcal M l).mkQ
      (Xcal M l ⊔ (USp M).map (LinearMap.mulLeft F (cVec M 2)))
    rw [Submodule.ker_mkQ, inf_eq_right.mpr le_sup_left, Submodule.map_sup,
      Submodule.mkQ_map_self, bot_sup_eq, ← Submodule.map_comp] at hr
    omega
  have dX : finrank F (Xcal M l) ≤ 2 * finrank F (Mcal M) + uS M := by
    have a1 := Submodule.finrank_add_le_finrank_add_finrank
      (Mcal M ⊔ (Mcal M).map (LinearMap.mulLeft F (lVec M l)))
      ((USp M).map (LinearMap.mulLeft F (cLam M l)))
    have a2 := Submodule.finrank_add_le_finrank_add_finrank (Mcal M)
      ((Mcal M).map (LinearMap.mulLeft F (lVec M l)))
    have a3 := Submodule.finrank_map_le (LinearMap.mulLeft F (lVec M l)) (Mcal M)
    have a4 := Submodule.finrank_map_le (LinearMap.mulLeft F (cLam M l)) (USp M)
    show finrank F ↥(Mcal M ⊔ (Mcal M).map (LinearMap.mulLeft F (lVec M l)) ⊔
      (USp M).map (LinearMap.mulLeft F (cLam M l))) ≤ _
    unfold uS
    omega
  -- (17), (18): the lift on `W' = {h ∈ W : u_λ(h)|_Y = 0}`
  have w1 := finrank_le_inf_ker_add (V0H M) ((onSet (Yset M)).comp (uOnH M l))
  have w2 := finrank_V0H M
  let W' : Submodule F (H M) := V0H M ⊓ LinearMap.ker ((onSet (Yset M)).comp (uOnH M l))
  let T : (W' × W') →ₗ[F] V := (LinearMap.mulLeft F (cLam M l)).comp
    ((LinearMap.mulLeft F (cLam M l)).comp
        ((H M).subtype.comp (W'.subtype.comp (LinearMap.fst F W' W'))) +
      (LinearMap.mulLeft F (cVec M 2)).comp
        ((H M).subtype.comp (W'.subtype.comp (LinearMap.snd F W' W'))))
  have hTapply (p : W' × W') : T p =
      cLam M l * (cLam M l * ((p.1 : H M) : V) + cVec M 2 * ((p.2 : H M) : V)) := rfl
  have hTinj : Function.Injective T := by
    refine (injective_iff_map_eq_zero _).mpr fun p hp => ?_
    rw [hTapply] at hp
    have hz : cLam M l * ((p.1 : H M) : V) + cVec M 2 * ((p.2 : H M) : V) = 0 := by
      funext t
      have ht := congrFun hp t
      simp only [Pi.mul_apply, Pi.add_apply, Pi.zero_apply] at ht ⊢
      by_cases hO : t ∈ Om M
      · exact (mul_eq_zero.mp ht).resolve_left (hgood.1 t hO)
      · have h1 : cLam M l t = 0 := by
          simp [cLam, cVec_zero_off_Om M hs hO]
        rw [h1, cVec_zero_off_Om M hs hO 2]
        ring
    have hz' : cVec M 1 * ((p.1 : H M) : V) +
        cVec M 2 * (l 1 • ((p.1 : H M) : V) + ((p.2 : H M) : V)) = 0 := by
      rw [← hz]
      funext t
      simp only [cLam, hl, Pi.add_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul, one_mul]
      ring
    obtain ⟨h1, h2⟩ := c_comb_injective M hs (p.1 : H M).2
      ((S8.f0N M).add_mem ((S8.f0N M).smul_mem _ (p.1 : H M).2) (p.2 : H M).2) hz'
    rw [h1, smul_zero, zero_add] at h2
    exact Prod.ext (Subtype.ext (Subtype.ext h1)) (Subtype.ext (Subtype.ext h2))
  have hTrange : LinearMap.range T ≤
      Xcal M l ⊔ (USp M).map (LinearMap.mulLeft F (cVec M 2)) := by
    rintro _ ⟨p, rfl⟩
    have m1 := lift_mem hm hs l l (p.1 : H M) p.1.2.1 p.1.2.2
    have m2 := lift_mem hm hs l (direction 1) (p.2 : H M) p.2.2.1 p.2.2.2
    rw [cLam_direction M 1] at m2
    have u1 := uOnH_mem_USp hm hs l (p.1 : H M) p.1.2.2
    have u2 := uOnH_mem_USp hm hs l (p.2 : H M) p.2.2.2
    have e : T p =
        (cLam M l * (cLam M l * ((p.1 : H M) : V)) - cLam M l * uOnH M l (p.1 : H M)) +
          cLam M l * uOnH M l (p.1 : H M) +
        ((cVec M (Fin.succ 1) * (cLam M l * ((p.2 : H M) : V)) -
            cVec M (Fin.succ 1) * uOnH M l (p.2 : H M)) +
          cVec M 2 * uOnH M l (p.2 : H M)) := by
      rw [hTapply]
      have h2 : (Fin.succ 1 : Fin 3) = 2 := rfl
      rw [h2]
      ring
    rw [e]
    refine Submodule.add_mem _ (Submodule.add_mem _ ?_ ?_) (Submodule.add_mem _ ?_ ?_)
    · exact Submodule.mem_sup_left (Submodule.mem_sup_left m1)
    · exact Submodule.mem_sup_left (Submodule.mem_sup_right ⟨_, u1, rfl⟩)
    · exact Submodule.mem_sup_left (Submodule.mem_sup_left m2)
    · exact Submodule.mem_sup_right ⟨_, u2, rfl⟩
  have : Module.Free F W' := @Module.Free.of_divisionRing F W' _ (Submodule.addCommGroup _) _
  have hTdim : finrank F (LinearMap.range T) =
      2 * finrank F ↥(V0H M ⊓ LinearMap.ker ((onSet (Yset M)).comp (uOnH M l))) := by
    rw [LinearMap.finrank_range_of_inj hTinj, Module.finrank_prod]
    ring
  have kT := Submodule.finrank_mono hTrange
  have hMa := finrank_Mcal_add_aS M hs
  unfold dS uS at *
  omega


/-- (N1), with `d` in place of `d_Ω` (`d_Ω ≤ d`): `2s + B + 3R ≤ 3g + 4u_S + 3d + 3q + 3ν`. -/
theorem N1_moving (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) (hl : l 0 = 1)
    (hgood : GoodDirection M l) :
    2 * s M + bE M + 3 * rE M l ≤ 3 * g M + 4 * uS M + 3 * d M + 3 * qOm M + 3 * nu M l := by
  have h0 := N0_moving hm hs l hl hgood
  have hR := rE_le_aS hm hs l
  have h1 := dS_le M hs
  have h3 := uU_le M hs
  unfold s
  omega

/-- The row `u + ν ≤ g + d + q` (§1, `ν ≤ ℓ₀`, with `d` in place of `d_Ω`). -/
theorem uU_add_nu_le (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) :
    (uU M : ℤ) + nu M l ≤ g M + d M + qOm M := by
  have h1 := le_dS hm hs l
  have h2 := dS_le M hs
  have h3 := uU_le M hs
  omega

/-- The row `u_S ≤ d + q` (§1), in the stronger form `u_S + ν ≤ d + q`. -/
theorem uS_add_nu_le (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) :
    (uS M : ℤ) + nu M l ≤ d M + qOm M := by
  have h1 := le_dS hm hs l
  have h2 := dS_le M hs
  omega

/-- The row `u_S ≤ u`. -/
theorem uS_le_uU : uS M ≤ uU M :=
  Submodule.finrank_mono inf_le_right

/-- The row `q ≤ g + d`. -/
theorem qOm_le (hs : Scaled M) : (qOm M : ℤ) ≤ g M + d M := by
  let : Infinite F := infinite_ratFunc k
  exact omega_projection_bound M hs

/-- (N2), from the certificate (23): `15m + 28v + 131e + 53h* + 13R ≤ 68x`. -/
theorem weighted_N2 (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) (hl : l 0 = 1)
    (hgood : GoodDirection M l) :
    15 * (m : ℤ) + 28 * v M + 131 * e M + 53 * hStar M + 13 * rE M l ≤ 68 * x M := by
  have hN1 := N1_moving hm hs l hl hgood
  have hell := uU_add_nu_le hm hs l
  have husq := uS_add_nu_le hm hs l
  have husu : (uS M : ℤ) ≤ uU M := by exact_mod_cast uS_le_uU
  have hq := qOm_le hs
  have h43 := s_le_R43 M hs l hgood
  have hκ := kappa_add_two_T_le M hs
  have hsB := finrank_V0_le_T_add_bE M
  have hEE := rank_EE_le M l hgood
  have hQ := bE_add_rE_le_nu hm hs l hgood.1
  obtain ⟨hDIM1, hDIM2⟩ := slope_dimension_identities M hs
  unfold s at *
  omega

/-- The slope 1647/340 in the moving frame, without an assumption on the characteristic. -/
theorem slope_1647_340_moving (hm : Moves alg M) (hs : Scaled M) :
    1647 * (m : ℤ) ≤ 340 * (r : ℤ) := by
  let : Infinite F := infinite_ratFunc k
  obtain ⟨t, hgood⟩ := exists_good_direction M (k := F) hs
  have hN2 := weighted_N2 hm hs _ (by simp) hgood
  obtain ⟨hv, hg, hd, he, hh⟩ := koszul_defects_nonneg M hs
  have hx : x M = 5 * (r : ℤ) - 24 * (m : ℤ) := rfl
  omega

end Moving

end YangBounds.Slope.Brent

namespace YangBounds

open Slope Slope.Brent K327 Module

universe u

/-- Every algorithm for `⟨3,2,m⟩` over any field has length `r` with `1647 m ≤ 340 r`. -/
theorem slope_1647_340_algorithm_length (K : Type u) [Field K] {m r : ℕ}
    (alg : BilinearAlgorithm K 3 2 m r) : 1647 * m ≤ 340 * r := by
  classical
  let : Infinite (RatFunc K) := infinite_ratFunc K
  let base := alg.baseChange (RatFunc K)
  let r' := (Finset.univ.filter fun i => base.alpha i ≠ 0).card
  let trimmed : BilinearAlgorithm (RatFunc K) 3 2 m r' := YangN3Teil2.removeZeroAlpha base
  have htrimmed : ∀ i, trimmed.alpha i ≠ 0 := YangN3Teil2.removeZeroAlpha_alpha_ne_zero base
  have hUpper : r' ≤ r := YangN3Teil2.removeZeroAlpha_length_le base
  obtain ⟨scaled, hs, -, -⟩ := Fam.frame_gen trimmed htrimmed
  obtain ⟨M, hsM, hMoves⟩ := exists_moving_frame scaled hs
  have h := slope_1647_340_moving hMoves hsM
  omega

/-- Main theorem: `1647 m ≤ 340 R_K(⟨3,2,m⟩)` over every field. -/
theorem lower_bound_slope_1647_340 (K : Type u) [Field K] (m : ℕ) :
    1647 * m ≤ 340 * YangBounds.tensorRank K 3 2 m := by
  obtain ⟨alg⟩ := tensorRank_attained (K := K) (n := 3) (l := 2) (m := m)
  exact slope_1647_340_algorithm_length K alg

end YangBounds

open YangBounds.Slope.Brent in
#print axioms mixed_identity
open YangBounds.Slope.Brent in
#print axioms brentU_mix_eq
open YangBounds.Slope.Brent in
#print axioms finrank_Mcal_add_aS
open YangBounds.Slope.Brent in
#print axioms dS_le
open YangBounds.Slope.Brent in
#print axioms uU_le
open YangBounds.Slope.Brent in
#print axioms rE_le_aS
open YangBounds.Slope.Brent in
#print axioms le_dS
open YangBounds.Slope.Brent in
#print axioms c2_mem_Xcal
open YangBounds.Slope.Brent in
#print axioms N0_moving
open YangBounds.Slope.Brent in
#print axioms N1_moving
open YangBounds.Slope.Brent in
#print axioms weighted_N2
open YangBounds.Slope.Brent in
#print axioms slope_1647_340_moving
#print axioms YangBounds.slope_1647_340_algorithm_length
#print axioms YangBounds.lower_bound_slope_1647_340
