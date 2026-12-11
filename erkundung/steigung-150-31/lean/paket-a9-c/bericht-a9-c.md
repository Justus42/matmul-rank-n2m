Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zu Paket C des Lean-Bauplans für ⟨3,2,9⟩ (Wegdatei Nr. 7)

Auftrag: `erkundung/char2-allgemein/claude/auftrag-claude-code-a9-paket-c.md`. Gelesen habe ich nur `CLAUDE.md`, den Auftrag und die Dateien seiner Leseliste:

- den Bauplan: Zeile 7, Paket C, dazu Zeile 8 und Paket D zur Schnittstelle;
- die Wegdatei: Nr. 7 und ihre Umgebung in der Tabelle;
- die Starrheitsprosa: §0 und §1;
- `RigidFrameA.lean`, `RigidWitnessB.lean` und die Berichte A und B;
- `K327Defs.lean` an der Stelle `Theta_apply` und ihrer Umgebung (`J30`, `mem_J30`, `KOn`, `Om`).

Für Namen und Köpfe habe ich außerdem kurz `R328Raeume:41 Z_le_KOn_Om`, `SlopeSixtyThreeCharTwo:42 jDiag` und `SlopeQuadratic:80 a_mul_H_mem_J` angesehen, dazu Mathlib-Lemmata. Ich habe keine Subagenten und keine Fremdmodelle benutzt. Basis ist `main` bei Commit `4425b4a`.

## Ergebnis in Kürze

Neu ist die Datei `RigidNormalC.lean` mit 775 Zeilen, Modulname `YangBounds.RigidNormalC`, Namensraum `YangBounds.Rigid`. Sie importiert nur `YangBounds.RigidWitnessB` (Paket B, unverändert) und darüber Paket A.

- Alle fünf Glieder von Zeile 7 schließen ohne `sorry`. Kein Kopf ist offen.
- Jeder der 36 neuen Sätze hat die Axiome `[propext, Classical.choice, Quot.sound]`.
- Die Modulliste `paket-a9-module.txt` hat zwei neue Zeilen für Paket C (Kommentar und Pfad).

Abkürzungen wie in Bericht B: `F = RatFunc k`, `M : BilinearAlgorithm F 3 2 9 44`, `hA : CaseA alg M`, `hf : DiagWitness M f`. `H` steht für `S8.f0N`, `J` für `S4BedingterAusschluss.Jspace`. Die Sätze von Zeile 7 verlangen `[CharP k 2]`.

## Beweisweg

Der Beweis ruht auf der Bijektivität von Θ : J³₀ → K^Ω (Nr. 3) und der von ev₁ : H³ → J (Nr. 5). Ein Tripel aus J³ schreibe ich als `jOf x` mit einer 3×3-Matrix x über H: Zeile i geht auf ev₁(xᵢ).

1. **Koszulspalten.** Für g ∈ H³ ist die Koszulmatrix `koszulArg g` so gewählt, dass `jOf` von ihr a × g ist. Dieses Tripel liegt in J³₀, und Θ(a × g) = −n·g gilt punktweise (`theta_koszul_diag_apply`).
   - Verschwindet n·g auf Ω, so verschwindet Θ(a × g) überall: Außerhalb von Ω liegt das Bild in K^Ω.
   - Dann ist a × g = 0, weil Θ injektiv ist, und g = 0, weil ev₁ injektiv ist (`koszul_injective`).
2. **Basis.** Angenommen, Σ cᵢfᵢ = 0 mit c ≠ 0.
   - In Charakteristik 2 ist U = {v : Σ cᵢvᵢ² = 0} ein F-Unterraum, und zwar ein echter, denn eᵢ ∉ U für cᵢ ≠ 0.
   - An jeder Stelle t ∈ Ω mit f(t) ≠ 0 ist f(t) = λn(t)^[2] mit λ ≠ 0. Daher liegt n(t) in U.
   - Eine Linearform φ ≠ 0 mit U ⊆ ker φ und ein f_k ≠ 0 liefern g = (φ(eₗ)·f_k)ₗ ≠ 0. Für dieses g ist n·g = φ(n)·f_k überall auf Ω gleich null. Das widerspricht Schritt 1.
   - Quadratwurzeln werden dafür nicht gebraucht (`witness_linearIndependent`).
3. **λ ≠ 0.** Ist f(t₀) = 0 für ein t₀ ∈ Ω, so verschwinden an t₀ alle Elemente von H, denn f ist eine Basis. Dann verschwinden dort auch alle Elemente von J = ev₁(H³) und alle Θ-Bilder. Θ trifft aber den Einheitsvektor bei t₀ (`vals_ne_zero`, `lam_ne_zero`).
4. **Unisolvenz.** Einer Kubik κ ordne ich die Matrix `cubArg f κ` zu: Koszulteil gₗ = −Σᵢ κ(XₗXᵢ²)·fᵢ und Diagonalteil κ(X₀X₁X₂)·diag f. Ihr `jOf` liegt in J³₀.
   - Auf Ω gilt Θ = λ·κ(n) (`theta_cubArg`). Die neun Koszulspalten liefern die Monome nₗnᵢ².
   - Die Diagonalsyzygie liefert Σ aᵢbᵢnᵢ² = n₀n₁n₂, das ist die zehnte Spalte λn₀n₁n₂. Dieser Schritt braucht Charakteristik 2.
   - Verschwindet κ an allen zehn Normalen, so ist die Matrix null. Ihre Einträge geben κ(X₀X₁X₂)·fᵢ = 0 und Σᵢ κ(XₗXᵢ²)fᵢ = 0, also κ = 0, weil f ≠ 0 und f linear unabhängig ist (`cub_unisolvent`).
   - Bijektiv ist die Auswertung wegen dim = 10 = |Ω| (`cubOm_bijective`).
5. **Körpererweiterung.** Die Auswertungsmatrix A hat über F eine Linksinverse B mit B·A = 1. Unter `algebraMap F E` bleibt die Gleichung bestehen, also ist die Auswertung auch über E injektiv (`cub_unisolvent_map`).
6. **Höchstens vier.** Angenommen, mindestens fünf Normalen liegen auf der Ebene p = 0 über E. Dann bleiben höchstens fünf Stellen aus Ω übrig.
   - Die Abbildung q ↦ ((p·n)·q(n)) an diesen Stellen geht vom sechsdimensionalen Raum der Quadriken in einen Raum der Dimension ≤ 5. Sie hat daher einen Kern q ≠ 0.
   - Die Kubik ℓ_p·q ist nicht null (`mulLin_eq_zero`) und verschwindet an allen zehn Normalen. Das widerspricht Schritt 5 (`atMostFourThrough`).

## Neue Definitionen

```lean
-- any commutative ring R
def cubMono (x : Fin 3 → R) : Fin 10 → R      -- order of ev3: X₀³, X₀²X₁, X₀²X₂, X₀X₁², X₀X₁X₂,
                                               --   X₀X₂², X₁³, X₁²X₂, X₁X₂², X₂³
def quadMono (x : Fin 3 → R) : Fin 6 → R      -- order of ev2: X₀², X₀X₁, X₀X₂, X₁², X₁X₂, X₂²
def mulLin (p : Fin 3 → R) (q : Fin 6 → R) : Fin 10 → R   -- coefficients of (Σ pᵢXᵢ)·q

-- any field K, any m, r
def jOf (M) : (Fin 3 → Fin 3 → H M) →ₗ[K] (Fin 3 → Fin r → K)   -- row i ↦ ev1 M (x i)
def koszulArg (M) (g : Fin 3 → H M) : Fin 3 → Fin 3 → H M       -- jOf of it is a × g
def diagArg (M) (f : Fin 3 → H M) : Fin 3 → Fin 3 → H M         -- jOf of it is (a₀f₀, a₁f₁, a₂f₂)
def cubIdx : Fin 3 → Fin 3 → Fin 10                             -- index of Xₗ·Xᵢ²
def cubG (M) (f) (κ : Fin 10 → K) : Fin 3 → H M                 -- gₗ = −Σᵢ κ(cubIdx l i)·fᵢ
def cubArg (M) (f) (κ) : Fin 3 → Fin 3 → H M := koszulArg M (cubG M f κ) + κ 4 • diagArg M f
def cubMat (M) : Matrix {t // t ∈ Om M} (Fin 10) K              -- cubMono (normal M t)
def cubOm (M) : (Fin 10 → K) →ₗ[K] KOn (Om M)                   -- κ ↦ (t ↦ κ(n(t)) on Ω, 0 off Ω)
def AtMostFourThrough.{u, w} (M) : Prop :=
  ∀ (E : Type w) [Field E] [Algebra K E] (p : Fin 3 → E), p ≠ 0 →
    ∀ s : Finset (Fin r), s ⊆ Om M →
      (∀ t ∈ s, p ⬝ᵥ (fun i => algebraMap K E (normal M t i)) = 0) → s.card ≤ 4
def IsBasisFamily (M) (f : Fin 3 → H M) : Prop :=
  LinearIndependent K f ∧ Submodule.span K (Set.range f) = ⊤
def R0 : Fin 3 → Fin 6 → K := ![Pi.single 0 1, Pi.single 3 1, Pi.single 5 1]
def withCoords (M) (f) (Q : Fin 3 → Fin 6 → K) : Fin 6 → H M    -- i ↦ Σⱼ Qⱼ(i)·fⱼ
def PureRelation (M) (f) : Prop :=
  ev2 M (withCoords M f R0) = 0 ∧ LinearMap.ker (ev2 M) = K ∙ withCoords M f R0

-- k, M : BilinearAlgorithm (RatFunc k) 3 2 9 44
def lam (hf : DiagWitness M f) (t : Fin 44) : F   -- λ(t) on Ω (Classical.choose), 0 off Ω
def witnessBasis (hA) (hf) : Basis (Fin 3) F (H M)   -- needs [CharP k 2]; ⇑(witnessBasis hA hf) = f
```

## Hauptsatz

```lean
variable [CharP k 2]

theorem normal_basis (hA : CaseA alg M) (hf : DiagWitness M f) :
    IsBasisFamily M f ∧ PureRelation M f ∧ (∀ t ∈ Om M, lam hf t ≠ 0) ∧
      Function.Bijective (cubOm M) ∧ AtMostFourThrough.{u, w} M

theorem exists_normal_basis (hA : CaseA alg M) :
    ∃ (f : Fin 3 → H M) (hf : DiagWitness M f), IsBasisFamily M f ∧ PureRelation M f ∧
      (∀ t ∈ Om M, lam hf t ≠ 0) ∧ Function.Bijective (cubOm M) ∧ AtMostFourThrough.{u, w} M
```

## Weitere exportierte Sätze

```lean
-- any commutative ring, resp. domain
theorem cubMono_mulLin (x p : Fin 3 → R) (q : Fin 6 → R) :
    cubMono x ⬝ᵥ mulLin p q = (p ⬝ᵥ x) * (quadMono x ⬝ᵥ q)
theorem cubMono_map (φ : R →+* S) (x) (i) : φ (cubMono x i) = cubMono (fun j => φ (x j)) i
theorem mulLin_eq_zero [IsDomain D] (hp : p ≠ 0) (h : mulLin p q = 0) : q = 0

-- any field K, any m, r
@[simp] theorem jOf_apply (x) (i) : jOf M x i = ev1 M (x i)
theorem jOf_mem_J (hs : Scaled M) (x) (i) : jOf M x i ∈ J M
theorem jOf_koszul_mem (hs : Scaled M) (g) : jOf M (koszulArg M g) ∈ J30 M
theorem jOf_diag_mem (hs : Scaled M) (f) (hf : ∀ t, sqVec (aPt M t) ⬝ᵥ vals M f t = 0) :
    jOf M (diagArg M f) ∈ J30 M
theorem jOf_cubArg_mem (hs : Scaled M) (f) (hf : ∀ t, sqVec (aPt M t) ⬝ᵥ vals M f t = 0) (κ) :
    jOf M (cubArg M f κ) ∈ J30 M
theorem theta_jOf_apply (x) (t) : Theta M (jOf M x) t = ∑ i, bVec M i t * (aVec M 0 t * (x i 0) t +
    aVec M 1 t * (x i 1) t + aVec M 2 t * (x i 2) t)
theorem theta_koszul_diag_apply (g f) (β) (t) :
    Theta M (jOf M (koszulArg M g + β • diagArg M f)) t =
      -(normal M t ⬝ᵥ fun l => (g l) t) + β * (Σᵢ aVec M i t * bVec M i t * (f i) t)  -- written out
theorem theta_cubArg (hTwo : (2 : K) = 0) (f) (κ) (hv : vals M f t = c • sqVec (normal M t)) :
    Theta M (jOf M (cubArg M f κ)) t = c * (cubMono (normal M t) ⬝ᵥ κ)
@[simp] theorem cubOm_apply (κ) (t) :
    (cubOm M κ : Fin r → K) t = if t ∈ Om M then cubMono (normal M t) ⬝ᵥ κ else 0

-- k, M; CaseA without characteristic
theorem ev1_injective_caseA (hA) : Function.Injective (ev1 M)
theorem jOf_injective (hA) : Function.Injective (jOf M)
theorem eq_zero_of_theta (hA) (hx : jOf M x ∈ J30 M) (h : ∀ t ∈ Om M, Theta M (jOf M x) t = 0) :
    x = 0
theorem koszul_injective (hA) (g) (h : ∀ t ∈ Om M, (normal M t ⬝ᵥ fun l => (g l) t) = 0) : g = 0
theorem lin3 (hli : LinearIndependent F f) (h : c0 • f 0 + c1 • f 1 + c2 • f 2 = 0) :
    c0 = 0 ∧ c1 = 0 ∧ c2 = 0
theorem finrank_H (hA) : finrank F (H M) = 3
theorem vals_eq_lam (hf) (ht : t ∈ Om M) : vals M f t = lam hf t • sqVec (normal M t)
theorem lam_eq_of_vals (hA) (hf) (ht) (hc : vals M f t = c • sqVec (normal M t)) : c = lam hf t
theorem withCoords_R0 (f) : withCoords M f R0 = diagLift f
theorem pureRelation (hf) : PureRelation M f

-- k, M; [CharP k 2]
theorem witness_linearIndependent (hA) (hf) : LinearIndependent F f
@[simp] theorem coe_witnessBasis (hA) (hf) : ⇑(witnessBasis hA hf) = f
theorem witness_isBasisFamily (hA) (hf) : IsBasisFamily M f
theorem vals_ne_zero (hA) (hf) (ht : t ∈ Om M) : vals M f t ≠ 0
theorem lam_ne_zero (hA) (hf) (ht : t ∈ Om M) : lam hf t ≠ 0
theorem theta_cubArg_lam (hf) (κ) (ht : t ∈ Om M) :
    Theta M (jOf M (cubArg M f κ)) t = lam hf t * (cubMono (normal M t) ⬝ᵥ κ)
theorem theta_diag_lam (hf) (ht : t ∈ Om M) :
    Theta M (jOf M (diagArg M f)) t = lam hf t * (normal M t 0 * normal M t 1 * normal M t 2)
theorem cub_unisolvent (hA) (hf) (κ) (h : ∀ t ∈ Om M, cubMono (normal M t) ⬝ᵥ κ = 0) : κ = 0
theorem cubMat_mulVec_injective (hA) (hf) : Function.Injective (cubMat M).mulVec
theorem cubOm_bijective (hA) (hf) : Function.Bijective (cubOm M)
theorem cub_unisolvent_map (hA) (hf) (E : Type w) [Field E] [Algebra F E] (κ : Fin 10 → E)
    (h : ∀ t ∈ Om M, cubMono (fun i => algebraMap F E (normal M t i)) ⬝ᵥ κ = 0) : κ = 0
theorem atMostFourThrough (hA) (hf) : AtMostFourThrough.{u, w} M
```

In den Kommentaren oben ist der Pfeil auf `Fin r → K` bzw. die Koerzion `(g l : Fin r → K)` gekürzt. Die Datei enthält die vollen Köpfe.

## Abweichungen vom Bauplan

- **Ein Satz statt fünf Konjunktionsglieder ohne Rahmen.** Der Bauplankopf `normal_basis (hf : DiagWitness f)` hat in Lean zusätzlich den Eingang `(hA : CaseA alg M)` und die Klasse `[CharP k 2]`. Θ- und ev₁-Bijektivität kommen aus A und B und brauchen `CaseA`.
- **`IsBasisFamily f`** ist als `LinearIndependent F f ∧ span (range f) = ⊤` definiert. Die Basis selbst steht als `witnessBasis` mit `coe_witnessBasis` bereit.
- **`PureRelation R₀`.** Die Formulierung lautet: Die Quadrik mit Koeffizienten in H, deren f-Koordinaten die Koordinatenquadrate R₀ = (X₀², X₁², X₂²) sind (`withCoords M f R0`), liegt im Kern von ev₂ und spannt ihn. `withCoords_R0` zeigt, dass diese Quadrik `diagLift f` aus Paket B ist. Inhaltlich steckt die Aussage schon in `DiagWitness.ker_eq`. Neu ist nur die Lesart in den f-Koordinaten. Zusammen mit `IsBasisFamily` ist das die Aussage des Bauplans.
- **λ.** Der Bauplan schreibt `∀ L, λ L ≠ 0`. In Lean ist λ die Funktion `lam hf : Fin 44 → F`. Auf Ω ist sie durch `Classical.choose` aus `hf.normal_form` gewählt, außerhalb gleich null. `vals_eq_lam` gibt f(t) = λ(t)·n(t)^[2] und `lam_eq_of_vals` die Eindeutigkeit. Der Satz lautet `∀ t ∈ Om M, lam hf t ≠ 0`. Gleichwertig und ohne Wahl ist `vals_ne_zero`.
- **`Bijective (cub n)`.** Die Kubikauswertung ist `cubOm M : (Fin 10 → F) →ₗ[F] KOn (Om M)`, also mit Ziel K^Ω wie Θ und ohne λ-Gewicht. Die λ-gewichtete Form mit der Spaltenordnung des Bauplans steht in `theta_cubArg_lam`. Die zehnte Spalte λn₀n₁n₂ steht in `theta_diag_lam`. Die Monomreihenfolge ist die von `ev3`.
- **`AtMostFourThrough n`.** Formuliert über Teilmengen s ⊆ Ω statt über eine Zählung mit `filter`. So entfällt eine Entscheidbarkeitsinstanz auf E. Die Aussage gilt für jeden Körper E mit `[Algebra F E]` in einem eigenen Universum w, das als Universenparameter `AtMostFourThrough.{u, w}` erscheint. „Durch den Punkt p“ heißt p·n(t) = 0 über E.
- **Quadratwurzeln.** Der Bauplan erwartet Quadratwurzeln an der Koeffizientenmatrix für die Unabhängigkeit der fᵢ. Sie sind nicht nötig. In Charakteristik 2 ist {v : Σ cᵢvᵢ² = 0} schon über F ein echter Unterraum, und eine Linearform auf ihm genügt (Schritt 2 oben).
- **Unisolvenz über Erweiterungen** ist ein eigener Satz `cub_unisolvent_map`. Die Viererschranke benutzt ihn.
- **Hilfssatz entfernt.** Der Hilfssatz `cubMono x 4 = x 0 * x 1 * x 2` hatte als `rfl`-Beweis nur das Axiom `propext`. Er ist entfernt und im Beweis von `theta_diag_lam` durch `rfl` ersetzt. Damit hat jeder neue Satz genau die drei verlangten Axiome.
- Keine Aussage wurde abgeschwächt.

## Build

Lean `4.36.0` (`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`), Mathlib laut `lean/lake-manifest.json`. Die Toolchain kam wie in den Berichten A und B als `lean-4.36.0-linux.tar.zst` aus den GitHub-Releases von `leanprover/lean4`. Ich habe sie mit dem Python-Paket `zstandard` entpackt und mit `elan toolchain link` und `elan override set` außerhalb des Repos eingebunden.

Für die Läufe habe ich diese Dateien nach `lean/YangBounds/` kopiert:

- `erkundung/steigung-150-31/lean/paket-11/NineShortAnyChar.lean`
- `erkundung/steigung-150-31/lean/paket-a9-a/RigidFrameA.lean`
- `erkundung/steigung-150-31/lean/paket-a9-b/RigidWitnessB.lean`
- `erkundung/steigung-150-31/lean/paket-a9-c/RigidNormalC.lean`

Die Kopie von `RigidNormalC.lean` war vor dem letzten Lauf bytegleich mit der Quelle (`cmp`). Nach den Läufen habe ich die vier Kopien und ihre Bauprodukte unter `lean/.lake/build` gelöscht. `git status` zeigt unter `lean/` keine Änderung, und `git diff --exit-code lean/lakefile.toml lean/lake-manifest.json` endet mit Exitcode 0.

Befehle aus `lean/`:

| Befehl | Exitcode | Laufzeit (real) |
| --- | --- | --- |
| `lake exe cache get` | 0 | 57 s |
| `lake build YangBounds.NineShortAnyChar YangBounds.RigidFrameA YangBounds.RigidWitnessB` (Vorbau, ohne neues Modul) | 0 | 3 min 5 s |
| `lake build YangBounds.NineShortAnyChar YangBounds.RigidFrameA YangBounds.RigidWitnessB YangBounds.RigidNormalC` (letzte Fassung, RigidNormalC frisch) | 0 | 7,1 s (RigidNormalC 5,2 s) |
| `lake env lean YangBounds/RigidNormalC.lean` (letzte Fassung) | 0 | 6,5 s |

Paket-Befehl:

```
cd lean
lake exe cache get
lake build YangBounds.NineShortAnyChar YangBounds.RigidFrameA YangBounds.RigidWitnessB YangBounds.RigidNormalC
```

Zwischenläufe von `lake env lean YangBounds/RigidNormalC.lean`, in Reihenfolge:

1. Exitcode 1. In `mulLin_eq_zero` hatte ein zusätzliches `simp` die Gleichungen in Disjunktionen umgeformt. Der Ausdruck `onSet ∘ₗ …` in `cubOm` blieb mit Metavariablen stecken.
2. Exitcode 1. Getroffen waren:
   - die Typangabe von `Pi.single` in `witness_linearIndependent`;
   - `ext` an einer Linearform auf `Fin 3 → F`;
   - `Pi.single_eq_same` unter einer Subtyp-Koerzion;
   - Disjunktionen nach `simp` in `cub_unisolvent`.
3. Exitcode 1. Die Koszulgleichungen in `cub_unisolvent` hatten nach `simp` die Form `-(…) + …`.
4. Exitcode 0 für den Teil bis `cub_unisolvent`.
5. Exitcode 1 nach dem Anfügen von Bijektivität, Erweiterung und Viererschranke: In `atMostFourThrough` passte ein `rw [Finset.mul_sum]` nicht auf die Zielform.
6. Exitcode 0.

Danach kamen die `#print axioms` dazu. `cubMono_four` wurde entfernt (siehe Abweichungen) und `exists_normal_basis` ergänzt. Die letzte Fassung wurde erneut gebaut (Tabelle oben).

Die Ausgabe zu `RigidNormalC` enthält keine Warnung. Die Datei setzt wie Paket B `set_option linter.unusedSimpArgs false`. Eine Durchsuchung von `RigidNormalC.lean` nach `sorry`, `admit`, `native_decide`, `opaque` und `axiom` fand nur die Zeilen mit `#print axioms`.

## Axiomausgabe

Ausgabe von `lake env lean YangBounds/RigidNormalC.lean`, letzte Fassung, in Dateireihenfolge:

```
'YangBounds.Rigid.cubMono_mulLin' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.cubMono_map' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.mulLin_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.jOf_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.jOf_mem_J' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.jOf_koszul_mem' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.jOf_diag_mem' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.theta_jOf_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.theta_koszul_diag_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.jOf_cubArg_mem' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.theta_cubArg' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.cubOm_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.ev1_injective_caseA' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.jOf_injective' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.eq_zero_of_theta' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.koszul_injective' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.lin3' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.witness_linearIndependent' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.finrank_H' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.coe_witnessBasis' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.witness_isBasisFamily' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.vals_ne_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.vals_eq_lam' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.lam_eq_of_vals' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.lam_ne_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.theta_cubArg_lam' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.theta_diag_lam' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.cub_unisolvent' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.cubMat_mulVec_injective' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.cubOm_bijective' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.cub_unisolvent_map' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.atMostFourThrough' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.withCoords_R0' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.pureRelation' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.normal_basis' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Rigid.exists_normal_basis' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Prüfsummen (SHA-256)

```
2f7fd545c5892dcb97ef2d3bdf27ef9b763faa9468e225955275193550fc3562  erkundung/steigung-150-31/lean/paket-a9-c/RigidNormalC.lean
f09d6c7fd0a27d2ff0d1a6a2402492818ee822925f86e14bd9550aa4c50068d6  erkundung/steigung-150-31/lean/paket-a9-b/RigidWitnessB.lean
d9ee57c93f3881ea53b64aa183ebf33c3ffe79feb3d91768ecf7f4ca290ed82b  erkundung/steigung-150-31/lean/paket-a9-a/RigidFrameA.lean
ef3a752189bb148e61997b89e538cca921391a063e892d9326af4bce1d77a4fe  erkundung/steigung-150-31/lean/paket-11/NineShortAnyChar.lean
```

## Hinweise für Paket D (Zeilenmodell, Nr. 8)

- **Import:** `import YangBounds.RigidNormalC` und `open YangBounds.Rigid`. Für einen Bau müssen P11, Paket A und Paket B mitkopiert werden. Die Modulliste nennt sie in Bauordnung.
- **Einstieg:** `obtain ⟨f, hf, hbasis, hR0, hlam, hcub, hfour⟩ := exists_normal_basis hA` unter `[CharP k 2]`. Alternativ nimmt man `diagonal_witness hA` und dann `normal_basis hA hf`.
- **H-Basis:** `witnessBasis hA hf : Basis (Fin 3) F (H M)` mit `⇑(witnessBasis hA hf) = f`. Die Werte z_s = a_s² ⊗ h_s „in der gewählten H-Basis“ haben als h_s den Vektor `vals M f s = (f₀(s), f₁(s), f₂(s))`. Die J-Basis aᵢfⱼ gibt `J_basis_of_H_basis hA (witnessBasis hA hf)` aus Paket B.
- **Ω-Werte:** `vals_eq_lam hf ht : vals M f t = lam hf t • sqVec (normal M t)` mit `lam_ne_zero hA hf ht`. Das ist z = λa² ⊗ ν mit ν = `sqVec (normal M t)`. Die Normale ist `normal M t = crossProduct (aPt M t) (bPt M t)`.
- **Zeilenrelation:** `hR0 : PureRelation M f`, mit `withCoords_R0 : withCoords M f R0 = diagLift f`. Die skalare Form Σ aᵢ(t)²fᵢ(t) = 0 an allen 44 Stellen steht schon in `hf.diagZeros.1 t`.
- **Allgemeinheit:** `cubMono`, `quadMono`, `mulLin` und ihre Lemmata gelten über jedem kommutativen Ring. `jOf`, `koszulArg`, `diagArg`, `cubArg`, `cubOm`, `theta_*` und die `*_mem`-Lemmata gelten für jeden Körper und beliebige m, r. Nur `theta_cubArg` verlangt `(2 : K) = 0`.

## Hinweise für Paket F′ (Quotientenbasis G2a und Q2)

- **Unisolvenz über F:** `cub_unisolvent hA hf κ` als Injektivität, `cubOm_bijective hA hf` als Bijektion auf K^Ω, `cubMat_mulVec_injective` in Matrixform mit Zeilen `{t // t ∈ Om M}`.
- **Unisolvenz über Erweiterungen:** `cub_unisolvent_map hA hf E κ` für jeden Körper `E` mit `[Algebra F E]`. Das braucht man für die Frobenius-Wurzeln in G4 und für Nr. 28.
- **Koordinaten der Quotientenbasis:** In G1/G2 sind die Koordinaten von l_L bzw. [b_L ⊗ q_L] die neun Monome λnᵢnⱼ² und als zehnte λn₀n₁n₂. Das sind genau die Spalten in `theta_cubArg_lam`. Wer die Quotientenbasis über eine 10×10-Matrix zeigt, kann deren Invertierbarkeit aus `cubMat_mulVec_injective` und `lam_ne_zero` gewinnen. Die Zuordnung (l, i) ↦ Monom XₗXᵢ² gibt `cubIdx`.
- **Θ-Spalten:** `theta_koszul_diag_apply` gibt Θ(a × g + β·diag f) = −n·g + βΣaᵢbᵢfᵢ für jedes g ∈ H³. Das ist die Koszul- bzw. Diagonalzerlegung von J³₀. Die Rückrichtung „jedes Element von J³₀ hat diese Form“ habe ich nicht gebraucht und nicht formalisiert.
- **Höchstens vier:** `atMostFourThrough hA hf : AtMostFourThrough.{u, w} M`. Anwendung: `hfour E p hp s hs hthrough : s.card ≤ 4`.

## Was offen bleibt

In Zeile 7 ist kein Kopf offen. An Paket D und allen späteren Paketen habe ich nicht gearbeitet.
