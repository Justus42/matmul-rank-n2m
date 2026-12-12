Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (oder Claude Code): Suche nach Schlupfverbrauch ε > σ im Drei-Punkte-Fall

Außerhalb der Stufen. Lies zuerst `CLAUDE.md`; seine Regeln gelten für dich wie für jede Claude-Sitzung. Regel 1 gilt in der Form der Ausnahme für Prüfer: Du liest nur `CLAUDE.md` und die Leseliste. Die Regeln 3 und 4 gelten hier nicht, die Abgabe steht unten. Keine Subagenten, keine Fremdmodelle.

## Leseliste

- `erkundung/steigung-fuenf/claude/fable-faecher.md`: §1 (Rahmen), §3 (ε, σ, Schrittlemma, Satz T′) und §4 (Drei-Punkte-Lemma D und die Äquivalenz (i) ⇔ (ii) ⇔ (iii)).
- `erkundung/steigung-fuenf/codex-epsilon.md` und `codex-epsilon.py`: dein C7-Rahmen, die Pappus-Treffer und die Kontrollen. Wiederverwenden.
- `erkundung/steigung-fuenf/pruefung-codex-epsilon.md`: §2–3 (Einordnung, Zwischenbilanz).

## Hintergrund

Für einen Kern mit n = 3 gilt ℓ = m′ + (ε − σ)/2, mit m′ = dim R_Ω. Im Drei-Punkte-Fall ist ein Kern genau dann zu einem Verfahren mit Δ_A = Δ_B = 0 ergänzbar, wenn P₁ ⊕ P₂ ⊕ P₃ ⊕ Q direkt ist (Fable §4). Ein ergänzbarer Kern mit ε > σ hätte ℓ > m′. Mit m = m′ wäre das ein Verfahren mit r < 5m.

Alle bisherigen Treffer haben σ ≥ ε. Beim Kern 24 wird σ durch einen Zusatzterm mit (a, b) = (2, 0) aufgebraucht, er ist aber nicht ergänzbar.

## Ziel

**Bestimme, wie groß ε − σ bei ergänzbaren Drei-Punkte-Kernen über F₃ (und F₄) werden kann, durch gezielte Suche.**

1. **Anbau an Treffer.** Baue an die Pappus-Kerne und die übrigen C7-Treffer weitere Terme an, in der Normalform (g, h, ρ, σ) mit den Punkten e₁, e₂, e₁ + e₂.
   - Bevorzugt Terme, deren Zeilenraum ganz in R_Ω liegt (a = 2), weil sie σ senken.
   - Halte die Direktheit P₁ ⊕ P₂ ⊕ P₃ ⊕ Q ein.
   - Gib je Schritt ℓ, m′, dim W, ε und σ aus.
   - Gesucht ist das Maximum von ε − σ.
2. **Stapeln.** Direkte Summen mehrerer Treffer, auch gedreht, mit verbindenden Termen, nach dem Muster des Kerns 24.
3. **Freie Suche.** Zufall, lokale Suche oder SAT nach Kernen mit ε − σ ≥ 1 und direkter Summe, für ℓ bis etwa 14, über F₃, in den 30 Minuten je Block.

**Bei einem Treffer** mit ε > σ und direkter Summe:

- Ergänze ihn zum vollen Verfahren, nach Fable §2 und deinem C5-Code.
- Prüfe alle Brent-Gleichungen über F₃.
- Gib r, m und r − 5m aus.
- Ein solcher Fund wäre bei m ≤ 8 ein Widerspruch zu bekannten Rängen. Prüfe ihn dann besonders sorgfältig und melde zuerst einen möglichen Fehler im Programm.

**Ohne Treffer:**

- die durchsuchten Klassen und Größen;
- das beobachtete Maximum von ε − σ je ℓ;
- an welcher Bedingung die Kandidaten scheitern (Direktheit, Ergänzbarkeit, σ).

## Ablage

- Programm: `erkundung/steigung-fuenf/codex-schlupfsuche.py` (Python 3, Code englisch).
- Bericht: `erkundung/steigung-fuenf/codex-schlupfsuche.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“).
- Tabellen und unveränderte Rohausgabe. Marken „gerechnet (Programm)“ oder „offen“. Keine Folgerungen über allgemeine Verfahren.

## Grenzen und Abgabe

- Jeder Rechenblock dauert höchstens 30 Minuten. Keine Beweise.
- Öffne einen Pull Request an `main` nur mit den beiden Dateien. PR-Titel und Commit-Betreff sind gleich, ohne Ziffern, Zahlwörter und Urteil, etwa „Suche nach Schlupfverbrauch im Drei-Punkte-Fall“. Lesenotiz und LOG schreibt der Begleitchat.
