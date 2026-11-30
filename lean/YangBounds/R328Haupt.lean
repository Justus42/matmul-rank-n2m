module

public import YangBounds.R328HauptBuendel
public import YangBounds.R328Einschr
public import YangBounds.R328Buendel

@[expose] public section

/-!
# L-27: the main case `|Y| = 28` is impossible (5H)

Task S12-10 (stage 12, round 3): skeleton, statement L-27 of `lean/prosa/s12_328_bauplan.md`
(Section 6.1 (5H), Section 6.3 step (5.18); Section 11.2). Proved in task S12-15 (stage 12,
round 4); no `sorry` of its own.

Proof plan (5.18): L-26 gives `R`, `S`, `x` and three values `X_i`; L-21 gives (A1) or (A2).
(A1): with L-22, `F_λ = 0` on `D_N`; L-23 on `v, ℓ·v` gives `V_0 = 0`, against `dim V_0 = 2`
(L-24). (A2): `dim (V_0 ∩ ker f) ≥ 1`; choose `λ ≠ 0` with `f(ℓ·v) = 0`; L-22 and L-23 give
`v = 0`.
-/

namespace YangBounds
namespace R328

open S4BedingterAusschluss K327 Fam Fam3 Module
open S8 (f0N)

universe u

variable {K : Type u} [Field K]

/-- **L-27** ((5H)). No algorithm of length 39 for `⟨3,2,8⟩` with (SC), (SN2), (FE) and (FB)
has `|Y| = 28`. -/
theorem haupt (alg : BilinearAlgorithm K 3 2 8 39) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) (hb : B0Sep alg)
    (hY : (Yset alg).card = 28) : False := by
  classical
  obtain ⟨-, hN, hV, -, -, -, -, -⟩ := haupt_data alg hs h2 hf hY
  obtain ⟨R, S, x, -, hFl, X, hX, hdet⟩ := haupt_pencil alg hs h2 hf hb hY
  -- (5.14): `F_λ(h)` in terms of `R`, `S`
  have hFlam : ∀ (l : Fin 2 → K) h, Fl alg l h =
      ((l 0 * R h 0 + l 1 * R h 1) • x, (l 0 * S h 0 + l 1 * S h 1) • x) := by
    intro l h
    rw [fl_linear, hFl 0, hFl 1]
    refine Prod.ext ?_ ?_ <;> funext t <;> simp <;> ring
  have hFl0 : ∀ (l : Fin 2 → K) h, R h = 0 → S h = 0 → Fl alg l h = 0 := by
    intro l h hR hS
    rw [hFlam, hR, hS]
    simp
  -- `V_0 ⊆ D_N`, and `ℓ·v ∈ D_N` for `v ∈ V_0`
  have hVN : V0 alg ≤ f0N alg := inf_le_left.trans inf_le_left
  have hVa : ∀ v ∈ V0 alg, aVec alg 1 * v ∈ f0N alg ∧ aVec alg 2 * v ∈ f0N alg := by
    intro v hv
    simp only [V0, Submodule.mem_inf, Submodule.mem_comap, LinearMap.mulLeft_apply] at hv
    exact ⟨hv.1.2, hv.2⟩
  have hlv : ∀ (l : Fin 2 → K) (v : Fin 39 → K),
      lVec alg l * v = l 0 • (aVec alg 1 * v) + l 1 • (aVec alg 2 * v) := by
    intro l v
    funext t
    simp only [lVec, Pi.mul_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
    ring
  -- (5.17) on `v ∈ V_0`
  have hkey : ∀ (l : Fin 2 → K), l ≠ 0 → ∀ h : ↥(f0N alg), (h : Fin 39 → K) ∈ V0 alg →
      ∀ w : ↥(f0N alg), (w : Fin 39 → K) = lVec alg l * h →
      Fl alg l h = 0 → Fl alg l w = 0 → h = 0 :=
    fun l hl h _ w hw h1 h2 => key_zero alg l hl h w hw h1 h2
  rcases pencil R S X hX hdet with ⟨l, hl0, hl⟩ | ⟨f, hf0, hfR⟩
  · -- (A1): `F_λ = 0` on `D_N`, hence `V_0 = 0`
    have hFz : ∀ h, Fl alg l h = 0 := by
      intro h
      rw [hFlam, (hl h).1, (hl h).2]
      simp
    have hbot : V0 alg = ⊥ := by
      rw [Submodule.eq_bot_iff]
      intro v hv
      obtain ⟨ha1, ha2⟩ := hVa v hv
      let h : ↥(f0N alg) := ⟨v, hVN hv⟩
      let w : ↥(f0N alg) := ⟨lVec alg l * v, by
        rw [hlv]
        exact Submodule.add_mem _ (Submodule.smul_mem _ _ ha1) (Submodule.smul_mem _ _ ha2)⟩
      have := hkey l hl0 h hv w rfl (hFz h) (hFz w)
      exact congrArg Subtype.val this
    rw [hbot, finrank_bot] at hV
    omega
  · -- (A2): a non-zero `v ∈ V_0 ∩ ker f`
    let V0' : Submodule K ↥(f0N alg) := (V0 alg).comap (f0N alg).subtype
    have hV' : finrank K V0' = 2 := by
      rw [LinearEquiv.finrank_eq (Submodule.comapSubtypeEquivOfLe hVN), hV]
    have hrn := LinearMap.finrank_range_add_finrank_ker f
    have hrf : finrank K (LinearMap.range f) ≤ 1 :=
      (Submodule.finrank_le _).trans (Module.finrank_self K).le
    have hsi := Submodule.finrank_sup_add_finrank_inf_eq V0' (LinearMap.ker f)
    have hsle : finrank K ↥(V0' ⊔ LinearMap.ker f) ≤ finrank K ↥(f0N alg) :=
      Submodule.finrank_le _
    have hker : V0' ⊓ LinearMap.ker f ≠ ⊥ := by
      intro hk
      rw [hk, finrank_bot, hV'] at hsi
      omega
    obtain ⟨y, hy, hy0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hker
    obtain ⟨hyV, hyk⟩ := Submodule.mem_inf.mp hy
    set h : ↥(f0N alg) := y with hh
    have hhV : (h : Fin 39 → K) ∈ V0 alg := hyV
    have hfh : f h = 0 := hyk
    obtain ⟨ha1, ha2⟩ := hVa _ hhV
    let a1h : ↥(f0N alg) := ⟨aVec alg 1 * h, ha1⟩
    let a2h : ↥(f0N alg) := ⟨aVec alg 2 * h, ha2⟩
    obtain ⟨l, hl0, hlf⟩ : ∃ l : Fin 2 → K, l ≠ 0 ∧ l 0 * f a1h + l 1 * f a2h = 0 := by
      by_cases h2z : f a2h = 0
      · refine ⟨![0, 1], fun h' => ?_, by simp [h2z]⟩
        have := congrFun h' 1
        simp at this
      · refine ⟨![f a2h, -f a1h], fun h' => h2z ?_, by simp; ring⟩
        have := congrFun h' 0
        simpa using this
    let w : ↥(f0N alg) := l 0 • a1h + l 1 • a2h
    have hw : (w : Fin 39 → K) = lVec alg l * h := by
      rw [hlv]
      rfl
    have hfw : f w = 0 := by
      simp only [w, map_add, map_smul, smul_eq_mul]
      exact hlf
    obtain ⟨hRh, hSh⟩ := hfR h hfh
    obtain ⟨hRw, hSw⟩ := hfR w hfw
    have h0 := hkey l hl0 h hhV w hw (hFl0 l h hRh hSh) (hFl0 l w hRw hSw)
    exact hy0 h0

end R328
end YangBounds
