Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Opus: Gegenlesung von `chatgpt-a9-sechs-vier-null.md`

Modell: Claude Opus in Claude Code, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus. Lies auf `main`.

**Leseregel:** Für diese Sitzung gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Lies nur `CLAUDE.md` und die Leseliste unten, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 (Titel mit Auftragsnummer) und 4 (Rückfragen an den Orchestrator) gelten hier nicht; maßgeblich ist dieser Auftrag.

Ergebnisdatei `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-sechs-vier-null.md`, Pull Request an `main`. Titel ohne Ziffern (auch keine tiefgestellten), Zahlwörter und Urteil. Nach dem Pull Request die Sitzung beenden; keine Beobachtung.

## Zweck

ChatGPT steigt bei A₉ (Charakteristik 2, ρ = 3) in das Tripel (6,4,0) ein: sechs Λ-Geraden, vier defekte, keine Ausnahmegerade. Neu sind ein Transfer auf alle vier Defektgeraden und eine gemeinsame Auswertung von K₂ ohne E (VN1–VN5); VN6 bleibt offen. SD, LR10, RS1–RS7 und DQ gelten als Eingang.

## Kontrollpunkte

1. **VN1:** dim W_D = 8 und Surjektivität von pr_D für eine beliebige projektive Gerade D, auch wenn D keine Ω-Gerade ist und bei Fernschnitt. Die Schranke 1 ≤ j ≤ 2.
2. **VN2:** Gibt es auf allen vier H zusammen höchstens einen unmarkierten tatsächlichen Block, und gehen alle H mit ε_H = 1 durch Q_*?
3. **VN3:**
   - Der Isomorphismus A_{n_H}: U_H ∩ Ŵ_H → J, Surjektivität und Injektivität.
   - Der Quartikrang min(5, p̂_H), auch für den ergänzten Block.
   - Die Typtabelle, vier Zeilen, vollständig?
4. **VN4:**
   - Das Doppelpaar gibt t ∈ U_H ∩ Ŵ_H, das kein Paar aus zwei tatsächlichen Richtungen ist.
   - α ist endlich, und h_H′(α) liegt für alle H′ in U_H′ ∩ Ŵ_H′.
   - 0 ≠ K₂(α) im Spann der höchstens zwei beteiligten w_L. Notiere, was über die tatsächlichen H-Blockanteile der Fremdpfade gesagt wird und was nicht.
5. **VN5:**
   - Überall ε_H = 1, p_H = 6, und kein Λ geht durch Q_*.
   - S = Λ.
   - Die Quadrik durch sechs Λ- und zwei H-Normalen, und dass acht Ω-Normalen auf einer Quadrik der kubischen Unisolvenz widersprechen.
6. **VN6:** nur, ob die Restbeschreibung vollständig ist und der fehlende Satz genau benannt ist. Keine eigene Herleitung.

Rechenblock nur, falls sinnvoll, mit Gegenprobe; etwa VN1 und VN3 auf Zufallsdaten über GF(2^k) in der symmetrischen Tensorrealisierung, oder die Quadrik aus VN5. Nenne in Anhang A, welche Dateien ein Skript zusätzlich braucht.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-sechs-vier-null.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-sieben-zwei-defekte.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-a9-sd6.md` (ganz)
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-sieben-zwei-defekte.md` (Tabelle, Bilanz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-r-hoechstens-sechs.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-lambda-rho3.md` (Satz und Voraussetzungen)

Nicht öffnen: `pruefung-*.md`, die Übergaben, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)**, **gerechnet (Programm)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang eine Tabelle: Kontrollpunkt, Urteil, Korrektur.
- Code und Rohausgabe im Anhang.
