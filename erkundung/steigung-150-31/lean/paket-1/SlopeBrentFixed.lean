module

public import YangBounds.SlopeErrorSpace

@[expose] public section

/-! # Brent maps and the projected error in a fixed scaled frame -/

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open R328 (Dsp Fl Gmap cLam lVec)
open scoped BigOperators

universe u

variable {K : Type u} [Field K] {m r : ℕ}

local notation "V" => (Fin r → K)
local notation "J" => Jspace
local notation "S" => fun M => subP1 M (Jspace M)

variable (M : BilinearAlgorithm K 3 2 m r)

/-- The theta image of the syzygies. -/
def Z : Submodule K V := (J30 M).map (Theta M)

/-- The ambient kernel of projected multiplication by `b₀` on `K′`. -/
def L0 : Submodule K V :=
  Kprime M ⊓ (Kpp M).comap (LinearMap.mulLeft K (bVec M 0))

/-- The row of the output matrix gives the coefficients of the corresponding `J` vector. -/
def brentCoordinates : Matrix (Fin 3) (Fin m) K →ₗ[K] (Fin 3 → V) :=
  LinearMap.pi fun i => (jL M).comp (LinearMap.proj i)

private theorem coordinates_apply (w : Matrix (Fin 3) (Fin m) K) (i : Fin 3) :
    brentCoordinates M w i = jv M (w i) :=
  jL_apply M (w i)

private theorem coordinates_mem (w : Matrix (Fin 3) (Fin m) K) (i : Fin 3) :
    brentCoordinates M w i ∈ J M := by
  rw [coordinates_apply]
  exact (mem_Jspace M).2 ⟨_, rfl⟩

private theorem W_theta_coordinates (w : Matrix (Fin 3) (Fin m) K) :
    Wmap M (Theta M (brentCoordinates M w)) = w := by
  rw [Theta_apply, map_sum]
  ext i k
  simp only [coordinates_apply, jv, W_mul_sum, W_bq, Matrix.sum_apply, Matrix.smul_apply,
    unitMatrix, Matrix.of_apply, smul_eq_mul, mul_ite, mul_one, mul_zero]
  rw [Finset.sum_eq_single i]
  · simp
  · intro a _ ha
    simp [Ne.symm ha]
  · simp

private theorem coordinates_W_theta (j : Fin 3 → V) (hj : ∀ i, j i ∈ J M) :
    brentCoordinates M (Wmap M (Theta M j)) = j := by
  apply sub_eq_zero.mp
  apply decomp_W_Theta_eq_zero M
  · exact fun i => (J M).sub_mem (coordinates_mem M _ i) (hj i)
  · rw [← Theta_apply, map_sub, map_sub, W_theta_coordinates, sub_self]

/-- The sum map applied to the theta coordinates of an ambient vector. -/
def Xi : V →ₗ[K] V :=
  (syzMap M).comp ((brentCoordinates M).comp (Wmap M))

private theorem Xi_theta (j : Fin 3 → V) (hj : ∀ i, j i ∈ J M) :
    Xi M (Theta M j) = syzMap M j := by
  simp only [Xi, LinearMap.comp_apply, coordinates_W_theta M j hj]

private theorem Xi_kprime {w : V} (hw : w ∈ Kprime M) : Xi M w = 0 := by
  have hw' : Wmap M w = 0 := hw
  simp [Xi, hw']

/-- T-01. The image and full kernel of the Brent sum map. -/
theorem xi_range_ker :
    LinearMap.range (Xi M) = S M ∧ LinearMap.ker (Xi M) = Kprime M ⊔ Z M := by
  constructor
  · apply le_antisymm
    · rintro _ ⟨w, rfl⟩
      change syzMap M (brentCoordinates M (Wmap M w)) ∈ S M
      rw [syzMap_apply]
      exact Submodule.add_mem_sup
        (Submodule.add_mem_sup (coordinates_mem M _ 0) ⟨_, coordinates_mem M _ 1, rfl⟩)
        ⟨_, coordinates_mem M _ 2, rfl⟩
    · intro w hw
      obtain ⟨w01, hw01, _, ⟨j₂, hj₂, rfl⟩, rfl⟩ := Submodule.mem_sup.mp hw
      obtain ⟨j₀, hj₀, _, ⟨j₁, hj₁, rfl⟩, rfl⟩ := Submodule.mem_sup.mp hw01
      have hj : ∀ i : Fin 3, (![j₀, j₁, j₂] : Fin 3 → V) i ∈ J M := by
        intro i
        fin_cases i <;> assumption
      exact ⟨Theta M ![j₀, j₁, j₂], (Xi_theta M _ hj).trans rfl⟩
  · apply le_antisymm
    · intro w hw
      let j := brentCoordinates M (Wmap M w)
      have hj : j ∈ J30 M :=
        (mem_J30 M).2 ⟨coordinates_mem M _, by rw [← syzMap_apply]; exact hw⟩
      have hres : w - Theta M j ∈ Kprime M := by
        change Wmap M (w - Theta M j) = 0
        rw [map_sub, W_theta_coordinates, sub_self]
      exact Submodule.mem_sup.mpr
        ⟨w - Theta M j, hres, Theta M j, ⟨j, hj, rfl⟩, sub_add_cancel _ _⟩
    · intro v hv
      obtain ⟨w, hw, _, ⟨j, hj, rfl⟩, rfl⟩ := Submodule.mem_sup.mp hv
      obtain ⟨hjJ, hj0⟩ := (mem_J30 M).mp hj
      change Xi M (w + Theta M j) = 0
      rw [map_add, Xi_kprime M hw, Xi_theta M j hjJ, syzMap_apply, hj0, add_zero]

/-- T-02, T17. Every alpha minor sends `J` to `K″`. -/
theorem minor_mul_mem_Kpp (hs : Scaled M) (i l : Fin 3) {j : V} (hj : j ∈ J M) :
    (aVec M i * bVec M l - aVec M l * bVec M i) * j ∈ Kpp M :=
  (decomp_gen M hs).2.2.2.2.2.2 i l j hj

/-- T-03, K1. Each alpha coordinate multiplies `Z` into `K″`. -/
theorem a_mul_Z_le (hs : Scaled M) (l : Fin 3) :
    (Z M).map (LinearMap.mulLeft K (aVec M l)) ≤ Kpp M := by
  rintro _ ⟨_, ⟨j, hj, rfl⟩, rfl⟩
  exact (k1 M hs).1 j hj l

private theorem Z_le_Kpp (hs : Scaled M) : Z M ≤ Kpp M := by
  rintro _ ⟨j, hj, rfl⟩
  simpa only [decomp_aVec_zero M hs, one_mul] using (k1 M hs).1 j hj 0

private theorem finrank_Kprime_sup_Z (hs : Scaled M) :
    finrank K ↥(Kprime M ⊔ Z M) = finrank K (Kprime M) + finrank K (J30 M) := by
  obtain ⟨-, -, -, hinj, hdisj, -, -⟩ := decomp_gen M hs
  have hZ : finrank K (Z M) = finrank K (J30 M) := by
    rw [Z, ← LinearMap.range_domRestrict]
    exact LinearMap.finrank_range_of_inj (fun j j' he => Subtype.ext (hinj j.2 j'.2 he))
  have hf := Submodule.finrank_sup_add_finrank_inf_eq (Kprime M) (Z M)
  have hd : Disjoint (Kprime M) (Z M) := hdisj.symm
  rw [hd.eq_bot, finrank_bot, add_zero, hZ] at hf
  exact hf

private theorem c_mul_J_mem (hs : Scaled M) (i : Fin 3) {j : V} (hj : j ∈ J M) :
    cVec M i * j ∈ Kpp M := by
  have h := minor_mul_mem_Kpp M hs 0 i hj
  simpa only [decomp_aVec_zero M hs, one_mul, cVec] using h

private theorem Xi_mod_Kpp (hs : Scaled M) (w : V) :
    bVec M 0 * Xi M w ∈ Kpp M ↔ w ∈ Kpp M := by
  let j := brentCoordinates M (Wmap M w)
  have hres : w - Theta M j ∈ Kprime M := by
    change Wmap M (w - Theta M j) = 0
    rw [map_sub, W_theta_coordinates, sub_self]
  have hdiff : Theta M j - bVec M 0 * Xi M w ∈ Kpp M := by
    change Theta M j - bVec M 0 * syzMap M j ∈ Kpp M
    have he : Theta M j - bVec M 0 * syzMap M j = ∑ i, cVec M i * j i := by
      simp only [Theta_apply, syzMap_apply, Fin.sum_univ_three,
        decomp_aVec_zero M hs, cVec, one_mul]
      ring
    rw [he]
    exact (Kpp M).sum_mem fun i _ => c_mul_J_mem M hs i (coordinates_mem M _ i)
  have hk := (Kpp M).add_mem (decomp_Kprime_le_Kpp M hres) hdiff
  rw [sub_add_sub_cancel] at hk
  exact ⟨fun h => by simpa only [sub_add_cancel] using (Kpp M).add_mem hk h,
    fun h => by simpa only [sub_sub_cancel] using (Kpp M).sub_mem h hk⟩

/-- T-04, L1. The image of `K″` under `Ξ` is exactly the restricted kernel. -/
theorem xi_map_Kpp (hs : Scaled M) : (Kpp M).map (Xi M) = S M ⊓ L0 M := by
  have hS := (syzygy_dimension M hs).1
  have hRange := (xi_range_ker M).1
  ext v
  constructor
  · rintro ⟨w, hw, rfl⟩
    have hv : Xi M w ∈ S M := hRange ▸ LinearMap.mem_range_self _ _
    exact ⟨hv, hS hv, (Xi_mod_Kpp M hs w).2 hw⟩
  · rintro ⟨hv, -, hb⟩
    obtain ⟨w, rfl⟩ : v ∈ LinearMap.range (Xi M) := hRange.symm ▸ hv
    exact ⟨w, (Xi_mod_Kpp M hs w).1 hb, rfl⟩

/-- T-05, L1. The restricted kernel costs exactly `d` dimensions. -/
theorem finrank_S_inf_L0 (hs : Scaled M) :
    (finrank K ↥(S M ⊓ L0 M) : ℤ) = d M := by
  have h := YangN3Teil3.finrank_map_add_finrank_inf_ker (Xi M) (Kpp M)
  rw [xi_map_Kpp M hs, (xi_range_ker M).2,
    inf_of_le_right (sup_le (decomp_Kprime_le_Kpp M) (Z_le_Kpp M hs)),
    finrank_Kprime_sup_Z M hs] at h
  unfold d
  omega

private theorem projected_l_dim (hs : Scaled M) (l : Fin 2 → K) :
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
    (le_inf (sup_le (decomp_Kprime_le_Kpp M) (Z_le_Kpp M hs)) hker)
  rw [finrank_Kprime_sup_Z M hs] at hle
  have h := YangN3Teil3.finrank_map_add_finrank_inf_ker (projectedMul M (lVec M l)) (Kpp M)
  change finrank K (image M (lVec M l) (Kpp M)) + _ = _ at h
  unfold d
  omega

private theorem projected_direction_on_J (hs : Scaled M) (l : Fin 2 → K)
    (i : Fin 3) {j : V} (hj : j ∈ J M) :
    projectedMul M (cLam M l) (aVec M i * j) ∈ image M (lVec M l) (Kpp M) := by
  refine ⟨cVec M i * j, c_mul_J_mem M hs i hj, ?_⟩
  change P M (lVec M l * (cVec M i * j)) = P M (cLam M l * (aVec M i * j))
  apply sub_eq_zero.mp
  rw [← map_sub]
  apply (Submodule.Quotient.mk_eq_zero (Kpp M)).2
  have he : lVec M l * (cVec M i * j) - cLam M l * (aVec M i * j) =
      -(l 0 • ((aVec M i * bVec M 1 - aVec M 1 * bVec M i) * j) +
        l 1 • ((aVec M i * bVec M 2 - aVec M 2 * bVec M i) * j)) := by
    funext t
    simp only [lVec, cLam, cVec, Pi.add_apply, Pi.sub_apply, Pi.neg_apply, Pi.mul_apply,
      Pi.smul_apply, smul_eq_mul]
    ring
  rw [he]
  exact (Kpp M).neg_mem ((Kpp M).add_mem
    ((Kpp M).smul_mem _ (minor_mul_mem_Kpp M hs i 1 hj))
    ((Kpp M).smul_mem _ (minor_mul_mem_Kpp M hs i 2 hj)))

/-- T-06, P2. On `S` the projected direction fits in a single alpha image. -/
theorem projected_direction_on_S (hs : Scaled M) (l : Fin 2 → K) :
    image M (cLam M l) (S M) ≤ image M (lVec M l) (Kpp M) := by
  rintro _ ⟨x, hx, rfl⟩
  obtain ⟨x01, hx01, _, ⟨j₂, hj₂, rfl⟩, rfl⟩ := Submodule.mem_sup.mp hx
  obtain ⟨j₀, hj₀, _, ⟨j₁, hj₁, rfl⟩, rfl⟩ := Submodule.mem_sup.mp hx01
  change projectedMul M (cLam M l) (j₀ + aVec M 1 * j₁ + aVec M 2 * j₂) ∈ _
  rw [map_add, map_add]
  have h₀ := projected_direction_on_J M hs l 0 hj₀
  rw [decomp_aVec_zero M hs, one_mul] at h₀
  exact (image M (lVec M l) (Kpp M)).add_mem
    ((image M (lVec M l) (Kpp M)).add_mem h₀ (projected_direction_on_J M hs l 1 hj₁))
    (projected_direction_on_J M hs l 2 hj₂)

/-- T-07, P2. The projected directional image costs at most `g+d` dimensions. -/
theorem projected_direction_bound (hs : Scaled M) (l : Fin 2 → K) :
    (finrank K (image M (cLam M l) (Kprime M)) : ℤ) ≤ g M + d M := by
  obtain ⟨G₀, hG₀⟩ := (subP1 M (J M)).exists_isCompl
  let G := G₀ ⊓ Kprime M
  have hSG : S M ⊔ G = Kprime M := by
    change S M ⊔ G₀ ⊓ Kprime M = Kprime M
    rw [← sup_inf_assoc_of_le _ (syzygy_dimension M hs).1, hG₀.sup_eq_top, top_inf_eq]
  have hGdim : (finrank K G : ℤ) = g M := by
    have hDisj : Disjoint (S M) G := hG₀.disjoint.mono_right inf_le_left
    have h := Submodule.finrank_sup_add_finrank_inf_eq (S M) G
    rw [hSG, hDisj.eq_bot, finrank_bot, add_zero] at h
    change finrank K (Kprime M) = finrank K (subP1 M (J M)) + finrank K G at h
    unfold g
    omega
  have hImage : image M (cLam M l) (Kprime M) ≤
      image M (lVec M l) (Kpp M) ⊔ image M (cLam M l) G := by
    rw [← hSG, image, Submodule.map_sup]
    exact sup_le_sup (projected_direction_on_S M hs l) le_rfl
  have hi := Submodule.finrank_mono hImage
  have hs' := Submodule.finrank_add_le_finrank_add_finrank
    (image M (lVec M l) (Kpp M)) (image M (cLam M l) G)
  have hg := Submodule.finrank_map_le (projectedMul M (cLam M l)) G
  change finrank K (image M (cLam M l) G) ≤ finrank K G at hg
  have hd := projected_l_dim M hs l
  omega

/-- The extension of `D_N` to the single direction `λ`. -/
def HLambda (l : Fin 2 → K) : Submodule K V :=
  J M ⊓ (J M).comap (LinearMap.mulLeft K (lVec M l))

/-- The `π` value of an input to the directional error map. -/
def piBase (l : Fin 2 → K) : HLambda M l →ₗ[K] V :=
  (piJ M).comp (Submodule.inclusion inf_le_left)

/-- The `π` value after multiplication by `ℓ_λ`. -/
def piAlong (l : Fin 2 → K) : HLambda M l →ₗ[K] V :=
  (piJ M).comp (LinearMap.codRestrict (J M)
    ((LinearMap.mulLeft K (lVec M l)).comp (HLambda M l).subtype) (fun h => h.2.2))

/-- The first directional error on the enlarged domain. -/
def directionalU (l : Fin 2 → K) : HLambda M l →ₗ[K] V :=
  piAlong M l - (LinearMap.mulLeft K (lVec M l)).comp (piBase M l) +
    (LinearMap.mulLeft K (cLam M l)).comp (HLambda M l).subtype

/-- The second directional error on the enlarged domain. -/
def directionalW (l : Fin 2 → K) : HLambda M l →ₗ[K] V :=
  (LinearMap.mulLeft K (bVec M 0)).comp (piAlong M l) -
    (LinearMap.mulLeft K (lVec M l * bVec M 0 + cLam M l)).comp (piBase M l)

/-- Both directional errors on the enlarged domain. -/
def directionalF (l : Fin 2 → K) : HLambda M l →ₗ[K] V × V :=
  (directionalU M l).prod (directionalW M l)

/-- Extract a `J` coordinate of a syzygy and apply `π`. -/
def piSyzygy (i : Fin 3) : J30 M →ₗ[K] V :=
  (piJ M).comp (LinearMap.codRestrict (J M)
    ((LinearMap.proj i).comp (J30 M).subtype) (fun j => ((mem_J30 M).mp j.2).1 i))

/-- The first Brent error on the full syzygy space. -/
def brentU : J30 M →ₗ[K] V :=
  (∑ i : Fin 3, (LinearMap.mulLeft K (aVec M i)).comp (piSyzygy M i)) -
    (Theta M).domRestrict (J30 M)

/-- The second Brent error on the full syzygy space. -/
def brentQ : J30 M →ₗ[K] V :=
  ∑ i : Fin 3, (LinearMap.mulLeft K (bVec M i)).comp (piSyzygy M i)

theorem brentU_apply (j : J30 M) :
    brentU M j = (∑ i, aVec M i * piSyzygy M i j) - Theta M j := by
  simp [brentU, LinearMap.sum_apply]

theorem brentQ_apply (j : J30 M) :
    brentQ M j = ∑ i, bVec M i * piSyzygy M i j := by
  simp [brentQ, LinearMap.sum_apply]

private theorem c_zero_on_Y (hs : Scaled M) {t : Fin r} (ht : t ∈ Yset M) (i : Fin 3) :
    cVec M i t = 0 := by
  have hc := ((scaled_basics_gen M hs).2.2.2.2 t).1 (satzG_mem_Yset.1 ht)
  fin_cases i
  · simp [cVec, decomp_aVec_zero M hs]
  · exact hc.1
  · exact hc.2

theorem brent_G_formula (hs : Scaled M) (j : J30 M) :
    Gmap M (brentU M j, brentQ M j) =
      -(∑ i, cVec M i * (piSyzygy M i j + bVec M 0 * (j : Fin 3 → V) i)) := by
  obtain ⟨-, hsyz⟩ := (mem_J30 M).mp j.2
  rw [R328.Gmap_apply, brentU_apply, brentQ_apply, Theta_apply]
  simp only [Fin.sum_univ_three, cVec, decomp_aVec_zero M hs, one_mul] at *
  linear_combination -(bVec M 0)^2 * hsyz

/-- T-08. The two Brent errors form a pair in `D` on all of `J³₀`. -/
theorem brent_pair_mem (hs : Scaled M) (j : J30 M) :
    (brentU M j, brentQ M j) ∈ Dsp M := by
  classical
  obtain ⟨-, -, -, -, -, -, -, hbp, hap, -⟩ := brent_groups_gen M hs
  obtain ⟨hj, -⟩ := (mem_J30 M).mp j.2
  choose y hy using fun i => (mem_Jspace M).mp (hj i)
  have hpi (i : Fin 3) : piSyzygy M i j = piv M (y i) := piJ_eq M _ _ (hy i)
  refine Submodule.mem_inf.2 ⟨⟨?_, ?_⟩, ?_⟩
  · change brentU M j ∈ Kprime M
    rw [brentU_apply, Theta_apply, ← Finset.sum_sub_distrib]
    apply (Kprime M).sum_mem
    intro i _
    rw [hpi, ← hy]
    exact hap i (y i)
  · change brentQ M j ∈ Kprime M
    rw [brentQ_apply]
    apply (Kprime M).sum_mem
    intro i _
    rw [hpi]
    exact hbp i (y i)
  · change onSet (Yset M) (Gmap M (brentU M j, brentQ M j)) = 0
    rw [brent_G_formula M hs]
    funext t
    by_cases ht : t ∈ Yset M
    · simp [onSet_apply, ht, Finset.sum_apply, c_zero_on_Y M hs ht]
    · simp [onSet_apply, ht]

/-- The syzygy `(-ℓ·h, λ₁·h, λ₂·h)` belonging to a directional input. -/
def directionSyzygy (l : Fin 2 → K) (h : HLambda M l) : J30 M := by
  refine ⟨![-(lVec M l * (h : V)), l 0 • (h : V), l 1 • (h : V)], (mem_J30 M).2 ⟨?_, ?_⟩⟩
  · intro i
    fin_cases i
    · exact (J M).neg_mem h.2.2
    · exact (J M).smul_mem _ h.2.1
    · exact (J M).smul_mem _ h.2.1
  · change -(lVec M l * (h : V)) + aVec M 1 * (l 0 • (h : V)) +
      aVec M 2 * (l 1 • (h : V)) = 0
    funext t
    simp only [lVec, Pi.zero_apply, Pi.neg_apply, Pi.add_apply, Pi.mul_apply, Pi.smul_apply,
      smul_eq_mul]
    ring

/-- T-09. The extended map is the negative of the Brent pair on its Koszul syzygy. -/
theorem directional_factor (hs : Scaled M) (l : Fin 2 → K) (h : HLambda M l) :
    directionalF M l h =
      -(brentU M (directionSyzygy M l h), brentQ M (directionSyzygy M l h)) := by
  let j := directionSyzygy M l h
  have hπ₀ : piSyzygy M 0 j = -piAlong M l h := by
    change piJ M (-⟨lVec M l * (h : V), h.2.2⟩) = _
    exact map_neg (piJ M) _
  have hπ₁ : piSyzygy M 1 j = l 0 • piBase M l h := by
    change piJ M (l 0 • ⟨(h : V), h.2.1⟩) = _
    exact map_smul (piJ M) _ _
  have hπ₂ : piSyzygy M 2 j = l 1 • piBase M l h := by
    change piJ M (l 1 • ⟨(h : V), h.2.1⟩) = _
    exact map_smul (piJ M) _ _
  have htheta : Theta M j = cLam M l * (h : V) := by
    rw [(decomp_gen M hs).2.2.1 _ j.2]
    change cVec M 1 * (l 0 • (h : V)) + cVec M 2 * (l 1 • (h : V)) = _
    funext t
    simp only [cLam, Pi.add_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul]
    ring
  change (directionalU M l h, directionalW M l h) = (-brentU M j, -brentQ M j)
  congr 1
  · rw [brentU_apply, Fin.sum_univ_three, htheta, hπ₀, hπ₁, hπ₂,
      decomp_aVec_zero M hs]
    change piAlong M l h - lVec M l * piBase M l h + cLam M l * (h : V) = _
    funext t
    simp only [lVec, Pi.one_apply, Pi.neg_apply, Pi.add_apply, Pi.sub_apply, Pi.mul_apply,
      Pi.smul_apply, smul_eq_mul]
    ring
  · rw [brentQ_apply, Fin.sum_univ_three, hπ₀, hπ₁, hπ₂]
    change bVec M 0 * piAlong M l h -
      (lVec M l * bVec M 0 + cLam M l) * piBase M l h = _
    rw [R328.lVec_mul_b0_add_cLam]
    funext t
    simp only [Pi.neg_apply, Pi.add_apply, Pi.sub_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul]
    ring

/-- T-10, D2*. Membership in `D` and the error identity on the enlarged domain. -/
theorem directional_d2 (hs : Scaled M) (l : Fin 2 → K) (h : HLambda M l) :
    directionalF M l h ∈ Dsp M ∧
      Gmap M (directionalF M l h) =
        cLam M l * (piBase M l h + bVec M 0 * (h : V)) := by
  constructor
  · rw [directional_factor M hs]
    exact (Dsp M).neg_mem (brent_pair_mem M hs _)
  · rw [R328.Gmap_apply]
    change bVec M 0 * (piAlong M l h - lVec M l * piBase M l h + cLam M l * (h : V)) -
      (bVec M 0 * piAlong M l h - (lVec M l * bVec M 0 + cLam M l) * piBase M l h) = _
    ring

/-- T-11. The original domain is contained in the enlarged directional domain. -/
theorem f0N_le_HLambda (l : Fin 2 → K) : S8.f0N M ≤ HLambda M l :=
  fun _ h => ⟨famV0_f0N_le_J M h, R328.lVec_mul_mem_J M l h⟩

/-- T-12. Restriction gives precisely the existing directional map on `D_N`. -/
theorem directionalF_restrict (l : Fin 2 → K) :
    (directionalF M l).comp (Submodule.inclusion (f0N_le_HLambda M l)) = Fl M l := by
  ext h <;> rfl

/-- T-13. The projected directional error is the negative projected Brent correction. -/
theorem directional_projected (hs : Scaled M) (l : Fin 2 → K) (h : HLambda M l) :
    piBase M l h - bVec M 0 * (h : V) ∈ Kprime M ∧
      P M (bVec M 0 * directionalU M l h) =
        -P M (cLam M l * (piBase M l h - bVec M 0 * (h : V))) := by
  obtain ⟨y, hy⟩ := (mem_Jspace M).mp h.2.1
  have hpi : piBase M l h = piv M y := piJ_eq M _ _ hy
  obtain ⟨-, -, -, -, -, -, hκ, hbp, -, -⟩ := brent_groups_gen M hs
  refine ⟨by rw [hpi, ← hy]; exact hκ _, ?_⟩
  have hp (i : Fin 3) : cVec M i * piBase M l h ∈ Kpp M := by
    rw [hpi, cVec, sub_mul, mul_assoc]
    exact (Kpp M).sub_mem (decomp_Kprime_le_Kpp M (hbp i y))
      (decomp_mul_mem_Kpp M hs i (hbp 0 y))
  have hc : cLam M l * piBase M l h ∈ Kpp M := by
    rw [cLam, add_mul, smul_mul_assoc, smul_mul_assoc]
    exact (Kpp M).add_mem ((Kpp M).smul_mem _ (hp 1)) ((Kpp M).smul_mem _ (hp 2))
  obtain ⟨hD, hG⟩ := directional_d2 M hs l h
  have hw : directionalW M l h ∈ Kprime M := (Submodule.mem_inf.mp hD).1.2
  have hP (v : V) (hv : v ∈ Kpp M) : P M v = 0 :=
    (Submodule.Quotient.mk_eq_zero (Kpp M)).2 hv
  change bVec M 0 * directionalU M l h - directionalW M l h = _ at hG
  have hproj := congrArg (P M) hG
  rw [map_sub, hP _ (decomp_Kprime_le_Kpp M hw), sub_zero] at hproj
  rw [hproj, mul_add, mul_sub, map_add, map_sub, hP _ hc, zero_add, zero_sub, neg_neg]

#print axioms xi_range_ker
#print axioms minor_mul_mem_Kpp
#print axioms a_mul_Z_le
#print axioms xi_map_Kpp
#print axioms finrank_S_inf_L0
#print axioms projected_direction_on_S
#print axioms projected_direction_bound
#print axioms brent_G_formula
#print axioms brent_pair_mem
#print axioms directional_factor
#print axioms directional_d2
#print axioms f0N_le_HLambda
#print axioms directionalF_restrict
#print axioms directional_projected
#print axioms brentU_apply
#print axioms brentQ_apply

end YangBounds.Slope.Brent
