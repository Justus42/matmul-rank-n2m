# S8-19: Belege zum Schlusslauf für die Familie ⟨3,2,5k+2⟩ auf `stufe8`

Auftrag S8-19 (Stufe 8, Runde 7). Diese Datei hält fest, was auf dem Commit von `stufe8`
gelaufen ist, auf dem der Endsatz `MatMulRank.lower_bound_family` zusammen mit Zweitlauf und
Comparator für das Paar Familie liegt, mit Laufnummer, Job und den maßgeblichen Zeilen wörtlich
(Zeitstempel der Actions-Logs entfernt). Sie setzt keinen Status und enthält kein Urteil; den
Status setzt der Orchestrator. Muster ist `palomar/BELEGE-327.md`.

Nichts wurde eingereicht, kein Formular aufgerufen, kein Kontakt nach außen. Nach `main` wurde
nichts gemergt.

## 0. Gegenstand

| Gegenstand | Wert |
| --- | --- |
| Commit auf `stufe8` | `378188088db29f26bae6f5ffe5763daf282e3200` (Merge von PR #247 ohne Squash), Eltern `fb1bd71f57823fa186a84325f9710d88a3aca09e` (`stufe8`, Endsatz F-24 aus S8-18) und `9a506b24a6171a48e481e1054fd134f92d00636e` (Einrichtung S8-19) |
| Endsatz | `MatMulRank.lower_bound_family` in `lean/MatMulRank/SolutionFamily.lean` |
| Aussagen-Datei | `lean/MatMulRank/ChallengeFamily.lean` (gewolltes `sorry` in Zeile 99, Deklaration Zeile 97) |
| Comparator-Konfiguration | `lean/comparatorFamily.json` (neu, S8-19) |
| Toolchain | `leanprover/lean4:v4.36.0`, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` |

## 1. Einrichtung (PR #247)

PR #247 gegen `stufe8`, ein Commit `9a506b2`, geändert:

- `lean/comparatorFamily.json` (neu):

  ```json
  {
    "challenge_module": "MatMulRank.ChallengeFamily",
    "solution_module": "MatMulRank.SolutionFamily",
    "theorem_names": ["MatMulRank.lower_bound_family"],
    "permitted_axioms": ["propext", "Quot.sound", "Classical.choice"]
  }
  ```

- `.github/workflows/comparator.yml`: drittes Paar `fam:comparatorFamily.json` in derselben
  Schleife wie 444 und 327 (Lauf A, Lauf B, con-ron, Gegenprobe ohne `Classical.choice`), dazu
  die Konfiguration in Pfadfilter, `sha256sum` und `cat`. Die Paare 444 und 327 sind unverändert.
- `.github/workflows/zweitlauf.yml`: `THEOREMS_FAM` (`MatMulRank.lower_bound_family`,
  `YangBounds.Fam.lower_bound_family`, `YangBounds.Fam.no_algorithm_family`) für
  `#print axioms` (mit `import YangBounds.FamEndsatz` und `import MatMulRank.SolutionFamily`),
  neuer Schritt `leanchecker --fresh MatMulRank.SolutionFamily` (höchstens 30 Minuten, wie bei 327).

Keine Lean-Datei geändert. Läufe auf dem PR-Kopf `9a506b2`, alle success: Bau 46289963437
(Job 141431106364), Comparator 46289963412 (Job 141431106272, Zeile
`COMPARATOR-SUMMARY|fam|MatMulRank.ChallengeFamily|MatMulRank.SolutionFamily|OK`), Zweitlauf
46289963439 (Job 141431106159, Zeilen `L4C-FRESH|MatMulRank.Solution327|exit=0` und
`L4C-FRESH|MatMulRank.SolutionFamily|exit=0`). Danach Merge als `3781880`.

## 2. Läufe auf `3781880`

Alle drei Läufe starteten durch den Push auf `stufe8` am 29.11.2026 um 17:55:51 UTC. Der
Workflow `zweitlauf-b016.yml` startete nicht, weil der Push keinen seiner Pfade
(`.github/workflows/zweitlauf-b016.yml`, `lean/Zweitlauf/**`) berührt.

| Workflow | Lauf | Job | Ergebnis | Job-Dauer (UTC) |
| --- | --- | --- | --- | --- |
| `lean-project.yml` (Bau, `sorry`- und Axiom-Bericht) | 46292329777 | 141438483618 | success | 17:55:54 bis 17:59:10 |
| `zweitlauf.yml` (frischer Bau, leanchecker, `--fresh`) | 46292329779 | 141439182642 | success | 17:58:24 bis 18:27:19 |
| `comparator.yml` (Comparator, NanoDa, con-ron) | 46292329751 | 141438483348 | success | 17:55:54 bis 18:05:13 |

Der Zweitlauf begann später, weil die Gruppe `concurrency` des Workflows (`zweitlauf-refs/heads/stufe8`)
auf das Ende des vorigen Laufs 46289236253 auf `fb1bd71` wartete.

### 2.1 Bau mit Axiom-Bericht (Lauf 46292329777, Job 141438483618)

Bau und `sorry`-Bericht:

```
warning: MatMulRank/Challenge.lean:94:8: declaration uses `sorry`
warning: MatMulRank/Challenge327.lean:95:8: declaration uses `sorry`
warning: MatMulRank/ChallengeFamily.lean:97:8: declaration uses `sorry`
Build completed successfully (4385 jobs).
SORRY: 0 declaration(s) with 'declaration uses sorry' in the build log
SORRY: 0 'sorry' token(s) in the sources outside comments
INTENDED: 3 declaration(s) and 3 token(s) in the statement files (MatMulRank/Challenge.lean, MatMulRank/Challenge327.lean, MatMulRank/ChallengeFamily.lean), deliberate holes, not counted above
  lean/MatMulRank/Challenge.lean:94
  lean/MatMulRank/Challenge327.lean:95
  lean/MatMulRank/ChallengeFamily.lean:97
  lean/MatMulRank/Challenge.lean:95
  lean/MatMulRank/Challenge327.lean:96
  lean/MatMulRank/ChallengeFamily.lean:99
commit: 378188088db29f26bae6f5ffe5763daf282e3200
```

Im Log ohne Zeitstempel beginnt keine Zeile mit `error` oder `✖` (`grep -ciE "^(error|✖)"`: 0).

Axiom-Zeilen zur Familie (`#print axioms` und maschinenlesbare Zeile):

```
'YangBounds.Fam.no_zero_forms_fam' depends on axioms: [propext, Classical.choice, Quot.sound]
AXIOM-RESULT|YangBounds.Fam.no_zero_forms_fam|propext, Classical.choice, Quot.sound
'YangBounds.Fam.no_algorithm_family' depends on axioms: [propext, Classical.choice, Quot.sound]
AXIOM-RESULT|YangBounds.Fam.no_algorithm_family|propext, Classical.choice, Quot.sound
'YangBounds.Fam.lower_bound_family' depends on axioms: [propext, Classical.choice, Quot.sound]
AXIOM-RESULT|YangBounds.Fam.lower_bound_family|propext, Classical.choice, Quot.sound
'MatMulRank.lower_bound_family' depends on axioms: [propext, Classical.choice, Quot.sound]
AXIOM-RESULT|MatMulRank.lower_bound_family|propext, Classical.choice, Quot.sound
'MatMulRank.lower_bound_family_check_k_one' depends on axioms: [propext, Classical.choice, Quot.sound]
AXIOM-RESULT|MatMulRank.lower_bound_family_check_k_one|propext, Classical.choice, Quot.sound
```

Zusammenfassung, SKELETON-Zeilen und die Zeilen FAMILY für F-21 bis F-25:

```
TOTAL: STANDARD=124
SKELETON <3,2,7> (G-01 to G-32): 0 with sorryAx, 32 without sorryAx (STANDARD), 0 OTHER or MISSING, of 32
SKELETON <3,2,5k+2> (F-01 to F-25): 0 with sorryAx, 25 without sorryAx (STANDARD), 0 OTHER or MISSING, of 25
  FAMILY|F-21|STANDARD|YangBounds.Fam.no_zero_forms_fam
  FAMILY|F-22|STANDARD|YangBounds.Fam.no_algorithm_family
  FAMILY|F-23|STANDARD|YangBounds.Fam.lower_bound_family
  FAMILY|F-24|STANDARD|MatMulRank.lower_bound_family
  FAMILY|F-25|STANDARD|MatMulRank.lower_bound_family_check_k_one
FINAL <3,2,7>: 4 of 4 named theorems STANDARD
  FINAL-327|MatMulRank.rank_three_two_seven_eq_35|STANDARD|Classical.choice, Quot.sound, propext
  FINAL-327|YangBounds.K327.rank_eq_35|STANDARD|Classical.choice, Quot.sound, propext
  FINAL-327|YangBounds.K327.lower_bound_35|STANDARD|Classical.choice, Quot.sound, propext
  FINAL-327|YangBounds.Upper3x2x7.rank_three_two_seven_le_35|STANDARD|Classical.choice, Quot.sound, propext
```

Zeilen zu 4×2×4 und 3×2×7 (Endsätze und die Sätze dahinter):

```
AXIOM-RESULT|YangBounds.Transponiert444.rank_four_two_four_ge_26|propext, Classical.choice, Quot.sound
AXIOM-RESULT|MatMulRank.rank_four_two_four_ge_26|propext, Classical.choice, Quot.sound
AXIOM-RESULT|MatMulRank.tensorRank_eq_yangBounds|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.Gleich444.rank_four_two_four_eq_26|propext, Classical.choice, Quot.sound
AXIOM-RESULT|MatMulRank.rank_four_two_four_eq_26|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.Upper3x2x7.rank_three_two_seven_le_35|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.K327.lower_bound_35|propext, Classical.choice, Quot.sound
AXIOM-RESULT|YangBounds.K327.rank_eq_35|propext, Classical.choice, Quot.sound
AXIOM-RESULT|MatMulRank.rank_three_two_seven_eq_35|propext, Classical.choice, Quot.sound
```

### 2.2 Zweitlauf (Lauf 46292329779, Job 141439182642)

Commit, frischer Checkout und Bau:

```
CHECKED COMMIT: 378188088db29f26bae6f5ffe5763daf282e3200
olean/ilean/trace files in fresh checkout: 0
Build completed successfully (4385 jobs).
----- build summary -----
lines with 'sorry': 3
397:warning: MatMulRank/Challenge.lean:94:8: declaration uses `sorry`
402:warning: MatMulRank/Challenge327.lean:95:8: declaration uses `sorry`
404:warning: MatMulRank/ChallengeFamily.lean:97:8: declaration uses `sorry`
lines with 'error': 0
```

Die drei Zeilen mit `sorry` sind die gewollten Lücken der drei Aussagen-Dateien.

leanchecker über jedes Projektmodul (Zusammenfassung und die Module der Familie):

```
L4C-RESULT|proj_mods|MatMulRank.ChallengeFamily|exit=0
L4C-RESULT|proj_mods|MatMulRank.FamilyCheck|exit=0
L4C-RESULT|proj_mods|MatMulRank.SolutionFamily|exit=0
L4C-SUMMARY|checked=80|ok=80|failed=0
```

`#print axioms` für den Endsatz und die Sätze dahinter (mit der Ausgabe von `#check`):

```
MatMulRank.lower_bound_family : ∀ (K : Type u_1) [inst : Field K] (k : ℕ),
  1 ≤ k → 24 * k + 11 ≤ MatMulRank.tensorRank K 3 2 (5 * k + 2)
'MatMulRank.lower_bound_family' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds.Fam.lower_bound_family : ∀ (K : Type u_1) [inst : Field K] (k : ℕ),
  1 ≤ k → 24 * k + 11 ≤ YangBounds.tensorRank K 3 2 (5 * k + 2)
'YangBounds.Fam.lower_bound_family' depends on axioms: [propext, Classical.choice, Quot.sound]
@YangBounds.Fam.no_algorithm_family : ∀ {K : Type u_1} [inst : Field K] [Infinite K] (k : ℕ),
  1 ≤ k → IsEmpty (YangBounds.BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10))
'YangBounds.Fam.no_algorithm_family' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Im selben Schritt für 4×2×4 und 3×2×7:

```
'YangBounds.Transponiert444.rank_four_two_four_ge_26' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Gleich444.rank_four_two_four_eq_26' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.rank_four_two_four_eq_26' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.rank_three_two_seven_eq_35' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.K327.rank_eq_35' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.K327.lower_bound_35' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Upper3x2x7.rank_three_two_seven_le_35' depends on axioms: [propext, Classical.choice, Quot.sound]
```

`leanchecker --fresh` (Schritt für die Familie 18:20:49 bis 18:27:16 UTC):

```
L4C-FRESH|YangBounds.Transponiert444|exit=0
L4C-FRESH|MatMulRank.Solution327|exit=0
L4C-FRESH|MatMulRank.SolutionFamily|exit=0
```

### 2.3 Comparator (Lauf 46292329751, Job 141438483348)

Commit und Prüfsummen der Konfigurationen und Aussagen-/Lösungsdateien (Auszug):

```
CHECKED COMMIT: 378188088db29f26bae6f5ffe5763daf282e3200
d6f0531688aa0f7fc0b2b52b789be3a481b4e0c94c902107621e785668e5f4be  comparator.json
03e7ccf0aae72aac8bae04609cf9eb2a25f258b3519826f8792f172284c989c0  comparator327.json
5e115156fa52c69a242531d7ac5699bd15dffc4cccc3bfb7117b7baa6783224f  comparatorFamily.json
0fb7bda2caf6f251e08ab62e9c395db01c697a66a31db7987c03d68a33c12289  MatMulRank/ChallengeFamily.lean
71d12b6e26407e3f60a102a26dbf616c65b996cb333dc9b814fac2fcb414eac6  MatMulRank/SolutionFamily.lean
```

Paar Familie (alle Zeilen `COMPARATOR-RESULT` und die Zusammenfassung):

```
================ pair fam: comparatorFamily.json (MatMulRank.ChallengeFamily vs MatMulRank.SolutionFamily)
Your solution is okay!
COMPARATOR-RESULT|fam|runA|exit=0
02dc857a1d8983b0bd51f5aab53d045240eccf2734cf70618596455fbebc5e34  challenge.export
8b1fb6be5f6dc5243720fec5b98a0024ec0121ffa5b51b9af6b9318d1451272b  solution.export
nanoda kernel accepts the solution
Lean default kernel accepts the solution
Your solution is okay!
COMPARATOR-RESULT|fam|runB|exit=0
con-ron: accepted 21481 declarations (--verified)
COMPARATOR-RESULT|fam|con-ron|exit=0
error: Illegal axiom detected: 'Classical.choice'
COMPARATOR-RESULT|fam|control|exit=1 (expected non-zero)
COMPARATOR-SUMMARY|fam|MatMulRank.ChallengeFamily|MatMulRank.SolutionFamily|OK
```

Die Gegenprobe (Lauf B mit `permitted_axioms` ohne `Classical.choice`) wurde wie verlangt
abgelehnt (exit 1). Die Paare 444 und 327 im selben Lauf:

```
COMPARATOR-SUMMARY|444|MatMulRank.Challenge|MatMulRank.Solution|OK
COMPARATOR-SUMMARY|327|MatMulRank.Challenge327|MatMulRank.Solution327|OK
```

## 3. Aussagen-Datei und Dateien der Einreichungen

Lokal in einem Klon nach `git fetch origin stufe8` (Kopf `3781880`):

```
$ git rev-parse origin/stufe8:lean/MatMulRank/ChallengeFamily.lean a1fac2ef662b52809efb2211d2ccf8635d86fe43:lean/MatMulRank/ChallengeFamily.lean
b4597782a1bd29565c2dd2de8723114c3c11bd5e
b4597782a1bd29565c2dd2de8723114c3c11bd5e
$ git diff --exit-code a1fac2ef662b52809efb2211d2ccf8635d86fe43 origin/stufe8 -- lean/MatMulRank/ChallengeFamily.lean; echo exit=$?
exit=0
$ git show origin/stufe8:lean/MatMulRank/ChallengeFamily.lean | sha256sum
0fb7bda2caf6f251e08ab62e9c395db01c697a66a31db7987c03d68a33c12289  -
$ git show a1fac2ef662b52809efb2211d2ccf8635d86fe43:lean/MatMulRank/ChallengeFamily.lean | sha256sum
0fb7bda2caf6f251e08ab62e9c395db01c697a66a31db7987c03d68a33c12289  -
```

`a1fac2e` ist „Merge pull request #229: S8-04 Aussagen-Datei zur Familie 3×2×(5k+2)“. Die
SHA-256-Summe stimmt mit der Zeile im Comparator-Lauf (Abschnitt 2.3) überein.

Dateien der Einreichungen zu 4×2×4 und 3×2×7 seit dem Zweig-Anfang `678d592` („Sammelzweig
stufe8 in die Workflows aufgenommen“, Vorfahre von `3781880`):

```
$ git diff --stat 678d592 origin/stufe8 -- lean/MatMulRank/Challenge.lean lean/MatMulRank/Definitions.lean lean/MatMulRank/Solution.lean lean/comparator.json lean/formalization.yaml lean/MatMulRank/Challenge327.lean lean/MatMulRank/Solution327.lean lean/comparator327.json lean/palomar327
$ git diff --quiet 678d592 origin/stufe8 -- (dieselben Pfade); echo exit=$?
exit=0
$ for f in …; do echo "$f $(git rev-parse 678d592:$f) $(git rev-parse origin/stufe8:$f)"; done
lean/MatMulRank/Challenge.lean 487e8cf2a6a948cb03d4cad15bdafd475e4214ab 487e8cf2a6a948cb03d4cad15bdafd475e4214ab
lean/MatMulRank/Definitions.lean 4d6e3167f22264304f87d393e94587b2b7cbeca2 4d6e3167f22264304f87d393e94587b2b7cbeca2
lean/MatMulRank/Solution.lean 1302b9fa7117f1b4d55b4559cb2d317653adc521 1302b9fa7117f1b4d55b4559cb2d317653adc521
lean/comparator.json e6fd334f5aff6448a8773a1de0644a51c1371832 e6fd334f5aff6448a8773a1de0644a51c1371832
lean/formalization.yaml 4a763688b75daf70786c8753b6b9ac98bf38fb7e 4a763688b75daf70786c8753b6b9ac98bf38fb7e
lean/MatMulRank/Challenge327.lean 88362cb9ff0aae1838d464505e8f8f60fc5aae82 88362cb9ff0aae1838d464505e8f8f60fc5aae82
lean/MatMulRank/Solution327.lean e709322148b2c12140e68e9840ef933b6abc16a4 e709322148b2c12140e68e9840ef933b6abc16a4
lean/comparator327.json c11a334753c9bfa86492d25715349ba6ca299d7f c11a334753c9bfa86492d25715349ba6ca299d7f
lean/palomar327 d9c3f9371d742a14b0bc67f6d61c77ff47b29239 d9c3f9371d742a14b0bc67f6d61c77ff47b29239
```

`git diff --stat` gibt für diese Pfade keine Zeile aus. Zum Vergleich alle Änderungen unter
`lean/MatMulRank/`, `.github/workflows/` und an den Konfigurationen seit `678d592`:

```
$ git diff --stat 678d592 origin/stufe8 -- lean/MatMulRank/ .github/workflows lean/*.json lean/*.yaml
 .github/workflows/comparator.yml     |  13 +++--
 .github/workflows/zweitlauf.yml      |  23 +++++++-
 lean/MatMulRank/ChallengeFamily.lean | 101 +++++++++++++++++++++++++++++++++++
 lean/MatMulRank/FamilyCheck.lean     |  27 ++++++++++
 lean/MatMulRank/SolutionFamily.lean  |  38 +++++++++++++
 lean/comparatorFamily.json           |   6 +++
 6 files changed, 201 insertions(+), 7 deletions(-)
```

## 4. Was nicht nachgesehen wurde oder offen bleibt

- Die Logs der Läufe wurden über die GitHub-Schnittstelle abgerufen (Auszug vom Ende des Logs);
  der direkte Download der vollständigen Log-Datei vom Blob-Speicher war aus der Umgebung gesperrt
  (Proxy-Antwort 403). Für alle drei Läufe lag das ganze Log vor (es beginnt jeweils mit
  der Zeile „Current runner version“).
- Die Liste der erlaubten Axiome und die Exporte wurden nicht lokal nachgerechnet; es gibt hier
  keinen lokalen Lean-Bau.
- Die Kommentare in `lean/MatMulRank/SolutionFamily.lean` („No comparator configuration refers to
  it.“) und in `.github/scripts/lean_report.py` (S8-04: „there is no comparator configuration for
  it“) sind seit S8-19 überholt. Sie wurden nicht geändert, weil der Auftrag Änderungen an
  `SolutionFamily.lean` ausschließt und das Skript nicht zu den Dateien des Auftrags gehört.
- `zweitlauf-b016.yml` lief auf `3781880` nicht (siehe Abschnitt 2).
