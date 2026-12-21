# Auftrag S18-04 (Stufe 18): Prüfer, Aussagen-Abgleich

Du bist Prüfer nach Protokoll Abschnitt 4. Du liest nur diese Dateien:

1. `CLAUDE.md`;
2. von `PROTOKOLL.md` nur Abschnitt 5;
3. `lean/MatMulRank/ChallengeRankNine.lean` im Stand von Commit `8eb2e64a4a8f6723b4b3778af101e0f9463a515d`. Prüfe zuerst, dass die SHA-256 der Datei `138f0a641819f5a5d28b9e368e58586fff84a1773bf8c5bd49d6c905f8c8ca63` ist. Weicht sie ab, brich ab und melde es;
4. `lean/MatMulRank/Definitions.lean` auf `main`.

Alles andere ist für dich gesperrt, ausdrücklich auch `STATUS.md`, `LOG.md`, `pruefvermerke/` (außer deiner eigenen Ablage), `archiv/`, `erkundung/` und die Lösungsdatei.

## Behauptete Aussage

R_K(⟨n,p,m⟩) ist der Tensorrang der Matrixmultiplikation einer n×p- mit einer p×m-Matrix über dem Körper K: die kleinste Zahl von Produkten eines bilinearen Verfahrens.

1. `rank_three_two_nine_eq_45_all`: Für jeden Körper K gilt R_K(⟨3,2,9⟩) = 45.

## Aufgabe

Urteile, ob der Lean-Satz in der Datei die behauptete Aussage ist. Prüfe dabei:
- das Format und die Reihenfolge der Dimensionen;
- den Körper und dass es keine Hypothese außer `[Field K]` gibt;
- jede Zahl.

Prüfe außerdem:
- dass der Definitionsblock zeichengleich mit `Definitions.lean` ist;
- dass nirgends eine Annahme an die Charakteristik als Instanz steht;
- ob die Aussage leer oder trivial wahr sein könnte, zum Beispiel über die Konvention `sInf ∅ = 0`.

## Ablage

`pruefvermerke/s18-aussagenabgleich-pruefer.md`. Darin steht „bestätigt“ oder „nicht bestätigt“ mit Begründung, dazu deine Leseliste und alles, was dir eingeblendet wurde. Den Status setzt Justus.

Zweig aus `main`, Pull Request an `main`, Titel beginnt mit „S18-04“. Keine Fremdmodelle, keine Subagenten.
