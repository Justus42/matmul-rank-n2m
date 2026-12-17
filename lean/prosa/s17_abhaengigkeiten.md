# Abhängigkeitsliste der fünf Sätze der Stufe 17

Auftrag S17-05 (Stufe 17), Schritt 2, nach `PROTOKOLL.md` Version 0.21, Abschnitt 3, Stufe 17, Absatz „Schlusslauf“, nach dem Muster von `lean/prosa/s16_abhaengigkeiten.md`. Diese Datei setzt keinen Status und ändert keine Lean-Datei.

## Herkunft

- Sätze: die fünf Sätze `MatMulRank.yang_plus_one_all`, `MatMulRank.stapleton_plus_one_all`, `MatMulRank.plus_one_bundle`, `MatMulRank.three_three_plus_one_ge_five` und `MatMulRank.rank_four_two_five_eq_32` in `lean/MatMulRank/SolutionPlusOne.lean`. Die Nummern 1 bis 5 unten folgen dieser Reihenfolge.
- Erzeugt von Lean: Programm `.github/scripts/s17_dependencies.lean.txt` aus S17-01 (SHA-256 `358d028ad12cb826a07439bd6ad9b8b041d2de3083ee94962c818c6ac44db4c8`, Wortlaut unten), als Kopie mit der Endung `.lean` ausgeführt mit `lake env lean` in `lean/` nach `lake build`, Lean `v4.36.0`, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` laut `lean/lake-manifest.json`. Es importiert `MatMulRank.SolutionPlusOne` und keine andere Aussagen- oder Lösungsdatei; der Workflow-Schritt bricht sonst ab.
- Lauf: Workflow „Second run (fresh build + lean4checker)“ (`.github/workflows/zweitlauf.yml`), Lauf 49983977071, Job 154071545327 („Fresh build, lean4checker, axioms“), Schritt „Dependency list of the five stage 17 theorems (S17-01)“, geprüfter Commit `de3243397a61acbfdafc49cc6d29635982492a3f` (Kopf von Pull Request 1438 zur Zeit des Laufs). Lauf und Job sind „success“. Die Zeilen `CHECKED COMMIT` und `program sha256` im Log nennen denselben Commit und denselben SHA-256 wie oben.
- Gleichheit mit `stufe17`: Zwischen `de32433` und dem Kopf `553a14a` von `stufe17` (Merge von Pull Request 1438), auf dem diese Datei entsteht, ist unter `lean/` außer `lean/prosa/` und unter `.github/` nichts geändert (`git diff de32433 553a14a -- lean .github ':!lean/prosa'` leer). Programm, Lean-Dateien und Importe sind also dieselben.
- Übertragen: Die Zeilen `DEPS-…` stammen aus dem Job-Log (abgerufen über die REST-Schnittstelle von GitHub, Zeitstempel je Zeile entfernt). Das Artefakt `s17-dependencies` (40987 Byte, nicht abgelaufen) war aus der Arbeitsumgebung nicht abrufbar: Der Blob-Speicher, auf den GitHub weiterleitet, ist im Netz dieser Sitzung nicht freigegeben (Proxy 403). Ein Skript hat die Tabellen und Listen unten aus den Zeilen `DEPS-CLOSURE`, `DEPS-FILE`, `DEPS-DECL`, `DEPS-MODULES`, `DEPS-NOT-REACHED` und `DEPS-TOTAL` gebaut, ohne Zahlen oder Namen zu ändern. Es hat dabei geprüft:
  - Die Zeile `DEPS-ALL-END` ist vorhanden.
  - Je Satz und Datei ist die Zahl der Zeilen `DEPS-DECL` gleich `used`, und `used + unused` ist gleich `declarations`.
  - Die Summen je Satz sind gleich `DEPS-TOTAL`.
  - Die Zahl der erreichten und nicht erreichten Dateien ist gleich `DEPS-MODULES`, und die Menge der geladenen Module ist bei allen fünf Sätzen dieselbe.
  - `declarations` ist für jede Datei bei allen fünf Sätzen gleich.
  - Erreichte und von keinem Satz erreichte Dateien ergeben zusammen die 93 geladenen Projektmodule.
  - Alle 62 in Stufe 17 portierten Dateien (die unter `lean/YangBounds/` neu hinzugekommenen Dateien zwischen `485181f` und `de32433`) sind geladen.

  Der Abschnitt „Alle fünf Sätze zusammen“ ist aus diesen Zeilen abgeleitet (Vereinigung der benutzten Deklarationen), nicht vom Lean-Programm ausgegeben.

## Was gezählt wird

- **Abhängigkeit:** Vom Satz aus folgt das Programm jeder Konstanten, die im Typ oder im Wert (Definitionen, Sätze, opake Konstanten; bei `Expr.proj` auch der Strukturname) einer schon erreichten Konstanten vorkommt. Es hält an Konstanten, die nicht in einem Modul von `YangBounds` oder `MatMulRank` stehen (Lean-Kern, Mathlib); diese können nicht auf Projektkonstanten verweisen.
- **Deklaration:** eine Konstante eines Projektmoduls, deren Name (bei privaten Namen der Benutzername) nicht intern ist, die kein Hilfsrekursor, kein `noConfusion`, kein Rekursor und kein Matcher ist und die eine Quelltextstelle hat (`findDeclarationRanges?`). Erzeugte Konstanten wie Gleichungslemmata oder `_proof_` zählen als **Hilfskonstanten** und stehen getrennt.
- **benutzt** heißt: erreicht; **nicht benutzt**: Deklaration der Datei, die nicht erreicht wird. Dateien, aus denen ein Satz keine Konstante erreicht, stehen in der Liste „nicht erreicht“. Geladen sind die 93 Projektmodule, die `MatMulRank.SolutionPlusOne` importiert.

## Die 62 portierten Dateien

Alle 62 in Stufe 17 portierten Dateien unter `lean/YangBounds/` werden von mindestens einem der fünf Sätze erreicht.

| Datei | erreicht von Satz |
|---|---|
| `lean/YangBounds/A425.lean` | 1, 3, 5 |
| `lean/YangBounds/Bilinear425.lean` | 1, 3, 5 |
| `lean/YangBounds/C425End.lean` | 1, 3, 5 |
| `lean/YangBounds/C425Koszul.lean` | 1, 3, 5 |
| `lean/YangBounds/C425Satz.lean` | 1, 3, 5 |
| `lean/YangBounds/E425End.lean` | 1, 3, 5 |
| `lean/YangBounds/E425Profile.lean` | 1, 3, 5 |
| `lean/YangBounds/N4Barrier.lean` | 1, 2, 3, 5 |
| `lean/YangBounds/N4Basis.lean` | 1, 2, 3, 5 |
| `lean/YangBounds/N4Branch.lean` | 1, 3, 5 |
| `lean/YangBounds/N4Coupling.lean` | 1, 3, 5 |
| `lean/YangBounds/N4Defect.lean` | 1, 2, 3, 5 |
| `lean/YangBounds/N4Large.lean` | 1, 3 |
| `lean/YangBounds/N4Pencil.lean` | 1, 2, 3 |
| `lean/YangBounds/N4Quadric.lean` | 1, 3, 5 |
| `lean/YangBounds/N4Quotient.lean` | 1, 2, 3, 5 |
| `lean/YangBounds/N4Relation.lean` | 1, 2, 3, 5 |
| `lean/YangBounds/N4Short.lean` | 1, 3, 5 |
| `lean/YangBounds/N4Small.lean` | 1, 3 |
| `lean/YangBounds/PlusOneBarrier.lean` | 2, 3, 4 |
| `lean/YangBounds/PlusOneBasis.lean` | 2, 3 |
| `lean/YangBounds/PlusOneBudget.lean` | 2, 3, 4 |
| `lean/YangBounds/PlusOneDual.lean` | 2, 3, 4 |
| `lean/YangBounds/PlusOneEnd.lean` | 2, 3, 4 |
| `lean/YangBounds/PlusOneExclusion.lean` | 2, 3 |
| `lean/YangBounds/PlusOneFrame.lean` | 2, 3, 4 |
| `lean/YangBounds/PlusOneGeneric.lean` | 2, 3, 4 |
| `lean/YangBounds/PlusOneLast.lean` | 2, 3, 4 |
| `lean/YangBounds/PlusOneNormal.lean` | 2, 3, 4 |
| `lean/YangBounds/PlusOneQuadric.lean` | 2, 3, 4 |
| `lean/YangBounds/PlusOneSlice.lean` | 2, 3, 4 |
| `lean/YangBounds/RectChain.lean` | 1, 3 |
| `lean/YangBounds/RectEnd.lean` | 1, 3 |
| `lean/YangBounds/RectEquality.lean` | 1, 3 |
| `lean/YangBounds/RectFamily.lean` | 1, 3, 5 |
| `lean/YangBounds/RectGeneric.lean` | 1, 3, 5 |
| `lean/YangBounds/RectKern.lean` | 1, 3, 5 |
| `lean/YangBounds/SquareEnd.lean` | 1, 3 |
| `lean/YangBounds/SquareEquality.lean` | 1, 3 |
| `lean/YangBounds/SquareGeneric.lean` | 1, 3, 5 |
| `lean/YangBounds/SquareKern.lean` | 1, 3, 5 |
| `lean/YangBounds/SquareSymm.lean` | 1, 3 |
| `lean/YangBounds/T425Generic.lean` | 1, 3, 5 |
| `lean/YangBounds/T425Rebase.lean` | 1, 3, 5 |
| `lean/YangBounds/T425Transfer.lean` | 1, 3, 5 |
| `lean/YangBounds/T425Transporter.lean` | 1, 3, 5 |
| `lean/YangBounds/ThreeThreeBalance.lean` | 4 |
| `lean/YangBounds/ThreeThreeChain.lean` | 4 |
| `lean/YangBounds/ThreeThreeClosure.lean` | 4 |
| `lean/YangBounds/ThreeThreeDichotomy.lean` | 4 |
| `lean/YangBounds/ThreeThreeEquality.lean` | 4 |
| `lean/YangBounds/ThreeThreeHalf.lean` | 4 |
| `lean/YangBounds/ThreeThreeLemmaA.lean` | 4 |
| `lean/YangBounds/ThreeThreeLemmaB.lean` | 4 |
| `lean/YangBounds/ThreeThreeLinkA.lean` | 4 |
| `lean/YangBounds/ThreeThreeLinkB.lean` | 4 |
| `lean/YangBounds/ThreeThreeLinkC.lean` | 4 |
| `lean/YangBounds/ThreeThreeRowsOne.lean` | 4 |
| `lean/YangBounds/ThreeThreeSmall.lean` | 4 |
| `lean/YangBounds/Upper4x2x5.lean` | 5 |
| `lean/YangBounds/Z425.lean` | 1, 3, 5 |
| `lean/YangBounds/Z425Alg.lean` | 1, 3, 5 |

## Übersicht

Je Satz die Zahlen aus `DEPS-CLOSURE`, `DEPS-MODULES` und `DEPS-TOTAL`.

| Nr. | Satz | Projektkonstanten erreicht | davon Sätze | Dateien erreicht | nicht erreicht | benutzte Deklarationen | nicht benutzte Deklarationen (in erreichten Dateien) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | `MatMulRank.yang_plus_one_all` | 2032 | 1730 | 64 | 29 | 1263 | 210 |
| 2 | `MatMulRank.stapleton_plus_one_all` | 732 | 606 | 30 | 63 | 448 | 368 |
| 3 | `MatMulRank.plus_one_bundle` | 2460 | 2090 | 76 | 17 | 1530 | 209 |
| 4 | `MatMulRank.three_three_plus_one_ge_five` | 804 | 646 | 33 | 60 | 498 | 401 |
| 5 | `MatMulRank.rank_four_two_five_eq_32` | 1103 | 912 | 41 | 52 | 703 | 314 |

Alle fünf Sätze zusammen erreichen 90 der 93 geladenen Projektdateien; 3 erreicht keiner. In den erreichten Dateien sind 1829 Deklarationen von mindestens einem Satz benutzt und 209 von keinem.

## Alle fünf Sätze zusammen: Dateien

Abgeleitet aus den Zeilen `DEPS-FILE` und `DEPS-DECL`: **benutzt** heißt von mindestens einem der fünf Sätze erreicht, **nicht benutzt** heißt von keinem erreicht. Die Spalte „Deklarationen“ ist der Wert `declarations` aus `DEPS-FILE` (für jede Datei bei allen Sätzen gleich). Die letzte Spalte nennt die Nummern der Sätze, die die Datei erreichen.

| Datei | benutzt | nicht benutzt | Deklarationen | Hilfskonstanten (alle) | erreicht von Satz |
|---|---:|---:|---:|---:|---|
| `lean/MatMulRank/Definitions.lean` | 7 | 0 | 7 | 13 | alle |
| `lean/MatMulRank/Solution.lean` | 4 | 2 | 6 | 0 | alle |
| `lean/MatMulRank/SolutionPlusOne.lean` | 5 | 0 | 5 | 6 | alle |
| `lean/YangBounds/A425.lean` | 14 | 0 | 14 | 6 | 1, 3, 5 |
| `lean/YangBounds/Basic.lean` | 15 | 1 | 16 | 18 | alle |
| `lean/YangBounds/Bilinear425.lean` | 27 | 0 | 27 | 28 | 1, 3, 5 |
| `lean/YangBounds/Bruecke444.lean` | 33 | 4 | 37 | 5 | 1, 3 |
| `lean/YangBounds/C425End.lean` | 1 | 0 | 1 | 0 | 1, 3, 5 |
| `lean/YangBounds/C425Koszul.lean` | 24 | 2 | 26 | 13 | 1, 3, 5 |
| `lean/YangBounds/C425Satz.lean` | 45 | 0 | 45 | 44 | 1, 3, 5 |
| `lean/YangBounds/E425End.lean` | 13 | 0 | 13 | 15 | 1, 3, 5 |
| `lean/YangBounds/E425Profile.lean` | 6 | 0 | 6 | 32 | 1, 3, 5 |
| `lean/YangBounds/Endsatz444.lean` | 1 | 13 | 14 | 4 | 1, 3 |
| `lean/YangBounds/Gleich444.lean` | 1 | 0 | 1 | 0 | 1, 3 |
| `lean/YangBounds/Lemma13Prime.lean` | 12 | 0 | 12 | 8 | 1, 2, 3, 5 |
| `lean/YangBounds/LemmaK444.lean` | 27 | 29 | 56 | 17 | 1, 3 |
| `lean/YangBounds/LemmaP444.lean` | 43 | 3 | 46 | 33 | 1, 3 |
| `lean/YangBounds/LemmaZ444.lean` | 47 | 5 | 52 | 19 | 1, 3 |
| `lean/YangBounds/N4Barrier.lean` | 25 | 0 | 25 | 23 | 1, 2, 3, 5 |
| `lean/YangBounds/N4Basis.lean` | 25 | 0 | 25 | 13 | 1, 2, 3, 5 |
| `lean/YangBounds/N4Branch.lean` | 36 | 0 | 36 | 28 | 1, 3, 5 |
| `lean/YangBounds/N4Coupling.lean` | 27 | 0 | 27 | 22 | 1, 3, 5 |
| `lean/YangBounds/N4Defect.lean` | 22 | 0 | 22 | 15 | 1, 2, 3, 5 |
| `lean/YangBounds/N4Large.lean` | 9 | 0 | 9 | 7 | 1, 3 |
| `lean/YangBounds/N4Pencil.lean` | 12 | 0 | 12 | 17 | 1, 2, 3 |
| `lean/YangBounds/N4Quadric.lean` | 9 | 0 | 9 | 2 | 1, 3, 5 |
| `lean/YangBounds/N4Quotient.lean` | 37 | 0 | 37 | 19 | 1, 2, 3, 5 |
| `lean/YangBounds/N4Relation.lean` | 13 | 0 | 13 | 37 | 1, 2, 3, 5 |
| `lean/YangBounds/N4Short.lean` | 29 | 0 | 29 | 25 | 1, 3, 5 |
| `lean/YangBounds/N4Small.lean` | 6 | 0 | 6 | 22 | 1, 3 |
| `lean/YangBounds/PlusOneBarrier.lean` | 30 | 0 | 30 | 29 | 2, 3, 4 |
| `lean/YangBounds/PlusOneBasis.lean` | 11 | 0 | 11 | 6 | 2, 3 |
| `lean/YangBounds/PlusOneBudget.lean` | 11 | 0 | 11 | 10 | 2, 3, 4 |
| `lean/YangBounds/PlusOneDual.lean` | 46 | 0 | 46 | 47 | 2, 3, 4 |
| `lean/YangBounds/PlusOneEnd.lean` | 8 | 0 | 8 | 15 | 2, 3, 4 |
| `lean/YangBounds/PlusOneExclusion.lean` | 8 | 0 | 8 | 20 | 2, 3 |
| `lean/YangBounds/PlusOneFrame.lean` | 36 | 0 | 36 | 24 | 2, 3, 4 |
| `lean/YangBounds/PlusOneGeneric.lean` | 42 | 0 | 42 | 18 | 2, 3, 4 |
| `lean/YangBounds/PlusOneLast.lean` | 34 | 0 | 34 | 27 | 2, 3, 4 |
| `lean/YangBounds/PlusOneNormal.lean` | 8 | 1 | 9 | 2 | 2, 3, 4 |
| `lean/YangBounds/PlusOneQuadric.lean` | 16 | 0 | 16 | 7 | 2, 3, 4 |
| `lean/YangBounds/PlusOneSlice.lean` | 15 | 0 | 15 | 9 | 2, 3, 4 |
| `lean/YangBounds/RectChain.lean` | 4 | 0 | 4 | 2 | 1, 3 |
| `lean/YangBounds/RectEnd.lean` | 4 | 0 | 4 | 4 | 1, 3 |
| `lean/YangBounds/RectEquality.lean` | 2 | 0 | 2 | 10 | 1, 3 |
| `lean/YangBounds/RectFamily.lean` | 18 | 0 | 18 | 19 | 1, 3, 5 |
| `lean/YangBounds/RectGeneric.lean` | 10 | 0 | 10 | 2 | 1, 3, 5 |
| `lean/YangBounds/RectKern.lean` | 3 | 0 | 3 | 0 | 1, 3, 5 |
| `lean/YangBounds/SatzA444.lean` | 12 | 8 | 20 | 19 | 1, 3 |
| `lean/YangBounds/SatzB444.lean` | 31 | 1 | 32 | 29 | 1, 3 |
| `lean/YangBounds/SatzB444Final.lean` | 4 | 1 | 5 | 0 | 1, 3 |
| `lean/YangBounds/SatzB444Poly.lean` | 21 | 0 | 21 | 9 | 1, 3 |
| `lean/YangBounds/SatzC444Generisch.lean` | 50 | 1 | 51 | 15 | alle |
| `lean/YangBounds/SatzC444Kern.lean` | 26 | 2 | 28 | 11 | alle |
| `lean/YangBounds/SatzE444.lean` | 16 | 1 | 17 | 32 | 1, 3 |
| `lean/YangBounds/SatzE444Buendel.lean` | 14 | 1 | 15 | 5 | 1, 3 |
| `lean/YangBounds/SatzF444.lean` | 41 | 5 | 46 | 49 | 1, 3 |
| `lean/YangBounds/SquareEnd.lean` | 2 | 0 | 2 | 1 | 1, 3 |
| `lean/YangBounds/SquareEquality.lean` | 2 | 0 | 2 | 10 | 1, 3 |
| `lean/YangBounds/SquareGeneric.lean` | 47 | 0 | 47 | 14 | 1, 3, 5 |
| `lean/YangBounds/SquareKern.lean` | 12 | 0 | 12 | 6 | 1, 3, 5 |
| `lean/YangBounds/SquareSymm.lean` | 8 | 0 | 8 | 3 | 1, 3 |
| `lean/YangBounds/Statements.lean` | 3 | 6 | 9 | 1 | 1, 3, 5 |
| `lean/YangBounds/T425Generic.lean` | 19 | 0 | 19 | 18 | 1, 3, 5 |
| `lean/YangBounds/T425Rebase.lean` | 18 | 1 | 19 | 11 | 1, 3, 5 |
| `lean/YangBounds/T425Transfer.lean` | 9 | 0 | 9 | 6 | 1, 3, 5 |
| `lean/YangBounds/T425Transporter.lean` | 52 | 0 | 52 | 33 | 1, 3, 5 |
| `lean/YangBounds/ThreeThreeBalance.lean` | 21 | 0 | 21 | 15 | 4 |
| `lean/YangBounds/ThreeThreeChain.lean` | 25 | 1 | 26 | 20 | 4 |
| `lean/YangBounds/ThreeThreeClosure.lean` | 32 | 0 | 32 | 27 | 4 |
| `lean/YangBounds/ThreeThreeDichotomy.lean` | 34 | 0 | 34 | 23 | 4 |
| `lean/YangBounds/ThreeThreeEquality.lean` | 9 | 0 | 9 | 25 | 4 |
| `lean/YangBounds/ThreeThreeHalf.lean` | 9 | 0 | 9 | 11 | 4 |
| `lean/YangBounds/ThreeThreeLemmaA.lean` | 38 | 1 | 39 | 19 | 4 |
| `lean/YangBounds/ThreeThreeLemmaB.lean` | 33 | 0 | 33 | 28 | 4 |
| `lean/YangBounds/ThreeThreeLinkA.lean` | 14 | 0 | 14 | 14 | 4 |
| `lean/YangBounds/ThreeThreeLinkB.lean` | 4 | 0 | 4 | 4 | 4 |
| `lean/YangBounds/ThreeThreeLinkC.lean` | 42 | 0 | 42 | 49 | 4 |
| `lean/YangBounds/ThreeThreeRowsOne.lean` | 12 | 0 | 12 | 20 | 4 |
| `lean/YangBounds/ThreeThreeSmall.lean` | 16 | 0 | 16 | 21 | 4 |
| `lean/YangBounds/Transponiert444.lean` | 42 | 3 | 45 | 34 | 1, 3 |
| `lean/YangBounds/Upper4x2x4.lean` | 7 | 1 | 8 | 4 | 1, 3 |
| `lean/YangBounds/Upper4x2x5.lean` | 7 | 1 | 8 | 6 | 5 |
| `lean/YangBounds/YangN3Teil1.lean` | 8 | 9 | 17 | 3 | alle |
| `lean/YangBounds/YangN3Teil2.lean` | 28 | 24 | 52 | 25 | alle |
| `lean/YangBounds/YangN3Teil3.lean` | 7 | 64 | 71 | 74 | alle |
| `lean/YangBounds/YangN4Haupt.lean` | 99 | 9 | 108 | 87 | alle |
| `lean/YangBounds/YangN4Lemma13.lean` | 34 | 9 | 43 | 27 | 1, 2, 3, 5 |
| `lean/YangBounds/Z425.lean` | 35 | 0 | 35 | 32 | 1, 3, 5 |
| `lean/YangBounds/Z425Alg.lean` | 5 | 0 | 5 | 0 | 1, 3, 5 |
| **Summe** | **1829** | **209** | **2038** | | |

### Von keinem der fünf Sätze erreichte Projektdateien (3)

`lean/YangBounds/CeilBound.lean`, `lean/YangBounds/Upper3x2x6.lean`, `lean/YangBounds/YangN3.lean`

## Benutzte Deklarationen, nach Dateien

Jede Deklaration mit den Nummern der Sätze, die sie erreichen (aus `DEPS-DECL`).

### `lean/MatMulRank/Definitions.lean` (7)

- `MatMulRank.BilinearAlgorithm` (alle)
- `MatMulRank.BilinearAlgorithm.alpha` (alle)
- `MatMulRank.BilinearAlgorithm.beta` (alle)
- `MatMulRank.BilinearAlgorithm.coeff` (alle)
- `MatMulRank.BilinearAlgorithm.correct` (alle)
- `MatMulRank.BilinearAlgorithm.mk` (alle)
- `MatMulRank.tensorRank` (alle)

### `lean/MatMulRank/Solution.lean` (4)

- `MatMulRank.BilinearAlgorithm.ofYangBounds` (alle)
- `MatMulRank.BilinearAlgorithm.toYangBounds` (alle)
- `MatMulRank.tensorRank_eq_yangBounds` (alle)
- `MatMulRank.tensorRank_set_nonempty` (alle)

### `lean/MatMulRank/SolutionPlusOne.lean` (5)

- `MatMulRank.plus_one_bundle` (3)
- `MatMulRank.rank_four_two_five_eq_32` (5)
- `MatMulRank.stapleton_plus_one_all` (2, 3)
- `MatMulRank.three_three_plus_one_ge_five` (4)
- `MatMulRank.yang_plus_one_all` (1, 3)

### `lean/YangBounds/A425.lean` (14)

- `YangBounds.A425.A1Plane` (1, 3, 5)
- `YangBounds.A425.exists_link` (1, 3, 5)
- `YangBounds.A425.exists_three_planes` (1, 3, 5)
- `YangBounds.A425.isNonzeroPolyFun_det` (1, 3, 5)
- `YangBounds.A425.isNonzeroPolyFun_rowPair` (1, 3, 5)
- `YangBounds.A425.isPolyFun_comp` (1, 3, 5)
- `YangBounds.A425.le_sup_span_of_line` (1, 3, 5)
- `YangBounds.A425.mul_mem_prodSpan` (1, 3, 5)
- `YangBounds.A425.n425_rank_ge_of_C` (1, 3, 5)
- `YangBounds.A425.rowPair` (1, 3, 5)
- `YangBounds.A425.satzA425` (1, 3, 5)
- `YangBounds.A425.satzA425At_of_sn` (1, 3, 5)
- `YangBounds.A425.satzA425NF` (1, 3, 5)
- `YangBounds.A425.satzA425_core` (1, 3, 5)

### `lean/YangBounds/Basic.lean` (15)

- `YangBounds.BilinearAlgorithm` (alle)
- `YangBounds.BilinearAlgorithm.alpha` (alle)
- `YangBounds.BilinearAlgorithm.beta` (alle)
- `YangBounds.BilinearAlgorithm.coeff` (alle)
- `YangBounds.BilinearAlgorithm.correct` (alle)
- `YangBounds.BilinearAlgorithm.mk` (alle)
- `YangBounds.entryForm` (alle)
- `YangBounds.entryForm_apply` (2, 3, 4)
- `YangBounds.exists_bilinearAlgorithm` (alle)
- `YangBounds.le_tensorRank_iff` (alle)
- `YangBounds.standardAlgorithm` (alle)
- `YangBounds.tensorRank` (alle)
- `YangBounds.tensorRank_attained` (alle)
- `YangBounds.tensorRank_le` (alle)
- `YangBounds.unitMatrix` (alle)

### `lean/YangBounds/Bilinear425.lean` (27)

- `Bilinear425.SegreRing` (1, 3, 5)
- `Bilinear425.aeval_zero_kill_segre` (1, 3, 5)
- `Bilinear425.chain` (1, 3, 5)
- `Bilinear425.exists_coeffs_zero` (1, 3, 5)
- `Bilinear425.exists_ne_zero_bilin_eq_zero` (1, 3, 5)
- `Bilinear425.exists_ne_zero_bilin_eq_zero_fin` (1, 3, 5)
- `Bilinear425.exists_outer` (1, 3, 5)
- `Bilinear425.exists_witness` (1, 3, 5)
- `Bilinear425.kill` (1, 3, 5)
- `Bilinear425.kill_comp` (1, 3, 5)
- `Bilinear425.kill_segre_X` (1, 3, 5)
- `Bilinear425.le_height_top` (1, 3, 5)
- `Bilinear425.levelHom` (1, 3, 5)
- `Bilinear425.lvl` (1, 3, 5)
- `Bilinear425.lvl_isPrime` (1, 3, 5)
- `Bilinear425.lvl_lt_succ` (1, 3, 5)
- `Bilinear425.lvl_mono` (1, 3, 5)
- `Bilinear425.mk_X_mem_top` (1, 3, 5)
- `Bilinear425.mk_mem_lvl` (1, 3, 5)
- `Bilinear425.rk` (1, 3, 5)
- `Bilinear425.rk_inl_le` (1, 3, 5)
- `Bilinear425.rk_inl_pos` (1, 3, 5)
- `Bilinear425.rk_inl_zero` (1, 3, 5)
- `Bilinear425.rk_inr_pos` (1, 3, 5)
- `Bilinear425.rk_inr_zero` (1, 3, 5)
- `Bilinear425.segre` (1, 3, 5)
- `Bilinear425.segreKer` (1, 3, 5)

### `lean/YangBounds/Bruecke444.lean` (33)

- `YangBounds.Bruecke444.GBar` (1, 3)
- `YangBounds.Bruecke444.SgL` (1, 3)
- `YangBounds.Bruecke444.TgL` (1, 3)
- `YangBounds.Bruecke444.TgL_inv` (1, 3)
- `YangBounds.Bruecke444.avecs_genAlgL` (1, 3)
- `YangBounds.Bruecke444.beta_genAlgL_emb` (1, 3)
- `YangBounds.Bruecke444.bruecke` (1, 3)
- `YangBounds.Bruecke444.bruecke_unterfallB` (1, 3)
- `YangBounds.Bruecke444.descent` (1, 3)
- `YangBounds.Bruecke444.det_SgL` (1, 3)
- `YangBounds.Bruecke444.det_TgL` (1, 3)
- `YangBounds.Bruecke444.emb_basisVec_map` (1, 3)
- `YangBounds.Bruecke444.evB` (1, 3)
- `YangBounds.Bruecke444.evB_polyForm` (1, 3)
- `YangBounds.Bruecke444.evB_xg` (1, 3)
- `YangBounds.Bruecke444.extendForm_tower` (1, 3)
- `YangBounds.Bruecke444.form_emb_expand` (1, 3)
- `YangBounds.Bruecke444.genAlgL` (1, 3)
- `YangBounds.Bruecke444.genAlgL_alpha_map` (1, 3)
- `YangBounds.Bruecke444.genAlgL_beta_map` (1, 3)
- `YangBounds.Bruecke444.genInjL` (1, 3)
- `YangBounds.Bruecke444.genSN1L` (1, 3)
- `YangBounds.Bruecke444.genSN2L` (1, 3)
- `YangBounds.Bruecke444.infinite_GField` (1, 3)
- `YangBounds.Bruecke444.isSymm_descent` (1, 3)
- `YangBounds.Bruecke444.isSymm_of_coords` (1, 3)
- `YangBounds.Bruecke444.isUnit_det_SgL` (1, 3)
- `YangBounds.Bruecke444.isUnit_det_TgL` (1, 3)
- `YangBounds.Bruecke444.nichtSymm_genAlgL` (1, 3)
- `YangBounds.Bruecke444.prowL` (1, 3)
- `YangBounds.Bruecke444.unitMatrix_mapι` (1, 3)
- `YangBounds.Bruecke444.ι` (1, 3)
- `YangBounds.Bruecke444.ι_injective` (1, 3)

### `lean/YangBounds/C425End.lean` (1)

- `YangBounds.C425.n425_rank_ge_final` (1, 3, 5)

### `lean/YangBounds/C425Koszul.lean` (24)

- `YangBounds.C425.eight_le_finrank_kosz_inclW` (1, 3, 5)
- `YangBounds.C425.eval_lin` (1, 3, 5)
- `YangBounds.C425.exists_lin_of_finrank_kosz_le` (1, 3, 5)
- `YangBounds.C425.exists_lin_of_minors` (1, 3, 5)
- `YangBounds.C425.finrank_add_le_of_comp_eq_zero` (1, 3, 5)
- `YangBounds.C425.inclW` (1, 3, 5)
- `YangBounds.C425.isHomogeneous_of_X_mul` (1, 3, 5)
- `YangBounds.C425.ker_kosz_inclW_le` (1, 3, 5)
- `YangBounds.C425.kosz` (1, 3, 5)
- `YangBounds.C425.kosz_one` (1, 3, 5)
- `YangBounds.C425.kosz_two` (1, 3, 5)
- `YangBounds.C425.kosz_zero` (1, 3, 5)
- `YangBounds.C425.kvec` (1, 3, 5)
- `YangBounds.C425.lin` (1, 3, 5)
- `YangBounds.C425.minor` (1, 3, 5)
- `YangBounds.C425.minor_mem_range` (1, 3, 5)
- `YangBounds.C425.minors_eq_zero_of_finrank_le_one` (1, 3, 5)
- `YangBounds.C425.piX` (1, 3, 5)
- `YangBounds.C425.piX_apply` (1, 3, 5)
- `YangBounds.C425.piX_kosz` (1, 3, 5)
- `YangBounds.C425.piX_kosz_inclW` (1, 3, 5)
- `YangBounds.C425.syzygy` (1, 3, 5)
- `YangBounds.C425.term` (1, 3, 5)
- `YangBounds.C425.term_apply` (1, 3, 5)

### `lean/YangBounds/C425Satz.lean` (45)

- `YangBounds.C425.Fq_retE` (1, 3, 5)
- `YangBounds.C425.Hq_modelIn` (1, 3, 5)
- `YangBounds.C425.X_mul_lin_mem` (1, 3, 5)
- `YangBounds.C425.aLin_eq_sum` (1, 3, 5)
- `YangBounds.C425.avec` (1, 3, 5)
- `YangBounds.C425.beta_retE` (1, 3, 5)
- `YangBounds.C425.bmap_retE` (1, 3, 5)
- `YangBounds.C425.evA` (1, 3, 5)
- `YangBounds.C425.evA_X` (1, 3, 5)
- `YangBounds.C425.evA_lin` (1, 3, 5)
- `YangBounds.C425.exists_decomp` (1, 3, 5)
- `YangBounds.C425.exists_pair` (1, 3, 5)
- `YangBounds.C425.finrank_quadSp_le` (1, 3, 5)
- `YangBounds.C425.iotaL` (1, 3, 5)
- `YangBounds.C425.iotaL_apply` (1, 3, 5)
- `YangBounds.C425.liftL` (1, 3, 5)
- `YangBounds.C425.mem_xPrime` (1, 3, 5)
- `YangBounds.C425.modelIn` (1, 3, 5)
- `YangBounds.C425.mul_mem_quadSp` (1, 3, 5)
- `YangBounds.C425.pa` (1, 3, 5)
- `YangBounds.C425.pb` (1, 3, 5)
- `YangBounds.C425.psi` (1, 3, 5)
- `YangBounds.C425.psi0` (1, 3, 5)
- `YangBounds.C425.psi0_X_mul_X` (1, 3, 5)
- `YangBounds.C425.psi0_apply` (1, 3, 5)
- `YangBounds.C425.psi0_utPoly_mem` (1, 3, 5)
- `YangBounds.C425.psi3` (1, 3, 5)
- `YangBounds.C425.psi_utPoly_injective` (1, 3, 5)
- `YangBounds.C425.quadR` (1, 3, 5)
- `YangBounds.C425.quadSp` (1, 3, 5)
- `YangBounds.C425.range_psi_utPoly_le` (1, 3, 5)
- `YangBounds.C425.retE` (1, 3, 5)
- `YangBounds.C425.retE_injective` (1, 3, 5)
- `YangBounds.C425.retE_single_zero_mem` (1, 3, 5)
- `YangBounds.C425.satzC425NF_holds` (1, 3, 5)
- `YangBounds.C425.satzC425_holds` (1, 3, 5)
- `YangBounds.C425.skewL` (1, 3, 5)
- `YangBounds.C425.skewRaw` (1, 3, 5)
- `YangBounds.C425.ten_le_finrank_Hq` (1, 3, 5)
- `YangBounds.C425.utPoly` (1, 3, 5)
- `YangBounds.C425.utPoly_apply` (1, 3, 5)
- `YangBounds.C425.utPoly_eq` (1, 3, 5)
- `YangBounds.C425.utPoly_isHomogeneous` (1, 3, 5)
- `YangBounds.C425.xPrime` (1, 3, 5)
- `YangBounds.C425.xPrime_ne_top` (1, 3, 5)

### `lean/YangBounds/E425End.lean` (13)

- `YangBounds.N425.SatzA425` (1, 3, 5)
- `YangBounds.N425.SatzA425At` (1, 3, 5)
- `YangBounds.N425.SatzA425NF` (1, 3, 5)
- `YangBounds.N425.SatzC425` (1, 3, 5)
- `YangBounds.N425.SatzC425At` (1, 3, 5)
- `YangBounds.N425.SatzC425NF` (1, 3, 5)
- `YangBounds.N425.n425_core` (1, 3, 5)
- `YangBounds.N425.n425_gen` (1, 3, 5)
- `YangBounds.N425.n425_rank` (1, 3, 5)
- `YangBounds.N425.n425_rank_ge` (1, 3, 5)
- `YangBounds.N425.satzA425_of_NF` (1, 3, 5)
- `YangBounds.N425.satzA425_profile` (1, 3, 5)
- `YangBounds.N425.satzC425_of_NF` (1, 3, 5)

### `lean/YangBounds/E425Profile.lean` (6)

- `YangBounds.N425.finrank_range_fX_eq` (1, 3, 5)
- `YangBounds.N425.isGreatest_starRank_of_max` (1, 3, 5)
- `YangBounds.N425.n425_profile` (1, 3, 5)
- `YangBounds.N425.profile425_arith` (1, 3, 5)
- `YangBounds.N425.profiles425` (1, 3, 5)
- `YangBounds.N425.q1_exclusion` (1, 3, 5)

### `lean/YangBounds/Endsatz444.lean` (1)

- `YangBounds.Endsatz444.fall58_of_nichtSymmetrisch` (1, 3)

### `lean/YangBounds/Gleich444.lean` (1)

- `YangBounds.Gleich444.rank_four_two_four_eq_26` (1, 3)

### `lean/YangBounds/Lemma13Prime.lean` (12)

- `YangBounds.Lemma13Prime.H_gammaElt_succ` (1, 2, 3, 5)
- `YangBounds.Lemma13Prime.H_gammaElt_zero` (1, 2, 3, 5)
- `YangBounds.Lemma13Prime.core_count_prime` (1, 2, 3, 5)
- `YangBounds.Lemma13Prime.exists_common_kernel_of_sDim_eq_zero` (1, 3)
- `YangBounds.Lemma13Prime.iSup_map_le_iSup_map_mixF` (1, 2, 3)
- `YangBounds.Lemma13Prime.lemma13Prime` (1, 2, 3)
- `YangBounds.Lemma13Prime.lemma13Prime_core` (1, 2, 3, 5)
- `YangBounds.Lemma13Prime.lemma13Prime_of_gamma` (1, 2, 3)
- `YangBounds.Lemma13Prime.mixF_rowMatrix_ne_zero` (1, 2, 3)
- `YangBounds.Lemma13Prime.sCore` (1, 2, 3, 5)
- `YangBounds.Lemma13Prime.sDim` (1, 2, 3)
- `YangBounds.Lemma13Prime.sumMap_eq_zero_add` (1, 2, 3, 5)

### `lean/YangBounds/LemmaK444.lean` (27)

- `YangBounds.LemmaK444.FallI` (1, 3)
- `YangBounds.LemmaK444.FallII` (1, 3)
- `YangBounds.LemmaK444.PolyEq` (1, 3)
- `YangBounds.LemmaK444.QuadEq` (1, 3)
- `YangBounds.LemmaK444.coeff_lin` (1, 3)
- `YangBounds.LemmaK444.coeff_lin_mul_lin` (1, 3)
- `YangBounds.LemmaK444.det2` (1, 3)
- `YangBounds.LemmaK444.exists_row_ne_zero` (1, 3)
- `YangBounds.LemmaK444.exists_smul_of_det2_eq_zero` (1, 3)
- `YangBounds.LemmaK444.lemmaK` (1, 3)
- `YangBounds.LemmaK444.lin` (1, 3)
- `YangBounds.LemmaK444.lin_eq_monomial` (1, 3)
- `YangBounds.LemmaK444.lin_eq_zero_iff` (1, 3)
- `YangBounds.LemmaK444.lin_injective` (1, 3)
- `YangBounds.LemmaK444.lin_mul_lin` (1, 3)
- `YangBounds.LemmaK444.lin_mul_lin_eq_iff` (1, 3)
- `YangBounds.LemmaK444.lin_smul` (1, 3)
- `YangBounds.LemmaK444.lin_sub` (1, 3)
- `YangBounds.LemmaK444.m00` (1, 3)
- `YangBounds.LemmaK444.m00_ne_m01` (1, 3)
- `YangBounds.LemmaK444.m00_ne_m11` (1, 3)
- `YangBounds.LemmaK444.m01` (1, 3)
- `YangBounds.LemmaK444.m11` (1, 3)
- `YangBounds.LemmaK444.m11_ne_m01` (1, 3)
- `YangBounds.LemmaK444.polyEq_iff_quadEq` (1, 3)
- `YangBounds.LemmaK444.prop_of_det2` (1, 3)
- `YangBounds.LemmaK444.single_ne_single` (1, 3)

### `lean/YangBounds/LemmaP444.lean` (43)

- `YangBounds.LemmaP444.Dg` (1, 3)
- `YangBounds.LemmaP444.Dg_eq_of_mem` (1, 3)
- `YangBounds.LemmaP444.Dg_ne` (1, 3)
- `YangBounds.LemmaP444.Dof` (1, 3)
- `YangBounds.LemmaP444.Dof_span` (1, 3)
- `YangBounds.LemmaP444.FcL` (1, 3)
- `YangBounds.LemmaP444.FcL_apply` (1, 3)
- `YangBounds.LemmaP444.FcL_single` (1, 3)
- `YangBounds.LemmaP444.Hyp` (1, 3)
- `YangBounds.LemmaP444.Hyp.mk` (1, 3)
- `YangBounds.LemmaP444.Hyp.nonempty` (1, 3)
- `YangBounds.LemmaP444.Hyp.rkL` (1, 3)
- `YangBounds.LemmaP444.Hyp.rk_le` (1, 3)
- `YangBounds.LemmaP444.Hyp.sdim` (1, 3)
- `YangBounds.LemmaP444.Ks` (1, 3)
- `YangBounds.LemmaP444.Ks_le_ker` (1, 3)
- `YangBounds.LemmaP444.Om` (1, 3)
- `YangBounds.LemmaP444.T_infinite` (1, 3)
- `YangBounds.LemmaP444.badLines` (1, 3)
- `YangBounds.LemmaP444.badLines_finite` (1, 3)
- `YangBounds.LemmaP444.comb_eq` (1, 3)
- `YangBounds.LemmaP444.exists_eq_span_of_finrank_one` (1, 3)
- `YangBounds.LemmaP444.exists_gstar` (1, 3)
- `YangBounds.LemmaP444.finite_bad` (1, 3)
- `YangBounds.LemmaP444.finrank_Dg` (1, 3)
- `YangBounds.LemmaP444.finrank_inf_of_ne` (1, 3)
- `YangBounds.LemmaP444.finrank_ker_eq_one` (1, 3)
- `YangBounds.LemmaP444.finrank_of_mem_badLines` (1, 3)
- `YangBounds.LemmaP444.hyp_of_alg` (1, 3)
- `YangBounds.LemmaP444.inf_mem_badLines` (1, 3)
- `YangBounds.LemmaP444.ker_eq_of_mem_Dg` (1, 3)
- `YangBounds.LemmaP444.ker_le_Ks` (1, 3)
- `YangBounds.LemmaP444.lemmaP` (1, 3)
- `YangBounds.LemmaP444.main` (1, 3)
- `YangBounds.LemmaP444.mem_Dof` (1, 3)
- `YangBounds.LemmaP444.ne_zero_of_mem_Om` (1, 3)
- `YangBounds.LemmaP444.nur_unterfallB'` (1, 3)
- `YangBounds.LemmaP444.pencil_bound` (1, 3)
- `YangBounds.LemmaP444.range_Lq_eq` (1, 3)
- `YangBounds.LemmaP444.range_flip` (1, 3)
- `YangBounds.LemmaP444.range_sum_le` (1, 3)
- `YangBounds.LemmaP444.self_mem_Dg` (1, 3)
- `YangBounds.LemmaP444.smul_mem_Om_iff` (1, 3)

### `lean/YangBounds/LemmaZ444.lean` (47)

- `YangBounds.LemmaZ444.Amat` (1, 3)
- `YangBounds.LemmaZ444.Amat_ne_zero` (1, 3)
- `YangBounds.LemmaZ444.Bmat` (1, 3)
- `YangBounds.LemmaZ444.Bmat_ne_zero` (1, 3)
- `YangBounds.LemmaZ444.LemmaKStatement` (1, 3)
- `YangBounds.LemmaZ444.Par` (1, 3)
- `YangBounds.LemmaZ444.QuadGleich` (1, 3)
- `YangBounds.LemmaZ444.Rel` (1, 3)
- `YangBounds.LemmaZ444.Zeile` (1, 3)
- `YangBounds.LemmaZ444.alpha_eq_of_Amat` (1, 3)
- `YangBounds.LemmaZ444.beta_eq_of_Bmat` (1, 3)
- `YangBounds.LemmaZ444.beta_ne_zero_of_length_25` (1, 3)
- `YangBounds.LemmaZ444.bvecs_dot_basisVec` (1, 3)
- `YangBounds.LemmaZ444.genAlg_W_eq_zero_iff` (1, 3)
- `YangBounds.LemmaZ444.genAlg_alpha_basis` (1, 3)
- `YangBounds.LemmaZ444.genAlg_beta_basis` (1, 3)
- `YangBounds.LemmaZ444.genAlg_beta_ne` (1, 3)
- `YangBounds.LemmaZ444.generisch_lin` (1, 3)
- `YangBounds.LemmaZ444.generisch_produkt` (1, 3)
- `YangBounds.LemmaZ444.generisch_quad` (1, 3)
- `YangBounds.LemmaZ444.keine_drei` (1, 3)
- `YangBounds.LemmaZ444.keine_zerlegung_25_of_lemmaK` (1, 3)
- `YangBounds.LemmaZ444.kerW_le` (1, 3)
- `YangBounds.LemmaZ444.kerW_rel` (1, 3)
- `YangBounds.LemmaZ444.kern_abstieg` (1, 3)
- `YangBounds.LemmaZ444.lemmaKStatement_gilt` (1, 3)
- `YangBounds.LemmaZ444.lemmaZ_bruecke` (1, 3)
- `YangBounds.LemmaZ444.lemmaZ_bruecke_11` (1, 3)
- `YangBounds.LemmaZ444.lemmaZ_generisch` (1, 3)
- `YangBounds.LemmaZ444.mergeAlg` (1, 3)
- `YangBounds.LemmaZ444.ne_zero_left_of_det` (1, 3)
- `YangBounds.LemmaZ444.nicht_proportional` (1, 3)
- `YangBounds.LemmaZ444.paar_struktur` (1, 3)
- `YangBounds.LemmaZ444.par_symm` (1, 3)
- `YangBounds.LemmaZ444.par_trans` (1, 3)
- `YangBounds.LemmaZ444.pi_single_eq_basisVec` (1, 3)
- `YangBounds.LemmaZ444.prop_abstieg` (1, 3)
- `YangBounds.LemmaZ444.quadGleich_of_rel` (1, 3)
- `YangBounds.LemmaZ444.rank_four_two_four_ge_26_of_lemmaK` (1, 3)
- `YangBounds.LemmaZ444.rank_four_two_four_ge_26_of_transponiertEng` (1, 3)
- `YangBounds.LemmaZ444.rel_refl` (1, 3)
- `YangBounds.LemmaZ444.rel_symm` (1, 3)
- `YangBounds.LemmaZ444.rel_trans` (1, 3)
- `YangBounds.LemmaZ444.smul_vecMulVec` (1, 3)
- `YangBounds.LemmaZ444.vielePunkte_mono` (1, 3)
- `YangBounds.LemmaZ444.viele_klassen` (1, 3)
- `YangBounds.LemmaZ444.zeile_par` (1, 3)

### `lean/YangBounds/N4Barrier.lean` (25)

- `YangBounds.N4.IsFamily` (1, 3, 5)
- `YangBounds.N4.bmap_family` (1, 3, 5)
- `YangBounds.N4.commonKer` (1, 3, 5)
- `YangBounds.N4.exists_dual_one_zero` (1, 2, 3, 5)
- `YangBounds.N4.exists_isFamily` (1, 3, 5)
- `YangBounds.N4.exists_pair_of_two_le_finrank` (1, 2, 3, 5)
- `YangBounds.N4.finrank_prodSpan_ge_of_pair` (1, 3, 5)
- `YangBounds.N4.finrank_sup_ranges_ge` (1, 3, 5)
- `YangBounds.N4.isFamily_injective` (1, 3, 5)
- `YangBounds.N4.isFamily_mu` (1, 3, 5)
- `YangBounds.N4.kernel_bound` (1, 3, 5)
- `YangBounds.N4.map_bmap_le_prodSpan` (1, 3, 5)
- `YangBounds.N4.map_sup_ranges_le_prodSpan` (1, 3, 5)
- `YangBounds.N4.mem_commonKer` (1, 3, 5)
- `YangBounds.N4.multi_kernel_bound` (1, 3, 5)
- `YangBounds.N4.n4_kernel_bound` (1, 3)
- `YangBounds.N4.n4_multi_kernel_bound` (1, 3)
- `YangBounds.N4.prodSpan` (1, 3, 5)
- `YangBounds.N4.prodSpan_le_coordZero` (1, 3, 5)
- `YangBounds.N4.prodSpan_le_range_bmap` (1, 3, 5)
- `YangBounds.N4.prodSpan_mono` (1, 3, 5)
- `YangBounds.N4.proportional_of_polar` (1, 2, 3, 5)
- `YangBounds.N4.psiU` (1, 3, 5)
- `YangBounds.N4.psiU_mem_prodSpan` (1, 3, 5)
- `YangBounds.N4.two_kernel_barrier` (1, 3, 5)

### `lean/YangBounds/N4Basis.lean` (25)

- `YangBounds.N4.commonKer_eq_iInf_starMap` (1, 3, 5)
- `YangBounds.N4.exists_completion` (1, 2, 3, 5)
- `YangBounds.N4.finrank_range_skewExt_mixF_eq` (1, 2, 3, 5)
- `YangBounds.N4.finrank_skewExt_starFamily` (1, 3, 5)
- `YangBounds.N4.finrank_starMap` (1, 3, 5)
- `YangBounds.N4.iInf_ker_le_iInf_ker_mixF` (1, 2, 3, 5)
- `YangBounds.N4.iInf_ker_mixF_eq` (1, 2, 3, 5)
- `YangBounds.N4.iInf_ker_starFamily` (1, 3, 5)
- `YangBounds.N4.ineq1_starFamily` (1, 3, 5)
- `YangBounds.N4.isGreatest_starRank_iff` (1, 3, 5)
- `YangBounds.N4.linearIndependent_cons_iff` (1, 2, 3, 5)
- `YangBounds.N4.n4_h_le_l_add_three` (1, 3, 5)
- `YangBounds.N4.range_skewExt_l13` (1, 2, 3, 5)
- `YangBounds.N4.range_sumMap_mixF_eq` (1, 2, 3, 5)
- `YangBounds.N4.range_sumMap_starFamily` (1, 3, 5)
- `YangBounds.N4.starFamily_eq_mixF` (1, 3, 5)
- `YangBounds.N4.starMap` (1, 3, 5)
- `YangBounds.N4.starMap_add` (1, 3, 5)
- `YangBounds.N4.starMap_apply` (1, 3, 5)
- `YangBounds.N4.starMap_eq_sum` (1, 3, 5)
- `YangBounds.N4.starMap_single_succ` (1, 3, 5)
- `YangBounds.N4.starMap_single_zero` (1, 3, 5)
- `YangBounds.N4.starMap_smul` (1, 3, 5)
- `YangBounds.N4.sumMap_l13` (1, 2, 3, 5)
- `YangBounds.N4.tailMat` (1, 2, 3, 5)

### `lean/YangBounds/N4Branch.lean` (36)

- `YangBounds.N4.common_line` (1, 3)
- `YangBounds.N4.coupling_bound_disjoint` (1, 3)
- `YangBounds.N4.disjoint_of_qRank_eq` (1, 3, 5)
- `YangBounds.N4.disjoint_of_qRank_eq_two_mul` (1, 3, 5)
- `YangBounds.N4.fX_add` (1, 3)
- `YangBounds.N4.fX_smul` (1, 3)
- `YangBounds.N4.finrank_prod_submodule` (1, 3)
- `YangBounds.N4.finrank_range_quotF_le_tRank` (1, 3, 5)
- `YangBounds.N4.iSup_range_le_mSpace` (1, 3, 5)
- `YangBounds.N4.ker_le_mSpace` (1, 3)
- `YangBounds.N4.ker_quotF_eq_mSpace` (1, 3, 5)
- `YangBounds.N4.ker_quotF_eq_mSpace_of_qRank_eq_two_mul` (1, 3, 5)
- `YangBounds.N4.linearIndependent_shear` (1, 3)
- `YangBounds.N4.linearIndependent_swap` (1, 3)
- `YangBounds.N4.mSpace_eq_inf` (1, 3)
- `YangBounds.N4.map_mSpace_le_range` (1, 3, 5)
- `YangBounds.N4.n4_common_line` (1, 3)
- `YangBounds.N4.n4_coupling_bound` (1, 3)
- `YangBounds.N4.n4_coupling_bound_disjoint` (1, 3)
- `YangBounds.N4.n4_delta_le_one_U` (1, 3)
- `YangBounds.N4.n4_disjoint` (1, 3, 5)
- `YangBounds.N4.n4_hCAB` (1, 3)
- `YangBounds.N4.n4_hCB` (1, 3)
- `YangBounds.N4.n4_hZ` (1, 3)
- `YangBounds.N4.n4_inv` (1, 3)
- `YangBounds.N4.n4_inv_aux` (1, 3)
- `YangBounds.N4.n4_sCore_eq` (1, 3, 5)
- `YangBounds.N4.n4_star_invariance` (1, 3)
- `YangBounds.N4.qRank_add_finrank_inf` (1, 3, 5)
- `YangBounds.N4.quotF_apply` (1, 3, 5)
- `YangBounds.N4.quotF_coupling` (1, 3)
- `YangBounds.N4.quotF_eq_zero_iff` (1, 3, 5)
- `YangBounds.N4.sCore_le_two_mul_finrank_ker` (1, 3, 5)
- `YangBounds.N4.star_invariance` (1, 3)
- `YangBounds.N4.star_line_inv` (1, 3)
- `YangBounds.N4.tRank_le` (1, 3)

### `lean/YangBounds/N4Coupling.lean` (27)

- `YangBounds.N4.Gmap` (1, 3, 5)
- `YangBounds.N4.Gmap_add` (1, 3, 5)
- `YangBounds.N4.Gmap_apply` (1, 3, 5)
- `YangBounds.N4.Gmap_single_zero` (1, 3, 5)
- `YangBounds.N4.Gmap_smul` (1, 3, 5)
- `YangBounds.N4.Ustar` (1, 3, 5)
- `YangBounds.N4.Ystar` (1, 3)
- `YangBounds.N4.bmap_retMap` (1, 3, 5)
- `YangBounds.N4.commonKer_le_Ystar` (1, 3)
- `YangBounds.N4.coupling` (1, 3, 5)
- `YangBounds.N4.fX_Gmap` (1, 3, 5)
- `YangBounds.N4.finrank_Ustar` (1, 3)
- `YangBounds.N4.iSup_range_Gmap_completion` (1, 3, 5)
- `YangBounds.N4.map_bmap_Ystar` (1, 3)
- `YangBounds.N4.map_mkQ_Ystar` (1, 3)
- `YangBounds.N4.n4_P5` (1, 3)
- `YangBounds.N4.psiLin` (1, 3, 5)
- `YangBounds.N4.psiU_add_left` (1, 3, 5)
- `YangBounds.N4.psiU_mem_range_bmap` (1, 3, 5)
- `YangBounds.N4.psiU_single_zero` (1, 3, 5)
- `YangBounds.N4.psiU_smul_left` (1, 3, 5)
- `YangBounds.N4.range_le_mSpace_of_disjoint` (1, 3, 5)
- `YangBounds.N4.retMap` (1, 3, 5)
- `YangBounds.N4.retMap_add` (1, 3, 5)
- `YangBounds.N4.retMap_eq_iff` (1, 3, 5)
- `YangBounds.N4.retMap_single_zero` (1, 3, 5)
- `YangBounds.N4.retMap_smul` (1, 3, 5)

### `lean/YangBounds/N4Defect.lean` (22)

- `YangBounds.N4.comap_le_ker_quotF` (1, 3)
- `YangBounds.N4.defect_balance` (1, 3)
- `YangBounds.N4.defect_bound` (1, 3)
- `YangBounds.N4.defect_eq_zero` (1, 3)
- `YangBounds.N4.defect_single` (1, 3)
- `YangBounds.N4.exists_maxRank_completion` (1, 3, 5)
- `YangBounds.N4.fX_sum` (1, 3, 5)
- `YangBounds.N4.finrank_comap_of_le_range` (1, 2, 3)
- `YangBounds.N4.iSup_fin_two` (1, 2, 3, 5)
- `YangBounds.N4.infinite_GField` (1, 3, 5)
- `YangBounds.N4.ker_quotF_eq` (1, 3)
- `YangBounds.N4.mp_hCB` (1, 2, 3)
- `YangBounds.N4.mp_hZ` (1, 2, 3)
- `YangBounds.N4.n4_delta_le_one` (1, 3)
- `YangBounds.N4.n4_pencil_bound` (1, 3)
- `YangBounds.N4.pencil_bound` (1, 3)
- `YangBounds.N4.pencil_eq_zero` (1, 3)
- `YangBounds.N4.range_fX` (1, 3, 5)
- `YangBounds.N4.range_sumMap_two` (1, 2, 3, 5)
- `YangBounds.N4.rkComb_fXFamily_le` (1, 3)
- `YangBounds.N4.rkComb_starFamily_le` (1, 3)
- `YangBounds.N4.starMap_sum` (1, 3, 5)

### `lean/YangBounds/N4Large.lean` (9)

- `YangBounds.N4.n4_bound_algorithm` (1, 3)
- `YangBounds.N4.n4_bound_of_alpha_ne_zero` (1, 3)
- `YangBounds.N4.n4_delta_one_false` (1, 3)
- `YangBounds.N4.n4_delta_zero_false` (1, 3)
- `YangBounds.N4.n4_h_le_l_add_three_U` (1, 3)
- `YangBounds.N4.n4_no_decomposition` (1, 3)
- `YangBounds.N4.n4_rank_Gmap_le` (1, 3)
- `YangBounds.N4.n4_rank_ge` (1, 3)
- `YangBounds.N4.tail_ne_zero_of_rank_pos` (1, 3)

### `lean/YangBounds/N4Pencil.lean` (12)

- `YangBounds.N4.finite_finrank_range_lt` (1, 2, 3)
- `YangBounds.N4.finite_not_injective_add_smul` (1, 2, 3)
- `YangBounds.N4.mp_CAB` (1, 2, 3)
- `YangBounds.N4.mp_CB` (1, 2, 3)
- `YangBounds.N4.mp_Z` (1, 2, 3)
- `YangBounds.N4.mp_mix` (1, 2, 3)
- `YangBounds.N4.mp_single` (1, 2, 3)
- `YangBounds.N4.pencil_apply_sum` (1, 2, 3)
- `YangBounds.N4.pencil_chain` (1, 2, 3)
- `YangBounds.N4.pencil_of_max` (1, 2, 3)
- `YangBounds.N4.sum_single_add_single_smul` (1, 2, 3)
- `YangBounds.N4.sum_single_smul` (1, 2, 3)

### `lean/YangBounds/N4Quadric.lean` (9)

- `YangBounds.N4.QuadPolar` (1, 3, 5)
- `YangBounds.N4.dual_eq_dotProduct` (1, 3, 5)
- `YangBounds.N4.fvec` (1, 3, 5)
- `YangBounds.N4.polar_zero` (1, 3, 5)
- `YangBounds.N4.quadPolar_genAlgR` (1, 3, 5)
- `YangBounds.N4.quad_vanish` (1, 3, 5)
- `YangBounds.N4.quadric_injective` (1, 3, 5)
- `YangBounds.N4.span_active_eq_top` (1, 3, 5)
- `YangBounds.N4.vecMul_outer` (1, 3, 5)

### `lean/YangBounds/N4Quotient.lean` (37)

- `YangBounds.N4.commonKer_le_kerD_starFamily` (1, 3, 5)
- `YangBounds.N4.commonKer_le_ker_starMap` (1, 3, 5)
- `YangBounds.N4.fX` (1, 3, 5)
- `YangBounds.N4.fX_mk` (1, 3, 5)
- `YangBounds.N4.finrank_ker_le` (1, 2, 3, 5)
- `YangBounds.N4.finrank_ker_qF` (1, 3, 5)
- `YangBounds.N4.finrank_quot_add` (1, 2, 3, 5)
- `YangBounds.N4.finrank_range_skewExt_two` (1, 2, 3, 5)
- `YangBounds.N4.finrank_range_sumMap_eq` (1, 2, 3, 5)
- `YangBounds.N4.kerD` (1, 2, 3, 5)
- `YangBounds.N4.kerD_le` (1, 2, 3, 5)
- `YangBounds.N4.kerD_qF` (1, 2, 3, 5)
- `YangBounds.N4.kerD_starFamily` (1, 3, 5)
- `YangBounds.N4.ker_qF` (1, 2, 3, 5)
- `YangBounds.N4.ker_stackMap` (1, 2, 3, 5)
- `YangBounds.N4.mSpace` (1, 2, 3, 5)
- `YangBounds.N4.map_range_sumMap` (1, 2, 3, 5)
- `YangBounds.N4.mem_kerD` (1, 2, 3, 5)
- `YangBounds.N4.n4_count` (1, 3, 5)
- `YangBounds.N4.n4_quotient_ranks` (1, 3, 5)
- `YangBounds.N4.n4_star` (1, 3, 5)
- `YangBounds.N4.qF` (1, 2, 3, 5)
- `YangBounds.N4.qF_comp_mkQ` (1, 2, 3, 5)
- `YangBounds.N4.qF_mk` (1, 2, 3, 5)
- `YangBounds.N4.qRank` (1, 2, 3, 5)
- `YangBounds.N4.qRank_le_two_mul_tRank` (1, 3, 5)
- `YangBounds.N4.range_comp_mkQ` (1, 2, 3, 5)
- `YangBounds.N4.range_qF` (1, 2, 3, 5)
- `YangBounds.N4.range_skewExt_qF` (1, 2, 3, 5)
- `YangBounds.N4.range_sumMap_qF` (1, 2, 3, 5)
- `YangBounds.N4.range_zero_le_range_sumMap` (1, 2, 3, 5)
- `YangBounds.N4.sCore_qF` (1, 2, 3, 5)
- `YangBounds.N4.stackMap` (1, 2, 3, 5)
- `YangBounds.N4.star_bound` (1, 2, 3, 5)
- `YangBounds.N4.star_bound_doubled` (1, 2, 3, 5)
- `YangBounds.N4.tRank` (1, 2, 3, 5)
- `YangBounds.N4.tRank_add_finrank_mSpace` (1, 2, 3, 5)

### `lean/YangBounds/N4Relation.lean` (13)

- `YangBounds.N4.comap_le_mSpace_of_sCore_eq_one` (1, 2, 3)
- `YangBounds.N4.coupling_bound` (1, 2, 3)
- `YangBounds.N4.coupling_bound_star` (1, 2, 3)
- `YangBounds.N4.delta_one_false` (1, 2, 3)
- `YangBounds.N4.exists_smul_rank_ge` (1, 2, 3)
- `YangBounds.N4.finrank_ker_le_sSpace` (1, 2, 3)
- `YangBounds.N4.map_mSpace_le` (1, 2, 3)
- `YangBounds.N4.mkQ_comb` (1, 2, 3)
- `YangBounds.N4.range_G_zero_le_mSpace` (1, 2, 3, 5)
- `YangBounds.N4.rank_G_zero_bound` (1, 3)
- `YangBounds.N4.sSpace` (1, 2, 3)
- `YangBounds.N4.sSpace_eq` (1, 2, 3)
- `YangBounds.N4.sum_three_smul` (1, 2, 3)

### `lean/YangBounds/N4Short.lean` (29)

- `YangBounds.N4.Gmap_sum` (1, 3)
- `YangBounds.N4.Gmap_zero` (1, 3)
- `YangBounds.N4.Hmap` (1, 3)
- `YangBounds.N4.Hmap_apply` (1, 3)
- `YangBounds.N4.aform_single` (1, 3, 5)
- `YangBounds.N4.card_pairs_three` (1, 3, 5)
- `YangBounds.N4.exists_Gmap_completion` (1, 3)
- `YangBounds.N4.exists_coeffs_completion` (1, 3, 5)
- `YangBounds.N4.exists_fX_completion` (1, 3, 5)
- `YangBounds.N4.fX_Gmap_mem` (1, 3, 5)
- `YangBounds.N4.fX_single_zero` (1, 3, 5)
- `YangBounds.N4.hk_bound` (1, 3)
- `YangBounds.N4.iInf_ker_Gmap_completion` (1, 3)
- `YangBounds.N4.iSup_map_fX_completion` (1, 3, 5)
- `YangBounds.N4.innerKer` (1, 3)
- `YangBounds.N4.n4_hk` (1, 3)
- `YangBounds.N4.n4_hk_small` (1, 3)
- `YangBounds.N4.n4_innerKer_eq_bot` (1, 3)
- `YangBounds.N4.n4_quad_min` (1, 3, 5)
- `YangBounds.N4.quad_linearIndependent` (1, 3, 5)
- `YangBounds.N4.quad_min` (1, 3, 5)
- `YangBounds.N4.quad_short` (1, 3)
- `YangBounds.N4.range_skewExt_eq_Hmap` (1, 3)
- `YangBounds.N4.range_skewLin` (1, 3)
- `YangBounds.N4.retMap_mem_of_innerKer` (1, 3)
- `YangBounds.N4.skewExt_skewLin` (1, 3)
- `YangBounds.N4.skewLin` (1, 3)
- `YangBounds.N4.skewOf` (1, 3)
- `YangBounds.N4.skewOf_mem` (1, 3)

### `lean/YangBounds/N4Small.lean` (6)

- `YangBounds.N4.n4_rank_ge_six` (1, 3)
- `YangBounds.N4.n4_rank_ge_small` (1, 3)
- `YangBounds.N4.n4_rank_small` (1, 3)
- `YangBounds.N4.n4_small_arith` (1, 3)
- `YangBounds.N4.n4_small_core` (1, 3)
- `YangBounds.N4.n4_small_gen` (1, 3)

### `lean/YangBounds/PlusOneBarrier.lean` (30)

- `YangBounds.PlusOne.IsFamily` (2, 3)
- `YangBounds.PlusOne.aform_single` (2, 3)
- `YangBounds.PlusOne.bmap_family` (2, 3)
- `YangBounds.PlusOne.emb_ne_zero` (2, 3)
- `YangBounds.PlusOne.exists_family` (2, 3)
- `YangBounds.PlusOne.exists_isFamily` (2, 3)
- `YangBounds.PlusOne.family_injective` (2, 3)
- `YangBounds.PlusOne.family_zero` (2, 3)
- `YangBounds.PlusOne.finrank_U` (2, 3, 4)
- `YangBounds.PlusOne.finrank_prodSpan_ge_of_pair` (2, 3)
- `YangBounds.PlusOne.finrank_sup_ranges_ge` (2, 3)
- `YangBounds.PlusOne.finrank_ySub_ge` (2, 3)
- `YangBounds.PlusOne.isFamily_injective` (2, 3)
- `YangBounds.PlusOne.isFamily_mu` (2, 3)
- `YangBounds.PlusOne.kernel_bound` (2, 3)
- `YangBounds.PlusOne.map_bmap_le_prodSpan` (2, 3)
- `YangBounds.PlusOne.map_sup_ranges_le_prodSpan` (2, 3)
- `YangBounds.PlusOne.mem_commonKer` (2, 3, 4)
- `YangBounds.PlusOne.mem_ySub` (2, 3)
- `YangBounds.PlusOne.multi_kernel_bound` (2, 3)
- `YangBounds.PlusOne.prodSpan` (2, 3)
- `YangBounds.PlusOne.prodSpan_le_coordZero` (2, 3)
- `YangBounds.PlusOne.prodSpan_le_range_bmap` (2, 3)
- `YangBounds.PlusOne.prodSpan_mono` (2, 3)
- `YangBounds.PlusOne.psiU` (2, 3)
- `YangBounds.PlusOne.psiU_mem_prodSpan` (2, 3)
- `YangBounds.PlusOne.psi_nonsing` (2, 3)
- `YangBounds.PlusOne.two_kernel_barrier` (2, 3)
- `YangBounds.PlusOne.ySub` (2, 3)
- `YangBounds.PlusOne.φ_apply_apply` (2, 3)

### `lean/YangBounds/PlusOneBasis.lean` (11)

- `YangBounds.PlusOne.commonKer_eq_iInf_starMap` (2, 3)
- `YangBounds.PlusOne.finrank_skewExt_starFamily` (2, 3)
- `YangBounds.PlusOne.finrank_starMap` (2, 3)
- `YangBounds.PlusOne.iInf_ker_starFamily` (2, 3)
- `YangBounds.PlusOne.isGreatest_starRank_iff` (2, 3)
- `YangBounds.PlusOne.range_sumMap_starFamily` (2, 3)
- `YangBounds.PlusOne.starFamily_eq_mixF` (2, 3)
- `YangBounds.PlusOne.starMap` (2, 3)
- `YangBounds.PlusOne.starMap_apply` (2, 3)
- `YangBounds.PlusOne.starMap_eq_sum` (2, 3)
- `YangBounds.PlusOne.starMap_single_succ` (2, 3)

### `lean/YangBounds/PlusOneBudget.lean` (11)

- `YangBounds.PlusOne.Fmap` (2, 3, 4)
- `YangBounds.PlusOne.finrank_fun_sub` (2, 3, 4)
- `YangBounds.PlusOne.finrank_map_le_of_le` (2, 3, 4)
- `YangBounds.PlusOne.finrank_mul_le_of_le` (2, 3, 4)
- `YangBounds.PlusOne.lam` (2, 3, 4)
- `YangBounds.PlusOne.lam_apply` (2, 3, 4)
- `YangBounds.PlusOne.lam_single` (2, 3, 4)
- `YangBounds.PlusOne.le_mul_of_q0` (2, 3, 4)
- `YangBounds.PlusOne.mulP_budget` (2, 3, 4)
- `YangBounds.PlusOne.mul_budget` (2, 3, 4)
- `YangBounds.PlusOne.range_lam` (2, 3, 4)

### `lean/YangBounds/PlusOneDual.lean` (46)

- `YangBounds.PlusOne.AJ_le_ker` (2, 3, 4)
- `YangBounds.PlusOne.Asp` (2, 3, 4)
- `YangBounds.PlusOne.Dv` (2, 3, 4)
- `YangBounds.PlusOne.Dv_le_Gsp` (2, 3, 4)
- `YangBounds.PlusOne.Fmap_eq` (2, 3, 4)
- `YangBounds.PlusOne.Gsp` (2, 3, 4)
- `YangBounds.PlusOne.Gsp_le_orth_ker` (2, 3, 4)
- `YangBounds.PlusOne.Hq_eq` (2, 3, 4)
- `YangBounds.PlusOne.Mmap` (2, 3, 4)
- `YangBounds.PlusOne.Rsp` (2, 3, 4)
- `YangBounds.PlusOne.W_cvec` (2, 3, 4)
- `YangBounds.PlusOne.Wdual` (2, 3, 4)
- `YangBounds.PlusOne.WdualL` (2, 3, 4)
- `YangBounds.PlusOne.WdualL_injective` (2, 3, 4)
- `YangBounds.PlusOne.cvec` (2, 3, 4)
- `YangBounds.PlusOne.dotDual` (2, 3, 4)
- `YangBounds.PlusOne.dotDual_bijective` (2, 3, 4)
- `YangBounds.PlusOne.dual_budget` (2, 3)
- `YangBounds.PlusOne.dual_budget_num` (2, 3)
- `YangBounds.PlusOne.dual_inclusion` (2, 3, 4)
- `YangBounds.PlusOne.dual_rest_nonneg` (2, 3, 4)
- `YangBounds.PlusOne.finrank_Rsp` (2, 3, 4)
- `YangBounds.PlusOne.finrank_ker_W` (2, 3, 4)
- `YangBounds.PlusOne.finrank_orth` (2, 3, 4)
- `YangBounds.PlusOne.frob` (2, 3, 4)
- `YangBounds.PlusOne.frob_W` (2, 3, 4)
- `YangBounds.PlusOne.frob_add_left` (2, 3, 4)
- `YangBounds.PlusOne.frob_add_right` (2, 3, 4)
- `YangBounds.PlusOne.frob_eq_zero_of_forall` (2, 3, 4)
- `YangBounds.PlusOne.frob_smul_left` (2, 3, 4)
- `YangBounds.PlusOne.frob_smul_right` (2, 3, 4)
- `YangBounds.PlusOne.frob_unit` (2, 3, 4)
- `YangBounds.PlusOne.kappa_mem_ker` (2, 3, 4)
- `YangBounds.PlusOne.master_inequality` (2, 3)
- `YangBounds.PlusOne.mul_budget_alg` (2, 3, 4)
- `YangBounds.PlusOne.mul_budget_num` (4)
- `YangBounds.PlusOne.mul_dotProduct_comm` (2, 3, 4)
- `YangBounds.PlusOne.orth` (2, 3, 4)
- `YangBounds.PlusOne.qv` (2, 3, 4)
- `YangBounds.PlusOne.qv_mul_cvec_mem` (2, 3, 4)
- `YangBounds.PlusOne.qv_mul_φ0` (2, 3, 4)
- `YangBounds.PlusOne.qv_zero` (2, 3, 4)
- `YangBounds.PlusOne.range_Mmap` (2, 3, 4)
- `YangBounds.PlusOne.range_WdualL` (2, 3, 4)
- `YangBounds.PlusOne.rowMap` (2, 3, 4)
- `YangBounds.PlusOne.rowMap_apply` (2, 3)

### `lean/YangBounds/PlusOneEnd.lean` (8)

- `YangBounds.PlusOne.bound_algorithm` (2, 3)
- `YangBounds.PlusOne.entryForm_zero_ne_zero` (2, 3, 4)
- `YangBounds.PlusOne.pad` (2, 3, 4)
- `YangBounds.PlusOne.padOne` (2, 3, 4)
- `YangBounds.PlusOne.padOne_alpha_ne_zero` (2, 3, 4)
- `YangBounds.PlusOne.pad_alpha_ne_zero` (2, 3, 4)
- `YangBounds.PlusOne.plus_one_rank_ge` (2, 3)
- `YangBounds.PlusOne.stapleton_rank_ge` (2, 3)

### `lean/YangBounds/PlusOneExclusion.lean` (8)

- `YangBounds.PlusOne.arith_general` (2, 3)
- `YangBounds.PlusOne.commonKer_ge_of_sDim_eq_zero` (2, 3)
- `YangBounds.PlusOne.gen_general_exclusion` (2, 3)
- `YangBounds.PlusOne.general_exclusion` (2, 3)
- `YangBounds.PlusOne.kerG_le_commonKer` (2, 3)
- `YangBounds.PlusOne.rkComb_le_rkL` (2, 3)
- `YangBounds.PlusOne.star_budget` (2, 3)
- `YangBounds.PlusOne.two_le_of_ne` (2, 3)

### `lean/YangBounds/PlusOneFrame.lean` (36)

- `YangBounds.PlusOne.Fq` (2, 3, 4)
- `YangBounds.PlusOne.G1` (2, 3, 4)
- `YangBounds.PlusOne.G2` (2, 3, 4)
- `YangBounds.PlusOne.G3` (2, 3, 4)
- `YangBounds.PlusOne.G5` (2, 3, 4)
- `YangBounds.PlusOne.Hq` (2, 3, 4)
- `YangBounds.PlusOne.J` (2, 3, 4)
- `YangBounds.PlusOne.Lq` (2, 3, 4)
- `YangBounds.PlusOne.SN1` (2, 3, 4)
- `YangBounds.PlusOne.SN2` (2, 3)
- `YangBounds.PlusOne.W` (2, 3, 4)
- `YangBounds.PlusOne.W_mul` (2, 3, 4)
- `YangBounds.PlusOne.avec` (2, 3, 4)
- `YangBounds.PlusOne.bvec` (2, 3, 4)
- `YangBounds.PlusOne.commonKer` (2, 3, 4)
- `YangBounds.PlusOne.eA` (2, 3, 4)
- `YangBounds.PlusOne.eA_mul_emb` (2, 3, 4)
- `YangBounds.PlusOne.emb` (2, 3, 4)
- `YangBounds.PlusOne.emb_apply_succ` (2, 3, 4)
- `YangBounds.PlusOne.emb_apply_zero` (2, 3, 4)
- `YangBounds.PlusOne.emb_injective` (2, 3, 4)
- `YangBounds.PlusOne.finrank_J` (2, 3, 4)
- `YangBounds.PlusOne.fv` (2, 3, 4)
- `YangBounds.PlusOne.fv_apply` (2, 3, 4)
- `YangBounds.PlusOne.lemma14` (2, 3)
- `YangBounds.PlusOne.lemma8` (2, 3)
- `YangBounds.PlusOne.prodMap` (2, 3, 4)
- `YangBounds.PlusOne.top` (2, 3, 4)
- `YangBounds.PlusOne.top_apply_zero` (2, 3, 4)
- `YangBounds.PlusOne.π` (2, 3, 4)
- `YangBounds.PlusOne.π_eq_zero_iff` (2, 3, 4)
- `YangBounds.PlusOne.π_φ0` (2, 3, 4)
- `YangBounds.PlusOne.φ` (2, 3, 4)
- `YangBounds.PlusOne.φ0_injective` (2, 3, 4)
- `YangBounds.PlusOne.φ_apply` (2, 3, 4)
- `YangBounds.PlusOne.φ_mem_ker` (2, 3, 4)

### `lean/YangBounds/PlusOneGeneric.lean` (42)

- `YangBounds.PlusOne.Dg` (2, 3, 4)
- `YangBounds.PlusOne.Dg_algebraMap` (2, 3, 4)
- `YangBounds.PlusOne.Dg_xg` (2, 3, 4)
- `YangBounds.PlusOne.GField` (2, 3, 4)
- `YangBounds.PlusOne.GPoly` (2, 3, 4)
- `YangBounds.PlusOne.Sg` (2, 3, 4)
- `YangBounds.PlusOne.Tg` (2, 3, 4)
- `YangBounds.PlusOne.algebraMap_C` (2, 3, 4)
- `YangBounds.PlusOne.algebraMap_ne_zero_of_eval` (2, 3, 4)
- `YangBounds.PlusOne.baseChange_alpha` (2, 3, 4)
- `YangBounds.PlusOne.baseChange_alpha_unit` (2, 3, 4)
- `YangBounds.PlusOne.baseChange_beta_unit` (2, 3, 4)
- `YangBounds.PlusOne.det_Sg_ne_zero` (2, 3, 4)
- `YangBounds.PlusOne.det_Tg_ne_zero` (2, 3, 4)
- `YangBounds.PlusOne.eq_zero_of_rows` (2, 3, 4)
- `YangBounds.PlusOne.evL` (2, 3, 4)
- `YangBounds.PlusOne.evL_polyForm` (2, 3, 4)
- `YangBounds.PlusOne.evL_xg` (2, 3, 4)
- `YangBounds.PlusOne.eval_polyForm` (2, 3, 4)
- `YangBounds.PlusOne.fst_φ0` (2, 3, 4)
- `YangBounds.PlusOne.fst_ψ` (2, 3, 4)
- `YangBounds.PlusOne.genAlg` (2, 3, 4)
- `YangBounds.PlusOne.genAlg_aform` (2, 3, 4)
- `YangBounds.PlusOne.genAlg_beta` (2, 3, 4)
- `YangBounds.PlusOne.genInj` (2, 3)
- `YangBounds.PlusOne.genSN1` (2, 3, 4)
- `YangBounds.PlusOne.genSN2` (2, 3)
- `YangBounds.PlusOne.isDeriv_Dg` (2, 3, 4)
- `YangBounds.PlusOne.isUnit_det_Sg` (2, 3, 4)
- `YangBounds.PlusOne.isUnit_det_Tg` (2, 3, 4)
- `YangBounds.PlusOne.polyForm` (2, 3, 4)
- `YangBounds.PlusOne.poly_eq_zero_of_algebraMap` (2, 3, 4)
- `YangBounds.PlusOne.prow` (2, 3, 4)
- `YangBounds.PlusOne.prow_vecMul_inv` (2, 3)
- `YangBounds.PlusOne.quadPolar_genAlg` (2, 3)
- `YangBounds.PlusOne.unitMatrix_mapG` (2, 3, 4)
- `YangBounds.PlusOne.xg` (2, 3, 4)
- `YangBounds.PlusOne.xg_ne_zero` (2, 3, 4)
- `YangBounds.PlusOne.φ0` (2, 3, 4)
- `YangBounds.PlusOne.φ0_units` (2, 3, 4)
- `YangBounds.PlusOne.ψ` (2, 3, 4)
- `YangBounds.PlusOne.ψ_algebraMap` (2, 3, 4)

### `lean/YangBounds/PlusOneLast.lean` (34)

- `YangBounds.PlusOne.Gmap` (2, 3)
- `YangBounds.PlusOne.Gmap_add` (2, 3)
- `YangBounds.PlusOne.Gmap_apply` (2, 3)
- `YangBounds.PlusOne.Gmap_single_zero` (2, 3)
- `YangBounds.PlusOne.Gmap_smul` (2, 3)
- `YangBounds.PlusOne.bmap_retMap` (2, 3)
- `YangBounds.PlusOne.commonKer_le_kerD_starFamily` (2, 3)
- `YangBounds.PlusOne.commonKer_le_ker_starMap` (2, 3)
- `YangBounds.PlusOne.coupling` (2, 3)
- `YangBounds.PlusOne.exists_maxRank_completion` (2, 3)
- `YangBounds.PlusOne.fX` (2, 3)
- `YangBounds.PlusOne.fX_mk` (2, 3)
- `YangBounds.PlusOne.fX_sum` (2, 3)
- `YangBounds.PlusOne.fourteen` (2, 3)
- `YangBounds.PlusOne.gen_exclusion` (2, 3)
- `YangBounds.PlusOne.gen_last_exclusion` (2, 3)
- `YangBounds.PlusOne.iSup_range_Gmap_eq_top` (2, 3)
- `YangBounds.PlusOne.infinite_GField` (2, 3, 4)
- `YangBounds.PlusOne.last_exclusion` (2, 3)
- `YangBounds.PlusOne.psiLin` (2, 3)
- `YangBounds.PlusOne.psiU_add_left` (2, 3)
- `YangBounds.PlusOne.psiU_mem_range_bmap` (2, 3)
- `YangBounds.PlusOne.psiU_single_zero` (2, 3)
- `YangBounds.PlusOne.psiU_smul_left` (2, 3)
- `YangBounds.PlusOne.quotient_ranks` (2, 3)
- `YangBounds.PlusOne.range_fX` (2, 3)
- `YangBounds.PlusOne.retMap` (2, 3)
- `YangBounds.PlusOne.retMap_add` (2, 3)
- `YangBounds.PlusOne.retMap_eq_iff` (2, 3)
- `YangBounds.PlusOne.retMap_eq_of_isFamily` (2, 3)
- `YangBounds.PlusOne.retMap_single_zero` (2, 3)
- `YangBounds.PlusOne.retMap_smul` (2, 3)
- `YangBounds.PlusOne.rkComb_fXFamily_le` (2, 3)
- `YangBounds.PlusOne.starMap_sum` (2, 3)

### `lean/YangBounds/PlusOneNormal.lean` (8)

- `YangBounds.PlusOne.Var` (2, 3, 4)
- `YangBounds.PlusOne.exists_vecMul_ne_zero'` (2, 3)
- `YangBounds.PlusOne.linearForm_outer_eq_sum'` (2, 3)
- `YangBounds.PlusOne.lmap` (2, 3)
- `YangBounds.PlusOne.lmap_apply` (2, 3)
- `YangBounds.PlusOne.lmap_injective` (2, 3)
- `YangBounds.PlusOne.matS` (2, 3, 4)
- `YangBounds.PlusOne.matT` (2, 3, 4)

### `lean/YangBounds/PlusOneQuadric.lean` (16)

- `YangBounds.PlusOne.QuadPolar` (2, 3)
- `YangBounds.PlusOne.aform` (2, 3, 4)
- `YangBounds.PlusOne.aform_apply` (2, 3, 4)
- `YangBounds.PlusOne.avecs` (2, 3, 4)
- `YangBounds.PlusOne.bmap` (2, 3)
- `YangBounds.PlusOne.bmap_apply` (2, 3)
- `YangBounds.PlusOne.bmap_injective` (2, 3)
- `YangBounds.PlusOne.form_deriv` (2, 3)
- `YangBounds.PlusOne.form_eq_sum_unit` (2, 3)
- `YangBounds.PlusOne.identD_gen` (2, 3)
- `YangBounds.PlusOne.matrix_eq_sum_unit` (2, 3)
- `YangBounds.PlusOne.polar_return_gen` (2, 3)
- `YangBounds.PlusOne.polar_zero_gen` (2, 3)
- `YangBounds.PlusOne.quad_vanish` (2, 3)
- `YangBounds.PlusOne.span_active_eq_top` (2, 3)
- `YangBounds.PlusOne.vecMul_deriv` (2, 3)

### `lean/YangBounds/PlusOneSlice.lean` (15)

- `YangBounds.PlusOne.J_le_AJ` (2, 3, 4)
- `YangBounds.PlusOne.eight` (2, 3)
- `YangBounds.PlusOne.family_comm_star` (2, 3)
- `YangBounds.PlusOne.family_mem_span` (2, 3)
- `YangBounds.PlusOne.finrank_P` (2, 3, 4)
- `YangBounds.PlusOne.iSup_map_le_range_slice` (2, 3)
- `YangBounds.PlusOne.kernel_equality` (2, 3)
- `YangBounds.PlusOne.map_π_AJ` (2, 3, 4)
- `YangBounds.PlusOne.returnSet` (2, 3)
- `YangBounds.PlusOne.returns_span` (2, 3)
- `YangBounds.PlusOne.rowMap_single_zero` (2, 3)
- `YangBounds.PlusOne.seven_eight` (2, 3)
- `YangBounds.PlusOne.slice_bound` (2, 3)
- `YangBounds.PlusOne.slice_count` (2, 3)
- `YangBounds.PlusOne.weak_seven` (2, 3)

### `lean/YangBounds/RectChain.lean` (4)

- `YangBounds.Rect.chain_linearIndependent` (1, 3)
- `YangBounds.Rect.chain_pair_false` (1, 3)
- `YangBounds.Rect.chain_quadric` (1, 3)
- `YangBounds.Rect.exists_chain` (1, 3)

### `lean/YangBounds/RectEnd.lean` (4)

- `YangBounds.Rect.rect_bound_algorithm` (1, 3)
- `YangBounds.Rect.rect_bound_of_alpha_ne_zero` (1, 3)
- `YangBounds.Rect.rectangle_bound_algorithm` (1, 3)
- `YangBounds.Rect.rectangle_rank_ge` (1, 3)

### `lean/YangBounds/RectEquality.lean` (2)

- `YangBounds.Rect.arith_rect` (1, 3)
- `YangBounds.Rect.exists_common_kernel_rect` (1, 3)

### `lean/YangBounds/RectFamily.lean` (18)

- `YangBounds.Rect.HasChain` (1, 3)
- `YangBounds.Rect.aform` (1, 3, 5)
- `YangBounds.Rect.aform_apply` (1, 3, 5)
- `YangBounds.Rect.avecsR` (1, 3, 5)
- `YangBounds.Rect.bmap` (1, 3, 5)
- `YangBounds.Rect.bmap_apply` (1, 3, 5)
- `YangBounds.Rect.bmap_injective` (1, 3, 5)
- `YangBounds.Rect.emb_ne_zero_R` (1, 3, 5)
- `YangBounds.Rect.exists_family` (1, 3, 5)
- `YangBounds.Rect.exists_truncation` (1, 3)
- `YangBounds.Rect.family_injective` (1, 3, 5)
- `YangBounds.Rect.finrank_ySub_ge` (1, 3, 5)
- `YangBounds.Rect.hasChain_of_length` (1, 3)
- `YangBounds.Rect.hasChain_of_pair` (1, 3)
- `YangBounds.Rect.mem_ySub` (1, 3, 5)
- `YangBounds.Rect.psi_nonsing_R` (1, 3, 5)
- `YangBounds.Rect.ySub` (1, 3, 5)
- `YangBounds.Rect.φ_apply_apply_R` (1, 3, 5)

### `lean/YangBounds/RectGeneric.lean` (10)

- `YangBounds.Rect.baseChangeR_alpha` (1, 3, 5)
- `YangBounds.Rect.baseChangeR_alpha_unit` (1, 3, 5)
- `YangBounds.Rect.baseChangeR_beta_unit` (1, 3, 5)
- `YangBounds.Rect.genAlgR` (1, 3, 5)
- `YangBounds.Rect.genAlgR_avecs` (1, 3, 5)
- `YangBounds.Rect.genAlgR_beta_emb` (1, 3, 5)
- `YangBounds.Rect.genInjR` (1, 3, 5)
- `YangBounds.Rect.genSN1R` (1, 3, 5)
- `YangBounds.Rect.genSN2R` (1, 3, 5)
- `YangBounds.Rect.not_hasChain_genAlgR` (1, 3)

### `lean/YangBounds/RectKern.lean` (3)

- `YangBounds.Rect.identD_rect` (1, 3, 5)
- `YangBounds.Rect.polar_return` (1, 3, 5)
- `YangBounds.Rect.satzR_kern` (1, 3)

### `lean/YangBounds/SatzA444.lean` (12)

- `YangBounds.SatzA444.JHat` (1, 3)
- `YangBounds.SatzA444.J_le_JHat` (1, 3)
- `YangBounds.SatzA444.Lemma13PrimeStatement` (1, 3)
- `YangBounds.SatzA444.SatzAStatement` (1, 3)
- `YangBounds.SatzA444.exists_common_kernel` (1, 3)
- `YangBounds.SatzA444.finrank_JHat` (1, 3)
- `YangBounds.SatzA444.lemma13Prime_statement` (1, 3)
- `YangBounds.SatzA444.map_JHat_eq_range_Lq` (1, 3)
- `YangBounds.SatzA444.sDim_table` (1, 3)
- `YangBounds.SatzA444.satzA` (1, 3)
- `YangBounds.SatzA444.satzA_inequalities` (1, 3)
- `YangBounds.SatzA444.satzA_statement` (1, 3)

### `lean/YangBounds/SatzB444.lean` (31)

- `YangBounds.SatzB444.CommonKernelHyp` (1, 3)
- `YangBounds.SatzB444.IsSymm` (1, 3)
- `YangBounds.SatzB444.Iμ` (1, 3)
- `YangBounds.SatzB444.R2` (1, 3)
- `YangBounds.SatzB444.SatzAHyp` (1, 3)
- `YangBounds.SatzB444.X_mul_X_mem_R2` (1, 3)
- `YangBounds.SatzB444.X_mul_lin_mem_R2` (1, 3)
- `YangBounds.SatzB444.avecs` (1, 3)
- `YangBounds.SatzB444.avecs_zero_ne` (1, 3)
- `YangBounds.SatzB444.eight_le_of_ker` (1, 3)
- `YangBounds.SatzB444.eight_le_rkH` (1, 3)
- `YangBounds.SatzB444.eight_le_rkH_of_four_le_rkL` (1, 3)
- `YangBounds.SatzB444.emb_ne_zero` (1, 3)
- `YangBounds.SatzB444.eval_lin_four` (1, 3)
- `YangBounds.SatzB444.evμ` (1, 3)
- `YangBounds.SatzB444.evμ_apply` (1, 3)
- `YangBounds.SatzB444.finrank_I_add_rkL_le` (1, 3)
- `YangBounds.SatzB444.finrank_R2_le` (1, 3)
- `YangBounds.SatzB444.instFiniteDimensionalSubtypePolyMemSubmoduleIμ` (1, 3)
- `YangBounds.SatzB444.instFiniteDimensionalSubtypePolyMemSubmoduleR2` (1, 3)
- `YangBounds.SatzB444.isHomogeneous_of_mem_R2` (1, 3)
- `YangBounds.SatzB444.lemmaV'` (1, 3)
- `YangBounds.SatzB444.noProd_I` (1, 3)
- `YangBounds.SatzB444.psi_nonsing` (1, 3)
- `YangBounds.SatzB444.rkL_add_four` (1, 3)
- `YangBounds.SatzB444.satzB` (1, 3)
- `YangBounds.SatzB444.satzB_symm` (1, 3)
- `YangBounds.SatzB444.σ` (1, 3)
- `YangBounds.SatzB444.φ_apply_apply` (1, 3)
- `YangBounds.SatzB444.φ_e` (1, 3)
- `YangBounds.SatzB444.φ_eq` (1, 3)

### `lean/YangBounds/SatzB444Final.lean` (4)

- `YangBounds.SatzB444.commonKernelHyp_holds` (1, 3)
- `YangBounds.SatzB444.satzAHyp_holds` (1, 3)
- `YangBounds.SatzB444.satzB_symm_unbedingt` (1, 3)
- `YangBounds.SatzB444.satzB_unbedingt` (1, 3)

### `lean/YangBounds/SatzB444Poly.lean` (21)

- `YangBounds.SatzB444Poly.NoProd` (1, 3)
- `YangBounds.SatzB444Poly.Poly` (1, 3)
- `YangBounds.SatzB444Poly.coeff_lin` (1, 3)
- `YangBounds.SatzB444Poly.eq_C_of_mul` (1, 3)
- `YangBounds.SatzB444Poly.eq_lin_of_isHomogeneous_one` (1, 3)
- `YangBounds.SatzB444Poly.eq_single_of_degree_eq_one` (1, 3)
- `YangBounds.SatzB444Poly.eval_lin` (1, 3)
- `YangBounds.SatzB444Poly.irreducible_lin` (1, 3)
- `YangBounds.SatzB444Poly.isHomogeneous_one_of_mul` (1, 3)
- `YangBounds.SatzB444Poly.lin` (1, 3)
- `YangBounds.SatzB444Poly.lin_apply` (1, 3)
- `YangBounds.SatzB444Poly.lin_injective` (1, 3)
- `YangBounds.SatzB444Poly.lin_isHomogeneous` (1, 3)
- `YangBounds.SatzB444Poly.lin_ne_zero` (1, 3)
- `YangBounds.SatzB444Poly.prime_lin` (1, 3)
- `YangBounds.SatzB444Poly.sum_X_mul_smul` (1, 3)
- `YangBounds.SatzB444Poly.syz` (1, 3)
- `YangBounds.SatzB444Poly.syz_one` (1, 3)
- `YangBounds.SatzB444Poly.syz_two` (1, 3)
- `YangBounds.SatzB444Poly.totalDegree_lin` (1, 3)
- `YangBounds.SatzB444Poly.totalDegree_mul_eq` (1, 3)

### `lean/YangBounds/SatzC444Generisch.lean` (50)

- `YangBounds.SatzC444.Dg` (1, 3)
- `YangBounds.SatzC444.Dg_algebraMap` (1, 3)
- `YangBounds.SatzC444.Dg_xg` (1, 3)
- `YangBounds.SatzC444.GField` (1, 3)
- `YangBounds.SatzC444.GPoly` (1, 3)
- `YangBounds.SatzC444.Sg` (1, 3)
- `YangBounds.SatzC444.Tg` (1, 3)
- `YangBounds.SatzC444.Tg_inv_apply` (1, 3)
- `YangBounds.SatzC444.algebraMap_C` (1, 3)
- `YangBounds.SatzC444.algebraMap_ne_zero_of_eval` (1, 3)
- `YangBounds.SatzC444.alpha_ne_zero_of_length_25` (1, 3)
- `YangBounds.SatzC444.baseChange_alpha` (1, 3)
- `YangBounds.SatzC444.baseChange_alpha_unit` (1, 3)
- `YangBounds.SatzC444.baseChange_beta` (1, 3)
- `YangBounds.SatzC444.baseChange_beta_unit` (1, 3)
- `YangBounds.SatzC444.beta_eq_zero_of_vT` (1, 3)
- `YangBounds.SatzC444.det_Sg_ne_zero` (1, 3)
- `YangBounds.SatzC444.det_Tg_ne_zero` (1, 3)
- `YangBounds.SatzC444.evL` (1, 3)
- `YangBounds.SatzC444.evL_polyForm` (1, 3)
- `YangBounds.SatzC444.evL_xg` (1, 3)
- `YangBounds.SatzC444.eval_polyForm` (1, 3)
- `YangBounds.SatzC444.exists_submatrix_det_ne_zero` (alle)
- `YangBounds.SatzC444.folgerungC1_generisch` (1, 3)
- `YangBounds.SatzC444.fst_φ0` (1, 3)
- `YangBounds.SatzC444.fst_ψ` (1, 3)
- `YangBounds.SatzC444.genAlg` (1, 3)
- `YangBounds.SatzC444.genAlg_avecs` (1, 3)
- `YangBounds.SatzC444.genAlg_beta_emb` (1, 3)
- `YangBounds.SatzC444.genInj` (1, 3)
- `YangBounds.SatzC444.genSN1` (1, 3)
- `YangBounds.SatzC444.genSN2` (1, 3)
- `YangBounds.SatzC444.isDeriv_Dg` (1, 3)
- `YangBounds.SatzC444.isUnit_det_Sg` (1, 3)
- `YangBounds.SatzC444.isUnit_det_Tg` (1, 3)
- `YangBounds.SatzC444.polyForm` (1, 3)
- `YangBounds.SatzC444.poly_eq_zero_of_algebraMap` (1, 3)
- `YangBounds.SatzC444.prow` (1, 3)
- `YangBounds.SatzC444.prow_dot_vT` (1, 3)
- `YangBounds.SatzC444.satzC_generisch` (1, 3)
- `YangBounds.SatzC444.unitMatrix_map` (1, 3)
- `YangBounds.SatzC444.vT` (1, 3)
- `YangBounds.SatzC444.vT_one` (1, 3)
- `YangBounds.SatzC444.vT_zero` (1, 3)
- `YangBounds.SatzC444.xg` (1, 3)
- `YangBounds.SatzC444.xg_ne_zero` (1, 3)
- `YangBounds.SatzC444.φ0` (1, 3)
- `YangBounds.SatzC444.φ0_units` (1, 3)
- `YangBounds.SatzC444.ψ` (1, 3)
- `YangBounds.SatzC444.ψ_algebraMap` (1, 3)

### `lean/YangBounds/SatzC444Kern.lean` (26)

- `YangBounds.SatzC444.IsDeriv` (alle)
- `YangBounds.SatzC444.IsDeriv.add` (alle)
- `YangBounds.SatzC444.IsDeriv.basisVec` (1, 3)
- `YangBounds.SatzC444.IsDeriv.form_outer` (alle)
- `YangBounds.SatzC444.IsDeriv.map_dotProduct` (1, 3, 5)
- `YangBounds.SatzC444.IsDeriv.map_one` (1, 3, 4)
- `YangBounds.SatzC444.IsDeriv.map_sum` (alle)
- `YangBounds.SatzC444.IsDeriv.map_zero` (alle)
- `YangBounds.SatzC444.IsDeriv.mk` (alle)
- `YangBounds.SatzC444.IsDeriv.mul` (alle)
- `YangBounds.SatzC444.IsDeriv.toAddMonoidHom` (alle)
- `YangBounds.SatzC444.UT` (1, 3)
- `YangBounds.SatzC444.UTIdx` (1, 3)
- `YangBounds.SatzC444.UT_apply` (1, 3)
- `YangBounds.SatzC444.UT_eq_zero` (1, 3)
- `YangBounds.SatzC444.card_UTIdx` (1, 3)
- `YangBounds.SatzC444.contr_entry` (1, 3)
- `YangBounds.SatzC444.form_outer` (alle)
- `YangBounds.SatzC444.identD` (1, 3)
- `YangBounds.SatzC444.outer_eq_sum` (alle)
- `YangBounds.SatzC444.outer_zero_left` (1, 3)
- `YangBounds.SatzC444.qf` (1, 3)
- `YangBounds.SatzC444.qf_add` (1, 3)
- `YangBounds.SatzC444.qf_basisVec` (1, 3)
- `YangBounds.SatzC444.qf_smul` (1, 3)
- `YangBounds.SatzC444.satzC_kern` (1, 3)

### `lean/YangBounds/SatzE444.lean` (16)

- `YangBounds.SatzE444.UnterfallA` (1, 3)
- `YangBounds.SatzE444.chainEval` (1, 3)
- `YangBounds.SatzE444.chainEval_ne_zero` (1, 3)
- `YangBounds.SatzE444.exists_chain` (1, 3)
- `YangBounds.SatzE444.finrank_JHat_le_eight` (1, 3)
- `YangBounds.SatzE444.mono` (1, 3)
- `YangBounds.SatzE444.point_lemma` (1, 3)
- `YangBounds.SatzE444.psi` (1, 3)
- `YangBounds.SatzE444.psi_apply` (1, 3)
- `YangBounds.SatzE444.psi_apply_apply` (1, 3)
- `YangBounds.SatzE444.psi_eq_zero` (1, 3)
- `YangBounds.SatzE444.psi_mem_of_span` (1, 3)
- `YangBounds.SatzE444.psi_single` (1, 3)
- `YangBounds.SatzE444.rkL_le_four_of_unterfallA` (1, 3)
- `YangBounds.SatzE444.satzE` (1, 3)
- `YangBounds.SatzE444.satzE_of_rkL` (1, 3)

### `lean/YangBounds/SatzE444Buendel.lean` (14)

- `YangBounds.SatzE444Buendel.Fc` (1, 3)
- `YangBounds.SatzE444Buendel.Fc_eq` (1, 3)
- `YangBounds.SatzE444Buendel.Kstern` (1, 3)
- `YangBounds.SatzE444Buendel.LemmaPStatement` (1, 3)
- `YangBounds.SatzE444Buendel.NichtSymmetrisch` (1, 3)
- `YangBounds.SatzE444Buendel.Omega` (1, 3)
- `YangBounds.SatzE444Buendel.UnterfallAVoll` (1, 3)
- `YangBounds.SatzE444Buendel.UnterfallB` (1, 3)
- `YangBounds.SatzE444Buendel.commonKernel_trivial` (1, 3)
- `YangBounds.SatzE444Buendel.dichotomie` (1, 3)
- `YangBounds.SatzE444Buendel.finrank_ker_Fc` (1, 3)
- `YangBounds.SatzE444Buendel.nur_unterfallB` (1, 3)
- `YangBounds.SatzE444Buendel.sDim_eq_one` (1, 3)
- `YangBounds.SatzE444Buendel.unterfallA_of_voll` (1, 3)

### `lean/YangBounds/SatzF444.lean` (41)

- `YangBounds.SatzF444.Reduced` (1, 3)
- `YangBounds.SatzF444.Reduced.det_ne_zero` (1, 3)
- `YangBounds.SatzF444.Reduced.evalH_ne` (1, 3)
- `YangBounds.SatzF444.TransponiertEng` (1, 3)
- `YangBounds.SatzF444.VielePunkte` (1, 3)
- `YangBounds.SatzF444.beta_emb` (1, 3)
- `YangBounds.SatzF444.bvecs` (1, 3)
- `YangBounds.SatzF444.coeff_homComp` (1, 3)
- `YangBounds.SatzF444.deg_eq_one` (1, 3)
- `YangBounds.SatzF444.dot_chart` (1, 3)
- `YangBounds.SatzF444.evalH` (1, 3)
- `YangBounds.SatzF444.evalH_deg_one` (1, 3)
- `YangBounds.SatzF444.evalH_of_ne` (1, 3)
- `YangBounds.SatzF444.evalH_one` (1, 3)
- `YangBounds.SatzF444.evalH_polyOf` (1, 3)
- `YangBounds.SatzF444.evalH_smul` (1, 3)
- `YangBounds.SatzF444.evalH_zero_left` (1, 3)
- `YangBounds.SatzF444.eval_deg_one` (1, 3)
- `YangBounds.SatzF444.eval_homComp` (1, 3)
- `YangBounds.SatzF444.exists_reduced` (1, 3)
- `YangBounds.SatzF444.homComp` (1, 3)
- `YangBounds.SatzF444.isUnit_det_sym3` (1, 3)
- `YangBounds.SatzF444.kubik_of_chain` (1, 3)
- `YangBounds.SatzF444.kubik_of_unterfallB` (1, 3)
- `YangBounds.SatzF444.kubik_seite` (1, 3)
- `YangBounds.SatzF444.mom` (1, 3)
- `YangBounds.SatzF444.mom_chart` (1, 3)
- `YangBounds.SatzF444.mom_smul` (1, 3)
- `YangBounds.SatzF444.mulVec_dot` (1, 3)
- `YangBounds.SatzF444.natDegree_homComp_le` (1, 3)
- `YangBounds.SatzF444.natDegree_le_of_coeff_eq_zero` (1, 3)
- `YangBounds.SatzF444.natDegree_polyOf_le` (1, 3)
- `YangBounds.SatzF444.nonsing` (1, 3)
- `YangBounds.SatzF444.polyOf` (1, 3)
- `YangBounds.SatzF444.psi_dot` (1, 3)
- `YangBounds.SatzF444.satzF` (1, 3)
- `YangBounds.SatzF444.satzF_kern` (1, 3)
- `YangBounds.SatzF444.sym3` (1, 3)
- `YangBounds.SatzF444.sym3_mul` (1, 3)
- `YangBounds.SatzF444.sym3_mulVec` (1, 3)
- `YangBounds.SatzF444.sym3_one` (1, 3)

### `lean/YangBounds/SquareEnd.lean` (2)

- `YangBounds.Square.square_bound_algorithm` (1, 3)
- `YangBounds.Square.square_bound_of_alpha_ne_zero` (1, 3)

### `lean/YangBounds/SquareEquality.lean` (2)

- `YangBounds.Square.arith_square` (1, 3)
- `YangBounds.Square.exists_common_kernel` (1, 3)

### `lean/YangBounds/SquareGeneric.lean` (47)

- `YangBounds.Square.Dg` (1, 3, 5)
- `YangBounds.Square.Dg_algebraMap` (1, 3, 5)
- `YangBounds.Square.Dg_xg` (1, 3, 5)
- `YangBounds.Square.GField` (1, 3, 5)
- `YangBounds.Square.GPoly` (1, 3, 5)
- `YangBounds.Square.Sg` (1, 3, 5)
- `YangBounds.Square.Tg` (1, 3, 5)
- `YangBounds.Square.Tg_inv_apply` (1, 3, 5)
- `YangBounds.Square.algebraMap_C` (1, 3, 5)
- `YangBounds.Square.algebraMap_ne_zero_of_eval` (1, 3, 5)
- `YangBounds.Square.baseChange_alpha` (1, 3)
- `YangBounds.Square.baseChange_alpha_unit` (1, 3)
- `YangBounds.Square.baseChange_beta` (1, 3)
- `YangBounds.Square.baseChange_beta_unit` (1, 3)
- `YangBounds.Square.beta_eq_zero_of_vT` (1, 3)
- `YangBounds.Square.det_Sg_ne_zero` (1, 3, 5)
- `YangBounds.Square.det_Tg_ne_zero` (1, 3, 5)
- `YangBounds.Square.evL` (1, 3, 5)
- `YangBounds.Square.evL_polyForm` (1, 3, 5)
- `YangBounds.Square.evL_xg` (1, 3, 5)
- `YangBounds.Square.eval_polyForm` (1, 3, 5)
- `YangBounds.Square.fst_φ0` (1, 3, 5)
- `YangBounds.Square.fst_ψ` (1, 3, 5)
- `YangBounds.Square.genAlgSq` (1, 3)
- `YangBounds.Square.genAlgSq_avecs` (1, 3)
- `YangBounds.Square.genAlgSq_beta_emb` (1, 3)
- `YangBounds.Square.genInj` (1, 3)
- `YangBounds.Square.genSN1Sq` (1, 3)
- `YangBounds.Square.genSN2Sq` (1, 3)
- `YangBounds.Square.isDeriv_Dg` (1, 3, 5)
- `YangBounds.Square.isUnit_det_Sg` (1, 3, 5)
- `YangBounds.Square.isUnit_det_Tg` (1, 3, 5)
- `YangBounds.Square.not_isSymmSq_genAlgSq` (1, 3)
- `YangBounds.Square.polyForm` (1, 3, 5)
- `YangBounds.Square.poly_eq_zero_of_algebraMap` (1, 3, 5)
- `YangBounds.Square.prow` (1, 3, 5)
- `YangBounds.Square.prow_dot_vT` (1, 3, 5)
- `YangBounds.Square.unitMatrix_map` (1, 3, 5)
- `YangBounds.Square.vT` (1, 3, 5)
- `YangBounds.Square.vT_one` (1, 3, 5)
- `YangBounds.Square.vT_zero` (1, 3)
- `YangBounds.Square.xg` (1, 3, 5)
- `YangBounds.Square.xg_ne_zero` (1, 3, 5)
- `YangBounds.Square.φ0` (1, 3, 5)
- `YangBounds.Square.φ0_units` (1, 3, 5)
- `YangBounds.Square.ψ` (1, 3, 5)
- `YangBounds.Square.ψ_algebraMap` (1, 3, 5)

### `lean/YangBounds/SquareKern.lean` (12)

- `YangBounds.Square.UT` (1, 3)
- `YangBounds.Square.UTIdx` (1, 3, 5)
- `YangBounds.Square.UT_apply` (1, 3)
- `YangBounds.Square.UT_eq_zero` (1, 3)
- `YangBounds.Square.contr_entry` (1, 3)
- `YangBounds.Square.identD` (1, 3)
- `YangBounds.Square.qf` (1, 3)
- `YangBounds.Square.qf_add` (1, 3)
- `YangBounds.Square.qf_basisVec` (1, 3)
- `YangBounds.Square.qf_smul` (1, 3)
- `YangBounds.Square.satzC_kern_sq` (1, 3)
- `YangBounds.Square.two_mul_card_UTIdx` (1, 3)

### `lean/YangBounds/SquareSymm.lean` (8)

- `YangBounds.Square.IsSymmSq` (1, 3)
- `YangBounds.Square.avecsSq` (1, 3)
- `YangBounds.Square.avecsSq_zero_ne` (1, 3)
- `YangBounds.Square.emb_ne_zero_sq` (1, 3)
- `YangBounds.Square.isSymmSq_of_common_kernel` (1, 3)
- `YangBounds.Square.isSymmSq_of_length` (1, 3)
- `YangBounds.Square.psi_nonsing_sq` (1, 3)
- `YangBounds.Square.φ_apply_apply_sq` (1, 3)

### `lean/YangBounds/Statements.lean` (3)

- `YangBounds.rank_four_two_five_ge` (1, 3, 5)
- `YangBounds.yang_theorem_two` (1, 3, 5)
- `YangBounds.yang_theorem_two_algorithm` (1, 3)

### `lean/YangBounds/T425Generic.lean` (19)

- `YangBounds.T425.a1_base` (1, 3, 5)
- `YangBounds.T425.a1_of_poly` (1, 3, 5)
- `YangBounds.T425.a1_open` (1, 3, 5)
- `YangBounds.T425.exists_poly_finrank_ker_le` (1, 3, 5)
- `YangBounds.T425.exists_poly_good` (1, 3, 5)
- `YangBounds.T425.finrank_map_eq_of_ker` (1, 3, 5)
- `YangBounds.T425.isPolyFun_pairMap` (1, 3, 5)
- `YangBounds.T425.ker_pairMap` (1, 3, 5)
- `YangBounds.T425.ofPair` (1, 3, 5)
- `YangBounds.T425.pairMap` (1, 3, 5)
- `YangBounds.T425.pairMap_add` (1, 3, 5)
- `YangBounds.T425.pairMap_apply` (1, 3, 5)
- `YangBounds.T425.pairMap_smul` (1, 3, 5)
- `YangBounds.T425.pt` (1, 3, 5)
- `YangBounds.T425.pt_ofPair_one` (1, 3, 5)
- `YangBounds.T425.pt_ofPair_zero` (1, 3, 5)
- `YangBounds.T425.sCore_std_eq` (1, 3, 5)
- `YangBounds.T425.stdW` (1, 3, 5)
- `YangBounds.T425.stdW_linearIndependent` (1, 3, 5)

### `lean/YangBounds/T425Rebase.lean` (18)

- `YangBounds.T425.aform_rebase` (1, 3, 5)
- `YangBounds.T425.avecsR_eq_aform` (1, 3, 5)
- `YangBounds.T425.avecsR_rebase` (1, 3, 5)
- `YangBounds.T425.bmap_rebase` (1, 3, 5)
- `YangBounds.T425.colMatrix` (1, 3, 5)
- `YangBounds.T425.colMatrix_isUnit` (1, 3, 5)
- `YangBounds.T425.colMatrix_mulVec_single` (1, 3, 5)
- `YangBounds.T425.exists_matrix_col0` (1, 3, 5)
- `YangBounds.T425.exists_matrix_col01` (1, 3, 5)
- `YangBounds.T425.fv_rebase` (1, 3, 5)
- `YangBounds.T425.lmulS` (1, 3, 5)
- `YangBounds.T425.mul_eA` (1, 3, 5)
- `YangBounds.T425.quadPolar_rebase` (1, 3, 5)
- `YangBounds.T425.rebase` (1, 3, 5)
- `YangBounds.T425.rebase_beta` (1, 3, 5)
- `YangBounds.T425.sn1_iff` (1, 3, 5)
- `YangBounds.T425.sn1_rebase_iff` (1, 3, 5)
- `YangBounds.T425.sn2_rebase` (1, 3, 5)

### `lean/YangBounds/T425Transfer.lean` (9)

- `YangBounds.T425.exists_admissible` (1, 3, 5)
- `YangBounds.T425.exists_admissible_not_mem` (1, 3, 5)
- `YangBounds.T425.exists_rebase_not_mem` (1, 3, 5)
- `YangBounds.T425.isPolyFun_dual` (1, 3, 5)
- `YangBounds.T425.satzA425_premises` (1, 3, 5)
- `YangBounds.T425.satzC425At_iff` (1, 3, 5)
- `YangBounds.T425.satzC425NF_of_rebase_not_mem` (1, 3, 5)
- `YangBounds.T425.satzC425_premises` (1, 3, 5)
- `YangBounds.T425.satzC425_premises_rebase` (1, 3, 5)

### `lean/YangBounds/T425Transporter.lean` (52)

- `YangBounds.T425.Bsp` (1, 3, 5)
- `YangBounds.T425.Bsp_rebase` (1, 3, 5)
- `YangBounds.T425.J_le_prodAll` (1, 3, 5)
- `YangBounds.T425.aLin` (1, 3, 5)
- `YangBounds.T425.aLin_apply` (1, 3, 5)
- `YangBounds.T425.aLin_mul_bmap` (1, 3, 5)
- `YangBounds.T425.aLin_rebase` (1, 3, 5)
- `YangBounds.T425.commonKer_eq_kerV_top` (1, 3, 5)
- `YangBounds.T425.divU` (1, 3, 5)
- `YangBounds.T425.divU_apply` (1, 3, 5)
- `YangBounds.T425.divU_injective` (1, 3, 5)
- `YangBounds.T425.finrank_Lq_add` (1, 3, 5)
- `YangBounds.T425.finrank_Lq_rebase` (1, 3, 5)
- `YangBounds.T425.finrank_commonKer_eq` (1, 3, 5)
- `YangBounds.T425.finrank_commonKer_rebase` (1, 3, 5)
- `YangBounds.T425.finrank_map_mkQ_add` (1, 3, 5)
- `YangBounds.T425.finrank_transp_eq` (1, 3, 5)
- `YangBounds.T425.finrank_transp_line` (1, 3, 5)
- `YangBounds.T425.finrank_transp_pair` (1, 3, 5)
- `YangBounds.T425.kerV` (1, 3, 5)
- `YangBounds.T425.ker_mulQ` (1, 3, 5)
- `YangBounds.T425.ker_starMap_eq_kerV` (1, 3, 5)
- `YangBounds.T425.map_mulVecLin_top` (1, 3, 5)
- `YangBounds.T425.mem_J_iff` (1, 3, 5)
- `YangBounds.T425.mem_kerV` (1, 3, 5)
- `YangBounds.T425.mem_transp` (1, 3, 5)
- `YangBounds.T425.mem_transp_span` (1, 3, 5)
- `YangBounds.T425.mulL` (1, 3, 5)
- `YangBounds.T425.mulL_apply` (1, 3, 5)
- `YangBounds.T425.mulQ` (1, 3, 5)
- `YangBounds.T425.mulVecLin_surjective` (1, 3, 5)
- `YangBounds.T425.prodAll` (1, 3, 5)
- `YangBounds.T425.prodAll_le` (1, 3, 5)
- `YangBounds.T425.prodAll_rebase` (1, 3, 5)
- `YangBounds.T425.prodSpan` (1, 3, 5)
- `YangBounds.T425.prodSpan_rebase` (1, 3, 5)
- `YangBounds.T425.range_Lq_eq_map` (1, 3, 5)
- `YangBounds.T425.range_ell_le_prodAll` (1, 3, 5)
- `YangBounds.T425.starMap_apply'` (1, 3, 5)
- `YangBounds.T425.starMap_eq_mulQ` (1, 3, 5)
- `YangBounds.T425.transp` (1, 3, 5)
- `YangBounds.T425.transp_anti` (1, 3, 5)
- `YangBounds.T425.transp_eq_map` (1, 3, 5)
- `YangBounds.T425.transp_rebase` (1, 3, 5)
- `YangBounds.T425.transp_sup` (1, 3, 5)
- `YangBounds.T425.transp_top_rebase` (1, 3, 5)
- `YangBounds.T425.uinv` (1, 3, 5)
- `YangBounds.T425.uinv_mul_uvec` (1, 3, 5)
- `YangBounds.T425.uvec` (1, 3, 5)
- `YangBounds.T425.uvec_mul_uinv` (1, 3, 5)
- `YangBounds.T425.uvec_ne_zero` (1, 3, 5)
- `YangBounds.T425.φ_eq` (1, 3, 5)

### `lean/YangBounds/ThreeThreeBalance.lean` (21)

- `YangBounds.ThreeThree.AJ_le_sup` (4)
- `YangBounds.ThreeThree.Hq_skewTwo` (4)
- `YangBounds.ThreeThree.Tq` (4)
- `YangBounds.ThreeThree.Tq_apply` (4)
- `YangBounds.ThreeThree.Tq_comm` (4)
- `YangBounds.ThreeThree.balance` (4)
- `YangBounds.ThreeThree.balance_rigid` (4)
- `YangBounds.ThreeThree.budget_L` (4)
- `YangBounds.ThreeThree.chain33` (4)
- `YangBounds.ThreeThree.chain33_hyps` (4)
- `YangBounds.ThreeThree.chain33_one` (4)
- `YangBounds.ThreeThree.chain33_two` (4)
- `YangBounds.ThreeThree.chain33_zero` (4)
- `YangBounds.ThreeThree.finrank_chain33_two` (4)
- `YangBounds.ThreeThree.finrank_range_Hq_two` (4)
- `YangBounds.ThreeThree.g_le` (4)
- `YangBounds.ThreeThree.layer_two_le33` (4)
- `YangBounds.ThreeThree.map_Tq_le` (4)
- `YangBounds.ThreeThree.probe_finrank_P` (4)
- `YangBounds.ThreeThree.skewTwo` (4)
- `YangBounds.ThreeThree.skewTwo_surjective` (4)

### `lean/YangBounds/ThreeThreeChain.lean` (25)

- `YangBounds.ThreeThree.T₁_chain` (4)
- `YangBounds.ThreeThree.T₂_chain` (4)
- `YangBounds.ThreeThree.chain` (4)
- `YangBounds.ThreeThree.chain_antitone` (4)
- `YangBounds.ThreeThree.chain_le_kerL` (4)
- `YangBounds.ThreeThree.chain_lower` (4)
- `YangBounds.ThreeThree.chain_one` (4)
- `YangBounds.ThreeThree.chain_succ_le` (4)
- `YangBounds.ThreeThree.chain_succ_succ` (4)
- `YangBounds.ThreeThree.count_le` (4)
- `YangBounds.ThreeThree.ell` (4)
- `YangBounds.ThreeThree.ell_chain` (4)
- `YangBounds.ThreeThree.ell_kerL` (4)
- `YangBounds.ThreeThree.kerL` (4)
- `YangBounds.ThreeThree.kerL_indep` (4)
- `YangBounds.ThreeThree.kerL_inf_le` (4)
- `YangBounds.ThreeThree.layer_le_of_le_two` (4)
- `YangBounds.ThreeThree.layer_two_le` (4)
- `YangBounds.ThreeThree.mac2` (4)
- `YangBounds.ThreeThree.mac2_inf` (4)
- `YangBounds.ThreeThree.mem_chain_succ_succ` (4)
- `YangBounds.ThreeThree.pow_mem_chain` (4)
- `YangBounds.ThreeThree.pow_mem_chain_one` (4)
- `YangBounds.ThreeThree.step_c` (4)
- `YangBounds.ThreeThree.sum_finrank_kerL_le` (4)

### `lean/YangBounds/ThreeThreeClosure.lean` (32)

- `YangBounds.ThreeThree.Tq_pow_apply` (4)
- `YangBounds.ThreeThree.W_aD` (4)
- `YangBounds.ThreeThree.aD` (4)
- `YangBounds.ThreeThree.cast_exp_eq_zero` (4)
- `YangBounds.ThreeThree.dCoef` (4)
- `YangBounds.ThreeThree.deriv_avec` (4)
- `YangBounds.ThreeThree.deriv_div` (4)
- `YangBounds.ThreeThree.deriv_eval` (4)
- `YangBounds.ThreeThree.deriv_eval_monomial` (4)
- `YangBounds.ThreeThree.deriv_pow` (4)
- `YangBounds.ThreeThree.descent` (4)
- `YangBounds.ThreeThree.divp` (4)
- `YangBounds.ThreeThree.divp_apply` (4)
- `YangBounds.ThreeThree.eq_zero_of_wrow` (4)
- `YangBounds.ThreeThree.ev` (4)
- `YangBounds.ThreeThree.ev_apply` (4)
- `YangBounds.ThreeThree.ev_mul_mem_chain` (4)
- `YangBounds.ThreeThree.eval_monomial_fin2` (4)
- `YangBounds.ThreeThree.gen_half_g_le_two'` (4)
- `YangBounds.ThreeThree.gen_step` (4)
- `YangBounds.ThreeThree.higherClosure_gen` (4)
- `YangBounds.ThreeThree.mon2_eq` (4)
- `YangBounds.ThreeThree.monExp` (4)
- `YangBounds.ThreeThree.monExp_injective` (4)
- `YangBounds.ThreeThree.mul_outer'` (4)
- `YangBounds.ThreeThree.qq` (4)
- `YangBounds.ThreeThree.relation_zero` (4)
- `YangBounds.ThreeThree.sum_id_fin2` (4)
- `YangBounds.ThreeThree.sum_id_fin2_sum` (4)
- `YangBounds.ThreeThree.totalDegree_dCoef` (4)
- `YangBounds.ThreeThree.totalDegree_pderiv_le` (4)
- `YangBounds.ThreeThree.wrow` (4)

### `lean/YangBounds/ThreeThreeDichotomy.lean` (34)

- `YangBounds.ThreeThree.coeff_cross_xx` (4)
- `YangBounds.ThreeThree.coeff_cross_xy` (4)
- `YangBounds.ThreeThree.coeff_cross_yy` (4)
- `YangBounds.ThreeThree.coeff_eq_zero_of_le_one` (4)
- `YangBounds.ThreeThree.cross_rowPoly` (4)
- `YangBounds.ThreeThree.cvec` (4)
- `YangBounds.ThreeThree.cvec_mul_mem` (4)
- `YangBounds.ThreeThree.cvec_r0_0` (4)
- `YangBounds.ThreeThree.cvec_r0_x` (4)
- `YangBounds.ThreeThree.cvec_r0_xx` (4)
- `YangBounds.ThreeThree.cvec_r0_xy` (4)
- `YangBounds.ThreeThree.cvec_r0_y` (4)
- `YangBounds.ThreeThree.cvec_r1_0` (4)
- `YangBounds.ThreeThree.cvec_r1_x` (4)
- `YangBounds.ThreeThree.cvec_r1_y` (4)
- `YangBounds.ThreeThree.exists_common_factor` (4)
- `YangBounds.ThreeThree.minors_of_rank_le_one` (4)
- `YangBounds.ThreeThree.mon_cases` (4)
- `YangBounds.ThreeThree.rowPoly` (4)
- `YangBounds.ThreeThree.rowPoly_one` (4)
- `YangBounds.ThreeThree.rowPoly_sub_smul` (4)
- `YangBounds.ThreeThree.rowPoly_zero` (4)
- `YangBounds.ThreeThree.rowsDichotomy` (4)
- `YangBounds.ThreeThree.sl_eq_of_cvec` (4)
- `YangBounds.ThreeThree.sl_mem` (4)
- `YangBounds.ThreeThree.sl_mem_of_cvec` (4)
- `YangBounds.ThreeThree.span_low_degree` (4)
- `YangBounds.ThreeThree.sum_le_of_coeff_ne_zero` (4)
- `YangBounds.ThreeThree.three_three_rank_ge_five` (4)
- `YangBounds.ThreeThree.totalDegree_cross` (4)
- `YangBounds.ThreeThree.totalDegree_le_two_aux` (4)
- `YangBounds.ThreeThree.totalDegree_rowPoly` (4)
- `YangBounds.ThreeThree.totalDegree_rowPoly_one` (4)
- `YangBounds.ThreeThree.totalDegree_rowPoly_zero` (4)

### `lean/YangBounds/ThreeThreeEquality.lean` (9)

- `YangBounds.ThreeThree.euler_low` (4)
- `YangBounds.ThreeThree.ev_monPoly` (4)
- `YangBounds.ThreeThree.finrank_chain_le_one` (4)
- `YangBounds.ThreeThree.gen_e_one_g_mem_five` (4)
- `YangBounds.ThreeThree.gen_half_g_le_two_five` (4)
- `YangBounds.ThreeThree.gen_step_top` (4)
- `YangBounds.ThreeThree.monPoly` (4)
- `YangBounds.ThreeThree.relation_zero_top` (4)
- `YangBounds.ThreeThree.totalDegree_monPoly` (4)

### `lean/YangBounds/ThreeThreeHalf.lean` (9)

- `YangBounds.ThreeThree.HigherClosure` (4)
- `YangBounds.ThreeThree.MonIdx` (4)
- `YangBounds.ThreeThree.arith_half` (4)
- `YangBounds.ThreeThree.card_monIdx` (4)
- `YangBounds.ThreeThree.closure_bound` (4)
- `YangBounds.ThreeThree.gen_half_g_le_two` (4)
- `YangBounds.ThreeThree.half_g_le_two` (4)
- `YangBounds.ThreeThree.l_le` (4)
- `YangBounds.ThreeThree.monVec` (4)

### `lean/YangBounds/ThreeThreeLemmaA.lean` (38)

- `YangBounds.ThreeThreeA.Invariant` (4)
- `YangBounds.ThreeThreeA.Same` (4)
- `YangBounds.ThreeThreeA.dualExt` (4)
- `YangBounds.ThreeThreeA.dualExt_extL` (4)
- `YangBounds.ThreeThreeA.exists_decomp` (4)
- `YangBounds.ThreeThreeA.extL` (4)
- `YangBounds.ThreeThreeA.extL_ind` (4)
- `YangBounds.ThreeThreeA.extL_mem_extend` (4)
- `YangBounds.ThreeThreeA.extL_mul` (4)
- `YangBounds.ThreeThreeA.extend` (4)
- `YangBounds.ThreeThreeA.extend_splitSubK` (4)
- `YangBounds.ThreeThreeA.finrank_extend` (4)
- `YangBounds.ThreeThreeA.ind` (4)
- `YangBounds.ThreeThreeA.ind_apply_of_not_same` (4)
- `YangBounds.ThreeThreeA.ind_apply_of_same` (4)
- `YangBounds.ThreeThreeA.ind_invariant` (4)
- `YangBounds.ThreeThreeA.ind_mul_ind` (4)
- `YangBounds.ThreeThreeA.invariant_mul` (4)
- `YangBounds.ThreeThreeA.invariant_one` (4)
- `YangBounds.ThreeThreeA.lemma_A` (4)
- `YangBounds.ThreeThreeA.lemma_A_orth` (4)
- `YangBounds.ThreeThreeA.lemma_A_split` (4)
- `YangBounds.ThreeThreeA.map_span_e` (4)
- `YangBounds.ThreeThreeA.mem_of_extL_mem_extend` (4)
- `YangBounds.ThreeThreeA.mem_of_sum_mem_extend` (4)
- `YangBounds.ThreeThreeA.mem_of_supp` (4)
- `YangBounds.ThreeThreeA.orth_hyps` (4)
- `YangBounds.ThreeThreeA.orth_mul_iff` (4)
- `YangBounds.ThreeThreeA.q_mul_ind_mul` (4)
- `YangBounds.ThreeThreeA.range_eq_extend` (4)
- `YangBounds.ThreeThreeA.sameSetoid` (4)
- `YangBounds.ThreeThreeA.same_refl` (4)
- `YangBounds.ThreeThreeA.same_symm` (4)
- `YangBounds.ThreeThreeA.same_trans` (4)
- `YangBounds.ThreeThreeA.splitSub` (4)
- `YangBounds.ThreeThreeA.splitSubK` (4)
- `YangBounds.ThreeThreeA.sum_ind_mul` (4)
- `YangBounds.ThreeThreeA.supp` (4)

### `lean/YangBounds/ThreeThreeLemmaB.lean` (33)

- `YangBounds.ThreeThreeLemmaB.Bmap` (4)
- `YangBounds.ThreeThreeLemmaB.Bmat` (4)
- `YangBounds.ThreeThreeLemmaB.Lmap` (4)
- `YangBounds.ThreeThreeLemmaB.Lmat` (4)
- `YangBounds.ThreeThreeLemmaB.Pgen` (4)
- `YangBounds.ThreeThreeLemmaB.Q0` (4)
- `YangBounds.ThreeThreeLemmaB.brent` (4)
- `YangBounds.ThreeThreeLemmaB.evMat` (4)
- `YangBounds.ThreeThreeLemmaB.exists_det_submatrix_ne_zero` (4)
- `YangBounds.ThreeThreeLemmaB.exists_linearIndependent_rows` (4)
- `YangBounds.ThreeThreeLemmaB.finrank_range_le` (4)
- `YangBounds.ThreeThreeLemmaB.finrank_span_pointSet_le` (4)
- `YangBounds.ThreeThreeLemmaB.genMat` (4)
- `YangBounds.ThreeThreeLemmaB.genMat_map` (4)
- `YangBounds.ThreeThreeLemmaB.gens` (4)
- `YangBounds.ThreeThreeLemmaB.lemmaB` (4)
- `YangBounds.ThreeThreeLemmaB.lemmaB_points` (4)
- `YangBounds.ThreeThreeLemmaB.linearMap_eq_sum_single` (4)
- `YangBounds.ThreeThreeLemmaB.map_phi_mem_Q0` (4)
- `YangBounds.ThreeThreeLemmaB.mem_span_gens_of_trace_eq_zero` (4)
- `YangBounds.ThreeThreeLemmaB.mkQ_phi` (4)
- `YangBounds.ThreeThreeLemmaB.phi` (4)
- `YangBounds.ThreeThreeLemmaB.phi_apply` (4)
- `YangBounds.ThreeThreeLemmaB.phi_vecMulVec` (4)
- `YangBounds.ThreeThreeLemmaB.pointSet` (4)
- `YangBounds.ThreeThreeLemmaB.pts` (4)
- `YangBounds.ThreeThreeLemmaB.rank_map_le_of_injective` (4)
- `YangBounds.ThreeThreeLemmaB.tau` (4)
- `YangBounds.ThreeThreeLemmaB.three_mul_card_le` (4)
- `YangBounds.ThreeThreeLemmaB.trace_ω₀` (4)
- `YangBounds.ThreeThreeLemmaB.vecMulVec_mem_span_gens` (4)
- `YangBounds.ThreeThreeLemmaB.vecMulVec_sum` (4)
- `YangBounds.ThreeThreeLemmaB.ω₀` (4)

### `lean/YangBounds/ThreeThreeLinkA.lean` (14)

- `YangBounds.ThreeThree.WdualL_eG` (4)
- `YangBounds.ThreeThree.eG` (4)
- `YangBounds.ThreeThree.eG_apply` (4)
- `YangBounds.ThreeThree.finrank_ker_piQ` (4)
- `YangBounds.ThreeThree.frob_eq_trace` (4)
- `YangBounds.ThreeThree.ker_piQ` (4)
- `YangBounds.ThreeThree.lemmaA_33` (4)
- `YangBounds.ThreeThree.lemmaA_gen` (4)
- `YangBounds.ThreeThree.piQ` (4)
- `YangBounds.ThreeThree.qmap` (4)
- `YangBounds.ThreeThree.qmap_mem_Asp` (4)
- `YangBounds.ThreeThree.qmap_single_zero` (4)
- `YangBounds.ThreeThree.range_qmap` (4)
- `YangBounds.ThreeThree.span_range_eG` (4)

### `lean/YangBounds/ThreeThreeLinkB.lean` (4)

- `YangBounds.ThreeThree.finrank_map_add_le` (4)
- `YangBounds.ThreeThree.finrank_span_rows_le` (4)
- `YangBounds.ThreeThree.rowForm` (4)
- `YangBounds.ThreeThree.span_rowForm` (4)

### `lean/YangBounds/ThreeThreeLinkC.lean` (42)

- `YangBounds.ThreeThree.Mmap_Zt` (4)
- `YangBounds.ThreeThree.Pch` (4)
- `YangBounds.ThreeThree.Pch_zero` (4)
- `YangBounds.ThreeThree.Pf` (4)
- `YangBounds.ThreeThree.RL` (4)
- `YangBounds.ThreeThree.Zt` (4)
- `YangBounds.ThreeThree.algebraMap_x00_pow_isUnit` (4)
- `YangBounds.ThreeThree.alpha_unit_mul_Tg` (4)
- `YangBounds.ThreeThree.beta_vecMulVec` (4)
- `YangBounds.ThreeThree.cT` (4)
- `YangBounds.ThreeThree.cT_zero` (4)
- `YangBounds.ThreeThree.eG_transpose_mul` (4)
- `YangBounds.ThreeThree.emb_rowMap_Zt` (4)
- `YangBounds.ThreeThree.eval_x00_pow_isUnit` (4)
- `YangBounds.ThreeThree.frob_Zt` (4)
- `YangBounds.ThreeThree.frob_zero_right` (4)
- `YangBounds.ThreeThree.genMat_map_ιL` (4)
- `YangBounds.ThreeThree.genMat_rank_add_le` (4)
- `YangBounds.ThreeThree.kfun` (4)
- `YangBounds.ThreeThree.kfun_eG` (4)
- `YangBounds.ThreeThree.kfun_span` (4)
- `YangBounds.ThreeThree.lamJ` (4)
- `YangBounds.ThreeThree.lamS` (4)
- `YangBounds.ThreeThree.lamS_apply` (4)
- `YangBounds.ThreeThree.lamS_injective` (4)
- `YangBounds.ThreeThree.pi_phi_single` (4)
- `YangBounds.ThreeThree.prow_zero_ne_zero` (4)
- `YangBounds.ThreeThree.ptEval` (4)
- `YangBounds.ThreeThree.pts_zero` (4)
- `YangBounds.ThreeThree.rhoL` (4)
- `YangBounds.ThreeThree.rhoL_lamS` (4)
- `YangBounds.ThreeThree.rhoL_rowForm` (4)
- `YangBounds.ThreeThree.specL` (4)
- `YangBounds.ThreeThree.specL_Pch` (4)
- `YangBounds.ThreeThree.sum4_comm` (4)
- `YangBounds.ThreeThree.sum_alpha_gen` (4)
- `YangBounds.ThreeThree.unitMatrix_eq_single` (4)
- `YangBounds.ThreeThree.x00` (4)
- `YangBounds.ThreeThree.x00_ne_zero` (4)
- `YangBounds.ThreeThree.ιL` (4)
- `YangBounds.ThreeThree.ιL_Pch` (4)
- `YangBounds.ThreeThree.ιL_injective` (4)

### `lean/YangBounds/ThreeThreeRowsOne.lean` (12)

- `YangBounds.ThreeThree.Mlam` (4)
- `YangBounds.ThreeThree.Q0sl` (4)
- `YangBounds.ThreeThree.RowsDichotomy` (4)
- `YangBounds.ThreeThree.det_Mlam_eq_zero` (4)
- `YangBounds.ThreeThree.exists_normal_form` (4)
- `YangBounds.ThreeThree.finrank_range_le_of_const` (4)
- `YangBounds.ThreeThree.finrank_range_le_of_dichotomy` (4)
- `YangBounds.ThreeThree.finrank_range_le_of_factor` (4)
- `YangBounds.ThreeThree.mkQ_phi_Q0sl` (4)
- `YangBounds.ThreeThree.phi_single` (4)
- `YangBounds.ThreeThree.rowBoundOne_of_dichotomy` (4)
- `YangBounds.ThreeThree.three_three_rank_ge_five_of_dichotomy` (4)

### `lean/YangBounds/ThreeThreeSmall.lean` (16)

- `YangBounds.ThreeThree.RowBoundOne` (4)
- `YangBounds.ThreeThree.aeval_zEval_x00_pow_isUnit` (4)
- `YangBounds.ThreeThree.arith_five` (4)
- `YangBounds.ThreeThree.bound_algorithm_33_five_of` (4)
- `YangBounds.ThreeThree.genMat_map_alg` (4)
- `YangBounds.ThreeThree.gen_no_short_decomp_five_of` (4)
- `YangBounds.ThreeThree.lemmaA_33_of_alg_five` (4)
- `YangBounds.ThreeThree.psiL` (4)
- `YangBounds.ThreeThree.psiL_Pgen` (4)
- `YangBounds.ThreeThree.psiL_injective` (4)
- `YangBounds.ThreeThree.rank_Pgen_le` (4)
- `YangBounds.ThreeThree.retL` (4)
- `YangBounds.ThreeThree.retL_Pch` (4)
- `YangBounds.ThreeThree.retL_psiL` (4)
- `YangBounds.ThreeThree.three_three_rank_ge_five_of` (4)
- `YangBounds.ThreeThree.zEval` (4)

### `lean/YangBounds/Transponiert444.lean` (42)

- `YangBounds.Transponiert444.Mrot` (1, 3)
- `YangBounds.Transponiert444.Mrot'` (1, 3)
- `YangBounds.Transponiert444.Mrot'_map` (1, 3)
- `YangBounds.Transponiert444.Mrot'_mul_Mrot` (1, 3)
- `YangBounds.Transponiert444.Mrot_map` (1, 3)
- `YangBounds.Transponiert444.Mrot_mul_Mrot'` (1, 3)
- `YangBounds.Transponiert444.Mrot_outer` (1, 3)
- `YangBounds.Transponiert444.Mrot_prowL` (1, 3)
- `YangBounds.Transponiert444.Rmat` (1, 3)
- `YangBounds.Transponiert444.Rmat_col0` (1, 3)
- `YangBounds.Transponiert444.Rmat_single` (1, 3)
- `YangBounds.Transponiert444.TgL_inv_mul_emb` (1, 3)
- `YangBounds.Transponiert444.TransN1` (1, 3)
- `YangBounds.Transponiert444.TransN2` (1, 3)
- `YangBounds.Transponiert444.beta_ne_zero_of_length_25` (1, 3)
- `YangBounds.Transponiert444.det_Rmat` (1, 3)
- `YangBounds.Transponiert444.eng_of_unterfallB` (1, 3)
- `YangBounds.Transponiert444.exists_w0` (1, 3)
- `YangBounds.Transponiert444.psi_transNF` (1, 3)
- `YangBounds.Transponiert444.rank_four_two_four_ge_26` (1, 3)
- `YangBounds.Transponiert444.single_eq_basisVec` (1, 3)
- `YangBounds.Transponiert444.trA` (1, 3)
- `YangBounds.Transponiert444.trB` (1, 3)
- `YangBounds.Transponiert444.transN1_genAlgL` (1, 3)
- `YangBounds.Transponiert444.transN2_genAlgL` (1, 3)
- `YangBounds.Transponiert444.transNF` (1, 3)
- `YangBounds.Transponiert444.transNF_SN1` (1, 3)
- `YangBounds.Transponiert444.transNF_SN2` (1, 3)
- `YangBounds.Transponiert444.transNF_avecs` (1, 3)
- `YangBounds.Transponiert444.transNF_avecs_dot` (1, 3)
- `YangBounds.Transponiert444.transNF_beta_emb` (1, 3)
- `YangBounds.Transponiert444.transNF_nichtSymm` (1, 3)
- `YangBounds.Transponiert444.transp` (1, 3)
- `YangBounds.Transponiert444.transp_alpha_apply` (1, 3)
- `YangBounds.Transponiert444.transp_baseChange_alpha` (1, 3)
- `YangBounds.Transponiert444.transp_baseChange_beta` (1, 3)
- `YangBounds.Transponiert444.transp_beta_apply` (1, 3)
- `YangBounds.Transponiert444.transponiertEng_genAlgL` (1, 3)
- `YangBounds.Transponiert444.transponiertEng_of` (1, 3)
- `YangBounds.Transponiert444.unitMatrix_map'` (1, 3)
- `YangBounds.Transponiert444.vTL` (1, 3)
- `YangBounds.Transponiert444.vTL_eq` (1, 3)

### `lean/YangBounds/Upper4x2x4.lean` (7)

- `YangBounds.Upper4x2x4.algorithm` (1, 3)
- `YangBounds.Upper4x2x4.intForm` (1, 3)
- `YangBounds.Upper4x2x4.rank_four_two_four_le_26` (1, 3)
- `YangBounds.Upper4x2x4.tensor_identity` (1, 3)
- `YangBounds.Upper4x2x4.u` (1, 3)
- `YangBounds.Upper4x2x4.v` (1, 3)
- `YangBounds.Upper4x2x4.w` (1, 3)

### `lean/YangBounds/Upper4x2x5.lean` (7)

- `YangBounds.Upper4x2x5.algorithm` (5)
- `YangBounds.Upper4x2x5.intForm` (5)
- `YangBounds.Upper4x2x5.rank_four_two_five_le_32` (5)
- `YangBounds.Upper4x2x5.tensor_identity` (5)
- `YangBounds.Upper4x2x5.u` (5)
- `YangBounds.Upper4x2x5.v` (5)
- `YangBounds.Upper4x2x5.w` (5)

### `lean/YangBounds/YangN3Teil1.lean` (8)

- `YangBounds.BilinearAlgorithm.baseChange` (alle)
- `YangBounds.BilinearAlgorithm.baseChange_alpha_map` (alle)
- `YangBounds.BilinearAlgorithm.baseChange_beta_map` (alle)
- `YangBounds.BilinearAlgorithm.coeff_equation` (alle)
- `YangBounds.extendForm` (alle)
- `YangBounds.extendForm_apply` (alle)
- `YangBounds.extendForm_map` (alle)
- `YangBounds.unitMatrix_mul_unitMatrix_apply` (alle)

### `lean/YangBounds/YangN3Teil2.lean` (28)

- `YangBounds.YangN3Teil2.IsNonzeroPolyFun` (1, 3, 5)
- `YangBounds.YangN3Teil2.IsNonzeroPolyFun.mul` (1, 3, 5)
- `YangBounds.YangN3Teil2.IsNonzeroPolyFun.prod` (1, 3, 5)
- `YangBounds.YangN3Teil2.IsPolyFun` (1, 3, 5)
- `YangBounds.YangN3Teil2.IsPolyFun.add` (1, 3, 5)
- `YangBounds.YangN3Teil2.IsPolyFun.const` (1, 3, 5)
- `YangBounds.YangN3Teil2.IsPolyFun.coord` (1, 3, 5)
- `YangBounds.YangN3Teil2.IsPolyFun.det` (1, 3, 5)
- `YangBounds.YangN3Teil2.IsPolyFun.mul` (1, 3, 5)
- `YangBounds.YangN3Teil2.IsPolyFun.of_linear` (1, 3, 5)
- `YangBounds.YangN3Teil2.IsPolyFun.sum` (1, 3, 5)
- `YangBounds.YangN3Teil2.basisVec` (alle)
- `YangBounds.YangN3Teil2.changeBasis` (alle)
- `YangBounds.YangN3Teil2.changeBasis_alpha_apply` (alle)
- `YangBounds.YangN3Teil2.exists_vecMul_ne_zero` (1, 3, 5)
- `YangBounds.YangN3Teil2.linearForm_eq_zero_of_unitMatrix` (alle)
- `YangBounds.YangN3Teil2.mul_unitMatrix_mul` (alle)
- `YangBounds.YangN3Teil2.outer` (alle)
- `YangBounds.YangN3Teil2.outer_add_left` (1, 2, 3, 5)
- `YangBounds.YangN3Teil2.outer_add_right` (1, 3, 5)
- `YangBounds.YangN3Teil2.outer_basisVec` (alle)
- `YangBounds.YangN3Teil2.outer_mul` (alle)
- `YangBounds.YangN3Teil2.outer_smul_left` (1, 2, 3, 5)
- `YangBounds.YangN3Teil2.outer_smul_right` (1, 3, 5)
- `YangBounds.YangN3Teil2.removeZeroAlpha` (alle)
- `YangBounds.YangN3Teil2.removeZeroAlpha_alpha_ne_zero` (alle)
- `YangBounds.YangN3Teil2.removeZeroAlpha_length_le` (alle)
- `YangBounds.YangN3Teil2.sum_smul_outer` (alle)

### `lean/YangBounds/YangN3Teil3.lean` (7)

- `YangBounds.YangN3Teil3.cancel_left` (alle)
- `YangBounds.YangN3Teil3.emb` (1, 3, 5)
- `YangBounds.YangN3Teil3.emb_injective` (1, 3, 5)
- `YangBounds.YangN3Teil3.finrank_map_add_finrank_inf_ker` (alle)
- `YangBounds.YangN3Teil3.finrank_map_mkQ_add` (1, 3, 4, 5)
- `YangBounds.YangN3Teil3.finrank_range_prod_le` (1, 3, 5)
- `YangBounds.YangN3Teil3.flag` (1, 2, 3, 5)

### `lean/YangBounds/YangN4Haupt.lean` (99)

- `YangBounds.YangN4Haupt.Fq` (1, 3, 5)
- `YangBounds.YangN4Haupt.G1` (1, 3, 5)
- `YangBounds.YangN4Haupt.G2` (1, 3, 5)
- `YangBounds.YangN4Haupt.G3` (1, 3, 5)
- `YangBounds.YangN4Haupt.G5` (1, 3, 5)
- `YangBounds.YangN4Haupt.Hq` (1, 3, 5)
- `YangBounds.YangN4Haupt.J` (1, 3, 5)
- `YangBounds.YangN4Haupt.J_le_ker` (1, 3, 5)
- `YangBounds.YangN4Haupt.Kbar` (1, 3, 5)
- `YangBounds.YangN4Haupt.Lemma13Statement` (1, 3, 5)
- `YangBounds.YangN4Haupt.Lq` (1, 3, 5)
- `YangBounds.YangN4Haupt.Lq_apply` (1, 3, 5)
- `YangBounds.YangN4Haupt.Lq_eq_sumMap` (1, 3, 5)
- `YangBounds.YangN4Haupt.Mvec` (1, 3, 5)
- `YangBounds.YangN4Haupt.Mvec_apply` (1, 3, 5)
- `YangBounds.YangN4Haupt.Mvec_mem` (1, 3, 5)
- `YangBounds.YangN4Haupt.SN1` (1, 3, 5)
- `YangBounds.YangN4Haupt.SN2` (1, 3, 5)
- `YangBounds.YangN4Haupt.Var` (1, 3, 5)
- `YangBounds.YangN4Haupt.W` (1, 3, 5)
- `YangBounds.YangN4Haupt.W_mul` (1, 3, 5)
- `YangBounds.YangN4Haupt.alpha_isNonzeroPolyFun` (1, 3, 5)
- `YangBounds.YangN4Haupt.arith_ge5` (1, 3, 5)
- `YangBounds.YangN4Haupt.avec` (1, 3, 5)
- `YangBounds.YangN4Haupt.bvec` (1, 3, 5)
- `YangBounds.YangN4Haupt.colS` (1, 3, 5)
- `YangBounds.YangN4Haupt.coordZero` (1, 2, 3, 5)
- `YangBounds.YangN4Haupt.coordZero_anti` (1, 2, 3, 5)
- `YangBounds.YangN4Haupt.core` (1, 3, 5)
- `YangBounds.YangN4Haupt.detS_isNonzeroPolyFun` (1, 3, 5)
- `YangBounds.YangN4Haupt.detT_isNonzeroPolyFun` (1, 3, 5)
- `YangBounds.YangN4Haupt.eA` (1, 3, 5)
- `YangBounds.YangN4Haupt.ell` (1, 3, 5)
- `YangBounds.YangN4Haupt.ell_apply` (1, 3, 5)
- `YangBounds.YangN4Haupt.ell_mem_ker` (1, 3, 5)
- `YangBounds.YangN4Haupt.emb` (1, 3, 5)
- `YangBounds.YangN4Haupt.emb_injective` (1, 3, 5)
- `YangBounds.YangN4Haupt.exists_coords` (1, 2, 3, 5)
- `YangBounds.YangN4Haupt.exists_isGreatest_rkComb` (1, 2, 3, 5)
- `YangBounds.YangN4Haupt.exists_normalized` (1, 3, 5)
- `YangBounds.YangN4Haupt.exists_suppPoly` (1, 3, 5)
- `YangBounds.YangN4Haupt.finrank_J` (1, 3, 5)
- `YangBounds.YangN4Haupt.finrank_Kbar` (1, 3, 5)
- `YangBounds.YangN4Haupt.finrank_range_sumMap_le` (1, 3, 5)
- `YangBounds.YangN4Haupt.fv` (1, 3, 5)
- `YangBounds.YangN4Haupt.fv_apply` (1, 3, 5)
- `YangBounds.YangN4Haupt.gU` (1, 3, 5)
- `YangBounds.YangN4Haupt.gU_apply` (1, 3, 5)
- `YangBounds.YangN4Haupt.gU_mem_ker` (1, 3, 5)
- `YangBounds.YangN4Haupt.ineq1` (1, 3, 5)
- `YangBounds.YangN4Haupt.ker_sumMap_of_finrank_eq` (1, 3, 5)
- `YangBounds.YangN4Haupt.ker_Φ` (1, 3, 5)
- `YangBounds.YangN4Haupt.lemma10_core` (1, 3, 5)
- `YangBounds.YangN4Haupt.lemma14` (1, 3, 5)
- `YangBounds.YangN4Haupt.lemma15a` (1, 3, 5)
- `YangBounds.YangN4Haupt.lemma15b` (1, 3, 5)
- `YangBounds.YangN4Haupt.lemma15b_core` (1, 3, 5)
- `YangBounds.YangN4Haupt.lemma6` (1, 3, 5)
- `YangBounds.YangN4Haupt.lemma8` (1, 3, 5)
- `YangBounds.YangN4Haupt.lemma8'` (1, 3, 5)
- `YangBounds.YangN4Haupt.lemma9` (1, 3, 5)
- `YangBounds.YangN4Haupt.linearForm_outer_eq_sum'` (1, 3, 5)
- `YangBounds.YangN4Haupt.lmap` (1, 3, 5)
- `YangBounds.YangN4Haupt.lmap_add_left` (1, 3, 5)
- `YangBounds.YangN4Haupt.lmap_apply` (1, 3, 5)
- `YangBounds.YangN4Haupt.lmap_injective` (1, 3, 5)
- `YangBounds.YangN4Haupt.lmap_injective_of_supp` (1, 3, 5)
- `YangBounds.YangN4Haupt.lmap_smul_left` (1, 3, 5)
- `YangBounds.YangN4Haupt.main_algClosed` (1, 3, 5)
- `YangBounds.YangN4Haupt.matS` (1, 3, 5)
- `YangBounds.YangN4Haupt.matT` (1, 3, 5)
- `YangBounds.YangN4Haupt.prodMap` (1, 3, 5)
- `YangBounds.YangN4Haupt.range_Lq_le_Kbar` (1, 3, 5)
- `YangBounds.YangN4Haupt.rkComb` (1, 2, 3, 5)
- `YangBounds.YangN4Haupt.rkComb_le` (1, 2, 3, 5)
- `YangBounds.YangN4Haupt.rkComb_one` (1, 3, 5)
- `YangBounds.YangN4Haupt.rkComb_single` (1, 3, 5)
- `YangBounds.YangN4Haupt.rowT` (1, 3, 5)
- `YangBounds.YangN4Haupt.skewExt` (alle)
- `YangBounds.YangN4Haupt.skewSpace` (alle)
- `YangBounds.YangN4Haupt.skew_sum_eq_zero` (alle)
- `YangBounds.YangN4Haupt.sumMap` (alle)
- `YangBounds.YangN4Haupt.sumMap_apply` (alle)
- `YangBounds.YangN4Haupt.sum_finrank_ker_le` (1, 3, 5)
- `YangBounds.YangN4Haupt.supp` (1, 3, 5)
- `YangBounds.YangN4Haupt.top` (1, 3, 5)
- `YangBounds.YangN4Haupt.unitMatrix_mul_apply` (alle)
- `YangBounds.YangN4Haupt.yang_theorem_two_algorithm_of_lemma13` (1, 3, 5)
- `YangBounds.YangN4Haupt.yang_theorem_two_of_lemma13` (1, 3, 5)
- `YangBounds.YangN4Haupt.Φ` (1, 3, 5)
- `YangBounds.YangN4Haupt.Φ₂` (1, 3, 5)
- `YangBounds.YangN4Haupt.Φ₂_apply` (1, 3, 5)
- `YangBounds.YangN4Haupt.π` (1, 3, 5)
- `YangBounds.YangN4Haupt.π_eq_zero_iff` (1, 3, 5)
- `YangBounds.YangN4Haupt.π_φ0` (1, 3, 5)
- `YangBounds.YangN4Haupt.φ` (1, 3, 5)
- `YangBounds.YangN4Haupt.φ0_injective` (1, 3, 5)
- `YangBounds.YangN4Haupt.φ_apply` (1, 3, 5)
- `YangBounds.YangN4Haupt.φ_mem_ker` (1, 3, 5)

### `lean/YangBounds/YangN4Lemma13.lean` (34)

- `YangBounds.YangN4Lemma13.Lemma13Statement` (1, 3, 5)
- `YangBounds.YangN4Lemma13.core_count` (1, 2, 3, 5)
- `YangBounds.YangN4Lemma13.core_ineq` (1, 2, 3, 5)
- `YangBounds.YangN4Lemma13.extZero` (1, 2, 3, 5)
- `YangBounds.YangN4Lemma13.extZero_mem` (1, 2, 3, 5)
- `YangBounds.YangN4Lemma13.finrank_map_add_finrank_inf_ker` (1, 2, 3, 5)
- `YangBounds.YangN4Lemma13.finrank_range_skewExt_mixF_le` (1, 2, 3, 5)
- `YangBounds.YangN4Lemma13.finrank_range_sumMap_le` (1, 2, 3, 5)
- `YangBounds.YangN4Lemma13.gammaElt` (1, 2, 3, 5)
- `YangBounds.YangN4Lemma13.gammaElt_mem` (1, 2, 3, 5)
- `YangBounds.YangN4Lemma13.lemma11_sumMap` (1, 2, 3, 5)
- `YangBounds.YangN4Lemma13.lemma13` (1, 3, 5)
- `YangBounds.YangN4Lemma13.lemma13_of_gamma` (1, 3, 5)
- `YangBounds.YangN4Lemma13.lemma13_statement` (1, 3, 5)
- `YangBounds.YangN4Lemma13.mixC` (1, 2, 3, 5)
- `YangBounds.YangN4Lemma13.mixC_apply` (1, 2, 3, 5)
- `YangBounds.YangN4Lemma13.mixC_mem` (1, 2, 3, 5)
- `YangBounds.YangN4Lemma13.mixF` (1, 2, 3, 5)
- `YangBounds.YangN4Lemma13.mixF_apply` (1, 2, 3, 5)
- `YangBounds.YangN4Lemma13.mixF_mixF` (1, 2, 3, 5)
- `YangBounds.YangN4Lemma13.mixF_rowMatrix_zero` (1, 2, 3, 5)
- `YangBounds.YangN4Lemma13.mixU` (1, 2, 3, 5)
- `YangBounds.YangN4Lemma13.quotF` (1, 2, 3, 5)
- `YangBounds.YangN4Lemma13.range_sumMap_mixF_le` (1, 2, 3, 5)
- `YangBounds.YangN4Lemma13.rowMatrix` (1, 2, 3, 5)
- `YangBounds.YangN4Lemma13.rowMatrix_isUnit` (1, 2, 3, 5)
- `YangBounds.YangN4Lemma13.skewExt` (1, 2, 3, 5)
- `YangBounds.YangN4Lemma13.skewExt_apply` (1, 2, 3, 5)
- `YangBounds.YangN4Lemma13.skewSpace` (1, 2, 3, 5)
- `YangBounds.YangN4Lemma13.step13` (1, 2, 3, 5)
- `YangBounds.YangN4Lemma13.sumMap` (1, 2, 3, 5)
- `YangBounds.YangN4Lemma13.sumMap_apply` (1, 2, 3, 5)
- `YangBounds.YangN4Lemma13.sumMap_mixF` (1, 2, 3, 5)
- `YangBounds.YangN4Lemma13.sum_smul_sum_smul_of_mul_eq_one` (1, 2, 3, 5)

### `lean/YangBounds/Z425.lean` (35)

- `SatzZ425.AllNonzero` (1, 3, 5)
- `SatzZ425.SN` (1, 3, 5)
- `SatzZ425.SN_bc` (1, 3, 5)
- `SatzZ425.allNonzero_bc` (1, 3, 5)
- `SatzZ425.b_injective` (1, 3, 5)
- `SatzZ425.bc` (1, 3, 5)
- `SatzZ425.bc_apply` (1, 3, 5)
- `SatzZ425.bc_up` (1, 3, 5)
- `SatzZ425.exists_common_zero` (1, 3, 5)
- `SatzZ425.exists_dual_one` (1, 3, 5)
- `SatzZ425.exists_mul_ne_zero` (1, 3, 5)
- `SatzZ425.exists_ne_zero_mulVec_of_map` (1, 3, 5)
- `SatzZ425.exists_zero_of_mem` (1, 3, 5)
- `SatzZ425.finrank_subBC` (1, 3, 5)
- `SatzZ425.linearIndependent_up` (1, 3, 5)
- `SatzZ425.mask` (1, 3, 5)
- `SatzZ425.mask_map` (1, 3, 5)
- `SatzZ425.mask_mulVec` (1, 3, 5)
- `SatzZ425.mul_eq_zero_of_mem_range` (1, 3, 5)
- `SatzZ425.prodMap` (1, 3, 5)
- `SatzZ425.prodSub` (1, 3, 5)
- `SatzZ425.satzZ` (1, 3, 5)
- `SatzZ425.satzZ425` (1, 3, 5)
- `SatzZ425.satzZ_closed` (1, 3, 5)
- `SatzZ425.satzZ_closed_B` (1, 3, 5)
- `SatzZ425.satzZ_closed_of_notMem` (1, 3, 5)
- `SatzZ425.subBC` (1, 3, 5)
- `SatzZ425.subBC_le_prodSub` (1, 3, 5)
- `SatzZ425.sub_smul_mem` (1, 3, 5)
- `SatzZ425.up` (1, 3, 5)
- `SatzZ425.up_apply` (1, 3, 5)
- `SatzZ425.up_mem_sup` (1, 3, 5)
- `SatzZ425.up_mul` (1, 3, 5)
- `SatzZ425.zd_structure` (1, 3, 5)
- `SatzZ425.zd_unique` (1, 3, 5)

### `lean/YangBounds/Z425Alg.lean` (5)

- `SatzZ425.aMap` (1, 3, 5)
- `SatzZ425.aMap_apply` (1, 3, 5)
- `SatzZ425.allNonzero_of_SN1` (1, 3, 5)
- `SatzZ425.satzZ425_alg` (1, 3, 5)
- `SatzZ425.sn_of_SN2` (1, 3, 5)

## Je Satz: Dateien

Die Zahlen jeder Tabelle stehen so in den Zeilen `DEPS-FILE` des Satzes.

### 1. `MatMulRank.yang_plus_one_all`

| Datei | benutzt | nicht benutzt | Deklarationen | Hilfskonstanten benutzt / alle |
|---|---:|---:|---:|---:|
| `lean/MatMulRank/Definitions.lean` | 7 | 0 | 7 | 0 / 13 |
| `lean/MatMulRank/Solution.lean` | 4 | 2 | 6 | 0 / 0 |
| `lean/MatMulRank/SolutionPlusOne.lean` | 1 | 4 | 5 | 4 / 6 |
| `lean/YangBounds/A425.lean` | 14 | 0 | 14 | 5 / 6 |
| `lean/YangBounds/Basic.lean` | 14 | 2 | 16 | 3 / 18 |
| `lean/YangBounds/Bilinear425.lean` | 27 | 0 | 27 | 21 / 28 |
| `lean/YangBounds/Bruecke444.lean` | 33 | 4 | 37 | 2 / 5 |
| `lean/YangBounds/C425End.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/YangBounds/C425Koszul.lean` | 24 | 2 | 26 | 10 / 13 |
| `lean/YangBounds/C425Satz.lean` | 45 | 0 | 45 | 29 / 44 |
| `lean/YangBounds/E425End.lean` | 13 | 0 | 13 | 15 / 15 |
| `lean/YangBounds/E425Profile.lean` | 6 | 0 | 6 | 31 / 32 |
| `lean/YangBounds/Endsatz444.lean` | 1 | 13 | 14 | 0 / 4 |
| `lean/YangBounds/Gleich444.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/YangBounds/Lemma13Prime.lean` | 12 | 0 | 12 | 6 / 8 |
| `lean/YangBounds/LemmaK444.lean` | 27 | 29 | 56 | 5 / 17 |
| `lean/YangBounds/LemmaP444.lean` | 43 | 3 | 46 | 29 / 33 |
| `lean/YangBounds/LemmaZ444.lean` | 47 | 5 | 52 | 13 / 19 |
| `lean/YangBounds/N4Barrier.lean` | 25 | 0 | 25 | 14 / 23 |
| `lean/YangBounds/N4Basis.lean` | 25 | 0 | 25 | 10 / 13 |
| `lean/YangBounds/N4Branch.lean` | 36 | 0 | 36 | 25 / 28 |
| `lean/YangBounds/N4Coupling.lean` | 27 | 0 | 27 | 14 / 22 |
| `lean/YangBounds/N4Defect.lean` | 22 | 0 | 22 | 15 / 15 |
| `lean/YangBounds/N4Large.lean` | 9 | 0 | 9 | 7 / 7 |
| `lean/YangBounds/N4Pencil.lean` | 12 | 0 | 12 | 17 / 17 |
| `lean/YangBounds/N4Quadric.lean` | 9 | 0 | 9 | 2 / 2 |
| `lean/YangBounds/N4Quotient.lean` | 37 | 0 | 37 | 16 / 19 |
| `lean/YangBounds/N4Relation.lean` | 13 | 0 | 13 | 37 / 37 |
| `lean/YangBounds/N4Short.lean` | 29 | 0 | 29 | 21 / 25 |
| `lean/YangBounds/N4Small.lean` | 6 | 0 | 6 | 22 / 22 |
| `lean/YangBounds/RectChain.lean` | 4 | 0 | 4 | 2 / 2 |
| `lean/YangBounds/RectEnd.lean` | 4 | 0 | 4 | 4 / 4 |
| `lean/YangBounds/RectEquality.lean` | 2 | 0 | 2 | 10 / 10 |
| `lean/YangBounds/RectFamily.lean` | 18 | 0 | 18 | 18 / 19 |
| `lean/YangBounds/RectGeneric.lean` | 10 | 0 | 10 | 2 / 2 |
| `lean/YangBounds/RectKern.lean` | 3 | 0 | 3 | 0 / 0 |
| `lean/YangBounds/SatzA444.lean` | 12 | 8 | 20 | 14 / 19 |
| `lean/YangBounds/SatzB444.lean` | 31 | 1 | 32 | 26 / 29 |
| `lean/YangBounds/SatzB444Final.lean` | 4 | 1 | 5 | 0 / 0 |
| `lean/YangBounds/SatzB444Poly.lean` | 21 | 0 | 21 | 9 / 9 |
| `lean/YangBounds/SatzC444Generisch.lean` | 50 | 1 | 51 | 10 / 15 |
| `lean/YangBounds/SatzC444Kern.lean` | 26 | 2 | 28 | 6 / 11 |
| `lean/YangBounds/SatzE444.lean` | 16 | 1 | 17 | 23 / 32 |
| `lean/YangBounds/SatzE444Buendel.lean` | 14 | 1 | 15 | 5 / 5 |
| `lean/YangBounds/SatzF444.lean` | 41 | 5 | 46 | 23 / 49 |
| `lean/YangBounds/SquareEnd.lean` | 2 | 0 | 2 | 1 / 1 |
| `lean/YangBounds/SquareEquality.lean` | 2 | 0 | 2 | 10 / 10 |
| `lean/YangBounds/SquareGeneric.lean` | 47 | 0 | 47 | 9 / 14 |
| `lean/YangBounds/SquareKern.lean` | 12 | 0 | 12 | 5 / 6 |
| `lean/YangBounds/SquareSymm.lean` | 8 | 0 | 8 | 2 / 3 |
| `lean/YangBounds/Statements.lean` | 3 | 6 | 9 | 0 / 1 |
| `lean/YangBounds/T425Generic.lean` | 19 | 0 | 19 | 18 / 18 |
| `lean/YangBounds/T425Rebase.lean` | 18 | 1 | 19 | 6 / 11 |
| `lean/YangBounds/T425Transfer.lean` | 9 | 0 | 9 | 6 / 6 |
| `lean/YangBounds/T425Transporter.lean` | 52 | 0 | 52 | 32 / 33 |
| `lean/YangBounds/Transponiert444.lean` | 42 | 3 | 45 | 13 / 34 |
| `lean/YangBounds/Upper4x2x4.lean` | 7 | 1 | 8 | 4 / 4 |
| `lean/YangBounds/YangN3Teil1.lean` | 8 | 9 | 17 | 2 / 3 |
| `lean/YangBounds/YangN3Teil2.lean` | 28 | 24 | 52 | 7 / 25 |
| `lean/YangBounds/YangN3Teil3.lean` | 7 | 64 | 71 | 5 / 74 |
| `lean/YangBounds/YangN4Haupt.lean` | 99 | 9 | 108 | 74 / 87 |
| `lean/YangBounds/YangN4Lemma13.lean` | 34 | 9 | 43 | 21 / 27 |
| `lean/YangBounds/Z425.lean` | 35 | 0 | 35 | 29 / 32 |
| `lean/YangBounds/Z425Alg.lean` | 5 | 0 | 5 | 0 / 0 |
| **Summe** | **1263** | **210** | **1473** | |

Nicht erreicht (29): `lean/YangBounds/CeilBound.lean`, `lean/YangBounds/PlusOneBarrier.lean`, `lean/YangBounds/PlusOneBasis.lean`, `lean/YangBounds/PlusOneBudget.lean`, `lean/YangBounds/PlusOneDual.lean`, `lean/YangBounds/PlusOneEnd.lean`, `lean/YangBounds/PlusOneExclusion.lean`, `lean/YangBounds/PlusOneFrame.lean`, `lean/YangBounds/PlusOneGeneric.lean`, `lean/YangBounds/PlusOneLast.lean`, `lean/YangBounds/PlusOneNormal.lean`, `lean/YangBounds/PlusOneQuadric.lean`, `lean/YangBounds/PlusOneSlice.lean`, `lean/YangBounds/ThreeThreeBalance.lean`, `lean/YangBounds/ThreeThreeChain.lean`, `lean/YangBounds/ThreeThreeClosure.lean`, `lean/YangBounds/ThreeThreeDichotomy.lean`, `lean/YangBounds/ThreeThreeEquality.lean`, `lean/YangBounds/ThreeThreeHalf.lean`, `lean/YangBounds/ThreeThreeLemmaA.lean`, `lean/YangBounds/ThreeThreeLemmaB.lean`, `lean/YangBounds/ThreeThreeLinkA.lean`, `lean/YangBounds/ThreeThreeLinkB.lean`, `lean/YangBounds/ThreeThreeLinkC.lean`, `lean/YangBounds/ThreeThreeRowsOne.lean`, `lean/YangBounds/ThreeThreeSmall.lean`, `lean/YangBounds/Upper3x2x6.lean`, `lean/YangBounds/Upper4x2x5.lean`, `lean/YangBounds/YangN3.lean`

### 2. `MatMulRank.stapleton_plus_one_all`

| Datei | benutzt | nicht benutzt | Deklarationen | Hilfskonstanten benutzt / alle |
|---|---:|---:|---:|---:|
| `lean/MatMulRank/Definitions.lean` | 7 | 0 | 7 | 0 / 13 |
| `lean/MatMulRank/Solution.lean` | 4 | 2 | 6 | 0 / 0 |
| `lean/MatMulRank/SolutionPlusOne.lean` | 1 | 4 | 5 | 0 / 6 |
| `lean/YangBounds/Basic.lean` | 15 | 1 | 16 | 3 / 18 |
| `lean/YangBounds/Lemma13Prime.lean` | 11 | 1 | 12 | 5 / 8 |
| `lean/YangBounds/N4Barrier.lean` | 3 | 22 | 25 | 2 / 23 |
| `lean/YangBounds/N4Basis.lean` | 9 | 16 | 25 | 3 / 13 |
| `lean/YangBounds/N4Defect.lean` | 5 | 17 | 22 | 3 / 15 |
| `lean/YangBounds/N4Pencil.lean` | 12 | 0 | 12 | 17 / 17 |
| `lean/YangBounds/N4Quotient.lean` | 27 | 10 | 37 | 10 / 19 |
| `lean/YangBounds/N4Relation.lean` | 12 | 1 | 13 | 36 / 37 |
| `lean/YangBounds/PlusOneBarrier.lean` | 30 | 0 | 30 | 13 / 29 |
| `lean/YangBounds/PlusOneBasis.lean` | 11 | 0 | 11 | 6 / 6 |
| `lean/YangBounds/PlusOneBudget.lean` | 11 | 0 | 11 | 8 / 10 |
| `lean/YangBounds/PlusOneDual.lean` | 45 | 1 | 46 | 33 / 47 |
| `lean/YangBounds/PlusOneEnd.lean` | 8 | 0 | 8 | 13 / 15 |
| `lean/YangBounds/PlusOneExclusion.lean` | 8 | 0 | 8 | 20 / 20 |
| `lean/YangBounds/PlusOneFrame.lean` | 36 | 0 | 36 | 21 / 24 |
| `lean/YangBounds/PlusOneGeneric.lean` | 42 | 0 | 42 | 9 / 18 |
| `lean/YangBounds/PlusOneLast.lean` | 34 | 0 | 34 | 20 / 27 |
| `lean/YangBounds/PlusOneNormal.lean` | 8 | 1 | 9 | 2 / 2 |
| `lean/YangBounds/PlusOneQuadric.lean` | 16 | 0 | 16 | 6 / 7 |
| `lean/YangBounds/PlusOneSlice.lean` | 15 | 0 | 15 | 8 / 9 |
| `lean/YangBounds/SatzC444Generisch.lean` | 1 | 50 | 51 | 0 / 15 |
| `lean/YangBounds/SatzC444Kern.lean` | 10 | 18 | 28 | 0 / 11 |
| `lean/YangBounds/YangN3Teil1.lean` | 8 | 9 | 17 | 2 / 3 |
| `lean/YangBounds/YangN3Teil2.lean` | 14 | 38 | 52 | 7 / 25 |
| `lean/YangBounds/YangN3Teil3.lean` | 3 | 68 | 71 | 3 / 74 |
| `lean/YangBounds/YangN4Haupt.lean` | 12 | 96 | 108 | 14 / 87 |
| `lean/YangBounds/YangN4Lemma13.lean` | 30 | 13 | 43 | 20 / 27 |
| **Summe** | **448** | **368** | **816** | |

Nicht erreicht (63): `lean/YangBounds/A425.lean`, `lean/YangBounds/Bilinear425.lean`, `lean/YangBounds/Bruecke444.lean`, `lean/YangBounds/C425End.lean`, `lean/YangBounds/C425Koszul.lean`, `lean/YangBounds/C425Satz.lean`, `lean/YangBounds/CeilBound.lean`, `lean/YangBounds/E425End.lean`, `lean/YangBounds/E425Profile.lean`, `lean/YangBounds/Endsatz444.lean`, `lean/YangBounds/Gleich444.lean`, `lean/YangBounds/LemmaK444.lean`, `lean/YangBounds/LemmaP444.lean`, `lean/YangBounds/LemmaZ444.lean`, `lean/YangBounds/N4Branch.lean`, `lean/YangBounds/N4Coupling.lean`, `lean/YangBounds/N4Large.lean`, `lean/YangBounds/N4Quadric.lean`, `lean/YangBounds/N4Short.lean`, `lean/YangBounds/N4Small.lean`, `lean/YangBounds/RectChain.lean`, `lean/YangBounds/RectEnd.lean`, `lean/YangBounds/RectEquality.lean`, `lean/YangBounds/RectFamily.lean`, `lean/YangBounds/RectGeneric.lean`, `lean/YangBounds/RectKern.lean`, `lean/YangBounds/SatzA444.lean`, `lean/YangBounds/SatzB444.lean`, `lean/YangBounds/SatzB444Final.lean`, `lean/YangBounds/SatzB444Poly.lean`, `lean/YangBounds/SatzE444.lean`, `lean/YangBounds/SatzE444Buendel.lean`, `lean/YangBounds/SatzF444.lean`, `lean/YangBounds/SquareEnd.lean`, `lean/YangBounds/SquareEquality.lean`, `lean/YangBounds/SquareGeneric.lean`, `lean/YangBounds/SquareKern.lean`, `lean/YangBounds/SquareSymm.lean`, `lean/YangBounds/Statements.lean`, `lean/YangBounds/T425Generic.lean`, `lean/YangBounds/T425Rebase.lean`, `lean/YangBounds/T425Transfer.lean`, `lean/YangBounds/T425Transporter.lean`, `lean/YangBounds/ThreeThreeBalance.lean`, `lean/YangBounds/ThreeThreeChain.lean`, `lean/YangBounds/ThreeThreeClosure.lean`, `lean/YangBounds/ThreeThreeDichotomy.lean`, `lean/YangBounds/ThreeThreeEquality.lean`, `lean/YangBounds/ThreeThreeHalf.lean`, `lean/YangBounds/ThreeThreeLemmaA.lean`, `lean/YangBounds/ThreeThreeLemmaB.lean`, `lean/YangBounds/ThreeThreeLinkA.lean`, `lean/YangBounds/ThreeThreeLinkB.lean`, `lean/YangBounds/ThreeThreeLinkC.lean`, `lean/YangBounds/ThreeThreeRowsOne.lean`, `lean/YangBounds/ThreeThreeSmall.lean`, `lean/YangBounds/Transponiert444.lean`, `lean/YangBounds/Upper3x2x6.lean`, `lean/YangBounds/Upper4x2x4.lean`, `lean/YangBounds/Upper4x2x5.lean`, `lean/YangBounds/YangN3.lean`, `lean/YangBounds/Z425.lean`, `lean/YangBounds/Z425Alg.lean`

### 3. `MatMulRank.plus_one_bundle`

| Datei | benutzt | nicht benutzt | Deklarationen | Hilfskonstanten benutzt / alle |
|---|---:|---:|---:|---:|
| `lean/MatMulRank/Definitions.lean` | 7 | 0 | 7 | 0 / 13 |
| `lean/MatMulRank/Solution.lean` | 4 | 2 | 6 | 0 / 0 |
| `lean/MatMulRank/SolutionPlusOne.lean` | 3 | 2 | 5 | 6 / 6 |
| `lean/YangBounds/A425.lean` | 14 | 0 | 14 | 5 / 6 |
| `lean/YangBounds/Basic.lean` | 15 | 1 | 16 | 3 / 18 |
| `lean/YangBounds/Bilinear425.lean` | 27 | 0 | 27 | 21 / 28 |
| `lean/YangBounds/Bruecke444.lean` | 33 | 4 | 37 | 2 / 5 |
| `lean/YangBounds/C425End.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/YangBounds/C425Koszul.lean` | 24 | 2 | 26 | 10 / 13 |
| `lean/YangBounds/C425Satz.lean` | 45 | 0 | 45 | 29 / 44 |
| `lean/YangBounds/E425End.lean` | 13 | 0 | 13 | 15 / 15 |
| `lean/YangBounds/E425Profile.lean` | 6 | 0 | 6 | 31 / 32 |
| `lean/YangBounds/Endsatz444.lean` | 1 | 13 | 14 | 0 / 4 |
| `lean/YangBounds/Gleich444.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/YangBounds/Lemma13Prime.lean` | 12 | 0 | 12 | 6 / 8 |
| `lean/YangBounds/LemmaK444.lean` | 27 | 29 | 56 | 5 / 17 |
| `lean/YangBounds/LemmaP444.lean` | 43 | 3 | 46 | 29 / 33 |
| `lean/YangBounds/LemmaZ444.lean` | 47 | 5 | 52 | 13 / 19 |
| `lean/YangBounds/N4Barrier.lean` | 25 | 0 | 25 | 14 / 23 |
| `lean/YangBounds/N4Basis.lean` | 25 | 0 | 25 | 10 / 13 |
| `lean/YangBounds/N4Branch.lean` | 36 | 0 | 36 | 25 / 28 |
| `lean/YangBounds/N4Coupling.lean` | 27 | 0 | 27 | 14 / 22 |
| `lean/YangBounds/N4Defect.lean` | 22 | 0 | 22 | 15 / 15 |
| `lean/YangBounds/N4Large.lean` | 9 | 0 | 9 | 7 / 7 |
| `lean/YangBounds/N4Pencil.lean` | 12 | 0 | 12 | 17 / 17 |
| `lean/YangBounds/N4Quadric.lean` | 9 | 0 | 9 | 2 / 2 |
| `lean/YangBounds/N4Quotient.lean` | 37 | 0 | 37 | 16 / 19 |
| `lean/YangBounds/N4Relation.lean` | 13 | 0 | 13 | 37 / 37 |
| `lean/YangBounds/N4Short.lean` | 29 | 0 | 29 | 21 / 25 |
| `lean/YangBounds/N4Small.lean` | 6 | 0 | 6 | 22 / 22 |
| `lean/YangBounds/PlusOneBarrier.lean` | 30 | 0 | 30 | 13 / 29 |
| `lean/YangBounds/PlusOneBasis.lean` | 11 | 0 | 11 | 6 / 6 |
| `lean/YangBounds/PlusOneBudget.lean` | 11 | 0 | 11 | 8 / 10 |
| `lean/YangBounds/PlusOneDual.lean` | 45 | 1 | 46 | 33 / 47 |
| `lean/YangBounds/PlusOneEnd.lean` | 8 | 0 | 8 | 13 / 15 |
| `lean/YangBounds/PlusOneExclusion.lean` | 8 | 0 | 8 | 20 / 20 |
| `lean/YangBounds/PlusOneFrame.lean` | 36 | 0 | 36 | 21 / 24 |
| `lean/YangBounds/PlusOneGeneric.lean` | 42 | 0 | 42 | 9 / 18 |
| `lean/YangBounds/PlusOneLast.lean` | 34 | 0 | 34 | 20 / 27 |
| `lean/YangBounds/PlusOneNormal.lean` | 8 | 1 | 9 | 2 / 2 |
| `lean/YangBounds/PlusOneQuadric.lean` | 16 | 0 | 16 | 6 / 7 |
| `lean/YangBounds/PlusOneSlice.lean` | 15 | 0 | 15 | 8 / 9 |
| `lean/YangBounds/RectChain.lean` | 4 | 0 | 4 | 2 / 2 |
| `lean/YangBounds/RectEnd.lean` | 4 | 0 | 4 | 4 / 4 |
| `lean/YangBounds/RectEquality.lean` | 2 | 0 | 2 | 10 / 10 |
| `lean/YangBounds/RectFamily.lean` | 18 | 0 | 18 | 18 / 19 |
| `lean/YangBounds/RectGeneric.lean` | 10 | 0 | 10 | 2 / 2 |
| `lean/YangBounds/RectKern.lean` | 3 | 0 | 3 | 0 / 0 |
| `lean/YangBounds/SatzA444.lean` | 12 | 8 | 20 | 14 / 19 |
| `lean/YangBounds/SatzB444.lean` | 31 | 1 | 32 | 26 / 29 |
| `lean/YangBounds/SatzB444Final.lean` | 4 | 1 | 5 | 0 / 0 |
| `lean/YangBounds/SatzB444Poly.lean` | 21 | 0 | 21 | 9 / 9 |
| `lean/YangBounds/SatzC444Generisch.lean` | 50 | 1 | 51 | 10 / 15 |
| `lean/YangBounds/SatzC444Kern.lean` | 26 | 2 | 28 | 6 / 11 |
| `lean/YangBounds/SatzE444.lean` | 16 | 1 | 17 | 23 / 32 |
| `lean/YangBounds/SatzE444Buendel.lean` | 14 | 1 | 15 | 5 / 5 |
| `lean/YangBounds/SatzF444.lean` | 41 | 5 | 46 | 23 / 49 |
| `lean/YangBounds/SquareEnd.lean` | 2 | 0 | 2 | 1 / 1 |
| `lean/YangBounds/SquareEquality.lean` | 2 | 0 | 2 | 10 / 10 |
| `lean/YangBounds/SquareGeneric.lean` | 47 | 0 | 47 | 9 / 14 |
| `lean/YangBounds/SquareKern.lean` | 12 | 0 | 12 | 5 / 6 |
| `lean/YangBounds/SquareSymm.lean` | 8 | 0 | 8 | 2 / 3 |
| `lean/YangBounds/Statements.lean` | 3 | 6 | 9 | 0 / 1 |
| `lean/YangBounds/T425Generic.lean` | 19 | 0 | 19 | 18 / 18 |
| `lean/YangBounds/T425Rebase.lean` | 18 | 1 | 19 | 6 / 11 |
| `lean/YangBounds/T425Transfer.lean` | 9 | 0 | 9 | 6 / 6 |
| `lean/YangBounds/T425Transporter.lean` | 52 | 0 | 52 | 32 / 33 |
| `lean/YangBounds/Transponiert444.lean` | 42 | 3 | 45 | 13 / 34 |
| `lean/YangBounds/Upper4x2x4.lean` | 7 | 1 | 8 | 4 / 4 |
| `lean/YangBounds/YangN3Teil1.lean` | 8 | 9 | 17 | 2 / 3 |
| `lean/YangBounds/YangN3Teil2.lean` | 28 | 24 | 52 | 7 / 25 |
| `lean/YangBounds/YangN3Teil3.lean` | 7 | 64 | 71 | 5 / 74 |
| `lean/YangBounds/YangN4Haupt.lean` | 99 | 9 | 108 | 74 / 87 |
| `lean/YangBounds/YangN4Lemma13.lean` | 34 | 9 | 43 | 21 / 27 |
| `lean/YangBounds/Z425.lean` | 35 | 0 | 35 | 29 / 32 |
| `lean/YangBounds/Z425Alg.lean` | 5 | 0 | 5 | 0 / 0 |
| **Summe** | **1530** | **209** | **1739** | |

Nicht erreicht (17): `lean/YangBounds/CeilBound.lean`, `lean/YangBounds/ThreeThreeBalance.lean`, `lean/YangBounds/ThreeThreeChain.lean`, `lean/YangBounds/ThreeThreeClosure.lean`, `lean/YangBounds/ThreeThreeDichotomy.lean`, `lean/YangBounds/ThreeThreeEquality.lean`, `lean/YangBounds/ThreeThreeHalf.lean`, `lean/YangBounds/ThreeThreeLemmaA.lean`, `lean/YangBounds/ThreeThreeLemmaB.lean`, `lean/YangBounds/ThreeThreeLinkA.lean`, `lean/YangBounds/ThreeThreeLinkB.lean`, `lean/YangBounds/ThreeThreeLinkC.lean`, `lean/YangBounds/ThreeThreeRowsOne.lean`, `lean/YangBounds/ThreeThreeSmall.lean`, `lean/YangBounds/Upper3x2x6.lean`, `lean/YangBounds/Upper4x2x5.lean`, `lean/YangBounds/YangN3.lean`

### 4. `MatMulRank.three_three_plus_one_ge_five`

| Datei | benutzt | nicht benutzt | Deklarationen | Hilfskonstanten benutzt / alle |
|---|---:|---:|---:|---:|
| `lean/MatMulRank/Definitions.lean` | 7 | 0 | 7 | 0 / 13 |
| `lean/MatMulRank/Solution.lean` | 4 | 2 | 6 | 0 / 0 |
| `lean/MatMulRank/SolutionPlusOne.lean` | 1 | 4 | 5 | 0 / 6 |
| `lean/YangBounds/Basic.lean` | 15 | 1 | 16 | 3 / 18 |
| `lean/YangBounds/PlusOneBarrier.lean` | 2 | 28 | 30 | 0 / 29 |
| `lean/YangBounds/PlusOneBudget.lean` | 11 | 0 | 11 | 8 / 10 |
| `lean/YangBounds/PlusOneDual.lean` | 42 | 4 | 46 | 31 / 47 |
| `lean/YangBounds/PlusOneEnd.lean` | 5 | 3 | 8 | 6 / 15 |
| `lean/YangBounds/PlusOneFrame.lean` | 33 | 3 | 36 | 13 / 24 |
| `lean/YangBounds/PlusOneGeneric.lean` | 38 | 4 | 42 | 7 / 18 |
| `lean/YangBounds/PlusOneLast.lean` | 1 | 33 | 34 | 0 / 27 |
| `lean/YangBounds/PlusOneNormal.lean` | 3 | 6 | 9 | 0 / 2 |
| `lean/YangBounds/PlusOneQuadric.lean` | 3 | 13 | 16 | 3 / 7 |
| `lean/YangBounds/PlusOneSlice.lean` | 3 | 12 | 15 | 1 / 9 |
| `lean/YangBounds/SatzC444Generisch.lean` | 1 | 50 | 51 | 0 / 15 |
| `lean/YangBounds/SatzC444Kern.lean` | 11 | 17 | 28 | 0 / 11 |
| `lean/YangBounds/ThreeThreeBalance.lean` | 21 | 0 | 21 | 13 / 15 |
| `lean/YangBounds/ThreeThreeChain.lean` | 25 | 1 | 26 | 18 / 20 |
| `lean/YangBounds/ThreeThreeClosure.lean` | 32 | 0 | 32 | 24 / 27 |
| `lean/YangBounds/ThreeThreeDichotomy.lean` | 34 | 0 | 34 | 15 / 23 |
| `lean/YangBounds/ThreeThreeEquality.lean` | 9 | 0 | 9 | 24 / 25 |
| `lean/YangBounds/ThreeThreeHalf.lean` | 9 | 0 | 9 | 11 / 11 |
| `lean/YangBounds/ThreeThreeLemmaA.lean` | 38 | 1 | 39 | 16 / 19 |
| `lean/YangBounds/ThreeThreeLemmaB.lean` | 33 | 0 | 33 | 20 / 28 |
| `lean/YangBounds/ThreeThreeLinkA.lean` | 14 | 0 | 14 | 14 / 14 |
| `lean/YangBounds/ThreeThreeLinkB.lean` | 4 | 0 | 4 | 4 / 4 |
| `lean/YangBounds/ThreeThreeLinkC.lean` | 42 | 0 | 42 | 34 / 49 |
| `lean/YangBounds/ThreeThreeRowsOne.lean` | 12 | 0 | 12 | 13 / 20 |
| `lean/YangBounds/ThreeThreeSmall.lean` | 16 | 0 | 16 | 14 / 21 |
| `lean/YangBounds/YangN3Teil1.lean` | 8 | 9 | 17 | 2 / 3 |
| `lean/YangBounds/YangN3Teil2.lean` | 12 | 40 | 52 | 7 / 25 |
| `lean/YangBounds/YangN3Teil3.lean` | 3 | 68 | 71 | 0 / 74 |
| `lean/YangBounds/YangN4Haupt.lean` | 6 | 102 | 108 | 5 / 87 |
| **Summe** | **498** | **401** | **899** | |

Nicht erreicht (60): `lean/YangBounds/A425.lean`, `lean/YangBounds/Bilinear425.lean`, `lean/YangBounds/Bruecke444.lean`, `lean/YangBounds/C425End.lean`, `lean/YangBounds/C425Koszul.lean`, `lean/YangBounds/C425Satz.lean`, `lean/YangBounds/CeilBound.lean`, `lean/YangBounds/E425End.lean`, `lean/YangBounds/E425Profile.lean`, `lean/YangBounds/Endsatz444.lean`, `lean/YangBounds/Gleich444.lean`, `lean/YangBounds/Lemma13Prime.lean`, `lean/YangBounds/LemmaK444.lean`, `lean/YangBounds/LemmaP444.lean`, `lean/YangBounds/LemmaZ444.lean`, `lean/YangBounds/N4Barrier.lean`, `lean/YangBounds/N4Basis.lean`, `lean/YangBounds/N4Branch.lean`, `lean/YangBounds/N4Coupling.lean`, `lean/YangBounds/N4Defect.lean`, `lean/YangBounds/N4Large.lean`, `lean/YangBounds/N4Pencil.lean`, `lean/YangBounds/N4Quadric.lean`, `lean/YangBounds/N4Quotient.lean`, `lean/YangBounds/N4Relation.lean`, `lean/YangBounds/N4Short.lean`, `lean/YangBounds/N4Small.lean`, `lean/YangBounds/PlusOneBasis.lean`, `lean/YangBounds/PlusOneExclusion.lean`, `lean/YangBounds/RectChain.lean`, `lean/YangBounds/RectEnd.lean`, `lean/YangBounds/RectEquality.lean`, `lean/YangBounds/RectFamily.lean`, `lean/YangBounds/RectGeneric.lean`, `lean/YangBounds/RectKern.lean`, `lean/YangBounds/SatzA444.lean`, `lean/YangBounds/SatzB444.lean`, `lean/YangBounds/SatzB444Final.lean`, `lean/YangBounds/SatzB444Poly.lean`, `lean/YangBounds/SatzE444.lean`, `lean/YangBounds/SatzE444Buendel.lean`, `lean/YangBounds/SatzF444.lean`, `lean/YangBounds/SquareEnd.lean`, `lean/YangBounds/SquareEquality.lean`, `lean/YangBounds/SquareGeneric.lean`, `lean/YangBounds/SquareKern.lean`, `lean/YangBounds/SquareSymm.lean`, `lean/YangBounds/Statements.lean`, `lean/YangBounds/T425Generic.lean`, `lean/YangBounds/T425Rebase.lean`, `lean/YangBounds/T425Transfer.lean`, `lean/YangBounds/T425Transporter.lean`, `lean/YangBounds/Transponiert444.lean`, `lean/YangBounds/Upper3x2x6.lean`, `lean/YangBounds/Upper4x2x4.lean`, `lean/YangBounds/Upper4x2x5.lean`, `lean/YangBounds/YangN3.lean`, `lean/YangBounds/YangN4Lemma13.lean`, `lean/YangBounds/Z425.lean`, `lean/YangBounds/Z425Alg.lean`

### 5. `MatMulRank.rank_four_two_five_eq_32`

| Datei | benutzt | nicht benutzt | Deklarationen | Hilfskonstanten benutzt / alle |
|---|---:|---:|---:|---:|
| `lean/MatMulRank/Definitions.lean` | 7 | 0 | 7 | 0 / 13 |
| `lean/MatMulRank/Solution.lean` | 4 | 2 | 6 | 0 / 0 |
| `lean/MatMulRank/SolutionPlusOne.lean` | 1 | 4 | 5 | 0 / 6 |
| `lean/YangBounds/A425.lean` | 14 | 0 | 14 | 5 / 6 |
| `lean/YangBounds/Basic.lean` | 14 | 2 | 16 | 3 / 18 |
| `lean/YangBounds/Bilinear425.lean` | 27 | 0 | 27 | 21 / 28 |
| `lean/YangBounds/C425End.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/YangBounds/C425Koszul.lean` | 24 | 2 | 26 | 10 / 13 |
| `lean/YangBounds/C425Satz.lean` | 45 | 0 | 45 | 29 / 44 |
| `lean/YangBounds/E425End.lean` | 13 | 0 | 13 | 15 / 15 |
| `lean/YangBounds/E425Profile.lean` | 6 | 0 | 6 | 31 / 32 |
| `lean/YangBounds/Lemma13Prime.lean` | 6 | 6 | 12 | 3 / 8 |
| `lean/YangBounds/N4Barrier.lean` | 23 | 2 | 25 | 12 / 23 |
| `lean/YangBounds/N4Basis.lean` | 25 | 0 | 25 | 10 / 13 |
| `lean/YangBounds/N4Branch.lean` | 13 | 23 | 36 | 6 / 28 |
| `lean/YangBounds/N4Coupling.lean` | 21 | 6 | 27 | 10 / 22 |
| `lean/YangBounds/N4Defect.lean` | 7 | 15 | 22 | 1 / 15 |
| `lean/YangBounds/N4Quadric.lean` | 9 | 0 | 9 | 2 / 2 |
| `lean/YangBounds/N4Quotient.lean` | 37 | 0 | 37 | 16 / 19 |
| `lean/YangBounds/N4Relation.lean` | 1 | 12 | 13 | 2 / 37 |
| `lean/YangBounds/N4Short.lean` | 10 | 19 | 29 | 2 / 25 |
| `lean/YangBounds/RectFamily.lean` | 14 | 4 | 18 | 7 / 19 |
| `lean/YangBounds/RectGeneric.lean` | 9 | 1 | 10 | 2 / 2 |
| `lean/YangBounds/RectKern.lean` | 2 | 1 | 3 | 0 / 0 |
| `lean/YangBounds/SatzC444Generisch.lean` | 1 | 50 | 51 | 0 / 15 |
| `lean/YangBounds/SatzC444Kern.lean` | 11 | 17 | 28 | 0 / 11 |
| `lean/YangBounds/SquareGeneric.lean` | 34 | 13 | 47 | 7 / 14 |
| `lean/YangBounds/SquareKern.lean` | 1 | 11 | 12 | 0 / 6 |
| `lean/YangBounds/Statements.lean` | 2 | 7 | 9 | 0 / 1 |
| `lean/YangBounds/T425Generic.lean` | 19 | 0 | 19 | 18 / 18 |
| `lean/YangBounds/T425Rebase.lean` | 18 | 1 | 19 | 6 / 11 |
| `lean/YangBounds/T425Transfer.lean` | 9 | 0 | 9 | 6 / 6 |
| `lean/YangBounds/T425Transporter.lean` | 52 | 0 | 52 | 32 / 33 |
| `lean/YangBounds/Upper4x2x5.lean` | 7 | 1 | 8 | 6 / 6 |
| `lean/YangBounds/YangN3Teil1.lean` | 8 | 9 | 17 | 2 / 3 |
| `lean/YangBounds/YangN3Teil2.lean` | 28 | 24 | 52 | 7 / 25 |
| `lean/YangBounds/YangN3Teil3.lean` | 7 | 64 | 71 | 5 / 74 |
| `lean/YangBounds/YangN4Haupt.lean` | 99 | 9 | 108 | 74 / 87 |
| `lean/YangBounds/YangN4Lemma13.lean` | 34 | 9 | 43 | 21 / 27 |
| `lean/YangBounds/Z425.lean` | 35 | 0 | 35 | 29 / 32 |
| `lean/YangBounds/Z425Alg.lean` | 5 | 0 | 5 | 0 / 0 |
| **Summe** | **703** | **314** | **1017** | |

Nicht erreicht (52): `lean/YangBounds/Bruecke444.lean`, `lean/YangBounds/CeilBound.lean`, `lean/YangBounds/Endsatz444.lean`, `lean/YangBounds/Gleich444.lean`, `lean/YangBounds/LemmaK444.lean`, `lean/YangBounds/LemmaP444.lean`, `lean/YangBounds/LemmaZ444.lean`, `lean/YangBounds/N4Large.lean`, `lean/YangBounds/N4Pencil.lean`, `lean/YangBounds/N4Small.lean`, `lean/YangBounds/PlusOneBarrier.lean`, `lean/YangBounds/PlusOneBasis.lean`, `lean/YangBounds/PlusOneBudget.lean`, `lean/YangBounds/PlusOneDual.lean`, `lean/YangBounds/PlusOneEnd.lean`, `lean/YangBounds/PlusOneExclusion.lean`, `lean/YangBounds/PlusOneFrame.lean`, `lean/YangBounds/PlusOneGeneric.lean`, `lean/YangBounds/PlusOneLast.lean`, `lean/YangBounds/PlusOneNormal.lean`, `lean/YangBounds/PlusOneQuadric.lean`, `lean/YangBounds/PlusOneSlice.lean`, `lean/YangBounds/RectChain.lean`, `lean/YangBounds/RectEnd.lean`, `lean/YangBounds/RectEquality.lean`, `lean/YangBounds/SatzA444.lean`, `lean/YangBounds/SatzB444.lean`, `lean/YangBounds/SatzB444Final.lean`, `lean/YangBounds/SatzB444Poly.lean`, `lean/YangBounds/SatzE444.lean`, `lean/YangBounds/SatzE444Buendel.lean`, `lean/YangBounds/SatzF444.lean`, `lean/YangBounds/SquareEnd.lean`, `lean/YangBounds/SquareEquality.lean`, `lean/YangBounds/SquareSymm.lean`, `lean/YangBounds/ThreeThreeBalance.lean`, `lean/YangBounds/ThreeThreeChain.lean`, `lean/YangBounds/ThreeThreeClosure.lean`, `lean/YangBounds/ThreeThreeDichotomy.lean`, `lean/YangBounds/ThreeThreeEquality.lean`, `lean/YangBounds/ThreeThreeHalf.lean`, `lean/YangBounds/ThreeThreeLemmaA.lean`, `lean/YangBounds/ThreeThreeLemmaB.lean`, `lean/YangBounds/ThreeThreeLinkA.lean`, `lean/YangBounds/ThreeThreeLinkB.lean`, `lean/YangBounds/ThreeThreeLinkC.lean`, `lean/YangBounds/ThreeThreeRowsOne.lean`, `lean/YangBounds/ThreeThreeSmall.lean`, `lean/YangBounds/Transponiert444.lean`, `lean/YangBounds/Upper3x2x6.lean`, `lean/YangBounds/Upper4x2x4.lean`, `lean/YangBounds/YangN3.lean`

## Programm

`.github/scripts/s17_dependencies.lean.txt`, unverändert:

```lean
/-
S17-01: dependency list of the five theorems of the stage-17 solution file
`MatMulRank/SolutionPlusOne.lean` (protocol 0.21, section 3, stage 17, "Schlusslauf"). Run from
lean/ after `lake build`, from a copy with the extension `.lean`:

    cp ../.github/scripts/s17_dependencies.lean.txt /tmp/s17_dependencies.lean
    lake env lean /tmp/s17_dependencies.lean

The program only reads the environment that Lean builds from the import below. It changes
no Lean file and adds no declaration. It is `.github/scripts/s16_dependencies.lean.txt`
(stage 16, unchanged) with a different import and the five start constants of stage 17; the
closure and the counting are the same. It imports `MatMulRank.SolutionPlusOne` and no other
statement or solution file. Its output is the source of `lean/prosa/s17_abhaengigkeiten.md`,
which is written in the final run of stage 17.

1. Closure. Starting from each start constant, the program follows every constant that occurs
   in the type or the value of a constant (definitions, theorems, opaque constants; for
   `Expr.proj` also the structure name), and stops at constants that are not declared in a
   module of `YangBounds` or `MatMulRank` (Lean core, Mathlib). Constants of Lean core or
   Mathlib cannot refer to project constants, so nothing below them is lost.
2. Counting. "Declaration" means a constant of a project module whose name (for private names:
   the user-facing name) is not internal (`Name.isInternal`), that is not an auxiliary
   recursor, `noConfusion`, recursor (`recInfo`) or matcher (`isMatcherCore`), and that has a
   source range in the declaration-range table (`findDeclarationRanges?`). Equation lemmas,
   `_proof_` and similar generated constants are thus not counted; they are counted
   separately as "auxiliary".
3. Output: per start constant, one block per module (file) the theorem reaches, ordered by
   module name, with the counts and the used declarations; then the number of project modules
   loaded and not reached.
-/
import Lean
import MatMulRank.SolutionPlusOne

open Lean Meta

/-- Module of a constant, if it is declared in a project module. -/
def projectModule? (env : Environment) (n : Name) : Option Name := do
  let idx ← env.getModuleIdxFor? n
  let mod ← env.allImportedModuleNames[idx]?
  if mod.getRoot == `YangBounds || mod.getRoot == `MatMulRank then some mod else none

def moduleFile (mod : Name) : String :=
  "lean/" ++ (mod.toString.replace "." "/") ++ ".lean"

/-- Constants occurring in an expression, including structure names of projections. -/
def exprConsts (e : Expr) : MetaM NameSet := do
  let acc ← IO.mkRef ({} : NameSet)
  forEachExpr e fun x => do
    match x with
    | .const n _ => acc.modify (·.insert n)
    | .proj t _ _ => acc.modify (·.insert t)
    | _ => pure ()
  acc.get

def constExprs (ci : ConstantInfo) : List Expr :=
  match ci with
  | .defnInfo v => [v.type, v.value]
  | .thmInfo v => [v.type, v.value]
  | .opaqueInfo v => [v.type, v.value]
  | other => [other.type]

def userName (n : Name) : Name := (privateToUserName? n).getD n

def isCounted (n : Name) : MetaM Bool := do
  let env ← getEnv
  if (userName n).isInternal then return false
  if isAuxRecursor env n || isNoConfusion env n then return false
  if let some (.recInfo _) := env.find? n then return false
  if isMatcherCore env n then return false
  return (← findDeclarationRanges? n).isSome

def startConsts : List Name :=
  [`MatMulRank.yang_plus_one_all, `MatMulRank.stapleton_plus_one_all,
   `MatMulRank.plus_one_bundle, `MatMulRank.three_three_plus_one_ge_five,
   `MatMulRank.rank_four_two_five_eq_32]

def depsOne (startConst : Name) : MetaM Unit := do
  let env ← getEnv
  unless env.contains startConst do
    throwError "start constant {startConst} not found"
  -- 1. closure over project constants
  let mut visited : NameSet := {}
  let mut stack : Array Name := #[startConst]
  let mut nThm := 0
  while !stack.isEmpty do
    let n := stack.back!
    stack := stack.pop
    if visited.contains n then continue
    if (projectModule? env n).isNone then continue
    visited := visited.insert n
    let some ci := env.find? n | throwError "constant {n} has no ConstantInfo"
    if ci.isTheorem then
      nThm := nThm + 1
    for e in constExprs ci do
      for c in (← exprConsts e).toList do
        unless visited.contains c do
          stack := stack.push c
  -- 2. all project constants, by module
  let mut byMod : Std.HashMap Name (Array Name) := {}
  for (n, _) in env.constants.map₁.toList do
    if let some mod := projectModule? env n then
      byMod := byMod.insert mod ((byMod.getD mod #[]).push n)
  let usedMods := ((visited.toList.filterMap (projectModule? env)).eraseDups).toArray.qsort
    (fun a b => a.toString < b.toString)
  let projMods := env.allImportedModuleNames.filter
    (fun m => m.getRoot == `YangBounds || m.getRoot == `MatMulRank)
  IO.println s!"DEPS-START|{startConst}"
  IO.println s!"DEPS-CLOSURE|{startConst}|project constants reached={visited.size}|theorems among them={nThm}"
  let mut totUsed := 0
  let mut totUnused := 0
  for mod in usedMods do
    let all := (byMod.getD mod #[]).qsort (fun a b => a.toString < b.toString)
    let mut used : Array Name := #[]
    let mut unused := 0
    let mut auxUsed := 0
    let mut auxAll := 0
    for n in all do
      if ← isCounted n then
        if visited.contains n then used := used.push n else unused := unused + 1
      else
        auxAll := auxAll + 1
        if visited.contains n then auxUsed := auxUsed + 1
    totUsed := totUsed + used.size
    totUnused := totUnused + unused
    IO.println s!"DEPS-FILE|{startConst}|{moduleFile mod}|used={used.size}|unused={unused}|declarations={used.size + unused}|auxiliary used={auxUsed} of {auxAll}"
    for n in used do
      IO.println s!"DEPS-DECL|{startConst}|{moduleFile mod}|{userName n}"
  let notReached := projMods.filter (fun m => !usedMods.contains m)
  IO.println s!"DEPS-MODULES|{startConst}|project modules loaded={projMods.size}|reached={usedMods.size}|not reached={notReached.size}"
  for m in notReached.qsort (fun a b => a.toString < b.toString) do
    IO.println s!"DEPS-NOT-REACHED|{startConst}|{moduleFile m}"
  IO.println s!"DEPS-TOTAL|{startConst}|used={totUsed}|unused={totUnused}"
  IO.println s!"DEPS-END|{startConst}"

def depsMain : MetaM Unit := do
  for c in startConsts do
    depsOne c
  IO.println "DEPS-ALL-END"

-- As in stage 16: no heartbeat limit for the one command that runs all start constants.
set_option maxHeartbeats 0 in
#eval depsMain
```
