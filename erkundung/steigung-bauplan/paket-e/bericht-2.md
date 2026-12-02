Außerhalb der Stufen, ungeprüft, kein Status.

# Differenzierte Fehlerabbildungen im bewegten Rahmen

Die Aussagen verwenden denselben Rahmen `hm : Moves alg M` über `F = RatFunc k` und denselben Fehlerraum `E M` wie der erste Teil von Paket E. Die erste Richtung hat den Index `0 : Fin 2` und entspricht der Zeile eins. [Bauplan, Abschnitte 5 und 6](../bauplan.md#die-sechs-rangkosten-über-f) · [Bericht zum ersten Teil](bericht-1.md)

## Aussagen

| Aussage | Name in `YangBounds.Slope` | Stand |
|---|---|---|
| S-18 | `dotted_error_maps` | Beide Abbildungen mit den verlangten Wertgleichungen und Linearität über `F` vollständig |
| S-19 | `second_error_kernel_bot` | Nullkern des Produkts für Abbildungen mit den Wertgleichungen aus S-18 und `(2 : F) ≠ 0` vollständig |
| S-20 | `moving_frame_dimension_bound` | `finrank F (V0 M) ≤ 6 * finrank F (E M)` mit `hsM : Scaled M` und `(2 : F) ≠ 0` vollständig |

- **S-18.** S-17 liefert für beide differenzierten Vektoren die Subtypzeugnisse in `f0N M`. Bei der Skalarmultiplikation mit beliebigem `a : RatFunc k` erzeugt die Leibnizregel jeweils einen Zusatzterm mit Faktor `D a`. Die erste Komponente der ursprünglichen Fehlerabbildung verschwindet sowohl auf `Q H` als auch auf `Q (K₁ H) = a₁ Q H`, weil `H ∈ W` gilt. Nach Anwenden von `errorInE M 0` bleibt damit genau der mit `a` skalierte Wert.
- **S-19.** S-04 mit Jetordnung eins liefert die Ableitungsformel für jedes der beiden Produkte in `R`. Im Produktkern verschwinden nach S-17 und S-14 die ersten Jets auf den differenzierten Paaren. Damit verschwinden die zweiten Jets beider ursprünglichen Paare. S-01 ergibt koordinatenweise beide Polynomidentitäten, und S-15 ergibt `H = 0`.
- **S-20.** `exists_parameter_derivation` aus Paket A liefert `D` und `D (z k) = 1`. Rang-Nullität und S-19 geben `dim W ≤ dim (E × E) = 2 * dim E`. Mit S-16 folgt die Schranke. `hsM` bleibt als expliziter Parameter gemäß Bauplan erhalten. Für den Beweis genügen die Rahmenidentitäten aus `hm`. [SlopeMovingRelations2.lean](SlopeMovingRelations2.lean)

## Lean-Lauf

Grundlage war `main` bei `b46e643ba955eb1ac3c6f5d88972edd4fb014797`. Die Befehle liefen aus `lean/` der separaten Projektkopie aus dem ersten Teil. Zur Kontrolle der Basisdateien endete `git diff --exit-code c7bae481c806ca2b8b084131e9116aa0ae4fee30 origin/main -- lean` im Arbeitscheckout mit Exitcode `0`. `../erkundung` in der Projektkopie verweist auf den Arbeitscheckout. Ein abschließender Bytevergleich der beiden Lake-Konfigurationsdateien mit dem Arbeitscheckout endete jeweils mit Exitcode `0`.

Die folgenden Kopier- und Prüfsummenbefehle endeten jeweils mit Exitcode `0`. Die vier Dateien wurden ausschließlich in der Projektkopie unter `lean/YangBounds/` abgelegt.

```bash
cp ../erkundung/steigung-bauplan/paket-a/SlopePolynomial.lean YangBounds/SlopePolynomial.lean
cp ../erkundung/steigung-bauplan/paket-b/SlopeFrame.lean YangBounds/SlopeFrame.lean
cp ../erkundung/steigung-bauplan/paket-d/SlopeErrorSpace.lean YangBounds/SlopeErrorSpace.lean
cp ../erkundung/steigung-bauplan/paket-e/SlopeMovingRelations1.lean YangBounds/SlopeMovingRelations1.lean
sha256sum ../erkundung/steigung-bauplan/paket-{a/SlopePolynomial,b/SlopeFrame,d/SlopeErrorSpace,e/SlopeMovingRelations1}.lean YangBounds/Slope{Polynomial,Frame,ErrorSpace,MovingRelations1}.lean
```

| Datei | SHA-256 des Originals und der Kopie |
|---|---|
| `SlopePolynomial.lean` | `e4db8dd3292f573b42b433c28f283007d7a4cb9d7651978a86c2d32f0239c42d` |
| `SlopeFrame.lean` | `f32a01f9b4f1658c76b095431bcc92f51a7440165468ab8b04c47ce6618ca416` |
| `SlopeErrorSpace.lean` | `f830efcb9976278a3b1d006b5b6f4037bb69d416c0681f5e0036a21b999b14c4` |
| `SlopeMovingRelations1.lean` | `ff999968ba60be21654392fd549b4c16e4a5fc12793cc6a8e50910c9f584b0ba` |

- `lake env lean --version` endete mit Exitcode `0` und meldete `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`.
- `git -C .lake/packages/mathlib rev-parse HEAD` und `git -C .lake/packages/mathlib describe --tags --exact-match HEAD` endeten jeweils mit Exitcode `0`. Mathlib war auf `v4.36.0` bei `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` ausgecheckt.
- `lake build +YangBounds.SlopePolynomial +YangBounds.SlopeFrame +YangBounds.SlopeErrorSpace +YangBounds.SlopeMovingRelations1` endete mit Exitcode `0`. Der Bau meldete Linterwarnungen in Bestandsdateien.
- Der abschließende Dateilauf endete mit Exitcode `0`. Der Linter meldete, dass der laut Bauplan gebundene Parameter `hsM` im Beweis von S-20 nicht verwendet wird.

```sh
lake env lean ../erkundung/steigung-bauplan/paket-e/SlopeMovingRelations2.lean
```

Vollständige Ausgabe der `#print axioms`-Anweisungen.

```text
'YangBounds.Slope.dotted_error_maps' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.second_error_kernel_bot' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.moving_frame_dimension_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Die Datei enthält kein `sorry`, kein `native_decide` und keine neuen Axiome.

## Nicht ausgeführt

Die Zusammensetzung mit Paket F, der Rangschluss, der vollständige Projektbau, ein separater GitHub-Actions-Lauf für die Paketdatei, Comparator, Zweitlauf mit `leanchecker` und dauerhafte Integration in das Lake-Projekt.
