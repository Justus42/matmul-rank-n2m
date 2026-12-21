module

public import YangBounds.E11Rahmen

@[expose] public section

/-! # E₁₁ in the frame `BinaryFrame`: the point count with up to seven points

Außerhalb der Stufen, ungeprüft, kein Status.

Prose source for the outline: `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §3 and the section
"Nächster Schritt" of `erkundung/char2-allgemein/opus-lean-e11-rahmenfrage.md`.

In the frame `BinaryFrame`, `a(t) = Sᵀu / (Sᵀu)₀` on `Y` with a binary `u ≠ 0`
(`E11Rahmen.a_on_Y_frame`), so `a` takes at most seven values on `Y`.

* `pts`, `Yc`: the values of `a` on `Y`, and the positions of `Y` with a given value.
* `onSet_Y_sum`: the restriction to `Y` is the sum of the restrictions to the `Y_c`.
* `finrank_HP2_Y_le_sum`: `dim (W·P₁·P₁)_Y ≤ Σ_c dim W_{Y_c}` (step 1, for any values of `a`).
* `local_loss`: a linear relation `w ∈ Tsp a W` gives `Σ cᵢ wᵢ ∈ W ∩ ker (·)_{Y_c}`, so
  `dim W_{Y_c} + dim (evaluation of Tsp at c) ≤ dim W` (the local rank losses of Astra §3).
* `Tsp_eq_bot_of_inj3`: if `W → W_{Y_c}` is injective at three points `c` with nonzero
  determinant, `W` carries no linear relation.
* `card_pts_frame`: in the frame `BinaryFrame`, `a` takes at most seven values on `Y`.
* `k10_seven`, `k11_seven`: the point count in the two remaining cases of E₁₁:
  `16 ≤ Σ_P dim H_{Y_P}` (resp. `19 ≤`), at most seven points, the local losses, and the
  statement that the injective points do not contain three in general position (case `k = 10`).
* `noProfile_k10_seven`, `noProfile_k11_seven`: the same for the data of `NoProfile11`. -/

noncomputable section

namespace YangBounds.E11Sieben

open Module S4BedingterAusschluss K327 Fam
open MovingFrame (mulP1 HP Hsp Tsp piU mem_Hsp mem_piU mul_mem_mulP1)
open scoped Matrix

universe u

/-! ## Point decomposition on `Y` (general) -/

section Points

variable {K : Type*} [Field K] {r : ℕ} {a : Fin 3 → Fin r → K}

/-- The value of `a` at the position `t`. -/
def val (a : Fin 3 → Fin r → K) (t : Fin r) : Fin 3 → K := fun i => a i t

open Classical in
/-- The positions of `Y` where `a` has the value `c`. -/
def Yc (a : Fin 3 → Fin r → K) (Y : Finset (Fin r)) (c : Fin 3 → K) : Finset (Fin r) :=
  Y.filter fun t => val a t = c

open Classical in
/-- The values of `a` on `Y`. -/
def pts (a : Fin 3 → Fin r → K) (Y : Finset (Fin r)) : Finset (Fin 3 → K) :=
  Y.image (val a)

omit [Field K] in
theorem mem_Yc {Y : Finset (Fin r)} {c : Fin 3 → K} {t : Fin r} :
    t ∈ Yc a Y c ↔ t ∈ Y ∧ val a t = c := by
  simp [Yc]

omit [Field K] in
theorem val_mem_pts {Y : Finset (Fin r)} {t : Fin r} (ht : t ∈ Y) : val a t ∈ pts a Y := by
  classical
  unfold pts
  convert Finset.mem_image_of_mem (val a) ht

/-- On `Y` the restriction is the sum of the restrictions to the positions of the values. -/
theorem onSet_Y_sum (Y : Finset (Fin r)) (v : Fin r → K) :
    onSet Y v = ∑ c ∈ pts a Y, onSet (Yc a Y c) v := by
  classical
  funext t
  rw [Finset.sum_apply]
  simp only [onSet_apply]
  by_cases ht : t ∈ Y
  · rw [Finset.sum_eq_single (val a t)]
    · have h1 : t ∈ Yc a Y (val a t) := mem_Yc.2 ⟨ht, rfl⟩
      simp only [ht, h1, ↓reduceIte]
    · intro c _ hc
      have h1 : t ∉ Yc a Y c := fun h => hc (mem_Yc.1 h).2.symm
      simp only [h1, ↓reduceIte]
    · intro h
      exact absurd (val_mem_pts ht) h
  · simp only [ht, ↓reduceIte]
    symm
    refine Finset.sum_eq_zero fun c _ => ?_
    have h1 : t ∉ Yc a Y c := fun h => ht (mem_Yc.1 h).1
    simp only [h1, ↓reduceIte]

omit [Field K] in
theorem val_eq_of_mem_Yc {Y : Finset (Fin r)} {c : Fin 3 → K} :
    ∀ t ∈ Yc a Y c, ∀ i, a i t = c i := by
  intro t ht i
  rw [← (mem_Yc.1 ht).2]
  rfl

/-- At the positions of one value `c`: `(W·P₁·P₁)|_{Y_c} ⊆ W|_{Y_c}`. -/
theorem map_onSet_Yc_le (Y : Finset (Fin r)) (c : Fin 3 → K) (W : Submodule K (Fin r → K)) :
    (mulP1 a (mulP1 a W)).map (onSet (Yc a Y c)) ≤ W.map (onSet (Yc a Y c)) :=
  (E11Crossy.map_onSet_mulP1_le _ val_eq_of_mem_Yc _).trans
    (E11Crossy.map_onSet_mulP1_le _ val_eq_of_mem_Yc _)

omit [Field K] in
theorem finrank_biSup_le {K : Type*} [DivisionRing K] {V : Type*} [AddCommGroup V] [Module K V]
    [FiniteDimensional K V] {ι : Type*} (s : Finset ι) (N : ι → Submodule K V) :
    finrank K ↥(⨆ i ∈ s, N i) ≤ ∑ i ∈ s, finrank K (N i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert x s hx ih =>
    rw [Finset.iSup_insert, Finset.sum_insert hx]
    exact (Submodule.finrank_add_le_finrank_add_finrank _ _).trans (by omega)

/-- **Step 1 (point decomposition, any number of points).**
`dim (W·P₁·P₁)_Y ≤ Σ_{c ∈ a(Y)} dim W_{Y_c}`. -/
theorem finrank_HP2_Y_le_sum (Y : Finset (Fin r)) (W : Submodule K (Fin r → K)) :
    finrank K ((mulP1 a (mulP1 a W)).map (onSet Y)) ≤
      ∑ c ∈ pts a Y, finrank K (W.map (onSet (Yc a Y c))) := by
  refine (Submodule.finrank_mono ?_).trans (finrank_biSup_le _ _)
  rintro _ ⟨v, hv, rfl⟩
  rw [onSet_Y_sum (a := a) Y v]
  refine Submodule.sum_mem _ fun c hc => ?_
  exact Submodule.mem_iSup_of_mem c (Submodule.mem_iSup_of_mem hc
    (map_onSet_Yc_le Y c W ⟨v, hv, rfl⟩))

/-- Evaluation of a triple at the point `c`: `w ↦ Σ cᵢ wᵢ`. -/
def evalPt (c : Fin 3 → K) : (Fin 3 → Fin r → K) →ₗ[K] (Fin r → K) where
  toFun w := ∑ i, c i • w i
  map_add' v w := by simp [smul_add, Finset.sum_add_distrib]
  map_smul' x w := by simp [Finset.smul_sum, smul_smul, mul_comm]

theorem evalPt_apply (c : Fin 3 → K) (w : Fin 3 → Fin r → K) :
    evalPt c w = ∑ i, c i • w i := rfl

/-- A linear relation, evaluated at the value `c` of `a`, lies in `W` and vanishes on `Y_c`. -/
theorem evalPt_mem {X : Finset (Fin r)} {c : Fin 3 → K} (hc : ∀ t ∈ X, ∀ i, a i t = c i)
    {W : Submodule K (Fin r → K)} {w : Fin 3 → Fin r → K} (hw : w ∈ Tsp a W) :
    evalPt c w ∈ W ⊓ LinearMap.ker (onSet X) := by
  obtain ⟨hW, hsum⟩ := MovingFrame.mem_Tsp.1 hw
  refine ⟨by rw [evalPt_apply]; exact Submodule.sum_mem _ fun i _ => W.smul_mem _ (hW i), ?_⟩
  change onSet X (evalPt c w) = 0
  funext t
  have := congrFun hsum t
  simp only [onSet_apply, evalPt_apply, Pi.smul_apply, smul_eq_mul,
    Fin.sum_univ_three, Pi.add_apply, Pi.mul_apply, Pi.zero_apply] at this ⊢
  split_ifs with ht
  · rw [← hc t ht 0, ← hc t ht 1, ← hc t ht 2]; exact this
  · rfl

/-- **Local rank loss.** At a set `X` where `a` is the constant `c`:
`dim W_X + dim (Tsp a W)(c) ≤ dim W`. -/
theorem local_loss {X : Finset (Fin r)} {c : Fin 3 → K} (hc : ∀ t ∈ X, ∀ i, a i t = c i)
    (W : Submodule K (Fin r → K)) :
    finrank K (W.map (onSet X)) + finrank K ((Tsp a W).map (evalPt c)) ≤ finrank K W := by
  have hle : (Tsp a W).map (evalPt c) ≤ W ⊓ LinearMap.ker (onSet X) := by
    rintro _ ⟨w, hw, rfl⟩
    exact evalPt_mem hc hw
  have hr := MovingFrame.finrank_map_add_inf_ker (onSet X) W
  have := Submodule.finrank_mono hle
  omega

/-- **Three injective points in general position kill every linear relation.** -/
theorem Tsp_eq_bot_of_inj3 (Y : Finset (Fin r)) (W : Submodule K (Fin r → K))
    (C : Matrix (Fin 3) (Fin 3) K) (hC : C.det ≠ 0)
    (hinj : ∀ j, W ⊓ LinearMap.ker (onSet (Yc a Y (C j))) = ⊥) :
    Tsp a W = ⊥ := by
  rw [eq_bot_iff]
  intro w hw
  have hz (j : Fin 3) : evalPt (C j) w = 0 := by
    have h := evalPt_mem (val_eq_of_mem_Yc (Y := Y) (c := C j)) hw
    rw [hinj j] at h
    exact (Submodule.mem_bot K).1 h
  rw [Submodule.mem_bot]
  funext i t
  have hv : C *ᵥ (fun i => w i t) = 0 := by
    funext j
    have := congrFun (hz j) t
    simpa [evalPt_apply, Finset.sum_apply, Matrix.mulVec, dotProduct] using this
  have := Matrix.eq_zero_of_mulVec_eq_zero hC hv
  exact congrFun this i

/-- The local dimension `dim W_{Y_c}`. -/
def Dloc (a : Fin 3 → Fin r → K) (Y : Finset (Fin r)) (W : Submodule K (Fin r → K))
    (c : Fin 3 → K) : ℕ :=
  finrank K (W.map (onSet (Yc a Y c)))

/-- The local loss `λ_c = dim (Tsp a W)(c)`. -/
def lam (a : Fin 3 → Fin r → K) (W : Submodule K (Fin r → K)) (c : Fin 3 → K) : ℕ :=
  finrank K ((Tsp a W).map (evalPt c))

end Points

/-! ## At most seven points in the frame `BinaryFrame` -/

section Frame

variable {k : Type u} [Field k] {m r : ℕ} {alg : BilinearAlgorithm k 3 2 m r}
  {M : BilinearAlgorithm (RatFunc k) 3 2 m r}
  {c : Fin r → Fin 3 → Fin 2 → k} {S : Matrix (Fin 3) (Fin 3) k}
  {T : Matrix (Fin 2) (Fin 2) k} {ν : Fin r → k}

local notation "F" => RatFunc k
local notation "ι" => algebraMap k (RatFunc k)

/-- The point of the frame belonging to the binary vector `u`: `Sᵀu / (Sᵀu)₀`. -/
def framePt (S : Matrix (Fin 3) (Fin 3) k) (u : Fin 3 → Fin 2) : Fin 3 → F := fun i =>
  ι (∑ a, ((u a).val : k) * S a i) / ι (∑ a, ((u a).val : k) * S a 0)

open Classical in
/-- **On `Y`, `a` takes only the values `framePt S u`, `u ≠ 0` binary.** -/
theorem pts_subset_frame (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M)
    (hs : Scaled M) :
    pts (aVec M) (Yset M) ⊆ (Finset.univ.erase 0).image (framePt S) := by
  intro p hp
  unfold pts at hp
  obtain ⟨t, ht, rfl⟩ := Finset.mem_image.1 hp
  obtain ⟨u, hu, hD, hai⟩ := E11Rahmen.a_on_Y_frame hF hm hs ht
  let v : Fin 3 → Fin 2 := fun a => if u a = 0 then 0 else 1
  have hcast (a : Fin 3) : (((v a).val : ℕ) : k) = u a := by
    simp only [v]
    rcases E11Rahmen.idem01 (hu a) with h | h
    · simp [h]
    · simp [h]
  refine Finset.mem_image.2 ⟨v, ?_, ?_⟩
  · refine Finset.mem_erase.2 ⟨fun h0 => hD ?_, Finset.mem_univ _⟩
    refine Finset.sum_eq_zero fun a _ => ?_
    rw [← hcast a, h0]
    simp
  · funext i
    simp only [framePt, hcast]
    exact (hai i).symm

/-- **At most seven points on `Y`** in the frame `BinaryFrame`. -/
theorem card_pts_frame (hF : E11Rahmen.IsFrame alg c S T ν) (hm : Slope.Moves alg M)
    (hs : Scaled M) :
    (pts (aVec M) (Yset M)).card ≤ 7 := by
  classical
  refine (Finset.card_le_card (pts_subset_frame hF hm hs)).trans
    (Finset.card_image_le.trans ?_)
  rw [Finset.card_erase_of_mem (Finset.mem_univ _), Finset.card_univ]
  simp

end Frame

/-! ## The point count in the two cases of E₁₁ -/

section E11

variable {k : Type u} [Field k] {alg : BilinearAlgorithm k 3 2 11 54}
  {M : BilinearAlgorithm (RatFunc k) 3 2 11 54}

local notation "F" => RatFunc k
local notation "Hᴱ" => Hsp (aVec M) (Jspace M)
local notation "HP₁ᴱ" => mulP1 (aVec M) (Hsp (aVec M) (Jspace M))
local notation "HP₂ᴱ" => mulP1 (aVec M) (mulP1 (aVec M) (Hsp (aVec M) (Jspace M)))
local notation "Pᴱ" => pts (aVec M) (Yset M)
local notation "Dᴱ" => Dloc (aVec M) (Yset M) (Hsp (aVec M) (Jspace M))
local notation "λᴱ" => lam (aVec M) (Hsp (aVec M) (Jspace M))

/-- **Step 1 in the E₁₁ frame:** `L − u ≤ dim (HP₂)_Y ≤ Σ_P dim H_{Y_P}`. -/
theorem sum_local_ge (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) :
    finrank F HP₂ᴱ ≤ (∑ c ∈ Pᴱ, Dᴱ c) + Slope.Brent.uDim M :=
  (E11Crossy.finrank_HP2_Y_ge hm hs hP).trans
    (Nat.add_le_add_right (finrank_HP2_Y_le_sum _ _) _)

/-- Local losses in the E₁₁ frame: `dim H_{Y_P} + λ_P ≤ 4`. -/
theorem local_loss_e11 (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) (c : Fin 3 → F) :
    (Dᴱ c) + (λᴱ c) ≤ 4 := by
  obtain ⟨-, -, -, -, -, -, -, -, -, dH, -, -, -⟩ := E11Bridge.e11_data hm hs hP
  have := local_loss (a := aVec M) (val_eq_of_mem_Yc (Y := Yset M) (c := c)) Hᴱ
  unfold Dloc lam
  omega

/-- Summed local losses: `Σ_P (dim H_{Y_P} + λ_P) ≤ 4 · #P`. -/
theorem sum_loss_e11 (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) :
    (∑ c ∈ Pᴱ, Dᴱ c) + (∑ c ∈ Pᴱ, λᴱ c) ≤ 4 * Pᴱ.card := by
  rw [← Finset.sum_add_distrib, mul_comm, ← smul_eq_mul, ← Finset.sum_const]
  exact Finset.sum_le_sum fun c _ => local_loss_e11 hm hs hP c

/-- `dim Tsp = 12 − k` on `H`. -/
theorem finrank_Tsp_e11 (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) :
    finrank F (Tsp (aVec M) Hᴱ) + finrank F HP₁ᴱ = 12 := by
  obtain ⟨-, -, -, -, -, -, -, -, -, dH, -, -, -⟩ := E11Bridge.e11_data hm hs hP
  have hc := MovingFrame.finrank_Tsp (K := F) (a := aVec M) (J := Hᴱ)
  rw [dH] at hc
  omega

/-- **The point count in the case `(k, L, u) = (10, 18, 2)`** for `BinaryFrame`: at most seven
points, `16 ≤ Σ_P dim H_{Y_P}`, `Σ_P λ_P ≤ 12`, two independent linear relations, and no three
points in general position at which `H → H_{Y_P}` is injective. -/
theorem k10_seven (hb : Slope.Binary.BinaryFrame alg) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 10) (hL : finrank F HP₂ᴱ = 18) (hu : Slope.Brent.uDim M = 2) :
    Pᴱ.card ≤ 7 ∧ 16 ≤ (∑ c ∈ Pᴱ, Dᴱ c) ∧ (∑ c ∈ Pᴱ, λᴱ c) ≤ 12 ∧
      finrank F (Tsp (aVec M) Hᴱ) = 2 ∧
      ∀ C : Matrix (Fin 3) (Fin 3) F, C.det ≠ 0 →
        ¬ ∀ j, Hᴱ ⊓ LinearMap.ker (onSet (Yc (aVec M) (Yset M) (C j))) = ⊥ := by
  obtain ⟨c, S, T, ν, hF⟩ := (E11Rahmen.binaryFrame_iff).1 hb
  have h7 := card_pts_frame hF hm hs
  have hge := sum_local_ge hm hs hP
  have hl := sum_loss_e11 hm hs hP
  have hT := finrank_Tsp_e11 hm hs hP
  rw [hL, hu] at hge
  rw [hk] at hT
  refine ⟨h7, by omega, by omega, by omega, fun C hC hinj => ?_⟩
  have h0 := Tsp_eq_bot_of_inj3 (a := aVec M) (Yset M) Hᴱ C hC hinj
  rw [h0, finrank_bot] at hT
  omega

/-- **The point count in the case `(k, L) = (11, 21)`** for `BinaryFrame`: at most seven points,
`19 ≤ Σ_P dim H_{Y_P}`, `Σ_P λ_P ≤ 9`, one linear relation. -/
theorem k11_seven (hb : Slope.Binary.BinaryFrame alg) (hm : Slope.Moves alg M) (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11)
    (hk : finrank F HP₁ᴱ = 11) (hL : finrank F HP₂ᴱ = 21) :
    Pᴱ.card ≤ 7 ∧ 19 ≤ (∑ c ∈ Pᴱ, Dᴱ c) ∧ (∑ c ∈ Pᴱ, λᴱ c) ≤ 9 ∧
      finrank F (Tsp (aVec M) Hᴱ) = 1 := by
  obtain ⟨c, S, T, ν, hF⟩ := (E11Rahmen.binaryFrame_iff).1 hb
  have h7 := card_pts_frame hF hm hs
  have hge := sum_local_ge hm hs hP
  have hl := sum_loss_e11 hm hs hP
  have hT := finrank_Tsp_e11 hm hs hP
  have hu := E11Kubik.u_le_two hs hP
  rw [hL] at hge
  rw [hk] at hT
  refine ⟨h7, by omega, by omega, by omega⟩

end E11

/-! ## The data of `NoProfile11 (ZMod 2) profileE11` -/

section NoProfile

variable {alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 11 54}
  {M : BilinearAlgorithm (RatFunc (RatFunc (ZMod 2))) 3 2 11 54}

local notation "F₂" => RatFunc (RatFunc (ZMod 2))

/-- The two cases of `NoProfile11 (ZMod 2) profileE11`, each with its point count. -/
theorem noProfile_seven (hb : Slope.Binary.BinaryFrame alg) (hm : Slope.Moves alg M)
    (hs : Scaled M)
    (hP : (Slope.v M, Slope.g M, Slope.d M, Slope.e M, Slope.hStar M, Slope.n M, Slope.s M) =
      Slope.Binary.profileE11) :
    (pts (aVec M) (Yset M)).card ≤ 7 ∧
    ((finrank F₂ (mulP1 (aVec M) (Hsp (aVec M) (Jspace M))) = 11 ∧
        19 ≤ ∑ c ∈ pts (aVec M) (Yset M),
          finrank F₂ ((Hsp (aVec M) (Jspace M)).map (onSet (Yc (aVec M) (Yset M) c)))) ∨
      (finrank F₂ (mulP1 (aVec M) (Hsp (aVec M) (Jspace M))) = 10 ∧
        16 ≤ ∑ c ∈ pts (aVec M) (Yset M),
          finrank F₂ ((Hsp (aVec M) (Jspace M)).map (onSet (Yc (aVec M) (Yset M) c))))) := by
  obtain ⟨c, S, T, ν, hF⟩ := (E11Rahmen.binaryFrame_iff).1 hb
  refine ⟨card_pts_frame hF hm hs, ?_⟩
  rcases E11Rahmen.e11_cases_noProfile hb hm hs hP with ⟨hk, hL⟩ | ⟨hk, hL, hu⟩
  · exact Or.inl ⟨hk, (k11_seven hb hm hs hP hk hL).2.1⟩
  · exact Or.inr ⟨hk, (k10_seven hb hm hs hP hk hL hu).2.1⟩

end NoProfile

end YangBounds.E11Sieben
