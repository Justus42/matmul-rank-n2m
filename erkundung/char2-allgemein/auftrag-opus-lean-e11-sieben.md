Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort medium): E₁₁ in Lean mit bis zu sieben Punkten

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`, besonders die `V-E11…`-Dateien. Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `opus-lean-e11-sieben`.

## Lage

`paket-e11-rahmen` (Bericht `opus-lean-e11-rahmenfrage.md`) stellt die E₁₁-Kette auf den Rahmen `BinaryFrame` von `NoProfile11` um: Rahmenkoordinaten ã, Teil (c) (`part_c_frame`), die Punkte auf Y (`a_on_Y_frame`, bis zu sieben) und die Reduktion von k = 10 auf `CrossY`. Die Pakete `paket-e11-kubik`, `paket-e11-k-zehn` und `paket-e11-crossy` gelten nur im engeren binären Rahmen und tragen für `NoProfile11` nichts.

## Ziel

Die drei Schritte aus „Nächster Schritt“ des Berichts: Punktzählung mit sieben Punkten (dim (HP₂)_Y ≤ Σ_u dim H_{Y_u}), dann `CrossY` im Fall (10, 18, 2) mit Astra §3, dann der Fall (11, 21) mit Astra §§4–6. Ziel am Ende ist `NoProfile11 (ZMod 2) profileE11` und damit mit `eleven_rank_of_noE11` die Aussage 55 ≤ tensorRank (ZMod 2) 3 2 11. Den Zuschnitt wählst du.

Ändere nichts unter `lean/` und in den vorhandenen Paketen; ein neues Paket darf vorhandene Pakete über die Bauliste mitbauen.

**Abbruchregel:** höchstens zehn Rechenblöcke. Liefere die Dateien, die ohne `sorry` bauen, und benenne den nächsten Schritt genau. Ergänze `versuche/`.

## Lieferung

- Ein neues Lean-Paket `erkundung/char2-allgemein/lean/paket-e11-sieben/` mit Modulliste `erkundung/char2-allgemein/lean/paket-e11-sieben-module.txt`. In `.github/workflows/erkundung-n2n.yml` darfst du genau einen Matrixeintrag samt Pfaden ergänzen; sonst nichts an Workflows.
- Ein Bericht `erkundung/char2-allgemein/opus-lean-e11-sieben.md`: Sätze im Wortlaut, Zuordnung zu den Prosaschritten, Achsenliste, Build-Ergebnis. Jede Aussage als hergeleitet, nachgerechnet oder übernommen kennzeichnen.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
