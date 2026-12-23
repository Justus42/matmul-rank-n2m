module

public import YangBounds.BinaryFrameKappa

@[expose] public section

/-! # (K+): the saturated Ω space is impossible

Prose sources: `erkundung/char2-allgemein/chatgpt-f2-kopplungspreis-44-9.md`, §4 (K+);
`erkundung/char2-allgemein/opus-gegenlesung-kopplungspreis.md`, Teil 1, 1.5.

Claim (K+): if `g = 0` and `ρ_H > 0`, then `ρ_H < d + q`. Here `ρ_H = dim ℛ`.

The prose works with `dΩ` and the identity `dim M_{Y,0} = g + dΩ + q − u`. This file takes a
shorter route that needs no new dimension: in the equality case `ρ_H = d + q` the chain
`ρ_H ≤ u_S ≤ d + q − ν(λ)` (`uS_add_nu_le`, every direction `λ`) gives
* `ρ_H = u_S`, so `Q(ℛ) = U_S`, and `U_S = U` because `g = 0` (`S = K′`);
* `ν(λ) = 0` for both coordinate directions, so the directional errors `U_λ(h)` vanish on `Y`.

The two error triples of the prose are the Brent errors of three Koszul syzygies of `h ∈ H`:
`E_k(h) = brentU(s_k(h))`, `E′_k(h) = brentQ(s_k(h))` with
`s₀ = (0, −a₂h, a₁h)`, `s₁ = (a₂h, 0, −h)`, `s₂ = (−a₁h, h, 0)` in `J³₀`.
* `E₀ = a₂U₀ − a₁U₁`, `E₁ = U₁`, `E₂ = −U₀` (`brentU_syz`), so they vanish on `Y`;
  `E′ = b₀E` on `Y` (`brent_pair_mem`); all lie in `K′`. Hence `E, E′ ∈ U³ = Q(ℛ)³`.
* `a·E = 0` and `a·E′ + b·E = 0`. (NS) gives `E = 0`, then `E′ = 0` (`ns_vec`).
* On `Ω` this means `π(aᵢh) = −bᵢh` (`pi_on_omega`). Applied to a relation `R ∈ ℛ`, `R ≠ 0`,
  it gives `Θ(Cᵀ R) = 0` with `CᵀR ∈ J³₀`, against the injectivity of `Θ`. -/

noncomputable section

namespace YangBounds.Slope.Binary

open S4BedingterAusschluss K327 Fam Module

universe u

section Generic

variable {K : Type u} [Field K] {m r : ℕ} {M : BilinearAlgorithm K 3 2 m r}

/-- The formula of the first directional error on `H`. -/
theorem uOnH_eq (l : Fin 2 → K) (h : S8.f0N M) :
    Brent.uOnH M l h = R328.piNl M l h - R328.lVec M l * R328.piN M h +
      R328.cLam M l * (h : Fin r → K) := rfl

theorem lVec_direction (i : Fin 2) : R328.lVec M (direction i) = aVec M i.succ := by
  fin_cases i <;> simp [direction, R328.lVec]

theorem cLam_direction (i : Fin 2) : R328.cLam M (direction i) = cVec M i.succ := by
  fin_cases i <;> simp [direction, R328.cLam]

theorem piJ_congr {x y : Fin r → K} (hx : x ∈ S4BedingterAusschluss.Jspace M)
    (hy : y ∈ S4BedingterAusschluss.Jspace M) (h : x = y) :
    Fam3.piJ M ⟨x, hx⟩ = Fam3.piJ M ⟨y, hy⟩ := by
  subst h
  rfl

theorem piJ_neg {x : Fin r → K} (hx : x ∈ S4BedingterAusschluss.Jspace M)
    (hx' : -x ∈ S4BedingterAusschluss.Jspace M) :
    Fam3.piJ M ⟨-x, hx'⟩ = -Fam3.piJ M ⟨x, hx⟩ := by
  rw [← map_neg]
  rfl

theorem piJ_zero (hx : (0 : Fin r → K) ∈ S4BedingterAusschluss.Jspace M) :
    Fam3.piJ M ⟨0, hx⟩ = 0 := by
  have : (⟨0, hx⟩ : S4BedingterAusschluss.Jspace M) = 0 := rfl
  rw [this, map_zero]

theorem pi_a_mul (i : Fin 2) (h : S8.f0N M)
    (hx : aVec M i.succ * (h : Fin r → K) ∈ S4BedingterAusschluss.Jspace M) :
    Fam3.piJ M ⟨aVec M i.succ * (h : Fin r → K), hx⟩ = R328.piNl M (direction i) h := by
  rw [R328.piNl_apply]
  exact piJ_congr _ _ (by rw [lVec_direction])

theorem pi_self (h : S8.f0N M) (hx : (h : Fin r → K) ∈ S4BedingterAusschluss.Jspace M) :
    Fam3.piJ M ⟨(h : Fin r → K), hx⟩ = R328.piN M h := rfl

theorem h_mem_J (h : S8.f0N M) : (h : Fin r → K) ∈ S4BedingterAusschluss.Jspace M :=
  famV0_f0N_le_J M h.2

/-- The three Koszul syzygies `s_k(h) = e_k × (a h)` as vectors. -/
def syzVec (M : BilinearAlgorithm K 3 2 m r) (k : Fin 3) (h : Fin r → K) : Fin 3 → Fin r → K :=
  ![![0, -(aVec M 2 * h), aVec M 1 * h], ![aVec M 2 * h, 0, -h], ![-(aVec M 1 * h), h, 0]] k

theorem syzVec_mem (hs : Scaled M) (k : Fin 3) (h : S8.f0N M) :
    syzVec M k (h : Fin r → K) ∈ J30 M := by
  have h1 := Brent.a_mul_H_mem_J M hs 1 h
  have h2 := Brent.a_mul_H_mem_J M hs 2 h
  have h0 := h_mem_J h
  refine (mem_J30 M).mpr ⟨fun i => ?_, ?_⟩
  · fin_cases k <;> fin_cases i <;>
      simp only [syzVec, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero,
        Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons]
    all_goals first
      | exact Submodule.zero_mem _
      | exact Submodule.neg_mem _ h1
      | exact Submodule.neg_mem _ h2
      | exact Submodule.neg_mem _ h0
      | exact h1
      | exact h2
      | exact h0
  · fin_cases k <;>
      simp only [syzVec, Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero,
        Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons] <;>
      ring

/-- The syzygy `s_k(h) ∈ J³₀`. -/
def syzA (hs : Scaled M) (k : Fin 3) (h : S8.f0N M) : J30 M :=
  ⟨syzVec M k (h : Fin r → K), syzVec_mem hs k h⟩

theorem piSyzygy_eq (j : J30 M) (i : Fin 3) {x : Fin r → K}
    (hx : x ∈ S4BedingterAusschluss.Jspace M) (he : (j : Fin 3 → Fin r → K) i = x) :
    Brent.piSyzygy M i j = Fam3.piJ M ⟨x, hx⟩ := by
  subst he
  rfl

/-- The `π` values of the components of `s_k(h)`, with `P₀ = π(h)`, `P₁ = π(a₁h)`,
`P₂ = π(a₂h)`. -/
def piMat (M : BilinearAlgorithm K 3 2 m r) (h : S8.f0N M) : Fin 3 → Fin 3 → Fin r → K :=
  ![![0, -R328.piNl M (direction 1) h, R328.piNl M (direction 0) h],
    ![R328.piNl M (direction 1) h, 0, -R328.piN M h],
    ![-R328.piNl M (direction 0) h, R328.piN M h, 0]]

theorem piSyzygy_syzA (hs : Scaled M) (k i : Fin 3) (h : S8.f0N M) :
    Brent.piSyzygy M i (syzA hs k h) = piMat M h k i := by
  have h1 := Brent.a_mul_H_mem_J M hs 1 h
  have h2 := Brent.a_mul_H_mem_J M hs 2 h
  have h0 := h_mem_J h
  fin_cases k <;> fin_cases i
  · rw [piSyzygy_eq _ _ (Submodule.zero_mem _) rfl, piJ_zero]; rfl
  · rw [piSyzygy_eq _ _ (Submodule.neg_mem _ h2) rfl, piJ_neg h2]
    exact congrArg Neg.neg (pi_a_mul 1 h h2)
  · rw [piSyzygy_eq _ _ h1 rfl]
    exact pi_a_mul 0 h h1
  · rw [piSyzygy_eq _ _ h2 rfl]
    exact pi_a_mul 1 h h2
  · rw [piSyzygy_eq _ _ (Submodule.zero_mem _) rfl, piJ_zero]; rfl
  · rw [piSyzygy_eq _ _ (Submodule.neg_mem _ h0) rfl, piJ_neg h0]
    rfl
  · rw [piSyzygy_eq _ _ (Submodule.neg_mem _ h1) rfl, piJ_neg h1]
    exact congrArg Neg.neg (pi_a_mul 0 h h1)
  · rw [piSyzygy_eq _ _ h0 rfl]
    rfl
  · rw [piSyzygy_eq _ _ (Submodule.zero_mem _) rfl, piJ_zero]; rfl

/-- The first Brent error of `s_k(h)`. -/
theorem brentU_syzA (hs : Scaled M) (k : Fin 3) (h : S8.f0N M) :
    Brent.brentU M (syzA hs k h) =
      ∑ i, aVec M i * piMat M h k i - ∑ i, bVec M i * syzVec M k (h : Fin r → K) i := by
  rw [Brent.brentU_apply, Theta_apply]
  simp only [piSyzygy_syzA]
  rfl

/-- The second Brent error of `s_k(h)`. -/
theorem brentQ_syzA (hs : Scaled M) (k : Fin 3) (h : S8.f0N M) :
    Brent.brentQ M (syzA hs k h) = ∑ i, bVec M i * piMat M h k i := by
  rw [Brent.brentQ_apply]
  simp only [piSyzygy_syzA]

/-- `E₀ = a₂U₀ − a₁U₁`, `E₁ = U₁`, `E₂ = −U₀`. -/
theorem brentU_syz (hs : Scaled M) (h : S8.f0N M) :
    Brent.brentU M (syzA hs 0 h) =
        aVec M 2 * Brent.uOnH M (direction 0) h - aVec M 1 * Brent.uOnH M (direction 1) h ∧
      Brent.brentU M (syzA hs 1 h) = Brent.uOnH M (direction 1) h ∧
      Brent.brentU M (syzA hs 2 h) = -Brent.uOnH M (direction 0) h := by
  have ha0 := decomp_aVec_zero M hs
  simp only [brentU_syzA, uOnH_eq, lVec_direction, cLam_direction, Fin.sum_univ_three,
    piMat, syzVec, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
    Matrix.head_cons, Matrix.tail_cons, cVec, ha0, Fin.succ_zero_eq_one, Fin.succ_one_eq_two]
  refine ⟨?_, ?_, ?_⟩ <;> ring

/-- `a·E = 0`. -/
theorem a_dot_E (hs : Scaled M) (h : S8.f0N M) :
    ∑ k, aVec M k * Brent.brentU M (syzA hs k h) = 0 := by
  obtain ⟨e0, e1, e2⟩ := brentU_syz hs h
  rw [Fin.sum_univ_three, e0, e1, e2, decomp_aVec_zero M hs]
  ring

/-- `a·E′ + b·E = 0`. -/
theorem a_dot_E' (hs : Scaled M) (h : S8.f0N M) :
    ∑ k, aVec M k * Brent.brentQ M (syzA hs k h) + ∑ k, bVec M k * Brent.brentU M (syzA hs k h)
      = 0 := by
  have ha0 := decomp_aVec_zero M hs
  simp only [brentQ_syzA, brentU_syzA, Fin.sum_univ_three, piMat, syzVec, Matrix.cons_val_zero,
    Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, ha0]
  ring

theorem not_om_mem_Y (hs : Scaled M) {t : Fin r} (ht : t ∉ Om M) : t ∈ Yset M :=
  ((scaled_basics_gen M hs).2.2.2.1 t).elim satzG_mem_Yset.mpr
    (fun h => (ht (satzG_mem_Om.mpr h)).elim)

/-- `ν(λ) = 0` means that `U_λ(h)` vanishes on `Y`. -/
theorem uOnH_Y_of_nu (l : Fin 2 → K) (hnu : Brent.nu M l = 0) (h : S8.f0N M) {t : Fin r}
    (ht : t ∈ Yset M) : Brent.uOnH M l h t = 0 := by
  have hb : LinearMap.range ((onSet (Yset M)).comp (Brent.directionalU M l)) = ⊥ :=
    Submodule.finrank_eq_zero.mp hnu
  have hm : (onSet (Yset M)).comp (Brent.directionalU M l)
      (Submodule.inclusion (Brent.f0N_le_HLambda M l) h) = 0 := by
    have := LinearMap.mem_range_self ((onSet (Yset M)).comp (Brent.directionalU M l))
      (Submodule.inclusion (Brent.f0N_le_HLambda M l) h)
    rw [hb, Submodule.mem_bot] at this
    exact this
  have := congrFun hm t
  simp only [LinearMap.comp_apply, onSet_apply, ht, ite_true, Pi.zero_apply] at this
  exact this

/-- With `ν = 0` in both directions, both error triples lie in `U = K′ ∩ K^Ω`. -/
theorem errors_mem_Usp (hs : Scaled M) (hnu0 : Brent.nu M (direction 0) = 0)
    (hnu1 : Brent.nu M (direction 1) = 0) (h : S8.f0N M) (k : Fin 3) :
    Brent.brentU M (syzA hs k h) ∈ R328.Usp M ∧ Brent.brentQ M (syzA hs k h) ∈ R328.Usp M := by
  obtain ⟨⟨hU, hQ⟩, hY⟩ := Brent.mem_Dsp' M |>.mp (Brent.brent_pair_mem M hs (syzA hs k h))
  have hUY (t : Fin r) (ht : t ∈ Yset M) : Brent.brentU M (syzA hs k h) t = 0 := by
    have u0 := uOnH_Y_of_nu _ hnu0 h ht
    have u1 := uOnH_Y_of_nu _ hnu1 h ht
    obtain ⟨e0, e1, e2⟩ := brentU_syz hs h
    fin_cases k
    · change Brent.brentU M (syzA hs 0 h) t = 0
      rw [e0]
      simp [Pi.sub_apply, Pi.mul_apply, u0, u1]
    · change Brent.brentU M (syzA hs 1 h) t = 0
      rw [e1, u1]
    · change Brent.brentU M (syzA hs 2 h) t = 0
      rw [e2, Pi.neg_apply, u0, neg_zero]
  refine ⟨⟨hU, fun t ht => hUY t (not_om_mem_Y hs ht)⟩, ⟨hQ, fun t ht => ?_⟩⟩
  have hy := congrFun hY t
  have htY := not_om_mem_Y hs ht
  simp only [onSet_apply, htY, ite_true, Pi.zero_apply, Pi.sub_apply, Pi.mul_apply] at hy
  rw [hUY t htY, mul_zero, zero_sub, neg_eq_zero] at hy
  exact hy

end Generic

section Saturated

variable {K : Type u} [Field K] {m r : ℕ} {M : BilinearAlgorithm K 3 2 m r}
variable {C A : Matrix (Fin 3) (Fin 3) K}

/-- With `g = 0`: `S = K′`, so `U ⊆ U_S`. -/
theorem Usp_le_USp (hs : Scaled M) (hg : g M = 0) : R328.Usp M ≤ Brent.USp M := by
  have hle := (syzygy_dimension M hs).1
  have hfin : finrank K (subP1 M (S4BedingterAusschluss.Jspace M)) = finrank K (Kprime M) := by
    have := hg
    unfold g at this
    omega
  have heq := Submodule.eq_of_le_of_finrank_eq hle hfin
  intro u hu
  have hS : u ∈ subP1 M (S4BedingterAusschluss.Jspace M) := by
    rw [heq]
    exact hu.1
  exact ⟨hS, hu⟩

/-- In the saturated case `dim ℛ = u_S`, `Q : ℛ → U_S` is onto; with `g = 0` every element
of `U` is a Frobenius relation value. -/
theorem frobRel_onto (hTwo : (2 : K) = 0) (hs : Scaled M) (hw : FrobWitness M)
    (hC : C.det ≠ 0) (hY : FrobY M C) (hg : g M = 0)
    (hsat : finrank K (relKer M C) = Brent.uS M) :
    ∀ u ∈ R328.Usp M, ∃ R ∈ relKer M C, frobRel M C R = u := by
  have hmem : ∀ h : relKer M C, frobRel M C h ∈ Brent.USp M := by
    intro h
    have hS := frobRel_mem_S (C := C) hs h
    exact ⟨hS, (syzygy_dimension M hs).1 hS, frobRel_mem_KOn hY h.2⟩
  let f : relKer M C →ₗ[K] Brent.USp M :=
    ((frobRel M C).domRestrict (relKer M C)).codRestrict (Brent.USp M) hmem
  have hf : Function.Injective f := by
    intro a b hab
    apply Subtype.ext
    apply frobRel_injective hTwo hs hw hC
    exact congrArg Subtype.val hab
  have hsat' : finrank K (relKer M C) = finrank K (Brent.USp M) := hsat
  have hr : LinearMap.range f = ⊤ := by
    apply Submodule.eq_top_of_finrank_eq
    rw [LinearMap.finrank_range_of_inj hf]
    exact hsat'
  have hsurj : Function.Surjective f := LinearMap.range_eq_top.mp hr
  intro u hu
  obtain ⟨R, hR⟩ := hsurj ⟨u, Usp_le_USp hs hg hu⟩
  exact ⟨R, R.2, congrArg Subtype.val hR⟩

/-- **(NS) applied to `U`.** In the saturated case, a triple `E ∈ U³` with `a·E = 0`
vanishes. -/
theorem ns_vec (hTwo : (2 : K) = 0) (hs : Scaled M) (hw : FrobWitness M) (hV0 : V0 M = ⊥)
    (hC : C.det ≠ 0) (hA : A.det ≠ 0) (hY : FrobY M C) (hK : KappaRel M C A) (hg : g M = 0)
    (hsat : finrank K (relKer M C) = Brent.uS M) (E : Fin 3 → Fin r → K)
    (hE : ∀ k, E k ∈ R328.Usp M) (hsum : ∑ k, aVec M k * E k = 0) : E = 0 := by
  classical
  let D : Matrix (Fin 3) (Fin 3) K := C⁻¹
  let El : Fin 3 → Fin r → K := fun i => ∑ k, D k i • E k
  have hEl (i : Fin 3) : El i ∈ R328.Usp M :=
    Submodule.sum_mem _ fun k _ => Submodule.smul_mem _ _ (hE k)
  choose R hR hRE using fun i => frobRel_onto hTwo hs hw hC hY hg hsat (El i) (hEl i)
  have hX : R = 0 := by
    apply normal_syzygy hTwo hs hw hV0 hC hA hK R (fun i => hR i)
    simp only [hRE]
    funext t
    have hs' := congrFun hsum t
    simp only [Finset.sum_apply, Pi.mul_apply, Pi.zero_apply] at hs' ⊢
    simp only [aVec_eq_inv_ell hC _ t, Finset.sum_mul] at hs'
    simp only [El, Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Finset.mul_sum]
    rw [← hs', Finset.sum_comm]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun k _ => by simp only [D]; ring
  have hEl0 (i : Fin 3) : El i = 0 := by
    rw [← hRE i, hX]
    exact map_zero _
  have hCu : IsUnit C.det := isUnit_iff_ne_zero.mpr hC
  have hDC : D * C = 1 := Matrix.nonsing_inv_mul _ hCu
  funext k t
  have hk : E k t = ∑ i, C i k * El i t := by
    simp only [El, Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Finset.mul_sum]
    rw [Finset.sum_comm]
    have he (k' : Fin 3) : ∑ i, C i k * (D k' i * E k' t) = (D * C) k' k * E k' t := by
      rw [Matrix.mul_apply, Finset.sum_mul]
      exact Finset.sum_congr rfl fun i _ => by ring
    simp only [he, hDC, Matrix.one_apply, ite_mul, one_mul, zero_mul, Finset.sum_ite_eq',
      Finset.mem_univ, ite_true]
  rw [hk]
  simp [hEl0]

/-- On `Ω`, vanishing error triples give `π(aᵢh) = −bᵢh`. -/
theorem pi_on_omega (hs : Scaled M) (h : S8.f0N M)
    (hE : ∀ k, Brent.brentU M (syzA hs k h) = 0) (hE' : ∀ k, Brent.brentQ M (syzA hs k h) = 0)
    {t : Fin r} (ht : t ∈ Om M) :
    R328.piN M h t = -(bVec M 0 t * (h : Fin r → K) t) ∧
      R328.piNl M (direction 0) h t = -(bVec M 1 t * (h : Fin r → K) t) ∧
      R328.piNl M (direction 1) h t = -(bVec M 2 t * (h : Fin r → K) t) := by
  obtain ⟨e0, e1, e2⟩ := brentU_syz hs h
  have hU1 : Brent.uOnH M (direction 1) h = 0 := by rw [← e1]; exact hE 1
  have hU0 : Brent.uOnH M (direction 0) h = 0 := by
    have := hE 2
    rw [e2, neg_eq_zero] at this
    exact this
  have u0 := congrFun hU0 t
  have u1 := congrFun hU1 t
  rw [uOnH_eq, lVec_direction, cLam_direction] at u0 u1
  simp only [Pi.add_apply, Pi.sub_apply, Pi.mul_apply, Pi.zero_apply, cVec,
    Fin.succ_zero_eq_one, Fin.succ_one_eq_two] at u0 u1
  have q1 := congrFun (hE' 1) t
  have q2 := congrFun (hE' 2) t
  rw [brentQ_syzA] at q1 q2
  simp only [Fin.sum_univ_three, piMat, Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, Pi.add_apply, Pi.mul_apply,
    Pi.neg_apply, Pi.zero_apply, mul_zero, add_zero] at q1 q2
  set P0 := R328.piN M h t
  set P1 := R328.piNl M (direction 0) h t
  set P2 := R328.piNl M (direction 1) h t
  set x := (h : Fin r → K) t
  have hA2 : (bVec M 2 t - aVec M 2 t * bVec M 0 t) * (P0 + bVec M 0 t * x) = 0 := by
    linear_combination bVec M 0 t * u1 - q1
  have hA1 : (bVec M 1 t - aVec M 1 t * bVec M 0 t) * (P0 + bVec M 0 t * x) = 0 := by
    linear_combination bVec M 0 t * u0 + q2
  have hrk : ¬ (coeffMat (M.alpha t)).rank = 1 := by
    intro h1
    have h2 := satzG_mem_Om.mp ht
    omega
  have hc : ¬ (cVec M 1 t = 0 ∧ cVec M 2 t = 0) := fun hc =>
    hrk (((scaled_basics_gen M hs).2.2.2.2 t).mpr hc)
  have hP0 : P0 + bVec M 0 t * x = 0 := by
    by_contra hne
    apply hc
    constructor
    · have := (mul_eq_zero.mp hA1).resolve_right hne
      simpa [cVec] using this
    · have := (mul_eq_zero.mp hA2).resolve_right hne
      simpa [cVec] using this
  refine ⟨by linear_combination hP0, ?_, ?_⟩
  · linear_combination u0 + aVec M 1 t * hP0
  · linear_combination u1 + aVec M 2 t * hP0

/-- **(K+), generic form.** In the saturated case with `g = 0`, `ν = 0` in both coordinate
directions and `dim ℛ = u_S`, the relation space is zero. -/
theorem saturated_relKer_eq_bot (hTwo : (2 : K) = 0) (hs : Scaled M) (hw : FrobWitness M)
    (hV0 : V0 M = ⊥) (hC : C.det ≠ 0) (hA : A.det ≠ 0) (hY : FrobY M C) (hK : KappaRel M C A)
    (hg : g M = 0) (hsat : finrank K (relKer M C) = Brent.uS M)
    (hnu0 : Brent.nu M (direction 0) = 0) (hnu1 : Brent.nu M (direction 1) = 0) :
    relKer M C = ⊥ := by
  classical
  -- Step 1: both error triples vanish for every `h ∈ H`.
  have hEU (h : S8.f0N M) : (fun k => Brent.brentU M (syzA hs k h)) = 0 :=
    ns_vec hTwo hs hw hV0 hC hA hY hK hg hsat _ (fun k => (errors_mem_Usp hs hnu0 hnu1 h k).1)
      (a_dot_E hs h)
  have hEQ (h : S8.f0N M) : (fun k => Brent.brentQ M (syzA hs k h)) = 0 := by
    apply ns_vec hTwo hs hw hV0 hC hA hY hK hg hsat _
      (fun k => (errors_mem_Usp hs hnu0 hnu1 h k).2)
    have h1 := a_dot_E' hs h
    have h2 : ∀ k, Brent.brentU M (syzA hs k h) = 0 := fun k => congrFun (hEU h) k
    simp only [h2, mul_zero, Finset.sum_const_zero, add_zero] at h1
    exact h1
  have hpi (h : S8.f0N M) {t : Fin r} (ht : t ∈ Om M) :=
    pi_on_omega hs h (fun k => congrFun (hEU h) k) (fun k => congrFun (hEQ h) k) ht
  -- Step 2: a relation gives an element of `J³₀` in the kernel of `Θ`.
  rw [eq_bot_iff]
  intro R hR
  rw [Submodule.mem_bot]
  let y : Fin 3 → S8.f0N M := fun i => ⟨∑ j, C j i • (R j : Fin r → K), comb_mem_H _ R⟩
  have hyv (i : Fin 3) (t : Fin r) : (y i : Fin r → K) t = ∑ j, C j i * (R j : Fin r → K) t := by
    simp [y, Finset.sum_apply]
  have hsyz (t : Fin r) : ∑ i, aVec M i t * (y i : Fin r → K) t = 0 := by
    have := congrFun (LinearMap.mem_ker.mp hR) t
    rw [relSum_apply, Pi.zero_apply] at this
    rw [← this]
    simp only [hyv, ellV, Finset.mul_sum, Finset.sum_mul]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => by ring
  let yv : Fin 3 → Fin r → K := fun i => (y i : Fin r → K)
  have hyJ : yv ∈ J30 M := by
    refine (mem_J30 M).mpr ⟨fun i => h_mem_J (y i), ?_⟩
    funext t
    have := hsyz t
    rw [Fin.sum_univ_three, show aVec M 0 t = 1 from hs t, one_mul] at this
    simpa [yv] using this
  -- `π(y₀ + a₁y₁ + a₂y₂) = 0`.
  have hpisum : R328.piN M (y 0) + R328.piNl M (direction 0) (y 1) +
      R328.piNl M (direction 1) (y 2) = 0 := by
    have h1 := Brent.a_mul_H_mem_J M hs 1 (y 1)
    have h2 := Brent.a_mul_H_mem_J M hs 2 (y 2)
    have e : (⟨(y 0 : Fin r → K), h_mem_J (y 0)⟩ : S4BedingterAusschluss.Jspace M) +
        ⟨aVec M (0 : Fin 2).succ * (y 1 : Fin r → K), h1⟩ +
        ⟨aVec M (1 : Fin 2).succ * (y 2 : Fin r → K), h2⟩ = 0 := by
      apply Subtype.ext
      have := ((mem_J30 M).mp hyJ).2
      simpa [yv] using this
    rw [← pi_a_mul 0 (y 1) h1, ← pi_a_mul 1 (y 2) h2, ← pi_self (y 0) (h_mem_J (y 0)),
      ← map_add, ← map_add, e, map_zero]
  have hTheta : Theta M yv = 0 := by
    funext t
    by_cases ht : t ∈ Om M
    · have e := congrFun hpisum t
      obtain ⟨p0, -, -⟩ := hpi (y 0) ht
      obtain ⟨-, p1, -⟩ := hpi (y 1) ht
      obtain ⟨-, -, p2⟩ := hpi (y 2) ht
      simp only [Pi.add_apply, Pi.zero_apply, p0, p1, p2] at e
      rw [Theta_apply, Fin.sum_univ_three]
      simp only [Pi.add_apply, Pi.mul_apply, Pi.zero_apply, yv]
      linear_combination -e
    · have hY := not_om_mem_Y hs ht
      obtain ⟨hc1, hc2⟩ := ((scaled_basics_gen M hs).2.2.2.2 t).mp (satzG_mem_Yset.mp hY)
      rw [(decomp_gen M hs).2.2.1 yv hyJ]
      simp [Pi.add_apply, Pi.mul_apply, hc1, hc2]
  have hy0 : yv = 0 := by
    apply (decomp_gen M hs).2.2.2.1 hyJ (J30 M).zero_mem
    rw [hTheta, map_zero]
  -- Step 3: `Cᵀ R = 0` gives `R = 0`.
  have hCt : C.transpose.det ≠ 0 := by rwa [Matrix.det_transpose]
  funext j
  apply Subtype.ext
  funext t
  have hv : C.transpose.mulVec (fun j => (R j : Fin r → K) t) = 0 := by
    funext i
    have := congrFun (congrFun hy0 i) t
    simp only [yv, hyv, Pi.zero_apply] at this
    simpa [Matrix.mulVec, dotProduct] using this
  have := congrFun (Matrix.eq_zero_of_mulVec_eq_zero hCt hv) j
  simpa using this

end Saturated

end YangBounds.Slope.Binary

open YangBounds.Slope.Binary in
#print axioms brentU_syz
open YangBounds.Slope.Binary in
#print axioms ns_vec
open YangBounds.Slope.Binary in
#print axioms saturated_relKer_eq_bot
