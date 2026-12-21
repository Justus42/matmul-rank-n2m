Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): E₁₁ in Lean, vierter Abschnitt (Ausschluss von k = 10)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`, besonders die drei `V-E11…`-Dateien. Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `opus-lean-e11-k-zehn`.

## Lage

`paket-e11-kubik` (dein Bericht `opus-lean-e11-kubik.md`) gibt Teil (c), u ≤ 2, die beiden Fälle (k, L) = (11, 21) oder (10, 18, 2) (`e11_cases_F2`) und die Gleichheiten im Fall k = 10 (`e11_k10_sharp`).

## Ziel

Den Fall (k, L, u) = (10, 18, 2) ausschließen, also Astra §3 nach dem ersten Absatz, in den vier Schritten deines Abschnitts „Nächster Abschnitt“: Punktzerlegung von H auf Y, lokale Rangverluste der beiden linearen Relationen, die Rang-13-Rechnung, die Fehlertripel mit der Injektivität von Θ auf T. Reichen die Rechenblöcke, beginne mit §4 ab dem zweiten Absatz.

Den Zuschnitt wählst du. Ändere nichts unter `lean/` und in den vorhandenen Paketen; ein neues Paket darf vorhandene Pakete über die Bauliste mitbauen.

**Abbruchregel:** höchstens zehn Rechenblöcke. Liefere die Dateien, die ohne `sorry` bauen, und benenne den nächsten Schritt genau. Ergänze `versuche/`.

## Lieferung

- Ein neues Lean-Paket `erkundung/char2-allgemein/lean/paket-e11-k-zehn/` mit Modulliste `erkundung/char2-allgemein/lean/paket-e11-k-zehn-module.txt`. In `.github/workflows/erkundung-n2n.yml` darfst du genau einen Matrixeintrag samt Pfaden ergänzen; sonst nichts an Workflows.
- Ein Bericht `erkundung/char2-allgemein/opus-lean-e11-k-zehn.md`: Sätze im Wortlaut, Zuordnung zu den Prosaschritten, Achsenliste, Build-Ergebnis. Jede Aussage als hergeleitet, nachgerechnet oder übernommen kennzeichnen.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
