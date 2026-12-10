Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Opus: Gegenlesung von `chatgpt-a9-zwei-ausnahmen.md`

Modell: Claude Opus in Claude Code, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus. Lies auf `main`.

**Leseregel:** Für diese Sitzung gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Lies nur `CLAUDE.md` und die Leseliste unten, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 (Titel mit Auftragsnummer) und 4 (Rückfragen an den Orchestrator) gelten hier nicht; maßgeblich ist dieser Auftrag.

Ergebnisdatei `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-zwei-ausnahmen.md`, Pull Request an `main`. Titel ohne Ziffern (auch keine tiefgestellten), Zahlwörter und Urteil. Nach dem Pull Request die Sitzung beenden; keine Beobachtung.

## Zweck

ChatGPT schließt bei A₉ (Charakteristik 2, ρ = 3) alle sechs Tripel mit zwei Ausnahmegeraden aus. Das geht über eine gemischte Projektion C, ein Kubikargument mit der kubischen Unisolvenz der zehn Normalen und den Satz von Bézout. SC/FE, DQ, FL/EI, ZA1, RS und der erste Teil von KK3 gelten als Eingang.

## Kontrollpunkte

1. **DA1:**
   - W_{E₁} ∩ W_{E₂} = Q² ⊗ (Q^[2])⊥, und das ist ein tatsächlicher, affiner Zweierblock.
   - Genau drei Dimensionen außerhalb.
   - Die Projektion C: verschwindet sie auf W_{E₁} + W_{E₂}, ist sie surjektiv auf V = ker tr, hat sie Kern genau diese Summe und ist sie bijektiv auf der äußeren Blocksumme?
   - Jede Λ markiert auf beiden E.
2. **DA2:**
   - Die Wahl von ℓ (dim G_P = 2 mit k_P ≠ 0 bzw. k_P = 0).
   - C(z_L) ≠ 0 für alle L ∈ Λ ∪ Δ, also [a_L] außerhalb beider E.
   - Die Alternative n(P) = 0 oder ℓ(n^[2]) = 0, die Kubik n(Q)·n(P)·l(n) und die Körpererweiterung.
   - Daraus r ≤ 3.
3. **DA3:**
   - X_{E₁} ∩ X_{E₂} ∩ V∞ = 0.
   - Gemeinsame γ₁ ≠ γ₂ für alle H.
   - Das EI-Argument gegen eine Λ durch Q mit zwei Außenmarkierungen.
4. **DA4:**
   - Die Koordinaten x_i mit m_i^[2] = g_i.
   - L_i ohne x_i-Term.
   - Der Koeffizientenvergleich, der x₁²L₁ = x₂²L₂ = x₃²L₃ für alle H-Normalen gibt.
   - Λ-Normalen sind Achsen.
5. **DA5, DA6:**
   - Die Quadrik Q* bei kollinearen Punkten und acht Normalen auf einer Quadrik.
   - Die Teilerfremdheit von F₁, F₂.
   - Die Schnittmultiplizität mindestens zwei an jeder Achse, auch wenn eine Achse keine Λ-Normale ist (r < 3).
   - Bézout und t ≥ 5.

Rechenblock, falls sinnvoll, mit Gegenprobe; etwa DA1 (Kern und Bild von C) und DA4/DA6 auf Zufallsdaten über GF(2^k): Schnittpunkte zweier Kubiken der Form aus DA4 zählen. Nenne in Anhang A, welche Dateien ein Skript zusätzlich braucht.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-zwei-ausnahmen.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-sechs-drei-eins.md` (Notation, ZA1, ZA2)
- `erkundung/char2-allgemein/claude/chatgpt-a9-r-hoechstens-sechs.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-kopplung-k.md` (§1.1, §1.2)
- `erkundung/char2-allgemein/claude/chatgpt-a9-sechs-vier-null.md` (VN1, VN5)

Nicht öffnen: `pruefung-*.md`, die Übergaben, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)**, **gerechnet (Programm)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang eine Tabelle: Kontrollpunkt, Urteil, Korrektur.
- Code und Rohausgabe im Anhang.
