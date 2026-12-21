Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort medium): E₁₁ in Lean, Quadriken, Kubiken und Rang 13

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`, besonders die `V-E11…`-Dateien. Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `opus-lean-e11-quadrik`.

## Lage

`paket-e11-sieben` (Bericht `opus-lean-e11-sieben.md`): Punktzählung mit bis zu sieben Punkten und lokale Verluste im Rahmen `BinaryFrame`. Die Zählung allein entscheidet keinen Fall; der Rest von Astra §3 ist nötig.

## Ziel

Die Schritte 1 bis 4 aus „Nächster Schritt“ des Berichts: Quadrikformel (mit der Kollinearität der Rahmenpunkte), höchstens ein projektiver Nullpunkt (K35a), b ≤ 2 über Kubiken (gegen `finrank_Z4F`), Rang 13. Damit `CrossY` im Fall (10, 18, 2) und mit `e11_k11_of_crossY_noProfile` nur noch (11, 21). Den Zuschnitt wählst du.

Ändere nichts unter `lean/` und in den vorhandenen Paketen; ein neues Paket darf vorhandene Pakete über die Bauliste mitbauen.

**Abbruchregel:** höchstens zehn Rechenblöcke. Liefere die Dateien, die ohne `sorry` bauen, und benenne den nächsten Schritt genau. Ergänze `versuche/`.

## Lieferung

- Ein neues Lean-Paket `erkundung/char2-allgemein/lean/paket-e11-quadrik/` mit Modulliste `erkundung/char2-allgemein/lean/paket-e11-quadrik-module.txt`. In `.github/workflows/erkundung-n2n.yml` darfst du genau einen Matrixeintrag samt Pfaden ergänzen; sonst nichts an Workflows.
- Ein Bericht `erkundung/char2-allgemein/opus-lean-e11-quadrik.md`: Sätze im Wortlaut, Zuordnung zu den Prosaschritten, Achsenliste, Build-Ergebnis. Jede Aussage als hergeleitet, nachgerechnet oder übernommen kennzeichnen.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
