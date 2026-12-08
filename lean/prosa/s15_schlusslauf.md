# S15-R3-A: Schlusslauf der Stufe 15

Auftrag S15-R3-A (Stufe 15, Runde 3), nach `PROTOKOLL.md` Version 0.17, Abschnitt 3, Stufe 15, Absätze „Schlusslauf“, „Charakteristik 2“ und „Abweichungen und Fortschritt“. Dieser Bericht setzt keinen Status. Er ändert keine Lean-Datei unter `lean/` und nichts unter `erkundung/` oder auf `main`.

## 1. Geprüfter Commit

- **Schlusslauf-Commit:** `f7252d9a614fcc2a799b43f64f837d5cd7ab5d34` auf `stufe15` (Merge von PR 753, S15-R3-B).
- Der Auftrag nennt den Kopf von `stufe15` ab `3b39139`. Der Bau auf `3b39139` (Lauf 48102425253) wurde abgebrochen, weil der Merge von PR 753 einen neuen Lauf in derselben Concurrency-Gruppe auslöste (Schritt „Build libraries …“ cancelled). Deshalb belegt dieser Bericht alle Läufe auf `f7252d9`. Zwischen `3b39139` und `f7252d9` ändern sich nur `lean/prosa/s15_r3_b_wegstellen.md` und `lean/prosa/s15_steigung_weg.md` (`git diff --stat 3b39139 f7252d9`); alle Lean-Dateien, Konfigurationen und Workflows sind gleich.
- Prüfsummen auf `f7252d9` (aus dem Comparator-Log, Schritt „Record commit, toolchain and configurations“, und lokal nachgerechnet):
  - `lean/MatMulRank/ChallengeBundle6313.lean` `6646fdec54960019288b93f25ec8865299d35cc2874d45ae69fbf10a45af40e2`
  - `lean/MatMulRank/SolutionBundle6313.lean` `bd0e64d948823826810f6a35c63dd5a42a472cb9cb2dc7e6e0399d1faf3ea31d`
  - `lean/MatMulRank/Definitions.lean` `98eb2347b1c741c3683414fc0eb24547b3e1f6335901cecc1087cdbae656bb44`
  - `lean/comparatorBundle6313.json` `f2a19f9efe635d3251207725ebf49f23806d201aaaac401bb4706ac6f552b3b2`
- Toolchain `leanprover/lean4:v4.36.0`, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.

Alle Angaben unten habe ich selbst aus den Job-Logs gelesen (über die REST-API, `actions/jobs/{id}/logs`).

## 2. Ergebnisse

| Teil | Workflow | Lauf | Job | Ergebnis |
|---|---|---:|---:|---|
| Bau, Axiom-Bericht, Vergleich der sechs Dateien, Probe | `lean-project.yml` | 48103290835 | 147608350116 | success |
| Comparator | `comparator.yml` | 48103290864 | 147632371030 | success |
| Zweitlauf | `zweitlauf.yml` | 48103290957 | 147650325773 | success |

### 2.1 Bau und Axiom-Bericht (Lauf 48103290835, Job 147608350116)

- Checkout `f7252d9a614fcc2a799b43f64f837d5cd7ab5d34`; die Schritte „#print axioms …“ und die beiden Proben schreiben `commit: f7252d9a614fcc2a799b43f64f837d5cd7ab5d34`.
- `Build completed successfully (5581 jobs).`
- `sorry`: `SORRY: 0 declaration(s) with 'declaration uses sorry' in the build log` und `SORRY: 0 'sorry' token(s) in the sources outside comments`. Gezählt als gewollt nur die Löcher der acht Aussagen-Dateien, darunter `lean/MatMulRank/ChallengeBundle6313.lean:100` und `:107` (die beiden Sätze der Aussagen-Datei).
- Axiom-Bericht: `TOTAL: STANDARD=187`, keine Zeile `NOT STANDARD`. Darunter `[STANDARD] YangBounds.lower_bound_slope_63_13` (S15, `SlopeSixtyThreeFinal.lean`), `YangBounds.slope_63_13_algorithm_length`, `YangBounds.lower_bound_slope_63_13_ne_two` und `YangBounds.slope_63_13_algorithm_length_ne_two` (Zwischenaussagen, die beiden letzten nur unter 2 ≠ 0), je mit `['Classical.choice', 'Quot.sound', 'propext']`.
- Getrennte Prüfung der Lösungsdatei (Schritt „#print axioms for the stage 15 solution module, separate file (S15-R1-A)“): `S15-CHECK|MatMulRank/SolutionBundle6313.lean present, separate check runs`, dann
  - `S15-AXIOMS|YangBounds.lower_bound_slope_63_13|STANDARD|Classical.choice, Quot.sound, propext`
  - `S15-AXIOMS|MatMulRank.yang_plus_one_from_twelve|STANDARD|…`
  - `S15-AXIOMS|MatMulRank.rank_three_two_yang_plus_one|STANDARD|…`
  - `S15-AXIOMS|MatMulRank.rank_three_two_slope_63_13|STANDARD|…`
  - `S15-TOTAL: STANDARD=4`
- Im Bau-Log selbst: `'MatMulRank.rank_three_two_yang_plus_one' depends on axioms: [propext, Classical.choice, Quot.sound]` und `'MatMulRank.rank_three_two_slope_63_13' depends on axioms: [propext, Classical.choice, Quot.sound]` aus `MatMulRank/SolutionBundle6313.lean:48` und `:49`.

### 2.2 Vergleich der sechs Dateien mit ihren Quellen (derselbe Job)

Schritt „The 6 files of stage 15 are identical to their sources under erkundung/ (S15-R1-A)“, `compared 6 files`, jede Zeile `IDENTICAL`:

| Datei unter `lean/` | Quelle unter `erkundung/steigung-150-31/lean/` | SHA-256 |
|---|---|---|
| `YangBounds/SlopeSixtyThree.lean` | `paket-20/SlopeSixtyThree.lean` | `2b527312d1e112ff02d2e460d494577e967fbd4d70198f99a61a09f7b2af2f1f` |
| `YangBounds/SlopeSixtyThreeCharTwo.lean` | `paket-20/SlopeSixtyThreeCharTwo.lean` | `03bd1ddc718de0c2f92f362c546b278634b0209473c405d81070fbc55824b9e1` |
| `YangBounds/SlopeConstantInputs.lean` | `paket-21/SlopeConstantInputs.lean` | `22f872d2b144f3aeab6e165364385d979e8588ed13d0c3e0e54dfbdaeaf9b4a7` |
| `YangBounds/SlopeQuotientKappa.lean` | `paket-22/SlopeQuotientKappa.lean` | `57e5830a6220905cabccbd0151880047fb222bdc23ea1f653b90c1344c0d2243` |
| `YangBounds/SlopeQuadraticReturn.lean` | `paket-23/SlopeQuadraticReturn.lean` | `c975d798614636916d6ff27a3f4856ed029622127729304d63c7f891c8ffe40e` |
| `YangBounds/SlopeSixtyThreeFinal.lean` | `paket-24/SlopeSixtyThreeFinal.lean` | `ef43bdbc65bf0b38ef01c504179f6ffa74249412c42c76c18c2853ce1f14ad7b` |

Die Vergleiche der Stufen 13 (19 Dateien) und 14 (13 Dateien) liefen im selben Job grün. Der Vergleich der gemeinsamen Definitionen meldet für alle acht Aussagen-Dateien `shared definitions and imports identical (33 block lines)`, auch für `MatMulRank/ChallengeBundle6313.lean`.

### 2.3 Probe über `ZMod 2` und `ZMod 3` (derselbe Job)

Schritt „Probe of both stage 15 theorems over ZMod 2 and ZMod 3 (S15-R2-A)“, `commit: f7252d9…`, `program: .github/scripts/s15_probe.lean sha256 74c0587ac6ab5bd6d66925dc4efdb27fdecc9bf954dea5661ca7f42fd99eb408`, `IMPORT-GUARD|../.github/scripts/s15_probe.lean|OK`. Lean gibt aus:

```
MatMulRank.rank_three_two_yang_plus_one
  (ZMod 2) : ∀ (m : ℕ), 12 ≤ m → 24 * m + 7 ≤ 5 * MatMulRank.tensorRank (ZMod 2) 3 2 m
MatMulRank.rank_three_two_yang_plus_one
  (ZMod 3) : ∀ (m : ℕ), 12 ≤ m → 24 * m + 7 ≤ 5 * MatMulRank.tensorRank (ZMod 3) 3 2 m
MatMulRank.rank_three_two_slope_63_13 (ZMod 2) : ∀ (m : ℕ), 63 * m ≤ 13 * MatMulRank.tensorRank (ZMod 2) 3 2 m
MatMulRank.rank_three_two_slope_63_13 (ZMod 3) : ∀ (m : ℕ), 63 * m ≤ 13 * MatMulRank.tensorRank (ZMod 3) 3 2 m
'MatMulRank.rank_three_two_yang_plus_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.rank_three_two_slope_63_13' depends on axioms: [propext, Classical.choice, Quot.sound]
PROBE15-EXIT|0
PROBE15-AXIOMS|MatMulRank.rank_three_two_yang_plus_one|STANDARD
PROBE15-AXIOMS|MatMulRank.rank_three_two_slope_63_13|STANDARD
PROBE15-RESULT|OK
```

Die Probe läuft durch. Die Probe der Stufe 14 (`s14_probe.lean`) lief im selben Job mit `PROBE-RESULT|OK`.

### 2.4 Comparator (Lauf 48103290864, Job 147632371030)

Checkout `f7252d9a614fcc2a799b43f64f837d5cd7ab5d34`. Paar `bundle6313`, Konfiguration `comparatorBundle6313.json` mit `challenge_module` `MatMulRank.ChallengeBundle6313`, `solution_module` `MatMulRank.SolutionBundle6313`, `theorem_names` `["MatMulRank.rank_three_two_yang_plus_one", "MatMulRank.rank_three_two_slope_63_13"]` und `permitted_axioms` `propext`, `Quot.sound`, `Classical.choice`:

- Lauf A (`lake comparator` mit NanoDa): Export mit beiden Namen (`Exporting #[…, MatMulRank.rank_three_two_yang_plus_one, MatMulRank.rank_three_two_slope_63_13, …]`), `nanoda kernel accepts the solution`, `Lean default kernel accepts the solution`, `Your solution is okay!`, `COMPARATOR-RESULT|bundle6313|runA|exit=0`.
- Lauf B (Exporte, Richter in leerer Umgebung): Exporte `challenge.export` `9184c107…b465b7` (7625707 Bytes) und `solution.export` `b575f3d8…be45f1` (322495147 Bytes), beide Kerne akzeptieren, `Your solution is okay!`, `COMPARATOR-RESULT|bundle6313|runB|exit=0`.
- con-ron: `accepted 30100 declarations (--verified)`, `exit=0`.
- Gegenprobe (ohne `Classical.choice`): `error: Illegal axiom detected: 'Classical.choice'`, `COMPARATOR-RESULT|bundle6313|control|exit=1 (expected non-zero)`.
- `COMPARATOR-SUMMARY|bundle6313|MatMulRank.ChallengeBundle6313|MatMulRank.SolutionBundle6313|OK`.

Die sieben übrigen Paare (444, 327, fam, fam3, 328, slope, bundle) melden im selben Job ebenfalls `OK`.

### 2.5 Zweitlauf (Lauf 48103290957, Job 147650325773)

- Frischer Checkout `f7252d9a614fcc2a799b43f64f837d5cd7ab5d34` (`CHECKED COMMIT: f7252d9…`, `subject: Merge pull request #753 …`), `olean/ilean/trace files in fresh checkout: 0`, elan und Mathlib-Cache vorher nicht vorhanden; Toolchain ohne Cache installiert, offizieller Mathlib-Cache.
- `lake build`: `Build completed successfully (5581 jobs).`, darin `'MatMulRank.rank_three_two_slope_63_13' depends on axioms: [propext, Classical.choice, Quot.sound]` aus `MatMulRank/SolutionBundle6313.lean:49`.
- leanchecker über jedes Projektmodul: `L4C-SUMMARY|checked=152|ok=152|failed=0`, darunter `L4C-RESULT|proj_mods|MatMulRank.SolutionBundle6313|exit=0`.
- Axiome in getrennter Datei (Schritt „#print axioms for the stage 15 solution module, separate file (S15-R2-A)“): `BUNDLE-IMPORTS-S15|1`; Lean druckt die Typen
  - `MatMulRank.rank_three_two_yang_plus_one : ∀ (K : Type u_1) [inst : Field K] (m : ℕ), 12 ≤ m → 24 * m + 7 ≤ 5 * MatMulRank.tensorRank K 3 2 m`
  - `MatMulRank.rank_three_two_slope_63_13 : ∀ (K : Type u_1) [inst : Field K] (m : ℕ), 63 * m ≤ 13 * MatMulRank.tensorRank K 3 2 m`
  
  und `S15-SECOND-RUN-AXIOMS|…|STANDARD` für `MatMulRank.rank_three_two_yang_plus_one`, `MatMulRank.rank_three_two_slope_63_13`, `MatMulRank.yang_plus_one_from_twelve` und `YangBounds.lower_bound_slope_63_13`.
- Die Hauptprüfdatei (ohne `MatMulRank.SolutionBundle6313`) meldet `BUNDLE-IMPORTS|1` und `'YangBounds.lower_bound_slope_63_13' depends on axioms: [propext, Classical.choice, Quot.sound]`.
- `leanchecker --fresh`: `L4C-FRESH|MatMulRank.SolutionBundle6313|exit=0`; ebenso `exit=0` für `YangBounds.Transponiert444`, `MatMulRank.Solution327`, `MatMulRank.SolutionFamily`, `MatMulRank.SolutionFamily3`, `MatMulRank.Solution328`, `MatMulRank.SolutionSlope40283` und `MatMulRank.SolutionBundle`.
- Auf `f7252d9` liegt der neue Schritt für die Abhängigkeitsliste noch nicht; die Liste stammt aus dem Zweitlauf von PR 751 (Abschnitt 4).

### 2.6 Läufe auf `3b39139` (nur zur Vollständigkeit)

Auf `3b39139` liefen Comparator (Lauf 48102425441) und Zweitlauf (Lauf 48102425468) mit `success` durch; der Bau (Lauf 48102425253) wurde wie in Abschnitt 1 beschrieben abgebrochen. Maßgeblich ist der Satz der Läufe auf `f7252d9`.

## 3. Import-Sperre

Vorgabe von Justus: `MatMulRank.SolutionBundle6313` und `MatMulRank.SolutionBundle` werden nie zusammen importiert.

- **Repository (Stand `f7252d9` und PR 751):** Eine Suche nach `import MatMulRank.SolutionBundle6313` und `import MatMulRank.SolutionBundle` (auch mit `public`) in allen `.lean`-Dateien außerhalb von `erkundung/` findet die erste Zeile nur in `.github/scripts/s15_probe.lean` und `.github/scripts/s15_dependencies.lean`, die zweite nur in `.github/scripts/s14_probe.lean` und `.github/scripts/s14_dependencies.lean`. Keine Datei unter `lean/` importiert eines der beiden Module; `lean/YangBounds.lean` und `lean/Axioms.lean` importieren keines.
- **Bau (Job 147608350116):** Der Schritt „The bundle modules of stages 14 and 15 are never imported together (S15-R1-A)“ meldet `IMPORT-GUARD|…|OK` für die erzeugte Hauptprüfdatei `MainAxioms.lean`, für `.github/scripts/s13_dependencies.lean`, `s14_dependencies.lean`, `s14_probe.lean`, `s15_probe.lean` und für jede Lean-Datei unter `lean/` (ohne `.lake`).
- **Zweitlauf:** Die Hauptprüfdatei importiert genau eines der vier Bündelmodule (`BUNDLE-IMPORTS|1`, `MatMulRank.SolutionBundle`), die getrennte Prüfdatei genau `MatMulRank.SolutionBundle6313` (`BUNDLE-IMPORTS-S15|1`); so im Zweitlauf von PR 751 (Lauf 48102824498) und im Zweitlauf auf `f7252d9` (Lauf 48103290957).
- **Comparator:** Jedes Paar läuft mit seiner eigenen Konfiguration; das Paar `bundle6313` lädt nur `MatMulRank.ChallengeBundle6313` und `MatMulRank.SolutionBundle6313`.
- **Neu in diesem Auftrag:** `.github/scripts/s15_dependencies.lean` importiert nur `MatMulRank.SolutionBundle6313`. Der neue Workflow-Schritt zählt die vier Bündelmodule im Programm und bricht ab, wenn es nicht genau `MatMulRank.SolutionBundle6313` ist. Der Import-Wächter von `lean-project.yml` prüft alle Programme `.github/scripts/*.lean` und damit auch das neue: Im Bau von PR 751 (Lauf 48119883897, Job 147667271365, Commit `c7553e6`) steht `IMPORT-GUARD|../.github/scripts/s15_dependencies.lean|OK`.

## 4. Abhängigkeitsliste

`lean/prosa/s15_abhaengigkeiten.md`, erzeugt von `.github/scripts/s15_dependencies.lean` im Zweitlauf von PR 751 (Lauf 48102824498, Job 147606447922, Commit `dd63426284df14c330ff1ca991fb35e61566fb0b`, Lean-Dateien gleich `f7252d9`). Ergebnis: 1145 erreichte Projektkonstanten, davon 902 Sätze; 61 von 120 geladenen Projektdateien erreicht, 59 nicht; 794 benutzte und 890 nicht benutzte Deklarationen in den erreichten Dateien. Alle sechs portierten Dateien werden erreicht.

**Erweiterung des Auftrags:** Für die Liste habe ich mit Zustimmung des Orchestrators zwei Dateien außerhalb von `lean/` angelegt bzw. geändert: das neue Programm `.github/scripts/s15_dependencies.lean` (Kopie von `s14_dependencies.lean`, anderer Import und Startsatz) und in `.github/workflows/zweitlauf.yml` den Schritt „Dependency list of the stage 15 final theorem (S15-R3-A)“, das Artefakt `s15-dependencies` und den Pfad-Trigger für das Programm. Keine Lean-Datei unter `lean/` ist geändert.

## 5. Randbefund: Block der gemeinsamen Definitionen in `ChallengeBundle6313.lean`

Meldung: Der Block der gemeinsamen Definitionen in `lean/MatMulRank/ChallengeBundle6313.lean` weiche von `lean/MatMulRank/Definitions.lean` ab, obwohl ein Kommentar Gleichheit behauptet.

**Befund: Der Block weicht nicht ab.** Nachgeprüft auf `f7252d9`:

- Der Block zwischen den Zeilen `-- BEGIN SHARED DEFINITIONS (identical in MatMulRank/Challenge.lean and MatMulRank/Definitions.lean)` und `-- END SHARED DEFINITIONS` (je genau einmal vorhanden, Marker eingeschlossen, 33 Zeilen) ist in allen neun Dateien bytegleich: SHA-256 des ausgeschnittenen Blocks `9adb1396197999ae47594f42cf24aace40d942f56286dbce8bd5d1d47f74ec8a` für `Definitions.lean`, `Challenge.lean`, `Challenge327.lean`, `Challenge328.lean`, `ChallengeFamily.lean`, `ChallengeFamily3.lean`, `ChallengeSlope40283.lean`, `ChallengeBundle.lean` und `ChallengeBundle6313.lean`. Keine der Dateien enthält ein Wagenrücklaufzeichen; beide Dateien sind UTF-8.
- Der Kopf bis `@[expose] public section` (die vier `public import` aus Mathlib) ist in `ChallengeBundle6313.lean` und `Definitions.lean` gleich.
- Der Workflow-Schritt „Shared definitions of all statement files and Solution are identical …“ meldet auf `f7252d9` dasselbe (Abschnitt 2.2).

**Was tatsächlich verschieden ist** (alles außerhalb der Marker):

1. Der Modulkommentar `/-! … -/`: `Definitions.lean` erklärt, warum es die Datei gibt; `ChallengeBundle6313.lean` beschreibt Begriff, Aussagen und Grenzen der Aussagen.
2. Nach `-- END SHARED DEFINITIONS` stehen in jeder Aussagen-Datei ein zweites `namespace MatMulRank`, ein zweites `universe u` und die Sätze mit `sorry`; `Definitions.lean` endet mit dem Marker. Jede der acht Aussagen-Dateien hat deshalb zwei Zeilen `universe u`, `Definitions.lean` eine.
3. Der Modulkommentar von `ChallengeBundle6313.lean` sagt, der Block sei zeichengleich mit dem der sieben anderen Aussagen-Dateien, nennt `Definitions.lean` dort aber nicht. Gleichheit mit `Definitions.lean` behauptet nur die Marker-Zeile, und die stimmt.

**Vorbestehend:** Die Punkte 1 und 2 gelten gleich für `ChallengeBundle.lean` und alle übrigen Aussagen-Dateien; sie sind die Bauart aller Paare seit S5-08. `git diff 3b39139 -- lean/MatMulRank/ChallengeBundle.lean lean/MatMulRank/ChallengeBundle6313.lean` zeigt zwischen den beiden Bündeldateien nur Unterschiede im Modulkommentar und im zweiten Satz (Name, Docstring und Ungleichung zu 63/13 statt 1647/340); der Satz zu Yang + 1 steht zeichengleich in beiden. `Definitions.lean` ist auf `f7252d9` gleich wie auf `main`.

**Sichert Comparator die Gleichwertigkeit?** Ja, für das, was die Aussagen benutzen. Comparator exportiert die beiden Satznamen samt allen Konstanten, von denen sie abhängen (darunter `MatMulRank.BilinearAlgorithm` und `MatMulRank.tensorRank`), aus der Aussagen-Datei und aus der Lösungsdatei und akzeptiert nur, wenn die Aussagen und die von ihnen erreichten Deklarationen in beiden gleich sind (so beschrieben im Modulkommentar von `Definitions.lean` und in `palomar/BELEGE-327.md`, Zeile P-23). Im Lauf 48103290864 sind Lauf A und Lauf B mit `Your solution is okay!` durchgegangen. Eine abweichende Definition in `Definitions.lean` hätte Comparator also abgelehnt. Kommentare, Docstrings und die doppelte `universe`-Zeile erzeugen keine Deklaration und berühren den Vergleich nicht. Unabhängig davon prüft der Workflow-Schritt die Zeichengleichheit des Blocks.

Ich vermute, dass der Leser die ganzen Dateien oder den Text ab `@[expose] public section` verglichen hat statt den Text zwischen den Markern. Geändert habe ich nichts.

## 6. Abweichungen

Keine. Die sechs Dateien sind zeichengleich mit ihren Quellen, der Bau ist grün, ohne `sorry` außer den beiden gewollten der Aussagen-Datei (und denen der übrigen Aussagen-Dateien), ohne eigene Axiome und nur mit den Standard-Axiomen; die Probe läuft durch.

## 7. Geänderte Dateien

- `.github/scripts/s15_dependencies.lean` (neu)
- `.github/workflows/zweitlauf.yml` (neuer Schritt, Artefakt, Pfad-Trigger)
- `lean/prosa/s15_abhaengigkeiten.md` (neu)
- `lean/prosa/s15_schlusslauf.md` (dieser Bericht)

## 8. Verbrauch

Ein Thread, keine Subagenten, keine Fremdmodell-Anfrage. Die Dauer ergibt sich aus den Git-Zeitstempeln der Commits dieses Pull Requests.
