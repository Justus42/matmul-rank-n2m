Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Opus: Gegenlesung von `chatgpt-a9-zwei-defekte-eine-ausnahme.md`

Modell: Claude Opus in Claude Code, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus.

Ergebnisdatei `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-zwei-defekte-eine-ausnahme.md`, Pull Request an `main`. Titel ohne Ziffern (auch keine tiefgestellten), Zahlwörter und Urteil.

## Zweck

ChatGPT schließt bei A₉ (u_Ω = 7, dim D = 1, Charakteristik 2, ρ = 3) den Fall mit sieben Λ-Geraden, zwei defekten Geraden und einer nichtdefekten Ausnahmegeraden aus. Trägt das, ist der ganze Fall r = 7 erledigt.

## Kontrollpunkte

1. **§1.1, ZA1, ZA2:** exakte Folge, Deckung aller H-Blöcke durch die w_L auch bei einem Schnittblock mit E; Unabhängigkeit der sieben u_{H,L}.
2. **§1.2, ZA3, ZA4:** Übernahme der Kerntypen und des Aktivitätsfilters mit E.
3. **§1.3, ZA5, ZA6:** X_E = W_E und der Isomorphismus V∞ → X_E; die Graphzählung (b = 4, ein Einerblock, K₄ plus Blattkante); Skalarität an den Knoten und die gemeinsame Wurzel α.
4. **§1.4:** ZA7, ZA8 über die injektive E-Projektion; der Hilfssatz über drei Paarzeilen.
5. **§1.5 bis §1.8:** kein Doppelpaar zweier K₄-Kanten; nur (6,6); ZA9, ZA10 (feste Skalare, Normalenverhältnis); der Fall mit L₀ an Z und die Richtungsargumente an A, B, C, D.
6. **§2:** Sind die Aussagen zur Reichweite für r ≤ 6 richtig eingegrenzt?

Rechenblock, falls sinnvoll: ZA2, ZA9/ZA10 und den Hilfssatz an Zufallsdaten über GF(4), GF(8) prüfen, mit Gegenprobe.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-zwei-defekte-eine-ausnahme.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-a9-sd6.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-sieben-zwei-defekte.md` (ganz)
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-sieben-zwei-defekte.md` (Übersicht, §1, §5)
- `erkundung/char2-allgemein/claude/chatgpt-a9-rho3-ersatz.md` §1 bis §3
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` §2 bis §5

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang eine Tabelle: Kontrollpunkt, Urteil, Korrektur oder fehlender Satz.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 8 Seiten; Code und Rohausgabe im Anhang.
