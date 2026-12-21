module

public import YangBounds.E11Bridge
public import YangBounds.SlopeSixteen
public import YangBounds.SlopePairSpace

@[expose] public section

/-! # Part (c) of Astra's cubic budget and `u ≤ 2` in the E₁₁ frame

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source: `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §2. With `H = Hsp a J`,
`L = dim HP₂`, `U = S ∩ F^Ω`, `u = dim U`:

* `dim_add_le_of_restrict`: a rank–nullity count for a restriction map `ρ` (here: to `Y`).
  If `X ≤ X'`, `Z ≤ X' ∩ ker ρ` and `X ∩ ker ρ ≤ U`, then `dim X + dim Z ≤ dim X' + dim U`.
* `normal_cubic_identity`: for binary coefficients (`x * x = x` in `k`) and the scaled moving
  frame, `z(1+z) · λ⁻¹ (a × b) = a × a^[2]` pointwise, with `λ = shearedA alg 0`. This is the
  binary normal identity of Astra §2, (c).
* `normalMap`: `h ↦ Σᵢ λ⁻¹ (a × b)ᵢ hᵢ` on triples. On `H³` it is injective (via `Θ` on `T`),
  its image lies in `HP₃` and vanishes on `Y`.
* `part_c`: `dim HP₂ + 12 ≤ dim HP₃ + u` (Astra §2 (c): `dim HP₃ ≥ L − u + 12`).
* `u_le_two`: `u ≤ 2`, from `u ≤ d + q` (main tree, `uDim_le_d_add_q`), `q ≤ g + d`
  (main tree, `qOm_le`), `g = 0`, `d = 1`.
* `e11_cases`: `(k, L) = (11, 21)` or `(k, L, u) = (10, 18, 2)`.
* `e11_k10_sharp` (Astra §3, first paragraph): in the case `(10, 18, 2)` all inequalities are
  equalities: `dim HP₃ = 28`, `HP₂ ∩ F^Ω = U`, `HP₃ ∩ F^Ω = λ⁻¹Z₄`, `(HP₂)_Y = (HP₃)_Y` of
  dimension `16`. -/

noncomputable section

namespace YangBounds.E11Kubik

open Module MvPolynomial S4BedingterAusschluss K327 Fam
open MovingFrame (mulP1 HP Hsp Tsp piU mem_Hsp mem_piU mul_mem_mulP1 cross)

universe u

/-! ## A rank–nullity count for a restriction -/

section Count

variable {K : Type*} [Field K] {V W : Type*} [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W]

/-- If `X ≤ X'`, `Z ≤ X' ∩ ker ρ` and `X ∩ ker ρ ≤ U`, then `dim X + dim Z ≤ dim X' + dim U`. -/
theorem dim_add_le_of_restrict [FiniteDimensional K V] (ρ : V →ₗ[K] W)
    {X X' Z U : Submodule K V} (hXX : X ≤ X') (hZ : Z ≤ X' ⊓ LinearMap.ker ρ) (hU : X ⊓ LinearMap.ker ρ ≤ U) :
    finrank K X + finrank K Z ≤ finrank K X' + finrank K U := by
  have h1 := MovingFrame.finrank_map_add_inf_ker ρ X
  have h2 := MovingFrame.finrank_map_add_inf_ker ρ X'
  have h3 := Submodule.finrank_mono (Submodule.map_mono (f := ρ) hXX)
  have h4 := Submodule.finrank_mono hZ
  have h5 := Submodule.finrank_mono hU
  omega

/-- The equality case of `dim_add_le_of_restrict`: then `X ∩ ker ρ = U`, `X' ∩ ker ρ = Z` and
`ρ(X) = ρ(X')`. -/
theorem restrict_eq_of_dim_eq [FiniteDimensional K V] (ρ : V →ₗ[K] W)
    {X X' Z U : Submodule K V} (hXX : X ≤ X') (hZ : Z ≤ X' ⊓ LinearMap.ker ρ)
    (hU : X ⊓ LinearMap.ker ρ ≤ U)
    (heq : finrank K X + finrank K Z = finrank K X' + finrank K U) :
    X ⊓ LinearMap.ker ρ = U ∧ Z = X' ⊓ LinearMap.ker ρ ∧ X.map ρ = X'.map ρ := by
  have h1 := MovingFrame.finrank_map_add_inf_ker ρ X
  have h2 := MovingFrame.finrank_map_add_inf_ker ρ X'
  have hm : X.map ρ ≤ X'.map ρ := Submodule.map_mono hXX
  have h3 := Submodule.finrank_mono hm
  have h4 := Submodule.finrank_mono hZ
  have h5 := Submodule.finrank_mono hU
  refine ⟨Submodule.eq_of_le_of_finrank_eq hU (by omega),
    Submodule.eq_of_le_of_finrank_eq hZ (by omega),
    Submodule.eq_of_le_of_finrank_eq hm (by omega)⟩

end Count

/-! ## The binary normal identity in the moving frame -/

section Moving

variable {k : Type u} [Field k] {m r : ℕ} {alg : BilinearAlgorithm k 3 2 m r}
  {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k

/-- The pointwise squares `a^[2] = (a₀², a₁², a₂²)`. -/
def sq (a : Fin 3 → Fin r → F) : Fin 3 → Fin r → F := fun i => a i * a i

/-- `λ⁻¹`, the pointwise inverse of the normalisation `λ = shearedA alg 0`. -/
def lamInv (alg : BilinearAlgorithm k 3 2 m r) : Fin r → F :=
  fun t => (Slope.shearedA alg 0 t)⁻¹

theorem two_eq_zero_of_idem (hbin : ∀ x : k, x * x = x) : (2 : F) = 0 := by
  have h2 : (2 : k) = 0 := by
    have := hbin 2
    have e : (2 : k) * 2 = 2 + 2 := by ring
    rw [e] at this
    linear_combination this
  rw [← map_ofNat (algebraMap k F) 2, h2, map_zero]

theorem z_mul_one_add_z_ne_zero : Slope.z k * (1 + Slope.z k) ≠ 0 := by
  have hz : Slope.z k ≠ 0 := RatFunc.X_ne_zero
  have h1 : (1 + Slope.z k) ≠ 0 := by
    intro h
    have e : (1 + Slope.z k : F) = algebraMap (Polynomial k) F (Polynomial.X + 1) := by
      simp [Slope.z, RatFunc.algebraMap_X, add_comm]
    rw [e] at h
    have hp : (Polynomial.X + 1 : Polynomial k) ≠ 0 := by
      have := Polynomial.X_add_C_ne_zero (1 : k)
      simpa using this
    exact hp ((map_eq_zero_iff _ (IsFractionRing.injective (Polynomial k) F)).1 h)
  exact mul_ne_zero hz h1

/-- The scalar core of the binary normal identity: for `x² = x` on the four binary values and
`2 = 0`, `v₁v₂² − v₂v₁² = z(1+z)(v₁q₂ − v₂q₁)` with `vᵢ = pᵢ + z qᵢ`. -/
theorem binary_pair {R : Type*} [CommRing R] (h2 : (2 : R) = 0) {p₁ q₁ p₂ q₂ : R}
    (hp₁ : p₁ * p₁ = p₁) (hq₁ : q₁ * q₁ = q₁) (hp₂ : p₂ * p₂ = p₂) (hq₂ : q₂ * q₂ = q₂) (z : R) :
    (p₁ + z * q₁) * ((p₂ + z * q₂) * (p₂ + z * q₂)) -
        (p₂ + z * q₂) * ((p₁ + z * q₁) * (p₁ + z * q₁)) =
      z * (1 + z) * ((p₁ + z * q₁) * q₂ - (p₂ + z * q₂) * q₁) := by
  linear_combination (p₁ + z * q₁) * hp₂ + (p₁ + z * q₁) * z ^ 2 * hq₂ -
    (p₂ + z * q₂) * hp₁ - (p₂ + z * q₂) * z ^ 2 * hq₁ +
    (z * ((p₁ + z * q₁) * p₂ * q₂ - (p₂ + z * q₂) * p₁ * q₁) - z * (p₁ * q₂ - p₂ * q₁)) * h2

/-- One component of the normal identity, in the field. -/
theorem normal_component {Fd : Type*} [Field Fd] (h2 : (2 : Fd) = 0) {p₁ q₁ p₂ q₂ : Fd}
    (hp₁ : p₁ * p₁ = p₁) (hq₁ : q₁ * q₁ = q₁) (hp₂ : p₂ * p₂ = p₂) (hq₂ : q₂ * q₂ = q₂)
    (z l : Fd) :
    z * (1 + z) * (l⁻¹ * ((p₁ + z * q₁) / l * (q₂ / l) - (p₂ + z * q₂) / l * (q₁ / l))) =
      (p₁ + z * q₁) / l * ((p₂ + z * q₂) / l * ((p₂ + z * q₂) / l)) -
        (p₂ + z * q₂) / l * ((p₁ + z * q₁) / l * ((p₁ + z * q₁) / l)) := by
  have K := binary_pair h2 hp₁ hq₁ hp₂ hq₂ z
  calc _ = z * (1 + z) * ((p₁ + z * q₁) * q₂ - (p₂ + z * q₂) * q₁) * l⁻¹ ^ 3 := by ring
    _ = ((p₁ + z * q₁) * ((p₂ + z * q₂) * (p₂ + z * q₂)) -
        (p₂ + z * q₂) * ((p₁ + z * q₁) * (p₁ + z * q₁))) * l⁻¹ ^ 3 := by rw [K]
    _ = _ := by ring

/-- **Binary normal identity** (Astra §2 (c)): for binary coefficients,
`z(1+z) · λ⁻¹ (a × b)ᵢ = (a × a^[2])ᵢ` pointwise. -/
theorem normal_cubic_identity (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M) (i : Fin 3) :
    (Slope.z k * (1 + Slope.z k)) • (lamInv alg * cross F (aVec M) (bVec M) i) =
      cross F (aVec M) (sq (aVec M)) i := by
  funext t
  have h2 := two_eq_zero_of_idem (k := k) hbin
  have hA (j : Fin 3) : Slope.Acoeff alg j t * Slope.Acoeff alg j t = Slope.Acoeff alg j t := by
    simp only [Slope.Acoeff, ← map_mul, hbin]
  have hB (j : Fin 3) : Slope.Bcoeff alg j t * Slope.Bcoeff alg j t = Slope.Bcoeff alg j t := by
    simp only [Slope.Bcoeff, ← map_mul, hbin]
  have ha (j : Fin 3) : aVec M j t =
      (Slope.Acoeff alg j t + Slope.z k * Slope.Bcoeff alg j t) / Slope.shearedA alg 0 t :=
    hm.a_eq j t
  have hb (j : Fin 3) : bVec M j t = Slope.Bcoeff alg j t / Slope.shearedA alg 0 t := hm.b_eq j t
  rw [Pi.smul_apply, smul_eq_mul, Pi.mul_apply]
  fin_cases i <;>
    simp only [Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, MovingFrame.cross_apply, sq, lamInv,
      Pi.sub_apply, Pi.mul_apply, Matrix.cons_val_zero, Matrix.cons_val_one,
      Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, ha, hb]
  · exact normal_component h2 (hA 1) (hB 1) (hA 2) (hB 2) _ _
  · exact normal_component h2 (hA 2) (hB 2) (hA 0) (hB 0) _ _
  · exact normal_component h2 (hA 0) (hB 0) (hA 1) (hB 1) _ _

/-- On `Y` (rank-one positions) `b = b₀ a`, so the cross product `a × b` vanishes there. -/
theorem cross_ab_on_Y (hs : Scaled M) {t : Fin r} (ht : t ∈ Yset M) (i : Fin 3) :
    cross F (aVec M) (bVec M) i t = 0 := by
  obtain ⟨h₁, h₂⟩ := ((Fam.scaled_basics_gen M hs).2.2.2.2 t).mp (K327.satzG_mem_Yset.mp ht)
  have h0 : aVec M 0 t = 1 := congrFun (decomp_aVec_zero M hs) t
  have e1 : bVec M 1 t = aVec M 1 t * bVec M 0 t := by
    have := h₁; simp only [cVec, Pi.sub_apply, Pi.mul_apply] at this; linear_combination this
  have e2 : bVec M 2 t = aVec M 2 t * bVec M 0 t := by
    have := h₂; simp only [cVec, Pi.sub_apply, Pi.mul_apply] at this; linear_combination this
  fin_cases i <;>
    simp only [Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, MovingFrame.cross_apply, Pi.sub_apply,
      Pi.mul_apply, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.head_cons, Matrix.tail_cons, e1, e2, h0] <;> ring

/-- `Σᵢ bᵢ (a × h)ᵢ = −Σᵢ (a × b)ᵢ hᵢ`. -/
theorem theta_cross (h : Fin 3 → Fin r → F) :
    Theta M (cross F (aVec M) h) = -∑ i, cross F (aVec M) (bVec M) i * h i := by
  rw [Theta_apply]
  simp only [Fin.sum_univ_three, MovingFrame.cross_apply, Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons]
  ring

/-- The normal map `h ↦ Σᵢ λ⁻¹ (a × b)ᵢ hᵢ` on triples. -/
def normalMap (alg : BilinearAlgorithm k 3 2 m r) (M : BilinearAlgorithm F 3 2 m r) :
    (Fin 3 → Fin r → F) →ₗ[F] (Fin r → F) :=
  ∑ i : Fin 3, (LinearMap.mulLeft F (lamInv alg * cross F (aVec M) (bVec M) i)).comp
    (LinearMap.proj i)

theorem normalMap_apply (h : Fin 3 → Fin r → F) :
    normalMap alg M h = ∑ i, lamInv alg * cross F (aVec M) (bVec M) i * h i := by
  simp [normalMap, mul_assoc]

variable (M) in
/-- `Z₄' = λ⁻¹ Z₄`, the image of `H³` under the normal map. -/
def Z4 (alg : BilinearAlgorithm k 3 2 m r) : Submodule F (Fin r → F) :=
  (piU 3 (Hsp (aVec M) (Jspace M))).map (normalMap alg M)

/-- `λ⁻¹ Z₄ ⊆ HP₃` for binary coefficients. -/
theorem Z4_le_HP3 (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M) :
    Z4 M alg ≤ HP (aVec M) (Hsp (aVec M) (Jspace M)) 3 := by
  rintro _ ⟨h, hh, rfl⟩
  have hm' := mem_piU.1 hh
  have hc := z_mul_one_add_z_ne_zero (k := k)
  set H := Hsp (aVec M) (Jspace M)
  have key (i : Fin 3) : lamInv alg * cross F (aVec M) (bVec M) i * h i ∈ HP (aVec M) H 3 := by
    have e : lamInv alg * cross F (aVec M) (bVec M) i * h i =
        (Slope.z k * (1 + Slope.z k))⁻¹ • (cross F (aVec M) (sq (aVec M)) i * h i) := by
      rw [← normal_cubic_identity hbin hm i, smul_mul_assoc, smul_smul, inv_mul_cancel₀ hc,
        one_smul]
    rw [e]
    refine Submodule.smul_mem _ _ ?_
    have hx := hm' i
    have m3 (j l : Fin 3) : aVec M j * (aVec M l * aVec M l) * h i ∈ HP (aVec M) H 3 := by
      have : aVec M j * (aVec M l * aVec M l) * h i =
          aVec M j * (aVec M l * (aVec M l * h i)) := by ring
      rw [this]
      exact mul_mem_mulP1 (mul_mem_mulP1 (mul_mem_mulP1 hx _) _) _
    fin_cases i <;>
      simp only [Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, MovingFrame.cross_apply, sq, Matrix.cons_val_zero,
        Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, sub_mul] <;>
      exact Submodule.sub_mem _ (m3 _ _) (m3 _ _)
  rw [normalMap_apply]
  exact Submodule.sum_mem _ fun i _ => key i

/-- The normal map vanishes on `Y`. -/
theorem Z4_le_ker (hs : Scaled M) : Z4 M alg ≤ LinearMap.ker (onSet (Yset M)) := by
  rintro _ ⟨h, -, rfl⟩
  rw [LinearMap.mem_ker]
  funext t
  rw [onSet_apply]
  split_ifs with ht
  · rw [normalMap_apply]
    simp [Finset.sum_apply, cross_ab_on_Y hs ht]
  · rfl

/-- The normal map is injective on `H³`: `Θ` is injective on `T` and `a×` on `H³`. -/
theorem normalMap_injOn (hm : Slope.Moves alg M) (hs : Scaled M)
    (hV : Hsp (aVec M) (Hsp (aVec M) (Jspace M)) = ⊥) {h : Fin 3 → Fin r → F}
    (hh : h ∈ piU 3 (Hsp (aVec M) (Jspace M))) (h0 : normalMap alg M h = 0) : h = 0 := by
  have ha0 := decomp_aVec_zero M hs
  have hsum : ∑ i, cross F (aVec M) (bVec M) i * h i = 0 := by
    funext t
    have e := congrFun h0 t
    rw [normalMap_apply] at e
    simp only [Finset.sum_apply, Pi.mul_apply, lamInv, Pi.zero_apply, mul_assoc,
      ← Finset.mul_sum] at e
    simpa [Finset.sum_apply, Pi.mul_apply] using
      (mul_eq_zero.mp e).resolve_left (inv_ne_zero (hm.a0_ne_zero t))
  have hT : cross F (aVec M) h ∈ J30 M := by
    rw [E11Bridge.J30_eq M hs]
    exact MovingFrame.Tsp_mono (MovingFrame.mulP1_Hsp_le _) (MovingFrame.cross_mem_Tsp hh)
  have hθ : Theta M (cross F (aVec M) h) = 0 := by rw [theta_cross, hsum, neg_zero]
  have hc : cross F (aVec M) h = 0 :=
    (decomp_gen M hs).2.2.2.1 hT (J30 M).zero_mem (by rw [hθ, map_zero])
  exact MovingFrame.cross_injective ha0 hV hh hc

theorem finrank_Z4 (hm : Slope.Moves alg M) (hs : Scaled M)
    (hV : Hsp (aVec M) (Hsp (aVec M) (Jspace M)) = ⊥)
    [FiniteDimensional F (Hsp (aVec M) (Jspace M))] :
    finrank F (Z4 M alg) = 3 * finrank F (Hsp (aVec M) (Jspace M)) := by
  have hker : piU 3 (Hsp (aVec M) (Jspace M)) ⊓ LinearMap.ker (normalMap alg M) = ⊥ := by
    rw [eq_bot_iff]
    rintro h ⟨hh, hc⟩
    exact (Submodule.mem_bot F).2 (normalMap_injOn hm hs hV hh hc)
  have hr := MovingFrame.finrank_map_add_inf_ker (normalMap alg M)
    (piU 3 (Hsp (aVec M) (Jspace M)))
  rw [hker, finrank_bot, MovingFrame.finrank_piU] at hr
  unfold Z4
  omega

/-- Vectors vanishing on `Y` are supported on `Ω`. -/
theorem ker_onSet_Y_le (hs : Scaled M) : LinearMap.ker (onSet (Yset M)) ≤ KOn (K := F) (Om M) := by
  intro v hv t ht
  have hY : t ∈ Yset M :=
    ((Fam.scaled_basics_gen M hs).2.2.2.1 t).elim K327.satzG_mem_Yset.mpr
      (fun h => (ht (K327.satzG_mem_Om.mpr h)).elim)
  have := congrFun (LinearMap.mem_ker.mp hv) t
  simpa [onSet_apply, hY] using this

end Moving

/-! ## Part (c), `u ≤ 2` and the two cases for E₁₁ -/

section E11

variable {k : Type u} [Field k] {alg : BilinearAlgorithm k 3 2 11 54}
  {M : BilinearAlgorithm (RatFunc k) 3 2 11 54}

local notation "HP₁ᴱ" => mulP1 (aVec M) (Hsp (aVec M) (Jspace M))
local notation "HP₂ᴱ" => mulP1 (aVec M) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M)))
local notation "HP₃ᴱ" =>
  mulP1 (aVec M) (mulP1 (aVec M) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M))))

/-- **Astra §2 (c)** in the E₁₁ frame, for binary coefficients: with `u = dim (S ∩ F^Ω)`,
`dim HP₂ + 12 ≤ dim HP₃ + u`, i.e. `dim HP₃ ≥ L − u + 12`. -/
theorem part_c (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) :
    finrank (RatFunc k) HP₂ᴱ + 12 ≤ finrank (RatFunc k) HP₃ᴱ + Slope.Brent.uDim M := by
  obtain ⟨h0, hK, -, -, -, -, -, -, -, dH, -, hV, -⟩ := E11Bridge.e11_data hm hs hP
  have hZ := finrank_Z4 hm hs hV (alg := alg)
  rw [dH] at hZ
  have hXX : HP₂ᴱ ≤ HP₃ᴱ := MovingFrame.HP_le_succ h0 _ 2
  have hZle : Z4 M alg ≤ HP₃ᴱ ⊓ LinearMap.ker (onSet (Yset M)) :=
    le_inf (Z4_le_HP3 hbin hm) (Z4_le_ker hs)
  have hS : HP₂ᴱ ≤ Kprime M := by
    rw [hK]
    exact MovingFrame.mulP1_mono (MovingFrame.mulP1_Hsp_le _)
  have hU : HP₂ᴱ ⊓ LinearMap.ker (onSet (Yset M)) ≤ R328.Usp M :=
    fun x hx => ⟨hS hx.1, ker_onSet_Y_le hs hx.2⟩
  have key := dim_add_le_of_restrict (K := RatFunc k) (V := Fin 54 → RatFunc k)
    (W := Fin 54 → RatFunc k) (onSet (Yset M)) hXX hZle hU
  have eu : Slope.Brent.uDim M = finrank (RatFunc k) (R328.Usp M) := rfl
  rw [eu]
  rw [hZ] at key
  exact key

/-- **`u ≤ 2`** (Astra §2, first paragraph) in the E₁₁ frame: `u ≤ d + q` and `q ≤ g + d`
with `g = 0`, `d = 1`. -/
theorem u_le_two (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) :
    Slope.Brent.uDim M ≤ 2 := by
  obtain ⟨hg, hd, -, -⟩ := E11Bridge.profile_components hP
  have h1 := Slope.Brent.uDim_le_d_add_q M hs hg
  have h2 := Slope.Brent.qOm_le (M := M) hs
  have hq : (Slope.Brent.qDim M : ℤ) = (Slope.Brent.qOm M : ℤ) := rfl
  omega

/-- **The two cases** (Astra §2 (e) with (c) and `u ≤ 2`): for binary coefficients,
`(k, L) = (11, 21)` or `(k, L, u) = (10, 18, 2)`. -/
theorem e11_cases (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) :
    (finrank (RatFunc k) HP₁ᴱ = 11 ∧ finrank (RatFunc k) HP₂ᴱ = 21) ∨
      (finrank (RatFunc k) HP₁ᴱ = 10 ∧ finrank (RatFunc k) HP₂ᴱ = 18 ∧
        Slope.Brent.uDim M = 2) :=
  (E11Bridge.e11_cubic hm hs hP).2.2.2.2.2.2 _ (u_le_two hs hP) (part_c hbin hm hs hP)

/-- **The equality case `k = 10`** (Astra §3, first paragraph): for binary coefficients, if
`(k, L, u) = (10, 18, 2)`, then every inequality of §2 is an equality: `dim HP₃ = 28`,
`HP₂ ∩ F^Ω = U` (so `U ⊆ HP₂`), `HP₃ ∩ F^Ω = λ⁻¹Z₄`, and the restrictions of `HP₂` and `HP₃`
to `Y` agree and have dimension `16`. -/
theorem e11_k10_sharp (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank (RatFunc k) HP₁ᴱ = 10) (hL : finrank (RatFunc k) HP₂ᴱ = 18)
    (hu : Slope.Brent.uDim M = 2) :
    finrank (RatFunc k) HP₃ᴱ = 28 ∧
      HP₂ᴱ ⊓ LinearMap.ker (onSet (Yset M)) = R328.Usp M ∧
      Z4 M alg = HP₃ᴱ ⊓ LinearMap.ker (onSet (Yset M)) ∧
      HP₂ᴱ.map (onSet (Yset M)) = HP₃ᴱ.map (onSet (Yset M)) ∧
      finrank (RatFunc k) (HP₂ᴱ.map (onSet (Yset M))) = 16 := by
  obtain ⟨h0, hK, -, -, -, -, -, -, -, dH, -, hV, -⟩ := E11Bridge.e11_data hm hs hP
  have hd := (E11Bridge.e11_cubic hm hs hP).2.2.2.2.2.1
  have hc := part_c hbin hm hs hP
  rw [hk, hL] at hd
  rw [hL, hu] at hc
  have h28 : finrank (RatFunc k) HP₃ᴱ = 28 := by omega
  have hZ := finrank_Z4 hm hs hV (alg := alg)
  rw [dH] at hZ
  have hXX : HP₂ᴱ ≤ HP₃ᴱ := MovingFrame.HP_le_succ h0 _ 2
  have hZle : Z4 M alg ≤ HP₃ᴱ ⊓ LinearMap.ker (onSet (Yset M)) :=
    le_inf (Z4_le_HP3 hbin hm) (Z4_le_ker hs)
  have hS : HP₂ᴱ ≤ Kprime M := by
    rw [hK]
    exact MovingFrame.mulP1_mono (MovingFrame.mulP1_Hsp_le _)
  have hU : HP₂ᴱ ⊓ LinearMap.ker (onSet (Yset M)) ≤ R328.Usp M :=
    fun x hx => ⟨hS hx.1, ker_onSet_Y_le hs hx.2⟩
  have eu : Slope.Brent.uDim M = finrank (RatFunc k) (R328.Usp M) := rfl
  have heq : finrank (RatFunc k) HP₂ᴱ + finrank (RatFunc k) (Z4 M alg) =
      finrank (RatFunc k) HP₃ᴱ + finrank (RatFunc k) (R328.Usp M) := by omega
  obtain ⟨e1, e2, e3⟩ := restrict_eq_of_dim_eq (K := RatFunc k) (V := Fin 54 → RatFunc k)
    (W := Fin 54 → RatFunc k) (onSet (Yset M)) hXX hZle hU heq
  have hr := MovingFrame.finrank_map_add_inf_ker (onSet (Yset M)) HP₂ᴱ
  rw [e1, ← eu, hu, hL] at hr
  exact ⟨h28, e1, e2, e3, by omega⟩

/-- `ZMod 2` has binary coefficients. -/
theorem zmod_two_idem : ∀ x : ZMod 2, x * x = x := by decide

/-- The two cases over `F₂`. -/
theorem e11_cases_F2 {alg : BilinearAlgorithm (ZMod 2) 3 2 11 54}
    {M : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 11 54} (hm : Slope.Moves alg M)
    (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) :
    (finrank (RatFunc (ZMod 2)) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M))) = 11 ∧
        finrank (RatFunc (ZMod 2)) (mulP1 (aVec M) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M))))
          = 21) ∨
      (finrank (RatFunc (ZMod 2)) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M))) = 10 ∧
        finrank (RatFunc (ZMod 2)) (mulP1 (aVec M) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M))))
          = 18 ∧ Slope.Brent.uDim M = 2) :=
  e11_cases zmod_two_idem hm hs hP

end E11

end YangBounds.E11Kubik
