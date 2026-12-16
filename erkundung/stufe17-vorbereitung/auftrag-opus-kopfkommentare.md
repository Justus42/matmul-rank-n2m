Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Kopfkommentare im Paket für Stufe 17

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 15). Regel 1 gilt wie die Ausnahme für Prüfer: Lies nur `CLAUDE.md` und die unten genannten Dateien.

## Hintergrund

Stufe 17 portiert `erkundung/stufe17-vorbereitung/lean/paket-plus-eins/` zeichengleich in den Hauptbaum. Nach dem Bericht der Aufräumrunde (`erkundung/stufe17-vorbereitung/bericht-aufraeumrunde.md`, Abschnitt „Stand“) gibt es dort noch Unstimmigkeiten:
- Modulköpfe und Docstrings nennen teils noch das alte Paket.
- Manche verweisen auf Sätze, die entfernt wurden.

## Ziel

Berichtige in diesem Paket nur Kommentare und Docstrings (`/-! … -/`, `/-- … -/`, `--`):
- jedes Modul mit einem kurzen englischen Kopf: was es enthält und wofür es im Paket gebraucht wird;
- keine Verweise auf Sätze, Dateien oder Pakete, die es im Paket nicht gibt;
- Hinweise auf die Herkunft (altes Paket) dürfen bleiben, wenn sie als Herkunft gekennzeichnet sind.

**Kein Code ändert sich.** Weise das mit einem Skript nach: Entferne alle Kommentare und Docstrings aus alter und neuer Fassung und vergleiche dann. Das `diff` muss leer sein. Lege Skript und Ausgabe bei.

## Regeln

- Nur Dateien unter `erkundung/stufe17-vorbereitung/lean/paket-plus-eins/`; Aussagen-Datei und Lösungsdatei nur in Kommentaren.
- `module`-Kopf bleibt, höchstens 10 000 Zeilen je Datei.
- Bau in Actions grün mit `SORRY-COUNT|0` und unveränderter `AXIOM-SUMMARY`.
- Höchstens eine Sitzungsstunde.

## Form

Ergänze `erkundung/stufe17-vorbereitung/bericht-aufraeumrunde.md` um einen Abschnitt „Kopfkommentare“ mit:
- Lesestand;
- Liste der geänderten Dateien;
- Nachweis, dass sich kein Code geändert hat;
- Actions-Lauf.

Eigener Branch von `main`, Pull Request an `main`, Titel ohne Ziffern und ohne Urteil.
