# Bericht S12-15: L-24 bis L-27 (Hauptfall |Y| = 28) in Lean

> Dieser Bericht setzt keinen Status und enthält kein Prüfurteil. Maßgeblich ist der Lauf in GitHub Actions auf dem Pull Request und die Prüfung nach Abschnitt 5 des Protokolls.

- Auftrag: S12-15, Stufe 12, Runde 4, Rolle Formalisierer. Grundlage: `lean/prosa/s12_328_bauplan.md` (Abschnitt 6.3, Schritte (5.0) bis (5.18); Abschnitt 11.2) und `lean/prosa/s12_10_bericht.md` (Abschnitt 8) auf `stufe12` bei `c47bc26`.
- Gelesen: `CLAUDE.md`; aus dem Bauplan die Abschnitte 0 bis 6 und 11; aus dem Bericht S12-10 die Abschnitte 8 und 9; in `lean/YangBounds/` ganz `R328HauptDaten.lean`, `R328HauptBuendel.lean`, `R328Haupt.lean`, `R328Defs.lean`, `R328Buendel.lean`, `R328Kern.lean`, `R328Fasern.lean`, `R328Raeume.lean`, `R328Einschr.lean`; die Satzköpfe und Hilfssätze von `R328D.lean` (`d1` bis `d4`, `Fl_fst`, `Fl_snd`, `Gmap_apply`); die Satzköpfe von `Fam3Spaces.lean` (`spaces_fam3`), `Fam3Kpp.lean` (`kpp_fam3`), `Fam3K1.lean` (`k1`), `Fam3K2.lean` (`k2`), `Fam3K3.lean` (`k3`), `FamBrent.lean` (`decomp_gen`), `FamBasics.lean` (`scaled_basics_gen`, `basics_aVec_zero`); die Definitionen in `K327Defs.lean` und `FamDefs.lean`; die Zeilen zu L-24 bis L-27 in `lean/Axioms.lean`; Ausschnitte aus `.github/scripts/lean_report.py`. Aus `PROTOKOLL.md` auf `main` den Abschnitt 3 „Stufe 12“. Nicht gelesen: die Abschnitte 5 und 6 des Protokolls, `STATUS.md`, `LOG.md`, die Wegprüfung und die Antwort von GPT 6.2 Astra; der Weg steht im Bauplan, und die vier Sätze gingen im Wortlaut durch.
- Eingeblendet waren der Index des Projektgedächtnisses und ungefragt die Einzeleinträge `lean-yang-bounds`, `lean-build-cloud`, `git-regeln`, `lean-upper-3x2x6`. Benutzt habe ich daraus nur den Hinweis, die Toolchain aus dem GitHub-Release von `leanprover/lean4` zu laden. Ins Gedächtnis geschrieben habe ich nichts.
- Keine Subagenten, kein Fremdmodell.

## 1. Ergebnis

| Nr. | Lean-Name | Datei | Wortlaut | Axiome (lokal, `#print axioms`) |
|---|---|---|---|---|
| L-24 | `YangBounds.R328.haupt_data` | `R328HauptDaten.lean` | unverändert | `propext`, `Classical.choice`, `Quot.sound` |
| L-25 | `YangBounds.R328.haupt_support` | `R328HauptDaten.lean` | unverändert | `propext`, `sorryAx`, `Classical.choice`, `Quot.sound` |
| L-26 | `YangBounds.R328.haupt_pencil` | `R328HauptBuendel.lean` | unverändert | `propext`, `sorryAx`, `Classical.choice`, `Quot.sound` |
| L-27 | `YangBounds.R328.haupt` | `R328Haupt.lean` | unverändert | `propext`, `sorryAx`, `Classical.choice`, `Quot.sound` |

Keiner der vier Sätze trägt ein eigenes `sorry`. L-24 hängt nur an Sätzen aus Stufe 11 und ist frei von `sorryAx`. L-25, L-26 und L-27 benutzen, wie vom Auftrag erlaubt, Aussagen des Gerüsts, die in dieser Runde in anderen Aufträgen bewiesen werden und auf `stufe12` bei `c47bc26` noch `sorry` tragen; daher `sorryAx` im Axiom-Bericht. Im Einzelnen:

- L-25: L-11 `fibers_YO`, L-13 `dsp_eq_prod`, L-16 `KOn_Om_le_U_sup_Z`, L-17 `J30_eq_delta`, L-18 `f0N_eq_subP1`, L-19 `chi_Z_le`, L-20 `chi_V0_le`.
- L-26: L-24, L-25, L-13; dazu (D2) `d2` (ohne `sorry`).
- L-27: L-24, L-26, L-21 `pencil`, L-22 `fl_linear`, L-23 `key_zero`.

Lokaler Bau: Lean 4.36.0 aus dem GitHub-Release von `leanprover/lean4`, Mathlib-Cache über `lake exe cache get` (`cache.mathlib.org`), beides ohne Sperre. `lake build` des ganzen Projekts: „Build completed successfully (4451 jobs)“. In den drei Dateien keine Warnung. Die `sorry`-Warnungen des Baus stehen nur noch in `R328Frame.lean`, `R328Fasern.lean`, `R328Raeume.lean`, `R328Einschr.lean`, `R328Buendel.lean`, `Upper3x2x8.lean` und den Aussagen-Dateien unter `MatMulRank/` (dort gewollt). Kein `native_decide`, kein neues Axiom.

## 2. Abweichungen vom Wortlaut

Keine. Die Satzköpfe der vier Sätze sind zeichengleich mit `stufe12` bei `c47bc26`. Geändert habe ich außerhalb der Beweise nur:

- Importe: `R328HauptDaten.lean` importiert zusätzlich `R328Fasern`, `R328Raeume`, `R328Einschr` (für L-11, L-13, L-16 bis L-20), `R328Haupt.lean` zusätzlich `R328Buendel` (L-21; vorher nur mittelbar über `R328HauptBuendel` importiert). Kein Ring von Importen: Keine dieser Dateien importiert eine der drei Haupt-Dateien.
- Die Kopfkommentare der drei Dateien: „Carries a `sorry`“ bzw. „Both carry a `sorry`“ ersetzt durch den Hinweis auf diesen Auftrag.

## 3. Beweisgang (Zuordnung zum Bauplan)

**L-24 (5.0).** `spaces_fam3` und `kpp_fam3` mit k = 1 geben dim K′ = 15, die beiden Fälle und dim K″ = dim K′ + dim J³_0; `k1` (Teil 4) macht K″ zum 𝒜-Modul, `k2` gibt 78 ≤ 2·dim K″ + 28. Fall 2 (dim J³_0 = 9, dim K″ = 24) widerspricht dem; also Fall 1 und dim K″ = 25. Für K″ = K′ + Z: K′ ⊆ K″ nach Definition, Z ⊆ K″ aus `k1` Teil 1 mit a_0 = 1 (`basics_aVec_zero`); dim Z = dim J³_0 = 10, weil Θ auf J³_0 injektiv ist (`decomp_gen` Teil 4), und K′ ∩ Z = 0 (`k1` Teil 2); also dim(K′ + Z) = 25 = dim K″ und Gleichheit (`Submodule.eq_of_le_of_finrank_eq`). |Ω| = 11: jedes α_t hat Rang 1 oder 2 (`scaled_basics_gen`), also |Y| + |Ω| = 39.

**L-25 (5.3), (5.4), (5.12).** Mit L-24 gilt die Gleichheit 2·39 = 2·dim K″ + |Y|, also D = U × U (L-13). (D1) gibt dim D = 2, also dim U = 1 (dim(U × U) = 2·dim U über das injektive `prodMap` der Inklusionen), und U = K·x mit x ≠ 0 (`finrank_eq_one_iff'`). Für z ∈ Ω liegt die Faser T von z in Ω (L-11; z liegt nicht in Y). Für w ∈ K^T: w ∈ K^Ω, also w = u + ζ mit u ∈ U, ζ ∈ Z (L-16); χ_T·ζ ∈ χ_T·V_0 (L-19 mit L-17, L-18; Zahlenvoraussetzungen 10 + 2 ≤ 12 und 4 ≤ 2 + 2, V_0 ≠ 0 aus dim V_0 = 2) ⊆ χ_T·U (L-20 mit D ⊆ U × U); wegen χ_T·w = w folgt w = c·(χ_T·x). Mit w = e_z folgt x(z) ≠ 0; mit w = e_t für t ∈ T, t ≠ z, Auswertung an z und t ein Widerspruch, also T = {z}.

**L-26 (5.13), (5.15).** Wähle z_0 ∈ Ω (|Ω| = 11), dort x(z_0) ≠ 0. Nach (D2) und D = U × U = K·x × K·x liegen beide Komponenten von F_{e_i}(h) in K·x. R und S sind als lineare Abbildungen gebaut: R(h)_i := F_{e_i}(h)_1(z_0)/x(z_0), S(h)_i := F_{e_i}(h)_2(z_0)/x(z_0) (`LinearMap.pi` aus Projektion, `fst`/`snd` und `Fl`); dann F_{e_i}(h) = (R(h)_i·x, S(h)_i·x). Für z ∈ Ω gibt (D2), an z ausgewertet und durch x(z) geteilt: b_0(z)·R(h) − S(h) = (w_h(z)/x(z))·(c_1(z), c_2(z)), also verschwindet `det2` je zweier solcher Vektoren. Drei Punkte von Ω (`Finset.exists_subset_card_eq`, `orderEmbOfFin`) liegen nach L-25 in verschiedenen Fasern, haben also verschiedene a-Punkte, und (FB) gibt drei verschiedene Werte X_i = b_0(z_i).

**L-27 (5.14), (5.17), (5.18).** Aus L-22 und L-26: F_λ(h) = ((λ_1R_1(h) + λ_2R_2(h))·x, (λ_1S_1(h) + λ_2S_2(h))·x). L-21 gibt (A1) oder (A2).
(A1): F_λ = 0 auf D_N; für v ∈ V_0 liegen v und ℓ·v = λ_1·a_1v + λ_2·a_2v in D_N, und L-23 gibt v = 0. Also V_0 = 0 gegen dim V_0 = 2 (L-24).
(A2): Sei V_0′ das Urbild von V_0 in D_N (dim 2, `comapSubtypeEquivOfLe`). dim ker f ≥ 4 − 1 = 3 (Rangsatz, dim D_N = 4 aus L-24), also dim(V_0′ ∩ ker f) ≥ 2 + 3 − 4 = 1; wähle v ≠ 0 darin. Wähle λ ≠ 0 mit λ_1·f(a_1v) + λ_2·f(a_2v) = 0 (λ = (0, 1), falls f(a_2v) = 0, sonst λ = (f(a_2v), −f(a_1v))). Dann f(v) = f(ℓ·v) = 0, also R = S = 0 an v und ℓ·v, F_λ(v) = F_λ(ℓ·v) = 0, und L-23 gibt v = 0, ein Widerspruch.

Gegenüber dem Bauplan nur in der Form anders: In (A2) schätzt der Beweis dim(V_0 ∩ ker f) über die Dimensionsformel für Summe und Schnitt in D_N ab statt über die Kodimension von ker f; das ist dieselbe Rechnung.

## 4. Lücken

Keine gefunden. Jeder Schritt von (5.0), (5.3), (5.4), (5.12) bis (5.15), (5.17) und (5.18) ging in Lean durch, wie er im Bauplan steht. Die Schritte (5.1), (5.2), (5.5) bis (5.11), (5.14), (5.16), (5.17) stecken in den benutzten Gerüst-Aussagen L-11 bis L-23 und sind nicht Gegenstand dieses Auftrags. Das ersetzt keine Prüfung nach Abschnitt 5.

## 5. Geänderte Dateien

- `lean/YangBounds/R328HauptDaten.lean` (Beweise von L-24, L-25; Importe; Kopfkommentar)
- `lean/YangBounds/R328HauptBuendel.lean` (Beweis von L-26; Kopfkommentar)
- `lean/YangBounds/R328Haupt.lean` (Beweis von L-27; Import; Kopfkommentar)
- `lean/prosa/s12_15_bericht.md` (dieser Bericht)

`Axioms.lean`, `lean_report.py`, Workflows, Aussagen-Dateien und Definitionen in anderen Dateien sind unverändert. Eine Änderung dort brauche ich nicht.

## 6. Verbrauch

Keine Subagenten, keine Fremdmodell-Anfragen. Rechenblöcke: lokaler Bau (Mathlib aus dem Cache, jeder Block unter 30 Minuten). Dauer aus Git: Vergabe 17:57 UTC, Commits auf dem Zweig `claude/project-thread-1yt0g8`.
