Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Dimensionsbilanz des Systems ED4

Modell: Claude Sonnet in Claude Code, Aufwand mittel. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus. Lies auf `main`.

**Leseregel:** Regel 1 von `CLAUDE.md` gilt wie die Ausnahme für Prüfer: nur `CLAUDE.md` und die Leseliste, nicht `PROTOKOLL.md`, `STATUS.md`, `LOG.md`. Die Regeln 3 und 4 gelten nicht.

Ergebnisdatei `erkundung/char2-allgemein/claude/claudecode-a9-ed4.md`, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil. Danach die Sitzung beenden.

## Ein Ziel

**Bestimme die erwartete Dimension der Lösungsmenge des Systems ED4 aus `chatgpt-a9-ep5.md` §2.**

1. **Lagen.** Setze Schritte 1–4 um (Geometrie, Parameter, Außenbasis und k, Paarzeilen mit reinen Tensoren Z_j = A_j ⊗ ν_j). Bestimme an Lösungen über GF(2^k), k ≥ 8, die lokale Dimension über den Jacobi-Rang. In Charakteristik 2 die Bahnrichtungen von Translation und Streckung ausdrücklich ergänzen, sie sind in erster Ordnung unsichtbar (`claudecode-a9-vq-zwei-defekte.md`). Lösungen gezielt erzeugen, nicht raten.
2. **Rangbedingung.** Kodimension von Schritt 5 (Rang eins der 8×4-Matrix) an diesen Lagen. Ist die erwartete Dimension negativ, null oder positiv? Gibt es Treffer?

**Abbruchregel:** Gelingt die Erzeugung von Lagen aus Schritt 4 nicht in 30 Minuten, liefere Schritt 1–3 und den Grund. Weder Leere noch Treffer über kleinen Körpern schließen etwas aus; sag das ausdrücklich.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-ep5.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-endpunkte.md` (EP2, EP4)
- `erkundung/char2-allgemein/claude/claudecode-a9-vq-zwei-defekte.md` (Methode und Anhang, nur zur Wiederverwendung)

Nicht öffnen: `pruefung-*.md`, die Übergaben, `erkundung/lage-n2m.md`.

## Form

Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Marken **gerechnet (Programm)**, **hergeleitet (Prosa)**, **offen**. Nicht „bewiesen“, „gelöst“. Tabelle am Anfang: Körper, Zahl der Lagen, lokale Dimension, Kodimension von Schritt 5, Treffer. Code und Rohausgabe im Anhang; nenne Zusatzdateien.
