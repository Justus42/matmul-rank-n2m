Außerhalb der Stufen, ungeprüft, kein Status.

# F108 über GF(3) in Lean

## Auftrag und Grundlage

Auftrag außerhalb der Stufen: Analog zu F27 einen Satz `tensorRank K 3 2 99 ≤ 486` für jeden Körper der Charakteristik 3, gestützt auf das Codex-Zertifikat `erkundung/steigung-fuenf/pappus/3x2x99-r486-gf3-codex.json` (SHA-256 `6b14c27cd5245ce7cdb06e85ce01a0ce72e6ab7f9a7f6110ea3c1cc5aa6da392`), und damit neue Fassungen der Sätze zum großen Block unter der Annahme `∃ a : K, a ≠ 0 ∧ a ≠ 1`.

Grundlage laut Auftrag ist `main` nach dem Merge von PR #1045 und #1046. Beim Start war #1046 noch offen. Dieser Zweig enthält deshalb einen Merge des Zweigs `claude/nice-fermat-bas3vg` (Kopf `706ef13`) auf `main` (`451bf5a`). Der einzige Konflikt lag in `paket-a9-module.txt`: Beide Blöcke (Schlusssätze über eine Rangdefinition aus `main`, großer Block aus #1046) bleiben in dieser Reihenfolge stehen. Wird #1046 vorher gemergt, entfällt dieser Teil des Diffs.

## Neue Dateien

Alle unter `erkundung/steigung-150-31/lean/paket-pappus/`. Vorhandene Dateien sind unverändert, außer drei neuen Zeilen (mit Kommentarzeile) am Ende von `erkundung/steigung-150-31/lean/paket-a9-module.txt`.

| Datei | Zeilen | Inhalt |
|---|---:|---|
| `generate_f108_three.py` | 167 | Generator und Rückleser, prüft den SHA-256 der Quelle |
| `PappusData99Gf3.lean` | 498 | `gf3_99 : List Term`, 486 Terme |
| `PappusCheck99Gf3.lean` | 579 | 108 Kernprüfungen `decide +kernel`, zusammengesetzt zu `gf3_99_check` |
| `PappusLift99Three.lean` | 79 | Hauptsätze |

Jede `.lean`-Datei beginnt mit `module`. Kein `sorry`, kein `native_decide`.

## Weg

**gerechnet (Programm)** — `generate_f108_three.py` prüft den SHA-256 der Quelle, das Format (3, 2, 99, 486, `GF(3)`), die Matrixgrößen und dass jeder Eintrag in {0, 1, 2} liegt. Es kodiert jede Matrix zeilenweise als Ziffern zur Basis 3, erste Ziffer an der niedrigsten Stelle (die Kodierung von `gf3Ops` wie bei F27), schreibt `PappusData99Gf3.lean` und liest die Datei zurück. Ausgabe:

```text
3x2x99-r486-gf3-codex.json: 486 terms, 243486 coefficients match
PappusCheck99Gf3.lean: 108 chunks of 11 columns
```

`python3 -I generate_f108_three.py --check` liefert dieselbe Ausgabe, ohne zu schreiben.

**gerechnet (Programm)** — `PappusCheck99Gf3.lean` hat denselben Aufbau wie `PappusCheck99Three.lean`, mit `gf3Ops` statt `polyModOps 3 7 three99Target`: je ein `decide +kernel` pro Eingang (i, j), Zeile k und Block von 11 Spalten, zusammengesetzt mit `check_of_chunks` aus `PappusSplit.lean` zu

```lean
theorem gf3_99_check : check gf3Ops 99 gf3_99 = true
```

**hergeleitet (Lean)** — Wie bei F27 (`PappusThree.lean`, `three_cast_sound`) wird das in `ZMod 3` geprüfte Verfahren entlang `ZMod.castHom` in jeden Körper der Charakteristik 3 übertragen. Für `rank99_upper_of_third` wird nach der Charakteristik unterschieden: Charakteristik 3 nutzt das neue Zertifikat; Charakteristik 2 nutzt `rank99_upper_of_fourth` aus `PappusLift99.lean`, denn dort folgt `a ≠ -1` aus `a ≠ 1`; sonst das rationale Zertifikat `q99` mit `pair_sound`. Die Steigungsschranke folgt wie in `PappusLift99.lean` aus der Subadditivität.

## Satzköpfe

```lean
theorem rank99_upper_three (K : Type*) [Field K] [CharP K 3] :
    tensorRank K 3 2 99 ≤ 486

theorem rank99_upper_of_third (K : Type*) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    tensorRank K 3 2 99 ≤ 486

theorem rank99_bounds_of_third (K : Type*) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    477 ≤ tensorRank K 3 2 99 ∧ tensorRank K 3 2 99 ≤ 486

theorem rankSlope_upper_54_11 (K : Type u) [Field K]
    (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) : rankSlope K ≤ 54 / 11

theorem rankSlope_bounds_54_11 (K : Type u) [Field K]
    (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    558 / 115 ≤ rankSlope K ∧ rankSlope K ≤ 54 / 11
```

Die Annahme `∃ a : K, a ≠ 0 ∧ a ≠ 1` schließt genau 𝔽₂ aus.

## Actions und Axiome

Endstand der Lean-Dateien: Commit `13dd609` (danach ändert sich nur dieser Bericht). Lauf des Workflows „Lean build (erkundung packages paket-a9)“, ausgelöst per `workflow_dispatch` auf diesem Zweig:

https://github.com/Justus42/matmul-rank-n2m/actions/runs/49083799099

Alle Schritte erfolgreich (Bau, Prüfung auf `sorry`, Axiombericht), Dauer rund 35 Minuten. Bauzeiten aus dem Log:

```text
✔ Built YangBounds.PappusData99Gf3 (3.2s)
✔ Built YangBounds.PappusCheck99Gf3 (419s)
ℹ Built YangBounds.PappusLift99Three (1.4s)
```

Ausgabe von `#print axioms` in `PappusLift99Three.lean`:

```text
'MatMulRank.Pappus.rank99_upper_three' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rank99_upper_of_third' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rank99_bounds_of_third' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rankSlope_upper_54_11' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.Pappus.rankSlope_bounds_54_11' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Axiomscan des Workflows: `gf3_99_check` hängt an `propext, Quot.sound`, die 108 Teilprüfungen `gf3_99_i_j_k_c` an `propext`. Alle Sätze der drei neuen Module sind im Bericht des Workflows als Standard markiert.

Verlauf: Ein erster Lauf (https://github.com/Justus42/matmul-rank-n2m/actions/runs/49081117315, Commit `2fd10c6`) scheiterte nicht an den neuen Dateien (`PappusCheck99Gf3` baute dort in 365 s), sondern an `PappusLift99.lean` aus #1046 (falsche Identität im Fall 𝔽₃(t), Rekursionstiefe). Nach Übernahme des Korrektur-Commits `e2abd78` aus #1046 setzt `PappusLift99Three.lean` wie dieser `set_option maxRecDepth 100000` vor den beiden Sätzen, die `algorithm` aufrufen.

## Nicht geleistet

- Kein lokaler Lean-Lauf: Der Download der Lean-Toolchain wurde vom Proxy dieser Umgebung abgewiesen. Maßgeblich ist der Actions-Lauf.
- Keine Prüfung nach Abschnitt 5. Keine Aussage über Minimalität von 486.
