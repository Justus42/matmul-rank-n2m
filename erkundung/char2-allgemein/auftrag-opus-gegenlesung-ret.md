Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Opus: Gegenlesung der Rückkehrzeile RET

Modell: Claude Opus in Claude Code, Aufwand mittel. Am besten in derselben Sitzung wie die Gegenlesung `opus-gegenlesung-diagonalkern.md`, weil Notation und Quellen dieselben sind. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus.

Ergebnisdatei `erkundung/char2-allgemein/opus-gegenlesung-ret.md`, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Gegenstand

`erkundung/char2-allgemein/chatgpt-diagonalkern-2.md` (kurz DK2). In Charakteristik 2 leitet der Bericht die Zeilen RET-c und RET-v her. Im GA-LP heben sie die Steigung über jedem Körper von 1347/278 auf 63/13. Prüfe, ob die Herleitung trägt. Das LP ist nachgerechnet und nicht dein Auftrag.

## Kontrollpunkte

1. **K35a durch Ableiten (DK2 §1.2):** Ist ℓ = λ₀ + λ₁a₁ + λ₂a₂ auf dem Träger von h als rationale Funktion identisch null, sodass man nach z ableiten darf? Folgt aus der abgeleiteten Gleichung über die c-Paar-Injektivität λ₁h = λ₂h = 0?
2. **Ableitungsstabilität H1 (§2.1):**
   - Folgt f♯ ∈ 𝒟₀ aus der ersten Hasse-Ableitung von (4) und (5)?
   - Folgt daraus ∇𝓜 ⊂ 𝓜 für ∇ = D⁻¹(D·)′?
3. **KJ und die Quotientenabbildung (10):**
   - Ist (9) richtig?
   - Ist die Abbildung h ↦ [∇h] in 𝓜/(𝓜 ∩ J) F-linear und injektiv?
   - Gilt (11)?
4. **H2 (§2.3, (12)):** Ist dim(𝒬₀/(𝒬₀ ∩ J)) ≤ 2α richtig?
5. **Rückkehr (§3.1):**
   - Stimmen (15), (16) und (17)?
   - Insbesondere: Kostet die Bedingung a_if ∈ W höchstens v?
   - Ist der Kern der Abbildung F_i → (𝒬₀ ∩ H)/E₀ genau M_i?
6. **Diagonaltripel (§3.2, (18)):**
   - Liegt F(f) nach dem Abzug von q_Y wirklich in 𝒟₀?
   - Ist w(F(f)) = c_i²f?
   - Ist Multiplikation mit c_i² auf H injektiv?
7. **Fehlerkosten (§3.3, (21), (22)):** Gilt a_* ≤ R + r₁ + r₂ − EE, und folgt die Kappe 4R − 2EE + 2ν?
8. **Zusammensetzung:** Folgen RET-c und RET-v aus RET0, (20) und (22), und α ≤ N − t ≤ v?

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/chatgpt-diagonalkern-2.md` (ganz)
- `erkundung/char2-allgemein/chatgpt-diagonalkern.md` §1 bis §4
- deine eigene `erkundung/char2-allgemein/opus-gegenlesung-diagonalkern.md`
- `erkundung/steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md` §0, §1.4

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, `erkundung/begleitchat-uebergabe.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Je Kontrollpunkt ein Urteil: trägt, trägt mit Korrektur (welche) oder trägt nicht (welche Lücke, und ob sie sich schließen lässt).
- Kurz halten: keine Wiederholung der Herleitung, nur Prüfung und Befund.
