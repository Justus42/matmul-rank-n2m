Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Opus: Gegenlesung von `chatgpt-a9-k4e-blatt-c.md`

Modell: Claude Opus in Claude Code, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus.

Ergebnisdatei `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-k4e-blatt-c.md`, Pull Request an `main`. Titel ohne Ziffern (auch keine tiefgestellten), Zahlwörter und Urteil. Nach dem Pull Request die Sitzung beenden; keine Beobachtung.

## Zweck

ChatGPT schließt bei A₉ (u_Ω = 7, dim D = 1, Charakteristik 2, ρ = 3) im Fall mit sechs Λ-, drei defekten und einer Ausnahmegeraden E die Außenform K₄−e mit Blatt an C aus, ohne Kontraktion. Tragend ist das Markierungshindernis BC1: Hat E genau zwei eigene Markierungen mit Parametern β, γ, so trägt kein skalares Außenzentrum mit Wurzelpaar {β, γ} drei Λ-Markierungen. TC3 und TK5′ sind von zwei Familien gelesen und gelten als Eingang.

## Kontrollpunkte

1. **BC1:** die Wurzelregel r_X = {τ_{L,Y}, τ_{L,Q}} an einem skalaren Zentrum X und daraus τ_{L,X} ∉ r_X; die kontrapositive Anwendung von TK5′(2) (gilt sie für jede Λ-Gerade, auch mit nichtskalarem Gegenende oder als Blatt?); verschiedene E-Schnittpunkte von Geraden durch X.
2. **BC2:** die Wahltabelle für AD, BD, CZ unter TC3 (Komplemente, Zielparameter, gemiedener Wert δ); in jeder Zeile das Zentrum mit r_X gleich dem eigenen Paar und seine drei Λ-Geraden.
3. **Vollständigkeit:** Decken die drei Teilklassen alle vier Signaturen und alle Fälle aus TC3 einschließlich der Ergänzung in `opus-gegenlesung-a9-teilkollisionen.md` §4?
4. **BC3:** nur, ob er für den Schluss entbehrlich ist.

Rechenblock nur, falls sinnvoll (etwa BC2 durch Aufzählung der Wahlen auf symbolischen Werten), mit Gegenprobe.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-k4e-blatt-c.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-teilkollisionen.md` (§1.3)
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-teilkollisionen.md` (Übersicht, §4)
- `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-a9-tk5-strich.md` (§1)
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-tau-kollisionen.md` (§3, §5)
- `erkundung/char2-allgemein/claude/chatgpt-a9-sechs-drei-eins.md` (ganz)

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“, „gelöst“ und „beweisen“ nicht verwenden.
- Am Anfang eine Tabelle: Kontrollpunkt, Urteil, Korrektur oder fehlender Satz.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 5 Seiten; Code und Rohausgabe im Anhang.
