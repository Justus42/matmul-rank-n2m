Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Opus: Gegenlesung von `chatgpt-a9-k2-restmuster.md`

Modell: Claude Opus in Claude Code, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus.

Ergebnisdatei `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-k2-restmuster.md`, Pull Request an `main`. Titel ohne Ziffern (auch keine tiefgestellten), Zahlwörter und Urteil. Nach dem Pull Request die Sitzung beenden; keine Beobachtung.

## Zweck

ChatGPT schließt bei A₉ (u_Ω = 7, dim D = 1, Charakteristik 2, ρ = 3) im Fall mit sechs Λ-, drei defekten und einer Ausnahmegeraden E die sechs Restmuster der Außenform K₂ (Blätter 3+2) aus TK4 aus, ebenso das skalare Restmuster von K₃ (2+1+0). Der Schluss geht über M(v)k: Kontraktion von π₀M(v)k = 0 mit A^[2], dann Rückhebung über den Isomorphismus pr_E: V∞ → X_E und Projektion auf die Blattblöcke; Ergebnis M(v)k = 0 gegen ρ = 3. TK3 selbst ist von Opus gegengelesen und gilt hier als Eingang.

## Kontrollpunkte

1. **KR1:** nichtnullige transversale Anteile von z_E an allen sechs transversalen Blöcken (FE, DQ C10, DQ C15); Λ-Geraden mit E-Parameter v oder w markieren nur an den eigenen E-Markierungsblöcken.
2. **KR2:** höchstens eine Λ-Markierung je eigenem Zweierblock im K₂-Kontext; Abgleich mit TK5′ (3) aus `opus-gegenlesung-a9-tau-kollisionen.md` §5 (dort höchstens zwei, mit Paarbedingungen); die Formel dim(ker M(v) ∩ ker M(w) auf X_E) = 6 − a − b; das E-lokale Schema (nur: ist es E-lokal stimmig).
3. **KR3:** M(v) verschwindet an A und an den B-Blättern; Bild von M(v) an P_v und P_w; Kontraktion der A-Blattbeiträge mit A^[2].
4. **KR4:** die kontrahierte Gleichung b₀′B + d·n_E(A)²P_v = 0 und d = 0; insbesondere, dass nach der Kontraktion außerhalb E nur B beiträgt.
5. **KR5:** Lift über pr_E, Projektion auf die Blattblöcke, θ_L = 0, Widerspruch zu ρ = 3 und RE §1.
6. **§3:** Übertragung auf das skalare K₃-Restmuster.

Rechenblock nur, falls ein Einzelschritt an Zufallsdaten prüfbar ist, mit Gegenprobe.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-k2-restmuster.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-tau-kollisionen.md` (ganz)
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-tau-kollisionen.md` (§1, §2, §5)
- `erkundung/char2-allgemein/claude/chatgpt-a9-sechs-drei-eins.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-rho3-ersatz.md` §1 bis §3
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` §2 bis §5

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang eine Tabelle: Kontrollpunkt, Urteil, Korrektur oder fehlender Satz.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 8 Seiten; Code und Rohausgabe im Anhang.
