Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht: Aufräumrunde vor Stufe 17 (Paket `paket-plus-eins`)

Auftrag: `erkundung/stufe17-vorbereitung/auftrag-opus-aufraeumrunde.md`. Gelesen wurden nur
`CLAUDE.md`, der Auftrag, der Nachtrag von 22:30 (und 23:00) in
`erkundung/stufe17-protokollentwurf.md` und die Lean-Dateien, Baulisten und Workflows, die der
Auftrag nennt oder die die Endsätze importieren. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` wurden
nicht gelesen.

## Lesestand

- Erster Commit auf `main`, der den Auftrag enthält: `623e7d4e2cefb99e078ec76adcd10432112c8a9a`
  („Eingang Lean-Etappe zu drei mal drei; Auftrag Aufraeumrunde vor der Stufe“).
- Gearbeitet auf dem Stand `0cb6d8f7e7649b0fded86c9043f207fe9b359c89` (Merge von #1424, Kopf von
  `main` beim Start); er ändert gegenüber `623e7d4` keine der hier benutzten Lean-Dateien.

## Vorgehen

1. **Importabschluss** der fünf Endsätze aus den `import`-Zeilen bestimmt (Skript über alle
   `.lean`-Dateien unter `erkundung/` und `lean/YangBounds/`). Er umfasst 70 Dateien unter
   `erkundung/` mit 23 544 Zeilen; dazu kommen Module des Hauptbaums `lean/` (unverändert importiert,
   siehe unten).
2. **Benutzte Deklarationen** in Lean bestimmt: Alle 70 Dateien lokal gebaut (Lean 4.36.0, Mathlib
   wie `lean/lake-manifest.json`), dann für die fünf Endsätze den transitiven Abschluss aller
   Konstanten in Typen und Werten berechnet und je Modul jede Deklaration mit ihrem Quellbereich
   (`findDeclarationRanges?`) als benutzt oder unbenutzt ausgegeben.
3. **Exakte Kopien** in Lean gesucht: gleiche Typen (Sätze) bzw. gleiche Typen und Werte
   (Definitionen) über alle Module des Abschlusses. Gefunden: vier Paare (Abschnitt „Kopien“).
4. **Neues Paket** per Skript erzeugt: Dateien des Abschlusses kopiert, unbenutzte Deklarationsblöcke
   gelöscht (samt vorangestelltem `omit … in`, `include … in`, `variable … in`, `open … in` und
   den `#print axioms`-Zeilen zu ihnen), Kopien zusammengeführt, Namen vereinheitlicht, die
   sieben Lösungs- bzw. Folgerungsdateien durch eine gemeinsame Lösungsdatei ersetzt.
   Entfernt wurde ein Block nur, wenn (a) keine seiner Konstanten benutzt wird, (b) er kein
   Attribut trägt und keine Instanz ist (`@[simp]`-Lemmas mit `rfl`-Beweis benutzt `simp`/`dsimp`
   ohne Spur im Beweisterm) und (c) kein Name des Blocks im übrigen Code (ohne Kommentare)
   vorkommt. Ein zweiter, gezielter Schritt hat sieben Blöcke entfernt, die (c) nur wegen eines
   gleichnamigen Satzes in einem anderen Namensraum behalten hatte.
5. **Bau lokal** (`lake build` genau der Bauliste, `sorry`-Prüfung, Axiomlauf mit
   `.github/scripts/erkundung_pakete.py` wie im Workflow) und **in Actions** (Abschnitt
   „Actions-Lauf“).

Kein Beweis wurde neu geführt. Geändert wurden nur: gelöschte Blöcke, verschobene bzw.
umbenannte Namen (Abschnitt „Zuordnung“), ein ersetzter Import (`ThreeThreeSmall`), eine
angepasste Notationszeile im Modulkopf von `PlusOneBarrier.lean`, eine gestrichene Zeile im
Modulkopf von `PlusOneSlice.lean` (zum entfernten `kerR_eq_commonKer`) und der Docstring der
verschobenen Definition `commonKer`. Die Beweise der Lösungsdatei
sind die der bisherigen Lösungsdateien; `rectangle_rank_ge` (aus `RectSolution.lean`) und
`rank_four_two_five_le_32` (aus `Upper425Solution.lean`) sind dort als ein Schritt eingesetzt.

## Endsätze

| Satz | Bereich | Körper | bisher | neu |
| --- | --- | --- | --- | --- |
| `MatMulRank.yang_plus_one_all` (Y) | `4 ≤ n ≤ m` | jeder | `n2n/lean/paket-buendel/BundleSolution.lean` | `PlusOneFamilySolution.lean` |
| `MatMulRank.stapleton_plus_one_all` (S) | `4 ≤ n ≤ m`, `p ≥ 3` | jeder | `format-npm/lean/paket-stapleton/PlusOneSolution.lean` | ebenda |
| `MatMulRank.plus_one_bundle` (B) | `4 ≤ n ≤ m`, `p ≥ 2` | jeder | `format-npm/lean/paket-stapleton/PlusOneBundle.lean` | ebenda |
| `MatMulRank.three_three_plus_one_ge_five` (D) | `m ≥ 5` | jeder | `format-npm/lean/paket-stapleton/ThreeThreeFiveSolution.lean` | ebenda |
| `MatMulRank.rank_four_two_five_eq_32` (V) | `⟨4,2,5⟩` | `(2 : K) ≠ 0` | `n2n/lean/paket-425-obergrenze/Upper425Solution.lean` | ebenda |

## Tabelle (Ziel 1): Bestandsaufnahme des Importabschlusses

Pfade relativ zu `erkundung/n2n/lean/` (Pakete `paket-quadrat`, `paket-rechteck`, `paket-n4`,
`paket-425`, `paket-buendel`, `paket-425-obergrenze`) bzw. `erkundung/format-npm/lean/`
(`paket-stapleton`). „Gebraucht für“: Endsätze, deren Konstantenabschluss eine Deklaration der
Datei enthält (Buchstaben wie oben). „Datei neu“ liegt unter
`erkundung/stufe17-vorbereitung/lean/paket-plus-eins/`.

| Datei alt | Zeilen | Inhalt (Kopf des Moduls) | gebraucht für | Datei neu | Zeilen neu | entfernte Deklarationen | Kopien, Konflikte, Bemerkung |
| --- | ---: | --- | --- | --- | ---: | ---: | --- |
| `paket-quadrat/SquareEquality.lean` | 104 | Square formats `⟨n,2,n⟩`, `n ≥ 5`: the equality step forces a common kernel | YB | `SquareEquality.lean` | 104 | 0 |  |
| `paket-quadrat/SquareSymm.lean` | 162 | Square formats `⟨n,2,n⟩`: the common kernel forces a symmetry `E`, `μ` | YB | `SquareSymm.lean` | 162 | 0 |  |
| `paket-quadrat/SquareKern.lean` | 402 | Square formats `⟨n,2,n⟩`: the algebraic core of Satz C for every `n` | YB | `SquareKern.lean` | 402 | 0 | `Square.UTIdx` = `N4.Pairs` |
| `paket-quadrat/SquareGeneric.lean` | 573 | Square formats `⟨n,2,n⟩`: the generic point for every `n` | YBV | `SquareGeneric.lean` | 573 | 0 |  |
| `paket-rechteck/RectKern.lean` | 179 | Rectangular formats `⟨n,2,m⟩`: the polar return identity (R) and the end step (14) | YBV | `RectKern.lean` | 179 | 0 |  |
| `paket-rechteck/RectEquality.lean` | 121 | Rectangular formats `⟨n,2,m⟩`, `m ≥ n ≥ 5`: the equality step forces a common kernel | YB | `RectEquality.lean` | 121 | 0 |  |
| `paket-rechteck/RectChain.lean` | 206 | The chain lemma: a tight pair of embeddings forces an independent chain of length three | YB | `RectChain.lean` | 206 | 0 |  |
| `paket-rechteck/RectFamily.lean` | 322 | Rectangular formats `⟨n,2,m⟩`, `m > n ≥ 5`: the common family, its truncation and the chain | YBV | `RectFamily.lean` | 322 | 0 |  |
| `paket-rechteck/RectGeneric.lean` | 311 | Rectangular formats `⟨n,2,m⟩`: the generic point with `m` columns | YBV | `RectGeneric.lean` | 308 | 1 | `baseChangeR_*` textgleich zu `SquareGeneric.baseChange_*`, anderer Typ |
| `paket-quadrat/SquareEnd.lean` | 107 | Square formats `⟨n,2,n⟩`: the end step | YB | `SquareEnd.lean` | 74 | 5 | `square_rank_ge_of_five_le` = `Rect.rectangle_square_case` (gleiche Aussage, beide unbenutzt) |
| `paket-rechteck/RectEnd.lean` | 127 | Rectangular formats `⟨n,2,m⟩`, `m ≥ n ≥ 5`: the end step | YB | `RectEnd.lean` | 99 | 4 | `rectangle_square_case` = `Square.square_rank_ge_of_five_le` |
| `paket-rechteck/RectSolution.lean` | 72 | Solution: proof of the statements of `RectStatements.lean` | YB | entfällt | – | alle | Beweisschritt `rectangle_rank_ge` in die Lösungsdatei übernommen |
| `paket-n4/N4Quadric.lean` | 367 | `⟨4,2,m⟩`: the quadric closure (QS) in polar form | YBV | `N4Quadric.lean` | 367 | 0 |  |
| `paket-n4/N4Barrier.lean` | 503 | `⟨4,2,m⟩`: the two-kernel barrier (I1) and the multi-kernel bound (P_s) | YSBV | `N4Barrier.lean` | 455 | 4 | `exists_pair_of_two_le_finrank` auch in `PlusOneBarrier` |
| `paket-n4/N4Basis.lean` | 412 | `⟨4,2,m⟩`: star maps `F_x` and bases of `X` with fixed `x₀` | YSBV | `N4Basis.lean` | 373 | 5 |  |
| `paket-n4/N4Quotient.lean` | 567 | `⟨4,2,m⟩`: the quotient `U = Y/D`, the star bound (S_t) and the counting facts (Zahl) | YSBV | `N4Quotient.lean` | 530 | 4 | Gegenstück in `PlusOneLast` (anderer Typ) |
| `paket-n4/N4Coupling.lean` | 386 | `⟨4,2,m⟩`: the coupling (C), the return span `U_*`, (Gdim) and (P5) | YBV | `N4Coupling.lean` | 342 | 5 | Gegenstück in `PlusOneLast` (anderer Typ) |
| `paket-n4/N4Pencil.lean` | 296 | `⟨4,2,m⟩`: the matrix pencil `f₁ + λg`, (MP) and (MPmix) | YSB | `N4Pencil.lean` | 296 | 0 |  |
| `paket-n4/N4Defect.lean` | 532 | `⟨4,2,m⟩`: defect balance (Def), pencil bound (BS), `δ ≤ 2` and `δ ≤ 1` | YSBV | `N4Defect.lean` | 456 | 6 | Gegenstück in `PlusOneLast` (anderer Typ) |
| `paket-n4/N4Short.lean` | 518 | `⟨4,2,m⟩`: the H-kernel (HK), the quadratic image bound (Qmin) and the quadratic shortening | YBV | `N4Short.lean` | 515 | 0 | `N4.Pairs` = `Square.UTIdx` (gleiche Definition) |
| `paket-n4/N4Relation.lean` | 529 | `⟨4,2,m⟩`, `m ≥ 10`: the general coupling bound (Lemma 1), the image line (Line) and the | YSBV | `N4Relation.lean` | 529 | 0 |  |
| `paket-n4/N4Branch.lean` | 860 | `⟨4,2,m⟩`: coupling bound (SS/SS6), disjoint images, the common image line (Tline), (Inv), | YBV | `N4Branch.lean` | 860 | 0 |  |
| `paket-n4/N4Large.lean` | 256 | `⟨4,2,m⟩`, `m ≥ 10`: the branches `δ = 0` and `δ = 1`, and `R(⟨4,2,m⟩) ≥ 6m + 2` | YB | `N4Large.lean` | 248 | 1 |  |
| `paket-n4/N4Small.lean` | 264 | `⟨4,2,m⟩` for `m = 6, 7, 8, 9`: the case analysis and the final statement | YB | `N4Small.lean` | 257 | 1 |  |
| `paket-425/E425Profile.lean` | 218 | `⟨4,2,5⟩`, stage E1: the profile list at length 31 and the exclusion Q1 | YBV | `E425Profile.lean` | 200 | 2 |  |
| `paket-425/E425End.lean` | 269 | `⟨4,2,5⟩`, stage E1: the case balance and the final statement with Satz A and Satz C as | YBV | `E425End.lean` | 242 | 3 |  |
| `paket-425/T425Rebase.lean` | 290 | `⟨4,2,5⟩`, stage E3: change of basis in `X` with a movable base point `x₀` | YBV | `T425Rebase.lean` | 290 | 0 |  |
| `paket-425/T425Transporter.lean` | 464 | `⟨4,2,5⟩`, stage E3: transporter spaces `𝔐(V)`, the transporter (T) and the base-point-free | YBV | `T425Transporter.lean` | 464 | 0 |  |
| `paket-425/T425Transfer.lean` | 417 | `⟨4,2,5⟩`, stage E3: transfer of `s`, `ρ`, `l`, `h` and the new choice of the base point | YBV | `T425Transfer.lean` | 250 | 12 |  |
| `paket-425/T425Generic.lean` | 474 | `⟨4,2,5⟩`, stage E3: the A1 structure on the open set and genericity as nonvanishing of a | YBV | `T425Generic.lean` | 433 | 1 |  |
| `paket-425/Bilinear425.lean` | 359 | The bilinear dimension bound (stage E6 of the `⟨4,2,5⟩` plan) | YBV | `Bilinear425.lean` | 344 | 3 |  |
| `paket-425/Z425.lean` | 824 | Satz Z (stage E5 of the `⟨4,2,5⟩` plan): trace lemma, zero divisors, Satz Z over any field | YBV | `Z425.lean` | 657 | 10 |  |
| `paket-425/Z425Alg.lean` | 122 | Satz Z at a normalized decomposition (stage E5 of the `⟨4,2,5⟩` plan) | YBV | `Z425Alg.lean` | 87 | 4 |  |
| `paket-425/A425.lean` | 351 | `⟨4,2,5⟩`, stage E4: Satz A | YBV | `A425.lean` | 339 | 2 |  |
| `paket-425/C425Koszul.lean` | 366 | `⟨4,2,5⟩`, stage E2: the Koszul part of Satz C (C4–C6) as pure algebra | YBV | `C425Koszul.lean` | 366 | 0 |  |
| `paket-425/C425Satz.lean` | 644 | `⟨4,2,5⟩`, stage E2: Satz C for the profile 5-6b | YBV | `C425Satz.lean` | 632 | 2 |  |
| `paket-425/C425End.lean` | 46 | `⟨4,2,5⟩`: the end theorem without hypotheses | YBV | `C425End.lean` | 34 | 2 |  |
| `paket-buendel/BundleSolution.lean` | 74 | Solution: proof of the statement of `BundleStatements.lean` | YB | entfällt | – | alle | in `PlusOneFamilySolution.lean` |
| `paket-stapleton/PlusOneBudget.lean` | 236 | Stapleton plus one, stage E2 (abstract part): the multiplication budget (3) | SBD | `PlusOneBudget.lean` | 236 | 0 |  |
| `paket-stapleton/PlusOneFrame.lean` | 409 | Stapleton plus one, stage E1: the frame with `p = a + 1` inner rows | SBD | `PlusOneFrame.lean` | 394 | 4 | Kopien aus `YangN4Haupt` (`Kbar`, `finrank_Kbar`, `Fq`, `Hq`) für `a` Zeilen |
| `paket-stapleton/PlusOneDual.lean` | 485 | Stapleton plus one, stage E2: multiplication budget (3), dual space (4), multi-slice dual | SBD | `PlusOneDual.lean` | 485 | 0 |  |
| `paket-stapleton/PlusOneQuadric.lean` | 429 | Stapleton plus one, stage E3: (9) for every derivation and the weighted quadrics | SBD | `PlusOneQuadric.lean` | 363 | 1 | `avecs` textgleich zu `RectFamily.avecsR`, anderer Typ |
| `paket-stapleton/PlusOneNormal.lean` | 324 | Stapleton plus one, stage E1: strong normalisation with `p = a + 1` inner rows | SBD | `PlusOneNormal.lean` | 121 | 14 |  |
| `paket-stapleton/PlusOneGeneric.lean` | 590 | Stapleton plus one, stage E3: the generic point with `a` derivations | SBD | `PlusOneGeneric.lean` | 587 | 1 |  |
| `paket-stapleton/PlusOneBarrier.lean` | 581 | Stapleton plus one, stage E3: return maps, the two-kernel barrier and (10) | SBD | `PlusOneBarrier.lean` | 496 | 6 | `kerR` = `PlusOneBasis.commonKer` (Namenskonflikt, gleiche Definition); Kopie von `N4.exists_pair_of_two_le_finrank` |
| `paket-stapleton/PlusOneBasis.lean` | 164 | Stapleton plus one, stage E1: star maps and basis invariance with `p = a + 1` inner rows | SB | `PlusOneBasis.lean` | 153 | 1 | `commonKer` = `PlusOneBarrier.kerR`; sinngleiche Verallgemeinerungen von `N4Basis` (`starMap_*`, `isGreatest_starRank_iff`) für `a` Zeilen |
| `paket-stapleton/PlusOneSlice.lean` | 374 | Stapleton plus one, stage E4 (first part): (7w), `dim P = b + l` and the equality case of (10) | SBD | `PlusOneSlice.lean` | 370 | 1 |  |
| `paket-stapleton/PlusOneExclusion.lean` | 295 | Stapleton plus one, stage E4 (second part): (2), (12), (13) and the exclusion for `(d,a) ≠ (3,2)` | SB | `PlusOneExclusion.lean` | 207 | 4 |  |
| `paket-stapleton/PlusOneLast.lean` | 555 | Stapleton plus one, stage E5: the last case `⟨4,3,m⟩` (`d = 3`, `a = 2`) | SBD | `PlusOneLast.lean` | 549 | 1 | textgleiche Verallgemeinerungen aus `N4Quotient`, `N4Coupling`, `N4Defect` (`retMap_*`, `Gmap_*`, `fX_sum`, …) für `a` Zeilen, andere Typen |
| `paket-stapleton/PlusOneEnd.lean` | 137 | Stapleton plus one, stage E6: the bound for every decomposition and for the tensor rank | SBD | `PlusOneEnd.lean` | 137 | 0 |  |
| `paket-stapleton/PlusOneSolution.lean` | 47 | Solution: proof of the statement of `PlusOneStatements.lean` | SB | entfällt | – | alle | in `PlusOneFamilySolution.lean` |
| `paket-stapleton/PlusOneConsequences.lean` | 98 | Consequences of `stapleton_plus_one_all`: transposition, symmetric form, prose form | – | entfällt | – | alle | kein Endsatz braucht sie (`plus_one_bundle` nutzt nur `stapleton_plus_one_all`) |
| `paket-stapleton/PlusOneBundle.lean` | 37 | The bundle of Yang plus one and Stapleton plus one | B | entfällt | – | alle | in `PlusOneFamilySolution.lean` |
| `paket-stapleton/ThreeThreeChain.lean` | 518 | ⟨3,3,m⟩ plus one, stage 1: the return chain and the growth bound (MAC2) | D | `ThreeThreeChain.lean` | 516 | 1 |  |
| `paket-stapleton/ThreeThreeBalance.lean` | 307 | ⟨3,3,m⟩ plus one, stage 1: the probe `d = a = 2`, the balance (Bil) and the chain in the frame | D | `ThreeThreeBalance.lean` | 280 | 6 |  |
| `paket-stapleton/ThreeThreeHalf.lean` | 154 | ⟨3,3,m⟩ plus one, stage 1: the half `g ≤ 2` | D | `ThreeThreeHalf.lean` | 154 | 0 |  |
| `paket-stapleton/ThreeThreeClosure.lean` | 654 | ⟨3,3,m⟩ plus one, stage 1: the higher closure (AS) in every degree and characteristic | D | `ThreeThreeClosure.lean` | 642 | 1 |  |
| `paket-stapleton/ThreeThreeEquality.lean` | 402 | ⟨3,3,m⟩ plus one, stage 4: equality in the higher closure (Astra §2) | D | `ThreeThreeEquality.lean` | 402 | 0 |  |
| `paket-stapleton/ThreeThreeLemmaA.lean` | 530 | ⟨3,3,m⟩ ≥ 6m + 2, stage 2, part A: Lemma A in an abstract form | D | `ThreeThreeLemmaA.lean` | 486 | 2 |  |
| `paket-stapleton/ThreeThreeLinkA.lean` | 254 | ⟨3,3,m⟩ ≥ 6m + 2, stage 3: Lemma A attached to the generic point | D | `ThreeThreeLinkA.lean` | 222 | 2 |  |
| `paket-stapleton/ThreeThreeLinkB.lean` | 108 | ⟨3,3,m⟩ ≥ 6m + 2, stage 3: the row-space bound behind `hgen` of Lemma B | D | `ThreeThreeLinkB.lean` | 108 | 0 |  |
| `paket-stapleton/ThreeThreeLemmaB.lean` | 594 | `⟨3,3,m⟩ ≥ 6m + 2`, stage 2B: Lemma B (the four-point section), abstract form | D | `ThreeThreeLemmaB.lean` | 578 | 2 |  |
| `paket-stapleton/ThreeThreeLinkC.lean` | 500 | ⟨3,3,m⟩ ≥ 6m + 2, stage 3: the chart `P = p / p₀` for Lemma B | D | `ThreeThreeLinkC.lean` | 467 | 2 |  |
| `paket-stapleton/ThreeThreeEnd.lean` | 71 | ⟨3,3,m⟩ ≥ 6m + 2, stage 3: the bound for every decomposition and for the tensor rank | – | entfällt | – | alle | keine Deklaration gebraucht; Import in `ThreeThreeSmall` durch `ThreeThreeLinkC`, `PlusOneEnd` ersetzt |
| `paket-stapleton/ThreeThreeSmall.lean` | 254 | ⟨3,3,m⟩ ≥ 6m + 2, stage 4: the profiles for `m ≥ 5`, with Astra §3 as a hypothesis | D | `ThreeThreeSmall.lean` | 255 | 0 |  |
| `paket-stapleton/ThreeThreeRowsOne.lean` | 440 | ⟨3,3,m⟩ ≥ 6m + 2, stage 4: Astra §3, the case of constant factors (§3.3) | D | `ThreeThreeRowsOne.lean` | 440 | 0 |  |
| `paket-stapleton/ThreeThreeDichotomy.lean` | 548 | ⟨3,3,m⟩ ≥ 6m + 2, stage 4b: the dichotomy of Astra §3.1–3.2 | D | `ThreeThreeDichotomy.lean` | 544 | 1 |  |
| `paket-stapleton/ThreeThreeFiveSolution.lean` | 47 | Solution: proof of the statement of `ThreeThreeFiveStatements.lean` | D | entfällt | – | alle | in `PlusOneFamilySolution.lean` |
| `paket-425-obergrenze/Upper4x2x5.lean` | 253 | Upper bound `R(⟨4, 2, 5⟩) ≤ 32` over every field with `2 ≠ 0` | V | `Upper4x2x5.lean` | 253 | 0 |  |
| `paket-425-obergrenze/Upper425Solution.lean` | 55 | `R(⟨4, 2, 5⟩) ≤ 32` and `R(⟨4, 2, 5⟩) = 32` over every field with `2 ≠ 0` | V | entfällt | – | alle | in `PlusOneFamilySolution.lean` |
| – | – | neu | YSBDV | `PlusOneFamilyStatements.lean` | 137 | – | Aussagen-Datei (sorry), nicht in der Bauliste |
| – | – | neu | YSBDV | `PlusOneFamilySolution.lean` | 119 | – | gemeinsame Lösungsdatei |


Alle Dateien aus `paket-n4` werden nur importiert, nicht kopiert: Es gibt keine Datei, die in
zwei Paketen liegt (die 262 `.lean`-Dateien unter `erkundung/` außerhalb des neuen Pakets haben
paarweise verschiedenen Inhalt, geprüft über SHA-256). Die „Kopien aus `paket-n4`“ sind Deklarationen in `paket-stapleton`, die Sätze aus
`paket-n4` (ein Zeilenvektor, `Fin m → K`) für `a` Zeilen (`Fin a → Fin m → K`) wiederholen.
Sie sind textgleich, haben aber andere Typen; nur zwei davon waren exakte Kopien (unten).

Module des Hauptbaums, die das Paket unverändert importiert (nicht kopiert, nicht geändert):
`MatMulRank.Definitions`, `MatMulRank.Solution`, `YangBounds.Basic`, `YangBounds.Gleich444`,
`YangBounds.Lemma13Prime`, `YangBounds.SatzC444Generisch`, `YangBounds.SatzC444Kern`,
`YangBounds.Statements`, `YangBounds.YangN3Teil2`, `YangBounds.YangN3Teil3`,
`YangBounds.YangN4Haupt` (und deren Importe).

## Kopien und Namenskonflikte

Exakte Kopien (gleicher Typ in Lean; bei Definitionen auch gleicher Wert):

| Paar | Behandlung |
| --- | --- |
| `PlusOne.kerR` (`PlusOneBarrier`) und `PlusOne.commonKer` (`PlusOneBasis`) | zusammengeführt: eine Definition `PlusOne.commonKer` in `PlusOneFrame.lean` (gemeinsamer Import beider Dateien); `kerR` entfällt |
| `PlusOne.exists_pair_of_two_le_finrank` (`PlusOneBarrier`) und `N4.exists_pair_of_two_le_finrank` (`N4Barrier`) | Kopie in `PlusOneBarrier` gelöscht; die Datei öffnete `N4.exists_pair_of_two_le_finrank` schon (`open N4 (…)`) |
| `N4.Pairs` (`N4Short`) und `Square.UTIdx` (`SquareKern`) | zusammengeführt: `N4Short` benutzt `Square.UTIdx`; `Pairs` entfällt |
| `Square.square_rank_ge_of_five_le` (`SquareEnd`) und `Rect.rectangle_square_case` (`RectEnd`) | beide unbenutzt, beide entfernt |

Getrennt gelassen (textgleich, aber andere Typen; Zusammenführen hieße Beweise neu führen):
`N4Basis`/`PlusOneBasis` (`starMap_eq_sum`, `starMap_single_succ`, `isGreatest_starRank_iff`),
`N4Quotient`/`N4Coupling`/`N4Defect` gegen `PlusOneLast` (`commonKer_le_ker_starMap`,
`bmap_retMap`, `retMap_single_zero`, `retMap_add`, `retMap_smul`, `Gmap_apply`,
`Gmap_single_zero`, `Gmap_add`, `starMap_sum`, `fX_sum`, `range_fX`, `rkComb_fXFamily_le`),
`SquareGeneric.baseChange_*`/`RectGeneric.baseChangeR_*`, `RectFamily.avecsR`/`PlusOneQuadric.avecs`,
und die Kopien aus `YangN4Haupt` in `PlusOneFrame` (`Fq`, `Hq` u. a.; der Hauptbaum bleibt
unverändert).

## Zuordnung alt → neu

### Dateien

- 62 Dateien des Abschlusses behalten ihren Dateinamen und damit ihren Modulnamen
  `YangBounds.<Name>` (Tabelle oben). Folge: Das neue Paket und die alten Pakete dürfen nicht im
  selben Bau stehen (gleiche Modulnamen, anderer Inhalt); im Workflow sind sie getrennte
  Matrixeinträge.
- Entfallen: `RectSolution.lean`, `BundleSolution.lean`, `PlusOneSolution.lean`,
  `PlusOneBundle.lean`, `ThreeThreeFiveSolution.lean`, `Upper425Solution.lean` (in
  `PlusOneFamilySolution.lean`), `PlusOneConsequences.lean` (kein Endsatz braucht es),
  `ThreeThreeEnd.lean` (keine Deklaration gebraucht).
- Neu: `PlusOneFamilyStatements.lean` (ersetzt `BundleStatements.lean`, `PlusOneStatements.lean`,
  `ThreeThreeFiveStatements.lean`), `PlusOneFamilySolution.lean`, `comparatorPlusOneFamily.json`
  (ersetzt `comparatorStapleton.json`, `comparatorThreeThreeFive.json`), Bauliste
  `../paket-plus-eins-module.txt`, Abgleich `../paket-plus-eins-aussagen-abgleich.txt`.
- Import geändert: `ThreeThreeSmall.lean` importiert statt `ThreeThreeEnd` dessen beide Importe
  `ThreeThreeLinkC` und `PlusOneEnd`.

### Namen

| alt | neu |
| --- | --- |
| `YangBounds.PlusOne.kerR` (`PlusOneBarrier`) | `YangBounds.PlusOne.commonKer` (`PlusOneFrame`) |
| `YangBounds.PlusOne.commonKer` (`PlusOneBasis`) | `YangBounds.PlusOne.commonKer` (`PlusOneFrame`, verschoben) |
| `YangBounds.PlusOne.mem_kerR` | `YangBounds.PlusOne.mem_commonKer` |
| `YangBounds.PlusOne.kerG_le_kerR` | `YangBounds.PlusOne.kerG_le_commonKer` |
| `YangBounds.PlusOne.kerR_ge_of_sDim_eq_zero` | `YangBounds.PlusOne.commonKer_ge_of_sDim_eq_zero` |
| `YangBounds.PlusOne.exists_pair_of_two_le_finrank` | `YangBounds.N4.exists_pair_of_two_le_finrank` |
| `YangBounds.N4.Pairs` | `YangBounds.Square.UTIdx` |
| `MatMulRank.rectangle_rank_ge` (Lösungsstufe) | entfällt; `YangBounds.Rect.rectangle_rank_ge` mit Brücke im Beweis von `yang_plus_one_all` |
| `MatMulRank.rank_four_two_five_le_32` | entfällt; `YangBounds.Upper4x2x5.rank_four_two_five_le_32` mit Brücke im Beweis von `rank_four_two_five_eq_32` |
| die fünf Endsätze | unverändert |

Entfernte Deklarationen (kein Endsatz braucht sie), je Datei, ohne Präfix `YangBounds.`:

- `A425`: `A425.n425_rank_ge_NF_of_C`, `A425.n425_rank_of_C`
- `Bilinear425`: `Bilinear425.format_four_four_six`, `Bilinear425.format_three_four_five`, `Bilinear425.levelHom_mk`
- `C425End`: `C425.n425_rank_final`, `C425.n425_yang_plus_one_final`
- `C425Satz`: `C425.n425_rank_ge_of_satzA`, `C425.n425_rank_ge_of_satzA_NF`
- `E425End`: `N425.n425_rank_ge_NF`, `N425.n425_yang_plus_one`, `N425.satzC425_profile`
- `E425Profile`: `N425.q1_exclusion_two_one`, `N425.tq_of_profile`
- `N4Barrier`: `N4.n4_exists_family`, `N4.n4_pair_bound`, `N4.n4_two_kernel_barrier`, `N4.prodSpan_pair_eq`
- `N4Basis`: `N4.n4_h_le_l_add_three_gen`, `N4.range_rkComb_mixF`, `N4.rkComb_mixF`, `N4.starMap_add_single_zero`, `N4.sum_smul_mixF`
- `N4Coupling`: `N4.Ustar_bound`, `N4.n4_range_Gmap_le_mSpace_of_disjoint`, `N4.psiLin_apply`, `N4.range_Gmap_le_mSpace`, `N4.retMap_eq_of_isFamily`
- `N4Defect`: `N4.n4_defect_balance`, `N4.n4_delta_le_one_gen`, `N4.n4_delta_le_two`, `N4.n4_mp`, `N4.n4_mp_mix`, `N4.pencil_defect_balance`
- `N4Large`: `N4.n4_yang_plus_one`
- `N4Quotient`: `N4.fX_eq_qF`, `N4.n4_count_gen`, `N4.range_comb_qF`, `N4.rkComb_qF`
- `N4Small`: `N4.n4_yang_plus_one_six`
- `PlusOneBarrier`: `PlusOne.Fq_family_comm`, `PlusOne.family_comm`, `PlusOne.gen_kernel_bound`, `PlusOne.gen_multi_kernel_bound`, `PlusOne.gen_two_kernel_barrier`, `PlusOne.prodSpan_pair_eq`
- `PlusOneBasis`: `PlusOne.range_rkComb_starFamily`
- `PlusOneExclusion`: `PlusOne.arith_thirteen`, `PlusOne.arith_twelve`, `PlusOne.e_eq_rho_eq`, `PlusOne.twelve`
- `PlusOneFrame`: `PlusOne.J_le_ker`, `PlusOne.Kbar`, `PlusOne.finrank_Kbar`, `PlusOne.prodMap_apply`
- `PlusOneGeneric`: `PlusOne.baseChange_beta`
- `PlusOneLast`: `PlusOne.fX_eq_qF`
- `PlusOneNormal`: `PlusOne.alpha_isNonzeroPolyFun`, `PlusOne.colS`, `PlusOne.detS_isNonzeroPolyFun`, `PlusOne.detT_isNonzeroPolyFun`, `PlusOne.exists_normalized`, `PlusOne.exists_suppPoly`, `PlusOne.lemma6`, `PlusOne.lmap_add_left`, `PlusOne.lmap_injective_of_supp`, `PlusOne.lmap_smul_left`, `PlusOne.rowT`, `PlusOne.rowT_add`, `PlusOne.rowT_smul`, `PlusOne.supp`
- `PlusOneQuadric`: `PlusOne.quadric_injective`
- `PlusOneSlice`: `PlusOne.kerR_eq_commonKer`
- `RectEnd`: `Rect.rectangle_bound_eq_square`, `Rect.rectangle_square_case`, `Rect.rectangle_square_case_eq`, `Rect.rectangle_yang_plus_one`
- `RectGeneric`: `Rect.baseChangeR_beta`
- `SquareEnd`: `Square.square_bound_algorithm_of_five_le`, `Square.square_rank_five_ge`, `Square.square_rank_ge`, `Square.square_rank_ge_of_five_le`, `Square.square_yang_plus_one`
- `T425Generic`: `T425.a1_plane`
- `T425Transfer`: `T425.exists_poly_not_mem`, `T425.exists_rebase`, `T425.exists_rebase_pair`, `T425.satzA425At_iff`, `T425.satzA425At_of_forall_rebase`, `T425.satzA425At_of_rebase`, `T425.satzA425NF_of_rebase_poly`, `T425.satzA425_premises_rebase`, `T425.satzC425At_of_forall_rebase`, `T425.satzC425At_of_forall_rebase_not_mem`, `T425.satzC425At_of_forall_rebase_poly_not_mem`, `T425.satzC425At_of_rebase`
- `ThreeThreeBalance`: `ThreeThree.probe_dual_budget_num`, `ThreeThree.probe_dual_inclusion`, `ThreeThree.probe_dual_rest_nonneg`, `ThreeThree.probe_generic`, `ThreeThree.probe_master_inequality`, `ThreeThree.probe_mul_budget_num`
- `ThreeThreeChain`: `ThreeThree.chain_zero`
- `ThreeThreeClosure`: `ThreeThree.gen_e_one_g_mem`
- `ThreeThreeDichotomy`: `ThreeThree.genMat_eq_rowPoly`
- `ThreeThreeLemmaA`: `ThreeThreeA.lemma_A_iSup`, `ThreeThreeA.lemma_A_indep`
- `ThreeThreeLemmaB`: `ThreeThreeLemmaB.lemmaB_mvPolynomial`, `ThreeThreeLemmaB.rank_map_le_of_fractionRing`
- `ThreeThreeLinkA`: `ThreeThree.arith_g34`, `ThreeThree.lemmaA_33_of_alg`
- `ThreeThreeLinkC`: `ThreeThree.gen_no_short_decomp`, `ThreeThree.lamJ_apply`
- `Z425`: `SatzZ425.mem_prodSub`, `SatzZ425.prodMap_apply`, `SatzZ425.satzZ425_B`, `SatzZ425.satzZ425_trace`, `SatzZ425.satzZ_B`, `SatzZ425.satzZ_trace`, `SatzZ425.trace_lemma`, `SatzZ425.trace_lemma_dot`, `SatzZ425.up_mem_range`, `SatzZ425.up_ne_zero`
- `Z425Alg`: `SatzZ425.satzZ425_alg_B`, `SatzZ425.satzZ425_alg_trace`, `SatzZ425.satzZ_alg`, `SatzZ425.satzZ_alg_B`

Ebenfalls entfallen mit ihren Dateien: `MatMulRank.rectangle_rank_ge_algorithm`,
`MatMulRank.rectangle_yang_plus_one`, `MatMulRank.rectangle_square_case` (`RectSolution`),
`MatMulRank.trL`, `MatMulRank.BilinearAlgorithm.transp`, `MatMulRank.tensorRank_transpose`,
`MatMulRank.stapleton_plus_one_symmetric`, `MatMulRank.stapleton_plus_one_prose`
(`PlusOneConsequences`), `ThreeThree.bound_algorithm_33` und `ThreeThree.three_three_rank_ge`
(`ThreeThreeEnd`, Fall `m ≥ 7`).

Im neuen Paket bleiben sieben Deklarationen, die der Konstantenabschluss nicht erfasst. Es sind
Lemmas mit `rfl`-Beweis, die `simp`/`dsimp` namentlich benutzen und die im Beweisterm keine Spur
hinterlassen (ein erster Bau ohne solche Lemmas scheiterte): `C425.lin_apply`, `C425.inclW_apply`,
`T425.rebase_alpha`, `ThreeThree.ell_apply`, `ThreeThreeA.extL_apply`,
`Upper4x2x5.intForm_apply`, `PlusOne.fv_apply_apply`.

## Zeilen vorher und nachher

| | Dateien | Zeilen |
| --- | ---: | ---: |
| Importabschluss alt (`erkundung/`, ohne Aussagen-Dateien) | 70 | 23 544 |
| alte Aussagen-Dateien (`BundleStatements`, `PlusOneStatements`, `ThreeThreeFiveStatements`) | 3 | 305 |
| neues Paket, Bauliste (62 Dateien + Lösungsdatei) | 63 | 21 680 |
| neue Aussagen-Datei `PlusOneFamilyStatements.lean` | 1 | 137 |
| neues Paket gesamt | 64 | 21 817 |

Größte Datei: `N4Branch.lean` mit 860 Zeilen. Jede Datei beginnt mit `module`.

## Aussagen-Datei, Lösungsdatei, Comparator, Abgleich

- `PlusOneFamilyStatements.lean`: 137 Zeilen, importiert nur Mathlib mit genau den Importen von
  `lean/MatMulRank/Definitions.lean`; der Block zwischen `BEGIN SHARED DEFINITIONS` und
  `END SHARED DEFINITIONS` ist zeichengleich mit `lean/MatMulRank/Definitions.lean` (per Skript
  geprüft). Jeder der fünf Sätze nennt im Docstring Bereich und Körperbedingung; der Modulkopf
  enthält dieselbe Übersicht als Tabelle.
- `PlusOneFamilySolution.lean`: 119 Zeilen, `MatMulRank.Definitions` und `MatMulRank.Solution`
  wie bisher, Brücke `MatMulRank.tensorRank_eq_yangBounds`, keine neue Brücke.
- `comparatorPlusOneFamily.json`: Aussagen-Modul `YangBounds.PlusOneFamilyStatements`,
  Lösungsmodul `YangBounds.PlusOneFamilySolution`, die fünf Satznamen, erlaubte Axiome `propext`,
  `Quot.sound`, `Classical.choice`. Comparator selbst wurde nicht ausgeführt.
- Aussagen-Abgleich (`paket-plus-eins-aussagen-abgleich.txt`): `#check @MatMulRank.<Satz>` mit
  `pp.all` in drei Umgebungen, dann `diff`. Ergebnis für alle fünf Sätze: alt = neu und
  neu = Lösung zeichengleich (0 Zeilen `diff`). „Alt“ ist die bisherige Aussagen-Datei, für
  `plus_one_bundle` und `rank_four_two_five_eq_32` (keine Aussagen-Datei vorhanden) die bisherige
  Lösungsdatei.

## `#print axioms`

Lokal (Bau der Bauliste, Ausgabe der `#print axioms`-Zeilen in `PlusOneFamilySolution.lean`):

```
'MatMulRank.yang_plus_one_all' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.stapleton_plus_one_all' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.plus_one_bundle' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.three_three_plus_one_ge_five' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.rank_four_two_five_eq_32' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Lokal mit dem Skript des Workflows: `SORRY-COUNT|0`,
`AXIOM-SUMMARY|theorems=1968|nonstandard=0`. Kein `native_decide` (nur in einem Kommentar
erwähnt), kein `axiom`, kein `sorry` außerhalb der Aussagen-Datei.

## Actions-Lauf

Workflow `Lean build (erkundung n2n)` (`.github/workflows/erkundung-n2n.yml`), Lauf 49918329263
(<https://github.com/Justus42/matmul-rank-n2m/actions/runs/49918329263>), Ereignis `pull_request`
zu #1427, Kopf des Zweigs `0d4c5dd0c03cabd354f6ad8adf509593bb3d851d`, gebaut als Merge-Commit
`0461f258bcd17b7cff118f15782e109b794f43c9` mit `main`. Alle sechs Matrixeinträge (`paket-quadrat`,
`paket-rechteck`, `paket-n4`, `paket-425`, `paket-stapleton`, `paket-plus-eins`) mit Ergebnis
`success`; die alten Pakete bauen damit unverändert weiter.

Job `Build paket-plus-eins and report axioms` (153849938035), 22:14–22:19 UTC:

```
module list: erkundung/stufe17-vorbereitung/lean/paket-plus-eins-module.txt sha256 52268e28430f4d80a4344f8b3a016360bf3ec6b007739dadaa504c14122b3e37
63 Dateien kopiert (STAGE … COPIED)
Build completed successfully (4741 jobs).
SORRY-COUNT|0
AXIOM-SUMMARY|theorems=1968|nonstandard=0
info: YangBounds/PlusOneFamilySolution.lean:115:0: 'MatMulRank.yang_plus_one_all' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/PlusOneFamilySolution.lean:116:0: 'MatMulRank.stapleton_plus_one_all' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/PlusOneFamilySolution.lean:117:0: 'MatMulRank.plus_one_bundle' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/PlusOneFamilySolution.lean:118:0: 'MatMulRank.three_three_plus_one_ge_five' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/PlusOneFamilySolution.lean:119:0: 'MatMulRank.rank_four_two_five_eq_32' depends on axioms: [propext, Classical.choice, Quot.sound]
AXIOM-RESULT|YangBounds.PlusOneFamilySolution|MatMulRank.plus_one_bundle|propext,Classical.choice,Quot.sound|STANDARD
AXIOM-RESULT|YangBounds.PlusOneFamilySolution|MatMulRank.rank_four_two_five_eq_32|propext,Classical.choice,Quot.sound|STANDARD
AXIOM-RESULT|YangBounds.PlusOneFamilySolution|MatMulRank.stapleton_plus_one_all|propext,Classical.choice,Quot.sound|STANDARD
AXIOM-RESULT|YangBounds.PlusOneFamilySolution|MatMulRank.three_three_plus_one_ge_five|propext,Classical.choice,Quot.sound|STANDARD
AXIOM-RESULT|YangBounds.PlusOneFamilySolution|MatMulRank.yang_plus_one_all|propext,Classical.choice,Quot.sound|STANDARD
```

Die Aussagen-Datei steht nicht in der Bauliste (sie enthält `sorry`); der Workflow baut sie nicht.
Ihr Bau und der Aussagen-Abgleich liefen lokal (Abschnitt oben). Der Bericht selbst kam nach dem
Lauf als eigener Commit dazu; er ändert keine Datei der Bauliste.

## Stand

- Ziel 1 (Bestandsaufnahme): vollständig.
- Ziel 2 (Paket): geliefert. Nicht gemacht: Modulköpfe und Docstrings der übernommenen Dateien
  nennen weiter ihr altes Paket und teils entfernte Sätze (geändert nur bei `kerR`). Die Kopien aus
  `paket-n4` in `paket-stapleton` mit anderem Typ bleiben getrennt (siehe oben).
- Ziel 3 (Aussagen-Datei, Lösungsdatei, Comparator-Konfiguration, Abgleich): geliefert.
- Ziel 4 (Actions): Workflow `.github/workflows/erkundung-n2n.yml` um den Matrixeintrag
  `paket-plus-eins` (Listenordner `stufe17-vorbereitung/lean`) erweitert, dazu die beiden
  Pfadauslöser für das neue Paket. Gewählt wurde dieser Workflow, weil er die Quellpakete
  (`paket-quadrat` bis `paket-stapleton`) als Matrix baut; `erkundung-pakete.yml` hat keine Matrix
  und ist auf `paket-a9` festgelegt.
- Nichts unter `lean/` geändert; alle bisherigen Pakete unverändert.
- Verbrauch: eine Sitzung von etwa einer halben Stunde Wanduhr (ab 21:52 UTC), keine Subagenten, keine
  Fremdmodell-Anfragen.

## Kopfkommentare

Auftrag: `erkundung/stufe17-vorbereitung/auftrag-opus-kopfkommentare.md`. Gelesen wurden nur
`CLAUDE.md`, der Auftrag, dieser Bericht, die Dateien unter
`erkundung/stufe17-vorbereitung/lean/paket-plus-eins/` und für Bau und Actions der Workflow
`.github/workflows/erkundung-n2n.yml`. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` wurden nicht gelesen.

### Lesestand

- Erster Commit auf `main` (Erst-Eltern-Linie), der den Auftrag enthält:
  `2b786f73e7b022dd7d963f1538e2cfb9e0579e65` (Merge von #1429). Der Auftrag selbst entstand in
  `752e665d80c41a2fba685e9c1ccd03deacb81453` („Zwei Auftraege an Claude Code: Kopfkommentare und
  Roentgenbild“). Dieser Commit liegt auf dem Zweig von #1429 und enthält das Paket noch nicht.
- Gearbeitet auf `2b786f73`, Zweig `claude/kopfkommentare-plus-eins`, Pull Request #1430.

### Was geändert wurde

Nur Kommentare und Docstrings (`/-! … -/`, `/-- … -/`, `--`) in den 64 `.lean`-Dateien des
Pakets. `comparatorPlusOneFamily.json`, Bauliste und Abgleich sind unverändert. Jede Datei beginnt
weiter mit `module`. Die größte Datei hat jetzt 868 Zeilen (`N4Branch.lean`).

1. **Kopf jedes Moduls.** In den 62 übernommenen Dateien wurde der Satz „Exploration package
   `erkundung/…/paket-…/` … no status“ per Skript ersetzt. An seiner Stelle stehen drei Absätze:
   - „Package `paket-plus-eins` …, outside the project stages, not checked, no status.“
   - „Role in this package: …“: was das Modul liefert und welche Datei des Pakets es braucht
     (aus den `import`-Zeilen). Dazu die Endsätze, für die es gebraucht wird (Spalte „gebraucht
     für“ der Tabelle oben).
   - „Origin: `erkundung/…/paket-…/<Datei>.lean` (stage … there)“. Dieser Absatz sagt auch, dass
     Deklarationen in der Aufräumrunde entfernt wurden und dass Quellen, Pläne, Aufträge und
     Stufennamen darunter die Herkunft meinen.

   Aus den Titeln wurde die Stufenangabe des alten Pakets entfernt („, stage E3:“ → „:“).
   `PlusOneFamilyStatements.lean` und `PlusOneFamilySolution.lean` bekamen ebenfalls einen
   Rollenabsatz. Ihre Liste der früheren Aussagen- und Lösungsdateien ist jetzt als Herkunft
   gekennzeichnet („files of earlier packages, not part of this package“). In der
   Aussagen-Datei änderte sich nur der Kommentar vor `## The notion`; der Block der gemeinsamen
   Definitionen blieb unverändert.
2. **Verweise auf entfernte Deklarationen.** Ein Skript hat alle Kommentare gegen die Liste
   „Entfernte Deklarationen“ dieses Berichts und gegen die entfallenen Dateien geprüft. Jeder
   Treffer wurde von Hand behandelt: Er wurde gestrichen, auf die verbliebene Deklaration
   umgestellt oder ausdrücklich als Herkunft markiert („of the origin … removed in the clean-up
   round“). Betroffen sind die Abschnitte „Main results“ bzw. „Results“ in `A425`,
   `Bilinear425`, `C425Satz`, `E425End`, `E425Profile`, `N4Barrier`, `N4Coupling`, `N4Defect`,
   `N4Large`, `N4Pencil`, `N4Quotient`, `PlusOneBarrier`, `PlusOneBasis`, `PlusOneExclusion`,
   `PlusOneFrame`, `PlusOneLast`, `RectEnd`, `SquareEnd`, `T425Transfer`, `ThreeThreeClosure`,
   `ThreeThreeLemmaA`, `ThreeThreeLemmaB`, `ThreeThreeLinkA`, `ThreeThreeLinkC`,
   `ThreeThreeSmall`, `Z425` und `Z425Alg`. In `ThreeThreeSmall` wurden außerdem zwei
   Docstrings angepasst (`lemmaA_33_of_alg_five`, `arith_five`).

   Der Kopf von `PlusOneNormal.lean` ist neu geschrieben. Die Datei enthält nur noch die
   Variablen `Var d a`, die generischen Matrizen `matS`, `matT`, die Abbildung `lmap` und drei
   Hilfslemmas. Die Normalisierung (`exists_normalized`) ist entfernt, der alte Kopf beschrieb
   sie aber noch als Ergebnis.

   Nach der Änderung findet das Skript keinen Verweis auf eine entfernte Deklaration oder Datei
   mehr, der nicht als Herkunft gekennzeichnet ist. `Kbar`, `finrank_Kbar` und `exists_normalized`
   in `SquareEquality`, `RectEquality` und `PlusOneNormal` meinen die gleichnamigen Sätze von
   `YangN4Haupt` im Hauptbaum, die es weiter gibt.

Geänderte Dateien (alle unter `erkundung/stufe17-vorbereitung/lean/paket-plus-eins/`): `A425`,
`Bilinear425`, `C425End`, `C425Koszul`, `C425Satz`, `E425End`, `E425Profile`, `N4Barrier`,
`N4Basis`, `N4Branch`, `N4Coupling`, `N4Defect`, `N4Large`, `N4Pencil`, `N4Quadric`,
`N4Quotient`, `N4Relation`, `N4Short`, `N4Small`, `PlusOneBarrier`, `PlusOneBasis`,
`PlusOneBudget`, `PlusOneDual`, `PlusOneEnd`, `PlusOneExclusion`, `PlusOneFamilySolution`,
`PlusOneFamilyStatements`, `PlusOneFrame`, `PlusOneGeneric`, `PlusOneLast`, `PlusOneNormal`,
`PlusOneQuadric`, `PlusOneSlice`, `RectChain`, `RectEnd`, `RectEquality`, `RectFamily`,
`RectGeneric`, `RectKern`, `SquareEnd`, `SquareEquality`, `SquareGeneric`, `SquareKern`,
`SquareSymm`, `T425Generic`, `T425Rebase`, `T425Transfer`, `T425Transporter`,
`ThreeThreeBalance`, `ThreeThreeChain`, `ThreeThreeClosure`, `ThreeThreeDichotomy`,
`ThreeThreeEquality`, `ThreeThreeHalf`, `ThreeThreeLemmaA`, `ThreeThreeLemmaB`,
`ThreeThreeLinkA`, `ThreeThreeLinkB`, `ThreeThreeLinkC`, `ThreeThreeRowsOne`,
`ThreeThreeSmall`, `Upper4x2x5`, `Z425`, `Z425Alg` (je `.lean`; 64 Dateien). Neu:
`erkundung/stufe17-vorbereitung/kopfkommentare/strip_comments.py`, `vergleich.sh`,
`ausgabe-vergleich.txt`.

Nicht geändert: die Verweise auf Prosaquellen, Pläne und Aufträge unter `erkundung/`. Sie
liegen außerhalb des Pakets, sind aber durch den Origin-Absatz als Herkunft gekennzeichnet.
Ebenso die Verweise auf Module des Hauptbaums (`YangN4Haupt`, `SatzC444Kern` u. a.), die das
Paket importiert.

### Nachweis, dass sich kein Code geändert hat

`kopfkommentare/strip_comments.py` entfernt aus einer Lean-Datei alle `--`-Zeilenkommentare und
alle geschachtelten `/- … -/`-Blöcke, also auch Docstrings und Modul-Docstrings.
Zeichenketten `"…"` werden dabei unverändert übernommen. Danach werden Leerzeichen am Zeilenende
und leere Zeilen gestrichen. `kopfkommentare/vergleich.sh <alt> <neu>` wendet das auf jede
`.lean`-Datei des Pakets in beiden Fassungen an. Andere Dateien übernimmt es unverändert. Dann
ruft es `diff -r` auf. Gegenprobe: Ein geändertes Codezeichen in `C425End.lean` erzeugt eine
`diff`-Zeile.

Ausgabe (`kopfkommentare/ausgabe-vergleich.txt`, alt = `2b786f73`, neu = Kopf des Zweigs mit
allen Lean-Änderungen):

```
old: 2b786f73e7b022dd7d963f1538e2cfb9e0579e65  new: e0e3aaf8cb424a17bc8c2599ae656791ac35cb13
files old: 65  files new: 65
files with changed text (comments included): 64
DIFF-OHNE-KOMMENTARE|leer
```

Das `diff` ist leer.

### Actions-Lauf

Workflow `Lean build (erkundung n2n)`, Lauf 49924512182
(<https://github.com/Justus42/matmul-rank-n2m/actions/runs/49924512182>), Ereignis
`pull_request` zu #1430. Kopf des Zweigs ist `e0e3aaf8cb424a17bc8c2599ae656791ac35cb13`, gebaut
als Merge-Commit `64c6aa0ff9a2f8d852d6a7ee7bb35a04038ab480` mit `main`. Alle sechs
Matrixeinträge enden mit `success`. Job `Build paket-plus-eins and report axioms`
(153871641196), 22:47–22:52 UTC:

```
module list: erkundung/stufe17-vorbereitung/lean/paket-plus-eins-module.txt sha256 52268e28430f4d80a4344f8b3a016360bf3ec6b007739dadaa504c14122b3e37
63 Dateien kopiert
Build completed successfully (4741 jobs).
SORRY-COUNT|0
AXIOM-SUMMARY|theorems=1968|nonstandard=0
```

Die 1 970 Zeilen `AXIOM-RESULT|…`, `AXIOM-SUMMARY|…` und `SORRY-COUNT|…` dieses Jobs sind
sortiert zeichengleich mit denen des Laufs 49918329263 (Job 153849938035, Aufräumrunde).
Geprüft wurde das mit `diff`. Die `AXIOM-SUMMARY` ist also unverändert. Dieser Bericht kam nach
dem Lauf als eigener Commit dazu und ändert keine Datei der Bauliste.

### Verbrauch

Eine Sitzung von knapp einer Stunde Wanduhr. Keine Subagenten, keine Fremdmodell-Anfragen. Lokal
wurde nicht gebaut; gebaut hat nur Actions.
