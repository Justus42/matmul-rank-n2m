module

public import YangBounds.Slope558

@[expose] public section

noncomputable section

namespace YangBounds.Slope.Brent

open S4BedingterAusschluss K327 Fam Fam3 Module
open R328 (Gmap cLam lVec Usp)

universe u

variable {k : Type u} [Field k] {m r : ℕ}
variable {alg : BilinearAlgorithm k 3 2 m r} {M : BilinearAlgorithm (RatFunc k) 3 2 m r}

local notation "F" => RatFunc k
local notation "V" => (Fin r → F)
local notation "H" => S8.f0N

variable (M) in
/-- Actual first errors supported entirely on Y. -/
def pureY : Submodule F V := LinearMap.range (brentU M) ⊓ KOn (Yset M)

variable (M) in
def pY : ℕ := finrank F (pureY M)

/-- The Ω part of the proof of brentU_jDiag_eq_zero needs no condition on Y.
Apply the triangle coupling before restricting the return space. -/
theorem brentU_jDiag_on_Om (hs : Scaled M) (hTwo : (2 : F) = 0) {f : Fin 3 → H M}
    (hf : f ∈ DE M) (hu1 : uOnH M (direction 0) (f 1) = 0)
    (hu2 : uOnH M (direction 1) (f 2) = 0) (hj : jDiag M f ∈ J30 M)
    : onSet (Om M) (brentU M ⟨_, hj⟩) = 0 := by
  classical
  have ha0 : aVec M 0 = 1 := basics_aVec_zero M hs
  have hE := ((mem_DE).mp hf).2
  obtain ⟨g, hg'⟩ := LinearMap.exists_extend (piJ M)
  have hg : ∀ (v : V) (hv : v ∈ S4BedingterAusschluss.Jspace M), g v = piJ M ⟨v, hv⟩ :=
    fun v hv => by rw [← hg']; rfl
  let T : Fin 3 → Fin 3 → H M := ![![f 0, 0, 0], ![0, f 1, 0], ![0, 0, f 2]]
  have hT : ∀ i k, psi M (T i k) = 0 := by
    intro i k
    fin_cases i <;> fin_cases k <;> simp [T, hE]
  funext t
  rw [onSet_apply]
  split_ifs with ht
  · have htri := triangle_coupling M hs hg T hT ht
    have hbr := congrFun (brentU_eq_ext M hg ⟨_, hj⟩) t
    have hu1t := congrFun hu1 t
    have hu2t := congrFun hu2 t
    have ha0t := congrFun ha0 t
    rw [Pi.zero_apply, hbr]
    simp only [Pi.zero_apply] at hu1t hu2t
    simp only [Pi.one_apply] at ha0t
    simp only [Theta_apply, Pi.mul_apply, Fin.sum_univ_three, Pi.add_apply,
      T, ha0, one_mul, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.vecHead,
      Matrix.vecTail, Function.comp_apply, Fin.succ_zero_eq_one, map_zero,
      ZeroMemClass.coe_zero, Pi.zero_apply, mul_zero, add_zero, zero_add, ha0t, one_mul,
      hu1t, hu2t] at htri
    simp only [Pi.sub_apply, Pi.mul_apply, Theta_apply, Fin.sum_univ_three,
      jDiag, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.vecHead,
      Matrix.vecTail, Function.comp_apply, Fin.succ_zero_eq_one, Pi.add_apply, ha0t, one_mul]
    have h2 : (2 : F) * ((bVec M 0 t * (f 0 : V) t + bVec M 1 t * (aVec M 1 t * (f 1 : V) t) +
        bVec M 2 t * (aVec M 2 t * (f 2 : V) t))) = 0 := by rw [hTwo, zero_mul]
    linear_combination -htri - h2
  · rfl

/-- The full return error is pure on Mret, before taking the kernel of retY. -/
theorem retJ_pure (hm : Moves alg M) (hTwo : (2 : F) = 0)
    (x : V0 M) (hx : (x : V) ∈ Mret (M := M)) :
    brentU M (retJ M (scaled_of_moves hm) hTwo x) ∈ pureY M := by
  have hs := scaled_of_moves hm
  have hxW := x.2
  obtain ⟨hxF, hxE⟩ := Submodule.mem_inf.mp hx
  have hxE0 : (x : V) ∈ E0V M :=
    (Submodule.mem_inf.mp (Submodule.mem_inf.mp hxF).1).1
  obtain ⟨h, hh, he⟩ := hxE0
  obtain ⟨g, hg, hge⟩ := Submodule.mem_comap.mp hxE
  have he' : (h : V) = (x : V) := he
  have hgh : (g : V) = aVec M 1 * aVec M 1 * (h : V) := by
    rw [he']
    exact hge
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
  have hj : jDiag M (retTriple g h) ∈ J30 M := by
    rw [jDiag_retTriple hgh, he']
    exact jRet_mem_J30 hs hTwo hxW
  have hsub : (⟨jDiag M (retTriple g h), hj⟩ : J30 M) = retJ M hs hTwo x :=
    Subtype.ext (by
      change jDiag M (retTriple g h) = jRet M (x : V)
      rw [jDiag_retTriple hgh, he'])
  have ho := brentU_jDiag_on_Om hs hTwo hDE hu1 hu2 hj
  rw [hsub] at ho
  refine ⟨⟨_, rfl⟩, mem_KOn.mpr ?_⟩
  intro t ht
  have htO : t ∈ Om M := by
    by_contra hn
    exact ht (mem_Y_of_not_mem_Om hm hn)
  simpa only [onSet_apply, if_pos htO, Pi.zero_apply] using congrFun ho t

theorem Mret0_cost_pure (hm : Moves alg M) (hTwo : (2 : F) = 0) :
    finrank F ↥(Mret (M := M)) ≤ finrank F ↥(Mret0 (scaled_of_moves hm) hTwo) + pY M := by
  let hs := scaled_of_moves hm
  let P := Mret (M := M)
  have hP : P ≤ V0 M := Mret_le_V0
  set P' := P.comap (V0 M).subtype
  have hP' : finrank F ↥P' = finrank F ↥P :=
    (Submodule.comapSubtypeEquivOfLe hP).finrank_eq
  have hK : finrank F ↥(retKer hs hTwo P) = finrank F ↥(P' ⊓ LinearMap.ker (retY M hs hTwo)) :=
    Submodule.finrank_map_subtype_eq _ _
  have h := YangN3Teil3.finrank_map_add_finrank_inf_ker (retY M hs hTwo) P'
  have hmap : P'.map (retY M hs hTwo) ≤ pureY M := by
    rintro _ ⟨x, hx, rfl⟩
    have hu := retJ_pure hm hTwo x hx
    change onSet (Yset M) (brentU M (retJ M hs hTwo x)) ∈ pureY M
    rw [onSet_of_mem_KOn hu.2]
    exact hu
  have h2 := Submodule.finrank_mono hmap
  change finrank F P ≤ finrank F (retKer hs hTwo P) + finrank F (pureY M)
  omega

theorem ret0_v_pure (hm : Moves alg M) (hTwo : (2 : F) = 0) :
    (finrank F ↥(D0 M) : ℤ) ≤ finrank F ↥(E0V M) + 4 * v M + pY M := by
  have h17 := ret17 hm hTwo
  have hc := Mret0_cost_pure hm hTwo
  have h18 := ret18 hm hTwo
  have hH2 := H2_of_moves hm hTwo
  have hα := alphaE_le_v (M := M)
  omega

end YangBounds.Slope.Brent
