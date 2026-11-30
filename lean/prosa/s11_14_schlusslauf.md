# S11-14: Belege zum Schlusslauf für die Familie ⟨3,2,5k+3⟩ auf `stufe11`

Auftrag S11-14 (Stufe 11, Runde 5). Diese Datei hält fest, was auf dem Commit von `stufe11`
gelaufen ist, auf dem der Endsatz `MatMulRank.lower_bound_family3` zusammen mit Zweitlauf und
Comparator für das Paar Familie 3 liegt, mit Laufnummer, Job und den maßgeblichen Zeilen wörtlich
(Zeitstempel der Actions-Logs entfernt). Sie setzt keinen Status und enthält kein Urteil; den
Status setzt der Orchestrator. Muster ist `lean/prosa/s8_19_schlusslauf.md`.

Nichts wurde eingereicht, kein Formular aufgerufen, kein Kontakt nach außen. Nach `main` wurde
nichts gemergt.

Gelesen: `CLAUDE.md`; `PROTOKOLL.md` Abschnitt 3 (Stufe 11) und 5.1; `STATUS.md`; `LOG.md`
(Einträge zur Stufe 11); auf `stufe11` (Kopf `c3bd427`) `lean/prosa/s11_06_geruest.md`, Abschnitt
8.3 von `lean/prosa/s11_familie3_bauplan.md`, `lean/prosa/s8_19_schlusslauf.md`,
`.github/workflows/comparator.yml`, `zweitlauf.yml`, `lean/comparatorFamily3.json`,
`lean/MatMulRank/SolutionFamily3.lean`, die Zeilen zu Familie 3 in `.github/scripts/lean_report.py`
und `lean/Axioms.lean`.

## 0. Gegenstand

| Gegenstand | Wert |
| --- | --- |
| Commit auf `stufe11` | `ba6273fadc46c0c085cb3aee8075ae533933407e` (Merge von PR #308 ohne Squash), Eltern `c3bd427a216b726ebc45c54c211860af43665a5d` (`stufe11`, Merge von PR #304, D-05) und `a7b685a5c646572c458cec530b9a2957f45a52a2` (Einrichtung S11-14) |
| Endsatz | `MatMulRank.lower_bound_family3` in `lean/MatMulRank/SolutionFamily3.lean` (Zeile 33) |
| Aussagen-Datei | `lean/MatMulRank/ChallengeFamily3.lean` (Deklaration Zeile 99, gewolltes `sorry` Zeile 101) |
| Comparator-Konfiguration | `lean/comparatorFamily3.json` (aus S11-06, unverändert) |
| Toolchain | `leanprover/lean4:v4.36.0` |

## 1. Einrichtung (erster Pull Request)

Ausgangspunkt `stufe11` bei `c3bd427` (Merge von PR #304, D-05). Geändert:

- `.github/workflows/comparator.yml`: viertes Paar `fam3:comparatorFamily3.json` in derselben
  Schleife wie 444, 327 und fam (Lauf A, Lauf B, con-ron, Gegenprobe ohne `Classical.choice`),
  dazu die Konfiguration im Pfadfilter für Pull Requests, in `sha256sum` und `cat`. Der Kopf-
  kommentar nennt das neue Paar; seine erste Zeile sprach von „both“ Paaren und ist berichtigt.
  Die Paare 444, 327 und fam sind unverändert.
- `.github/workflows/zweitlauf.yml`: `THEOREMS_FAM3` (`MatMulRank.lower_bound_family3`,
  `YangBounds.Fam3.lower_bound_family3`, `YangBounds.Fam3.no_algorithm_family3`) für
  `#print axioms` (mit `import YangBounds.Fam3Endsatz` und `import MatMulRank.SolutionFamily3`),
  neuer Schritt `leanchecker --fresh MatMulRank.SolutionFamily3` (höchstens 30 Minuten, wie bei
  327 und fam), Kopfkommentar ergänzt.
- Diese Datei.

Nicht geändert: `lean/comparatorFamily3.json` (liegt seit S11-06 vor), `lean-project.yml`,
`lean_report.py` und `lean/Axioms.lean`. Der Axiom-Bericht des Baus erfasst
`MatMulRank.lower_bound_family3` (D-13) und die Summenzeile `SKELETON <3,2,5k+3>` schon seit
S11-06 (`SKELETON_FAMILY3` in `lean_report.py`, Zeilen D-01 bis D-15 ohne D-14 in
`lean/Axioms.lean`, dazu D-14 getrennt). Keine Lean-Datei geändert.

Läufe auf dem Kopf `a7b685a` von PR #308, alle success: Bau 46408954462 (Job 141814504106),
Comparator 46408954355 (Job 141814503636, Zeile
`COMPARATOR-SUMMARY|fam3|MatMulRank.ChallengeFamily3|MatMulRank.SolutionFamily3|OK`), Zweitlauf
46408954452 (Job 141814504042, Zeile `L4C-FRESH|MatMulRank.SolutionFamily3|exit=0`). Danach Merge
als `ba6273f` durch diesen Thread (merge_method merge, kein Squash), am 30.11.2026 um 11:52:42 UTC.

Diese Datei ergänzt ein zweiter Pull Request an `stufe11`, der nur sie ändert. Belegt werden die
Läufe auf dem Merge-Commit `ba6273f` des ersten Pull Requests, nicht die auf dem Merge-Commit des
zweiten.

## 2. Läufe auf `ba6273f`

Alle drei Läufe starteten durch den Push auf `stufe11` am 30.11.2026 um 11:52:45 UTC. Weitere Läufe
auf diesem Commit gibt es nicht (`actions/runs?head_sha=ba6273f…`: genau diese drei).
`zweitlauf-b016.yml` startete nicht; seine Pfade berührt der Push nicht.

| Workflow | Lauf | Job | Ergebnis | Job-Dauer (UTC) |
| --- | --- | --- | --- | --- |
| `lean-project.yml` (Bau, `sorry`- und Axiom-Bericht) | 46413313532 | 141829549336 | success | 11:52:48 bis 11:56:44 |
| `zweitlauf.yml` (frischer Bau, leanchecker, `--fresh`) | 46413313393 | 141829548450 | success | 11:52:47 bis 12:26:19 |
| `comparator.yml` (Comparator, NanoDa, con-ron) | 46413313516 | 141829549595 | success | 11:52:48 bis 12:07:08 |

Alle drei Logs lagen ganz vor (sie beginnen jeweils mit „Current runner version“).

### 2.1 Bau mit Axiom-Bericht (Lauf 46413313532, Job 141829549336)

Definitionsblock, Bau und `sorry`-Bericht:

```
MatMulRank/ChallengeFamily3.lean: shared definitions and imports identical (33 block lines)
shared definitions and imports identical in all four statement files
warning: MatMulRank/Challenge.lean:94:8: declaration uses `sorry`
warning: MatMulRank/Challenge327.lean:95:8: declaration uses `sorry`
warning: MatMulRank/ChallengeFamily3.lean:99:8: declaration uses `sorry`
warning: MatMulRank/ChallengeFamily.lean:97:8: declaration uses `sorry`
Build completed successfully (4415 jobs).
SORRY: 0 declaration(s) with 'declaration uses sorry' in the build log
SORRY: 0 'sorry' token(s) in the sources outside comments
INTENDED: 4 declaration(s) and 4 token(s) in the statement files (MatMulRank/Challenge.lean, MatMulRank/Challenge327.lean, MatMulRank/ChallengeFamily.lean, MatMulRank/ChallengeFamily3.lean), deliberate holes, not counted above
  lean/MatMulRank/Challenge.lean:94
  lean/MatMulRank/Challenge327.lean:95
  lean/MatMulRank/ChallengeFamily3.lean:99
  lean/MatMulRank/ChallengeFamily.lean:97
  lean/MatMulRank/Challenge.lean:95
  lean/MatMulRank/Challenge327.lean:96
  lean/MatMulRank/ChallengeFamily.lean:99
  lean/MatMulRank/ChallengeFamily3.lean:101
commit: ba6273fadc46c0c085cb3aee8075ae533933407e
```

Die vier Zeilen „declaration uses `sorry`“ sind die gewollten Lücken der vier Aussagen-Dateien. Im
Log ohne Zeitstempel beginnt keine Zeile mit `error` oder `✖` (`grep -ciE "^(error|✖)"`: 0).

Axiom-Zeilen zur Familie 3 (`#print axioms` und maschinenlesbare Zeile):

```
'YangBounds.Fam3.no_algorithm_family3' depends on axioms: [propext, Classical.choice, Quot.sound]
AXIOM-RESULT|YangBounds.Fam3.no_algorithm_family3|propext, Classical.choice, Quot.sound
'YangBounds.Fam3.lower_bound_family3' depends on axioms: [propext, Classical.choice, Quot.sound]
AXIOM-RESULT|YangBounds.Fam3.lower_bound_family3|propext, Classical.choice, Quot.sound
'MatMulRank.lower_bound_family3' depends on axioms: [propext, Classical.choice, Quot.sound]
AXIOM-RESULT|MatMulRank.lower_bound_family3|propext, Classical.choice, Quot.sound
'MatMulRank.lower_bound_family3_check_k_two' depends on axioms: [propext, Classical.choice, Quot.sound]
AXIOM-RESULT|MatMulRank.lower_bound_family3_check_k_two|propext, Classical.choice, Quot.sound
'YangBounds.Fam3.kern_fam_via_K' depends on axioms: [propext, Classical.choice, Quot.sound]
AXIOM-RESULT|YangBounds.Fam3.kern_fam_via_K|propext, Classical.choice, Quot.sound
```

Zusammenfassung und SKELETON-Zeilen:

```
TOTAL: STANDARD=139
SKELETON <3,2,7> (G-01 to G-32): 0 with sorryAx, 32 without sorryAx (STANDARD), 0 OTHER or MISSING, of 32
SKELETON <3,2,5k+2> (F-01 to F-25): 0 with sorryAx, 25 without sorryAx (STANDARD), 0 OTHER or MISSING, of 25
SKELETON <3,2,5k+3> (D-01 to D-15): 0 with sorryAx, 14 without sorryAx (STANDARD), 0 OTHER or MISSING, of 14
  FAMILY3|D-01|STANDARD|YangBounds.Fam3.k1
  FAMILY3|D-02|STANDARD|YangBounds.Fam3.k2
  FAMILY3|D-03|STANDARD|YangBounds.Fam3.k3
  FAMILY3|D-04|STANDARD|YangBounds.Fam3.satzK
  FAMILY3|D-05|STANDARD|YangBounds.Fam3.no_zero_forms_fam3
  FAMILY3|D-06|STANDARD|YangBounds.Fam3.restfall_fam3
  FAMILY3|D-07|STANDARD|YangBounds.Fam3.finrank_J30_add_rank_L
  FAMILY3|D-08|STANDARD|YangBounds.Fam3.spaces_fam3
  FAMILY3|D-09|STANDARD|YangBounds.Fam3.kpp_fam3
  FAMILY3|D-10|STANDARD|YangBounds.Fam3.kern_fam3
  FAMILY3|D-11|STANDARD|YangBounds.Fam3.no_algorithm_family3
  FAMILY3|D-12|STANDARD|YangBounds.Fam3.lower_bound_family3
  FAMILY3|D-13|STANDARD|MatMulRank.lower_bound_family3
  FAMILY3|D-15|STANDARD|MatMulRank.lower_bound_family3_check_k_two
FINAL <3,2,7>: 4 of 4 named theorems STANDARD
```

Die Summenzeile zählt 14 Aussagen; D-14 (`YangBounds.Fam3.kern_fam_via_K`, Probe) steht getrennt,
seine Axiom-Zeile ist oben. Alle 139 Zeilen `AXIOM-RESULT|…` im Log enden auf
`propext, Classical.choice, Quot.sound` (nachgezählt: 139 Zeilen, 0 andere). Das Wort `sorryAx`
kommt im Log nur in den drei SKELETON-Zeilen („0 with sorryAx“) vor.

Endsätze der anderen Einträge im selben Lauf:

```
AXIOM-RESULT|MatMulRank.rank_four_two_four_ge_26|propext, Classical.choice, Quot.sound
AXIOM-RESULT|MatMulRank.rank_four_two_four_eq_26|propext, Classical.choice, Quot.sound
AXIOM-RESULT|MatMulRank.rank_three_two_seven_eq_35|propext, Classical.choice, Quot.sound
AXIOM-RESULT|MatMulRank.lower_bound_family|propext, Classical.choice, Quot.sound
```

### 2.2 Zweitlauf (Lauf 46413313393, Job 141829548450)

Commit, frischer Checkout und Bau:

```
CHECKED COMMIT: ba6273fadc46c0c085cb3aee8075ae533933407e
olean/ilean/trace files in fresh checkout: 0
Build completed successfully (4415 jobs).
lines with 'sorry': 4
414:warning: MatMulRank/Challenge.lean:94:8: declaration uses `sorry`
426:warning: MatMulRank/Challenge327.lean:95:8: declaration uses `sorry`
428:warning: MatMulRank/ChallengeFamily3.lean:99:8: declaration uses `sorry`
430:warning: MatMulRank/ChallengeFamily.lean:97:8: declaration uses `sorry`
lines with 'error': 0
```

Die vier Zeilen mit `sorry` sind die gewollten Lücken der vier Aussagen-Dateien.

leanchecker über jedes Projektmodul (Zusammenfassung und die Module der Familie 3):

```
L4C-RESULT|proj_mods|MatMulRank.ChallengeFamily3|exit=0
L4C-RESULT|proj_mods|MatMulRank.Family3Check|exit=0
L4C-RESULT|proj_mods|MatMulRank.SolutionFamily3|exit=0
L4C-SUMMARY|checked=95|ok=95|failed=0
```

`#print axioms` für den Endsatz und die Sätze dahinter (mit der Ausgabe von `#check`):

```
MatMulRank.lower_bound_family3 : ∀ (K : Type u_1) [inst : Field K] (k : ℕ),
  2 ≤ k → 24 * k + 16 ≤ MatMulRank.tensorRank K 3 2 (5 * k + 3)
'MatMulRank.lower_bound_family3' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds.Fam3.lower_bound_family3 : ∀ (K : Type u_1) [inst : Field K] (k : ℕ),
  2 ≤ k → 24 * k + 16 ≤ YangBounds.tensorRank K 3 2 (5 * k + 3)
'YangBounds.Fam3.lower_bound_family3' depends on axioms: [propext, Classical.choice, Quot.sound]
@YangBounds.Fam3.no_algorithm_family3 : ∀ {K : Type u_1} [inst : Field K] [Infinite K] (k : ℕ),
  2 ≤ k → IsEmpty (YangBounds.BilinearAlgorithm K 3 2 (5 * k + 3) (24 * k + 15))
'YangBounds.Fam3.no_algorithm_family3' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Im selben Schritt für 4×2×4, 3×2×7 und die Familie ⟨3,2,5k+2⟩:

```
'YangBounds.Transponiert444.rank_four_two_four_ge_26' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Gleich444.rank_four_two_four_eq_26' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.rank_four_two_four_eq_26' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.rank_three_two_seven_eq_35' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.K327.rank_eq_35' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.K327.lower_bound_35' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Upper3x2x7.rank_three_two_seven_le_35' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.lower_bound_family' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Fam.lower_bound_family' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Fam.no_algorithm_family' depends on axioms: [propext, Classical.choice, Quot.sound]
```

`leanchecker --fresh` (Schritt für die Familie 3 von 12:21:23 bis 12:26:17 UTC):

```
L4C-FRESH|YangBounds.Transponiert444|exit=0
L4C-FRESH|MatMulRank.Solution327|exit=0
L4C-FRESH|MatMulRank.SolutionFamily|exit=0
L4C-FRESH|MatMulRank.SolutionFamily3|exit=0
```

Im Log des Zweitlaufs kommt `sorryAx` nicht vor.

### 2.3 Comparator (Lauf 46413313516, Job 141829549595)

Commit und Prüfsummen (Auszug):

```
CHECKED COMMIT: ba6273fadc46c0c085cb3aee8075ae533933407e
lean-toolchain: leanprover/lean4:v4.36.0
78cb4673b82c674d88d34ba33d519009f101ccfbebcaa9f900e2fdd202584b48  comparatorFamily3.json
8a9e9b6faa6231ddaa1219130af5ef6d68bc29a4a7dbde731e874e72d0a9adfb  MatMulRank/ChallengeFamily3.lean
fddc0be1fb5b6dac78dc33fd2427b23aaad407c9395251cd89c2b29af566a5a4  MatMulRank/SolutionFamily3.lean
```

Paar Familie 3 (alle Zeilen `COMPARATOR-RESULT` und die Zusammenfassung, dazu die Ausgaben der
Kerne):

```
================ pair fam3: comparatorFamily3.json (MatMulRank.ChallengeFamily3 vs MatMulRank.SolutionFamily3)
---------------- run A (pair fam3): lake comparator, start 2026-11-30T12:05:00Z
4:warning: MatMulRank/ChallengeFamily3.lean:99:8: declaration uses `sorry`
1082:nanoda kernel accepts the solution
1084:Lean default kernel accepts the solution
1085:Your solution is okay!
COMPARATOR-RESULT|fam3|runA|exit=0
---------------- run B (pair fam3): exports and judge, start 2026-11-30T12:05:56Z
challenge export exit=0
solution export exit=0
395e7237f4a5159ef62028ae077969f09fdcdc946ad9eed4c924399b4d5e54d5  challenge.export
1bec83c227d95b48ec3979d8f2f7bf4c7fde181f113615b94a1f4281e4d02dc0  solution.export
nanoda kernel accepts the solution
Lean default kernel accepts the solution
Your solution is okay!
COMPARATOR-RESULT|fam3|runB|exit=0
con-ron: accepted 21381 declarations (--verified)
COMPARATOR-RESULT|fam3|con-ron|exit=0
error: Illegal axiom detected: 'Classical.choice'
COMPARATOR-RESULT|fam3|control|exit=1 (expected non-zero)
COMPARATOR-SUMMARY|fam3|MatMulRank.ChallengeFamily3|MatMulRank.SolutionFamily3|OK
```

Die Zeile mit `sorry` in Lauf A ist die gewollte Lücke der Aussagen-Datei beim Bau der Challenge.
Die Gegenprobe (Lauf B mit `permitted_axioms` ohne `Classical.choice`) wurde wie verlangt
abgelehnt (exit 1). Die anderen Paare im selben Lauf:

```
COMPARATOR-SUMMARY|444|MatMulRank.Challenge|MatMulRank.Solution|OK
COMPARATOR-SUMMARY|327|MatMulRank.Challenge327|MatMulRank.Solution327|OK
COMPARATOR-SUMMARY|fam|MatMulRank.ChallengeFamily|MatMulRank.SolutionFamily|OK
```

## 3. Aussagen-Datei, Satzkopf, Axiome, `main`

Lokal in einem Klon nach `git fetch origin stufe11 main` (`stufe11` bei `ba6273f`, `main` bei
`3e3c1a392fb28f6175c205fda8dbb84a99e3ccd0`).

**Aussagen-Datei bytegleich.** `fedb3f6` ist „S11-05: Aussagen-Datei zur Familie ⟨3,2,5k+3⟩ und
Definitionsvergleich im Workflow“ (30.11.2026, 08:38:33 UTC).

```
$ git rev-parse ba6273f:lean/MatMulRank/ChallengeFamily3.lean fedb3f6bd95f4e7c94fd55691c3228c3eb674de6:lean/MatMulRank/ChallengeFamily3.lean
de80363889cf423455cbfa31a1e3360fe00c360d
de80363889cf423455cbfa31a1e3360fe00c360d
$ git show ba6273f:lean/MatMulRank/ChallengeFamily3.lean | sha256sum
8a9e9b6faa6231ddaa1219130af5ef6d68bc29a4a7dbde731e874e72d0a9adfb  -
$ git show fedb3f6bd95f4e7c94fd55691c3228c3eb674de6:lean/MatMulRank/ChallengeFamily3.lean | sha256sum
8a9e9b6faa6231ddaa1219130af5ef6d68bc29a4a7dbde731e874e72d0a9adfb  -
$ git diff --exit-code fedb3f6bd95f4e7c94fd55691c3228c3eb674de6 ba6273f -- lean/MatMulRank/ChallengeFamily3.lean; echo exit=$?
exit=0
```

Die Summe stimmt mit der Zeile im Comparator-Lauf (Abschnitt 2.3) überein.

**Satzkopf.** Zeilen 99 und 100 der Aussagen-Datei und Zeilen 33 und 34 der Lösungsdatei auf
`ba6273f`:

```
theorem lower_bound_family3 (K : Type u) [Field K] (k : ℕ) (hk : 2 ≤ k) :
    24 * k + 16 ≤ tensorRank K 3 2 (5 * k + 3) := by
```

```
$ diff <(git show ba6273f:lean/MatMulRank/ChallengeFamily3.lean | sed -n 99,100p) <(git show ba6273f:lean/MatMulRank/SolutionFamily3.lean | sed -n 33,34p) && echo HEAD-IDENTICAL
HEAD-IDENTICAL
$ … | sed -n 99,100p | sha256sum      (Aussagen-Datei)
aa843c99442037474c6bd947deef53d995eefeaf9e5bb3227b6e1745366cdcc7  -
$ … | sed -n 33,34p | sha256sum       (Lösungsdatei)
aa843c99442037474c6bd947deef53d995eefeaf9e5bb3227b6e1745366cdcc7  -
```

Beide Dateien stehen in `namespace MatMulRank` mit `universe u`; die Lösung importiert die
Aussagen-Datei nicht, sondern `MatMulRank.Definitions`, deren Block der Bau-Lauf als zeichengleich
mit dem der Aussagen-Datei meldet (Abschnitt 2.1).

**Kein eigenes Axiom, kein `native_decide`.** Alle 98 Dateien `*.lean` unter `lean/` auf `ba6273f`
(aus `git archive`), Kommentare (`--`, `/- … -/` geschachtelt) und Zeichenketten entfernt, durchsucht
nach `\baxiom\b`, `native_decide`, `implemented_by`, `@[extern`, `ofReduceBool`, `reduceBool`:

```
FILES SCANNED: 98; HITS: 0
```

Ohne das Entfernen der Kommentare treffen `native_decide` und `axiom` nur Sätze in Kommentaren wie
„No `sorry`, no own axiom, no `native_decide`.“. Das Wort `axioms` in `#print axioms` zählt nicht
(Wortgrenze). Unabhängig davon zeigen alle Axiom-Zeilen der Läufe nur `propext`,
`Classical.choice`, `Quot.sound` (Abschnitte 2.1 bis 2.3).

**`main` unter `lean/` unverändert.** Der Sammelzweig wurde aus `main` bei `c194805` angelegt
(„Merge pull request #281“, 30.11.2026, 08:12:12 UTC, vor dem Start der Stufe um 08:12:41 UTC).

```
$ git log --format='%h %cI %s' c194805..origin/main -- lean/
$ git diff --stat c194805ce8c44ebcb37ff5871b8265cb41205b61 origin/main -- lean/
$ git diff --quiet c194805ce8c44ebcb37ff5871b8265cb41205b61 origin/main -- lean/; echo exit=$?
exit=0
$ git rev-parse c194805:lean origin/main:lean
df5ec539f5da2898c007f3b50dc070b44f5604a3
df5ec539f5da2898c007f3b50dc070b44f5604a3
```

Kein Commit auf `main` seit `c194805` berührt `lean/`; der Baum `lean/` ist gleich.

**Änderungen dieses Auftrags.** `git diff --stat c3bd427 ba6273f`:

```
 .github/workflows/comparator.yml | 17 +++++++++-------
 .github/workflows/zweitlauf.yml  | 23 +++++++++++++++++++--
 lean/prosa/s11_14_schlusslauf.md | 43 ++++++++++++++++++++++++++++++++++++++++
 3 files changed, 74 insertions(+), 9 deletions(-)
```

## 4. Was nicht nachgesehen wurde oder offen bleibt

- Die Logs wurden über die GitHub-Schnittstelle (`actions/jobs/{id}/logs`) abgerufen, vollständig.
- Die Exporte und die Liste der erlaubten Axiome wurden nicht lokal nachgerechnet; es gab hier keinen
  lokalen Lean-Bau.
- Die Kommentare in `lean/prosa/s11_06_geruest.md` (Abschnitt 2: das Paar komme nicht in die
  Schleife) sind seit diesem Auftrag überholt. Der Bericht von S11-06 wurde nicht geändert. In
  `.github/scripts/lean_report.py` nennt der Kommentar zu S11-05 die Comparator-Konfiguration der
  Familie 3 nicht; er ist nicht falsch und wurde nicht geändert, weil das Skript nicht zu den Dateien
  dieses Auftrags gehört.
- `zweitlauf-b016.yml` lief auf `ba6273f` nicht (siehe Abschnitt 2).
