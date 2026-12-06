Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Lean-Paket zu m = 15 und den Restprofilen bei m = 16

Modell: Opus, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Rückfragen an Justus (er schläft; bei Unklarheit die vorsichtigere Lesart wählen und im Bericht nennen). Keine Subagenten, keine Fremdmodelle.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/chatgpt-restprofile-15-16.md` (§0–§2) und `pruefung-restprofile-15-16.md`
- `erkundung/steigung-150-31/lean/paket-14/` (Vorlage, vor allem `SlopeRestProfiles.lean` und `bericht-14.md`), `paket-6/SlopeGrowthTwo.lean`

## Ziele, in dieser Reihenfolge

1. **Baustein (10):** kubische Unabhängigkeit (zehn Vielfache von h ≠ 0 in V₀) und quartische Unabhängigkeit (fünfzehn Vielfache von h ≠ 0 in I), über jedem Körper. Weg: §1.2 (Ableitung im bewegten Rahmen, dann Potenzieren eines Minors für die Charakteristiken 3 bzw. 2). Alles Weitere hängt daran.
2. **Innenraum (7):** dim HP₁ ≤ 3v + w und daraus w ≥ n + 3 − 3v.
3. **Ausschlüsse A15, A16, B16** über (11) und (12).
4. **Kernabrechnung (16)** und **Ausschluss D16** (§2.2).
5. **Hauptsatz:** 24 · 15 + 7 ≤ 5 · R(⟨3,2,15⟩), also R(⟨3,2,15⟩) ≥ 74, über jedem Körper. Dazu ein Satz, der für m = 16 jedes Restprofil außer C16 = (4,0,1,0,0,7,3) ausschließt (Form nach eigener Wahl, etwa „ein Verfahren der Länge 78 hat Profil C16“).

Gelingt ein Ziel nicht, liefere die erreichten Sätze und beschreibe genau, wo es hängt. Trägt ein Prosa-Schritt nicht, ist das ein Befund und wird berichtet, nicht umgangen.

## Regeln

- Bestehende Dateien unter `lean/` und in den Paketen 1 bis 14 nicht ändern; neue Dateien nur in `erkundung/steigung-150-31/lean/paket-15/`.
- Build wie Paket 14. `#print axioms` für jeden Hauptsatz (nur `propext`, `Classical.choice`, `Quot.sound`); Challenge- und Solution-Datei für den Hauptsatz zu m = 15, Aussagen-Abgleich, Probe über `ZMod 2`.
- Commit-Betreffe und Titel ohne Ziffern, Zahlwörter und Urteil.
- Höchstens drei Blöcke zu je 30 Minuten.

## Lieferung

- Lean-Dateien in `paket-15/` (Englisch), Bericht `paket-15/bericht-15.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, Absätze mit den Marken „hergeleitet (Prosa)“, „übernommen (Quelle)“ oder „offen“): Sätze mit Datei und Zeile, Build-Befehl und Ausgabe, Axiome, SHA-256.
- Ein Zweig, ein Pull Request an `main`. Nicht ändern: `PROTOKOLL.md`, `CLAUDE.md`, `LOG.md`, `STATUS.md`, `README.md`, `lean/`, `ergebnisse/`, `lit/`.
