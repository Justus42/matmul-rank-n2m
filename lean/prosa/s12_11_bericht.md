# Bericht S12-11: L-09 `pair_b0` und L-10 `frame_b0`

> Dieser Bericht setzt keinen Status und enthält kein Prüfurteil. Den Status setzt nur der Orchestrator. Maßgeblich ist der Lauf in GitHub Actions auf dem Pull Request mit dem Axiom-Bericht.

- Auftrag: S12-11, Stufe 12, Runde 4, Rolle Formalisierer. Grundlage: `lean/YangBounds/R328Frame.lean` auf `stufe12` bei `c47bc26`.
- Gelesen: `CLAUDE.md`; `PROTOKOLL.md` Abschnitt 3 (Stufe 12), 5 (bis 5.2) und 11.1 auf `main`; im Bauplan `lean/prosa/s12_328_bauplan.md` die Abschnitte 6.1 und 6.2 samt Nachtrag zu (5R.2) und die Tabellenzeilen zu L-09, L-10 und (5R.1) bis (5R.4); den Kopf von `lean/prosa/s12_10_bericht.md` (Muster). Aus `lean/`: `R328Frame.lean`, `R328Defs.lean`, `FamFrame.lean` (Vorlage `Fam.frame_gen`), aus `K327LemmaA.lean` `lemmaA_with_factor`, aus `K327APoints.lean` `apoint_change`, aus `K327Scale.lean` `scale_props`, aus `K327PairForms.lean` `pair_forms`, `pairForms_eq_smul_form` und den Beweis von `pair_forms`, aus `K327Defs.lean` die Definitionen, aus `YangN3Teil2.lean` die Polynomfunktionen, `Var`, `matS`, `matT`, `detT_isNonzeroPolyFun`.
- **Nicht gelesen** (Abweichung vom Auftrag, offen gelegt): `STATUS.md` und `LOG.md` auf `main`, `lean/prosa/s12_10_bericht.md` Abschnitt 8, `pruefer/berichte/s12-08-wegpruefung.md` und `erkundung/s12-wegpruefung/openrouter/antwort-astra.md`. Der Weg aus dem Bauplan (6.2) und der berichtigte Nachtrag zu (5R.2) reichten für den Beweis; den Hinweis zu (5R.4) (Polynome über einem unendlichen Körper) deckt `YangN3Teil2.IsNonzeroPolyFun.prod` und `.mul` ab. Ebenfalls nicht gelesen: `erkundung/astra-erweiterung*/`, `erkundung/gemini-frage/`, `pruefvermerke/`, `archiv/`.
- Eingeblendet waren der Index des Projektgedächtnisses und ungefragt die Einzeleinträge `lean-yang-bounds`, `lean-build-cloud`, `git-regeln`, `lean-upper-3x2x6`. Benutzt habe ich daraus nur den Hinweis, die Toolchain aus den GitHub-Releases zu laden.
- Keine Subagenten, keine Fremdmodell-Anfrage. Kein eigenes Axiom, kein `native_decide`. Nichts ins Projektgedächtnis geschrieben.

## 1. Ergebnis

In `lean/YangBounds/R328Frame.lean` tragen L-09 `YangBounds.R328.pair_b0` und L-10 `YangBounds.R328.frame_b0` kein `sorry` mehr. Beide Satzköpfe und die Definition `b0num` sind **zeichengleich** mit dem Stand `c47bc26` (der Diff entfernt in diesen Zeilen nur die beiden `sorry`; geändert ist außerdem der Modulkommentar). L-36 `b0_change` ist unverändert.

**Lokaler Bau** (Lean 4.36.0 aus dem GitHub-Release von `leanprover/lean4`, Mathlib-Cache über `lake exe cache get`, beides ohne Sperre): `lake build YangBounds.R328Frame` „Build completed successfully (4141 jobs)“, keine Warnung in der Datei. `#print axioms`:

- `YangBounds.R328.pair_b0` depends on axioms: [propext, Classical.choice, Quot.sound]
- `YangBounds.R328.frame_b0` depends on axioms: [propext, Classical.choice, Quot.sound]
- `YangBounds.R328.b0_change` depends on axioms: [propext, Classical.choice, Quot.sound]

Maßgeblich ist der Lauf in Actions (Abschnitt 4).

## 2. Beweisweg

**Neue Hilfssätze** (alle in `R328Frame.lean`, Namensraum `YangBounds.R328`):

| Hilfssatz | Inhalt | Bauplan |
|---|---|---|
| `b0_vecMul_surj` | Hat `M ∈ K^{3×2}` Rang 2, so ist `s ↦ sᵀM` surjektiv auf `K²` (über `rank_transpose` und `Submodule.eq_top_of_finrank_eq`). | (5R.1), Teil |
| `b0_exists_det_ne` | (5R.1) in Koordinaten: `M, M′` vom Rang 2, kein `c ≠ 0` mit `M′ = c·M` ⇒ es gibt `s` mit `(sᵀM)_0(sᵀM′)_1 − (sᵀM)_1(sᵀM′)_0 ≠ 0`. | (5R.1) |
| `b0_entry_isPolyFun` | `x ↦ sᵀ·M·τ_jᵀ` (mit `S = matS x`, `T = matT x`) ist eine Polynomfunktion. | (5R.3) |
| `b0_entry_at` | Am Punkt mit Spalte 0 von `S` gleich `s`, übrige Einträge von `S` null, und `T = 1` ist `sᵀ·M·τ_jᵀ = (sᵀM)_j`. | (5R.3) |

**(5R.1), Beweis in Lean.** Anders als im Bauplan (Fallunterscheidung über ker φ mit einem Koeffizientenvergleich) führt der Beweis den Widerspruch so: Angenommen, `B(s, s) = 0` für alle `s`, mit `B(s, t) = (sᵀM)_0(tᵀM′)_1 − (sᵀM)_1(tᵀM′)_0`. Polarisierung gibt `B(s, t) = −B(t, s)`. Wähle `s_0, s_1` mit `s_0ᵀM = (1, 0)`, `s_1ᵀM = (0, 1)` (Surjektivität). Aus `B(s_0, s_0) = B(s_1, s_1) = B(s_0 + s_1, s_0 + s_1) = 0` folgt `(s_0ᵀM′)_1 = 0`, `(s_1ᵀM′)_0 = 0`, `(s_1ᵀM′)_1 = (s_0ᵀM′)_0 =: p`. Für beliebiges `s` liegt `k = s − (sᵀM)_0·s_0 − (sᵀM)_1·s_1` im Kern von `M`, und `B(s_i, k) = −B(k, s_i) = 0` gibt `kᵀM′ = 0`. Also `sᵀM′ = p·sᵀM` für alle `s`, mit den Einheitsvektoren `M′ = p·M`. `p = 0` widerspricht Rang `M′` = 2, `p ≠ 0` der Voraussetzung. Inhaltlich ist das derselbe Satz wie (5R.1); nur der Weg ist anders.

**L-09 `pair_b0`.** Die Voraussetzung über Formen wird mit `K327.pairForms_eq_smul_form` auf Koeffizientenmatrizen übertragen. Als Polynomfunktion dient `g := b0num α α'` selbst; dann ist die zweite Aussage trivial. Polynomfunktion: `K327.pairForms_isPolyFun_sub` mit `b0_entry_isPolyFun`. Nicht überall null: am Punkt aus `b0_entry_at` mit dem `s` aus `b0_exists_det_ne` ist `b0num` das Negative der Determinante aus (5R.1). Der Faktor `det T` aus (5R.3) wird damit nicht gebraucht; die Voraussetzung `[Infinite K]` von L-09 bleibt im Wortlaut, wird im Beweis von L-09 aber nicht benutzt.

**L-10 `frame_b0`.** Der Beweis von `Fam.frame_gen` wörtlich, mit einem Faktor mehr in `K327.lemmaA_with_factor` ((5R.4)): Zum Produkt der Polynomfunktionen aus `pair_forms` über die Paare `P` kommt das Produkt der Polynomfunktionen aus `pair_b0` über die Paare `Q` (beide Formen Rang 2, nicht proportional), verbunden mit `IsNonzeroPolyFun.mul` (hier wird `K` unendlich gebraucht). (SC), (SN2) und (FE) wie in `frame_gen`. (FB): Für `t, t′ ∈ Ω` des neuen Verfahrens haben `α_t`, `α_{t′}` nach `scale_props` und `apoint_change` (Ränge) Rang 2. Sind sie proportional, sind die neuen Formen nach `apoint_change` gleich, also auch die `a`-Punkte, Widerspruch. Sonst ist `(t, t′) ∈ Q`, also `b0num ≠ 0` am gewählten Punkt; mit L-36 `b0_change` (beide Nenner ≠ 0) und `div_eq_div_iff` folgt `b_0(t) ≠ b_0(t′)`.

## 3. Abweichungen vom Wortlaut, Lücken

- **Abweichungen vom Wortlaut:** keine. Die Satzköpfe von L-09 und L-10 und die Definition `b0num` sind unverändert.
- **Gemeldete Lücken:** keine. Der Bauplan wird im Beweis von (5R.1) und (5R.3) auf einem kürzeren Weg umgangen (Abschnitt 2); das ist keine Lücke im Bauplan, aber der Lean-Beweis folgt dessen Text dort nicht Schritt für Schritt.
- Keine Änderung an anderen Dateien nötig.

## 4. Lauf in GitHub Actions

Lauf auf dem Pull Request #340 (an `stufe12`), Kopf `a1cfad9` (Stand vor diesem Nachtrag des Berichts, gleiche Lean-Dateien): Workflow „Build lean/ and report axioms“, Lauf 46480145472, Job 142064940900, Ergebnis success.

- `SORRY: 18 declaration(s) with 'declaration uses sorry' in the build log`
- `SORRY: 18 'sorry' token(s) in the sources outside comments`
- `TOTAL: SORRY=25, STANDARD=150`
- `SKELETON <3,2,8> (L-01 to L-36): 25 with sorryAx, 11 without sorryAx (STANDARD), 0 OTHER or MISSING, of 36`
- `[STANDARD] YangBounds.R328.pair_b0`, `AXIOM-RESULT|YangBounds.R328.pair_b0|propext, Classical.choice, Quot.sound`
- `[STANDARD] YangBounds.R328.frame_b0`, `AXIOM-RESULT|YangBounds.R328.frame_b0|propext, Classical.choice, Quot.sound`
- `[STANDARD] YangBounds.R328.b0_change` (unverändert)
- die übrigen Summenzeilen unverändert: `<3,2,7>` 32 STANDARD, `<3,2,5k+2>` 25 STANDARD, `<3,2,5k+3>` 14 STANDARD.

Gegenüber dem Gerüst (S12-10: 20 `sorry`, 27 mit `sorryAx`) fallen genau die beiden `sorry` von L-09 und L-10 weg.

## 5. Geänderte Dateien

| Datei | Änderung | SHA-256 |
|---|---|---|
| `lean/YangBounds/R328Frame.lean` | Beweise von L-09 und L-10, vier Hilfssätze, Modulkommentar | `255e5200ceecc6299d04dfc2a56bf253a3b7c4d65dafcd37543543ea65e7b62d` |
| `lean/prosa/s12_11_bericht.md` | neu, dieser Bericht | – |
