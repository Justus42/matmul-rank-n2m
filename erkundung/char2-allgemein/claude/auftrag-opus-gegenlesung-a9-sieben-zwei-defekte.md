Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Opus: Gegenlesung von `chatgpt-a9-sieben-zwei-defekte.md`

Modell: Claude Opus in Claude Code, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus.

Ergebnisdatei `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-sieben-zwei-defekte.md`, Pull Request an `main`. Titel ohne Ziffern (auch keine tiefgestellten), Zahlwörter und Urteil.

## Zweck

ChatGPT reduziert bei A₉ (u_Ω = 7, dim D = 1, Charakteristik 2, ρ = 3) den Fall mit sieben Λ-Geraden und drei defekten Geraden auf den Typ SD6 (zwei feste Fernvektoren in D⁺, p_H = 5 an allen drei defekten Geraden, d_H ≥ 2). Insbesondere sei jede leere defekte Gerade ausgeschlossen.

## Kontrollpunkte

1. **§1.1:** W_H = ker π_{n_H}, A_{n_H} bildet W_H auf V∞ ∩ X_{außerhalb H} mit Kern X_H ab; daraus Rang d_H der Projektion von V∞ auf X_H und die injektive Zuordnung Blockpunkt → markierende Λ-Gerade; Unabhängigkeit der sieben u_{H,L}; SD2.
2. **§1.2:** dim J = 2; SD3 (U_H ∩ W_H⁰ ≅ J); die Lesart der Koordinatenfunktionale für markierende und nichtmarkierende Geraden; die Kerne für p_H = 5, 6, 7 (bei 7 die Lagrange-Formel).
3. **§1.3:** der Aktivitätsfilter SD4, auch an gemeinsamen Schnittblöcken zweier defekter Geraden; SD5; der Ausschluss zweier Geraden mit p = 7 über die duale Quadrik und die kubische Unisolvenz (höchstens sieben Normalen auf einer Quadrik); p = 6 mit p = 7; drei mit p = 6.
4. **§1.4:** die Fälle |S| = 4, 3, 2 und SD6.
5. **§2:** SD7 und SD8 und der kleinste offene Kostentyp. Hier genügt: tragen die Schlüsse, und ist der fehlende Satz richtig gefasst?

Rechenblock, falls sinnvoll: SD3 und die Kerne aus §1.2 an Zufallsdaten über GF(4) und GF(8) (sieben Punkte auf einer Geraden, Quartikprojektion), mit einer Gegenprobe.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-sieben-zwei-defekte.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-lambda-rho3.md` (ganz)
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-lambda-rho3.md` (Übersicht, §3 bis §6)
- `erkundung/char2-allgemein/claude/chatgpt-a9-rho3-ersatz.md` §1 bis §3
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` §2 bis §5

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang eine Tabelle: Kontrollpunkt, Urteil, Korrektur oder fehlender Satz.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 8 Seiten; Code und Rohausgabe im Anhang.
