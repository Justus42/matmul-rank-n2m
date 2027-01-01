import Check
namespace H6Scalar
-- Mathematical span specification: all XOR subset sums, repetitions allowed.
def allSums : List Nat → List Nat
  | [] => [0]
  | a::xs => allSums xs ++ (allSums xs).map (fun x => x ^^^ a)

def Closed (xs : List Nat) : Prop :=
  ∀ x ∈ xs, ∀ y ∈ xs, x ^^^ y ∈ xs

def step (xs : List Nat) (a : Nat) : List Nat :=
  if xs.contains a then xs else xs ++ xs.map (fun x => x ^^^ a)

theorem xor_cancel {x y a : Nat} (h : x ^^^ a = y ^^^ a) : x = y := by
  have hh := congrArg (fun z => z ^^^ a) h
  simpa only [Nat.xor_assoc,Nat.xor_self,Nat.xor_zero] using hh

theorem mem_step {xs : List Nat} (hc : Closed xs) (a z : Nat) :
    z ∈ step xs a ↔ z ∈ xs ∨ ∃ x ∈ xs, x ^^^ a = z := by
  unfold step
  split <;> rename_i h
  · have ha : a ∈ xs := List.contains_iff_mem.mp h
    constructor
    · exact Or.inl
    · rintro (hz | ⟨x,hx,rfl⟩)
      · exact hz
      · exact hc x hx a ha
  · simp only [List.mem_append,List.mem_map]

theorem closed_step {xs : List Nat} (hc : Closed xs) (a : Nat) : Closed (step xs a) := by
  intro x hx y hy
  rw [mem_step hc] at hx hy ⊢
  rcases hx with hx | ⟨u,hu,rfl⟩
  · rcases hy with hy | ⟨v,hv,rfl⟩
    · exact Or.inl (hc x hx y hy)
    · exact Or.inr ⟨x ^^^ v,hc x hx v hv,(Nat.xor_assoc x v a)⟩
  · rcases hy with hy | ⟨v,hv,rfl⟩
    · refine Or.inr ⟨u ^^^ y, hc u hu y hy, ?_⟩
      rw [Nat.xor_assoc,Nat.xor_comm y a,← Nat.xor_assoc]
    · refine Or.inl ?_
      have e : (u ^^^ a) ^^^ (v ^^^ a) = u ^^^ v := by
        rw [Nat.xor_assoc, Nat.xor_comm v a, ← Nat.xor_assoc a a v, Nat.xor_self, Nat.zero_xor]
      rw [e]
      exact hc u hu v hv

theorem map_xor_nodup (a : Nat) {xs : List Nat} (hn : xs.Nodup) :
    (xs.map (fun x => x ^^^ a)).Nodup := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    rw [List.nodup_cons] at hn
    simp only [List.map_cons,List.nodup_cons,List.mem_map]
    refine ⟨?_,ih hn.2⟩
    rintro ⟨y,hy,h⟩
    exact hn.1 (xor_cancel h ▸ hy)

theorem nodup_step {xs : List Nat} (hc : Closed xs) (hn : xs.Nodup) (a : Nat) :
    (step xs a).Nodup := by
  unfold step
  split <;> rename_i h
  · exact hn
  · rw [List.nodup_append]
    refine ⟨hn,map_xor_nodup a hn,?_⟩
    intro x hx y hy he
    obtain ⟨z,hz,rfl⟩ := List.mem_map.mp hy
    subst x
    have hh := hc z hz (z ^^^ a) hx
    rw [← Nat.xor_assoc,Nat.xor_self,Nat.zero_xor] at hh
    exact h (List.contains_iff_mem.mpr hh)

theorem fold_closed (rs xs : List Nat) (hc : Closed xs) :
    Closed (rs.foldl step xs) := by
  induction rs generalizing xs with
  | nil => exact hc
  | cons a rs ih => exact ih _ (closed_step hc a)

theorem fold_nodup (rs xs : List Nat) (hc : Closed xs) (hn : xs.Nodup) :
    (rs.foldl step xs).Nodup := by
  induction rs generalizing xs with
  | nil => exact hn
  | cons a rs ih => exact ih _ (closed_step hc a) (nodup_step hc hn a)

theorem fold_mem (rs xs : List Nat) (hc : Closed xs) (z : Nat) :
    z ∈ rs.foldl step xs ↔ ∃ x ∈ xs, ∃ y ∈ allSums rs, x ^^^ y = z := by
  induction rs generalizing xs z with
  | nil => simp [allSums]
  | cons a rs ih =>
    simp only [List.foldl_cons, allSums]
    rw [ih _ (closed_step hc a)]
    constructor
    · rintro ⟨x,hx,y,hy,rfl⟩
      rcases (mem_step hc a x).mp hx with hx | ⟨w,hw,rfl⟩
      · exact ⟨x,hx,y,List.mem_append_left _ hy,rfl⟩
      · refine ⟨w,hw,y ^^^ a,List.mem_append_right _ (List.mem_map.mpr ⟨y,hy,rfl⟩),?_⟩
        rw [Nat.xor_assoc, Nat.xor_comm y a]
    · rintro ⟨x,hx,y,hy,rfl⟩
      rcases List.mem_append.mp hy with hy | hy
      · exact ⟨x,(mem_step hc a x).mpr (.inl hx),y,hy,rfl⟩
      · obtain ⟨w,hw,rfl⟩ := List.mem_map.mp hy
        refine ⟨x ^^^ a,(mem_step hc a _).mpr (.inr ⟨x,hx,rfl⟩),w,hw,?_⟩
        rw [Nat.xor_assoc,Nat.xor_comm a w]

theorem zero_closed : Closed [0] := by simp [Closed]
theorem exactSpan (rs : List Nat) :
    ∃ basisList : List Nat, basisList.Nodup ∧ basisList.length = spanCard rs ∧
      ∀ z, z ∈ basisList ↔ z ∈ allSums rs := by
  refine ⟨rs.foldl step [0],fold_nodup rs [0] zero_closed (by simp), rfl,?_⟩
  intro z
  rw [fold_mem rs [0] zero_closed]
  simp
#print axioms exactSpan
end H6Scalar
