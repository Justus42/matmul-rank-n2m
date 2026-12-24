module

public import Mathlib.Data.Fin.VecNotation
public import Mathlib.Data.Fintype.Fin
public import Mathlib.Data.Fintype.Basic
public import Mathlib.Tactic.FinCases
public import Mathlib.Tactic.IntervalCases

@[expose] public section

/-! # Defect arithmetic and the Singleton bound, with a register for `11 ≤ m ≤ 15`

Außerhalb der Stufen, ungeprüft, kein Status.

Order: `erkundung/lean-machbarkeit/auftrag-opus-lean-f2-arith.md` (Auftrag L-C of
`erkundung/lean-machbarkeit/opus-f2-lean-plan-zwei.md`, §6, package J1′).

Prose sources: `erkundung/moonshots/claude/opus-sechzehner-schlupf.md`, §5 (Astra's count, Lemma P,
P2) and §6 (local kernels, Singleton, table P3, program `opus-sechzehner-schlupf/tafel.py`);
`erkundung/char2-allgemein/lean/paket-m11-rest/M11Rest.lean` (`defect_arith`, fixed at `m = 11`).

Everything here is arithmetic over `ℕ`. No algorithm occurs in any statement. The numbers mean,
for a tight binary algorithm of length `5m − 1` and a colour `c`:
`r_c = dim S_c`, `w_c = dim W_c`, `e_c` the defect dimension, `b` the dimension of the relation
space `Λ`, `l = dim X − dim X′`. The semantic side (that a tight algorithm gives numbers with these
properties) is not part of this file.

**Colour condition** (`colour_ok`): `m + 1 + r ≤ 3 w` (Astra's count, `card_add_finrank_S_le` at
`m = 11`) and `3 e + 2 w ≤ 2 r` (`three_mul_add_le`, `M11Defect.lean`).

**Defect register** (`defect_register`): under `colour_ok` for every colour, `Σ r_c ≤ 2m − 1` and
`Σ e_c ≥ 1`, the profile is one of the explicit list `defectList m`, up to colour permutation.

**Singleton register** (`singleton_register_l`, `singleton_register`): adding
`b + 2 ≤ m + 1 − r_c − e_c` for every colour (Singleton, `δ_c = m + 1 − r_c − e_c`),
`2m + 1 ≤ b + l + Σ r_c + Σ e_c` (lower bound through the summation kernel), `b ≥ 1` and
`Σ r_c + 3 l ≤ 2m − 1`, one has `l = 0` and the profile with `b` is in `p3List m`.

Both registers are exact (`defectList_exact`, `p3List_exact`): every entry is attained.

**Method.** Generic in `m`: the bounds `(m + 2) / 2 ≤ r_c ≤ 2m − 1 − 2 ((m + 2) / 2)`
(`colour_r_lower`, `colour_r_upper`) put every colour into the finite list `opts m`
(`mem_opts`). A finite statement over `opts m` (`CheckDefect m`) and one over `defectList m`
(`CheckSingleton m`) then give the registers (`defect_register_of_check`,
`singleton_register_of_check`). Per `m` the finite statements are proved by `decide +kernel`;
`opts 15` has 19 entries, so one check has at most `19³ = 6859` triples. -/

namespace F2DefectArith

/-! ## Definitions -/

/-- The colour condition at width `m` for `(r_c, w_c, e_c)`: Astra's count and the local
defect bound `3 e_c + 2 w_c ≤ 2 r_c`. -/
def colour_ok (m r w e : ℕ) : Prop := m + 1 + r ≤ 3 * w ∧ 3 * e + 2 * w ≤ 2 * r

instance (m r w e : ℕ) : Decidable (colour_ok m r w e) := by
  unfold colour_ok; infer_instance

/-- The colour triple `(r_c, w_c, e_c)`. -/
def triple (r w e : Fin 3 → ℕ) (c : Fin 3) : ℕ × ℕ × ℕ := (r c, w c, e c)

/-- Sum of the `r`-entries of a list of colour triples. -/
def sumR (x : List (ℕ × ℕ × ℕ)) : ℕ := (x.map fun y => y.1).sum

/-- Sum of the `e`-entries of a list of colour triples. -/
def sumE (x : List (ℕ × ℕ × ℕ)) : ℕ := (x.map fun y => y.2.2).sum

/-- **Defect register.** For `11 ≤ m ≤ 15`, all profiles `(r_c, w_c, e_c)_c` with `colour_ok`,
`Σ r_c ≤ 2m − 1` and `Σ e_c ≥ 1`, up to colour permutation. Normal form: defect colours first,
then by decreasing `r`, then by decreasing `w`. -/
def defectList : ℕ → List (List (ℕ × ℕ × ℕ))
  | 11 => [[(9, 7, 1), (6, 6, 0), (6, 6, 0)]]
  | 12 => []
  | 13 => [[(11, 9, 1), (7, 7, 0), (7, 7, 0)],
           [(10, 8, 1), (8, 8, 0), (7, 7, 0)],
           [(10, 8, 1), (7, 7, 0), (7, 7, 0)]]
  | 14 => [[(11, 9, 1), (8, 8, 0), (8, 8, 0)]]
  | 15 => [[(13, 11, 1), (8, 8, 0), (8, 8, 0)],
           [(13, 10, 2), (8, 8, 0), (8, 8, 0)],
           [(13, 10, 1), (8, 8, 0), (8, 8, 0)],
           [(12, 10, 1), (9, 9, 0), (8, 8, 0)],
           [(12, 10, 1), (8, 8, 0), (8, 8, 0)],
           [(11, 9, 1), (10, 10, 0), (8, 8, 0)],
           [(11, 9, 1), (10, 9, 0), (8, 8, 0)],
           [(11, 9, 1), (9, 9, 0), (9, 9, 0)],
           [(11, 9, 1), (9, 9, 0), (8, 8, 0)],
           [(11, 9, 1), (8, 8, 0), (8, 8, 0)]]
  | _ => []

/-- **Singleton register.** For `11 ≤ m ≤ 15`, all pairs (profile, `b`) that pass the
Singleton bound and the lower bound for `b`, with `b ≥ 1`. The profiles are those of
`defectList m`. -/
def p3List : ℕ → List (List (ℕ × ℕ × ℕ) × ℕ)
  | 13 => [([(10, 8, 1), (8, 8, 0), (7, 7, 0)], 1)]
  | 14 => [([(11, 9, 1), (8, 8, 0), (8, 8, 0)], 1)]
  | 15 => [([(12, 10, 1), (9, 9, 0), (8, 8, 0)], 1),
           ([(11, 9, 1), (10, 10, 0), (8, 8, 0)], 1),
           ([(11, 9, 1), (10, 10, 0), (8, 8, 0)], 2),
           ([(11, 9, 1), (10, 9, 0), (8, 8, 0)], 1),
           ([(11, 9, 1), (10, 9, 0), (8, 8, 0)], 2),
           ([(11, 9, 1), (9, 9, 0), (9, 9, 0)], 1),
           ([(11, 9, 1), (9, 9, 0), (9, 9, 0)], 2),
           ([(11, 9, 1), (9, 9, 0), (8, 8, 0)], 2)]
  | _ => []

/-! ## Generic arithmetic -/

theorem colour_ok_iff {m r w e : ℕ} :
    colour_ok m r w e ↔ m + 1 + r ≤ 3 * w ∧ 3 * e + 2 * w ≤ 2 * r := Iff.rfl

/-- Per colour: `2m + 2 + 9 e ≤ 4 r`. -/
theorem colour_lower {m r w e : ℕ} (h : colour_ok m r w e) : 2 * m + 2 + 9 * e ≤ 4 * r := by
  obtain ⟨h1, h2⟩ := h; omega

/-- Per colour: `w ≤ r` and `e ≤ r`. -/
theorem colour_w_e_le {m r w e : ℕ} (h : colour_ok m r w e) : w ≤ r ∧ e ≤ r := by
  obtain ⟨h1, h2⟩ := h; omega

/-- The lower bound for `r_c` used for the enumeration. -/
def rlo (m : ℕ) : ℕ := (m + 2) / 2

/-- The upper bound for `r_c` under `Σ r_c ≤ 2m − 1`. -/
def rhi (m : ℕ) : ℕ := 2 * m - 1 - 2 * rlo m

theorem colour_r_lower {m r w e : ℕ} (h : colour_ok m r w e) : rlo m ≤ r := by
  obtain ⟨h1, h2⟩ := h; unfold rlo; omega

/-- **Generic `e_tot` bound**: `9 Σ e_c + 10 ≤ 2m`. -/
theorem etot_bound {m : ℕ} {r w e : Fin 3 → ℕ} (hc : ∀ c, colour_ok m (r c) (w c) (e c))
    (hs : r 0 + r 1 + r 2 ≤ 2 * m - 1) : 9 * (e 0 + e 1 + e 2) + 10 ≤ 2 * m := by
  have := colour_lower (hc 0); have := colour_lower (hc 1); have := colour_lower (hc 2)
  omega

theorem colour_r_upper {m : ℕ} {r w e : Fin 3 → ℕ} (hc : ∀ c, colour_ok m (r c) (w c) (e c))
    (hs : r 0 + r 1 + r 2 ≤ 2 * m - 1) (c : Fin 3) : r c ≤ rhi m := by
  have := colour_r_lower (hc 0); have := colour_r_lower (hc 1); have := colour_r_lower (hc 2)
  unfold rhi
  fin_cases c <;> simp <;> omega

/-! ## Enumeration -/

/-- All colour triples with `colour_ok` and `rlo m ≤ r ≤ rhi m`. -/
def opts (m : ℕ) : List (ℕ × ℕ × ℕ) :=
  ((List.range (rhi m + 1)).filter fun r => decide (rlo m ≤ r)).flatMap fun r =>
    (List.range (r + 1)).flatMap fun w =>
      ((List.range (r + 1)).filter fun e => decide (colour_ok m r w e)).map fun e => (r, w, e)

theorem mem_opts {m r w e : ℕ} (h : colour_ok m r w e) (hr : r ≤ rhi m) : (r, w, e) ∈ opts m := by
  have hlo := colour_r_lower h
  have hwe := colour_w_e_le h
  simp only [opts, List.mem_flatMap, List.mem_filter, List.mem_range, List.mem_map,
    decide_eq_true_eq]
  exact ⟨r, ⟨by omega, hlo⟩, w, by omega, e, ⟨by omega, h⟩, rfl⟩

/-- A sum over three distinct colours is the sum over all colours. -/
theorem sum_perm {f : Fin 3 → ℕ} {i j k : Fin 3} (hij : i ≠ j) (hik : i ≠ k) (hjk : j ≠ k) :
    f i + f j + f k = f 0 + f 1 + f 2 := by
  fin_cases i <;> fin_cases j <;> fin_cases k <;> simp_all <;> omega

/-- Some ordering of the three colour triples `a, b, c` is an entry of `defectList m`. -/
def DefectHit (m : ℕ) (a b c : ℕ × ℕ × ℕ) : Prop :=
  ∃ i j k : Fin 3, i ≠ j ∧ i ≠ k ∧ j ≠ k ∧ [![a, b, c] i, ![a, b, c] j, ![a, b, c] k] ∈
    defectList m

instance (m : ℕ) (a b c : ℕ × ℕ × ℕ) : Decidable (DefectHit m a b c) := by
  unfold DefectHit; infer_instance

/-- The finite statement behind the defect register at width `m`. -/
def CheckDefect (m : ℕ) : Prop :=
  ∀ a ∈ opts m, ∀ b ∈ opts m, ∀ c ∈ opts m,
    a.1 + b.1 + c.1 ≤ 2 * m - 1 → 1 ≤ a.2.2 + b.2.2 + c.2.2 → DefectHit m a b c

instance (m : ℕ) : Decidable (CheckDefect m) := by unfold CheckDefect; infer_instance

/-- The Singleton case for one profile `x`, one `b` and one `l`. -/
def SingletonCase (m : ℕ) (x : List (ℕ × ℕ × ℕ)) (b l : ℕ) : Prop :=
  sumR x + 3 * l ≤ 2 * m - 1 → 2 * m + 1 ≤ b + l + sumR x + sumE x →
    (∀ y ∈ x, b + 2 ≤ m + 1 - y.1 - y.2.2) → 1 ≤ b → l = 0 ∧ (x, b) ∈ p3List m

instance (m : ℕ) (x : List (ℕ × ℕ × ℕ)) (b l : ℕ) : Decidable (SingletonCase m x b l) := by
  unfold SingletonCase; infer_instance

/-- The finite statement behind the Singleton register at width `m`. -/
def CheckSingleton (m : ℕ) : Prop :=
  ∀ x ∈ defectList m, ∀ b, b < m → ∀ l, l < 2 * m → SingletonCase m x b l

instance (m : ℕ) : Decidable (CheckSingleton m) := by unfold CheckSingleton; infer_instance

theorem vec_triple (r w e : Fin 3 → ℕ) :
    ![triple r w e 0, triple r w e 1, triple r w e 2] = triple r w e := by
  funext c; fin_cases c <;> rfl

/-- **Generic reduction** of the defect register to the finite check. -/
theorem defect_register_of_check {m : ℕ} (hchk : CheckDefect m) (r w e : Fin 3 → ℕ)
    (hc : ∀ c, colour_ok m (r c) (w c) (e c)) (hs : r 0 + r 1 + r 2 ≤ 2 * m - 1)
    (he : 1 ≤ e 0 + e 1 + e 2) :
    ∃ i j k : Fin 3, i ≠ j ∧ i ≠ k ∧ j ≠ k ∧
      [triple r w e i, triple r w e j, triple r w e k] ∈ defectList m := by
  have hm : ∀ c, triple r w e c ∈ opts m := fun c =>
    mem_opts (hc c) (colour_r_upper hc hs c)
  have := hchk _ (hm 0) _ (hm 1) _ (hm 2) hs he
  unfold DefectHit at this
  rwa [vec_triple] at this

theorem sumR_triple {r w e : Fin 3 → ℕ} {i j k : Fin 3} (hij : i ≠ j) (hik : i ≠ k)
    (hjk : j ≠ k) : sumR [triple r w e i, triple r w e j, triple r w e k] = r 0 + r 1 + r 2 := by
  simp only [sumR, triple, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, add_zero]
  rw [← add_assoc]; exact sum_perm hij hik hjk

theorem sumE_triple {r w e : Fin 3 → ℕ} {i j k : Fin 3} (hij : i ≠ j) (hik : i ≠ k)
    (hjk : j ≠ k) : sumE [triple r w e i, triple r w e j, triple r w e k] = e 0 + e 1 + e 2 := by
  simp only [sumE, triple, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, add_zero]
  rw [← add_assoc]; exact sum_perm hij hik hjk

/-- **Generic reduction** of the Singleton register to the two finite checks. -/
theorem singleton_register_of_check {m : ℕ} (hchk : CheckDefect m) (hchk' : CheckSingleton m)
    (r w e : Fin 3 → ℕ) (b l : ℕ)
    (hc : ∀ c, colour_ok m (r c) (w c) (e c)) (hs : r 0 + r 1 + r 2 + 3 * l ≤ 2 * m - 1)
    (he : 1 ≤ e 0 + e 1 + e 2)
    (hb_up : ∀ c, b + 2 ≤ m + 1 - r c - e c)
    (hb_low : 2 * m + 1 ≤ b + l + (r 0 + r 1 + r 2) + (e 0 + e 1 + e 2)) (hb : 1 ≤ b) :
    l = 0 ∧ ∃ i j k : Fin 3, i ≠ j ∧ i ≠ k ∧ j ≠ k ∧
      ([triple r w e i, triple r w e j, triple r w e k], b) ∈ p3List m := by
  obtain ⟨i, j, k, hij, hik, hjk, hmem⟩ :=
    defect_register_of_check hchk r w e hc (by omega) he
  have hR := sumR_triple (r := r) (w := w) (e := e) hij hik hjk
  have hE := sumE_triple (r := r) (w := w) (e := e) hij hik hjk
  have hb0 := hb_up 0
  have hbm : b < m := by omega
  have hlm : l < 2 * m := by omega
  have hy : ∀ y ∈ [triple r w e i, triple r w e j, triple r w e k],
      b + 2 ≤ m + 1 - y.1 - y.2.2 := by
    intro y hy
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hy
    rcases hy with rfl | rfl | rfl <;> exact hb_up _
  obtain ⟨hl, hp⟩ := hchk' _ hmem b hbm l hlm (by omega) (by omega) hy hb
  exact ⟨hl, i, j, k, hij, hik, hjk, hp⟩

/-! ## The finite checks for `11 ≤ m ≤ 15` -/

theorem opts_length : (opts 11).length = 8 ∧ (opts 12).length = 5 ∧ (opts 13).length = 12 ∧
    (opts 14).length = 9 ∧ (opts 15).length = 19 := by decide +kernel

theorem checkDefect_eleven : CheckDefect 11 := by decide +kernel
theorem checkDefect_twelve : CheckDefect 12 := by decide +kernel
theorem checkDefect_thirteen : CheckDefect 13 := by decide +kernel
theorem checkDefect_fourteen : CheckDefect 14 := by decide +kernel
theorem checkDefect_fifteen : CheckDefect 15 := by decide +kernel

theorem checkSingleton_eleven : CheckSingleton 11 := by decide +kernel
theorem checkSingleton_twelve : CheckSingleton 12 := by decide +kernel
theorem checkSingleton_thirteen : CheckSingleton 13 := by decide +kernel
theorem checkSingleton_fourteen : CheckSingleton 14 := by decide +kernel
theorem checkSingleton_fifteen : CheckSingleton 15 := by decide +kernel

theorem checkDefect_of_range {m : ℕ} (hm : 11 ≤ m ∧ m ≤ 15) : CheckDefect m := by
  obtain ⟨h1, h2⟩ := hm
  interval_cases m
  · exact checkDefect_eleven
  · exact checkDefect_twelve
  · exact checkDefect_thirteen
  · exact checkDefect_fourteen
  · exact checkDefect_fifteen

theorem checkSingleton_of_range {m : ℕ} (hm : 11 ≤ m ∧ m ≤ 15) : CheckSingleton m := by
  obtain ⟨h1, h2⟩ := hm
  interval_cases m
  · exact checkSingleton_eleven
  · exact checkSingleton_twelve
  · exact checkSingleton_thirteen
  · exact checkSingleton_fourteen
  · exact checkSingleton_fifteen

/-! ## Endsätze -/

/-- **Defect register** (Endsatz 2): for `11 ≤ m ≤ 15`, a profile with `colour_ok` in every
colour, `Σ r_c ≤ 2m − 1` and a defect is, up to colour permutation, in `defectList m`. -/
theorem defect_register (m : ℕ) (hm : 11 ≤ m ∧ m ≤ 15) (r w e : Fin 3 → ℕ)
    (hc : ∀ c, colour_ok m (r c) (w c) (e c)) (hs : r 0 + r 1 + r 2 ≤ 2 * m - 1)
    (he : 1 ≤ e 0 + e 1 + e 2) :
    ∃ i j k : Fin 3, i ≠ j ∧ i ≠ k ∧ j ≠ k ∧
      [triple r w e i, triple r w e j, triple r w e k] ∈ defectList m :=
  defect_register_of_check (checkDefect_of_range hm) r w e hc hs he

/-- **Singleton register with `l`**: for `11 ≤ m ≤ 15`, under the hypotheses of P3
(`opus-sechzehner-schlupf.md` §6, with `Σ r_c ≤ 2m − 1 − 3l`), one has `l = 0` and the profile
with `b` is, up to colour permutation, in `p3List m`. -/
theorem singleton_register_l (m : ℕ) (hm : 11 ≤ m ∧ m ≤ 15) (r w e : Fin 3 → ℕ) (b l : ℕ)
    (hc : ∀ c, colour_ok m (r c) (w c) (e c)) (hs : r 0 + r 1 + r 2 + 3 * l ≤ 2 * m - 1)
    (he : 1 ≤ e 0 + e 1 + e 2)
    (hb_up : ∀ c, b + 2 ≤ m + 1 - r c - e c)
    (hb_low : 2 * m + 1 ≤ b + l + (r 0 + r 1 + r 2) + (e 0 + e 1 + e 2)) (hb : 1 ≤ b) :
    l = 0 ∧ ∃ i j k : Fin 3, i ≠ j ∧ i ≠ k ∧ j ≠ k ∧
      ([triple r w e i, triple r w e j, triple r w e k], b) ∈ p3List m :=
  singleton_register_of_check (checkDefect_of_range hm) (checkSingleton_of_range hm)
    r w e b l hc hs he hb_up hb_low hb

/-- **Singleton register** (Endsatz 4, `l = 0`). -/
theorem singleton_register (m : ℕ) (hm : 11 ≤ m ∧ m ≤ 15) (r w e : Fin 3 → ℕ) (b : ℕ)
    (hc : ∀ c, colour_ok m (r c) (w c) (e c)) (hs : r 0 + r 1 + r 2 ≤ 2 * m - 1)
    (he : 1 ≤ e 0 + e 1 + e 2)
    (hb_up : ∀ c, b + 2 ≤ m + 1 - r c - e c)
    (hb_low : 2 * m + 1 ≤ b + (r 0 + r 1 + r 2) + (e 0 + e 1 + e 2)) (hb : 1 ≤ b) :
    ∃ i j k : Fin 3, i ≠ j ∧ i ≠ k ∧ j ≠ k ∧
      ([triple r w e i, triple r w e j, triple r w e k], b) ∈ p3List m :=
  (singleton_register_l m hm r w e b 0 hc (by omega) he hb_up (by omega) hb).2

/-! ## Exactness of the registers -/

/-- Every entry of `defectList m` is a profile with the hypotheses of `defect_register`. -/
def DefectExact (m : ℕ) : Prop :=
  ∀ x ∈ defectList m, x.length = 3 ∧ (∀ y ∈ x, colour_ok m y.1 y.2.1 y.2.2) ∧
    sumR x ≤ 2 * m - 1 ∧ 1 ≤ sumE x

instance (m : ℕ) : Decidable (DefectExact m) := by unfold DefectExact; infer_instance

/-- Every entry of `p3List m` is attained with `l = 0`. -/
def P3Exact (m : ℕ) : Prop :=
  ∀ p ∈ p3List m, p.1 ∈ defectList m ∧ 1 ≤ p.2 ∧
    2 * m + 1 ≤ p.2 + sumR p.1 + sumE p.1 ∧ ∀ y ∈ p.1, p.2 + 2 ≤ m + 1 - y.1 - y.2.2

instance (m : ℕ) : Decidable (P3Exact m) := by unfold P3Exact; infer_instance

theorem defectList_exact : DefectExact 11 ∧ DefectExact 12 ∧ DefectExact 13 ∧ DefectExact 14 ∧
    DefectExact 15 := by decide +kernel

theorem p3List_exact : P3Exact 11 ∧ P3Exact 12 ∧ P3Exact 13 ∧ P3Exact 14 ∧ P3Exact 15 := by
  decide +kernel

/-- Number of profiles in the Singleton register: none for `m ≤ 12`, one at 13, one at 14,
five at 15 (as in table P3). -/
theorem p3_profile_count : ((p3List 11).map Prod.fst).dedup.length = 0 ∧
    ((p3List 12).map Prod.fst).dedup.length = 0 ∧ ((p3List 13).map Prod.fst).dedup.length = 1 ∧
    ((p3List 14).map Prod.fst).dedup.length = 1 ∧ ((p3List 15).map Prod.fst).dedup.length = 5 := by
  decide +kernel

/-! ## Corollaries -/

/-- **`m = 12` is point-direct** (Endsatz 3), in the form of `defect_arith` (`M11Rest.lean`). -/
theorem defect_arith_twelve (r w e : Fin 3 → ℕ) (hA : ∀ c, 13 + r c ≤ 3 * w c)
    (hD : ∀ c, 3 * e c + 2 * w c ≤ 2 * r c) (hC : r 0 + r 1 + r 2 ≤ 23) : ∀ c, e c = 0 := by
  have := hA 0; have := hA 1; have := hA 2
  have := hD 0; have := hD 1; have := hD 2
  intro c
  fin_cases c <;> simp <;> omega

/-- **`e_tot ≤ 1` at `m = 13`** (Endsatz 3), in the form of `defect_arith`. -/
theorem e_tot_le_one_thirteen (r w e : Fin 3 → ℕ) (hA : ∀ c, 14 + r c ≤ 3 * w c)
    (hD : ∀ c, 3 * e c + 2 * w c ≤ 2 * r c) (hC : r 0 + r 1 + r 2 ≤ 25) :
    e 0 + e 1 + e 2 ≤ 1 := by
  have := hA 0; have := hA 1; have := hA 2
  have := hD 0; have := hD 1; have := hD 2
  omega

/-- The register at `m = 12` is empty: the same statement as `defect_arith_twelve`,
through `defect_register`. -/
theorem defect_twelve_via_register (r w e : Fin 3 → ℕ)
    (hc : ∀ c, colour_ok 12 (r c) (w c) (e c)) (hs : r 0 + r 1 + r 2 ≤ 23) :
    e 0 + e 1 + e 2 = 0 := by
  by_contra h
  obtain ⟨i, j, k, -, -, -, hmem⟩ := defect_register 12 (by omega) r w e hc hs (by omega)
  simp [defectList] at hmem

/-- At `m = 11` the Singleton register is empty: the exception `(9,7,1)(6,6)(6,6)` falls
(Fable's argument, `fable-beweisarchitektur.md` §4, as in Schlupf §6). -/
theorem singleton_eleven (r w e : Fin 3 → ℕ) (b : ℕ)
    (hc : ∀ c, colour_ok 11 (r c) (w c) (e c)) (hs : r 0 + r 1 + r 2 ≤ 21)
    (he : 1 ≤ e 0 + e 1 + e 2) (hb_up : ∀ c, b + 2 ≤ 12 - r c - e c)
    (hb_low : 23 ≤ b + (r 0 + r 1 + r 2) + (e 0 + e 1 + e 2)) (hb : 1 ≤ b) : False := by
  obtain ⟨i, j, k, -, -, -, hmem⟩ :=
    singleton_register 11 (by omega) r w e b hc hs he hb_up hb_low hb
  simp [p3List] at hmem

/-- At `m = 13` exactly the profile `(10,8,1)(8,8)(7,7)` with `b = 1` remains. -/
theorem singleton_thirteen (r w e : Fin 3 → ℕ) (b : ℕ)
    (hc : ∀ c, colour_ok 13 (r c) (w c) (e c)) (hs : r 0 + r 1 + r 2 ≤ 25)
    (he : 1 ≤ e 0 + e 1 + e 2) (hb_up : ∀ c, b + 2 ≤ 14 - r c - e c)
    (hb_low : 27 ≤ b + (r 0 + r 1 + r 2) + (e 0 + e 1 + e 2)) (hb : 1 ≤ b) :
    b = 1 ∧ ∃ i j k : Fin 3, i ≠ j ∧ i ≠ k ∧ j ≠ k ∧
      triple r w e i = (10, 8, 1) ∧ triple r w e j = (8, 8, 0) ∧ triple r w e k = (7, 7, 0) := by
  obtain ⟨i, j, k, hij, hik, hjk, hmem⟩ :=
    singleton_register 13 (by omega) r w e b hc hs he hb_up hb_low hb
  simp only [p3List, List.mem_singleton, Prod.mk.injEq, List.cons.injEq, and_true] at hmem
  obtain ⟨⟨h1, h2, h3⟩, hb1⟩ := hmem
  exact ⟨hb1, i, j, k, hij, hik, hjk, h1, h2, h3⟩

/-! ## Mutants (Endsatz 5) -/

/-- The register at `m = 11` contains the exception: a version of the defect arithmetic that
forces `e = 0` at `m = 11` is false. -/
theorem mutant_eleven_exception :
    ¬ ∀ r w e : Fin 3 → ℕ, (∀ c, colour_ok 11 (r c) (w c) (e c)) → r 0 + r 1 + r 2 ≤ 21 →
      ∀ c, e c = 0 := by
  intro h
  have := h ![9, 6, 6] ![7, 6, 6] ![1, 0, 0] (by decide) (by decide) 0
  simp at this

/-- Without `hs` the list at `m = 13` is larger: `(11,9,1)(8,8)(8,8)` satisfies `colour_ok`
and has a defect, but `Σ r_c = 27 > 25`, and it is not in `defectList 13`. -/
theorem mutant_without_hs :
    ∃ r w e : Fin 3 → ℕ, (∀ c, colour_ok 13 (r c) (w c) (e c)) ∧ 1 ≤ e 0 + e 1 + e 2 ∧
      25 < r 0 + r 1 + r 2 ∧
      ¬ ∃ i j k : Fin 3, i ≠ j ∧ i ≠ k ∧ j ≠ k ∧
        [triple r w e i, triple r w e j, triple r w e k] ∈ defectList 13 :=
  ⟨![11, 8, 8], ![9, 8, 8], ![1, 0, 0], by decide +kernel⟩

/-- Without the second inequality of `colour_ok` (`3 e + 2 w ≤ 2 r`), `e_tot = 2` is possible at
`m = 13` under Astra's count, `w ≤ r` and `Σ r_c ≤ 25`. -/
theorem mutant_without_second :
    ∃ r w e : Fin 3 → ℕ, (∀ c, 14 + r c ≤ 3 * w c ∧ w c ≤ r c) ∧ r 0 + r 1 + r 2 ≤ 25 ∧
      e 0 + e 1 + e 2 = 2 :=
  ⟨![7, 7, 7], ![7, 7, 7], ![2, 0, 0], by decide⟩

/-- Sharper mutant: replacing `3 e + 2 w ≤ 2 r` by Lemma P alone (`e ≥ 1 ⇒ r − w ≥ 2`, and
`w ≤ r`) also allows `e_tot = 2` at `m = 13`, with `(10,8,2)(7,7)(7,7)`. -/
theorem mutant_lemmaP_only :
    ∃ r w e : Fin 3 → ℕ,
      (∀ c, 14 + r c ≤ 3 * w c ∧ w c ≤ r c ∧ (1 ≤ e c → w c + 2 ≤ r c)) ∧
      r 0 + r 1 + r 2 ≤ 25 ∧ e 0 + e 1 + e 2 = 2 :=
  ⟨![10, 7, 7], ![8, 7, 7], ![2, 0, 0], by decide⟩

/-- Without the Singleton bound `hb_up`, the profile `(10,8,1)(7,7)(7,7)` with `b = 2` passes all
other hypotheses at `m = 13`, and it is not in `p3List 13`. -/
theorem mutant_without_singleton :
    ∃ (r w e : Fin 3 → ℕ) (b : ℕ), (∀ c, colour_ok 13 (r c) (w c) (e c)) ∧
      r 0 + r 1 + r 2 ≤ 25 ∧ 1 ≤ e 0 + e 1 + e 2 ∧
      27 ≤ b + (r 0 + r 1 + r 2) + (e 0 + e 1 + e 2) ∧ 1 ≤ b ∧
      ¬ (∀ c, b + 2 ≤ 14 - r c - e c) ∧
      ¬ ∃ i j k : Fin 3, i ≠ j ∧ i ≠ k ∧ j ≠ k ∧
        ([triple r w e i, triple r w e j, triple r w e k], b) ∈ p3List 13 :=
  ⟨![10, 7, 7], ![8, 7, 7], ![1, 0, 0], 2, by decide +kernel⟩

/-- At `m = 15` the defect arithmetic alone admits `e_c = 2`: the entry `(13,10,2)(8,8)(8,8)` of
`defectList 15`. The Singleton bound removes it (`δ_c = 1`). -/
theorem fifteen_two_defects :
    colour_ok 15 13 10 2 ∧ colour_ok 15 8 8 0 ∧ 13 + 8 + 8 ≤ 29 ∧ 15 + 1 - 13 - 2 < 3 := by
  decide

end F2DefectArith
