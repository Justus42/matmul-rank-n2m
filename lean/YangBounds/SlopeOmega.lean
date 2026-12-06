module

public import YangBounds.SlopeHasse
public import YangBounds.SlopeGrowthTwo
public import YangBounds.YangN3

@[expose] public section

/-! # The Ω-projection bound and the slope 198/41 in every characteristic

Step 1 (`omega_projection_bound`): in a fixed scaled frame the image of `K^Ω` modulo `K″`
has dimension at most `g + d`. For a direction `λ` with `c_λ ≠ 0` on `Ω` we have
`K^Ω ⊆ c_λ·V`, and `V = K′ + span{aᵢ p_k}`. On `K′` the projected `c_λ`-image costs `g + d`
(as in `projected_direction_bound`), and `P(c_λ aᵢ p_k) = -P(a_λ aᵢ b₀ p_k)` lies in the
`d`-dimensional space `P(a_λ K″)`. This is the primal form of the duality argument.

Step 2: in the moving frame the second directional error on the kernel of the first lies in
`S ⊓ U` (from `moving_second_brent_range'`), hence `p_λ ≤ g + d` and `σ ≤ g + 2d`. The identity
`c²h = (c + a b₀) u(h) - b₀ u(a h) + w(a h) - a w(h)` and `c_comb_injective` give
`s ≤ 2(ε + σ) ≤ 4g + 8d`.

Step 3: with DIM2 this gives `198 m ≤ 41 r`, and the rank bridge of packages 8, 9 and 12
gives `198 m ≤ 41 R_K(⟨3,2,m⟩)` over every field. No assumption on `2`. -/

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open R328 (Dsp Gmap cLam lVec Usp)
open scoped BigOperators

universe u

section Fixed

variable {K : Type u} [Field K] {m r : ℕ}
variable (M : BilinearAlgorithm K 3 2 m r)

local notation "V" => (Fin r → K)
local notation "J" => S4BedingterAusschluss.Jspace
local notation "S" => subP1 M (S4BedingterAusschluss.Jspace M)

/-! ### Copies of private lemmas from `SlopeBrentFixed` -/

private theorem Z_le_Kpp' (hs : Scaled M) : Z M ≤ Kpp M := by
  rintro _ ⟨j, hj, rfl⟩
  simpa only [decomp_aVec_zero M hs, one_mul] using (k1 M hs).1 j hj 0

private theorem finrank_Kprime_sup_Z' (hs : Scaled M) :
    finrank K ↥(Kprime M ⊔ Z M) = finrank K (Kprime M) + finrank K (J30 M) := by
  obtain ⟨-, -, -, hinj, hdisj, -, -⟩ := decomp_gen M hs
  have hZ : finrank K (Z M) = finrank K (J30 M) := by
    rw [Z, ← LinearMap.range_domRestrict]
    exact LinearMap.finrank_range_of_inj (fun j j' he => Subtype.ext (hinj j.2 j'.2 he))
  have hf := Submodule.finrank_sup_add_finrank_inf_eq (Kprime M) (Z M)
  have hd : Disjoint (Kprime M) (Z M) := hdisj.symm
  rw [hd.eq_bot, finrank_bot, add_zero, hZ] at hf
  exact hf

/-- `dim P(a_λ K″) ≤ d` (copy of the private `projected_l_dim`). -/
theorem projected_l_dim' (hs : Scaled M) (l : Fin 2 → K) :
    (finrank K (image M (lVec M l) (Kpp M)) : ℤ) ≤ d M := by
  have hl (v : V) (h1 : aVec M 1 * v ∈ Kpp M) (h2 : aVec M 2 * v ∈ Kpp M) :
      lVec M l * v ∈ Kpp M := by
    rw [lVec, add_mul, smul_mul_assoc, smul_mul_assoc]
    exact (Kpp M).add_mem ((Kpp M).smul_mem _ h1) ((Kpp M).smul_mem _ h2)
  have hker : Kprime M ⊔ Z M ≤ LinearMap.ker (projectedMul M (lVec M l)) := by
    refine sup_le ?_ ?_
    · intro v hv
      apply (Submodule.Quotient.mk_eq_zero (Kpp M)).2
      exact hl v (decomp_mul_mem_Kpp M hs 1 hv) (decomp_mul_mem_Kpp M hs 2 hv)
    · rintro _ ⟨j, hj, rfl⟩
      apply (Submodule.Quotient.mk_eq_zero (Kpp M)).2
      exact hl _ ((k1 M hs).1 j hj 1) ((k1 M hs).1 j hj 2)
  have hle := Submodule.finrank_mono
    (le_inf (sup_le (decomp_Kprime_le_Kpp M) (Z_le_Kpp' M hs)) hker)
  rw [finrank_Kprime_sup_Z' M hs] at hle
  have h := YangN3Teil3.finrank_map_add_finrank_inf_ker (projectedMul M (lVec M l)) (Kpp M)
  change finrank K (image M (lVec M l) (Kpp M)) + _ = _ at h
  unfold d
  omega

/-! ### Step 1 -/

/-- `P(c_λ·aᵢ·p_k) ∈ P(a_λ K″)`: `c_λ aᵢ p = aᵢ (b_λ p) - a_λ (aᵢ b₀ p)` with `b_λ p ∈ K′`. -/
theorem projected_c_mul_ap (hs : Scaled M) (l : Fin 2 → K) (i : Fin 3) (k : Fin m) :
    projectedMul M (cLam M l) (aVec M i * pVec M k) ∈ image M (lVec M l) (Kpp M) := by
  obtain ⟨-, hbp, -⟩ := brent_groups_gen M hs
  let w : V := aVec M i * (bVec M 0 * pVec M k)
  have hw : w ∈ Kpp M := decomp_mul_mem_Kpp M hs i (hbp 0 k)
  have hbl : l 0 • (bVec M 1 * pVec M k) + l 1 • (bVec M 2 * pVec M k) ∈ Kprime M :=
    (Kprime M).add_mem ((Kprime M).smul_mem _ (hbp 1 k)) ((Kprime M).smul_mem _ (hbp 2 k))
  have hfirst := decomp_mul_mem_Kpp M hs i hbl
  refine ⟨-w, (Kpp M).neg_mem hw, ?_⟩
  change P M (lVec M l * -w) = P M (cLam M l * (aVec M i * pVec M k))
  apply sub_eq_zero.mp
  rw [← map_sub]
  apply (Submodule.Quotient.mk_eq_zero (Kpp M)).2
  have he : lVec M l * -w - cLam M l * (aVec M i * pVec M k) =
      -(aVec M i * (l 0 • (bVec M 1 * pVec M k) + l 1 • (bVec M 2 * pVec M k))) := by
    funext t
    simp only [w, lVec, cLam, cVec, Pi.add_apply, Pi.sub_apply, Pi.neg_apply, Pi.mul_apply,
      Pi.smul_apply, smul_eq_mul]
    ring
  rw [he]
  exact (Kpp M).neg_mem hfirst

/-- The projected `c_λ`-image of the whole space costs at most `g + d`. -/
theorem projected_c_top_bound (hs : Scaled M) (l : Fin 2 → K) :
    (finrank K (image M (cLam M l) ⊤) : ℤ) ≤ g M + d M := by
  obtain ⟨G₀, hG₀⟩ := (subP1 M (J M)).exists_isCompl
  let G := G₀ ⊓ Kprime M
  have hSG : S ⊔ G = Kprime M := by
    change S ⊔ G₀ ⊓ Kprime M = Kprime M
    rw [← sup_inf_assoc_of_le _ (syzygy_dimension M hs).1, hG₀.sup_eq_top, top_inf_eq]
  have hGdim : (finrank K G : ℤ) = g M := by
    have hDisj : Disjoint S G := hG₀.disjoint.mono_right inf_le_left
    have h := Submodule.finrank_sup_add_finrank_inf_eq S G
    rw [hSG, hDisj.eq_bot, finrank_bot, add_zero] at h
    change finrank K (Kprime M) = finrank K (subP1 M (J M)) + finrank K G at h
    unfold g
    omega
  let R := image M (lVec M l) (Kpp M) ⊔ image M (cLam M l) G
  have hK : image M (cLam M l) (Kprime M) ≤ R := by
    rw [← hSG, image, Submodule.map_sup]
    exact sup_le_sup (projected_direction_on_S M hs l) le_rfl
  obtain ⟨-, -, hap, -, hgen, -⟩ := brent_groups_gen M hs
  have hT : image M (cLam M l)
      (Submodule.span K (Set.range fun ik : Fin 3 × Fin m => bVec M ik.1 * qVec M ik.2)) ≤ R := by
    rw [image, Submodule.map_span, Submodule.span_le]
    rintro _ ⟨_, ⟨ik, rfl⟩, rfl⟩
    have he : bVec M ik.1 * qVec M ik.2 =
        aVec M ik.1 * pVec M ik.2 - (aVec M ik.1 * pVec M ik.2 - bVec M ik.1 * qVec M ik.2) := by
      abel
    change projectedMul M (cLam M l) (bVec M ik.1 * qVec M ik.2) ∈ R
    rw [he, map_sub]
    exact R.sub_mem (le_sup_left (a := image M (lVec M l) (Kpp M))
        (projected_c_mul_ap M hs l ik.1 ik.2))
      (hK ⟨_, hap ik.1 ik.2, rfl⟩)
  have hTop : image M (cLam M l) ⊤ ≤ R := by
    rw [← hgen, image, Submodule.map_sup]
    exact sup_le hK hT
  have hi := Submodule.finrank_mono hTop
  have hs' := Submodule.finrank_add_le_finrank_add_finrank
    (image M (lVec M l) (Kpp M)) (image M (cLam M l) G)
  have hg := Submodule.finrank_map_le (projectedMul M (cLam M l)) G
  change finrank K (image M (cLam M l) G) ≤ finrank K G at hg
  have hd := projected_l_dim' M hs l
  change finrank K (image M (cLam M l) ⊤) ≤
    finrank K ↥(image M (lVec M l) (Kpp M) ⊔ image M (cLam M l) G) at hi
  omega

/-- `K^Ω ⊆ c_λ·V` when `c_λ` does not vanish on `Ω`. -/
theorem omega_le_c_image (l : Fin 2 → K) (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0) :
    (KOn (Om M)).map (P M) ≤ image M (cLam M l) ⊤ := by
  rintro _ ⟨v, hv, rfl⟩
  refine ⟨fun t => v t / cLam M l t, Submodule.mem_top, ?_⟩
  change P M (cLam M l * fun t => v t / cLam M l t) = P M v
  congr 1
  funext t
  change cLam M l t * (v t / cLam M l t) = v t
  by_cases hc : cLam M l t = 0
  · have ht : t ∉ Om M := fun ht => hnz t ht hc
    rw [hc, mem_KOn.mp hv t ht, zero_mul]
  · exact mul_div_cancel₀ _ hc

/-- Step 1 with an explicit direction: `dim P(K^Ω) ≤ g + d`. -/
theorem omega_projection_bound_of_dir (hs : Scaled M) (l : Fin 2 → K)
    (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0) :
    (finrank K ((KOn (Om M)).map (P M)) : ℤ) ≤ g M + d M := by
  have h := Submodule.finrank_mono (omega_le_c_image M l hnz)
  have hb := projected_c_top_bound M hs l
  omega

/-- Step 1 (`omega_projection_bound`): in a scaled frame over an infinite field,
`dim P(K^Ω) ≤ g + d`. No assumption on the characteristic, no fibre property. -/
theorem omega_projection_bound [Infinite K] (hs : Scaled M) :
    (finrank K ((KOn (Om M)).map (P M)) : ℤ) ≤ g M + d M := by
  obtain ⟨t, hgood⟩ := exists_good_direction M (k := K) hs
  exact omega_projection_bound_of_dir M hs _ hgood.1

/-! ### Fixed-frame parts of step 2 -/

/-- A subspace of `S` costs at most `d` more than its projected `b₀`-image
(copy of the private `projected_error_budget`). -/
theorem projected_error_budget' (hs : Scaled M) (E : Submodule K V) (hE : E ≤ S)
    (C : Submodule K (V ⧸ Kpp M)) (hC : E.map (projectedMul M (bVec M 0)) ≤ C) :
    (finrank K E : ℤ) ≤ finrank K C + d M := by
  have hS := (syzygy_dimension M hs).1
  have hK : E ⊓ LinearMap.ker (projectedMul M (bVec M 0)) ≤ S ⊓ L0 M := by
    intro w hw
    have hu : w ∈ S := hE hw.1
    have hzero : P M (bVec M 0 * w) = 0 := hw.2
    exact ⟨hu, hS hu, (Submodule.Quotient.mk_eq_zero (Kpp M)).1 hzero⟩
  have hKer := Submodule.finrank_mono hK
  have hImage := Submodule.finrank_mono hC
  have hRank := YangN3Teil3.finrank_map_add_finrank_inf_ker (projectedMul M (bVec M 0)) E
  have hL1 : (finrank K ↥(S ⊓ L0 M) : ℤ) = d M := finrank_S_inf_L0 M hs
  omega

/-- `b₀·U ⊆ K^Ω`, so the projected `b₀`-image of a subspace of `U` lies in `P(K^Ω)`. -/
theorem b0_image_Usp_le (E : Submodule K V) (hE : E ≤ Usp M) :
    image M (bVec M 0) E ≤ (KOn (Om M)).map (P M) := by
  rintro _ ⟨w, hw, rfl⟩
  refine ⟨bVec M 0 * w, mem_KOn.mpr fun t ht => ?_, rfl⟩
  change bVec M 0 t * w t = 0
  rw [mem_KOn.mp (hE hw).2 t ht, mul_zero]

/-- The rank of a pair map (copy of the private `finrank_pair_eq`). -/
theorem finrank_pair_eq' {A : Type u} [AddCommGroup A] [Module K A] (f g : A →ₗ[K] V) :
    finrank K (LinearMap.range (f.prod g)) =
      finrank K (LinearMap.range f) + finrank K ((LinearMap.ker f).map g) := by
  let B := LinearMap.range (f.prod g)
  let first := LinearMap.fst K V V
  let second := LinearMap.snd K V V
  let N := B ⊓ LinearMap.ker first
  have hfirst : B.map first = LinearMap.range f := by
    change (LinearMap.range (f.prod g)).map first = _
    rw [← LinearMap.range_comp]
    rfl
  have hsecond : N.map second = (LinearMap.ker f).map g := by
    apply le_antisymm
    · rintro w ⟨p, hp, rfl⟩
      obtain ⟨h, rfl⟩ : p ∈ B := hp.1
      exact ⟨h, hp.2, rfl⟩
    · rintro _ ⟨h, hh, rfl⟩
      exact ⟨(f.prod g) h, ⟨LinearMap.mem_range_self _ _, hh⟩, rfl⟩
  have hinj : Function.Injective (second.domRestrict N) := by
    intro x y he
    have hx : (x : V × V).1 = 0 := x.2.2
    have hy : (y : V × V).1 = 0 := y.2.2
    exact Subtype.ext (Prod.ext (hx.trans hy.symm) he)
  have hdim : finrank K N = finrank K ((LinearMap.ker f).map g) := by
    rw [← hsecond, ← LinearMap.range_domRestrict]
    exact (LinearMap.finrank_range_of_inj hinj).symm
  have h := YangN3Teil3.finrank_map_add_finrank_inf_ker first B
  change _ + finrank K N = finrank K B at h
  rw [hfirst, hdim] at h
  exact h.symm

/-- The directional input `a_λ·h` for `h ∈ V₀`. -/
theorem lVec_mul_mem_f0N (l : Fin 2 → K) {h : V} (hh : h ∈ V0 M) :
    lVec M l * h ∈ S8.f0N M := by
  obtain ⟨-, h1, h2⟩ := (famV0_mem_V0 M).mp hh
  have e : lVec M l * h = l 0 • (aVec M 1 * h) + l 1 • (aVec M 2 * h) := by
    funext t
    simp only [lVec, Pi.mul_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
    ring
  rw [e]
  exact (S8.f0N M).add_mem ((S8.f0N M).smul_mem _ h1) ((S8.f0N M).smul_mem _ h2)

/-- The embedding of `V₀` in the enlarged directional domain. -/
def v0ToHLambda (l : Fin 2 → K) : V0 M →ₗ[K] HLambda M l :=
  Submodule.inclusion ((famV0_V0_le_f0N M).trans (f0N_le_HLambda M l))

/-- `h ↦ a_λ·h` from `V₀` to the enlarged directional domain. -/
def v0MulToHLambda (l : Fin 2 → K) : V0 M →ₗ[K] HLambda M l :=
  ((LinearMap.mulLeft K (lVec M l)).comp (V0 M).subtype).codRestrict (HLambda M l)
    (fun h => f0N_le_HLambda M l (lVec_mul_mem_f0N M l h.2))

/-- The identity (23): `c²h = (c + a b₀) u(h) - b₀ u(a h) + w(a h) - a w(h)` on `V₀`. -/
theorem c_square_identity (l : Fin 2 → K) (h : V0 M) :
    cLam M l * cLam M l * (h : V) =
      (cLam M l + lVec M l * bVec M 0) * directionalU M l (v0ToHLambda M l h) -
        bVec M 0 * directionalU M l (v0MulToHLambda M l h) +
        directionalW M l (v0MulToHLambda M l h) -
        lVec M l * directionalW M l (v0ToHLambda M l h) := by
  have hπ : piBase M l (v0MulToHLambda M l h) = piAlong M l (v0ToHLambda M l h) := rfl
  change _ = (cLam M l + lVec M l * bVec M 0) *
      (piAlong M l (v0ToHLambda M l h) - lVec M l * piBase M l (v0ToHLambda M l h) +
        cLam M l * (h : V)) -
    bVec M 0 * (piAlong M l (v0MulToHLambda M l h) -
      lVec M l * piBase M l (v0MulToHLambda M l h) + cLam M l * (lVec M l * (h : V))) +
    (bVec M 0 * piAlong M l (v0MulToHLambda M l h) -
      (lVec M l * bVec M 0 + cLam M l) * piBase M l (v0MulToHLambda M l h)) -
    lVec M l * (bVec M 0 * piAlong M l (v0ToHLambda M l h) -
      (lVec M l * bVec M 0 + cLam M l) * piBase M l (v0ToHLambda M l h))
  rw [hπ]
  ring

/-- With `c_λ ≠ 0` on `Ω`, the four directional errors at `h` and `a_λ h` determine `h ∈ V₀`. -/
theorem v0_four_errors_injective (hs : Scaled M) (l : Fin 2 → K)
    (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0) (h : V0 M)
    (h1 : directionalF M l (v0ToHLambda M l h) = 0)
    (h2 : directionalF M l (v0MulToHLambda M l h) = 0) : h = 0 := by
  have hu1 : directionalU M l (v0ToHLambda M l h) = 0 := congrArg Prod.fst h1
  have hw1 : directionalW M l (v0ToHLambda M l h) = 0 := congrArg Prod.snd h1
  have hu2 : directionalU M l (v0MulToHLambda M l h) = 0 := congrArg Prod.fst h2
  have hw2 : directionalW M l (v0MulToHLambda M l h) = 0 := congrArg Prod.snd h2
  have hc := c_square_identity M l h
  rw [hu1, hw1, hu2, hw2] at hc
  simp only [mul_zero, sub_zero, add_zero] at hc
  have hc1 : cVec M 1 * (h : V) + cVec M 2 * (0 : V) = 0 := by
    funext t
    rw [mul_zero, add_zero]
    change cVec M 1 t * (h : V) t = 0
    by_cases ht : t ∈ Om M
    · have ht' := congrFun hc t
      change cLam M l t * cLam M l t * (h : V) t = 0 at ht'
      have hct := hnz t ht
      rcases mul_eq_zero.mp ht' with h0 | h0
      · exact (hct (mul_self_eq_zero.mp h0)).elim
      · rw [h0, mul_zero]
    · have hy := (R328.fas_mem_Y_or_Om M hs t).resolve_right ht
      have hAt := ((scaled_basics_gen M hs).2.2.2.2 t).mp (satzG_mem_Yset.mp hy)
      rw [hAt.1, zero_mul]
  have hzero := (c_comb_injective M hs (famV0_V0_le_f0N M h.2) ((S8.f0N M).zero_mem) hc1).1
  exact Subtype.ext hzero

/-- `s ≤ 2·rank(u_λ, w_λ)` for a direction with `c_λ ≠ 0` on `Ω`. -/
theorem s_le_two_pair_rank (hs : Scaled M) (l : Fin 2 → K)
    (hnz : ∀ t ∈ Om M, cLam M l t ≠ 0) :
    finrank K (V0 M) ≤ 2 * finrank K (LinearMap.range (directionalF M l)) := by
  let R := LinearMap.range (directionalF M l)
  let f₁ : V0 M →ₗ[K] R :=
    ((directionalF M l).comp (v0ToHLambda M l)).codRestrict R (fun _ => LinearMap.mem_range_self _ _)
  let f₂ : V0 M →ₗ[K] R :=
    ((directionalF M l).comp (v0MulToHLambda M l)).codRestrict R
      (fun _ => LinearMap.mem_range_self _ _)
  have hinj : Function.Injective (f₁.prod f₂) := by
    rw [← LinearMap.ker_eq_bot, eq_bot_iff]
    intro h hh
    have he : (f₁.prod f₂) h = 0 := hh
    have e1 : directionalF M l (v0ToHLambda M l h) = 0 :=
      congrArg Subtype.val (congrArg Prod.fst he)
    have e2 : directionalF M l (v0MulToHLambda M l h) = 0 :=
      congrArg Subtype.val (congrArg Prod.snd he)
    exact (Submodule.mem_bot K).mpr (v0_four_errors_injective M hs l hnz h e1 e2)
  have h := LinearMap.finrank_le_finrank_of_injective hinj
  rw [Module.finrank_prod] at h
  change finrank K (V0 M) ≤ finrank K R + finrank K R at h
  show finrank K (V0 M) ≤ 2 * finrank K R
  omega

end Fixed

/-! ### Step 2 in the moving frame -/

section Moving

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r} {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)

/-- The directional Hasse inclusion `W_λ = w_λ(ker u_λ) ⊆ S ⊓ U`, for every direction,
without an assumption on the characteristic. -/
theorem directional_second_mem (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) :
    (LinearMap.ker (directionalU M l)).map (directionalW M l) ≤
      subP1 M (S4BedingterAusschluss.Jspace M) ⊓ Usp M := by
  rintro _ ⟨h, hh, rfl⟩
  have hf := directional_factor M hs l h
  have hu : brentU M (directionSyzygy M l h) = 0 := by
    have h1 := congrArg Prod.fst hf
    change directionalU M l h = -brentU M (directionSyzygy M l h) at h1
    have hz : directionalU M l h = 0 := hh
    rw [hz] at h1
    exact neg_eq_zero.mp h1.symm
  have hw : directionalW M l h = -brentQ M (directionSyzygy M l h) := congrArg Prod.snd hf
  have hmem := moving_second_brent_range' hm hs ⟨directionSyzygy M l h, hu, rfl⟩
  rw [hw]
  exact (subP1 M (S4BedingterAusschluss.Jspace M) ⊓ Usp M).neg_mem hmem

/-- `p_λ = dim P(b₀ W_λ) ≤ g + d`, for every direction. -/
theorem p_lambda_bound (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) :
    (finrank F (image M (bVec M 0)
      ((LinearMap.ker (directionalU M l)).map (directionalW M l))) : ℤ) ≤ g M + d M := by
  let : Infinite F := infinite_ratFunc k
  have hle := b0_image_Usp_le M _ ((directional_second_mem hm hs l).trans inf_le_right)
  have h := Submodule.finrank_mono hle
  have hb := omega_projection_bound M hs
  omega

/-- `σ = dim W_λ ≤ g + 2d`, for every direction. -/
theorem sigma_bound (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) :
    (finrank F ((LinearMap.ker (directionalU M l)).map (directionalW M l)) : ℤ) ≤
      g M + 2 * d M := by
  have hW := directional_second_mem hm hs l
  have h := projected_error_budget' M hs _ (hW.trans inf_le_left)
    (image M (bVec M 0) ((LinearMap.ker (directionalU M l)).map (directionalW M l))) le_rfl
  have hp := p_lambda_bound hm hs l
  omega

/-- The pair rank `ε + σ ≤ 2g + 4d`, for every direction. -/
theorem pair_rank_bound (hm : Moves alg M) (hs : Scaled M) (l : Fin 2 → F) :
    (finrank F (LinearMap.range (directionalF M l)) : ℤ) ≤ 2 * g M + 4 * d M := by
  have he := finrank_pair_eq' (directionalU M l) (directionalW M l)
  have hε := moving_direction_bound hm hs l
  have hσ := sigma_bound hm hs l
  unfold epsilon at hε
  change finrank F (LinearMap.range (directionalF M l)) = _ at he
  omega

/-- `s ≤ 4g + 8d` in the moving frame, without an assumption on the characteristic and
without the fibre property. -/
theorem s_bound (hm : Moves alg M) (hs : Scaled M) : s M ≤ 4 * g M + 8 * d M := by
  let : Infinite F := infinite_ratFunc k
  obtain ⟨t, hgood⟩ := exists_good_direction M (k := F) hs
  have h := s_le_two_pair_rank M hs _ hgood.1
  have hp := pair_rank_bound hm hs ![1, algebraMap F F t]
  unfold s
  omega

/-- Step 3, moving frame: `198 m ≤ 41 r`. -/
theorem slope_198_41_moving (hm : Moves alg M) (hs : Scaled M) :
    198 * (m : ℤ) ≤ 41 * (r : ℤ) := by
  have hsb := s_bound hm hs
  obtain ⟨hDIM1, hDIM2⟩ := slope_dimension_identities M hs
  obtain ⟨hv, hg, hd, he, hh⟩ := koszul_defects_nonneg M hs
  have hx : x M = 5 * (r : ℤ) - 24 * (m : ℤ) := rfl
  omega

end Moving

end YangBounds.Slope.Brent

namespace YangBounds

open Slope Slope.Brent K327 Module

universe u

/-- Every algorithm for `⟨3,2,m⟩` over any field has length `r` with `198 m ≤ 41 r`. -/
theorem slope_198_41_algorithm_length (K : Type u) [Field K] {m r : ℕ}
    (alg : BilinearAlgorithm K 3 2 m r) : 198 * m ≤ 41 * r := by
  classical
  let : Infinite (RatFunc K) := infinite_ratFunc K
  let base := alg.baseChange (RatFunc K)
  let r' := (Finset.univ.filter fun i => base.alpha i ≠ 0).card
  let trimmed : BilinearAlgorithm (RatFunc K) 3 2 m r' := YangN3Teil2.removeZeroAlpha base
  have htrimmed : ∀ i, trimmed.alpha i ≠ 0 := YangN3Teil2.removeZeroAlpha_alpha_ne_zero base
  have hUpper : r' ≤ r := YangN3Teil2.removeZeroAlpha_length_le base
  obtain ⟨scaled, hs, -, -⟩ := Fam.frame_gen trimmed htrimmed
  obtain ⟨M, hsM, hMoves⟩ := exists_moving_frame scaled hs
  have h := slope_198_41_moving hMoves hsM
  omega

/-- Step 3: `198 m ≤ 41 R_K(⟨3,2,m⟩)` over every field. -/
theorem lower_bound_slope_198_41 (K : Type u) [Field K] (m : ℕ) :
    198 * m ≤ 41 * YangBounds.tensorRank K 3 2 m := by
  obtain ⟨alg⟩ := tensorRank_attained (K := K) (n := 3) (l := 2) (m := m)
  exact slope_198_41_algorithm_length K alg

end YangBounds

open YangBounds.Slope.Brent in
#print axioms projected_l_dim'
open YangBounds.Slope.Brent in
#print axioms projected_c_mul_ap
open YangBounds.Slope.Brent in
#print axioms projected_c_top_bound
open YangBounds.Slope.Brent in
#print axioms omega_le_c_image
open YangBounds.Slope.Brent in
#print axioms omega_projection_bound_of_dir
open YangBounds.Slope.Brent in
#print axioms omega_projection_bound
open YangBounds.Slope.Brent in
#print axioms projected_error_budget'
open YangBounds.Slope.Brent in
#print axioms b0_image_Usp_le
open YangBounds.Slope.Brent in
#print axioms finrank_pair_eq'
open YangBounds.Slope.Brent in
#print axioms c_square_identity
open YangBounds.Slope.Brent in
#print axioms v0_four_errors_injective
open YangBounds.Slope.Brent in
#print axioms s_le_two_pair_rank
open YangBounds.Slope.Brent in
#print axioms directional_second_mem
open YangBounds.Slope.Brent in
#print axioms p_lambda_bound
open YangBounds.Slope.Brent in
#print axioms sigma_bound
open YangBounds.Slope.Brent in
#print axioms pair_rank_bound
open YangBounds.Slope.Brent in
#print axioms s_bound
open YangBounds.Slope.Brent in
#print axioms slope_198_41_moving
#print axioms YangBounds.slope_198_41_algorithm_length
#print axioms YangBounds.lower_bound_slope_198_41
