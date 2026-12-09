Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Opus: Gegenlesung von `chatgpt-a9-r-hoechstens-sechs.md`

Modell: Claude Opus in Claude Code, Aufwand mittel. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus.

Ergebnisdatei `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-r-hoechstens-sechs.md`, Pull Request an `main`. Titel ohne Ziffern (auch keine tiefgestellten), Zahlwörter und Urteil.

## Zweck

ChatGPT legt für A₉ bei ρ = 3 und höchstens sechs Λ-Geraden die lineare Grundlage (RS1 bis RS7) und eine Fallliste. Alle weiteren Schritte bei r ≤ 6 bauen darauf auf.

## Kontrollpunkte

1. **RS1, RS2:** v_L ∈ V∞ mit Bv_L = (0, q_L, p_L); v_L ist für L ∈ Λ ein Vielfaches von w_L; B identifiziert V∞/Fk mit U′; dim W = r, W ∩ Fk = 0.
2. **RS3, RS4, RS5:** der äußere Quotient h = 7 − r, R ≅ ker G, die Formel dim(C ∩ F^I) = |I| − Rang, das Kriterium „Defekt-Einheitsrelation genau dann, wenn g_H = 0“, und 3 − e ≤ dim C_Δ ≤ 3.
3. **RS6:** je vier Ω-Paarzeilen unabhängig, insbesondere der Fall Rang zwei der ν_L mit konkurrenten Geraden und die projizierte Paarzeile in (F³/FQ)² ⊗ F³ (auch wenn Q kein Y-Punkt ist); daraus j ≥ max(1, 5 − r).
4. **§1.4:** die Fallliste; insbesondere „bei r ≤ 3 keine Einheitsrelation“.
5. **RS7 und §1.5:** dass RE8 sich nicht auf Linearkombinationen mehrerer Defektterme überträgt, und die Fassung des fehlenden Satzes für (6,3,1).

Rechenblock, falls sinnvoll: RS6 (vier Paarzeilen, konkurrente Geraden, Q kein Y-Punkt) an Zufallsdaten über GF(4), GF(8) prüfen, mit Gegenprobe.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-r-hoechstens-sechs.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-zwei-defekte-eine-ausnahme.md` §0, §1.1, §1.4
- `erkundung/char2-allgemein/claude/chatgpt-a9-lambda-rho3.md` §3
- `erkundung/char2-allgemein/claude/chatgpt-a9-mischrelation.md` §1.3
- `erkundung/char2-allgemein/claude/chatgpt-a9-rho3-ersatz.md` §1 bis §3

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang eine Tabelle: Kontrollpunkt, Urteil, Korrektur oder fehlender Satz.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 5 Seiten; Code und Rohausgabe im Anhang.
