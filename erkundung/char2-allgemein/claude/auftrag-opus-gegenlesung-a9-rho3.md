Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Opus: Gegenlesung von `chatgpt-a9-rho3-ersatz.md`

Modell: Claude Opus in Claude Code, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus.

Ergebnisdatei `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-rho3.md`, Pull Request an `main`. Titel ohne Ziffern (auch keine tiefgestellten), Zahlwörter und Urteil.

## Zweck

Bei A₉ (u_Ω = 7, dim D = 1, Charakteristik 2) ist ρ ≤ 2 ausgeschlossen (`chatgpt-a9-mischrelation.md`, Opus-Gegenlesung trägt). Für ρ = 3 meldet ChatGPT:
- Es gibt keinen Ersatz für die gemeinsame Defektwurzel.
- Es gibt einen exakten wurzelfreien Ersatz (RE5) bis (RE7) und eine Deckungsbedingung (RE9).
- Offen ist der kleinste Fall (9, 1, 0) mit dem fehlenden Satz (RE11).

Bevor darauf aufgebaut wird, liest ein Nicht-ChatGPT-Modell gegen.

## Kontrollpunkte

1. **§1:** (RE1) bis (RE3); die Aussage, dass u²k + uvTk + v²Nk ≠ 0 für jeden projektiven Punkt gilt, auch über dem Abschluss; das Argument mit der Konik uw = v² gegen konstante Kombinationen; die Bemerkung zum Kern von c ↦ d_c.
2. **§2.1:** (RE4) und das lokale Beispiel ohne gemeinsame Nullstelle.
3. **§2.2:** (RE5) im Quotienten Q_P = X_P/Fk_P, die Unabhängigkeit von der Indexwahl, die Aussage, dass Auswertungen nichts über (RE5) hinaus liefern, und die lokalen Folgerungen außerhalb K.
4. **§3:** Wohldefiniertheit und Indexunabhängigkeit von H (RE6); die Gleichheit R = {c ∈ Z : H(c) = 0} (RE7); (RE8) und (RE9), insbesondere die gemeinsame Injektivität von n_*(P) und P_i.
5. **§4, §5:** die Aussagen zu Astras Quartiktest und Fables Rahmenhyperebene; die Wahl des kleinsten Falls (9, 1, 0), d_{L_*} = 0, und seine Verträglichkeit mit DQ (e ≤ 2, alle defekten Geraden regulär und unmarkiert bei ρ = 3); die Formulierung (RE10), (RE11).

**Rechenblock (erlaubt):** Kontrolle von (RE8)/(RE9) und der Indexunabhängigkeit von (RE6) an Zufallsdaten über GF(4) und GF(8). Die Rechnung ersetzt nicht die Prosa; Code und Rohausgabe in den Anhang.

Kannst du einen Punkt nicht entscheiden, sag genau, welcher Schritt fehlt, und gehe weiter.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-rho3-ersatz.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-f12-pol.md` §0 bis §3
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-mischrelation.md` (Übersicht, §1 bis §6)
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` §2 und §3
- bei Bedarf: `erkundung/char2-allgemein/openrouter/astra-a9-rho3.md`, `erkundung/char2-allgemein/claude/fable-a9-interpolation.md`

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang eine Tabelle: Kontrollpunkt, Urteil, Korrektur oder fehlender Satz.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 8 Seiten; Code und Rohausgabe im Anhang.
