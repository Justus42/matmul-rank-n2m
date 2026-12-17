# Auftrag S17-03 (Stufe 17): Prüfer, Aussagen-Abgleich

Du bist Prüfer nach Protokoll Abschnitt 4. Du liest nur diese Dateien:

1. `CLAUDE.md`;
2. von `PROTOKOLL.md` nur Abschnitt 5;
3. `lean/MatMulRank/ChallengePlusOne.lean` im Stand von Commit `de3243397a61acbfdafc49cc6d29635982492a3f`. Prüfe zuerst, dass die SHA-256 der Datei `948fe942150184bd5b6b5220ff8ea253e04165508137e85b69583ca9771300bc` ist. Weicht sie ab, brich ab und melde es;
4. `lean/MatMulRank/Definitions.lean` auf `main`.

Alles andere ist für dich gesperrt, ausdrücklich auch `STATUS.md`, `LOG.md`, `pruefvermerke/` (außer deiner eigenen Ablage), `archiv/`, `erkundung/` und die Lösungsdatei.

## Behauptete Aussagen

R_K(⟨n,p,m⟩) ist der Tensorrang der Matrixmultiplikation einer n×p- mit einer p×m-Matrix über dem Körper K: die kleinste Zahl von Produkten eines bilinearen Verfahrens. Jede Bedingung an K ist eine Hypothese des Satzes, keine Instanz.

1. `yang_plus_one_all`: Für jeden Körper K und alle natürlichen Zahlen n, m mit 4 ≤ n ≤ m gilt (n + 2)m + n − 2 ≤ R_K(⟨n,2,m⟩).
2. `stapleton_plus_one_all`: Für jeden Körper K und alle n, p, m mit 4 ≤ n ≤ m und p ≥ 3 gilt (n + p)m + n − 1 ≤ R_K(⟨n,p,m⟩).
3. `plus_one_bundle`: Für jeden Körper K und alle n, p, m mit 4 ≤ n ≤ m und p ≥ 2 gilt (n + p)m + n − 2 + [p ≥ 3] ≤ R_K(⟨n,p,m⟩). Dabei ist [p ≥ 3] gleich 1 für p ≥ 3 und 0 sonst.
4. `three_three_plus_one_ge_five`: Für jeden Körper K und jedes m ≥ 5 gilt 6m + 2 ≤ R_K(⟨3,3,m⟩).
5. `rank_four_two_five_eq_32`: Für jeden Körper K mit 2 ≠ 0 in K gilt R_K(⟨4,2,5⟩) = 32.

## Aufgabe

Urteile über jeden der fünf Sätze für sich, ob der Lean-Satz in der Datei die behauptete Aussage ist. Prüfe dabei:
- das Format und die Reihenfolge der Dimensionen;
- den Körper;
- die Hypothesen;
- jede Zahl;
- die Lesart von `-` über ℕ;
- die Lesart von `if … then 1 else 0`.

Prüfe außerdem:
- dass der Definitionsblock zeichengleich mit `Definitions.lean` ist;
- dass nirgends eine Annahme an die Charakteristik als Instanz steht;
- ob eine Aussage leer oder trivial wahr sein könnte, zum Beispiel über die Konvention `sInf ∅ = 0` oder über abgeschnittene Subtraktion.

## Ablage

`pruefvermerke/s17-aussagenabgleich-pruefer.md`. Darin steht je Satz „bestätigt“ oder „nicht bestätigt“, jeweils mit Begründung, dazu deine Leseliste und alles, was dir eingeblendet wurde. Den Status setzt Justus.

Zweig aus `main`, Pull Request an `main`, Titel beginnt mit „S17-03“. Keine Fremdmodelle, keine Subagenten.
