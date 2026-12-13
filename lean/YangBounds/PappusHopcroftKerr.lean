module

public import MatMulRank.Solution
public import YangBounds.PappusCheck
public import YangBounds.Upper3x2x9

public section

namespace MatMulRank.Pappus

variable {K : Type*} [Field K]

/-- Column subadditivity transferred to the challenge definition of rank. -/
theorem rank_add_columns (K : Type*) [Field K] (m n : ℕ) :
    tensorRank K 3 2 (m + n) ≤ tensorRank K 3 2 m + tensorRank K 3 2 n := by
  simp only [tensorRank_eq_yangBounds]
  exact YangBounds.tensorRank_le_add_columns K 3 2 m n

/- Base-five digits 0,1,2,3,4 encode 0,1,2,-2,-1, respectively.
The integer test has scale one, including in characteristic two. -/
private def intOps : Arithmetic Int where
  base := 5
  read x := if x ≤ 2 then (x : Int) else (x : Int) - 5
  add := Int.add
  mul := Int.mul
  test x b := x == (if b then 1 else 0)

private theorem int_sound : Sound intOps (Int.castRingHom K) (1 : K) where
  zero := map_zero (Int.castRingHom K)
  add := map_add (Int.castRingHom K)
  mul := map_mul (Int.castRingHom K)
  test x b hx := by
    have e : x = (if b then 1 else 0) := beq_iff_eq.mp hx
    rw [e]
    cases b <;> simp
  nz := one_ne_zero

/- First block of 3x2x6-r30-hk71.json (the block in Upper3x2x9 is private). -/
private def hk3 : List Term := [
  (5, 126, 151),
  (21, 1, 15646),
  (525, 625, 315125),
  (25, 630, 3755),
  (3125, 3125, 409375),
  (625, 25, 468775),
  (105, 2501, 520),
  (505, 750, 500),
  (101, 6, 5),
  (12625, 13230, 12500),
  (6150, 105, 312500),
  (3650, 730, 90625),
  (13134, 3625, 15625),
  (629, 3654, 100),
  (634, 3629, 62525)]

private theorem check_hk3 : check intOps 3 hk3 = true := by decide +kernel

/- s12_03_erzeuger.py with MM = 4 and fourth row (1,1,1). -/
private def hk4 : List Term := [
  (5, 626, 1563126),
  (21, 1, 1875146),
  (25, 3130, 1956255),
  (525, 3125, 1638150),
  (3125, 15650, 9781350),
  (13125, 25, 207109475),
  (651, 78250, 49140750),
  (13671, 78125, 1875025),
  (105, 12501, 393145),
  (505, 3750, 393125),
  (101, 6, 5),
  (12625, 65625, 62525),
  (2525, 105, 7812500),
  (12525, 3150, 7828225),
  (5729, 312525, 195390725),
  (520, 93750, 100),
  (104, 150, 49140625),
  (3250, 80625, 1562500),
  (650, 129, 78625),
  (671, 78126, 469250)]

private theorem check_hk4 : check intOps 4 hk4 = true := by decide +kernel

/- 3x2x5-r25-hk71.json. -/
private def hk5 : List Term := [
  (5, 3126, 6150394376),
  (21, 1, 9765646),
  (525, 15625, 39440650),
  (25, 15630, 48843755),
  (3125, 78150, 244218750),
  (13125, 25, 5176172375),
  (546, 390625, 1562525),
  (26, 390750, 25638281500),
  (3250, 1953125, 11718750),
  (650, 625, 12215235500),
  (105, 62501, 9778145),
  (505, 18750, 9778125),
  (101, 6, 5),
  (12625, 328125, 312525),
  (2525, 105, 195312500),
  (12525, 15650, 195390725),
  (3229, 1562525, 4883203725),
  (3645, 468750, 100),
  (729, 150, 1222265750),
  (12505, 8205750, 6111328125),
  (5646, 2625, 1562625),
  (3171, 393250, 6111719250),
  (13659, 1965625, 9765625),
  (654, 1966254, 24416018125),
  (659, 1965629, 6150391250)]

private theorem check_hk5 : check intOps 5 hk5 = true := by decide +kernel

private theorem hk_bound {m : ℕ} (ts : List Term) (hc : check intOps m ts = true) :
    tensorRank K 3 2 m ≤ ts.length := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.tensorRank_le (algorithm ts int_sound hc).toYangBounds

/-- Hopcroft–Kerr over any field, using widths three through five as base cases. -/
theorem hopcroft_kerr (K : Type*) [Field K] (m : ℕ) (hm : 3 ≤ m) :
    tensorRank K 3 2 m ≤ 5 * m := by
  induction m using Nat.strong_induction_on with
  | ind m ih =>
    have h3 : tensorRank K 3 2 3 ≤ 15 := hk_bound hk3 check_hk3
    rcases show m = 3 ∨ m = 4 ∨ m = 5 ∨ 6 ≤ m by omega with rfl | rfl | rfl | h
    · exact h3
    · exact hk_bound hk4 check_hk4
    · exact hk_bound hk5 check_hk5
    · have step := rank_add_columns K 3 (m - 3)
      rw [show 3 + (m - 3) = m by omega] at step
      have := ih (m - 3) (by omega) (by omega)
      omega

end MatMulRank.Pappus
