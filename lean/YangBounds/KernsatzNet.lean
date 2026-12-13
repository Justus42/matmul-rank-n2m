module

public import Mathlib.Data.Fintype.Prod
public import Mathlib.Data.Fintype.Sum
public import Mathlib.Data.Fintype.Powerset
public import Mathlib.LinearAlgebra.Matrix.Notation
public import Mathlib.Data.Fin.VecNotation

@[expose] public section

/-!
# The nine-line net, atoms and paired systems (Fable's §5.1)

Points are pairs `(colour, index)` with colours `0, 1, 2` for `A, B, C` and indices `0, 1, 2`
for `1, 2, 3`. Lines are pairs `(i, k)` (0-based) for `ℓ_{i+1,k+1}`; the line `(i, k)` contains
`A_i`, `B_{k-i}` and `C_k`. This is the net of `begleitchat-f40-f108-bau.py` with
`j ≡ k - i + 1 (mod 3)` in 1-based indices.

All statements in this file are finite and checked with `decide`.
-/

set_option maxRecDepth 100000

namespace MatMulRank.Kernsatz.Net

/-- Net points `(colour, index)`. -/
abbrev Pt := Fin 3 × Fin 3
/-- Net lines `(i, k)`. -/
abbrev Ln := Fin 3 × Fin 3

/-- The point of colour `c` on the line `τ`. -/
def netPt (τ : Ln) (c : Fin 3) : Pt := (c, ![τ.1, τ.2 - τ.1, τ.2] c)

/-- Incidence: `x` lies on `τ`. -/
def On (x : Pt) (τ : Ln) : Prop := netPt τ x.1 = x

instance : DecidableRel On := fun x τ => inferInstanceAs (Decidable (netPt τ x.1 = x))

/-- The three lines through a point, indexed by `Fin 3`. -/
def lineThrough (p : Pt) (r : Fin 3) : Ln :=
  ![(p.2, r), (r, r + p.2), (r, p.2)] p.1

theorem on_netPt (τ : Ln) (c : Fin 3) : On (netPt τ c) τ := by
  revert τ c; decide

theorem on_lineThrough (p : Pt) (r : Fin 3) : On p (lineThrough p r) := by
  revert p r; decide

theorem lineThrough_injective (p : Pt) : Function.Injective (lineThrough p) := by
  intro r r'
  revert p r r'; decide

theorem exists_lineThrough {p : Pt} {τ : Ln} (h : On p τ) : ∃ r, lineThrough p r = τ := by
  revert p τ; decide

/-- (N) Two distinct lines: a point of the first is not on the second. -/
theorem exists_on_not_on {τ τ' : Ln} (h : τ ≠ τ') : ∃ x, On x τ ∧ ¬ On x τ' := by
  revert τ τ'; decide

/-- Two distinct points: some line passes through the first and not through the second. -/
theorem exists_line_on_not_on {x y : Pt} (h : x ≠ y) : ∃ τ, On x τ ∧ ¬ On y τ := by
  revert x y; decide

theorem exists_not_on_pt (x : Pt) : ∃ τ, ¬ On x τ := by
  revert x; decide

theorem exists_not_on_ln (τ : Ln) : ∃ x, ¬ On x τ := by
  revert τ; decide

theorem netPt_injective (τ : Ln) : Function.Injective (netPt τ) := by
  intro c c'
  revert τ c c'; decide

theorem netPt_fst (τ : Ln) (c : Fin 3) : (netPt τ c).1 = c := rfl

/-- Two lines through `p` that share a further point are equal. -/
theorem eq_of_on_on {p q : Pt} {τ τ' : Ln} (hpq : p ≠ q) (h1 : On p τ) (h2 : On q τ)
    (h3 : On p τ') (h4 : On q τ') : τ = τ' := by
  revert p q τ τ'; decide

/-! ## Atoms -/

/-- An atom: a triangle `(a, b, c)` with points `A_a, B_b, C_c`, or a point atom `(x, s)`. -/
abbrev Atom := (Fin 3 × Fin 3 × Fin 3) ⊕ (Pt × Ln)

/-- The missing points (`Z_v`, resp. `x_v`). -/
def missing : Atom → Finset Pt
  | .inl (a, b, c) => {(0, a), (1, b), (2, c)}
  | .inr (x, _) => {x}

/-- Validity: a triangle is not a line, a point atom lies on its line. -/
def AtomValid : Atom → Prop
  | .inl (a, b, c) => ¬ (b = c - a)
  | .inr (x, s) => On x s

instance : DecidablePred AtomValid := fun α =>
  match α with
  | .inl (a, b, c) => inferInstanceAs (Decidable (¬ (b = c - a)))
  | .inr (x, s) => inferInstanceAs (Decidable (On x s))

/-- The atom is pure on `τ`: no missing point lies on `τ`. -/
def Pure (α : Atom) (τ : Ln) : Prop := ∀ c, netPt τ c ∉ missing α

instance (α : Atom) : DecidablePred (Pure α) := fun τ =>
  inferInstanceAs (Decidable (∀ c, netPt τ c ∉ missing α))

/-- All lines, as a list. -/
def allLn : List Ln := [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2), (2, 0), (2, 1), (2, 2)]

/-- The redirection line of colour `X` (if any). For a triangle: the line through its point of
colour `X` that contains no further point of the triangle. For a point atom `(x, s)`: `s`, in the
colour of `x`. -/
def redir : Atom → Fin 3 → Option Ln
  | .inl (a, b, c), X => allLn.find? fun τ =>
      decide (netPt τ X = ((X, ![a, b, c] X) : Pt) ∧
        ∀ c', c' ≠ X → netPt τ c' ∉ missing (.inl (a, b, c)))
  | .inr (x, s), X => if x.1 = X then some s else none

/-- The atom passes through `p` on `τ`: it is pure on `τ`, or redirected on `τ` around a point of
another colour. -/
def Runs (α : Atom) (p : Pt) (τ : Ln) : Prop :=
  On p τ ∧ (Pure α τ ∨ ∃ X, redir α X = some τ ∧ p.1 ≠ X)

instance (α : Atom) (p : Pt) : DecidablePred (Runs α p) := fun τ =>
  inferInstanceAs (Decidable (On p τ ∧ (Pure α τ ∨ ∃ X, redir α X = some τ ∧ p.1 ≠ X)))

/-- `Cov_v`: the points through which the atom passes on all three lines. -/
def cov (α : Atom) : Finset Pt :=
  Finset.univ.filter fun p => ∀ τ, On p τ → Runs α p τ

/-- The redirection point is missing, the other two points of the line are not. -/
theorem redir_missing {α : Atom} (hα : AtomValid α) {X : Fin 3} {τ : Ln}
    (h : redir α X = some τ) : netPt τ X ∈ missing α ∧ ∀ c, c ≠ X → netPt τ c ∉ missing α := by
  revert α X τ; decide

/-- Different colours have different redirection lines. -/
theorem redir_inj {α : Atom} (hα : AtomValid α) {X Y : Fin 3} {τ : Ln}
    (h1 : redir α X = some τ) (h2 : redir α Y = some τ) : X = Y := by
  revert α X Y τ; decide

/-- A triangle has a redirection line in every colour. -/
theorem redir_isSome_tri (abc : Fin 3 × Fin 3 × Fin 3) (hα : AtomValid (.inl abc)) (X : Fin 3) :
    (redir (.inl abc) X).isSome := by
  revert abc X; decide

/-- Every point outside the missing set lies on a pure line. -/
theorem exists_pure_through {α : Atom} (hα : AtomValid α) {p : Pt} (hp : p ∉ missing α) :
    ∃ τ, On p τ ∧ Pure α τ := by
  revert α p; decide

/-- A pure line avoids the missing set. -/
theorem not_missing_of_pure {α : Atom} {τ : Ln} (h : Pure α τ) {p : Pt} (hp : On p τ) :
    p ∉ missing α := by
  have := h p.1
  rwa [show netPt τ p.1 = p from hp] at this

/-- `|Cov_v| ≤ 4`. -/
theorem card_cov_le {α : Atom} (hα : AtomValid α) : (cov α).card ≤ 4 := by
  revert α; decide

/-- The peeling lemma for at most four points. -/
theorem peel (Sp : Finset Pt) (hne : Sp.Nonempty) (hc : Sp.card ≤ 4) :
    ∃ p ∈ Sp, ∃ τ, On p τ ∧ ∀ q ∈ Sp, On q τ → q = p := by
  revert Sp; decide

/-- Counts: a triangle has three pure lines and three missing points, a point atom six pure
lines and one missing point. -/
theorem card_pure_tri (abc : Fin 3 × Fin 3 × Fin 3) (hα : AtomValid (.inl abc)) :
    (Finset.univ.filter (Pure (.inl abc))).card = 3 := by
  revert abc; decide

theorem card_pure_pt (xs : Pt × Ln) (hα : AtomValid (.inr xs)) :
    (Finset.univ.filter (Pure (.inr xs))).card = 6 := by
  revert xs; decide

/-! ## Counts per atom -/

/-- The number of pure lines. -/
def pureCount (α : Atom) : ℕ := (Finset.univ.filter (Pure α)).card

/-- The number of redirections. -/
def redCount (α : Atom) : ℕ := (Finset.univ.filter fun X => (redir α X).isSome).card

/-- The number of net points outside the missing set. -/
def okCount (α : Atom) : ℕ := (Finset.univ.filter fun p => p ∉ missing α).card

/-- `1` for a triangle atom. -/
def triInd (α : Atom) : ℕ := if α.isLeft then 1 else 0

/-- `1` for a point atom. -/
def ptInd (α : Atom) : ℕ := if α.isRight then 1 else 0

theorem triInd_add_ptInd (α : Atom) : triInd α + ptInd α = 1 := by
  rcases α with _ | _ <;> rfl

/-- A triangle has `3 + 3` terms, a point atom `6 + 1`. -/
theorem pureCount_add_redCount {α : Atom} (hα : AtomValid α) :
    pureCount α + redCount α = 6 * triInd α + 7 * ptInd α := by
  revert α; decide

/-- The count behind `2D ≤ 2ℓ + 3e`. -/
theorem two_okCount_le {α : Atom} (hα : AtomValid α) :
    2 * okCount α ≤ 2 * pureCount α + redCount α + 3 := by
  revert α; decide

theorem exists_pure {α : Atom} (hα : AtomValid α) : ∃ τ, Pure α τ := by
  revert α; decide

end MatMulRank.Kernsatz.Net
