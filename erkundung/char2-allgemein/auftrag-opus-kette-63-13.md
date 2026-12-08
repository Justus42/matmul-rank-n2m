Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Opus: Gegenlesung und Bestandsaufnahme der Kette zu 63/13

Modell: Claude Opus in Claude Code, Aufwand mittel. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle. Höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus.

Ergebnisdatei `erkundung/char2-allgemein/opus-kette-63-13.md`, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Zweck

Vorbereitung einer möglichen Stufe 15, die 63/13 über jedem Körper in Lean nachweisen soll. Die Prosa-Steigung stützt sich auf:
- das GA-LP aus `steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md` (GA);
- die Diagonalkern-Zeile (`chatgpt-diagonalkern.md`, DK);
- die Rückkehrzeile (`chatgpt-diagonalkern-2.md`, RET).

DK und RET sind von Opus gegengelesen (`opus-gegenlesung-diagonalkern.md`, `opus-gegenlesung-ret.md`). Offen sind drei Eingänge und die Frage, was davon schon in Lean steht.

## Kontrollpunkte

1. **Lesart von R:** Ist R in GA §0 und in den Lean-Paketen als maximaler Rang über alle Richtungen definiert, wie es die Fehlerkappe (21) in RET braucht (auch für Richtungen mit λ₁λ₂ ≠ 0)? Nenne die genauen Stellen in Prosa und Lean.
2. **K35a über F:** Welchen Status und welche Reichweite hat K35a im Repo („PR 402 K35a“ in `steigung-150-31/lean/bauplan-k52-m9.md`)? Deckt es die Fassung über F, die DK §1 und RET §1.2 benutzen?
3. **Rahmenlemmata:** Wo stehen Br, T7, T-17′ und DK3 in Prosa und in Lean?
4. **Bestandsaufnahme:** Erstelle eine Tabelle aller Zeilen, die das kurze Zertifikat für 63/13 benutzt (RET-v mit 78x ≥ 18m + 5v + 150e + 60h* + 5a″_S + 5ℓ und die darin verwendeten GA-Zeilen, DK-Zeilen und Rahmenlemmata). Spalten: Zeile, Quelle, in Lean auf `main` (Datei und Satzname) / nur Prosa, Charakteristik.
   - Prüfe mit dem LP-Code aus `chatgpt-zweiv.md` Anhang A, dass genau diese Zeilen 63/13 geben. Ein Lauf genügt.
5. **Urteil:** Welche Zeilen müssten für eine Stufe 15 neu in Lean entstehen, und wie groß schätzt du den Aufwand ein?

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/chatgpt-diagonalkern.md` und `chatgpt-diagonalkern-2.md`
- `erkundung/char2-allgemein/opus-gegenlesung-diagonalkern.md` und `opus-gegenlesung-ret.md`
- `erkundung/steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md`
- `erkundung/char2-allgemein/chatgpt-zweiv.md` Anhang A (LP-Code)
- `lean/` auf `main` und `erkundung/steigung-150-31/lean/` nach Bedarf, mit grep

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, `erkundung/begleitchat-uebergabe.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**.
- Am Anfang die Bestandstabelle und ein Urteil in drei Sätzen.
- Code mit Aufruf `python3 -I -B` und Rohausgabe im Anhang.
