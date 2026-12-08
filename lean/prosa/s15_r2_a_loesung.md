# S15-R2-A: Lösungsdatei, Comparator-Konfiguration und Probe für das Bündel 63/13

Auftrag S15-R2-A, Stufe 15, Runde 2, Lean-Auftrag (Protokoll 0.17, Abschnitt 3, Stufe 15, Absätze „Ziel“, „Charakteristik 2“, „Neue Dateien“, „Schlusslauf“). Pull Request 735 an den Sammelzweig `stufe15`, Zweig `claude/project-thread-j13as8`. Ausgangsstand: Kopf von `stufe15` bei `bdeedbd` (Merge von Pull Request 730).

Dieser Bericht setzt keinen Status. Er nennt, was getan wurde und was die Läufe in Actions ausgeben.

## 1. Gelesen

`PROTOKOLL.md` auf `main` (Version 0.17, Abschnitt 3, Stufe 15), `CLAUDE.md`, `lean/MatMulRank/SolutionBundle.lean` (Muster), `lean/MatMulRank/ChallengeBundle6313.lean`, `lean/comparatorBundle.json`, den Endsatz in `lean/YangBounds/SlopeSixtyThreeFinal.lean` (Zeilen 293–296), `tensorRank_eq_yangBounds` in `lean/MatMulRank/Solution.lean`, `yang_plus_one_from_twelve` in `lean/MatMulRank/YangPlusOneBundle.lean`, die Workflows `lean-project.yml`, `comparator.yml`, `zweitlauf.yml`, `.github/scripts/lean_report.py`, `.github/scripts/s14_probe.lean` und den Bericht `lean/prosa/s15_r1_a_portierung.md`.

## 2. Neue und geänderte Dateien

| Datei | Art | SHA-256 auf `0b767cf` |
|---|---|---|
| `lean/MatMulRank/SolutionBundle6313.lean` | neu | `bd0e64d948823826810f6a35c63dd5a42a472cb9cb2dc7e6e0399d1faf3ea31d` |
| `lean/comparatorBundle6313.json` | neu | `f2a19f9efe635d3251207725ebf49f23806d201aaaac401bb4706ac6f552b3b2` |
| `.github/scripts/s15_probe.lean` | neu | `74c0587ac6ab5bd6d66925dc4efdb27fdecc9bf954dea5661ca7f42fd99eb408` |
| `.github/workflows/comparator.yml` | geändert | |
| `.github/workflows/lean-project.yml` | geändert | |
| `.github/workflows/zweitlauf.yml` | geändert | |
| `.github/scripts/lean_report.py` | geändert | |

Unverändert: alle übrigen Dateien unter `lean/`, darunter die Aussagen-Datei `ChallengeBundle6313.lean` (SHA-256 `6646fdec54960019288b93f25ec8865299d35cc2874d45ae69fbf10a45af40e2`, so auch im Comparator-Log), `SolutionBundle.lean`, `YangPlusOneBundle.lean` und die sechs portierten Dateien. Nichts unter `erkundung/`, nichts auf `main`.

### 2.1 Lösungsdatei

Importe genau: `MatMulRank.Definitions`, `MatMulRank.Solution`, `MatMulRank.YangPlusOneBundle`, `YangBounds.SlopeSixtyThreeFinal` (je `public import`, Kopf wie `SolutionBundle.lean`). Nicht importiert: `MatMulRank.SolutionBundle`, `MatMulRank.ChallengeBundle6313`.

```lean
theorem rank_three_two_yang_plus_one (K : Type u) [Field K] (m : ℕ) (hm : 12 ≤ m) :
    24 * m + 7 ≤ 5 * tensorRank K 3 2 m :=
  yang_plus_one_from_twelve K m hm

theorem rank_three_two_slope_63_13 (K : Type u) [Field K] (m : ℕ) :
    63 * m ≤ 13 * tensorRank K 3 2 m := by
  rw [tensorRank_eq_yangBounds]
  exact YangBounds.lower_bound_slope_63_13 K m
```

Mehr enthalten die Beweise nicht. Am Ende stehen, wie in `SolutionBundle.lean`, zwei Zeilen `#print axioms`.

### 2.2 Comparator

`lean/comparatorBundle6313.json`: `challenge_module` `MatMulRank.ChallengeBundle6313`, `solution_module` `MatMulRank.SolutionBundle6313`, `theorem_names` `MatMulRank.rank_three_two_yang_plus_one` und `MatMulRank.rank_three_two_slope_63_13`, `permitted_axioms` `propext`, `Quot.sound`, `Classical.choice`.

`comparator.yml`: das Paar `bundle6313:comparatorBundle6313.json` steht in der Schleife, nach `bundle`. Es durchläuft dieselben Schritte wie die übrigen Paare: Lauf A (`lake comparator` mit NanoDa und bwrap), Lauf B (Exporte und Richter in leerer Umgebung), `con-ron` und die Gegenprobe ohne `Classical.choice`, die abgelehnt werden muss. Die Konfiguration steht außerdem in den Pfaden des Auslösers, in `sha256sum` und `cat`. Jedes Paar läuft mit seiner eigenen Konfiguration, die beiden Bündel-Paare werden also nie zusammen importiert.

### 2.3 Probe

`.github/scripts/s15_probe.lean` nach Vorbild von `s14_probe.lean`: importiert nur `MatMulRank.SolutionBundle6313` und `Mathlib.Algebra.Field.ZMod`, wendet beide Sätze für allgemeines `m` auf `ZMod 2` und `ZMod 3` an, dazu Zahlenfolgerungen bei m = 16 (R ≥ 79 aus Yang + 1, R ≥ 78 aus 63/13, beide Körper) und bei m = 13 (R ≥ 63 aus 63/13, beide Körper), `#check` und `#print axioms`. Sie deklariert nichts. Neuer Schritt „Probe of both stage 15 theorems over ZMod 2 and ZMod 3 (S15-R2-A)“ in `lean-project.yml`, nach der Probe aus Stufe 14: `import-guard` über die Probe, Lauf, Abbruch bei Fehler, Warnung oder `sorry`, je Satz eine Zeile `PROBE15-AXIOMS`. Die Probe aus Stufe 14 bleibt unverändert.

### 2.4 Import-Sperre und getrennte Axiom-Prüfung

- `lean_report.py`: `axiom-report-s15` endet jetzt mit Fehler, wenn nicht jede der vier Zeilen von `MAIN_THEOREMS_S15` STANDARD ist (vorher nur Annotation). `SolutionBundle6313` steht weiter nur in `SOLUTION_MODULES_S15`, nicht in `SOLUTION_MODULES`.
- `lean-project.yml`, getrennter Schritt: meldet „S15-CHECK|… present, separate check runs“, gibt die erzeugte Datei aus, prüft mit `grep`, dass sie `MatMulRank.SolutionBundle6313` importiert und keines der Module `MatMulRank.SolutionBundle`, `MatMulRank.ChallengeBundle`, `MatMulRank.ChallengeBundle6313`.
- `zweitlauf.yml`: neuer Schritt „#print axioms for the stage 15 solution module, separate file (S15-R2-A)“. Er schreibt eine eigene Datei mit `YangBounds.SlopeSixtyThreeFinal`, `MatMulRank.YangPlusOneBundle` und `MatMulRank.SolutionBundle6313`, zählt die Importe der vier Bündelmodule (genau einer, und zwar `SolutionBundle6313`, sonst Abbruch) und verlangt für `MatMulRank.rank_three_two_yang_plus_one`, `MatMulRank.rank_three_two_slope_63_13`, `MatMulRank.yang_plus_one_from_twelve` und `YangBounds.lower_bound_slope_63_13` die drei Standard-Axiome. Dazu „leanchecker --fresh on the module of the stage 15 Solution“. Beide Schritte überspringen Commits ohne die Lösungsdatei. Die bestehende Datei des Zweitlaufs mit `MatMulRank.SolutionBundle` ist unverändert.

## 3. Läufe in Actions

Alle drei Läufe: Ereignis `pull_request` auf `0b767cf`, geprüfter Merge-Commit `55e7390`.

**Bau mit Axiom-Bericht:** Workflow „Lean build (own project lean/)“, Lauf 48082762843, Job 147534954526, success (14:33:15–14:40:03 UTC). Aus dem Log wörtlich:

- „shared definitions and imports identical in all eight statement files“
- „compared 19 files“, „compared 13 files“, „compared 6 files“, keine Zeile „DIFFERS“
- „Built MatMulRank.SolutionBundle6313“, darin „'MatMulRank.rank_three_two_yang_plus_one' depends on axioms: [propext, Classical.choice, Quot.sound]“ und „'MatMulRank.rank_three_two_slope_63_13' depends on axioms: [propext, Classical.choice, Quot.sound]“
- „Build completed successfully (5581 jobs).“
- „SORRY: 0 declaration(s) with 'declaration uses sorry' in the build log“, „SORRY: 0 'sorry' token(s) in the sources outside comments“
- „TOTAL: STANDARD=187“
- „IMPORT-GUARD|/home/runner/work/_temp/MainAxioms.lean|OK“, „IMPORT-GUARD|MatMulRank/SolutionBundle6313.lean|OK“, „IMPORT-GUARD|../.github/scripts/s15_probe.lean|OK“, insgesamt 162 Zeilen „OK“, keine „BOTH“, „IMPORT-GUARD-RESULT|OK“
- „S15-CHECK|MatMulRank/SolutionBundle6313.lean present, separate check runs“, „IMPORT-GUARD|/home/runner/work/_temp/S15Axioms.lean|OK“
- „S15-AXIOMS|YangBounds.lower_bound_slope_63_13|STANDARD|Classical.choice, Quot.sound, propext“, ebenso für `MatMulRank.yang_plus_one_from_twelve`, `MatMulRank.rank_three_two_yang_plus_one`, `MatMulRank.rank_three_two_slope_63_13`; „S15-TOTAL: STANDARD=4“
- Probe aus Stufe 14: „PROBE-EXIT|0“, „PROBE-RESULT|OK“
- Probe aus Stufe 15: „PROBE15-EXIT|0“, „PROBE15-AXIOMS|MatMulRank.rank_three_two_yang_plus_one|STANDARD“, „PROBE15-AXIOMS|MatMulRank.rank_three_two_slope_63_13|STANDARD“, „PROBE15-RESULT|OK“

**Comparator:** Workflow „Comparator (Challenge vs Solution)“, Lauf 48082762727, Job 147534951220, success (14:33:15–15:10:03 UTC). Aus dem Log wörtlich:

- „CHECKED COMMIT: 55e7390a2fa8306a94c4d7aedbe2ae787fe6eeb9“
- „================ pair bundle6313: comparatorBundle6313.json (MatMulRank.ChallengeBundle6313 vs MatMulRank.SolutionBundle6313)“
- Exportziele enthalten „MatMulRank.rank_three_two_yang_plus_one, MatMulRank.rank_three_two_slope_63_13“
- „COMPARATOR-RESULT|bundle6313|runA|exit=0“, „…|runB|exit=0“, „…|con-ron|exit=0“, „Your solution is okay!“
- Gegenprobe: „error: Illegal axiom detected: 'Classical.choice'“, „COMPARATOR-RESULT|bundle6313|control|exit=1 (expected non-zero)“
- „COMPARATOR-SUMMARY|bundle6313|MatMulRank.ChallengeBundle6313|MatMulRank.SolutionBundle6313|OK“; die sieben übrigen Paare ebenfalls „OK“

**Zweitlauf:** Workflow „Second run (fresh build + lean4checker)“, Lauf 48082762616, Job 147534951573, success (14:33:15–15:58:58 UTC). Der Zweitlauf prüft den Kopf des Pull Requests selbst, nicht den Merge-Commit. Aus dem Log wörtlich:

- „CHECKED COMMIT: 0b767cfbd46d6abdf3021502cad114be56363159“
- „Built MatMulRank.SolutionBundle6313“
- „L4C-RESULT|proj_mods|MatMulRank.SolutionBundle6313|exit=0“, „L4C-SUMMARY|checked=152|ok=152|failed=0“
- bestehende Datei des Zweitlaufs (mit `MatMulRank.SolutionBundle`): „BUNDLE-IMPORTS|1“, „'YangBounds.lower_bound_slope_63_13' depends on axioms: [propext, Classical.choice, Quot.sound]“
- neue getrennte Datei: „import MatMulRank.SolutionBundle6313“, „BUNDLE-IMPORTS-S15|1“, „S15-SECOND-RUN-AXIOMS|MatMulRank.rank_three_two_yang_plus_one|STANDARD“, „S15-SECOND-RUN-AXIOMS|MatMulRank.rank_three_two_slope_63_13|STANDARD“, „S15-SECOND-RUN-AXIOMS|MatMulRank.yang_plus_one_from_twelve|STANDARD“, „S15-SECOND-RUN-AXIOMS|YangBounds.lower_bound_slope_63_13|STANDARD“
- „L4C-FRESH|MatMulRank.SolutionBundle6313|exit=0“; die sieben übrigen Zeilen „L4C-FRESH|…|exit=0“ (`YangBounds.Transponiert444`, `MatMulRank.Solution327`, `MatMulRank.SolutionFamily`, `MatMulRank.SolutionFamily3`, `MatMulRank.Solution328`, `MatMulRank.SolutionSlope40283`, `MatMulRank.SolutionBundle`)

Der Commit dieses Berichts ändert nur `lean/prosa/s15_r2_a_loesung.md`; sein Bau-Lauf steht im Pull Request.

## 4. Vorgabe: `SolutionBundle6313` und `SolutionBundle` nie zusammen importiert

Geprüft auf `0b767cf`: Die Lösungsdatei importiert `MatMulRank.SolutionBundle` nicht. Die erzeugte Hauptprüfung (`MainAxioms.lean`) importiert `SolutionBundle`, aber nicht `SolutionBundle6313`; die getrennte Prüfung (`S15Axioms.lean`) und die Probe importieren `SolutionBundle6313`, aber nicht `SolutionBundle`; die neue Datei des Zweitlaufs ebenso. Der Comparator behandelt jedes Paar getrennt. `import-guard` lokal gegen eine Datei mit beiden Importen: „IMPORT-GUARD|…|MatMulRank.SolutionBundle + MatMulRank.SolutionBundle6313|BOTH“, Exit 1. Die Grenze aus `s15_r1_a_portierung.md`, Abschnitt 5.2 (nur direkte Importe), gilt weiter; ein indirekter gemeinsamer Import würde in Lean an der doppelten Deklaration scheitern.

## 5. Abweichungen

Keine. Keine der sechs portierten Dateien wurde geändert.

## 6. Verbrauch

Ein Thread, keine Subagenten, keine Fremdmodell-Anfragen.
