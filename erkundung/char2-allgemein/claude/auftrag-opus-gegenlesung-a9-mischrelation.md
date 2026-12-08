Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Opus: Gegenlesung von `chatgpt-a9-mischrelation.md`

Modell: Claude Opus in Claude Code, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, höchstens ein Rechenblock. Rückfragen an Justus.

Ergebnisdatei `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-mischrelation.md`, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Zweck

ChatGPT folgert bei A₉ in Charakteristik 2 (u_Ω = 7, dim D = 1), profilunabhängig: Bei ρ ≤ 2 ist ein dreidimensionaler Raum R der Ω-Paarrelationen mit den Blockdaten unverträglich. Trägt das, fällt der ganze Zweig ρ ≤ 2, und nur ρ = 3 bleibt. Diese Gegenlesung klärt, ob es trägt.

## Kontrollpunkte

1. **(MR1):** die Anwendung des festen Operators M_P(α) auf die Liftidentität (FP18). Gilt sie auch für defekte Geraden auf K und außerhalb L, und für jede Indexwahl in (FP10)?
2. **(MR2):** die Projektion modulo Fν_E, die Behauptung „Bild höchstens eins mit quartischer Richtung“ und die Interpolation mit binären Quartiken. Daraus folgen mindestens sechs transversale Komponenten und |supp Φ_E(α)| ≥ 5. Ferner der Schluss „sonst wäre α markierend“ mit höchstens zwei Markierungen auf E.
3. **(MR3) und Büscheltest:** die Normierung im Quotienten (F³/FP) ⊗ F³ über einem beliebigen Körper der Charakteristik 2, die vier kubischen Monome und die Schranken 4, 7, 9 für die Vereinigung von ein, zwei, drei Büscheln.
4. **§2 (r = 7):** (MR4) und die gemeinsame Deckungsrechnung für die drei äußeren Einheitsrelationen, getrennt nach Typ.
5. **§3 (r ≤ 6):**
   - (MR5): Liegt R₊ in der direkten Summe der lokalen Kerne, und folgt bei Gleichheit eine Relation in einem einzigen Büschel?
   - (MR6): Ist jede Auswahl von höchstens fünf Restvektoren unabhängig, auch wenn mehrere Ausnahmegeraden beteiligt sind?
   - (MR7): die Blockkosten 6, 7, 8 gegen DQ §3 und §4, die Gleichheitsfälle (vor allem zwei defekte und eine nichtdefekte Ausnahmegerade bei ρ = 1) und die Markierungskapazität 9 gegen 2r + a.
6. **Reichweite von §3:** Deckt §3 den Fall r = 7 schon selbst (bei u ≥ 8 gibt MR7 r + a ≥ 8, mit r = 7 also (a, e) = (1, 2) oder (2, 1), und die sieben Λ-Restvektoren sind nach FP9 unabhängig)? Wenn ja, ist §2 ein zweiter Weg. Wo braucht §3 sonst r ≤ 6?

Kannst du einen Punkt nicht entscheiden, sag genau, welcher Schritt fehlt, und gehe weiter.

**Rechenblock (erlaubt, höchstens 30 Minuten):** Kontrolle von (MR2) und des Büscheltests an Beispielen über GF(4) und GF(8). Zu prüfen sind die Rangaussagen für Punktauswahlen auf einer Geraden bzw. für Normalenrichtungen durch einen Punkt. Die Rechnung ersetzt nicht die Prosa; Code und Rohausgabe in den Anhang.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-mischrelation.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-f12-pol.md` und `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-f12-pol.md`
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` §3 bis §6
- bei Bedarf: `erkundung/char2-allgemein/claude/fable-a9-einheitlicher-hebel.md`, `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-fable-a9-hebel.md`, `erkundung/char2-allgemein/claude/chatgpt-a9-korang-vier.md` §1

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang eine Tabelle: Kontrollpunkt, Urteil, Korrektur oder fehlender Satz.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 8 Seiten.
