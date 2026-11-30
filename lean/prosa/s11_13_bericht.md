# S11-13: Beweis von D-09 (Stufe 11, Runde 4)

> Dieser Bericht setzt keinen Status und enthält kein Prüfurteil. Den Status setzt nur der Orchestrator.

- Auftrag: S11-13, Lean-Auftrag Beweis, Stufe 11, Runde 4. Zieldatei `lean/YangBounds/Fam3Kpp.lean`, Bericht diese Datei. Grundlage: `lean/prosa/s11_familie3_bauplan.md` (Abschnitte 4.1, 7 und 8.2) und `lean/prosa/s11_06_geruest.md` auf `stufe11` bei `7945e06`.
- Gelesen: `CLAUDE.md`; `PROTOKOLL.md` Abschnitt 3 (Stufe 11, dazu „Aussagen ändern“ und „Lücken“ der Stufe 6); `STATUS.md`; `LOG.md` (Einträge zur Stufe 11); die Dateiliste von `versuche/` (nichts zu ⟨3,2,5k+3⟩ oder zu D-09); Bauplan Abschnitte 1, 2, 4.1, 6, 7, 8; Gerüstbericht; `Fam3Kpp.lean`, `Fam3Spaces.lean`, `Fam3Kern.lean`, die Aussage von `S8.kpp_dim_bound_alg` in `S8KppAnwendung.lean`; `palomar/ANFORDERUNGEN.md` Abschnitt C.
- Eingeblendet waren der Index des Projektgedächtnisses und ungefragt die Einzeleinträge `yang-n3-prosa` und `lean-yang-bounds`. Benutzt habe ich daraus nichts.
- Keine Subagenten, kein Fremdmodell. Keine eigenen Axiome, kein `native_decide`. Nichts ins Projektgedächtnis geschrieben.

## 1. Aussage

Wortlaut unverändert wie im Gerüst (`YangBounds.Fam3.kpp_fam3`, D-09):

```lean
theorem kpp_fam3 (k : ℕ) (hk : 1 ≤ k)
    (alg : BilinearAlgorithm K 3 2 (5 * k + 3) (24 * k + 15)) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) :
    finrank K (Kpp alg) = finrank K (Kprime alg) + finrank K (J30 alg)
```

Keine Änderung des Wortlauts, keine Änderung an anderen Dateien. Keine Lücke gefunden.

## 2. Beweis

Genau die Schrittfolge aus Abschnitt 4.1 des Bauplans:

- (3.2) untere Schranke dim K′ + dim J³_0 ≤ dim K″: D-01 `Fam3.k1`, Teil 3 (`(k1 alg hs).2.2.1`).
- (3.3) obere Schranke: (★) `S8.kpp_dim_bound_alg alg hs`, also dim K″ + 3m ≤ 3·dim K′ + dim f_0(N).
- Zahlen der Restfälle: D-08 `Fam3.spaces_fam3 k hk alg hs h2` (dim K′ = 9k + 6; Fall 1 dim f_0(N) = 3k + 1, dim J³_0 = 6k + 4; Fall 2 dim f_0(N) = 3k, dim J³_0 = 6k + 3).
- (3.4), (3.5): Fallunterscheidung nach D-08, jeder Fall mit `omega`. Fall 1: 15k + 10 ≤ dim K″ ≤ 27k + 18 + 3k + 1 − 15k − 9 = 15k + 10. Fall 2: 15k + 9 ≤ dim K″ ≤ 15k + 9. Die Angabe zu dim V_0 aus D-08 wird nicht gebraucht.

Die Hypothese `hk` geht nur über D-08 ein. (SN2) ebenso.

## 3. Lokaler Bau

Lean 4.36.0 aus dem GitHub-Release (`github.com/leanprover/lean4/releases`, Archiv `.tar.zst`, entpackt mit dem Python-Paket `zstandard`, weil das Programm `zstd` fehlte), Mathlib-Cache von `cache.mathlib.org` (9117 Dateien). Beides ging; keine gesperrte Domain gebraucht.

`lake build YangBounds.Fam3Kpp`: „Build completed successfully (3969 jobs).“ Warnungen „declaration uses `sorry`“ nur in `Fam3J30.lean:29`, `Fam3Restfall.lean:35`, `Fam3Spaces.lean:34`, keine in `Fam3Kpp.lean`.

`#print axioms YangBounds.Fam3.kpp_fam3` lokal: `[propext, sorryAx, Classical.choice, Quot.sound]`.

**Zu `sorryAx`:** Der Beweis von D-09 trägt kein eigenes `sorry`. `sorryAx` kommt allein über D-08 (`spaces_fam3`, im Gerüst mit `sorry`) und dahinter D-06 und D-07, die D-08 laut Bauplan benutzt. D-01 ist ohne `sorryAx`. Sobald D-08 ohne `sorryAx` vorliegt, zeigt D-09 nur noch `propext`, `Classical.choice`, `Quot.sound`.

## 4. Lauf in GitHub Actions

Pull Request 303 an `stufe11`. Workflow „Lean build (own project lean/)“, Lauf 46398843005, Job 141779727935 „Build lean/ and report axioms“, auf Commit `63f83e8` (Kopf vor diesem Nachtrag): `success`.

- „Build completed successfully (4415 jobs).“
- `sorry`-Warnungen außerhalb der Aussagen-Dateien nur in `Fam3Frame.lean:29`, `Fam3Restfall.lean:35`, `Fam3J30.lean:29`, `Fam3Spaces.lean:34`; keine in `Fam3Kpp.lean`.
- Zeile zu D-09 im Axiom-Bericht, wörtlich: `FAMILY3|D-09|SORRY|YangBounds.Fam3.kpp_fam3` („depends on sorryAx (open proof)“), aus dem in Abschnitt 3 genannten Grund (D-08 offen).
- Summenzeile, wörtlich: `SKELETON <3,2,5k+3> (D-01 to D-15): 10 with sorryAx, 4 without sorryAx (STANDARD), 0 OTHER or MISSING, of 14`

Vor dem Merge ist `stufe11` bei `4bf35e0` (Pull Request 302, S11-10) eingemischt; der Lauf auf dem neuen Kopf steht in der Meldung an den Orchestrator.
