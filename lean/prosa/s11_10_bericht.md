# S11-10: Beweis von D-06 (Restfälle für m = 5k + 3, r = 24k + 15)

> Dieser Bericht setzt keinen Status und enthält kein Prüfurteil. Den Status setzt nur der Orchestrator.

- Auftrag: S11-10, Lean-Auftrag Beweis, Stufe 11, Runde 4. Zieldatei `lean/YangBounds/Fam3Restfall.lean`, Satz `YangBounds.Fam3.restfall_fam3` (D-06).
- Gelesen: `CLAUDE.md`; `PROTOKOLL.md` Abschnitt 3 (Stufe 11 und die Abschnitte „Aussagen ändern“ und „Lücken“ der Stufe 6); `STATUS.md`; `LOG.md` (Einträge zur Stufe 11); Dateiliste von `versuche/` (nichts zu ⟨3,2,5k+3⟩); auf `stufe11` bei `7945e06` den Bauplan `lean/prosa/s11_familie3_bauplan.md` (Abschnitte 1 bis 3, 5, 7, 8) und den Gerüstbericht `lean/prosa/s11_06_geruest.md`; als Vorlage `lean/YangBounds/FamRestfall.lean` (`Fam.restfall_fam`) und `K327Restfall.lean` (`K327.restfall_Ssub_add_two_le`).
- Eingeblendet waren der Index des Projektgedächtnisses und ungefragt die Einzeleinträge `lean-yang-bounds`, `lean-build-cloud`, `git-regeln`. Benutzt habe ich daraus nur den Weg, die Toolchain über GitHub-Releases zu laden.
- Keine Subagenten, kein Fremdmodell, keine eigenen Axiome, kein `native_decide`. Geändert sind nur `lean/YangBounds/Fam3Restfall.lean` (Beweis statt `sorry`, Ergänzung im Dateikopf) und dieser Bericht.

## 1. Aussage

Wortlaut unverändert wie im Gerüst (S11-06, `Fam3Restfall.lean`). Keine Änderung an einer anderen Stelle.

## 2. Beweis

Wie `Fam.restfall_fam`, mit den Zahlen dieser Familie. Benutzt werden nur `YangN3Teil3.finrank_Kbar` (dim Q + 4m = r), `rank_L_le_q`, `ineq_G`, `lemma_I`, `lemma_H`, `K327.restfall_Ssub_add_two_le` (Ŝ ≠ 0 ⇒ dim Ŝ + 2 ≤ dim N) und der Rangsatz für H. Alle gelten für allgemeines m, r und tragen kein `sorry`.

1. dim Q = 4k + 3; aus (G) und rk L ≤ dim Q folgt rk H ≤ 2k + 3, also dim N ≥ 3k ≥ 2 und min(2, dim N) = 2 in (I).
2. Ŝ = 0: (H) gibt dim N + rk L ≤ 2·rk H. Bei rk L = 4k + 2 hieße das (3k + 1) + (4k + 2) ≤ 4k + 4, also 3k ≤ 1, unmöglich für k ≥ 1. Also rk L = 4k + 3 und 3k + (4k + 3) ≤ 4k + 6, also k = 1 und dim Ŝ = 0 = 3k − 3 (Fall 2a).
3. Ŝ ≠ 0: Fallunterscheidung rk L = 4k + 2 (Fall 1) oder nicht (dann rk L = 4k + 3, Fall 2a oder 2b).

Jeder Schritt ist lineare Arithmetik (`omega`). Das deckt sich mit der Rechnung in Abschnitt 3 des Bauplans (Glied 2). **Keine Lücke gefunden.**

## 3. Lokaler Bau

Lean 4.36.0 aus dem GitHub-Release (`github.com/leanprover/lean4/releases`), Mathlib-Cache von `cache.mathlib.org` (9117 Dateien), beides ging. `lake build YangBounds.Fam3Restfall`: „Build completed successfully (3961 jobs).“, keine Warnung in `Fam3Restfall.lean`.

`#print axioms YangBounds.Fam3.restfall_fam3`: `[propext, Classical.choice, Quot.sound]`. D-06 hängt an keiner offenen Aussage.

## 4. Lauf in GitHub Actions

Siehe Pull Request; Lauf- und Jobnummern meldet der Thread dem Orchestrator.
