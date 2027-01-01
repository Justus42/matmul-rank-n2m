import Std
namespace H6Scalar
-- Semantic finite rules, not a precomputed list of rejected branches.
structure Card where
  eta : Nat
  lam : Nat
  rows : List (List Nat)
  pts : List Nat
  f : List (List (List Nat))
  mu : List (List Nat)
  bs : List (List (List (List Nat)))
  ec : List (List Nat)
  extra : List Nat
  js : List Nat
  sig : List Int

def proj (eta : Nat) (r : List Nat) : Nat :=
  ((List.range 5).filter (fun i => eta.testBit i)).foldl
    (fun x i => x ^^^ r[i]!) 0
def words (c : Card) : List Nat := c.rows.map (proj c.eta)
def repr (l x : Nat) : Bool :=
  x == 0 || x == 1 || x == l || x == (l ^^^ 1)
def interpret (l x : Nat) (s : Bool) : Bool :=
  if x == 0 then false else if x == 1 then true else if x == l then s else !s
def table (c : Card) (s : Bool) : List Bool :=
  (words c).map (fun x => interpret c.lam x s)
def values (c : Card) (ev : Nat → Bool) : List Bool := (words c).map ev

def bit (v : List Bool) (i : Nat) : Bool := v[i]?.getD false
def code (v : List Bool) (l : List Nat) : Nat :=
  (l.zipIdx).foldl (fun x (i,j) => if bit v i then x ||| (1 <<< j) else x) 0
def count (m : Nat) : Nat := ((List.range 3).filter (fun i => m.testBit i)).length

def spanCard (rs : List Nat) : Nat :=
  (rs.foldl (fun xs a => if xs.contains a then xs else xs ++ xs.map (fun x => x ^^^ a)) [0]).length

def modPoint (v p : Nat) : Nat :=
  if v.testBit (if p.testBit 2 then 2 else if p.testBit 1 then 1 else 0)
  then v ^^^ p else v

def tensor (p q : Nat) : Nat :=
  (List.range 3).foldl (fun x i => if p.testBit i then x ||| (q <<< (3*i)) else x) 0

def emask (e i : Nat) : Nat := (e >>> (3*i)) &&& 7

def point (c : Card) (i : Nat) : Nat := c.pts[i]!
def frames (_c : Card) (e : Nat) : List (Nat × Nat × Nat) :=
  ((List.range 3).flatMap fun i => (List.range 3).filterMap fun j =>
    if i != j && (emask e 0).testBit i && (emask e 1).testBit j &&
        (emask e 2).testBit (3-i-j)
    then some (i,j,3-i-j) else none)

def slot (a : Nat × Nat × Nat) (c : Nat) : Nat :=
  if c==0 then a.1 else if c==1 then a.2.1 else a.2.2
def other (a : Nat × Nat × Nat) (c : Nat) : Nat :=
  if c==1 then a.1 else a.2.1

def forced (c : Card) (v : List Bool) (e : Nat) : Bool :=
  (List.range 3).all fun k => (List.range 3).all fun i =>
    !(c.f[k]![i]!.any (bit v) || bit v c.mu[k]![i]!) || (emask e k).testBit i

def emptySlots (c : Card) (v : List Bool) (e k : Nat) : Nat :=
  (List.range 3).foldl (fun s i =>
    if (emask e k).testBit i && !(bit v c.mu[k]![i]!) then s ||| (1 <<< i) else s) 0

def cols (c : Card) (v : List Bool) (e k : Nat) : List Nat :=
  let mask := emptySlots c v e k
  let act := (c.bs[k]!.zipIdx).map fun (col,j) =>
    (List.range 3).foldl (fun z i =>
      if mask.testBit i then z ||| (modPoint (code v col[i]!) (point c i) <<< (3*i))
      else z) (if c.js[k]! != 0 then c.extra[j]! <<< 9 else 0)
  let inactive := (frames c e).map fun a =>
    let i := slot a k
    if mask.testBit i then modPoint (point c (other a k)) (point c i) <<< (3*i) else 0
  act ++ inactive

def need (c : Card) (v : List Bool) (e k : Nat) : Nat :=
  (Int.ofNat (2*count (emptySlots c v e k) + c.js[k]!) - c.sig[k]!).toNat

def fullcols (c : Card) (v : List Bool) (e : Nat) : List Nat :=
  let pure := ((List.range 3).filter fun i => ((emask e 0) ||| (emask e 1) ||| (emask e 2)).testBit i).map
    fun i => tensor (point c i) (point c i)
  let cross := (frames c e).map fun a => tensor (point c a.2.1) (point c a.1)
  pure ++ cross ++ c.ec.map (code v)

def feasible (c : Card) (v : List Bool) (e : Nat) : Bool :=
  forced c v e &&
  (List.range 3).all (fun k => spanCard (cols c v e k) ≥ 2^need c v e k) &&
  spanCard (fullcols c v e) ≥ 64

def check (c : Card) : Bool :=
  (words c).all (repr c.lam) &&
  [false,true].all (fun s => (List.range 512).all (fun e => !(feasible c (table c s) e)))

def IsEvaluation (ev : Nat → Bool) : Prop :=
  ev 0 = false ∧ ev 1 = true ∧ ∀ x y, ev (x ^^^ y) = (ev x ^^ ev y)

theorem interpret_correct (l x : Nat) (ev : Nat → Bool)
    (h : IsEvaluation ev) (hr : repr l x = true) :
    interpret l x (ev l) = ev x := by
  unfold repr at hr
  simp only [Bool.or_eq_true, beq_iff_eq] at hr
  unfold interpret
  split <;> rename_i h0
  · have hx : x = 0 := by simpa using h0
    simpa [hx] using h.1.symm
  split <;> rename_i h1
  · have hx : x = 1 := by simpa using h1
    simpa [hx] using h.2.1.symm
  split <;> rename_i hl
  · have hx : x = l := by simpa using hl
    simp [hx]
  have hx : x = (l ^^^ 1) := by
    rcases hr with ((h|h)|h)|h
    · simp [h] at h0
    · simp [h] at h1
    · simp [h] at hl
    · exact h
  rw [hx,h.2.2, h.2.1]
  cases ev l <;> rfl

theorem table_correct (c : Card) (ev : Nat → Bool) (h : IsEvaluation ev)
    (hr : (words c).all (repr c.lam) = true) :
    table c (ev c.lam) = values c ev := by
  unfold table values
  apply List.map_congr_left
  intro x hx
  exact interpret_correct _ _ _ h (List.all_eq_true.mp hr x hx)

theorem sound (c : Card) (hc : check c = true)
    (ev : Nat → Bool) (he : IsEvaluation ev) (e : Nat) (hn : e < 512) :
    feasible c (values c ev) e = false := by
  unfold check at hc
  have hh : (words c).all (repr c.lam) = true ∧ [false,true].all (fun s => (List.range 512).all (fun e => !(feasible c (table c s) e))) = true := by simpa only [Bool.and_eq_true] using hc
  have ht := table_correct c ev he hh.1
  have hs : ev c.lam ∈ [false,true] := by cases ev c.lam <;> simp
  have hk := List.all_eq_true.mp hh.2 _ hs
  have hx := List.all_eq_true.mp hk e (List.mem_range.mpr hn)
  rw [ht] at hx
  simpa using hx

end H6Scalar
