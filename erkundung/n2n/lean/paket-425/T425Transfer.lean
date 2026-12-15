module
-- Außerhalb der Stufen, ungeprüft, kein Status.

public import YangBounds.T425Transporter

@[expose] public section

/-!
# `⟨4,2,5⟩`, stage E3: transfer of `s`, `ρ`, `l`, `h` and the new choice of the base point

Exploration package `erkundung/n2n/lean/paket-425/`, stage E3 (outside the project stages,
not checked, no status).

Sources: `erkundung/chatgpt-425-geschlossene-beweisfassung.md` §2 (L1), §7.3 C2 („Falls
nötig, wird der Basispunkt hier neu gewählt. Dies lässt die Voraussetzungen `l = dim P − 5 = 6`
und `dim D = dim 𝔐(X) = 1` unverändert …“) and the remark after C6 („nur die
basispunktfreien Voraussetzungen von C [werden] transportiert; weder ein alter `ρ`- noch ein
alter `h`-Wert muss erhalten bleiben“); Bestandsaufnahme §1.1, §3 Schritt 1, §5 Punkt 1;
`erkundung/n2n/lean/paket-425/bericht-e1.md` §1.4.

## The premises of the hypotheses are base-point free

`SatzA425At alg` and `SatzC425At alg` (`E425End.lean`) have the premises `s`, `ρ`, `l`, `h`,
measured at the base point `e₀` of `alg`. Of these, `s = dim 𝔐(X)` and `l = dim P − 5` are
base-point free (`T425Transporter.lean`). `ρ` and `h` are not, but at length 31 they are
determined by `s` and `l`:

* `satzA425_premises`: under (SN1), (SN2), `s = 0` gives `ρ = 3` and `(l, h) ∈ {(5,8), (6,9)}`
  (profile list, `satzA425_profile`). So `SatzA425At alg ↔ (s ≠ 0)` (`satzA425At_iff`).
* `satzC425_premises`: under (SN1), (SN2), (QuadPolar), `s = 1` and `l = 6` give `ρ = 3` and
  `h = 9`: the profile list leaves 5-6b and 5-7, and Q1 excludes 5-7. So
  `SatzC425At alg ↔ ¬(s = 1 ∧ l = 6)` (`satzC425At_iff`).

## Main results

* `satzA425At_of_rebase`, `satzC425At_of_rebase`: the hypotheses at an admissible base point
  `S e₀` imply them at `e₀`.
* `exists_admissible`, `exists_admissible_not_mem`: over an infinite field there is an
  admissible point (`a(x₀)` without zero coordinate) outside the zero set of any nonzero
  polynomial function, or outside any proper subspace.
* `exists_rebase`, `exists_rebase_not_mem`: the corresponding normal form at the new base
  point, with (SN1), (SN2), (QuadPolar).
* `satzA425At_of_forall_rebase`, `satzC425At_of_forall_rebase`,
  `satzC425At_of_forall_rebase_not_mem`, `satzC425At_of_forall_rebase_poly_not_mem` (**the
  interface for Satz A and Satz C**): to prove the hypothesis at a normal form, it suffices to
  prove it at all admissible base points outside the zero set of a nonzero polynomial, outside
  a proper subspace such as `X′` of C2, or both (`exists_poly_not_mem`).
* `satzC425NF_of_rebase_not_mem`: the normal-form form of Satz C from the statement at base
  points outside a proper subspace that may depend on the normal form.

No `sorry`, no own axiom, no `native_decide`.
-/

namespace YangBounds
namespace T425

open Module YangN4Haupt Rect Square N4 N425 Matrix
open Lemma13Prime (sCore)
open YangN3Teil2 (IsPolyFun IsNonzeroPolyFun)

universe u

/-! ## The premises at length 31 -/

section Premises

variable {K : Type u} [Field K] (alg : BilinearAlgorithm K 4 2 5 31) (h1 : SN1 alg)
  (h2 : SN2 alg)

include h1 h2

/-- **The premises of Satz A from `s = 0`**: `ρ = 3` and `(l, h) = (5, 8)` or `(6, 9)`. -/
theorem satzA425_premises (hs : finrank K (commonKer alg) = 0) :
    IsGreatest (Set.range fun x => finrank K (LinearMap.range (starMap alg x))) 3 ∧
      ((finrank K (LinearMap.range (Lq alg)) = 5 ∧ finrank K (LinearMap.range (Hq alg)) = 8) ∨
        (finrank K (LinearMap.range (Lq alg)) = 6 ∧ finrank K (LinearMap.range (Hq alg)) = 9)) := by
  obtain ⟨w, hw, hmax⟩ := exists_maxRank_completion alg
  have hρ := isGreatest_starRank_of_max alg hmax
  obtain ⟨e3, -, hlh⟩ := satzA425_profile alg h1 h2 hw hmax hs
  rw [e3] at hρ
  refine ⟨hρ, ?_⟩
  rcases hlh with ⟨a, b, -⟩ | ⟨a, b, -⟩
  · exact Or.inl ⟨a, b⟩
  · exact Or.inr ⟨a, b⟩

/-- **Satz A is a statement about `s` alone**: `SatzA425At alg ↔ (s = 0 → False)`. -/
theorem satzA425At_iff :
    SatzA425At alg ↔ (finrank K (commonKer alg) = 0 → False) := by
  constructor
  · intro hA hs
    obtain ⟨hρ, hlh⟩ := satzA425_premises alg h1 h2 hs
    exact hA hs hρ hlh
  · intro h hs _ _
    exact h hs

/-- **The premises of Satz C from `s = 1`, `l = 6`**: `ρ = 3` and `h = 9`. The profile list
leaves 5-6b `(3,6,9,1)` and 5-7 `(4,6,9,0)`; in 5-7 `t = 1`, `q = 2`, and Q1 excludes it. -/
theorem satzC425_premises (hQ : QuadPolar alg) (hs : finrank K (commonKer alg) = 1)
    (hl : finrank K (LinearMap.range (Lq alg)) = 6) :
    IsGreatest (Set.range fun x => finrank K (LinearMap.range (starMap alg x))) 3 ∧
      finrank K (LinearMap.range (Hq alg)) = 9 := by
  obtain ⟨w, hw, hmax⟩ := exists_maxRank_completion alg
  have hp := n425_profile alg h1 h2 le_rfl hw hmax
  obtain ⟨hp, st1, st2, st3, -, -⟩ := hp
  have hρ := isGreatest_starRank_of_max alg hmax
  simp only [profiles425, List.mem_cons, Prod.mk.injEq, List.not_mem_nil, or_false] at hp
  by_cases h3 : finrank K (LinearMap.range (fX alg (w 0))) = 3
  · rw [h3] at hρ
    exact ⟨hρ, by omega⟩
  · exfalso
    exact q1_exclusion alg h1 h2 hQ hw (by omega) (by omega)

/-- **Satz C for 5-6b is a statement about `s` and `l` alone**:
`SatzC425At alg ↔ (s = 1 → l = 6 → False)`. -/
theorem satzC425At_iff (hQ : QuadPolar alg) :
    SatzC425At alg ↔
      (finrank K (commonKer alg) = 1 → finrank K (LinearMap.range (Lq alg)) = 6 → False) := by
  constructor
  · intro hC hs hl
    obtain ⟨hρ, hh⟩ := satzC425_premises alg h1 h2 hQ hs hl
    exact hC hs hρ hl hh
  · intro h hs _ hl _
    exact h hs hl

end Premises

/-! ## Transfer to another admissible base point -/

section Transfer

variable {K : Type u} [Field K] (alg : BilinearAlgorithm K 4 2 5 31) (h1 : SN1 alg)
  (h2 : SN2 alg) {S : Matrix (Fin 4) (Fin 4) K} (hS : IsUnit S.det)
  (h1' : SN1 (rebase alg S hS))

include h1 h2 h1'

/-- **Satz A at a new base point implies Satz A at `e₀`.** -/
theorem satzA425At_of_rebase (hA : SatzA425At (rebase alg S hS)) : SatzA425At alg := by
  rw [satzA425At_iff alg h1 h2]
  intro hs
  rw [satzA425At_iff _ h1' (sn2_rebase alg hS h2)] at hA
  exact hA (by rw [finrank_commonKer_rebase alg h1 hS h1']; exact hs)

/-- **Satz C at a new base point implies Satz C at `e₀`** (prose C2: the new choice of the
base point keeps `l = 6` and `dim D = 1`; `ρ` and `h` at the new base point follow). -/
theorem satzC425At_of_rebase (hQ : QuadPolar alg) (hC : SatzC425At (rebase alg S hS)) :
    SatzC425At alg := by
  rw [satzC425At_iff alg h1 h2 hQ]
  intro hs hl
  rw [satzC425At_iff _ h1' (sn2_rebase alg hS h2) (quadPolar_rebase alg hS hQ)] at hC
  exact hC (by rw [finrank_commonKer_rebase alg h1 hS h1']; exact hs)
    (by rw [finrank_Lq_rebase alg h1 hS h1']; exact hl)

/-- **All four premises at the new base point** (Satz A): with `s = 0` at `e₀`, the new form
has `s = 0`, `ρ = 3`, the same `l` and `(l, h) ∈ {(5, 8), (6, 9)}`. -/
theorem satzA425_premises_rebase (hs : finrank K (commonKer alg) = 0) :
    finrank K (commonKer (rebase alg S hS)) = 0 ∧
      IsGreatest (Set.range fun x =>
        finrank K (LinearMap.range (starMap (rebase alg S hS) x))) 3 ∧
      finrank K (LinearMap.range (Lq (rebase alg S hS))) =
        finrank K (LinearMap.range (Lq alg)) ∧
      ((finrank K (LinearMap.range (Lq (rebase alg S hS))) = 5 ∧
          finrank K (LinearMap.range (Hq (rebase alg S hS))) = 8) ∨
        (finrank K (LinearMap.range (Lq (rebase alg S hS))) = 6 ∧
          finrank K (LinearMap.range (Hq (rebase alg S hS))) = 9)) := by
  have hs' : finrank K (commonKer (rebase alg S hS)) = 0 := by
    rw [finrank_commonKer_rebase alg h1 hS h1']; exact hs
  obtain ⟨hρ, hlh⟩ := satzA425_premises _ h1' (sn2_rebase alg hS h2) hs'
  exact ⟨hs', hρ, finrank_Lq_rebase alg h1 hS h1', hlh⟩

/-- **All four premises at the new base point** (Satz C for 5-6b): with `s = 1`, `l = 6` at
`e₀`, the new form has `s = 1`, `ρ = 3`, `l = 6`, `h = 9`. -/
theorem satzC425_premises_rebase (hQ : QuadPolar alg) (hs : finrank K (commonKer alg) = 1)
    (hl : finrank K (LinearMap.range (Lq alg)) = 6) :
    finrank K (commonKer (rebase alg S hS)) = 1 ∧
      IsGreatest (Set.range fun x =>
        finrank K (LinearMap.range (starMap (rebase alg S hS) x))) 3 ∧
      finrank K (LinearMap.range (Lq (rebase alg S hS))) = 6 ∧
      finrank K (LinearMap.range (Hq (rebase alg S hS))) = 9 := by
  have hs' : finrank K (commonKer (rebase alg S hS)) = 1 := by
    rw [finrank_commonKer_rebase alg h1 hS h1']; exact hs
  have hl' : finrank K (LinearMap.range (Lq (rebase alg S hS))) = 6 := by
    rw [finrank_Lq_rebase alg h1 hS h1']; exact hl
  obtain ⟨hρ, hh⟩ := satzC425_premises _ h1' (sn2_rebase alg hS h2)
    (quadPolar_rebase alg hS hQ) hs' hl'
  exact ⟨hs', hρ, hl', hh⟩

end Transfer

/-! ## Choice of an admissible base point -/

section Choice

variable {K : Type u} [Field K] {d m r : ℕ} (alg : BilinearAlgorithm K (d + 1) 2 m r)

/-- Every linear form is a polynomial function. -/
theorem isPolyFun_dual (f : Module.Dual K (Fin (d + 1) → K)) : IsPolyFun (fun x => f x) := by
  classical
  exact IsPolyFun.of_linear _ (map_add f) (map_smul f)

/-- **Admissible points avoid any nonzero polynomial** (prose §2: „Die Einheitsbedingung ist
offen und nichtleer, weil jede `A_t ≠ 0`“): over an infinite field, under (SN1), for every
polynomial function `g` that does not vanish everywhere there is `x₀` with `g(x₀) ≠ 0`,
`x₀ 0 ≠ 0` and `a_t(x₀) ≠ 0` for all `t`. -/
theorem exists_admissible [Infinite K] (h1 : SN1 alg) {g : (Fin (d + 1) → K) → K}
    (hg : IsNonzeroPolyFun g) :
    ∃ x₀ : Fin (d + 1) → K, g x₀ ≠ 0 ∧ x₀ 0 ≠ 0 ∧ ∀ t, aform alg t x₀ ≠ 0 := by
  classical
  have ha : ∀ t ∈ (Finset.univ : Finset (Fin r)), IsNonzeroPolyFun (fun x => aform alg t x) :=
    fun t _ => ⟨isPolyFun_dual (aform alg t), _, (sn1_iff alg).mp h1 t⟩
  have hc : IsNonzeroPolyFun (fun x : Fin (d + 1) → K => x 0) :=
    ⟨IsPolyFun.coord 0, Pi.single 0 1, by simp⟩
  obtain ⟨-, x₀, hx₀⟩ := (hg.mul hc).mul (IsNonzeroPolyFun.prod Finset.univ ha)
  refine ⟨x₀, fun h => hx₀ (by simp [h]), fun h => hx₀ (by simp [h]), fun t h => hx₀ ?_⟩
  simp only [mul_eq_zero]
  exact Or.inr (Finset.prod_eq_zero (Finset.mem_univ t) h)

/-- **Admissible points outside a proper subspace** (prose C2: „Wähle `x₀` generisch außerhalb
`X′` und weiterhin mit `a(x₀)` invertierbar“). -/
theorem exists_admissible_not_mem [Infinite K] (h1 : SN1 alg)
    {V : Submodule K (Fin (d + 1) → K)} (hV : V ≠ ⊤) :
    ∃ x₀ : Fin (d + 1) → K, x₀ ∉ V ∧ x₀ ≠ 0 ∧ ∀ t, aform alg t x₀ ≠ 0 := by
  obtain ⟨f, hf, hfV⟩ := Submodule.exists_dual_map_eq_bot_of_lt_top (lt_top_iff_ne_top.mpr hV)
    inferInstance
  have hg : IsNonzeroPolyFun (fun x => f x) := by
    refine ⟨isPolyFun_dual f, ?_⟩
    by_contra h
    push Not at h
    exact hf (LinearMap.ext h)
  obtain ⟨x₀, hgx, hx0, ha⟩ := exists_admissible alg h1 hg
  refine ⟨x₀, fun hx => hgx ?_, fun h => hx0 (by simp [h]), ha⟩
  have : f x₀ ∈ V.map f := ⟨x₀, hx, rfl⟩
  rw [hfV] at this
  exact (Submodule.mem_bot K).mp this

/-- **Avoiding a proper subspace is a polynomial condition**: over an infinite field, for a
nonzero polynomial function `g` and a proper subspace `V` there is a nonzero polynomial function
`g'` with `g' x ≠ 0 → g x ≠ 0 ∧ x ∉ V` (namely `g · f` for a nonzero linear form `f` vanishing
on `V`). This combines the generic choice of L1 with the choice outside `X′` of C2. -/
theorem exists_poly_not_mem [Infinite K] {g : (Fin (d + 1) → K) → K} (hg : IsNonzeroPolyFun g)
    {V : Submodule K (Fin (d + 1) → K)} (hV : V ≠ ⊤) :
    ∃ g' : (Fin (d + 1) → K) → K, IsNonzeroPolyFun g' ∧ ∀ x, g' x ≠ 0 → g x ≠ 0 ∧ x ∉ V := by
  obtain ⟨f, hf, hfV⟩ := Submodule.exists_dual_map_eq_bot_of_lt_top (lt_top_iff_ne_top.mpr hV)
    inferInstance
  have hfp : IsNonzeroPolyFun (fun x => f x) := by
    refine ⟨isPolyFun_dual f, ?_⟩
    by_contra h
    push Not at h
    exact hf (LinearMap.ext h)
  refine ⟨fun x => g x * f x, hg.mul hfp, fun x hx => ⟨left_ne_zero_of_mul hx, fun hxV => ?_⟩⟩
  have : f x ∈ V.map f := ⟨x, hxV, rfl⟩
  rw [hfV] at this
  exact right_ne_zero_of_mul hx ((Submodule.mem_bot K).mp this)

/-- **The normal form at a new admissible base point** (Bestandsaufnahme §1.1): for every
polynomial function `g` that does not vanish everywhere there is an invertible `S` with
`g(S e₀) ≠ 0` such that `rebase alg S hS` has (SN1), (SN2) and (QuadPolar). -/
theorem exists_rebase [Infinite K] (h1 : SN1 alg) (h2 : SN2 alg) (hQ : QuadPolar alg)
    {g : (Fin (d + 1) → K) → K} (hg : IsNonzeroPolyFun g) :
    ∃ (S : Matrix (Fin (d + 1)) (Fin (d + 1)) K) (hS : IsUnit S.det),
      g (S *ᵥ Pi.single 0 1) ≠ 0 ∧ SN1 (rebase alg S hS) ∧ SN2 (rebase alg S hS) ∧
        QuadPolar (rebase alg S hS) := by
  obtain ⟨x₀, hgx, hx0, ha⟩ := exists_admissible alg h1 hg
  obtain ⟨S, hS, hSe⟩ := exists_matrix_col0 x₀ (fun h => hx0 (by simp [h]))
  refine ⟨S, hS, by rw [hSe]; exact hgx, ?_, sn2_rebase alg hS h2, quadPolar_rebase alg hS hQ⟩
  rw [sn1_rebase_iff, hSe]
  exact ha

/-- **The normal form at a new admissible base point outside a proper subspace** (prose C2). -/
theorem exists_rebase_not_mem [Infinite K] (h1 : SN1 alg) (h2 : SN2 alg) (hQ : QuadPolar alg)
    {V : Submodule K (Fin (d + 1) → K)} (hV : V ≠ ⊤) :
    ∃ (S : Matrix (Fin (d + 1)) (Fin (d + 1)) K) (hS : IsUnit S.det),
      S *ᵥ Pi.single 0 1 ∉ V ∧ SN1 (rebase alg S hS) ∧ SN2 (rebase alg S hS) ∧
        QuadPolar (rebase alg S hS) := by
  obtain ⟨x₀, hxV, hx0, ha⟩ := exists_admissible_not_mem alg h1 hV
  obtain ⟨S, hS, hSe⟩ := exists_matrix_col0 x₀ hx0
  refine ⟨S, hS, by rw [hSe]; exact hxV, ?_, sn2_rebase alg hS h2, quadPolar_rebase alg hS hQ⟩
  rw [sn1_rebase_iff, hSe]
  exact ha

/-- **The normal form at an admissible base point with a prescribed first star direction**:
for an independent pair `(x₀, x₁)` with `a(x₀)` without zero coordinate there is an invertible
`S` with `S e₀ = x₀`, `S e₁ = x₁`, and the new form has (SN1), (SN2), (QuadPolar). -/
theorem exists_rebase_pair {e : ℕ} (alg : BilinearAlgorithm K (e + 2) 2 m r) (h2 : SN2 alg)
    (hQ : QuadPolar alg) (x₀ x₁ : Fin (e + 2) → K) (ha : ∀ t, aform alg t x₀ ≠ 0) (hind : LinearIndependent K ![x₀, x₁]) :
    ∃ (S : Matrix (Fin (e + 2)) (Fin (e + 2)) K) (hS : IsUnit S.det),
      S *ᵥ Pi.single 0 1 = x₀ ∧ S *ᵥ Pi.single 1 1 = x₁ ∧ SN1 (rebase alg S hS) ∧
        SN2 (rebase alg S hS) ∧ QuadPolar (rebase alg S hS) := by
  obtain ⟨S, hS, hS0, hS1⟩ := exists_matrix_col01 x₀ x₁ hind
  refine ⟨S, hS, hS0, hS1, ?_, sn2_rebase alg hS h2, quadPolar_rebase alg hS hQ⟩
  rw [sn1_rebase_iff, hS0]
  exact ha

end Choice

/-! ## The interface for Satz A and Satz C -/

section Interface

variable {K : Type u} [Field K] [Infinite K] (alg : BilinearAlgorithm K 4 2 5 31) (h1 : SN1 alg)
  (h2 : SN2 alg) (hQ : QuadPolar alg)

include h1 h2 hQ

/-- **Satz A at a generic base point suffices** (prose §2, L1): if for some polynomial function
`g` that does not vanish everywhere, `SatzA425At` holds at every normal form `rebase alg S hS`
with (SN1), (SN2), (QuadPolar) and `g(S e₀) ≠ 0`, then `SatzA425At alg`. -/
theorem satzA425At_of_forall_rebase {g : (Fin 4 → K) → K} (hg : IsNonzeroPolyFun g)
    (h : ∀ (S : Matrix (Fin 4) (Fin 4) K) (hS : IsUnit S.det), g (S *ᵥ Pi.single 0 1) ≠ 0 →
      SN1 (rebase alg S hS) → SN2 (rebase alg S hS) → QuadPolar (rebase alg S hS) →
        SatzA425At (rebase alg S hS)) :
    SatzA425At alg := by
  obtain ⟨S, hS, hg', h1', h2', hQ'⟩ := exists_rebase alg h1 h2 hQ hg
  exact satzA425At_of_rebase alg h1 h2 hS h1' (h S hS hg' h1' h2' hQ')

/-- **Satz C at a generic base point suffices.** -/
theorem satzC425At_of_forall_rebase {g : (Fin 4 → K) → K} (hg : IsNonzeroPolyFun g)
    (h : ∀ (S : Matrix (Fin 4) (Fin 4) K) (hS : IsUnit S.det), g (S *ᵥ Pi.single 0 1) ≠ 0 →
      SN1 (rebase alg S hS) → SN2 (rebase alg S hS) → QuadPolar (rebase alg S hS) →
        SatzC425At (rebase alg S hS)) :
    SatzC425At alg := by
  obtain ⟨S, hS, hg', h1', h2', hQ'⟩ := exists_rebase alg h1 h2 hQ hg
  exact satzC425At_of_rebase alg h1 h2 hS h1' hQ (h S hS hg' h1' h2' hQ')

/-- **Satz C with a base point outside a proper subspace suffices** (prose C2: `x₀ ∉ X′`).
The subspace `V` is given in the coordinates of `alg`; at the new form it is `S⁻¹ V`, and the
condition reads `S e₀ ∉ V`. -/
theorem satzC425At_of_forall_rebase_not_mem {V : Submodule K (Fin 4 → K)} (hV : V ≠ ⊤)
    (h : ∀ (S : Matrix (Fin 4) (Fin 4) K) (hS : IsUnit S.det), S *ᵥ Pi.single 0 1 ∉ V →
      SN1 (rebase alg S hS) → SN2 (rebase alg S hS) → QuadPolar (rebase alg S hS) →
        SatzC425At (rebase alg S hS)) :
    SatzC425At alg := by
  obtain ⟨S, hS, hV', h1', h2', hQ'⟩ := exists_rebase_not_mem alg h1 h2 hQ hV
  exact satzC425At_of_rebase alg h1 h2 hS h1' hQ (h S hS hV' h1' h2' hQ')

/-- **Satz C at generic base points outside a proper subspace suffices** (prose C2: „Wähle
`x₀` generisch außerhalb `X′` und weiterhin mit `a(x₀)` invertierbar“): the combination of
`satzC425At_of_forall_rebase` and `satzC425At_of_forall_rebase_not_mem`. -/
theorem satzC425At_of_forall_rebase_poly_not_mem {g : (Fin 4 → K) → K} (hg : IsNonzeroPolyFun g)
    {V : Submodule K (Fin 4 → K)} (hV : V ≠ ⊤)
    (h : ∀ (S : Matrix (Fin 4) (Fin 4) K) (hS : IsUnit S.det), g (S *ᵥ Pi.single 0 1) ≠ 0 →
      S *ᵥ Pi.single 0 1 ∉ V →
      SN1 (rebase alg S hS) → SN2 (rebase alg S hS) → QuadPolar (rebase alg S hS) →
        SatzC425At (rebase alg S hS)) :
    SatzC425At alg := by
  obtain ⟨g', hg', hg'g⟩ := exists_poly_not_mem hg hV
  obtain ⟨S, hS, hgS, h1', h2', hQ'⟩ := exists_rebase alg h1 h2 hQ hg'
  exact satzC425At_of_rebase alg h1 h2 hS h1' hQ
    (h S hS (hg'g _ hgS).1 (hg'g _ hgS).2 h1' h2' hQ')

end Interface

/-- **The normal-form form of Satz C from a statement at base points outside a subspace**: if
for every normal form with (SN1), (SN2), (QuadPolar), `s = 1` and `l = 6` over an infinite field
there is a proper subspace `V` such that the normal form is impossible as soon as `e₀ ∉ V`,
then `SatzC425NF` holds (and hence, by `satzC425_of_NF`, the generic form `SatzC425`).

This is the shape of the prose C1–C6: `V = X′`, defined from the normal form; the argument is
run at a normal form whose base point lies outside `X′`. The premises `s = 1`, `l = 6` are
transported by `satzC425_premises_rebase`. -/
theorem satzC425NF_of_rebase_not_mem
    (hC : ∀ (K : Type u) [Field K] [Infinite K] (alg : BilinearAlgorithm K 4 2 5 31),
      SN1 alg → SN2 alg → QuadPolar alg → finrank K (commonKer alg) = 1 →
        finrank K (LinearMap.range (Lq alg)) = 6 →
        ∃ V : Submodule K (Fin 4 → K), V ≠ ⊤ ∧
          ∀ (S : Matrix (Fin 4) (Fin 4) K) (hS : IsUnit S.det), S *ᵥ Pi.single 0 1 ∉ V →
            SN1 (rebase alg S hS) → False) :
    SatzC425NF.{u} := by
  intro K _ _ alg h1 h2 hQ
  rw [satzC425At_iff alg h1 h2 hQ]
  intro hs hl
  obtain ⟨V, hV, hVS⟩ := hC K alg h1 h2 hQ hs hl
  obtain ⟨S, hS, hSV, h1', -, -⟩ := exists_rebase_not_mem alg h1 h2 hQ hV
  exact hVS S hS hSV h1'

/-- **The normal-form form of Satz A from a statement at generic base points** (prose §2, L1):
if for every normal form with (SN1), (SN2), (QuadPolar) and `s = 0` over an infinite field there
is a polynomial function `g`, not vanishing everywhere, such that the normal form is impossible
as soon as `g(e₀) ≠ 0`, then `SatzA425NF` holds (and hence `SatzA425`, by `satzA425_of_NF`).
The premises `ρ = 3`, `(l, h)` are transported by `satzA425_premises_rebase`. -/
theorem satzA425NF_of_rebase_poly
    (hA : ∀ (K : Type u) [Field K] [Infinite K] (alg : BilinearAlgorithm K 4 2 5 31),
      SN1 alg → SN2 alg → QuadPolar alg → finrank K (commonKer alg) = 0 →
        ∃ g : (Fin 4 → K) → K, IsNonzeroPolyFun g ∧
          ∀ (S : Matrix (Fin 4) (Fin 4) K) (hS : IsUnit S.det), g (S *ᵥ Pi.single 0 1) ≠ 0 →
            SN1 (rebase alg S hS) → False) :
    SatzA425NF.{u} := by
  intro K _ _ alg h1 h2 hQ
  rw [satzA425At_iff alg h1 h2]
  intro hs
  obtain ⟨g, hg, hgS⟩ := hA K alg h1 h2 hQ hs
  obtain ⟨S, hS, hgS', h1', -, -⟩ := exists_rebase alg h1 h2 hQ hg
  exact hgS S hS hgS' h1'

end T425
end YangBounds

#print axioms YangBounds.T425.satzA425_premises
#print axioms YangBounds.T425.satzA425At_iff
#print axioms YangBounds.T425.satzC425_premises
#print axioms YangBounds.T425.satzC425At_iff
#print axioms YangBounds.T425.satzA425At_of_rebase
#print axioms YangBounds.T425.satzC425At_of_rebase
#print axioms YangBounds.T425.satzA425_premises_rebase
#print axioms YangBounds.T425.satzC425_premises_rebase
#print axioms YangBounds.T425.exists_admissible
#print axioms YangBounds.T425.exists_admissible_not_mem
#print axioms YangBounds.T425.exists_rebase
#print axioms YangBounds.T425.exists_rebase_not_mem
#print axioms YangBounds.T425.exists_rebase_pair
#print axioms YangBounds.T425.satzA425At_of_forall_rebase
#print axioms YangBounds.T425.satzC425At_of_forall_rebase
#print axioms YangBounds.T425.satzC425At_of_forall_rebase_not_mem
#print axioms YangBounds.T425.exists_poly_not_mem
#print axioms YangBounds.T425.satzC425At_of_forall_rebase_poly_not_mem
#print axioms YangBounds.T425.satzC425NF_of_rebase_not_mem
#print axioms YangBounds.T425.satzA425NF_of_rebase_poly
