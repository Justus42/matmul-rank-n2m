Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Bestandsaufnahme der Voraussetzung 2 ≠ 0

Modell: Opus, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Rückfragen an Justus. Keine Subagenten, keine Fremdmodelle, keine neuen Beweise, keine Änderung an Lean-Dateien.

## Lies

- `CLAUDE.md`, `README.md` (Tabelle der Sätze mit Charakteristik-Spalte)
- Lean unter `erkundung/steigung-150-31/lean/` (Pakete 2 bis 11) und `erkundung/steigung-bauplan/` (Pakete a, e, f)
- `erkundung/steigung-150-31/lean/paket-11/bericht-11.md`
- `erkundung/astra-lage-10/openrouter/astra-char2-k52.md` (wo die 2 eingeht)
- `erkundung/fable-char2/chatgpt-41-char2-hasse-lesung.md` (T-17′, T-18, T-42)

## Ausgangslage

Nach einer Durchsicht der Signaturen stammt jede Voraussetzung `hTwo : (2 : K) ≠ 0` aus zwei Stellen:

- **W1:** `mem_of_two_smul_mem` in `SlopeBrentMoving.lean`, verwendet von `moving_second_brent_range` und `moving_second_direction_range` (T-18), weiter in `moving_brent_pair_bound`, `moving_direction_pair_bound`, `moving_rank_bounds`. Teilersatz vorhanden: Paket 11 (zweite Hasse-Ableitung) gibt ohne 2 ≠ 0 nur w(ker u) ⊆ S ∩ U statt des Bildes von u.
- **W2:** `quadratic_witness_injective` und `quadratic_kernel_bound` in `SlopeQuadratic.lean` (Diagonale von `symmSix`), weiter in `quadratic_dimension_budget`, `quadratic_kernel_inequality`, `moving_joint_budget`, `quadratic_master`.

Prüfe diese Aussage zuerst. Gibt es eine dritte Stelle, nenne sie.

## Aufgaben

1. **Abhängigkeitsbaum.** Für jeden Hauptsatz mit `hTwo` (⟨3,2,9⟩, ⟨3,2,20⟩, Steigung 606/125, eins über Yang für m ≥ 17, m = 12 und 13, Steigung aus `steigung-bauplan/paket-f`): Welche von W1, W2 braucht er, über welche Zwischensätze (Datei und Zeile)?
2. **Was an der Stelle verbraucht wird.** Für jede Verwendung von W1 und W2: welche Ungleichung oder Inklusion fließt weiter, und gegen welche Zahl wird sie am Ende verglichen?
3. **Reserve-Tabelle.** Rechne für jeden Hauptsatz nach, was übrig bleibt, wenn
   - W1 nur die Hasse-Fassung (S ∩ U) liefert,
   - W2 um c = 1, 2, 3 Dimensionen schwächer ausfällt (Kernschranke + c),
   - beides zugleich gilt.
   Ergebnis je Zeile: hält unverändert / hält mit schwächerer Konstante (welche, zum Beispiel kleinere Steigung oder größeres Mindest-m) / bricht. Arithmetik per Skript, nicht im Kopf.
4. **Vorlage ⟨3,2,14⟩.** `SmallRanksAnyChar.lean` gilt für jeden Körper. Beschreibe kurz, wie dort W1 und W2 umgangen werden, und ob derselbe Kniff bei einem anderen Satz der Tabelle greift.
5. **Empfehlung.** Welche schwache Ersatzaussage für W1 oder W2 würde am meisten Sätze in Charakteristik 2 retten? Formuliere sie als Lean-Kopf (nicht beweisen).

## Grenzen

Höchstens zwei Blöcke zu je 30 Minuten. Jede Aussage mit Datei und Zeile belegen. Wo der Code eine Frage nicht entscheidet, „offen“ schreiben.

## Lieferung

- Bericht `erkundung/char2-allgemein/bestandsaufnahme.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, Absätze mit den Marken „hergeleitet (Prosa)“, „übernommen (Quelle)“ oder „offen“), dazu das Rechenskript unter `erkundung/char2-allgemein/`.
- Ein Zweig, ein Pull Request an `main`. Titel gleich Commit-Betreff, ohne Ziffern, Zahlwörter und Urteil. Nicht ändern: `PROTOKOLL.md`, `CLAUDE.md`, `LOG.md`, `STATUS.md`, `lean/`, `ergebnisse/`, `lit/`.
