# Bericht S13-R3-A: Schlusslauf auf `stufe13`

Auftrag S13-R3-A, Stufe 13, Runde 3. Grundlage: `PROTOKOLL.md` Version 0.15, Abschnitt 3, Stufe 13 (Absätze „Schlusslauf“ und „Abweichungen und Fortschritt“), und `CLAUDE.md`, beide auf `main` gelesen. Dieser Bericht setzt keinen Status. Keine Fremdmodell-Anfragen, keine eigenen Subagenten, kein Gedächtniseintrag. Eingeblendet war das Projektgedächtnis (Index und zwei Einträge zum Lean-Bau). Daraus wurde nichts als gegeben übernommen.

## 1. Geprüfter Commit

`a946f8b713d85b8379abd5b6cee1a7f485bda7df` auf `stufe13`, der Merge von Pull Request 596. Gegenüber dem vorigen Stand `049cf8c` ändert er nur `.github/workflows/zweitlauf.yml` und `.github/scripts/s13_dependencies.lean` (neu) und legt `lean/prosa/s13_abhaengigkeiten.md` an. Keine Lean-Datei unter `lean/` wurde geändert.

## 2. Was geändert wurde (Pull Request 596)

- `.github/workflows/zweitlauf.yml`:
  - `#print axioms` auch für `MatMulRank.rank_three_two_slope_402_83` (Import `MatMulRank.SolutionSlope40283`) und `YangBounds.lower_bound_slope_402_83` (Import `YangBounds.SlopeKappa`). Neue Variable: `THEOREMS_SLOPE`.
  - Neuer Schritt `leanchecker --fresh` auf `MatMulRank.SolutionSlope40283`.
  - Neuer Schritt, der das Programm der Abhängigkeitsliste ausführt, mit Artefakt `s13-dependencies`. Er läuft direkt nach dem Axiom-Schritt.
  - Auslöser jetzt auch bei Änderungen am Programm.
- `.github/scripts/s13_dependencies.lean`: das Lean-Programm, das die Abhängigkeitsliste erzeugt (Wortlaut in `lean/prosa/s13_abhaengigkeiten.md`).
- `lean/prosa/s13_abhaengigkeiten.md`: die Abhängigkeitsliste.

`lean-project.yml`, `comparator.yml` und `lean_report.py` blieben unverändert. Sie kannten den Endsatz schon seit S13-R1-A.

## 3. Die vier Läufe auf `a946f8b`

| Lauf | Workflow | Lauf-Nr. | Job-Nr. | Zeit (UTC) | Ergebnis |
|---|---|---|---|---|---|
| Bau und Axiom-Bericht, mit dem Vergleich der 19 Dateien | Lean build (own project lean/) | 47713293239 | 146283749487 | 06.12. 22:58 bis 23:03 | grün |
| Zweitlauf | Second run (fresh build + lean4checker) | 47713293266 | 146283749700 | 06.12. 22:58 bis 07.12. 00:02 | grün |
| Comparator | Comparator (Challenge vs Solution) | 47713293254 | 146283749381 | 06.12. 22:58 bis 23:16 | grün |

Aus dem Log von Job 146283749487 (`commit: a946f8b…`):

- **Bau:** `lake build` grün.
- **sorry:** „SORRY: 0 declaration(s) with 'declaration uses sorry' in the build log“ und „SORRY: 0 'sorry' token(s) in the sources outside comments“. Die Satzplätze der Aussagen-Dateien sind wie bisher gesondert ausgewiesen.
- **Axiom-Bericht:**
  - `AXIOM-RESULT|YangBounds.lower_bound_slope_402_83|propext, Classical.choice, Quot.sound`
  - `AXIOM-RESULT|MatMulRank.rank_three_two_slope_402_83|propext, Classical.choice, Quot.sound`
  - Die beiden mitportierten Zwischenaussagen `YangBounds.lower_bound_slope_150_31` und `YangBounds.lower_bound_yang_plus_one_seventeen_all` zeigen dieselben drei Axiome. Sie erhalten keinen Status.
- **Gemeinsame Definitionen:** „shared definitions and imports identical in all six statement files“, darunter `MatMulRank/ChallengeSlope40283.lean` (33 Blockzeilen).

Aus dem Log von Job 146283749700 (`CHECKED COMMIT: a946f8b…`), frischer Checkout ohne Build-Reste, offizieller Mathlib-Cache:

- **Bau:** frischer Bau grün.
- **leanchecker über alle Module:** `L4C-SUMMARY|checked=132|ok=132|failed=0`.
- **`#print axioms`:**
  - `'MatMulRank.rank_three_two_slope_402_83' depends on axioms: [propext, Classical.choice, Quot.sound]`
  - `'YangBounds.lower_bound_slope_402_83' depends on axioms: [propext, Classical.choice, Quot.sound]`
  - Im Bau-Log steht außerdem `sorryAx` für `MatMulRank.rank_three_two_slope_402_83` aus `MatMulRank/ChallengeSlope40283.lean:57`. Das ist der Satzplatz der Aussagen-Datei, die mit `sorry` endet wie die fünf anderen. Die Lösungsdatei zeigt nur die drei Standard-Axiome.
- **`leanchecker --fresh`:** `L4C-FRESH|MatMulRank.SolutionSlope40283|exit=0`. Die fünf älteren Module stehen ebenfalls auf `exit=0`.
- **Abhängigkeitsliste:** Programm-SHA-256 `0c922d46…c867f`. `DEPS-CLOSURE|project constants reached=680|theorems among them=514`, `DEPS-TOTAL|used=487|unused=513`. Alle Zeilen `DEPS-…` sind gleich wie im Lauf auf dem Kopf von PR 596 (Lauf 47707645475, Job 146265764213, Commit `82421a9`), aus dem `lean/prosa/s13_abhaengigkeiten.md` übertragen ist.

Aus dem Log von Job 146283749381 (`CHECKED COMMIT: a946f8b…`), Paar `slope` (`comparatorSlope40283.json`):

- `COMPARATOR-RESULT|slope|runA|exit=0`
- `COMPARATOR-RESULT|slope|runB|exit=0`
- `COMPARATOR-RESULT|slope|con-ron|exit=0`
- Gegenprobe ohne `Classical.choice`: `COMPARATOR-RESULT|slope|control|exit=1 (expected non-zero)`
- `COMPARATOR-SUMMARY|slope|MatMulRank.ChallengeSlope40283|MatMulRank.SolutionSlope40283|OK`
- Die fünf älteren Paare (444, 327, fam, fam3, 328) stehen ebenfalls auf `OK`.

## 4. Vergleich der 19 Dateien mit ihren Quellen

Schritt „The 19 files of stage 13 are identical to their sources under erkundung/“ in Job 146283749487: „compared 19 files“, keine Zeile `DIFFERS`. Je Paar eine Zeile `PORT-COMPARE|…|IDENTICAL`. Die SHA-256-Summen im Log sind dieselben wie in `lean/prosa/s13_r1_portierung_bericht.md`, Abschnitt 1, für alle 19 Dateien.

## 5. Abhängigkeitsliste

`lean/prosa/s13_abhaengigkeiten.md`, erzeugt von `.github/scripts/s13_dependencies.lean`. Nach Dateien geordnet, je Kettendatei mit der Zahl der benutzten und der nicht benutzten Deklarationen. Dazu kommen die weiteren Projektdateien, von denen der Endsatz abhängt, und die Namen aller benutzten Deklarationen.

- In drei der 17 Kettendateien erreicht der Endsatz keine Deklaration: `SlopeQuadraticBound.lean` (0 von 3), `SlopeGrowth.lean` (0 von 12) und `SlopeGrowthTwo.lean` (0 von 20).
- In `SlopeMovingRelations1.lean` und `SlopeFiberK52.lean` erreicht er je eine.

Die Liste ändert keine Lean-Datei und setzt keinen Status.

## 6. Abweichungen

Keine im Sinne des Protokolls. Keine der 19 Dateien wurde geändert. Alle sind zeichengleich mit ihrer Quelle und bauen. Der Bau zeigt kein `sorry` außerhalb der Satzplätze, keine eigenen Axiome und für den Endsatz nur Standard-Axiome. Kein `native_decide`.

Zum Ablauf:

- Im ersten Zweitlauf auf PR 596 (Lauf 47701982267, Job 146247859424, Commit `4b2c82e`) schlug nur der Schritt der Abhängigkeitsliste fehl, weil die Hauptfunktion des Programms `main` hieß. Lean verlangt für diesen Namen den Typ eines Einstiegspunkts. Nach der Umbenennung in `depsMain` lief der Schritt grün. Alle anderen Schritte jenes Laufs waren grün.
- In der Arbeitsumgebung ließ sich Lean nicht laden. Verweigert wurden `release.lean-lang.org` (Toolchain über elan) und `lakecache.blob.core.windows.net` (Mathlib-Cache), jeweils mit 403. Auch das Artefakt aus Actions war nicht abrufbar: `productionresultssa31.blob.core.windows.net` antwortete mit 403. Die Abhängigkeitsliste ist deshalb nur in Actions erzeugt und aus dem Job-Log übertragen. Das Programm ist Teil des Schlusslaufs und läuft auf demselben Commit wie Bau, Zweitlauf und Comparator.

## 7. Verbrauch

Ein Thread, keine Subagenten, keine Fremdmodell-Anfragen. Dauer nach den Git-Zeitstempeln.
