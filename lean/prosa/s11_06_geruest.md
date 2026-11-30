# S11-06: Gerüst für ⟨3,2,5k+3⟩ (Stufe 11, Runde 3)

> Dieser Bericht setzt keinen Status und enthält kein Prüfurteil. Den Status setzt nur der Orchestrator.

- Auftrag: S11-06, Lean-Auftrag Gerüst, Stufe 11, Runde 3. Grundlage: `lean/prosa/s11_familie3_bauplan.md` (Abschnitte 8, 9 und 10) auf `stufe11` bei `8301e74`.
- Gelesen: `CLAUDE.md`; `PROTOKOLL.md` Abschnitt 3 (Stufe 11) und die Abschnitte „Aussagen ändern“ und „Lücken“ der Stufe 6; `STATUS.md`; `LOG.md` (Einträge zur Stufe 11); `versuche/README.md` und die Dateiliste von `versuche/` (nichts zu ⟨3,2,5k+3⟩); der Bauplan ganz bis Abschnitt 10; als Muster `YangBounds/FamFrame.lean`, `FamRestfall.lean`, `FamKern.lean`, `FamEndsatz.lean`, `MatMulRank/SolutionFamily.lean`, `FamilyCheck.lean`, `comparatorFamily.json`, `lean/Axioms.lean`, `.github/scripts/lean_report.py`, `.github/workflows/comparator.yml`, `lean-project.yml`; die Köpfe von `Fam3K1.lean` bis `Fam3SatzK.lean`, `S8KppAnwendung.lean`, `YangN3Teil3.lean`, `MatMulRank/ChallengeFamily3.lean`.
- Eingeblendet waren der Index des Projektgedächtnisses und ungefragt die Einzeleinträge `lean-upper-3x2x6`, `lean-yang-bounds`, `git-regeln`, `hk-verfahren-a10`, `lean-build-cloud`. Benutzt habe ich daraus nichts außer dem Hinweis, `lake update` nicht aufzurufen.
- Keine Subagenten, kein Fremdmodell. Keine eigenen Axiome, kein `native_decide`.

## 1. Aussagen

Namensraum `YangBounds.Fam3` (D-05 bis D-12) bzw. `MatMulRank` (D-13, D-15). Öffnungen wie im Bauplan, Abschnitt 6.1 (dazu `open Fam`). `variable {K : Type u} [Field K]`.

### Mit `sorry` (5)

| Nr. | Datei | Wortlaut |
|---|---|---|
| D-05 | `lean/YangBounds/Fam3Frame.lean` | `theorem no_zero_forms_fam3 [Infinite K] (k : ℕ) (alg : BilinearAlgorithm K 3 2 (5 * k + 3) (24 * k + 15)) : ∀ t, alg.alpha t ≠ 0` |
| D-06 | `lean/YangBounds/Fam3Restfall.lean` | `theorem restfall_fam3 (k : ℕ) (hk : 1 ≤ k) (alg : BilinearAlgorithm K 3 2 (5 * k + 3) (24 * k + 15)) (h1 : YangN3Teil3.SN1 alg) (h2 : YangN3Teil3.SN2 alg) : finrank K (YangN3Teil3.Kbar alg) = 4 * k + 3 ∧ ((finrank K (LinearMap.range (YangN3Teil3.L alg)) = 4 * k + 2 ∧ finrank K (LinearMap.range (YangN3Teil3.H alg)) = 2 * k + 2 ∧ finrank K (YangN3Teil3.N alg) = 3 * k + 1 ∧ finrank K (YangN3Teil3.Ssub alg) + 1 = 3 * k) ∨ (finrank K (LinearMap.range (YangN3Teil3.L alg)) = 4 * k + 3 ∧ finrank K (LinearMap.range (YangN3Teil3.H alg)) = 2 * k + 3 ∧ finrank K (YangN3Teil3.N alg) = 3 * k ∧ (finrank K (YangN3Teil3.Ssub alg) + 3 = 3 * k ∨ finrank K (YangN3Teil3.Ssub alg) + 2 = 3 * k)))` |
| D-07 | `lean/YangBounds/Fam3J30.lean` | `theorem finrank_J30_add_rank_L {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg) : finrank K (J30 alg) + finrank K (LinearMap.range (YangN3Teil3.L alg)) = 2 * m` |
| D-08 | `lean/YangBounds/Fam3Spaces.lean` | `theorem spaces_fam3 (k : ℕ) (hk : 1 ≤ k) (alg : BilinearAlgorithm K 3 2 (5 * k + 3) (24 * k + 15)) (hs : Scaled alg) (h2 : YangN3Teil3.SN2 alg) : finrank K (Kprime alg) = 9 * k + 6 ∧ ((finrank K (f0N alg) = 3 * k + 1 ∧ finrank K (V0 alg) + 1 = 3 * k ∧ finrank K (J30 alg) = 6 * k + 4) ∨ (finrank K (f0N alg) = 3 * k ∧ (finrank K (V0 alg) + 3 = 3 * k ∨ finrank K (V0 alg) + 2 = 3 * k) ∧ finrank K (J30 alg) = 6 * k + 3))` |
| D-09 | `lean/YangBounds/Fam3Kpp.lean` | `theorem kpp_fam3 (k : ℕ) (hk : 1 ≤ k) (alg : BilinearAlgorithm K 3 2 (5 * k + 3) (24 * k + 15)) (hs : Scaled alg) (h2 : YangN3Teil3.SN2 alg) : finrank K (Kpp alg) = finrank K (Kprime alg) + finrank K (J30 alg)` |

Jede dieser Aussagen steht allein in ihrer Datei, damit die Beweisaufträge der nächsten Runde einander nicht berühren. Die Importe sind so gewählt, dass die im Bauplan genannten Bausteine erreichbar sind; ein Beweisauftrag darf sie erweitern.

### Ohne eigenes `sorry` zusammengesetzt (6)

| Nr. | Datei | Wortlaut | folgt aus |
|---|---|---|---|
| D-10 | `lean/YangBounds/Fam3Kern.lean` | `theorem kern_fam3 (k : ℕ) (hk : 2 ≤ k) (alg : BilinearAlgorithm K 3 2 (5 * k + 3) (24 * k + 15)) (hs : Scaled alg) (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) : False` | D-04 `satzK`, D-08, D-09, `S8.kpp_dim_bound_alg`; Fall 1 `omega`, Fall 2 zwei Unterfälle `omega` |
| D-11 | `lean/YangBounds/Fam3Endsatz.lean` | `theorem no_algorithm_family3 [Infinite K] (k : ℕ) (hk : 2 ≤ k) : IsEmpty (BilinearAlgorithm K 3 2 (5 * k + 3) (24 * k + 15))` | D-05, `Fam.frame_gen`, D-10 |
| D-12 | `lean/YangBounds/Fam3Endsatz.lean` | `theorem lower_bound_family3 (K : Type u) [Field K] (k : ℕ) (hk : 2 ≤ k) : 24 * k + 16 ≤ tensorRank K 3 2 (5 * k + 3)` | `le_tensorRank_of_infinite`, `YangN3.yang_n3_infinite`, D-11 |
| D-13 | `lean/MatMulRank/SolutionFamily3.lean` | `theorem lower_bound_family3 (K : Type u) [Field K] (k : ℕ) (hk : 2 ≤ k) : 24 * k + 16 ≤ tensorRank K 3 2 (5 * k + 3)` (Namensraum `MatMulRank`, Kopf zeichengleich mit `MatMulRank/ChallengeFamily3.lean`, mit `diff` nachgesehen) | `MatMulRank.tensorRank_eq_yangBounds`, D-12 |
| D-15 | `lean/MatMulRank/Family3Check.lean` | `theorem lower_bound_family3_check_k_two (K : Type u) [Field K] : 64 ≤ tensorRank K 3 2 13` | D-13 mit k = 2, `norm_num` |

D-14 (Probe, `Fam3Probe.lean`) gehört nicht zu diesem Auftrag; die Datei ist nicht angelegt.

Der Endsatz folgt im Gerüst aus D-01 bis D-09 so, wie Abschnitt 9 des Bauplans es beschreibt. Der Lean-Bau bestätigt das (Abschnitt 4). **Keine Lücke gefunden.**

### Abweichungen vom Wortlaut des Bauplans

Keine inhaltliche Abweichung. Nur Ausschreibungen der Abkürzungen aus Abschnitt 8.2 des Bauplans:

- D-06, D-07: `range (…)` steht als `LinearMap.range (…)` (voller Name, sonst baut es nicht).
- D-06, D-08, D-09, D-10: die im Bauplan abgekürzten Bindungen `(alg)`, `(hs)`, `(h2)` stehen mit ihren Typen `(alg : BilinearAlgorithm K 3 2 (5 * k + 3) (24 * k + 15))`, `(hs : Scaled alg)`, `(h2 : YangN3Teil3.SN2 alg)`, `(hf : FiberProp alg)`.

## 2. Weitere Dateien

- `lean/comparatorFamily3.json`: `challenge_module` `MatMulRank.ChallengeFamily3`, `solution_module` `MatMulRank.SolutionFamily3`, `theorem_names` `["MatMulRank.lower_bound_family3"]`, `permitted_axioms` wie `comparatorFamily.json`.
- `lean/Axioms.lean`: Importe `YangBounds.Fam3Endsatz`, `MatMulRank.SolutionFamily3`, `MatMulRank.Family3Check`; je eine Zeile `#print axioms` für D-05 bis D-13 und D-15.
- `.github/scripts/lean_report.py`: Liste `SKELETON_FAMILY3` um D-05 bis D-13 und D-15 ergänzt; die Summenzeile `SKELETON <3,2,5k+3>` nennt jetzt die letzte Nummer der Liste statt der Länge (sonst stünde dort „D-01 to D-14“ bei vierzehn Zeilen ohne D-14). `SOLUTION_MODULES` um `MatMulRank.SolutionFamily3` und `MatMulRank.Family3Check` ergänzt, damit der Bericht die beiden Sätze findet. D-14 bringt der Probenauftrag mit einer eigenen Zeile.
- **Workflows nicht geändert.** Das Paar `comparatorFamily3.json` kommt nicht in die Schleife von `comparator.yml`: Solange D-05 bis D-09 `sorry` tragen, hängt die Lösung an `sorryAx`, der Comparator würde das Paar ablehnen und den Lauf auf `stufe11` rot machen. In Stufe 8 kam `comparatorFamily.json` ebenso erst mit dem Schlusslauf (S8-19) in den Workflow. Der Vergleich des Definitionsblocks für `ChallengeFamily3.lean` steht schon in `lean-project.yml` (S11-05).
- `lakefile.toml` unverändert (Globs `YangBounds.+`, `MatMulRank.+`). Die Dateien D-01 bis D-04, `ChallengeFamily3.lean` und die Dateien zu B-034, B-035, B-036 sind unverändert.

## 3. Lokaler Bau

Lean 4.36.0 aus dem GitHub-Release, Mathlib-Cache von `cache.mathlib.org` (9117 Dateien), beides ging. `lake build MatMulRank.Family3Check YangBounds.Fam3Endsatz`: „Build completed successfully (4365 jobs)“, Warnungen „declaration uses `sorry`“ genau in `Fam3Frame.lean:29`, `Fam3Restfall.lean:35`, `Fam3J30.lean:29`, `Fam3Spaces.lean:34`, `Fam3Kpp.lean:32`.

`#print axioms` lokal (Hilfsdatei mit den Zeilen aus `Axioms.lean`):

- ohne `sorryAx` (`propext`, `Classical.choice`, `Quot.sound`): D-01, D-02, D-03, D-04
- mit `sorryAx`: D-05 bis D-13 und D-15 (10)

## 4. Lauf in GitHub Actions

Pull Request 297 an `stufe11`. Workflow „Lean build (own project lean/)“, Lauf 46387372625, Job 141740985788 „Build lean/ and report axioms“, auf Commit `c871cdf` (Kopf vor diesem Nachtrag): `success`.

- „Build completed successfully (4413 jobs).“
- `sorry`-Warnungen außerhalb der Aussagen-Dateien genau in `lean/YangBounds/Fam3Frame.lean:29`, `Fam3Restfall.lean:35`, `Fam3J30.lean:29`, `Fam3Spaces.lean:34`, `Fam3Kpp.lean:32`.
- Definitionsblock: „shared definitions and imports identical in all four statement files“.
- Summenzeile des Axiom-Berichts, wörtlich: `SKELETON <3,2,5k+3> (D-01 to D-15): 10 with sorryAx, 4 without sorryAx (STANDARD), 0 OTHER or MISSING, of 14`
- Ohne `sorryAx`: D-01, D-02, D-03, D-04. Mit `sorryAx`: D-05 bis D-13 und D-15.

Der Comparator-Workflow lief auf dem Pull Request nicht (seine Pfadfilter für Pull Requests nennen `comparatorFamily3.json` nicht, Workflows unverändert, siehe Abschnitt 2).
