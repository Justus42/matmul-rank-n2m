Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Gegenlesung von `fable-a9-einheitlicher-hebel.md`

Ergebnis als neue Datei `chatgpt-gegenlesung-fable-a9-hebel.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Am besten im Chat von `chatgpt-a9-schlupftraeger.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Zweck

Fable (ein Claude-Modell) hat gezeigt, warum eine Abrechnung über alle Spektralklassen gesättigte Klassen mit Korang zwei und drei nicht ausschließen kann, und neue Werkzeuge vorgeschlagen. Ein nächster Auftrag soll auf (FL) und (F12-pol) aufbauen. Diese Gegenlesung klärt, ob sie tragen.

## Ein Ziel

Gegenlesen, nicht weiterentwickeln. Fünf Kontrollpunkte:

1. **(FL)** in §1: die Lagrange-Darstellung von h_L(x), κ_j ≠ 0, der Koeffizient c_i/(β_j + b_{L,0}) und die Form Ψ_L(x) = ψ_L(x)ω_L + ℓ_L(x)K₂(x). Welche Eingänge aus `chatgpt-a9-uomega7-defektgerade.md` §3.1 und §5.1 braucht das genau?
2. **Unabhängigkeit der ω_L** und der Fano-Fall: Trägt das Zählargument |S| ≥ 7? Schließt die kubische Unisolvenz eine Fano-Konfiguration der Normalen aus oder nicht?
3. **(GA)** für q_β ≥ 6, also für Klassen (1,3) und (0,1), und der Nebenbefund in der Tabelle von §2: Folgt für jede Klasse (1,3) die Schranke r ≤ 7 außerhalb des Fano-Falls?
4. **(DET):** Stimmt die Faktorisierung, und wie stark ist die Annahme, dass sieben Geraden aus Λ eine Basis von U′ bilden?
5. **(FK)** in §4: Folgt aus Σ c_LΨ_L(x) = (d₁x + d₀)K₂(x) bei einem Träger in Λ mit höchstens sechs Geraden, dass ℓ̃ Grad genau eins hat und ein gemeinsamer Spektralwert alle Geraden des Trägers markiert?

**Abbruchregel:** Kein neuer Ausschluss, keine Profilarbeit, kein Angriff auf das Referenzprofil oder auf ρ = 3. Kannst du einen Punkt nicht entscheiden, nenne den fehlenden Schritt und gehe weiter.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/fable-a9-einheitlicher-hebel.md` (ganz)
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` §3, §5, §6
- `erkundung/char2-allgemein/claude/chatgpt-a9-profile.md` §4.1 und `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-profile.md` §4
- `erkundung/char2-allgemein/claude/chatgpt-a9-korang-vier.md` §1 und `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-korang-vier.md` §1, §2
- bei Bedarf `erkundung/char2-allgemein/claude/chatgpt-a9-saettigung.md` §0 und `erkundung/char2-allgemein/claude/chatgpt-a9-korang-drei.md` §1

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang eine Tabelle: Kontrollpunkt, Urteil, Korrektur oder fehlender Satz.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 6 Seiten.
