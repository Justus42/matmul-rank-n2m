# S12-17: Schlusslauf für ⟨3,2,8⟩ auf `stufe12`

Auftrag S12-17 (Stufe 12, Runde 5) des Orchestrators nach Protokoll 0.14. Dieser Bericht hält fest, was geändert wurde, und die Belege nach Abschnitt 5.1 (Bau, Axiom-Bericht, Zweitlauf, Comparator) auf einem Commit von `stufe12`, auf dem der Endsatz `MatMulRank.rank_three_two_eight_eq_40` liegt. Er setzt keinen Status.

## 1. Ausgangslage

- Kopf von `stufe12` beim Beginn (18:23 UTC): `c18e4b78ab0960f47d73746bc8b19c5cf21b0adb` (Merge von Pull Request 339).
- Der Bau-Workflow (`lean-project.yml` mit `.github/scripts/lean_report.py`) nennt den Endsatz, L-01 bis L-36 und den Abgleich der gemeinsamen Definitionen für `Challenge328.lean` bereits seit S12-04, S12-05 bis S12-07 und S12-10. Dort war nichts zu ändern.
- Es fehlten: das Paar 328 in der Comparator-Schleife und der Endsatz im Zweitlauf (Axiom-Abschnitt und `leanchecker --fresh`).

## 2. Änderungen (nur Workflows)

Nach dem Muster von S11-14 (Pull Request 308):

- `.github/workflows/comparator.yml`: Paar `328:comparator328.json` in der Schleife, `lean/comparator328.json` in den Pfaden des Auslösers `pull_request`, in `sha256sum` und `cat` sowie im Kopfkommentar. Gleiche Schritte und dieselbe Gegenprobe ohne `Classical.choice` wie bei den anderen Paaren.
- `.github/workflows/zweitlauf.yml`: neue Liste `THEOREMS_328` (`MatMulRank.rank_three_two_eight_eq_40`, `YangBounds.R328.rank_eq_40`, `YangBounds.R328.lower_bound_328`, `YangBounds.Upper3x2x8.rank_three_two_eight_le_40`) im Abschnitt `#print axioms`, dazu die Importe `YangBounds.Upper3x2x8`, `YangBounds.R328Endsatz`, `MatMulRank.Solution328`; neuer Schritt `leanchecker --fresh` auf `MatMulRank.Solution328`.

Keine Datei unter `lean/` außer diesem Bericht geändert: keine Beweise, Aussagen, Definitionen, keine Comparator-Konfiguration.

## 3. Prüfungen durch Ablesen (auf `c18e4b7`)

- `git diff origin/main origin/stufe12` an `README.md`, `ergebnisse/`, `lean/MatMulRank/Challenge.lean`, `Challenge327.lean`, `ChallengeFamily.lean`, `ChallengeFamily3.lean`: leer.
- Dateien zu B-037 (`lean/YangBounds/Fam3*.lean`, `ChallengeFamily3.lean`, `SolutionFamily3.lean`, `Family3Check.lean`, `comparatorFamily3.json`) zwischen `main` und `stufe12`: leer.
- Definitionsblock (`-- BEGIN SHARED DEFINITIONS` bis `-- END SHARED DEFINITIONS`) in `Challenge328.lean`: zeichengleich zu `Definitions.lean` und zu den vier anderen Aussagen-Dateien (33 Zeilen, sha256 des Blocks `9adb1396…ec8a`).
- `Challenge328.lean` ist gegenüber `ffc8f75` (Stand des Aussagen-Abgleichs) unverändert (`git diff` leer), sha256 der Datei `70ca3978…b784`.
- `R328Zusatz.lean`: das Wort `sorry` steht nur im Kommentar (Zeile 13). Der Beleg ohne `sorryAx` folgt aus dem Axiom-Bericht (L-35) in Abschnitt 4.

## 4. Läufe auf dem Merge-Commit

Pull Request 344 (Commit `fa39c6c`, 18:24 UTC) wurde mit gewöhnlichem Merge nach `stufe12` übernommen: Merge-Commit `14f8ea469e5f248da0f7adb6a96b9baf01b487db` (18:43:52 UTC). Zwischen `fa39c6c` und `14f8ea4` ist der Baum gleich (`git diff` leer). Alle drei Läufe hat der Push ausgelöst. Zeiten in UTC aus den Job-Daten in Actions.

### 4.1 Bau (Punkt 1 und 2 von 5.1)

`lean-project.yml`, Lauf 46487499546, Job 142090899401, success, 18:43:58 bis 18:48:09. Wörtlich aus dem Log:

```
shared definitions and imports identical in all five statement files
Build completed successfully (4451 jobs).
SORRY: 0 declaration(s) with 'declaration uses sorry' in the build log
SORRY: 0 'sorry' token(s) in the sources outside comments
INTENDED: 5 declaration(s) and 5 token(s) in the statement files (MatMulRank/Challenge.lean, MatMulRank/Challenge327.lean, MatMulRank/ChallengeFamily.lean, MatMulRank/ChallengeFamily3.lean, MatMulRank/Challenge328.lean), deliberate holes, not counted above
commit: 14f8ea469e5f248da0f7adb6a96b9baf01b487db
TOTAL: STANDARD=175
SKELETON <3,2,7> (G-01 to G-32): 0 with sorryAx, 32 without sorryAx (STANDARD), 0 OTHER or MISSING, of 32
SKELETON <3,2,5k+2> (F-01 to F-25): 0 with sorryAx, 25 without sorryAx (STANDARD), 0 OTHER or MISSING, of 25
SKELETON <3,2,5k+3> (D-01 to D-15): 0 with sorryAx, 14 without sorryAx (STANDARD), 0 OTHER or MISSING, of 14
SKELETON <3,2,8> (L-01 to L-36): 0 with sorryAx, 36 without sorryAx (STANDARD), 0 OTHER or MISSING, of 36
```

AXIOM-Zeilen zu ⟨3,2,8⟩ (L-01 bis L-36, darin Endsatz, untere und obere Schranke und Zusatz L-35), wörtlich:

```
AXIOM-RESULT|YangBounds.R328.d1|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.d2|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.d3|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.d4|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.e0|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.nebenfall_V0|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.e1|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.nebenfall_Y29|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.pair_b0|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.frame_b0|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.fibers_YO|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.k2_eq_fiber|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.dsp_eq_prod|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.Z_le_KOn_Om|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.KOn_Om_le_Kpp|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.KOn_Om_le_U_sup_Z|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.J30_eq_delta|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.f0N_eq_subP1|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.chi_Z_le|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.chi_V0_le|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.pencil|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.fl_linear|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.key_zero|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.haupt_data|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.haupt_support|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.haupt_pencil|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.haupt|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.kern_328|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.kern_328_infinite|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.no_algorithm_328|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.lower_bound_328|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.Upper3x2x8.rank_three_two_eight_le_40|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.rank_eq_40|propext, Classical.choice, Quot.sound
AXIOM-RESULT|MatMulRank.rank_three_two_eight_eq_40|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.lower_bound_family3_ge_one|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.R328.b0_change|propext, Classical.choice, Quot.sound
```

### 4.2 Zweitlauf (frischer Bau, lean4checker, Axiome)

`zweitlauf.yml`, Lauf 46487499873, Job 142105115844, success, 19:06:20 bis 19:49:21. Wörtlich:

```
CHECKED COMMIT: 14f8ea469e5f248da0f7adb6a96b9baf01b487db
olean/ilean/trace files in fresh checkout: 0
project .lake/build absent before build: OK
lines with 'sorry': 5
lines with 'error': 0
L4C-SUMMARY|checked=113|ok=113|failed=0
'MatMulRank.rank_three_two_eight_eq_40' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.R328.rank_eq_40' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.R328.lower_bound_328' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Upper3x2x8.rank_three_two_eight_le_40' depends on axioms: [propext, Classical.choice, Quot.sound]
L4C-FRESH|YangBounds.Transponiert444|exit=0
L4C-FRESH|MatMulRank.Solution327|exit=0
L4C-FRESH|MatMulRank.SolutionFamily|exit=0
L4C-FRESH|MatMulRank.SolutionFamily3|exit=0
L4C-FRESH|MatMulRank.Solution328|exit=0
```

Die fünf Zeilen mit `sorry` sind die gewollten Löcher der Aussagen-Dateien, je „declaration uses `sorry`“: `MatMulRank/Challenge.lean:94:8`, `Challenge327.lean:95:8`, `ChallengeFamily3.lean:99:8`, `Challenge328.lean:97:8`, `ChallengeFamily.lean:97:8`. Die Endsätze der früheren Stufen (444, 327, beide Familien) stehen im selben Abschnitt ebenfalls mit `[propext, Classical.choice, Quot.sound]`.

### 4.3 Comparator

`comparator.yml`, Lauf 46487499642, Job 142090899123, success, 18:43:59 bis 19:02:35. Wörtlich:

```
CHECKED COMMIT: 14f8ea469e5f248da0f7adb6a96b9baf01b487db
COMPARATOR-RESULT|328|runA|exit=0
COMPARATOR-RESULT|328|runB|exit=0
COMPARATOR-RESULT|328|con-ron|exit=0
COMPARATOR-RESULT|328|control|exit=1 (expected non-zero)
COMPARATOR-SUMMARY|328|MatMulRank.Challenge328|MatMulRank.Solution328|OK
con-ron: accepted 22428 declarations (--verified)
```

Die Paare 444, 327, fam und fam3 melden im selben Lauf ebenfalls `OK`.

### 4.4 Weitere Läufe

- Auf `c18e4b7` (Kopf vor dem Merge): Bau 46483561434 (Job 142077062147) success mit denselben SORRY- und SKELETON-Zeilen; Comparator 46483561413 success (noch ohne Paar 328); Zweitlauf 46483561363 success (bis 19:06:17).
- Auf Pull Request 344 (Kopf `fa39c6c`): Bau 46483977516 success; Comparator 46483977655 (Job 142078482720, auf dem Prüf-Merge `07c2d20`) success mit „COMPARATOR-SUMMARY|328|MatMulRank.Challenge328|MatMulRank.Solution328|OK“; Zweitlauf 46483977598 success (bis 19:08:43) mit denselben Axiom-Zeilen zu ⟨3,2,8⟩, „L4C-SUMMARY|checked=113|ok=113|failed=0“ und „L4C-FRESH|MatMulRank.Solution328|exit=0“.
- `zweitlauf-b016.yml` hat dieser Merge nicht ausgelöst (Pfadfilter).

## 5. Zusammenfassung

Auf `stufe12` bei `14f8ea4` liegen Bau, Axiom-Bericht, Zweitlauf und Comparator für `MatMulRank.rank_three_two_eight_eq_40` mit den Zeilen oben als success vor. Ein Status ist damit nicht gesetzt; das tut der Orchestrator.
