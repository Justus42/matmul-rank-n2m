Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Steigung 198/41 über jedem Körper in Lean

Modell: Opus, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Rückfragen an Justus. Keine Subagenten, keine Fremdmodelle.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/chatgpt-omega-defekt.md` (§2 Hauptschluss, §4 Folgerungen) und `pruefung-chatgpt-omega-defekt.md`
- `erkundung/char2-allgemein/chatgpt-kernungleichung.md` §2.4 (Identität (18), s ≤ 2(ε + σ))
- `erkundung/steigung-150-31/lean/paket-12/` (Muster für Challenge, Solution, Bericht, Build) und `paket-11/`
- die in `chatgpt-omega-defekt.md` §0 genannten Lean-Dateien, soweit gebraucht

## Ziel

Neues Paket `erkundung/steigung-150-31/lean/paket-13/` ohne `(2 : K) ≠ 0` und ohne `sorry`:

1. `omega_projection_bound`: im skalierten festen Rahmen dim P(F^Ω) ≤ g + d (Weg: §2.2, Dualität über D = K″^⊥ und D_a).
2. Die Folgen p_λ ≤ g + d, σ ≤ g + 2d und s ≤ 4g + 8d im bewegten Rahmen (Weg: §4.1, Identität (23) und `c_comb_injective`).
3. Hauptsatz für jeden Körper: 198 · m ≤ 41 · R(⟨3,2,m⟩) für alle m (Weg: §4.2 mit DIM2; Rangbrücke wie in den Paketen 8, 9 und 12).

Reihenfolge 1, 2, 3. Gelingt ein Schritt nicht, liefere die erreichten Sätze und beschreibe genau, wo es hängt. Trägt ein Prosa-Schritt nicht, ist das ein Befund und wird berichtet, nicht umgangen.

## Regeln

- Bestehende Dateien unter `lean/` und in den Paketen 1 bis 12 nicht ändern; neue Dateien nur in `paket-13/`.
- Build wie Paket 12 (Lean 4.36.0, dieselbe Mathlib). `#print axioms` für jeden Hauptsatz, nur `propext`, `Classical.choice`, `Quot.sound`. Challenge- und Solution-Datei für den Hauptsatz, Aussagen-Abgleich, Probe über `ZMod 2`.
- Höchstens drei Blöcke zu je 30 Minuten.

## Lieferung

- Lean-Dateien in `paket-13/` (Englisch), Bericht `paket-13/bericht-13.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, Absätze mit den Marken „hergeleitet (Prosa)“, „übernommen (Quelle)“ oder „offen“): Sätze mit Datei und Zeile, Build-Befehl und Ausgabe, Axiome, SHA-256.
- Ein Zweig, ein Pull Request an `main`. Titel gleich Commit-Betreff, ohne Ziffern, Zahlwörter und Urteil. Nicht ändern: `PROTOKOLL.md`, `CLAUDE.md`, `LOG.md`, `STATUS.md`, `README.md`, `lean/`, `ergebnisse/`, `lit/`.
