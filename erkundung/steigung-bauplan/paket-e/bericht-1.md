Außerhalb der Stufen, ungeprüft, kein Status.

# Bewegte Relationen und ihre ersten Ableitungen

Die vier Sätze gelten für `hm : Moves alg M` des bewegten Rahmens über `F = RatFunc k`. Ein Richtungsindex `i : Fin 2` verwendet die Zeile `i.succ : Fin 3`. Damit ist in S-15 `R alg 0` die Relation für Zeile eins. Die in S-14 verwendete Abbildung `errorMap M i` aus Paket D ist für `i = 0` bzw. `i = 1` definitionsgemäß `u₁ M` bzw. `u₂ M`. [Bauplan, Abschnitte 5 und 6](../bauplan.md#die-sechs-rangkosten-über-f)

## Aussagen

| Aussage | Name in `YangBounds.Slope` | Stand |
|---|---|---|
| S-14 | `relation_jets` | Gradgrenze, Äquivalenz für den Wert und Formel für den ersten Jet vollständig |
| S-15 | `identical_chain_zero` | Schluss auf `H = 0` aus beiden Polynomidentitäten und `Q alg H ∈ f0N M` vollständig |
| S-16 | `first_error_kernel` | Dimensionsgleichheit, Rangabschätzung und beide Paare verschwindender Jets vollständig |
| S-17 | `dotted_relations` | Beide Familien differenzierter Relationen und beide Zugehörigkeiten zu `f0N M` vollständig |

- **S-14.** `R` bildet die Differenz der Produkte zweier affiner Polynome. Bei der Auswertung wird der Faktor `shearedA alg 0 t` mit der Nichtnullheit aus `Moves` gekürzt. Für die partielle Ableitung ersetzt S-06 die beiden `π`-Werte durch `pLinear`. Mit der ersten Komponente von `Fl` ergibt sich der Faktor `-shearedA alg 0` vor dem Fehler.
- **S-15.** Wo `c M 1 t ≠ 0` gilt, ist nach S-06 die Determinante aus S-02 ungleich null. S-02 liefert dort `Q_X H = 0` als Polynom, also `Q alg H t = 0`. Wo `c M 1 t = 0` gilt, verschwindet das Produkt direkt. D4 auf `f0N M` und die Injektivität von `Q alg` liefern den Schluss.
- **S-16.** `V alg M` ist der Rückzug von `V0 M` entlang `Q alg`. Die Inverse der linearen Koordinatenisomorphie definiert `K hm i` und `L hm i`. Die Fehlerabbildung hat den Zielraum `(Fin 2 → E M) × (Fin 2 → E M)`. Rang-Nullität gibt `dim V₀ ≤ dim W + 4 * dim E`. Auf dem Kern `W alg M` der Fehlerabbildung liefert S-14 die beiden `ZeroFirstJets` pro Richtung.
- **S-17.** Die festen Koeffizienten von `R` werden auf `Fin m ⊕ Fin m` als Polynome über `k` geschrieben. S-04 mit Jetordnung null verwendet die Parameter `D` und `hz : D (z k) = 1`. Das Verschwinden der ersten beiden Jets auf `W` lässt den Nulljet auf dem differenzierten Paar übrig. S-14 übersetzt ihn in die Koordinatenrelationen. Für jedes der beiden differenzierten Anfangsbilder liegen das Bild selbst und seine Produkte mit `a₁` und `a₂` in `Jspace M`. Die Produkte sind nach den jeweiligen Relationen wieder Bilder unter `Q alg`. Das liefert beide Zugehörigkeiten zu `f0N M`. [SlopeMovingRelations1.lean](SlopeMovingRelations1.lean)

## Lean-Lauf

Grundlage war `main` bei `dc289b366ff849c106bccefaf6a612164d49195f`. Die Befehle liefen aus `lean/` einer separaten Projektkopie. Der vorhandene Stand der Kopie stimmte unter `lean/` mit dieser Basis überein. Das bestätigte `git diff --exit-code c7bae481c806ca2b8b084131e9116aa0ae4fee30 origin/main -- lean` im Arbeitscheckout mit Exitcode `0`. `../erkundung` in der Projektkopie verweist auf den Arbeitscheckout. Die beiden Lake-Konfigurationsdateien waren dort beim abschließenden Bytevergleich mit dem Arbeitscheckout identisch.

Die drei Kopierbefehle und die Prüfsummenabfrage endeten jeweils mit Exitcode `0`.

```bash
cp ../erkundung/steigung-bauplan/paket-a/SlopePolynomial.lean YangBounds/SlopePolynomial.lean
cp ../erkundung/steigung-bauplan/paket-b/SlopeFrame.lean YangBounds/SlopeFrame.lean
cp ../erkundung/steigung-bauplan/paket-d/SlopeErrorSpace.lean YangBounds/SlopeErrorSpace.lean
sha256sum ../erkundung/steigung-bauplan/paket-{a/SlopePolynomial,b/SlopeFrame,d/SlopeErrorSpace}.lean YangBounds/Slope{Polynomial,Frame,ErrorSpace}.lean
```

| Datei | SHA-256 des Originals und der Kopie |
|---|---|
| `SlopePolynomial.lean` | `e4db8dd3292f573b42b433c28f283007d7a4cb9d7651978a86c2d32f0239c42d` |
| `SlopeFrame.lean` | `f32a01f9b4f1658c76b095431bcc92f51a7440165468ab8b04c47ce6618ca416` |
| `SlopeErrorSpace.lean` | `f830efcb9976278a3b1d006b5b6f4037bb69d416c0681f5e0036a21b999b14c4` |

- `lake env lean --version` endete mit Exitcode `0` und meldete `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`.
- `git -C .lake/packages/mathlib rev-parse HEAD` und `git -C .lake/packages/mathlib describe --tags --exact-match HEAD` endeten jeweils mit Exitcode `0`. Mathlib war auf `v4.36.0` bei `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` ausgecheckt.
- `lake exe cache get Mathlib.Algebra.Polynomial.Taylor Mathlib.FieldTheory.RatFunc.AsPolynomial Mathlib.RingTheory.Derivation.Basic Mathlib.Tactic.FieldSimp` endete mit Exitcode `0` und ergänzte den vorhandenen Mathlib-Cache.
- `lake build +YangBounds.SlopePolynomial +YangBounds.SlopeFrame +YangBounds.SlopeErrorSpace +YangBounds.FamV0` endete mit Exitcode `0`. Der Bau meldete Linterwarnungen in Bestandsdateien.

Der abschließende Dateilauf endete mit Exitcode `0`.

```sh
lake env lean ../erkundung/steigung-bauplan/paket-e/SlopeMovingRelations1.lean
```

Vollständige Ausgabe der `#print axioms`-Anweisungen.

```text
'YangBounds.Slope.relation_jets' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.identical_chain_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.first_error_kernel' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.dotted_relations' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Die Datei enthält kein `sorry`, kein `native_decide` und keine neuen Axiome.

## Nicht ausgeführt

S-18 bis S-20, der Rangschluss, der vollständige Projektbau, ein separater GitHub-Actions-Lauf für die Paketdatei, Comparator, Zweitlauf mit `leanchecker` und dauerhafte Integration in das Lake-Projekt.
