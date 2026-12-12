Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (oder Claude Code): Pappus-Verfahren festhalten, andere Körper, kleinste Breite

Außerhalb der Stufen. Lies zuerst `CLAUDE.md`; seine Regeln gelten für dich wie für jede Claude-Sitzung. Regel 1 gilt in der Form der Ausnahme für Prüfer: Du liest nur `CLAUDE.md` und die Leseliste. Die Regeln 3 und 4 gelten hier nicht, die Abgabe steht unten. Keine Subagenten, keine Fremdmodelle.

## Leseliste

- `erkundung/steigung-fuenf/pappus/begleitchat-gegenpruefung-pappus.md`: Stand, Feldkonvention, Prüfer.
- `erkundung/steigung-fuenf/pappus/chatgpt-uebergabe-pappus-79.md`: §3 (Bau) und §5 (Kopplungsbedingung).
- `erkundung/steigung-fuenf/codex-schlupfsuche.md` und `.py`: dein Bau (`compact`, `linked`, Ergänzung).
- `erkundung/steigung-fuenf/codex-epsilon.md` und `.py`: C7 (Pappus-Suche) und C5 (Ergänzung).
- `erkundung/steigung-fuenf/claude/fable-faecher.md`: §4 (Drei-Punkte-Lemma D, Ergänzbarkeit).

## Aufgaben, in dieser Reihenfolge

1. **Festhalten (Pflicht).**
   - Schreibe die vier Verfahren `compact` (m = 15, r = 74) und `linked` (m = 16, r = 79), je über GF(3) und GF(4), als JSON nach dem Schema von `pappus/3x2x16-r79-pappus.json` nach `erkundung/steigung-fuenf/pappus/`.
   - Dateinamen: `3x2x15-r74-gf3.json`, `3x2x15-r74-gf4.json`, `3x2x16-r79-gf3.json`, `3x2x16-r79-gf4.json`.
   - GF(4): Ziffern 2 = X, 3 = X+1, X² = X+1, und das im Feld `ring` vermerken.
   - Prüfe jede Datei mit `pappus/begleitchat-pruefung-json.py` (für GF(4) erweitern oder eigenen Prüfer schreiben) und gib den SHA-256 aus.
2. **Andere Körper (Pflicht, Hauptfrage).** Derselbe Bau über GF(5), GF(7), GF(9), GF(101) und in Charakteristik 0, also über Q oder exakt über Z[1/N] mit Bruchrechnung.
   - Je Körper: Pappus-Einbettung suchen (wie C7, mit den Punkten e₁, e₂, e₁+e₂).
   - Dann Direktheit P₁ ⊕ P₂ ⊕ P₃ ⊕ Q und ε = σ = 1 prüfen.
   - Dann `compact` oder `linked` bauen, zum Verfahren ergänzen und alle Brent-Gleichungen prüfen.
   - Gib je Körper aus, ob es klappt, und wenn nicht, die erste scheiternde Bedingung (Einbettung, Direktheit, Schlupf, Kopplung, Ergänzung).
   - **Ein Treffer in Charakteristik 0 ist der wichtigste mögliche Befund.** Prüfe ihn exakt über Q und gib das Verfahren als JSON mit rationalen Koeffizienten aus.
3. **Kleinste Breite (Pflicht).** Gibt es Verfahren mit r < 5m für m = 9 bis 14, über GF(3) oder GF(4)?
   - Ansatz: kleinere Ausgangskerne mit ε = σ = 1 und eine passende Kopplung, oder Zeilenidentifikationen an den vorhandenen Treffern.
   - Für m ≤ 8 sind die Ränge bekannt (= 5m). Ein Treffer dort ist ein Programmfehler.
   - **Wichtig für m = 9:** Über GF(4) widerspräche ein Treffer mit r < 45 dem konditionalen Starrheitssatz A₉ des Repos (Charakteristik 2). Melde das sofort und an erster Stelle.
4. **Optional:** Wie viele verschiedene Pappus-Einbettungen und Kopplungen gibt es über GF(3) und GF(4)? Wie verhält sich ε − σ bei mehr als zwei gekoppelten Kopien mit gemeinsamen Verbindungstermen? Gesucht ist eine bessere Steigung als 74/15.

## Ablage

- JSON-Dateien wie oben.
- Programm: `erkundung/steigung-fuenf/pappus/codex-pappus-koerper.py` (Python 3, Code englisch).
- Bericht: `erkundung/steigung-fuenf/pappus/codex-pappus-koerper.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“). Tabellen, unveränderte Rohausgabe, Marken „gerechnet (Programm)“ oder „offen“.

## Grenzen und Abgabe

- Jeder Rechenblock dauert höchstens 30 Minuten. Keine Beweise.
- Öffne einen Pull Request an `main` nur mit diesen Dateien. PR-Titel und Commit-Betreff sind gleich, ohne Ziffern, Zahlwörter und Urteil, etwa „Pappus-Verfahren über weiteren Körpern“. Lesenotiz und LOG schreibt der Begleitchat.
