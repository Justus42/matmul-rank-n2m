Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Opus: Gegenlesung von `chatgpt-a9-vn6.md` mit Nachrechnung

Modell: Claude Opus in Claude Code, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus. Lies auf `main`.

**Leseregel:** Für diese Sitzung gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Lies nur `CLAUDE.md` und die Leseliste unten, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 (Titel mit Auftragsnummer) und 4 (Rückfragen an den Orchestrator) gelten hier nicht; maßgeblich ist dieser Auftrag.

Ergebnisdatei `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-vn6.md`, Pull Request an `main`. Titel ohne Ziffern (auch keine tiefgestellten), Zahlwörter und Urteil. Nach dem Pull Request die Sitzung beenden; keine Beobachtung.

## Zweck

ChatGPT gibt für den doppelpunktfreien Rest in (6,4,0) mit vier leeren Defektgeraden (j = 1, p_H = 6, D = ∅) zwei Formeln (VQ1, VQ2) und ein explizites System (VQ3). Ein Ausschluss gelingt nicht. Zu klären: Stimmen die Formeln? Ist das System ein richtiges notwendiges System? Ist der geometrische Vorfilter rechenbar? VN1–VN5, SD, RS und LR10 gelten als Eingang.

## Kontrollpunkte

1. **VQ1:** A_{n_H}^{−1} w_L = Q_L(n_H)² ⊗ ν_L / G_L(n_H) bei der Normierung w_L = δ_L² ⊗ ν_L. Nachrechnen auf Zufallsdaten über GF(2^k), auch mit Fernschnitt (n(δ_L) = 0).
2. **VQ2:**
   - Der Quartikkern ∝ 1/D_L(n_H), mit D_L(n) = ∏_{M≠L} det(n, n_L, n_M).
   - Die Gleichwertigkeit der gemeinsamen Kerngerade mit c_L D_L(n_H) = t_H G_L(n_H).
   - Nachrechnen wie bei VQ1.
3. **Vorfilter:**
   - Die Interpolation der G_L aus vier Werten.
   - Die Behauptung, dass 18 Markierungsinzidenzen in 17 Blockdimensionen einen Punkt mit mindestens drei Λ-Markierungen erzwingen.
   - Gibt es aus VQ2 und der kubischen Unisolvenz einen einfachen geometrischen Widerspruch, den ChatGPT übersehen hat? Nur benennen, keine lange Herleitung.
4. **VQ3:** Sind die Normierungen zulässig (λ_L = 1, μ_{H₁} = 1, Basis der Relationen mit höchstens zwei aktiven H)? Fehlt eine Bedingung, die für die Notwendigkeit gebraucht wird?
5. **Machbarkeit:** Zähle Unbekannte und Gleichungen des Vorfilters und schätze, ob eine Suche oder Elimination über kleinen Körpern in einem späteren Rechenauftrag sinnvoll ist. Höchstens eine kurze Probe; ihr Ergebnis gilt nur als Hinweis, weder Leere noch Treffer über einem kleinen Körper schließen etwas.

Rechenblock mit Gegenprobe. Nenne in Anhang A, welche Dateien ein Skript zusätzlich braucht.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-vn6.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-sechs-vier-null.md` (ganz)
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-sechs-vier-null.md` (Tabelle, Anhang B)
- `erkundung/char2-allgemein/claude/chatgpt-a9-sieben-zwei-defekte.md` (§1.1–§1.4, SD7)
- `erkundung/char2-allgemein/claude/chatgpt-a9-r-hoechstens-sechs.md` (RS1–RS7)
- `erkundung/char2-allgemein/claude/claudecode-a9-groebner.md` (Bilanz, nur für die Machbarkeit)

Nicht öffnen: `pruefung-*.md`, die Übergaben, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)**, **gerechnet (Programm)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang eine Tabelle: Kontrollpunkt, Urteil, Korrektur.
- Code und Rohausgabe im Anhang.
