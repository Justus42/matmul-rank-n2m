module

public import YangBounds.E11KZehn

@[expose] public section

/-! # E₁₁ in the binary moving frame: the point count on `Y`

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source for the outline: `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §3 (paragraphs two
and three) and the section "Nächster Abschnitt" of
`erkundung/char2-allgemein/opus-lean-e11-k-zehn.md`.
The argument here is shorter than Astra's and uses the frame `Slope.Moves` with binary
coefficients, where `a(t)` takes only the four values `(1, x, y)`, `x, y ∈ {0, 1}`, on `Y`
(`E11KZehn.a_binary_on_Y`).

* `Ypt`: the positions of `Y` at the point `(1, x, y)`.
* `onSet_Y_split`: on `Y` the restriction splits into the four point restrictions.
* `map_onSet_mulP1_le`: at a point, `(W·P₁)|_{Y_P} = W|_{Y_P}`, so `(HP₂)|_{Y_P} ⊆ H|_{Y_P}`.
* `finrank_HP2_Y_le`: `dim (HP₂)_Y ≤ Σ_P dim H_{Y_P}` (step 1, point decomposition).
* `Tsp_eq_bot_of_inj`: if `H → H|_{Y_P}` is injective at the three points `(1,0,0)`, `(1,1,0)`,
  `(1,0,1)`, there is no nonzero linear relation on `H` (step 2, local rank losses).
* `k10_false`: the case `(k, L, u) = (10, 18, 2)` is contradictory (`16 ≤ dim (HP₂)_Y ≤ 16`
  forces injectivity at every point).
* `crossY_k10`: hence `CrossY` holds in that case (vacuously).
* `k11_false`: the case `(11, 21)` is contradictory as well (`19 ≤ dim (HP₂)_Y ≤ 16`).
* `e11_false`, `e11_false_F2`: in the binary moving frame the profile E₁₁ does not occur. -/

noncomputable section

namespace YangBounds.E11Crossy

open Module S4BedingterAusschluss K327 Fam
open MovingFrame (mulP1 HP Hsp Tsp piU mem_Hsp mem_piU mul_mem_mulP1)

universe u

/-! ## Point decomposition on `Y` (general) -/

section Points

variable {K : Type*} [Field K] {r : ℕ}

open Classical in
/-- The positions of `Y` where `a` equals `(·, x, y)`. -/
def Ypt (a : Fin 3 → Fin r → K) (Y : Finset (Fin r)) (x y : K) : Finset (Fin r) :=
  Y.filter fun t => a 1 t = x ∧ a 2 t = y

variable {a : Fin 3 → Fin r → K}

omit [Field K] in
theorem mem_Ypt {Y : Finset (Fin r)} {x y : K} {t : Fin r} :
    t ∈ Ypt a Y x y ↔ t ∈ Y ∧ a 1 t = x ∧ a 2 t = y := by
  simp [Ypt]

/-- If `a₁, a₂` are `0` or `1` on `Y`, the restriction to `Y` is the sum of the four point
restrictions. -/
theorem onSet_Y_split {Y : Finset (Fin r)}
    (hY : ∀ t ∈ Y, (a 1 t = 0 ∨ a 1 t = 1) ∧ (a 2 t = 0 ∨ a 2 t = 1)) (v : Fin r → K) :
    onSet Y v = onSet (Ypt a Y 0 0) v + onSet (Ypt a Y 1 0) v + onSet (Ypt a Y 0 1) v +
      onSet (Ypt a Y 1 1) v := by
  funext t
  simp only [Pi.add_apply, onSet_apply, mem_Ypt]
  by_cases ht : t ∈ Y
  · obtain ⟨h1 | h1, h2 | h2⟩ := hY t ht <;> simp [mem_Ypt, ht, h1, h2]
  · simp [mem_Ypt, ht]

/-- At a set where `a` is the constant vector `c`, multiplying by `P₁` does not enlarge the
restriction: `(W·P₁)|_X ⊆ W|_X`. -/
theorem map_onSet_mulP1_le {X : Finset (Fin r)} (c : Fin 3 → K)
    (hc : ∀ t ∈ X, ∀ i, a i t = c i) (W : Submodule K (Fin r → K)) :
    (mulP1 a W).map (onSet X) ≤ W.map (onSet X) := by
  rw [Submodule.map_le_iff_le_comap]
  refine MovingFrame.mulP1_le_iff.2 fun i x hx => ?_
  refine ⟨c i • x, W.smul_mem _ hx, ?_⟩
  funext t
  simp only [onSet_apply, Pi.smul_apply, smul_eq_mul, Pi.mul_apply]
  split_ifs with h
  · rw [hc t h i]
  · rfl

/-- At the point `(1, x, y)`: `(HP₂)|_{Y_P} ⊆ W|_{Y_P}`. -/
theorem map_onSet_HP2_le (h0 : a 0 = 1) (Y : Finset (Fin r)) (x y : K)
    (W : Submodule K (Fin r → K)) :
    (mulP1 a (mulP1 a W)).map (onSet (Ypt a Y x y)) ≤ W.map (onSet (Ypt a Y x y)) := by
  have hc : ∀ t ∈ Ypt a Y x y, ∀ i, a i t = (![1, x, y] : Fin 3 → K) i := by
    intro t ht i
    obtain ⟨-, h1, h2⟩ := mem_Ypt.1 ht
    fin_cases i
    · simp [h0]
    · simpa using h1
    · simpa using h2
  exact (map_onSet_mulP1_le _ hc _).trans (map_onSet_mulP1_le _ hc _)

/-- **Step 1 (point decomposition).** If `a₀ = 1` and `a₁, a₂` are `0` or `1` on `Y`, then
`dim (HP₂)_Y` is at most the sum of the four local dimensions `dim W_{Y_P}`. -/
theorem finrank_HP2_Y_le (h0 : a 0 = 1) {Y : Finset (Fin r)}
    (hY : ∀ t ∈ Y, (a 1 t = 0 ∨ a 1 t = 1) ∧ (a 2 t = 0 ∨ a 2 t = 1))
    (W : Submodule K (Fin r → K)) :
    finrank K ((mulP1 a (mulP1 a W)).map (onSet Y)) ≤
      finrank K (W.map (onSet (Ypt a Y 0 0))) + finrank K (W.map (onSet (Ypt a Y 1 0))) +
        finrank K (W.map (onSet (Ypt a Y 0 1))) + finrank K (W.map (onSet (Ypt a Y 1 1))) := by
  set X := mulP1 a (mulP1 a W)
  have hle : X.map (onSet Y) ≤ W.map (onSet (Ypt a Y 0 0)) ⊔ W.map (onSet (Ypt a Y 1 0)) ⊔
      W.map (onSet (Ypt a Y 0 1)) ⊔ W.map (onSet (Ypt a Y 1 1)) := by
    rintro _ ⟨v, hv, rfl⟩
    rw [onSet_Y_split (a := a) hY]
    have m (x y : K) : onSet (Ypt a Y x y) v ∈ W.map (onSet (Ypt a Y x y)) :=
      map_onSet_HP2_le h0 Y x y W ⟨v, hv, rfl⟩
    exact Submodule.add_mem _ (Submodule.add_mem _ (Submodule.add_mem _
      (Submodule.mem_sup_left (Submodule.mem_sup_left (Submodule.mem_sup_left (m 0 0))))
      (Submodule.mem_sup_left (Submodule.mem_sup_left (Submodule.mem_sup_right (m 1 0)))))
      (Submodule.mem_sup_left (Submodule.mem_sup_right (m 0 1)))) (Submodule.mem_sup_right (m 1 1))
  refine (Submodule.finrank_mono hle).trans ?_
  refine (Submodule.finrank_add_le_finrank_add_finrank _ _).trans ?_
  have e1 := Submodule.finrank_add_le_finrank_add_finrank (W.map (onSet (Ypt a Y 0 0)) ⊔
    W.map (onSet (Ypt a Y 1 0))) (W.map (onSet (Ypt a Y 0 1)))
  have e2 := Submodule.finrank_add_le_finrank_add_finrank (W.map (onSet (Ypt a Y 0 0)))
    (W.map (onSet (Ypt a Y 1 0)))
  omega

/-- **Step 2 (local rank losses).** If the restriction of `W` to the positions of the three
points `(1,0,0)`, `(1,1,0)`, `(1,0,1)` is injective, then `W` carries no nonzero linear
relation `w₀ + a₁w₁ + a₂w₂ = 0`. -/
theorem Tsp_eq_bot_of_inj (h0 : a 0 = 1) (Y : Finset (Fin r)) (W : Submodule K (Fin r → K))
    (hinj : ∀ x y : K, (x = 0 ∧ y = 0) ∨ (x = 1 ∧ y = 0) ∨ (x = 0 ∧ y = 1) →
      W ⊓ LinearMap.ker (onSet (Ypt a Y x y)) = ⊥) :
    Tsp a W = ⊥ := by
  rw [eq_bot_iff]
  intro w hw
  obtain ⟨hW, hsum⟩ := MovingFrame.mem_Tsp.1 hw
  rw [h0, one_mul] at hsum
  -- at the point `(1, x, y)` the vector `w₀ + x w₁ + y w₂ ∈ W` vanishes on `Y_P`
  have loc (x y : K) (hxy : (x = 0 ∧ y = 0) ∨ (x = 1 ∧ y = 0) ∨ (x = 0 ∧ y = 1)) :
      w 0 + x • w 1 + y • w 2 = 0 := by
    have hmem : w 0 + x • w 1 + y • w 2 ∈ W ⊓ LinearMap.ker (onSet (Ypt a Y x y)) := by
      refine ⟨W.add_mem (W.add_mem (hW 0) (W.smul_mem _ (hW 1))) (W.smul_mem _ (hW 2)), ?_⟩
      change onSet (Ypt a Y x y) (w 0 + x • w 1 + y • w 2) = 0
      funext t
      have := congrFun hsum t
      simp only [onSet_apply, Pi.add_apply, Pi.smul_apply, Pi.mul_apply, smul_eq_mul,
        Pi.zero_apply] at this ⊢
      split_ifs with ht
      · obtain ⟨-, h1, h2⟩ := mem_Ypt.1 ht
        rw [← h1, ← h2]; exact this
      · rfl
    rw [hinj x y hxy] at hmem
    exact (Submodule.mem_bot K).1 hmem
  have e00 := loc 0 0 (Or.inl ⟨rfl, rfl⟩)
  have e10 := loc 1 0 (Or.inr (Or.inl ⟨rfl, rfl⟩))
  have e01 := loc 0 1 (Or.inr (Or.inr ⟨rfl, rfl⟩))
  simp only [zero_smul, add_zero, one_smul] at e00 e10 e01
  rw [Submodule.mem_bot]
  funext i
  fin_cases i
  · exact e00
  · simpa [e00] using e10
  · simpa [e00] using e01

end Points

/-! ## E₁₁ -/

section E11

variable {k : Type u} [Field k] {alg : BilinearAlgorithm k 3 2 11 54}
  {M : BilinearAlgorithm (RatFunc k) 3 2 11 54}

local notation "F" => RatFunc k
local notation "Hᴱ" => Hsp (aVec M) (Jspace M)
local notation "HP₁ᴱ" => mulP1 (aVec M) (Hsp (aVec M) (Jspace M))
local notation "HP₂ᴱ" => mulP1 (aVec M) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M)))

/-- On `Y`, `a₁` and `a₂` take only the values `0` and `1`. -/
theorem a12_binary_on_Y (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M) (hs : Scaled M) :
    ∀ t ∈ Yset M,
      (aVec M 1 t = 0 ∨ aVec M 1 t = 1) ∧ (aVec M 2 t = 0 ∨ aVec M 2 t = 1) := by
  intro t ht
  have bin (i : Fin 3) : aVec M i t = 0 ∨ aVec M i t = 1 := by
    obtain ⟨e, he, hai⟩ := E11KZehn.a_binary_on_Y hbin hm hs ht i
    rcases E11KZehn.idem_cases hbin e with h | h
    · left; rw [hai, h, map_zero]
    · right; rw [hai, h, map_one]
  exact ⟨bin 1, bin 2⟩

/-- `dim (HP₂ ∩ F^Ω) ≤ u`, so `dim (HP₂)_Y ≥ L − u`. -/
theorem finrank_HP2_Y_ge (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) :
    finrank F HP₂ᴱ ≤ finrank F (HP₂ᴱ.map (onSet (Yset M))) + Slope.Brent.uDim M := by
  obtain ⟨-, hK, -⟩ := E11Bridge.e11_data hm hs hP
  have hS : HP₂ᴱ ≤ Kprime M := by
    rw [hK]
    exact MovingFrame.mulP1_mono (MovingFrame.mulP1_Hsp_le _)
  have hU : HP₂ᴱ ⊓ LinearMap.ker (onSet (Yset M)) ≤ R328.Usp M :=
    fun x hx => ⟨hS hx.1, E11Kubik.ker_onSet_Y_le hs hx.2⟩
  have hr := MovingFrame.finrank_map_add_inf_ker (onSet (Yset M)) HP₂ᴱ
  have eu : Slope.Brent.uDim M = finrank F (R328.Usp M) := rfl
  have := Submodule.finrank_mono hU
  omega

/-- **Step 1 in the E₁₁ frame:** `dim (HP₂)_Y ≤ Σ_P dim H_{Y_P} ≤ 16`. -/
theorem finrank_HP2_Y_le_local (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M)
    (hs : Scaled M) :
    finrank F (HP₂ᴱ.map (onSet (Yset M))) ≤
      finrank F (Hᴱ.map (onSet (Ypt (aVec M) (Yset M) 0 0))) +
      finrank F (Hᴱ.map (onSet (Ypt (aVec M) (Yset M) 1 0))) +
      finrank F (Hᴱ.map (onSet (Ypt (aVec M) (Yset M) 0 1))) +
      finrank F (Hᴱ.map (onSet (Ypt (aVec M) (Yset M) 1 1))) :=
  finrank_HP2_Y_le (decomp_aVec_zero M hs) (a12_binary_on_Y hbin hm hs) _

/-- **The case `(k, L, u) = (10, 18, 2)` is contradictory** for binary coefficients:
`16 = L − u ≤ dim (HP₂)_Y ≤ Σ_P dim H_{Y_P} ≤ 4·4`, so `H → H_{Y_P}` is injective at
every point, so `H` carries no linear relation and `dim HP₁ = 12`. -/
theorem k10_false (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 10) (hL : finrank F HP₂ᴱ = 18) (hu : Slope.Brent.uDim M = 2) :
    False := by
  obtain ⟨h0, -, -, -, -, -, -, -, -, dH, -, -, -⟩ := E11Bridge.e11_data hm hs hP
  have hge := finrank_HP2_Y_ge hm hs hP
  have hle := finrank_HP2_Y_le_local hbin hm hs
  have loc (x y : F) : finrank F (Hᴱ.map (onSet (Ypt (aVec M) (Yset M) x y))) ≤ 4 :=
    dH ▸ Submodule.finrank_map_le _ _
  have l00 := loc 0 0
  have l10 := loc 1 0
  have l01 := loc 0 1
  have l11 := loc 1 1
  rw [hL, hu] at hge
  -- every local dimension is `4`
  have inj (x y : F) (hxy : finrank F (Hᴱ.map (onSet (Ypt (aVec M) (Yset M) x y))) = 4) :
      Hᴱ ⊓ LinearMap.ker (onSet (Ypt (aVec M) (Yset M) x y)) = ⊥ := by
    have hr := MovingFrame.finrank_map_add_inf_ker (onSet (Ypt (aVec M) (Yset M) x y)) Hᴱ
    rw [hxy, dH] at hr
    exact Submodule.finrank_eq_zero.mp (by omega)
  have hT : Tsp (aVec M) Hᴱ = ⊥ := by
    refine Tsp_eq_bot_of_inj h0 (Yset M) Hᴱ fun x y hxy => ?_
    rcases hxy with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
    · exact inj 0 0 (by omega)
    · exact inj 1 0 (by omega)
    · exact inj 0 1 (by omega)
  have hc := MovingFrame.finrank_Tsp (K := F) (a := aVec M) (J := Hᴱ)
  rw [hT, finrank_bot, hk, dH] at hc
  omega

/-- **`CrossY` in the case `(10, 18, 2)`** (the input of `E11KZehn.e11_k11_of_crossY`): it
holds, since the case itself is contradictory. -/
theorem crossY_k10 (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 10) (hL : finrank F HP₂ᴱ = 18) (hu : Slope.Brent.uDim M = 2) :
    E11KZehn.CrossY M :=
  (k10_false hbin hm hs hP hk hL hu).elim

/-- **Only `(k, L) = (11, 21)` remains** (unconditional form of
`E11KZehn.e11_k11_of_crossY`). -/
theorem e11_k11 (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) :
    finrank F HP₁ᴱ = 11 ∧ finrank F HP₂ᴱ = 21 :=
  E11KZehn.e11_k11_of_crossY hbin hm hs hP fun hk hL hu => crossY_k10 hbin hm hs hP hk hL hu

/-- **The case `(k, L) = (11, 21)` is contradictory** for binary coefficients:
`19 ≤ L − u ≤ dim (HP₂)_Y ≤ 16`. -/
theorem k11_false (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hL : finrank F HP₂ᴱ = 21) : False := by
  obtain ⟨-, -, -, -, -, -, -, -, -, dH, -, -, -⟩ := E11Bridge.e11_data hm hs hP
  have hge := finrank_HP2_Y_ge hm hs hP
  have hle := finrank_HP2_Y_le_local hbin hm hs
  have hu := E11Kubik.u_le_two hs hP
  have loc (x y : F) :
      finrank F (Hᴱ.map (onSet (Ypt (aVec M) (Yset M) x y))) ≤ 4 :=
    dH ▸ Submodule.finrank_map_le _ _
  have l00 := loc 0 0
  have l10 := loc 1 0
  have l01 := loc 0 1
  have l11 := loc 1 1
  omega

/-- **E₁₁ does not occur in the binary moving frame**: for binary coefficients, `Moves`,
`Scaled` and the profile E₁₁ are incompatible. -/
theorem e11_false (hbin : ∀ x : k, x * x = x) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) : False :=
  k11_false hbin hm hs hP (e11_k11 hbin hm hs hP).2

end E11

/-- **E₁₁ over `F₂` in the binary moving frame**: no algorithm over `ZMod 2` with a moving
frame `M` (`Moves`, `Scaled`) has the profile E₁₁. -/
theorem e11_false_F2 {alg : BilinearAlgorithm (ZMod 2) 3 2 11 54}
    {M : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 11 54} (hm : Slope.Moves alg M)
    (hs : Scaled M) :
    (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) ≠
      Slope.Binary.profileE11 :=
  fun hP => e11_false E11Kubik.zmod_two_idem hm hs hP

end YangBounds.E11Crossy
