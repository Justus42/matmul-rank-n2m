Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Lean-Paket zu C16 und R(⟨3,2,16⟩) ≥ 79

Modell: Opus, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Rückfragen an Justus. Keine Subagenten, keine Fremdmodelle.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/chatgpt-c16.md` (ganz) und `chatgpt-restprofile-15-16.md` (§2.1 Kernabrechnung (16), §3–§5 Restliste von C16)
- `erkundung/char2-allgemein/pruefung-paket-15-c16.md`
- `erkundung/steigung-150-31/lean/paket-15/` (Vorlage, `sixteen_short_profile`, `bericht-15.md`) und `paket-14/`

## Ziele, in dieser Reihenfolge

1. **Allgemeine Kernabrechnung (16):** dim K₂(E) ≤ h* + 3B + 3η − s und 6(n − B) ≤ dim HP₂ + h* + 3B + 3η − s, über jedem Körper.
2. **Restliste von C16** (Vorarbeit §3–§4): die Bedingungen, mit denen C16 auf die Zweige aus §5.2 der Vorarbeit eingeengt wird (B ∈ {3, 4}, die Fälle w = 0 und w = 1, die Sättigung). Wo die Vorarbeit ein Integer-Filter ist, als endliche Fallprüfung.
3. **Ausschluss der Zweige nach `chatgpt-c16.md`:** §2 (B = 4, jede Charakteristik), §3 (Charakteristik ≠ 2), §4 (Charakteristik 2, R = 0), §5 (Charakteristik 2, R = 1). Reihenfolge nach Aufwand frei; Trägerlemmata L1–L3 und die Dreieckskopplung (20) als eigene Sätze.
4. **Hauptsatz:** 24 · 16 + 7 ≤ 5 · R(⟨3,2,16⟩), also R(⟨3,2,16⟩) ≥ 79, über jedem Körper.

Gelingt ein Ziel nicht, liefere die erreichten Sätze und beschreibe genau, wo es hängt. Trägt ein Prosa-Schritt nicht, ist das ein Befund und wird berichtet, nicht umgangen. Ein Teilergebnis, etwa „C16 fällt in Charakteristik ≠ 2“, ist ein eigener Gewinn und wird als eigener Satz geliefert.

## Regeln

- Bestehende Dateien unter `lean/` und in den Paketen 1 bis 15 nicht ändern; neue Dateien nur in `erkundung/steigung-150-31/lean/paket-16/`.
- Build wie Paket 15. `#print axioms` für jeden Hauptsatz (nur `propext`, `Classical.choice`, `Quot.sound`); Challenge- und Solution-Datei für den Hauptsatz, Aussagen-Abgleich, Probe über `ZMod 2`.
- Commit-Betreffe und Titel ohne Ziffern, Zahlwörter und Urteil.
- Höchstens drei Blöcke zu je 30 Minuten.

## Lieferung

- Lean-Dateien in `paket-16/` (Englisch), Bericht `paket-16/bericht-16.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, Absätze mit den Marken „hergeleitet (Prosa)“, „übernommen (Quelle)“ oder „offen“): Sätze mit Datei und Zeile, Build-Befehl und Ausgabe, Axiome, SHA-256.
- Ein Zweig, ein Pull Request an `main`. Nicht ändern: `PROTOKOLL.md`, `CLAUDE.md`, `LOG.md`, `STATUS.md`, `README.md`, `lean/`, `ergebnisse/`, `lit/`.
