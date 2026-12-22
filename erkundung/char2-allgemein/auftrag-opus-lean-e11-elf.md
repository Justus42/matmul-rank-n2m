Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort medium): E₁₁ in Lean, Fall (11, 21)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`, besonders die `V-E11…`-Dateien. Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `opus-lean-e11-elf`.

## Lage

`paket-e11-quadrik` (Bericht `opus-lean-e11-quadrik.md`): `CrossY` im Fall (10, 18, 2) steht im Rahmen `BinaryFrame`, und es bleibt nur der Fall (11, 21). Gliederung nach Astra §§4–6 (`erkundung/a10-a12/codex-astra-e11-c12-f2.md`) und „Nächster Schritt (genau benannt)“ im Bericht.

## Ziel

Den Fall u = 2 aus Astra §4 in Lean, beginnend mit Schritt 2(a) des Berichts: Die formalen Relationen von Grad zwei und drei auf H sind genau die Vielfachen von R. Dann so weit wie möglich 2(b) bis 2(d). Den Zuschnitt wählst du. Astra §5 und §6 (Programmteile) nur angehen, wenn u = 2 ganz steht; dann zuerst einen Zertifikatszuschnitt benennen.

Ändere nichts unter `lean/` und in den vorhandenen Paketen; ein neues Paket darf vorhandene Pakete über die Bauliste mitbauen.

**Abbruchregel:** höchstens zehn Rechenblöcke. Liefere die Dateien, die ohne `sorry` bauen, und benenne den nächsten Schritt genau. Ergänze `versuche/`.

## Lieferung

- Ein neues Lean-Paket `erkundung/char2-allgemein/lean/paket-e11-elf/` mit Modulliste `erkundung/char2-allgemein/lean/paket-e11-elf-module.txt`. In `.github/workflows/erkundung-n2n.yml` darfst du genau einen Matrixeintrag samt Pfaden ergänzen; sonst nichts an Workflows.
- Ein Bericht `erkundung/char2-allgemein/opus-lean-e11-elf.md`: Sätze im Wortlaut, Zuordnung zu den Prosaschritten, Achsenliste, Build-Ergebnis. Jede Aussage als hergeleitet, nachgerechnet oder übernommen kennzeichnen.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
