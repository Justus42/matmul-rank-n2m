Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Opus: Gegenlesung von `chatgpt-a9-tau-kollisionen.md`

Modell: Claude Opus in Claude Code, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus.

Ergebnisdatei `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-tau-kollisionen.md`, Pull Request an `main`. Titel ohne Ziffern (auch keine tiefgestellten), Zahlwörter und Urteil.

## Zweck

ChatGPT untersucht bei A₉ (u_Ω = 7, dim D = 1, Charakteristik 2, ρ = 3) im Fall mit sechs Λ-, drei defekten und einer Ausnahmegeraden E die Parameterkollisionen in vier Außenformen. Der tragende neue Schritt ist TK3: Für einen Parameter β ohne eigene E-Markierung hat M(β) auf X_E Korang höchstens zwei; ist β Außenparameter von mindestens drei Λ-Kanten, so ist β eigene Markierung von E. Daraus TK4 (Ausschluss der Vollkollisionen beider K₄−e-Formen, Restmuster bei K₂ und K₃).

## Kontrollpunkte

1. **TK3, erster Absatz:** h_E(β) ≠ 0 in X_E; die projizierten Blockanteile modulo Fν_E; der Schluss „reine Quadratrichtung im Spann von höchstens zwei reinen Quadratrichtungen ist eine von ihnen“; die Anwendung von DQ C9/C10 (höchstens zwei eigene Markierungen, mindestens sechs Blockpunkte mit nichtnulligem Anteil); Blocktreue von M(β) ⇒ Rang mindestens sechs auf X_E.
2. **TK3, zweiter Absatz:** Die E-Komponenten der sechs Fernvektoren w_L sind gemeinsame Eigenrichtungen mit Wurzelpaar {τ_X, τ_Y} und unabhängig, auch wenn zwei am selben Block liegen; daraus m(β) ≥ 3 ⇒ β eigene E-Markierung. Gilt das ohne Skalarität der Außenblöcke und ohne Annahme an g_H?
3. **TK1 und TK2:** Wurzelregeln an Kanten, Blättern und nichtskalaren Grad-2-Knoten; die lokale RE1-Bedingung und die Rangaussage im Quotienten nach Fk_X.
4. **TK4:** die Zählung e(β), m(β) = 6 − e(β) bei gemeinsamer Dreierpalette; der Ausschluss beider K₄−e-Vollkollisionen; die Restmuster bei K₂ und K₃.
5. **TK5:** gemeinsame Eigenrichtung mit Wurzelpaar {v, w} auf Blöcken außerhalb der beiden E-Markierungen; die Folgerung an Einerblöcken.

Rechenblock nur, falls ein Einzelschritt an Zufallsdaten prüfbar ist (etwa der Quartiktest aus DQ C10 über GF(8)), mit Gegenprobe.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-tau-kollisionen.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-a9-se9.md` (ganz)
- `erkundung/char2-allgemein/claude/claudecode-a9-se9-system.md` (§0 bis §2)
- `erkundung/char2-allgemein/claude/chatgpt-a9-sechs-drei-eins.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-r-hoechstens-sechs.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-rho3-ersatz.md` §1 bis §3
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` §2 bis §5

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang eine Tabelle: Kontrollpunkt, Urteil, Korrektur oder fehlender Satz.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 8 Seiten; Code und Rohausgabe im Anhang.
