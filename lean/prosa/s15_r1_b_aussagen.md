# S15-R1-B: Aussagen-Datei für das Bündel 63/13

Auftrag S15-R1-B der Stufe 15 (Protokoll 0.17, Abschnitt 3, Stufe 15, Absätze „Ziel“, „Charakteristik 2“, „Neue Dateien“). Lean-Auftrag, Pull Request an den Sammelzweig `stufe15`. Dieser Bericht setzt keinen Status.

## Geänderte Dateien

- neu: `lean/MatMulRank/ChallengeBundle6313.lean` (Aussagen-Datei)
- geändert: `.github/workflows/lean-project.yml`, Schritt „Shared definitions of all statement files and Solution are identical“: die neue Datei steht in beiden Schleifen (Marker-Zählung und Vergleich von Block und Kopf mit `MatMulRank/Definitions.lean`), der Schrittname nennt S15-R1-B, die Schlusszeile sagt „eight statement files“.
- neu: dieser Bericht.

Nicht geändert: die sieben vorhandenen Aussagen-Dateien, alle übrigen Dateien unter `lean/`, `erkundung/`, `main`.

## Aussagen-Datei

SHA-256 von `lean/MatMulRank/ChallengeBundle6313.lean`:

`6646fdec54960019288b93f25ec8865299d35cc2874d45ae69fbf10a45af40e2`

Aufbau nach dem Muster von `lean/MatMulRank/ChallengeBundle.lean`:

- Kopf (Zeilen bis `@[expose] public section`) zeichengleich mit `ChallengeBundle.lean` und `Definitions.lean`; Importe nur aus Mathlib (`Mathlib.Algebra.Field.Defs`, `Mathlib.Algebra.Module.LinearMap.Defs`, `Mathlib.Data.Matrix.Mul`, `Mathlib.Order.Lattice.Nat`).
- Block der gemeinsamen Definitionen (`-- BEGIN SHARED DEFINITIONS` bis `-- END SHARED DEFINITIONS`) zeichengleich; lokal mit `diff` gegen `MatMulRank/Definitions.lean` verglichen, ohne Unterschied.
- Genau zwei Sätze im Namensraum `MatMulRank`, beide mit `sorry`:

```lean
theorem rank_three_two_yang_plus_one (K : Type u) [Field K] (m : ℕ) (hm : 12 ≤ m) :
    24 * m + 7 ≤ 5 * tensorRank K 3 2 m := by
  sorry

theorem rank_three_two_slope_63_13 (K : Type u) [Field K] (m : ℕ) :
    63 * m ≤ 13 * tensorRank K 3 2 m := by
  sorry
```

  Der erste Satz samt Docstring ist zeichengleich aus `ChallengeBundle.lean` übernommen. Der zweite ersetzt dort den Satz zu 1647/340; sein Docstring ist nach demselben Muster geschrieben.
- Keine Annahme an die Charakteristik: weder eine Voraussetzung (etwa `(2 : K) ≠ 0`) noch eine Instanz (`CharP`, `Fact`, `CharZero`). Die einzigen Klassen-Argumente sind `[Field K]`.
- Der Modul-Docstring ist der von `ChallengeBundle.lean` mit drei Änderungen: Musterverweis auf `ChallengeBundle.lean`, Liste der Dateien mit gleichem Block um `ChallengeSlope40283.lean` und `ChallengeBundle.lean` ergänzt, zweiter Anspruch zu 63/13, dazu „characteristic 2 is included“.

`diff lean/MatMulRank/ChallengeBundle.lean lean/MatMulRank/ChallengeBundle6313.lean` zeigt nur diese Stellen (Docstring Zeilen 13 bis 17, 37 bis 38, 42 bis 44, zweiter Satz Zeilen 104 bis 108).

## Offener Punkt für den Orchestrator

`.github/scripts/lean_report.py` führt die Aussagen-Dateien in `CHALLENGE_FILES`. Die neue Datei steht dort nicht, denn der Auftrag nennt nur den Workflow. Folge: Der Schritt „Report sorry“ zählt die zwei gewollten `sorry` der neuen Datei als offene `sorry` (Warnung, kein Abbruch des Laufs). Die Ergänzung von `CHALLENGE_FILES` um `MatMulRank/ChallengeBundle6313.lean` gehört zu dem Auftrag, der nach Protokoll ohnehin `lean_report.py` für die Lösungsdatei anpasst, oder wird eigens vergeben.

## Bau

Lean lief in dieser Sitzung nicht lokal (keine Toolchain installiert). Gebaut wird in Actions auf dem Pull Request an `stufe15`; Lauf und Job stehen unten.

Workflow „Lean build (own project lean/)“, Lauf 48075583580 (Nummer 539), Job 147509560283 „Build lean/ and report axioms“, auf Commit `e5477e838f5b7b298dbaf37ab05f8060c430d99f`, Ergebnis success.

- Blockvergleich: `MatMulRank/ChallengeBundle6313.lean: shared definitions and imports identical (33 block lines)`, Schlusszeile `shared definitions and imports identical in all eight statement files`.
- Bau: `Built MatMulRank.ChallengeBundle6313`, Warnungen `declaration uses sorry` nur an den zwei gewollten Stellen (Zeilen 100 und 107 der Datei, die beiden Sätze).
- Sorry-Bericht: Wie oben unter „Offener Punkt“ beschrieben, zählt er genau diese zwei gewollten Stellen (Deklarationen Zeilen 100 und 107, Token Zeilen 102 und 109) als offen, weil die Datei nicht in `CHALLENGE_FILES` steht. Sonst keine `sorry` außerhalb der Aussagen-Dateien.

Der Commit mit diesem Nachtrag ändert nur den Bericht; sein Lauf steht im Pull Request.
