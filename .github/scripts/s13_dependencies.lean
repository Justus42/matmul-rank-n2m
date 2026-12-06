/-
S13-R3-A: dependency list of the stage 13 final theorem (protocol 0.15, section 3, stage 13,
"Schlusslauf"). Run from lean/ after `lake build`:

    lake env lean ../.github/scripts/s13_dependencies.lean

The program only reads the environment that Lean builds from the imports below. It changes
no Lean file and adds no declaration.

1. Closure. Starting from `MatMulRank.rank_three_two_slope_402_83`, it follows every constant
   that occurs in the type or the value of a constant (definitions, theorems, opaque
   constants; for `Expr.proj` also the structure name), and stops at constants that are not
   declared in a module of `YangBounds` or `MatMulRank` (Lean core, Mathlib). Constants of
   Lean core or Mathlib cannot refer to project constants, so nothing below them is lost.
2. Counting. "Declaration" means a constant of a project module whose name (for private names:
   the user-facing name) is not internal (`Name.isInternal`), that is not an auxiliary
   recursor, `noConfusion`, recursor (`recInfo`) or matcher (`isMatcherCore`), and that has a source range in the
   declaration-range table (`findDeclarationRanges?`). Equation lemmas, `_proof_` and similar
   generated constants are thus not counted; they are counted separately as "auxiliary".
3. Output: one block per module (file), in the order of the 17 chain files, then the other
   project files reached. Each block gives the counts and the used declarations.
-/
import Lean
import MatMulRank.SolutionSlope40283

open Lean Meta

/-- The 17 chain files of stage 13, in the order of the porting table. -/
def chainModules : List Name :=
  [`YangBounds.SlopePolynomial, `YangBounds.SlopeFrame, `YangBounds.SlopeErrorSpace,
   `YangBounds.SlopeMovingRelations1, `YangBounds.SlopeDimensions,
   `YangBounds.SlopeBrentFixed, `YangBounds.SlopeBrentMoving, `YangBounds.SlopeQuadratic,
   `YangBounds.SlopeQuadraticBound, `YangBounds.SlopeGrowth, `YangBounds.SlopeGrowthTwo,
   `YangBounds.SlopeFiberK52, `YangBounds.SlopeHasse, `YangBounds.SlopeOmega,
   `YangBounds.SlopeRestProfiles, `YangBounds.SlopeTwentyOne, `YangBounds.SlopeKappa]

def startConst : Name := `MatMulRank.rank_three_two_slope_402_83

/-- Module of a constant, if it is declared in a project module. -/
def projectModule? (env : Environment) (n : Name) : Option Name := do
  let idx ← env.getModuleIdxFor? n
  let mod ← env.allImportedModuleNames[idx]?
  if mod.getRoot == `YangBounds || mod.getRoot == `MatMulRank then some mod else none

def moduleFile (mod : Name) : String :=
  "lean/" ++ (mod.toString.replace "." "/") ++ ".lean"

/-- Constants occurring in an expression, including structure names of projections. -/
def exprConsts (e : Expr) : MetaM NameSet := do
  let acc ← IO.mkRef ({} : NameSet)
  forEachExpr e fun x => do
    match x with
    | .const n _ => acc.modify (·.insert n)
    | .proj t _ _ => acc.modify (·.insert t)
    | _ => pure ()
  acc.get

def constExprs (ci : ConstantInfo) : List Expr :=
  match ci with
  | .defnInfo v => [v.type, v.value]
  | .thmInfo v => [v.type, v.value]
  | .opaqueInfo v => [v.type, v.value]
  | other => [other.type]

def userName (n : Name) : Name := (privateToUserName? n).getD n

def isCounted (n : Name) : MetaM Bool := do
  let env ← getEnv
  if (userName n).isInternal then return false
  if isAuxRecursor env n || isNoConfusion env n then return false
  if let some (.recInfo _) := env.find? n then return false
  if isMatcherCore env n then return false
  return (← findDeclarationRanges? n).isSome

def depsMain : MetaM Unit := do
  let env ← getEnv
  unless env.contains startConst do
    throwError "start constant {startConst} not found"
  -- 1. closure over project constants
  let mut visited : NameSet := {}
  let mut stack : Array Name := #[startConst]
  let mut nThm := 0
  while !stack.isEmpty do
    let n := stack.back!
    stack := stack.pop
    if visited.contains n then continue
    if (projectModule? env n).isNone then continue
    visited := visited.insert n
    let some ci := env.find? n | throwError "constant {n} has no ConstantInfo"
    if ci.isTheorem then
      nThm := nThm + 1
    for e in constExprs ci do
      for c in (← exprConsts e).toList do
        unless visited.contains c do
          stack := stack.push c
  -- 2. all project constants, by module
  let mut byMod : Std.HashMap Name (Array Name) := {}
  for (n, _) in env.constants.map₁.toList do
    if let some mod := projectModule? env n then
      byMod := byMod.insert mod ((byMod.getD mod #[]).push n)
  let usedMods : List Name :=
    (visited.toList.filterMap (projectModule? env)).eraseDups
  let others := (usedMods.filter (fun m => !chainModules.contains m)).toArray.qsort
    (fun a b => a.toString < b.toString)
  let order := chainModules ++ others.toList
  IO.println s!"DEPS-START|{startConst}"
  IO.println s!"DEPS-CLOSURE|project constants reached={visited.size}|theorems among them={nThm}"
  let mut totUsed := 0
  let mut totUnused := 0
  for mod in order do
    let all := (byMod.getD mod #[]).qsort (fun a b => a.toString < b.toString)
    let mut used : Array Name := #[]
    let mut unused := 0
    let mut auxUsed := 0
    let mut auxAll := 0
    for n in all do
      if ← isCounted n then
        if visited.contains n then used := used.push n else unused := unused + 1
      else
        auxAll := auxAll + 1
        if visited.contains n then auxUsed := auxUsed + 1
    totUsed := totUsed + used.size
    totUnused := totUnused + unused
    let kind := if chainModules.contains mod then "chain" else "other"
    IO.println s!"DEPS-FILE|{kind}|{moduleFile mod}|used={used.size}|unused={unused}|declarations={used.size + unused}|auxiliary used={auxUsed} of {auxAll}"
    for n in used do
      IO.println s!"DEPS-DECL|{moduleFile mod}|{userName n}"
  IO.println s!"DEPS-TOTAL|used={totUsed}|unused={totUnused}"
  IO.println "DEPS-END"

#eval depsMain
