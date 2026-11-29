# Belege zum Schlusslauf für 3×2×7 auf `main`

Auftrag S6-28 (Stufe 6, Runde 7), Rolle Formalisierer. Diese Datei hält fest, was auf dem
Merge-Commit des Sammelzweigs `stufe6` nach `main` gelaufen ist und welche Kontrollen vor dem
Merge stattfanden, mit Befehl oder Laufnummer und wörtlicher Ausgabe. Sie setzt keinen Status;
den Status setzt nur der Orchestrator. Vorbild ist `palomar/BELEGE.md` (Stufe 5, 4×2×4).

Nichts wurde eingereicht, kein Formular aufgerufen, kein Kontakt nach außen.

## 0. Gegenstand

| Gegenstand | Wert |
| --- | --- |
| Merge-Commit auf `main` | `2b72fe718150fa6c5b520711d25b8fa6321b0a65` (PR #213, Merge-Commit ohne Squash), Eltern `ed16060d65450ba671a361f397b4402e54a2c700` (`main`) und `f80bc98f41dc8826f3b7414b4f9c969422412922` (`stufe6`) |
| Vorbereitung auf `stufe6` | PR #212 (Merge `f80bc98`), Commits `41493b1` und `6351d75`, Abschnitt 3 |
| Endsatz | `MatMulRank.rank_three_two_seven_eq_35` in `lean/MatMulRank/Solution327.lean` |
| Aussagen-Datei | `lean/MatMulRank/Challenge327.lean` (gewolltes `sorry` in Zeile 96) |
| Comparator-Konfiguration | `lean/comparator327.json` (neu, S6-28) |
| Toolchain | `leanprover/lean4:v4.36.0`, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` (unverändert gegenüber `ed16060`) |

## 1. Kontrollen vor dem Merge (Schritt 2)

Lokal in einem Klon, auf dem Kopf `f80bc98` von `stufe6` unmittelbar vor dem Öffnen von PR #213.
`scan.py` benutzt die Funktion `strip_comments` aus `.github/scripts/lean_report.py` (entfernt
Kommentare und Zeichenketten, Zeilennummern bleiben) und durchsucht alle 64 Dateien
`lean/**/*.lean` außerhalb von `.lake`.

```
$ git rev-parse origin/stufe6 origin/main
f80bc98f41dc8826f3b7414b4f9c969422412922
ed16060d65450ba671a361f397b4402e54a2c700
$ sha256sum lean/MatMulRank/Challenge327.lean
30ce257abb91f6be9575c935e31cfc87c4bcc31a38953bf5971f086f3d7649da  lean/MatMulRank/Challenge327.lean
$ git show f1b1fab076b81833b230eee59a2d360adf66a879:lean/MatMulRank/Challenge327.lean | sha256sum
30ce257abb91f6be9575c935e31cfc87c4bcc31a38953bf5971f086f3d7649da  -
$ git diff --exit-code f1b1fab076b81833b230eee59a2d360adf66a879 origin/stufe6 -- lean/MatMulRank/Challenge327.lean; echo exit=$?
exit=0
$ git diff --exit-code origin/main origin/stufe6 -- lean/MatMulRank/Challenge.lean lean/MatMulRank/Definitions.lean lean/MatMulRank/Solution.lean lean/comparator.json lean/formalization.yaml; echo exit=$?
exit=0
$ for f in …; do echo "$f $(git rev-parse origin/main:$f) $(git rev-parse origin/stufe6:$f)"; done
lean/MatMulRank/Challenge.lean 487e8cf2a6a948cb03d4cad15bdafd475e4214ab 487e8cf2a6a948cb03d4cad15bdafd475e4214ab
lean/MatMulRank/Definitions.lean 4d6e3167f22264304f87d393e94587b2b7cbeca2 4d6e3167f22264304f87d393e94587b2b7cbeca2
lean/MatMulRank/Solution.lean 1302b9fa7117f1b4d55b4559cb2d317653adc521 1302b9fa7117f1b4d55b4559cb2d317653adc521
lean/comparator.json e6fd334f5aff6448a8773a1de0644a51c1371832 e6fd334f5aff6448a8773a1de0644a51c1371832
lean/formalization.yaml 4a763688b75daf70786c8753b6b9ac98bf38fb7e 4a763688b75daf70786c8753b6b9ac98bf38fb7e
$ python3 scan.py
files: 64
pattern "(?<![\\w.'])sorry(?![\\w'])": 2 hit(s) outside comments
  lean/MatMulRank/Challenge.lean:95: sorry
  lean/MatMulRank/Challenge327.lean:96: sorry
pattern '\\bnative_decide\\b': 0 hit(s) outside comments
pattern '(?m)^\\s*(@\\[[^\\]]*\\]\\s*)?(private\\s+|protected\\s+|noncomputable\\s+)*axiom\\b': 0 hit(s) outside comments
pattern 'ofReduceBool|implemented_by|@\\[extern': 0 hit(s) outside comments
```

`native_decide` kommt unter `lean/` nur in Kommentaren vor (Sätze der Form „No `sorry`, no own
axiom, no `native_decide`.“ und in `Upper3x2x6.lean`, `Upper3x2x7.lean`, `Upper4x2x4.lean` der
Hinweis, dass `decide +kernel` kein `native_decide` ist).

Zusätzlich vor dem Merge: `git merge-tree --write-tree origin/main origin/stufe6` mit exit 0 (kein
Konflikt). Auf `main`, aber nicht auf `stufe6` lagen nur Logbuch-, Status- und Prüfvermerk-Commits.

Die Läufe auf dem Kopf von PR #213 (`f80bc98`) waren alle grün: Bau 46262430469 und 46262377671,
Zweitlauf 46262430457 und 46262377663, Comparator 46262430459 und 46262377654, Zweitlauf B-016
46262430458 (je ein Lauf aus dem Push auf `stufe6` und einer aus dem Pull Request).

## 2. Läufe auf dem Merge-Commit `2b72fe7`

Alle vier Läufe starteten durch den Push auf `main` am 29.11.2026 um 12:54:44 UTC.

| Workflow | Lauf | Job | Ergebnis | Dauer (UTC) |
| --- | --- | --- | --- | --- |
| `lean-project.yml` (Bau, `sorry`- und Axiom-Bericht) | 46264702341 | 141351960730 | success | 12:54:48 bis 12:58:00 |
| `zweitlauf.yml` (frischer Bau, leanchecker, `--fresh`) | 46264702335 | 141351960673 | success | 12:54:47 bis 13:12:23 |
| `comparator.yml` (Comparator, NanoDa, con-ron) | 46264702337 | 141351960595 | success | 12:54:47 bis 13:03:59 |
| `zweitlauf-b016.yml` | 46264702358 | – | success | 12:54:44 bis 12:57:21 |

### 2.1 Bau mit Axiom-Bericht (Lauf 46264702341, Job 141351960730)

Ergebnis des Baus und Bericht über `sorry` (wörtlich, ohne Zeitstempel):

```
warning: MatMulRank/Challenge.lean:94:8: declaration uses `sorry`
warning: MatMulRank/Challenge327.lean:95:8: declaration uses `sorry`
Build completed successfully (4347 jobs).
SORRY: 0 declaration(s) with 'declaration uses sorry' in the build log
SORRY: 0 'sorry' token(s) in the sources outside comments
INTENDED: 2 declaration(s) and 2 token(s) in the statement files (MatMulRank/Challenge.lean, MatMulRank/Challenge327.lean), deliberate holes, not counted above
  lean/MatMulRank/Challenge.lean:94
  lean/MatMulRank/Challenge327.lean:95
  lean/MatMulRank/Challenge.lean:95
  lean/MatMulRank/Challenge327.lean:96
commit: 2b72fe718150fa6c5b520711d25b8fa6321b0a65
```

Die Zeilen mit `:94`/`:95` sind die Warnungen des Baus (Position der Deklaration), die mit
`:95`/`:96` die `sorry`-Zeichen in den Quellen. Im Bau gibt es keine Zeile, die mit `error` oder
`✖` beginnt (`grep -ciE "^(error|✖)"` auf dem Log ohne Zeitstempel: 0).

Axiom-Zeilen (`#print axioms` und die maschinenlesbare Zeile):

```
'YangBounds.Upper3x2x7.rank_three_two_seven_le_35' depends on axioms: [propext, Classical.choice, Quot.sound]
AXIOM-RESULT|YangBounds.Upper3x2x7.rank_three_two_seven_le_35|propext, Classical.choice, Quot.sound
'YangBounds.K327.lower_bound_35' depends on axioms: [propext, Classical.choice, Quot.sound]
AXIOM-RESULT|YangBounds.K327.lower_bound_35|propext, Classical.choice, Quot.sound
'YangBounds.K327.rank_eq_35' depends on axioms: [propext, Classical.choice, Quot.sound]
AXIOM-RESULT|YangBounds.K327.rank_eq_35|propext, Classical.choice, Quot.sound
'MatMulRank.rank_three_two_seven_eq_35' depends on axioms: [propext, Classical.choice, Quot.sound]
AXIOM-RESULT|MatMulRank.rank_three_two_seven_eq_35|propext, Classical.choice, Quot.sound
```

Zusammenfassung, SKELETON-Zeile und der neue Block FINAL:

```
TOTAL: STANDARD=98
SKELETON <3,2,7> (G-01 to G-32): 0 with sorryAx, 32 without sorryAx (STANDARD), 0 OTHER or MISSING, of 32
  G-01 [STANDARD] YangBounds.K327.restfall
  G-02 [STANDARD] YangBounds.K327.scaled_basics
  G-03 [STANDARD] YangBounds.K327.spaces
  G-04 [STANDARD] YangBounds.K327.brent_groups
  G-05 [STANDARD] YangBounds.K327.vector_w
  G-06 [STANDARD] YangBounds.K327.decomposition
  G-07 [STANDARD] YangBounds.K327.condition_D'
  G-08 [STANDARD] YangBounds.K327.omega_mul_J
  G-09 [STANDARD] YangBounds.K327.closing_lemma
  G-10 [STANDARD] YangBounds.K327.shape_e3
  G-11 [STANDARD] YangBounds.K327.satzR_e3
  G-12 [STANDARD] YangBounds.K327.shape_e2
  G-13 [STANDARD] YangBounds.K327.satzR_e2
  G-14 [STANDARD] YangBounds.K327.koszul_deg2
  G-15 [STANDARD] YangBounds.K327.interpolation
  G-16 [STANDARD] YangBounds.K327.fiber_decomposition
  G-17 [STANDARD] YangBounds.K327.satzG_GM
  G-18 [STANDARD] YangBounds.K327.satzG_G0_G3
  G-19 [STANDARD] YangBounds.K327.satzG_G4
  G-20 [STANDARD] YangBounds.K327.operators
  G-21 [STANDARD] YangBounds.K327.local_contradiction
  G-22 [STANDARD] YangBounds.K327.kern
  G-23 [STANDARD] YangBounds.K327.scale_props
  G-24 [STANDARD] YangBounds.K327.pair_forms
  G-25 [STANDARD] YangBounds.K327.lemmaA_with_factor
  G-26 [STANDARD] YangBounds.K327.apoint_change
  G-27 [STANDARD] YangBounds.K327.no_zero_forms
  G-28 [STANDARD] YangBounds.K327.frame
  G-29 [STANDARD] YangBounds.K327.no_algorithm_34
  G-30 [STANDARD] YangBounds.K327.lower_bound_35
  G-31 [STANDARD] YangBounds.K327.rank_eq_35
  G-32 [STANDARD] MatMulRank.rank_three_two_seven_eq_35
FINAL <3,2,7>: 4 of 4 named theorems STANDARD
  FINAL-327|MatMulRank.rank_three_two_seven_eq_35|STANDARD|Classical.choice, Quot.sound, propext
  FINAL-327|YangBounds.K327.rank_eq_35|STANDARD|Classical.choice, Quot.sound, propext
  FINAL-327|YangBounds.K327.lower_bound_35|STANDARD|Classical.choice, Quot.sound, propext
  FINAL-327|YangBounds.Upper3x2x7.rank_three_two_seven_le_35|STANDARD|Classical.choice, Quot.sound, propext
```

`STANDARD` heißt im Skript: nur `propext`, `Classical.choice`, `Quot.sound`.

### 2.2 Zweitlauf (Lauf 46264702335, Job 141351960673)

Frischer Checkout ohne Build-Artefakte, Toolchain ohne Cache, nur der offizielle Mathlib-Cache.

```
CHECKED COMMIT: 2b72fe718150fa6c5b520711d25b8fa6321b0a65
lean-toolchain: leanprover/lean4:v4.36.0
Build completed successfully (4347 jobs).
----- build summary -----
lines with 'sorry': 2
12:warning: MatMulRank/Challenge327.lean:95:8: declaration uses `sorry`
14:warning: MatMulRank/Challenge.lean:94:8: declaration uses `sorry`
lines with 'error': 0
project modules (61):
L4C-RESULT|proj_mods|MatMulRank.Challenge|exit=0
L4C-RESULT|proj_mods|MatMulRank.Challenge327|exit=0
L4C-RESULT|proj_mods|MatMulRank.Definitions|exit=0
L4C-RESULT|proj_mods|MatMulRank.Solution|exit=0
L4C-RESULT|proj_mods|MatMulRank.Solution327|exit=0
L4C-SUMMARY|checked=61|ok=61|failed=0
```

Die 61 Module sind alle Module der Bibliotheken `YangBounds` und `MatMulRank`, darunter alle 27
Module `YangBounds.K327*` und `YangBounds.Upper3x2x7` (je `exit=0`).

`#print axioms` im Zweitlauf (mit `#check`):

```
MatMulRank.rank_three_two_seven_eq_35 : ∀ (K : Type u_1) [inst : Field K], MatMulRank.tensorRank K 3 2 7 = 35
'MatMulRank.rank_three_two_seven_eq_35' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds.K327.rank_eq_35 : ∀ (K : Type u_1) [inst : Field K], YangBounds.tensorRank K 3 2 7 = 35
'YangBounds.K327.rank_eq_35' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds.K327.lower_bound_35 : ∀ (K : Type u_1) [inst : Field K], 35 ≤ YangBounds.tensorRank K 3 2 7
'YangBounds.K327.lower_bound_35' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds.Upper3x2x7.rank_three_two_seven_le_35 : ∀ (K : Type u_1) [inst : Field K], YangBounds.tensorRank K 3 2 7 ≤ 35
'YangBounds.Upper3x2x7.rank_three_two_seven_le_35' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Dazu unverändert für 4×2×4: `YangBounds.Transponiert444.rank_four_two_four_ge_26`,
`YangBounds.Gleich444.rank_four_two_four_eq_26` und `MatMulRank.rank_four_two_four_eq_26` je
`[propext, Classical.choice, Quot.sound]`.

`leanchecker --fresh` (je ein eigener Schritt, höchstens 30 Minuten):

```
L4C-FRESH|YangBounds.Transponiert444|exit=0      (13:04:13 bis 13:08:03)
L4C-FRESH|MatMulRank.Solution327|exit=0          (13:08:03 bis 13:12:20)
```

### 2.3 Comparator (Lauf 46264702337, Job 141351960595)

Werkzeuge aus der Toolchain v4.36.0, Hashes wie in `palomar/BELEGE.md` 1.7; `bwrap` aus Ubuntu:

```
CHECKED COMMIT: 2b72fe718150fa6c5b520711d25b8fa6321b0a65
03e7ccf0aae72aac8bae04609cf9eb2a25f258b3519826f8792f172284c989c0  comparator327.json
30ce257abb91f6be9575c935e31cfc87c4bcc31a38953bf5971f086f3d7649da  MatMulRank/Challenge327.lean
f593fcc165e370fcadbb77e1a36b6aa651f9991562d3d5c679ae5d416ce45193  MatMulRank/Solution327.lean
42678ccbc2605e2f892540dc7236e009fdd1224e823d104dfd72725d2f1a52d2  …/bin/lake
8298d4412a1f8986b5dbfd1d9925211778d8d320fc47b72040c8fdfdd5b603d5  …/bin/leanexport
8241c5e6baa29490aa118d382f97961b208ae730fdb96545c2abed74c9ece5a8  …/bin/nanoda_bin
4e5616d94374cae37324dad2594f6230c2bb2297240249fc78ff508f3bc5acef  …/bin/con-ron
a85b0ff8664c52ab923e0daf7e20cbc394272cd3831cc492ab144105d8091361  /usr/bin/bwrap
bubblewrap 0.11.1
bwrap sandbox works
```

Konfiguration für die Läufe: die vier Schlüssel aus `lean/comparator327.json`, dazu wie bei
Palomar `external_kernels` mit NanoDa (`…/bin/nanoda_bin`).

Paar 3×2×7, wörtlich (Lauf A zeigt die Zeilen aus `grep -nE "sorry|Exporting|nanoda|kernel|okay|rror|real"`, vom Workflow auf 400 Zeichen gekürzt):

```
---------------- run A (pair 327): lake comparator, start 2026-11-29T13:00:29Z
4:warning: MatMulRank/Challenge327.lean:95:8: declaration uses `sorry`
6:Exporting #[Quot, Quot.mk, Quot.lift, Quot.ind, MatMulRank.rank_three_two_seven_eq_35, propext, Quot.sound, Classical.choice, Nat.add, Nat.sub, Nat.mul, Nat.pow, Nat.gcd, Nat.div, Nat.mod, Nat.beq, Nat.ble, Nat.land, Nat.lor, Nat.xor, Nat.shiftLeft, Nat.shiftRight, String.ofList, Char.ofNat, List, eagerReduce, Nat, String, String.mk, Char, optParam, autoParam, semiOutParam, outParam] from MatMul
300:info: YangBounds/SatzA444.lean:411:0: 'YangBounds.SatzA444.exists_common_kernel' depends on axioms: [propext, Classical.choice, Quot.sound]
1068:Exporting #[… dieselbe Liste …] from Mat
1069:Running nanoda kernel on solution
1070:nanoda kernel accepts the solution
1071:Running Lean default kernel on solution
1072:Lean default kernel accepts the solution
1073:Your solution is okay!
1075:real	1m44.604s
COMPARATOR-RESULT|327|runA|exit=0
---------------- run B (pair 327): exports and judge, start 2026-11-29T13:02:14Z
challenge export exit=0
solution export exit=0
4b3d85b120aa8aefdccd4db833b81de12f6e84d4078e7f03ebf1e3626fc0877c  challenge.export
b80a1b8ef945c5c71e74deb9351126e21027fb840b0ac4d05af412e1871e398f  solution.export
7621196 challenge.export
149556096 solution.export
Running nanoda kernel on solution
nanoda kernel accepts the solution
Running Lean default kernel on solution
Lean default kernel accepts the solution
Your solution is okay!
real	0m54.158s
COMPARATOR-RESULT|327|runB|exit=0
---------------- con-ron (pair 327)
con-ron: 1 inductive blocks modelled in-process: Lean.Syntax (30 generated records, checked by the fold as declarations and not counted as records of the file)
con-ron: accepted 21783 declarations (--verified)
COMPARATOR-RESULT|327|con-ron|exit=0
---------------- control (pair 327): permitted_axioms without Classical.choice
error: Illegal axiom detected: 'Classical.choice'
COMPARATOR-RESULT|327|control|exit=1 (expected non-zero)
COMPARATOR-SUMMARY|327|MatMulRank.Challenge327|MatMulRank.Solution327|OK
```

Lauf B entspricht Palomars Richter: Exporte mit `leanexport <Modul> -- <Ziele>` (Ziele aus der
Zeile `Exporting #[…]` von Lauf A), dann `lake comparator --challenge-from-export
--solution-from-export` in einem leeren Verzeichnis mit `env -i PATH=<Toolchain>:/usr/bin:/bin`.
Der Kontrolllauf zeigt, dass der Vergleich die Axiome tatsächlich gegen die Liste hält. Am Ende
ist der Arbeitsbaum unverändert (`git status --porcelain` leer, `git diff --exit-code` exit 0).

Paar 4×2×4 im selben Job, zur Gegenprobe: `COMPARATOR-SUMMARY|444|MatMulRank.Challenge|MatMulRank.Solution|OK`;
Exporte `0abc445b…4105ce7` (Challenge) und `1067d20d…239dcdae` (Solution), dieselben Hashes wie
auf `a1e0deb` und `53e9608` (`palomar/BELEGE.md` Abschnitt 10); `con-ron: accepted 27008
declarations (--verified)`; Kontrolllauf exit 1.

## 3. Änderungen an Workflows und Skripten (S6-28, PR #212)

| Datei | Änderung |
| --- | --- |
| `.github/workflows/zweitlauf.yml` | Push-Auslöser auch auf `main`; `#print axioms` zusätzlich für die vier Sätze zu 3×2×7 (Importe `YangBounds.Upper3x2x7`, `YangBounds.K327Endsatz`, `MatMulRank.Solution327`); neuer Schritt `leanchecker --fresh MatMulRank.Solution327`; `L4C-FRESH`-Zeilen in der Job-Zusammenfassung |
| `.github/workflows/comparator.yml` | neu: Lauf A, Lauf B, con-ron und Kontrolllauf für beide Paare, Auslöser Push auf `main` und `stufe6` (Pfade `lean/**` und der Workflow), Pull Requests, die den Workflow oder eine Comparator-Konfiguration ändern, und `workflow_dispatch`. Zweiter Commit `6351d75`: `set +e`, weil die Standard-Shell von Actions mit `-e` läuft und der erwartete Abbruch des Kontrolllaufs sonst den Schritt beendete (erster Lauf 46259192047, Job 141334715459, rot) |
| `.github/scripts/lean_report.py` | Liste `FINAL_327` und Block `FINAL <3,2,7>` in der Ausgabe und der Job-Zusammenfassung |
| `lean/comparator327.json` | neu, vier Schlüssel wie `lean/comparator.json` |
| Kopfkommentare | `K327CaseE3SatzR.lean`, `K327Scale.lean` („The proof is open (`sorry`)“), `K327SatzGM.lean`, `K327Frame.lean`, `K327Kern.lean` („which may still be open“), `Solution327.lean` („As long as statements of the skeleton are open“): nur Kommentartext, keine Aussage, keine Definition, kein Beweis |

`lean-project.yml` ist unverändert; es lief schon bei Push auf `main`. Unverändert sind auch
`README.md`, `ergebnisse/`, `lean/formalization.yaml`, `lean/comparator.json`, `PROTOKOLL.md`,
`CLAUDE.md`.

## 4. Anforderungen aus `palomar/ANFORDERUNGEN.md` für die neuen Dateien

Neue Dateien seit `ed16060`: `lean/MatMulRank/Challenge327.lean`,
`lean/MatMulRank/Solution327.lean`, `lean/comparator327.json`, 27 Dateien
`lean/YangBounds/K327*.lean`, `lean/YangBounds/Upper3x2x7.lean`. Befehle in `lean/` auf
`2b72fe7`:

```
$ git diff --stat --exit-code ed16060 2b72fe7 -- lakefile.toml lake-manifest.json lean-toolchain ../LICENSE; echo exit=$?
exit=0
$ grep -n "import" MatMulRank/Challenge327.lean
3:public import Mathlib.Algebra.Field.Defs
4:public import Mathlib.Algebra.Module.LinearMap.Defs
5:public import Mathlib.Data.Matrix.Mul
6:public import Mathlib.Order.Lattice.Nat
$ grep -n "import" MatMulRank/Solution327.lean
3:public import MatMulRank.Definitions
4:public import MatMulRank.Solution
5:public import YangBounds.K327Endsatz
$ diff <(block MatMulRank/Challenge.lean) <(block MatMulRank/Challenge327.lean); echo exit=$?
exit=0 (block lines: 33)
$ diff <(block MatMulRank/Definitions.lean) <(block MatMulRank/Challenge327.lean); echo exit=$?
exit=0
$ python3 -c "import json;print(sorted(json.load(open('comparator327.json'))))"
['challenge_module', 'permitted_axioms', 'solution_module', 'theorem_names']
$ for f in $(git ls-files '*.lean'); do head -1 $f; done | sort | uniq -c
     64 module
$ wc -l $(git ls-files '*.lean') | sort -n | tail -2
  1416 YangBounds/YangN4Haupt.lean
 19702 total
$ find .. -type l -not -path '*/.git/*' | wc -l
0
$ git -C .. ls-files | grep '\.lean$' | grep -v '^lean/'
(keine Ausgabe)
```

(`block` ist `sed -n '/^-- BEGIN SHARED DEFINITIONS/,/^-- END SHARED DEFINITIONS/p'`, wie im
Workflow-Schritt „Shared definitions …“.) Größen der neuen Lean-Dateien: Challenge327 98 Zeilen
und 4.376 Bytes, Solution327 37 Zeilen, die größte neue Datei `K327CaseE2Shape.lean` 432 Zeilen.

| Nr. | Anforderung | Beleg für die neuen Dateien |
| --- | --- | --- |
| P-1 bis P-6, P-11 | Toolchain, Lakefile, Manifest, Abhängigkeiten | unverändert gegenüber `ed16060` (exit 0 oben); Stand wie in `palomar/BELEGE.md` |
| P-7, P-8 | keine Submodule, kein LFS | keine neue `.gitmodules` oder `.gitattributes` (nicht neu angelegt durch Stufe 6) |
| P-9 | keine übersetzten Dateien | `git ls-files` ohne `.olean`/`.ilean`; Zweitlauf: „olean/ilean/trace files in fresh checkout: 0“ (Schritt 3 des Workflows) |
| P-13 | Modulsystem | alle 64 Dateien beginnen mit `module` |
| P-14 | ≤ 10.000 Zeilen | größte Datei insgesamt 1.416 Zeilen, größte neue 432 |
| P-15 | keine Verknüpfungen | 0 symbolische Verknüpfungen |
| P-16 | `public import`, `@[expose] public section` | in Challenge327 (Zeilen 3 bis 8) und Solution327 (Zeilen 3 bis 7) vorhanden |
| P-17 | verschiedene Modulnamen | `MatMulRank.Challenge327` und `MatMulRank.Solution327` |
| P-18 | Quellen im Projekt | beide unter `lean/MatMulRank/`, Lean-Dateien nur unter `lean/` |
| P-19 | Challenge ≤ 1.000 Zeilen, ≤ 100 KiB | 98 Zeilen, 4.376 Bytes |
| P-20 | Challenge importiert nur Kern und Mathlib | vier `Mathlib.*`-Importe |
| P-22 | Docstrings, keine versteckten Annahmen | Docstring am Satz und Modulkommentar; Block der gemeinsamen Definitionen zeichengleich mit `Challenge.lean` und `Definitions.lean` |
| P-23 | erreichte Deklarationen gleich | Comparator Lauf A und B: „Your solution is okay!“ (2.3) |
| P-24 | Konfiguration mit genau vier Schlüsseln | `comparator327.json`, Ausgabe oben |
| P-25 | nur Standard-Axiome | 2.1 und 2.2: `[propext, Classical.choice, Quot.sound]`; Comparator mit genau dieser Liste, Kontrolllauf ohne `Classical.choice` exit 1 |
| P-26 | kein `sorryAx`, kein `ofReduceBool`, kein eigenes Axiom | 2.1 (SORRY 0, SKELETON 0 mit `sorryAx`), Abschnitt 1 (kein `axiom`, kein `native_decide`, kein `ofReduceBool`) |
| P-27 | Konfiguration im Projekt, `.json` | `lean/comparator327.json`; eine Konfiguration je Eintrag |
| P-28 | `definition_names` | nicht benutzt (wie bei `comparator.json`) |
| P-29 bis P-42 | `formalization.yaml` und erzählender Teil | nicht belegt für 3×2×7: `lean/formalization.yaml` beschreibt nur die Einreichung zu 4×2×4 und bleibt nach Auftrag unverändert |
| P-43 | Lizenzdatei | `LICENSE` unverändert |
| P-44 bis P-51 | Eignung, Berechtigung, Ablauf | redaktionell oder Sache von Justus; nichts eingereicht |

## 5. Was nicht belegt ist

Zusammengefasst in vier Punkten (Wortlaut wie im Bericht an den Orchestrator):

- Palomars eigener Prüfcode ist nicht gelaufen. Es fehlen seine Sandbox und ein Bau ohne Netz.
- `bwrap` war Version 0.11.1 auf Ubuntu 26.04, nicht 0.9.0 wie bei Palomar.
- Lokale Läufe gab es nicht, weil `lakecache.blob.core.windows.net`, `mathlib4.lean-cache.cloud` und `releases.lean-lang.org` gesperrt sind.
- `formalization.yaml` (P-29 bis P-42) enthält nichts zu 3×2×7 und ist nach Auftrag unverändert.

Im Einzelnen:

- Kein Lauf von Palomars Prüfcode (`PalomarSubmission`) auf `2b72fe7`; keine äußere Sandbox
  wie bei Palomar, kein Bau ohne Netz, kein Bau der Challenge unter einem Modul-Alias.
- `bwrap` ist 0.11.1 aus Ubuntu (Runner-Image `ubuntu-26.04`), nicht 0.9.0 wie bei Palomar. Der
  Kommentar im Workflow nennt Ubuntu 24.04; der Runner war 26.04, der Schalter
  `kernel.apparmor_restrict_unprivileged_userns=0` wirkte („bwrap sandbox works“).
- Lauf A baut im Arbeitsverzeichnis des Jobs; der Bau vorher im selben Job holte nur den
  Mathlib-Cache, der Projektbau entstand in Lauf A selbst.
- Keine lokalen Läufe in dieser Sitzung. Aus der Umgebung des Auftrags waren
  `lakecache.blob.core.windows.net`, `mathlib4.lean-cache.cloud` und `releases.lean-lang.org`
  gesperrt (Proxy 403); `cache.mathlib.org` und die Lean-Releases auf github.com waren erreichbar.
  Maßgeblich sind nach Protokoll 5.1 Punkt 4 die Läufe in Actions.
- `formalization.yaml` und die übrigen Angaben zu einem zweiten Eintrag (P-29 bis P-42) sind für
  3×2×7 nicht vorhanden; darüber entscheidet Justus nach der Stufe.
- Der Aussagen-Abgleich des Endsatzes ist nicht Gegenstand dieser Datei (S6-05 und
  `pruefvermerke/`).

## 6. Verbrauch und Zeiten

Keine Subagenten, keine Fremdmodell-Anfragen. Commits und Merges: `41493b1`, `6351d75` (PR #212,
Merge `f80bc98`), Merge `2b72fe7` (PR #213), dann diese Datei.
