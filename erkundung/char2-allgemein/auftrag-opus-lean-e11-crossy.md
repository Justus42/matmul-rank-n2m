Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): E₁₁ in Lean, fünfter Abschnitt (CrossY)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`, besonders die vier `V-E11…`-Dateien. Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `opus-lean-e11-crossy`.

## Lage

`paket-e11-k-zehn` (dein Bericht `opus-lean-e11-k-zehn.md`) führt den Ausschluss von (k, L, u) = (10, 18, 2) auf die Aussage `CrossY M` zurück (`e11_k11_of_crossY`).

## Ziel

`CrossY M` im Fall (10, 18, 2) beweisen, in den drei Schritten deines Abschnitts „Nächster Abschnitt“ (Punktzerlegung auf Y, lokale Rangverluste von R₁, R₂, Rang-13-Rechnung). Damit bleibt über F₂ nur (k, L) = (11, 21). Reichen die Rechenblöcke, beginne mit Astra §4 ab dem zweiten Absatz.

Den Zuschnitt wählst du. Ändere nichts unter `lean/` und in den vorhandenen Paketen; ein neues Paket darf vorhandene Pakete über die Bauliste mitbauen.

**Abbruchregel:** höchstens zehn Rechenblöcke. Liefere die Dateien, die ohne `sorry` bauen, und benenne den nächsten Schritt genau. Ergänze `versuche/`.

## Lieferung

- Ein neues Lean-Paket `erkundung/char2-allgemein/lean/paket-e11-crossy/` mit Modulliste `erkundung/char2-allgemein/lean/paket-e11-crossy-module.txt`. In `.github/workflows/erkundung-n2n.yml` darfst du genau einen Matrixeintrag samt Pfaden ergänzen; sonst nichts an Workflows.
- Ein Bericht `erkundung/char2-allgemein/opus-lean-e11-crossy.md`: Sätze im Wortlaut, Zuordnung zu den Prosaschritten, Achsenliste, Build-Ergebnis. Jede Aussage als hergeleitet, nachgerechnet oder übernommen kennzeichnen.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
