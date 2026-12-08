# S15-R1-A: Portierung der sechs Dateien für Steigung 63/13

Auftrag S15-R1-A, Stufe 15, Runde 1, Portierungsauftrag (Protokoll 0.17, Abschnitt 3, Stufe 15, Absätze „Portierung“, „Neue Dateien“, „Abweichungen“). Pull Request 730 an den Sammelzweig `stufe15`, Zweig `claude/project-thread-x75auy`. Ausgangsstand: Kopf von `stufe15` bei `eb0b05e`.

Dieser Bericht setzt keinen Status. Er nennt, was getan wurde und was der Lauf in Actions ausgibt.

## 1. Gelesen

`PROTOKOLL.md` (Version 0.17, Stand 08.12.2026; Abschnitt 3, Stufe 15), `CLAUDE.md`, `palomar/ANFORDERUNGEN.md`, die vier Workflows unter `.github/workflows/`, die vier Dateien unter `.github/scripts/`, `lean/lakefile.toml`, `lean/YangBounds.lean`, `lean/prosa/s14_r1_portierung_bericht.md` (als Muster). Den Start-Eintrag mit den Prüfsummen habe ich im Logbuch auf `main` gelesen (Zeilen 4316 bis 4321).

## 2. Die sechs Dateien

Mit `cp` kopiert, keine geändert, in der Bau-Reihenfolge der Tabelle im Stufenabschnitt. Die SHA-256-Summen der Quellen stimmen mit dem Start-Eintrag überein, die Summen der Ziele mit den Quellen (`cmp` lokal und der neue Schritt im Workflow, siehe 4).

| Quelle unter `erkundung/steigung-150-31/lean/` | Ziel unter `lean/` | SHA-256 | Zeilen |
|---|---|---|---|
| `paket-20/SlopeSixtyThree.lean` | `YangBounds/SlopeSixtyThree.lean` | `2b527312d1e112ff02d2e460d494577e967fbd4d70198f99a61a09f7b2af2f1f` | 383 |
| `paket-20/SlopeSixtyThreeCharTwo.lean` | `YangBounds/SlopeSixtyThreeCharTwo.lean` | `03bd1ddc718de0c2f92f362c546b278634b0209473c405d81070fbc55824b9e1` | 270 |
| `paket-21/SlopeConstantInputs.lean` | `YangBounds/SlopeConstantInputs.lean` | `22f872d2b144f3aeab6e165364385d979e8588ed13d0c3e0e54dfbdaeaf9b4a7` | 1020 |
| `paket-22/SlopeQuotientKappa.lean` | `YangBounds/SlopeQuotientKappa.lean` | `57e5830a6220905cabccbd0151880047fb222bdc23ea1f653b90c1344c0d2243` | 340 |
| `paket-23/SlopeQuadraticReturn.lean` | `YangBounds/SlopeQuadraticReturn.lean` | `c975d798614636916d6ff27a3f4856ed029622127729304d63c7f891c8ffe40e` | 488 |
| `paket-24/SlopeSixtyThreeFinal.lean` | `YangBounds/SlopeSixtyThreeFinal.lean` | `ef43bdbc65bf0b38ef01c504179f6ffa74249412c42c76c18c2853ce1f14ad7b` | 333 |

Importe (aus den Dateien gelesen): `SlopeSixtyThree` importiert `SlopePairSpace`, `SlopeSixteen`, `SlopeQuadraticBound` und `Mathlib.LinearAlgebra.Charpoly.Basic`; `SlopeSixtyThreeCharTwo` importiert `SlopeSixteenCharTwoClose` und `SlopeSixtyThree`; `SlopeConstantInputs` importiert `SlopeHasse` und `SlopeSixtyThreeCharTwo`; `SlopeQuotientKappa` nur `SlopeConstantInputs`; `SlopeQuadraticReturn` nur `SlopeQuotientKappa`; `SlopeSixtyThreeFinal` importiert `SlopeQuadraticReturn` und `Mathlib.Algebra.Field.ZMod`. Das entspricht dem Stufenabschnitt. Jede Datei beginnt mit `module`. Ein Grep fand kein `native_decide`, keine `axiom`-Deklaration und kein `sorry` außerhalb von Kommentaren.

**Bau-Liste.** Die Bibliothek `YangBounds` baut nach `lean/lakefile.toml` jedes Modul unter dem Glob `YangBounds.+`; eine Liste von Hand gibt es dafür nicht. Die Wurzeldatei `lean/YangBounds.lean` ist kein Bauziel und blieb unverändert, wie in Stufe 14, denn der Stufenabschnitt lässt alle übrigen Dateien unter `lean/` unverändert (strengere Lesart). Eingetragen sind die sechs Dateien in der Liste des neuen Quellvergleichs (Abschnitt 4) und, mit ihren Sätzen, in der Liste der Hauptsätze von `lean_report.py`. Der Bau zählt 5577 Jobs, in Stufe 14 waren es 5563.

**Unverändert:** alle Dateien unter `lean/` außer den sechs neuen, darunter `YangBounds.lean`, `lakefile.toml`, `lake-manifest.json`, `lean-toolchain`, die Dateien aus den Stufen 13 und 14, `MatMulRank/YangPlusOneBundle.lean`, `MatMulRank/ChallengeBundle.lean`, `MatMulRank/SolutionBundle.lean`. Nichts unter `erkundung/`, nichts auf `main`. Geändert sind nur noch `.github/workflows/lean-project.yml`, `.github/workflows/zweitlauf.yml` und `.github/scripts/lean_report.py`, siehe 3 bis 5.

**Abweichungen:** keine. Der Bau verlangte keine Änderung an einer der sechs Dateien.

## 3. Axiom-Bericht für `YangBounds.lower_bound_slope_63_13`

`lean_report.py` führt in `MAIN_THEOREMS` vier neue Zeilen (Block „S15-R1-A“):

- `YangBounds.lower_bound_slope_63_13`, der Projektsatz 63·m ≤ 13·R über jedem Körper
- `YangBounds.slope_63_13_algorithm_length`, Zwischenaussage
- `YangBounds.lower_bound_slope_63_13_ne_two` und `YangBounds.slope_63_13_algorithm_length_ne_two`, Zwischenaussagen, die im Bericht ausdrücklich als „only under the hypothesis 2 != 0“ bezeichnet sind

Keine dieser Zeilen setzt einen Status. Der Zweitlauf (`zweitlauf.yml`) importiert zusätzlich `YangBounds.SlopeSixtyThreeFinal` und gibt `#print axioms` für `YangBounds.lower_bound_slope_63_13` aus (neue Variable `THEOREMS_S15`).

## 4. Quellvergleich im Workflow

Neuer Schritt in `lean-project.yml`: „The 6 files of stage 15 are identical to their sources under erkundung/ (S15-R1-A)“, nach dem Muster der Schritte aus 13 und 14. Er vergleicht jede der sechs Dateien mit `cmp`, gibt je Datei eine Zeile `PORT-COMPARE-S15|…|IDENTICAL` oder `…|DIFFERS` mit Prüfsumme aus und scheitert bei jeder Abweichung oder wenn nicht genau sechs Paare verglichen wurden. Die Vergleiche aus den Stufen 13 und 14 sind unverändert.

## 5. Vorgabe 2: `SolutionBundle` und `SolutionBundle6313` nie zusammen importiert

Beide Module deklarieren `MatMulRank.rank_three_two_yang_plus_one`. `MatMulRank/SolutionBundle6313.lean` gibt es auf diesem Commit noch nicht; der Lean-Auftrag der Stufe schreibt sie.

### 5.1 Geprüfte Dateien und Befund

| Datei | Befund vor der Änderung | Änderung |
|---|---|---|
| `.github/scripts/lean_report.py` | Gefahr. `gen-check` schreibt eine Datei, die jedes Modul unter `lean/YangBounds/` (Glob über das Verzeichnis) und jedes Modul der Liste `SOLUTION_MODULES` importiert, darunter `MatMulRank.SolutionBundle`. Würde `MatMulRank.SolutionBundle6313` in diese Liste aufgenommen, entstünde der gemeinsame Import. Die Lösungsmodule unter `MatMulRank/` werden nicht über einen Glob gesammelt, nur über die Liste. `sorry-report` liest die Quellen nur als Text und importiert nichts. | Liste `EXCLUSIVE_IMPORTS` mit dem Paar. `gen-check` bricht ab, wenn die erzeugte Datei beide Module importieren würde. Neuer Unterbefehl `import-guard DATEI…`, der jede Datei mit beiden Importen meldet und mit Fehler endet. Das Modul der Stufe 15 steht nicht in `SOLUTION_MODULES`, sondern in einer eigenen Liste `SOLUTION_MODULES_S15` (`MatMulRank.Definitions`, `YangBounds.SlopeSixtyThreeFinal`, `MatMulRank.SolutionBundle6313`); `gen-check LEAN_DIR OUT s15` schreibt dafür eine eigene Datei, `axiom-report-s15` wertet sie aus (Sätze in `MAIN_THEOREMS_S15`). |
| `.github/workflows/lean-project.yml` | Gefahr nur über `lean_report.py gen-check` (eine Datei, „MainAxioms.lean“). `lake build` baut jedes Modul für sich; die Probe importiert nur `MatMulRank.SolutionBundle`. | Neuer Schritt „MatMulRank.SolutionBundle and MatMulRank.SolutionBundle6313 never imported together“: `import-guard` über die erzeugte `MainAxioms.lean`, alle Lean-Dateien unter `.github/scripts/` und jede Lean-Datei unter `lean/` (ohne `.lake`); dazu die Prüfung, dass `MainAxioms.lean` `SolutionBundle6313` nicht importiert. Neuer Schritt für die getrennte Axiom-Prüfung des Moduls der Stufe 15; er läuft nur, wenn `MatMulRank/SolutionBundle6313.lean` vorhanden ist, und meldet sonst „step skipped“. |
| `.github/workflows/zweitlauf.yml` | Gefahr im Schritt `#print axioms` für die Endsätze: Er schreibt eine Datei, die `MatMulRank.SolutionBundle` importiert. Käme dort `SolutionBundle6313` hinzu, entstünde der gemeinsame Import. Die Schleife des leanchecker prüft jedes Modul einzeln (`lake env leanchecker <Modul>`), die Schritte `--fresh` je ein Modul: kein gemeinsamer Import. | In der erzeugten Datei nur `YangBounds.SlopeSixtyThreeFinal` ergänzt, nicht das Lösungsmodul. Danach eine Prüfung mit `grep`, die abbricht, wenn die Datei beide Module importiert. Bewusst ohne `lean_report.py`, weil der Zweitlauf auch ältere Commits prüft, deren `lean_report.py` den neuen Unterbefehl nicht kennt. |
| `.github/workflows/comparator.yml` | Kein gemeinsamer Import. Jedes Paar läuft mit seiner eigenen Konfiguration; `lake comparator`, `leanexport` und `con-ron` behandeln Aussagen- und Lösungsmodul eines Paars, nie zwei Lösungsmodule zusammen. | Keine. Das neue Paar trägt der Lean-Auftrag in die Schleife ein. |
| `.github/workflows/zweitlauf-b016.yml` | Kein gemeinsamer Import. Baut nur `YangBounds.Basic` und `YangBounds.Transponiert444` und prüft `lean/Zweitlauf/B016Aussage.lean`. | Keine. |
| `.github/scripts/s13_dependencies.lean` | Importiert `Lean` und `MatMulRank.SolutionSlope40283`. Kein gemeinsamer Import. | Keine. |
| `.github/scripts/s14_dependencies.lean` | Importiert `Lean` und `MatMulRank.SolutionBundle`. Kein gemeinsamer Import. | Keine. |
| `.github/scripts/s14_probe.lean` | Importiert `MatMulRank.SolutionBundle` und `Mathlib.Algebra.Field.ZMod`. Kein gemeinsamer Import. | Keine. |

Unter `lean/` importiert keine Lean-Datei `MatMulRank.SolutionBundle` (Grep; auch `lean/Axioms.lean` nicht). Der neue Schritt meldet für jede Lean-Datei unter `lean/` „OK“.

### 5.2 Grenze der Prüfung

`import-guard` und die Prüfung im Zweitlauf sehen nur direkte Importe einer Datei. Ein Modul, das eines der beiden importiert und selbst zusammen mit dem anderen importiert wird, fänden sie nicht. Lean selbst bricht in diesem Fall mit einer doppelten Deklaration ab, der Lauf wäre also rot, nicht still falsch. Die getrennte Axiom-Prüfung für `SolutionBundle6313` lief noch nicht mit der echten Datei; lokal geprüft ist nur, dass `gen-check … s15` die erwartete Datei erzeugt und `import-guard` eine Datei mit beiden Importen ablehnt (Ausgabe „IMPORT-GUARD|…|BOTH“, Exit 1).

### 5.3 Ergänzung nach dem ersten Lauf: Aussagen-Datei `ChallengeBundle6313.lean`

Auf Anweisung des Orchestrators (14:11 UTC) nachgetragen, nachdem `lean/MatMulRank/ChallengeBundle6313.lean` mit Pull Request 729 auf `stufe15` lag. `stufe15` (Kopf `127d964`) wurde in den Zweig dieses Auftrags gemergt; dabei kam auch der Eintrag der Datei in den Schritt der gemeinsamen Definitionen (aus S15-R1-B) mit.

- `CHALLENGE_FILES` in `lean_report.py` enthält jetzt `MatMulRank/ChallengeBundle6313.lean`. Ihre zwei gewollten `sorry` zählen damit unter „INTENDED“, nicht als offen.
- Die Aussagen-Dateien deklarieren dieselben Namen wie ihre Lösungsmodule; `ChallengeBundle.lean` und `ChallengeBundle6313.lean` deklarieren beide auch `MatMulRank.rank_three_two_yang_plus_one`. Die Sperre umfasst deshalb jetzt jedes Paar der vier Module `MatMulRank.SolutionBundle`, `MatMulRank.SolutionBundle6313`, `MatMulRank.ChallengeBundle`, `MatMulRank.ChallengeBundle6313` (`EXCLUSIVE_IMPORTS`, sechs Paare). Die Prüfung im Zweitlauf zählt die Importe dieser vier Module in der erzeugten Datei und bricht ab, wenn es mehr als einer ist (Ausgabe `BUNDLE-IMPORTS|<Zahl>`).
- Befund: Keine erzeugte Prüfdatei und kein Programm unter `.github/scripts/` importiert eine Aussagen-Datei. `lake build` baut `ChallengeBundle6313` als eigenes Modul; der Comparator behandelt eine Aussagen-Datei nur mit ihrem eigenen Lösungsmodul.

### 5.4 Für den Lean-Auftrag der Lösungsdatei

Fügt er `MatMulRank.SolutionBundle6313` in `SOLUTION_MODULES` ein, bricht `gen-check` ab. Das Modul gehört nur in `SOLUTION_MODULES_S15`, wo es schon steht.

## 6. Lauf in Actions

**Bau mit Axiom-Bericht:** Workflow „Lean build (own project lean/)“, Lauf 48075797094, Job 147510323294, success (13:57:25–14:03:37 UTC), Ereignis `pull_request` auf `be93c5c`, geprüfter Merge-Commit `2368fab`. Aus dem Log wörtlich:

- „shared definitions and imports identical in all seven statement files“
- „compared 19 files“ und „compared 13 files“ (Stufen 13 und 14, 19 und 13 Zeilen „IDENTICAL“, keine „DIFFERS“)
- sechs Zeilen „PORT-COMPARE-S15|lean/YangBounds/…|…|IDENTICAL“ mit den Summen aus der Tabelle in Abschnitt 2, „compared 6 files“
- „Build completed successfully (5577 jobs).“
- „SORRY: 0 declaration(s) with 'declaration uses sorry' in the build log“
- „SORRY: 0 'sorry' token(s) in the sources outside comments“
- „INTENDED: 8 declaration(s) and 8 token(s) in the statement files (…)“
- „AXIOM-RESULT|YangBounds.lower_bound_slope_63_13|propext, Classical.choice, Quot.sound“
- „AXIOM-RESULT|YangBounds.slope_63_13_algorithm_length|propext, Classical.choice, Quot.sound“
- „AXIOM-RESULT|YangBounds.lower_bound_slope_63_13_ne_two|propext, Classical.choice, Quot.sound“
- „AXIOM-RESULT|YangBounds.slope_63_13_algorithm_length_ne_two|propext, Classical.choice, Quot.sound“
- „TOTAL: STANDARD=187“ (Stufe 14: 183, dazu die vier neuen Zeilen)
- 157 Zeilen „IMPORT-GUARD|…|OK“, keine „BOTH“, „IMPORT-GUARD-RESULT|OK“
- „S15-CHECK|MatMulRank/SolutionBundle6313.lean not present on this commit, step skipped“
- Probe aus Stufe 14: „PROBE-EXIT|0“, „PROBE-RESULT|OK“

**Bau nach der Ergänzung (5.3):** Lauf 48079325319, Job 147522720066, success (14:15:46–14:21:19 UTC), Ereignis `pull_request` auf `c165244`, geprüfter Merge-Commit `9a81652`. Aus dem Log wörtlich:

- „shared definitions and imports identical in all eight statement files“
- „compared 19 files“, „compared 13 files“, „compared 6 files“; sechs Zeilen „PORT-COMPARE-S15|…|IDENTICAL“, keine „DIFFERS“
- „Build completed successfully (5579 jobs).“
- „SORRY: 0 declaration(s) with 'declaration uses sorry' in the build log“
- „SORRY: 0 'sorry' token(s) in the sources outside comments“
- „INTENDED: 10 declaration(s) and 10 token(s) in the statement files (…, MatMulRank/ChallengeBundle6313.lean), deliberate holes, not counted above“, darunter „lean/MatMulRank/ChallengeBundle6313.lean:100“ und „lean/MatMulRank/ChallengeBundle6313.lean:107“
- „AXIOM-RESULT|YangBounds.lower_bound_slope_63_13|propext, Classical.choice, Quot.sound“, ebenso für die drei übrigen Zeilen aus Abschnitt 3
- „TOTAL: STANDARD=187“
- 158 Zeilen „IMPORT-GUARD|…|OK“, keine „BOTH“, „IMPORT-GUARD-RESULT|OK“
- „S15-CHECK|MatMulRank/SolutionBundle6313.lean not present on this commit, step skipped“
- „PROBE-RESULT|OK“

**Zweitlauf:** Workflow „Second run (fresh build + lean4checker)“, Lauf 48075797099 (auf `be93c5c`) und Lauf 48079325419 (auf `c165244`). Beim Schreiben dieses Berichts liefen sie noch; ihr Ergebnis gehört nicht zur Bedingung dieses Auftrags und wird hier nicht vorweggenommen.

## 7. Verbrauch

Ein Thread, keine Subagenten, keine Fremdmodell-Anfragen.
