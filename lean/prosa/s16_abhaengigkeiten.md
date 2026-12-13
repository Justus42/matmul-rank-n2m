# Abhängigkeitsliste der neun Sätze der Stufe 16

Auftrag S16-05 (Stufe 16), nach `PROTOKOLL.md` Version 0.20, Abschnitt 3, Stufe 16, Absatz „Schlusslauf“. Diese Datei setzt keinen Status und ändert keine Lean-Datei.

## Herkunft

- Sätze: die neun Sätze `MatMulRank.rank_16`, `MatMulRank.ranks_13_to_15`, `MatMulRank.upper_floor16`, `MatMulRank.upper_floor25`, `MatMulRank.lower_all`, `MatMulRank.lower_ne_two`, `MatMulRank.rank_25_bounds`, `MatMulRank.rank_99_bounds` und `MatMulRank.limit_bounds` in `lean/MatMulRank/SolutionPappus.lean`. Die Nummern 1 bis 9 unten folgen dieser Reihenfolge.
- Erzeugt von Lean: Programm `.github/scripts/s16_dependencies.lean.txt` aus S16-01 (SHA-256 `f14118fbb998f9491f05afdafa0895a1e86d79fac60ef4c43060fb5cec6d2b8e`, Wortlaut unten), als Kopie mit der Endung `.lean` ausgeführt mit `lake env lean` in `lean/` nach `lake build`, Lean `v4.36.0`, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` laut `lean/lake-manifest.json`. Es importiert `MatMulRank.SolutionPappus` und keine andere Aussagen- oder Lösungsdatei; der Workflow-Schritt bricht sonst ab.
- Lauf: Workflow „Second run (fresh build + lean4checker)“ (`.github/workflows/zweitlauf.yml`), Lauf 49110483286, Job 151068848975, Schritt „Dependency list of the nine stage 16 theorems (S16-01)“, geprüfter Commit `be22c616ed00c109f37d3a317a8a116d26277156` (Kopf von Pull Request 1072). Lauf und Job sind „success“. Die Zeile `program sha256` im Log nennt denselben SHA-256 wie oben.
- Gleichheit mit `stufe16`: Zwischen `be22c61` und dem Kopf `d6872a4` von `stufe16`, auf dem diese Datei entsteht, ist unter `lean/` außer `lean/prosa/` und unter `.github/` nichts geändert (`git diff be22c61 d6872a4 -- lean .github ':!lean/prosa'` leer). Programm, Lean-Dateien und Importe sind also dieselben. Der Schlusslauf (`lean/prosa/s16_05_schlusslauf.md`) vergleicht die Zeilen `DEPS-…` seines eigenen Laufs mit denen, aus denen diese Datei entstanden ist.
- Übertragen: Die Zeilen `DEPS-…` stammen aus dem Job-Log. Das Artefakt `s16-dependencies` war aus der Arbeitsumgebung nicht abrufbar, der Blob-Speicher antwortet mit 403. Ein Skript hat die Tabellen und Listen unten aus den Zeilen `DEPS-CLOSURE`, `DEPS-FILE`, `DEPS-DECL`, `DEPS-MODULES`, `DEPS-NOT-REACHED` und `DEPS-TOTAL` gebaut, ohne Zahlen oder Namen zu ändern. Es hat dabei geprüft:
  - Je Satz und Datei ist die Zahl der Zeilen `DEPS-DECL` gleich `used`, und `used + unused` ist gleich `declarations`.
  - Die Summen je Satz sind gleich `DEPS-TOTAL`.
  - Die Zahl der erreichten und nicht erreichten Dateien ist gleich `DEPS-MODULES`.
  - `declarations` ist für jede Datei bei allen neun Sätzen gleich.
  - Erreichte und von keinem Satz erreichte Dateien ergeben zusammen die 162 geladenen Projektmodule.

  Der Abschnitt „Alle neun Sätze zusammen“ ist aus diesen Zeilen abgeleitet (Vereinigung der benutzten Deklarationen), nicht vom Lean-Programm ausgegeben.

## Was gezählt wird

- **Abhängigkeit:** Vom Satz aus folgt das Programm jeder Konstanten, die im Typ oder im Wert (Definitionen, Sätze, opake Konstanten; bei `Expr.proj` auch der Strukturname) einer schon erreichten Konstanten vorkommt. Es hält an Konstanten, die nicht in einem Modul von `YangBounds` oder `MatMulRank` stehen (Lean-Kern, Mathlib); diese können nicht auf Projektkonstanten verweisen.
- **Deklaration:** eine Konstante eines Projektmoduls, deren Name (bei privaten Namen der Benutzername) nicht intern ist, die kein Hilfsrekursor, kein `noConfusion`, kein Rekursor und kein Matcher ist und die eine Quelltextstelle hat (`findDeclarationRanges?`). Erzeugte Konstanten wie Gleichungslemmata oder `_proof_` zählen als **Hilfskonstanten** und stehen getrennt.
- **benutzt** heißt: erreicht; **nicht benutzt**: Deklaration der Datei, die nicht erreicht wird. Dateien, aus denen ein Satz keine Konstante erreicht, stehen in der Liste „nicht erreicht“. Geladen sind die 162 Projektmodule, die `MatMulRank.SolutionPappus` importiert.

## Die 42 portierten Dateien

Von den 42 in Stufe 16 portierten Dateien unter `lean/YangBounds/` erreichen die neun Sätze 38. Vier erreicht keiner der neun Sätze über Konstanten: `lean/YangBounds/PappusFloor.lean`, `lean/YangBounds/PappusFour.lean`, `lean/YangBounds/PappusThreeLarge.lean` und `lean/YangBounds/PappusThreeSmall.lean`. Sie sind im Importabschluss, weil andere portierte Dateien sie importieren (Bericht zu S16-01, Abschnitt 2). Keine F108-Datei ist geladen.

## Übersicht

Je Satz die Zahlen aus `DEPS-CLOSURE`, `DEPS-MODULES` und `DEPS-TOTAL`.

| Nr. | Satz | Projektkonstanten erreicht | davon Sätze | Dateien erreicht | nicht erreicht | benutzte Deklarationen | nicht benutzte Deklarationen (in erreichten Dateien) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | `MatMulRank.rank_16` | 3107 | 2776 | 88 | 74 | 1251 | 392 |
| 2 | `MatMulRank.ranks_13_to_15` | 3168 | 2822 | 94 | 68 | 1284 | 389 |
| 3 | `MatMulRank.upper_floor16` | 3245 | 2887 | 102 | 60 | 1314 | 396 |
| 4 | `MatMulRank.upper_floor25` | 3238 | 2880 | 102 | 60 | 1314 | 409 |
| 5 | `MatMulRank.lower_all` | 1112 | 874 | 68 | 94 | 770 | 999 |
| 6 | `MatMulRank.lower_ne_two` | 1081 | 846 | 64 | 98 | 752 | 985 |
| 7 | `MatMulRank.rank_25_bounds` | 1204 | 929 | 76 | 86 | 824 | 1013 |
| 8 | `MatMulRank.rank_99_bounds` | 1428 | 1080 | 73 | 89 | 1010 | 1019 |
| 9 | `MatMulRank.limit_bounds` | 3810 | 3311 | 112 | 50 | 1748 | 581 |

Alle neun Sätze zusammen erreichen 129 der 162 geladenen Projektdateien; 33 erreicht keiner. In den erreichten Dateien sind 1827 Deklarationen von mindestens einem Satz benutzt und 566 von keinem.

## Alle neun Sätze zusammen: Dateien

Abgeleitet aus den Zeilen `DEPS-FILE` und `DEPS-DECL`: **benutzt** heißt von mindestens einem der neun Sätze erreicht, **nicht benutzt** heißt von keinem erreicht. Die Spalte „Deklarationen“ ist der Wert `declarations` aus `DEPS-FILE` (für jede Datei bei allen Sätzen gleich). Die letzte Spalte nennt die Nummern der Sätze, die die Datei erreichen.

| Datei | benutzt | nicht benutzt | Deklarationen | Hilfskonstanten (alle) | erreicht von Satz |
|---|---:|---:|---:|---:|---|
| `lean/MatMulRank/Definitions.lean` | 7 | 0 | 7 | 13 | alle |
| `lean/MatMulRank/Solution.lean` | 4 | 2 | 6 | 0 | alle |
| `lean/MatMulRank/SolutionFamily.lean` | 1 | 0 | 1 | 0 | 1, 2, 3, 4, 9 |
| `lean/MatMulRank/SolutionFamily3.lean` | 1 | 0 | 1 | 0 | 1, 2, 3, 4, 9 |
| `lean/MatMulRank/SolutionPappus.lean` | 11 | 0 | 11 | 2 | alle |
| `lean/MatMulRank/YangPlusOneBundle.lean` | 1 | 0 | 1 | 10 | 1, 2, 3, 4, 9 |
| `lean/YangBounds/Basic.lean` | 14 | 2 | 16 | 18 | alle |
| `lean/YangBounds/CeilBound.lean` | 1 | 0 | 1 | 0 | 1, 2, 3, 4, 9 |
| `lean/YangBounds/Fam3Endsatz.lean` | 2 | 0 | 2 | 2 | 1, 2, 3, 4, 9 |
| `lean/YangBounds/Fam3Frame.lean` | 1 | 0 | 1 | 2 | 1, 2, 3, 4, 9 |
| `lean/YangBounds/Fam3J30.lean` | 3 | 0 | 3 | 1 | alle |
| `lean/YangBounds/Fam3K1.lean` | 2 | 0 | 2 | 0 | alle |
| `lean/YangBounds/Fam3K2.lean` | 1 | 0 | 1 | 8 | 1, 2, 3, 4, 9 |
| `lean/YangBounds/Fam3K3.lean` | 10 | 0 | 10 | 10 | alle |
| `lean/YangBounds/Fam3Kern.lean` | 1 | 0 | 1 | 4 | 1, 2, 3, 4, 9 |
| `lean/YangBounds/Fam3Kpp.lean` | 1 | 0 | 1 | 2 | 1, 2, 3, 4, 9 |
| `lean/YangBounds/Fam3Restfall.lean` | 1 | 0 | 1 | 13 | 1, 2, 3, 4, 9 |
| `lean/YangBounds/Fam3SatzK.lean` | 1 | 0 | 1 | 1 | 1, 2, 3, 4, 9 |
| `lean/YangBounds/Fam3Spaces.lean` | 1 | 0 | 1 | 7 | 1, 2, 3, 4, 9 |
| `lean/YangBounds/FamBasics.lean` | 16 | 0 | 16 | 10 | alle |
| `lean/YangBounds/FamBrent.lean` | 3 | 0 | 3 | 2 | alle |
| `lean/YangBounds/FamDefs.lean` | 7 | 0 | 7 | 7 | alle |
| `lean/YangBounds/FamDelta.lean` | 1 | 0 | 1 | 3 | alle |
| `lean/YangBounds/FamEndsatz.lean` | 2 | 0 | 2 | 2 | 1, 2, 3, 4, 9 |
| `lean/YangBounds/FamFrame.lean` | 2 | 0 | 2 | 2 | alle |
| `lean/YangBounds/FamG4.lean` | 2 | 0 | 2 | 0 | 1, 2, 3, 4, 9 |
| `lean/YangBounds/FamGM.lean` | 11 | 0 | 11 | 4 | 1, 2, 3, 4, 9 |
| `lean/YangBounds/FamKern.lean` | 1 | 0 | 1 | 1 | 1, 2, 3, 4, 9 |
| `lean/YangBounds/FamLocal.lean` | 1 | 0 | 1 | 4 | 1, 2, 3, 4, 9 |
| `lean/YangBounds/FamOperators.lean` | 1 | 0 | 1 | 5 | 1, 2, 3, 4, 9 |
| `lean/YangBounds/FamRestfall.lean` | 2 | 0 | 2 | 9 | 1, 2, 3, 4, 9 |
| `lean/YangBounds/FamSatzG.lean` | 1 | 0 | 1 | 18 | 1, 2, 3, 4, 9 |
| `lean/YangBounds/FamV0.lean` | 13 | 0 | 13 | 6 | alle |
| `lean/YangBounds/K327APoints.lean` | 8 | 0 | 8 | 3 | alle |
| `lean/YangBounds/K327Basics.lean` | 3 | 3 | 6 | 3 | alle |
| `lean/YangBounds/K327Brent.lean` | 2 | 3 | 5 | 1 | alle |
| `lean/YangBounds/K327Decomp.lean` | 10 | 3 | 13 | 4 | alle |
| `lean/YangBounds/K327Defs.lean` | 29 | 7 | 36 | 26 | alle |
| `lean/YangBounds/K327Fibers.lean` | 17 | 0 | 17 | 4 | 1, 2, 3, 4, 9 |
| `lean/YangBounds/K327Frame.lean` | 1 | 2 | 3 | 1 | 1, 2, 3, 4, 9 |
| `lean/YangBounds/K327LemmaA.lean` | 1 | 0 | 1 | 5 | alle |
| `lean/YangBounds/K327Local.lean` | 4 | 1 | 5 | 3 | 1, 2, 3, 4, 9 |
| `lean/YangBounds/K327Operators.lean` | 7 | 1 | 8 | 14 | 1, 2, 3, 4, 9 |
| `lean/YangBounds/K327PairForms.lean` | 12 | 0 | 12 | 0 | alle |
| `lean/YangBounds/K327Restfall.lean` | 1 | 1 | 2 | 8 | 1, 2, 3, 4, 9 |
| `lean/YangBounds/K327SatzG.lean` | 7 | 1 | 8 | 30 | alle |
| `lean/YangBounds/K327Scale.lean` | 7 | 0 | 7 | 7 | alle |
| `lean/YangBounds/K327Spaces.lean` | 0 | 15 | 15 | 10 | alle |
| `lean/YangBounds/K327VectorW.lean` | 5 | 1 | 6 | 9 | 1, 2, 3, 4, 9 |
| `lean/YangBounds/KernsatzAlgebra.lean` | 43 | 4 | 47 | 46 | 8, 9 |
| `lean/YangBounds/KernsatzB.lean` | 48 | 1 | 49 | 51 | 8, 9 |
| `lean/YangBounds/KernsatzEnd.lean` | 10 | 8 | 18 | 24 | 8, 9 |
| `lean/YangBounds/KernsatzF.lean` | 98 | 2 | 100 | 63 | 8, 9 |
| `lean/YangBounds/KernsatzNet.lean` | 40 | 6 | 46 | 8 | 8, 9 |
| `lean/YangBounds/PappusAsymptotic.lean` | 5 | 4 | 9 | 12 | 4, 9 |
| `lean/YangBounds/PappusBinary16.lean` | 5 | 0 | 5 | 8 | 1, 3, 9 |
| `lean/YangBounds/PappusBinary18.lean` | 3 | 0 | 3 | 8 | 3 |
| `lean/YangBounds/PappusCheck.lean` | 25 | 0 | 25 | 30 | 1, 2, 3, 4, 7, 9 |
| `lean/YangBounds/PappusData13.lean` | 8 | 0 | 8 | 8 | 2, 3, 4 |
| `lean/YangBounds/PappusData14.lean` | 4 | 0 | 4 | 7 | 2, 3, 4 |
| `lean/YangBounds/PappusData15.lean` | 2 | 0 | 2 | 6 | 2, 3, 4 |
| `lean/YangBounds/PappusData16.lean` | 2 | 0 | 2 | 6 | 2, 3, 4 |
| `lean/YangBounds/PappusData17.lean` | 2 | 0 | 2 | 6 | 3 |
| `lean/YangBounds/PappusData18.lean` | 1 | 0 | 1 | 0 | 3 |
| `lean/YangBounds/PappusData25Poly.lean` | 1 | 0 | 1 | 0 | 4, 7 |
| `lean/YangBounds/PappusData25Q.lean` | 1 | 0 | 1 | 0 | 4, 7 |
| `lean/YangBounds/PappusData25Three.lean` | 1 | 0 | 1 | 0 | 4, 7 |
| `lean/YangBounds/PappusDyadic.lean` | 8 | 0 | 8 | 3 | 1, 2, 3, 4, 7, 9 |
| `lean/YangBounds/PappusFloor13.lean` | 1 | 0 | 1 | 5 | 3 |
| `lean/YangBounds/PappusFloor16.lean` | 2 | 1 | 3 | 6 | 3 |
| `lean/YangBounds/PappusHopcroftKerr.lean` | 11 | 0 | 11 | 8 | 3, 4, 9 |
| `lean/YangBounds/PappusLift25.lean` | 9 | 1 | 10 | 20 | 4, 7 |
| `lean/YangBounds/PappusParameter.lean` | 7 | 3 | 10 | 5 | 2, 3, 4 |
| `lean/YangBounds/PappusPolynomial.lean` | 16 | 0 | 16 | 27 | 1, 2, 3, 4, 7, 9 |
| `lean/YangBounds/PappusRank.lean` | 4 | 6 | 10 | 2 | 1, 2, 3, 4, 9 |
| `lean/YangBounds/PappusRank13.lean` | 5 | 0 | 5 | 4 | 2, 3, 4 |
| `lean/YangBounds/PappusRank14.lean` | 4 | 0 | 4 | 3 | 2, 3, 4 |
| `lean/YangBounds/PappusThree.lean` | 2 | 4 | 6 | 2 | 4, 7 |
| `lean/YangBounds/R328D.lean` | 6 | 6 | 12 | 5 | alle |
| `lean/YangBounds/R328Defs.lean` | 9 | 1 | 10 | 8 | alle |
| `lean/YangBounds/R328Fasern.lean` | 7 | 3 | 10 | 17 | alle |
| `lean/YangBounds/S4BedingterAusschluss.lean` | 22 | 20 | 42 | 20 | alle |
| `lean/YangBounds/S8KppAnwendung.lean` | 7 | 1 | 8 | 4 | alle |
| `lean/YangBounds/S8KppDimBound.lean` | 12 | 1 | 13 | 8 | alle |
| `lean/YangBounds/Slope165.lean` | 4 | 1 | 5 | 5 | 5, 7, 8, 9 |
| `lean/YangBounds/Slope558.lean` | 7 | 4 | 11 | 10 | 5, 6, 7, 8, 9 |
| `lean/YangBounds/Slope626.lean` | 1 | 8 | 9 | 9 | 5, 7, 8, 9 |
| `lean/YangBounds/SlopeBrentFixed.lean` | 42 | 4 | 46 | 21 | alle |
| `lean/YangBounds/SlopeBrentImage.lean` | 13 | 3 | 16 | 13 | 5, 6, 7, 8, 9 |
| `lean/YangBounds/SlopeBrentLift.lean` | 8 | 3 | 11 | 14 | 5, 6, 7, 8, 9 |
| `lean/YangBounds/SlopeBrentMoving.lean` | 22 | 28 | 50 | 31 | alle |
| `lean/YangBounds/SlopeConstantInputs.lean` | 73 | 15 | 88 | 55 | 5, 6, 7, 8, 9 |
| `lean/YangBounds/SlopeDimensions.lean` | 11 | 3 | 14 | 21 | alle |
| `lean/YangBounds/SlopeErrorSpace.lean` | 8 | 16 | 24 | 19 | alle |
| `lean/YangBounds/SlopeFiberK52.lean` | 14 | 20 | 34 | 34 | alle |
| `lean/YangBounds/SlopeFifteen.lean` | 79 | 15 | 94 | 430 | alle |
| `lean/YangBounds/SlopeFrame.lean` | 24 | 1 | 25 | 27 | alle |
| `lean/YangBounds/SlopeGrowth.lean` | 8 | 4 | 12 | 14 | alle |
| `lean/YangBounds/SlopeGrowthTwo.lean` | 16 | 4 | 20 | 27 | 1, 2, 3, 4, 9 |
| `lean/YangBounds/SlopeHasse.lean` | 51 | 11 | 62 | 33 | alle |
| `lean/YangBounds/SlopeKappa.lean` | 1 | 20 | 21 | 25 | 5, 6, 7, 8, 9 |
| `lean/YangBounds/SlopeMovingRelations1.lean` | 1 | 43 | 44 | 27 | alle |
| `lean/YangBounds/SlopeOmega.lean` | 16 | 14 | 30 | 25 | alle |
| `lean/YangBounds/SlopePairSpace.lean` | 26 | 33 | 59 | 42 | 5, 6, 7, 8, 9 |
| `lean/YangBounds/SlopePairSpacePlus.lean` | 1 | 13 | 14 | 13 | 5, 6, 7, 8, 9 |
| `lean/YangBounds/SlopePolynomial.lean` | 9 | 7 | 16 | 21 | alle |
| `lean/YangBounds/SlopePureLift.lean` | 6 | 3 | 9 | 10 | 5, 7, 8, 9 |
| `lean/YangBounds/SlopePureReturn.lean` | 6 | 3 | 9 | 10 | 5, 7, 8, 9 |
| `lean/YangBounds/SlopeQuadratic.lean` | 70 | 6 | 76 | 43 | alle |
| `lean/YangBounds/SlopeQuadraticBound.lean` | 2 | 1 | 3 | 6 | alle |
| `lean/YangBounds/SlopeQuadraticReturn.lean` | 43 | 6 | 49 | 34 | 5, 6, 7, 8, 9 |
| `lean/YangBounds/SlopeQuotientKappa.lean` | 32 | 10 | 42 | 28 | 5, 6, 7, 8, 9 |
| `lean/YangBounds/SlopeRestProfiles.lean` | 38 | 10 | 48 | 489 | alle |
| `lean/YangBounds/SlopeSixteen.lean` | 146 | 28 | 174 | 238 | alle |
| `lean/YangBounds/SlopeSixteenCharTwo.lean` | 39 | 30 | 69 | 133 | alle |
| `lean/YangBounds/SlopeSixteenCharTwoClose.lean` | 49 | 9 | 58 | 87 | alle |
| `lean/YangBounds/SlopeSixteenCharTwoWzero.lean` | 15 | 5 | 20 | 19 | 1, 2, 3, 4, 9 |
| `lean/YangBounds/SlopeSixteenCharTwoWzeroR1.lean` | 58 | 6 | 64 | 64 | 1, 2, 3, 4, 9 |
| `lean/YangBounds/SlopeSixteenCharTwoYline.lean` | 16 | 5 | 21 | 35 | 1, 2, 3, 4, 9 |
| `lean/YangBounds/SlopeSixtyThree.lean` | 1 | 17 | 18 | 9 | 5, 6, 7, 8, 9 |
| `lean/YangBounds/SlopeSixtyThreeCharTwo.lean` | 9 | 4 | 13 | 14 | 5, 6, 7, 8, 9 |
| `lean/YangBounds/SlopeSixtyThreeFinal.lean` | 12 | 9 | 21 | 19 | 5, 6, 7, 8, 9 |
| `lean/YangBounds/SlopeTwentyOne.lean` | 41 | 6 | 47 | 159 | alle |
| `lean/YangBounds/Upper3x2x9.lean` | 3 | 8 | 11 | 6 | 3, 4, 9 |
| `lean/YangBounds/YangN3.lean` | 5 | 0 | 5 | 2 | alle |
| `lean/YangBounds/YangN3Teil1.lean` | 14 | 3 | 17 | 3 | alle |
| `lean/YangBounds/YangN3Teil2.lean` | 48 | 4 | 52 | 25 | alle |
| `lean/YangBounds/YangN3Teil3.lean` | 63 | 8 | 71 | 74 | alle |
| `lean/YangBounds/YangPlusOneAnyChar.lean` | 4 | 1 | 5 | 12 | 1, 2, 3, 4, 9 |
| **Summe** | **1827** | **566** | **2393** | | |

### Von keinem der neun Sätze erreichte Projektdateien (33)

`lean/YangBounds/Bruecke444.lean`, `lean/YangBounds/Endsatz444.lean`, `lean/YangBounds/Gleich444.lean`, `lean/YangBounds/K327CaseE2SatzR.lean`, `lean/YangBounds/K327CaseE2Shape.lean`, `lean/YangBounds/K327CaseE3SatzR.lean`, `lean/YangBounds/K327CaseE3Shape.lean`, `lean/YangBounds/K327Closing.lean`, `lean/YangBounds/K327Koszul.lean`, `lean/YangBounds/K327SatzGM.lean`, `lean/YangBounds/Lemma13Prime.lean`, `lean/YangBounds/LemmaK444.lean`, `lean/YangBounds/LemmaP444.lean`, `lean/YangBounds/LemmaZ444.lean`, `lean/YangBounds/PappusFloor.lean`, `lean/YangBounds/PappusFour.lean`, `lean/YangBounds/PappusThreeLarge.lean`, `lean/YangBounds/PappusThreeSmall.lean`, `lean/YangBounds/SatzA444.lean`, `lean/YangBounds/SatzB444.lean`, `lean/YangBounds/SatzB444Final.lean`, `lean/YangBounds/SatzB444Poly.lean`, `lean/YangBounds/SatzC444Generisch.lean`, `lean/YangBounds/SatzC444Kern.lean`, `lean/YangBounds/SatzE444.lean`, `lean/YangBounds/SatzE444Buendel.lean`, `lean/YangBounds/SatzF444.lean`, `lean/YangBounds/Statements.lean`, `lean/YangBounds/Transponiert444.lean`, `lean/YangBounds/Upper3x2x6.lean`, `lean/YangBounds/Upper4x2x4.lean`, `lean/YangBounds/YangN4Haupt.lean`, `lean/YangBounds/YangN4Lemma13.lean`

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

### `lean/MatMulRank/SolutionFamily.lean` (1)

- `MatMulRank.lower_bound_family` (1, 2, 3, 4, 9)

### `lean/MatMulRank/SolutionFamily3.lean` (1)

- `MatMulRank.lower_bound_family3` (1, 2, 3, 4, 9)

### `lean/MatMulRank/SolutionPappus.lean` (11)

- `MatMulRank.limit_bounds` (9)
- `MatMulRank.lower_all` (5, 7, 8, 9)
- `MatMulRank.lower_ne_two` (6, 9)
- `MatMulRank.rank_16` (1, 9)
- `MatMulRank.rank_25_bounds` (7)
- `MatMulRank.rank_99_bounds` (8, 9)
- `MatMulRank.ranks_13_to_15` (2)
- `MatMulRank.slope_ge` (9)
- `MatMulRank.slope_le` (9)
- `MatMulRank.upper_floor16` (3)
- `MatMulRank.upper_floor25` (4)

### `lean/MatMulRank/YangPlusOneBundle.lean` (1)

- `MatMulRank.yang_plus_one_from_twelve` (1, 2, 3, 4, 9)

### `lean/YangBounds/Basic.lean` (14)

- `YangBounds.BilinearAlgorithm` (alle)
- `YangBounds.BilinearAlgorithm.alpha` (alle)
- `YangBounds.BilinearAlgorithm.beta` (alle)
- `YangBounds.BilinearAlgorithm.coeff` (alle)
- `YangBounds.BilinearAlgorithm.correct` (alle)
- `YangBounds.BilinearAlgorithm.mk` (alle)
- `YangBounds.entryForm` (alle)
- `YangBounds.exists_bilinearAlgorithm` (alle)
- `YangBounds.le_tensorRank_iff` (1, 2, 3, 4, 9)
- `YangBounds.standardAlgorithm` (alle)
- `YangBounds.tensorRank` (alle)
- `YangBounds.tensorRank_attained` (alle)
- `YangBounds.tensorRank_le` (alle)
- `YangBounds.unitMatrix` (alle)

### `lean/YangBounds/CeilBound.lean` (1)

- `YangBounds.ceil_bound_iff` (1, 2, 3, 4, 9)

### `lean/YangBounds/Fam3Endsatz.lean` (2)

- `YangBounds.Fam3.lower_bound_family3` (1, 2, 3, 4, 9)
- `YangBounds.Fam3.no_algorithm_family3` (1, 2, 3, 4, 9)

### `lean/YangBounds/Fam3Frame.lean` (1)

- `YangBounds.Fam3.no_zero_forms_fam3` (1, 2, 3, 4, 9)

### `lean/YangBounds/Fam3J30.lean` (3)

- `YangBounds.Fam3.finrank_J30_add_rank_L` (1, 2, 3, 4, 9)
- `YangBounds.Fam3.j30_finrank_cube` (alle)
- `YangBounds.Fam3.j30_range_L` (1, 2, 3, 4, 9)

### `lean/YangBounds/Fam3K1.lean` (2)

- `YangBounds.Fam3.k1` (alle)
- `YangBounds.Fam3.k1_theta_identity` (alle)

### `lean/YangBounds/Fam3K2.lean` (1)

- `YangBounds.Fam3.k2` (1, 2, 3, 4, 9)

### `lean/YangBounds/Fam3K3.lean` (10)

- `YangBounds.Fam3.jL` (alle)
- `YangBounds.Fam3.jL_apply` (alle)
- `YangBounds.Fam3.jL_injective` (alle)
- `YangBounds.Fam3.k3` (1, 2, 3, 4, 9)
- `YangBounds.Fam3.mem_V0_J` (1, 2, 3, 4, 9)
- `YangBounds.Fam3.piJ` (alle)
- `YangBounds.Fam3.piJ_eq` (alle)
- `YangBounds.Fam3.piJ_s_mem` (1, 2, 3, 4, 9)
- `YangBounds.Fam3.piJ_u_mem` (1, 2, 3, 4, 9)
- `YangBounds.Fam3.range_jL` (alle)

### `lean/YangBounds/Fam3Kern.lean` (1)

- `YangBounds.Fam3.kern_fam3` (1, 2, 3, 4, 9)

### `lean/YangBounds/Fam3Kpp.lean` (1)

- `YangBounds.Fam3.kpp_fam3` (1, 2, 3, 4, 9)

### `lean/YangBounds/Fam3Restfall.lean` (1)

- `YangBounds.Fam3.restfall_fam3` (1, 2, 3, 4, 9)

### `lean/YangBounds/Fam3SatzK.lean` (1)

- `YangBounds.Fam3.satzK` (1, 2, 3, 4, 9)

### `lean/YangBounds/Fam3Spaces.lean` (1)

- `YangBounds.Fam3.spaces_fam3` (1, 2, 3, 4, 9)

### `lean/YangBounds/FamBasics.lean` (16)

- `YangBounds.Fam.basics_J_eq` (1, 2, 3, 4, 9)
- `YangBounds.Fam.basics_Kprime_eq` (1, 2, 3, 4, 9)
- `YangBounds.Fam.basics_aVec_zero` (alle)
- `YangBounds.Fam.basics_f0N_eq` (1, 2, 3, 4, 9)
- `YangBounds.Fam.basics_f0S_eq` (1, 2, 3, 4, 9)
- `YangBounds.Fam.basics_finrank_Jspace` (1, 2, 3, 4, 9)
- `YangBounds.Fam.basics_finrank_map` (1, 2, 3, 4, 9)
- `YangBounds.Fam.basics_linearIndependent` (1, 2, 3, 4, 9)
- `YangBounds.Fam.basics_phi_eq` (1, 2, 3, 4, 9)
- `YangBounds.Fam.basics_phi_eq'` (1, 2, 3, 4, 9)
- `YangBounds.Fam.basics_phi_mem_map` (1, 2, 3, 4, 9)
- `YangBounds.Fam.basics_phi_zero` (1, 2, 3, 4, 9)
- `YangBounds.Fam.basics_phi_zero_mem` (1, 2, 3, 4, 9)
- `YangBounds.Fam.basics_range_L` (1, 2, 3, 4, 9)
- `YangBounds.Fam.scaled_basics_gen` (alle)
- `YangBounds.Fam.spaces_gen` (1, 2, 3, 4, 9)

### `lean/YangBounds/FamBrent.lean` (3)

- `YangBounds.Fam.brent_groups_gen` (alle)
- `YangBounds.Fam.decomp_gen` (alle)
- `YangBounds.Fam.famBrent_qVec_linearIndependent` (alle)

### `lean/YangBounds/FamDefs.lean` (7)

- `YangBounds.Fam.V0` (alle)
- `YangBounds.Fam.cube` (alle)
- `YangBounds.Fam.delta` (alle)
- `YangBounds.Fam.delta_apply` (alle)
- `YangBounds.Fam.mem_cube` (alle)
- `YangBounds.Fam.omega12` (alle)
- `YangBounds.Fam.subP1` (alle)

### `lean/YangBounds/FamDelta.lean` (1)

- `YangBounds.Fam.delta_props` (alle)

### `lean/YangBounds/FamEndsatz.lean` (2)

- `YangBounds.Fam.lower_bound_family` (1, 2, 3, 4, 9)
- `YangBounds.Fam.no_algorithm_family` (1, 2, 3, 4, 9)

### `lean/YangBounds/FamFrame.lean` (2)

- `YangBounds.Fam.frame_gen` (alle)
- `YangBounds.Fam.no_zero_forms_fam` (1, 2, 3, 4, 9)

### `lean/YangBounds/FamG4.lean` (2)

- `YangBounds.Fam.G4'_fam` (1, 2, 3, 4, 9)
- `YangBounds.Fam.G4fam_vanish_of_le_subP1` (1, 2, 3, 4, 9)

### `lean/YangBounds/FamGM.lean` (11)

- `YangBounds.Fam.gm_Kprime_le_Kpp` (1, 2, 3, 4, 9)
- `YangBounds.Fam.gm_aVec_mul_Kprime_mem` (1, 2, 3, 4, 9)
- `YangBounds.Fam.gm_aVec_zero` (1, 2, 3, 4, 9)
- `YangBounds.Fam.gm_cVec_eq` (1, 2, 3, 4, 9)
- `YangBounds.Fam.gm_mem_f0N` (1, 2, 3, 4, 9)
- `YangBounds.Fam.gm_mul_mem` (1, 2, 3, 4, 9)
- `YangBounds.Fam.gm_theta_J30` (1, 2, 3, 4, 9)
- `YangBounds.Fam.gm_theta_term_mem` (1, 2, 3, 4, 9)
- `YangBounds.Fam.kpp_fam` (1, 2, 3, 4, 9)
- `YangBounds.Fam.satzG_GM_fam` (1, 2, 3, 4, 9)
- `YangBounds.Fam.theta_le_fam` (1, 2, 3, 4, 9)

### `lean/YangBounds/FamKern.lean` (1)

- `YangBounds.Fam.kern_fam` (1, 2, 3, 4, 9)

### `lean/YangBounds/FamLocal.lean` (1)

- `YangBounds.Fam.local_fam` (1, 2, 3, 4, 9)

### `lean/YangBounds/FamOperators.lean` (1)

- `YangBounds.Fam.operators_fam` (1, 2, 3, 4, 9)

### `lean/YangBounds/FamRestfall.lean` (2)

- `YangBounds.Fam.restfall_fam` (1, 2, 3, 4, 9)
- `YangBounds.Fam.spaces_fam` (1, 2, 3, 4, 9)

### `lean/YangBounds/FamSatzG.lean` (1)

- `YangBounds.Fam.satzG_G0_G3_fam` (1, 2, 3, 4, 9)

### `lean/YangBounds/FamV0.lean` (13)

- `YangBounds.Fam.KS'_fam` (1, 2, 3, 4, 9)
- `YangBounds.Fam.V0_fam` (1, 2, 3, 4, 9)
- `YangBounds.Fam.famV0_V0_le_f0N` (alle)
- `YangBounds.Fam.famV0_f0N_le_J` (alle)
- `YangBounds.Fam.famV0_f0N_map_le_J` (1, 2, 3, 4, 9)
- `YangBounds.Fam.famV0_finrank_cube_ge` (1, 2, 3, 4, 9)
- `YangBounds.Fam.famV0_finrank_ker_le` (alle)
- `YangBounds.Fam.famV0_map_phi` (1, 2, 3, 4, 9)
- `YangBounds.Fam.famV0_mem_V0` (alle)
- `YangBounds.Fam.famV0_phi_eq` (1, 2, 3, 4, 9)
- `YangBounds.Fam.famV0_subP1_le` (1, 2, 3, 4, 9)
- `YangBounds.Fam.famV0_wP1_le` (1, 2, 3, 4, 9)
- `YangBounds.Fam.famV0_wP2_le_J` (1, 2, 3, 4, 9)

### `lean/YangBounds/K327APoints.lean` (8)

- `YangBounds.K327.apoint_change` (alle)
- `YangBounds.K327.apoints_change_unit` (alle)
- `YangBounds.K327.apoints_coeffMat_change` (alle)
- `YangBounds.K327.apoints_form_outer` (alle)
- `YangBounds.K327.apoints_li_vecMul` (alle)
- `YangBounds.K327.apoints_point_iff` (alle)
- `YangBounds.K327.apoints_ratio_iff` (alle)
- `YangBounds.K327.apoints_scale_alpha_apply` (alle)

### `lean/YangBounds/K327Basics.lean` (3)

- `YangBounds.K327.emb_eq_sum` (alle)
- `YangBounds.K327.rank_eq_one_of_col` (alle)
- `YangBounds.K327.rank_eq_two_of_col` (alle)

### `lean/YangBounds/K327Brent.lean` (2)

- `YangBounds.K327.brent_W_bp` (alle)
- `YangBounds.K327.brent_mem_Kprime` (alle)

### `lean/YangBounds/K327Decomp.lean` (10)

- `YangBounds.K327.decomp_C` (alle)
- `YangBounds.K327.decomp_J_le_Kprime` (alle)
- `YangBounds.K327.decomp_Kprime_le_Kpp` (alle)
- `YangBounds.K327.decomp_Kprime_sup_span` (alle)
- `YangBounds.K327.decomp_W_Theta_eq_zero` (alle)
- `YangBounds.K327.decomp_W_bq_sum` (alle)
- `YangBounds.K327.decomp_W_surjective` (alle)
- `YangBounds.K327.decomp_aVec_zero` (alle)
- `YangBounds.K327.decomp_finrank_Kprime` (alle)
- `YangBounds.K327.decomp_mul_mem_Kpp` (alle)

### `lean/YangBounds/K327Defs.lean` (29)

- `YangBounds.K327.FiberProp` (alle)
- `YangBounds.K327.IsAModule` (alle)
- `YangBounds.K327.J30` (alle)
- `YangBounds.K327.KOn` (alle)
- `YangBounds.K327.Kpp` (alle)
- `YangBounds.K327.Om` (alle)
- `YangBounds.K327.Scaled` (alle)
- `YangBounds.K327.Theta` (alle)
- `YangBounds.K327.Theta_apply` (alle)
- `YangBounds.K327.Yset` (alle)
- `YangBounds.K327.aPoint` (alle)
- `YangBounds.K327.chi` (1, 2, 3, 4, 9)
- `YangBounds.K327.coeffMat` (alle)
- `YangBounds.K327.fiber` (1, 2, 3, 4, 9)
- `YangBounds.K327.fiberInd` (1, 2, 3, 4, 9)
- `YangBounds.K327.fiberSet` (1, 2, 3, 4, 9)
- `YangBounds.K327.jv` (alle)
- `YangBounds.K327.kappa` (alle)
- `YangBounds.K327.mem_J30` (alle)
- `YangBounds.K327.mem_KOn` (alle)
- `YangBounds.K327.onSet` (alle)
- `YangBounds.K327.onSet_apply` (alle)
- `YangBounds.K327.piv` (alle)
- `YangBounds.K327.pointOf` (1, 2, 3, 4, 9)
- `YangBounds.K327.pr` (alle)
- `YangBounds.K327.scaleAlg` (alle)
- `YangBounds.K327.syzMap` (alle)
- `YangBounds.K327.syzMap_apply` (alle)
- `YangBounds.K327.wP` (1, 2, 3, 4, 9)

### `lean/YangBounds/K327Fibers.lean` (17)

- `YangBounds.K327.KOn_mono` (1, 2, 3, 4, 9)
- `YangBounds.K327.ev_apply` (1, 2, 3, 4, 9)
- `YangBounds.K327.ev_mul_mem` (1, 2, 3, 4, 9)
- `YangBounds.K327.eval_lagr_other` (1, 2, 3, 4, 9)
- `YangBounds.K327.eval_lagr_self` (1, 2, 3, 4, 9)
- `YangBounds.K327.fiberInd_eq_ev` (1, 2, 3, 4, 9)
- `YangBounds.K327.fiberInd_mul_mem` (1, 2, 3, 4, 9)
- `YangBounds.K327.fiberInd_mul_mem_KOn` (1, 2, 3, 4, 9)
- `YangBounds.K327.fiberInd_mul_of_mem_KOn` (1, 2, 3, 4, 9)
- `YangBounds.K327.fiber_decomposition` (1, 2, 3, 4, 9)
- `YangBounds.K327.finrank_biSup_eq_sum` (1, 2, 3, 4, 9)
- `YangBounds.K327.iSupIndep_KOn_fiberSet` (1, 2, 3, 4, 9)
- `YangBounds.K327.interpolation` (1, 2, 3, 4, 9)
- `YangBounds.K327.lagr` (1, 2, 3, 4, 9)
- `YangBounds.K327.onSet_eq_sum` (1, 2, 3, 4, 9)
- `YangBounds.K327.sepCoord` (1, 2, 3, 4, 9)
- `YangBounds.K327.sepCoord_ne` (1, 2, 3, 4, 9)

### `lean/YangBounds/K327Frame.lean` (1)

- `YangBounds.K327.noZero_card_filter_lt` (1, 2, 3, 4, 9)

### `lean/YangBounds/K327LemmaA.lean` (1)

- `YangBounds.K327.lemmaA_with_factor` (alle)

### `lean/YangBounds/K327Local.lean` (4)

- `YangBounds.K327.local_ev_C` (1, 2, 3, 4, 9)
- `YangBounds.K327.local_exists_eta` (1, 2, 3, 4, 9)
- `YangBounds.K327.local_onSet_mul` (1, 2, 3, 4, 9)
- `YangBounds.K327.local_onSet_mul_eq_zero` (1, 2, 3, 4, 9)

### `lean/YangBounds/K327Operators.lean` (7)

- `YangBounds.K327.KOnEquiv` (1, 2, 3, 4, 9)
- `YangBounds.K327.finrank_KOn` (1, 2, 3, 4, 9)
- `YangBounds.K327.mul_mem_KOn` (1, 2, 3, 4, 9)
- `YangBounds.K327.onSet_mem_KOn` (1, 2, 3, 4, 9)
- `YangBounds.K327.onSet_mul` (1, 2, 3, 4, 9)
- `YangBounds.K327.onSet_of_mem_KOn` (1, 2, 3, 4, 9)
- `YangBounds.K327.split_operators` (1, 2, 3, 4, 9)

### `lean/YangBounds/K327PairForms.lean` (12)

- `YangBounds.K327.pairForms_case_indep` (alle)
- `YangBounds.K327.pairForms_case_rankOne` (alle)
- `YangBounds.K327.pairForms_col_ne_zero` (alle)
- `YangBounds.K327.pairForms_core` (alle)
- `YangBounds.K327.pairForms_eq_smul` (alle)
- `YangBounds.K327.pairForms_eq_smul_form` (alle)
- `YangBounds.K327.pairForms_isPolyFun_mulVec` (alle)
- `YangBounds.K327.pairForms_isPolyFun_sub` (alle)
- `YangBounds.K327.pairForms_linearIndependent` (alle)
- `YangBounds.K327.pairForms_parallel` (alle)
- `YangBounds.K327.pairForms_range_eq` (alle)
- `YangBounds.K327.pair_forms` (alle)

### `lean/YangBounds/K327Restfall.lean` (1)

- `YangBounds.K327.restfall_Ssub_add_two_le` (1, 2, 3, 4, 9)

### `lean/YangBounds/K327SatzG.lean` (7)

- `YangBounds.K327.satzG_chi_of_mem` (1, 2, 3, 4, 9)
- `YangBounds.K327.satzG_chi_of_not_mem` (1, 2, 3, 4, 9)
- `YangBounds.K327.satzG_finrank_kOn` (1, 2, 3, 4, 9)
- `YangBounds.K327.satzG_kOnEquiv` (1, 2, 3, 4, 9)
- `YangBounds.K327.satzG_mem_Om` (alle)
- `YangBounds.K327.satzG_mem_Yset` (alle)
- `YangBounds.K327.satzG_mem_fiber` (1, 2, 3, 4, 9)

### `lean/YangBounds/K327Scale.lean` (7)

- `YangBounds.K327.scale_coeffMat_smul` (alle)
- `YangBounds.K327.scale_diagInv` (alle)
- `YangBounds.K327.scale_diagInv_apply` (alle)
- `YangBounds.K327.scale_diagInv_ker` (alle)
- `YangBounds.K327.scale_f_apply` (alle)
- `YangBounds.K327.scale_props` (alle)
- `YangBounds.K327.scale_vec3` (alle)

### `lean/YangBounds/K327Spaces.lean` (0)


### `lean/YangBounds/K327VectorW.lean` (5)

- `YangBounds.K327.vectorW_deg_fin2` (1, 2, 3, 4, 9)
- `YangBounds.K327.vectorW_mulP_succ` (1, 2, 3, 4, 9)
- `YangBounds.K327.vectorW_mulP_zero` (1, 2, 3, 4, 9)
- `YangBounds.K327.vectorW_poly_split` (1, 2, 3, 4, 9)
- `YangBounds.K327.vectorW_restrict_succ` (1, 2, 3, 4, 9)

### `lean/YangBounds/KernsatzAlgebra.lean` (43)

- `MatMulRank.Kernsatz.KernTerm` (8, 9)
- `MatMulRank.Kernsatz.KernTerm.Q` (8, 9)
- `MatMulRank.Kernsatz.KernTerm.W` (8, 9)
- `MatMulRank.Kernsatz.KernTerm.corner` (8, 9)
- `MatMulRank.Kernsatz.KernTerm.g` (8, 9)
- `MatMulRank.Kernsatz.KernTerm.h` (8, 9)
- `MatMulRank.Kernsatz.KernTerm.mk` (8, 9)
- `MatMulRank.Kernsatz.KernTerm.prodU` (8, 9)
- `MatMulRank.Kernsatz.KernTerm.prodV` (8, 9)
- `MatMulRank.Kernsatz.KernTerm.s` (8, 9)
- `MatMulRank.Kernsatz.KernTerm.vec` (8, 9)
- `MatMulRank.Kernsatz.KernTerm.ρ` (8, 9)
- `MatMulRank.Kernsatz.algAlpha` (8, 9)
- `MatMulRank.Kernsatz.algBeta` (8, 9)
- `MatMulRank.Kernsatz.cornerSpace` (8, 9)
- `MatMulRank.Kernsatz.kern_prod` (8, 9)
- `MatMulRank.Kernsatz.midForm` (8, 9)
- `MatMulRank.Kernsatz.midForm_apply` (8, 9)
- `MatMulRank.Kernsatz.nonempty_of_family` (8, 9)
- `MatMulRank.Kernsatz.nonempty_of_span` (8, 9)
- `MatMulRank.Kernsatz.pair` (8, 9)
- `MatMulRank.Kernsatz.pairA` (8, 9)
- `MatMulRank.Kernsatz.pairL` (8, 9)
- `MatMulRank.Kernsatz.pair_add_left` (8, 9)
- `MatMulRank.Kernsatz.pair_mul_eq_sig_add_tau` (8, 9)
- `MatMulRank.Kernsatz.pair_single` (8, 9)
- `MatMulRank.Kernsatz.pair_smul_left` (8, 9)
- `MatMulRank.Kernsatz.pair_vecMulVec` (8, 9)
- `MatMulRank.Kernsatz.pair_vecMulVec_mid` (8, 9)
- `MatMulRank.Kernsatz.pair_vecMulVec_mul` (8, 9)
- `MatMulRank.Kernsatz.prodFun` (8, 9)
- `MatMulRank.Kernsatz.satzA` (8, 9)
- `MatMulRank.Kernsatz.satzA'` (8, 9)
- `MatMulRank.Kernsatz.sigU` (8, 9)
- `MatMulRank.Kernsatz.sigV` (8, 9)
- `MatMulRank.Kernsatz.span_mkQ_single_eq_top` (8, 9)
- `MatMulRank.Kernsatz.tauForm` (8, 9)
- `MatMulRank.Kernsatz.tauForm_vecMulVec` (8, 9)
- `MatMulRank.Kernsatz.tauForm_vecMulVec'` (8, 9)
- `MatMulRank.Kernsatz.tauU` (8, 9)
- `MatMulRank.Kernsatz.tauV` (8, 9)
- `MatMulRank.Kernsatz.tensorRank_le_of_nonempty` (8, 9)
- `MatMulRank.Kernsatz.termSpace` (8, 9)

### `lean/YangBounds/KernsatzB.lean` (48)

- `MatMulRank.Kernsatz.Kern` (8, 9)
- `MatMulRank.Kernsatz.Kern.a` (8, 9)
- `MatMulRank.Kernsatz.Kern.bigD` (8, 9)
- `MatMulRank.Kernsatz.Kern.corner` (8, 9)
- `MatMulRank.Kernsatz.Kern.corner_sum_add_bigD_le` (8, 9)
- `MatMulRank.Kernsatz.Kern.epsK` (8, 9)
- `MatMulRank.Kernsatz.Kern.exists_kernel_family` (8, 9)
- `MatMulRank.Kernsatz.Kern.finrank_ker_relMap` (8, 9)
- `MatMulRank.Kernsatz.Kern.folgerungB'` (8, 9)
- `MatMulRank.Kernsatz.Kern.g` (8, 9)
- `MatMulRank.Kernsatz.Kern.h` (8, 9)
- `MatMulRank.Kernsatz.Kern.mk` (8, 9)
- `MatMulRank.Kernsatz.Kern.normal` (8, 9)
- `MatMulRank.Kernsatz.Kern.normal_ne` (8, 9)
- `MatMulRank.Kernsatz.Kern.prop` (8, 9)
- `MatMulRank.Kernsatz.Kern.psiMap` (8, 9)
- `MatMulRank.Kernsatz.Kern.relMap` (8, 9)
- `MatMulRank.Kernsatz.Kern.relMap_apply` (8, 9)
- `MatMulRank.Kernsatz.Kern.relMap_mem` (8, 9)
- `MatMulRank.Kernsatz.Kern.rkPsi` (8, 9)
- `MatMulRank.Kernsatz.Kern.rkR` (8, 9)
- `MatMulRank.Kernsatz.Kern.satzB_general` (8, 9)
- `MatMulRank.Kernsatz.Kern.satzB_general'` (8, 9)
- `MatMulRank.Kernsatz.Kern.satzB_i` (8, 9)
- `MatMulRank.Kernsatz.Kern.satzB_ii` (8, 9)
- `MatMulRank.Kernsatz.Kern.satzB_injective` (8, 9)
- `MatMulRank.Kernsatz.Kern.star` (8, 9)
- `MatMulRank.Kernsatz.Kern.starRank` (8, 9)
- `MatMulRank.Kernsatz.Kern.starSet` (8, 9)
- `MatMulRank.Kernsatz.Kern.starSpan` (8, 9)
- `MatMulRank.Kernsatz.Kern.star_bound` (8, 9)
- `MatMulRank.Kernsatz.Kern.sum_relMap` (8, 9)
- `MatMulRank.Kernsatz.Kern.terms` (8, 9)
- `MatMulRank.Kernsatz.Kern.terms_corner` (8, 9)
- `MatMulRank.Kernsatz.Kern.terms_vec_apply` (8, 9)
- `MatMulRank.Kernsatz.Kern.three_m_le` (8, 9)
- `MatMulRank.Kernsatz.Kern.weightRank` (8, 9)
- `MatMulRank.Kernsatz.eq_smul_cross` (8, 9)
- `MatMulRank.Kernsatz.finrank_iSup_le_sum` (8, 9)
- `MatMulRank.Kernsatz.finrank_span_transpose` (8, 9)
- `MatMulRank.Kernsatz.finrank_termSpace_le` (8, 9)
- `MatMulRank.Kernsatz.lamX` (8, 9)
- `MatMulRank.Kernsatz.lamY` (8, 9)
- `MatMulRank.Kernsatz.lam_sum` (8, 9)
- `MatMulRank.Kernsatz.pairBil` (8, 9)
- `MatMulRank.Kernsatz.pair_add_right` (8, 9)
- `MatMulRank.Kernsatz.pair_comm` (8, 9)
- `MatMulRank.Kernsatz.pair_smul_right` (8, 9)

### `lean/YangBounds/KernsatzEnd.lean` (10)

- `MatMulRank.Kernsatz.PairedSystem.F108` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.F108_nS` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.F108_nT` (8, 9)
- `MatMulRank.Kernsatz.exists_realization` (8, 9)
- `MatMulRank.Kernsatz.famNrm` (8, 9)
- `MatMulRank.Kernsatz.famPt` (8, 9)
- `MatMulRank.Kernsatz.famReal` (8, 9)
- `MatMulRank.Kernsatz.famReal_faithful` (8, 9)
- `MatMulRank.Kernsatz.iff_of_on` (8, 9)
- `MatMulRank.Kernsatz.tensorRank_3_2_99_le` (8, 9)

### `lean/YangBounds/KernsatzF.lean` (98)

- `MatMulRank.Kernsatz.PairedSystem` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.Term` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.atom` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.bigD_le` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.card_pureTerms` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.card_term` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.card_term_eq_sum` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.col` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.cornerPt` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.cornerPt_indep` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.cornerPt_on` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.corner_eq` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.disjoint` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.ecoef` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.ecoef_eq_zero` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.ecoef_zero_of_on` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.exists_frame_term` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.finrank_span_range_le` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.frame_sum` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.fα` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.fα_ne` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.fβ` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.fβ_ne` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.inj` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.kern` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.kern_normal_ex` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.lam` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.line` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.lineOf` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.line_eq` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.line_ne` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.mk` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.mu` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.mu_inl` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.mu_inr` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.mu_pair` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.nS` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.nT` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.n_eq` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.nc` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.nc_ne` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.net_eq` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.normal_eq` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.not_pure_red` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.okSet` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.partner_pure` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.psi_entry` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.psi_injective` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.red` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.red_cases` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.red_ne` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.redir_eq` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.rkPsi_eq` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.runs_of_ne` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.satzF` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.scal` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.scal_ne` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.star` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.starRank_inl` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.starRank_inr` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.starSet_pair` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.starVec` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.star_inl_ne` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.star_inr_eq` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.sum_okSet` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.surj` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.two_bigD_le` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.two_np` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.valid` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.weightRank_eq` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.wt` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.wt_inl_ne` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.wt_inr_ne` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.wt_inr_self` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.zPt` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.zPt_indep` (8, 9)
- `MatMulRank.Kernsatz.PairedSystem.zPt_on` (8, 9)
- `MatMulRank.Kernsatz.Realization` (8, 9)
- `MatMulRank.Kernsatz.Realization.faithful` (8, 9)
- `MatMulRank.Kernsatz.Realization.meet` (8, 9)
- `MatMulRank.Kernsatz.Realization.meet_indep` (8, 9)
- `MatMulRank.Kernsatz.Realization.meet_ne_zero` (8, 9)
- `MatMulRank.Kernsatz.Realization.mk` (8, 9)
- `MatMulRank.Kernsatz.Realization.nrm` (8, 9)
- `MatMulRank.Kernsatz.Realization.nrm_indep` (8, 9)
- `MatMulRank.Kernsatz.Realization.nrm_meet_left` (8, 9)
- `MatMulRank.Kernsatz.Realization.nrm_meet_right` (8, 9)
- `MatMulRank.Kernsatz.Realization.nrm_ne_zero` (8, 9)
- `MatMulRank.Kernsatz.Realization.pt` (8, 9)
- `MatMulRank.Kernsatz.Realization.pt_indep` (8, 9)
- `MatMulRank.Kernsatz.Realization.pt_ne_zero` (8, 9)
- `MatMulRank.Kernsatz.all_or_none` (8, 9)
- `MatMulRank.Kernsatz.dotKer` (8, 9)
- `MatMulRank.Kernsatz.dotLin` (8, 9)
- `MatMulRank.Kernsatz.exists_frame` (8, 9)
- `MatMulRank.Kernsatz.finrank_dotKer` (8, 9)
- `MatMulRank.Kernsatz.mem_dotKer` (8, 9)
- `MatMulRank.Kernsatz.sum_lineThrough` (8, 9)

### `lean/YangBounds/KernsatzNet.lean` (40)

- `MatMulRank.Kernsatz.Net.Atom` (8, 9)
- `MatMulRank.Kernsatz.Net.AtomValid` (8, 9)
- `MatMulRank.Kernsatz.Net.Ln` (8, 9)
- `MatMulRank.Kernsatz.Net.On` (8, 9)
- `MatMulRank.Kernsatz.Net.Pt` (8, 9)
- `MatMulRank.Kernsatz.Net.Pure` (8, 9)
- `MatMulRank.Kernsatz.Net.Runs` (8, 9)
- `MatMulRank.Kernsatz.Net.allLn` (8, 9)
- `MatMulRank.Kernsatz.Net.card_cov_le` (8, 9)
- `MatMulRank.Kernsatz.Net.cov` (8, 9)
- `MatMulRank.Kernsatz.Net.exists_lineThrough` (8, 9)
- `MatMulRank.Kernsatz.Net.exists_line_on_not_on` (8, 9)
- `MatMulRank.Kernsatz.Net.exists_not_on_ln` (8, 9)
- `MatMulRank.Kernsatz.Net.exists_not_on_pt` (8, 9)
- `MatMulRank.Kernsatz.Net.exists_on_not_on` (8, 9)
- `MatMulRank.Kernsatz.Net.exists_pure` (8, 9)
- `MatMulRank.Kernsatz.Net.instDecidablePredAtomAtomValid` (8, 9)
- `MatMulRank.Kernsatz.Net.instDecidablePredLnPure` (8, 9)
- `MatMulRank.Kernsatz.Net.instDecidablePredLnRuns` (8, 9)
- `MatMulRank.Kernsatz.Net.instDecidableRelPtLnOn` (8, 9)
- `MatMulRank.Kernsatz.Net.lineThrough` (8, 9)
- `MatMulRank.Kernsatz.Net.lineThrough_injective` (8, 9)
- `MatMulRank.Kernsatz.Net.missing` (8, 9)
- `MatMulRank.Kernsatz.Net.netPt` (8, 9)
- `MatMulRank.Kernsatz.Net.netPt_injective` (8, 9)
- `MatMulRank.Kernsatz.Net.not_missing_of_pure` (8, 9)
- `MatMulRank.Kernsatz.Net.okCount` (8, 9)
- `MatMulRank.Kernsatz.Net.on_lineThrough` (8, 9)
- `MatMulRank.Kernsatz.Net.on_netPt` (8, 9)
- `MatMulRank.Kernsatz.Net.peel` (8, 9)
- `MatMulRank.Kernsatz.Net.ptInd` (8, 9)
- `MatMulRank.Kernsatz.Net.pureCount` (8, 9)
- `MatMulRank.Kernsatz.Net.pureCount_add_redCount` (8, 9)
- `MatMulRank.Kernsatz.Net.redCount` (8, 9)
- `MatMulRank.Kernsatz.Net.redir` (8, 9)
- `MatMulRank.Kernsatz.Net.redir_inj` (8, 9)
- `MatMulRank.Kernsatz.Net.redir_missing` (8, 9)
- `MatMulRank.Kernsatz.Net.triInd` (8, 9)
- `MatMulRank.Kernsatz.Net.triInd_add_ptInd` (8, 9)
- `MatMulRank.Kernsatz.Net.two_okCount_le` (8, 9)

### `lean/YangBounds/PappusAsymptotic.lean` (5)

- `MatMulRank.Pappus.rankSlope` (9)
- `MatMulRank.Pappus.rank_subadditive` (9)
- `MatMulRank.Pappus.ratios_bddBelow` (9)
- `MatMulRank.Pappus.tendsto_rankSlope` (9)
- `MatMulRank.Pappus.upper_bound_floor25` (4)

### `lean/YangBounds/PappusBinary16.lean` (5)

- `MatMulRank.Pappus.binary16` (1, 3, 9)
- `MatMulRank.Pappus.binary16_check` (1, 3, 9)
- `MatMulRank.Pappus.binaryTerms16` (1, 3, 9)
- `MatMulRank.Pappus.rank16` (1, 3, 9)
- `MatMulRank.Pappus.rank16_binary` (1, 3, 9)

### `lean/YangBounds/PappusBinary18.lean` (3)

- `MatMulRank.Pappus.binary18` (3)
- `MatMulRank.Pappus.binary18_check` (3)
- `MatMulRank.Pappus.rank18_upper_char2` (3)

### `lean/YangBounds/PappusCheck.lean` (25)

- `MatMulRank.Pappus.Arithmetic` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.Arithmetic.add` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.Arithmetic.base` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.Arithmetic.mk` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.Arithmetic.mul` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.Arithmetic.read` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.Arithmetic.test` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.Sound` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.Sound.add` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.Sound.mk` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.Sound.mul` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.Sound.nz` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.Sound.test` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.Sound.zero` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.Term` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.active` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.algorithm` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.check` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.coefficient` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.digit` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.dot` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.dot_sum` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.entry` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.form` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.gf3Ops` (4, 7)

### `lean/YangBounds/PappusData13.lean` (8)

- `MatMulRank.Pappus.check13` (2, 3, 4)
- `MatMulRank.Pappus.denom13` (2, 3, 4)
- `MatMulRank.Pappus.denom13_ne_zero` (2, 3, 4)
- `MatMulRank.Pappus.dyadic13_sound` (2, 3, 4)
- `MatMulRank.Pappus.q13` (2, 3, 4)
- `MatMulRank.Pappus.q13_check` (2, 3, 4)
- `MatMulRank.Pappus.qOps13` (2, 3, 4)
- `MatMulRank.Pappus.terms13` (2, 3, 4)

### `lean/YangBounds/PappusData14.lean` (4)

- `MatMulRank.Pappus.check14` (2, 3, 4)
- `MatMulRank.Pappus.q14` (2, 3, 4)
- `MatMulRank.Pappus.q14_check` (2, 3, 4)
- `MatMulRank.Pappus.terms14` (2, 3, 4)

### `lean/YangBounds/PappusData15.lean` (2)

- `MatMulRank.Pappus.check15` (2, 3, 4)
- `MatMulRank.Pappus.terms15` (2, 3, 4)

### `lean/YangBounds/PappusData16.lean` (2)

- `MatMulRank.Pappus.check16` (2, 3, 4)
- `MatMulRank.Pappus.terms16` (2, 3, 4)

### `lean/YangBounds/PappusData17.lean` (2)

- `MatMulRank.Pappus.check17` (3)
- `MatMulRank.Pappus.terms17` (3)

### `lean/YangBounds/PappusData18.lean` (1)

- `MatMulRank.Pappus.binaryTerms18` (3)

### `lean/YangBounds/PappusData25Poly.lean` (1)

- `MatMulRank.Pappus.poly25` (4, 7)

### `lean/YangBounds/PappusData25Q.lean` (1)

- `MatMulRank.Pappus.q25` (4, 7)

### `lean/YangBounds/PappusData25Three.lean` (1)

- `MatMulRank.Pappus.gf3_25` (4, 7)

### `lean/YangBounds/PappusDyadic.lean` (8)

- `MatMulRank.Pappus.dyadic15` (2, 3, 4)
- `MatMulRank.Pappus.dyadic16` (1, 2, 3, 4, 9)
- `MatMulRank.Pappus.dyadic_sound` (1, 2, 3, 4, 9)
- `MatMulRank.Pappus.q15` (2, 3, 4)
- `MatMulRank.Pappus.q15_check` (2, 3, 4)
- `MatMulRank.Pappus.q16` (1, 2, 3, 4, 9)
- `MatMulRank.Pappus.q16_check` (1, 2, 3, 4, 9)
- `MatMulRank.Pappus.qOps` (1, 2, 3, 4, 7, 9)

### `lean/YangBounds/PappusFloor13.lean` (1)

- `MatMulRank.Pappus.upper_bound_floor13` (3)

### `lean/YangBounds/PappusFloor16.lean` (2)

- `MatMulRank.Pappus.charTwo_of_no_third` (3)
- `MatMulRank.Pappus.upper_bound_floor16` (3)

### `lean/YangBounds/PappusHopcroftKerr.lean` (11)

- `MatMulRank.Pappus.check_hk3` (3, 4)
- `MatMulRank.Pappus.check_hk4` (3, 4)
- `MatMulRank.Pappus.check_hk5` (3, 4)
- `MatMulRank.Pappus.hk3` (3, 4)
- `MatMulRank.Pappus.hk4` (3, 4)
- `MatMulRank.Pappus.hk5` (3, 4)
- `MatMulRank.Pappus.hk_bound` (3, 4)
- `MatMulRank.Pappus.hopcroft_kerr` (3, 4)
- `MatMulRank.Pappus.intOps` (3, 4)
- `MatMulRank.Pappus.int_sound` (3, 4)
- `MatMulRank.Pappus.rank_add_columns` (3, 4, 9)

### `lean/YangBounds/PappusLift25.lean` (9)

- `MatMulRank.Pappus.denom25` (4, 7)
- `MatMulRank.Pappus.denom25_ne_zero` (4, 7)
- `MatMulRank.Pappus.gf3_25_check` (4, 7)
- `MatMulRank.Pappus.poly25_check` (4, 7)
- `MatMulRank.Pappus.q25_check` (4, 7)
- `MatMulRank.Pappus.q25_sound` (4, 7)
- `MatMulRank.Pappus.qOps25` (4, 7)
- `MatMulRank.Pappus.rank25_upper_of_third` (4, 7)
- `MatMulRank.Pappus.upper25` (4, 7)

### `lean/YangBounds/PappusParameter.lean` (7)

- `MatMulRank.Pappus.binary17` (3)
- `MatMulRank.Pappus.parameter15` (2, 3, 4)
- `MatMulRank.Pappus.parameter16` (2, 3, 4)
- `MatMulRank.Pappus.rank15_parameter` (2, 3, 4)
- `MatMulRank.Pappus.rank16_parameter` (2, 3, 4)
- `MatMulRank.Pappus.rank17_upper` (3)
- `MatMulRank.Pappus.ranks_of_third` (2, 3, 4)

### `lean/YangBounds/PappusPolynomial.lean` (16)

- `MatMulRank.Pappus.checkInputs` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.denom` (2, 3, 4)
- `MatMulRank.Pappus.denom_ne_zero` (2, 3, 4)
- `MatMulRank.Pappus.plus` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.polyOps` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.poly_sound` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.specialize` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.times` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.unpack` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.value` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.value_denom` (2, 3, 4)
- `MatMulRank.Pappus.value_even` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.value_plus` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.value_scale` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.value_test` (1, 2, 3, 4, 7, 9)
- `MatMulRank.Pappus.value_times` (1, 2, 3, 4, 7, 9)

### `lean/YangBounds/PappusRank.lean` (4)

- `MatMulRank.Pappus.exact15` (2, 3, 4)
- `MatMulRank.Pappus.exact16` (1, 2, 3, 4, 9)
- `MatMulRank.Pappus.rank15_ne_two` (2, 3, 4)
- `MatMulRank.Pappus.rank16_ne_two` (1, 2, 3, 4, 9)

### `lean/YangBounds/PappusRank13.lean` (5)

- `MatMulRank.Pappus.dyadic13` (2, 3, 4)
- `MatMulRank.Pappus.exact13` (2, 3, 4)
- `MatMulRank.Pappus.parameter13` (2, 3, 4)
- `MatMulRank.Pappus.rank13_ne_two` (2, 3, 4)
- `MatMulRank.Pappus.rank13_of_third` (2, 3, 4)

### `lean/YangBounds/PappusRank14.lean` (4)

- `MatMulRank.Pappus.dyadic14` (2, 3, 4)
- `MatMulRank.Pappus.exact14` (2, 3, 4)
- `MatMulRank.Pappus.parameter14` (2, 3, 4)
- `MatMulRank.Pappus.rank14_of_third` (2, 3, 4)

### `lean/YangBounds/PappusThree.lean` (2)

- `MatMulRank.Pappus.three_cast_sound` (4, 7)
- `MatMulRank.Pappus.three_sound` (4, 7)

### `lean/YangBounds/R328D.lean` (6)

- `YangBounds.R328.Fl_fst` (alle)
- `YangBounds.R328.Gmap_apply` (alle)
- `YangBounds.R328.f0N_mul_mem_J` (alle)
- `YangBounds.R328.lVec_mul_b0_add_cLam` (alle)
- `YangBounds.R328.piN_apply` (alle)
- `YangBounds.R328.piNl_apply` (alle)

### `lean/YangBounds/R328Defs.lean` (9)

- `YangBounds.R328.Dsp` (alle)
- `YangBounds.R328.Fl` (alle)
- `YangBounds.R328.Gmap` (alle)
- `YangBounds.R328.Usp` (alle)
- `YangBounds.R328.cLam` (alle)
- `YangBounds.R328.lVec` (alle)
- `YangBounds.R328.lVec_mul_mem_J` (alle)
- `YangBounds.R328.piN` (alle)
- `YangBounds.R328.piNl` (alle)

### `lean/YangBounds/R328Fasern.lean` (7)

- `YangBounds.R328.KOn_Om_le_Kpp` (1, 2, 3, 4, 9)
- `YangBounds.R328.fas_Om_eq` (1, 2, 3, 4, 9)
- `YangBounds.R328.fas_Y_iff` (1, 2, 3, 4, 9)
- `YangBounds.R328.fas_cover` (1, 2, 3, 4, 9)
- `YangBounds.R328.fas_mem_Y_or_Om` (alle)
- `YangBounds.R328.fas_not_mem_Y_of_Om` (alle)
- `YangBounds.R328.fibers_YO` (1, 2, 3, 4, 9)

### `lean/YangBounds/S4BedingterAusschluss.lean` (22)

- `YangBounds.S4BedingterAusschluss.C_mem_Kprime` (alle)
- `YangBounds.S4BedingterAusschluss.Jspace` (alle)
- `YangBounds.S4BedingterAusschluss.Kprime` (alle)
- `YangBounds.S4BedingterAusschluss.W_ap` (alle)
- `YangBounds.S4BedingterAusschluss.W_aq` (alle)
- `YangBounds.S4BedingterAusschluss.W_bq` (alle)
- `YangBounds.S4BedingterAusschluss.W_mul_sum` (alle)
- `YangBounds.S4BedingterAusschluss.Wmap` (alle)
- `YangBounds.S4BedingterAusschluss.aVec` (alle)
- `YangBounds.S4BedingterAusschluss.aVec_mul_mem_Kprime` (alle)
- `YangBounds.S4BedingterAusschluss.bVec` (alle)
- `YangBounds.S4BedingterAusschluss.brent` (alle)
- `YangBounds.S4BedingterAusschluss.cVec` (alle)
- `YangBounds.S4BedingterAusschluss.ev` (1, 2, 3, 4, 9)
- `YangBounds.S4BedingterAusschluss.ev_X0` (1, 2, 3, 4, 9)
- `YangBounds.S4BedingterAusschluss.ev_X1` (1, 2, 3, 4, 9)
- `YangBounds.S4BedingterAusschluss.mem_Jspace` (alle)
- `YangBounds.S4BedingterAusschluss.mem_mulP` (1, 2, 3, 4, 9)
- `YangBounds.S4BedingterAusschluss.mulP` (1, 2, 3, 4, 9)
- `YangBounds.S4BedingterAusschluss.pVec` (alle)
- `YangBounds.S4BedingterAusschluss.qVec` (alle)
- `YangBounds.S4BedingterAusschluss.unitMatrix_mul_unitMatrix` (alle)

### `lean/YangBounds/S8KppAnwendung.lean` (7)

- `YangBounds.S8.f0N` (alle)
- `YangBounds.S8.finrank_Jspace` (alle)
- `YangBounds.S8.hyp_J_le_Kprime` (alle)
- `YangBounds.S8.hyp_map_mul_le_Kprime` (alle)
- `YangBounds.S8.kpp_dim_bound_alg` (alle)
- `YangBounds.S8.kpp_dim_bound_alg_raw` (alle)
- `YangBounds.S8.qVec_linearIndependent` (alle)

### `lean/YangBounds/S8KppDimBound.lean` (12)

- `YangBounds.S8.finrank_ker_kappa_le` (alle)
- `YangBounds.S8.kappa` (alle)
- `YangBounds.S8.kappaRaw` (alle)
- `YangBounds.S8.kappa_fst` (alle)
- `YangBounds.S8.kappa_snd_fst` (alle)
- `YangBounds.S8.kappa_snd_snd` (alle)
- `YangBounds.S8.kpp_dim_bound` (alle)
- `YangBounds.S8.range_kappa_le_ker_sigma` (alle)
- `YangBounds.S8.sigma` (alle)
- `YangBounds.S8.sigma_apply` (alle)
- `YangBounds.S8.sigma_comp_kappa` (alle)
- `YangBounds.S8.sup_le_range_sigma` (alle)

### `lean/YangBounds/Slope165.lean` (4)

- `YangBounds.Slope.Brent.slope_165_moving` (5, 7, 8, 9)
- `YangBounds.brent_length_165` (5, 7, 8, 9)
- `YangBounds.lower_bound_slope_165_34` (5, 7, 8, 9)
- `YangBounds.lower_bound_slope_165_34_all` (5, 7, 8, 9)

### `lean/YangBounds/Slope558.lean` (7)

- `YangBounds.Slope.Brent.brent_rows` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.pair_rank_le` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.quadratic_row_two` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.slope_1626_moving` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.slope_558_moving` (5, 6, 7, 8, 9)
- `YangBounds.brent_slope_lengths` (5, 6, 7, 8, 9)
- `YangBounds.lower_bound_slope_1626_335` (5, 6, 7, 8, 9)

### `lean/YangBounds/Slope626.lean` (1)

- `YangBounds.Slope.Brent.quadratic_row_pure` (5, 7, 8, 9)

### `lean/YangBounds/SlopeBrentFixed.lean` (42)

- `YangBounds.Slope.Brent.HLambda` (alle)
- `YangBounds.Slope.Brent.L0` (alle)
- `YangBounds.Slope.Brent.W_theta_coordinates` (alle)
- `YangBounds.Slope.Brent.Xi` (alle)
- `YangBounds.Slope.Brent.Xi_kprime` (alle)
- `YangBounds.Slope.Brent.Xi_mod_Kpp` (alle)
- `YangBounds.Slope.Brent.Xi_theta` (alle)
- `YangBounds.Slope.Brent.Z` (alle)
- `YangBounds.Slope.Brent.Z_le_Kpp` (alle)
- `YangBounds.Slope.Brent.brentCoordinates` (alle)
- `YangBounds.Slope.Brent.brentQ` (alle)
- `YangBounds.Slope.Brent.brentQ_apply` (alle)
- `YangBounds.Slope.Brent.brentU` (alle)
- `YangBounds.Slope.Brent.brentU_apply` (alle)
- `YangBounds.Slope.Brent.brent_G_formula` (alle)
- `YangBounds.Slope.Brent.brent_pair_mem` (alle)
- `YangBounds.Slope.Brent.c_mul_J_mem` (alle)
- `YangBounds.Slope.Brent.c_zero_on_Y` (alle)
- `YangBounds.Slope.Brent.coordinates_W_theta` (alle)
- `YangBounds.Slope.Brent.coordinates_apply` (alle)
- `YangBounds.Slope.Brent.coordinates_mem` (alle)
- `YangBounds.Slope.Brent.directionSyzygy` (alle)
- `YangBounds.Slope.Brent.directionalF` (alle)
- `YangBounds.Slope.Brent.directionalF_restrict` (alle)
- `YangBounds.Slope.Brent.directionalU` (alle)
- `YangBounds.Slope.Brent.directionalW` (alle)
- `YangBounds.Slope.Brent.directional_d2` (alle)
- `YangBounds.Slope.Brent.directional_factor` (alle)
- `YangBounds.Slope.Brent.directional_projected` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.f0N_le_HLambda` (alle)
- `YangBounds.Slope.Brent.finrank_Kprime_sup_Z` (alle)
- `YangBounds.Slope.Brent.finrank_S_inf_L0` (alle)
- `YangBounds.Slope.Brent.minor_mul_mem_Kpp` (alle)
- `YangBounds.Slope.Brent.piAlong` (alle)
- `YangBounds.Slope.Brent.piBase` (alle)
- `YangBounds.Slope.Brent.piSyzygy` (alle)
- `YangBounds.Slope.Brent.projected_direction_bound` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.projected_direction_on_J` (alle)
- `YangBounds.Slope.Brent.projected_direction_on_S` (alle)
- `YangBounds.Slope.Brent.projected_l_dim` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.xi_map_Kpp` (alle)
- `YangBounds.Slope.Brent.xi_range_ker` (alle)

### `lean/YangBounds/SlopeBrentImage.lean` (13)

- `YangBounds.Slope.Brent.actualSpace` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.actual_budget` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.actual_mem` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.brent_row_seven` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.cancel_psi` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.direction_errors` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.direction_ranks` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.discrepancy` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.discrepancy_kernel` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.discrepancy_zero` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.firstRank` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.first_budget` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.image_growth` (5, 6, 7, 8, 9)

### `lean/YangBounds/SlopeBrentLift.lean` (8)

- `YangBounds.Slope.Brent.actual_lift_mem` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.brent_row_eleven` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.liftTarget` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.lift_budget` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.lossA` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.lossC` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.loss_lower` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.target_budget` (5, 6, 7, 8, 9)

### `lean/YangBounds/SlopeBrentMoving.lean` (22)

- `YangBounds.Slope.Brent.Q_derivative` (alle)
- `YangBounds.Slope.Brent.a_scaled` (alle)
- `YangBounds.Slope.Brent.alpha_parameter_derivative` (alle)
- `YangBounds.Slope.Brent.b_scaled` (alle)
- `YangBounds.Slope.Brent.differentiated_sum` (alle)
- `YangBounds.Slope.Brent.directional_first_factor` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.epsilon` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.first_normalized` (alle)
- `YangBounds.Slope.Brent.fixed_beta_derivative` (alle)
- `YangBounds.Slope.Brent.moving_brent_range` (alle)
- `YangBounds.Slope.Brent.moving_direction_bound` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.moving_scaled` (alle)
- `YangBounds.Slope.Brent.p_derivative` (alle)
- `YangBounds.Slope.Brent.pi_coordinates` (alle)
- `YangBounds.Slope.Brent.projected_error_budget` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.sum_normalized` (alle)
- `YangBounds.Slope.Brent.sum_syzygy` (alle)
- `YangBounds.Slope.Brent.sum_zero_iff` (alle)
- `YangBounds.Slope.Brent.syzygy_coordinates` (alle)
- `YangBounds.Slope.Brent.total_value` (alle)
- `YangBounds.Slope.Brent.unscaledFirst` (alle)
- `YangBounds.Slope.Brent.unscaledValue` (alle)

### `lean/YangBounds/SlopeConstantInputs.lean` (73)

- `YangBounds.Slope.Brent.Bcoeff_sq` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.D0` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.D0_Y_eqs` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.D0_omega_eq` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.D_mul_w_omega` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.D_ne_zero` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.E0` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.E0V` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.LiftSys` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.Q0V` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.Q_apply_raw` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.aVec_eq_lamY` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.a_mul_D` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.algebraMap_eq_zero_iff'` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.b_mul_D` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.brentU_jDiag_Y` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.c_eq_zero_of_mem_Y` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.cond_point_iff` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.constantCoeff_shiftRatFunc'` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.hasse_add` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.hasse_algebraMap_mul` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.hasse_const_comb` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.hasse_mem_E0V` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.hasse_mulVec_const` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.hasse_neg` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.hasse_one_eq` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.hasse_one_shear` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.hasse_one_sq_mul` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.hasse_one_z` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.hasse_pLinear` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.hasse_phiOm` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.hasse_qRaw` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.hasse_sum` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.hasse_two_mul'` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.hasse_two_mul_eq` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.hasse_two_sq_mul` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.hasse_two_z` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.hasse_zero'` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.hasse_zero_eq` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.hv` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.input_cond_iff` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.input_of_mem_E0V` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.input_point_iff` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.lamY` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.liftSys_Q` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.liftSys_hasse` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.lift_point_Y_iff` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.lift_point_omega_iff` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.mem_D0` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.mem_E0V_iff` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.mem_E0V_of_mem_E0` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.mem_Y_of_not_mem_Om` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.nabla_w` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.not_mem_Y_of_mem_Om` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.pLinear_eq_mulVec` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.pMat` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.phiMat` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.phiOm` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.phiOm_of_B0_eq_zero` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.phiOm_of_B0_ne_zero` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.piJ_of_eq_Q` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.psi_eq_of_Q` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.qMat` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.qRaw` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.qRaw_eq_mulVec` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.scaled_of_moves` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.sharp_mem_D0` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.shiftRatFunc_algebraMap'` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.shiftRatFunc_z'` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.theta_zero_on_Y` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.uOnH_eq_of_Q` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.w_formula` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.w_mem_Q0V` (5, 6, 7, 8, 9)

### `lean/YangBounds/SlopeDimensions.lean` (11)

- `YangBounds.Slope.e` (alle)
- `YangBounds.Slope.hStar` (alle)
- `YangBounds.Slope.koszul_defects_nonneg` (alle)
- `YangBounds.Slope.n` (alle)
- `YangBounds.Slope.s` (alle)
- `YangBounds.Slope.slope_dimension_identities` (alle)
- `YangBounds.Slope.v` (alle)
- `YangBounds.Slope.x` (alle)
- `YangBounds.Slope.«k′»` (alle)
- `YangBounds.Slope.ρ` (alle)
- `YangBounds.Slope.ℓ` (alle)

### `lean/YangBounds/SlopeErrorSpace.lean` (8)

- `YangBounds.Slope.P` (alle)
- `YangBounds.Slope.d` (alle)
- `YangBounds.Slope.direction` (alle)
- `YangBounds.Slope.g` (alle)
- `YangBounds.Slope.image` (alle)
- `YangBounds.Slope.projectedMul` (alle)
- `YangBounds.Slope.syzygy_dimension` (alle)
- `YangBounds.Slope.syzygy_span_le` (alle)

### `lean/YangBounds/SlopeFiberK52.lean` (14)

- `YangBounds.Slope.Brent.Gmap_mem_omega` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.HP2_le_S` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c_comb_injective` (alle)
- `YangBounds.Slope.Brent.dsp_fst_mem_L0` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.first_direction_zero` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.moving_aPoint_eq_imp` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.moving_fiberProp` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.unitMatrix_single` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.zero_brent_directional` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.zero_brent_quadratic_budgets` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.zero_d_brentU` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.zero_d_inf_eq_bot` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.zero_d_isAModule` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.zero_d_omega_le_Kpp` (1, 2, 3, 4, 9)

### `lean/YangBounds/SlopeFifteen.lean` (79)

- `YangBounds.Slope.Brent.H_mem_J` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.Isp` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.Isp_le_V0` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.J30_le_delta_of_hStar` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.cLam_direction'` (alle)
- `YangBounds.Slope.Brent.charP_of_prime_eq_zero` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.cross_relation` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.cross_relation'` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.cubeWeight` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.cube_mul_mem_Kprime` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.cube_vec_apply` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.cubic_form_zero` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.degree_three_independent` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.eq_toP3_of_isHomogeneous` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.eval_ptv_toP3` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.eval_toP3` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.eval_toP6` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.exclude_n7_s4` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.exclude_n8_s5` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.exists_piExt` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.exists_two_independent` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.fin_sum_ten` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.finrank_HP1_le` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.finrank_line` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.finrank_quadSpan` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.homogeneousComponent_mul_linear` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.inner_space_bound` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.koszul_factor` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.lVec_direction'` (alle)
- `YangBounds.Slope.Brent.line_le` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.line_quad_inter_le_one` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.line_span'` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.line_vec_apply` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.line_vec_mem` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.line_vec_mem_J` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.linear_form_zero` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.llCoeff` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.lqCoeff` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.mem_Isp_iff` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.mem_V0_iff` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.mem_line_eval'` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.mem_quad_eval` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.pow_columns_independent` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.psiAmb` (alle)
- `YangBounds.Slope.Brent.psiAmb_H` (alle)
- `YangBounds.Slope.Brent.psiAmb_lift` (alle)
- `YangBounds.Slope.Brent.ptv` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.quadEval_H_injective` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.quadSpan` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.quadSpan_le_H` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.quad_mul_mem_H` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.quad_mul_mem_J` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.quad_quad_inter_le_three` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.quad_vec_apply` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.scaled_of_moves'` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.six_n_le_of_null_defects` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.syzygy_zero_of_Theta_mem` (alle)
- `YangBounds.Slope.Brent.toP10` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.toP10_injective` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.toP10_lqCoeff` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.toP10_sub` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.toP3` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.toP3_injective` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.toP3_irreducible` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.toP3_isHomogeneous` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.toP3_ne_zero` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.toP3_smul` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.toP6` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.toP6_isHomogeneous` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.toP6_llCoeff` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.totalDegree_toP3` (1, 2, 3, 4, 9)
- `YangBounds.exclude_D16_moving` (1, 2, 3, 4, 9)
- `YangBounds.exclude_short_scaled_fifteen` (1, 2, 3, 4, 9)
- `YangBounds.fifteen_profile` (1, 2, 3, 4, 9)
- `YangBounds.lower_bound_yang_plus_one_fifteen` (1, 2, 3, 4, 9)
- `YangBounds.moving_profile_filters` (1, 2, 3, 4, 9)
- `YangBounds.sixteen_profile` (1, 2, 3, 4, 9)
- `YangBounds.sixteen_short_profile` (1, 2, 3, 4, 9)
- `YangBounds.yang_plus_one_fifteen_algorithm_length` (1, 2, 3, 4, 9)

### `lean/YangBounds/SlopeFrame.lean` (24)

- `YangBounds.Slope.Acoeff` (alle)
- `YangBounds.Slope.Bcoeff` (alle)
- `YangBounds.Slope.Jspace` (alle)
- `YangBounds.Slope.Moves` (alle)
- `YangBounds.Slope.Moves.Q_eq_jL` (alle)
- `YangBounds.Slope.Moves.Q_mem` (alle)
- `YangBounds.Slope.Moves.a0_ne_zero` (alle)
- `YangBounds.Slope.Moves.a_eq` (alle)
- `YangBounds.Slope.Moves.b_eq` (alle)
- `YangBounds.Slope.Moves.mk` (alle)
- `YangBounds.Slope.Moves.p_eq` (alle)
- `YangBounds.Slope.Moves.q_eq` (alle)
- `YangBounds.Slope.Q` (alle)
- `YangBounds.Slope.c` (alle)
- `YangBounds.Slope.exists_moving_frame` (alle)
- `YangBounds.Slope.map_unitMatrix` (alle)
- `YangBounds.Slope.moving_frame_coordinates` (alle)
- `YangBounds.Slope.pCoeff` (alle)
- `YangBounds.Slope.pLinear` (alle)
- `YangBounds.Slope.qCoeff` (alle)
- `YangBounds.Slope.shearedA` (alle)
- `YangBounds.Slope.shearedA_zero_ne` (alle)
- `YangBounds.Slope.z` (alle)
- `YangBounds.Slope.π` (alle)

### `lean/YangBounds/SlopeGrowth.lean` (8)

- `YangBounds.Slope.Brent.alpha_derivative` (alle)
- `YangBounds.Slope.Brent.degree_one_growth` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.degree_one_independent` (alle)
- `YangBounds.Slope.Brent.exists_first_nonzero` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.maximal_prefix_line` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.prefixSpace` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.scaled_of_moves` (alle)
- `YangBounds.Slope.Brent.sheared_derivative` (alle)

### `lean/YangBounds/SlopeGrowthTwo.lean` (16)

- `YangBounds.Slope.Brent.degree_one_lines_inter_bound` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.degree_two_growth` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.degree_two_independent` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.large_s_defect` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.line_le_prefix` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.line_span` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.linearForm` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.linearForm_apply` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.mem_line_eval` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.prefixNat` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.prefix_two` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.proportional_forms` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.quadWeight_mul_mem_Kprime` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.scalar_of_ker` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.scaled_of_moves` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.square_columns_independent` (1, 2, 3, 4, 9)

### `lean/YangBounds/SlopeHasse.lean` (51)

- `YangBounds.Slope.Brent.Q_derivative` (alle)
- `YangBounds.Slope.Brent.Q_second` (alle)
- `YangBounds.Slope.Brent.a_scaled` (alle)
- `YangBounds.Slope.Brent.alpha_parameter_derivative` (alle)
- `YangBounds.Slope.Brent.alpha_second` (alle)
- `YangBounds.Slope.Brent.b_scaled` (alle)
- `YangBounds.Slope.Brent.constantCoeff_shiftPolynomial` (alle)
- `YangBounds.Slope.Brent.constantCoeff_shiftRatFunc` (alle)
- `YangBounds.Slope.Brent.directional_square_eq` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.dotL` (alle)
- `YangBounds.Slope.Brent.exists_hasse_pair` (alle)
- `YangBounds.Slope.Brent.first_direction_zero` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.first_normalized` (alle)
- `YangBounds.Slope.Brent.fixed_beta_derivative` (alle)
- `YangBounds.Slope.Brent.hasse` (alle)
- `YangBounds.Slope.Brent.hasseDerivation` (alle)
- `YangBounds.Slope.Brent.hasseLinear` (alle)
- `YangBounds.Slope.Brent.hasse_const_mul` (alle)
- `YangBounds.Slope.Brent.hasse_one_mul` (alle)
- `YangBounds.Slope.Brent.hasse_two_mul` (alle)
- `YangBounds.Slope.Brent.hasse_zero` (alle)
- `YangBounds.Slope.Brent.jetFirst` (alle)
- `YangBounds.Slope.Brent.jetValue` (alle)
- `YangBounds.Slope.Brent.moving_scaled` (alle)
- `YangBounds.Slope.Brent.moving_second_brent_range'` (alle)
- `YangBounds.Slope.Brent.p_derivative` (alle)
- `YangBounds.Slope.Brent.p_second` (alle)
- `YangBounds.Slope.Brent.pi_coordinates` (alle)
- `YangBounds.Slope.Brent.q_second` (alle)
- `YangBounds.Slope.Brent.second_algebraMap` (alle)
- `YangBounds.Slope.Brent.second_fixed_beta` (alle)
- `YangBounds.Slope.Brent.second_hasse_relation` (alle)
- `YangBounds.Slope.Brent.second_mem_U` (alle)
- `YangBounds.Slope.Brent.second_normalized` (alle)
- `YangBounds.Slope.Brent.second_one` (alle)
- `YangBounds.Slope.Brent.shiftPolynomial` (alle)
- `YangBounds.Slope.Brent.shiftPolynomial_isUnit` (alle)
- `YangBounds.Slope.Brent.shiftRatFunc` (alle)
- `YangBounds.Slope.Brent.shiftRatFunc_algebraMap` (alle)
- `YangBounds.Slope.Brent.shiftRatFunc_const` (alle)
- `YangBounds.Slope.Brent.shiftRatFunc_z` (alle)
- `YangBounds.Slope.Brent.sum_normalized` (alle)
- `YangBounds.Slope.Brent.sum_syzygy` (alle)
- `YangBounds.Slope.Brent.sum_zero_iff` (alle)
- `YangBounds.Slope.Brent.syzygy_coordinates` (alle)
- `YangBounds.Slope.Brent.total_second` (alle)
- `YangBounds.Slope.Brent.total_value` (alle)
- `YangBounds.Slope.Brent.zero_d_S_inf_Usp` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.zero_d_brentQ` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.zero_d_inf_eq_bot` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.zero_d_s_eq_zero` (1, 2, 3, 4, 9)

### `lean/YangBounds/SlopeKappa.lean` (1)

- `YangBounds.Slope.Brent.finrank_le_inf_ker_add` (5, 6, 7, 8, 9)

### `lean/YangBounds/SlopeMovingRelations1.lean` (1)

- `YangBounds.Slope.dot` (alle)

### `lean/YangBounds/SlopeOmega.lean` (16)

- `YangBounds.Slope.Brent.Z_le_Kpp'` (alle)
- `YangBounds.Slope.Brent.b0_image_Usp_le` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.directional_second_mem` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.finrank_Kprime_sup_Z'` (alle)
- `YangBounds.Slope.Brent.finrank_pair_eq'` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.lVec_mul_mem_f0N` (alle)
- `YangBounds.Slope.Brent.omega_le_c_image` (alle)
- `YangBounds.Slope.Brent.omega_projection_bound` (alle)
- `YangBounds.Slope.Brent.omega_projection_bound_of_dir` (alle)
- `YangBounds.Slope.Brent.p_lambda_bound` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.pair_rank_bound` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.projected_c_mul_ap` (alle)
- `YangBounds.Slope.Brent.projected_c_top_bound` (alle)
- `YangBounds.Slope.Brent.projected_error_budget'` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.projected_l_dim'` (alle)
- `YangBounds.Slope.Brent.sigma_bound` (1, 2, 3, 4, 9)

### `lean/YangBounds/SlopePairSpace.lean` (26)

- `YangBounds.Slope.Brent.DS` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.Gmap_pair` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.USp` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.brentU_mix` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.brentU_mix_eq` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.dS` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.dS_le` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.directionalOnH_apply` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.directionalU_mem_S` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.mem_DS` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.mem_H_parts` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.mixSyz` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.mul_mem_KOn` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.onSet_Y_eq_zero_of_KOn` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.piA1` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.piA2` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.piNl_eq` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.piSyzygy_mix` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.qOm` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.qOm_le` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.uOnH_eq` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.uOnH_mem_S` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.uOnH_mem_USp` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.uS` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.uU` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.wOnH` (5, 6, 7, 8, 9)

### `lean/YangBounds/SlopePairSpacePlus.lean` (1)

- `YangBounds.Slope.Brent.finrank_map_cLam_USp` (5, 6, 7, 8, 9)

### `lean/YangBounds/SlopePolynomial.lean` (9)

- `YangBounds.Slope.exists_parameter_derivation` (alle)
- `YangBounds.Slope.parameterDerivation` (alle)
- `YangBounds.Slope.quotientDerivative` (alle)
- `YangBounds.Slope.quotientDerivative_scale` (alle)
- `YangBounds.Slope.ratFuncDerivative` (alle)
- `YangBounds.Slope.ratFuncDerivative_add` (alle)
- `YangBounds.Slope.ratFuncDerivative_algebraMap` (alle)
- `YangBounds.Slope.ratFuncDerivative_div` (alle)
- `YangBounds.Slope.ratFuncDerivative_mul` (alle)

### `lean/YangBounds/SlopePureLift.lean` (6)

- `YangBounds.Slope.Brent.brent_row_eleven_pure` (5, 7, 8, 9)
- `YangBounds.Slope.Brent.lift_budget_pure` (5, 7, 8, 9)
- `YangBounds.Slope.Brent.projected_lift_mem` (5, 7, 8, 9)
- `YangBounds.Slope.Brent.residualY` (5, 7, 8, 9)
- `YangBounds.Slope.Brent.residualY_kernel` (5, 7, 8, 9)
- `YangBounds.Slope.Brent.residualY_rank` (5, 7, 8, 9)

### `lean/YangBounds/SlopePureReturn.lean` (6)

- `YangBounds.Slope.Brent.Mret0_cost_pure` (5, 7, 8, 9)
- `YangBounds.Slope.Brent.brentU_jDiag_on_Om` (5, 7, 8, 9)
- `YangBounds.Slope.Brent.pY` (5, 7, 8, 9)
- `YangBounds.Slope.Brent.pureY` (5, 7, 8, 9)
- `YangBounds.Slope.Brent.ret0_v_pure` (5, 7, 8, 9)
- `YangBounds.Slope.Brent.retJ_pure` (5, 7, 8, 9)

### `lean/YangBounds/SlopeQuadratic.lean` (70)

- `YangBounds.Slope.Brent.EE` (alle)
- `YangBounds.Slope.Brent.GoodDirection` (alle)
- `YangBounds.Slope.Brent.HE` (alle)
- `YangBounds.Slope.Brent.HP2` (alle)
- `YangBounds.Slope.Brent.HP2_le_iterated` (alle)
- `YangBounds.Slope.Brent.H_mul_mem_HP1` (alle)
- `YangBounds.Slope.Brent.K2` (alle)
- `YangBounds.Slope.Brent.Y_error_bound` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.Y_of_not_Omega` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.a_mul_H_mem_J` (alle)
- `YangBounds.Slope.Brent.alphaInJ` (alle)
- `YangBounds.Slope.Brent.bE` (alle)
- `YangBounds.Slope.Brent.c_zero_on_Y'` (alle)
- `YangBounds.Slope.Brent.choose_pencils` (alle)
- `YangBounds.Slope.Brent.cubeHCoordinate` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.direction_alpha` (alle)
- `YangBounds.Slope.Brent.direction_c` (alle)
- `YangBounds.Slope.Brent.directionalOnH` (alle)
- `YangBounds.Slope.Brent.directional_G_on_H` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.directional_zero_iff` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.exists_good_direction` (alle)
- `YangBounds.Slope.Brent.finite_bad_coset` (alle)
- `YangBounds.Slope.Brent.finite_bad_pencil` (alle)
- `YangBounds.Slope.Brent.finite_bad_second` (alle)
- `YangBounds.Slope.Brent.heInAmbient` (alle)
- `YangBounds.Slope.Brent.koszulOnH` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.koszul_first_error` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.nu` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.omega_of_not_Y` (alle)
- `YangBounds.Slope.Brent.onSet_mul_right` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.pencilRanks` (alle)
- `YangBounds.Slope.Brent.pi_alpha` (alle)
- `YangBounds.Slope.Brent.pi_alpha_on_Omega` (alle)
- `YangBounds.Slope.Brent.psi` (alle)
- `YangBounds.Slope.Brent.psi_zero_at` (alle)
- `YangBounds.Slope.Brent.qRows` (alle)
- `YangBounds.Slope.Brent.qRows_apply` (alle)
- `YangBounds.Slope.Brent.qSyzygy` (alle)
- `YangBounds.Slope.Brent.qY` (alle)
- `YangBounds.Slope.Brent.quadWeight` (alle)
- `YangBounds.Slope.Brent.quadraticEval` (alle)
- `YangBounds.Slope.Brent.quadraticEval_apply` (alle)
- `YangBounds.Slope.Brent.quadraticWitness` (alle)
- `YangBounds.Slope.Brent.quadratic_coupling` (alle)
- `YangBounds.Slope.Brent.quadratic_kernel_bound` (alle)
- `YangBounds.Slope.Brent.quadratic_target_bound` (alle)
- `YangBounds.Slope.Brent.quadratic_witness_injective` (alle)
- `YangBounds.Slope.Brent.rE` (alle)
- `YangBounds.Slope.Brent.rank_EE_le` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.rank_add_map` (alle)
- `YangBounds.Slope.Brent.rank_directional_H_eq` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.rowError` (alle)
- `YangBounds.Slope.Brent.rowHE` (alle)
- `YangBounds.Slope.Brent.rowInJ` (alle)
- `YangBounds.Slope.Brent.rowInJ_apply` (alle)
- `YangBounds.Slope.Brent.row_error_identity` (alle)
- `YangBounds.Slope.Brent.row_error_mem` (alle)
- `YangBounds.Slope.Brent.second_rank_polynomial` (alle)
- `YangBounds.Slope.Brent.sum_alpha_rows` (alle)
- `YangBounds.Slope.Brent.sum_fin_six` (alle)
- `YangBounds.Slope.Brent.symmSix` (alle)
- `YangBounds.Slope.Brent.symmSix_apply` (alle)
- `YangBounds.Slope.Brent.symmSix_symmetric` (alle)
- `YangBounds.Slope.Brent.theta_Y_zero` (alle)
- `YangBounds.Slope.Brent.theta_inj_zero` (alle)
- `YangBounds.Slope.Brent.uOnH` (alle)
- `YangBounds.Slope.Brent.uOnHE` (alle)
- `YangBounds.Slope.Brent.uOnHE_pencil` (alle)
- `YangBounds.Slope.Brent.uOnH_formula` (alle)
- `YangBounds.Slope.Brent.uOnH_pencil` (alle)

### `lean/YangBounds/SlopeQuadraticBound.lean` (2)

- `YangBounds.Slope.Brent.quadratic_dim_three` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.quadratic_dimension_budget` (alle)

### `lean/YangBounds/SlopeQuadraticReturn.lean` (43)

- `YangBounds.Slope.Brent.D0toE0` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.E0V_le_H` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.E0V_le_Q0V` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.E0V_le_Q0V_inf_H` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.Fret` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.Fret_cost` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.Fret_le_V0` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.Mret` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.Mret0` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.Mret0_cost` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.Mret_le_V0` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.Q0V_le_range_diagEvalE0` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.V0_le_H` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.a_mul_mem_H_of_mem_V0` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.alphaE_add` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.alphaE_le_v` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.c_sq_mul_eq_zero` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.cost_qY` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.cost_v` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.cost_v_nat` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.diagEvalE0` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.diagEvalE0_apply` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.jDiag_retTriple` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.jRet` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.jRet_mem_J30` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.mem_retKer` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.ret0` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.ret0_v` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.ret15` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.ret16` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.ret17` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.ret17_rank` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.ret18` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.ret19` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.retJ` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.retKer` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.retTriple` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.retW` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.retY` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.ret_mem_D0` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.w_Y` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.w_omega` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.w_ret` (5, 6, 7, 8, 9)

### `lean/YangBounds/SlopeQuotientKappa.lean` (32)

- `YangBounds.Slope.Brent.E0V_le_J` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.H2` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.H2_of_moves` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.KJ` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.Mw` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.Mw_inf_H_le_J` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.Mw_le_Q0V` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.T` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.T_apply` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.T_injective` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.a_sq_mul_mem_J` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.alphaE` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.b_mul_sub_a_mul_piJ_mem_Kprime` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.c_mul_sub_a_mul_kappa_mem_Kprime` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.exists_Q_eq` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.exists_inputs` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.finrank_map_a_sq_le` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.hasse_one_add_b0_eq` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.hasse_one_add_b0_eq_char2` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.hasse_one_z_mul` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.jDiagD0` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.jDiag_mem_J30_of_mem_D0` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.kappaJ` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.kappaJ_apply` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.kappa_w_sub_w_sharp_mem_J` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.kj` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.kj_holds` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.rH_le_map_mkQ` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.range_T_le` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.ret12` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.wD0` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.wD0_apply` (5, 6, 7, 8, 9)

### `lean/YangBounds/SlopeRestProfiles.lean` (38)

- `YangBounds.Slope.Brent.EE_le_A` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.T_map_le_range` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.Tsp` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.V0H` (alle)
- `YangBounds.Slope.Brent.Yset_of_not_Om` (alle)
- `YangBounds.Slope.Brent.bE_add_rE_le` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.cVec_zero_off_Om` (alle)
- `YangBounds.Slope.Brent.c_comb_mem_Z` (alle)
- `YangBounds.Slope.Brent.c_mul_T_eq` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c_succ_mem` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.finrank_EE_le_d` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.finrank_V0H` (alle)
- `YangBounds.Slope.Brent.finrank_V0_le_T_add_bE` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.ker_tErrY_le` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.liftH` (alle)
- `YangBounds.Slope.Brent.psi_liftH` (alle)
- `YangBounds.Slope.Brent.rank_filter` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.s_bound_three` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.tErr` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.tErrQ` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.tErrQ_rank_le` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.tErrY` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.tErrY_rank_le_nu` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.tPair` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.tPair_apply` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.tPair_injective` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.tPair_mod_U_injective` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.tPair_mod_U_range_le` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.tPair_range_le` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.two_T_le_bE_add_EE` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.two_T_le_bE_add_two_nu` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.two_T_le_bE_add_two_rE` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.two_s_le` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.uOnHE_range_le_A` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.uOnH_T_mem` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.uOnH_formula'` (alle)
- `YangBounds.exclude_short_scaled_seventeen` (1, 2, 3, 4, 9)
- `YangBounds.no_short_profile_seventeen` (1, 2, 3, 4, 9)

### `lean/YangBounds/SlopeSixteen.lean` (146)

- `YangBounds.Slope.Brent.Asp` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.CY` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.Dsp` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.EEOm` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.EE_relation` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.Epow` (alle)
- `YangBounds.Slope.Brent.Isp_P1_le_V0` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.K2E` (alle)
- `YangBounds.Slope.Brent.KpY` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.L2_ratio_const` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.L3_interp` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.MY` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.Mspace` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.Mzero` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.S_eq_Kprime` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.Usp_inf_L0_le` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.WLam` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.Xpair` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.ZH` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.aB` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.aB_le_aU` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.aU` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.aU_le_d` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.affEval` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.bE_le_U_sup_bU` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.bInv` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.brentU_Y_mem` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.brentU_eq_ext` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.brent_pair_facts` (alle)
- `YangBounds.Slope.Brent.brent_sum_top` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_B3_branch` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_B4_hypotheses` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_B_ne_four` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_B_ne_four_of_alg` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_B_ne_three` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_B_ne_two` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_HP2_le` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_restriction` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.cLam_mul_eq_zero` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.card_pairs_le` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.commCoeff` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.common_kernel_false` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.d_sub_aU_le_ell` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.deltaH` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.deltaH_apply` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.deltaH_mem_J30` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.dirU_eq` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.dspEquiv` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.ell` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.ell_eq` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.ell_invariant` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.epowEquiv` (alle)
- `YangBounds.Slope.Brent.epsL` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.eps_le_nu_add_u` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.eta` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.eval_commCoeff` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.eval_toP10_comb` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.eval_toP10_zero` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.exists_bad_c` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.exists_bad_sep` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.exists_interp` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.exists_interp_deg` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.fiber_b_const` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.fiber_b_mul` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.finrank_Epow` (alle)
- `YangBounds.Slope.Brent.finrank_HE_add_bE` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.finrank_HP2_add_le` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.finrank_Mspace_ge` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.finrank_Mspace_le` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.finrank_Mzero_le` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.finrank_U_sup_bU` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.finrank_inf_ker_add` (alle)
- `YangBounds.Slope.Brent.finrank_prod_self` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.gradLin` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.gradV` (alle)
- `YangBounds.Slope.Brent.grad_pair_dependent` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.image_line_false` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.indep_dir` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.inf_ker_onSet_Y` (alle)
- `YangBounds.Slope.Brent.inner_dim_le_one` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.jSyz` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.jSyz_apply` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.jSyz_mem_J30` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.kernel_count` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.koszulDiff` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.koszul_false` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.linE` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.mem_Epow` (alle)
- `YangBounds.Slope.Brent.mem_K2E` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.mem_Mspace` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.minor_eq_zero_of_not_li` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.mix_mem_U` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.mulQ` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.mulQ_apply` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.mul_mem_of_interp` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.nuL` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.nu_le_ell` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.onSet_mul` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.onSet_of_mem_KOn` (1, 2, 3, 4, 5, 7, 8, 9)
- `YangBounds.Slope.Brent.pair_in_U` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.pair_saturation` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.pencil_kernel` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.pencil_kernel_all` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.pencil_minor` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.pencil_rank_one` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.polyAt` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.polyAt_mul_mem` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.psiCube` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.qDim` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.qY_le_ell` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.quadComm` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.quadComm_comb` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.quadComm_eq` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.quadDir` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.quadDir_line` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.quadForm` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.quadForm_eq_zero` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.quadForm_line` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.quadP` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.quadP_apply` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.quad_gradient` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.quad_triple_false` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.quadraticEval_H_apply` (alle)
- `YangBounds.Slope.Brent.rE_le_aB` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.rank_le_one_of_ker` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.ratio_invariant_branch_false` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.row_identity` (alle)
- `YangBounds.Slope.Brent.rowsLHS` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.rowsLHS_apply` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.rows_injective` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.rows_mem` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.rows_of_mem` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.sigL` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.sig_le_u` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.six_n_sub_B_le` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.sq_minors_independent` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.support_W` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.support_line` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.support_line_ratio` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.theta_grad` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.triangle_coupling` (alle)
- `YangBounds.Slope.Brent.uDim` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.uDim_le_aU_add_q` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.uDim_le_d_add_q` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.uDim_le_inf_L0_add_q` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.uOnH_ratio` (1, 2, 3, 4, 9)

### `lean/YangBounds/SlopeSixteenCharTwo.lean` (39)

- `YangBounds.Slope.Brent.Y_zero_of_good` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_B3_branch_any` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_B3_branch_of_good` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_B3_square_plane` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_B3_w1_Yline` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_R0_first_errors` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_R0_nu0_false` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_R1_u0_false` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_R1_u_ne_false` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.comb_indep` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.comb_ne_zero` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.exists_quad_lin_ne` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.exists_smul_of_finrank_le_one` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.f_zero_of_sq_span` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.finrank_sqQuad_le` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.first_errors_of_u_zero` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.generic_good_directions` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.grad_pair_dependent_le` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.koszul_squares` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.mem_sqQuad` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.nuL_add_sigL_le` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.nu_eq_nuL` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.pencil_rank_generic` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.pencil_rank_lsc` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.quadDir_add_smul_left` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.quadDir_add_smul_right` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.quadP_single` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.quad_gradient_two` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.rE_le_EE` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.rE_le_aU_add_nuL` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.rank_contra_of_u_zero` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.sqQuad` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.sq_coeff_of_quadDir` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.sq_of_comm_zero` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.square_plane` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.uOnHE_pencil` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.uOnH_liftH_comm` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.uOnH_lin` (alle)
- `YangBounds.Slope.Brent.uY_pencil` (1, 2, 3, 4, 9)

### `lean/YangBounds/SlopeSixteenCharTwoClose.lean` (49)

- `YangBounds.Slope.Brent.DE` (alle)
- `YangBounds.Slope.Brent.DE_le_DH` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.DH` (alle)
- `YangBounds.Slope.Brent.DH_le_DE_add_one` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.HP2_le_diag` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.HP2_le_diag_add_three` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.V0_le_midSet` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.Yline_square_plane_in_E` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_Yline_errors_not_both_zero` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_Yline_lift` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_Yline_square_plane` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_w0_R0_false_of_WP1` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_w0_R1_DE_eq_DH` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.cong_point` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.cube` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.cubeEquiv` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.diagEval` (alle)
- `YangBounds.Slope.Brent.diagEval_apply` (alle)
- `YangBounds.Slope.Brent.diagPart` (alle)
- `YangBounds.Slope.Brent.diag_mem0` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.diag_mem1` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.diag_mem2` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.ev3` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.ev3_apply` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.finrank_DH_add_HP2_le` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.finrank_cube` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.inner_mul_mem_H` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.lift_square_Om` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.mem_DE` (alle)
- `YangBounds.Slope.Brent.mem_cube` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.midSet` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.offdiag_zero` (alle)
- `YangBounds.Slope.Brent.piN_of_psi_zero` (alle)
- `YangBounds.Slope.Brent.psi_lift` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.rowErr` (alle)
- `YangBounds.Slope.Brent.rowErrL` (alle)
- `YangBounds.Slope.Brent.rowErr_mem_EE` (alle)
- `YangBounds.Slope.Brent.six_E_le` (alle)
- `YangBounds.Slope.Brent.subP1_le_map_cube` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.syz_bound` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.syz_mem_midSet` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.theta_grad_ker` (alle)
- `YangBounds.Slope.Brent.triJ` (alle)
- `YangBounds.Slope.Brent.triJL` (alle)
- `YangBounds.Slope.Brent.triJ_mem` (alle)
- `YangBounds.Slope.Brent.triangle_witness` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.two_le_syz` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.w_of_u_zero` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.witness_kernel_diag` (alle)

### `lean/YangBounds/SlopeSixteenCharTwoWzero.lean` (15)

- `YangBounds.Slope.Brent.H_le_WP1_of_w0` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.SyzW` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_B3_char_two_R0_false` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_w0_R0_false` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_w0_R1_DE_eq_DH'` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.det_cubic` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.false_of_syz_of_Isp_zero` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.no_syz_section` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.solve_smul` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.syz_ext` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.syz_mem` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.syz_proj_not_inj` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.syz_rel` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.toP10_add'` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.toP10_sub'` (1, 2, 3, 4, 9)

### `lean/YangBounds/SlopeSixteenCharTwoWzeroR1.lean` (58)

- `YangBounds.Slope.Brent.bF` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.bF_cancel` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.bF_mul_mem` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.back_of_new` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.bad_lines` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_B3_char_two_false` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_B3_char_two_false_of_alg` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_B_ne_three_any` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_w0_R1_false` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_w0_no_small_DE` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.col_inv_ne_zero` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.comp_eq_pair` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.dep_of_finrank_le_one` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.diag_of_new` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.ev_eq_bF` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.evb_kernel` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.exists_coordW` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.exists_det_ne` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.finrank_syzCube` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.finrank_syzW_two` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.frob_inv` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.good_plane` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.hComp` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.hComp_mem` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.hComp_sum_sq` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.hTerm` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.inv_mul_entry` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.kappa_pair` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.ker_pairR_le_one` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.mem_syzCube` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.mul_inv_entry` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.new_mem_E` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.pairL` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.pairL_apply` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.pairR` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.pairR_apply` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.pairV` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.pairV_lin` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.pairV_mem` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.pairV_neg` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.pairV_single` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.pairV_zero` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.singular_pencil_false` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.smul_of_finrank_le_one` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.sumD` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.sumD_apply` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.sum_R_bF` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.syzCube` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.syzW_basis` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.syz_ev_zero` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.syz_pair_zero` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.syz_two_false` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.third_mem_of_det` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.zMat` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.zMat_add_smul` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.zMat_mulVec` (1, 2, 3, 4, 9)
- `YangBounds.lower_bound_yang_plus_one_sixteen_any` (1, 2, 3, 4, 9)
- `YangBounds.yang_plus_one_sixteen_algorithm_length_any` (1, 2, 3, 4, 9)

### `lean/YangBounds/SlopeSixteenCharTwoYline.lean` (16)

- `YangBounds.Slope.Brent.Lsp` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.Lsp_split` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.Lsp_split_parts` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.Usp_le_Lsp` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_B3_char_two_w_zero` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_B3_w1_false` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c16_Yline_false` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.cLam_zero_off_Om` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.dirW_mem_Kprime` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.f_zero_of_sq_mem` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.finrank_Lsp_le` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.pair_rel` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.psi_quad_rank` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.psi_zero_off_Om` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.rank_contra_of_Om_zero` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.uOnH_mem_Lsp` (1, 2, 3, 4, 9)

### `lean/YangBounds/SlopeSixtyThree.lean` (1)

- `YangBounds.Slope.Brent.two_ne_zero_ratFunc` (5, 6, 7, 8, 9)

### `lean/YangBounds/SlopeSixtyThreeCharTwo.lean` (9)

- `YangBounds.Slope.Brent.DEprime` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.DEprime_le_DE` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.brentU_jDiag_eq_zero` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.jDiag` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.jDiag_add` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.jDiag_smul` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.mem_DEprime` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.quadratic_budget_two` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.triangle_witness'` (5, 6, 7, 8, 9)

### `lean/YangBounds/SlopeSixtyThreeFinal.lean` (12)

- `YangBounds.Slope.Brent.HE_inf_ker_pairH` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.aStar` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.comp_mem_HE` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.finrank_E0V_add_aStar` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.finrank_HE_add_bE_n` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.finrank_pairSpace_fst` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.finrank_pairSpace_snd` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.pairComp` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.pairH` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.pairSpace` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.rE_eq_finrank_map` (5, 6, 7, 8, 9)
- `YangBounds.Slope.Brent.ret20` (5, 6, 7, 8, 9)

### `lean/YangBounds/SlopeTwentyOne.lean` (41)

- `YangBounds.Slope.Brent.Lam` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.T_prod_le_Lam` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.Xsp` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.cLam_direction` (alle)
- `YangBounds.Slope.Brent.cLam_mul_onSet_Om` (alle)
- `YangBounds.Slope.Brent.cSqT` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.cSqT_injective` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.c_comb_Kprime` (alle)
- `YangBounds.Slope.Brent.c_mul_eq_zero` (alle)
- `YangBounds.Slope.Brent.c_sq_mem` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.exclude_twenty_one_moving` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.finrank_Lam_le` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.finrank_S_inf_U_le` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.finrank_T_sup_liftT` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.finrank_range_tPair` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.frobenius_linearIndependent` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.hPair` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.hPair_apply` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.lVec_direction` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.liftT` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.liftT_eq` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.lift_consequences` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.lift_mem_Lam` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.nu_add_sigma_le` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.onSet_Om_cLam_mul` (alle)
- `YangBounds.Slope.Brent.onSet_Om_of_Y_zero` (alle)
- `YangBounds.Slope.Brent.onSet_mul_left'` (alle)
- `YangBounds.Slope.Brent.psi_V0_zero` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.psi_liftH_eq` (alle)
- `YangBounds.Slope.Brent.psi_lift_T` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.s_le_t_of_bE_eq` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.second_lift` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.six_independent` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.tPair_range_le_psi` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.twenty_one_profile` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.uOnH_mem_Kprime` (alle)
- `YangBounds.Slope.Brent.uOnH_mem_Usp` (1, 2, 3, 4, 9)
- `YangBounds.Slope.Brent.w_at_lift` (1, 2, 3, 4, 9)
- `YangBounds.exclude_short_scaled_twenty_one` (1, 2, 3, 4, 9)
- `YangBounds.lower_bound_yang_plus_one_seventeen_all` (1, 2, 3, 4, 9)
- `YangBounds.yang_plus_one_seventeen_all_algorithm_length` (1, 2, 3, 4, 9)

### `lean/YangBounds/Upper3x2x9.lean` (3)

- `YangBounds.BilinearAlgorithm.appendColumns` (3, 4, 9)
- `YangBounds.restrictColumns` (3, 4, 9)
- `YangBounds.tensorRank_le_add_columns` (3, 4, 9)

### `lean/YangBounds/YangN3.lean` (5)

- `YangBounds.YangN3.sn1_of_stronglyNormalized` (1, 2, 3, 4, 9)
- `YangBounds.YangN3.sn2_family_eq` (alle)
- `YangBounds.YangN3.sn2_of_stronglyNormalized` (alle)
- `YangBounds.YangN3.yang_n3_infinite` (1, 2, 3, 4, 9)
- `YangBounds.YangN3.yang_theorem_one_proof` (1, 2, 3, 4, 9)

### `lean/YangBounds/YangN3Teil1.lean` (14)

- `YangBounds.BilinearAlgorithm.baseChange` (alle)
- `YangBounds.BilinearAlgorithm.baseChange_alpha_map` (alle)
- `YangBounds.BilinearAlgorithm.baseChange_beta_map` (alle)
- `YangBounds.BilinearAlgorithm.coeff_equation` (alle)
- `YangBounds.algorithm_bound_of_infinite` (1, 2, 3, 4, 9)
- `YangBounds.exists_infinite_extension` (1, 2, 3, 4, 9)
- `YangBounds.extendForm` (alle)
- `YangBounds.extendForm_apply` (alle)
- `YangBounds.extendForm_map` (alle)
- `YangBounds.infinite_ratFunc` (alle)
- `YangBounds.le_tensorRank_of_infinite` (1, 2, 3, 4, 9)
- `YangBounds.unitMatrix_mul_unitMatrix_apply` (alle)
- `YangBounds.yang_theorem_one_algorithm_of_infinite` (1, 2, 3, 4, 9)
- `YangBounds.yang_theorem_one_of_infinite` (1, 2, 3, 4, 9)

### `lean/YangBounds/YangN3Teil2.lean` (48)

- `YangBounds.YangN3Teil2.IsNonzeroPolyFun` (alle)
- `YangBounds.YangN3Teil2.IsNonzeroPolyFun.mul` (alle)
- `YangBounds.YangN3Teil2.IsNonzeroPolyFun.prod` (alle)
- `YangBounds.YangN3Teil2.IsPolyFun` (alle)
- `YangBounds.YangN3Teil2.IsPolyFun.add` (alle)
- `YangBounds.YangN3Teil2.IsPolyFun.const` (alle)
- `YangBounds.YangN3Teil2.IsPolyFun.coord` (alle)
- `YangBounds.YangN3Teil2.IsPolyFun.det` (alle)
- `YangBounds.YangN3Teil2.IsPolyFun.mul` (alle)
- `YangBounds.YangN3Teil2.IsPolyFun.of_linear` (alle)
- `YangBounds.YangN3Teil2.IsPolyFun.sum` (alle)
- `YangBounds.YangN3Teil2.StronglyNormalized` (alle)
- `YangBounds.YangN3Teil2.Var` (alle)
- `YangBounds.YangN3Teil2.alpha_isNonzeroPolyFun` (alle)
- `YangBounds.YangN3Teil2.basisVec` (alle)
- `YangBounds.YangN3Teil2.changeBasis` (alle)
- `YangBounds.YangN3Teil2.changeBasis_alpha_apply` (alle)
- `YangBounds.YangN3Teil2.colS` (alle)
- `YangBounds.YangN3Teil2.detS_isNonzeroPolyFun` (alle)
- `YangBounds.YangN3Teil2.detT_isNonzeroPolyFun` (alle)
- `YangBounds.YangN3Teil2.exists_stronglyNormalized` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil2.exists_suppPoly` (alle)
- `YangBounds.YangN3Teil2.exists_vecMul_ne_zero` (alle)
- `YangBounds.YangN3Teil2.lemmaA` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil2.linearForm_eq_zero_of_unitMatrix` (alle)
- `YangBounds.YangN3Teil2.linearForm_outer_eq_sum` (alle)
- `YangBounds.YangN3Teil2.lmap` (alle)
- `YangBounds.YangN3Teil2.lmap_add_left` (alle)
- `YangBounds.YangN3Teil2.lmap_apply` (alle)
- `YangBounds.YangN3Teil2.lmap_injective` (alle)
- `YangBounds.YangN3Teil2.lmap_injective_of_supp` (alle)
- `YangBounds.YangN3Teil2.lmap_smul_left` (alle)
- `YangBounds.YangN3Teil2.matS` (alle)
- `YangBounds.YangN3Teil2.matT` (alle)
- `YangBounds.YangN3Teil2.mul_unitMatrix_mul` (alle)
- `YangBounds.YangN3Teil2.outer` (alle)
- `YangBounds.YangN3Teil2.outer_add_left` (alle)
- `YangBounds.YangN3Teil2.outer_add_right` (alle)
- `YangBounds.YangN3Teil2.outer_basisVec` (alle)
- `YangBounds.YangN3Teil2.outer_mul` (alle)
- `YangBounds.YangN3Teil2.outer_smul_left` (alle)
- `YangBounds.YangN3Teil2.outer_smul_right` (alle)
- `YangBounds.YangN3Teil2.removeZeroAlpha` (alle)
- `YangBounds.YangN3Teil2.removeZeroAlpha_alpha_ne_zero` (alle)
- `YangBounds.YangN3Teil2.removeZeroAlpha_length_le` (alle)
- `YangBounds.YangN3Teil2.rowT` (alle)
- `YangBounds.YangN3Teil2.sum_smul_outer` (alle)
- `YangBounds.YangN3Teil2.supp` (alle)

### `lean/YangBounds/YangN3Teil3.lean` (63)

- `YangBounds.YangN3Teil3.Fq` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.G1_bvec_injective` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.G2_W_surjective` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.G3_finrank_ker_W` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.G4_f0_injective` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.H` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.J` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.J_le_ker` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.Kbar` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.L` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.N` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.P1` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.P2` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.P3` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.SN1` (alle)
- `YangBounds.YangN3Teil3.SN2` (alle)
- `YangBounds.YangN3Teil3.Ssub` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.W` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.W_mul` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.avec` (alle)
- `YangBounds.YangN3Teil3.bvec` (alle)
- `YangBounds.YangN3Teil3.cancel_left` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.e22` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.e32` (alle)
- `YangBounds.YangN3Teil3.emb` (alle)
- `YangBounds.YangN3Teil3.emb_injective` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.f` (alle)
- `YangBounds.YangN3Teil3.f_apply` (alle)
- `YangBounds.YangN3Teil3.finrank_J` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.finrank_Kbar` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.finrank_map_add_finrank_inf_ker` (alle)
- `YangBounds.YangN3Teil3.finrank_map_mkQ_add` (alle)
- `YangBounds.YangN3Teil3.finrank_prod_submodule` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.finrank_range_prod_le` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.flag` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.g` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.g_emb` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.ineq_G` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.lemma_B` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.lemma_C_f` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.lemma_C_g` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.lemma_F` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.lemma_H` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.lemma_I` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.lmul` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.lmul_emb` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.mem_N_iff` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.prodMap` (alle)
- `YangBounds.YangN3Teil3.prodMap_apply` (alle)
- `YangBounds.YangN3Teil3.prodSubmoduleEquiv` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.range_le_Kbar` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.rank_L_le_q` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.yang_n3_of_stronglyNormalized` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.Φ` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.Φ₂` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.Φ₃` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.γ` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.γ_apply` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.π` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.π_eq_zero_iff` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.φ` (alle)
- `YangBounds.YangN3Teil3.φ0_injective` (1, 2, 3, 4, 9)
- `YangBounds.YangN3Teil3.φ_apply` (1, 2, 3, 4, 9)

### `lean/YangBounds/YangPlusOneAnyChar.lean` (4)

- `YangBounds.exclude_yang_short_scaled_any` (1, 2, 3, 4, 9)
- `YangBounds.lower_bound_yang_plus_one_four_mod_five` (1, 2, 3, 4, 9)
- `YangBounds.no_short_profile_any` (1, 2, 3, 4, 9)
- `YangBounds.yang_plus_one_algorithm_length_any` (1, 2, 3, 4, 9)

## Je Satz: Dateien

Die Zahlen jeder Tabelle stehen so in den Zeilen `DEPS-FILE` des Satzes.

### 1. `MatMulRank.rank_16`

| Datei | benutzt | nicht benutzt | Deklarationen | Hilfskonstanten benutzt / alle |
|---|---:|---:|---:|---:|
| `lean/MatMulRank/Definitions.lean` | 7 | 0 | 7 | 0 / 13 |
| `lean/MatMulRank/Solution.lean` | 4 | 2 | 6 | 0 / 0 |
| `lean/MatMulRank/SolutionFamily.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/MatMulRank/SolutionFamily3.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/MatMulRank/SolutionPappus.lean` | 1 | 10 | 11 | 0 / 2 |
| `lean/MatMulRank/YangPlusOneBundle.lean` | 1 | 0 | 1 | 10 / 10 |
| `lean/YangBounds/Basic.lean` | 14 | 2 | 16 | 4 / 18 |
| `lean/YangBounds/CeilBound.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/YangBounds/Fam3Endsatz.lean` | 2 | 0 | 2 | 2 / 2 |
| `lean/YangBounds/Fam3Frame.lean` | 1 | 0 | 1 | 2 / 2 |
| `lean/YangBounds/Fam3J30.lean` | 3 | 0 | 3 | 1 / 1 |
| `lean/YangBounds/Fam3K1.lean` | 2 | 0 | 2 | 0 / 0 |
| `lean/YangBounds/Fam3K2.lean` | 1 | 0 | 1 | 8 / 8 |
| `lean/YangBounds/Fam3K3.lean` | 10 | 0 | 10 | 9 / 10 |
| `lean/YangBounds/Fam3Kern.lean` | 1 | 0 | 1 | 4 / 4 |
| `lean/YangBounds/Fam3Kpp.lean` | 1 | 0 | 1 | 2 / 2 |
| `lean/YangBounds/Fam3Restfall.lean` | 1 | 0 | 1 | 13 / 13 |
| `lean/YangBounds/Fam3SatzK.lean` | 1 | 0 | 1 | 1 / 1 |
| `lean/YangBounds/Fam3Spaces.lean` | 1 | 0 | 1 | 7 / 7 |
| `lean/YangBounds/FamBasics.lean` | 16 | 0 | 16 | 10 / 10 |
| `lean/YangBounds/FamBrent.lean` | 3 | 0 | 3 | 2 / 2 |
| `lean/YangBounds/FamDefs.lean` | 7 | 0 | 7 | 6 / 7 |
| `lean/YangBounds/FamDelta.lean` | 1 | 0 | 1 | 3 / 3 |
| `lean/YangBounds/FamEndsatz.lean` | 2 | 0 | 2 | 2 / 2 |
| `lean/YangBounds/FamFrame.lean` | 2 | 0 | 2 | 2 / 2 |
| `lean/YangBounds/FamG4.lean` | 2 | 0 | 2 | 0 / 0 |
| `lean/YangBounds/FamGM.lean` | 11 | 0 | 11 | 4 / 4 |
| `lean/YangBounds/FamKern.lean` | 1 | 0 | 1 | 1 / 1 |
| `lean/YangBounds/FamLocal.lean` | 1 | 0 | 1 | 4 / 4 |
| `lean/YangBounds/FamOperators.lean` | 1 | 0 | 1 | 5 / 5 |
| `lean/YangBounds/FamRestfall.lean` | 2 | 0 | 2 | 9 / 9 |
| `lean/YangBounds/FamSatzG.lean` | 1 | 0 | 1 | 18 / 18 |
| `lean/YangBounds/FamV0.lean` | 13 | 0 | 13 | 6 / 6 |
| `lean/YangBounds/K327APoints.lean` | 8 | 0 | 8 | 1 / 3 |
| `lean/YangBounds/K327Basics.lean` | 3 | 3 | 6 | 1 / 3 |
| `lean/YangBounds/K327Brent.lean` | 2 | 3 | 5 | 0 / 1 |
| `lean/YangBounds/K327Decomp.lean` | 10 | 3 | 13 | 2 / 4 |
| `lean/YangBounds/K327Defs.lean` | 29 | 7 | 36 | 16 / 26 |
| `lean/YangBounds/K327Fibers.lean` | 17 | 0 | 17 | 1 / 4 |
| `lean/YangBounds/K327Frame.lean` | 1 | 2 | 3 | 0 / 1 |
| `lean/YangBounds/K327LemmaA.lean` | 1 | 0 | 1 | 5 / 5 |
| `lean/YangBounds/K327Local.lean` | 4 | 1 | 5 | 0 / 3 |
| `lean/YangBounds/K327Operators.lean` | 7 | 1 | 8 | 9 / 14 |
| `lean/YangBounds/K327PairForms.lean` | 12 | 0 | 12 | 0 / 0 |
| `lean/YangBounds/K327Restfall.lean` | 1 | 1 | 2 | 2 / 8 |
| `lean/YangBounds/K327SatzG.lean` | 7 | 1 | 8 | 8 / 30 |
| `lean/YangBounds/K327Scale.lean` | 7 | 0 | 7 | 3 / 7 |
| `lean/YangBounds/K327Spaces.lean` | 0 | 15 | 15 | 1 / 10 |
| `lean/YangBounds/K327VectorW.lean` | 5 | 1 | 6 | 7 / 9 |
| `lean/YangBounds/PappusBinary16.lean` | 5 | 0 | 5 | 8 / 8 |
| `lean/YangBounds/PappusCheck.lean` | 24 | 1 | 25 | 8 / 30 |
| `lean/YangBounds/PappusDyadic.lean` | 5 | 3 | 8 | 2 / 3 |
| `lean/YangBounds/PappusPolynomial.lean` | 13 | 3 | 16 | 11 / 27 |
| `lean/YangBounds/PappusRank.lean` | 2 | 8 | 10 | 1 / 2 |
| `lean/YangBounds/R328D.lean` | 6 | 6 | 12 | 3 / 5 |
| `lean/YangBounds/R328Defs.lean` | 9 | 1 | 10 | 8 / 8 |
| `lean/YangBounds/R328Fasern.lean` | 7 | 3 | 10 | 2 / 17 |
| `lean/YangBounds/S4BedingterAusschluss.lean` | 22 | 20 | 42 | 11 / 20 |
| `lean/YangBounds/S8KppAnwendung.lean` | 7 | 1 | 8 | 3 / 4 |
| `lean/YangBounds/S8KppDimBound.lean` | 12 | 1 | 13 | 8 / 8 |
| `lean/YangBounds/SlopeBrentFixed.lean` | 42 | 4 | 46 | 14 / 21 |
| `lean/YangBounds/SlopeBrentMoving.lean` | 22 | 28 | 50 | 6 / 31 |
| `lean/YangBounds/SlopeDimensions.lean` | 11 | 3 | 14 | 7 / 21 |
| `lean/YangBounds/SlopeErrorSpace.lean` | 8 | 16 | 24 | 4 / 19 |
| `lean/YangBounds/SlopeFiberK52.lean` | 14 | 20 | 34 | 5 / 34 |
| `lean/YangBounds/SlopeFifteen.lean` | 79 | 15 | 94 | 403 / 430 |
| `lean/YangBounds/SlopeFrame.lean` | 24 | 1 | 25 | 3 / 27 |
| `lean/YangBounds/SlopeGrowth.lean` | 8 | 4 | 12 | 7 / 14 |
| `lean/YangBounds/SlopeGrowthTwo.lean` | 16 | 4 | 20 | 19 / 27 |
| `lean/YangBounds/SlopeHasse.lean` | 51 | 11 | 62 | 11 / 33 |
| `lean/YangBounds/SlopeMovingRelations1.lean` | 1 | 43 | 44 | 1 / 27 |
| `lean/YangBounds/SlopeOmega.lean` | 16 | 14 | 30 | 9 / 25 |
| `lean/YangBounds/SlopePolynomial.lean` | 9 | 7 | 16 | 4 / 21 |
| `lean/YangBounds/SlopeQuadratic.lean` | 70 | 6 | 76 | 27 / 43 |
| `lean/YangBounds/SlopeQuadraticBound.lean` | 2 | 1 | 3 | 2 / 6 |
| `lean/YangBounds/SlopeRestProfiles.lean` | 38 | 10 | 48 | 478 / 489 |
| `lean/YangBounds/SlopeSixteen.lean` | 145 | 29 | 174 | 129 / 238 |
| `lean/YangBounds/SlopeSixteenCharTwo.lean` | 39 | 30 | 69 | 87 / 133 |
| `lean/YangBounds/SlopeSixteenCharTwoClose.lean` | 49 | 9 | 58 | 67 / 87 |
| `lean/YangBounds/SlopeSixteenCharTwoWzero.lean` | 15 | 5 | 20 | 13 / 19 |
| `lean/YangBounds/SlopeSixteenCharTwoWzeroR1.lean` | 58 | 6 | 64 | 44 / 64 |
| `lean/YangBounds/SlopeSixteenCharTwoYline.lean` | 16 | 5 | 21 | 23 / 35 |
| `lean/YangBounds/SlopeTwentyOne.lean` | 41 | 6 | 47 | 150 / 159 |
| `lean/YangBounds/YangN3.lean` | 5 | 0 | 5 | 2 / 2 |
| `lean/YangBounds/YangN3Teil1.lean` | 14 | 3 | 17 | 2 / 3 |
| `lean/YangBounds/YangN3Teil2.lean` | 48 | 4 | 52 | 19 / 25 |
| `lean/YangBounds/YangN3Teil3.lean` | 63 | 8 | 71 | 54 / 74 |
| `lean/YangBounds/YangPlusOneAnyChar.lean` | 4 | 1 | 5 | 10 / 12 |
| **Summe** | **1251** | **392** | **1643** | |

Nicht erreicht (74): `lean/YangBounds/Bruecke444.lean`, `lean/YangBounds/Endsatz444.lean`, `lean/YangBounds/Gleich444.lean`, `lean/YangBounds/K327CaseE2SatzR.lean`, `lean/YangBounds/K327CaseE2Shape.lean`, `lean/YangBounds/K327CaseE3SatzR.lean`, `lean/YangBounds/K327CaseE3Shape.lean`, `lean/YangBounds/K327Closing.lean`, `lean/YangBounds/K327Koszul.lean`, `lean/YangBounds/K327SatzGM.lean`, `lean/YangBounds/KernsatzAlgebra.lean`, `lean/YangBounds/KernsatzB.lean`, `lean/YangBounds/KernsatzEnd.lean`, `lean/YangBounds/KernsatzF.lean`, `lean/YangBounds/KernsatzNet.lean`, `lean/YangBounds/Lemma13Prime.lean`, `lean/YangBounds/LemmaK444.lean`, `lean/YangBounds/LemmaP444.lean`, `lean/YangBounds/LemmaZ444.lean`, `lean/YangBounds/PappusAsymptotic.lean`, `lean/YangBounds/PappusBinary18.lean`, `lean/YangBounds/PappusData13.lean`, `lean/YangBounds/PappusData14.lean`, `lean/YangBounds/PappusData15.lean`, `lean/YangBounds/PappusData16.lean`, `lean/YangBounds/PappusData17.lean`, `lean/YangBounds/PappusData18.lean`, `lean/YangBounds/PappusData25Poly.lean`, `lean/YangBounds/PappusData25Q.lean`, `lean/YangBounds/PappusData25Three.lean`, `lean/YangBounds/PappusFloor.lean`, `lean/YangBounds/PappusFloor13.lean`, `lean/YangBounds/PappusFloor16.lean`, `lean/YangBounds/PappusFour.lean`, `lean/YangBounds/PappusHopcroftKerr.lean`, `lean/YangBounds/PappusLift25.lean`, `lean/YangBounds/PappusParameter.lean`, `lean/YangBounds/PappusRank13.lean`, `lean/YangBounds/PappusRank14.lean`, `lean/YangBounds/PappusThree.lean`, `lean/YangBounds/PappusThreeLarge.lean`, `lean/YangBounds/PappusThreeSmall.lean`, `lean/YangBounds/SatzA444.lean`, `lean/YangBounds/SatzB444.lean`, `lean/YangBounds/SatzB444Final.lean`, `lean/YangBounds/SatzB444Poly.lean`, `lean/YangBounds/SatzC444Generisch.lean`, `lean/YangBounds/SatzC444Kern.lean`, `lean/YangBounds/SatzE444.lean`, `lean/YangBounds/SatzE444Buendel.lean`, `lean/YangBounds/SatzF444.lean`, `lean/YangBounds/Slope165.lean`, `lean/YangBounds/Slope558.lean`, `lean/YangBounds/Slope626.lean`, `lean/YangBounds/SlopeBrentImage.lean`, `lean/YangBounds/SlopeBrentLift.lean`, `lean/YangBounds/SlopeConstantInputs.lean`, `lean/YangBounds/SlopeKappa.lean`, `lean/YangBounds/SlopePairSpace.lean`, `lean/YangBounds/SlopePairSpacePlus.lean`, `lean/YangBounds/SlopePureLift.lean`, `lean/YangBounds/SlopePureReturn.lean`, `lean/YangBounds/SlopeQuadraticReturn.lean`, `lean/YangBounds/SlopeQuotientKappa.lean`, `lean/YangBounds/SlopeSixtyThree.lean`, `lean/YangBounds/SlopeSixtyThreeCharTwo.lean`, `lean/YangBounds/SlopeSixtyThreeFinal.lean`, `lean/YangBounds/Statements.lean`, `lean/YangBounds/Transponiert444.lean`, `lean/YangBounds/Upper3x2x6.lean`, `lean/YangBounds/Upper3x2x9.lean`, `lean/YangBounds/Upper4x2x4.lean`, `lean/YangBounds/YangN4Haupt.lean`, `lean/YangBounds/YangN4Lemma13.lean`

### 2. `MatMulRank.ranks_13_to_15`

| Datei | benutzt | nicht benutzt | Deklarationen | Hilfskonstanten benutzt / alle |
|---|---:|---:|---:|---:|
| `lean/MatMulRank/Definitions.lean` | 7 | 0 | 7 | 0 / 13 |
| `lean/MatMulRank/Solution.lean` | 4 | 2 | 6 | 0 / 0 |
| `lean/MatMulRank/SolutionFamily.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/MatMulRank/SolutionFamily3.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/MatMulRank/SolutionPappus.lean` | 1 | 10 | 11 | 0 / 2 |
| `lean/MatMulRank/YangPlusOneBundle.lean` | 1 | 0 | 1 | 10 / 10 |
| `lean/YangBounds/Basic.lean` | 14 | 2 | 16 | 4 / 18 |
| `lean/YangBounds/CeilBound.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/YangBounds/Fam3Endsatz.lean` | 2 | 0 | 2 | 2 / 2 |
| `lean/YangBounds/Fam3Frame.lean` | 1 | 0 | 1 | 2 / 2 |
| `lean/YangBounds/Fam3J30.lean` | 3 | 0 | 3 | 1 / 1 |
| `lean/YangBounds/Fam3K1.lean` | 2 | 0 | 2 | 0 / 0 |
| `lean/YangBounds/Fam3K2.lean` | 1 | 0 | 1 | 8 / 8 |
| `lean/YangBounds/Fam3K3.lean` | 10 | 0 | 10 | 9 / 10 |
| `lean/YangBounds/Fam3Kern.lean` | 1 | 0 | 1 | 4 / 4 |
| `lean/YangBounds/Fam3Kpp.lean` | 1 | 0 | 1 | 2 / 2 |
| `lean/YangBounds/Fam3Restfall.lean` | 1 | 0 | 1 | 13 / 13 |
| `lean/YangBounds/Fam3SatzK.lean` | 1 | 0 | 1 | 1 / 1 |
| `lean/YangBounds/Fam3Spaces.lean` | 1 | 0 | 1 | 7 / 7 |
| `lean/YangBounds/FamBasics.lean` | 16 | 0 | 16 | 10 / 10 |
| `lean/YangBounds/FamBrent.lean` | 3 | 0 | 3 | 2 / 2 |
| `lean/YangBounds/FamDefs.lean` | 7 | 0 | 7 | 6 / 7 |
| `lean/YangBounds/FamDelta.lean` | 1 | 0 | 1 | 3 / 3 |
| `lean/YangBounds/FamEndsatz.lean` | 2 | 0 | 2 | 2 / 2 |
| `lean/YangBounds/FamFrame.lean` | 2 | 0 | 2 | 2 / 2 |
| `lean/YangBounds/FamG4.lean` | 2 | 0 | 2 | 0 / 0 |
| `lean/YangBounds/FamGM.lean` | 11 | 0 | 11 | 4 / 4 |
| `lean/YangBounds/FamKern.lean` | 1 | 0 | 1 | 1 / 1 |
| `lean/YangBounds/FamLocal.lean` | 1 | 0 | 1 | 4 / 4 |
| `lean/YangBounds/FamOperators.lean` | 1 | 0 | 1 | 5 / 5 |
| `lean/YangBounds/FamRestfall.lean` | 2 | 0 | 2 | 9 / 9 |
| `lean/YangBounds/FamSatzG.lean` | 1 | 0 | 1 | 18 / 18 |
| `lean/YangBounds/FamV0.lean` | 13 | 0 | 13 | 6 / 6 |
| `lean/YangBounds/K327APoints.lean` | 8 | 0 | 8 | 1 / 3 |
| `lean/YangBounds/K327Basics.lean` | 3 | 3 | 6 | 1 / 3 |
| `lean/YangBounds/K327Brent.lean` | 2 | 3 | 5 | 0 / 1 |
| `lean/YangBounds/K327Decomp.lean` | 10 | 3 | 13 | 2 / 4 |
| `lean/YangBounds/K327Defs.lean` | 29 | 7 | 36 | 16 / 26 |
| `lean/YangBounds/K327Fibers.lean` | 17 | 0 | 17 | 1 / 4 |
| `lean/YangBounds/K327Frame.lean` | 1 | 2 | 3 | 0 / 1 |
| `lean/YangBounds/K327LemmaA.lean` | 1 | 0 | 1 | 5 / 5 |
| `lean/YangBounds/K327Local.lean` | 4 | 1 | 5 | 0 / 3 |
| `lean/YangBounds/K327Operators.lean` | 7 | 1 | 8 | 9 / 14 |
| `lean/YangBounds/K327PairForms.lean` | 12 | 0 | 12 | 0 / 0 |
| `lean/YangBounds/K327Restfall.lean` | 1 | 1 | 2 | 2 / 8 |
| `lean/YangBounds/K327SatzG.lean` | 7 | 1 | 8 | 8 / 30 |
| `lean/YangBounds/K327Scale.lean` | 7 | 0 | 7 | 3 / 7 |
| `lean/YangBounds/K327Spaces.lean` | 0 | 15 | 15 | 1 / 10 |
| `lean/YangBounds/K327VectorW.lean` | 5 | 1 | 6 | 7 / 9 |
| `lean/YangBounds/PappusCheck.lean` | 24 | 1 | 25 | 8 / 30 |
| `lean/YangBounds/PappusData13.lean` | 8 | 0 | 8 | 7 / 8 |
| `lean/YangBounds/PappusData14.lean` | 4 | 0 | 4 | 7 / 7 |
| `lean/YangBounds/PappusData15.lean` | 2 | 0 | 2 | 6 / 6 |
| `lean/YangBounds/PappusData16.lean` | 2 | 0 | 2 | 6 / 6 |
| `lean/YangBounds/PappusDyadic.lean` | 8 | 0 | 8 | 3 / 3 |
| `lean/YangBounds/PappusParameter.lean` | 5 | 5 | 10 | 1 / 5 |
| `lean/YangBounds/PappusPolynomial.lean` | 16 | 0 | 16 | 11 / 27 |
| `lean/YangBounds/PappusRank.lean` | 4 | 6 | 10 | 2 / 2 |
| `lean/YangBounds/PappusRank13.lean` | 5 | 0 | 5 | 4 / 4 |
| `lean/YangBounds/PappusRank14.lean` | 4 | 0 | 4 | 3 / 3 |
| `lean/YangBounds/R328D.lean` | 6 | 6 | 12 | 3 / 5 |
| `lean/YangBounds/R328Defs.lean` | 9 | 1 | 10 | 8 / 8 |
| `lean/YangBounds/R328Fasern.lean` | 7 | 3 | 10 | 2 / 17 |
| `lean/YangBounds/S4BedingterAusschluss.lean` | 22 | 20 | 42 | 11 / 20 |
| `lean/YangBounds/S8KppAnwendung.lean` | 7 | 1 | 8 | 3 / 4 |
| `lean/YangBounds/S8KppDimBound.lean` | 12 | 1 | 13 | 8 / 8 |
| `lean/YangBounds/SlopeBrentFixed.lean` | 42 | 4 | 46 | 14 / 21 |
| `lean/YangBounds/SlopeBrentMoving.lean` | 22 | 28 | 50 | 6 / 31 |
| `lean/YangBounds/SlopeDimensions.lean` | 11 | 3 | 14 | 7 / 21 |
| `lean/YangBounds/SlopeErrorSpace.lean` | 8 | 16 | 24 | 4 / 19 |
| `lean/YangBounds/SlopeFiberK52.lean` | 14 | 20 | 34 | 5 / 34 |
| `lean/YangBounds/SlopeFifteen.lean` | 79 | 15 | 94 | 403 / 430 |
| `lean/YangBounds/SlopeFrame.lean` | 24 | 1 | 25 | 3 / 27 |
| `lean/YangBounds/SlopeGrowth.lean` | 8 | 4 | 12 | 7 / 14 |
| `lean/YangBounds/SlopeGrowthTwo.lean` | 16 | 4 | 20 | 19 / 27 |
| `lean/YangBounds/SlopeHasse.lean` | 51 | 11 | 62 | 11 / 33 |
| `lean/YangBounds/SlopeMovingRelations1.lean` | 1 | 43 | 44 | 1 / 27 |
| `lean/YangBounds/SlopeOmega.lean` | 16 | 14 | 30 | 9 / 25 |
| `lean/YangBounds/SlopePolynomial.lean` | 9 | 7 | 16 | 4 / 21 |
| `lean/YangBounds/SlopeQuadratic.lean` | 70 | 6 | 76 | 27 / 43 |
| `lean/YangBounds/SlopeQuadraticBound.lean` | 2 | 1 | 3 | 2 / 6 |
| `lean/YangBounds/SlopeRestProfiles.lean` | 38 | 10 | 48 | 478 / 489 |
| `lean/YangBounds/SlopeSixteen.lean` | 145 | 29 | 174 | 129 / 238 |
| `lean/YangBounds/SlopeSixteenCharTwo.lean` | 39 | 30 | 69 | 87 / 133 |
| `lean/YangBounds/SlopeSixteenCharTwoClose.lean` | 49 | 9 | 58 | 67 / 87 |
| `lean/YangBounds/SlopeSixteenCharTwoWzero.lean` | 15 | 5 | 20 | 13 / 19 |
| `lean/YangBounds/SlopeSixteenCharTwoWzeroR1.lean` | 58 | 6 | 64 | 44 / 64 |
| `lean/YangBounds/SlopeSixteenCharTwoYline.lean` | 16 | 5 | 21 | 23 / 35 |
| `lean/YangBounds/SlopeTwentyOne.lean` | 41 | 6 | 47 | 150 / 159 |
| `lean/YangBounds/YangN3.lean` | 5 | 0 | 5 | 2 / 2 |
| `lean/YangBounds/YangN3Teil1.lean` | 14 | 3 | 17 | 2 / 3 |
| `lean/YangBounds/YangN3Teil2.lean` | 48 | 4 | 52 | 19 / 25 |
| `lean/YangBounds/YangN3Teil3.lean` | 63 | 8 | 71 | 54 / 74 |
| `lean/YangBounds/YangPlusOneAnyChar.lean` | 4 | 1 | 5 | 10 / 12 |
| **Summe** | **1284** | **389** | **1673** | |

Nicht erreicht (68): `lean/YangBounds/Bruecke444.lean`, `lean/YangBounds/Endsatz444.lean`, `lean/YangBounds/Gleich444.lean`, `lean/YangBounds/K327CaseE2SatzR.lean`, `lean/YangBounds/K327CaseE2Shape.lean`, `lean/YangBounds/K327CaseE3SatzR.lean`, `lean/YangBounds/K327CaseE3Shape.lean`, `lean/YangBounds/K327Closing.lean`, `lean/YangBounds/K327Koszul.lean`, `lean/YangBounds/K327SatzGM.lean`, `lean/YangBounds/KernsatzAlgebra.lean`, `lean/YangBounds/KernsatzB.lean`, `lean/YangBounds/KernsatzEnd.lean`, `lean/YangBounds/KernsatzF.lean`, `lean/YangBounds/KernsatzNet.lean`, `lean/YangBounds/Lemma13Prime.lean`, `lean/YangBounds/LemmaK444.lean`, `lean/YangBounds/LemmaP444.lean`, `lean/YangBounds/LemmaZ444.lean`, `lean/YangBounds/PappusAsymptotic.lean`, `lean/YangBounds/PappusBinary16.lean`, `lean/YangBounds/PappusBinary18.lean`, `lean/YangBounds/PappusData17.lean`, `lean/YangBounds/PappusData18.lean`, `lean/YangBounds/PappusData25Poly.lean`, `lean/YangBounds/PappusData25Q.lean`, `lean/YangBounds/PappusData25Three.lean`, `lean/YangBounds/PappusFloor.lean`, `lean/YangBounds/PappusFloor13.lean`, `lean/YangBounds/PappusFloor16.lean`, `lean/YangBounds/PappusFour.lean`, `lean/YangBounds/PappusHopcroftKerr.lean`, `lean/YangBounds/PappusLift25.lean`, `lean/YangBounds/PappusThree.lean`, `lean/YangBounds/PappusThreeLarge.lean`, `lean/YangBounds/PappusThreeSmall.lean`, `lean/YangBounds/SatzA444.lean`, `lean/YangBounds/SatzB444.lean`, `lean/YangBounds/SatzB444Final.lean`, `lean/YangBounds/SatzB444Poly.lean`, `lean/YangBounds/SatzC444Generisch.lean`, `lean/YangBounds/SatzC444Kern.lean`, `lean/YangBounds/SatzE444.lean`, `lean/YangBounds/SatzE444Buendel.lean`, `lean/YangBounds/SatzF444.lean`, `lean/YangBounds/Slope165.lean`, `lean/YangBounds/Slope558.lean`, `lean/YangBounds/Slope626.lean`, `lean/YangBounds/SlopeBrentImage.lean`, `lean/YangBounds/SlopeBrentLift.lean`, `lean/YangBounds/SlopeConstantInputs.lean`, `lean/YangBounds/SlopeKappa.lean`, `lean/YangBounds/SlopePairSpace.lean`, `lean/YangBounds/SlopePairSpacePlus.lean`, `lean/YangBounds/SlopePureLift.lean`, `lean/YangBounds/SlopePureReturn.lean`, `lean/YangBounds/SlopeQuadraticReturn.lean`, `lean/YangBounds/SlopeQuotientKappa.lean`, `lean/YangBounds/SlopeSixtyThree.lean`, `lean/YangBounds/SlopeSixtyThreeCharTwo.lean`, `lean/YangBounds/SlopeSixtyThreeFinal.lean`, `lean/YangBounds/Statements.lean`, `lean/YangBounds/Transponiert444.lean`, `lean/YangBounds/Upper3x2x6.lean`, `lean/YangBounds/Upper3x2x9.lean`, `lean/YangBounds/Upper4x2x4.lean`, `lean/YangBounds/YangN4Haupt.lean`, `lean/YangBounds/YangN4Lemma13.lean`

### 3. `MatMulRank.upper_floor16`

| Datei | benutzt | nicht benutzt | Deklarationen | Hilfskonstanten benutzt / alle |
|---|---:|---:|---:|---:|
| `lean/MatMulRank/Definitions.lean` | 7 | 0 | 7 | 0 / 13 |
| `lean/MatMulRank/Solution.lean` | 4 | 2 | 6 | 0 / 0 |
| `lean/MatMulRank/SolutionFamily.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/MatMulRank/SolutionFamily3.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/MatMulRank/SolutionPappus.lean` | 1 | 10 | 11 | 0 / 2 |
| `lean/MatMulRank/YangPlusOneBundle.lean` | 1 | 0 | 1 | 10 / 10 |
| `lean/YangBounds/Basic.lean` | 14 | 2 | 16 | 4 / 18 |
| `lean/YangBounds/CeilBound.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/YangBounds/Fam3Endsatz.lean` | 2 | 0 | 2 | 2 / 2 |
| `lean/YangBounds/Fam3Frame.lean` | 1 | 0 | 1 | 2 / 2 |
| `lean/YangBounds/Fam3J30.lean` | 3 | 0 | 3 | 1 / 1 |
| `lean/YangBounds/Fam3K1.lean` | 2 | 0 | 2 | 0 / 0 |
| `lean/YangBounds/Fam3K2.lean` | 1 | 0 | 1 | 8 / 8 |
| `lean/YangBounds/Fam3K3.lean` | 10 | 0 | 10 | 9 / 10 |
| `lean/YangBounds/Fam3Kern.lean` | 1 | 0 | 1 | 4 / 4 |
| `lean/YangBounds/Fam3Kpp.lean` | 1 | 0 | 1 | 2 / 2 |
| `lean/YangBounds/Fam3Restfall.lean` | 1 | 0 | 1 | 13 / 13 |
| `lean/YangBounds/Fam3SatzK.lean` | 1 | 0 | 1 | 1 / 1 |
| `lean/YangBounds/Fam3Spaces.lean` | 1 | 0 | 1 | 7 / 7 |
| `lean/YangBounds/FamBasics.lean` | 16 | 0 | 16 | 10 / 10 |
| `lean/YangBounds/FamBrent.lean` | 3 | 0 | 3 | 2 / 2 |
| `lean/YangBounds/FamDefs.lean` | 7 | 0 | 7 | 6 / 7 |
| `lean/YangBounds/FamDelta.lean` | 1 | 0 | 1 | 3 / 3 |
| `lean/YangBounds/FamEndsatz.lean` | 2 | 0 | 2 | 2 / 2 |
| `lean/YangBounds/FamFrame.lean` | 2 | 0 | 2 | 2 / 2 |
| `lean/YangBounds/FamG4.lean` | 2 | 0 | 2 | 0 / 0 |
| `lean/YangBounds/FamGM.lean` | 11 | 0 | 11 | 4 / 4 |
| `lean/YangBounds/FamKern.lean` | 1 | 0 | 1 | 1 / 1 |
| `lean/YangBounds/FamLocal.lean` | 1 | 0 | 1 | 4 / 4 |
| `lean/YangBounds/FamOperators.lean` | 1 | 0 | 1 | 5 / 5 |
| `lean/YangBounds/FamRestfall.lean` | 2 | 0 | 2 | 9 / 9 |
| `lean/YangBounds/FamSatzG.lean` | 1 | 0 | 1 | 18 / 18 |
| `lean/YangBounds/FamV0.lean` | 13 | 0 | 13 | 6 / 6 |
| `lean/YangBounds/K327APoints.lean` | 8 | 0 | 8 | 1 / 3 |
| `lean/YangBounds/K327Basics.lean` | 3 | 3 | 6 | 1 / 3 |
| `lean/YangBounds/K327Brent.lean` | 2 | 3 | 5 | 0 / 1 |
| `lean/YangBounds/K327Decomp.lean` | 10 | 3 | 13 | 2 / 4 |
| `lean/YangBounds/K327Defs.lean` | 29 | 7 | 36 | 16 / 26 |
| `lean/YangBounds/K327Fibers.lean` | 17 | 0 | 17 | 1 / 4 |
| `lean/YangBounds/K327Frame.lean` | 1 | 2 | 3 | 0 / 1 |
| `lean/YangBounds/K327LemmaA.lean` | 1 | 0 | 1 | 5 / 5 |
| `lean/YangBounds/K327Local.lean` | 4 | 1 | 5 | 0 / 3 |
| `lean/YangBounds/K327Operators.lean` | 7 | 1 | 8 | 9 / 14 |
| `lean/YangBounds/K327PairForms.lean` | 12 | 0 | 12 | 0 / 0 |
| `lean/YangBounds/K327Restfall.lean` | 1 | 1 | 2 | 2 / 8 |
| `lean/YangBounds/K327SatzG.lean` | 7 | 1 | 8 | 8 / 30 |
| `lean/YangBounds/K327Scale.lean` | 7 | 0 | 7 | 3 / 7 |
| `lean/YangBounds/K327Spaces.lean` | 0 | 15 | 15 | 1 / 10 |
| `lean/YangBounds/K327VectorW.lean` | 5 | 1 | 6 | 7 / 9 |
| `lean/YangBounds/PappusBinary16.lean` | 5 | 0 | 5 | 8 / 8 |
| `lean/YangBounds/PappusBinary18.lean` | 3 | 0 | 3 | 8 / 8 |
| `lean/YangBounds/PappusCheck.lean` | 24 | 1 | 25 | 8 / 30 |
| `lean/YangBounds/PappusData13.lean` | 8 | 0 | 8 | 7 / 8 |
| `lean/YangBounds/PappusData14.lean` | 4 | 0 | 4 | 7 / 7 |
| `lean/YangBounds/PappusData15.lean` | 2 | 0 | 2 | 6 / 6 |
| `lean/YangBounds/PappusData16.lean` | 2 | 0 | 2 | 6 / 6 |
| `lean/YangBounds/PappusData17.lean` | 2 | 0 | 2 | 6 / 6 |
| `lean/YangBounds/PappusData18.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/YangBounds/PappusDyadic.lean` | 8 | 0 | 8 | 3 / 3 |
| `lean/YangBounds/PappusFloor13.lean` | 1 | 0 | 1 | 5 / 5 |
| `lean/YangBounds/PappusFloor16.lean` | 2 | 1 | 3 | 6 / 6 |
| `lean/YangBounds/PappusHopcroftKerr.lean` | 11 | 0 | 11 | 8 / 8 |
| `lean/YangBounds/PappusParameter.lean` | 7 | 3 | 10 | 3 / 5 |
| `lean/YangBounds/PappusPolynomial.lean` | 16 | 0 | 16 | 11 / 27 |
| `lean/YangBounds/PappusRank.lean` | 4 | 6 | 10 | 2 / 2 |
| `lean/YangBounds/PappusRank13.lean` | 5 | 0 | 5 | 4 / 4 |
| `lean/YangBounds/PappusRank14.lean` | 4 | 0 | 4 | 3 / 3 |
| `lean/YangBounds/R328D.lean` | 6 | 6 | 12 | 3 / 5 |
| `lean/YangBounds/R328Defs.lean` | 9 | 1 | 10 | 8 / 8 |
| `lean/YangBounds/R328Fasern.lean` | 7 | 3 | 10 | 2 / 17 |
| `lean/YangBounds/S4BedingterAusschluss.lean` | 22 | 20 | 42 | 11 / 20 |
| `lean/YangBounds/S8KppAnwendung.lean` | 7 | 1 | 8 | 3 / 4 |
| `lean/YangBounds/S8KppDimBound.lean` | 12 | 1 | 13 | 8 / 8 |
| `lean/YangBounds/SlopeBrentFixed.lean` | 42 | 4 | 46 | 14 / 21 |
| `lean/YangBounds/SlopeBrentMoving.lean` | 22 | 28 | 50 | 6 / 31 |
| `lean/YangBounds/SlopeDimensions.lean` | 11 | 3 | 14 | 7 / 21 |
| `lean/YangBounds/SlopeErrorSpace.lean` | 8 | 16 | 24 | 4 / 19 |
| `lean/YangBounds/SlopeFiberK52.lean` | 14 | 20 | 34 | 5 / 34 |
| `lean/YangBounds/SlopeFifteen.lean` | 79 | 15 | 94 | 403 / 430 |
| `lean/YangBounds/SlopeFrame.lean` | 24 | 1 | 25 | 3 / 27 |
| `lean/YangBounds/SlopeGrowth.lean` | 8 | 4 | 12 | 7 / 14 |
| `lean/YangBounds/SlopeGrowthTwo.lean` | 16 | 4 | 20 | 19 / 27 |
| `lean/YangBounds/SlopeHasse.lean` | 51 | 11 | 62 | 11 / 33 |
| `lean/YangBounds/SlopeMovingRelations1.lean` | 1 | 43 | 44 | 1 / 27 |
| `lean/YangBounds/SlopeOmega.lean` | 16 | 14 | 30 | 9 / 25 |
| `lean/YangBounds/SlopePolynomial.lean` | 9 | 7 | 16 | 4 / 21 |
| `lean/YangBounds/SlopeQuadratic.lean` | 70 | 6 | 76 | 27 / 43 |
| `lean/YangBounds/SlopeQuadraticBound.lean` | 2 | 1 | 3 | 2 / 6 |
| `lean/YangBounds/SlopeRestProfiles.lean` | 38 | 10 | 48 | 478 / 489 |
| `lean/YangBounds/SlopeSixteen.lean` | 145 | 29 | 174 | 129 / 238 |
| `lean/YangBounds/SlopeSixteenCharTwo.lean` | 39 | 30 | 69 | 87 / 133 |
| `lean/YangBounds/SlopeSixteenCharTwoClose.lean` | 49 | 9 | 58 | 67 / 87 |
| `lean/YangBounds/SlopeSixteenCharTwoWzero.lean` | 15 | 5 | 20 | 13 / 19 |
| `lean/YangBounds/SlopeSixteenCharTwoWzeroR1.lean` | 58 | 6 | 64 | 44 / 64 |
| `lean/YangBounds/SlopeSixteenCharTwoYline.lean` | 16 | 5 | 21 | 23 / 35 |
| `lean/YangBounds/SlopeTwentyOne.lean` | 41 | 6 | 47 | 150 / 159 |
| `lean/YangBounds/Upper3x2x9.lean` | 3 | 8 | 11 | 4 / 6 |
| `lean/YangBounds/YangN3.lean` | 5 | 0 | 5 | 2 / 2 |
| `lean/YangBounds/YangN3Teil1.lean` | 14 | 3 | 17 | 2 / 3 |
| `lean/YangBounds/YangN3Teil2.lean` | 48 | 4 | 52 | 19 / 25 |
| `lean/YangBounds/YangN3Teil3.lean` | 63 | 8 | 71 | 54 / 74 |
| `lean/YangBounds/YangPlusOneAnyChar.lean` | 4 | 1 | 5 | 10 / 12 |
| **Summe** | **1314** | **396** | **1710** | |

Nicht erreicht (60): `lean/YangBounds/Bruecke444.lean`, `lean/YangBounds/Endsatz444.lean`, `lean/YangBounds/Gleich444.lean`, `lean/YangBounds/K327CaseE2SatzR.lean`, `lean/YangBounds/K327CaseE2Shape.lean`, `lean/YangBounds/K327CaseE3SatzR.lean`, `lean/YangBounds/K327CaseE3Shape.lean`, `lean/YangBounds/K327Closing.lean`, `lean/YangBounds/K327Koszul.lean`, `lean/YangBounds/K327SatzGM.lean`, `lean/YangBounds/KernsatzAlgebra.lean`, `lean/YangBounds/KernsatzB.lean`, `lean/YangBounds/KernsatzEnd.lean`, `lean/YangBounds/KernsatzF.lean`, `lean/YangBounds/KernsatzNet.lean`, `lean/YangBounds/Lemma13Prime.lean`, `lean/YangBounds/LemmaK444.lean`, `lean/YangBounds/LemmaP444.lean`, `lean/YangBounds/LemmaZ444.lean`, `lean/YangBounds/PappusAsymptotic.lean`, `lean/YangBounds/PappusData25Poly.lean`, `lean/YangBounds/PappusData25Q.lean`, `lean/YangBounds/PappusData25Three.lean`, `lean/YangBounds/PappusFloor.lean`, `lean/YangBounds/PappusFour.lean`, `lean/YangBounds/PappusLift25.lean`, `lean/YangBounds/PappusThree.lean`, `lean/YangBounds/PappusThreeLarge.lean`, `lean/YangBounds/PappusThreeSmall.lean`, `lean/YangBounds/SatzA444.lean`, `lean/YangBounds/SatzB444.lean`, `lean/YangBounds/SatzB444Final.lean`, `lean/YangBounds/SatzB444Poly.lean`, `lean/YangBounds/SatzC444Generisch.lean`, `lean/YangBounds/SatzC444Kern.lean`, `lean/YangBounds/SatzE444.lean`, `lean/YangBounds/SatzE444Buendel.lean`, `lean/YangBounds/SatzF444.lean`, `lean/YangBounds/Slope165.lean`, `lean/YangBounds/Slope558.lean`, `lean/YangBounds/Slope626.lean`, `lean/YangBounds/SlopeBrentImage.lean`, `lean/YangBounds/SlopeBrentLift.lean`, `lean/YangBounds/SlopeConstantInputs.lean`, `lean/YangBounds/SlopeKappa.lean`, `lean/YangBounds/SlopePairSpace.lean`, `lean/YangBounds/SlopePairSpacePlus.lean`, `lean/YangBounds/SlopePureLift.lean`, `lean/YangBounds/SlopePureReturn.lean`, `lean/YangBounds/SlopeQuadraticReturn.lean`, `lean/YangBounds/SlopeQuotientKappa.lean`, `lean/YangBounds/SlopeSixtyThree.lean`, `lean/YangBounds/SlopeSixtyThreeCharTwo.lean`, `lean/YangBounds/SlopeSixtyThreeFinal.lean`, `lean/YangBounds/Statements.lean`, `lean/YangBounds/Transponiert444.lean`, `lean/YangBounds/Upper3x2x6.lean`, `lean/YangBounds/Upper4x2x4.lean`, `lean/YangBounds/YangN4Haupt.lean`, `lean/YangBounds/YangN4Lemma13.lean`

### 4. `MatMulRank.upper_floor25`

| Datei | benutzt | nicht benutzt | Deklarationen | Hilfskonstanten benutzt / alle |
|---|---:|---:|---:|---:|
| `lean/MatMulRank/Definitions.lean` | 7 | 0 | 7 | 0 / 13 |
| `lean/MatMulRank/Solution.lean` | 4 | 2 | 6 | 0 / 0 |
| `lean/MatMulRank/SolutionFamily.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/MatMulRank/SolutionFamily3.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/MatMulRank/SolutionPappus.lean` | 1 | 10 | 11 | 0 / 2 |
| `lean/MatMulRank/YangPlusOneBundle.lean` | 1 | 0 | 1 | 10 / 10 |
| `lean/YangBounds/Basic.lean` | 14 | 2 | 16 | 4 / 18 |
| `lean/YangBounds/CeilBound.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/YangBounds/Fam3Endsatz.lean` | 2 | 0 | 2 | 2 / 2 |
| `lean/YangBounds/Fam3Frame.lean` | 1 | 0 | 1 | 2 / 2 |
| `lean/YangBounds/Fam3J30.lean` | 3 | 0 | 3 | 1 / 1 |
| `lean/YangBounds/Fam3K1.lean` | 2 | 0 | 2 | 0 / 0 |
| `lean/YangBounds/Fam3K2.lean` | 1 | 0 | 1 | 8 / 8 |
| `lean/YangBounds/Fam3K3.lean` | 10 | 0 | 10 | 9 / 10 |
| `lean/YangBounds/Fam3Kern.lean` | 1 | 0 | 1 | 4 / 4 |
| `lean/YangBounds/Fam3Kpp.lean` | 1 | 0 | 1 | 2 / 2 |
| `lean/YangBounds/Fam3Restfall.lean` | 1 | 0 | 1 | 13 / 13 |
| `lean/YangBounds/Fam3SatzK.lean` | 1 | 0 | 1 | 1 / 1 |
| `lean/YangBounds/Fam3Spaces.lean` | 1 | 0 | 1 | 7 / 7 |
| `lean/YangBounds/FamBasics.lean` | 16 | 0 | 16 | 10 / 10 |
| `lean/YangBounds/FamBrent.lean` | 3 | 0 | 3 | 2 / 2 |
| `lean/YangBounds/FamDefs.lean` | 7 | 0 | 7 | 6 / 7 |
| `lean/YangBounds/FamDelta.lean` | 1 | 0 | 1 | 3 / 3 |
| `lean/YangBounds/FamEndsatz.lean` | 2 | 0 | 2 | 2 / 2 |
| `lean/YangBounds/FamFrame.lean` | 2 | 0 | 2 | 2 / 2 |
| `lean/YangBounds/FamG4.lean` | 2 | 0 | 2 | 0 / 0 |
| `lean/YangBounds/FamGM.lean` | 11 | 0 | 11 | 4 / 4 |
| `lean/YangBounds/FamKern.lean` | 1 | 0 | 1 | 1 / 1 |
| `lean/YangBounds/FamLocal.lean` | 1 | 0 | 1 | 4 / 4 |
| `lean/YangBounds/FamOperators.lean` | 1 | 0 | 1 | 5 / 5 |
| `lean/YangBounds/FamRestfall.lean` | 2 | 0 | 2 | 9 / 9 |
| `lean/YangBounds/FamSatzG.lean` | 1 | 0 | 1 | 18 / 18 |
| `lean/YangBounds/FamV0.lean` | 13 | 0 | 13 | 6 / 6 |
| `lean/YangBounds/K327APoints.lean` | 8 | 0 | 8 | 1 / 3 |
| `lean/YangBounds/K327Basics.lean` | 3 | 3 | 6 | 1 / 3 |
| `lean/YangBounds/K327Brent.lean` | 2 | 3 | 5 | 0 / 1 |
| `lean/YangBounds/K327Decomp.lean` | 10 | 3 | 13 | 2 / 4 |
| `lean/YangBounds/K327Defs.lean` | 29 | 7 | 36 | 16 / 26 |
| `lean/YangBounds/K327Fibers.lean` | 17 | 0 | 17 | 1 / 4 |
| `lean/YangBounds/K327Frame.lean` | 1 | 2 | 3 | 0 / 1 |
| `lean/YangBounds/K327LemmaA.lean` | 1 | 0 | 1 | 5 / 5 |
| `lean/YangBounds/K327Local.lean` | 4 | 1 | 5 | 0 / 3 |
| `lean/YangBounds/K327Operators.lean` | 7 | 1 | 8 | 9 / 14 |
| `lean/YangBounds/K327PairForms.lean` | 12 | 0 | 12 | 0 / 0 |
| `lean/YangBounds/K327Restfall.lean` | 1 | 1 | 2 | 2 / 8 |
| `lean/YangBounds/K327SatzG.lean` | 7 | 1 | 8 | 8 / 30 |
| `lean/YangBounds/K327Scale.lean` | 7 | 0 | 7 | 3 / 7 |
| `lean/YangBounds/K327Spaces.lean` | 0 | 15 | 15 | 1 / 10 |
| `lean/YangBounds/K327VectorW.lean` | 5 | 1 | 6 | 7 / 9 |
| `lean/YangBounds/PappusAsymptotic.lean` | 1 | 8 | 9 | 10 / 12 |
| `lean/YangBounds/PappusCheck.lean` | 25 | 0 | 25 | 8 / 30 |
| `lean/YangBounds/PappusData13.lean` | 8 | 0 | 8 | 7 / 8 |
| `lean/YangBounds/PappusData14.lean` | 4 | 0 | 4 | 7 / 7 |
| `lean/YangBounds/PappusData15.lean` | 2 | 0 | 2 | 6 / 6 |
| `lean/YangBounds/PappusData16.lean` | 2 | 0 | 2 | 6 / 6 |
| `lean/YangBounds/PappusData25Poly.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/YangBounds/PappusData25Q.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/YangBounds/PappusData25Three.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/YangBounds/PappusDyadic.lean` | 8 | 0 | 8 | 3 / 3 |
| `lean/YangBounds/PappusHopcroftKerr.lean` | 11 | 0 | 11 | 8 / 8 |
| `lean/YangBounds/PappusLift25.lean` | 9 | 1 | 10 | 18 / 20 |
| `lean/YangBounds/PappusParameter.lean` | 5 | 5 | 10 | 1 / 5 |
| `lean/YangBounds/PappusPolynomial.lean` | 16 | 0 | 16 | 11 / 27 |
| `lean/YangBounds/PappusRank.lean` | 4 | 6 | 10 | 2 / 2 |
| `lean/YangBounds/PappusRank13.lean` | 5 | 0 | 5 | 4 / 4 |
| `lean/YangBounds/PappusRank14.lean` | 4 | 0 | 4 | 3 / 3 |
| `lean/YangBounds/PappusThree.lean` | 2 | 4 | 6 | 0 / 2 |
| `lean/YangBounds/R328D.lean` | 6 | 6 | 12 | 3 / 5 |
| `lean/YangBounds/R328Defs.lean` | 9 | 1 | 10 | 8 / 8 |
| `lean/YangBounds/R328Fasern.lean` | 7 | 3 | 10 | 2 / 17 |
| `lean/YangBounds/S4BedingterAusschluss.lean` | 22 | 20 | 42 | 11 / 20 |
| `lean/YangBounds/S8KppAnwendung.lean` | 7 | 1 | 8 | 3 / 4 |
| `lean/YangBounds/S8KppDimBound.lean` | 12 | 1 | 13 | 8 / 8 |
| `lean/YangBounds/SlopeBrentFixed.lean` | 42 | 4 | 46 | 14 / 21 |
| `lean/YangBounds/SlopeBrentMoving.lean` | 22 | 28 | 50 | 6 / 31 |
| `lean/YangBounds/SlopeDimensions.lean` | 11 | 3 | 14 | 7 / 21 |
| `lean/YangBounds/SlopeErrorSpace.lean` | 8 | 16 | 24 | 4 / 19 |
| `lean/YangBounds/SlopeFiberK52.lean` | 14 | 20 | 34 | 5 / 34 |
| `lean/YangBounds/SlopeFifteen.lean` | 79 | 15 | 94 | 403 / 430 |
| `lean/YangBounds/SlopeFrame.lean` | 24 | 1 | 25 | 3 / 27 |
| `lean/YangBounds/SlopeGrowth.lean` | 8 | 4 | 12 | 7 / 14 |
| `lean/YangBounds/SlopeGrowthTwo.lean` | 16 | 4 | 20 | 19 / 27 |
| `lean/YangBounds/SlopeHasse.lean` | 51 | 11 | 62 | 11 / 33 |
| `lean/YangBounds/SlopeMovingRelations1.lean` | 1 | 43 | 44 | 1 / 27 |
| `lean/YangBounds/SlopeOmega.lean` | 16 | 14 | 30 | 9 / 25 |
| `lean/YangBounds/SlopePolynomial.lean` | 9 | 7 | 16 | 4 / 21 |
| `lean/YangBounds/SlopeQuadratic.lean` | 70 | 6 | 76 | 27 / 43 |
| `lean/YangBounds/SlopeQuadraticBound.lean` | 2 | 1 | 3 | 2 / 6 |
| `lean/YangBounds/SlopeRestProfiles.lean` | 38 | 10 | 48 | 478 / 489 |
| `lean/YangBounds/SlopeSixteen.lean` | 145 | 29 | 174 | 129 / 238 |
| `lean/YangBounds/SlopeSixteenCharTwo.lean` | 39 | 30 | 69 | 87 / 133 |
| `lean/YangBounds/SlopeSixteenCharTwoClose.lean` | 49 | 9 | 58 | 67 / 87 |
| `lean/YangBounds/SlopeSixteenCharTwoWzero.lean` | 15 | 5 | 20 | 13 / 19 |
| `lean/YangBounds/SlopeSixteenCharTwoWzeroR1.lean` | 58 | 6 | 64 | 44 / 64 |
| `lean/YangBounds/SlopeSixteenCharTwoYline.lean` | 16 | 5 | 21 | 23 / 35 |
| `lean/YangBounds/SlopeTwentyOne.lean` | 41 | 6 | 47 | 150 / 159 |
| `lean/YangBounds/Upper3x2x9.lean` | 3 | 8 | 11 | 4 / 6 |
| `lean/YangBounds/YangN3.lean` | 5 | 0 | 5 | 2 / 2 |
| `lean/YangBounds/YangN3Teil1.lean` | 14 | 3 | 17 | 2 / 3 |
| `lean/YangBounds/YangN3Teil2.lean` | 48 | 4 | 52 | 19 / 25 |
| `lean/YangBounds/YangN3Teil3.lean` | 63 | 8 | 71 | 54 / 74 |
| `lean/YangBounds/YangPlusOneAnyChar.lean` | 4 | 1 | 5 | 10 / 12 |
| **Summe** | **1314** | **409** | **1723** | |

Nicht erreicht (60): `lean/YangBounds/Bruecke444.lean`, `lean/YangBounds/Endsatz444.lean`, `lean/YangBounds/Gleich444.lean`, `lean/YangBounds/K327CaseE2SatzR.lean`, `lean/YangBounds/K327CaseE2Shape.lean`, `lean/YangBounds/K327CaseE3SatzR.lean`, `lean/YangBounds/K327CaseE3Shape.lean`, `lean/YangBounds/K327Closing.lean`, `lean/YangBounds/K327Koszul.lean`, `lean/YangBounds/K327SatzGM.lean`, `lean/YangBounds/KernsatzAlgebra.lean`, `lean/YangBounds/KernsatzB.lean`, `lean/YangBounds/KernsatzEnd.lean`, `lean/YangBounds/KernsatzF.lean`, `lean/YangBounds/KernsatzNet.lean`, `lean/YangBounds/Lemma13Prime.lean`, `lean/YangBounds/LemmaK444.lean`, `lean/YangBounds/LemmaP444.lean`, `lean/YangBounds/LemmaZ444.lean`, `lean/YangBounds/PappusBinary16.lean`, `lean/YangBounds/PappusBinary18.lean`, `lean/YangBounds/PappusData17.lean`, `lean/YangBounds/PappusData18.lean`, `lean/YangBounds/PappusFloor.lean`, `lean/YangBounds/PappusFloor13.lean`, `lean/YangBounds/PappusFloor16.lean`, `lean/YangBounds/PappusFour.lean`, `lean/YangBounds/PappusThreeLarge.lean`, `lean/YangBounds/PappusThreeSmall.lean`, `lean/YangBounds/SatzA444.lean`, `lean/YangBounds/SatzB444.lean`, `lean/YangBounds/SatzB444Final.lean`, `lean/YangBounds/SatzB444Poly.lean`, `lean/YangBounds/SatzC444Generisch.lean`, `lean/YangBounds/SatzC444Kern.lean`, `lean/YangBounds/SatzE444.lean`, `lean/YangBounds/SatzE444Buendel.lean`, `lean/YangBounds/SatzF444.lean`, `lean/YangBounds/Slope165.lean`, `lean/YangBounds/Slope558.lean`, `lean/YangBounds/Slope626.lean`, `lean/YangBounds/SlopeBrentImage.lean`, `lean/YangBounds/SlopeBrentLift.lean`, `lean/YangBounds/SlopeConstantInputs.lean`, `lean/YangBounds/SlopeKappa.lean`, `lean/YangBounds/SlopePairSpace.lean`, `lean/YangBounds/SlopePairSpacePlus.lean`, `lean/YangBounds/SlopePureLift.lean`, `lean/YangBounds/SlopePureReturn.lean`, `lean/YangBounds/SlopeQuadraticReturn.lean`, `lean/YangBounds/SlopeQuotientKappa.lean`, `lean/YangBounds/SlopeSixtyThree.lean`, `lean/YangBounds/SlopeSixtyThreeCharTwo.lean`, `lean/YangBounds/SlopeSixtyThreeFinal.lean`, `lean/YangBounds/Statements.lean`, `lean/YangBounds/Transponiert444.lean`, `lean/YangBounds/Upper3x2x6.lean`, `lean/YangBounds/Upper4x2x4.lean`, `lean/YangBounds/YangN4Haupt.lean`, `lean/YangBounds/YangN4Lemma13.lean`

### 5. `MatMulRank.lower_all`

| Datei | benutzt | nicht benutzt | Deklarationen | Hilfskonstanten benutzt / alle |
|---|---:|---:|---:|---:|
| `lean/MatMulRank/Definitions.lean` | 7 | 0 | 7 | 0 / 13 |
| `lean/MatMulRank/Solution.lean` | 4 | 2 | 6 | 0 / 0 |
| `lean/MatMulRank/SolutionPappus.lean` | 1 | 10 | 11 | 0 / 2 |
| `lean/YangBounds/Basic.lean` | 13 | 3 | 16 | 3 / 18 |
| `lean/YangBounds/Fam3J30.lean` | 1 | 2 | 3 | 0 / 1 |
| `lean/YangBounds/Fam3K1.lean` | 2 | 0 | 2 | 0 / 0 |
| `lean/YangBounds/Fam3K3.lean` | 6 | 4 | 10 | 5 / 10 |
| `lean/YangBounds/FamBasics.lean` | 2 | 14 | 16 | 1 / 10 |
| `lean/YangBounds/FamBrent.lean` | 3 | 0 | 3 | 2 / 2 |
| `lean/YangBounds/FamDefs.lean` | 7 | 0 | 7 | 6 / 7 |
| `lean/YangBounds/FamDelta.lean` | 1 | 0 | 1 | 2 / 3 |
| `lean/YangBounds/FamFrame.lean` | 1 | 1 | 2 | 0 / 2 |
| `lean/YangBounds/FamV0.lean` | 4 | 9 | 13 | 3 / 6 |
| `lean/YangBounds/K327APoints.lean` | 8 | 0 | 8 | 1 / 3 |
| `lean/YangBounds/K327Basics.lean` | 3 | 3 | 6 | 0 / 3 |
| `lean/YangBounds/K327Brent.lean` | 2 | 3 | 5 | 0 / 1 |
| `lean/YangBounds/K327Decomp.lean` | 10 | 3 | 13 | 2 / 4 |
| `lean/YangBounds/K327Defs.lean` | 23 | 13 | 36 | 16 / 26 |
| `lean/YangBounds/K327LemmaA.lean` | 1 | 0 | 1 | 5 / 5 |
| `lean/YangBounds/K327PairForms.lean` | 12 | 0 | 12 | 0 / 0 |
| `lean/YangBounds/K327SatzG.lean` | 2 | 6 | 8 | 0 / 30 |
| `lean/YangBounds/K327Scale.lean` | 7 | 0 | 7 | 3 / 7 |
| `lean/YangBounds/K327Spaces.lean` | 0 | 15 | 15 | 1 / 10 |
| `lean/YangBounds/R328D.lean` | 6 | 6 | 12 | 2 / 5 |
| `lean/YangBounds/R328Defs.lean` | 9 | 1 | 10 | 8 / 8 |
| `lean/YangBounds/R328Fasern.lean` | 2 | 8 | 10 | 1 / 17 |
| `lean/YangBounds/S4BedingterAusschluss.lean` | 17 | 25 | 42 | 5 / 20 |
| `lean/YangBounds/S8KppAnwendung.lean` | 7 | 1 | 8 | 2 / 4 |
| `lean/YangBounds/S8KppDimBound.lean` | 12 | 1 | 13 | 8 / 8 |
| `lean/YangBounds/Slope165.lean` | 4 | 1 | 5 | 3 / 5 |
| `lean/YangBounds/Slope558.lean` | 7 | 4 | 11 | 5 / 10 |
| `lean/YangBounds/Slope626.lean` | 1 | 8 | 9 | 1 / 9 |
| `lean/YangBounds/SlopeBrentFixed.lean` | 39 | 7 | 46 | 11 / 21 |
| `lean/YangBounds/SlopeBrentImage.lean` | 13 | 3 | 16 | 8 / 13 |
| `lean/YangBounds/SlopeBrentLift.lean` | 8 | 3 | 11 | 9 / 14 |
| `lean/YangBounds/SlopeBrentMoving.lean` | 18 | 32 | 50 | 3 / 31 |
| `lean/YangBounds/SlopeConstantInputs.lean` | 73 | 15 | 88 | 14 / 55 |
| `lean/YangBounds/SlopeDimensions.lean` | 11 | 3 | 14 | 7 / 21 |
| `lean/YangBounds/SlopeErrorSpace.lean` | 8 | 16 | 24 | 4 / 19 |
| `lean/YangBounds/SlopeFiberK52.lean` | 1 | 33 | 34 | 1 / 34 |
| `lean/YangBounds/SlopeFifteen.lean` | 6 | 88 | 94 | 4 / 430 |
| `lean/YangBounds/SlopeFrame.lean` | 24 | 1 | 25 | 5 / 27 |
| `lean/YangBounds/SlopeGrowth.lean` | 4 | 8 | 12 | 2 / 14 |
| `lean/YangBounds/SlopeHasse.lean` | 45 | 17 | 62 | 11 / 33 |
| `lean/YangBounds/SlopeKappa.lean` | 1 | 20 | 21 | 1 / 25 |
| `lean/YangBounds/SlopeMovingRelations1.lean` | 1 | 43 | 44 | 1 / 27 |
| `lean/YangBounds/SlopeOmega.lean` | 9 | 21 | 30 | 5 / 25 |
| `lean/YangBounds/SlopePairSpace.lean` | 26 | 33 | 59 | 17 / 42 |
| `lean/YangBounds/SlopePairSpacePlus.lean` | 1 | 13 | 14 | 0 / 13 |
| `lean/YangBounds/SlopePolynomial.lean` | 9 | 7 | 16 | 4 / 21 |
| `lean/YangBounds/SlopePureLift.lean` | 6 | 3 | 9 | 5 / 10 |
| `lean/YangBounds/SlopePureReturn.lean` | 6 | 3 | 9 | 4 / 10 |
| `lean/YangBounds/SlopeQuadratic.lean` | 59 | 17 | 76 | 19 / 43 |
| `lean/YangBounds/SlopeQuadraticBound.lean` | 1 | 2 | 3 | 1 / 6 |
| `lean/YangBounds/SlopeQuadraticReturn.lean` | 43 | 6 | 49 | 23 / 34 |
| `lean/YangBounds/SlopeQuotientKappa.lean` | 32 | 10 | 42 | 15 / 28 |
| `lean/YangBounds/SlopeRestProfiles.lean` | 8 | 40 | 48 | 2 / 489 |
| `lean/YangBounds/SlopeSixteen.lean` | 14 | 160 | 174 | 20 / 238 |
| `lean/YangBounds/SlopeSixteenCharTwo.lean` | 1 | 68 | 69 | 0 / 133 |
| `lean/YangBounds/SlopeSixteenCharTwoClose.lean` | 17 | 41 | 58 | 20 / 87 |
| `lean/YangBounds/SlopeSixtyThree.lean` | 1 | 17 | 18 | 0 / 9 |
| `lean/YangBounds/SlopeSixtyThreeCharTwo.lean` | 9 | 4 | 13 | 8 / 14 |
| `lean/YangBounds/SlopeSixtyThreeFinal.lean` | 12 | 9 | 21 | 11 / 19 |
| `lean/YangBounds/SlopeTwentyOne.lean` | 9 | 38 | 47 | 0 / 159 |
| `lean/YangBounds/YangN3.lean` | 2 | 3 | 5 | 0 / 2 |
| `lean/YangBounds/YangN3Teil1.lean` | 9 | 8 | 17 | 2 / 3 |
| `lean/YangBounds/YangN3Teil2.lean` | 46 | 6 | 52 | 14 / 25 |
| `lean/YangBounds/YangN3Teil3.lean` | 13 | 58 | 71 | 6 / 74 |
| **Summe** | **770** | **999** | **1769** | |

Nicht erreicht (94): `lean/MatMulRank/SolutionFamily.lean`, `lean/MatMulRank/SolutionFamily3.lean`, `lean/MatMulRank/YangPlusOneBundle.lean`, `lean/YangBounds/Bruecke444.lean`, `lean/YangBounds/CeilBound.lean`, `lean/YangBounds/Endsatz444.lean`, `lean/YangBounds/Fam3Endsatz.lean`, `lean/YangBounds/Fam3Frame.lean`, `lean/YangBounds/Fam3K2.lean`, `lean/YangBounds/Fam3Kern.lean`, `lean/YangBounds/Fam3Kpp.lean`, `lean/YangBounds/Fam3Restfall.lean`, `lean/YangBounds/Fam3SatzK.lean`, `lean/YangBounds/Fam3Spaces.lean`, `lean/YangBounds/FamEndsatz.lean`, `lean/YangBounds/FamG4.lean`, `lean/YangBounds/FamGM.lean`, `lean/YangBounds/FamKern.lean`, `lean/YangBounds/FamLocal.lean`, `lean/YangBounds/FamOperators.lean`, `lean/YangBounds/FamRestfall.lean`, `lean/YangBounds/FamSatzG.lean`, `lean/YangBounds/Gleich444.lean`, `lean/YangBounds/K327CaseE2SatzR.lean`, `lean/YangBounds/K327CaseE2Shape.lean`, `lean/YangBounds/K327CaseE3SatzR.lean`, `lean/YangBounds/K327CaseE3Shape.lean`, `lean/YangBounds/K327Closing.lean`, `lean/YangBounds/K327Fibers.lean`, `lean/YangBounds/K327Frame.lean`, `lean/YangBounds/K327Koszul.lean`, `lean/YangBounds/K327Local.lean`, `lean/YangBounds/K327Operators.lean`, `lean/YangBounds/K327Restfall.lean`, `lean/YangBounds/K327SatzGM.lean`, `lean/YangBounds/K327VectorW.lean`, `lean/YangBounds/KernsatzAlgebra.lean`, `lean/YangBounds/KernsatzB.lean`, `lean/YangBounds/KernsatzEnd.lean`, `lean/YangBounds/KernsatzF.lean`, `lean/YangBounds/KernsatzNet.lean`, `lean/YangBounds/Lemma13Prime.lean`, `lean/YangBounds/LemmaK444.lean`, `lean/YangBounds/LemmaP444.lean`, `lean/YangBounds/LemmaZ444.lean`, `lean/YangBounds/PappusAsymptotic.lean`, `lean/YangBounds/PappusBinary16.lean`, `lean/YangBounds/PappusBinary18.lean`, `lean/YangBounds/PappusCheck.lean`, `lean/YangBounds/PappusData13.lean`, `lean/YangBounds/PappusData14.lean`, `lean/YangBounds/PappusData15.lean`, `lean/YangBounds/PappusData16.lean`, `lean/YangBounds/PappusData17.lean`, `lean/YangBounds/PappusData18.lean`, `lean/YangBounds/PappusData25Poly.lean`, `lean/YangBounds/PappusData25Q.lean`, `lean/YangBounds/PappusData25Three.lean`, `lean/YangBounds/PappusDyadic.lean`, `lean/YangBounds/PappusFloor.lean`, `lean/YangBounds/PappusFloor13.lean`, `lean/YangBounds/PappusFloor16.lean`, `lean/YangBounds/PappusFour.lean`, `lean/YangBounds/PappusHopcroftKerr.lean`, `lean/YangBounds/PappusLift25.lean`, `lean/YangBounds/PappusParameter.lean`, `lean/YangBounds/PappusPolynomial.lean`, `lean/YangBounds/PappusRank.lean`, `lean/YangBounds/PappusRank13.lean`, `lean/YangBounds/PappusRank14.lean`, `lean/YangBounds/PappusThree.lean`, `lean/YangBounds/PappusThreeLarge.lean`, `lean/YangBounds/PappusThreeSmall.lean`, `lean/YangBounds/SatzA444.lean`, `lean/YangBounds/SatzB444.lean`, `lean/YangBounds/SatzB444Final.lean`, `lean/YangBounds/SatzB444Poly.lean`, `lean/YangBounds/SatzC444Generisch.lean`, `lean/YangBounds/SatzC444Kern.lean`, `lean/YangBounds/SatzE444.lean`, `lean/YangBounds/SatzE444Buendel.lean`, `lean/YangBounds/SatzF444.lean`, `lean/YangBounds/SlopeGrowthTwo.lean`, `lean/YangBounds/SlopeSixteenCharTwoWzero.lean`, `lean/YangBounds/SlopeSixteenCharTwoWzeroR1.lean`, `lean/YangBounds/SlopeSixteenCharTwoYline.lean`, `lean/YangBounds/Statements.lean`, `lean/YangBounds/Transponiert444.lean`, `lean/YangBounds/Upper3x2x6.lean`, `lean/YangBounds/Upper3x2x9.lean`, `lean/YangBounds/Upper4x2x4.lean`, `lean/YangBounds/YangN4Haupt.lean`, `lean/YangBounds/YangN4Lemma13.lean`, `lean/YangBounds/YangPlusOneAnyChar.lean`

### 6. `MatMulRank.lower_ne_two`

| Datei | benutzt | nicht benutzt | Deklarationen | Hilfskonstanten benutzt / alle |
|---|---:|---:|---:|---:|
| `lean/MatMulRank/Definitions.lean` | 7 | 0 | 7 | 0 / 13 |
| `lean/MatMulRank/Solution.lean` | 4 | 2 | 6 | 0 / 0 |
| `lean/MatMulRank/SolutionPappus.lean` | 1 | 10 | 11 | 0 / 2 |
| `lean/YangBounds/Basic.lean` | 13 | 3 | 16 | 3 / 18 |
| `lean/YangBounds/Fam3J30.lean` | 1 | 2 | 3 | 0 / 1 |
| `lean/YangBounds/Fam3K1.lean` | 2 | 0 | 2 | 0 / 0 |
| `lean/YangBounds/Fam3K3.lean` | 6 | 4 | 10 | 5 / 10 |
| `lean/YangBounds/FamBasics.lean` | 2 | 14 | 16 | 1 / 10 |
| `lean/YangBounds/FamBrent.lean` | 3 | 0 | 3 | 2 / 2 |
| `lean/YangBounds/FamDefs.lean` | 7 | 0 | 7 | 6 / 7 |
| `lean/YangBounds/FamDelta.lean` | 1 | 0 | 1 | 2 / 3 |
| `lean/YangBounds/FamFrame.lean` | 1 | 1 | 2 | 0 / 2 |
| `lean/YangBounds/FamV0.lean` | 4 | 9 | 13 | 3 / 6 |
| `lean/YangBounds/K327APoints.lean` | 8 | 0 | 8 | 1 / 3 |
| `lean/YangBounds/K327Basics.lean` | 3 | 3 | 6 | 0 / 3 |
| `lean/YangBounds/K327Brent.lean` | 2 | 3 | 5 | 0 / 1 |
| `lean/YangBounds/K327Decomp.lean` | 10 | 3 | 13 | 2 / 4 |
| `lean/YangBounds/K327Defs.lean` | 23 | 13 | 36 | 16 / 26 |
| `lean/YangBounds/K327LemmaA.lean` | 1 | 0 | 1 | 5 / 5 |
| `lean/YangBounds/K327PairForms.lean` | 12 | 0 | 12 | 0 / 0 |
| `lean/YangBounds/K327SatzG.lean` | 2 | 6 | 8 | 0 / 30 |
| `lean/YangBounds/K327Scale.lean` | 7 | 0 | 7 | 3 / 7 |
| `lean/YangBounds/K327Spaces.lean` | 0 | 15 | 15 | 1 / 10 |
| `lean/YangBounds/R328D.lean` | 6 | 6 | 12 | 2 / 5 |
| `lean/YangBounds/R328Defs.lean` | 9 | 1 | 10 | 8 / 8 |
| `lean/YangBounds/R328Fasern.lean` | 2 | 8 | 10 | 1 / 17 |
| `lean/YangBounds/S4BedingterAusschluss.lean` | 17 | 25 | 42 | 5 / 20 |
| `lean/YangBounds/S8KppAnwendung.lean` | 7 | 1 | 8 | 2 / 4 |
| `lean/YangBounds/S8KppDimBound.lean` | 12 | 1 | 13 | 8 / 8 |
| `lean/YangBounds/Slope558.lean` | 7 | 4 | 11 | 5 / 10 |
| `lean/YangBounds/SlopeBrentFixed.lean` | 39 | 7 | 46 | 11 / 21 |
| `lean/YangBounds/SlopeBrentImage.lean` | 13 | 3 | 16 | 8 / 13 |
| `lean/YangBounds/SlopeBrentLift.lean` | 8 | 3 | 11 | 9 / 14 |
| `lean/YangBounds/SlopeBrentMoving.lean` | 18 | 32 | 50 | 3 / 31 |
| `lean/YangBounds/SlopeConstantInputs.lean` | 73 | 15 | 88 | 14 / 55 |
| `lean/YangBounds/SlopeDimensions.lean` | 11 | 3 | 14 | 7 / 21 |
| `lean/YangBounds/SlopeErrorSpace.lean` | 8 | 16 | 24 | 4 / 19 |
| `lean/YangBounds/SlopeFiberK52.lean` | 1 | 33 | 34 | 1 / 34 |
| `lean/YangBounds/SlopeFifteen.lean` | 6 | 88 | 94 | 4 / 430 |
| `lean/YangBounds/SlopeFrame.lean` | 24 | 1 | 25 | 5 / 27 |
| `lean/YangBounds/SlopeGrowth.lean` | 4 | 8 | 12 | 2 / 14 |
| `lean/YangBounds/SlopeHasse.lean` | 45 | 17 | 62 | 11 / 33 |
| `lean/YangBounds/SlopeKappa.lean` | 1 | 20 | 21 | 1 / 25 |
| `lean/YangBounds/SlopeMovingRelations1.lean` | 1 | 43 | 44 | 1 / 27 |
| `lean/YangBounds/SlopeOmega.lean` | 9 | 21 | 30 | 5 / 25 |
| `lean/YangBounds/SlopePairSpace.lean` | 26 | 33 | 59 | 17 / 42 |
| `lean/YangBounds/SlopePairSpacePlus.lean` | 1 | 13 | 14 | 0 / 13 |
| `lean/YangBounds/SlopePolynomial.lean` | 9 | 7 | 16 | 4 / 21 |
| `lean/YangBounds/SlopeQuadratic.lean` | 59 | 17 | 76 | 19 / 43 |
| `lean/YangBounds/SlopeQuadraticBound.lean` | 1 | 2 | 3 | 1 / 6 |
| `lean/YangBounds/SlopeQuadraticReturn.lean` | 43 | 6 | 49 | 23 / 34 |
| `lean/YangBounds/SlopeQuotientKappa.lean` | 32 | 10 | 42 | 15 / 28 |
| `lean/YangBounds/SlopeRestProfiles.lean` | 8 | 40 | 48 | 2 / 489 |
| `lean/YangBounds/SlopeSixteen.lean` | 13 | 161 | 174 | 20 / 238 |
| `lean/YangBounds/SlopeSixteenCharTwo.lean` | 1 | 68 | 69 | 0 / 133 |
| `lean/YangBounds/SlopeSixteenCharTwoClose.lean` | 17 | 41 | 58 | 20 / 87 |
| `lean/YangBounds/SlopeSixtyThree.lean` | 1 | 17 | 18 | 0 / 9 |
| `lean/YangBounds/SlopeSixtyThreeCharTwo.lean` | 9 | 4 | 13 | 8 / 14 |
| `lean/YangBounds/SlopeSixtyThreeFinal.lean` | 12 | 9 | 21 | 11 / 19 |
| `lean/YangBounds/SlopeTwentyOne.lean` | 9 | 38 | 47 | 0 / 159 |
| `lean/YangBounds/YangN3.lean` | 2 | 3 | 5 | 0 / 2 |
| `lean/YangBounds/YangN3Teil1.lean` | 9 | 8 | 17 | 2 / 3 |
| `lean/YangBounds/YangN3Teil2.lean` | 46 | 6 | 52 | 14 / 25 |
| `lean/YangBounds/YangN3Teil3.lean` | 13 | 58 | 71 | 6 / 74 |
| **Summe** | **752** | **985** | **1737** | |

Nicht erreicht (98): `lean/MatMulRank/SolutionFamily.lean`, `lean/MatMulRank/SolutionFamily3.lean`, `lean/MatMulRank/YangPlusOneBundle.lean`, `lean/YangBounds/Bruecke444.lean`, `lean/YangBounds/CeilBound.lean`, `lean/YangBounds/Endsatz444.lean`, `lean/YangBounds/Fam3Endsatz.lean`, `lean/YangBounds/Fam3Frame.lean`, `lean/YangBounds/Fam3K2.lean`, `lean/YangBounds/Fam3Kern.lean`, `lean/YangBounds/Fam3Kpp.lean`, `lean/YangBounds/Fam3Restfall.lean`, `lean/YangBounds/Fam3SatzK.lean`, `lean/YangBounds/Fam3Spaces.lean`, `lean/YangBounds/FamEndsatz.lean`, `lean/YangBounds/FamG4.lean`, `lean/YangBounds/FamGM.lean`, `lean/YangBounds/FamKern.lean`, `lean/YangBounds/FamLocal.lean`, `lean/YangBounds/FamOperators.lean`, `lean/YangBounds/FamRestfall.lean`, `lean/YangBounds/FamSatzG.lean`, `lean/YangBounds/Gleich444.lean`, `lean/YangBounds/K327CaseE2SatzR.lean`, `lean/YangBounds/K327CaseE2Shape.lean`, `lean/YangBounds/K327CaseE3SatzR.lean`, `lean/YangBounds/K327CaseE3Shape.lean`, `lean/YangBounds/K327Closing.lean`, `lean/YangBounds/K327Fibers.lean`, `lean/YangBounds/K327Frame.lean`, `lean/YangBounds/K327Koszul.lean`, `lean/YangBounds/K327Local.lean`, `lean/YangBounds/K327Operators.lean`, `lean/YangBounds/K327Restfall.lean`, `lean/YangBounds/K327SatzGM.lean`, `lean/YangBounds/K327VectorW.lean`, `lean/YangBounds/KernsatzAlgebra.lean`, `lean/YangBounds/KernsatzB.lean`, `lean/YangBounds/KernsatzEnd.lean`, `lean/YangBounds/KernsatzF.lean`, `lean/YangBounds/KernsatzNet.lean`, `lean/YangBounds/Lemma13Prime.lean`, `lean/YangBounds/LemmaK444.lean`, `lean/YangBounds/LemmaP444.lean`, `lean/YangBounds/LemmaZ444.lean`, `lean/YangBounds/PappusAsymptotic.lean`, `lean/YangBounds/PappusBinary16.lean`, `lean/YangBounds/PappusBinary18.lean`, `lean/YangBounds/PappusCheck.lean`, `lean/YangBounds/PappusData13.lean`, `lean/YangBounds/PappusData14.lean`, `lean/YangBounds/PappusData15.lean`, `lean/YangBounds/PappusData16.lean`, `lean/YangBounds/PappusData17.lean`, `lean/YangBounds/PappusData18.lean`, `lean/YangBounds/PappusData25Poly.lean`, `lean/YangBounds/PappusData25Q.lean`, `lean/YangBounds/PappusData25Three.lean`, `lean/YangBounds/PappusDyadic.lean`, `lean/YangBounds/PappusFloor.lean`, `lean/YangBounds/PappusFloor13.lean`, `lean/YangBounds/PappusFloor16.lean`, `lean/YangBounds/PappusFour.lean`, `lean/YangBounds/PappusHopcroftKerr.lean`, `lean/YangBounds/PappusLift25.lean`, `lean/YangBounds/PappusParameter.lean`, `lean/YangBounds/PappusPolynomial.lean`, `lean/YangBounds/PappusRank.lean`, `lean/YangBounds/PappusRank13.lean`, `lean/YangBounds/PappusRank14.lean`, `lean/YangBounds/PappusThree.lean`, `lean/YangBounds/PappusThreeLarge.lean`, `lean/YangBounds/PappusThreeSmall.lean`, `lean/YangBounds/SatzA444.lean`, `lean/YangBounds/SatzB444.lean`, `lean/YangBounds/SatzB444Final.lean`, `lean/YangBounds/SatzB444Poly.lean`, `lean/YangBounds/SatzC444Generisch.lean`, `lean/YangBounds/SatzC444Kern.lean`, `lean/YangBounds/SatzE444.lean`, `lean/YangBounds/SatzE444Buendel.lean`, `lean/YangBounds/SatzF444.lean`, `lean/YangBounds/Slope165.lean`, `lean/YangBounds/Slope626.lean`, `lean/YangBounds/SlopeGrowthTwo.lean`, `lean/YangBounds/SlopePureLift.lean`, `lean/YangBounds/SlopePureReturn.lean`, `lean/YangBounds/SlopeSixteenCharTwoWzero.lean`, `lean/YangBounds/SlopeSixteenCharTwoWzeroR1.lean`, `lean/YangBounds/SlopeSixteenCharTwoYline.lean`, `lean/YangBounds/Statements.lean`, `lean/YangBounds/Transponiert444.lean`, `lean/YangBounds/Upper3x2x6.lean`, `lean/YangBounds/Upper3x2x9.lean`, `lean/YangBounds/Upper4x2x4.lean`, `lean/YangBounds/YangN4Haupt.lean`, `lean/YangBounds/YangN4Lemma13.lean`, `lean/YangBounds/YangPlusOneAnyChar.lean`

### 7. `MatMulRank.rank_25_bounds`

| Datei | benutzt | nicht benutzt | Deklarationen | Hilfskonstanten benutzt / alle |
|---|---:|---:|---:|---:|
| `lean/MatMulRank/Definitions.lean` | 7 | 0 | 7 | 0 / 13 |
| `lean/MatMulRank/Solution.lean` | 4 | 2 | 6 | 0 / 0 |
| `lean/MatMulRank/SolutionPappus.lean` | 2 | 9 | 11 | 1 / 2 |
| `lean/YangBounds/Basic.lean` | 13 | 3 | 16 | 3 / 18 |
| `lean/YangBounds/Fam3J30.lean` | 1 | 2 | 3 | 0 / 1 |
| `lean/YangBounds/Fam3K1.lean` | 2 | 0 | 2 | 0 / 0 |
| `lean/YangBounds/Fam3K3.lean` | 6 | 4 | 10 | 5 / 10 |
| `lean/YangBounds/FamBasics.lean` | 2 | 14 | 16 | 1 / 10 |
| `lean/YangBounds/FamBrent.lean` | 3 | 0 | 3 | 2 / 2 |
| `lean/YangBounds/FamDefs.lean` | 7 | 0 | 7 | 6 / 7 |
| `lean/YangBounds/FamDelta.lean` | 1 | 0 | 1 | 2 / 3 |
| `lean/YangBounds/FamFrame.lean` | 1 | 1 | 2 | 0 / 2 |
| `lean/YangBounds/FamV0.lean` | 4 | 9 | 13 | 3 / 6 |
| `lean/YangBounds/K327APoints.lean` | 8 | 0 | 8 | 1 / 3 |
| `lean/YangBounds/K327Basics.lean` | 3 | 3 | 6 | 0 / 3 |
| `lean/YangBounds/K327Brent.lean` | 2 | 3 | 5 | 0 / 1 |
| `lean/YangBounds/K327Decomp.lean` | 10 | 3 | 13 | 2 / 4 |
| `lean/YangBounds/K327Defs.lean` | 23 | 13 | 36 | 16 / 26 |
| `lean/YangBounds/K327LemmaA.lean` | 1 | 0 | 1 | 5 / 5 |
| `lean/YangBounds/K327PairForms.lean` | 12 | 0 | 12 | 0 / 0 |
| `lean/YangBounds/K327SatzG.lean` | 2 | 6 | 8 | 0 / 30 |
| `lean/YangBounds/K327Scale.lean` | 7 | 0 | 7 | 3 / 7 |
| `lean/YangBounds/K327Spaces.lean` | 0 | 15 | 15 | 1 / 10 |
| `lean/YangBounds/PappusCheck.lean` | 25 | 0 | 25 | 8 / 30 |
| `lean/YangBounds/PappusData25Poly.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/YangBounds/PappusData25Q.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/YangBounds/PappusData25Three.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/YangBounds/PappusDyadic.lean` | 1 | 7 | 8 | 0 / 3 |
| `lean/YangBounds/PappusLift25.lean` | 9 | 1 | 10 | 18 / 20 |
| `lean/YangBounds/PappusPolynomial.lean` | 13 | 3 | 16 | 11 / 27 |
| `lean/YangBounds/PappusThree.lean` | 2 | 4 | 6 | 0 / 2 |
| `lean/YangBounds/R328D.lean` | 6 | 6 | 12 | 2 / 5 |
| `lean/YangBounds/R328Defs.lean` | 9 | 1 | 10 | 8 / 8 |
| `lean/YangBounds/R328Fasern.lean` | 2 | 8 | 10 | 1 / 17 |
| `lean/YangBounds/S4BedingterAusschluss.lean` | 17 | 25 | 42 | 5 / 20 |
| `lean/YangBounds/S8KppAnwendung.lean` | 7 | 1 | 8 | 2 / 4 |
| `lean/YangBounds/S8KppDimBound.lean` | 12 | 1 | 13 | 8 / 8 |
| `lean/YangBounds/Slope165.lean` | 4 | 1 | 5 | 3 / 5 |
| `lean/YangBounds/Slope558.lean` | 7 | 4 | 11 | 5 / 10 |
| `lean/YangBounds/Slope626.lean` | 1 | 8 | 9 | 1 / 9 |
| `lean/YangBounds/SlopeBrentFixed.lean` | 39 | 7 | 46 | 11 / 21 |
| `lean/YangBounds/SlopeBrentImage.lean` | 13 | 3 | 16 | 8 / 13 |
| `lean/YangBounds/SlopeBrentLift.lean` | 8 | 3 | 11 | 9 / 14 |
| `lean/YangBounds/SlopeBrentMoving.lean` | 18 | 32 | 50 | 3 / 31 |
| `lean/YangBounds/SlopeConstantInputs.lean` | 73 | 15 | 88 | 14 / 55 |
| `lean/YangBounds/SlopeDimensions.lean` | 11 | 3 | 14 | 7 / 21 |
| `lean/YangBounds/SlopeErrorSpace.lean` | 8 | 16 | 24 | 4 / 19 |
| `lean/YangBounds/SlopeFiberK52.lean` | 1 | 33 | 34 | 1 / 34 |
| `lean/YangBounds/SlopeFifteen.lean` | 6 | 88 | 94 | 4 / 430 |
| `lean/YangBounds/SlopeFrame.lean` | 24 | 1 | 25 | 5 / 27 |
| `lean/YangBounds/SlopeGrowth.lean` | 4 | 8 | 12 | 2 / 14 |
| `lean/YangBounds/SlopeHasse.lean` | 45 | 17 | 62 | 11 / 33 |
| `lean/YangBounds/SlopeKappa.lean` | 1 | 20 | 21 | 1 / 25 |
| `lean/YangBounds/SlopeMovingRelations1.lean` | 1 | 43 | 44 | 1 / 27 |
| `lean/YangBounds/SlopeOmega.lean` | 9 | 21 | 30 | 5 / 25 |
| `lean/YangBounds/SlopePairSpace.lean` | 26 | 33 | 59 | 17 / 42 |
| `lean/YangBounds/SlopePairSpacePlus.lean` | 1 | 13 | 14 | 0 / 13 |
| `lean/YangBounds/SlopePolynomial.lean` | 9 | 7 | 16 | 4 / 21 |
| `lean/YangBounds/SlopePureLift.lean` | 6 | 3 | 9 | 5 / 10 |
| `lean/YangBounds/SlopePureReturn.lean` | 6 | 3 | 9 | 4 / 10 |
| `lean/YangBounds/SlopeQuadratic.lean` | 59 | 17 | 76 | 19 / 43 |
| `lean/YangBounds/SlopeQuadraticBound.lean` | 1 | 2 | 3 | 1 / 6 |
| `lean/YangBounds/SlopeQuadraticReturn.lean` | 43 | 6 | 49 | 23 / 34 |
| `lean/YangBounds/SlopeQuotientKappa.lean` | 32 | 10 | 42 | 15 / 28 |
| `lean/YangBounds/SlopeRestProfiles.lean` | 8 | 40 | 48 | 2 / 489 |
| `lean/YangBounds/SlopeSixteen.lean` | 14 | 160 | 174 | 20 / 238 |
| `lean/YangBounds/SlopeSixteenCharTwo.lean` | 1 | 68 | 69 | 0 / 133 |
| `lean/YangBounds/SlopeSixteenCharTwoClose.lean` | 17 | 41 | 58 | 20 / 87 |
| `lean/YangBounds/SlopeSixtyThree.lean` | 1 | 17 | 18 | 0 / 9 |
| `lean/YangBounds/SlopeSixtyThreeCharTwo.lean` | 9 | 4 | 13 | 8 / 14 |
| `lean/YangBounds/SlopeSixtyThreeFinal.lean` | 12 | 9 | 21 | 11 / 19 |
| `lean/YangBounds/SlopeTwentyOne.lean` | 9 | 38 | 47 | 0 / 159 |
| `lean/YangBounds/YangN3.lean` | 2 | 3 | 5 | 0 / 2 |
| `lean/YangBounds/YangN3Teil1.lean` | 9 | 8 | 17 | 2 / 3 |
| `lean/YangBounds/YangN3Teil2.lean` | 46 | 6 | 52 | 14 / 25 |
| `lean/YangBounds/YangN3Teil3.lean` | 13 | 58 | 71 | 6 / 74 |
| **Summe** | **824** | **1013** | **1837** | |

Nicht erreicht (86): `lean/MatMulRank/SolutionFamily.lean`, `lean/MatMulRank/SolutionFamily3.lean`, `lean/MatMulRank/YangPlusOneBundle.lean`, `lean/YangBounds/Bruecke444.lean`, `lean/YangBounds/CeilBound.lean`, `lean/YangBounds/Endsatz444.lean`, `lean/YangBounds/Fam3Endsatz.lean`, `lean/YangBounds/Fam3Frame.lean`, `lean/YangBounds/Fam3K2.lean`, `lean/YangBounds/Fam3Kern.lean`, `lean/YangBounds/Fam3Kpp.lean`, `lean/YangBounds/Fam3Restfall.lean`, `lean/YangBounds/Fam3SatzK.lean`, `lean/YangBounds/Fam3Spaces.lean`, `lean/YangBounds/FamEndsatz.lean`, `lean/YangBounds/FamG4.lean`, `lean/YangBounds/FamGM.lean`, `lean/YangBounds/FamKern.lean`, `lean/YangBounds/FamLocal.lean`, `lean/YangBounds/FamOperators.lean`, `lean/YangBounds/FamRestfall.lean`, `lean/YangBounds/FamSatzG.lean`, `lean/YangBounds/Gleich444.lean`, `lean/YangBounds/K327CaseE2SatzR.lean`, `lean/YangBounds/K327CaseE2Shape.lean`, `lean/YangBounds/K327CaseE3SatzR.lean`, `lean/YangBounds/K327CaseE3Shape.lean`, `lean/YangBounds/K327Closing.lean`, `lean/YangBounds/K327Fibers.lean`, `lean/YangBounds/K327Frame.lean`, `lean/YangBounds/K327Koszul.lean`, `lean/YangBounds/K327Local.lean`, `lean/YangBounds/K327Operators.lean`, `lean/YangBounds/K327Restfall.lean`, `lean/YangBounds/K327SatzGM.lean`, `lean/YangBounds/K327VectorW.lean`, `lean/YangBounds/KernsatzAlgebra.lean`, `lean/YangBounds/KernsatzB.lean`, `lean/YangBounds/KernsatzEnd.lean`, `lean/YangBounds/KernsatzF.lean`, `lean/YangBounds/KernsatzNet.lean`, `lean/YangBounds/Lemma13Prime.lean`, `lean/YangBounds/LemmaK444.lean`, `lean/YangBounds/LemmaP444.lean`, `lean/YangBounds/LemmaZ444.lean`, `lean/YangBounds/PappusAsymptotic.lean`, `lean/YangBounds/PappusBinary16.lean`, `lean/YangBounds/PappusBinary18.lean`, `lean/YangBounds/PappusData13.lean`, `lean/YangBounds/PappusData14.lean`, `lean/YangBounds/PappusData15.lean`, `lean/YangBounds/PappusData16.lean`, `lean/YangBounds/PappusData17.lean`, `lean/YangBounds/PappusData18.lean`, `lean/YangBounds/PappusFloor.lean`, `lean/YangBounds/PappusFloor13.lean`, `lean/YangBounds/PappusFloor16.lean`, `lean/YangBounds/PappusFour.lean`, `lean/YangBounds/PappusHopcroftKerr.lean`, `lean/YangBounds/PappusParameter.lean`, `lean/YangBounds/PappusRank.lean`, `lean/YangBounds/PappusRank13.lean`, `lean/YangBounds/PappusRank14.lean`, `lean/YangBounds/PappusThreeLarge.lean`, `lean/YangBounds/PappusThreeSmall.lean`, `lean/YangBounds/SatzA444.lean`, `lean/YangBounds/SatzB444.lean`, `lean/YangBounds/SatzB444Final.lean`, `lean/YangBounds/SatzB444Poly.lean`, `lean/YangBounds/SatzC444Generisch.lean`, `lean/YangBounds/SatzC444Kern.lean`, `lean/YangBounds/SatzE444.lean`, `lean/YangBounds/SatzE444Buendel.lean`, `lean/YangBounds/SatzF444.lean`, `lean/YangBounds/SlopeGrowthTwo.lean`, `lean/YangBounds/SlopeSixteenCharTwoWzero.lean`, `lean/YangBounds/SlopeSixteenCharTwoWzeroR1.lean`, `lean/YangBounds/SlopeSixteenCharTwoYline.lean`, `lean/YangBounds/Statements.lean`, `lean/YangBounds/Transponiert444.lean`, `lean/YangBounds/Upper3x2x6.lean`, `lean/YangBounds/Upper3x2x9.lean`, `lean/YangBounds/Upper4x2x4.lean`, `lean/YangBounds/YangN4Haupt.lean`, `lean/YangBounds/YangN4Lemma13.lean`, `lean/YangBounds/YangPlusOneAnyChar.lean`

### 8. `MatMulRank.rank_99_bounds`

| Datei | benutzt | nicht benutzt | Deklarationen | Hilfskonstanten benutzt / alle |
|---|---:|---:|---:|---:|
| `lean/MatMulRank/Definitions.lean` | 7 | 0 | 7 | 0 / 13 |
| `lean/MatMulRank/Solution.lean` | 4 | 2 | 6 | 0 / 0 |
| `lean/MatMulRank/SolutionPappus.lean` | 2 | 9 | 11 | 1 / 2 |
| `lean/YangBounds/Basic.lean` | 13 | 3 | 16 | 3 / 18 |
| `lean/YangBounds/Fam3J30.lean` | 1 | 2 | 3 | 0 / 1 |
| `lean/YangBounds/Fam3K1.lean` | 2 | 0 | 2 | 0 / 0 |
| `lean/YangBounds/Fam3K3.lean` | 6 | 4 | 10 | 5 / 10 |
| `lean/YangBounds/FamBasics.lean` | 2 | 14 | 16 | 1 / 10 |
| `lean/YangBounds/FamBrent.lean` | 3 | 0 | 3 | 2 / 2 |
| `lean/YangBounds/FamDefs.lean` | 7 | 0 | 7 | 6 / 7 |
| `lean/YangBounds/FamDelta.lean` | 1 | 0 | 1 | 2 / 3 |
| `lean/YangBounds/FamFrame.lean` | 1 | 1 | 2 | 0 / 2 |
| `lean/YangBounds/FamV0.lean` | 4 | 9 | 13 | 3 / 6 |
| `lean/YangBounds/K327APoints.lean` | 8 | 0 | 8 | 1 / 3 |
| `lean/YangBounds/K327Basics.lean` | 3 | 3 | 6 | 0 / 3 |
| `lean/YangBounds/K327Brent.lean` | 2 | 3 | 5 | 0 / 1 |
| `lean/YangBounds/K327Decomp.lean` | 10 | 3 | 13 | 2 / 4 |
| `lean/YangBounds/K327Defs.lean` | 23 | 13 | 36 | 16 / 26 |
| `lean/YangBounds/K327LemmaA.lean` | 1 | 0 | 1 | 5 / 5 |
| `lean/YangBounds/K327PairForms.lean` | 12 | 0 | 12 | 0 / 0 |
| `lean/YangBounds/K327SatzG.lean` | 2 | 6 | 8 | 0 / 30 |
| `lean/YangBounds/K327Scale.lean` | 7 | 0 | 7 | 3 / 7 |
| `lean/YangBounds/K327Spaces.lean` | 0 | 15 | 15 | 1 / 10 |
| `lean/YangBounds/KernsatzAlgebra.lean` | 43 | 4 | 47 | 11 / 46 |
| `lean/YangBounds/KernsatzB.lean` | 48 | 1 | 49 | 29 / 51 |
| `lean/YangBounds/KernsatzEnd.lean` | 10 | 8 | 18 | 8 / 24 |
| `lean/YangBounds/KernsatzF.lean` | 98 | 2 | 100 | 19 / 63 |
| `lean/YangBounds/KernsatzNet.lean` | 40 | 6 | 46 | 8 / 8 |
| `lean/YangBounds/R328D.lean` | 6 | 6 | 12 | 2 / 5 |
| `lean/YangBounds/R328Defs.lean` | 9 | 1 | 10 | 8 / 8 |
| `lean/YangBounds/R328Fasern.lean` | 2 | 8 | 10 | 1 / 17 |
| `lean/YangBounds/S4BedingterAusschluss.lean` | 17 | 25 | 42 | 5 / 20 |
| `lean/YangBounds/S8KppAnwendung.lean` | 7 | 1 | 8 | 2 / 4 |
| `lean/YangBounds/S8KppDimBound.lean` | 12 | 1 | 13 | 8 / 8 |
| `lean/YangBounds/Slope165.lean` | 4 | 1 | 5 | 3 / 5 |
| `lean/YangBounds/Slope558.lean` | 7 | 4 | 11 | 5 / 10 |
| `lean/YangBounds/Slope626.lean` | 1 | 8 | 9 | 1 / 9 |
| `lean/YangBounds/SlopeBrentFixed.lean` | 39 | 7 | 46 | 11 / 21 |
| `lean/YangBounds/SlopeBrentImage.lean` | 13 | 3 | 16 | 8 / 13 |
| `lean/YangBounds/SlopeBrentLift.lean` | 8 | 3 | 11 | 9 / 14 |
| `lean/YangBounds/SlopeBrentMoving.lean` | 18 | 32 | 50 | 3 / 31 |
| `lean/YangBounds/SlopeConstantInputs.lean` | 73 | 15 | 88 | 14 / 55 |
| `lean/YangBounds/SlopeDimensions.lean` | 11 | 3 | 14 | 7 / 21 |
| `lean/YangBounds/SlopeErrorSpace.lean` | 8 | 16 | 24 | 4 / 19 |
| `lean/YangBounds/SlopeFiberK52.lean` | 1 | 33 | 34 | 1 / 34 |
| `lean/YangBounds/SlopeFifteen.lean` | 6 | 88 | 94 | 4 / 430 |
| `lean/YangBounds/SlopeFrame.lean` | 24 | 1 | 25 | 5 / 27 |
| `lean/YangBounds/SlopeGrowth.lean` | 4 | 8 | 12 | 2 / 14 |
| `lean/YangBounds/SlopeHasse.lean` | 45 | 17 | 62 | 11 / 33 |
| `lean/YangBounds/SlopeKappa.lean` | 1 | 20 | 21 | 1 / 25 |
| `lean/YangBounds/SlopeMovingRelations1.lean` | 1 | 43 | 44 | 1 / 27 |
| `lean/YangBounds/SlopeOmega.lean` | 9 | 21 | 30 | 5 / 25 |
| `lean/YangBounds/SlopePairSpace.lean` | 26 | 33 | 59 | 17 / 42 |
| `lean/YangBounds/SlopePairSpacePlus.lean` | 1 | 13 | 14 | 0 / 13 |
| `lean/YangBounds/SlopePolynomial.lean` | 9 | 7 | 16 | 4 / 21 |
| `lean/YangBounds/SlopePureLift.lean` | 6 | 3 | 9 | 5 / 10 |
| `lean/YangBounds/SlopePureReturn.lean` | 6 | 3 | 9 | 4 / 10 |
| `lean/YangBounds/SlopeQuadratic.lean` | 59 | 17 | 76 | 19 / 43 |
| `lean/YangBounds/SlopeQuadraticBound.lean` | 1 | 2 | 3 | 1 / 6 |
| `lean/YangBounds/SlopeQuadraticReturn.lean` | 43 | 6 | 49 | 23 / 34 |
| `lean/YangBounds/SlopeQuotientKappa.lean` | 32 | 10 | 42 | 15 / 28 |
| `lean/YangBounds/SlopeRestProfiles.lean` | 8 | 40 | 48 | 2 / 489 |
| `lean/YangBounds/SlopeSixteen.lean` | 14 | 160 | 174 | 20 / 238 |
| `lean/YangBounds/SlopeSixteenCharTwo.lean` | 1 | 68 | 69 | 0 / 133 |
| `lean/YangBounds/SlopeSixteenCharTwoClose.lean` | 17 | 41 | 58 | 20 / 87 |
| `lean/YangBounds/SlopeSixtyThree.lean` | 1 | 17 | 18 | 0 / 9 |
| `lean/YangBounds/SlopeSixtyThreeCharTwo.lean` | 9 | 4 | 13 | 8 / 14 |
| `lean/YangBounds/SlopeSixtyThreeFinal.lean` | 12 | 9 | 21 | 11 / 19 |
| `lean/YangBounds/SlopeTwentyOne.lean` | 9 | 38 | 47 | 0 / 159 |
| `lean/YangBounds/YangN3.lean` | 2 | 3 | 5 | 0 / 2 |
| `lean/YangBounds/YangN3Teil1.lean` | 9 | 8 | 17 | 2 / 3 |
| `lean/YangBounds/YangN3Teil2.lean` | 46 | 6 | 52 | 14 / 25 |
| `lean/YangBounds/YangN3Teil3.lean` | 13 | 58 | 71 | 6 / 74 |
| **Summe** | **1010** | **1019** | **2029** | |

Nicht erreicht (89): `lean/MatMulRank/SolutionFamily.lean`, `lean/MatMulRank/SolutionFamily3.lean`, `lean/MatMulRank/YangPlusOneBundle.lean`, `lean/YangBounds/Bruecke444.lean`, `lean/YangBounds/CeilBound.lean`, `lean/YangBounds/Endsatz444.lean`, `lean/YangBounds/Fam3Endsatz.lean`, `lean/YangBounds/Fam3Frame.lean`, `lean/YangBounds/Fam3K2.lean`, `lean/YangBounds/Fam3Kern.lean`, `lean/YangBounds/Fam3Kpp.lean`, `lean/YangBounds/Fam3Restfall.lean`, `lean/YangBounds/Fam3SatzK.lean`, `lean/YangBounds/Fam3Spaces.lean`, `lean/YangBounds/FamEndsatz.lean`, `lean/YangBounds/FamG4.lean`, `lean/YangBounds/FamGM.lean`, `lean/YangBounds/FamKern.lean`, `lean/YangBounds/FamLocal.lean`, `lean/YangBounds/FamOperators.lean`, `lean/YangBounds/FamRestfall.lean`, `lean/YangBounds/FamSatzG.lean`, `lean/YangBounds/Gleich444.lean`, `lean/YangBounds/K327CaseE2SatzR.lean`, `lean/YangBounds/K327CaseE2Shape.lean`, `lean/YangBounds/K327CaseE3SatzR.lean`, `lean/YangBounds/K327CaseE3Shape.lean`, `lean/YangBounds/K327Closing.lean`, `lean/YangBounds/K327Fibers.lean`, `lean/YangBounds/K327Frame.lean`, `lean/YangBounds/K327Koszul.lean`, `lean/YangBounds/K327Local.lean`, `lean/YangBounds/K327Operators.lean`, `lean/YangBounds/K327Restfall.lean`, `lean/YangBounds/K327SatzGM.lean`, `lean/YangBounds/K327VectorW.lean`, `lean/YangBounds/Lemma13Prime.lean`, `lean/YangBounds/LemmaK444.lean`, `lean/YangBounds/LemmaP444.lean`, `lean/YangBounds/LemmaZ444.lean`, `lean/YangBounds/PappusAsymptotic.lean`, `lean/YangBounds/PappusBinary16.lean`, `lean/YangBounds/PappusBinary18.lean`, `lean/YangBounds/PappusCheck.lean`, `lean/YangBounds/PappusData13.lean`, `lean/YangBounds/PappusData14.lean`, `lean/YangBounds/PappusData15.lean`, `lean/YangBounds/PappusData16.lean`, `lean/YangBounds/PappusData17.lean`, `lean/YangBounds/PappusData18.lean`, `lean/YangBounds/PappusData25Poly.lean`, `lean/YangBounds/PappusData25Q.lean`, `lean/YangBounds/PappusData25Three.lean`, `lean/YangBounds/PappusDyadic.lean`, `lean/YangBounds/PappusFloor.lean`, `lean/YangBounds/PappusFloor13.lean`, `lean/YangBounds/PappusFloor16.lean`, `lean/YangBounds/PappusFour.lean`, `lean/YangBounds/PappusHopcroftKerr.lean`, `lean/YangBounds/PappusLift25.lean`, `lean/YangBounds/PappusParameter.lean`, `lean/YangBounds/PappusPolynomial.lean`, `lean/YangBounds/PappusRank.lean`, `lean/YangBounds/PappusRank13.lean`, `lean/YangBounds/PappusRank14.lean`, `lean/YangBounds/PappusThree.lean`, `lean/YangBounds/PappusThreeLarge.lean`, `lean/YangBounds/PappusThreeSmall.lean`, `lean/YangBounds/SatzA444.lean`, `lean/YangBounds/SatzB444.lean`, `lean/YangBounds/SatzB444Final.lean`, `lean/YangBounds/SatzB444Poly.lean`, `lean/YangBounds/SatzC444Generisch.lean`, `lean/YangBounds/SatzC444Kern.lean`, `lean/YangBounds/SatzE444.lean`, `lean/YangBounds/SatzE444Buendel.lean`, `lean/YangBounds/SatzF444.lean`, `lean/YangBounds/SlopeGrowthTwo.lean`, `lean/YangBounds/SlopeSixteenCharTwoWzero.lean`, `lean/YangBounds/SlopeSixteenCharTwoWzeroR1.lean`, `lean/YangBounds/SlopeSixteenCharTwoYline.lean`, `lean/YangBounds/Statements.lean`, `lean/YangBounds/Transponiert444.lean`, `lean/YangBounds/Upper3x2x6.lean`, `lean/YangBounds/Upper3x2x9.lean`, `lean/YangBounds/Upper4x2x4.lean`, `lean/YangBounds/YangN4Haupt.lean`, `lean/YangBounds/YangN4Lemma13.lean`, `lean/YangBounds/YangPlusOneAnyChar.lean`

### 9. `MatMulRank.limit_bounds`

| Datei | benutzt | nicht benutzt | Deklarationen | Hilfskonstanten benutzt / alle |
|---|---:|---:|---:|---:|
| `lean/MatMulRank/Definitions.lean` | 7 | 0 | 7 | 0 / 13 |
| `lean/MatMulRank/Solution.lean` | 4 | 2 | 6 | 0 / 0 |
| `lean/MatMulRank/SolutionFamily.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/MatMulRank/SolutionFamily3.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/MatMulRank/SolutionPappus.lean` | 7 | 4 | 11 | 1 / 2 |
| `lean/MatMulRank/YangPlusOneBundle.lean` | 1 | 0 | 1 | 10 / 10 |
| `lean/YangBounds/Basic.lean` | 14 | 2 | 16 | 4 / 18 |
| `lean/YangBounds/CeilBound.lean` | 1 | 0 | 1 | 0 / 0 |
| `lean/YangBounds/Fam3Endsatz.lean` | 2 | 0 | 2 | 2 / 2 |
| `lean/YangBounds/Fam3Frame.lean` | 1 | 0 | 1 | 2 / 2 |
| `lean/YangBounds/Fam3J30.lean` | 3 | 0 | 3 | 1 / 1 |
| `lean/YangBounds/Fam3K1.lean` | 2 | 0 | 2 | 0 / 0 |
| `lean/YangBounds/Fam3K2.lean` | 1 | 0 | 1 | 8 / 8 |
| `lean/YangBounds/Fam3K3.lean` | 10 | 0 | 10 | 9 / 10 |
| `lean/YangBounds/Fam3Kern.lean` | 1 | 0 | 1 | 4 / 4 |
| `lean/YangBounds/Fam3Kpp.lean` | 1 | 0 | 1 | 2 / 2 |
| `lean/YangBounds/Fam3Restfall.lean` | 1 | 0 | 1 | 13 / 13 |
| `lean/YangBounds/Fam3SatzK.lean` | 1 | 0 | 1 | 1 / 1 |
| `lean/YangBounds/Fam3Spaces.lean` | 1 | 0 | 1 | 7 / 7 |
| `lean/YangBounds/FamBasics.lean` | 16 | 0 | 16 | 10 / 10 |
| `lean/YangBounds/FamBrent.lean` | 3 | 0 | 3 | 2 / 2 |
| `lean/YangBounds/FamDefs.lean` | 7 | 0 | 7 | 6 / 7 |
| `lean/YangBounds/FamDelta.lean` | 1 | 0 | 1 | 3 / 3 |
| `lean/YangBounds/FamEndsatz.lean` | 2 | 0 | 2 | 2 / 2 |
| `lean/YangBounds/FamFrame.lean` | 2 | 0 | 2 | 2 / 2 |
| `lean/YangBounds/FamG4.lean` | 2 | 0 | 2 | 0 / 0 |
| `lean/YangBounds/FamGM.lean` | 11 | 0 | 11 | 4 / 4 |
| `lean/YangBounds/FamKern.lean` | 1 | 0 | 1 | 1 / 1 |
| `lean/YangBounds/FamLocal.lean` | 1 | 0 | 1 | 4 / 4 |
| `lean/YangBounds/FamOperators.lean` | 1 | 0 | 1 | 5 / 5 |
| `lean/YangBounds/FamRestfall.lean` | 2 | 0 | 2 | 9 / 9 |
| `lean/YangBounds/FamSatzG.lean` | 1 | 0 | 1 | 18 / 18 |
| `lean/YangBounds/FamV0.lean` | 13 | 0 | 13 | 6 / 6 |
| `lean/YangBounds/K327APoints.lean` | 8 | 0 | 8 | 1 / 3 |
| `lean/YangBounds/K327Basics.lean` | 3 | 3 | 6 | 1 / 3 |
| `lean/YangBounds/K327Brent.lean` | 2 | 3 | 5 | 0 / 1 |
| `lean/YangBounds/K327Decomp.lean` | 10 | 3 | 13 | 2 / 4 |
| `lean/YangBounds/K327Defs.lean` | 29 | 7 | 36 | 16 / 26 |
| `lean/YangBounds/K327Fibers.lean` | 17 | 0 | 17 | 1 / 4 |
| `lean/YangBounds/K327Frame.lean` | 1 | 2 | 3 | 0 / 1 |
| `lean/YangBounds/K327LemmaA.lean` | 1 | 0 | 1 | 5 / 5 |
| `lean/YangBounds/K327Local.lean` | 4 | 1 | 5 | 0 / 3 |
| `lean/YangBounds/K327Operators.lean` | 7 | 1 | 8 | 9 / 14 |
| `lean/YangBounds/K327PairForms.lean` | 12 | 0 | 12 | 0 / 0 |
| `lean/YangBounds/K327Restfall.lean` | 1 | 1 | 2 | 2 / 8 |
| `lean/YangBounds/K327SatzG.lean` | 7 | 1 | 8 | 8 / 30 |
| `lean/YangBounds/K327Scale.lean` | 7 | 0 | 7 | 3 / 7 |
| `lean/YangBounds/K327Spaces.lean` | 0 | 15 | 15 | 1 / 10 |
| `lean/YangBounds/K327VectorW.lean` | 5 | 1 | 6 | 7 / 9 |
| `lean/YangBounds/KernsatzAlgebra.lean` | 43 | 4 | 47 | 11 / 46 |
| `lean/YangBounds/KernsatzB.lean` | 48 | 1 | 49 | 29 / 51 |
| `lean/YangBounds/KernsatzEnd.lean` | 10 | 8 | 18 | 8 / 24 |
| `lean/YangBounds/KernsatzF.lean` | 98 | 2 | 100 | 19 / 63 |
| `lean/YangBounds/KernsatzNet.lean` | 40 | 6 | 46 | 8 / 8 |
| `lean/YangBounds/PappusAsymptotic.lean` | 4 | 5 | 9 | 0 / 12 |
| `lean/YangBounds/PappusBinary16.lean` | 5 | 0 | 5 | 8 / 8 |
| `lean/YangBounds/PappusCheck.lean` | 24 | 1 | 25 | 8 / 30 |
| `lean/YangBounds/PappusDyadic.lean` | 5 | 3 | 8 | 2 / 3 |
| `lean/YangBounds/PappusHopcroftKerr.lean` | 1 | 10 | 11 | 0 / 8 |
| `lean/YangBounds/PappusPolynomial.lean` | 13 | 3 | 16 | 11 / 27 |
| `lean/YangBounds/PappusRank.lean` | 2 | 8 | 10 | 1 / 2 |
| `lean/YangBounds/R328D.lean` | 6 | 6 | 12 | 3 / 5 |
| `lean/YangBounds/R328Defs.lean` | 9 | 1 | 10 | 8 / 8 |
| `lean/YangBounds/R328Fasern.lean` | 7 | 3 | 10 | 2 / 17 |
| `lean/YangBounds/S4BedingterAusschluss.lean` | 22 | 20 | 42 | 11 / 20 |
| `lean/YangBounds/S8KppAnwendung.lean` | 7 | 1 | 8 | 3 / 4 |
| `lean/YangBounds/S8KppDimBound.lean` | 12 | 1 | 13 | 8 / 8 |
| `lean/YangBounds/Slope165.lean` | 4 | 1 | 5 | 3 / 5 |
| `lean/YangBounds/Slope558.lean` | 7 | 4 | 11 | 5 / 10 |
| `lean/YangBounds/Slope626.lean` | 1 | 8 | 9 | 1 / 9 |
| `lean/YangBounds/SlopeBrentFixed.lean` | 42 | 4 | 46 | 14 / 21 |
| `lean/YangBounds/SlopeBrentImage.lean` | 13 | 3 | 16 | 8 / 13 |
| `lean/YangBounds/SlopeBrentLift.lean` | 8 | 3 | 11 | 9 / 14 |
| `lean/YangBounds/SlopeBrentMoving.lean` | 22 | 28 | 50 | 6 / 31 |
| `lean/YangBounds/SlopeConstantInputs.lean` | 73 | 15 | 88 | 14 / 55 |
| `lean/YangBounds/SlopeDimensions.lean` | 11 | 3 | 14 | 7 / 21 |
| `lean/YangBounds/SlopeErrorSpace.lean` | 8 | 16 | 24 | 4 / 19 |
| `lean/YangBounds/SlopeFiberK52.lean` | 14 | 20 | 34 | 5 / 34 |
| `lean/YangBounds/SlopeFifteen.lean` | 79 | 15 | 94 | 403 / 430 |
| `lean/YangBounds/SlopeFrame.lean` | 24 | 1 | 25 | 5 / 27 |
| `lean/YangBounds/SlopeGrowth.lean` | 8 | 4 | 12 | 7 / 14 |
| `lean/YangBounds/SlopeGrowthTwo.lean` | 16 | 4 | 20 | 19 / 27 |
| `lean/YangBounds/SlopeHasse.lean` | 51 | 11 | 62 | 11 / 33 |
| `lean/YangBounds/SlopeKappa.lean` | 1 | 20 | 21 | 1 / 25 |
| `lean/YangBounds/SlopeMovingRelations1.lean` | 1 | 43 | 44 | 1 / 27 |
| `lean/YangBounds/SlopeOmega.lean` | 16 | 14 | 30 | 9 / 25 |
| `lean/YangBounds/SlopePairSpace.lean` | 26 | 33 | 59 | 17 / 42 |
| `lean/YangBounds/SlopePairSpacePlus.lean` | 1 | 13 | 14 | 0 / 13 |
| `lean/YangBounds/SlopePolynomial.lean` | 9 | 7 | 16 | 4 / 21 |
| `lean/YangBounds/SlopePureLift.lean` | 6 | 3 | 9 | 5 / 10 |
| `lean/YangBounds/SlopePureReturn.lean` | 6 | 3 | 9 | 4 / 10 |
| `lean/YangBounds/SlopeQuadratic.lean` | 70 | 6 | 76 | 27 / 43 |
| `lean/YangBounds/SlopeQuadraticBound.lean` | 2 | 1 | 3 | 2 / 6 |
| `lean/YangBounds/SlopeQuadraticReturn.lean` | 43 | 6 | 49 | 23 / 34 |
| `lean/YangBounds/SlopeQuotientKappa.lean` | 32 | 10 | 42 | 15 / 28 |
| `lean/YangBounds/SlopeRestProfiles.lean` | 38 | 10 | 48 | 478 / 489 |
| `lean/YangBounds/SlopeSixteen.lean` | 146 | 28 | 174 | 129 / 238 |
| `lean/YangBounds/SlopeSixteenCharTwo.lean` | 39 | 30 | 69 | 87 / 133 |
| `lean/YangBounds/SlopeSixteenCharTwoClose.lean` | 49 | 9 | 58 | 67 / 87 |
| `lean/YangBounds/SlopeSixteenCharTwoWzero.lean` | 15 | 5 | 20 | 13 / 19 |
| `lean/YangBounds/SlopeSixteenCharTwoWzeroR1.lean` | 58 | 6 | 64 | 44 / 64 |
| `lean/YangBounds/SlopeSixteenCharTwoYline.lean` | 16 | 5 | 21 | 23 / 35 |
| `lean/YangBounds/SlopeSixtyThree.lean` | 1 | 17 | 18 | 0 / 9 |
| `lean/YangBounds/SlopeSixtyThreeCharTwo.lean` | 9 | 4 | 13 | 8 / 14 |
| `lean/YangBounds/SlopeSixtyThreeFinal.lean` | 12 | 9 | 21 | 11 / 19 |
| `lean/YangBounds/SlopeTwentyOne.lean` | 41 | 6 | 47 | 150 / 159 |
| `lean/YangBounds/Upper3x2x9.lean` | 3 | 8 | 11 | 4 / 6 |
| `lean/YangBounds/YangN3.lean` | 5 | 0 | 5 | 2 / 2 |
| `lean/YangBounds/YangN3Teil1.lean` | 14 | 3 | 17 | 2 / 3 |
| `lean/YangBounds/YangN3Teil2.lean` | 48 | 4 | 52 | 19 / 25 |
| `lean/YangBounds/YangN3Teil3.lean` | 63 | 8 | 71 | 54 / 74 |
| `lean/YangBounds/YangPlusOneAnyChar.lean` | 4 | 1 | 5 | 10 / 12 |
| **Summe** | **1748** | **581** | **2329** | |

Nicht erreicht (50): `lean/YangBounds/Bruecke444.lean`, `lean/YangBounds/Endsatz444.lean`, `lean/YangBounds/Gleich444.lean`, `lean/YangBounds/K327CaseE2SatzR.lean`, `lean/YangBounds/K327CaseE2Shape.lean`, `lean/YangBounds/K327CaseE3SatzR.lean`, `lean/YangBounds/K327CaseE3Shape.lean`, `lean/YangBounds/K327Closing.lean`, `lean/YangBounds/K327Koszul.lean`, `lean/YangBounds/K327SatzGM.lean`, `lean/YangBounds/Lemma13Prime.lean`, `lean/YangBounds/LemmaK444.lean`, `lean/YangBounds/LemmaP444.lean`, `lean/YangBounds/LemmaZ444.lean`, `lean/YangBounds/PappusBinary18.lean`, `lean/YangBounds/PappusData13.lean`, `lean/YangBounds/PappusData14.lean`, `lean/YangBounds/PappusData15.lean`, `lean/YangBounds/PappusData16.lean`, `lean/YangBounds/PappusData17.lean`, `lean/YangBounds/PappusData18.lean`, `lean/YangBounds/PappusData25Poly.lean`, `lean/YangBounds/PappusData25Q.lean`, `lean/YangBounds/PappusData25Three.lean`, `lean/YangBounds/PappusFloor.lean`, `lean/YangBounds/PappusFloor13.lean`, `lean/YangBounds/PappusFloor16.lean`, `lean/YangBounds/PappusFour.lean`, `lean/YangBounds/PappusLift25.lean`, `lean/YangBounds/PappusParameter.lean`, `lean/YangBounds/PappusRank13.lean`, `lean/YangBounds/PappusRank14.lean`, `lean/YangBounds/PappusThree.lean`, `lean/YangBounds/PappusThreeLarge.lean`, `lean/YangBounds/PappusThreeSmall.lean`, `lean/YangBounds/SatzA444.lean`, `lean/YangBounds/SatzB444.lean`, `lean/YangBounds/SatzB444Final.lean`, `lean/YangBounds/SatzB444Poly.lean`, `lean/YangBounds/SatzC444Generisch.lean`, `lean/YangBounds/SatzC444Kern.lean`, `lean/YangBounds/SatzE444.lean`, `lean/YangBounds/SatzE444Buendel.lean`, `lean/YangBounds/SatzF444.lean`, `lean/YangBounds/Statements.lean`, `lean/YangBounds/Transponiert444.lean`, `lean/YangBounds/Upper3x2x6.lean`, `lean/YangBounds/Upper4x2x4.lean`, `lean/YangBounds/YangN4Haupt.lean`, `lean/YangBounds/YangN4Lemma13.lean`

## Programm

`.github/scripts/s16_dependencies.lean.txt`, unverändert:

```lean
/-
S16-01: dependency list of the nine theorems of the stage-16 solution file
`MatMulRank/SolutionPappus.lean` (protocol 0.20, section 3, stage 16, "Schlusslauf"). Run from
lean/ after `lake build`, from a copy with the extension `.lean`:

    cp ../.github/scripts/s16_dependencies.lean.txt /tmp/s16_dependencies.lean
    lake env lean /tmp/s16_dependencies.lean

The program only reads the environment that Lean builds from the import below. It changes
no Lean file and adds no declaration. It is `.github/scripts/s15_dependencies.lean.txt`
(stage 15, unchanged) with a different import, the nine start constants of stage 16 and no
heartbeat limit for the final `#eval`; the closure and the counting are the same. It imports `MatMulRank.SolutionPappus` and no other
statement or solution file. Its output is the source of `lean/prosa/s16_abhaengigkeiten.md`,
which is written in the final run of stage 16.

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
import MatMulRank.SolutionPappus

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
  [`MatMulRank.rank_16, `MatMulRank.ranks_13_to_15, `MatMulRank.upper_floor16,
   `MatMulRank.upper_floor25, `MatMulRank.lower_all, `MatMulRank.lower_ne_two,
   `MatMulRank.rank_25_bounds, `MatMulRank.rank_99_bounds, `MatMulRank.limit_bounds]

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

-- Nine start constants need more than the default 200000 heartbeats in one command.
set_option maxHeartbeats 0 in
#eval depsMain
```
