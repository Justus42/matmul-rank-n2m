Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Katalogmeldung zu B-043 vorbereiten

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Lies `CLAUDE.md` (besonders Regel 9: keine Einreichung, keine Pull Requests oder Issues an fremde Repos, keine Mails), dann `erkundung/katalog-export/bericht.md` und `erkundung/katalog-export/begleitchat-lesenotiz.md`, `erkundung/chatgpt-katalogabgleich-ergebnisse.md` und `erkundung/chatgpt-definitionsabgleich-leaps.md`.

**Ausgangslage:** B-043 ist geprüft und bei Palomar registriert (PALOMAR-2026-12-16-000056, Commit `0599b77`). Die Obergrenzen 5m − ⌊m/16⌋ (jeder Körper) und 5m − ⌊2m/25⌋ (Körper mit einem Element außer 0 und 1) liegen als Zerlegungen in `erkundung/katalog-export/` vor. Gemeldet ist nichts. Melden wird Justus selbst, nicht vor dem Wochenende.

**Ziel:** ein Meldepaket, das Justus ohne weitere Arbeit abschicken kann. Du schickst selbst nichts ab.

1. **Prüfer von Leaps in Bounds:** Lass den eigenen Prüfer des Katalogs (Repository daniel-munro/leaps-in-bounds, nur lesend klonen) über die acht Dateien in `leaps-yaml/` laufen und halte das Ergebnis fest. Die Bausteine über F₂(t) haben noch kein Leaps-Format. Prüfe, ob das Format sie zulässt. Wenn nicht, nenne sie als Lücke und erzwinge nichts.
2. **Ziele bestimmen:** Leaps in Bounds, die Sammlung in Lille und, falls es ihn gibt, den Katalog `solven-eu/matmulcatalog` (MMC). Ob MMC existiert und Beiträge annimmt, musst du erst nachsehen. Halte je Ziel fest:
   - welches Format;
   - welche Körperangabe;
   - welcher Weg (Pull Request, Formular, Mail);
   - welche Einträge sich verbessern würden, gegen den aktuellen Stand des Katalogs.
3. **Meldetexte:** je Ziel ein kurzer Text auf Englisch. Er nennt die Palomar-ID und den Commit und sagt klar, dass die Zerlegungen von KI-Systemen gefunden und in Lean geprüft wurden und kein menschlicher Mathematiker beteiligt war (Wortlaut wie in `lean/palomarPappus/formalization.yaml`). Ein Ziel, das eine Datei verlangt, bekommt diese als vorbereitete Datei im Paket.

**Grenzen:** Keine Änderung an fremden Repos, kein Abschicken, keine Fremdmodelle, keine Subagenten. Rechenblöcke höchstens 30 Minuten.

**Form:**
- Ergebnis im Ordner `erkundung/katalog-export/meldung-b043/`: `bericht.md` (erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“) mit einer Tabelle je Ziel und Prüferergebnis, dazu die Meldetexte und Dateien.
- Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
