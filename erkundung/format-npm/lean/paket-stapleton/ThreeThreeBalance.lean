module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.PlusOneSlice
public import YangBounds.PlusOneLast
public import YangBounds.ThreeThreeChain

@[expose] public section

/-!
# ⟨3,3,m⟩ plus one, stage 1: the probe `d = a = 2`, the balance (Bil) and the chain in the frame

Exploration package `erkundung/format-npm/lean/paket-stapleton/`, outside the project stages,
not checked, no status. Prose source: `erkundung/fable-333-plus-eins.md` (Fable), §1, §3, §4.1.

The frame is the one of `PlusOneFrame` with `d = a = 2`, i.e. `n = p = 3`: an algorithm
`alg : BilinearAlgorithm K (2+1) (2+1) m r`, inner row `e₀`, `U = Y²`, everything multiplied by
`u = A_{e₀}` (Fable divides by `u`; under SN1 both give the same dimensions). Translation:

| Fable | here |
|---|---|
| `J = u ⊙ b(U)` | `J alg` (`dim = 2m`, `finrank_J`) |
| `q_i` | `qv alg i` |
| `P = 𝒜J`, `l = dim P/J` | `Asp alg * J alg`, `l = rk Lq` (`finrank_P`) |
| `h = 2m − s`, `s = dim D` | `h = rk Hq`, `D = kerR alg` (`finrank_range_Hq_two`) |
| `L = (𝒜𝒦)^⊥`, `d = dim L` | `Dv alg` |
| `j = dim 𝒜L` | `finrank (Gsp alg)` |
| `C_k`, `V_j` | `chain33 alg (k+2)`, `chain33 alg j / chain33 alg (j+1)` |

## Main results

* Probe: `probe_*` restate the package theorems (budget, dual budget, dual inclusion, master
  inequality, `B_* ≥ 0`, generic point, weighted quadrics) at `d = a = 2`; they elaborate
  without any change of the package.
* `finrank_range_Hq_two`: for `d = 2`, `h = rk H = a·m − s` with `s = dim (ker F₁ ∩ ker F₂)`.
* `balance` (Fable (Bil)): with `ε₁ = dim L − (m − 2e + h)`, `ε₂ = j − dim L`,
  `t₁ = 2m + l − 2j`, all three nonnegative, and `g + 2ε₁ + 2ε₂ + t₁ = 4e` with `g = 2h − l`.
* `balance_rigid` (Fable §3, Folgerung): for `e = 1`, `g ≥ 3`: `dim L = m − 2 + h`,
  `𝒜L = L` and `2m + l − 2 dim L = 4 − g`.
* `chain33`, with `chain33_two` (`C₀ = u ⊙ b(D)`, so `dim C₀ = s`), `layer_two_le33` (L12):
  `dim V₂ ≤ 2h − l = g`.

No `sorry`, no own axiom, no `native_decide`.
-/

namespace YangBounds
namespace ThreeThree

open Module PlusOne

universe u

/-! ## Probe `d = a = 2` -/

section Probe

variable {K : Type u} [Field K] {m r : ℕ} (alg : BilinearAlgorithm K (2 + 1) (2 + 1) m r)

theorem probe_mul_budget_num (h1 : SN1 alg) (e : ℕ) (hr : r = (2 + 1 + (2 + 1)) * m + e) :
    finrank K (Asp alg * LinearMap.ker (W alg)) + finrank K (LinearMap.range (Hq alg)) ≤
      2 * m + (2 + 1) * (m + e) :=
  mul_budget_num alg h1 e hr

theorem probe_dual_budget_num (h1 : SN1 alg) (e : ℕ) (hr : r = (2 + 1 + (2 + 1)) * m + e) :
    m + finrank K (LinearMap.range (Hq alg)) ≤ finrank K (Gsp alg) + 2 * e :=
  dual_budget_num alg h1 e hr

theorem probe_dual_inclusion (Z : Fin 2 → Matrix (Fin (2 + 1)) (Fin m) K)
    (hZ : Mmap alg Z = 0) (i : Fin 2) (Φ : Matrix (Fin (2 + 1)) (Fin m) K)
    (hΦ : Wdual alg Φ ∈ Gsp alg) : frob Φ (Z i) = 0 :=
  dual_inclusion alg Z hZ i Φ hΦ

theorem probe_dual_rest_nonneg (h1 : SN1 alg) :
    2 * finrank K (Gsp alg) ≤ finrank K (Asp alg * J alg) :=
  dual_rest_nonneg alg h1

theorem probe_master_inequality (h1 : SN1 alg) (e : ℕ) (hr : r = (2 + 1 + (2 + 1)) * m + e) :
    2 * finrank K (LinearMap.range (Hq alg)) + 2 * m ≤
      finrank K (Asp alg * J alg) + 2 * (2 * e) :=
  master_inequality alg h1 e hr

theorem probe_finrank_P (h1 : SN1 alg) :
    finrank K (Asp alg * J alg) = 2 * m + finrank K (LinearMap.range (Lq alg)) :=
  finrank_P alg h1

theorem probe_generic (hα : ∀ t, alg.alpha t ≠ 0) :
    SN1 (genAlg alg) ∧ SN2 (genAlg alg) ∧ QuadPolar (genAlg alg) :=
  ⟨genSN1 alg hα, genSN2 alg, quadPolar_genAlg alg⟩

end Probe

/-! ## `h = a·m − s` for `d = 2` -/

section RankH

variable {K : Type u} [Field K] {a m r : ℕ} (alg : BilinearAlgorithm K (2 + 1) (a + 1) m r)

/-- `η ↦ [[0, η], [−η, 0]]`, the skew matrices of size 2. -/
def skewTwo : (Fin a → Fin m → K) →ₗ[K] YangN4Haupt.skewSpace K (Fin a → Fin m → K) 2 where
  toFun η := ⟨![![0, η], ![-η, 0]], by
    refine ⟨fun i => ?_, fun i j => ?_⟩
    · fin_cases i <;> rfl
    · fin_cases i <;> fin_cases j <;> simp⟩
  map_add' η η' := by
    apply Subtype.ext
    funext i j
    fin_cases i <;> fin_cases j <;> simp [add_comm]
  map_smul' c η := by
    apply Subtype.ext
    funext i j
    fin_cases i <;> fin_cases j <;> simp

theorem skewTwo_surjective : Function.Surjective (skewTwo (K := K) (a := a) (m := m)) := by
  rintro ⟨c, hc0, hcs⟩
  refine ⟨c 0 1, Subtype.ext ?_⟩
  funext i j
  fin_cases i <;> fin_cases j
  · exact (hc0 0).symm
  · rfl
  · show -c 0 1 = c 1 0
    rw [hcs 0 1]
  · exact (hc0 1).symm

theorem Hq_skewTwo (η : Fin a → Fin m → K) :
    Hq alg (skewTwo η) = ![Fq alg 1 η, -Fq alg 0 η] := by
  funext i
  fin_cases i
  · simp [Hq, Lq, skewTwo, YangN4Haupt.sumMap_apply, Fin.sum_univ_two]
  · simp [Hq, Lq, skewTwo, YangN4Haupt.sumMap_apply, Fin.sum_univ_two]

/-- **`h = a·m − s`** for `d = 2`: `rk H = dim U − dim (ker F₁ ∩ ker F₂)`. -/
theorem finrank_range_Hq_two :
    finrank K (LinearMap.range (Hq alg)) + finrank K (kerR alg) = a * m := by
  have hrange : LinearMap.range (Hq alg ∘ₗ skewTwo) = LinearMap.range (Hq alg) := by
    rw [LinearMap.range_comp, LinearMap.range_eq_top.2 skewTwo_surjective, Submodule.map_top]
  have hker : LinearMap.ker (Hq alg ∘ₗ skewTwo) = kerR alg := by
    ext η
    rw [LinearMap.mem_ker, LinearMap.comp_apply, Hq_skewTwo, mem_kerR]
    constructor
    · intro h i
      fin_cases i
      · have := congrFun h 1
        simpa using this
      · have := congrFun h 0
        simpa using this
    · intro h
      funext i
      fin_cases i
      · simpa using h 1
      · simpa using h 0
  have := LinearMap.finrank_range_add_finrank_ker (Hq alg ∘ₗ skewTwo)
  rw [hrange, hker, finrank_U] at this
  exact this

end RankH

/-! ## The balance (Bil) -/

section Balance

variable {K : Type u} [Field K] {m r : ℕ} (alg : BilinearAlgorithm K (2 + 1) (2 + 1) m r)

/-- **(Bu)** (Fable §3): `dim L ≥ m − 2e + h`, written as `m + h ≤ dim L + 2e`. -/
theorem budget_L (h1 : SN1 alg) (e : ℕ) (hr : r = (2 + 1 + (2 + 1)) * m + e) :
    m + finrank K (LinearMap.range (Hq alg)) ≤ finrank K (Dv alg) + 2 * e := by
  have hb := mul_budget_num alg h1 e hr
  have ho := finrank_orth (Asp alg * LinearMap.ker (W alg))
  rw [← Dv] at ho
  omega

/-- **(Bil)** (Fable §3): the three slack variables `ε₁ = dim L − (m − 2e + h)`,
`ε₂ = j − dim L`, `t₁ = 2m + l − 2j` are nonnegative, and `g + 2ε₁ + 2ε₂ + t₁ = 4e` for
`g = 2h − l`. -/
theorem balance (h1 : SN1 alg) (e : ℕ) (hr : r = (2 + 1 + (2 + 1)) * m + e) :
    m + finrank K (LinearMap.range (Hq alg)) ≤ finrank K (Dv alg) + 2 * e ∧
      finrank K (Dv alg) ≤ finrank K (Gsp alg) ∧
      2 * finrank K (Gsp alg) ≤ 2 * m + finrank K (LinearMap.range (Lq alg)) ∧
      ((2 * finrank K (LinearMap.range (Hq alg)) : ℤ) - finrank K (LinearMap.range (Lq alg))) +
        2 * ((finrank K (Dv alg) : ℤ) - (m - 2 * e + finrank K (LinearMap.range (Hq alg)))) +
        2 * ((finrank K (Gsp alg) : ℤ) - finrank K (Dv alg)) +
        ((2 * m + finrank K (LinearMap.range (Lq alg)) : ℤ) - 2 * finrank K (Gsp alg)) =
        4 * e := by
  refine ⟨budget_L alg h1 e hr, Submodule.finrank_mono (Dv_le_Gsp alg h1), ?_, by ring⟩
  have := dual_rest_nonneg alg h1
  rw [finrank_P alg h1] at this
  exact this

/-- `g ≤ 4e` (Stapleton's inequality for `⟨3,3,m⟩`), from (Bil). -/
theorem g_le (h1 : SN1 alg) (e : ℕ) (hr : r = (2 + 1 + (2 + 1)) * m + e) :
    2 * finrank K (LinearMap.range (Hq alg)) ≤ finrank K (LinearMap.range (Lq alg)) + 4 * e := by
  obtain ⟨b1, b2, b3, -⟩ := balance alg h1 e hr
  omega

/-- **Rigidity for `e = 1`, `g ≥ 3`** (Fable §3, Folgerung): `ε₁ = ε₂ = 0`, i.e.
`dim L = m − 2 + h`, `𝒜L = L`, and `t₀ = 2m + l − 2 dim L = 4 − g`. -/
theorem balance_rigid (h1 : SN1 alg) (hr : r = (2 + 1 + (2 + 1)) * m + 1)
    (hg : finrank K (LinearMap.range (Lq alg)) + 3 ≤ 2 * finrank K (LinearMap.range (Hq alg))) :
    finrank K (Dv alg) + 2 = m + finrank K (LinearMap.range (Hq alg)) ∧ Gsp alg = Dv alg ∧
      2 * m + finrank K (LinearMap.range (Lq alg)) + 2 * finrank K (LinearMap.range (Hq alg)) =
        2 * finrank K (Dv alg) + finrank K (LinearMap.range (Lq alg)) + 4 := by
  obtain ⟨b1, b2, b3, -⟩ := balance alg h1 1 hr
  have hd : finrank K (Dv alg) = finrank K (Gsp alg) := by omega
  refine ⟨by omega, ?_, by omega⟩
  exact (Submodule.eq_of_le_of_finrank_eq (Dv_le_Gsp alg h1) hd).symm

end Balance

/-! ## The chain in the frame -/

section ChainFrame

variable {K : Type u} [Field K] {a m r : ℕ} (alg : BilinearAlgorithm K (2 + 1) (a + 1) m r)

/-- Multiplication by `q_i`. -/
def Tq (i : Fin (2 + 1)) : (Fin r → K) →ₗ[K] (Fin r → K) := LinearMap.mulLeft K (qv alg i)

theorem Tq_apply (i : Fin (2 + 1)) (v : Fin r → K) : Tq alg i v = qv alg i * v := rfl

theorem Tq_comm : Tq alg 1 ∘ₗ Tq alg 2 = Tq alg 2 ∘ₗ Tq alg 1 := by
  apply LinearMap.ext
  intro v
  show qv alg 1 * (qv alg 2 * v) = qv alg 2 * (qv alg 1 * v)
  ring

/-- Fable's chain: `chain33 0 = P`, `chain33 1 = J`, `chain33 (k+2) = C_k`. -/
def chain33 : ℕ → Submodule K (Fin r → K) :=
  chain (Tq alg 1) (Tq alg 2) (Asp alg * J alg) (J alg)

theorem map_Tq_le (i : Fin (2 + 1)) : (J alg).map (Tq alg i) ≤ Asp alg * J alg := by
  rintro _ ⟨v, hv, rfl⟩
  exact Submodule.mul_mem_mul (Submodule.subset_span ⟨i, rfl⟩) hv

theorem AJ_le_sup (h1 : SN1 alg) :
    Asp alg * J alg ≤ J alg ⊔ (J alg).map (Tq alg 1) ⊔ (J alg).map (Tq alg 2) := by
  rw [Asp, Submodule.mul_le]
  intro x hx y hy
  induction hx using Submodule.span_induction with
  | mem x hx =>
    obtain ⟨k, rfl⟩ := hx
    fin_cases k
    · show qv alg 0 * y ∈ _
      rw [qv_zero alg h1, one_mul]
      exact (le_sup_left.trans le_sup_left :
        J alg ≤ J alg ⊔ (J alg).map (Tq alg 1) ⊔ (J alg).map (Tq alg 2)) hy
    · exact (le_sup_right : _ ≤ J alg ⊔ (J alg).map (Tq alg 1)).trans le_sup_left ⟨y, hy, rfl⟩
    · exact (le_sup_right : (J alg).map (Tq alg 2) ≤ _) ⟨y, hy, rfl⟩
  | zero => simp
  | add x x' _ _ hx hx' => rw [add_mul]; exact Submodule.add_mem _ hx hx'
  | smul c x _ hx => rw [smul_mul_assoc]; exact Submodule.smul_mem _ c hx

theorem chain33_zero : chain33 alg 0 = Asp alg * J alg := rfl

theorem chain33_one : chain33 alg 1 = J alg := rfl

/-- `C₀ = u ⊙ b(D)` with `D = ker F₁ ∩ ker F₂`. -/
theorem chain33_two (h1 : SN1 alg) : chain33 alg 2 = (kerR alg).map (φ alg 0) := by
  ext v
  rw [chain33, mem_chain_succ_succ, ← chain33, chain33_one]
  constructor
  · rintro ⟨⟨η, rfl⟩, hq1, hq2⟩
    refine ⟨η, (mem_kerR alg).2 fun i => ?_, rfl⟩
    rw [Fq, LinearMap.comp_apply, π_eq_zero_iff]
    fin_cases i
    · have : qv alg 1 * φ alg 0 η ∈ J alg := hq1
      rwa [qv_mul_φ0 alg h1] at this
    · have : qv alg 2 * φ alg 0 η ∈ J alg := hq2
      rwa [qv_mul_φ0 alg h1] at this
  · rintro ⟨η, hη, rfl⟩
    have hη' := (mem_kerR alg).1 hη
    refine ⟨⟨η, rfl⟩, ?_, ?_⟩
    · show qv alg 1 * φ alg 0 η ∈ J alg
      rw [qv_mul_φ0 alg h1]
      have := hη' 0
      rwa [Fq, LinearMap.comp_apply, π_eq_zero_iff] at this
    · show qv alg 2 * φ alg 0 η ∈ J alg
      rw [qv_mul_φ0 alg h1]
      have := hη' 1
      rwa [Fq, LinearMap.comp_apply, π_eq_zero_iff] at this

/-- `dim C₀ = s`. -/
theorem finrank_chain33_two (h1 : SN1 alg) :
    finrank K (chain33 alg 2) = finrank K (kerR alg) := by
  rw [chain33_two alg h1]
  exact LinearEquiv.finrank_eq
    (Submodule.equivMapOfInjective _ (φ0_injective alg h1) (kerR alg)).symm

theorem chain33_hyps (h1 : SN1 alg) :
    J alg ≤ Asp alg * J alg ∧ (J alg).map (Tq alg 1) ≤ Asp alg * J alg ∧
      (J alg).map (Tq alg 2) ≤ Asp alg * J alg ∧ Tq alg 1 ∘ₗ Tq alg 2 = Tq alg 2 ∘ₗ Tq alg 1 :=
  ⟨J_le_AJ alg h1, map_Tq_le alg 1, map_Tq_le alg 2, Tq_comm alg⟩

/-- **(L12)** in the frame: `dim V₂ + l ≤ 2h`, i.e. `dim V₂ ≤ g`. -/
theorem layer_two_le33 (h1 : SN1 alg) :
    finrank K (chain33 alg 2) - finrank K (chain33 alg 3) +
      finrank K (LinearMap.range (Lq alg)) ≤ 2 * finrank K (LinearMap.range (Hq alg)) := by
  obtain ⟨hJP, hT1, hT2, hc⟩ := chain33_hyps alg h1
  have h := layer_two_le hJP hT1 hT2 hc (AJ_le_sup alg h1)
  rw [← chain33, chain33_zero, chain33_one, finrank_P alg h1, finrank_J alg h1,
    finrank_chain33_two alg h1] at h
  have hH := finrank_range_Hq_two alg
  have hs : finrank K (chain33 alg 2) = finrank K (kerR alg) := finrank_chain33_two alg h1
  omega

end ChainFrame

end ThreeThree
end YangBounds
