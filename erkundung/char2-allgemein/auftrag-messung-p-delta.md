Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Messung von p_λ und δ_T

Modell: Opus, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Rückfragen an Justus. Keine Subagenten, keine Fremdmodelle, keine neuen Beweise, keine Änderung an Lean-Dateien.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/chatgpt-kernungleichung.md` (Definitionen: Dreieckszeuge (3)–(4), D_* in (8), σ und p_λ in (11)–(15), Identität (18), Schranken (19), (20), (22))
- `erkundung/char2-allgemein/bestandsaufnahme.md` (Defekte v, g, d, e, h*, n, s, x; §3 und §6)
- Lean-Definitionen nur zum Nachschlagen: `erkundung/steigung-150-31/lean/paket-2/SlopeBrentMoving.lean`, `paket-3/SlopeQuadratic.lean`, `paket-11/SlopeHasse.lean`
- Vorhandene Messwerkzeuge: `erkundung/defektprofile/messlauf.py`, `erkundung/defektklassifikation/`, `erkundung/astra-lage-2/test/rangsatz.py`. Baue auf ihnen auf, statt Räume neu zu erfinden.

## Ziel

An echten Zerlegungen ⟨3,2,m⟩ mit **d ≥ 1** messen, wie groß p_λ = dim P(b₀W_λ) und δ_T = dim D_* sind, und ob sie mit x wachsen. Das entscheidet, welcher Beweisweg in Charakteristik 2 lohnt: ein konstanter oder linear beschränkter Wert stützt den Weg, ein unbeschränkter Wert widerlegt ihn als Strategie.

## Schritte

1. **Datenquellen.** Welche Zerlegungen mit d ≥ 1 liefern die vorhandenen Werkzeuge (Hopcroft–Kerr-Verfahren, gescherte Rahmen, Ketten, Defektprofile)? Liste sie mit m, r, x und Körper.
2. **Positivkontrollen, bevor gemessen wird:**
   - Bei d = 0 mit FE muss σ = 0 und p_λ = 0 gelten (Paket 11).
   - Identität (18) und die Kopplung (5) des Dreieckszeugen müssen an jeder gemessenen Zerlegung exakt gelten.
   - In Charakteristik ≠ 2 muss die alte Kernschranke `quadratic_kernel_bound` an denselben Daten halten.
   Scheitert eine Kontrolle, nicht weiter messen, sondern berichten, wo.
3. **Messung.** Für jede Zerlegung mit d ≥ 1 und eine gute Richtung λ: (m, r, x, v, g, d, e, h*, n, s, ε, ν, σ, p_λ, δ_T), dazu der Effektivzusatz K_eff aus (24). Prüfe (19), (20) und (22) an jedem Datensatz; jede Verletzung ist ein Fehler im Code oder in der Herleitung und wird gemeldet.
4. **Körper.** GF(2^k) (Hauptfall) und zum Vergleich ein großer Primkörper. Exakte Arithmetik, keine Gleitkommazahlen.
5. **Auswertung.** Maximum von p_λ, δ_T und K_eff je x; Tabelle und kurze Einschätzung, ob p_λ ≤ C·x + B und δ_T ≤ 3 an den Daten plausibel sind.

## Grenzen

Höchstens zwei Blöcke zu je 30 Minuten. Abbruch bei fehlgeschlagener Positivkontrolle. Liefern die Werkzeuge keine Zerlegungen mit d ≥ 1, berichte das und beschreibe, welche Daten fehlen; erzeuge dann keine Ersatzräume.

## Lieferung

- Bericht `erkundung/char2-allgemein/messung-p-delta.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, Absätze mit den Marken „hergeleitet (Prosa)“, „übernommen (Quelle)“ oder „offen“), Skript `messung-p-delta.py` (Englisch) und Rohdaten als CSV im selben Ordner.
- Ein Zweig, ein Pull Request an `main`. Titel gleich Commit-Betreff, ohne Ziffern, Zahlwörter und Urteil. Nicht ändern: `PROTOKOLL.md`, `CLAUDE.md`, `LOG.md`, `STATUS.md`, `README.md`, `lean/`, `ergebnisse/`, `lit/`.
