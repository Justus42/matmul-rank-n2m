# Auftrag S16-03 (Stufe 16): Prüfer, Aussagen-Abgleich

Du bist Prüfer nach Protokoll Abschnitt 4. Du liest nur diese Dateien:

1. `CLAUDE.md`
2. von `PROTOKOLL.md` nur Abschnitt 5
3. `lean/MatMulRank/ChallengePappus.lean` im Stand von Commit `be22c616ed00c109f37d3a317a8a116d26277156`. Prüfe zuerst, dass die SHA-256 der Datei `d4e7ece30c3afd5ee46348b7af9115152e5a39e401fd008f8e03546e68251bd8` ist. Weicht sie ab, brich ab und melde es.
4. `lean/MatMulRank/Definitions.lean` auf `main`

Alles andere ist für dich gesperrt, ausdrücklich auch `STATUS.md`, `LOG.md`, `pruefvermerke/` (außer deiner eigenen Ablage), `archiv/`, `erkundung/` und die Lösungsdatei.

## Behauptete Aussagen

Gilt für die Aussagen 1 bis 9:

- K ist ein Körper.
- R(m) ist der Tensorrang der Matrixmultiplikation ⟨3,2,m⟩ über K: das Produkt einer 3×2- mit einer 2×m-Matrix, bilineare Verfahren, kleinste Zahl von Produkten.
- H ist die Bedingung „K hat ein Element außer 0 und 1“.
- Jede Bedingung an K ist eine Hypothese des Satzes, keine Instanz.

1. `rank_16`: Für jeden Körper gilt R(16) = 79.
2. `ranks_13_to_15`: Unter H gilt R(13) = 64, R(14) = 69 und R(15) = 74.
3. `upper_floor16`: Für jeden Körper und jedes m ≥ 3 gilt R(m) ≤ 5m − ⌊m/16⌋.
4. `upper_floor25`: Unter H gilt für jedes m ≥ 3 R(m) ≤ 5m − ⌊2m/25⌋.
5. `lower_all`: Für jeden Körper und jedes m gilt 165m ≤ 34R(m).
6. `lower_ne_two`: Ist 2 ≠ 0 in K, gilt für jedes m 1626m ≤ 335R(m).
7. `rank_25_bounds`: Unter H gilt 122 ≤ R(25) ≤ 123.
8. `rank_99_bounds`: Unter H gilt 481 ≤ R(99) ≤ 486.
9. `limit_bounds`: Für jeden Körper konvergiert R(m)/m gegen ein L mit 165/34 ≤ L ≤ 79/16. Ist 2 ≠ 0 in K, gilt zusätzlich 1626/335 ≤ L. Unter H gilt zusätzlich L ≤ 54/11.

## Aufgabe

Urteile über jeden der neun Sätze für sich, ob der Lean-Satz in der Datei die behauptete Aussage ist. Prüfe dabei:

- das Format;
- den Körper;
- die Hypothesen;
- jede Zahl;
- die Lesart von `-` und `/` über ℕ;
- `Tendsto` und den Grenzwert.

Prüfe außerdem, dass der Definitionsblock zeichengleich mit `Definitions.lean` ist und dass nirgends eine Annahme an die Charakteristik als Instanz steht. Achte auch darauf, ob eine Aussage leer oder trivial wahr sein könnte, zum Beispiel über die Konvention `sInf ∅ = 0`.

## Ablage

`pruefvermerke/s16-aussagenabgleich-pruefer.md`. Darin steht je Satz „bestätigt“ oder „nicht bestätigt“, jeweils mit Begründung, dazu deine Leseliste und alles, was dir eingeblendet wurde. Den Status setzt Justus. Zweig aus `main`, Pull Request an `main`, Titel beginnt mit „S16-03“. Keine Fremdmodelle, keine Subagenten.
