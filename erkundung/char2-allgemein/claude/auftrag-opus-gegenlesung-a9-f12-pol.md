Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Opus: Gegenlesung von `chatgpt-a9-f12-pol.md`

Modell: Claude Opus in Claude Code, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, höchstens ein kurzer Rechenblock. Rückfragen an Justus.

Ergebnisdatei `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-f12-pol.md`, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Zweck

ChatGPT folgert bei A₉ in Charakteristik 2, profilunabhängig: Bei ρ ≤ 2 gibt es höchstens sieben nichtdefekte reguläre Geraden, und ihre Paare sind unabhängig (FP9). Das ist der erste profilunabhängige Ausschluss seit der Klasse (4,12). Diese Gegenlesung klärt, ob er trägt.

## Kontrollpunkte

1. **(FP1), (FP2):** die Form von (FK) für jede unabhängige Auswahl, nicht nur bis sechs.
2. **(FP3), (FP4):** die blockweise Gleichung an den Nebenzielen, die Gradschranke 3 oder 4, der Graph und die Zählung s ≤ binom(⌊2s/3⌋, 2) mit den Fällen K₄ und K₅ ohne Matching.
3. **(FP5) bis (FP7):** Skalarität der Operatoren an den Nebenzielen, k_P ≠ 0 an Grad-drei-Knoten und der Widerspruch über K₂(β₀) bei ρ ≤ 2.
4. **(FP8):** der Schluss bei abhängigen Fernvektoren für s = 7, 8 über identische Markierungskubiken und die Inzidenzzählung.
5. **(FP9) bis (FP18), kurz:** die Folgerung r ≤ 7; die Formen (FP13), (FP14); und die Aussage, dass (F12-pol) bei vollem Eingabesystem zur Paarrelation gleichwertig ist.

Kannst du einen Punkt nicht entscheiden, sag genau, welcher Schritt fehlt, und gehe weiter.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-f12-pol.md` (ganz)
- `erkundung/char2-allgemein/claude/fable-a9-einheitlicher-hebel.md` und `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-fable-a9-hebel.md`
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` §3 bis §6
- `erkundung/char2-allgemein/claude/chatgpt-a9-korang-vier.md` §1 und `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-korang-vier.md` §1, §2

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang eine Tabelle: Kontrollpunkt, Urteil, Korrektur oder fehlender Satz.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 8 Seiten.
