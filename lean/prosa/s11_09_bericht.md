# S11-09: Beweis von D-05 (keine Nullformen bei Länge 24k + 15)

> Dieser Bericht setzt keinen Status und enthält kein Prüfurteil. Den Status setzt nur der Orchestrator.

- Auftrag: S11-09, Lean-Auftrag Beweis, Stufe 11, Runde 4. Aussage D-05 (Glied 1 (1b)) in `lean/YangBounds/Fam3Frame.lean`.
- Grundlage: Zweig `stufe11` bei `7945e06`.
- Gelesen: `CLAUDE.md`; `PROTOKOLL.md` Abschnitt 3 (Stufe 11 und die Abschnitte „Aussagen ändern“ und „Lücken“ der Stufe 6); `STATUS.md`; `LOG.md` auf `main` (Einträge zur Stufe 11); `versuche/README.md` und die Dateiliste von `versuche/` (nichts zu ⟨3,2,5k+3⟩); im Bauplan `lean/prosa/s11_familie3_bauplan.md` die Stellen zu Glied 1 (1b) und D-05 (Abschnitte 4, 7, 8.2, 9, 10); den Gerüstbericht `lean/prosa/s11_06_geruest.md`; als Vorlage `lean/YangBounds/FamFrame.lean` (`Fam.no_zero_forms_fam`).
- Eingeblendet waren der Index des Projektgedächtnisses und ungefragt die Einzeleinträge `lean-yang-bounds` und `git-regeln`. Benutzt habe ich daraus nichts.
- Keine Subagenten, kein Fremdmodell. Keine eigenen Axiome, kein `native_decide`, kein `sorry`. Ins Projektgedächtnis nichts geschrieben.

## 1. Aussage

Wortlaut unverändert wie im Gerüst (S11-06):

```lean
theorem no_zero_forms_fam3 [Infinite K] (k : ℕ)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 3) (24 * k + 15)) :
    ∀ t, alg.alpha t ≠ 0
```

Keine Änderung der Aussage, keine Änderung an der Stelle ihrer Benutzung (`Fam3Endsatz.lean`, Zeile 34).

## 2. Beweis

Schrittfolge wie im Bauplan (Abschnitt 4, Glied 1 (1b)) und wie in der Vorlage `Fam.no_zero_forms_fam`, mit anderen Zahlen:

1. Ist α_t = 0, so ist die Zahl der Indizes j mit α_j ≠ 0 kleiner als 24k + 15 (`K327.noZero_card_filter_lt`).
2. Streichen der Nullformen gibt ein Verfahren dieser Länge (`YangN3Teil2.removeZeroAlpha`).
3. Yangs Schranke über dem unendlichen Körper K mit m = 5k + 3 ≥ 2 (`YangN3.yang_n3_infinite`): 24·(5k + 3) + 2 = 120k + 74 ≤ 5·(Länge) ≤ 5·(24k + 14) = 120k + 70. Widerspruch (`omega`).

Die Annahme k ≥ 1 der Vorlage wird nicht gebraucht, weil m = 5k + 3 ≥ 2 schon für k = 0 gilt. Die Aussage hat deshalb wie im Gerüst keine Bedingung an k.

Geändert ist nur `lean/YangBounds/Fam3Frame.lean`: der Beweis statt `sorry` und der Satz im Dateikopf, der den Beweisauftrag nennt. Die Importe sind unverändert.

## 3. Lokaler Bau

Lean 4.36.0 aus dem GitHub-Release (`github.com/leanprover/lean4/releases`, Archiv `lean-4.36.0-linux.tar.zst`), Mathlib-Cache mit `lake exe cache get` (9117 Dateien), beides ging.

- `lake build YangBounds.Fam3Frame`: „Build completed successfully (4107 jobs).“, keine Warnung in `Fam3Frame.lean`.
- `lake build YangBounds.Fam3Endsatz`: „Build completed successfully (4151 jobs).“
- `#print axioms` lokal:
  - `YangBounds.Fam3.no_zero_forms_fam3` depends on axioms: [propext, Classical.choice, Quot.sound]
  - `YangBounds.Fam3.no_algorithm_family3` (D-11) hängt weiter an `sorryAx`, über D-06 bis D-09 (andere Aufträge dieser Runde).

## 4. Lauf in GitHub Actions

Pull Request 304 an `stufe11` (Zweig `claude/project-thread-vno1ix`). Workflow „Lean build (own project lean/)“, Lauf 46398843662, Job 141779728472 „Build lean/ and report axioms“, auf dem Kopf `4cc570c` (gebaut als Merge-Commit `697ea39` des Pull Requests mit `stufe11` bei `7945e06`): `success`.

Aus dem Log, wörtlich:

- „shared definitions and imports identical in all four statement files“
- „✔ [4310/4415] Built YangBounds.Fam3Frame (1.0s)“ (ohne Warnung)
- „Build completed successfully (4415 jobs).“
- „SORRY: 4 declaration(s) with 'declaration uses sorry' in the build log“ (vorher 5; die übrigen vier sind D-06 bis D-09 anderer Aufträge)
- „'YangBounds.Fam3.no_zero_forms_fam3' depends on axioms: [propext, Classical.choice, Quot.sound]“
- „FAMILY3|D-05|STANDARD|YangBounds.Fam3.no_zero_forms_fam3“
- „SKELETON <3,2,5k+3> (D-01 to D-15): 9 with sorryAx, 5 without sorryAx (STANDARD), 0 OTHER or MISSING, of 14“

D-05 hängt an keiner offenen Aussage anderer Aufträge. Merge-Commit und Lauf auf `stufe11` stehen in der Meldung an den Orchestrator, weil sie erst nach dem Merge feststehen.
