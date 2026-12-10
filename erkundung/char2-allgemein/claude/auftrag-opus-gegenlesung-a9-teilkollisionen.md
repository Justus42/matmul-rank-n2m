Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Opus: Gegenlesung von `chatgpt-a9-teilkollisionen.md`

Modell: Claude Opus in Claude Code, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus.

Ergebnisdatei `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-teilkollisionen.md`, Pull Request an `main`. Titel ohne Ziffern (auch keine tiefgestellten), Zahlwörter und Urteil. Nach dem Pull Request die Sitzung beenden; keine Beobachtung.

## Zweck

ChatGPT klassifiziert bei A₉ (u_Ω = 7, dim D = 1, Charakteristik 2, ρ = 3) im Fall mit sechs Λ-, drei defekten und einer Ausnahmegeraden E die Teilkollisionen der vier Außenformen K₂ (3+2), K₃ (2+1+0), K₄−e mit Blatt an A und K₄−e mit Blatt an C nach den Häufigkeiten m(β) der Außenparameter, die für TK3 zählen. Neu sind die Zählformel TC1, die Zeilenraumfilter TC2/TC3 an vier Zentren und der Einmarkierungsfilter TC4. TK3, TK5′ und der Kontraktionsweg KR3 bis KR5 sind je von zwei Familien gelesen und gelten als Eingang.

## Kontrollpunkte

1. **TC1:** die Slotbeschreibung an den Zentren A, B (auch an Grad-2-Knoten mit verschiedenen Eigenpolynomen), die Formeln m(u) = 5 − a − b, m(v) = 1 + a + c, m(w) = 1 + b + f, der Ausschluss der Nullklasse; die Zeugenfamilie nur stichprobenartig (stimmen zwei Zeilen der Tabelle, respektiert sie die Ranggrenze aus TK2?).
2. **TC2:** Auswahl einer Zeile je Zweierblock mit nichtnulligen Einträgen auf allen sichtbaren Kanten; Kopplung entlang beidseitig sichtbarer Kanten; höchstens eine ungebundene Komponente mit mindestens drei Zentren; Proportionalität auf Sternen und die Folgerung gleicher Zielparameter; der Sonderfall k_X = 0.
3. **TC2, Anwendung auf K₄−e mit Blatt an A:** nur die Einer-Signaturen 5, 6.
4. **TC3:** bei K₄−e mit Blatt an C nur das Dreieck ABC mit Außenpaaren {v,w}, {u,w}, {u,v}; Ausschluss der Teilkomponente ABD und des Sterntyps an C; genau zwei häufige Werte, Signaturen (3,4), (3,5), (4,4), (4,5).
5. **TC4:** zwei eigene E-Markierungen ⇒ zwei häufige Werte (über TK5′); bei einem häufigen Wert genau eine eigene Markierung; nichtnulliger Leitanteil an jedem nicht eigenen Block über C9/C10 bei k_E = 7; m(β) ≥ 4; Lage der Ausnahmen bei m(β) = 4 und 5; das Scheitern bei β = u in K₂ und K₃.

Rechenblock, falls sinnvoll: TC1 und TC3 durch vollständige Aufzählung der Parameterverteilungen auf symbolischen Werten (Zielparameter aus u, v, w und einigen neuen Werten) mit den Rangbedingungen aus TK2 an Zufallsrichtungen über GF(2^16), mit Gegenprobe.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-teilkollisionen.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-a9-tk5-strich.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-tau-kollisionen.md` (ganz)
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-tau-kollisionen.md` (Übersicht, §3 bis §5)
- `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-a9-se9.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-sechs-drei-eins.md` (ganz)
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` §2 bis §5

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“, „gelöst“ und „beweisen“ nicht verwenden.
- Am Anfang eine Tabelle: Kontrollpunkt, Urteil, Korrektur oder fehlender Satz.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 8 Seiten; Code und Rohausgabe im Anhang.
