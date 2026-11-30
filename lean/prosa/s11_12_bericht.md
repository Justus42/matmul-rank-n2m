# S11-12: Beweis von D-08 (Stufe 11, Runde 4)

> Dieser Bericht setzt keinen Status und enthält kein Prüfurteil. Den Status setzt nur der Orchestrator.

- Auftrag: S11-12, Lean-Auftrag Beweis, Stufe 11, Runde 4. Aussage D-08 `YangBounds.Fam3.spaces_fam3` in `lean/YangBounds/Fam3Spaces.lean`, Basis `stufe11` bei `7945e06`.
- Gelesen: `CLAUDE.md`; `PROTOKOLL.md` Abschnitt 3 (Stufe 11) und die Abschnitte „Aussagen ändern“ und „Lücken“ der Stufe 6; `STATUS.md`; `LOG.md` (Einträge zur Stufe 11); `versuche/README.md` und die Dateiliste von `versuche/` (nichts zu ⟨3,2,5k+3⟩); auf `stufe11` der Bauplan `lean/prosa/s11_familie3_bauplan.md` (Abschnitte 1 bis 8) und der Gerüstbericht `lean/prosa/s11_06_geruest.md`; als Vorlage `Fam.spaces_fam` (`FamRestfall.lean`), dazu `Fam.scaled_basics_gen`, `Fam.spaces_gen` (`FamBasics.lean`), `K327.decomp_finrank_Kprime` (`K327Decomp.lean`).
- Eingeblendet waren der Index des Projektgedächtnisses und ungefragt die Einzeleinträge `lean-yang-bounds` und `git-regeln`. Benutzt habe ich daraus nichts.
- Keine Subagenten, kein Fremdmodell. Keine eigenen Axiome, kein `native_decide`. Ins Projektgedächtnis nichts geschrieben.

## 1. Geänderte Dateien

- `lean/YangBounds/Fam3Spaces.lean`: Beweis an Stelle von `sorry`; im Modulkommentar der Satz zur Herkunft des Beweises. Importe unverändert.
- `lean/prosa/s11_12_bericht.md`: dieser Bericht.

Keine andere Datei geändert, insbesondere nicht `Fam3Frame.lean`, `Fam3Restfall.lean`, `Fam3J30.lean`, `Fam3Kpp.lean`.

## 2. Wortlaut

**Unverändert** gegenüber dem Gerüst (S11-06). Keine Stelle, an der D-08 benutzt wird, angepasst.

## 3. Beweis

Schrittfolge des Bauplans (Glied 2, Folgerungen unter (SC); Schritt (3.1)):

1. (SN1) aus (SC): `Fam.scaled_basics_gen`, Teil 1.
2. dim f_0(N) = dim N und dim V_0 = dim Ŝ: `Fam.spaces_gen`, Teile 4, 5, 6 (Bild unter φ_0 erhält die Dimension).
3. dim K′ + 3m = r: `K327.decomp_finrank_Kprime`; mit m = 5k + 3, r = 24k + 15 also dim K′ = 9k + 6.
4. dim J³_0 + rk L = 2m: D-07 `finrank_J30_add_rank_L` (im Gerüst mit `sorry`, als gegeben benutzt).
5. Fallunterscheidung aus D-06 `restfall_fam3` (im Gerüst mit `sorry`, als gegeben benutzt): Fall 1 (rk L = 4k + 2, dim N = 3k + 1, dim Ŝ + 1 = 3k) gibt dim J³_0 = 10k + 6 − (4k + 2) = 6k + 4; Fall 2 (rk L = 4k + 3, dim N = 3k, dim Ŝ + 3 = 3k oder dim Ŝ + 2 = 3k) gibt dim J³_0 = 6k + 3. Jeder Fall mit `omega`.

D-06 wird nur mit seinem zweiten Teil (Fallunterscheidung) benutzt, `dim Q` und `rk H` nicht.

## 4. Lücken

**Keine gemeldet.** Jeder Schritt ist eine Anwendung eines Lean-Satzes oder lineare Rechnung; die Aussage folgt aus D-06 und D-07 in deren Wortlaut im Gerüst.

## 5. Lokaler Bau

Lean 4.36.0 aus dem GitHub-Release (`lean-4.36.0-linux.zip`), Mathlib-Cache von `cache.mathlib.org` (9117 Dateien). Keine Domain gesperrt, die gebraucht wurde.

- `lake build YangBounds.Fam3Spaces`: „Build completed successfully (3965 jobs).“ In `Fam3Spaces.lean` keine Warnung „declaration uses `sorry`“.
- `lake build YangBounds.Fam3Endsatz MatMulRank.Family3Check`: „Build completed successfully (4365 jobs).“ `sorry`-Warnungen nur noch in `Fam3Restfall.lean:35`, `Fam3J30.lean:29`, `Fam3Kpp.lean:32`, `Fam3Frame.lean:29`.
- `#print axioms YangBounds.Fam3.spaces_fam3`: `[propext, sorryAx, Classical.choice, Quot.sound]`. Das `sorryAx` kommt allein aus D-06 und D-07, die im Gerüst noch `sorry` tragen; der Beweis von D-08 trägt kein eigenes `sorry`. Sobald D-06 und D-07 bewiesen sind, sollte der Axiom-Bericht für D-08 kein `sorryAx` mehr zeigen.

## 6. Lauf in GitHub Actions

Pull Request 306 an `stufe11`. Workflow „Lean build (own project lean/)“, Lauf 46399228003, Job 141781036052 „Build lean/ and report axioms“, auf Commit `bff0c4e` (Basis `stufe11` bei `7945e06`): `success`.

- „Build completed successfully (4415 jobs).“
- `sorry`-Warnungen außerhalb der Aussagen-Dateien nur in `Fam3Frame.lean:29`, `Fam3Restfall.lean:35`, `Fam3J30.lean:29`, `Fam3Kpp.lean:32`; keine in `Fam3Spaces.lean`.
- `AXIOM-RESULT|YangBounds.Fam3.spaces_fam3|propext, sorryAx, Classical.choice, Quot.sound`. Grund wie in Abschnitt 5: D-06 und D-07 waren auf dieser Basis noch offen.
- Summenzeile: `SKELETON <3,2,5k+3> (D-01 to D-15): 10 with sorryAx, 4 without sorryAx (STANDARD), 0 OTHER or MISSING, of 14`.

## 7. Nach dem Einmischen von `stufe11`

Vor dem Merge habe ich `stufe11` bei `4bf35e0` (darin D-06 aus S11-10, Pull Request 302) eingemischt, ohne Konflikt. Lokal danach: Bau grün, `sorry`-Warnungen nur noch in `Fam3J30.lean:29`, `Fam3Frame.lean:29`, `Fam3Kpp.lean:32`; `#print axioms YangBounds.Fam3.spaces_fam3` zeigt weiter `sorryAx`, jetzt allein aus D-07. Lauf in Actions auf `6168d6f` (Pull-Request-Lauf, gebaut gegen `stufe11` bei `b872d0b`, darin auch D-07 aus S11-11 und D-09 aus S11-13): Lauf 46400888320, Job 141786753674, `success`. `sorry`-Warnung außerhalb der Aussagen-Dateien nur noch in `Fam3Frame.lean:29`. `AXIOM-RESULT|YangBounds.Fam3.spaces_fam3|propext, Classical.choice, Quot.sound`, also **D-08 ohne `sorryAx`**. Summenzeile: `SKELETON <3,2,5k+3> (D-01 to D-15): 5 with sorryAx, 9 without sorryAx (STANDARD), 0 OTHER or MISSING, of 14`.

Danach `stufe11` bei `b872d0b` noch einmal eingemischt, ohne Konflikt; der Lauf auf dem Kopf danach steht in der Meldung an den Orchestrator.
