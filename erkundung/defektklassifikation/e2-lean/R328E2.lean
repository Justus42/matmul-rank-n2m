module

public import YangBounds.R328D

@[expose] public section

/-! # Brent coupling and the quadratic bound for `f₀(N)` -/

namespace YangBounds
namespace R328

open S4BedingterAusschluss K327 Fam Fam3 Module
open S8 (f0N)
open scoped BigOperators

universe u

variable {K : Type u} [Field K]

section Coupling

variable {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r)

private theorem dsp_eq_bot_of_card (hs : Scaled alg)
    (hY : (Yset alg).card = 2 * finrank K (Kprime alg)) : Dsp alg = ⊥ := by
  apply Submodule.finrank_eq_zero.mp
  have hD := d1 alg hs
  omega

private theorem mem_Y_iff_c_zero (hs : Scaled alg) (t : Fin r) :
    t ∈ Yset alg ↔ cVec alg 1 t = 0 ∧ cVec alg 2 t = 0 :=
  satzG_mem_Yset.trans ((scaled_basics_gen alg hs).2.2.2.2 t)

private theorem theta_zero_on_Y (hs : Scaled alg) {j : Fin 3 → Fin r → K}
    (hj : j ∈ J30 alg) {t : Fin r} (ht : t ∈ Yset alg) : Theta alg j t = 0 := by
  obtain ⟨hc₁, hc₂⟩ := (mem_Y_iff_c_zero alg hs t).mp ht
  rw [(decomp_gen alg hs).2.2.1 j hj]
  simp [Pi.add_apply, Pi.mul_apply, hc₁, hc₂]

private theorem b_eq_on_Y (hs : Scaled alg) (i : Fin 3) {t : Fin r} (ht : t ∈ Yset alg) :
    bVec alg i t = aVec alg i t * bVec alg 0 t := by
  obtain ⟨hc₁, hc₂⟩ := (mem_Y_iff_c_zero alg hs t).mp ht
  fin_cases i
  · simp [basics_aVec_zero alg hs]
  · exact sub_eq_zero.mp hc₁
  · exact sub_eq_zero.mp hc₂

/-- (N1). The Brent sum `∑ aᵢ π(jᵢ)` is `Θ(j)` on the syzygy space. -/
theorem e2_brent_n1 (hs : Scaled alg)
    (hY : (Yset alg).card = 2 * finrank K (Kprime alg))
    (j : Fin 3 → Fin r → K) (hj : j ∈ J30 alg) :
    (∑ i, aVec alg i * piJ alg ⟨j i, ((mem_J30 alg).mp hj).1 i⟩) = Theta alg j := by
  let p (i : Fin 3) := piJ alg ⟨j i, ((mem_J30 alg).mp hj).1 i⟩
  let u := (∑ i, aVec alg i * p i) - Theta alg j
  let w := ∑ i, bVec alg i * p i
  obtain ⟨-, -, -, -, -, -, -, hbpi, hApi, -⟩ := brent_groups_gen alg hs
  have hBrent (i : Fin 3) :
      aVec alg i * p i - bVec alg i * j i ∈ Kprime alg ∧
        bVec alg i * p i ∈ Kprime alg := by
    obtain ⟨y, hy⟩ := (mem_Jspace alg).mp (((mem_J30 alg).mp hj).1 i)
    have hy' : jv alg y = j i := hy
    have hp : p i = piv alg y :=
      piJ_eq alg ⟨j i, ((mem_J30 alg).mp hj).1 i⟩ y hy'
    rw [hp, ← hy']
    exact ⟨hApi i y, hbpi i y⟩
  have hu : u ∈ Kprime alg := by
    change (∑ i, aVec alg i * p i) - Theta alg j ∈ Kprime alg
    rw [Theta_apply, ← Finset.sum_sub_distrib]
    exact Submodule.sum_mem _ (fun i _ => (hBrent i).1)
  have hw : w ∈ Kprime alg := Submodule.sum_mem _ (fun i _ => (hBrent i).2)
  have hmem : (u, w) ∈ Dsp alg := by
    refine Submodule.mem_inf.2 ⟨⟨hu, hw⟩, ?_⟩
    rw [LinearMap.mem_ker, LinearMap.comp_apply, Gmap_apply]
    funext t
    rw [onSet_apply]
    split_ifs with ht
    · simp only [u, w, Pi.sub_apply, Pi.mul_apply, Finset.sum_apply,
        theta_zero_on_Y alg hs hj ht, sub_zero, Pi.zero_apply, Finset.mul_sum]
      apply sub_eq_zero.mpr
      apply Finset.sum_congr rfl
      intro i _
      rw [b_eq_on_Y alg hs i ht]
      ring
    · rfl
  rw [dsp_eq_bot_of_card alg hs hY, Submodule.mem_bot, Prod.mk_eq_zero] at hmem
  exact sub_eq_zero.mp hmem.1

private theorem a_mul_mem_J (hs : Scaled alg) (h : f0N alg) (i : Fin 3) :
    aVec alg i * (h : Fin r → K) ∈ Jspace alg := by
  obtain ⟨h₀, h₁, h₂⟩ := f0N_mul_mem_J alg h.2
  fin_cases i
  · simpa [basics_aVec_zero alg hs] using h₀
  · exact h₁
  · exact h₂

/-- (N3). On the complement of `Y`, `π(aᵢ h) = −bᵢ h` for `h ∈ f₀(N)`. -/
theorem e2_brent_n3 (hs : Scaled alg)
    (hY : (Yset alg).card = 2 * finrank K (Kprime alg))
    (h : f0N alg) (i : Fin 3) (t : Fin r) (ht : t ∉ Yset alg) :
    piJ alg ⟨aVec alg i * (h : Fin r → K), by exact a_mul_mem_J alg hs h i⟩ t =
      -(bVec alg i t * (h : Fin r → K) t) := by
  let dir : Fin 2 → Fin 2 → K := ![![1, 0], ![0, 1]]
  have ha (l : Fin 2) : lVec alg (dir l) = aVec alg l.succ := by
    fin_cases l <;> simp [dir, lVec]
  have hc (l : Fin 2) : cLam alg (dir l) = cVec alg l.succ := by
    fin_cases l <;> simp [dir, cLam]
  have hFl (l : Fin 2 → K) : Fl alg l h = 0 := by
    have hm := (d2 alg hs l h).1
    rwa [dsp_eq_bot_of_card alg hs hY, Submodule.mem_bot] at hm
  have hProduct (l : Fin 2) :
      cVec alg l.succ t * (piN alg h t + bVec alg 0 t * (h : Fin r → K) t) = 0 := by
    have hG := (d2 alg hs (dir l) h).2
    rw [hFl, map_zero, hc] at hG
    exact (congrFun hG t).symm
  have hBase : piN alg h t = -(bVec alg 0 t * (h : Fin r → K) t) := by
    have hSum : piN alg h t + bVec alg 0 t * (h : Fin r → K) t = 0 := by
      by_cases h₁ : cVec alg 1 t = 0
      · have h₂ : cVec alg 2 t ≠ 0 := fun h₂ => ht ((mem_Y_iff_c_zero alg hs t).mpr ⟨h₁, h₂⟩)
        exact (mul_eq_zero.mp (hProduct 1)).resolve_left h₂
      · exact (mul_eq_zero.mp (hProduct 0)).resolve_left h₁
    linear_combination hSum
  have hNext (l : Fin 2) :
      piJ alg ⟨aVec alg l.succ * (h : Fin r → K), a_mul_mem_J alg hs h l.succ⟩ t =
        -(bVec alg l.succ t * (h : Fin r → K) t) := by
    have hPi : piNl alg (dir l) h =
        piJ alg ⟨aVec alg l.succ * (h : Fin r → K), a_mul_mem_J alg hs h l.succ⟩ := by
      rw [piNl_apply]
      apply congrArg (piJ alg)
      apply Subtype.ext
      change lVec alg (dir l) * (h : Fin r → K) = _
      rw [ha]
    have hFirst : (Fl alg (dir l) h).1 = 0 := congrArg Prod.fst (hFl (dir l))
    rw [Fl_fst, hPi, ha, hc] at hFirst
    have he := congrFun hFirst t
    simp only [Pi.add_apply, Pi.sub_apply, Pi.mul_apply, Pi.zero_apply, hBase, cVec] at he
    linear_combination he
  fin_cases i
  · have hPi : piJ alg ⟨aVec alg 0 * (h : Fin r → K), a_mul_mem_J alg hs h 0⟩ = piN alg h := by
      rw [piN_apply]
      apply congrArg (piJ alg)
      apply Subtype.ext
      change aVec alg 0 * (h : Fin r → K) = h
      rw [basics_aVec_zero alg hs, one_mul]
    change piJ alg ⟨aVec alg 0 * (h : Fin r → K), a_mul_mem_J alg hs h 0⟩ t = _
    rw [hPi]
    exact hBase
  · exact hNext 0
  · exact hNext 1

private theorem mem_J30_of_sum (hs : Scaled alg) (j : Fin 3 → Fin r → K)
    (hj : ∀ i, j i ∈ Jspace alg) (hSum : ∑ i, aVec alg i * j i = 0) : j ∈ J30 alg := by
  rw [Fin.sum_univ_three, basics_aVec_zero alg hs, one_mul] at hSum
  exact (mem_J30 alg).mpr ⟨hj, hSum⟩

private theorem eq_zero_of_theta (hs : Scaled alg) {j : Fin 3 → Fin r → K}
    (hj : j ∈ J30 alg) (h : Theta alg j = 0) : j = 0 := by
  apply (decomp_gen alg hs).2.2.2.1 hj ((J30 alg).zero_mem)
  rwa [map_zero]

-- Lokale Kopie des privaten Satzes `e0_triple` aus R328E0.lean, mit Beweis über (N3).
private theorem e0_triple (hs : Scaled alg)
    (hY : (Yset alg).card = 2 * finrank K (Kprime alg)) {h0 h1 h2 : Fin r → K}
    (hh0 : h0 ∈ f0N alg) (hh1 : h1 ∈ f0N alg) (hh2 : h2 ∈ f0N alg)
    (hsum : h0 + aVec alg 1 * h1 + aVec alg 2 * h2 = 0) : h0 = 0 ∧ h1 = 0 ∧ h2 = 0 := by
  let h : Fin 3 → f0N alg := ![⟨h0, hh0⟩, ⟨h1, hh1⟩, ⟨h2, hh2⟩]
  let j : Fin 3 → Fin r → K := fun i => h i
  let x (i : Fin 3) : Jspace alg := ⟨aVec alg i * (h i : Fin r → K), a_mul_mem_J alg hs (h i) i⟩
  have hs₀ : ∑ i, aVec alg i * j i = 0 := by
    rw [Fin.sum_univ_three, basics_aVec_zero alg hs, one_mul]
    exact hsum
  have hj : j ∈ J30 alg := mem_J30_of_sum alg hs j (fun i => (f0N_mul_mem_J alg (h i).2).1) hs₀
  have hx : ∑ i, x i = 0 := by
    apply Subtype.ext
    rw [Submodule.coe_sum]
    exact hs₀
  have hPi : ∑ i, piJ alg (x i) = 0 := by
    rw [← map_sum, hx, map_zero]
  have hTheta : Theta alg j = 0 := by
    funext t
    by_cases ht : t ∈ Yset alg
    · exact theta_zero_on_Y alg hs hj ht
    · have he := congrFun hPi t
      simp only [Finset.sum_apply, Pi.zero_apply, x, e2_brent_n3 alg hs hY _ _ t ht,
        Finset.sum_neg_distrib] at he
      simp only [Theta_apply, Finset.sum_apply, Pi.mul_apply, Pi.zero_apply]
      exact neg_eq_zero.mp he
  have hz := eq_zero_of_theta alg hs hj hTheta
  exact ⟨congrFun hz 0, congrFun hz 1, congrFun hz 2⟩

private theorem symmetric_relation_zero (hs : Scaled alg) (hTwo : (2 : K) ≠ 0)
    (hY : (Yset alg).card = 2 * finrank K (Kprime alg))
    (h : Fin 3 → Fin 3 → f0N alg) (hSym : ∀ i j, h i j = h j i)
    (hSum : ∑ i, aVec alg i * (∑ l, aVec alg l * (h i l : Fin r → K)) = 0) :
    ∀ i l, h i l = 0 := by
  let j (i : Fin 3) : Fin r → K := ∑ l, aVec alg l * (h i l : Fin r → K)
  have hj : ∀ i, j i ∈ Jspace alg :=
    fun i => Submodule.sum_mem _ (fun l _ => a_mul_mem_J alg hs (h i l) l)
  have hj30 := mem_J30_of_sum alg hs j hj hSum
  have hTheta : Theta alg j = 0 := by
    funext t
    by_cases ht : t ∈ Yset alg
    · exact theta_zero_on_Y alg hs hj30 ht
    · have hRows (i : Fin 3) : piJ alg ⟨j i, hj i⟩ t =
          -(∑ l, bVec alg l t * (h i l : Fin r → K) t) := by
        let x (l : Fin 3) : Jspace alg :=
          ⟨aVec alg l * (h i l : Fin r → K), a_mul_mem_J alg hs (h i l) l⟩
        have hji : (⟨j i, hj i⟩ : Jspace alg) = ∑ l, x l := by
          apply Subtype.ext
          rw [Submodule.coe_sum]
        rw [hji, map_sum]
        simp only [Finset.sum_apply, x, e2_brent_n3 alg hs hY _ _ t ht, Finset.sum_neg_distrib]
      have hSwap : (∑ i, aVec alg i t * (∑ l, bVec alg l t * (h i l : Fin r → K) t)) =
          Theta alg j t := by
        simp only [Theta_apply, j, Finset.sum_apply, Pi.mul_apply, Finset.mul_sum]
        rw [Finset.sum_comm]
        apply Finset.sum_congr rfl
        intro i _
        apply Finset.sum_congr rfl
        intro l _
        rw [hSym l i]
        ring
      have hN1 := congrFun (e2_brent_n1 alg hs hY j hj30) t
      simp only [Finset.sum_apply, Pi.mul_apply, hRows, mul_neg, Finset.sum_neg_distrib] at hN1
      rw [hSwap] at hN1
      have hTwice : (2 : K) * Theta alg j t = 0 := by linear_combination -hN1
      exact (mul_eq_zero.mp hTwice).resolve_left hTwo
  have hz := eq_zero_of_theta alg hs hj30 hTheta
  intro i l
  have hRow := congrFun hz i
  change (∑ l, aVec alg l * (h i l : Fin r → K)) = 0 at hRow
  rw [Fin.sum_univ_three, basics_aVec_zero alg hs, one_mul] at hRow
  obtain ⟨h₀, h₁, h₂⟩ := e0_triple alg hs hY (h i 0).2 (h i 1).2 (h i 2).2 hRow
  fin_cases l
  · exact Subtype.ext h₀
  · exact Subtype.ext h₁
  · exact Subtype.ext h₂

end Coupling

/-- With `D = 0` and `2 ≠ 0`, the six quadratic monomials act independently on `f₀(N)`. -/
theorem e2 {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (hTwo : (2 : K) ≠ 0)
    (hY : (Yset alg).card = 2 * finrank K (Kprime alg)) :
    6 * finrank K (f0N alg) ≤ finrank K (subP1 alg (Jspace alg)) := by
  let a := aVec alg 1
  let b := aVec alg 2
  let proj (i : Fin 6) : (Fin 6 → f0N alg) →ₗ[K] (Fin r → K) :=
    (f0N alg).subtype.comp (LinearMap.proj i)
  let term (v : Fin r → K) (i : Fin 6) := (LinearMap.mulLeft K v).comp (proj i)
  let μ := proj 0 + term a 1 + term b 2 + term (a * a) 3 + term (a * b) 4 + term (b * b) 5
  have hμ (p : Fin 6 → f0N alg) :
      μ p = (p 0 : Fin r → K) + a * p 1 + b * p 2 +
        (a * a) * p 3 + (a * b) * p 4 + (b * b) * p 5 := rfl
  have hMem (p : Fin 6 → f0N alg) : μ p ∈ subP1 alg (Jspace alg) := by
    let J := Jspace alg
    let S := subP1 alg J
    have hJ (i : Fin 6) := f0N_mul_mem_J alg (p i).2
    have hLift {v : Fin r → K} (hv : v ∈ J) : v ∈ S :=
      Submodule.mem_sup_left (Submodule.mem_sup_left hv)
    have hA {v : Fin r → K} (hv : v ∈ J) : a * v ∈ S :=
      Submodule.mem_sup_left (Submodule.mem_sup_right ⟨v, hv, rfl⟩)
    have hB {v : Fin r → K} (hv : v ∈ J) : b * v ∈ S :=
      Submodule.mem_sup_right ⟨v, hv, rfl⟩
    rw [hμ, mul_assoc a a, mul_assoc a b, mul_assoc b b]
    exact S.add_mem
      (S.add_mem (S.add_mem (S.add_mem (S.add_mem (hLift (hJ 0).1) (hLift (hJ 1).2.1))
        (hLift (hJ 2).2.2)) (hA (hJ 3).2.1)) (hA (hJ 4).2.2)) (hB (hJ 5).2.2)
  have hInj : Function.Injective (μ.codRestrict (subP1 alg (Jspace alg)) hMem) := by
    refine (injective_iff_map_eq_zero _).2 ?_
    intro p hp
    have hp₀ : μ p = 0 := congrArg Subtype.val hp
    -- Distribute each mixed coefficient equally between the two symmetric positions.
    let h : Fin 3 → Fin 3 → f0N alg :=
      ![![p 0, (2 : K)⁻¹ • p 1, (2 : K)⁻¹ • p 2],
        ![(2 : K)⁻¹ • p 1, p 3, (2 : K)⁻¹ • p 4],
        ![(2 : K)⁻¹ • p 2, (2 : K)⁻¹ • p 4, p 5]]
    have hSym : ∀ i l, h i l = h l i := by
      intro i l
      fin_cases i <;> fin_cases l <;> rfl
    have hSum : (∑ i, aVec alg i * (∑ l, aVec alg l * (h i l : Fin r → K))) = μ p := by
      funext t
      rw [hμ, Fin.sum_univ_three]
      simp only [Fin.sum_univ_three, h, Matrix.cons_val_zero, Matrix.cons_val_one,
        Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, basics_aVec_zero alg hs,
        Submodule.coe_smul, Pi.one_apply, Pi.add_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul, a, b]
      field_simp [hTwo]
      ring
    have hz := symmetric_relation_zero alg hs hTwo hY h hSym (hSum.trans hp₀)
    have hInv : (2 : K)⁻¹ ≠ 0 := inv_ne_zero hTwo
    have unhalf {v : f0N alg} (hv : (2 : K)⁻¹ • v = 0) : v = 0 :=
      (smul_eq_zero.mp hv).resolve_left hInv
    funext i
    fin_cases i
    · exact hz 0 0
    · exact unhalf (hz 0 1)
    · exact unhalf (hz 0 2)
    · exact hz 1 1
    · exact unhalf (hz 1 2)
    · exact hz 2 2
  have hDim := LinearMap.finrank_le_finrank_of_injective hInj
  simpa only [Module.finrank_pi_fintype, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
    smul_eq_mul] using hDim

/-- The quadratic bound with the ambient dimension of `K′`. -/
theorem e2_kprime {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (hTwo : (2 : K) ≠ 0)
    (hY : (Yset alg).card = 2 * finrank K (Kprime alg)) :
    6 * finrank K (f0N alg) ≤ finrank K (Kprime alg) := by
  have hle : subP1 alg (Jspace alg) ≤ Kprime alg :=
    sup_le (sup_le (decomp_J_le_Kprime alg hs) (S8.hyp_map_mul_le_Kprime alg 1))
      (S8.hyp_map_mul_le_Kprime alg 2)
  exact (e2 alg hs hTwo hY).trans (Submodule.finrank_mono hle)

/-- At length `59` for `⟨3, 2, 12⟩`, the nullspace has dimension at most three. -/
theorem e2_m12 (alg : BilinearAlgorithm K 3 2 12 59) (hs : Scaled alg)
    (hTwo : (2 : K) ≠ 0)
    (hY : (Yset alg).card = 2 * finrank K (Kprime alg)) :
    finrank K (f0N alg) ≤ 3 := by
  have hLen := decomp_finrank_Kprime alg
  have hBound := e2_kprime alg hs hTwo hY
  omega

#print axioms e2_brent_n1
#print axioms e2_brent_n3
#print axioms e2
#print axioms e2_kprime
#print axioms e2_m12

end R328
end YangBounds
