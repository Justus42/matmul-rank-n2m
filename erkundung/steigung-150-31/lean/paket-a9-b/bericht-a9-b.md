Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zu Paket B des Lean-Bauplans für ⟨3,2,9⟩ (Wegdatei Nr. 5–6)

Auftrag: `erkundung/char2-allgemein/claude/auftrag-claude-code-a9-paket-b.md`. Gelesen wurden nur `CLAUDE.md`, der Auftrag und die Dateien seiner Leseliste: Bauplan (Zeilen 5, 6 und die Pakettabelle, Zeile 7 und Paket C nur zur Schnittstelle), Wegdatei, `RigidFrameA.lean`, `bericht-a9-a.md` und die Lean-Inventur. Dazu kamen die Lean-Dateien an den Stellen, die der Bauplan in den Zeilen 5 und 6 nennt, und die Definitionen, die diese Stellen benutzen (`SlopeQuadratic`, `SlopeSixteen`, `SlopeSixteenCharTwoClose`, `SlopeSixtyThreeCharTwo`, `SlopeConstantInputs`, `SlopeQuadraticReturn`, `SlopeQuotientKappa`, `SlopeTwentyOne`, `SlopeFiberK52`, `K327Defs`, `FamDefs`, `FamBasics`, Mathlib `LinearAlgebra/CrossProduct`). Keine Subagenten, keine Fremdmodelle. Basis ist `main` bei Commit `050de0b`.

## Ergebnis in Kürze

Eine neue Datei `RigidWitnessB.lean` mit 577 Zeilen, Modulname `YangBounds.RigidWitnessB`, Namensraum `YangBounds.Rigid`. Sie importiert `YangBounds.RigidFrameA` (Paket A, unverändert), `YangBounds.SlopeQuadraticReturn` und `Mathlib.LinearAlgebra.CrossProduct`. Beide Köpfe der Zeilen 5 und 6 schließen ohne `sorry`. Jeder neue Satz hat die Axiome `[propext, Classical.choice, Quot.sound]`. Die Modulliste `paket-a9-module.txt` hat zwei neue Zeilen für Paket B.

Abkürzungen: `F = RatFunc k`, `alg : BilinearAlgorithm k 3 2 9 44`, `M : BilinearAlgorithm F 3 2 9 44`, `hA : CaseA alg M` (Paket A). `J` steht für `S4BedingterAusschluss.Jspace`, `H` für `S8.f0N`, `V` für `Fin r → K`.

## Nr. 5: Formale Auswertung und J-Basis

### Neue Definitionen

```lean
def ev1 (M) : (Fin 3 → H M) →ₗ[K] V            -- x ↦ a₀x₀ + a₁x₁ + a₂x₂
abbrev ev2 (M) : (Fin 6 → H M) →ₗ[K] V := quadraticEval M (H M).subtype
def ev3 (M) : (Fin 10 → H M) →ₗ[K] V           -- ten cubic monomials, X₀ ↦ 1
def evOneToJ (M) (hs : Scaled M) : (Fin 3 → H M) →ₗ[K] J M   -- ev1 with codomain J
def formalMultiples (M) (x : Fin 3 → H M) : (Fin 3 → K) →ₗ[K] (Fin 6 → H M)
```

Die Monomreihenfolge von `ev2` ist die von `quadWeight` im Bestand: X₀², X₀X₁, X₀X₂, X₁², X₁X₂, X₂². `ev3` folgt X₀³, X₀²X₁, X₀²X₂, X₀X₁², X₀X₁X₂, X₀X₂², X₁³, X₁²X₂, X₁X₂², X₂³. `formalMultiples M x c` ist die quadratische Form (c₀X₀ + c₁X₁ + c₂X₂)·(x₀X₀ + x₁X₁ + x₂X₂) in den Koordinaten von `ev2`.

### Hauptsatz

```lean
theorem eval_spaces (hA : CaseA alg M) :
    LinearMap.range (ev2 M) = subP1 M (J M) ∧ finrank F (LinearMap.ker (ev2 M)) = 1 ∧
      Function.Bijective (evOneToJ M hA.scaled) ∧ LinearMap.range (ev3 M) = Kpp M

theorem J_basis_of_H_basis (hA : CaseA alg M) {ι : Type*} [Fintype ι] [DecidableEq ι]
    (b : Basis ι F (H M)) :
    ∃ B : Basis (Fin 3 × ι) F (J M), ∀ i j, (B (i, j) : Fin 44 → F) = aVec M i * (b j : _)
```

### Hilfssätze

```lean
theorem ev1_apply / ev2_apply / ev3_apply                -- explicit formulas
theorem ev1_mem_J (hs : Scaled M) (x) : ev1 M x ∈ J M
theorem evOneToJ_apply (hs) (x) : (evOneToJ M hs x : V) = ev1 M x
theorem range_ev3 (M) : LinearMap.range (ev3 M) = subP1 M (HP2 M)   -- any field, no hypotheses
theorem formalMultiples_mem_ker (hs : Scaled M) (hx : ev1 M x = 0) (c) :
    formalMultiples M x c ∈ LinearMap.ker (ev2 M)
theorem formalMultiples_injective (hx : x ≠ 0) : Function.Injective (formalMultiples M x)
theorem ev1_injective (hs : Scaled M) (hk : finrank K (LinearMap.ker (ev2 M)) < 3) :
    Function.Injective (ev1 M)
theorem exists_J_basis (hs : Scaled M) (hbij : Function.Bijective (evOneToJ M hs))
    (b : Basis ι K (H M)) : ∃ B : Basis (Fin 3 × ι) K (J M), ∀ i j, (B (i, j) : V) = aVec M i * b j
theorem eta_eq_zero (hEE : EE M = ⊥) : eta M = 0
theorem Epow_eq_top (hHE : HE M = ⊤) : Epow M = ⊤
theorem ker_ev2_eq_K2E (hA : CaseA alg M) : LinearMap.ker (ev2 M) = K2E M
theorem quadratic_spaces (hA : CaseA alg M) :
    HP2 M = subP1 M (J M) ∧ finrank F (LinearMap.ker (ev2 M)) = 1
```

### Weg

- **range ev₂ = S:** `six_E_le` mit `HE = ⊤` und dim H = 3 gibt 18 ≤ dim HP₂ + dim K₂(E). `kernel_count` mit h* = 1, b_E = 0, s = 0 und η = 0 gibt dim K₂(E) ≤ 1. η = 0 folgt aus EE = ⊥ (`quadratic_budgets`, Paket A), weil dann `EEOm = ⊥` ist. Also dim HP₂ ≥ 17 = dim S. Mit `HP2_le_S` folgt HP₂ = S.
- **dim ker ev₂ = 1:** Rangsatz auf H⁶ mit Dimension 18 und Bilddimension 17.
- **ev₁ bijektiv:** Wäre ev₁ x = 0 mit x ≠ 0, so lägen die drei formalen Vielfachen Xⱼ·(Σ xᵢXᵢ) im Kern von ev₂ (`formalMultiples_mem_ker`). Sie sind linear unabhängig (`formalMultiples_injective`, Koeffizientenvergleich in H⁶). Das gäbe dim ker ev₂ ≥ 3, im Widerspruch zu 1. Das Bild liegt in J (`a_mul_H_mem_J`). Wegen dim H³ = 9 = dim J ist die injektive Abbildung bijektiv.
- **J-Basis:** `Pi.basis` von H³ aus der gegebenen Basis, über den linearen Isomorphismus `evOneToJ` übertragen und mit `Equiv.sigmaEquivProd` auf `Fin 3 × ι` umindiziert. Der Wert an (i, j) ist ev₁ von `Pi.single i (b j)`, also aᵢ·bⱼ.
- **range ev₃ = C:** `range_ev3` zeigt range ev₃ = HP₂·P₁ durch Zerlegung der Kubikmonome in a_j mal quadratisches Monom, in beiden Richtungen. Mit HP₂ = S, S = K′ (`frame_dims`) und `Kpp = subP1 Kprime` (definitionsgleich) folgt range ev₃ = K″.

### Abweichungen vom Bauplan

- Der Bauplan schreibt `ev d` für einen Grad d. In Lean gibt es drei getrennte Abbildungen `ev1`, `ev2`, `ev3` mit festen Monomreihenfolgen. `ev2` ist nur ein Name für den vorhandenen `quadraticEval M (H M).subtype`. `ev1` benutzt `aVec M 0` als Gewicht des ersten Monoms, `ev2` und `ev3` die Konstante 1. Unter (SC) ist beides gleich.
- `evOneToJ` braucht `Scaled M` für die Bildinklusion. Darum steht im Kopf `evOneToJ M hA.scaled`.
- Der Satz „Jede H-Basis liefert die J-Basis aᵢhⱼ“ ist ein eigener Satz `J_basis_of_H_basis` und kein Glied von `eval_spaces`. Er liefert eine `Basis (Fin 3 × ι) F (J M)` mit dem angegebenen Wert.
- Der Bauplan nennt als Alternative `finrank_K2_eq` und `kernel_count_K2`. Benutzt wurde `kernel_count` für `K2E`. `ker_ev2_eq_K2E` verbindet beide Kerne.
- Keine Aussage wurde abgeschwächt.

## Nr. 6: Diagonalzeuge und Normalenform (Charakteristik 2)

### Neue Definitionen

```lean
def aPt (M) (t : Fin r) : Fin 3 → K := fun i => aVec M i t
def bPt (M) (t : Fin r) : Fin 3 → K := fun i => bVec M i t
def normal (M) (t : Fin r) : Fin 3 → K := crossProduct (aPt M t) (bPt M t)
def sqVec (v : Fin 3 → K) : Fin 3 → K := v * v
def vals (M) (f : Fin 3 → H M) (t : Fin r) : Fin 3 → K := fun i => (f i : V) t
def DiagZeros (M) (f : Fin 3 → H M) : Prop :=
  (∀ t, sqVec (aPt M t) ⬝ᵥ vals M f t = 0) ∧ ∀ t ∈ Om M, sqVec (bPt M t) ⬝ᵥ vals M f t = 0
def diagLift (f : Fin 3 → H M) : Fin 6 → H M := ![f 0, 0, 0, f 1, 0, f 2]

structure DiagWitness (M : BilinearAlgorithm (RatFunc k) 3 2 9 44) (f : Fin 3 → H M) : Prop where
  ne_zero : f ≠ 0
  diagZeros : DiagZeros M f
  normal_form : ∀ t ∈ Om M, ∃ c : F, vals M f t = c • sqVec (normal M t)
  ker_eq : LinearMap.ker (ev2 M) = F ∙ diagLift f
```

### Hauptsätze

```lean
variable [CharP k 2]

theorem diagonal_witness (hA : CaseA alg M) : ∃ f : Fin 3 → H M, DiagWitness M f

theorem diagonal_witness_spec (hA : CaseA alg M) :
    ∃ f : Fin 3 → H M, f ≠ 0 ∧ DiagZeros M f ∧
      ∀ t ∈ Om M, ∃ c : F, vals M f t = c • sqVec (normal M t)
```

### Hilfssätze

```lean
theorem sqVec_cross (hTwo : (2 : K) = 0) (u w) :
    sqVec (crossProduct u w) = crossProduct (sqVec u) (sqVec w)
theorem normal_ne_zero (hs : Scaled M) (ht : t ∈ Om M) : normal M t ≠ 0
theorem eq_smul_cross_of_dot (u w x) (hn : crossProduct u w ≠ 0)
    (hu : u ⬝ᵥ x = 0) (hw : w ⬝ᵥ x = 0) : ∃ c, x = c • crossProduct u w
theorem vals_eq_smul_sq_normal (hTwo : (2 : K) = 0) (hs : Scaled M) (hf : DiagZeros M f)
    (ht : t ∈ Om M) : ∃ c : K, vals M f t = c • sqVec (normal M t)
theorem two_eq_zero_ratFunc [CharP k 2] : (2 : RatFunc k) = 0
```

`sqVec_cross` bis `vals_eq_smul_sq_normal` gelten über jedem Körper K und für beliebige m, r.

### Weg

- **Zeuge:** Nach Nr. 5 ist ker ev₂ = K₂(E) eindimensional. Man nimmt x ≠ 0 darin. Die Zeilenfehler liegen in EE = ⊥ (`rowErr_mem_EE`), der Y-Teil des Brentfehlers ist null wegen brentU = 0. `witness_kernel_diag` gibt x₁ = x₂ = x₄ = 0 und f := `diagPart M x` = (x₀, x₃, x₅) ∈ D_E. Also x = `diagLift f` und f ≠ 0.
- **Σ aᵢ² fᵢ = 0:** aus `mem_DE` (`diagEval f = 0`) mit a₀ = 1.
- **Σ bᵢ² fᵢ = 0 auf Ω:** `w_omega` mit brentQ = 0. Die Voraussetzung f ∈ D₀ folgt aus `mem_D0` und `mem_DEprime`: Beide ersten Richtungsfehler verschwinden (`zero_brent_directional`), HE = ⊤ gibt fᵢ ∈ E₀, und jDiag f ∈ J³₀ folgt aus `mem_J30` mit `a_mul_H_mem_J` und der ersten Relation.
- **Normalenform:** Auf Ω ist n = a × b ≠ 0, denn die Komponenten 1 und 2 sind −c₂ und c₁, und Rang 2 schließt c₁ = c₂ = 0 aus (`scaled_basics_gen`, `satzG_mem_Om`). In Charakteristik 2 gilt n^[2] = a^[2] × b^[2] (`sqVec_cross`). Ein Vektor orthogonal zu a^[2] und b^[2] ist nach `cross_cross_eq_smul_sub_smul` und `crossProduct_ne_zero_iff_linearIndependent` (Mathlib) ein Vielfaches von a^[2] × b^[2].
- **ker_eq:** diagLift f liegt im eindimensionalen Kern und ist nicht null.

### Abweichungen vom Bauplan

- Der Bauplan schreibt `∀ L : Ω`. In Lean ist Ω die `Finset` `Om M`, daher `∀ t ∈ Om M`.
- `sq` heißt `sqVec`, weil `sq` in Mathlib schon ein Satz (`sq : a ^ 2 = a * a`) ist und `open YangBounds.Rigid` sonst mehrdeutige Namen erzeugt.
- `DiagZeros` schreibt beide Relationen als Skalarprodukte mit den quadrierten Punkten. Die erste läuft über alle Stellen, die zweite über `Om M`, wie im Bauplan. Die erste Form ist wegen a₀ = 1 gleich `diagEval M f = 0`.
- `diagonal_witness` liefert `∃ f, DiagWitness M f`. Zeile 7 des Bauplans erwartet für Paket C den Eingang `(hf : DiagWitness f)`. Die Struktur enthält die drei Glieder des Bauplankopfs und zusätzlich `ker_eq`. Das ist eine Verstärkung, keine Abschwächung. Der Kopf in der Form des Bauplans steht als `diagonal_witness_spec` bereit.
- Charakteristik 2 steht als `[CharP k 2]`. Die Instanz `CharP (RatFunc k) 2` liefert Mathlib (`RatFunc/Basic.lean`, Zeile 1122). Für `(2 : RatFunc k) = 0` gibt es `two_eq_zero_ratFunc`. Die generischen Hilfssätze nehmen `hTwo : (2 : K) = 0`.
- c darf null sein, wie im Bauplan verlangt.

## Build

Lean `4.36.0` (`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`) und Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` aus `lean/lake-manifest.json`. Die Toolchain kam wie in Bericht A als `lean-4.36.0-linux.tar.zst` aus den GitHub-Releases von `leanprover/lean4` und wurde mit `elan toolchain link` und `elan override set` außerhalb des Repos eingebunden. Das Archiv wurde mit dem Python-Paket `zstandard` entpackt, weil `zstd` fehlte.

Kopien für die Läufe nach `lean/YangBounds/`:
- `erkundung/steigung-150-31/lean/paket-11/NineShortAnyChar.lean`
- `erkundung/steigung-150-31/lean/paket-a9-a/RigidFrameA.lean`
- `erkundung/steigung-150-31/lean/paket-a9-b/RigidWitnessB.lean`

Alle drei Kopien waren bytegleich (`cmp`). Nach den Läufen wurden die Kopien und ihre Bauprodukte unter `lean/.lake/build` gelöscht. `git status` zeigt unter `lean/` keine Änderung, und `git diff --exit-code lean/lakefile.toml lean/lake-manifest.json` endet mit Exitcode 0.

Befehle aus `lean/`:

| Befehl | Exitcode | Laufzeit (real) |
| --- | --- | --- |
| `lake exe cache get` | 0 | 1 min 2 s |
| `lake build YangBounds.RigidFrameA YangBounds.SlopeQuadraticReturn YangBounds.SlopeTwentyOne YangBounds.SlopeQuotientKappa` (Vorbau, ohne neues Modul) | 0 | 3 min 17 s |
| `lake build YangBounds.NineShortAnyChar YangBounds.RigidFrameA YangBounds.RigidWitnessB` (letzte Fassung, RigidWitnessB frisch) | 0 | 7,1 s (RigidWitnessB 5,5 s) |
| `lake env lean YangBounds/RigidWitnessB.lean` (letzte Fassung) | 0 | 5,5 s |

Paket-Befehl:

```
cd lean
lake exe cache get
lake build YangBounds.NineShortAnyChar YangBounds.RigidFrameA YangBounds.RigidWitnessB
```

Zwischenläufe von `lake env lean YangBounds/RigidWitnessB.lean`, in Reihenfolge:
1. Exitcode 1: `simp only` mit `Matrix.cons_val_two` ließ `vecHead (vecTail …)` stehen, `ring` scheiterte; dieselbe Restform in `formalMultiples_mem_ker` und `formalMultiples_injective`; Universum von `ι` in `J_basis_of_H_basis`.
2. Exitcode 1: dieselbe Restform in `normal_ne_zero` und beim Beleg für `jDiag f ∈ J30`; `Subtype.ext` gegen `diagLift f i`.
3. Exitcode 0.

Danach wurde `sq` in `sqVec` umbenannt, `diagLift` und `DiagWitness` kamen in einen Abschnitt ohne `CharP`, die `#print axioms` kamen dazu. Die letzte Fassung wurde erneut gebaut (Tabelle oben).

Die Ausgabe zu `RigidWitnessB` enthält keine Warnung. Die Datei setzt `set_option linter.unusedSimpArgs false`, weil einige `simp only`-Listen für mehrere Fälle gemeinsam stehen. Eine Durchsuchung von `RigidWitnessB.lean` nach `sorry`, `admit`, `native_decide`, `opaque` und `axiom` fand nur die Zeilen mit `#print axioms`.

## Axiomausgabe

Ausgabe von `lake env lean YangBounds/RigidWitnessB.lean`, letzte Fassung, in Dateireihenfolge:

```
'YangBounds.Rigid.ev1_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.ev3_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.ev2_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.ev1_mem_J' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.evOneToJ_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.range_ev3' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.formalMultiples_mem_ker' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.formalMultiples_injective' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.ev1_injective' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.exists_J_basis' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.eta_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.Epow_eq_top' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.ker_ev2_eq_K2E' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.quadratic_spaces' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.eval_spaces' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.J_basis_of_H_basis' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.sqVec_cross' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.normal_ne_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.eq_smul_cross_of_dot' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.vals_eq_smul_sq_normal' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.two_eq_zero_ratFunc' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.diagonal_witness' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.diagonal_witness_spec' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Prüfsummen (SHA-256)

```
f09d6c7fd0a27d2ff0d1a6a2402492818ee822925f86e14bd9550aa4c50068d6  erkundung/steigung-150-31/lean/paket-a9-b/RigidWitnessB.lean
d9ee57c93f3881ea53b64aa183ebf33c3ffe79feb3d91768ecf7f4ca290ed82b  erkundung/steigung-150-31/lean/paket-a9-a/RigidFrameA.lean
ef3a752189bb148e61997b89e538cca921391a063e892d9326af4bce1d77a4fe  erkundung/steigung-150-31/lean/paket-11/NineShortAnyChar.lean
```

## Hinweise für Paket C

- **Import:** `import YangBounds.RigidWitnessB` und `open YangBounds.Rigid`. Für einen Bau müssen `NineShortAnyChar.lean` (P11) und `RigidFrameA.lean` (Paket A) mitkopiert werden. Die Modulliste nennt sie in Bauordnung.
- **Zeuge:** `obtain ⟨f, hf⟩ := diagonal_witness hA` unter `[CharP k 2]`. Dann gibt es `hf.ne_zero`, `hf.diagZeros.1 t` (Σ aᵢ²fᵢ(t) = 0 als Skalarprodukt), `hf.diagZeros.2 t ht` (dasselbe mit b auf Ω), `hf.normal_form t ht : ∃ c, vals M f t = c • sqVec (normal M t)` und `hf.ker_eq : ker ev₂ = F ∙ diagLift f`. Letzteres ist die Diagonalsyzygie f₀X₀² + f₁X₁² + f₂X₂² als Erzeuger des quadratischen Kerns. Zeile 7 kann daraus R₀ in der f-Basis ablesen.
- **Normale:** `normal M t = crossProduct (aPt M t) (bPt M t)` mit `aPt M t i = aVec M i t`. `normal_ne_zero hA.scaled ht` gibt n(t) ≠ 0 auf Ω.
- **λ ≠ 0:** Für Zeile 7 ist zu zeigen, dass c in `normal_form` an jeder Stelle von Ω nicht null ist. Paket B liefert das nicht.
- **J-Basis:** `J_basis_of_H_basis hA b` für jede Basis `b` von `H M`. Sobald Paket C weiß, dass f eine Basis von H ist (`IsBasisFamily f`), erhält es die Basis aᵢfⱼ von J. Die Bijektion selbst ist `(eval_spaces hA).2.2.1` für `evOneToJ M hA.scaled`.
- **Θ:** `(frame_split hA).theta_bijective` und `thetaOm_apply` aus Paket A.
- **Kubiken:** `(eval_spaces hA).2.2.2 : range (ev3 M) = Kpp M`, allgemein `range_ev3 M : range (ev3 M) = subP1 M (HP2 M)` ohne Voraussetzung. `ev3_apply` nennt die Monomreihenfolge.
- **Namen:** `Jspace` ist wie in Paket A mit `S4BedingterAusschluss.` zu qualifizieren, wenn `Slope` offen ist. `sqVec`, nicht `sq`.
- **Allgemeinheit:** `ev1`, `ev3`, `evOneToJ`, `range_ev3`, `formalMultiples*`, `ev1_injective`, `exists_J_basis`, `aPt`, `bPt`, `normal`, `sqVec`, `vals`, `DiagZeros`, `sqVec_cross`, `normal_ne_zero`, `eq_smul_cross_of_dot` und `vals_eq_smul_sq_normal` gelten für beliebige Körper K und beliebige m, r.

## Was offen bleibt

In den Zeilen 5 und 6 ist kein Kopf offen. Paket C und alle späteren Pakete wurden nicht bearbeitet.
