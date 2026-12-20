module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.ThreeThreeEquality
public import YangBounds.ThreeThreeLinkC
public import YangBounds.PlusOneEnd

@[expose] public section

/-!
# ⟨3,3,m⟩ ≥ 6m + 2: the profiles for `m ≥ 5`, with Astra §3 as a hypothesis

Package `paket-plus-eins` (`erkundung/stufe17-vorbereitung/lean/paket-plus-eins/`), outside the
project stages, not checked, no status.

Role in this package: the profiles for `m ≥ 5` with Astra §3 as a hypothesis, used by
`ThreeThreeRowsOne.lean`. Needed for the end theorem `three_three_plus_one_ge_five`
(`PlusOneFamilySolution.lean`).

Origin: `erkundung/format-npm/lean/paket-stapleton/ThreeThreeSmall.lean`. Declarations that no end
theorem needs were removed in the clean-up round; sources, plans, tasks and stage names below refer
to that origin.

Prose source: `erkundung/codex-astra-333-m5-m6.md` (Astra), §1 and §4. Task:
`erkundung/format-npm/auftrag-opus-lean-333-etappe4.md`, goals 1 and 4.

## Which hypotheses `m ≥ 6` and `m ≥ 7` were really needed

This section compares with forms of the origin package that were removed in the clean-up round
(`lemmaA_33_of_alg`, `gen_e_one_g_mem`, `gen_no_short_decomp`, `arith_g34`); they are named here
only as origin.

* `gen_half_g_le_two` (`ThreeThreeHalf`) needs `m ≥ 6` only in `arith_half`; for `m = 5` it
  fails at the chain `(6, 4, 2, 0)`, which `gen_half_g_le_two_five` (`ThreeThreeEquality`,
  Astra §2) excludes. So `gen_e_one_g_mem_five` holds for `m ≥ 5`.
* `lemmaA_33` has no hypothesis on `m`; `lemmaA_33_of_alg` needs `m ≥ 6` only through
  `gen_e_one_g_mem`. `lemmaA_33_of_alg_five` below is the same for `m ≥ 5`.
* `genMat_rank_add_le`, `lemmaB`, `l_le` and `balance_rigid` have no hypothesis on `m`.
* `gen_no_short_decomp` needs `m ≥ 7` only in `arith_g34`. For `m ∈ {5, 6}` (B) leaves `g = 3`
  (`t₀ = 1`); this is where Astra §3 enters.

## Astra §3 as an explicit hypothesis

`RowBoundOne K` is Astra §3 in the form of Lemma B over `K[z₁, z₂]`
(`ThreeThreeLemmaB.lemmaB_mvPolynomial` in the origin): for every decomposition of `⟨3,3,m⟩`
over `K` and every linear `π` on `(X_K ⊗ Y_K)*`, if the rows at `(1, z₁, z₂)` have rank `≤ 1`
over `K(z₁, z₂)`, then `dim Q = 3m − dim ker π ≤ m + 2`. **It is not proved here.**

* `rank_Pgen_le`: the rank bound at the chart `P = p/p₀` of `ThreeThreeLinkC` (over
  `K[x][x₀₀⁻¹]`) gives the same bound at `(1, z₁, z₂)` over `K(z₁, z₂)`: `z_j ↦ x₀ⱼ/x₀₀` is
  injective (it has the retraction `x₀₀ ↦ 1`, `x₀ⱼ ↦ z_j`, other variables `↦ 0`).
* `arith_five`: with `t₀ ≤ 1 → 3m ≤ s₀ + m + 2` added, the relations (B) of Fable §6.2 have no
  solution for `m ≥ 5` (Astra §4; for `m ≥ 5` the half `g = 3` is excluded by §3 alone,
  `g = 4` by (B)).
* `gen_no_short_decomp_five_of`, `bound_algorithm_33_five_of`, `three_three_rank_ge_five_of`:
  `6m + 2 ≤ R_K(⟨3,3,m⟩)` for `m ≥ 5`, **under `RowBoundOne K`**.

No `sorry`, no own axiom, no `native_decide`.
-/

namespace YangBounds
namespace ThreeThree

open Module PlusOne MvPolynomial

universe u

/-! ## Lemma A for `m ≥ 5` -/

section LemmaA

variable {K : Type u} [Field K]

/-- `lemmaA_33` for every decomposition with `m ≥ 5` (through `gen_e_one_g_mem_five`); the form
`lemmaA_33_of_alg` of the origin needed `m ≥ 6`. -/
theorem lemmaA_33_of_alg_five {m r : ℕ} (alg : BilinearAlgorithm K (2 + 1) (2 + 1) m r)
    (hα : ∀ t, alg.alpha t ≠ 0) (e : ℕ) (he : e ≤ 1) (hr : r = (2 + 1 + (2 + 1)) * m + e)
    (hm : 5 ≤ m) :
    e = 1 ∧ finrank (GField K 2 2) (LinearMap.range (Lq (genAlg alg))) + 3 ≤
        2 * finrank (GField K 2 2) (LinearMap.range (Hq (genAlg alg))) ∧
      2 * finrank (GField K 2 2) (LinearMap.range (Hq (genAlg alg))) ≤
        finrank (GField K 2 2) (LinearMap.range (Lq (genAlg alg))) + 4 ∧
    ∃ S₀ : Submodule K (Matrix (Fin (2 + 1)) (Fin m) K),
      (Submodule.span (GField K 2 2) (eG '' (S₀ : Set _))).map (WdualL (genAlg alg)) =
          Dv (genAlg alg) ∧
        (∀ Ψ ∈ Submodule.span (GField K 2 2) (eG '' (S₀ : Set _)),
          ∀ Z : Fin 2 → Matrix (Fin (2 + 1)) (Fin m) (GField K 2 2),
            Mmap (genAlg alg) Z = 0 → ∀ i, frob Ψ (Z i) = 0) ∧
        finrank K S₀ + 2 = m + finrank (GField K 2 2) (LinearMap.range (Hq (genAlg alg))) ∧
        2 * m + finrank (GField K 2 2) (LinearMap.range (Lq (genAlg alg))) +
            2 * finrank (GField K 2 2) (LinearMap.range (Hq (genAlg alg))) =
          2 * finrank K S₀ + finrank (GField K 2 2) (LinearMap.range (Lq (genAlg alg))) + 4 := by
  obtain ⟨he1, hg3, hg4⟩ := gen_e_one_g_mem_five alg hα e he hr hm
  subst he1
  exact ⟨rfl, hg3, hg4, lemmaA_33 alg hα hr hg3⟩

end LemmaA

/-! ## From the chart `p/p₀` to `(1, z₁, z₂)` -/

section Bridge

open ThreeThreeLemmaB (genMat tau Pgen)

variable (K : Type u) [Field K]

/-- `x₀ⱼ ↦ (1, z₁, z₂)ⱼ`, every other variable `↦ 0`. -/
noncomputable def zEval : Var 2 2 → MvPolynomial (Fin 2) K
  | Sum.inr (0, j) => Pgen K j
  | _ => 0

/-- `ψ : K[z₁, z₂] → K[x][x₀₀⁻¹]`, `z_j ↦ x₀,ⱼ₊₁ / x₀₀`. -/
noncomputable def psiL : MvPolynomial (Fin 2) K →ₐ[K] RL K := aeval fun j => Pch K j.succ

theorem psiL_Pgen (i : Fin 3) : psiL K (Pgen K i) = Pch K i := by
  fin_cases i
  · simp [psiL, Pgen, Pch_zero]
  · simp [psiL, Pgen]
  · simp [psiL, Pgen]

theorem aeval_zEval_x00_pow_isUnit (y : Submonoid.powers (x00 K)) :
    IsUnit ((aeval (zEval K)) (y : GPoly K 2 2)) := by
  obtain ⟨n, hn⟩ := y.2
  rw [← hn, map_pow]
  have : aeval (zEval K) (x00 K) = 1 := by
    rw [x00, aeval_X]
    simp [zEval, Pgen]
  rw [this, one_pow]
  exact isUnit_one

/-- The retraction `K[x][x₀₀⁻¹] → K[z₁, z₂]`. -/
noncomputable def retL : RL K →ₐ[K] MvPolynomial (Fin 2) K :=
  IsLocalization.liftAlgHom (M := Submonoid.powers (x00 K))
    (f := aeval (zEval K)) (aeval_zEval_x00_pow_isUnit K)

theorem retL_Pch (i : Fin 3) : retL K (Pch K i) = Pgen K i := by
  show IsLocalization.lift (M := Submonoid.powers (x00 K))
    (g := (aeval (zEval K)).toRingHom) _ (Pch K i) = _
  rw [Pch, IsLocalization.lift_mk'_spec]
  show aeval (zEval K) (X (Sum.inr (0, i))) = aeval (zEval K) (x00 K) * Pgen K i
  rw [x00, aeval_X, aeval_X]
  show Pgen K i = Pgen K 0 * Pgen K i
  simp [Pgen]

theorem retL_psiL : (retL K).comp (psiL K) = AlgHom.id K _ := by
  refine MvPolynomial.algHom_ext fun j => ?_
  rw [AlgHom.comp_apply, psiL, aeval_X, retL_Pch, AlgHom.id_apply]
  fin_cases j <;> simp [Pgen]

theorem psiL_injective : Function.Injective (psiL K) := by
  intro x y h
  have := congrArg (retL K) h
  rwa [← AlgHom.comp_apply, ← AlgHom.comp_apply, retL_psiL, AlgHom.id_apply,
    AlgHom.id_apply] at this

variable {K} {m r : ℕ} (alg : BilinearAlgorithm K (2 + 1) (2 + 1) m r)

theorem genMat_map_alg {R S : Type*} [CommRing R] [Algebra K R] [CommRing S] [Algebra K S]
    {N : ℕ} (π : Matrix (Fin 3) (Fin m) K →ₗ[K] (Fin N → K)) (P : Fin 3 → R) (f : R →ₐ[K] S) :
    (genMat alg π P).map f = genMat alg π (fun i => f (P i)) := by
  ext t ⟨j, k⟩
  have hτ : ∀ b, f (tau P j b) = tau (fun i => f (P i)) j b := by
    intro b
    simp only [tau, map_sub]
    split_ifs <;> simp
  simp only [genMat, Matrix.map_apply, Matrix.of_apply, map_sum, map_mul, hτ, AlgHom.commutes]

/-- The rank bound at `p/p₀` gives the same bound at `(1, z₁, z₂)` over `K(z₁, z₂)`. -/
theorem rank_Pgen_le {N : ℕ} (π : Matrix (Fin 3) (Fin m) K →ₗ[K] (Fin N → K)) (t₀ : ℕ)
    (h : ((genMat alg π (Pch K)).map (ιL K).toRingHom).rank ≤ t₀) :
    ((genMat alg π (Pgen K)).map
      (algebraMap (MvPolynomial (Fin 2) K) (FractionRing (MvPolynomial (Fin 2) K)))).rank ≤ t₀ := by
  have hinj : Function.Injective ((ιL K).comp (psiL K)).toRingHom :=
    (ιL_injective K).comp (psiL_injective K)
  refine ThreeThreeLemmaB.rank_map_le_of_injective _ hinj _ _ ?_
  have e1 : (genMat alg π (Pgen K)).map ((ιL K).comp (psiL K)).toRingHom =
      ((genMat alg π (Pgen K)).map (psiL K)).map (ιL K) := by
    rw [Matrix.map_map]; rfl
  have e2 : (fun i => psiL K (Pgen K i)) = Pch K := funext (psiL_Pgen K)
  rw [e1, genMat_map_alg, e2]
  exact h

end Bridge

/-! ## Astra §3 as a hypothesis, and the bound for `m ≥ 5` -/

section Final

open ThreeThreeLemmaB (genMat Pgen)

/-- **Astra §3 (projected rows at `t₀ = 1`), as a statement; not proved here.** For every
decomposition of `⟨3,3,m⟩` over `K` and every linear `π` on `(X_K ⊗ Y_K)*`: if the rows
`([π(L_t(p) ⊗ B_t(τ₁))], [π(L_t(p) ⊗ B_t(τ₂))])` at `p = (1, z₁, z₂)` have rank `≤ 1` over
`K(z₁, z₂)`, then `dim Q = 3m − dim ker π ≤ m + 2`. -/
def RowBoundOne (K : Type u) [Field K] : Prop :=
  ∀ (m r : ℕ) (alg : BilinearAlgorithm K 3 3 m r) (N : ℕ)
    (π : Matrix (Fin 3) (Fin m) K →ₗ[K] (Fin N → K)),
    ((genMat alg π (Pgen K)).map
      (algebraMap (MvPolynomial (Fin 2) K) (FractionRing (MvPolynomial (Fin 2) K)))).rank ≤ 1 →
    3 * m ≤ finrank K (LinearMap.ker π) + (m + 2)

/-- **Astra §1 and §4, arithmetic.** The relations (B) of Fable §6.2 together with Astra §3
(`t₀ ≤ 1 → 3m ≤ s₀ + m + 2`) have no solution for `m ≥ 5`. -/
theorem arith_five (m h l s₀ t₀ : ℕ) (hm : 5 ≤ m) (hl : l ≤ m + 1) (hg3 : l + 3 ≤ 2 * h)
    (hg4 : 2 * h ≤ l + 4) (hd : s₀ + 2 = m + h) (_ht : 2 * m + l + 2 * h = 2 * s₀ + l + 4)
    (ht₀ : t₀ + 2 * s₀ = 2 * m + l) (hB : 3 * m ≤ s₀ + 8 * t₀ + m / 3)
    (h3 : t₀ ≤ 1 → 3 * m ≤ s₀ + (m + 2)) : False := by
  omega

variable {K : Type u} [Field K]

/-- **No short decomposition for `m ≥ 5`, under Astra §3.** -/
theorem gen_no_short_decomp_five_of (H3 : RowBoundOne K) {m r : ℕ}
    (alg : BilinearAlgorithm K (2 + 1) (2 + 1) m r)
    (hα : ∀ t, alg.alpha t ≠ 0) (e : ℕ) (he : e ≤ 1) (hr : r = (2 + 1 + (2 + 1)) * m + e)
    (hm : 5 ≤ m) : False := by
  obtain ⟨he1, hg3, hg4, S₀, hmap, hS, hd, ht⟩ := lemmaA_33_of_alg_five alg hα e he hr hm
  subst he1
  have hSF : finrank (GField K 2 2) (Submodule.span (GField K 2 2)
      (eG (a := 2) '' (S₀ : Set (Matrix (Fin (2 + 1)) (Fin m) K)))) =
        finrank (GField K 2 2) (Dv (genAlg alg)) := by
    rw [← hmap]
    exact (Submodule.equivMapOfInjective _ (WdualL_injective (genAlg alg)) _).finrank_eq
  have hπ : S₀ ≤ LinearMap.ker (piQ S₀) := (ker_piQ S₀).ge
  have hrank := genMat_rank_add_le alg hα S₀ hS (piQ S₀) hπ
  have hl := l_le (genAlg alg) (genSN1 alg hα) 1 hr
  obtain ⟨r1, -, -⟩ := balance_rigid (genAlg alg) (genSN1 alg hα) hr hg3
  set l := finrank (GField K 2 2) (LinearMap.range (Lq (genAlg alg)))
  set h := finrank (GField K 2 2) (LinearMap.range (Hq (genAlg alg)))
  set t₀ := 2 * m + l - 2 * finrank K S₀
  have hgen : ((genMat alg (piQ S₀) (Pch K)).map (ιL K).toRingHom).rank ≤ t₀ := by
    rw [show (genMat alg (piQ S₀) (Pch K)).map (ιL K).toRingHom =
      genMat alg (piQ S₀) (Pf K) from genMat_map_ιL alg (piQ S₀)]
    omega
  have hB := ThreeThreeLemmaB.lemmaB alg (ιL K).toRingHom (ιL_injective K) (piQ S₀) (Pch K) t₀
    (fun k => ⟨specL K k, specL_Pch K k⟩) hgen
  rw [finrank_ker_piQ] at hB
  have h3 : t₀ ≤ 1 → 3 * m ≤ finrank K S₀ + (m + 2) := by
    intro ht1
    have := H3 m r alg _ (piQ S₀) (rank_Pgen_le alg (piQ S₀) 1 (hgen.trans ht1))
    rwa [finrank_ker_piQ] at this
  exact arith_five m h l (finrank K S₀) t₀ hm (by omega) hg3 hg4 hd ht (by omega) hB h3

/-- **The bound for every decomposition, `m ≥ 5`, under Astra §3.** -/
theorem bound_algorithm_33_five_of (H3 : RowBoundOne K) {m r : ℕ}
    (alg : BilinearAlgorithm K (2 + 1) (2 + 1) m r) (hm : 5 ≤ m) :
    (2 + 1 + (2 + 1)) * m + 2 ≤ r := by
  by_contra hlt
  have key : ∀ {r' : ℕ} (b : BilinearAlgorithm K (2 + 1) (2 + 1) m r'),
      (∀ t, b.alpha t ≠ 0) → r' ≤ r → False := by
    intro r' b hb hr'
    exact gen_no_short_decomp_five_of H3 (pad b ((2 + 1 + (2 + 1)) * m - r'))
      (pad_alpha_ne_zero b hb _)
      (r' + ((2 + 1 + (2 + 1)) * m - r') - (2 + 1 + (2 + 1)) * m) (by omega) (by omega) hm
  exact key (YangN3Teil2.removeZeroAlpha alg) (YangN3Teil2.removeZeroAlpha_alpha_ne_zero alg)
    (YangN3Teil2.removeZeroAlpha_length_le alg)

/-- **The bound for the tensor rank, `m ≥ 5`, under Astra §3** (`YangBounds.tensorRank`). -/
theorem three_three_rank_ge_five_of (K : Type u) [Field K] (H3 : RowBoundOne K) (m : ℕ)
    (hm : 5 ≤ m) : 6 * m + 2 ≤ tensorRank K 3 3 m := by
  have h : (2 + 1 + (2 + 1)) * m + 2 ≤ tensorRank K (2 + 1) (2 + 1) m :=
    le_tensorRank_iff.mpr fun _ alg => bound_algorithm_33_five_of H3 alg hm
  have e : (2 + 1 + (2 + 1)) * m + 2 = 6 * m + 2 := by ring
  rw [e] at h
  exact h

end Final

end ThreeThree
end YangBounds
