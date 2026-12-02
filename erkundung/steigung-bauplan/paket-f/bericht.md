Außerhalb der Stufen, ungeprüft, kein Status.

# Längen- und Tensorrangschranke aus dem bewegten Rahmen

## Gemeinsamer Lauf der Pakete A bis E

Grundlage war `main` bei `230d5b505d4517b8805321f8adbee8e4aa226dbf`. Die Lean-Befehle liefen aus `lean/` einer separaten Projektkopie. `../erkundung` dort verweist auf den Arbeitscheckout. In diesem Checkout endete `git diff --exit-code c7bae481c806ca2b8b084131e9116aa0ae4fee30 origin/main -- lean` mit Exitcode `0` und bestätigte die Übereinstimmung der Basisdateien unter `lean/` mit der Basis der Projektkopie.

- `lake env lean --version` endete mit Exitcode `0` und meldete `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`.
- `git -C .lake/packages/mathlib rev-parse HEAD` und `git -C .lake/packages/mathlib describe --tags --exact-match HEAD` endeten jeweils mit Exitcode `0`. Mathlib war auf `v4.36.0` bei `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` ausgecheckt.

Die sechs Kopierbefehle, die Änderung der lokalen Kopie von C und `sha256sum` endeten jeweils mit Exitcode `0`.

```bash
cp ../erkundung/steigung-bauplan/paket-a/SlopePolynomial.lean YangBounds/
cp ../erkundung/steigung-bauplan/paket-b/SlopeFrame.lean YangBounds/
cp ../erkundung/steigung-bauplan/paket-c/SlopeDimensions.lean YangBounds/
cp ../erkundung/steigung-bauplan/paket-d/SlopeErrorSpace.lean YangBounds/
cp ../erkundung/steigung-bauplan/paket-e/SlopeMovingRelations1.lean YangBounds/
cp ../erkundung/steigung-bauplan/paket-e/SlopeMovingRelations2.lean YangBounds/
python3 - <<'PY'
from pathlib import Path
p = Path("YangBounds/SlopeDimensions.lean")
source = p.read_bytes()
marker = b"-- Kopie aus Paket D, bei der Integration zu entfernen.\n"
assert source.count(marker) == 2
for following in (b"/-- The slack in the dimension bound", b"/-- S-09."):
    start = source.index(marker)
    end = source.index(following, start)
    source = source[:start] + source[end:]
last_import = b"public import YangBounds.FamV0\n"
assert source.count(last_import) == 1
p.write_bytes(source.replace(last_import, last_import + b"public import YangBounds.SlopeErrorSpace\n"))
PY
sha256sum ../erkundung/steigung-bauplan/paket-{a/SlopePolynomial,b/SlopeFrame,c/SlopeDimensions,d/SlopeErrorSpace,e/SlopeMovingRelations1,e/SlopeMovingRelations2}.lean YangBounds/Slope{Polynomial,Frame,Dimensions,ErrorSpace,MovingRelations1,MovingRelations2}.lean
```

| Temporäre Datei in `lean/YangBounds/` | SHA-256 |
|---|---|
| `SlopePolynomial.lean` | `e4db8dd3292f573b42b433c28f283007d7a4cb9d7651978a86c2d32f0239c42d` |
| `SlopeFrame.lean` | `f32a01f9b4f1658c76b095431bcc92f51a7440165468ab8b04c47ce6618ca416` |
| `SlopeDimensions.lean` | `8c40912a400b90330f5b270432d281ffc60e1970fa6e8d4301663b923d47f3d8` |
| `SlopeErrorSpace.lean` | `f830efcb9976278a3b1d006b5b6f4037bb69d416c0681f5e0036a21b999b14c4` |
| `SlopeMovingRelations1.lean` | `ff999968ba60be21654392fd549b4c16e4a5fc12793cc6a8e50910c9f584b0ba` |
| `SlopeMovingRelations2.lean` | `6c92005d74b6eb51497bdf491cbb420c870b7c2ceeaec992661bdb7a365f9862` |

A, B, D und beide E-Dateien sind bytegleich mit ihren Vorlagen. Das Original aus C hat SHA-256 `2e2d21d7a2c34352ebc51faf182f621894f15f0d3296b356539f65ec57c0dc00`. Die mitgelieferte `SlopeDimensionsIntegrated.lean` ist bytegleich mit der gebauten C-Datei. Sie kann zur Wiederholung als `YangBounds/SlopeDimensions.lean` in die Projektkopie gelegt werden.

Der folgende Diff entstand im Arbeitscheckout mit `diff -U0 --label paket-c/SlopeDimensions.lean --label paket-f/SlopeDimensionsIntegrated.lean erkundung/steigung-bauplan/paket-c/SlopeDimensions.lean erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean` (Exitcode `1` für die angezeigte Änderung).

```diff
--- paket-c/SlopeDimensions.lean
+++ paket-f/SlopeDimensionsIntegrated.lean
@@ -5,0 +6 @@
+public import YangBounds.SlopeErrorSpace
@@ -42,7 +42,0 @@
--- Kopie aus Paket D, bei der Integration zu entfernen.
-/-- The dimension of `Kprime M` in excess of `S`. -/
-def g : ℤ := (finrank F (Kprime M) : ℤ) - finrank F S
-
-/-- The dimension of `Kpp M` in excess of `Kprime M` and the theta image. -/
-def d : ℤ := (finrank F (Kpp M) : ℤ) - finrank F (Kprime M) - finrank F (J30 M)
-
@@ -60,27 +53,0 @@
-
--- Kopie aus Paket D, bei der Integration zu entfernen.
-private theorem syzygy_span_le (hs : Scaled M) : S ≤ Kprime M := by
-  exact sup_le (sup_le (decomp_J_le_Kprime M hs) (S8.hyp_map_mul_le_Kprime M 1))
-    (S8.hyp_map_mul_le_Kprime M 2)
-
-/-- S-07. The image of the sum map is `S`, and its kernel on `J³` is `J³₀`. -/
-theorem syzygy_dimension (hs : Scaled M) :
-    S ≤ Kprime M ∧ finrank F (J30 M) + finrank F S = 3 * m := by
-  refine ⟨syzygy_span_le M hs, ?_⟩
-  have hImage : (cube (Jspace M)).map (syzMap M) = S := by
-    apply le_antisymm
-    · rintro _ ⟨j, hj, rfl⟩
-      rw [syzMap_apply]
-      have hj' := mem_cube.mp hj
-      exact Submodule.add_mem_sup (Submodule.add_mem_sup (hj' 0) ⟨j 1, hj' 1, rfl⟩)
-        ⟨j 2, hj' 2, rfl⟩
-    · intro x hx
-      unfold subP1 at hx
-      obtain ⟨x01, hx01, _, ⟨x₂, hx₂, rfl⟩, rfl⟩ := Submodule.mem_sup.mp hx
-      obtain ⟨x₀, hx₀, _, ⟨x₁, hx₁, rfl⟩, rfl⟩ := Submodule.mem_sup.mp hx01
-      refine ⟨![x₀, x₁, x₂], mem_cube.mpr (fun i => ?_), rfl⟩
-      fin_cases i <;> assumption
-  have h := YangN3Teil3.finrank_map_add_finrank_inf_ker (syzMap M) (cube (Jspace M))
-  change finrank F ((cube (Jspace M)).map (syzMap M)) + finrank F (J30 M) = _ at h
-  rw [hImage, j30_finrank_cube, S8.finrank_Jspace, add_comm] at h
-  exact h
```

Der gemeinsame Bau lief in einem Aufruf mit Exitcode `0`. Lake meldete Linterwarnungen in Bestandssätzen und den unbenutzten Signaturparameter `hsM` in S-20.

```sh
lake build +YangBounds.SlopePolynomial +YangBounds.SlopeFrame +YangBounds.SlopeDimensions +YangBounds.SlopeErrorSpace +YangBounds.SlopeMovingRelations1 +YangBounds.SlopeMovingRelations2
```

Die Axiomausgabe stammt aus folgendem gemeinsamen Importlauf mit Exitcode `0`.

```sh
lake env lean --stdin <<'LEAN'
import YangBounds.SlopePolynomial
import YangBounds.SlopeFrame
import YangBounds.SlopeDimensions
import YangBounds.SlopeErrorSpace
import YangBounds.SlopeMovingRelations1
import YangBounds.SlopeMovingRelations2

#print axioms YangBounds.Slope.exists_parameter_derivation
#print axioms YangBounds.Slope.exists_moving_frame
#print axioms YangBounds.Slope.koszul_defects_nonneg
#print axioms YangBounds.Slope.slope_dimension_identities
#print axioms YangBounds.Slope.error_space_dimension
#print axioms YangBounds.Slope.moving_frame_dimension_bound
LEAN
```

```text
'YangBounds.Slope.exists_parameter_derivation' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.exists_moving_frame' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.koszul_defects_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.slope_dimension_identities' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.error_space_dimension' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.moving_frame_dimension_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Aussagen aus Paket F

| Aussage | Lean-Name | Stand |
|---|---|---|
| S-21 | `YangBounds.Slope.length_of_dimension_bounds` | Ganzzahlarithmetik vollständig |
| S-22 | `YangBounds.Slope.scaled_length_bound` | Längenschranke für skalierte Verfahren vollständig |
| S-23 | `YangBounds.Slope.algorithm_length_bound` | Längenschranke für beliebige Verfahren vollständig |
| S-24 | `YangBounds.Slope.rank_lower_bound` | Tensorrangschranke in `YangBounds` vollständig |
| S-25 | `MatMulRank.rank_three_two_slope_lower_bound` | Lösungsbeweis über die Rangbrücke und separate, zeichengleiche Aussagen-Datei |

- **S-21.** Aus den beiden Fehlerabschätzungen folgt `5s ≤ 90(g + d)`. Mit der zweiten Dimensionsgleichung folgt die Zwischenabschätzung für `3m`. Die erste Dimensionsgleichung gibt `g + 2d ≤ x`. Damit wird die rechte Seite durch `88x` beschränkt und die Formel für `x` liefert die Längenschranke. Die gesamte Rechnung findet in `ℤ` statt.
- **S-22.** S-05 liefert ein einziges skaliertes Verfahren `M` im bewegten Rahmen. S-08, S-09, S-13 und S-20 werden alle für dieses `M` eingesetzt. Die Injektivität der Körpereinbettung transportiert die Nichtnullheit der Zwei. Nach S-21 wird die Ungleichung nach `ℕ` zurückgecastet.
- **S-23 und S-24.** Über `RatFunc K` liefert der Bestandsrahmen nach dem Entfernen der Nullformen ein skaliertes Verfahren. S-22 verwendet darüber seinen eigenen rationalen Parameter. Die Längenmonotonie überträgt die Schranke auf das Ausgangsverfahren. `YangBounds.tensorRank_attained` liefert schließlich das Verfahren minimaler Länge.
- **S-25.** Die Lösungsdatei verwendet `MatMulRank.Definitions` und `MatMulRank.tensorRank_eq_yangBounds` aus `MatMulRank.Solution`. Der Satzkopf ist bytegleich mit dem aus der Aussagen-Datei. Die beiden Dateien werden in getrennten Lean-Umgebungen geladen. [Bauplan, Abschnitt 1](../bauplan.md#1-aussagen-datei-im-entwurf) · [Längen- und Rangbeweise](SlopeBound.lean) · [Lösungsdatei](SolutionSlope.lean)

Ein Bytevergleich aus Python (Exitcode `0`) bestätigte `ChallengeSlope.lean` als exakte Extraktion des Lean-Blocks aus Abschnitt 1. Beide haben SHA-256 `1c94f66e10126b8d91bd965beb5c767e8d45846f780eaed87de5e17b60b4c5b9`. Der Vergleich des Blocks von `-- BEGIN SHARED DEFINITIONS` bis einschließlich `-- END SHARED DEFINITIONS` mit `lean/MatMulRank/Challenge328.lean` und `lean/MatMulRank/Definitions.lean` ergab Bytegleichheit. Der gemeinsame Block hat SHA-256 `9adb1396197999ae47594f42cf24aace40d942f56286dbce8bd5d1d47f74ec8a`.

## Lean-Lauf für Paket F

`lake build +YangBounds.FamFrame +MatMulRank.Solution` baute die zusätzlichen Bestandsimporte mit Exitcode `0`. Die folgenden Kopierbefehle und der Paketbau endeten jeweils mit Exitcode `0`.

```sh
cp ../erkundung/steigung-bauplan/paket-f/SlopeBound.lean YangBounds/
cp ../erkundung/steigung-bauplan/paket-f/ChallengeSlope.lean MatMulRank/
cp ../erkundung/steigung-bauplan/paket-f/SolutionSlope.lean MatMulRank/
lake build +YangBounds.SlopeBound +MatMulRank.ChallengeSlope +MatMulRank.SolutionSlope
```

Der Paketbau meldete Linterwarnungen in Bestandsdateien und zum unbenutzten Parameter `hg` in S-21. `hg` bleibt Teil der angegebenen Signatur. `ChallengeSlope.lean` meldete das im Bauplan vorgesehene `sorry` am Satzplatz. Die übrigen gelieferten Lean-Dateien enthalten kein `sorry`. Es gibt kein `native_decide` und keine neuen Axiome.

Vollständige Ausgabe der `#print axioms`-Anweisungen aus `SlopeBound.lean` und `SolutionSlope.lean`.

```text
'YangBounds.Slope.length_of_dimension_bounds' depends on axioms: [propext, Quot.sound]
'YangBounds.Slope.scaled_length_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.algorithm_length_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.rank_lower_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.rank_three_two_slope_lower_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Die beiden separaten Importläufe und der Vergleich der `#check`-Ausgaben endeten mit Exitcode `0`.

```bash
for slope_module in ChallengeSlope SolutionSlope; do
  lake env lean --stdin > "/tmp/matmul-slope-$slope_module.print" <<LEAN
import MatMulRank.$slope_module
#check MatMulRank.rank_three_two_slope_lower_bound
#print axioms MatMulRank.rank_three_two_slope_lower_bound
LEAN
  cat "/tmp/matmul-slope-$slope_module.print"
done
cmp <(sed '/depends on axioms/,$d' /tmp/matmul-slope-ChallengeSlope.print) \
    <(sed '/depends on axioms/,$d' /tmp/matmul-slope-SolutionSlope.print)
```

Beide `#check`-Ausgaben lauteten gleich.

```text
MatMulRank.rank_three_two_slope_lower_bound.{u} (K : Type u) [Field K] (hTwo : 2 ≠ 0) (m : ℕ) :
  2115 * m ≤ 440 * MatMulRank.tensorRank K 3 2 m
```

Axiomausgabe für den separaten Satzplatz aus `ChallengeSlope.lean`.

```text
'MatMulRank.rank_three_two_slope_lower_bound' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
```

Abschließende `cmp`-Vergleiche der vier gebauten Dateien aus F mit ihren Lieferdateien und von `lakefile.toml` sowie `lake-manifest.json` mit dem Arbeitscheckout endeten jeweils mit Exitcode `0`.

## Nicht ausgeführt

Vollständiger Projektbau, separater GitHub-Actions-Lauf, Palomar-Comparator, Zweitlauf mit `leanchecker` und dauerhafte Einbindung in das Lake-Projekt.
