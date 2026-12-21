# Abhängigkeitsliste des Satzes der Stufe 18

Auftrag S18-06 (Stufe 18), Schritt 6, nach dem Muster von `lean/prosa/s17_abhaengigkeiten.md`. Diese Datei setzt keinen Status und ändert keine Lean-Datei.

## Herkunft

- Satz: `MatMulRank.rank_three_two_nine_eq_45_all` in `lean/MatMulRank/SolutionRankNine.lean`.
- Erzeugt von Lean: Programm `.github/scripts/s18_dependencies.lean.txt` aus S18-01 (SHA-256 `fa9441700fb774654d1de9f8c2f7e0a2bebeceb12ea0aee91088dabcfd624556`, Wortlaut unten), als Kopie mit der Endung `.lean` ausgeführt mit `lake env lean` in `lean/` nach `lake build`, Lean `v4.36.0`, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` laut `lean/lake-manifest.json`. Es importiert `MatMulRank.SolutionRankNine` und keine andere Aussagen- oder Lösungsdatei; der Workflow-Schritt bricht sonst ab.
- Lauf: Workflow „Second run (fresh build + lean4checker)“ (`.github/workflows/zweitlauf.yml`), Lauf 50712901123, Job 156519185640 („Fresh build, lean4checker, axioms“), Schritt „Dependency list of the stage 18 theorem (S18-01)“ (04:36:44 bis 04:36:52 UTC), geprüfter Commit `9a61d1eb2b9d934271d58f07184fea7539b8a1ef`, der Commit des Schlusslaufs (Kopf von `stufe18` nach dem Merge von Pull Request 1786). Lauf und Job sind „success“. Die Zeilen `CHECKED COMMIT` und `program sha256` im Log nennen denselben Commit und denselben SHA-256 wie oben.
- Übertragen: Die Zeilen `DEPS-…` stammen aus dem Job-Log (abgerufen über die REST-Schnittstelle von GitHub, Zeitstempel je Zeile entfernt). Das Artefakt `s18-dependencies` (17516 Byte, nicht abgelaufen) war aus der Arbeitsumgebung nicht abrufbar: Der Blob-Speicher, auf den GitHub weiterleitet, ist im Netz dieser Sitzung nicht freigegeben (Proxy 403), wie in S17-05. Ein Skript hat die Tabellen und Listen unten aus den Zeilen `DEPS-CLOSURE`, `DEPS-FILE`, `DEPS-DECL`, `DEPS-MODULES`, `DEPS-NOT-REACHED` und `DEPS-TOTAL` gebaut, ohne Zahlen oder Namen zu ändern. Es hat dabei geprüft:
  - Die Zeile `DEPS-ALL-END` ist vorhanden.
  - Je Datei ist die Zahl der Zeilen `DEPS-DECL` gleich `used`, und `used + unused` ist gleich `declarations`.
  - Die Summen sind gleich `DEPS-TOTAL`.
  - Die Zahl der erreichten und nicht erreichten Dateien ist gleich `DEPS-MODULES`; zusammen ergeben sie die 130 geladenen Projektmodule.
  - Jede der 31 in Stufe 18 portierten Dateien (Zeilen `PORT-COMPARE-S18` des Lean build 50712901122 auf demselben Commit) ist geladen.

## Was gezählt wird

- **Abhängigkeit:** Vom Satz aus folgt das Programm jeder Konstanten, die im Typ oder im Wert (Definitionen, Sätze, opake Konstanten; bei `Expr.proj` auch der Strukturname) einer schon erreichten Konstanten vorkommt. Es hält an Konstanten, die nicht in einem Modul von `YangBounds` oder `MatMulRank` stehen (Lean-Kern, Mathlib); diese können nicht auf Projektkonstanten verweisen.
- **Deklaration:** eine Konstante eines Projektmoduls, deren Name (bei privaten Namen der Benutzername) nicht intern ist, die kein Hilfsrekursor, kein `noConfusion`, kein Rekursor und kein Matcher ist und die eine Quelltextstelle hat (`findDeclarationRanges?`). Erzeugte Konstanten wie Gleichungslemmata oder `_proof_` zählen als **Hilfskonstanten** und stehen getrennt.
- **benutzt** heißt: erreicht; **nicht benutzt**: Deklaration der Datei, die nicht erreicht wird. Dateien, aus denen der Satz keine Konstante erreicht, stehen in der Liste „nicht erreicht“. Geladen sind die 130 Projektmodule, die `MatMulRank.SolutionRankNine` importiert.

## Übersicht

Die Zahlen aus `DEPS-CLOSURE`, `DEPS-MODULES` und `DEPS-TOTAL`.

| Satz | Projektkonstanten erreicht | davon Sätze | Dateien geladen | erreicht | nicht erreicht | benutzte Deklarationen | nicht benutzte Deklarationen (in erreichten Dateien) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `MatMulRank.rank_three_two_nine_eq_45_all` | 2492 | 2052 | 130 | 92 | 38 | 1684 | 905 |

Dieselben Zahlen hatte S18-01 auf `f6c95e1b` gemeldet (2492, 2052; 130, 92, 38).

## Die 31 portierten Dateien

Von den 31 portierten Dateien erreicht der Satz 30; nicht erreicht: `lean/YangBounds/SmallRanks.lean`. Sie ist geladen, weil `lean/YangBounds/SmallRanksNine.lean` sie importiert, aber der Satz erreicht keine ihrer Deklarationen. S18-01 hat das schon gemeldet (`lean/prosa/s18_01_portierung.md`, Abschnitt 2); portiert ist sie, weil der Bau von `SmallRanksNine.lean` sie braucht.

| Datei | Quelle | benutzt | nicht benutzt | Deklarationen | Hilfskonstanten benutzt / alle |
|---|---|---:|---:|---:|---:|
| `lean/YangBounds/NineShortAnyChar.lean` | `erkundung/steigung-150-31/lean/paket-11/NineShortAnyChar.lean` | 5 | 1 | 6 | 7 / 8 |
| `lean/YangBounds/RankNineAllO.lean` | `erkundung/steigung-150-31/lean/paket-a9-o/RankNineAllO.lean` | 2 | 1 | 3 | 0 / 0 |
| `lean/YangBounds/RigidBlockD.lean` | `erkundung/steigung-150-31/lean/paket-a9-d/RigidBlockD.lean` | 46 | 16 | 62 | 18 / 35 |
| `lean/YangBounds/RigidContractE.lean` | `erkundung/steigung-150-31/lean/paket-a9-e/RigidContractE.lean` | 44 | 6 | 50 | 21 / 34 |
| `lean/YangBounds/RigidCountJ.lean` | `erkundung/steigung-150-31/lean/paket-a9-j/RigidCountJ.lean` | 14 | 2 | 16 | 7 / 14 |
| `lean/YangBounds/RigidCubicE.lean` | `erkundung/steigung-150-31/lean/paket-a9-e/RigidCubicE.lean` | 19 | 6 | 25 | 8 / 20 |
| `lean/YangBounds/RigidCubicsM.lean` | `erkundung/steigung-150-31/lean/paket-a9-m/RigidCubicsM.lean` | 63 | 9 | 72 | 11 / 37 |
| `lean/YangBounds/RigidDefectG.lean` | `erkundung/steigung-150-31/lean/paket-a9-g/RigidDefectG.lean` | 20 | 3 | 23 | 3 / 11 |
| `lean/YangBounds/RigidFrameA.lean` | `erkundung/steigung-150-31/lean/paket-a9-a/RigidFrameA.lean` | 39 | 6 | 45 | 10 / 19 |
| `lean/YangBounds/RigidG0H.lean` | `erkundung/steigung-150-31/lean/paket-a9-h/RigidG0H.lean` | 34 | 9 | 43 | 14 / 24 |
| `lean/YangBounds/RigidIncidenceG.lean` | `erkundung/steigung-150-31/lean/paket-a9-g/RigidIncidenceG.lean` | 32 | 2 | 34 | 46 / 50 |
| `lean/YangBounds/RigidLiftE.lean` | `erkundung/steigung-150-31/lean/paket-a9-e/RigidLiftE.lean` | 9 | 7 | 16 | 6 / 14 |
| `lean/YangBounds/RigidLineJ.lean` | `erkundung/steigung-150-31/lean/paket-a9-j/RigidLineJ.lean` | 11 | 4 | 15 | 3 / 18 |
| `lean/YangBounds/RigidMeetJ.lean` | `erkundung/steigung-150-31/lean/paket-a9-j/RigidMeetJ.lean` | 11 | 6 | 17 | 3 / 11 |
| `lean/YangBounds/RigidNormalC.lean` | `erkundung/steigung-150-31/lean/paket-a9-c/RigidNormalC.lean` | 42 | 17 | 59 | 16 / 38 |
| `lean/YangBounds/RigidOrbitK.lean` | `erkundung/steigung-150-31/lean/paket-a9-k/RigidOrbitK.lean` | 8 | 4 | 12 | 4 / 10 |
| `lean/YangBounds/RigidOuterL.lean` | `erkundung/steigung-150-31/lean/paket-a9-l/RigidOuterL.lean` | 16 | 3 | 19 | 10 / 24 |
| `lean/YangBounds/RigidPlanesL.lean` | `erkundung/steigung-150-31/lean/paket-a9-l/RigidPlanesL.lean` | 56 | 9 | 65 | 26 / 47 |
| `lean/YangBounds/RigidQuadricM.lean` | `erkundung/steigung-150-31/lean/paket-a9-m/RigidQuadricM.lean` | 8 | 4 | 12 | 2 / 9 |
| `lean/YangBounds/RigidQuarticG.lean` | `erkundung/steigung-150-31/lean/paket-a9-g/RigidQuarticG.lean` | 93 | 6 | 99 | 44 / 64 |
| `lean/YangBounds/RigidQuotF2.lean` | `erkundung/steigung-150-31/lean/paket-a9-f2/RigidQuotF2.lean` | 32 | 11 | 43 | 19 / 34 |
| `lean/YangBounds/RigidRanksI.lean` | `erkundung/steigung-150-31/lean/paket-a9-i/RigidRanksI.lean` | 37 | 7 | 44 | 22 / 28 |
| `lean/YangBounds/RigidRowD.lean` | `erkundung/steigung-150-31/lean/paket-a9-d/RigidRowD.lean` | 75 | 25 | 100 | 27 / 54 |
| `lean/YangBounds/RigidSingularI.lean` | `erkundung/steigung-150-31/lean/paket-a9-i/RigidSingularI.lean` | 19 | 8 | 27 | 9 / 19 |
| `lean/YangBounds/RigidSliceK.lean` | `erkundung/steigung-150-31/lean/paket-a9-k/RigidSliceK.lean` | 53 | 6 | 59 | 21 / 28 |
| `lean/YangBounds/RigidSupportI.lean` | `erkundung/steigung-150-31/lean/paket-a9-i/RigidSupportI.lean` | 8 | 5 | 13 | 11 / 17 |
| `lean/YangBounds/RigidWitnessB.lean` | `erkundung/steigung-150-31/lean/paket-a9-b/RigidWitnessB.lean` | 38 | 11 | 49 | 24 / 46 |
| `lean/YangBounds/SmallRanks.lean` | `erkundung/steigung-150-31/lean/paket-5/SmallRanks.lean` | — | — | — | nicht erreicht |
| `lean/YangBounds/SmallRanksNine.lean` | `erkundung/steigung-150-31/lean/paket-7/SmallRanksNine.lean` | 5 | 0 | 5 | 11 / 11 |
| `lean/YangBounds/TorusBoundN.lean` | `erkundung/steigung-150-31/lean/paket-a9-n/TorusBoundN.lean` | 10 | 5 | 15 | 1 / 8 |
| `lean/YangBounds/TorusCoreN.lean` | `erkundung/steigung-150-31/lean/paket-a9-n/TorusCoreN.lean` | 13 | 1 | 14 | 1 / 3 |
| **Summe** | | **862** | **200** | **1062** | |

## Dateien

Die Zahlen jeder Zeile stehen so in der Zeile `DEPS-FILE` der Datei. Portierte Dateien sind mit * markiert.

| Datei | benutzt | nicht benutzt | Deklarationen | Hilfskonstanten benutzt / alle |
|---|---:|---:|---:|---:|
| `lean/MatMulRank/Definitions.lean` | 7 | 0 | 7 | 0 / 13 |
| `lean/MatMulRank/Solution.lean` | 4 | 2 | 6 | 0 / 0 |
| `lean/MatMulRank/SolutionRankNine.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/YangBounds/Basic.lean` | 14 | 2 | 16 | 4 / 18 |
| `lean/YangBounds/CeilBound.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/YangBounds/Fam3J30.lean` | 1 | 2 | 3 | 0 / 1 |
| `lean/YangBounds/Fam3K1.lean` | 2 | 0 | 2 | 0 / 0 |
| `lean/YangBounds/Fam3K2.lean` | 1 | 0 | 1 | 8 / 8 |
| `lean/YangBounds/Fam3K3.lean` | 10 | 0 | 10 | 9 / 10 |
| `lean/YangBounds/FamBasics.lean` | 6 | 10 | 16 | 1 / 10 |
| `lean/YangBounds/FamBrent.lean` | 3 | 0 | 3 | 2 / 2 |
| `lean/YangBounds/FamDefs.lean` | 7 | 0 | 7 | 6 / 7 |
| `lean/YangBounds/FamDelta.lean` | 1 | 0 | 1 | 2 / 3 |
| `lean/YangBounds/FamFrame.lean` | 1 | 1 | 2 | 0 / 2 |
| `lean/YangBounds/FamV0.lean` | 6 | 7 | 13 | 3 / 6 |
| `lean/YangBounds/K327APoints.lean` | 8 | 0 | 8 | 1 / 3 |
| `lean/YangBounds/K327Basics.lean` | 3 | 3 | 6 | 0 / 3 |
| `lean/YangBounds/K327Brent.lean` | 2 | 3 | 5 | 0 / 1 |
| `lean/YangBounds/K327Decomp.lean` | 10 | 3 | 13 | 2 / 4 |
| `lean/YangBounds/K327Defs.lean` | 28 | 8 | 36 | 16 / 26 |
| `lean/YangBounds/K327Fibers.lean` | 17 | 0 | 17 | 2 / 4 |
| `lean/YangBounds/K327LemmaA.lean` | 1 | 0 | 1 | 5 / 5 |
| `lean/YangBounds/K327Operators.lean` | 7 | 1 | 8 | 9 / 14 |
| `lean/YangBounds/K327PairForms.lean` | 12 | 0 | 12 | 0 / 0 |
| `lean/YangBounds/K327SatzG.lean` | 7 | 1 | 8 | 8 / 30 |
| `lean/YangBounds/K327Scale.lean` | 7 | 0 | 7 | 3 / 7 |
| `lean/YangBounds/K327Spaces.lean` | 0 | 15 | 15 | 1 / 10 |
| `lean/YangBounds/NineShortAnyChar.lean` * | 5 | 1 | 6 | 7 / 8 |
| `lean/YangBounds/R328D.lean` | 6 | 6 | 12 | 3 / 5 |
| `lean/YangBounds/R328Defs.lean` | 9 | 1 | 10 | 8 / 8 |
| `lean/YangBounds/R328Fasern.lean` | 7 | 3 | 10 | 2 / 17 |
| `lean/YangBounds/R328Raeume.lean` | 1 | 3 | 4 | 0 / 2 |
| `lean/YangBounds/RankNineAllO.lean` * | 2 | 1 | 3 | 0 / 0 |
| `lean/YangBounds/RigidBlockD.lean` * | 46 | 16 | 62 | 18 / 35 |
| `lean/YangBounds/RigidContractE.lean` * | 44 | 6 | 50 | 21 / 34 |
| `lean/YangBounds/RigidCountJ.lean` * | 14 | 2 | 16 | 7 / 14 |
| `lean/YangBounds/RigidCubicE.lean` * | 19 | 6 | 25 | 8 / 20 |
| `lean/YangBounds/RigidCubicsM.lean` * | 63 | 9 | 72 | 11 / 37 |
| `lean/YangBounds/RigidDefectG.lean` * | 20 | 3 | 23 | 3 / 11 |
| `lean/YangBounds/RigidFrameA.lean` * | 39 | 6 | 45 | 10 / 19 |
| `lean/YangBounds/RigidG0H.lean` * | 34 | 9 | 43 | 14 / 24 |
| `lean/YangBounds/RigidIncidenceG.lean` * | 32 | 2 | 34 | 46 / 50 |
| `lean/YangBounds/RigidLiftE.lean` * | 9 | 7 | 16 | 6 / 14 |
| `lean/YangBounds/RigidLineJ.lean` * | 11 | 4 | 15 | 3 / 18 |
| `lean/YangBounds/RigidMeetJ.lean` * | 11 | 6 | 17 | 3 / 11 |
| `lean/YangBounds/RigidNormalC.lean` * | 42 | 17 | 59 | 16 / 38 |
| `lean/YangBounds/RigidOrbitK.lean` * | 8 | 4 | 12 | 4 / 10 |
| `lean/YangBounds/RigidOuterL.lean` * | 16 | 3 | 19 | 10 / 24 |
| `lean/YangBounds/RigidPlanesL.lean` * | 56 | 9 | 65 | 26 / 47 |
| `lean/YangBounds/RigidQuadricM.lean` * | 8 | 4 | 12 | 2 / 9 |
| `lean/YangBounds/RigidQuarticG.lean` * | 93 | 6 | 99 | 44 / 64 |
| `lean/YangBounds/RigidQuotF2.lean` * | 32 | 11 | 43 | 19 / 34 |
| `lean/YangBounds/RigidRanksI.lean` * | 37 | 7 | 44 | 22 / 28 |
| `lean/YangBounds/RigidRowD.lean` * | 75 | 25 | 100 | 27 / 54 |
| `lean/YangBounds/RigidSingularI.lean` * | 19 | 8 | 27 | 9 / 19 |
| `lean/YangBounds/RigidSliceK.lean` * | 53 | 6 | 59 | 21 / 28 |
| `lean/YangBounds/RigidSupportI.lean` * | 8 | 5 | 13 | 11 / 17 |
| `lean/YangBounds/RigidWitnessB.lean` * | 38 | 11 | 49 | 24 / 46 |
| `lean/YangBounds/S4BedingterAusschluss.lean` | 20 | 22 | 42 | 5 / 20 |
| `lean/YangBounds/S8KppAnwendung.lean` | 7 | 1 | 8 | 2 / 4 |
| `lean/YangBounds/S8KppDimBound.lean` | 12 | 1 | 13 | 8 / 8 |
| `lean/YangBounds/SlopeBrentFixed.lean` | 42 | 4 | 46 | 14 / 21 |
| `lean/YangBounds/SlopeBrentMoving.lean` | 35 | 15 | 50 | 9 / 31 |
| `lean/YangBounds/SlopeConstantInputs.lean` | 69 | 19 | 88 | 13 / 55 |
| `lean/YangBounds/SlopeDimensions.lean` | 11 | 3 | 14 | 8 / 21 |
| `lean/YangBounds/SlopeErrorSpace.lean` | 8 | 16 | 24 | 4 / 19 |
| `lean/YangBounds/SlopeFiberK52.lean` | 17 | 17 | 34 | 6 / 34 |
| `lean/YangBounds/SlopeFifteen.lean` | 7 | 87 | 94 | 4 / 430 |
| `lean/YangBounds/SlopeFrame.lean` | 24 | 1 | 25 | 5 / 27 |
| `lean/YangBounds/SlopeGrowth.lean` | 9 | 3 | 12 | 9 / 14 |
| `lean/YangBounds/SlopeGrowthTwo.lean` | 16 | 4 | 20 | 19 / 27 |
| `lean/YangBounds/SlopeHasse.lean` | 51 | 11 | 62 | 11 / 33 |
| `lean/YangBounds/SlopeMovingRelations1.lean` | 1 | 43 | 44 | 1 / 27 |
| `lean/YangBounds/SlopePolynomial.lean` | 9 | 7 | 16 | 4 / 21 |
| `lean/YangBounds/SlopeQuadratic.lean` | 73 | 3 | 76 | 31 / 43 |
| `lean/YangBounds/SlopeQuadraticBound.lean` | 3 | 0 | 3 | 6 / 6 |
| `lean/YangBounds/SlopeQuadraticReturn.lean` | 1 | 48 | 49 | 0 / 34 |
| `lean/YangBounds/SlopeQuotientKappa.lean` | 2 | 40 | 42 | 0 / 28 |
| `lean/YangBounds/SlopeRestProfiles.lean` | 4 | 44 | 48 | 1 / 489 |
| `lean/YangBounds/SlopeSixteen.lean` | 41 | 133 | 174 | 41 / 238 |
| `lean/YangBounds/SlopeSixteenCharTwoClose.lean` | 15 | 43 | 58 | 14 / 87 |
| `lean/YangBounds/SlopeSixtyThreeCharTwo.lean` | 7 | 6 | 13 | 6 / 14 |
| `lean/YangBounds/SlopeTwentyOne.lean` | 4 | 43 | 47 | 0 / 159 |
| `lean/YangBounds/SmallRanksNine.lean` * | 5 | 0 | 5 | 11 / 11 |
| `lean/YangBounds/TorusBoundN.lean` * | 10 | 5 | 15 | 1 / 8 |
| `lean/YangBounds/TorusCoreN.lean` * | 13 | 1 | 14 | 1 / 3 |
| `lean/YangBounds/Upper3x2x6.lean` | 6 | 2 | 8 | 4 / 4 |
| `lean/YangBounds/Upper3x2x9.lean` | 9 | 2 | 11 | 6 / 6 |
| `lean/YangBounds/YangN3.lean` | 5 | 0 | 5 | 2 / 2 |
| `lean/YangBounds/YangN3Teil1.lean` | 13 | 4 | 17 | 2 / 3 |
| `lean/YangBounds/YangN3Teil2.lean` | 48 | 4 | 52 | 19 / 25 |
| `lean/YangBounds/YangN3Teil3.lean` | 63 | 8 | 71 | 54 / 74 |
| **Summe** | **1684** | **905** | **2589** | |

### Nicht erreichte Projektdateien (38)

`lean/YangBounds/Bruecke444.lean`, `lean/YangBounds/Endsatz444.lean`, `lean/YangBounds/FamRestfall.lean`, `lean/YangBounds/Gleich444.lean`, `lean/YangBounds/K327CaseE2SatzR.lean`, `lean/YangBounds/K327CaseE2Shape.lean`, `lean/YangBounds/K327CaseE3SatzR.lean`, `lean/YangBounds/K327CaseE3Shape.lean`, `lean/YangBounds/K327Closing.lean`, `lean/YangBounds/K327Frame.lean`, `lean/YangBounds/K327Koszul.lean`, `lean/YangBounds/K327Restfall.lean`, `lean/YangBounds/K327SatzGM.lean`, `lean/YangBounds/K327VectorW.lean`, `lean/YangBounds/Lemma13Prime.lean`, `lean/YangBounds/LemmaK444.lean`, `lean/YangBounds/LemmaP444.lean`, `lean/YangBounds/LemmaZ444.lean`, `lean/YangBounds/SatzA444.lean`, `lean/YangBounds/SatzB444.lean`, `lean/YangBounds/SatzB444Final.lean`, `lean/YangBounds/SatzB444Poly.lean`, `lean/YangBounds/SatzC444Generisch.lean`, `lean/YangBounds/SatzC444Kern.lean`, `lean/YangBounds/SatzE444.lean`, `lean/YangBounds/SatzE444Buendel.lean`, `lean/YangBounds/SatzF444.lean`, `lean/YangBounds/SlopeKappa.lean`, `lean/YangBounds/SlopeOmega.lean`, `lean/YangBounds/SlopePairSpace.lean`, `lean/YangBounds/SlopeSixteenCharTwo.lean`, `lean/YangBounds/SlopeSixtyThree.lean`, `lean/YangBounds/SmallRanks.lean`, `lean/YangBounds/Statements.lean`, `lean/YangBounds/Transponiert444.lean`, `lean/YangBounds/Upper4x2x4.lean`, `lean/YangBounds/YangN4Haupt.lean`, `lean/YangBounds/YangN4Lemma13.lean`

## Benutzte Deklarationen, nach Dateien

Jede Deklaration aus `DEPS-DECL`, in der Reihenfolge der Ausgabe.

### `lean/MatMulRank/Definitions.lean` (7)

- `MatMulRank.BilinearAlgorithm`
- `MatMulRank.BilinearAlgorithm.alpha`
- `MatMulRank.BilinearAlgorithm.beta`
- `MatMulRank.BilinearAlgorithm.coeff`
- `MatMulRank.BilinearAlgorithm.correct`
- `MatMulRank.BilinearAlgorithm.mk`
- `MatMulRank.tensorRank`

### `lean/MatMulRank/Solution.lean` (4)

- `MatMulRank.BilinearAlgorithm.ofYangBounds`
- `MatMulRank.BilinearAlgorithm.toYangBounds`
- `MatMulRank.tensorRank_eq_yangBounds`
- `MatMulRank.tensorRank_set_nonempty`

### `lean/MatMulRank/SolutionRankNine.lean` (1)

- `MatMulRank.rank_three_two_nine_eq_45_all`

### `lean/YangBounds/Basic.lean` (14)

- `YangBounds.BilinearAlgorithm`
- `YangBounds.BilinearAlgorithm.alpha`
- `YangBounds.BilinearAlgorithm.beta`
- `YangBounds.BilinearAlgorithm.coeff`
- `YangBounds.BilinearAlgorithm.correct`
- `YangBounds.BilinearAlgorithm.mk`
- `YangBounds.entryForm`
- `YangBounds.exists_bilinearAlgorithm`
- `YangBounds.le_tensorRank_iff`
- `YangBounds.standardAlgorithm`
- `YangBounds.tensorRank`
- `YangBounds.tensorRank_attained`
- `YangBounds.tensorRank_le`
- `YangBounds.unitMatrix`

### `lean/YangBounds/CeilBound.lean` (1)

- `YangBounds.ceil_bound_iff`

### `lean/YangBounds/Fam3J30.lean` (1)

- `YangBounds.Fam3.j30_finrank_cube`

### `lean/YangBounds/Fam3K1.lean` (2)

- `YangBounds.Fam3.k1`
- `YangBounds.Fam3.k1_theta_identity`

### `lean/YangBounds/Fam3K2.lean` (1)

- `YangBounds.Fam3.k2`

### `lean/YangBounds/Fam3K3.lean` (10)

- `YangBounds.Fam3.jL`
- `YangBounds.Fam3.jL_apply`
- `YangBounds.Fam3.jL_injective`
- `YangBounds.Fam3.k3`
- `YangBounds.Fam3.mem_V0_J`
- `YangBounds.Fam3.piJ`
- `YangBounds.Fam3.piJ_eq`
- `YangBounds.Fam3.piJ_s_mem`
- `YangBounds.Fam3.piJ_u_mem`
- `YangBounds.Fam3.range_jL`

### `lean/YangBounds/FamBasics.lean` (6)

- `YangBounds.Fam.basics_aVec_zero`
- `YangBounds.Fam.basics_finrank_Jspace`
- `YangBounds.Fam.basics_linearIndependent`
- `YangBounds.Fam.basics_phi_eq`
- `YangBounds.Fam.basics_phi_zero`
- `YangBounds.Fam.scaled_basics_gen`

### `lean/YangBounds/FamBrent.lean` (3)

- `YangBounds.Fam.brent_groups_gen`
- `YangBounds.Fam.decomp_gen`
- `YangBounds.Fam.famBrent_qVec_linearIndependent`

### `lean/YangBounds/FamDefs.lean` (7)

- `YangBounds.Fam.V0`
- `YangBounds.Fam.cube`
- `YangBounds.Fam.delta`
- `YangBounds.Fam.delta_apply`
- `YangBounds.Fam.mem_cube`
- `YangBounds.Fam.omega12`
- `YangBounds.Fam.subP1`

### `lean/YangBounds/FamDelta.lean` (1)

- `YangBounds.Fam.delta_props`

### `lean/YangBounds/FamFrame.lean` (1)

- `YangBounds.Fam.frame_gen`

### `lean/YangBounds/FamV0.lean` (6)

- `YangBounds.Fam.famV0_V0_le_f0N`
- `YangBounds.Fam.famV0_f0N_le_J`
- `YangBounds.Fam.famV0_finrank_cube_ge`
- `YangBounds.Fam.famV0_finrank_ker_le`
- `YangBounds.Fam.famV0_mem_V0`
- `YangBounds.Fam.famV0_subP1_le`

### `lean/YangBounds/K327APoints.lean` (8)

- `YangBounds.K327.apoint_change`
- `YangBounds.K327.apoints_change_unit`
- `YangBounds.K327.apoints_coeffMat_change`
- `YangBounds.K327.apoints_form_outer`
- `YangBounds.K327.apoints_li_vecMul`
- `YangBounds.K327.apoints_point_iff`
- `YangBounds.K327.apoints_ratio_iff`
- `YangBounds.K327.apoints_scale_alpha_apply`

### `lean/YangBounds/K327Basics.lean` (3)

- `YangBounds.K327.emb_eq_sum`
- `YangBounds.K327.rank_eq_one_of_col`
- `YangBounds.K327.rank_eq_two_of_col`

### `lean/YangBounds/K327Brent.lean` (2)

- `YangBounds.K327.brent_W_bp`
- `YangBounds.K327.brent_mem_Kprime`

### `lean/YangBounds/K327Decomp.lean` (10)

- `YangBounds.K327.decomp_C`
- `YangBounds.K327.decomp_J_le_Kprime`
- `YangBounds.K327.decomp_Kprime_le_Kpp`
- `YangBounds.K327.decomp_Kprime_sup_span`
- `YangBounds.K327.decomp_W_Theta_eq_zero`
- `YangBounds.K327.decomp_W_bq_sum`
- `YangBounds.K327.decomp_W_surjective`
- `YangBounds.K327.decomp_aVec_zero`
- `YangBounds.K327.decomp_finrank_Kprime`
- `YangBounds.K327.decomp_mul_mem_Kpp`

### `lean/YangBounds/K327Defs.lean` (28)

- `YangBounds.K327.FiberProp`
- `YangBounds.K327.IsAModule`
- `YangBounds.K327.J30`
- `YangBounds.K327.KOn`
- `YangBounds.K327.Kpp`
- `YangBounds.K327.Om`
- `YangBounds.K327.Scaled`
- `YangBounds.K327.Theta`
- `YangBounds.K327.Theta_apply`
- `YangBounds.K327.Yset`
- `YangBounds.K327.aPoint`
- `YangBounds.K327.chi`
- `YangBounds.K327.coeffMat`
- `YangBounds.K327.fiber`
- `YangBounds.K327.fiberInd`
- `YangBounds.K327.fiberSet`
- `YangBounds.K327.jv`
- `YangBounds.K327.kappa`
- `YangBounds.K327.mem_J30`
- `YangBounds.K327.mem_KOn`
- `YangBounds.K327.onSet`
- `YangBounds.K327.onSet_apply`
- `YangBounds.K327.piv`
- `YangBounds.K327.pointOf`
- `YangBounds.K327.pr`
- `YangBounds.K327.scaleAlg`
- `YangBounds.K327.syzMap`
- `YangBounds.K327.syzMap_apply`

### `lean/YangBounds/K327Fibers.lean` (17)

- `YangBounds.K327.KOn_mono`
- `YangBounds.K327.ev_apply`
- `YangBounds.K327.ev_mul_mem`
- `YangBounds.K327.eval_lagr_other`
- `YangBounds.K327.eval_lagr_self`
- `YangBounds.K327.fiberInd_eq_ev`
- `YangBounds.K327.fiberInd_mul_mem`
- `YangBounds.K327.fiberInd_mul_mem_KOn`
- `YangBounds.K327.fiberInd_mul_of_mem_KOn`
- `YangBounds.K327.fiber_decomposition`
- `YangBounds.K327.finrank_biSup_eq_sum`
- `YangBounds.K327.iSupIndep_KOn_fiberSet`
- `YangBounds.K327.interpolation`
- `YangBounds.K327.lagr`
- `YangBounds.K327.onSet_eq_sum`
- `YangBounds.K327.sepCoord`
- `YangBounds.K327.sepCoord_ne`

### `lean/YangBounds/K327LemmaA.lean` (1)

- `YangBounds.K327.lemmaA_with_factor`

### `lean/YangBounds/K327Operators.lean` (7)

- `YangBounds.K327.KOnEquiv`
- `YangBounds.K327.finrank_KOn`
- `YangBounds.K327.mul_mem_KOn`
- `YangBounds.K327.onSet_mem_KOn`
- `YangBounds.K327.onSet_mul`
- `YangBounds.K327.onSet_of_mem_KOn`
- `YangBounds.K327.split_operators`

### `lean/YangBounds/K327PairForms.lean` (12)

- `YangBounds.K327.pairForms_case_indep`
- `YangBounds.K327.pairForms_case_rankOne`
- `YangBounds.K327.pairForms_col_ne_zero`
- `YangBounds.K327.pairForms_core`
- `YangBounds.K327.pairForms_eq_smul`
- `YangBounds.K327.pairForms_eq_smul_form`
- `YangBounds.K327.pairForms_isPolyFun_mulVec`
- `YangBounds.K327.pairForms_isPolyFun_sub`
- `YangBounds.K327.pairForms_linearIndependent`
- `YangBounds.K327.pairForms_parallel`
- `YangBounds.K327.pairForms_range_eq`
- `YangBounds.K327.pair_forms`

### `lean/YangBounds/K327SatzG.lean` (7)

- `YangBounds.K327.satzG_chi_of_mem`
- `YangBounds.K327.satzG_chi_of_not_mem`
- `YangBounds.K327.satzG_finrank_kOn`
- `YangBounds.K327.satzG_kOnEquiv`
- `YangBounds.K327.satzG_mem_Om`
- `YangBounds.K327.satzG_mem_Yset`
- `YangBounds.K327.satzG_mem_fiber`

### `lean/YangBounds/K327Scale.lean` (7)

- `YangBounds.K327.scale_coeffMat_smul`
- `YangBounds.K327.scale_diagInv`
- `YangBounds.K327.scale_diagInv_apply`
- `YangBounds.K327.scale_diagInv_ker`
- `YangBounds.K327.scale_f_apply`
- `YangBounds.K327.scale_props`
- `YangBounds.K327.scale_vec3`

### `lean/YangBounds/NineShortAnyChar.lean` (5)

- `YangBounds.NoCaseA`
- `YangBounds.nine_algorithm_length_bound_of_noCaseA`
- `YangBounds.nine_short_profile_any`
- `YangBounds.nine_short_scaled_caseA`
- `YangBounds.rank_3_2_9_of_noCaseA`

### `lean/YangBounds/R328D.lean` (6)

- `YangBounds.R328.Fl_fst`
- `YangBounds.R328.Gmap_apply`
- `YangBounds.R328.f0N_mul_mem_J`
- `YangBounds.R328.lVec_mul_b0_add_cLam`
- `YangBounds.R328.piN_apply`
- `YangBounds.R328.piNl_apply`

### `lean/YangBounds/R328Defs.lean` (9)

- `YangBounds.R328.Dsp`
- `YangBounds.R328.Fl`
- `YangBounds.R328.Gmap`
- `YangBounds.R328.Usp`
- `YangBounds.R328.cLam`
- `YangBounds.R328.lVec`
- `YangBounds.R328.lVec_mul_mem_J`
- `YangBounds.R328.piN`
- `YangBounds.R328.piNl`

### `lean/YangBounds/R328Fasern.lean` (7)

- `YangBounds.R328.KOn_Om_le_Kpp`
- `YangBounds.R328.fas_Om_eq`
- `YangBounds.R328.fas_Y_iff`
- `YangBounds.R328.fas_cover`
- `YangBounds.R328.fas_mem_Y_or_Om`
- `YangBounds.R328.fas_not_mem_Y_of_Om`
- `YangBounds.R328.fibers_YO`

### `lean/YangBounds/R328Raeume.lean` (1)

- `YangBounds.R328.Z_le_KOn_Om`

### `lean/YangBounds/RankNineAllO.lean` (2)

- `YangBounds.noCaseA_charTwo`
- `YangBounds.rank_3_2_9_all`

### `lean/YangBounds/RigidBlockD.lean` (46)

- `YangBounds.Rigid.Gsp`
- `YangBounds.Rigid.Gsp_le_ker`
- `YangBounds.Rigid.Gsp_props`
- `YangBounds.Rigid.KOn_Y_le`
- `YangBounds.Rigid.KprY`
- `YangBounds.Rigid.KprY_split_unique`
- `YangBounds.Rigid.Xblk`
- `YangBounds.Rigid.Xsp`
- `YangBounds.Rigid.Xsp_eq_span`
- `YangBounds.Rigid.Xsp_le`
- `YangBounds.Rigid.Ypts`
- `YangBounds.Rigid.Ypts_zero`
- `YangBounds.Rigid.Yset_nonempty`
- `YangBounds.Rigid.aPt_zero`
- `YangBounds.Rigid.coe_eigenBasis`
- `YangBounds.Rigid.companion`
- `YangBounds.Rigid.companion_apply`
- `YangBounds.Rigid.companion_eigVec`
- `YangBounds.Rigid.dotL`
- `YangBounds.Rigid.dual_eq_on_Xblk`
- `YangBounds.Rigid.eigVec`
- `YangBounds.Rigid.eigVec_linearIndependent`
- `YangBounds.Rigid.eigenBasis`
- `YangBounds.Rigid.exists_fiber_functional`
- `YangBounds.Rigid.fiberInd_mul_KprY`
- `YangBounds.Rigid.fiberY`
- `YangBounds.Rigid.fiber_vanish_TN`
- `YangBounds.Rigid.finrank_KprY`
- `YangBounds.Rigid.finrank_ker_dotL`
- `YangBounds.Rigid.iSupIndep_Xblk`
- `YangBounds.Rigid.iSup_Xblk`
- `YangBounds.Rigid.isInternal_Xblk`
- `YangBounds.Rigid.mem_Y_of_not_Om`
- `YangBounds.Rigid.mem_Ypts`
- `YangBounds.Rigid.mem_fiberY`
- `YangBounds.Rigid.not_mem_Om_of_Y`
- `YangBounds.Rigid.onSet_Y_Kpp`
- `YangBounds.Rigid.pointOf_eq_iff`
- `YangBounds.Rigid.rowEval_onSet_mem`
- `YangBounds.Rigid.rowTN_mem_Xblk`
- `YangBounds.Rigid.rowY_identity_V`
- `YangBounds.Rigid.rowZ_mem_Xblk`
- `YangBounds.Rigid.rowZ_mem_Xsp`
- `YangBounds.Rigid.sqTens`
- `YangBounds.Rigid.sqTens_apply`
- `YangBounds.Rigid.vals_ne_zero_Y`

### `lean/YangBounds/RigidContractE.lean` (44)

- `YangBounds.Rigid.Bmap`
- `YangBounds.Rigid.Bmap_apply`
- `YangBounds.Rigid.Bmap_blockOp`
- `YangBounds.Rigid.Bmap_liftVec`
- `YangBounds.Rigid.Bmap_rowZ`
- `YangBounds.Rigid.Dsp`
- `YangBounds.Rigid.Dsp_le_Vinf`
- `YangBounds.Rigid.Vinf`
- `YangBounds.Rigid.blockOp`
- `YangBounds.Rigid.blockOp_comm_N`
- `YangBounds.Rigid.blockOp_comm_T`
- `YangBounds.Rigid.blockOp_normal_mem_Dsp`
- `YangBounds.Rigid.blockOp_of_mem`
- `YangBounds.Rigid.blockOp_rowZ_Y`
- `YangBounds.Rigid.blockScalar`
- `YangBounds.Rigid.blockScalar_of_mem`
- `YangBounds.Rigid.contr`
- `YangBounds.Rigid.contr_apply`
- `YangBounds.Rigid.contr_single`
- `YangBounds.Rigid.contr_tens`
- `YangBounds.Rigid.exists_Vinf_lift`
- `YangBounds.Rigid.exists_cVec_ne_zero`
- `YangBounds.Rigid.finrank_Vinf`
- `YangBounds.Rigid.finrank_map_Vinf_add_finrank_Dsp`
- `YangBounds.Rigid.finrank_zeroPair`
- `YangBounds.Rigid.liftVec`
- `YangBounds.Rigid.liftVec_mem_Vinf`
- `YangBounds.Rigid.linearMap_ext_of_iSup`
- `YangBounds.Rigid.mem_Dsp`
- `YangBounds.Rigid.mem_Vinf`
- `YangBounds.Rigid.pairSp`
- `YangBounds.Rigid.pi0`
- `YangBounds.Rigid.pi0Sec`
- `YangBounds.Rigid.pi0Sec_mem`
- `YangBounds.Rigid.pi0_apply`
- `YangBounds.Rigid.pi0_eq_contr`
- `YangBounds.Rigid.pi0_surjective`
- `YangBounds.Rigid.piRow`
- `YangBounds.Rigid.piRow_apply`
- `YangBounds.Rigid.piRow_eq_pi0_comp`
- `YangBounds.Rigid.piRow_of_mem_Xblk`
- `YangBounds.Rigid.rowSpace_ext`
- `YangBounds.Rigid.zeroPair`
- `YangBounds.Rigid.zeroPair_le_map_Vinf`

### `lean/YangBounds/RigidCountJ.lean` (14)

- `YangBounds.Rigid.Exceptional`
- `YangBounds.Rigid.card_ptsL_inter_le_one`
- `YangBounds.Rigid.eN`
- `YangBounds.Rigid.eN_le_two`
- `YangBounds.Rigid.excSet`
- `YangBounds.Rigid.exceptional_of_G0At`
- `YangBounds.Rigid.finrank_XL_of_exceptional`
- `YangBounds.Rigid.mem_excSet`
- `YangBounds.Rigid.not_three_exceptional`
- `YangBounds.Rigid.sum_three_le`
- `YangBounds.Rigid.sum_wt_exceptional`
- `YangBounds.Rigid.sum_wt_inter_le_two`
- `YangBounds.Rigid.sum_wt_union_le`
- `YangBounds.Rigid.wt`

### `lean/YangBounds/RigidCubicE.lean` (19)

- `YangBounds.Rigid.J_le_firstProlong`
- `YangBounds.Rigid.cubic_kernel_eq`
- `YangBounds.Rigid.ev2_diagLift`
- `YangBounds.Rigid.ev3_mulR`
- `YangBounds.Rigid.ev3_mulX0`
- `YangBounds.Rigid.ev3_mulX1`
- `YangBounds.Rigid.ev3_mulX2`
- `YangBounds.Rigid.finrank_cubics`
- `YangBounds.Rigid.firstProlong`
- `YangBounds.Rigid.firstProlong_eq`
- `YangBounds.Rigid.mem_firstProlong`
- `YangBounds.Rigid.mulR`
- `YangBounds.Rigid.mulR_apply`
- `YangBounds.Rigid.mulR_injective`
- `YangBounds.Rigid.mulR_mem_ker`
- `YangBounds.Rigid.mulX0`
- `YangBounds.Rigid.mulX1`
- `YangBounds.Rigid.mulX2`
- `YangBounds.Rigid.witness_ne_zero`

### `lean/YangBounds/RigidCubicsM.lean` (63)

- `YangBounds.Rigid.CubicData`
- `YangBounds.Rigid.CubicData.basis`
- `YangBounds.Rigid.CubicData.card_dfc`
- `YangBounds.Rigid.CubicData.card_exc`
- `YangBounds.Rigid.CubicData.coeff_self`
- `YangBounds.Rigid.CubicData.cover`
- `YangBounds.Rigid.CubicData.crd_ne_zero`
- `YangBounds.Rigid.CubicData.def_val`
- `YangBounds.Rigid.CubicData.dfc_sub`
- `YangBounds.Rigid.CubicData.mk`
- `YangBounds.Rigid.CubicData.nonprop`
- `YangBounds.Rigid.CubicData.reg_coord`
- `YangBounds.Rigid.Gsp_eq_span`
- `YangBounds.Rigid.RootBasis`
- `YangBounds.Rigid.RootBasis.dot_eq`
- `YangBounds.Rigid.RootBasis.dual`
- `YangBounds.Rigid.RootBasis.eq_zero_of_rootCrd`
- `YangBounds.Rigid.RootBasis.expand`
- `YangBounds.Rigid.RootBasis.mk`
- `YangBounds.Rigid.RootBasis.sqVec_eq`
- `YangBounds.Rigid.card_outerPts`
- `YangBounds.Rigid.crd_regular`
- `YangBounds.Rigid.crossCoeff_zRow_defective`
- `YangBounds.Rigid.det_gMat_ne_zero`
- `YangBounds.Rigid.det_rootMat_ne_zero`
- `YangBounds.Rigid.eq_zero_of_sum_liftV_gVec`
- `YangBounds.Rigid.exists_outerPt_eq`
- `YangBounds.Rigid.fCub`
- `YangBounds.Rigid.fCub_defective`
- `YangBounds.Rigid.gMat`
- `YangBounds.Rigid.gVec`
- `YangBounds.Rigid.gVec_linearIndependent`
- `YangBounds.Rigid.gVec_mem`
- `YangBounds.Rigid.gVec_ne_zero`
- `YangBounds.Rigid.liftV`
- `YangBounds.Rigid.liftV_dot`
- `YangBounds.Rigid.liftV_injective`
- `YangBounds.Rigid.liftV_normal_nonprop`
- `YangBounds.Rigid.liftV_smul`
- `YangBounds.Rigid.liftV_sqVec`
- `YangBounds.Rigid.liftV_sqVec_normal`
- `YangBounds.Rigid.liftV_sum`
- `YangBounds.Rigid.linF`
- `YangBounds.Rigid.linF_dot`
- `YangBounds.Rigid.linF_nonprop`
- `YangBounds.Rigid.linF_self`
- `YangBounds.Rigid.outerPt`
- `YangBounds.Rigid.outerPt_injective`
- `YangBounds.Rigid.outerPt_mem`
- `YangBounds.Rigid.outerPt_zero`
- `YangBounds.Rigid.outerPts_eq_image`
- `YangBounds.Rigid.outer_cubics`
- `YangBounds.Rigid.outer_cubics_exists`
- `YangBounds.Rigid.rootBasis`
- `YangBounds.Rigid.rootBasis_of_det`
- `YangBounds.Rigid.rootCrd`
- `YangBounds.Rigid.rootM`
- `YangBounds.Rigid.rootMat`
- `YangBounds.Rigid.rootMat_sq`
- `YangBounds.Rigid.rootMu`
- `YangBounds.Rigid.sqVec_dot_gVec`
- `YangBounds.Rigid.sqVec_rootM`
- `YangBounds.Rigid.two_eq_zero_closure`

### `lean/YangBounds/RigidDefectG.lean` (20)

- `YangBounds.Rigid.UL_le_XL_of_Dsp_eq_bot`
- `YangBounds.Rigid.cross_ne_zero_of_zero`
- `YangBounds.Rigid.cross_normal_ne_zero`
- `YangBounds.Rigid.cubMono_smul`
- `YangBounds.Rigid.defect_line`
- `YangBounds.Rigid.defect_ne_bot`
- `YangBounds.Rigid.exists_line_avoiding`
- `YangBounds.Rigid.exists_smul_of_sqVec`
- `YangBounds.Rigid.four_through`
- `YangBounds.Rigid.incidenceCount`
- `YangBounds.Rigid.linLin`
- `YangBounds.Rigid.linLin_eq_zero`
- `YangBounds.Rigid.lines_meet`
- `YangBounds.Rigid.marked_once`
- `YangBounds.Rigid.mem_XL_of_blockOp`
- `YangBounds.Rigid.normal_ne_smul`
- `YangBounds.Rigid.quadMono_linLin`
- `YangBounds.Rigid.smul_of_two_smul`
- `YangBounds.Rigid.sum_weights`
- `YangBounds.Rigid.two_lines_two_points`

### `lean/YangBounds/RigidFrameA.lean` (39)

- `YangBounds.Rigid.CaseA`
- `YangBounds.Rigid.CaseA.brentQ_eq_zero`
- `YangBounds.Rigid.CaseA.brentU_eq_zero`
- `YangBounds.Rigid.CaseA.d_eq`
- `YangBounds.Rigid.CaseA.e_eq`
- `YangBounds.Rigid.CaseA.fiber`
- `YangBounds.Rigid.CaseA.fiber_alg`
- `YangBounds.Rigid.CaseA.g_eq`
- `YangBounds.Rigid.CaseA.hStar_eq`
- `YangBounds.Rigid.CaseA.mk`
- `YangBounds.Rigid.CaseA.moves`
- `YangBounds.Rigid.CaseA.n_eq`
- `YangBounds.Rigid.CaseA.profile`
- `YangBounds.Rigid.CaseA.s_eq`
- `YangBounds.Rigid.CaseA.scaled`
- `YangBounds.Rigid.CaseA.scaled_alg`
- `YangBounds.Rigid.PiValues`
- `YangBounds.Rigid.ProfileA`
- `YangBounds.Rigid.SplitData`
- `YangBounds.Rigid.SplitData.card_Om`
- `YangBounds.Rigid.SplitData.card_Y`
- `YangBounds.Rigid.SplitData.disjoint`
- `YangBounds.Rigid.SplitData.kpp_eq`
- `YangBounds.Rigid.SplitData.kpp_sup_b0`
- `YangBounds.Rigid.SplitData.mk`
- `YangBounds.Rigid.SplitData.theta_bijective`
- `YangBounds.Rigid.finrank_Kprime`
- `YangBounds.Rigid.frame_dims`
- `YangBounds.Rigid.frame_split`
- `YangBounds.Rigid.isCompl_comap_of_sup_eq`
- `YangBounds.Rigid.noCaseA_iff`
- `YangBounds.Rigid.piValues_of`
- `YangBounds.Rigid.pi_on_parts`
- `YangBounds.Rigid.quadratic_budgets`
- `YangBounds.Rigid.thetaOm`
- `YangBounds.Rigid.thetaOm_apply`
- `YangBounds.Rigid.cLam_direction`
- `YangBounds.Rigid.lVec_direction`
- `YangBounds.Rigid.pi_succ`

### `lean/YangBounds/RigidG0H.lean` (34)

- `YangBounds.Rigid.G0`
- `YangBounds.Rigid.G0At`
- `YangBounds.Rigid.G0At_of_eq`
- `YangBounds.Rigid.G0_block`
- `YangBounds.Rigid.G0_block_off`
- `YangBounds.Rigid.G0_of_eq_span`
- `YangBounds.Rigid.UL_le_XL_iff`
- `YangBounds.Rigid.XL_le_ker_blockOp`
- `YangBounds.Rigid.blkProj`
- `YangBounds.Rigid.blkProj_blockOp`
- `YangBounds.Rigid.blkProj_comm_N`
- `YangBounds.Rigid.blkProj_comm_T`
- `YangBounds.Rigid.blkProj_mem`
- `YangBounds.Rigid.blkProj_of_mem`
- `YangBounds.Rigid.blkProj_other`
- `YangBounds.Rigid.blkProj_rowN`
- `YangBounds.Rigid.blkProj_rowT`
- `YangBounds.Rigid.blkProj_self`
- `YangBounds.Rigid.blkSupp`
- `YangBounds.Rigid.blockOp_rowN`
- `YangBounds.Rigid.blockOp_rowT`
- `YangBounds.Rigid.defect_line_G0`
- `YangBounds.Rigid.defective_avoids`
- `YangBounds.Rigid.defective_disjoint_supp`
- `YangBounds.Rigid.finrank_relSp_add`
- `YangBounds.Rigid.ker_blockOp_normal`
- `YangBounds.Rigid.mem_blkSupp`
- `YangBounds.Rigid.nondefective_line`
- `YangBounds.Rigid.nondefective_line_of_span`
- `YangBounds.Rigid.pairMap`
- `YangBounds.Rigid.pairMap_apply`
- `YangBounds.Rigid.range_pairMap`
- `YangBounds.Rigid.relSp`
- `YangBounds.Rigid.sum_blkProj`

### `lean/YangBounds/RigidIncidenceG.lean` (32)

- `YangBounds.Rigid.IncidenceCount`
- `YangBounds.Rigid.IncidenceCount.cap_add_le`
- `YangBounds.Rigid.IncidenceCount.cap_le_deg`
- `YangBounds.Rigid.IncidenceCount.cap_le_four`
- `YangBounds.Rigid.IncidenceCount.cap_le_one`
- `YangBounds.Rigid.IncidenceCount.card_deg_four_le`
- `YangBounds.Rigid.IncidenceCount.card_inter_le_one`
- `YangBounds.Rigid.IncidenceCount.card_lines`
- `YangBounds.Rigid.IncidenceCount.card_lines_le_one`
- `YangBounds.Rigid.IncidenceCount.card_mk_on_le_one`
- `YangBounds.Rigid.IncidenceCount.cubic`
- `YangBounds.Rigid.IncidenceCount.deg_le_two_of_five`
- `YangBounds.Rigid.IncidenceCount.dich`
- `YangBounds.Rigid.IncidenceCount.double_count`
- `YangBounds.Rigid.IncidenceCount.false`
- `YangBounds.Rigid.IncidenceCount.four`
- `YangBounds.Rigid.IncidenceCount.four_props`
- `YangBounds.Rigid.IncidenceCount.join`
- `YangBounds.Rigid.IncidenceCount.meet`
- `YangBounds.Rigid.IncidenceCount.mk`
- `YangBounds.Rigid.IncidenceCount.mk_on`
- `YangBounds.Rigid.IncidenceCount.not_collinear`
- `YangBounds.Rigid.IncidenceCount.not_one_exc`
- `YangBounds.Rigid.IncidenceCount.not_three_exc`
- `YangBounds.Rigid.IncidenceCount.not_two_exc`
- `YangBounds.Rigid.IncidenceCount.not_zero_exc`
- `YangBounds.Rigid.IncidenceCount.one`
- `YangBounds.Rigid.IncidenceCount.pt_pts`
- `YangBounds.Rigid.IncidenceCount.sum_w`
- `YangBounds.Rigid.IncidenceCount.two`
- `YangBounds.Rigid.IncidenceCount.w_mem`
- `YangBounds.Rigid.IncidenceCount.weight_inter_le_two`

### `lean/YangBounds/RigidLiftE.lean` (9)

- `YangBounds.Rigid.Zinf`
- `YangBounds.Rigid.Zinf_eq_Vinf`
- `YangBounds.Rigid.Zinf_le_Vinf`
- `YangBounds.Rigid.aVec_mul_rowEval`
- `YangBounds.Rigid.finrank_Dsp_eq_one`
- `YangBounds.Rigid.finrank_dualAnnihilator_Zinf_le`
- `YangBounds.Rigid.finrank_pairSp_add_finrank_Dsp`
- `YangBounds.Rigid.map_Vinf_Bmap`
- `YangBounds.Rigid.rowEval_mem_J`

### `lean/YangBounds/RigidLineJ.lean` (11)

- `YangBounds.Rigid.coords_of_mulR_eq`
- `YangBounds.Rigid.eq_zero_of_line_support`
- `YangBounds.Rigid.eq_zero_of_smul_pair`
- `YangBounds.Rigid.ev3_mulLinQ`
- `YangBounds.Rigid.ev3_mulLinQ_eq_zero`
- `YangBounds.Rigid.formal_line_identity`
- `YangBounds.Rigid.lin3_eq_zero`
- `YangBounds.Rigid.mem_sitesOn`
- `YangBounds.Rigid.mulLinQ`
- `YangBounds.Rigid.no_line_support`
- `YangBounds.Rigid.sitesOn`

### `lean/YangBounds/RigidMeetJ.lean` (11)

- `YangBounds.Rigid.excSet_eq_pair`
- `YangBounds.Rigid.exceptional_of_on_singular`
- `YangBounds.Rigid.exists_local_functional`
- `YangBounds.Rigid.exists_ne_zero_orth`
- `YangBounds.Rigid.exists_singular`
- `YangBounds.Rigid.finrank_ker_rowT`
- `YangBounds.Rigid.ker_rowT_le_Xblk`
- `YangBounds.Rigid.onL_singular_iff`
- `YangBounds.Rigid.singular_intersection`
- `YangBounds.Rigid.singular_unique`
- `YangBounds.Rigid.two_exceptional_through`

### `lean/YangBounds/RigidNormalC.lean` (42)

- `YangBounds.Rigid.AtMostFourThrough`
- `YangBounds.Rigid.atMostFourThrough`
- `YangBounds.Rigid.coe_witnessBasis`
- `YangBounds.Rigid.cubArg`
- `YangBounds.Rigid.cubG`
- `YangBounds.Rigid.cubIdx`
- `YangBounds.Rigid.cubMat`
- `YangBounds.Rigid.cubMat_mulVec_injective`
- `YangBounds.Rigid.cubMono`
- `YangBounds.Rigid.cubMono_map`
- `YangBounds.Rigid.cubMono_mulLin`
- `YangBounds.Rigid.cubOm`
- `YangBounds.Rigid.cubOm_apply`
- `YangBounds.Rigid.cubOm_bijective`
- `YangBounds.Rigid.cub_unisolvent`
- `YangBounds.Rigid.cub_unisolvent_map`
- `YangBounds.Rigid.diagArg`
- `YangBounds.Rigid.eq_zero_of_theta`
- `YangBounds.Rigid.ev1_injective_caseA`
- `YangBounds.Rigid.finrank_H`
- `YangBounds.Rigid.jOf`
- `YangBounds.Rigid.jOf_cubArg_mem`
- `YangBounds.Rigid.jOf_diag_mem`
- `YangBounds.Rigid.jOf_injective`
- `YangBounds.Rigid.jOf_koszul_mem`
- `YangBounds.Rigid.jOf_mem_J`
- `YangBounds.Rigid.koszulArg`
- `YangBounds.Rigid.koszul_injective`
- `YangBounds.Rigid.lam`
- `YangBounds.Rigid.lam_ne_zero`
- `YangBounds.Rigid.lin3`
- `YangBounds.Rigid.mulLin`
- `YangBounds.Rigid.mulLin_eq_zero`
- `YangBounds.Rigid.quadMono`
- `YangBounds.Rigid.theta_cubArg`
- `YangBounds.Rigid.theta_cubArg_lam`
- `YangBounds.Rigid.theta_jOf_apply`
- `YangBounds.Rigid.theta_koszul_diag_apply`
- `YangBounds.Rigid.vals_eq_lam`
- `YangBounds.Rigid.vals_ne_zero`
- `YangBounds.Rigid.witnessBasis`
- `YangBounds.Rigid.witness_linearIndependent`

### `lean/YangBounds/RigidOrbitK.lean` (8)

- `YangBounds.Rigid.Dplus`
- `YangBounds.Rigid.Xblk_inf_Vinf_eq_bot`
- `YangBounds.Rigid.defect_orbit'`
- `YangBounds.Rigid.eq_zero_of_pi0_Xblk`
- `YangBounds.Rigid.kP_pair_indep`
- `YangBounds.Rigid.rhoK`
- `YangBounds.Rigid.rho_three`
- `YangBounds.Rigid.zSum_mem_span_kP`

### `lean/YangBounds/RigidOuterL.lean` (16)

- `YangBounds.Rigid.Om_subset_union`
- `YangBounds.Rigid.card_regSet_le`
- `YangBounds.Rigid.crossCoeff_zRow`
- `YangBounds.Rigid.crossCoeff_zRow_mem`
- `YangBounds.Rigid.defSet`
- `YangBounds.Rigid.exists_dot_zero_of_ne_top`
- `YangBounds.Rigid.map_dotProduct'`
- `YangBounds.Rigid.mem_defSet`
- `YangBounds.Rigid.mem_regSet`
- `YangBounds.Rigid.outerRest`
- `YangBounds.Rigid.outerRest_ne_top`
- `YangBounds.Rigid.outer_block`
- `YangBounds.Rigid.outer_blocks`
- `YangBounds.Rigid.outer_blocks_exists`
- `YangBounds.Rigid.regSet`
- `YangBounds.Rigid.sq_dotProduct_of_two`

### `lean/YangBounds/RigidPlanesL.lean` (56)

- `YangBounds.Rigid.biSup_Ypts_eq_top`
- `YangBounds.Rigid.biSup_inf_biSup`
- `YangBounds.Rigid.blkProj_eq_zero_of_mem_biSup`
- `YangBounds.Rigid.blockOp_blockOp`
- `YangBounds.Rigid.blockOp_invOff`
- `YangBounds.Rigid.blockOp_mem_XL`
- `YangBounds.Rigid.crossCoeff`
- `YangBounds.Rigid.crossCoeff_apply`
- `YangBounds.Rigid.crossCoeff_eq_piRow_left`
- `YangBounds.Rigid.crossCoeff_eq_piRow_right`
- `YangBounds.Rigid.crossCoeff_mem_Gsp`
- `YangBounds.Rigid.crossCoeff_of_coe`
- `YangBounds.Rigid.crossCoeff_of_symT`
- `YangBounds.Rigid.crossCoeff_surjective`
- `YangBounds.Rigid.cross_normal_single_ne_zero`
- `YangBounds.Rigid.defective_lead_off`
- `YangBounds.Rigid.eq_of_on_two`
- `YangBounds.Rigid.eq_zero_of_xlProj`
- `YangBounds.Rigid.excSet_subset`
- `YangBounds.Rigid.exception_planes`
- `YangBounds.Rigid.exists_dot_one_zero`
- `YangBounds.Rigid.farDir`
- `YangBounds.Rigid.farDir_ne_zero`
- `YangBounds.Rigid.farVec`
- `YangBounds.Rigid.farVec_coe`
- `YangBounds.Rigid.farVec_mem_UL`
- `YangBounds.Rigid.farVec_mem_Vinf`
- `YangBounds.Rigid.farVec_ne_zero`
- `YangBounds.Rigid.filter_off_pair`
- `YangBounds.Rigid.filter_on_pair`
- `YangBounds.Rigid.finrank_XL_inf_Vinf_le`
- `YangBounds.Rigid.finrank_ker_piRow_inf_Vinf_le`
- `YangBounds.Rigid.invOff`
- `YangBounds.Rigid.invOff_of_mem`
- `YangBounds.Rigid.isCompl_outerSp`
- `YangBounds.Rigid.ker_piRow_le_ker_crossCoeff_left`
- `YangBounds.Rigid.ker_piRow_le_ker_crossCoeff_right`
- `YangBounds.Rigid.lead_outside`
- `YangBounds.Rigid.map_Xblk_crossCoeff`
- `YangBounds.Rigid.markSpan_le`
- `YangBounds.Rigid.marks_on_each`
- `YangBounds.Rigid.mem_outerPts`
- `YangBounds.Rigid.mem_outerPts_pair`
- `YangBounds.Rigid.mixed_projection`
- `YangBounds.Rigid.onL_aPt`
- `YangBounds.Rigid.outerPts`
- `YangBounds.Rigid.outerSp`
- `YangBounds.Rigid.outer_dot_ne_zero`
- `YangBounds.Rigid.ptsL_inter_eq`
- `YangBounds.Rigid.regular_lead_off`
- `YangBounds.Rigid.regular_ne_exc`
- `YangBounds.Rigid.regular_outer_mark`
- `YangBounds.Rigid.xlProj`
- `YangBounds.Rigid.xlProj_invOff`
- `YangBounds.Rigid.xlProj_of_mem_XL`
- `YangBounds.Rigid.xlProj_of_mem_Xblk`

### `lean/YangBounds/RigidQuadricM.lean` (8)

- `YangBounds.Rigid.CubicData.relation_ne_zero`
- `YangBounds.Rigid.dependent_cubics`
- `YangBounds.Rigid.dependent_cubics_frame`
- `YangBounds.Rigid.eq_zero_of_two_term`
- `YangBounds.Rigid.outer_cubics_independent_exists`
- `YangBounds.Rigid.quadMono_quadQ`
- `YangBounds.Rigid.quadQ`
- `YangBounds.Rigid.quad_zero_of_def`

### `lean/YangBounds/RigidQuarticG.lean` (93)

- `YangBounds.Rigid.OnL`
- `YangBounds.Rigid.UL`
- `YangBounds.Rigid.UL_inf_XL`
- `YangBounds.Rigid.UL_le_ker`
- `YangBounds.Rigid.XL`
- `YangBounds.Rigid.XL_le_phi`
- `YangBounds.Rigid.Xblk_eq_bot`
- `YangBounds.Rigid.Xblk_le_XL`
- `YangBounds.Rigid.bilL`
- `YangBounds.Rigid.bilL_symT`
- `YangBounds.Rigid.bilL_tens2`
- `YangBounds.Rigid.binary_vandermonde`
- `YangBounds.Rigid.classify_line`
- `YangBounds.Rigid.crd`
- `YangBounds.Rigid.crd_dist`
- `YangBounds.Rigid.crd_ne_zero`
- `YangBounds.Rigid.crd_of_mem`
- `YangBounds.Rigid.crd_spec`
- `YangBounds.Rigid.dotL_surjective`
- `YangBounds.Rigid.eq_smul_sqVec_cross`
- `YangBounds.Rigid.exists_coords`
- `YangBounds.Rigid.exists_quartic_coeff`
- `YangBounds.Rigid.finrank_Gsp_eq`
- `YangBounds.Rigid.finrank_UL`
- `YangBounds.Rigid.finrank_UL_inf_XL_add`
- `YangBounds.Rigid.finrank_XL`
- `YangBounds.Rigid.finrank_XL_eq_sum`
- `YangBounds.Rigid.finrank_Xblk`
- `YangBounds.Rigid.finrank_biSup_eq_sum`
- `YangBounds.Rigid.finrank_inf_ker_add_map`
- `YangBounds.Rigid.finrank_ker_dotL'`
- `YangBounds.Rigid.fiveVec`
- `YangBounds.Rigid.iSupIndep_Xblk'`
- `YangBounds.Rigid.jL`
- `YangBounds.Rigid.jPts`
- `YangBounds.Rigid.jPts_subset`
- `YangBounds.Rigid.lastC`
- `YangBounds.Rigid.lastC_sym3`
- `YangBounds.Rigid.map_psiRow_XL`
- `YangBounds.Rigid.markPts`
- `YangBounds.Rigid.markPts_subset`
- `YangBounds.Rigid.markSpan`
- `YangBounds.Rigid.markSpan_props`
- `YangBounds.Rigid.marks`
- `YangBounds.Rigid.mem_UL_of_psi`
- `YangBounds.Rigid.mem_jPts`
- `YangBounds.Rigid.mem_markPts`
- `YangBounds.Rigid.mem_ptsL`
- `YangBounds.Rigid.normal_eq_cross`
- `YangBounds.Rigid.normal_ne_zero'`
- `YangBounds.Rigid.nu_dot_sqVec_a`
- `YangBounds.Rigid.nu_dot_sqVec_b`
- `YangBounds.Rigid.phiLin`
- `YangBounds.Rigid.phiLin_apply`
- `YangBounds.Rigid.phiLin_ker`
- `YangBounds.Rigid.psiL`
- `YangBounds.Rigid.psiL_mem_five`
- `YangBounds.Rigid.psiL_phiLin`
- `YangBounds.Rigid.psiL_pureSq`
- `YangBounds.Rigid.psiL_sym3`
- `YangBounds.Rigid.psiL_sym3_nu`
- `YangBounds.Rigid.psiRow`
- `YangBounds.Rigid.psiRow_Xblk`
- `YangBounds.Rigid.psiRow_Xblk_off`
- `YangBounds.Rigid.psiRow_apply`
- `YangBounds.Rigid.ptsL`
- `YangBounds.Rigid.pureSq_comb`
- `YangBounds.Rigid.pureSq_eq_sym3`
- `YangBounds.Rigid.pureSq_nu_mem`
- `YangBounds.Rigid.quartic_cut`
- `YangBounds.Rigid.rank_psi`
- `YangBounds.Rigid.rank_psi_ge`
- `YangBounds.Rigid.rank_psi_le_five`
- `YangBounds.Rigid.rank_psi_le_j`
- `YangBounds.Rigid.rowN_zRow_coe`
- `YangBounds.Rigid.rowT_zRow_coe`
- `YangBounds.Rigid.sqTens_injective`
- `YangBounds.Rigid.sqVec_P_dot_nu`
- `YangBounds.Rigid.sqVec_comb`
- `YangBounds.Rigid.sqVec_dot_sqVec`
- `YangBounds.Rigid.sqVec_ne_zero`
- `YangBounds.Rigid.sum_vq`
- `YangBounds.Rigid.sym3`
- `YangBounds.Rigid.sym3_apply`
- `YangBounds.Rigid.symT`
- `YangBounds.Rigid.sym_indep`
- `YangBounds.Rigid.trace_phiLin`
- `YangBounds.Rigid.vP`
- `YangBounds.Rigid.vP_mem_map`
- `YangBounds.Rigid.vq`
- `YangBounds.Rigid.vq_indep`
- `YangBounds.Rigid.zRow`
- `YangBounds.Rigid.zRow_coe`

### `lean/YangBounds/RigidQuotF2.lean` (32)

- `YangBounds.Rigid.AU`
- `YangBounds.Rigid.AUmap`
- `YangBounds.Rigid.AUmap_injective`
- `YangBounds.Rigid.QCoord`
- `YangBounds.Rigid.Ssl`
- `YangBounds.Rigid.ap`
- `YangBounds.Rigid.bq`
- `YangBounds.Rigid.card_Om_subtype`
- `YangBounds.Rigid.cubPair`
- `YangBounds.Rigid.cubPair_apply`
- `YangBounds.Rigid.cubPair_quotMap_bq`
- `YangBounds.Rigid.defect_eq_one`
- `YangBounds.Rigid.finrank_AU`
- `YangBounds.Rigid.finrank_QCoord`
- `YangBounds.Rigid.finrank_Ssl`
- `YangBounds.Rigid.finrank_quot_rowSpace`
- `YangBounds.Rigid.ker_quotMap2`
- `YangBounds.Rigid.map_AU_quotMap2`
- `YangBounds.Rigid.mkQ_ap`
- `YangBounds.Rigid.pair_mem_pairSp`
- `YangBounds.Rigid.pair_rank_ge_seven`
- `YangBounds.Rigid.quotLift`
- `YangBounds.Rigid.quotLift_mkQ`
- `YangBounds.Rigid.quotMap2`
- `YangBounds.Rigid.quotMap_bq`
- `YangBounds.Rigid.quotMap_bq_linearIndependent`
- `YangBounds.Rigid.quot_basis`
- `YangBounds.Rigid.range_AUmap`
- `YangBounds.Rigid.span_quotMap_bq`
- `YangBounds.Rigid.tens_eq_smul`
- `YangBounds.Rigid.tens_mem_AU`
- `YangBounds.Rigid.trace_normal_sq`

### `lean/YangBounds/RigidRanksI.lean` (37)

- `YangBounds.Rigid.AQ`
- `YangBounds.Rigid.AQmap`
- `YangBounds.Rigid.AQmap_injective`
- `YangBounds.Rigid.Alt`
- `YangBounds.Rigid.altCoord`
- `YangBounds.Rigid.altCoord_apply`
- `YangBounds.Rigid.altCoord_rowT_zRow`
- `YangBounds.Rigid.ap_slice`
- `YangBounds.Rigid.diagMap`
- `YangBounds.Rigid.diagMap_apply`
- `YangBounds.Rigid.eq_zero_of_altCoord`
- `YangBounds.Rigid.eq_zero_of_mem_pairSp`
- `YangBounds.Rigid.finrank_AQ`
- `YangBounds.Rigid.finrank_AQ_inf`
- `YangBounds.Rigid.finrank_Alt_le`
- `YangBounds.Rigid.finrank_ker_lSum`
- `YangBounds.Rigid.finrank_range_lSum`
- `YangBounds.Rigid.finrank_range_qSum`
- `YangBounds.Rigid.ker_rowT_ne_bot`
- `YangBounds.Rigid.lSum`
- `YangBounds.Rigid.lSum_apply`
- `YangBounds.Rigid.lSum_eq`
- `YangBounds.Rigid.map_AQ_quotMap`
- `YangBounds.Rigid.map_range_zSum_le`
- `YangBounds.Rigid.mem_Alt`
- `YangBounds.Rigid.qSum`
- `YangBounds.Rigid.range_AQmap`
- `YangBounds.Rigid.range_altCoord_lSum`
- `YangBounds.Rigid.range_lSum`
- `YangBounds.Rigid.range_qSum`
- `YangBounds.Rigid.rowT_zRow_mem_Alt`
- `YangBounds.Rigid.tens_mem_AQ`
- `YangBounds.Rigid.zRow_slice`
- `YangBounds.Rigid.zSum`
- `YangBounds.Rigid.zSum_apply`
- `YangBounds.Rigid.zSum_injective`
- `YangBounds.Rigid.zSum_mem_ker_rowT`

### `lean/YangBounds/RigidRowD.lean` (75)

- `YangBounds.Rigid.Ten2`
- `YangBounds.Rigid.Ten3`
- `YangBounds.Rigid.bPt_Y`
- `YangBounds.Rigid.brent_pi_mem`
- `YangBounds.Rigid.coe_xOf`
- `YangBounds.Rigid.dual_eq_of_span`
- `YangBounds.Rigid.eq_zero_of_pairB`
- `YangBounds.Rigid.evC`
- `YangBounds.Rigid.evC_apply`
- `YangBounds.Rigid.evC_eq`
- `YangBounds.Rigid.exists_lift`
- `YangBounds.Rigid.exists_rowEval_eq`
- `YangBounds.Rigid.exists_rowN`
- `YangBounds.Rigid.exists_rowT`
- `YangBounds.Rigid.exists_xOf`
- `YangBounds.Rigid.finrank_S`
- `YangBounds.Rigid.finrank_rowSpace`
- `YangBounds.Rigid.jOf_xOf_mem_J30`
- `YangBounds.Rigid.mem_rowSpace`
- `YangBounds.Rigid.mem_rowSpace_of_pairB`
- `YangBounds.Rigid.pairB`
- `YangBounds.Rigid.pairB_a_rowP`
- `YangBounds.Rigid.pairB_b_rowP`
- `YangBounds.Rigid.pairB_b_rowQ`
- `YangBounds.Rigid.pairB_rowTZ_mem_S`
- `YangBounds.Rigid.pairB_rowTZ_rowNZ_of_evC`
- `YangBounds.Rigid.pairB_rowZ`
- `YangBounds.Rigid.pairB_sum_smul`
- `YangBounds.Rigid.pairB_unit3`
- `YangBounds.Rigid.pencil`
- `YangBounds.Rigid.pencil_apply`
- `YangBounds.Rigid.piJ_jOf_xOf`
- `YangBounds.Rigid.pureSq`
- `YangBounds.Rigid.quotMap`
- `YangBounds.Rigid.quotMap_apply`
- `YangBounds.Rigid.quotMap_quotSec`
- `YangBounds.Rigid.quotMap_surjective`
- `YangBounds.Rigid.quotSec`
- `YangBounds.Rigid.range_evC`
- `YangBounds.Rigid.range_rowEvalL`
- `YangBounds.Rigid.rowEval`
- `YangBounds.Rigid.rowEvalL`
- `YangBounds.Rigid.rowEvalL_injective`
- `YangBounds.Rigid.rowEvalL_pairB`
- `YangBounds.Rigid.rowEval_apply`
- `YangBounds.Rigid.rowEval_mem`
- `YangBounds.Rigid.rowN`
- `YangBounds.Rigid.rowNZ`
- `YangBounds.Rigid.rowNZ_mem`
- `YangBounds.Rigid.rowNZ_omega`
- `YangBounds.Rigid.rowN_rowZ`
- `YangBounds.Rigid.rowP`
- `YangBounds.Rigid.rowP_Y`
- `YangBounds.Rigid.rowP_apply`
- `YangBounds.Rigid.rowP_omega`
- `YangBounds.Rigid.rowQ`
- `YangBounds.Rigid.rowSpace`
- `YangBounds.Rigid.rowT`
- `YangBounds.Rigid.rowTZ`
- `YangBounds.Rigid.rowTZ_mem`
- `YangBounds.Rigid.rowTZ_omega`
- `YangBounds.Rigid.rowTZ_rowNZ_relations`
- `YangBounds.Rigid.rowT_rowZ`
- `YangBounds.Rigid.rowY_identity`
- `YangBounds.Rigid.rowZ`
- `YangBounds.Rigid.rowZ_eq_pureSq`
- `YangBounds.Rigid.rowZ_mem`
- `YangBounds.Rigid.rowZ_omega`
- `YangBounds.Rigid.span_rowZ`
- `YangBounds.Rigid.syz_jOf`
- `YangBounds.Rigid.tens`
- `YangBounds.Rigid.tens2`
- `YangBounds.Rigid.tens2_apply`
- `YangBounds.Rigid.unit3`
- `YangBounds.Rigid.xOf`

### `lean/YangBounds/RigidSingularI.lean` (19)

- `YangBounds.Rigid.NP`
- `YangBounds.Rigid.NoCommonLine`
- `YangBounds.Rigid.Regular`
- `YangBounds.Rigid.Singular`
- `YangBounds.Rigid.TP`
- `YangBounds.Rigid.coline_lemma`
- `YangBounds.Rigid.dual_rowN_zY`
- `YangBounds.Rigid.eq_of_sq_eq_sq_two`
- `YangBounds.Rigid.line_lemma`
- `YangBounds.Rigid.map_rowT_Xblk_ne_bot`
- `YangBounds.Rigid.mem_Ypts_of_singular`
- `YangBounds.Rigid.regular_or_exceptional`
- `YangBounds.Rigid.rowTN_mem_Xblk'`
- `YangBounds.Rigid.singular_dims`
- `YangBounds.Rigid.singular_iff_exists`
- `YangBounds.Rigid.singular_kernel_indep`
- `YangBounds.Rigid.singular_noCommonLine`
- `YangBounds.Rigid.singular_not_on_regular`
- `YangBounds.Rigid.zRow_ne_zero_Y`

### `lean/YangBounds/RigidSliceK.lean` (53)

- `YangBounds.Rigid.Cex`
- `YangBounds.Rigid.Generic`
- `YangBounds.Rigid.XL_eq_planeSpace`
- `YangBounds.Rigid.XL_le_planeSpace`
- `YangBounds.Rigid.coefD`
- `YangBounds.Rigid.coefD_eq`
- `YangBounds.Rigid.coefD_self`
- `YangBounds.Rigid.companion_pair`
- `YangBounds.Rigid.companion_pair_apply`
- `YangBounds.Rigid.contr_sym3_symT`
- `YangBounds.Rigid.deformed_relations`
- `YangBounds.Rigid.diagD`
- `YangBounds.Rigid.diagD_apply`
- `YangBounds.Rigid.diagD_mem_ker_qSumT`
- `YangBounds.Rigid.eq_zero_of_eigenbasis`
- `YangBounds.Rigid.exception_coords`
- `YangBounds.Rigid.exists_generic`
- `YangBounds.Rigid.finrank_AQ_inf_T`
- `YangBounds.Rigid.finrank_Cex`
- `YangBounds.Rigid.finrank_ker_diagD_le`
- `YangBounds.Rigid.finrank_ker_piRow`
- `YangBounds.Rigid.finrank_planeSpace`
- `YangBounds.Rigid.infinite_ratFunc`
- `YangBounds.Rigid.ker_lSum_le_Cex`
- `YangBounds.Rigid.ker_qSumT_eq`
- `YangBounds.Rigid.map_AQ_quotMap_T`
- `YangBounds.Rigid.map_range_pencil_zSum_le`
- `YangBounds.Rigid.mixMap`
- `YangBounds.Rigid.mixMap_injective`
- `YangBounds.Rigid.mixMap_mem`
- `YangBounds.Rigid.not_dot_both_zero`
- `YangBounds.Rigid.pencil_one_injective`
- `YangBounds.Rigid.pencil_zRow_coe`
- `YangBounds.Rigid.piRow_pencil_zRow`
- `YangBounds.Rigid.piRow_surjective`
- `YangBounds.Rigid.planeSpace`
- `YangBounds.Rigid.qSumT`
- `YangBounds.Rigid.qSumT_apply`
- `YangBounds.Rigid.relSp_coord_exception`
- `YangBounds.Rigid.relSp_le_ker_qSumT`
- `YangBounds.Rigid.rowQT`
- `YangBounds.Rigid.rowTN_mem_XL`
- `YangBounds.Rigid.seven_le_finrank_range_qSumT`
- `YangBounds.Rigid.sym3L`
- `YangBounds.Rigid.sym3L_apply`
- `YangBounds.Rigid.sym3L_symT_injective`
- `YangBounds.Rigid.sym3_symT_diag`
- `YangBounds.Rigid.sym3_symT_mem`
- `YangBounds.Rigid.symT_ne_zero`
- `YangBounds.Rigid.tens_add_right`
- `YangBounds.Rigid.tens_smul_right`
- `YangBounds.Rigid.three_le_finrank_Alt_inf_XL`
- `YangBounds.Rigid.zSum_mem_XL_of_mem_Cex`

### `lean/YangBounds/RigidSupportI.lean` (8)

- `YangBounds.Rigid.arr_eq_sum`
- `YangBounds.Rigid.diag_sum_sym3`
- `YangBounds.Rigid.dual_eq_dot`
- `YangBounds.Rigid.exists_diag_coeffs`
- `YangBounds.Rigid.exists_left_null`
- `YangBounds.Rigid.plane_sqVec_normal`
- `YangBounds.Rigid.scalar_of_many_eigvecs`
- `YangBounds.Rigid.singular_mem_support'`

### `lean/YangBounds/RigidWitnessB.lean` (38)

- `YangBounds.Rigid.DiagWitness`
- `YangBounds.Rigid.DiagWitness.diagZeros`
- `YangBounds.Rigid.DiagWitness.ker_eq`
- `YangBounds.Rigid.DiagWitness.mk`
- `YangBounds.Rigid.DiagWitness.ne_zero`
- `YangBounds.Rigid.DiagWitness.normal_form`
- `YangBounds.Rigid.DiagZeros`
- `YangBounds.Rigid.Epow_eq_top`
- `YangBounds.Rigid.aPt`
- `YangBounds.Rigid.bPt`
- `YangBounds.Rigid.diagLift`
- `YangBounds.Rigid.diagonal_witness`
- `YangBounds.Rigid.eq_smul_cross_of_dot`
- `YangBounds.Rigid.eta_eq_zero`
- `YangBounds.Rigid.ev1`
- `YangBounds.Rigid.ev1_apply`
- `YangBounds.Rigid.ev1_injective`
- `YangBounds.Rigid.ev1_mem_J`
- `YangBounds.Rigid.ev2`
- `YangBounds.Rigid.ev2_apply`
- `YangBounds.Rigid.ev3`
- `YangBounds.Rigid.ev3_apply`
- `YangBounds.Rigid.evOneToJ`
- `YangBounds.Rigid.evOneToJ_apply`
- `YangBounds.Rigid.eval_spaces`
- `YangBounds.Rigid.formalMultiples`
- `YangBounds.Rigid.formalMultiples_injective`
- `YangBounds.Rigid.formalMultiples_mem_ker`
- `YangBounds.Rigid.ker_ev2_eq_K2E`
- `YangBounds.Rigid.normal`
- `YangBounds.Rigid.normal_ne_zero`
- `YangBounds.Rigid.quadratic_spaces`
- `YangBounds.Rigid.range_ev3`
- `YangBounds.Rigid.sqVec`
- `YangBounds.Rigid.sqVec_cross`
- `YangBounds.Rigid.two_eq_zero_ratFunc`
- `YangBounds.Rigid.vals`
- `YangBounds.Rigid.vals_eq_smul_sq_normal`

### `lean/YangBounds/S4BedingterAusschluss.lean` (20)

- `YangBounds.S4BedingterAusschluss.C_mem_Kprime`
- `YangBounds.S4BedingterAusschluss.Jspace`
- `YangBounds.S4BedingterAusschluss.Kprime`
- `YangBounds.S4BedingterAusschluss.W_ap`
- `YangBounds.S4BedingterAusschluss.W_aq`
- `YangBounds.S4BedingterAusschluss.W_bq`
- `YangBounds.S4BedingterAusschluss.W_mul_sum`
- `YangBounds.S4BedingterAusschluss.Wmap`
- `YangBounds.S4BedingterAusschluss.aVec`
- `YangBounds.S4BedingterAusschluss.aVec_mul_mem_Kprime`
- `YangBounds.S4BedingterAusschluss.bVec`
- `YangBounds.S4BedingterAusschluss.brent`
- `YangBounds.S4BedingterAusschluss.cVec`
- `YangBounds.S4BedingterAusschluss.ev`
- `YangBounds.S4BedingterAusschluss.ev_X0`
- `YangBounds.S4BedingterAusschluss.ev_X1`
- `YangBounds.S4BedingterAusschluss.mem_Jspace`
- `YangBounds.S4BedingterAusschluss.pVec`
- `YangBounds.S4BedingterAusschluss.qVec`
- `YangBounds.S4BedingterAusschluss.unitMatrix_mul_unitMatrix`

### `lean/YangBounds/S8KppAnwendung.lean` (7)

- `YangBounds.S8.f0N`
- `YangBounds.S8.finrank_Jspace`
- `YangBounds.S8.hyp_J_le_Kprime`
- `YangBounds.S8.hyp_map_mul_le_Kprime`
- `YangBounds.S8.kpp_dim_bound_alg`
- `YangBounds.S8.kpp_dim_bound_alg_raw`
- `YangBounds.S8.qVec_linearIndependent`

### `lean/YangBounds/S8KppDimBound.lean` (12)

- `YangBounds.S8.finrank_ker_kappa_le`
- `YangBounds.S8.kappa`
- `YangBounds.S8.kappaRaw`
- `YangBounds.S8.kappa_fst`
- `YangBounds.S8.kappa_snd_fst`
- `YangBounds.S8.kappa_snd_snd`
- `YangBounds.S8.kpp_dim_bound`
- `YangBounds.S8.range_kappa_le_ker_sigma`
- `YangBounds.S8.sigma`
- `YangBounds.S8.sigma_apply`
- `YangBounds.S8.sigma_comp_kappa`
- `YangBounds.S8.sup_le_range_sigma`

### `lean/YangBounds/SlopeBrentFixed.lean` (42)

- `YangBounds.Slope.Brent.HLambda`
- `YangBounds.Slope.Brent.L0`
- `YangBounds.Slope.Brent.Xi`
- `YangBounds.Slope.Brent.Z`
- `YangBounds.Slope.Brent.brentCoordinates`
- `YangBounds.Slope.Brent.brentQ`
- `YangBounds.Slope.Brent.brentQ_apply`
- `YangBounds.Slope.Brent.brentU`
- `YangBounds.Slope.Brent.brentU_apply`
- `YangBounds.Slope.Brent.brent_G_formula`
- `YangBounds.Slope.Brent.brent_pair_mem`
- `YangBounds.Slope.Brent.directionSyzygy`
- `YangBounds.Slope.Brent.directionalF`
- `YangBounds.Slope.Brent.directionalF_restrict`
- `YangBounds.Slope.Brent.directionalU`
- `YangBounds.Slope.Brent.directionalW`
- `YangBounds.Slope.Brent.directional_d2`
- `YangBounds.Slope.Brent.directional_factor`
- `YangBounds.Slope.Brent.directional_projected`
- `YangBounds.Slope.Brent.f0N_le_HLambda`
- `YangBounds.Slope.Brent.finrank_S_inf_L0`
- `YangBounds.Slope.Brent.minor_mul_mem_Kpp`
- `YangBounds.Slope.Brent.piAlong`
- `YangBounds.Slope.Brent.piBase`
- `YangBounds.Slope.Brent.piSyzygy`
- `YangBounds.Slope.Brent.projected_direction_bound`
- `YangBounds.Slope.Brent.projected_direction_on_S`
- `YangBounds.Slope.Brent.xi_map_Kpp`
- `YangBounds.Slope.Brent.xi_range_ker`
- `YangBounds.Slope.Brent.W_theta_coordinates`
- `YangBounds.Slope.Brent.Xi_kprime`
- `YangBounds.Slope.Brent.Xi_mod_Kpp`
- `YangBounds.Slope.Brent.Xi_theta`
- `YangBounds.Slope.Brent.Z_le_Kpp`
- `YangBounds.Slope.Brent.c_mul_J_mem`
- `YangBounds.Slope.Brent.c_zero_on_Y`
- `YangBounds.Slope.Brent.coordinates_W_theta`
- `YangBounds.Slope.Brent.coordinates_apply`
- `YangBounds.Slope.Brent.coordinates_mem`
- `YangBounds.Slope.Brent.finrank_Kprime_sup_Z`
- `YangBounds.Slope.Brent.projected_direction_on_J`
- `YangBounds.Slope.Brent.projected_l_dim`

### `lean/YangBounds/SlopeBrentMoving.lean` (35)

- `YangBounds.Slope.Brent.epsilon`
- `YangBounds.Slope.Brent.liftDirection`
- `YangBounds.Slope.Brent.moving_brent_range`
- `YangBounds.Slope.Brent.moving_direction_bound`
- `YangBounds.Slope.Brent.moving_direction_pair_bound`
- `YangBounds.Slope.Brent.moving_second_brent_range`
- `YangBounds.Slope.Brent.moving_second_direction_range`
- `YangBounds.Slope.Brent.Q_derivative`
- `YangBounds.Slope.Brent.a_scaled`
- `YangBounds.Slope.Brent.alpha_parameter_derivative`
- `YangBounds.Slope.Brent.b_scaled`
- `YangBounds.Slope.Brent.differentiated_second`
- `YangBounds.Slope.Brent.differentiated_sum`
- `YangBounds.Slope.Brent.directional_first_factor`
- `YangBounds.Slope.Brent.directional_second_factor`
- `YangBounds.Slope.Brent.dot_constant_smul`
- `YangBounds.Slope.Brent.dot_neg`
- `YangBounds.Slope.Brent.finrank_pair_eq`
- `YangBounds.Slope.Brent.first_normalized`
- `YangBounds.Slope.Brent.fixed_beta_derivative`
- `YangBounds.Slope.Brent.mem_of_two_smul_mem`
- `YangBounds.Slope.Brent.moving_scaled`
- `YangBounds.Slope.Brent.p_derivative`
- `YangBounds.Slope.Brent.pi_coordinates`
- `YangBounds.Slope.Brent.projected_error_budget`
- `YangBounds.Slope.Brent.second_mem_U`
- `YangBounds.Slope.Brent.second_normalized`
- `YangBounds.Slope.Brent.sum_normalized`
- `YangBounds.Slope.Brent.sum_syzygy`
- `YangBounds.Slope.Brent.sum_zero_iff`
- `YangBounds.Slope.Brent.syzygy_coordinates`
- `YangBounds.Slope.Brent.total_first`
- `YangBounds.Slope.Brent.total_value`
- `YangBounds.Slope.Brent.unscaledFirst`
- `YangBounds.Slope.Brent.unscaledValue`

### `lean/YangBounds/SlopeConstantInputs.lean` (69)

- `YangBounds.Slope.Brent.D0`
- `YangBounds.Slope.Brent.D0_Y_eqs`
- `YangBounds.Slope.Brent.D0_omega_eq`
- `YangBounds.Slope.Brent.D_mul_w_omega`
- `YangBounds.Slope.Brent.D_ne_zero`
- `YangBounds.Slope.Brent.E0`
- `YangBounds.Slope.Brent.E0V`
- `YangBounds.Slope.Brent.LiftSys`
- `YangBounds.Slope.Brent.Q_apply_raw`
- `YangBounds.Slope.Brent.aVec_eq_lamY`
- `YangBounds.Slope.Brent.a_mul_D`
- `YangBounds.Slope.Brent.algebraMap_eq_zero_iff'`
- `YangBounds.Slope.Brent.b_mul_D`
- `YangBounds.Slope.Brent.brentU_jDiag_Y`
- `YangBounds.Slope.Brent.c_eq_zero_of_mem_Y`
- `YangBounds.Slope.Brent.cond_point_iff`
- `YangBounds.Slope.Brent.hasse_add`
- `YangBounds.Slope.Brent.hasse_algebraMap_mul`
- `YangBounds.Slope.Brent.hasse_const_comb`
- `YangBounds.Slope.Brent.hasse_mem_E0V`
- `YangBounds.Slope.Brent.hasse_mulVec_const`
- `YangBounds.Slope.Brent.hasse_neg`
- `YangBounds.Slope.Brent.hasse_one_eq`
- `YangBounds.Slope.Brent.hasse_one_shear`
- `YangBounds.Slope.Brent.hasse_one_sq_mul`
- `YangBounds.Slope.Brent.hasse_one_z`
- `YangBounds.Slope.Brent.hasse_pLinear`
- `YangBounds.Slope.Brent.hasse_phiOm`
- `YangBounds.Slope.Brent.hasse_qRaw`
- `YangBounds.Slope.Brent.hasse_sum`
- `YangBounds.Slope.Brent.hasse_two_mul_eq`
- `YangBounds.Slope.Brent.hasse_two_sq_mul`
- `YangBounds.Slope.Brent.hasse_two_z`
- `YangBounds.Slope.Brent.hasse_zero_eq`
- `YangBounds.Slope.Brent.hv`
- `YangBounds.Slope.Brent.input_cond_iff`
- `YangBounds.Slope.Brent.input_of_mem_E0V`
- `YangBounds.Slope.Brent.input_point_iff`
- `YangBounds.Slope.Brent.lamY`
- `YangBounds.Slope.Brent.liftSys_Q`
- `YangBounds.Slope.Brent.liftSys_hasse`
- `YangBounds.Slope.Brent.lift_point_Y_iff`
- `YangBounds.Slope.Brent.lift_point_omega_iff`
- `YangBounds.Slope.Brent.mem_D0`
- `YangBounds.Slope.Brent.mem_E0V_iff`
- `YangBounds.Slope.Brent.mem_E0V_of_mem_E0`
- `YangBounds.Slope.Brent.mem_Y_of_not_mem_Om`
- `YangBounds.Slope.Brent.not_mem_Y_of_mem_Om`
- `YangBounds.Slope.Brent.pLinear_eq_mulVec`
- `YangBounds.Slope.Brent.pMat`
- `YangBounds.Slope.Brent.phiMat`
- `YangBounds.Slope.Brent.phiOm`
- `YangBounds.Slope.Brent.phiOm_of_B0_eq_zero`
- `YangBounds.Slope.Brent.phiOm_of_B0_ne_zero`
- `YangBounds.Slope.Brent.piJ_of_eq_Q`
- `YangBounds.Slope.Brent.psi_eq_of_Q`
- `YangBounds.Slope.Brent.qMat`
- `YangBounds.Slope.Brent.qRaw`
- `YangBounds.Slope.Brent.qRaw_eq_mulVec`
- `YangBounds.Slope.Brent.scaled_of_moves`
- `YangBounds.Slope.Brent.sharp_mem_D0`
- `YangBounds.Slope.Brent.theta_zero_on_Y`
- `YangBounds.Slope.Brent.uOnH_eq_of_Q`
- `YangBounds.Slope.Brent.w_formula`
- `YangBounds.Slope.Brent.constantCoeff_shiftRatFunc'`
- `YangBounds.Slope.Brent.hasse_two_mul'`
- `YangBounds.Slope.Brent.hasse_zero'`
- `YangBounds.Slope.Brent.shiftRatFunc_algebraMap'`
- `YangBounds.Slope.Brent.shiftRatFunc_z'`

### `lean/YangBounds/SlopeDimensions.lean` (11)

- `YangBounds.Slope.e`
- `YangBounds.Slope.hStar`
- `YangBounds.Slope.koszul_defects_nonneg`
- `YangBounds.Slope.n`
- `YangBounds.Slope.s`
- `YangBounds.Slope.slope_dimension_identities`
- `YangBounds.Slope.v`
- `YangBounds.Slope.x`
- `YangBounds.Slope.«k′»`
- `YangBounds.Slope.ρ`
- `YangBounds.Slope.ℓ`

### `lean/YangBounds/SlopeErrorSpace.lean` (8)

- `YangBounds.Slope.P`
- `YangBounds.Slope.d`
- `YangBounds.Slope.direction`
- `YangBounds.Slope.g`
- `YangBounds.Slope.image`
- `YangBounds.Slope.projectedMul`
- `YangBounds.Slope.syzygy_dimension`
- `YangBounds.Slope.syzygy_span_le`

### `lean/YangBounds/SlopeFiberK52.lean` (17)

- `YangBounds.Slope.Brent.HP2_le_S`
- `YangBounds.Slope.Brent.c_comb_injective`
- `YangBounds.Slope.Brent.dsp_fst_mem_L0`
- `YangBounds.Slope.Brent.moving_aPoint_eq_imp`
- `YangBounds.Slope.Brent.moving_fiberProp`
- `YangBounds.Slope.Brent.usp_le_g`
- `YangBounds.Slope.Brent.zero_brentU_brentQ`
- `YangBounds.Slope.Brent.zero_brent_directional`
- `YangBounds.Slope.Brent.zero_brent_quadratic_budgets`
- `YangBounds.Slope.Brent.zero_d_brentU`
- `YangBounds.Slope.Brent.zero_d_isAModule`
- `YangBounds.Slope.Brent.zero_d_omega_le_Kpp`
- `YangBounds.Slope.Brent.zero_d_quadratic_bound`
- `YangBounds.Slope.Brent.Gmap_mem_omega`
- `YangBounds.Slope.Brent.first_direction_zero`
- `YangBounds.Slope.Brent.unitMatrix_single`
- `YangBounds.Slope.Brent.zero_d_inf_eq_bot`

### `lean/YangBounds/SlopeFifteen.lean` (7)

- `YangBounds.Slope.Brent.cLam_direction'`
- `YangBounds.Slope.Brent.exists_piExt`
- `YangBounds.Slope.Brent.lVec_direction'`
- `YangBounds.Slope.Brent.psiAmb`
- `YangBounds.Slope.Brent.psiAmb_H`
- `YangBounds.Slope.Brent.psiAmb_lift`
- `YangBounds.Slope.Brent.syzygy_zero_of_Theta_mem`

### `lean/YangBounds/SlopeFrame.lean` (24)

- `YangBounds.Slope.Acoeff`
- `YangBounds.Slope.Bcoeff`
- `YangBounds.Slope.Jspace`
- `YangBounds.Slope.Moves`
- `YangBounds.Slope.Moves.Q_mem`
- `YangBounds.Slope.Moves.a0_ne_zero`
- `YangBounds.Slope.Moves.a_eq`
- `YangBounds.Slope.Moves.b_eq`
- `YangBounds.Slope.Moves.mk`
- `YangBounds.Slope.Moves.p_eq`
- `YangBounds.Slope.Moves.q_eq`
- `YangBounds.Slope.Q`
- `YangBounds.Slope.c`
- `YangBounds.Slope.exists_moving_frame`
- `YangBounds.Slope.moving_frame_coordinates`
- `YangBounds.Slope.pCoeff`
- `YangBounds.Slope.pLinear`
- `YangBounds.Slope.qCoeff`
- `YangBounds.Slope.shearedA`
- `YangBounds.Slope.z`
- `YangBounds.Slope.π`
- `YangBounds.Slope.Moves.Q_eq_jL`
- `YangBounds.Slope.map_unitMatrix`
- `YangBounds.Slope.shearedA_zero_ne`

### `lean/YangBounds/SlopeGrowth.lean` (9)

- `YangBounds.Slope.Brent.alpha_derivative`
- `YangBounds.Slope.Brent.degree_one_growth`
- `YangBounds.Slope.Brent.degree_one_independent`
- `YangBounds.Slope.Brent.positive_s_defect`
- `YangBounds.Slope.Brent.exists_first_nonzero`
- `YangBounds.Slope.Brent.maximal_prefix_line`
- `YangBounds.Slope.Brent.prefixSpace`
- `YangBounds.Slope.Brent.scaled_of_moves`
- `YangBounds.Slope.Brent.sheared_derivative`

### `lean/YangBounds/SlopeGrowthTwo.lean` (16)

- `YangBounds.Slope.Brent.degree_one_lines_inter_bound`
- `YangBounds.Slope.Brent.degree_two_growth`
- `YangBounds.Slope.Brent.degree_two_independent`
- `YangBounds.Slope.Brent.large_s_defect`
- `YangBounds.Slope.Brent.line_le_prefix`
- `YangBounds.Slope.Brent.line_span`
- `YangBounds.Slope.Brent.linearForm`
- `YangBounds.Slope.Brent.linearForm_apply`
- `YangBounds.Slope.Brent.mem_line_eval`
- `YangBounds.Slope.Brent.prefixNat`
- `YangBounds.Slope.Brent.prefix_two`
- `YangBounds.Slope.Brent.proportional_forms`
- `YangBounds.Slope.Brent.quadWeight_mul_mem_Kprime`
- `YangBounds.Slope.Brent.scalar_of_ker`
- `YangBounds.Slope.Brent.scaled_of_moves`
- `YangBounds.Slope.Brent.square_columns_independent`

### `lean/YangBounds/SlopeHasse.lean` (51)

- `YangBounds.Slope.Brent.constantCoeff_shiftPolynomial`
- `YangBounds.Slope.Brent.directional_square_eq`
- `YangBounds.Slope.Brent.dotL`
- `YangBounds.Slope.Brent.exists_hasse_pair`
- `YangBounds.Slope.Brent.hasse`
- `YangBounds.Slope.Brent.hasseDerivation`
- `YangBounds.Slope.Brent.hasseLinear`
- `YangBounds.Slope.Brent.jetFirst`
- `YangBounds.Slope.Brent.jetValue`
- `YangBounds.Slope.Brent.moving_second_brent_range'`
- `YangBounds.Slope.Brent.second_hasse_relation`
- `YangBounds.Slope.Brent.shiftPolynomial`
- `YangBounds.Slope.Brent.shiftPolynomial_isUnit`
- `YangBounds.Slope.Brent.shiftRatFunc`
- `YangBounds.Slope.Brent.total_second`
- `YangBounds.Slope.Brent.zero_d_S_inf_Usp`
- `YangBounds.Slope.Brent.zero_d_brentQ`
- `YangBounds.Slope.Brent.zero_d_s_eq_zero`
- `YangBounds.Slope.Brent.Q_derivative`
- `YangBounds.Slope.Brent.Q_second`
- `YangBounds.Slope.Brent.a_scaled`
- `YangBounds.Slope.Brent.alpha_parameter_derivative`
- `YangBounds.Slope.Brent.alpha_second`
- `YangBounds.Slope.Brent.b_scaled`
- `YangBounds.Slope.Brent.constantCoeff_shiftRatFunc`
- `YangBounds.Slope.Brent.first_direction_zero`
- `YangBounds.Slope.Brent.first_normalized`
- `YangBounds.Slope.Brent.fixed_beta_derivative`
- `YangBounds.Slope.Brent.hasse_const_mul`
- `YangBounds.Slope.Brent.hasse_one_mul`
- `YangBounds.Slope.Brent.hasse_two_mul`
- `YangBounds.Slope.Brent.hasse_zero`
- `YangBounds.Slope.Brent.moving_scaled`
- `YangBounds.Slope.Brent.p_derivative`
- `YangBounds.Slope.Brent.p_second`
- `YangBounds.Slope.Brent.pi_coordinates`
- `YangBounds.Slope.Brent.q_second`
- `YangBounds.Slope.Brent.second_algebraMap`
- `YangBounds.Slope.Brent.second_fixed_beta`
- `YangBounds.Slope.Brent.second_mem_U`
- `YangBounds.Slope.Brent.second_normalized`
- `YangBounds.Slope.Brent.second_one`
- `YangBounds.Slope.Brent.shiftRatFunc_algebraMap`
- `YangBounds.Slope.Brent.shiftRatFunc_const`
- `YangBounds.Slope.Brent.shiftRatFunc_z`
- `YangBounds.Slope.Brent.sum_normalized`
- `YangBounds.Slope.Brent.sum_syzygy`
- `YangBounds.Slope.Brent.sum_zero_iff`
- `YangBounds.Slope.Brent.syzygy_coordinates`
- `YangBounds.Slope.Brent.total_value`
- `YangBounds.Slope.Brent.zero_d_inf_eq_bot`

### `lean/YangBounds/SlopeMovingRelations1.lean` (1)

- `YangBounds.Slope.dot`

### `lean/YangBounds/SlopePolynomial.lean` (9)

- `YangBounds.Slope.exists_parameter_derivation`
- `YangBounds.Slope.parameterDerivation`
- `YangBounds.Slope.quotientDerivative`
- `YangBounds.Slope.quotientDerivative_scale`
- `YangBounds.Slope.ratFuncDerivative`
- `YangBounds.Slope.ratFuncDerivative_add`
- `YangBounds.Slope.ratFuncDerivative_algebraMap`
- `YangBounds.Slope.ratFuncDerivative_div`
- `YangBounds.Slope.ratFuncDerivative_mul`

### `lean/YangBounds/SlopeQuadratic.lean` (73)

- `YangBounds.Slope.Brent.EE`
- `YangBounds.Slope.Brent.GoodDirection`
- `YangBounds.Slope.Brent.HE`
- `YangBounds.Slope.Brent.HP2`
- `YangBounds.Slope.Brent.K2`
- `YangBounds.Slope.Brent.Y_error_bound`
- `YangBounds.Slope.Brent.a_mul_H_mem_J`
- `YangBounds.Slope.Brent.alphaInJ`
- `YangBounds.Slope.Brent.bE`
- `YangBounds.Slope.Brent.directionalOnH`
- `YangBounds.Slope.Brent.directional_omega_rank`
- `YangBounds.Slope.Brent.exists_good_direction`
- `YangBounds.Slope.Brent.heInAmbient`
- `YangBounds.Slope.Brent.koszulOnH`
- `YangBounds.Slope.Brent.moving_joint_budget`
- `YangBounds.Slope.Brent.nu`
- `YangBounds.Slope.Brent.psi`
- `YangBounds.Slope.Brent.qRows`
- `YangBounds.Slope.Brent.qSyzygy`
- `YangBounds.Slope.Brent.qY`
- `YangBounds.Slope.Brent.quadWeight`
- `YangBounds.Slope.Brent.quadraticEval`
- `YangBounds.Slope.Brent.quadraticWitness`
- `YangBounds.Slope.Brent.quadratic_kernel_bound`
- `YangBounds.Slope.Brent.quadratic_target_bound`
- `YangBounds.Slope.Brent.quadratic_witness_injective`
- `YangBounds.Slope.Brent.rE`
- `YangBounds.Slope.Brent.rank_EE_le`
- `YangBounds.Slope.Brent.rank_directional_H_eq`
- `YangBounds.Slope.Brent.rowError`
- `YangBounds.Slope.Brent.rowHE`
- `YangBounds.Slope.Brent.rowInJ`
- `YangBounds.Slope.Brent.symmSix`
- `YangBounds.Slope.Brent.uOnH`
- `YangBounds.Slope.Brent.uOnHE`
- `YangBounds.Slope.Brent.HP2_le_iterated`
- `YangBounds.Slope.Brent.H_mul_mem_HP1`
- `YangBounds.Slope.Brent.Y_of_not_Omega`
- `YangBounds.Slope.Brent.c_zero_on_Y'`
- `YangBounds.Slope.Brent.choose_pencils`
- `YangBounds.Slope.Brent.cubeHCoordinate`
- `YangBounds.Slope.Brent.direction_alpha`
- `YangBounds.Slope.Brent.direction_c`
- `YangBounds.Slope.Brent.directional_G_on_H`
- `YangBounds.Slope.Brent.directional_zero_iff`
- `YangBounds.Slope.Brent.finite_bad_coset`
- `YangBounds.Slope.Brent.finite_bad_pencil`
- `YangBounds.Slope.Brent.finite_bad_second`
- `YangBounds.Slope.Brent.ker_Y_eq_support`
- `YangBounds.Slope.Brent.koszul_first_error`
- `YangBounds.Slope.Brent.omega_of_not_Y`
- `YangBounds.Slope.Brent.onSet_mul_right`
- `YangBounds.Slope.Brent.pencilRanks`
- `YangBounds.Slope.Brent.pi_alpha`
- `YangBounds.Slope.Brent.pi_alpha_on_Omega`
- `YangBounds.Slope.Brent.psi_zero_at`
- `YangBounds.Slope.Brent.qRows_apply`
- `YangBounds.Slope.Brent.quadraticEval_apply`
- `YangBounds.Slope.Brent.quadratic_coupling`
- `YangBounds.Slope.Brent.rank_add_map`
- `YangBounds.Slope.Brent.rowInJ_apply`
- `YangBounds.Slope.Brent.row_error_identity`
- `YangBounds.Slope.Brent.row_error_mem`
- `YangBounds.Slope.Brent.second_rank_polynomial`
- `YangBounds.Slope.Brent.sum_alpha_rows`
- `YangBounds.Slope.Brent.sum_fin_six`
- `YangBounds.Slope.Brent.symmSix_apply`
- `YangBounds.Slope.Brent.symmSix_symmetric`
- `YangBounds.Slope.Brent.theta_Y_zero`
- `YangBounds.Slope.Brent.theta_inj_zero`
- `YangBounds.Slope.Brent.uOnHE_pencil`
- `YangBounds.Slope.Brent.uOnH_formula`
- `YangBounds.Slope.Brent.uOnH_pencil`

### `lean/YangBounds/SlopeQuadraticBound.lean` (3)

- `YangBounds.Slope.Brent.quadratic_dim_three`
- `YangBounds.Slope.Brent.quadratic_dimension_budget`
- `YangBounds.Slope.Brent.quadratic_kernel_inequality`

### `lean/YangBounds/SlopeQuadraticReturn.lean` (1)

- `YangBounds.Slope.Brent.w_omega`

### `lean/YangBounds/SlopeQuotientKappa.lean` (2)

- `YangBounds.Slope.Brent.exists_Q_eq`
- `YangBounds.Slope.Brent.exists_inputs`

### `lean/YangBounds/SlopeRestProfiles.lean` (4)

- `YangBounds.Slope.Brent.Yset_of_not_Om`
- `YangBounds.Slope.Brent.cVec_zero_off_Om`
- `YangBounds.Slope.Brent.c_comb_mem_Z`
- `YangBounds.Slope.Brent.uOnH_formula'`

### `lean/YangBounds/SlopeSixteen.lean` (41)

- `YangBounds.Slope.Brent.Dsp`
- `YangBounds.Slope.Brent.EEOm`
- `YangBounds.Slope.Brent.Epow`
- `YangBounds.Slope.Brent.K2E`
- `YangBounds.Slope.Brent.Mspace`
- `YangBounds.Slope.Brent.Mzero`
- `YangBounds.Slope.Brent.S_eq_Kprime`
- `YangBounds.Slope.Brent.Xpair`
- `YangBounds.Slope.Brent.ZH`
- `YangBounds.Slope.Brent.brentU_eq_ext`
- `YangBounds.Slope.Brent.brent_pair_facts`
- `YangBounds.Slope.Brent.deltaH`
- `YangBounds.Slope.Brent.deltaH_apply`
- `YangBounds.Slope.Brent.deltaH_mem_J30`
- `YangBounds.Slope.Brent.dspEquiv`
- `YangBounds.Slope.Brent.epowEquiv`
- `YangBounds.Slope.Brent.eta`
- `YangBounds.Slope.Brent.finrank_Epow`
- `YangBounds.Slope.Brent.finrank_HE_add_bE`
- `YangBounds.Slope.Brent.finrank_Mspace_ge`
- `YangBounds.Slope.Brent.finrank_Mspace_le`
- `YangBounds.Slope.Brent.finrank_Mzero_le`
- `YangBounds.Slope.Brent.finrank_inf_ker_add`
- `YangBounds.Slope.Brent.gradV`
- `YangBounds.Slope.Brent.jSyz`
- `YangBounds.Slope.Brent.jSyz_apply`
- `YangBounds.Slope.Brent.jSyz_mem_J30`
- `YangBounds.Slope.Brent.kernel_count`
- `YangBounds.Slope.Brent.koszulDiff`
- `YangBounds.Slope.Brent.mem_Epow`
- `YangBounds.Slope.Brent.mem_K2E`
- `YangBounds.Slope.Brent.mem_Mspace`
- `YangBounds.Slope.Brent.psiCube`
- `YangBounds.Slope.Brent.quadraticEval_H_apply`
- `YangBounds.Slope.Brent.row_identity`
- `YangBounds.Slope.Brent.rowsLHS`
- `YangBounds.Slope.Brent.rowsLHS_apply`
- `YangBounds.Slope.Brent.rows_injective`
- `YangBounds.Slope.Brent.rows_mem`
- `YangBounds.Slope.Brent.rows_of_mem`
- `YangBounds.Slope.Brent.triangle_coupling`

### `lean/YangBounds/SlopeSixteenCharTwoClose.lean` (15)

- `YangBounds.Slope.Brent.DE`
- `YangBounds.Slope.Brent.DH`
- `YangBounds.Slope.Brent.diagEval`
- `YangBounds.Slope.Brent.diagEval_apply`
- `YangBounds.Slope.Brent.diagPart`
- `YangBounds.Slope.Brent.mem_DE`
- `YangBounds.Slope.Brent.offdiag_zero`
- `YangBounds.Slope.Brent.piN_of_psi_zero`
- `YangBounds.Slope.Brent.rowErr`
- `YangBounds.Slope.Brent.rowErr_mem_EE`
- `YangBounds.Slope.Brent.six_E_le`
- `YangBounds.Slope.Brent.theta_grad_ker`
- `YangBounds.Slope.Brent.triJ`
- `YangBounds.Slope.Brent.triJ_mem`
- `YangBounds.Slope.Brent.witness_kernel_diag`

### `lean/YangBounds/SlopeSixtyThreeCharTwo.lean` (7)

- `YangBounds.Slope.Brent.DEprime`
- `YangBounds.Slope.Brent.DEprime_le_DE`
- `YangBounds.Slope.Brent.brentU_jDiag_eq_zero`
- `YangBounds.Slope.Brent.jDiag`
- `YangBounds.Slope.Brent.jDiag_add`
- `YangBounds.Slope.Brent.jDiag_smul`
- `YangBounds.Slope.Brent.mem_DEprime`

### `lean/YangBounds/SlopeTwentyOne.lean` (4)

- `YangBounds.Slope.Brent.c_comb_Kprime`
- `YangBounds.Slope.Brent.onSet_Om_cLam_mul`
- `YangBounds.Slope.Brent.onSet_Om_of_Y_zero`
- `YangBounds.Slope.Brent.onSet_mul_left'`

### `lean/YangBounds/SmallRanksNine.lean` (5)

- `YangBounds.exclude_nine_short_scaled`
- `YangBounds.nine_algorithm_length_bound`
- `YangBounds.nine_short_profiles`
- `YangBounds.rank_3_2_9`
- `YangBounds.two_ne_zero_ratFunc`

### `lean/YangBounds/TorusBoundN.lean` (10)

- `YangBounds.Rigid.CubicData.dfc_card_le_three`
- `YangBounds.Rigid.RootBasis.rootCrd_nonprop`
- `YangBounds.Rigid.caseA_contradiction`
- `YangBounds.Rigid.chart_eq_smul`
- `YangBounds.Rigid.chart_equations`
- `YangBounds.Rigid.defective_card_le_three`
- `YangBounds.Rigid.delta_ne_zero`
- `YangBounds.Rigid.det_ne_zero_of_linearIndependent`
- `YangBounds.Rigid.torus_bound`
- `YangBounds.Rigid.torus_bound_of_coeff`

### `lean/YangBounds/TorusCoreN.lean` (13)

- `YangBounds.Rigid.card_le_natDegree_of_injOn`
- `YangBounds.Rigid.chart_fiber`
- `YangBounds.Rigid.elimH`
- `YangBounds.Rigid.elimH_ne_zero`
- `YangBounds.Rigid.elimJ`
- `YangBounds.Rigid.elim_identity_six`
- `YangBounds.Rigid.eval_elimH`
- `YangBounds.Rigid.eval_elimH_eq_zero`
- `YangBounds.Rigid.natDegree_elimH_le`
- `YangBounds.Rigid.regular_fiber_unique`
- `YangBounds.Rigid.singular_parameter`
- `YangBounds.Rigid.torus_bound_affine`
- `YangBounds.Rigid.torus_bound_singular`

### `lean/YangBounds/Upper3x2x6.lean` (6)

- `YangBounds.Upper3x2x6.algorithm`
- `YangBounds.Upper3x2x6.intForm`
- `YangBounds.Upper3x2x6.tensor_identity`
- `YangBounds.Upper3x2x6.u`
- `YangBounds.Upper3x2x6.v`
- `YangBounds.Upper3x2x6.w`

### `lean/YangBounds/Upper3x2x9.lean` (9)

- `YangBounds.BilinearAlgorithm.appendColumns`
- `YangBounds.Upper3x2x9.algorithm`
- `YangBounds.Upper3x2x9.rank_three_two_nine_le_45`
- `YangBounds.Upper3x2x9.algorithmThree`
- `YangBounds.Upper3x2x9.tensor_identity_three`
- `YangBounds.Upper3x2x9.u₃`
- `YangBounds.Upper3x2x9.v₃`
- `YangBounds.Upper3x2x9.w₃`
- `YangBounds.restrictColumns`

### `lean/YangBounds/YangN3.lean` (5)

- `YangBounds.YangN3.sn1_of_stronglyNormalized`
- `YangBounds.YangN3.sn2_family_eq`
- `YangBounds.YangN3.sn2_of_stronglyNormalized`
- `YangBounds.YangN3.yang_n3_infinite`
- `YangBounds.YangN3.yang_theorem_one_proof`

### `lean/YangBounds/YangN3Teil1.lean` (13)

- `YangBounds.BilinearAlgorithm.baseChange`
- `YangBounds.BilinearAlgorithm.baseChange_alpha_map`
- `YangBounds.BilinearAlgorithm.baseChange_beta_map`
- `YangBounds.BilinearAlgorithm.coeff_equation`
- `YangBounds.algorithm_bound_of_infinite`
- `YangBounds.exists_infinite_extension`
- `YangBounds.extendForm`
- `YangBounds.extendForm_apply`
- `YangBounds.extendForm_map`
- `YangBounds.infinite_ratFunc`
- `YangBounds.unitMatrix_mul_unitMatrix_apply`
- `YangBounds.yang_theorem_one_algorithm_of_infinite`
- `YangBounds.yang_theorem_one_of_infinite`

### `lean/YangBounds/YangN3Teil2.lean` (48)

- `YangBounds.YangN3Teil2.IsNonzeroPolyFun`
- `YangBounds.YangN3Teil2.IsNonzeroPolyFun.mul`
- `YangBounds.YangN3Teil2.IsNonzeroPolyFun.prod`
- `YangBounds.YangN3Teil2.IsPolyFun`
- `YangBounds.YangN3Teil2.IsPolyFun.add`
- `YangBounds.YangN3Teil2.IsPolyFun.const`
- `YangBounds.YangN3Teil2.IsPolyFun.coord`
- `YangBounds.YangN3Teil2.IsPolyFun.det`
- `YangBounds.YangN3Teil2.IsPolyFun.mul`
- `YangBounds.YangN3Teil2.IsPolyFun.of_linear`
- `YangBounds.YangN3Teil2.IsPolyFun.sum`
- `YangBounds.YangN3Teil2.StronglyNormalized`
- `YangBounds.YangN3Teil2.Var`
- `YangBounds.YangN3Teil2.alpha_isNonzeroPolyFun`
- `YangBounds.YangN3Teil2.basisVec`
- `YangBounds.YangN3Teil2.changeBasis`
- `YangBounds.YangN3Teil2.changeBasis_alpha_apply`
- `YangBounds.YangN3Teil2.colS`
- `YangBounds.YangN3Teil2.detS_isNonzeroPolyFun`
- `YangBounds.YangN3Teil2.detT_isNonzeroPolyFun`
- `YangBounds.YangN3Teil2.exists_stronglyNormalized`
- `YangBounds.YangN3Teil2.exists_suppPoly`
- `YangBounds.YangN3Teil2.exists_vecMul_ne_zero`
- `YangBounds.YangN3Teil2.lemmaA`
- `YangBounds.YangN3Teil2.linearForm_eq_zero_of_unitMatrix`
- `YangBounds.YangN3Teil2.linearForm_outer_eq_sum`
- `YangBounds.YangN3Teil2.lmap`
- `YangBounds.YangN3Teil2.lmap_add_left`
- `YangBounds.YangN3Teil2.lmap_apply`
- `YangBounds.YangN3Teil2.lmap_injective`
- `YangBounds.YangN3Teil2.lmap_injective_of_supp`
- `YangBounds.YangN3Teil2.lmap_smul_left`
- `YangBounds.YangN3Teil2.matS`
- `YangBounds.YangN3Teil2.matT`
- `YangBounds.YangN3Teil2.mul_unitMatrix_mul`
- `YangBounds.YangN3Teil2.outer`
- `YangBounds.YangN3Teil2.outer_add_left`
- `YangBounds.YangN3Teil2.outer_add_right`
- `YangBounds.YangN3Teil2.outer_basisVec`
- `YangBounds.YangN3Teil2.outer_mul`
- `YangBounds.YangN3Teil2.outer_smul_left`
- `YangBounds.YangN3Teil2.outer_smul_right`
- `YangBounds.YangN3Teil2.removeZeroAlpha`
- `YangBounds.YangN3Teil2.removeZeroAlpha_alpha_ne_zero`
- `YangBounds.YangN3Teil2.removeZeroAlpha_length_le`
- `YangBounds.YangN3Teil2.rowT`
- `YangBounds.YangN3Teil2.sum_smul_outer`
- `YangBounds.YangN3Teil2.supp`

### `lean/YangBounds/YangN3Teil3.lean` (63)

- `YangBounds.YangN3Teil3.Fq`
- `YangBounds.YangN3Teil3.G1_bvec_injective`
- `YangBounds.YangN3Teil3.G2_W_surjective`
- `YangBounds.YangN3Teil3.G3_finrank_ker_W`
- `YangBounds.YangN3Teil3.G4_f0_injective`
- `YangBounds.YangN3Teil3.H`
- `YangBounds.YangN3Teil3.J`
- `YangBounds.YangN3Teil3.J_le_ker`
- `YangBounds.YangN3Teil3.Kbar`
- `YangBounds.YangN3Teil3.L`
- `YangBounds.YangN3Teil3.N`
- `YangBounds.YangN3Teil3.P1`
- `YangBounds.YangN3Teil3.P2`
- `YangBounds.YangN3Teil3.P3`
- `YangBounds.YangN3Teil3.SN1`
- `YangBounds.YangN3Teil3.SN2`
- `YangBounds.YangN3Teil3.Ssub`
- `YangBounds.YangN3Teil3.W`
- `YangBounds.YangN3Teil3.W_mul`
- `YangBounds.YangN3Teil3.avec`
- `YangBounds.YangN3Teil3.bvec`
- `YangBounds.YangN3Teil3.cancel_left`
- `YangBounds.YangN3Teil3.e22`
- `YangBounds.YangN3Teil3.e32`
- `YangBounds.YangN3Teil3.emb`
- `YangBounds.YangN3Teil3.emb_injective`
- `YangBounds.YangN3Teil3.f`
- `YangBounds.YangN3Teil3.f_apply`
- `YangBounds.YangN3Teil3.finrank_J`
- `YangBounds.YangN3Teil3.finrank_Kbar`
- `YangBounds.YangN3Teil3.finrank_map_add_finrank_inf_ker`
- `YangBounds.YangN3Teil3.finrank_map_mkQ_add`
- `YangBounds.YangN3Teil3.finrank_prod_submodule`
- `YangBounds.YangN3Teil3.finrank_range_prod_le`
- `YangBounds.YangN3Teil3.flag`
- `YangBounds.YangN3Teil3.g`
- `YangBounds.YangN3Teil3.g_emb`
- `YangBounds.YangN3Teil3.ineq_G`
- `YangBounds.YangN3Teil3.lemma_B`
- `YangBounds.YangN3Teil3.lemma_C_f`
- `YangBounds.YangN3Teil3.lemma_C_g`
- `YangBounds.YangN3Teil3.lemma_F`
- `YangBounds.YangN3Teil3.lemma_H`
- `YangBounds.YangN3Teil3.lemma_I`
- `YangBounds.YangN3Teil3.lmul`
- `YangBounds.YangN3Teil3.lmul_emb`
- `YangBounds.YangN3Teil3.mem_N_iff`
- `YangBounds.YangN3Teil3.prodMap`
- `YangBounds.YangN3Teil3.prodMap_apply`
- `YangBounds.YangN3Teil3.prodSubmoduleEquiv`
- `YangBounds.YangN3Teil3.range_le_Kbar`
- `YangBounds.YangN3Teil3.rank_L_le_q`
- `YangBounds.YangN3Teil3.yang_n3_of_stronglyNormalized`
- `YangBounds.YangN3Teil3.Φ`
- `YangBounds.YangN3Teil3.Φ₂`
- `YangBounds.YangN3Teil3.Φ₃`
- `YangBounds.YangN3Teil3.γ`
- `YangBounds.YangN3Teil3.γ_apply`
- `YangBounds.YangN3Teil3.π`
- `YangBounds.YangN3Teil3.π_eq_zero_iff`
- `YangBounds.YangN3Teil3.φ`
- `YangBounds.YangN3Teil3.φ0_injective`
- `YangBounds.YangN3Teil3.φ_apply`

## Programm

`.github/scripts/s18_dependencies.lean.txt`, unverändert:

```lean
/-
S18-01: dependency list of the theorem of the stage-18 solution file
`MatMulRank/SolutionRankNine.lean` (protocol 0.22, section 3, stage 18, "Schlusslauf"). Run
from lean/ after `lake build`, from a copy with the extension `.lean`:

    cp ../.github/scripts/s18_dependencies.lean.txt /tmp/s18_dependencies.lean
    lake env lean /tmp/s18_dependencies.lean

The program only reads the environment that Lean builds from the import below. It changes
no Lean file and adds no declaration. It is `.github/scripts/s16_dependencies.lean.txt`
(stage 16, unchanged) with a different import and the start constant of stage 18; the closure
and the counting are the same. It imports `MatMulRank.SolutionRankNine` and no other statement
or solution file. Its output is the source of `lean/prosa/s18_abhaengigkeiten.md`, which is
written in the final run of stage 18.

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
import MatMulRank.SolutionRankNine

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
  [`MatMulRank.rank_three_two_nine_eq_45_all]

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
