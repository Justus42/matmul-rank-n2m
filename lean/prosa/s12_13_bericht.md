# Bericht S12-13: Beweise von L-14, L-16, L-17 und L-18 (Räume Z, K^Ω, J³_0, D_N)

> Dieser Bericht setzt keinen Status und enthält kein Prüfurteil. Den Status setzt nur der Orchestrator. Maßgeblich ist der Lauf in GitHub Actions auf dem Pull Request mit dem Axiom-Bericht (Abschnitt 5).

- Auftrag: S12-13, Stufe 12, Runde 4, Rolle Formalisierer. Grundlage: `lean/YangBounds/R328Raeume.lean` auf `stufe12` bei `c47bc26`, Bauplan `lean/prosa/s12_328_bauplan.md` (6.3, Schritte (5.5) bis (5.9); Tabelle der Vorlagen in 7 und 11).
- Gelesen: `CLAUDE.md`; aus `lean/prosa/s12_328_bauplan.md` die Schritte (5.4) bis (5.10), (5R.2) mit Nachtrag und die Zeilen der Vorlagen-Tabellen zu (5.5) bis (5.9); `lean/prosa/s12_10_bericht.md` (Kopf, Abschnitte 1 und 2); aus `lean/`: `R328Raeume.lean`, `R328Defs.lean`, `R328Fasern.lean` (Satzköpfe), `FamV0.lean`, `FamDefs.lean`, `K327Defs.lean` (Definitionen), `FamBasics.lean` (`scaled_basics_gen`, `spaces_gen`), `FamBrent.lean` (`decomp_gen`), `FamDelta.lean` (`delta_props`, Kopf), `YangN3Teil3.lean` (`lemma_B`, Kopf); `.github/workflows/lean-project.yml` (Kopf) und `.github/scripts/lean_report.py` (Ausschnitte). Aus `PROTOKOLL.md` auf `main` Abschnitt 3 „Stufe 12“, 5.1, 6 und 11.1. `STATUS.md`, `LOG.md` und die Hinweise der Wegprüfung (`pruefer/berichte/s12-08-wegpruefung.md`, `erkundung/s12-wegpruefung/openrouter/antwort-astra.md`) habe ich nicht gelesen; die Hinweise zu (5.9) betreffen nach dem Auftrag die zweite Herleitung im Bauplan, die ich nicht benutze (Abschnitt 2).
- Nicht gelesen: `erkundung/astra-erweiterung*/`, `erkundung/gemini-frage/`, `pruefvermerke/`, `archiv/`.
- Eingeblendet waren der Index des Projektgedächtnisses und ungefragt die Einzeleinträge `lean-yang-bounds`, `lean-upper-3x2x6`, `lean-build-cloud`, `git-regeln`. Benutzt habe ich daraus nur den Hinweis, die Toolchain aus den GitHub-Releases zu laden.
- Keine Subagenten, keine Fremdmodell-Anfrage. Kein eigenes Axiom, kein `native_decide`. Nichts ins Projektgedächtnis geschrieben.

## 1. Ergebnis

Alle vier Sätze sind ohne `sorry` bewiesen, im unveränderten Wortlaut. In `R328Raeume.lean` steht kein `sorry` mehr.

Lokaler Bau (Lean 4.36.0 aus dem GitHub-Release von `leanprover/lean4`; Mathlib-Cache mit `lake exe cache get` von `cache.mathlib.org`, ohne Sperre; eine Probe mit `curl` auf `lakecache.blob.core.windows.net` gab dagegen 403, wird aber nicht gebraucht): `lake build YangBounds.R328Raeume` erfolgreich. `#print axioms` lokal:

| Aussage | Lean-Name | Axiome (lokal) |
|---|---|---|
| L-14 (5.5) | `YangBounds.R328.Z_le_KOn_Om` | propext, Classical.choice, Quot.sound |
| L-16 (5.7) | `YangBounds.R328.KOn_Om_le_U_sup_Z` | propext, **sorryAx**, Classical.choice, Quot.sound |
| L-17 (5.8) | `YangBounds.R328.J30_eq_delta` | propext, Classical.choice, Quot.sound |
| L-18 (5.9) | `YangBounds.R328.f0N_eq_subP1` | propext, Classical.choice, Quot.sound |

Das `sorryAx` bei L-16 stammt allein aus L-15 (`KOn_Om_le_Kpp` in `R328Fasern.lean`), das L-16 nach dem Bauplan ((5.7) benutzt (5.6)) verwendet und das noch `sorry` trägt. Der Beweis von L-15 ist nicht Teil dieses Auftrags. Sobald L-15 ohne `sorry` vorliegt, hängt L-16 nur noch von den drei Standard-Axiomen ab.

## 2. Beweise

- **L-14** (`Z_le_KOn_Om`): Für j ∈ J³_0 ist Θ(j) = c_1·j_1 + c_2·j_2 (`Fam.decomp_gen`, Teil 3). Für t ∉ Ω hat α_t nach `Fam.scaled_basics_gen` (Teil 4) Rang 1, also nach Teil 5 c_1(t) = c_2(t) = 0, also Θ(j)(t) = 0. Das ist (5.5).
- **L-16** (`KOn_Om_le_U_sup_Z`): Für w ∈ K^Ω ist w ∈ K″ (L-15), also w = k + ζ mit k ∈ K′, ζ ∈ Θ(J³_0) (Voraussetzung `hK`). Nach L-14 ist ζ ∈ K^Ω, also k = w − ζ ∈ K′ ∩ K^Ω = U. Das ist (5.7).
- **L-17** (`J30_eq_delta`): Beweis von `Fam.KS'_fam` mit der Voraussetzung `hd` an Stelle von `Fam.spaces_fam`: δ(D_N³) ⊆ J³_0 nach `Fam.delta_props`; Dimensionsformel für δ auf D_N³, dim D_N³ ≥ 3·dim D_N (`famV0_finrank_cube_ge`), dim ker ≤ dim V_0 (`famV0_finrank_ker_le`), also dim δ(D_N³) ≥ 3·dim D_N − dim V_0 ≥ dim J³_0.
- **L-18** (`f0N_eq_subP1`): Beweis von `Fam.V0_fam` mit den Voraussetzungen `hV` und `hd` an Stelle von `Fam.spaces_fam`: S := Ŝ eingebettet hat dim S = dim V_0 (`Fam.spaces_gen`), S ≠ 0 wegen V_0 ≠ 0, also nach `YangN3Teil3.lemma_B` dim(V_0 + a_1·V_0 + a_2·V_0) ≥ dim V_0 + 2 ≥ dim D_N; mit V_0·P_1 ⊆ D_N (`famV0_subP1_le`) folgt Gleichheit. Das ist die erste Herleitung von (5.9) im Bauplan (Tabelle in 7: „Vorlage `Fam.V0_fam` … über `YangN3Teil3.lemma_B`“). Die zweite Herleitung über den kleinsten größten Index (mit der nicht ausgeschriebenen Linearkombination und dem doppelt belegten Buchstaben W, auf die die Wegprüfung hinweist) wird in Lean nicht benutzt.

## 3. Abweichungen vom Wortlaut, Lücken

- Abweichungen vom Wortlaut: keine. Die vier Satzköpfe sind zeichengleich mit `c47bc26`.
- Gemeldete Lücken: keine.
- Geändert außerhalb der Beweise: in `R328Raeume.lean` ein zusätzlicher Import `public import YangBounds.R328Fasern` (für L-15; `R328Fasern.lean` importiert `R328Raeume.lean` nicht, kein Kreis) und der Absatz im Kopfkommentar, der sagte, alle vier trügen `sorry`.
- Hinweis: In L-17 wird die Voraussetzung `hs : Scaled alg` nicht gebraucht; Lean meldet dazu eine Linter-Warnung („Variable name `hs` is not explicitly referenced“). Die Voraussetzung bleibt, weil der Wortlaut unverändert bleiben soll.

## 4. Dateien

| Datei | Inhalt |
|---|---|
| `lean/YangBounds/R328Raeume.lean` | Beweise von L-14, L-16, L-17, L-18 |
| `lean/prosa/s12_13_bericht.md` | dieser Bericht |

Keine anderen Dateien geändert (`Axioms.lean`, `lean_report.py`, Workflows, Aussagen- und Definitionsdateien unverändert).

## 5. Lauf in GitHub Actions

Lauf auf dem Pull Request #339 am Commit `c559c4a` (Beweise und erste Fassung dieses Berichts): Workflow „Lean build (own project lean/)“, Lauf 46480143028, Job 142064932296 „Build lean/ and report axioms“, Ergebnis success. Danach wurde nur dieser Abschnitt des Berichts nachgetragen; der Lauf auf dem letzten Commit des Pull Requests steht in der Meldung an den Orchestrator.

- `SORRY: 16 declaration(s) with 'declaration uses sorry' in the build log` (vorher 20)
- `SORRY: 16 'sorry' token(s) in the sources outside comments`
- `TOTAL: SORRY=24, STANDARD=151`
- `SKELETON <3,2,8> (L-01 to L-36): 24 with sorryAx, 12 without sorryAx (STANDARD), 0 OTHER or MISSING, of 36`
- übrige Summenzeilen unverändert: `<3,2,7>` 32, `<3,2,5k+2>` 25, `<3,2,5k+3>` 14 STANDARD.

Zeilen des Axiom-Berichts zu den vier Sätzen:

- `R328|L-14|STANDARD|YangBounds.R328.Z_le_KOn_Om`
- `R328|L-16|SORRY|YangBounds.R328.KOn_Om_le_U_sup_Z` (allein über L-15: `R328|L-15|SORRY|YangBounds.R328.KOn_Om_le_Kpp`)
- `R328|L-17|STANDARD|YangBounds.R328.J30_eq_delta`
- `R328|L-18|STANDARD|YangBounds.R328.f0N_eq_subP1`

**Nachtrag nach dem Einholen von `stufe12`.** Nach dem Lauf oben wurde `stufe12` bei `956c31f` per gewöhnlichem Merge in den Zweig geholt; dort liegt L-15 inzwischen bewiesen (S12-12). Lokal zeigt `#print axioms` danach für alle vier Sätze, auch L-16, nur propext, Classical.choice, Quot.sound. Maßgeblich ist der Lauf auf dem letzten Commit des Pull Requests; seine Lauf- und Jobnummer und die Zeilen des Axiom-Berichts stehen in der Meldung an den Orchestrator.
