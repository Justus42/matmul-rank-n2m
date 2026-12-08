module

public import YangBounds.SlopeConstantInputs

@[expose] public section

/-! # The κ-test modulo `J` and the bound H2 (Lean package 22)

Prose sources: `erkundung/char2-allgemein/chatgpt-diagonalkern-2.md` (RET) §1.1, §2.2, §2.3,
`erkundung/char2-allgemein/chatgpt-gegenlesung-bauplan.md` §2 ((B3) to (B5)),
`erkundung/char2-allgemein/bauplan-rueckkehrkette.md` §2, §4. Frame: the moving frame
`Moves alg M` over `F = k(z)` from package 21, with `𝒟₀ = D0`, `𝒬₀ = Q0V`, `E₀ = E0V`,
`H = f₀(N)`, `W = V0`, `J = span(q)`.

* `kappaJ`: `κ(j) = π(j) − b₀ j` on `J`.
* Goal 1, `hasse_one_add_b0_eq` (characteristic free) and `hasse_one_add_b0_eq_char2` (RET (9)):
  for `x = q_z η ∈ J`, `x^[1] + b₀x = q_z η^[1] ∓ κ(x)` at every index; `kappa_w_sub_w_sharp_mem_J`
  ((B4)): for `f ∈ 𝒟₀` with `w(f) ∈ J`, `κ(w(f)) − w(f^♯) ∈ J`.
* Goal 2, under the hypothesis `KJ`: the map `T : ℳ ∩ H → F^r/J`, `h ↦ [κ(h)]` is linear and
  injective (`T_injective`) and has image in the image of `ℳ` (`range_T_le`); RET (11)
  (`ret11`), RET (12) (`ret12`) and H2 (`H2`). Characteristic two.
* Goal 3, `kj` (RET §2.2, (KJ)): `h ∈ H`, `κ(h) ∈ J` imply `h = 0`, from the full Brent outputs
  and the `Θ`-separation `c_comb_Kprime`. No assumption on the characteristic. `H2_of_moves`:
  H2 without the hypothesis. -/

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open scoped BigOperators

universe u

/-! ## κ and KJ over an arbitrary field -/

section General

variable {K : Type u} [Field K] {m r : ℕ} (M : BilinearAlgorithm K 3 2 m r)

local notation "V" => (Fin r → K)
local notation "H" => S8.f0N
local notation "J" => S4BedingterAusschluss.Jspace

/-- `κ(j) = π(j) − b₀ j` on `J` (RET §1.1). -/
def kappaJ : J M →ₗ[K] V := piJ M - (LinearMap.mulLeft K (bVec M 0)).comp (J M).subtype

theorem kappaJ_apply (x : J M) : kappaJ M x = piJ M x - bVec M 0 * (x : V) := rfl

/-- (Br) in RET §2.2: `bᵢ j − aᵢ π(j) ∈ K′` for `j ∈ J`. -/
theorem b_mul_sub_a_mul_piJ_mem_Kprime (i : Fin 3) (x : J M) :
    bVec M i * (x : V) - aVec M i * piJ M x ∈ Kprime M := by
  obtain ⟨y, hy⟩ := (mem_Jspace M).mp x.2
  rw [piJ_eq M x y hy]
  have h := (Kprime M).neg_mem (C_mem_Kprime M i y)
  rw [neg_sub] at h
  rw [← hy]
  exact h

/-- RET §2.2: `cᵢ j − aᵢ κ(j) = bᵢ j − aᵢ π(j) ∈ K′` for `j ∈ J`. -/
theorem c_mul_sub_a_mul_kappa_mem_Kprime (i : Fin 3) (x : J M) :
    cVec M i * (x : V) - aVec M i * kappaJ M x ∈ Kprime M := by
  have e : cVec M i * (x : V) - aVec M i * kappaJ M x =
      bVec M i * (x : V) - aVec M i * piJ M x := by
    rw [kappaJ_apply, cVec]
    ring
  rw [e]
  exact b_mul_sub_a_mul_piJ_mem_Kprime M i x

variable {M} in
/-- Goal 3, (KJ) in RET §2.2: if `h ∈ H` and `κ(h) ∈ J`, then `h = 0`. No assumption on the
characteristic. -/
theorem kj (hs : Scaled M) (x : J M) (hH : (x : V) ∈ H M) (hk : kappaJ M x ∈ J M) :
    (x : V) = 0 := by
  have hc : cVec M 1 * (x : V) ∈ Kprime M := by
    have e : cVec M 1 * (x : V) =
        (cVec M 1 * (x : V) - aVec M 1 * kappaJ M x) + aVec M 1 * kappaJ M x := by ring
    rw [e]
    exact (Kprime M).add_mem (c_mul_sub_a_mul_kappa_mem_Kprime M 1 x)
      (aVec_mul_mem_Kprime M 1 hk)
  have hK : cVec M 1 * (x : V) + cVec M 2 * 0 ∈ Kprime M := by
    rw [mul_zero, add_zero]
    exact hc
  exact (c_comb_Kprime M hs hH (S8.f0N M).zero_mem hK).1

/-- The statement (KJ), used as a hypothesis in goal 2. -/
def KJ : Prop := ∀ x : J M, (x : V) ∈ H M → kappaJ M x ∈ J M → (x : V) = 0

theorem kj_holds (hs : Scaled M) : KJ M := fun x hH hk => kj hs x hH hk

end General

/-! ## The moving frame -/

section Frame

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r} {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N
local notation "J" => S4BedingterAusschluss.Jspace

/-- The Leibniz rule for `z·P`. -/
theorem hasse_one_z_mul (P : F) : hasse k 1 (z k * P) = z k * hasse k 1 P + P := by
  have h := (hasseDerivation k).leibniz (z k) P
  simp only [smul_eq_mul, hasse_one_eq, hasse_one_z, mul_one] at h
  rw [h]

/-- Goal 1, characteristic free: for `x = q_z η ∈ J`,
`x^[1] + b₀ x = q_z η^[1] − κ(x)` at every index. -/
theorem hasse_one_add_b0_eq (hm : Moves alg M) (x : J M) {η : Fin m → F}
    (he : (x : V) = Q alg η) (t : Fin r) :
    hasse k 1 ((x : V) t) + bVec M 0 t * (x : V) t = Q alg (hv 1 η) t - kappaJ M x t := by
  have hk : kappaJ M x t = pLinear alg η t - bVec M 0 t * (x : V) t := by
    rw [kappaJ_apply, piJ_of_eq_Q hm x he]
    rfl
  rw [hk, he, Q_apply_raw, Q_apply_raw, sub_eq_add_neg, hasse_add, hasse_neg,
    hasse_qRaw, hasse_one_z_mul, hasse_pLinear]
  ring

/-- Goal 1 (RET (9)): in characteristic two, `x^[1] + b₀ x = q_z η^[1] + κ(x)` at every index. -/
theorem hasse_one_add_b0_eq_char2 (hm : Moves alg M) (hTwo : (2 : F) = 0) (x : J M)
    {η : Fin m → F} (he : (x : V) = Q alg η) (t : Fin r) :
    hasse k 1 ((x : V) t) + bVec M 0 t * (x : V) t = Q alg (hv 1 η) t + kappaJ M x t := by
  linear_combination hasse_one_add_b0_eq hm x he t - kappaJ M x t * hTwo

/-- Every vector of `J` is `q_z η` for an input `η`. -/
theorem exists_Q_eq (hm : Moves alg M) (x : J M) : ∃ η : Fin m → F, (x : V) = Q alg η := by
  have h : (x : V) ∈ LinearMap.range (Q alg) := by
    rw [(moving_frame_coordinates hm).2.2.1]
    exact x.2
  obtain ⟨η, hη⟩ := h
  exact ⟨η, hη.symm⟩

/-- Every triple in `H³` has inputs. -/
theorem exists_inputs (hm : Moves alg M) (f : Fin 3 → H M) :
    ∃ ξ : Fin 3 → Fin m → F, ∀ i, (f i : V) = Q alg (ξ i) := by
  have h : ∀ i, ∃ η : Fin m → F, ((⟨f i, famV0_f0N_le_J M (f i).2⟩ : J M) : V) = Q alg η :=
    fun i => exists_Q_eq hm _
  choose ξ hξ using h
  exact ⟨ξ, hξ⟩

/-- Goal 1, (B4): for `f ∈ 𝒟₀` with inputs `ξᵢ`, `f^♯ = g` as in `sharp_mem_D0`, and
`w(f) ∈ J`, the difference `κ(w(f)) − w(f^♯)` lies in `J`. Characteristic two. -/
theorem kappa_w_sub_w_sharp_mem_J (hm : Moves alg M) (hTwo : (2 : F) = 0) {f : Fin 3 → H M}
    (hf : f ∈ D0 M) {ξ : Fin 3 → Fin m → F} (hξ : ∀ i, (f i : V) = Q alg (ξ i))
    {g : Fin 3 → H M} (hg : g ∈ D0 M) (hgv : ∀ i, (g i : V) = Q alg (hv 1 (ξ i)))
    (hj : jDiag M f ∈ J30 M) (hjg : jDiag M g ∈ J30 M) (x : J M)
    (hx : (x : V) = brentQ M ⟨_, hj⟩) :
    kappaJ M x - brentQ M ⟨_, hjg⟩ ∈ J M := by
  obtain ⟨η, hη⟩ := exists_Q_eq hm x
  have e : kappaJ M x - brentQ M ⟨_, hjg⟩ = -Q alg (hv 1 η) := by
    funext t
    have e1 := hasse_one_add_b0_eq_char2 hm hTwo x hη t
    have e2 := nabla_w hm hTwo hf hξ hg hgv hj hjg t
    rw [← hx] at e2
    simp only [Pi.sub_apply, Pi.neg_apply]
    linear_combination e2 - e1
  rw [e]
  exact (J M).neg_mem (hm.Q_mem _)

/-! ### The linear map `w` on `𝒟₀` and `ℳ` -/

theorem jDiag_mem_J30_of_mem_D0 {f : Fin 3 → H M} (hf : f ∈ D0 M) : jDiag M f ∈ J30 M :=
  ((mem_DEprime.mp (mem_D0.mp hf).1).2.2.2).fst

variable (M) in
/-- `f ↦ j(f)` on `𝒟₀`. -/
def jDiagD0 : D0 M →ₗ[F] J30 M where
  toFun f := ⟨jDiag M f, jDiag_mem_J30_of_mem_D0 f.2⟩
  map_add' f g := Subtype.ext (jDiag_add (f : Fin 3 → H M) g)
  map_smul' c f := Subtype.ext (jDiag_smul c (f : Fin 3 → H M))

variable (M) in
/-- The second error `w = brentQ ∘ j` on `𝒟₀`. -/
def wD0 : D0 M →ₗ[F] V := (brentQ M).comp (jDiagD0 M)

variable (M) in
/-- `ℳ = span w(𝒟₀)`, the range of the linear map `w` on `𝒟₀`. -/
def Mw : Submodule F V := LinearMap.range (wD0 M)

theorem wD0_apply (f : D0 M) :
    wD0 M f = brentQ M ⟨jDiag M f, jDiag_mem_J30_of_mem_D0 f.2⟩ := rfl

/-- `ℳ ⊆ 𝒬₀` (RET (8)). Characteristic two. -/
theorem Mw_le_Q0V (hm : Moves alg M) (hTwo : (2 : F) = 0) : Mw M ≤ Q0V M := by
  rintro _ ⟨f, rfl⟩
  obtain ⟨ξ, hξ⟩ := exists_inputs hm (f : Fin 3 → H M)
  exact w_mem_Q0V hm hTwo f.2 hξ _

theorem Mw_inf_H_le_J : Mw M ⊓ H M ≤ J M := inf_le_right.trans (famV0_f0N_le_J M)

variable (M) in
/-- Goal 2: `T : ℳ ∩ H → F^r/J`, `h ↦ [κ(h)]`. -/
def T : ↥(Mw M ⊓ H M) →ₗ[F] V ⧸ J M :=
  (J M).mkQ ∘ₗ kappaJ M ∘ₗ Submodule.inclusion Mw_inf_H_le_J

theorem T_apply (h : ↥(Mw M ⊓ H M)) :
    T M h = (J M).mkQ (kappaJ M (Submodule.inclusion Mw_inf_H_le_J h)) := rfl

/-- Goal 2: under (KJ), `T` is injective. -/
theorem T_injective (hKJ : KJ M) : Function.Injective (T M) := by
  rw [← LinearMap.ker_eq_bot, Submodule.eq_bot_iff]
  intro h hh
  rw [LinearMap.mem_ker, T_apply, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero] at hh
  have h0 := hKJ (Submodule.inclusion Mw_inf_H_le_J h) (Submodule.mem_inf.mp h.2).2 hh
  exact Subtype.ext h0

/-- Goal 2: the image of `T` lies in the image of `ℳ` in `F^r/J`. The preimage `f` is chosen,
not linear in `h`. Characteristic two. -/
theorem range_T_le (hm : Moves alg M) (hTwo : (2 : F) = 0) :
    LinearMap.range (T M) ≤ (Mw M).map (J M).mkQ := by
  rintro _ ⟨h, rfl⟩
  obtain ⟨f, hf⟩ := (Submodule.mem_inf.mp h.2).1
  obtain ⟨ξ, hξ⟩ := exists_inputs hm (f : Fin 3 → H M)
  obtain ⟨g, hg, hgv⟩ := sharp_mem_D0 hm hTwo f.2 hξ
  refine ⟨wD0 M ⟨g, hg⟩, ⟨⟨g, hg⟩, rfl⟩, ?_⟩
  rw [T_apply, eq_comm, Submodule.mkQ_apply, Submodule.mkQ_apply, Submodule.Quotient.eq]
  exact kappa_w_sub_w_sharp_mem_J hm hTwo f.2 hξ hg hgv _ _ _ hf.symm

/-- Goal 2, first half of RET (11): `r_H ≤ dim(ℳ/(ℳ ∩ J))`, under (KJ). Characteristic two. -/
theorem rH_le_map_mkQ (hm : Moves alg M) (hTwo : (2 : F) = 0) (hKJ : KJ M) :
    finrank F ↥(Mw M ⊓ H M) ≤ finrank F ↥((Mw M).map (J M).mkQ) := by
  rw [← LinearMap.finrank_range_of_inj (T_injective hKJ)]
  exact Submodule.finrank_mono (range_T_le hm hTwo)

/-- `dim(ℳ/(ℳ ∩ J)) = r_w − dim(ℳ ∩ J)`. -/
theorem finrank_map_mkQ_add :
    finrank F ↥((Mw M).map (J M).mkQ) + finrank F ↥(Mw M ⊓ J M) = finrank F ↥(Mw M) := by
  have h := YangN3Teil3.finrank_map_add_finrank_inf_ker (J M).mkQ (Mw M)
  rwa [Submodule.ker_mkQ] at h

/-- Goal 2, RET (11): `r_H ≤ r_w − r_H`, under (KJ). Characteristic two. -/
theorem ret11 (hm : Moves alg M) (hTwo : (2 : F) = 0) (hKJ : KJ M) :
    finrank F ↥(Mw M ⊓ H M) ≤ finrank F ↥(Mw M) - finrank F ↥(Mw M ⊓ H M) := by
  have h1 := rH_le_map_mkQ hm hTwo hKJ
  have h2 := finrank_map_mkQ_add (M := M)
  have h3 : finrank F ↥(Mw M ⊓ H M) ≤ finrank F ↥(Mw M ⊓ J M) :=
    Submodule.finrank_mono (le_inf inf_le_left Mw_inf_H_le_J)
  omega

variable (M) in
/-- `α = dim E₀ − dim(E₀ ∩ W)`, the codimension of `E₀ ∩ W` in `E₀`. -/
def alphaE : ℕ := finrank F ↥(E0V M) - finrank F ↥(E0V M ⊓ V0 M)

theorem E0V_le_J : E0V M ≤ J M := by
  rintro _ ⟨h, -, rfl⟩
  exact famV0_f0N_le_J M h.2

/-- For `x ∈ W`, `aᵢ² x ∈ J`. -/
theorem a_sq_mul_mem_J (hs : Scaled M) (i : Fin 3) (hi : i ≠ 0) {x : V} (hx : x ∈ V0 M) :
    aVec M i * aVec M i * x ∈ J M := by
  have hax : aVec M i * x ∈ H M := by
    obtain ⟨⟨_, h1⟩, h2⟩ := hx
    fin_cases i
    · exact absurd rfl hi
    · exact h1
    · exact h2
  rw [mul_assoc]
  exact a_mul_H_mem_J M hs i ⟨_, hax⟩

/-- `dim [aᵢ² E₀] ≤ α` in `F^r/J`, for `i ≠ 0`. -/
theorem finrank_map_a_sq_le (hs : Scaled M) (i : Fin 3) (hi : i ≠ 0) :
    finrank F ↥(((E0V M).map (LinearMap.mulLeft F (aVec M i * aVec M i))).map (J M).mkQ) ≤
      alphaE M := by
  rw [← Submodule.map_comp]
  set φ := (J M).mkQ ∘ₗ LinearMap.mulLeft F (aVec M i * aVec M i)
  have h := YangN3Teil3.finrank_map_add_finrank_inf_ker φ (E0V M)
  have hle : E0V M ⊓ V0 M ≤ E0V M ⊓ LinearMap.ker φ := by
    refine le_inf inf_le_left fun x hx => ?_
    rw [LinearMap.mem_ker, LinearMap.comp_apply, LinearMap.mulLeft_apply, Submodule.mkQ_apply,
      Submodule.Quotient.mk_eq_zero]
    exact a_sq_mul_mem_J hs i hi (Submodule.mem_inf.mp hx).2
  have h2 := Submodule.finrank_mono hle
  unfold alphaE
  omega

/-- Goal 2, RET (12): the image of `𝒬₀` in `F^r/J` has dimension at most `2α`. -/
theorem ret12 (hm : Moves alg M) :
    finrank F ↥((Q0V M).map (J M).mkQ) ≤ 2 * alphaE M := by
  have hs := scaled_of_moves hm
  have h0 : (E0V M).map (J M).mkQ = ⊥ := by
    rw [eq_bot_iff, Submodule.map_le_iff_le_comap, Submodule.comap_bot, Submodule.ker_mkQ]
    exact E0V_le_J
  rw [Q0V, Submodule.map_sup, Submodule.map_sup, h0, bot_sup_eq]
  have h1 := finrank_map_a_sq_le hs 1 (by decide)
  have h2 := finrank_map_a_sq_le hs 2 (by decide)
  have h3 := Submodule.finrank_add_le_finrank_add_finrank
    (((E0V M).map (LinearMap.mulLeft F (aVec M 1 * aVec M 1))).map (J M).mkQ)
    (((E0V M).map (LinearMap.mulLeft F (aVec M 2 * aVec M 2))).map (J M).mkQ)
  omega

/-- Goal 2, H2: `r_H ≤ 2α`, under (KJ). Characteristic two. -/
theorem H2 (hm : Moves alg M) (hTwo : (2 : F) = 0) (hKJ : KJ M) :
    finrank F ↥(Mw M ⊓ H M) ≤ 2 * alphaE M := by
  have h1 := rH_le_map_mkQ hm hTwo hKJ
  have h2 : finrank F ↥((Mw M).map (J M).mkQ) ≤ finrank F ↥((Q0V M).map (J M).mkQ) :=
    Submodule.finrank_mono (Submodule.map_mono (Mw_le_Q0V hm hTwo))
  have h3 := ret12 hm
  omega

/-- Goal 3 applied: RET (11) without the hypothesis (KJ). Characteristic two. -/
theorem ret11_of_moves (hm : Moves alg M) (hTwo : (2 : F) = 0) :
    finrank F ↥(Mw M ⊓ H M) ≤ finrank F ↥(Mw M) - finrank F ↥(Mw M ⊓ H M) :=
  ret11 hm hTwo (kj_holds M (scaled_of_moves hm))

/-- Goal 3 applied: H2 without the hypothesis (KJ). Characteristic two. -/
theorem H2_of_moves (hm : Moves alg M) (hTwo : (2 : F) = 0) :
    finrank F ↥(Mw M ⊓ H M) ≤ 2 * alphaE M :=
  H2 hm hTwo (kj_holds M (scaled_of_moves hm))

end Frame

#print axioms kappaJ_apply
#print axioms b_mul_sub_a_mul_piJ_mem_Kprime
#print axioms c_mul_sub_a_mul_kappa_mem_Kprime
#print axioms kj
#print axioms kj_holds
#print axioms hasse_one_z_mul
#print axioms hasse_one_add_b0_eq
#print axioms hasse_one_add_b0_eq_char2
#print axioms exists_Q_eq
#print axioms exists_inputs
#print axioms kappa_w_sub_w_sharp_mem_J
#print axioms Mw_le_Q0V
#print axioms T_injective
#print axioms range_T_le
#print axioms rH_le_map_mkQ
#print axioms finrank_map_mkQ_add
#print axioms ret11
#print axioms a_sq_mul_mem_J
#print axioms finrank_map_a_sq_le
#print axioms ret12
#print axioms H2
#print axioms ret11_of_moves
#print axioms H2_of_moves

end YangBounds.Slope.Brent
