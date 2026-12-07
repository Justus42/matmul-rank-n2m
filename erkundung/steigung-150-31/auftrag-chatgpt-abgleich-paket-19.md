Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Aussagen-Abgleich zu Lean-Paket 19 (Bündel Yang + 1 ab m = 12 und Steigung 1647/340)

Abgleich einer Lean-Fassung von Claude Code durch ein Modell einer anderen Familie. Ergebnis als neue Datei `chatgpt-abgleich-paket-19.md`; Justus legt sie ab. Kein Lean-Lauf nötig. Lies auf `main`, nachdem PR #620 gemergt ist.

## Gegenstand

`erkundung/steigung-150-31/lean/paket-19/`: `ChallengeBundle.lean`, `SolutionBundle.lean`, `YangPlusOneBundle.lean`, `comparatorBundle.json`, `bericht-19.md`.

Gemeint sind zwei Aussagen, beide für jeden Körper K, ohne Voraussetzung an die Charakteristik:
- **(Y)** Für jedes m ≥ 12 braucht jedes bilineare Verfahren für das Produkt einer 3×2- mit einer 2×m-Matrix über K mindestens (24m + 7)/5 Multiplikationen, also 24m + 7 ≤ 5·R_K(⟨3,2,m⟩).
- **(S)** Für jedes m gilt 1647·m ≤ 340·R_K(⟨3,2,m⟩).

R_K(⟨3,2,m⟩) ist die kleinste Länge eines bilinearen Verfahrens über K.

## Kontrollpunkte

1. **Aussagen:**
   - Sagen `rank_three_two_yang_plus_one` und `rank_three_two_slope_1647_340` in `ChallengeBundle.lean` genau (Y) und (S), nicht mehr und nicht weniger?
   - Achte auf Quantoren, die Voraussetzung `12 ≤ m`, die Reihenfolge der Formate (3, 2, m) und darauf, dass Division und Rundung nicht in die Aussage geraten.
   - Ist die Aussage für m < 12 bzw. m = 0 sinnvoll oder leer, und ist das so gewollt?
2. **Definitionen:** Ist der Block zwischen `BEGIN` und `END SHARED DEFINITIONS` gleich dem in `lean/MatMulRank/Definitions.lean`? Beschreiben `BilinearAlgorithm` und `tensorRank` dort wirklich den Tensorrang der Matrixmultiplikation ⟨3,2,m⟩ (Formate, Indizes, Infimum über eine nichtleere Menge)?
3. **Lösung:** Beweist `SolutionBundle.lean` dieselben Aussagen unter denselben Namen? Stimmt `comparatorBundle.json` mit beiden Namen und den drei zugelassenen Axiomen?
4. **Fallunterscheidung:** Trägt die Fallunterscheidung nach m mod 5 in `YangPlusOneBundle.lean` jedes m ≥ 12? Prüfe für jeden Zweig, dass die Voraussetzungen des aufgerufenen Satzes erfüllt sind. Zitiere dazu die Satzköpfe der Bausteine wörtlich, mit Datei und Zeile:
   - `lower_bound_yang_plus_one_four_mod_five` (`paket-12/YangPlusOneAnyChar.lean`)
   - `lower_bound_yang_plus_one_seventeen_all` (`paket-14/SlopeTwentyOne.lean`)
   - `lower_bound_yang_plus_one_fifteen` (`paket-15/SlopeFifteen.lean`)
   - `lower_bound_yang_plus_one_sixteen_any` (`paket-16/SlopeSixteenCharTwoWzeroR1.lean`)
   - `lower_bound_family` und `lower_bound_family3` (`lean/MatMulRank/SolutionFamily.lean`, `SolutionFamily3.lean`)
   - `lower_bound_slope_1647_340` (`paket-18/SlopePairSpace.lean`)
   Rechne die Umrechnung zwischen 24k + 11 bzw. 24k + 16 und 24m + 7 nach.
5. **Bericht:** Stimmen die Angaben in `bericht-19.md` zu Satzzeilen, Dateien und Import-Abschluss mit den Dateien überein?

Die Beweise der Bausteine selbst gehören nicht zum Auftrag.

## Lies

- `erkundung/steigung-150-31/lean/paket-19/` (alles)
- `lean/MatMulRank/Definitions.lean`, `lean/MatMulRank/Solution.lean` (nur `tensorRank_eq_yangBounds`), `lean/MatMulRank/SolutionFamily.lean`, `lean/MatMulRank/SolutionFamily3.lean`
- Die Satzköpfe aus Kontrollpunkt 4 in ihren Dateien
- `erkundung/stufe14-vorbereitung.md` §1 und §2

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Je Kontrollpunkt ein Urteil: stimmt überein, stimmt mit Abweichung (welche, und ob sie stört) oder stimmt nicht.
- Zitiere Lean-Satzköpfe wörtlich, mit Datei und Zeile.
