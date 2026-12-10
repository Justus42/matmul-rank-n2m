Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Können zwei leere Defektgeraden denselben Raum D⁺ tragen?

Modell: Claude Opus in Claude Code, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus. Lies auf `main`.

**Leseregel:** Für diese Sitzung gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Lies nur `CLAUDE.md` und die Leseliste unten, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 (Titel mit Auftragsnummer) und 4 (Rückfragen an den Orchestrator) gelten hier nicht; maßgeblich ist dieser Auftrag.

Ergebnisdatei `erkundung/char2-allgemein/claude/claudecode-a9-vq-zwei-defekte.md`, Pull Request an `main`. Titel ohne Ziffern (auch keine tiefgestellten), Zahlwörter und Urteil. Nach dem Pull Request die Sitzung beenden; keine Beobachtung.

## Zweck

Im Fall (6,4,0), j = 1, p_H = 6, D = ∅ (vier leere Defektgeraden) müssen alle vier Räume A_{n_H}U_H gleich D⁺ sein. In deinen 46 Beispielen zu `chatgpt-a9-vn6.md` schnitten sich je zwei nur in J. Zu messen ist, ob das eine Eigenschaft der Lage ist oder nur ein Zufallseffekt. Gesucht ist eine Rechnung, kein Beweis.

## Ein Ziel

**Bestimme für zwei leere Defektgeraden H, H′ mit p_H = p_{H′} = 6 und gemeinsamem J (VQ2), ob dim(A_{n_H}U_H ∩ A_{n_{H′}}U_{H′}) ≥ 2 erreichbar ist.**

1. **Kodimension.** Parametrisiere die Lagen, die VQ2 für zwei H erfüllen, im einfachsten Blocktyp aus deiner Gegenlesung. Miss an vielen Stichproben über GF(2^k) (k ≥ 8) den Jacobi-Rang der Bedingung dim(Schnitt) ≥ 2, ebenso dim(Schnitt) = 3. Vergleiche mit der Dimension der Lagen. Ist die erwartete Dimension der Lösungsmenge negativ, null oder positiv?
2. **Gezielte Suche.** Erzwinge die Bedingung aktiv statt zufällig, etwa durch schrittweises Lösen linearer Teilbedingungen oder durch vollständige Aufzählung reduzierter Parameter über GF(8) und GF(16). Gibt es Lagen mit dim ≥ 2? Bei Treffern: Wie viele, und erfüllen sie auch VQ2 für ein drittes H?

**Abbruchregel:** Höchstens ein Rechenblock von 30 Minuten. Reicht die Zeit für Teilfrage 2 nicht, liefere Teilfrage 1 und eine Schätzung der Laufzeit. Sage ausdrücklich, was die Suche finden kann und was nicht. Weder Leere noch Treffer über einem kleinen Körper schließen etwas aus.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-vn6.md` (ganz)
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-vn6.md` (ganz, mit Anhängen; dein Code darf wiederverwendet werden)
- `erkundung/char2-allgemein/claude/chatgpt-a9-sechs-vier-null.md` (VN1–VN4)

Nicht öffnen: `pruefung-*.md`, die Übergaben, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)**, **gerechnet (Programm)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang eine Tabelle: Körper, Methode, Zahl der Lagen, größte Schnittdimension, Jacobi-Rang.
- Code und Rohausgabe im Anhang; nenne, welche Dateien ein Skript zusätzlich braucht.
